---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: cspriceapi-com Agentic Access
  operation_count: 14
  slug: cspriceapi-com-agentic-access
  summary_line: 14 operations · 1 acting
api_count: 4
apis:
- baseURL: https://api.cspriceapi.com
  baseurl_source: declared
  description: 'Buy-order price data from supported marketplaces. **Plan: Pro** (included in Enterprise).'
  name: cspriceapi-com Buyorder Prices API
  phrasing_intents:
  - id: getYoupinBuyorders
    intent: Get YouPin buy-order prices for all skins
    question: What is the highest YouPin buy order for every tracked skin right now?
  - id: getYoupinFloatBuyorders
    intent: Get YouPin buy orders per float, phase or fade
    question: What is the highest YouPin buy order for a specific float range?
  - id: getBuffBuyorders
    intent: Get Buff163 buy-order prices
    question: What are the current buy-order prices on Buff163?
  - id: getBuffFloatBuyorders
    intent: Get Buff163 buy orders per float or fade range
    question: What is the highest Buff163 buy order for a specific float range?
  phrasing_ops: 4
  slug: cspriceapi-com-buyorder-prices-api
- baseURL: https://api.cspriceapi.com
  baseurl_source: declared
  description: 'Float-range filtered listing prices (buckets such as `0.00-0.07`), including listing counts, phase translations for Doppler skins, and fade percentage for Fade skins. **Plan: Pro** (included in Enterp'
  name: cspriceapi-com Float Ranged API
  phrasing_intents:
  - id: getFloatRangedPricesV2
    intent: Get float-ranged listing prices
    question: What price is a given float range of a CS2 skin selling for right now?
  - id: getBuffFloatRangedPrices
    intent: Get Buff163 float-ranged prices
    question: What are the lowest and average Buff163 listings per float range?
  phrasing_ops: 2
  slug: cspriceapi-com-float-ranged-api
- baseURL: https://api.cspriceapi.com
  baseurl_source: declared
  description: 'Aggregate YouPin market-cap time series for the CS2 skin economy (`price × listing count`, outlier-filtered). Same series as the public Market Index page. **Plan: Enterprise**.'
  name: cspriceapi-com Indexes API
  phrasing_intents:
  - id: getYoupinMarketCap
    intent: Get YouPin total market cap
    question: What is the total YouPin market cap in CNY?
  phrasing_ops: 1
  slug: cspriceapi-com-indexes-api
- baseURL: https://api.cspriceapi.com
  baseurl_source: declared
  description: 'Latest listing prices across marketplaces via `/v1/prices/latest`, plus the single-skin `/v1/prices/search` helper. **Plan: Basic** (included in Pro and Enterprise).'
  name: cspriceapi-com Listing Prices API
  phrasing_intents:
  - id: getLatestPrices
    intent: Get latest prices across all marketplaces
    question: What is the most recent price for every item across YouPin, Buff163 and Skinport?
  - id: postLatestPrices
    intent: Get latest prices for selected items
    question: Can I get the latest price for a specific set of skins in one request?
  - id: searchSkin
    intent: Look up one skin's price across all markets
    question: What is the current price of a single skin across every marketplace?
  phrasing_ops: 3
  slug: cspriceapi-com-listing-prices-api
- baseURL: https://api.cspriceapi.com
  baseurl_source: declared
  description: Historical listing prices per marketplace. Use `resolution=hourly` for up to ~100 days (≈24 points/day) or `resolution=daily` for the full daily series (1 point/day). Exactly one `market_hash_name` pe
  name: cspriceapi-com Price History API
  phrasing_intents:
  - id: getMarketPriceHistory
    intent: Get a skin's historical prices
    question: How has the price of a skin changed on a marketplace over time?
  phrasing_ops: 1
  slug: cspriceapi-com-price-history-api
- baseURL: https://api.cspriceapi.com
  baseurl_source: declared
  description: 'Daily ZIP/CSV bulk export of historical marketplace sales. Requires a subscription API key scoped to `/v1/market-sales/export`. **Plan: Enterprise** (includes all API endpoints).'
  name: cspriceapi-com Sales Data API
  phrasing_intents:
  - id: searchMarketSales
    intent: Look up recent sales for skins
    question: What did a specific CS2 skin sell for recently?
  - id: exportMarketSalesZip
    intent: Download the last 24 hours of sales
    question: Can I download every marketplace sale from the last day?
  phrasing_ops: 2
  slug: cspriceapi-com-sales-data-api
- baseURL: https://api.cspriceapi.com
  baseurl_source: declared
  description: 'Steam Community Market data from **`itemordershistogram`**: best ask/bid, spread, order-book depth, and internal liquidity. Requires `item_nameid`. **Plan: Basic** (included in Pro and Enterprise). Le'
  name: cspriceapi-com Steam API
  phrasing_intents:
  - id: getSteamMarket
    intent: Get Steam Community Market prices
    question: What is the best ask and best bid on the Steam Community Market?
  phrasing_ops: 1
  slug: cspriceapi-com-steam-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/cspriceapi-com/agentic-access/cspriceapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cspriceapi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cspriceapi-com/plans/cspriceapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cspriceapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cspriceapi-com/rules/cspriceapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cspriceapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cspriceapi-com/json-ld/cspriceapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cspriceapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cspriceapi-com/vocabulary/cspriceapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cspriceapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cspriceapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cspriceapi-com/data-model/cspriceapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cspriceapi-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cspriceapi-com/changelog/cspriceapi-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cspriceapi-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/cspriceapi-com/authentication/cspriceapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cspriceapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/cspriceapi-com/errors/cspriceapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cspriceapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cspriceapi-com/conformance/cspriceapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cspriceapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cspriceapi-com/llms/cspriceapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cspriceapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cspriceapi-com/mcp/cspriceapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cspriceapi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cspriceapi-com/well-known/cspriceapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cspriceapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cspriceapi-com/hosts/cspriceapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cspriceapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cspriceapi-com/vendors/cspriceapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cspriceapi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cspriceapi.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cspriceapi.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://cspriceapi.com/auth/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.cspriceapi.com\
