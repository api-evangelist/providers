---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: documented
    markdown_negotiation: na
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Groww Agentic Access
  operation_count: 20
  slug: groww-agentic-access
  summary_line: 20 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.groww.in
  baseurl_source: declared
  description: Access-token generation for API key + secret and TOTP flows.
  name: Groww Authentication API
  phrasing_intents:
  - id: createAccessToken
    intent: Generate an access token
    question: How do I get a short-lived access token for the Groww API?
  phrasing_ops: 1
  slug: groww-authentication-api
- baseURL: https://api.groww.in
  baseurl_source: declared
  description: Historical candle data.
  name: Groww Historical Data API
  phrasing_intents:
  - id: getHistoricalCandles
    intent: Get historical candles for a symbol
    question: How do I pull OHLC candles for a stock over a date range?
  phrasing_ops: 1
  slug: groww-historical-data-api
- baseURL: https://api.groww.in
  baseurl_source: declared
  description: Real-time LTP, quote, OHLC, option chain and greeks.
  name: Groww Live Data API
  phrasing_intents:
  - id: getQuote
    intent: Get a full market quote for a symbol
    question: What is the full market quote for an equity or FNO symbol?
  - id: getLtp
    intent: Get the last traded price for symbols
    question: What is the last traded price of several FNO or equity symbols?
  - id: getOhlc
    intent: Get OHLC bars for symbols
    question: Can I get open, high, low and close bars for a list of symbols?
  - id: getOptionChain
    intent: Get the option chain for an underlying
    question: What call and put strikes and expiries exist for an option underlying?
  - id: getGreeks
    intent: Get option Greeks for a contract
    question: What are the delta, gamma and theta of a specific option contract?
  phrasing_ops: 5
  slug: groww-live-data-api
- baseURL: https://api.groww.in
  baseurl_source: declared
  description: Available margin and per-order margin requirements.
  name: Groww Margin API
  phrasing_intents:
  - id: getUserMargin
    intent: Get available margin for the user
    question: How much margin does my trading account have available?
  - id: getOrderMargin
    intent: Calculate margin required for an order
    question: How much margin will a buy or sell order block?
  phrasing_ops: 2
  slug: groww-margin-api
- baseURL: https://api.groww.in
  baseurl_source: declared
  description: Place, modify, cancel and track orders and trades.
  name: Groww Orders API
  phrasing_intents:
  - id: createOrder
    intent: Place a buy or sell order
    question: How do I buy or sell a stock or option through Groww?
  - id: modifyOrder
    intent: Modify an open order
    question: Can I change the price or quantity of an order that hasn't filled yet?
  - id: cancelOrder
    intent: Cancel an open order
    question: How do I cancel an order that hasn't executed yet?
  - id: listOrders
    intent: List today's orders
    question: What orders did I place today?
  - id: getOrderDetail
    intent: Get full details of an order
    question: What are the full details of an order I placed?
  - id: getOrderStatus
    intent: Check an order's status
    question: Has my order been filled yet?
  - id: getOrderStatusByReference
    intent: Check an order's status by reference
    question: Has the order I placed with reference ID X been filled?
  - id: getOrderTrades
    intent: List trades for an order
    question: Which trades were filled against my order?
  phrasing_ops: 8
  slug: groww-orders-api
- baseURL: https://api.groww.in
  baseurl_source: declared
  description: Holdings and positions.
  name: Groww Portfolio API
  phrasing_intents:
  - id: getHoldings
    intent: Get demat holdings
    question: What stocks and funds do I hold in my demat account?
  - id: getPositions
    intent: Get open positions
    question: Which positions are open in my account right now?
  - id: getPositionByTradingSymbol
    intent: Get a position by trading symbol
    question: What is my current position in a specific stock?
  phrasing_ops: 3
  slug: groww-portfolio-api
artifact_total: 49
collections:
- collection_type: postman
  name: Groww Trading Authentication API
  slug: postman-groww-authentication-api
- collection_type: postman
  name: Groww Trading Authentication Historical Data API
  slug: postman-groww-historical-data-api
- collection_type: postman
  name: Groww Trading Authentication Live Data API
  slug: postman-groww-live-data-api
- collection_type: postman
  name: Groww Trading Authentication Margin API
  slug: postman-groww-margin-api
- collection_type: postman
  name: Groww Trading Authentication Orders API
  slug: postman-groww-orders-api
- collection_type: postman
  name: Groww Trading Authentication Portfolio API
  slug: postman-groww-portfolio-api
- collection_type: open
  name: Groww Trading Authentication API
  slug: open-groww-authentication-api
