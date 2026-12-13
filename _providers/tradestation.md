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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: TradeStation Agentic Access
  operation_count: 23
  slug: tradestation-agentic-access
  summary_line: 23 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.tradestation.com
  baseurl_source: declared
  description: 'The TradeStation Streaming API provides real-time HTTP streaming endpoints using chunked transfer encoding with newline-delimited JSON for market data and brokerage events. Streams deliver live quote '
  name: TradeStation Streaming API
  slug: tradestation-streaming
- baseURL: https://api.tradestation.com
  baseurl_source: declared
  description: Retrieve account information including account details, balances, beginning-of-day balances, positions, orders, historical orders, and cryptocurrency wallets.
  name: TradeStation Accounts API
  slug: tradestation-accounts-api
- baseURL: https://api.tradestation.com
  baseurl_source: declared
  description: Access real-time and historical market data including quotes, bar charts, symbol information, symbol lists, and cryptocurrency pairs.
  name: TradeStation Market Data API
  slug: tradestation-market-data-api
- baseURL: https://api.tradestation.com
  baseurl_source: declared
  description: Retrieve options-related market data including expirations, strike prices, spread types, and risk/reward calculations.
  name: TradeStation Options API
  slug: tradestation-options-api
- baseURL: https://api.tradestation.com
  baseurl_source: declared
  description: Place, confirm, modify, and cancel orders for stocks, options, and futures. Includes support for group orders such as bracket and OCO orders.
  name: TradeStation Order Execution API
  slug: tradestation-order-execution-api
- baseURL: https://api.tradestation.com
  baseurl_source: declared
  description: Access reference data for order execution including activation triggers and available routing destinations.
  name: TradeStation Reference Data API
  slug: tradestation-reference-data-api
artifact_total: 28
asyncapis:
- description: The TradeStation Streaming API provides real-time HTTP streaming endpoints for market data and brokerage events. Streams use HTTP chunked transfer encoding with newline-delimited JSON objects. Each st
  name: TradeStation Streaming API
  slug: tradestation-streaming-asyncapi
collections:
- collection_type: open
  name: TradeStation Accounts API
  slug: open-tradestation-accounts-api
- collection_type: open
  name: TradeStation API
  slug: open-tradestation-api
- collection_type: open
  name: TradeStation Accounts Market Data API
  slug: open-tradestation-market-data-api
- collection_type: open
  name: TradeStation Accounts Options API
  slug: open-tradestation-options-api
- collection_type: open
  name: TradeStation Accounts Order Execution API
  slug: open-tradestation-order-execution-api
- collection_type: open
  name: TradeStation Accounts Reference Data API
  slug: open-tradestation-reference-data-api
common:
- group: other
  href: https://artifacts.apis.io/tradestation/capabilities/tradestation-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/tradestation-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/tradestation/plans/tradestation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tradestation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tradestation/rate-limits/tradestation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tradestation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tradestation/finops/tradestation-finops.yml
  title: ''
  type: FinOps
  url: finops/tradestation-finops.yml
- group: agent
  href: https://artifacts.apis.io/tradestation/agentic-access/tradestation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tradestation-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tradestation/security/tradestation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradestation-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tradestation/authentication/tradestation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tradestation-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tradestation/scopes/tradestation-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tradestation-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tradestation
- group: company
  title: ''
  type: Website
  url: https://www.tradestation.com
- group: other
  title: ''
  type: Developer
  url: https://developer.tradestation.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.tradestation.com/docs/
- group: auth
  title: ''
  type: Authentication
  url: https://api.tradestation.com/docs/fundamentals/authentication/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/tradestation
- group: operate
  title: ''
  type: RateLimiting
  url: https://api.tradestation.com/docs/fundamentals/rate-limiting/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tradestation.com/important-information/
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.tradestation.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.tradestation.com/insights/feed/
created: '2026-03-24'
description: TradeStation is a financial brokerage and trading platform offering a collection of RESTful brokerage and market data services for building trading applications for stocks, options, futures, and cryptocurrency. The API provides endpoints for account management, order placement and execution, real-time and historical market data, option chains, symbol information, and HTTP streaming for live market feeds. TradeStation supports advanced order types including bracket, OCO, OSO, and multi-leg options orders with OAuth2 authentication.
examples:
- key_count: 2
  name: TradeStation Get Quotes Example
  slug: tradestation-get-quotes-example
- key_count: 2
  name: TradeStation Place Order Example
  slug: tradestation-place-order-example
finops:
- has_sources: false
  method: generated
  name: TradeStation Finops
  primary_unit: request
  service_category: API
  slug: tradestation-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tradestation.png
json_schemas:
- name: TradeStation Order
  property_count: 12
  slug: tradestation-order
json_structures:
- name: TradeStation Order Structure
  property_count: 0
  slug: tradestation-order-structure
jsonld:
- class_count: 0
  name: Tradestation Context
  property_count: 8
  slug: tradestation-context
layout: provider
modified: '2026-05-19'
name: TradeStation
nav: Providers
network: true
overview: 'TradeStation publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Streaming API, Accounts API, Market Data API, and 3 more. Tagged areas include Brokerage, Cryptocurrency, Finance, Futures, and Market Data.


  The TradeStation catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  TradeStation''s developer surface includes authentication, documentation, GitHub presence, engineering blog, and 14 more developer resources.'
plans:
- name: TradeStation Plans Pricing
  plan_count: 3
  slug: tradestation-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: TradeStation Rate Limits
  slug: tradestation-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: TradeStation — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: tradestation-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: TradeStation — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: tradestation-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: TradeStation API Rules
  rule_count: 11
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 5
  slug: tradestation-rules
scopes:
- name: TradeStation Scopes
  scope_count: 3
  slug: tradestation-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.21
      facet: regulatory
      mean: 20.6
      score: 28.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.39
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.4
    catalog_earned_first_party: 0.0
    catalog_gap: 52.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 14.9
    contract_governance: 27.3
    contract_quality: 68.4
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 37.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 28.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tradestation/tradestation-2026-08-17T125935.png
security:
- kind: authentication
  name: TradeStation Authentication
  slug: tradestation-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: TradeStation Domain Security
  slug: tradestation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tradestation
tags:
- Brokerage
- Cryptocurrency
- Finance
- Futures
- Market Data
- Options
- Stocks
- Trading
- Financial Services
website: https://www.tradestation.com
---
