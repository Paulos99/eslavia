# Graph Report - workspace  (2026-11-29)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 812 nodes · 1783 edges · 34 communities (28 shown, 6 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 50 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6926e61d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Admin save pipeline
- Crawl and admin helpers
- Node crawl and lead server
- Admin cabinet UI
- Telegram queue workflow
- Pages deploy workflow
- npm manifest
- Hero background scripts
- Telegram posting
- Mini app client
- Catalog types
- Catalog build scripts
- Excel import export
- Product cards and lightbox
- GitHub repo client
- TypeScript config
- Metrika and cookies
- Thumbs and category nav
- Deploy and SEO scripts
- Home filters and sections
- AI photo apply scripts
- Grid thumb scripts
- Header footer privacy
- Studio photo scripts
- AI photoshoot prep
- Wholesale form
- Image dedupe
- Hero and about
- Node TypeScript config
- Lead email submit
- Image retry script
- Vite env types

## God Nodes (most connected - your core abstractions)
1. `Pipeline` - 38 edges
2. `handler()` - 29 edges
3. `Telegram` - 21 edges
4. `Repo` - 19 edges
5. `publicUrl()` - 19 edges
6. `HomePage()` - 18 edges
7. `react` - 18 edges
8. `compilerOptions` - 18 edges
9. `diff()` - 17 edges
10. `esc()` - 14 edges

## Surprising Connections (you probably didn't know these)
- `Pipeline` --uses--> `GitHubError`  [INFERRED]
  tools/admin-api/core/pipeline.py → tools/admin-api/core/gh.py
- `Pipeline` --uses--> `Repo`  [INFERRED]
  tools/admin-api/core/pipeline.py → tools/admin-api/core/gh.py
- `Pipeline` --uses--> `Telegram`  [INFERRED]
  tools/admin-api/core/pipeline.py → tools/admin-api/core/tg.py
- `Pipeline` --uses--> `TgError`  [INFERRED]
  tools/admin-api/core/pipeline.py → tools/admin-api/core/tg.py
- `handler()` --uses--> `GitHubError`  [INFERRED]
  tools/admin-api/index.py → tools/admin-api/core/gh.py

## Import Cycles
- None detected.

## Communities (34 total, 6 thin omitted)

### Community 0 - "Admin save pipeline"
Cohesion: 0.05
Nodes (37): dumps(), _b64(), check_token(), env_secret(), hash_password(), issue_token(), Throttle, _unb64() (+29 more)

### Community 1 - "Crawl and admin helpers"
Cohesion: 0.06
Nodes (46): cache_to_original(), crawl_category(), decode_html(), encode_url(), extract_h1_content(), extract_material(), extract_pagination_pages(), extract_product_links() (+38 more)

### Community 2 - "Node crawl and lead server"
Cohesion: 0.06
Nodes (44): cacheToOriginal(), CATEGORY_URLS, crawlCategory(), decodeHtml(), __dirname, extractCategoryNav(), extractMaterial(), extractPaginationPages() (+36 more)

### Community 3 - "Admin cabinet UI"
Cohesion: 0.09
Nodes (48): api(), apiUrl(), buildPhotos(), busyButton(), collect(), downloadPdf(), esc(), fileStatus() (+40 more)

### Community 4 - "Telegram queue workflow"
Cohesion: 0.05
Nodes (43): concurrency, cancel-in-progress, group, APP_REPO, COMMIT_SUFFIX, FORCE_NAV, GH_TOKEN, GITHUB_TOKEN (+35 more)

### Community 5 - "Pages deploy workflow"
Cohesion: 0.06
Nodes (34): runs-on, steps, concurrency, cancel-in-progress, group, environment, needs, runs-on (+26 more)

### Community 6 - "npm manifest"
Cohesion: 0.08
Nodes (30): dependencies, caniuse-lite@^1.0.30001810, lucide-react@^0.468.0, node-releases@^2.0.54, react@^18.3.1, react-dom@^18.3.1, react-router-dom@^6.28.0, devDependencies (+22 more)

### Community 7 - "Hero background scripts"
Cohesion: 0.13
Nodes (13): careful_whiten(), corner_bg(), main(), make_card(), person_alpha(), process_sku(), corner_bg(), main() (+5 more)

### Community 9 - "Mini app client"
Cohesion: 0.18
Nodes (23): bind(), card(), countFor(), cyr(), edgeBg(), esc(), goBack(), goPhoto() (+15 more)

### Community 10 - "Catalog types"
Cohesion: 0.11
Nodes (12): Contacts(), company, delivery, privacyText, products, yandexForm, Category, Company (+4 more)