- group: docs
  title: ''
  type: APIReference
  url: https://cspriceapi.com/docs/changelog
- group: auth
  href: https://artifacts.apis.io/cspriceapi-com/security/cspriceapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cspriceapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cspriceapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cspriceapi.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://cspriceapi.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://cspriceapi.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://cspriceapi.com/contact
- group: commercial
  href: https://artifacts.apis.io/cspriceapi-com/terms/cspriceapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cspriceapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cspriceapi-com/privacy/cspriceapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cspriceapi-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/cspriceapi-com/data-license/cspriceapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cspriceapi-com-data-license.yml
created: '2026-10-30'
description: CSPriceAPI provides a real-time price data API for CS2 and CS:GO skin marketplaces, aggregating data from 13 Chinese and global marketplaces. It offers a unified JSON schema for price listings, buy orders, and item details, supporting developers building trading bots, dashboards, and price comparison tools. The service includes a Chrome extension, market hub, and extensive documentation for easy integration.
finops:
- has_sources: true
  method: derived
  name: cspriceapi-com Finops
  primary_unit: subscription
  service_category: ''
  slug: cspriceapi-com-finops
  template: false
image: https://cspriceapi.com/opengraph-image
json_schemas:
- name: BuffBuyorderResponse
  property_count: 5
  slug: cspriceapi-com-buff-buyorder-response
- name: BuffFloatBuyorderResponse
  property_count: 6
  slug: cspriceapi-com-buff-float-buyorder-response
- name: BuffFloatRangedResponse
  property_count: 5
  slug: cspriceapi-com-buff-float-ranged-response
- name: FloatRangedV2PricesResponse
  property_count: 5
  slug: cspriceapi-com-float-ranged-v2-prices-response
- name: LatestPricesResponse
  property_count: 6
  slug: cspriceapi-com-latest-prices-response
- name: MarketCapResponse
  property_count: 18
  slug: cspriceapi-com-market-cap-response
- name: MarketSalesSearchResponse
  property_count: 7
  slug: cspriceapi-com-market-sales-search-response
- name: PriceHistoryResponse
  property_count: 12
  slug: cspriceapi-com-price-history-response
- name: SearchResponse
  property_count: 0
  slug: cspriceapi-com-search-response
- name: SteamMarketResponse
  property_count: 6
  slug: cspriceapi-com-steam-market-response
- name: YoupinBuyorderResponse
  property_count: 5
  slug: cspriceapi-com-youpin-buyorder-response
- name: YoupinFloatBuyorderResponse
  property_count: 6
  slug: cspriceapi-com-youpin-float-buyorder-response
jsonld:
- class_count: 44
  name: Cspriceapi Com Context
  property_count: 137
  slug: cspriceapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.cspriceapi.com.
  name: cspriceapi-com MCP Server
  slug: cspriceapi-com-mcp-yml
modified: '2026-10-30'
name: cspriceapi-com
nav: Providers
network: true
overview: 'cspriceapi-com publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Buyorder Prices API, Float Ranged API, Indexes API, and 4 more. Tagged areas include Company, Gaming, Price Data, and Marketplace.


  The cspriceapi-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  cspriceapi-com''s developer surface includes changelog, authentication, API reference, documentation, pricing, getting-started guide, support, and 23 more developer resources.'
plans:
- name: cspriceapi-com Plans Pricing
  plan_count: 10
  slug: cspriceapi-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: cspriceapi-com API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: cspriceapi-com-rules
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.2
  coverage:
    artifact_dirs: 34
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 75.1
    developer_ergonomics: 55.1
    discoverability: 81.7
    operational_transparency: 14.3
  previous_composite: 58.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 87.5
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cspriceapi-com/cspriceapi-com-2026-11-03T125725.png
security:
- kind: authentication
  name: cspriceapi-com Authentication
  slug: cspriceapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: cspriceapi-com Domain Security
  slug: cspriceapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: export-market-sales-zip
  slug: cspriceapi-com-exportMarketSalesZip
  url: https://artifacts.apis.io/cspriceapi-com/skills/cspriceapi-com-exportMarketSalesZip.md
- name: get-latest-prices
  slug: cspriceapi-com-getLatestPrices
  url: https://artifacts.apis.io/cspriceapi-com/skills/cspriceapi-com-getLatestPrices.md
- name: get-market-price-history
  slug: cspriceapi-com-getMarketPriceHistory
  url: https://artifacts.apis.io/cspriceapi-com/skills/cspriceapi-com-getMarketPriceHistory.md
- name: get-steam-market
  slug: cspriceapi-com-getSteamMarket
  url: https://artifacts.apis.io/cspriceapi-com/skills/cspriceapi-com-getSteamMarket.md
slug: cspriceapi-com
tags:
- Company
- Gaming
- Price Data
- Marketplace
website: https://cspriceapi.com/
---
