---
access_model:
  confidence: high
  label: Paid plans · Self-serve signup · Free trial
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - sandbox
  - '{''url'': ''https://serpwow.com/'', ''status'': 301, ''note'': ''declared website redirects to https://trajectdata.com/serp/serp-wow-api/ — a different registrable domain (serpwow.com -> trajectdata.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SerpWow Agentic Access
  operation_count: 6
  slug: serpwow-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: 'The SerpWow platform — a real-time SERP API covering Google, Bing, Yahoo, Baidu, Yandex, Naver, Amazon and eBay, plus a Batches API for scheduled bulk collection, a free Locations API, a Destinations '
  name: SerpWow
  slug: serpwow
- baseURL: https://api.serpwow.com/live
  baseurl_source: declared
  description: The real-time Search API from SerpWow — GET /search, /places, /shopping, /news, /product and /place_reviews against https://api.serpwow.com/live, authenticated with an api_key query parameter and mete
  name: SerpWow Search API
  phrasing_intents:
  - id: search
    intent: Get search results for a query
    question: How do I get Google search results for a keyword?
  - id: places
    intent: Get Google Maps results for a location
    question: How do I find businesses near a location?
  - id: shopping
    intent: Get Google Shopping results for a product
    question: How do I get shopping results for a product?
  - id: news
    intent: Get Google News results for a search term
    question: How do I get news results for a topic?
  - id: product
    intent: Get Google product results for a product ID
    question: How do I get product details for a specific product ID?
  - id: placeReviews
    intent: Get Google reviews for a place
    question: How do I get reviews for a business on Google Maps?
  phrasing_ops: 6
  slug: serpwow-search-api
artifact_total: 16
asyncapis:
- description: ''
  name: Serpwow Batches Webhooks
  slug: serpwow-batches-webhooks
collections:
- collection_type: open
  name: SerpWow Search API
  slug: open-serpwow-search-api
- collection_type: open
  name: SerpWow API
  slug: open-serpwow
common:
- group: commercial
  href: https://artifacts.apis.io/serpwow/finops/serpwow-finops.yml
  title: ''
  type: FinOps
  url: finops/serpwow-finops.yml
- group: company
  title: ''
  type: Website
  url: https://serpwow.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.trajectdata.com/serpwow
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trajectdata.com/serpwow/search-api/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trajectdata.com/serpwow/search-api/searches/common
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trajectdata.com/serpwow/search-api/getting-started/send-requests
- group: operate
  title: ''
  type: Support
  url: https://trajectdata.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://trajectdata.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://trajectdata.com/serp/serp-wow-api/
- group: start
  title: ''
  type: SignUp
  url: https://app.serpwow.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trajectdata.com/traject-data-terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trajectdata.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://trajectdata.com/gdpr/
- group: operate
  title: ''
  type: StatusPage
  url: https://serpwow.statuspage.io/
- group: operate
  href: https://artifacts.apis.io/serpwow/changelog/serpwow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/serpwow-changelog.yml
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/cyfebytraject/traject-data-apis/collection/5cd4b562-7a19-47be-ad54-c0e7d38e6579/serpwow-api
- group: agent
  href: https://artifacts.apis.io/serpwow/agentic-access/serpwow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/serpwow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/serpwow/security/serpwow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serpwow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/serpwow/authentication/serpwow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/serpwow-authentication.yml
- group: build
  href: https://artifacts.apis.io/serpwow/packages/serpwow-packages.yml
  title: ''
  type: Packages
  url: packages/serpwow-packages.yml
- group: build
  href: https://artifacts.apis.io/serpwow/packages/serpwow-packages.yml
  title: ''
  type: SDKs
  url: packages/serpwow-packages.yml
- group: agent
  href: https://artifacts.apis.io/serpwow/llms/serpwow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/serpwow-llms.txt
- group: agent
  href: https://artifacts.apis.io/serpwow/mcp/serpwow-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/serpwow-mcp.yml
- group: design
  href: https://artifacts.apis.io/serpwow/conventions/serpwow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/serpwow-conventions.yml
- group: design
  href: https://artifacts.apis.io/serpwow/errors/serpwow-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/serpwow-error-codes.yml