### Community 11 - "Catalog build scripts"
Cohesion: 0.19
Nodes (18): CAT_ORDER_INDEX(), clean_article(), download_product_images(), encode_url(), fetch_bytes(), is_placeholder(), main(), make_pdf() (+10 more)

### Community 12 - "Excel import export"
Cohesion: 0.15
Nodes (16): _cmp_text(), diff(), err(), resolve_category(), export(), _lis(), _money(), normalize_sizes() (+8 more)

### Community 13 - "Product cards and lightbox"
Cohesion: 0.14
Nodes (11): react, Catalog(), firstPageCovers(), ImageLightbox(), Props, compactSizes(), ProductCard(), warm() (+3 more)

### Community 14 - "GitHub repo client"
Cohesion: 0.19
Nodes (4): GitHubError, Repo, blob(), one()

### Community 15 - "TypeScript config"
Cohesion: 0.10
Nodes (20): compilerOptions, allowImportingTsExtensions, baseUrl, isolatedModules, jsx, lib, module, moduleResolution (+12 more)

### Community 16 - "Metrika and cookies"
Cohesion: 0.20
Nodes (16): CookieConsent(), accept(), decline(), YandexMetrikaRouteHits(), clearMetrikaData(), Consent, CONSENT_KEY, getConsent() (+8 more)

### Community 17 - "Thumbs and category nav"
Cohesion: 0.19
Nodes (15): CategoryNav(), plural(), fullWarmed, GRID_SIZES, gridImage(), IdleWindow, prefetchGridImages(), schedule() (+7 more)

### Community 19 - "Home filters and sections"
Cohesion: 0.17
Nodes (9): FactsBar(), items, items, SeoFaq(), categories, useFilters(), useHashScroll(), useModal() (+1 more)

### Community 20 - "AI photo apply scripts"
Cohesion: 0.19
Nodes (6): main(), png_to_webp(), main(), png_to_webp(), get(), main()

### Community 21 - "Grid thumb scripts"
Cohesion: 0.19
Nodes (4): main(), make(), thumb_rel(), to_webp()

### Community 22 - "Header footer privacy"
Cohesion: 0.29
Nodes (8): react-router-dom, HomePage(), Footer(), Header(), links, PrivacyPage(), privacyParagraphs(), contacts

### Community 23 - "Studio photo scripts"
Cohesion: 0.27
Nodes (7): find_studio_png(), main(), png_to_webp(), real_paths(), card_path(), main(), make_card()

### Community 24 - "AI photoshoot prep"
Cohesion: 0.32
Nodes (9): build_prompt(), download_reals(), encode_url(), fetch_bytes(), fetch_page_images(), main(), pick_model(), product_garment_hint() (+1 more)

### Community 25 - "Wholesale form"
Cohesion: 0.27
Nodes (8): lucide-react, SizeGuide(), Wholesale(), onSubmit(), sizeGuide, isTrivialNumber(), normalizePhone(), validateLeadContact()

### Community 26 - "Image dedupe"
Cohesion: 0.42
Nodes (7): ahash(), hamming(), local_path(), main(), md5(), reindex(), unique_keep()

### Community 27 - "Hero and about"
Cohesion: 0.39
Nodes (6): About(), Hero(), HERO_IMAGES, heroImage(), Product, publicUrl()

### Community 28 - "Node TypeScript config"
Cohesion: 0.22
Nodes (8): compilerOptions, allowSyntheticDefaultImports, composite, module, moduleResolution, skipLibCheck, strict, include

### Community 29 - "Lead email submit"
Cohesion: 0.52
Nodes (4): formatLeadEmailFields(), leadInbox(), sendLeadViaEmail(), submitLead()

## Knowledge Gaps
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `react` connect `Product cards and lightbox` to `npm manifest`, `Metrika and cookies`, `Thumbs and category nav`, `Home filters and sections`, `Header footer privacy`, `Wholesale form`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `Pipeline` (e.g. with `GitHubError` and `Repo`) actually correct?**
  _`Pipeline` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `Admin save pipeline` be split into smaller, more focused modules?**
  _Cohesion score 0.05442329227323628 - nodes in this community are weakly interconnected._
- **Why does `Pipeline` connect `Admin save pipeline` to `Telegram posting`, `Crawl and admin helpers`, `GitHub repo client`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `handler()` (e.g. with `GitHubError` and `.blank_done()`) actually correct?**
  _`handler()` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `Crawl and admin helpers` be split into smaller, more focused modules?**
  _Cohesion score 0.06330988522769344 - nodes in this community are weakly interconnected._
- **Why does `vite` connect `npm manifest` to `Node crawl and lead server`?**
  _High betweenness centrality (0.016) - this node is a cross-community bridge._