"""Unit tests for Telegram navigation post updates, pin service message cleanup, and MTProto fallback."""
from __future__ import annotations

import json
import sys
import time
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

ADMIN_API_DIR = Path(__file__).resolve().parent.parent
if str(ADMIN_API_DIR) not in sys.path:
    sys.path.insert(0, str(ADMIN_API_DIR))

from core import nav, tg as tg_mod  # noqa: E402
from core.pipeline import Pipeline, TG_POSTS, TG_QUEUE, PRODUCTS, CATEGORIES  # noqa: E402
from core.tg import Telegram, TgError  # noqa: E402


SAMPLE_PRODUCTS = [
    {"id": "p-1", "article": "М-1", "name": "Халат", "category": "Халаты", "priceWholesale": 1000, "images": []},
]
SAMPLE_CATS = [{"name": "Халаты"}]


class FakeTg:
    def __init__(self, *, new_id: int = 500, delete_fail_ids: set[int] | None = None,
                 mtproto_enabled: bool = False, mtproto_error: str | None = None):
        self.new_id = new_id
        self.delete_fail_ids = set(delete_fail_ids or set())
        self._mtproto_enabled = mtproto_enabled
        self._mtproto_error = mtproto_error
        self.calls: list[tuple] = []
        self.dry_run = False

    def has_mtproto(self) -> bool:
        return self._mtproto_enabled

    def send_text(self, text: str, keyboard: dict | None = None) -> int:
        self.calls.append(("send_text", self.new_id))
        return self.new_id

    def edit_text(self, message_id: int, text: str, keyboard: dict | None = None) -> None:
        self.calls.append(("edit_text", message_id))

    def pin(self, message_id: int) -> None:
        self.calls.append(("pin", message_id))

    def unpin(self, message_id: int) -> None:
        self.calls.append(("unpin", message_id))

    def delete(self, message_ids: list[int]) -> None:
        self.calls.append(("delete", list(message_ids)))
        for mid in message_ids:
            if mid in self.delete_fail_ids:
                raise TgError("Telegram: Bad Request: message can't be deleted for everyone")

    def delete_mtproto(self, message_ids: list[int], channel: str | None = None) -> None:
        self.calls.append(("delete_mtproto", list(message_ids), channel))
        if self._mtproto_error:
            raise TgError(self._mtproto_error)


class FakeRepo:
    def __init__(self, products, cats, posts, queue):
        self.files = {
            PRODUCTS: json.dumps(products).encode("utf-8"),
            CATEGORIES: json.dumps(cats).encode("utf-8"),
            TG_POSTS: json.dumps(posts).encode("utf-8"),
            TG_QUEUE: json.dumps(queue).encode("utf-8"),
        }
        self.commits: list[tuple[dict, str]] = []

    def load_head(self) -> str:
        return "deadbeef"

    def read_json(self, path: str, default=None):
        if path not in self.files:
            return default
        return json.loads(self.files[path].decode("utf-8"))

    def read(self, path: str) -> bytes:
        return self.files.get(path, b"")

    def commit(self, files: dict, message: str) -> dict:
        self.commits.append((files, message))
        return {"sha": "newsha123"}


