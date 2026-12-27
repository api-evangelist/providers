---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: tcgdata-dev Agentic Access
  operation_count: 17
  slug: tcgdata-dev-agentic-access
  summary_line: 17 operations · 1 acting
api_count: 1
apis:
- baseURL: https://tcgdata-api.ottenniels1999.workers.dev
  baseurl_source: declared
  description: The Account API from tcgdata-dev, for account.
  name: tcgdata-dev Account API
  phrasing_intents:
  - id: usage
    intent: Check shared request usage
    question: How many requests have I used this billing period across all my keys?
  phrasing_ops: 1
  slug: tcgdata-dev-account-api
- baseURL: https://tcgdata-api.ottenniels1999.workers.dev
  baseurl_source: declared
  description: The Cards API from tcgdata-dev, for cards.
  name: tcgdata-dev Cards API
  phrasing_intents:
  - id: search
    intent: Search priceable cards across games
    question: How do I find a Magic card by name across all six games?
  - id: detail
    intent: Get a priceable card's details
    question: What are the images and metadata for a single priceable card?
  phrasing_ops: 2
  slug: tcgdata-dev-cards-api
- baseURL: https://tcgdata-api.ottenniels1999.workers.dev
  baseurl_source: declared
  description: The Catalogue API from tcgdata-dev, for catalogue.
  name: tcgdata-dev Catalogue API
  phrasing_intents:
  - id: variant_search
    intent: Browse card metadata across all games
    question: How do I find a Pokémon card by name across all six catalogues?
  - id: variant_detail
    intent: Get card metadata by variant ID
    question: How do I look up one card's metadata when I have its tcg_ ID?
  phrasing_ops: 2
  slug: tcgdata-dev-catalogue-api
- baseURL: https://tcgdata-api.ottenniels1999.workers.dev
  baseurl_source: declared
  description: The History API from tcgdata-dev, for history.
  name: tcgdata-dev History API
  phrasing_intents:
  - id: variant_history
    intent: Read daily price history for a variant
    question: Can I get daily price history for a variant even when its current price is missing?
  - id: history
    intent: Get daily price history for a card
    question: How do I chart a card's price history over time?
  phrasing_ops: 2
  slug: tcgdata-dev-history-api
- baseURL: https://tcgdata-api.ottenniels1999.workers.dev
  baseurl_source: declared
  description: The Images API from tcgdata-dev, for images.
  name: tcgdata-dev Images API
  phrasing_intents:
  - id: image
    intent: Download a card artwork image
    question: How do I get the verified artwork for a Magic card?
  phrasing_ops: 1
  slug: tcgdata-dev-images-api
- baseURL: https://tcgdata-api.ottenniels1999.workers.dev
  baseurl_source: declared
  description: The Japanese catalogue API from tcgdata-dev, for japanese catalogue.
  name: tcgdata-dev Japanese catalogue API
  phrasing_intents:
  - id: catalog_search
    intent: Browse Japanese Pokémon cards
    question: Can I find Japanese Pokémon cards even when their prices are missing?
  - id: catalog_detail
    intent: Look up a Japanese catalogue card
    question: Can I see the source variants and pricing of a Japanese card?
  - id: catalog_sets
    intent: Browse Japanese Pokémon sets
    question: Which Japanese Pokémon sets are in the catalogue?
  phrasing_ops: 3
  slug: tcgdata-dev-japanese-catalogue-api
- baseURL: https://tcgdata-api.ottenniels1999.workers.dev
  baseurl_source: declared
  description: The Prices API from tcgdata-dev, for prices.
  name: tcgdata-dev Prices API
  phrasing_intents:
  - id: price
    intent: Get current prices for a card variant
    question: 'What are the current prices for a Magic: The Gathering card variant?'
  - id: batch
    intent: Batch prices across games
    question: Can I price up to 200 variants from several games in one request?
  phrasing_ops: 2
  slug: tcgdata-dev-prices-api
- baseURL: https://tcgdata-api.ottenniels1999.workers.dev
  baseurl_source: declared
  description: The Readable URLs API from tcgdata-dev, for readable urls.
  name: tcgdata-dev Readable URLs API
  phrasing_intents:
  - id: readable_search
    intent: Search a game's cards by name
    question: How do I find a Magic card by name in English?
  - id: readable_detail
    intent: Get a readable card's details
    question: What are the details of a Magic card by slug?
  - id: readable_price
    intent: Get a card's prices
    question: What are the current prices of a Yugioh card?
  - id: readable_history
    intent: Get a card's daily price history
    question: How has a One Piece card's price changed over the last 30 days?
  phrasing_ops: 4
  slug: tcgdata-dev-readable-urls-api
