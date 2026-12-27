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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: compsniper-com Agentic Access
  operation_count: 28
  slug: compsniper-com-agentic-access
  summary_line: 28 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.compsniper.com
  baseurl_source: declared
  description: The Account API from compsniper-com — 1 operation(s) for account.
  name: compsniper-com Account API
  phrasing_intents:
  - id: getAccountUsage
    intent: Check quota and credit usage
    question: How many requests have I used this billing period?
  phrasing_ops: 1
  slug: compsniper-com-account-api
- baseURL: https://api.compsniper.com
  baseurl_source: declared
  description: The Best Offer Prices API from compsniper-com — 1 operation(s) for best offer prices.
  name: compsniper-com Best Offer Prices API
  phrasing_intents:
  - id: getBestOfferPrices
    intent: Look up saved Best Offer prices
    question: What did a buyer actually pay for a vintage watch on eBay?
  phrasing_ops: 1
  slug: compsniper-com-best-offer-prices-api
- baseURL: https://api.compsniper.com
  baseurl_source: declared
  description: The Bulk Search API from compsniper-com — 2 operation(s) for bulk search.
  name: compsniper-com Bulk Search API
  phrasing_intents:
  - id: bulkSearch
    intent: Stream bulk keyword searches
    question: How do I search eBay, Poshmark and Mercari for many keywords at once?
  - id: downloadBulkSearchCsv
    intent: Download bulk search results as CSV
    question: Can I download all bulk search results in one CSV?
  phrasing_ops: 2
  slug: compsniper-com-bulk-search-api
- baseURL: https://api.compsniper.com
  baseurl_source: declared
  description: The Cards API from compsniper-com — 2 operation(s) for cards.
  name: compsniper-com Cards API
  phrasing_intents:
  - id: submitCardBatch
    intent: Submit a batch of cards for comps
    question: How do I get market comps for a batch of sports cards in one request?
  - id: getCardBatch
    intent: Check a card batch's progress
    question: Has my card batch finished processing yet?
  - id: cancelCardBatch
    intent: Cancel a card batch
    question: Can I cancel a card batch that is still queued or running?
  phrasing_ops: 3
  slug: compsniper-com-cards-api
- baseURL: https://api.compsniper.com
  baseurl_source: declared
  description: The Depop API from compsniper-com — 1 operation(s) for depop.
  name: compsniper-com Depop API
  phrasing_intents:
  - id: getV1DepopListings
    intent: Search active Depop listings
    question: What is the current asking price of a Depop item?
  phrasing_ops: 1
  slug: compsniper-com-depop-api
- baseURL: https://api.compsniper.com
  baseurl_source: declared
  description: The Grailed API from compsniper-com — 2 operation(s) for grailed.
  name: compsniper-com Grailed API
  phrasing_intents:
  - id: getV1GrailedSold
    intent: Search Grailed sold listings
    question: What did a Grailed item sell for, including shipping?
  - id: getV1GrailedListings
    intent: List current Grailed listings
    question: What is the current asking price on Grailed for an item?
  phrasing_ops: 2
  slug: compsniper-com-grailed-api
- baseURL: https://api.compsniper.com
  baseurl_source: declared
  description: The Mercari API from compsniper-com — 1 operation(s) for mercari.
  name: compsniper-com Mercari API
  phrasing_intents:
  - id: searchMercariListings
    intent: Search Mercari sold or active listings
    question: What is the cheapest sold price for a specific item on Mercari?
  phrasing_ops: 1
  slug: compsniper-com-mercari-api
- baseURL: https://api.compsniper.com
  baseurl_source: declared
  description: The Poshmark API from compsniper-com — 1 operation(s) for poshmark.
  name: compsniper-com Poshmark API
  phrasing_intents:
  - id: searchPoshmarkSold
    intent: Scrape Poshmark sold listings
    question: What has sold on Poshmark for a given item?
  phrasing_ops: 1
  slug: compsniper-com-poshmark-api
- baseURL: https://api.compsniper.com
  baseurl_source: declared
  description: The PSA API from compsniper-com — 4 operation(s) for psa.
  name: compsniper-com PSA API
  phrasing_intents:
  - id: searchPsaCards
    intent: Find a PSA graded card
    question: What is the PSA serial number of a graded card?
  - id: getPsaCard
    intent: Get prices and population for a PSA card
    question: What are the sold prices and gem rate for a PSA graded card?
  - id: listPsaSets
    intent: List PSA sets for a game
    question: Which PSA sets exist for a given game?
  - id: getPsaSetPopulation
    intent: Get population of every card in a PSA set
    question: How many PSA cards of each grade exist in a set?
  phrasing_ops: 4
  slug: compsniper-com-psa-api
