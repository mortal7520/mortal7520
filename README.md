# Hi, I'm Mortal (`mortal7520`)

Local-first AI & MCP tooling engineer. I build thin, modular orchestration layers over permissive MIT / Apache-2.0 open-source engines — zero runtime bloat, strict architectural boundaries, and deterministic verification.

## Start Here — Flagship Suite (MIT)

| Project | What It Solves | Stack & Surface |
| :--- | :--- | :--- |
| [**CollabHub**](https://github.com/mortal7520/collab-hub) | Multi-agent coding control plane with isolated `git worktree` runs, semantic merge (`weave`), blind cross-family review (`sem`/`fallow`), and fail-closed human approval gates. | Node.js 22+ (`0` runtime deps) · 6 MCP tools · Web UI |
| [**WebSearchCrawl**](https://github.com/mortal7520/web-search-crawl) | Local-first MCP web search, anti-bot crawl, and hybrid LanceDB memory stack with RFC 9111 caching (`hishel`), `Crawl4AI`/`Scrapling`, and SSRF defense — zero API lock-in. | Python 3.11+ & Go CLI · 19 MCP tools · Rust `tach` |
| [**WriteHub**](https://github.com/mortal7520/write-hub) | Deterministic writing, fact-check, and offline publishing Studio — lint AI prose (`Harper`/`Vale`), check retracted DOIs (`OpenAlex`/`Crossref`), and export Typst PDF / DOCX / Slides / WeChat. | Python 3.10+ (`0` runtime deps) · 12 MCP tools · [Live Studio](https://mortal7520.github.io/write-hub/) |

## Engineering Principles

- **Reuse & wire, don't reinvent:** Delegate parsing, merging, linting, crawling, and indexing to audited MIT / Apache-2.0 upstream engines behind declarative manifests.
- **Zero-break detachment:** Every external capability slot degrades cleanly without false-positive CI failures or lock-in.
- **Deterministic & fail-closed:** Explicit boundary checks (`tach`, `fallow`, AST layering), SHA-256 audit trails, and human-in-the-loop gates for destructive mutations.
- **Local-first by default:** Loopback-bound services, offline-capable caches, and zero telemetry or consumer OAuth proxying.

## Recent Releases

<!-- recent_releases starts -->
- [**write-hub `v9.1.0`**](https://github.com/mortal7520/write-hub/releases/tag/v9.1.0) — Per-Scene Studio Isolation & Deterministic Truth Gates *(2026-12-16)*
- [**collab-hub `v11.0.0`**](https://github.com/mortal7520/collab-hub/releases/tag/v11.0.0) — Modular Control Plane & OS Sandbox *(2026-12-07)*
- [**web-search-crawl `v4.2.0`**](https://github.com/mortal7520/web-search-crawl/releases/tag/v4.2.0) — 6-Layer Strict DAG & Security Hardening *(2026-12-07)*
<!-- recent_releases ends -->
