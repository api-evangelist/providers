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
    agent_skills: documented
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: TradeStation Agentic Access
  operation_count: 23
  slug: tradestation-agentic-access
  summary_line: 23 operations · 6 acting
api_count: 2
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
- baseURL: https://api.tradestation.com/
  baseurl_source: declared
  description: Access to bank accounts, order transactions, and market positions for the given user account.
  name: TradeStation Brokerage API
  slug: tradestation-brokerage-api
- baseURL: https://api.tradestation.com/
  baseurl_source: declared
  description: Snapshots and live streams of market data from supported exchanges.
  name: TradeStation Marketdata API
  slug: tradestation-marketdata-api
artifact_total: 41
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
- group: design
  href: https://artifacts.apis.io/tradestation/rules/tradestation-rules.yml
  title: ''
  type: Spectral
  url: rules/tradestation-rules.yml
- group: design
  href: https://artifacts.apis.io/tradestation/rules/tradestation-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tradestation-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tradestation/rules/tradestation-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tradestation-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/tradestation/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tradestation/data-model/tradestation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tradestation-data-model.yml
- group: design
  href: https://artifacts.apis.io/tradestation/lifecycle/tradestation-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tradestation-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tradestation/errors/tradestation-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tradestation-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tradestation/conformance/tradestation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tradestation-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tradestation/llms/tradestation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradestation-llms.txt
- group: other
  href: https://artifacts.apis.io/tradestation/hosts/tradestation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tradestation-hosts.yml
- group: build
  href: https://artifacts.apis.io/tradestation/integrations/tradestation-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tradestation-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tradestation/vendors/tradestation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tradestation-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tradestation.com/important-information/privacy-notice
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tradestation.com/pricing
- group: other
  title: ''
  type: Leadership
  url: https://www.tradestation.com/why-tradestation/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.tradestation.com/whats-new/23-5-equities-trading/
- group: start
  title: ''
  type: GettingStarted
  url: https://api.tradestation.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.tradestation.com\
- group: company
  title: ''
  type: Website
  url: https://www.tradestation.com
- group: other
  href: https://artifacts.apis.io/tradestation/capabilities/tradestation-capability-edges.yml
  title: TradeStation Business Capability Map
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
- name: AccountBalancesDefinition
  property_count: 0
  slug: tradestation-account-balances-definition
- name: AccountOrdersDefinition
  property_count: 0
  slug: tradestation-account-orders-definition
- name: AccountPositionsDefinition
  property_count: 0
  slug: tradestation-account-positions-definition
- name: BarchartDefinition
  property_count: 15
  slug: tradestation-barchart-definition
- name: TradeStation Order
  property_count: 12
  slug: tradestation-order
- name: QuoteDefinition
  property_count: 0
  slug: tradestation-quote-definition
- name: SymbolDefinition
  property_count: 18
  slug: tradestation-symbol-definition
- name: SymbolListDefinition
  property_count: 6
  slug: tradestation-symbol-list-definition
- name: SymbolSearchDefinition
  property_count: 0
  slug: tradestation-symbol-search-definition
- name: SymbolSuggestDefinition
  property_count: 0
  slug: tradestation-symbol-suggest-definition
- name: UserAccountsDefinition
  property_count: 0
  slug: tradestation-user-accounts-definition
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
overview: 'TradeStation publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Streaming API, Accounts API, Market Data API, and 5 more. Tagged areas include Brokerage, Cryptocurrency, Finance, Futures, and Market Data.


  The TradeStation catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  TradeStation''s developer surface includes pricing, changelog, getting-started guide, authentication, documentation, GitHub presence, engineering blog, and 30 more developer resources.'
plans:
- name: TradeStation Plans Pricing
  plan_count: 3
  slug: tradestation-plans-pricing
random_paper: 18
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
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 20.6
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.36
  coverage:
    artifact_dirs: 36
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 71.8
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 49.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 28.6
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: tradestation-order-execution-submit-order
  slug: tradestation-order-execution-submit-order
  url: https://artifacts.apis.io/tradestation/skills/tradestation-order-execution-submit-order.md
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