class TestNavMtproto(unittest.TestCase):
    def test_rotation_constants_removed(self) -> None:
        self.assertFalse(hasattr(nav, "ROTATE_AFTER"))
        self.assertFalse(hasattr(nav, "needs_rotation"))

    def test_empty_queue_over_48h_does_not_repost(self) -> None:
        old_posts = {
            "version": 1,
            "chat_id": -1004469691410,
            "channel": "eslavia_opt",
            "posts": {"p-1": [10]},
            "navPost": 100,
            "navHash": "oldhash",
            "navPostedAt": int(time.time()) - 10 * 86400,  # 10 days ago (>48h)
        }
        fake_repo = FakeRepo(SAMPLE_PRODUCTS, SAMPLE_CATS, old_posts, {"items": {}})
        pipe = Pipeline({
            "SITE_REPO": "Paulos99/eslavia", "SITE_BRANCH": "main",
            "APP_REPO": "", "APP_BRANCH": "main",
            "GITHUB_TOKEN": "tok", "GITHUB_DRY_RUN": True,
            "TG_TOKEN": "bot", "TG_CHAT_ID": "-1004469691410", "TG_DRY_RUN": True,
            "IMAGE_BASE": "https://eslavia.ru",
        })
        pipe.site = MagicMock(return_value=fake_repo)
        pipe.tg = MagicMock(side_effect=AssertionError("Telegram must not be called on empty queue"))

        res = pipe.tg_retry(commit_suffix=" [skip ci]", force_nav=False)
        self.assertEqual(res, {"ok": True, "sent": 0, "left": 0})
        self.assertEqual(fake_repo.commits, [])

    def test_repost_deletes_pin_service_message_and_old_via_bot_api(self) -> None:
        posts = {"channel": "eslavia_opt", "posts": {"p-1": [10]}, "navPost": 400}
        tg = FakeTg(new_id=500, delete_fail_ids=set(), mtproto_enabled=True)

        res = nav.update(tg, SAMPLE_PRODUCTS, SAMPLE_CATS, posts, repost=True)

        self.assertEqual(res["action"], "reposted")
        self.assertEqual(res["message_id"], 500)
        self.assertEqual(res["old"], 400)
        self.assertEqual(res["deleted_via"], "bot_api")
        self.assertNotIn("warning", res)
        self.assertEqual(posts["navPost"], 500)
        self.assertEqual(tg.calls, [
            ("send_text", 500),
            ("pin", 500),
            ("delete", [501]),
            ("delete", [400]),
        ])

    def test_pin_service_delete_failure_is_ignored_safely(self) -> None:
        posts = {"channel": "eslavia_opt", "posts": {"p-1": [10]}, "navPost": 400}
        tg = FakeTg(new_id=500, delete_fail_ids={501}, mtproto_enabled=False)

        res = nav.update(tg, SAMPLE_PRODUCTS, SAMPLE_CATS, posts, repost=True)

        self.assertEqual(res["action"], "reposted")
        self.assertEqual(res["message_id"], 500)
        self.assertEqual(res["deleted_via"], "bot_api")
        self.assertEqual(posts["navPost"], 500)
        self.assertEqual(tg.calls, [
            ("send_text", 500),
            ("pin", 500),
            ("delete", [501]),
            ("delete", [400]),
        ])

    def test_old_post_over_48h_deleted_via_mtproto_fallback(self) -> None:
        posts = {"channel": "eslavia_opt", "posts": {"p-1": [10]}, "navPost": 200}
        tg = FakeTg(new_id=500, delete_fail_ids={200}, mtproto_enabled=True)

        res = nav.update(tg, SAMPLE_PRODUCTS, SAMPLE_CATS, posts, repost=True)

        self.assertEqual(res["action"], "reposted")
        self.assertEqual(res["message_id"], 500)
        self.assertEqual(res["old"], 200)
        self.assertEqual(res["deleted_via"], "mtproto")
        self.assertNotIn("warning", res)
        self.assertEqual(tg.calls, [
            ("send_text", 500),
            ("pin", 500),
            ("delete", [501]),
            ("delete", [200]),
            ("delete_mtproto", [200], "eslavia_opt"),
        ])

    def test_old_post_over_48h_without_mtproto_secrets_falls_back_to_unpin(self) -> None:
        posts = {"channel": "eslavia_opt", "posts": {"p-1": [10]}, "navPost": 200}
        tg = FakeTg(new_id=500, delete_fail_ids={200}, mtproto_enabled=False)

        res = nav.update(tg, SAMPLE_PRODUCTS, SAMPLE_CATS, posts, repost=True)

        self.assertEqual(res["action"], "reposted")
        self.assertEqual(res["message_id"], 500)
        self.assertEqual(posts["navPost"], 500)
        self.assertIn("MTProto не настроен", res["warning"])
        self.assertEqual(tg.calls, [
            ("send_text", 500),
            ("pin", 500),
            ("delete", [501]),
            ("delete", [200]),
            ("unpin", 200),
        ])

    def test_old_post_over_48h_mtproto_error_falls_back_to_unpin(self) -> None:
        posts = {"channel": "eslavia_opt", "posts": {"p-1": [10]}, "navPost": 200}
        tg = FakeTg(new_id=500, delete_fail_ids={200}, mtproto_enabled=True,
                    mtproto_error="MTProto-сессия не авторизована")

        res = nav.update(tg, SAMPLE_PRODUCTS, SAMPLE_CATS, posts, repost=True)

        self.assertEqual(res["action"], "reposted")
        self.assertEqual(res["message_id"], 500)
        self.assertEqual(posts["navPost"], 500)
        self.assertIn("MTProto-сессия не авторизована", res["warning"])
        self.assertEqual(tg.calls, [
            ("send_text", 500),
            ("pin", 500),
            ("delete", [501]),
            ("delete", [200]),
            ("delete_mtproto", [200], "eslavia_opt"),
            ("unpin", 200),
        ])

    def test_telegram_delete_mtproto_dry_run_and_no_secret_logging(self) -> None:
        secret_hash = "super_secret_hash_value"
        secret_session = "super_secret_session_value"
        client = Telegram(
            token="bot-token",
            chat_id="-1004469691410",
            dry_run=True,
            mtproto={"api_id": "12345", "api_hash": secret_hash, "session": secret_session},
        )
        self.assertTrue(client.has_mtproto())
        client.delete_mtproto([200], channel="eslavia_opt")
        log_dump = json.dumps(client.log)
        self.assertIn("mtproto.delete_messages", log_dump)
        self.assertNotIn(secret_hash, log_dump)
        self.assertNotIn(secret_session, log_dump)

    def test_telegram_delete_mtproto_calls_wrapper_when_live(self) -> None:
        client = Telegram(
            token="bot-token",
            chat_id="-1004469691410",
            dry_run=False,
            mtproto={"api_id": "12345", "api_hash": "hash123", "session": "sess123"},
        )
        with patch.object(tg_mod, "_mtproto_delete_messages") as mock_del:
            client.delete_mtproto([200], channel="eslavia_opt")
            mock_del.assert_called_once_with(
                api_id=12345,
                api_hash="hash123",
                session="sess123",
                chat_id="-1004469691410",
                message_ids=[200],
                channel="eslavia_opt",
            )


if __name__ == "__main__":
    unittest.main()
