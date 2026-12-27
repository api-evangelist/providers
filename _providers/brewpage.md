---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 1
  name: BrewPage Agentic Access
  operation_count: 46
  slug: brewpage-agentic-access
  summary_line: 46 operations · 18 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://brewpage.app
  baseurl_source: spec
  conformant_ops: 0
  description: File hosting up to 5 MB per file, 1000 files per namespace
  name: BrewPage Files API
  slug: brewpage-files-api
- baseURL: https://brewpage.app
  baseurl_source: spec
  conformant_ops: 1
  description: Browse public content from the 'public' namespace without password protection
  name: BrewPage Gallery API
  slug: brewpage-gallery-api
- baseURL: https://brewpage.app
  baseurl_source: spec
  description: HTML page hosting with markdown support
  name: BrewPage HTML API
  slug: brewpage-html-api
- baseURL: https://brewpage.app
  baseurl_source: spec
  conformant_ops: 0
  description: JSON document store with up to 10,000 docs per collection
  name: BrewPage JSON API
  slug: brewpage-json-api
- baseURL: https://brewpage.app
  baseurl_source: spec
  conformant_ops: 0
  description: Key-Value store with up to 1000 keys per namespace
  name: BrewPage KV API
  slug: brewpage-kv-api
- baseURL: https://brewpage.app
  baseurl_source: spec
  conformant_ops: 1
  description: Fresh, collision-free namespace suggestions
  name: BrewPage Namespace API
  slug: brewpage-namespace-api
- baseURL: https://brewpage.app
  baseurl_source: spec
  description: Lightweight owner-token probe; never increments views or returns content
  name: BrewPage Owner Check API
  slug: brewpage-owner-check-api
- baseURL: https://brewpage.app
  baseurl_source: spec
  description: OpenGraph metadata for social bots
  name: BrewPage Preview API
  slug: brewpage-preview-api
- baseURL: https://brewpage.app
  baseurl_source: spec
  description: Abuse reports for hosted content
  name: BrewPage Reports API
  slug: brewpage-reports-api
- baseURL: https://brewpage.app
  baseurl_source: spec
  description: Search engine optimization endpoints
  name: BrewPage SEO API
  slug: brewpage-seo-api
- baseURL: https://brewpage.app
  baseurl_source: spec
  description: Short URL resolver for sharing
  name: BrewPage Short Links API
  slug: brewpage-short-links-api
- baseURL: https://brewpage.app
  baseurl_source: spec
  description: Multi-file HTML site hosting via ZIP or folder upload
  name: BrewPage Sites API
  slug: brewpage-sites-api
- baseURL: https://brewpage.app
  baseurl_source: spec
  conformant_ops: 1
  description: Platform-wide usage statistics
  name: BrewPage Stats API
  slug: brewpage-stats-api
- baseURL: https://brewpage.app
  baseurl_source: spec
  description: Owner-only publication delivery settings
  name: BrewPage Hosting Management API
  slug: brewpage-hosting-management-api
- baseURL: https://brewpage.app
  baseurl_source: spec
  conformant_ops: 1
  description: Mints a fresh owner token client-side; stateless, persists nothing
  name: BrewPage Owner Token API
  slug: brewpage-owner-token-api
artifact_total: 82
collections:
- collection_type: open
  name: BrewPage Files API
  slug: open-brewpage-files-api
- collection_type: open
  name: BrewPage Files Gallery API
  slug: open-brewpage-gallery-api
- collection_type: open
  name: BrewPage Files HTML API
  slug: open-brewpage-html-api
- collection_type: open
  name: BrewPage Files JSON API
  slug: open-brewpage-json-api
- collection_type: open
  name: BrewPage Files KV API
  slug: open-brewpage-kv-api
- collection_type: open
  name: BrewPage Files Namespace API
  slug: open-brewpage-namespace-api
- collection_type: open
  name: BrewPage Files Owner Check API
  slug: open-brewpage-owner-check-api
- collection_type: open
  name: BrewPage Files Reports API
  slug: open-brewpage-reports-api
- collection_type: open
  name: BrewPage Files SEO API
  slug: open-brewpage-seo-api
- collection_type: open
  name: BrewPage Files Short Links API
  slug: open-brewpage-short-links-api
- collection_type: open
  name: BrewPage Files Sites API
  slug: open-brewpage-sites-api
- collection_type: open
  name: BrewPage Files Stats API
  slug: open-brewpage-stats-api
- collection_type: open
  name: BrewPage API
  slug: open-brewpage
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/brewpage/overview
- group: company
  title: ''
  type: Website
  url: https://www.brewpage.app/
- group: agent
  href: https://artifacts.apis.io/brewpage/agentic-access/brewpage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brewpage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/brewpage/security/brewpage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brewpage-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://brewpage.app/api
