---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: 1Forge Agentic Access
  operation_count: 5
  slug: 1forge-agentic-access
  summary_line: 5 operations
api_count: 6
apis:
- baseURL: wss://sockets.1forge.com/socket
  baseurl_source: declared
  description: WebSocket stream that delivers real-time bid/ask updates for subscribed forex and cryptocurrency pairs. Streaming is gated to paid plans.
  name: 1Forge Forex Stream
  slug: 1forge-forex-stream
- baseURL: https://api.1forge.com
  baseurl_source: declared
  description: Convert a quantity from one currency into another at the current rate.
  name: 1Forge Convert API
  slug: 1forge-convert-api
- baseURL: https://api.1forge.com
  baseurl_source: declared
  description: Check whether the forex market is currently open.
  name: 1Forge Market Status API
  slug: 1forge-market-status-api
- baseURL: https://api.1forge.com
  baseurl_source: declared
  description: Inspect API key consumption and remaining quota.
  name: 1Forge Quota API
  slug: 1forge-quota-api
- baseURL: https://api.1forge.com
  baseurl_source: declared
  description: Real-time bid/ask quote data for forex and cryptocurrency pairs.
  name: 1Forge Quotes API
  slug: 1forge-quotes-api
- baseURL: https://api.1forge.com
  baseurl_source: declared
  description: Discover the currency pairs available to the calling API key.
  name: 1Forge Symbols API
  slug: 1forge-symbols-api
artifact_total: 35
asyncapis:
- description: '1Forge streams real-time forex and cryptocurrency price updates over a single WebSocket connection at `wss://sockets.1forge.com/socket`. Messages are pipe-delimited text frames: `{action}|{body}`, whe'
  name: 1Forge Forex Stream API
  slug: 1forge-forex-stream-asyncapi
collections:
- collection_type: open
  name: 1Forge Forex Data Convert API
  slug: open-1forge-convert-api
- collection_type: open
  name: 1Forge Forex Data API
  slug: open-1forge-forex-data-api
- collection_type: open
  name: 1Forge Forex Data Convert Market Status API
  slug: open-1forge-market-status-api
- collection_type: open
  name: 1Forge Forex Data Convert Quota API
  slug: open-1forge-quota-api
- collection_type: open
  name: 1Forge Forex Data Convert Quotes API
  slug: open-1forge-quotes-api
- collection_type: open
  name: 1Forge Forex Data Convert Symbols API
  slug: open-1forge-symbols-api
common:
- group: company
  title: ''
  type: Blog
  url: https://1forge.com/blog/
- group: agent
  href: https://artifacts.apis.io/1forge/agentic-access/1forge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/1forge-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/1forge/security/1forge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1forge-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/1forge/authentication/1forge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/1forge-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://1forge.com
- group: docs
  title: ''
  type: Documentation
  url: https://1forge.com/forex-data-api/api-documentation
- group: start
  title: ''
  type: Signup
  url: https://1forge.com/register
- group: commercial
  title: ''
  type: Pricing
  url: https://1forge.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://1forge.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/1Forge
- group: commercial
  href: https://artifacts.apis.io/1forge/plans/1forge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/1forge-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/1forge/rate-limits/1forge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/1forge-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/1forge/finops/1forge-finops.yml
  title: ''
  type: FinOps
  url: finops/1forge-finops.yml
- group: design
  href: https://artifacts.apis.io/1forge/vocabulary/1forge-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/1forge-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/1forge/rules/1forge-rules.yml
  title: ''
  type: SpectralRules
  url: rules/1forge-rules.yml
- group: design
  href: https://artifacts.apis.io/1forge/json-ld/1forge-forex-data-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/1forge-forex-data-api-context.jsonld
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: 1Forge delivers real-time forex and cryptocurrency quotes for 700+ currency pairs through a simple JSON REST API and a low-latency WebSocket stream. The product targets trading apps, multi-currency checkout flows, treasury and FinOps tooling, and any workload that needs FIX-speed price data without the FIX-grade integration cost.
examples:
- key_count: 3
  name: Forex Data Api Conversion Result Example
  slug: forex-data-api-conversion-result-example
- key_count: 1
  name: Forex Data Api Market Status Example
  slug: forex-data-api-market-status-example
- key_count: 4
  name: Forex Data Api Quota Example
  slug: forex-data-api-quota-example
- key_count: 5
  name: Forex Data Api Quote Example
  slug: forex-data-api-quote-example
finops:
- has_sources: true
  method: generated
  name: 1Forge Finops
  primary_unit: ''
  service_category: Market Data
  slug: 1forge-finops
  template: false
image: https://1forge.com/assets/images/f-blue.svg
json_schemas:
- name: ConversionResult
  property_count: 3
  slug: forex-data-api-conversion-result
- name: MarketStatus
  property_count: 1
  slug: forex-data-api-market-status
- name: Quota
  property_count: 4
  slug: forex-data-api-quota
- name: Quote
  property_count: 5
  slug: forex-data-api-quote
json_structures:
- name: Forex Data Api Conversion Result Structure
  property_count: 3
  slug: forex-data-api-conversion-result-structure
- name: Forex Data Api Market Status Structure
  property_count: 1
  slug: forex-data-api-market-status-structure
- name: Forex Data Api Quota Structure
  property_count: 4
  slug: forex-data-api-quota-structure
- name: Forex Data Api Quote Structure
  property_count: 5
  slug: forex-data-api-quote-structure
jsonld:
- class_count: 4
  name: 1Forge Forex Data Api Context
  property_count: 12
  slug: 1forge-forex-data-api-context
layout: provider
modified: '2026-10-06'
name: 1Forge
nav: Providers
network: true
overview: '1Forge is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Forex Stream, Convert API, Market Status API, and 3 more. Tagged areas include Foreign Exchange, Cryptocurrency, Market Data, Financial Data, and Real-Time Data.


  The 1Forge catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  1Forge''s developer surface includes engineering blog, authentication, documentation, signup flow, pricing, and 12 more developer resources.'
plans:
- name: 1Forge Plans Pricing
  plan_count: 4
  slug: 1forge-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: 1Forge Rate Limits
  slug: 1forge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: 1Forge — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: 1forge-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: 1Forge — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: 1forge-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: 1Forge API Rules
  rule_count: 33
  severity_counts:
    error: 11
    hint: 0
    info: 4
    warn: 18
  slug: 1forge-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 20.6
      score: 17.0
      weight: 0.15
    base: 28.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.33
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.0
    catalog_earned_first_party: 0.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 27.3
    contract_quality: 31.1
    developer_ergonomics: 30.2
    discoverability: 71.4
    operational_transparency: 9.5
  previous_composite: 28.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/1forge/1forge-2026-06-20T162445.png
security:
- kind: authentication
  name: 1Forge Authentication
  slug: 1forge-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: 1Forge Domain Security
  slug: 1forge-domain-security
  summary_line: TLSv1.3 · DMARC
slug: 1forge
tags:
- Foreign Exchange
- Cryptocurrency
- Market Data
- Financial Data
- Real-Time Data
- Real-Time
website: https://1forge.com
---