- baseURL: https://api.compsniper.com
  baseurl_source: declared
  description: The Scrape API from compsniper-com — 6 operation(s) for scrape.
  name: compsniper-com Scrape API
  phrasing_intents:
  - id: searchSoldListings
    intent: Search eBay sold and active listings
    question: How do I find completed sales of a product on eBay?
  - id: browseSoldListingsByCategory
    intent: Browse eBay sold listings in a category
    question: Can I get completed eBay sales for a category without a keyword?
  - id: startMaxSearch
    intent: Start an asynchronous eBay Max Mode search
    question: How do I scrape up to 100 eBay pages in the background?
  - id: getMaxSearchResults
    intent: Poll or download Max Mode search results
    question: Has my Max Mode eBay search finished?
  - id: cancelMaxSearch
    intent: Cancel a Max Mode eBay search
    question: Can I cancel an eBay Max Mode search that's still running?
  - id: downloadMaxSearchCsv
    intent: Download a Max Mode eBay search CSV
    question: How do I download the CSV of a Max Mode eBay search?
  phrasing_ops: 6
  slug: compsniper-com-scrape-api
- baseURL: https://api.compsniper.com
  baseurl_source: declared
  description: The Shipping Rates API from compsniper-com — 2 operation(s) for shipping rates.
  name: compsniper-com Shipping Rates API
  phrasing_intents:
  - id: getShippingRates
    intent: Get US shipping-rate estimates
    question: How much will it cost to ship a package from one US ZIP to another?
  - id: getShippingRateUsage
    intent: Check Shipping Rates usage
    question: How many shipping-rate requests has my account used?
  phrasing_ops: 2
  slug: compsniper-com-shipping-rates-api
- baseURL: https://api.compsniper.com
  baseurl_source: declared
  description: The Sold history API from compsniper-com — 1 operation(s) for sold history.
  name: compsniper-com Sold history API
  phrasing_intents:
  - id: getV1ResearchSold
    intent: Search eBay sold history
    question: How do I find sold listings for a keyword over a date range?
  phrasing_ops: 1
  slug: compsniper-com-sold-history-api
- baseURL: https://api.compsniper.com
  baseurl_source: declared
  description: The Summary API from compsniper-com — 1 operation(s) for summary.
  name: compsniper-com Summary API
  phrasing_intents:
  - id: getPriceSummary
    intent: Get a sold-price summary without listing rows
    question: What is the lowest sold price for a vintage watch on eBay?
  phrasing_ops: 1
  slug: compsniper-com-summary-api
- baseURL: https://api.compsniper.com
  baseurl_source: declared
  description: The TCGplayer API from compsniper-com — 2 operation(s) for tcgplayer.
  name: compsniper-com TC Gplayer API
  phrasing_intents:
  - id: getV1TcgplayerSold
    intent: Get TCGplayer completed sales history
    question: What did a Magic card sell for on TCGplayer over the last year?
  - id: getV1TcgplayerListings
    intent: List TCGplayer active listings
    question: What are the current TCGplayer listings for a card, with prices and shipping?
  phrasing_ops: 2
  slug: compsniper-com-tcgplayer-api
artifact_total: 34
common:
- group: other
  href: https://artifacts.apis.io/compsniper-com/capabilities/compsniper-com-capability-edges.yml
  title: compsniper-com Business Capability Map
  type: CapabilityMap
  url: capabilities/compsniper-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/compsniper-com/well-known/compsniper-com-apify-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/compsniper-com-apify-security.txt
- group: agent
  href: https://artifacts.apis.io/compsniper-com/agentic-access/compsniper-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/compsniper-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/compsniper-com/rate-limits/compsniper-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/compsniper-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/compsniper-com/plans/compsniper-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/compsniper-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/compsniper-com/rules/compsniper-com-rules.yml
  title: ''
  type: Spectral
  url: rules/compsniper-com-rules.yml
- group: design
  href: https://artifacts.apis.io/compsniper-com/json-ld/compsniper-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/compsniper-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/compsniper-com/vocabulary/compsniper-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/compsniper-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/compsniper-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/compsniper-com/data-model/compsniper-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/compsniper-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/compsniper-com/changelog/compsniper-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/compsniper-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/compsniper-com/conventions/compsniper-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/compsniper-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/compsniper-com/conventions/compsniper-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/compsniper-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/compsniper-com/authentication/compsniper-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/compsniper-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/compsniper-com/scopes/compsniper-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/compsniper-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/compsniper-com/lifecycle/compsniper-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/compsniper-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/compsniper-com/errors/compsniper-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/compsniper-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/compsniper-com/conformance/compsniper-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/compsniper-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/compsniper-com/llms/compsniper-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/compsniper-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/compsniper-com/mcp/compsniper-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/compsniper-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/compsniper-com/well-known/compsniper-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/compsniper-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/compsniper-com/hosts/compsniper-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/compsniper-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/compsniper-com/vendors/compsniper-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/compsniper-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/compsniper-com/packages/compsniper-com-packages.yml
  title: ''
  type: SDKs
  url: packages/compsniper-com-packages.yml