- group: docs
  title: ''
  type: APIReference
  url: https://kochetkov-ma.github.io/brewpage-openapi/
- group: start
  title: ''
  type: Portal
  url: https://brewpage.app/
- group: start
  title: ''
  type: GettingStarted
  url: https://brewpage.app/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://brewpage.app/llms.txt
- group: auth
  title: ''
  type: Authentication
  url: https://brewpage.app/llms-full.txt
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/brewpage-mcp
- group: commercial
  href: https://artifacts.apis.io/brewpage/plans/brewpage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brewpage-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/brewpage/rate-limits/brewpage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brewpage-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brewpage/finops/brewpage-finops.yml
  title: ''
  type: FinOps
  url: finops/brewpage-finops.yml
- group: design
  href: https://artifacts.apis.io/brewpage/rules/brewpage-rules.yml
  title: ''
  type: SpectralRules
  url: rules/brewpage-rules.yml
- group: design
  href: https://artifacts.apis.io/brewpage/vocabulary/brewpage-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/brewpage-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/brewpage/json-ld/brewpage-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/brewpage-context.jsonld
created: '2026-05-16'
description: 'BrewPage is a free, no-registration instant hosting service for HTML pages, Markdown documents, AI-agent artifacts, files, and multi-file static sites. It also offers a namespaced key-value store and a JSON document store. The REST API returns short, shareable HTTPS links (https://brewpage.app/{ns}/{id}) and an owner token used to update or delete content in place. BrewPage is designed to be AI-agent friendly: it provides an MCP server (brewpage-mcp), a Claude Code skill (brewdoc:publish), and a llms.txt manifest, and it requires a self-identifying User-Agent header on every request.'
examples:
- key_count: 2
  name: BrewPage Create Html Example
  slug: brewpage-create-html-example
- key_count: 2
  name: BrewPage Create Markdown Example
  slug: brewpage-create-markdown-example
- key_count: 2
  name: BrewPage Upload File Example
  slug: brewpage-upload-file-example
- key_count: 2
  name: BrewPage Upload Site Example
  slug: brewpage-upload-site-example
- key_count: 2
  name: BrewPage Upsert Kv Example
  slug: brewpage-upsert-kv-example
features:
- description: POST raw HTML or a JSON body to /api/html and receive a 10-char short URL at /{ns}/{id} with no signup.
  name: Instant HTML Hosting
- description: Pass `format=markdown` to publish Markdown that BrewPage renders to styled HTML at view time.
  name: Markdown Rendering
- description: Upload a ZIP archive or files+paths multipart to /api/sites; entry point auto-detected (index.html preferred); 20 MB / 200 files / 5 MB each.
  name: Multi-File Site Hosting
- description: Upload binary or text files via /api/files (5 MB max). Images, PDFs, video, and audio display inline; ?dl=1 forces download.
  name: File Hosting
- description: 1000-key namespaced KV stores via /api/kv with per-key PUT/GET/DELETE and per-store enumeration.
  name: Key-Value Store
- description: 10,000-document collections via /api/json with PUT-in-place semantics on stable short URLs.
  name: JSON Document Store
- description: PUT to /api/html, /api/json, and /api/kv replaces content while keeping the short URL — agents can iterate without breaking shared links.
  name: Update In Place
- description: Save the `ownerToken` returned at creation and reuse it via `X-Owner-Token` to group resources under one owner and scope list endpoints.
  name: Owner Token Grouping
- description: Set `X-Password` (min 4 chars) at creation to require the same header (or `?p=...`) for reads; passworded items are excluded from the gallery and sitemap.
  name: Password Protection
- description: GET /api/gallery surfaces content posted to the default `public` namespace without a password — searchable, social-bot friendly, OG-image generated.
  name: Public Gallery
- description: Per-content 1200×630 PNG at /preview/{ns}/{id}.png plus an /preview-html stub for social media unfurlers.
  name: OpenGraph Preview Images
- description: GET /{ns}/{id} returns the hosted content; GET /{ns}/{id}/{sub} resolves sub-paths inside multi-file sites.
  name: Short Link Resolver
- description: A byte-identical POST /api/html to `public/` within 24h returns the existing id (X-Existing-Resource header set) so retries do not duplicate gallery entries.
  name: Idempotent Owner Re-POST
- description: POST /api/reports lets readers report inappropriate or harmful content for moderation.
  name: Abuse Reports
- description: GET /api/namespace/random returns a fresh, collision-free kebab-case namespace suggestion.
  name: Random Namespace Suggestion
- description: GET /api/stats exposes platform-wide usage statistics; GET /api/sitemap.xml exposes a dynamic sitemap of public content.
  name: Platform Stats
- description: llms.txt and llms-full.txt manifests, an MCP server, a Claude Code skill, and required identifying User-Agent headers make BrewPage first-class for autonomous agents.
  name: AI-Agent Friendly