artifact_total: 30
common:
- group: commercial
  href: https://artifacts.apis.io/tcgdata-dev/plans/tcgdata-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tcgdata-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tcgdata-dev/rules/tcgdata-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/tcgdata-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/tcgdata-dev/json-ld/tcgdata-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tcgdata-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/tcgdata-dev/vocabulary/tcgdata-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tcgdata-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tcgdata-dev/data-model/tcgdata-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tcgdata-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/tcgdata-dev/conventions/tcgdata-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tcgdata-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/tcgdata-dev/conformance/tcgdata-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tcgdata-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tcgdata-dev/llms/tcgdata-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tcgdata-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/tcgdata-dev/mcp/tcgdata-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tcgdata-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/tcgdata-dev/hosts/tcgdata-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tcgdata-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/tcgdata-dev/vendors/tcgdata-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tcgdata-dev-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://tcgdata.dev/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://tcgdata.dev/changelog
- group: auth
  href: https://artifacts.apis.io/tcgdata-dev/security/tcgdata-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tcgdata-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tcgdata.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://tcgdata.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://tcgdata.dev/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://tcgdata.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://tcgdata.dev/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tcgdata.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tcgdata.dev/privacy
- group: start
  title: ''
  type: SignUp
  url: https://tcgdata.dev/signup
- group: start
  title: ''
  type: Login
  url: https://tcgdata.dev/login
- group: commercial
  href: https://artifacts.apis.io/tcgdata-dev/terms/tcgdata-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tcgdata-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tcgdata-dev/privacy/tcgdata-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tcgdata-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tcgdata-dev/eligibility/tcgdata-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tcgdata-dev-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tcgdata-dev/data-license/tcgdata-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tcgdata-dev-data-license.yml
created: '2026-10-31'
description: TCGData.dev provides a unified API for pricing and historical data of trading card games (TCGs) in Europe. It covers popular games such as Pokémon, Magic, Lorcana, One Piece, and Yu‑Gi‑Oh!, offering real‑time price lookups, trend analysis, and batch data retrieval. The service includes free tier access with 500 calls for 30 days and detailed documentation for developers to integrate pricing data into apps, marketplaces, and analytics platforms.
image: https://tcgdata.dev/icon-512.png
json_schemas:
- name: BatchResponse
  property_count: 2
  slug: tcgdata-dev-batch-response
- name: CatalogueCardList
  property_count: 2
  slug: tcgdata-dev-catalogue-card-list
- name: CatalogueSetList
  property_count: 2
  slug: tcgdata-dev-catalogue-set-list
- name: CatalogueVariantRecordList
  property_count: 2
  slug: tcgdata-dev-catalogue-variant-record-list
- name: GetV1CardsIdHistoryResponse
  property_count: 26
  slug: tcgdata-dev-get-v1-cards-id-history-response
- name: GetV1CardsIdPricesResponse
  property_count: 24
  slug: tcgdata-dev-get-v1-cards-id-prices-response
- name: GetV1CardsIdResponse
  property_count: 12
  slug: tcgdata-dev-get-v1-cards-id-response
- name: GetV1CatalogSetsResponse
  property_count: 6
  slug: tcgdata-dev-get-v1-catalog-sets-response
- name: GetV1UsageResponse
  property_count: 30
  slug: tcgdata-dev-get-v1-usage-response
- name: PostV1PricesBatchRequest
  property_count: 3
  slug: tcgdata-dev-post-v1-prices-batch-request
- name: ReadableCardList
  property_count: 2
  slug: tcgdata-dev-readable-card-list
- name: UsageResponse
  property_count: 2
  slug: tcgdata-dev-usage-response
jsonld:
- class_count: 16
  name: Tcgdata Dev Context
  property_count: 81
  slug: tcgdata-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at tcgdata.dev requiring an API key.
  name: tcgdata-dev MCP Server
  slug: tcgdata-dev-mcp-yml
modified: '2026-10-31'
name: tcgdata-dev
nav: Providers
network: true
overview: 'tcgdata-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Cards API, Catalogue API, and 5 more. Tagged areas include Company, Trading Cards, Pricing, and Europe.


  The tcgdata-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  tcgdata-dev''s developer surface includes changelog, documentation, API reference, pricing, engineering blog, signup flow, and 21 more developer resources.'
plans:
- name: tcgdata-dev Plans Pricing
  plan_count: 4
  slug: tcgdata-dev-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: tcgdata-dev Rate Limits
  slug: tcgdata-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: tcgdata-dev API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: tcgdata-dev-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.35
  coverage:
    artifact_dirs: 39
    catalog_earned: 68.8
    catalog_earned_first_party: 20.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 49.6
    developer_ergonomics: 18.6
    discoverability: 66.7
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 88.9
      derived: 1
      marker_coverage: 11.1
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tcgdata-dev/tcgdata-dev-2026-11-03T144342.png
security:
- kind: authentication
  name: tcgdata-dev Authentication
  slug: tcgdata-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: tcgdata-dev Domain Security
  slug: tcgdata-dev-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: list-games
  slug: tcgdata-dev-list-games
  url: https://artifacts.apis.io/tcgdata-dev/skills/tcgdata-dev-list-games.md
- name: search-cards
  slug: tcgdata-dev-search-cards
  url: https://artifacts.apis.io/tcgdata-dev/skills/tcgdata-dev-search-cards.md
slug: tcgdata-dev
tags:
- Company
- Trading Cards
- Pricing
- Europe
website: https://tcgdata.dev/
---