- collection_type: open
  name: Groww Trading Authentication Historical Data API
  slug: open-groww-historical-data-api
- collection_type: open
  name: Groww Trading Authentication Live Data API
  slug: open-groww-live-data-api
- collection_type: open
  name: Groww Trading Authentication Margin API
  slug: open-groww-margin-api
- collection_type: open
  name: Groww Trading Authentication Orders API
  slug: open-groww-orders-api
- collection_type: open
  name: Groww Trading Authentication Portfolio API
  slug: open-groww-portfolio-api
common:
- group: commercial
  href: https://artifacts.apis.io/groww/plans/groww-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/groww-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/groww/finops/groww-finops.yml
  title: ''
  type: FinOps
  url: finops/groww-finops.yml
- group: design
  href: https://artifacts.apis.io/groww/rules/groww-rules.yml
  title: ''
  type: Spectral
  url: rules/groww-rules.yml
- group: design
  href: https://artifacts.apis.io/groww/json-ld/groww-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/groww-context.jsonld
- group: design
  href: https://artifacts.apis.io/groww/vocabulary/groww-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/groww-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/groww/changelog/groww-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/groww-changelog.yml
- group: other
  href: https://artifacts.apis.io/groww/hosts/groww-hosts.yml
  title: ''
  type: Hosts
  url: hosts/groww-hosts.yml
- group: build
  href: https://artifacts.apis.io/groww/integrations/groww-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/groww-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/groww/vendors/groww-vendors.yml
  title: ''
  type: Vendors
  url: vendors/groww-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://groww.in/p/security
- group: company
  title: ''
  type: Newsroom
  url: https://groww.in/press
- group: other
  href: https://artifacts.apis.io/groww/capabilities/groww-capability-edges.yml
  title: Groww Business Capability Map
  type: CapabilityMap
  url: capabilities/groww-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/groww/plans/groww-plans.yml
  title: ''
  type: Plans
  url: plans/groww-plans.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/groww/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://groww.in/trade-api
- group: docs
  title: ''
  type: Documentation
  url: https://groww.in/trade-api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://groww.in/trade-api/docs/curl
- group: start
  title: ''
  type: GettingStarted
  url: https://groww.in/trade-api/docs/python-sdk
- group: commercial
  title: ''
  type: Pricing
  url: https://groww.in/trade-api
- group: start
  title: ''
  type: SignUp
  url: https://groww.in/trade-api/api-keys
- group: commercial
  title: ''
  type: TermsOfService
  url: https://groww.in/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://groww.in/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://groww.in/help
- group: company
  title: ''
  type: Blog
  url: https://groww.in/blog
- group: docs
  href: https://artifacts.apis.io/groww/openapi/_original/groww-trade-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/groww-trade-api-openapi.yml
- group: auth
  href: https://artifacts.apis.io/groww/authentication/groww-authentication.yml
  title: ''
  type: Authentication
  url: authentication/groww-authentication.yml
- group: design
  href: https://artifacts.apis.io/groww/conventions/groww-conventions.yml
  title: ''
  type: Conventions
  url: conventions/groww-conventions.yml
- group: design
  href: https://artifacts.apis.io/groww/conventions/groww-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/groww-conventions.yml
- group: operate
  href: https://artifacts.apis.io/groww/rate-limits/groww-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/groww-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/groww/errors/groww-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/groww-problem-types.yml
- group: design
  href: https://artifacts.apis.io/groww/lifecycle/groww-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/groww-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/groww/lifecycle/groww-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/groww-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/groww/conformance/groww-conformance.yml
  title: ''
  type: Conformance
  url: conformance/groww-conformance.yml
- group: design
  href: https://artifacts.apis.io/groww/data-model/groww-data-model.yml
  title: ''
  type: DataModel
  url: data-model/groww-data-model.yml
- group: auth
  href: https://artifacts.apis.io/groww/security/groww-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groww-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/groww/agentic-access/groww-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/groww-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/groww/well-known/groww-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/groww-well-known.yml
- group: build
  href: https://artifacts.apis.io/groww/packages/groww-packages.yml
  title: ''
  type: Packages
  url: packages/groww-packages.yml
- group: build
  href: https://artifacts.apis.io/groww/packages/groww-packages.yml
  title: ''
  type: SDKs
  url: packages/groww-packages.yml
- group: agent
  href: https://artifacts.apis.io/groww/mcp/groww-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/groww-mcp.yml
- group: other
  href: https://artifacts.apis.io/groww/overlays/groww-trade-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/groww-trade-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/groww/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://groww.in/