finops:
- has_sources: true
  method: generated
  name: BrewPage Finops
  primary_unit: ''
  service_category: Web Hosting and Storage
  slug: brewpage-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brewpage.png
integrations:
- description: Official MCP server `brewpage-mcp` exposes BrewPage to any LLM/agent (Claude, Codex, Gemini, Cursor) via the Model Context Protocol.
  name: Model Context Protocol (MCP)
- description: Claude Code skill `brewdoc:publish` lets users publish from inside Claude Code via a slash command (claude-brewcode marketplace).
  name: Claude Code
- description: BrewPage submits public content to IndexNow for search engine discovery; PUT-based republish is recommended to preserve quota.
  name: IndexNow
- description: Every short URL exposes `/preview/{ns}/{id}.png` (1200×630) and a `/preview-html/{ns}/{id}` OG stub for link unfurling.
  name: OpenGraph / Social Bots
- description: Client-side syntax highlighting for known code/data file previews (JSON, XML, SVG, HTML, CSS, JS, TS, YAML, TOML, Markdown).
  name: Prism.js
- description: BrewPage publishes a /llms.txt and /llms-full.txt manifest for LLM-friendly discovery of the API surface.
  name: llms.txt
json_schemas:
- name: BrewPage File
  property_count: 13
  slug: brewpage-file
- name: BrewPage HTML Page
  property_count: 14
  slug: brewpage-html-page
- name: BrewPage JSON Document
  property_count: 10
  slug: brewpage-json-document
- name: BrewPage KV Store
  property_count: 9
  slug: brewpage-kv-store
- name: BrewPage Multi-File Site
  property_count: 12
  slug: brewpage-site
json_structures:
- name: BrewPage Html Page Structure
  property_count: 0
  slug: brewpage-html-page-structure
- name: BrewPage Kv Store Structure
  property_count: 0
  slug: brewpage-kv-store-structure
jsonld:
- class_count: 21
  name: Brewpage Context
  property_count: 9
  slug: brewpage-context
layout: provider
modified: '2026-05-19'
name: BrewPage
nav: Providers
network: true
overview: 'BrewPage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Files API, Gallery API, HTML API, and 12 more. Tagged areas include Hosting, Markdown, HTML, AI Artifacts, and File Hosting.


  The BrewPage catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  BrewPage''s developer surface includes documentation, API reference, developer portal, getting-started guide, authentication, and 12 more developer resources.'
plans:
- name: BrewPage Plans Pricing
  plan_count: 1
  slug: brewpage-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 11
  name: BrewPage Rate Limits
  slug: brewpage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: BrewPage — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: brewpage-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: BrewPage API Rules
  rule_count: 21
  severity_counts:
    error: 4
    hint: 0
    info: 3
    warn: 14
  slug: brewpage-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 43.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.95
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 82.5
    developer_ergonomics: 57.0
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 45.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/brewpage/brewpage-2026-06-20T173653.png
security:
- kind: domain-security
  name: BrewPage Domain Security
  slug: brewpage-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: brewpage
solutions:
- description: Free HTML/Markdown publishing with short URL, OG images, and password gating.
  name: Hosted Web Page
- description: 5 MB files and 20 MB multi-file sites with TTL up to 30 days.
  name: Hosted Files And Sites
- description: KV stores (1000 keys) and JSON collections (10,000 docs) for stateful agent workflows.
  name: Agent State And Documents
- description: MCP server, Claude Code skill, llms.txt manifests, and identifying User-Agent contract.
  name: AI-Agent Integration
tags:
- Hosting
- Markdown
- HTML
- AI Artifacts
- File Hosting
- Developer Tools
use_cases:
- description: Drop a Markdown report, generated HTML page, or JSON artifact and share a short URL with a teammate or end user.
  name: Share AI-Agent Output
- description: Use PUT to refine content at the same short URL across multiple agent iterations without breaking previously shared links.
  name: Iterate On A Stable Link
- description: Upload a ZIP of a static site (docs, demo, status page) and get a 30-day-max hosted URL with relative links between files.
  name: Stand Up A One-Off Microsite
- description: Send a PDF, image, or archive (≤5 MB) to a recipient who shouldn't need to sign up — URL expires automatically.
  name: Ephemeral File Drop
- description: Use /api/kv as a free, server-side scratchpad for feature flags, session state, or memoized tool outputs (≤1000 keys per store).
  name: Scratch KV Storage For Agents
- description: Post to the default `public` namespace and let the gallery + sitemap + OG image expose your content to search engines and social.
  name: Public Knowledge Drop
- description: Apply X-Password to a hosted page or file for lightweight access control without user accounts.
  name: Password-Gated Share
website: https://www.brewpage.app/
---