- group: design
  href: https://artifacts.apis.io/serpwow/lifecycle/serpwow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/serpwow-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/serpwow/conformance/serpwow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/serpwow-conformance.yml
- group: start
  href: https://artifacts.apis.io/serpwow/sandbox/serpwow-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/serpwow-sandbox.yml
- group: design
  href: https://artifacts.apis.io/serpwow/data-model/serpwow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/serpwow-data-model.yml
- group: design
  href: https://artifacts.apis.io/serpwow/asyncapi/serpwow-batches-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/serpwow-batches-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/serpwow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/serpwow/plans/serpwow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/serpwow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/serpwow/rate-limits/serpwow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/serpwow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/serpwow/terms/serpwow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/serpwow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/serpwow/privacy/serpwow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/serpwow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/serpwow/compliance/serpwow-compliance.yml
  title: ''
  type: Attestations
  url: compliance/serpwow-compliance.yml
- group: other
  href: https://artifacts.apis.io/serpwow/eligibility/serpwow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/serpwow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/serpwow/ai-preferences/serpwow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/serpwow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/serpwow/data-license/serpwow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/serpwow-data-license.yml
created: '2025-01-07'
description: SerpWow is a real-time SERP (search engine results page) API from Traject Data. A single GET request to https://api.serpwow.com/live returns clean, structured JSON, HTML or CSV results from Google, Bing, Yahoo, Baidu, Yandex, Naver, Amazon or eBay, with fine-grained control over location (down to ZIP/postal code), device (desktop, tablet, mobile), language, country and result type — organic search, Maps places and reviews, Shopping, Product, News, Images, Videos, Scholar, Trends, Autocomplete, Reverse Image and Google AI Overviews. Alongside the real-time Search API, SerpWow ships a Batches API for scheduling up to 15,000 searches at a time with webhook or object-storage delivery, a free Locations API, a Destinations API that pushes result sets to S3, Google Cloud Storage, Azure Blob or any S3-compatible store, an Error Logs API, and an Account API for credit and platform-status telemetry. Billing is metered in credits with published per-tier overage rates, and requests that
  do not return HTTP 200 are not charged.
finops:
- has_sources: true
  method: derived
  name: SerpWow Finops
  primary_unit: credits
  service_category: ''
  slug: serpwow-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/serpwow.png
layout: provider
modified: '2026-08-27'
name: SerpWow
nav: Providers
network: true
overview: 'SerpWow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Search API, and 1 more. Tagged areas include Search, SERP, Web Data, Web Scraping, and SEO.


  The SerpWow catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  SerpWow''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 32 more developer resources.'
plans:
- name: SerpWow Plans Pricing
  plan_count: 5
  slug: serpwow-plans-pricing
- name: SerpWow Price Estimates
  plan_count: 0
  slug: serpwow-price-estimates
random_paper: 31
rate_limits:
- limit_count: 6
  name: SerpWow Rate Limits
  slug: serpwow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: SerpWow API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: serpwow-rules
score:
  band: strong
  composite: 63.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 61.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.03
  coverage:
    artifact_dirs: 39
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 50.3
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 64.3
  previous_composite: 63.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/serpwow/serpwow-2026-06-20T193727.png
security:
- kind: authentication
  name: SerpWow Authentication
  slug: serpwow-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SerpWow Domain Security
  slug: serpwow-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: serpwow-local-and-place-research
  slug: serpwow-local-and-place-research
  url: https://artifacts.apis.io/serpwow/skills/serpwow-local-and-place-research.md
- name: serpwow-product-and-shopping-data
  slug: serpwow-product-and-shopping-data
  url: https://artifacts.apis.io/serpwow/skills/serpwow-product-and-shopping-data.md
- name: serpwow-serp-monitoring
  slug: serpwow-serp-monitoring
  url: https://artifacts.apis.io/serpwow/skills/serpwow-serp-monitoring.md
slug: serpwow
tags:
- Search
- SERP
- Web Data
- Web Scraping
- SEO
- Search Engines
- Google
- E-Commerce
- Market Intelligence
- Data Extraction
website: https://serpwow.com/
---