- group: commercial
  href: https://artifacts.apis.io/groww/terms/groww-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/groww-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/groww/eligibility/groww-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/groww-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/groww/data-license/groww-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/groww-data-license.yml
created: '2026-07-17'
description: Groww is an Indian fintech company offering investing and trading in stocks, futures & options, mutual funds, ETFs, IPOs and more through its consumer app and web platform. Backed by Iconiq Capital, Ribbit Capital and Y Combinator, Groww also operates the Groww Trading API — an official programmatic interface for algorithmic trading that covers order management (place/modify/cancel), portfolio holdings and positions, margin calculation, live market data (LTP, full quote, OHLC, option chain and greeks) and historical candle data across the CASH (equity) and FNO (derivatives) segments on Indian exchanges. Requests hit https://api.groww.in, are versioned with the X-API-VERSION header, and are authenticated with a daily Bearer access token generated via an API key + secret checksum, a TOTP flow, or an OAuth2 authorization-code flow.
finops:
- has_sources: true
  method: derived
  name: Groww Finops
  primary_unit: ''
  service_category: ''
  slug: groww-finops
  template: true
image: https://groww.in/favicon.ico
json_schemas:
- name: AccessTokenRequest
  property_count: 4
  slug: groww-access-token-request
- name: AccessTokenResponse
  property_count: 2
  slug: groww-access-token-response
- name: CandleResponse
  property_count: 2
  slug: groww-candle-response
- name: EnvelopeObject
  property_count: 2
  slug: groww-envelope-object
- name: HoldingsResponse
  property_count: 2
  slug: groww-holdings-response
- name: ModifyOrderRequest
  property_count: 6
  slug: groww-modify-order-request
- name: OhlcResponse
  property_count: 2
  slug: groww-ohlc-response
- name: OrderListResponse
  property_count: 2
  slug: groww-order-list-response
- name: OrderMarginRequest
  property_count: 7
  slug: groww-order-margin-request
- name: OrderMarginResponse
  property_count: 2
  slug: groww-order-margin-response
- name: OrderStatusResponse
  property_count: 2
  slug: groww-order-status-response
- name: PlaceOrderRequest
  property_count: 11
  slug: groww-place-order-request
- name: PlaceOrderResponse
  property_count: 5
  slug: groww-place-order-response
- name: PositionsResponse
  property_count: 2
  slug: groww-positions-response
- name: PriceMapResponse
  property_count: 2
  slug: groww-price-map-response
- name: QuoteResponse
  property_count: 2
  slug: groww-quote-response
- name: TradeListResponse
  property_count: 2
  slug: groww-trade-list-response
- name: UserMarginResponse
  property_count: 2
  slug: groww-user-margin-response
jsonld:
- class_count: 33
  name: Groww Context
  property_count: 47
  slug: groww-context
layout: provider
modified: '2026-07-19'
name: Groww
nav: Providers
network: true
overview: 'Groww publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, Historical Data API, Live Data API, and 3 more. Tagged areas include Company, Fintech, Trading, Investing, and Stock Broking.


  The Groww catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Groww''s developer surface includes changelog, documentation, API reference, getting-started guide, pricing, signup flow, support, and 39 more developer resources.'
plans:
- name: Groww Plans Pricing
  plan_count: 5
  slug: groww-plans-pricing
- name: Groww Plans
  plan_count: 1
  slug: groww-plans
random_paper: 6
rate_limits:
- limit_count: 7
  name: Groww Rate Limits
  slug: groww-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Groww API Rules
  rule_count: 67
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 2
  slug: groww-rules
scopes:
- name: Groww Scopes
  scope_count: 0
  slug: groww-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.78
      facet: regulatory
      mean: 20.6
      score: 39.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.4
  coverage:
    artifact_dirs: 47
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 65.7
    discoverability: 75.0
    operational_transparency: 59.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 64.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/groww/groww-2026-07-25T220530.png
security:
- kind: authentication
  name: Groww Authentication
  slug: groww-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Groww Domain Security
  slug: groww-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: fetch-groww-live-and-historical-market-data
  slug: groww-market-data
  url: https://artifacts.apis.io/groww/skills/groww-market-data.md
- name: place-and-track-a-groww-order
  slug: groww-place-and-track-order
  url: https://artifacts.apis.io/groww/skills/groww-place-and-track-order.md
- name: pull-a-groww-portfolio-snapshot
  slug: groww-portfolio-snapshot
  url: https://artifacts.apis.io/groww/skills/groww-portfolio-snapshot.md
slug: groww
tags:
- Company
- Fintech
- Trading
- Investing
- Stock Broking
- Market Data
- Algorithmic Trading
- India
website: https://groww.in/
---