- group: build
  href: https://artifacts.apis.io/compsniper-com/packages/compsniper-com-packages.yml
  title: ''
  type: Packages
  url: packages/compsniper-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.compsniper.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://compsniper.com/changelog
- group: auth
  href: https://artifacts.apis.io/compsniper-com/security/compsniper-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compsniper-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://compsniper.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://compsniper.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://compsniper.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://compsniper.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://compsniper.com/docs
- group: operate
  title: ''
  type: Support
  url: https://compsniper.com/support
- group: company
  title: ''
  type: Blog
  url: https://compsniper.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CompSniper
- group: commercial
  title: ''
  type: Pricing
  url: https://compsniper.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://compsniper.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://compsniper.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://compsniper.com/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/compsniper/api/compsniper-ebay-sold-listings
- group: commercial
  href: https://artifacts.apis.io/compsniper-com/terms/compsniper-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/compsniper-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/compsniper-com/privacy/compsniper-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/compsniper-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/compsniper-com/eligibility/compsniper-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/compsniper-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/compsniper-com/data-license/compsniper-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/compsniper-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/compsniper/ebay-sold-listings-mcp-server
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://compsniper.com/.well-known/skills/index.json
created: '2026-10-30'
description: CompSniper provides a unified API that aggregates completed eBay sales data along with listings from TCGplayer, PSA, Grailed, Poshmark, Mercari, and Depop. Developers can retrieve up to 240 sold listings per request, either raw or AI‑cleaned, enabling price analysis, market research, and valuation of collectibles. The service offers a free tier of 100 requests without requiring a credit card, and paid plans for higher volume.
finops:
- has_sources: true
  method: derived
  name: compsniper-com Finops
  primary_unit: ''
  service_category: ''
  slug: compsniper-com-finops
  template: true
image: https://compsniper.com/mcp-logo.png
json_schemas:
- name: AccountUsageResponse
  property_count: 12
  slug: compsniper-com-account-usage-response
- name: BulkSearchRequest
  property_count: 2
  slug: compsniper-com-bulk-search-request
- name: CardBatchJob
  property_count: 10
  slug: compsniper-com-card-batch-job
- name: MaxJob
  property_count: 24
  slug: compsniper-com-max-job
- name: MaxSearchRequest
  property_count: 15
  slug: compsniper-com-max-search-request
- name: PriceSummary
  property_count: 9
  slug: compsniper-com-price-summary
- name: ShippingRateRequest
  property_count: 5
  slug: compsniper-com-shipping-rate-request
- name: ShippingRateResponse
  property_count: 10
  slug: compsniper-com-shipping-rate-response
- name: SummaryResponse
  property_count: 7
  slug: compsniper-com-summary-response
jsonld:
- class_count: 28
  name: Compsniper Com Context
  property_count: 160
  slug: compsniper-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.compsniper.com.
  name: compsniper-com MCP Server
  slug: compsniper-com-mcp-yml
modified: '2026-10-30'
name: compsniper-com
nav: Providers
network: true
overview: 'compsniper-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Best Offer Prices API, Bulk Search API, and 11 more. Tagged areas include Company, Marketplace, E-Commerce, Data, and Collectibles.


  The compsniper-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  compsniper-com''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 40 more developer resources.'
plans:
- name: compsniper-com Plans Pricing
  plan_count: 5
  slug: compsniper-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: compsniper-com Rate Limits
  slug: compsniper-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: compsniper-com API Rules
  rule_count: 64
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 9
  slug: compsniper-com-rules
scopes:
- name: compsniper-com Scopes
  scope_count: 4
  slug: compsniper-com-scopes
  summary_line: 4 scopes
score:
  band: exemplar
  composite: 71.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.2
  coverage:
    artifact_dirs: 42
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 71.0
    developer_ergonomics: 71.4
    discoverability: 85.0
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/compsniper-com/compsniper-com-2026-11-03T125022.png
security:
- kind: authentication
  name: compsniper-com Authentication
  slug: compsniper-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: compsniper-com Domain Security
  slug: compsniper-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: compsniper-core
  slug: compsniper-com-core
  url: https://artifacts.apis.io/compsniper-com/skills/compsniper-com-core.md
slug: compsniper-com
tags:
- Company
- Marketplace
- E-Commerce
- Data
- Collectibles
website: https://compsniper.com/
---
