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
  band: agent-aware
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: FOREX.com Agentic Access
  operation_count: 17
  slug: forex-com-agentic-access
  summary_line: 17 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'Place and manage trade orders on the FOREX.com platform against live streaming prices. Supports market price orders with configurable direction (Buy/Sell), quantity, stop-loss, take-profit, and price '
  name: FOREX.com Order API
  slug: forex-com-order-api
- description: List and manage open trading positions on the FOREX.com platform. Retrieve active positions including unrealised P&L, direction, quantity, and pricing details for all open trades in a trading account.
  name: FOREX.com Position API
  slug: forex-com-position-api
- baseURL: https://ciapi.cityindex.com/TradingAPI
  baseurl_source: spec
  description: Retrieve client and trading account details including account IDs, balance, available margin, and personal account information. The /useraccount/ClientAndTradingAccount endpoint returns the Trading Ac
  name: FOREX.com Account API
  slug: forex-com-account-api
- baseURL: https://ciapi.cityindex.com/TradingAPI
  baseurl_source: spec
  description: Account margin and cash balance
  name: FOREX.com Margin API
  slug: forex-com-margin-api
- baseURL: https://ciapi.cityindex.com/TradingAPI
  baseurl_source: spec
  description: Search and retrieve market details for tradeable instruments across 80+ forex and CFD markets. Supports full market search by name or tag to resolve Market IDs used in order placement and price subscr
  name: FOREX.com Market API
  slug: forex-com-market-api
- baseURL: https://ciapi.cityindex.com/TradingAPI
  baseurl_source: spec
  description: Trade order placement and management
  name: FOREX.com Orders API
  slug: forex-com-orders-api
- baseURL: https://ciapi.cityindex.com/TradingAPI
  baseurl_source: spec
  description: Open position management
  name: FOREX.com Positions API
  slug: forex-com-positions-api
- baseURL: https://ciapi.cityindex.com/TradingAPI
  baseurl_source: spec
  description: Access real-time and historical price data for forex and CFD markets. Real-time bid/ask/offer prices are delivered via Lightstreamer streaming subscriptions using MERGE mode. Historical OHLC price dat
  name: FOREX.com Pricing API
  slug: forex-com-pricing-api
- baseURL: https://ciapi.cityindex.com/TradingAPI
  baseurl_source: spec
  description: Authenticate and manage API sessions for the FOREX.com trading platform. A POST request to the session endpoint with username, password, and AppKey returns a session ID used as a header credential for
  name: FOREX.com Session API
  slug: forex-com-session-api
artifact_total: 58
collections:
- collection_type: open
  name: FOREX.com REST Account API
  slug: open-forex-com-account-api
- collection_type: open
  name: FOREX.com REST Account Margin API
  slug: open-forex-com-margin-api
- collection_type: open
  name: FOREX.com REST Account Market API
  slug: open-forex-com-market-api
- collection_type: open
  name: FOREX.com REST Account Orders API
  slug: open-forex-com-orders-api
- collection_type: open
  name: FOREX.com REST Account Positions API
  slug: open-forex-com-positions-api
- collection_type: open
  name: FOREX.com REST Account Pricing API
  slug: open-forex-com-pricing-api
- collection_type: open
  name: FOREX.com REST Account Session API
  slug: open-forex-com-session-api
common:
- group: agent
  href: https://artifacts.apis.io/forex-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/forex-com/rules/forex-com-rules.yml
  title: ''
  type: Spectral
  url: rules/forex-com-rules.yml
- group: design
  href: https://artifacts.apis.io/forex-com/json-ld/forex-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/forex-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/forex-com/vocabulary/forex-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/forex-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/forex-com/data-model/forex-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/forex-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/forex-com/security/forex-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/forex-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/forex-com/conformance/forex-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forex-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/forex-com/well-known/forex-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/forex-com-security.txt
- group: agent
  href: https://artifacts.apis.io/forex-com/well-known/forex-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/forex-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/forex-com/hosts/forex-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/forex-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/forex-com/vendors/forex-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/forex-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/forex-com/packages/forex-com-packages.yml
  title: ''
  type: SDKs
  url: packages/forex-com-packages.yml
- group: build
  href: https://artifacts.apis.io/forex-com/packages/forex-com-packages.yml
  title: ''
  type: Packages
  url: packages/forex-com-packages.yml
- group: commercial
  href: https://artifacts.apis.io/forex-com/plans/forex-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forex-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/forex-com/rate-limits/forex-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/forex-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/forex-com/finops/forex-com-finops.yml
  title: ''
  type: FinOps
  url: finops/forex-com-finops.yml
- group: other
  href: https://artifacts.apis.io/forex-com/capabilities/forex-com-capability-edges.yml
  title: FOREX.com Business Capability Map
  type: CapabilityMap
  url: capabilities/forex-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/forex-com/agentic-access/forex-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/forex-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/forex-com/security/forex-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/forex-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/forex-com/security/forex-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forex-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/forex-com/authentication/forex-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forex-com-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.forex.com/en/trading-tools/api-trading/
- group: docs
  title: ''
  type: Documentation
  url: https://www.forex.com/en/trading-tools/api-trading/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.forex.com/en/trading-tools/api-trading/
- group: other
  title: ''
  type: BaseURL
  url: https://ciapi.cityindex.com/TradingAPI/
- group: build
  title: ''
  type: PythonSDK
  url: https://github.com/ali-zahedi/forexcom
- group: build
  title: ''
  type: PythonSDK
  url: https://github.com/rickykim93/gcapi-python
- group: commercial
  title: ''
  type: Pricing
  url: https://www.forex.com/en-us/trading-accounts/spread-only-account/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.forex.com/en-us/trading-accounts/raw-pricing-account/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.forex.com/en-us/help-and-support/pricing-and-fees/
- group: company
  title: ''
  type: Website
  url: https://www.forex.com/
- group: start
  title: ''
  type: Signup
  url: https://www.forex.com/en-us/trading-accounts/new-trading-account/
- group: operate
  title: ''
  type: Support
  url: https://www.forex.com/en/help-and-support/
created: '2026-06-13'
description: FOREX.com is a regulated forex and CFD trading broker (a brand of StoneX Group) offering REST and FIX APIs for automated trading and market data access. The REST API, hosted at ciapi.cityindex.com/TradingAPI, enables algorithmic traders to authenticate sessions, retrieve real-time streaming prices via Lightstreamer, execute buy/sell orders across 80+ forex and CFD markets, and manage account balances, positions, and order history programmatically. A FIX API is available for institutional clients requiring low-latency direct market connectivity.
features:
- REST API using JSON over HTTP at base URL https://ciapi.cityindex.com/TradingAPI/
- Header-based authentication with UserName and Session ID obtained from /session endpoint
- AppKey required — obtained by contacting support.en@forex.com (3 business day activation)
- Real-time bid/ask/offer pricing via Lightstreamer streaming (STREAMINGALL adapter, MERGE mode)
- Historical OHLC price data up to 4,000 records per request with date range and price type options
- Order execution for Buy/Sell with stop-loss, take-profit, and price tolerance slippage control
- Order status streaming subscription for real-time execution updates
- Account balance, available margin, open positions, and historical trade access
- 80+ forex and CFD markets supported including all major and minor currency pairs
- FIX API available for institutional clients requiring lower latency and local liquidity sourcing
- FIX API liquidity sourced locally in London, Tokyo, and New York for reduced latency
- Compatible with Spread-Only and RAW Pricing account types
- RAW Pricing accounts: spreads from 0.2 pips on EUR/USD with $7 USD commission per $100k notional
- Spread-Only accounts: commission-free with wider spreads (avg 1.00 pip on EUR/USD)
- Minimum deposit $100; recommended $2,500 for adequate risk buffer
- Language-agnostic: integrations documented in Python, C++, Perl, VB.NET
finops:
- has_sources: true
  method: generated
  name: FOREX.com Finops
  primary_unit: ''
  service_category: Financial Services
  slug: forex-com-finops
  template: false
image: https://www.forex.com/favicon.ico
json_schemas:
- name: ActiveOrdersRequest
  property_count: 2
  slug: forex-com-active-orders-request
- name: BarHistoryResponse
  property_count: 1
  slug: forex-com-bar-history-response
- name: CancelOrderRequest
  property_count: 2
  slug: forex-com-cancel-order-request
- name: CancelOrderResponse
  property_count: 3
  slug: forex-com-cancel-order-response
- name: CfdMarketsResponse
  property_count: 1
  slug: forex-com-cfd-markets-response
- name: ClientAndTradingAccountResponse
  property_count: 3
  slug: forex-com-client-and-trading-account-response
- name: MarginResponse
  property_count: 7
  slug: forex-com-margin-response
- name: MarketSearchResponse
  property_count: 1
  slug: forex-com-market-search-response
- name: NewStopLimitOrderRequest
  property_count: 8
  slug: forex-com-new-stop-limit-order-request
- name: NewTradeOrderRequest
  property_count: 8
  slug: forex-com-new-trade-order-request
- name: OpenPositionsResponse
  property_count: 1
  slug: forex-com-open-positions-response
- name: SessionRequest
  property_count: 5
  slug: forex-com-session-request
- name: SessionResponse
  property_count: 2
  slug: forex-com-session-response
- name: TickHistoryResponse
  property_count: 1
  slug: forex-com-tick-history-response
- name: TradeOrderResponse
  property_count: 5
  slug: forex-com-trade-order-response
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
- class_count: 24
  name: Forex Com Context
  property_count: 65
  slug: forex-com-context
layout: provider
modified: '2026-06-13'
name: FOREX.com
nav: Providers
network: true
overview: 'FOREX.com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Margin API, Market API, and 6 more. Tagged areas include Foreign Exchange, FX Trading, CFD Trading, Algorithmic Trading, and Financial Services.


  The FOREX.com catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  FOREX.com''s developer surface includes authentication, developer portal, documentation, getting-started guide, pricing, signup flow, support, and 26 more developer resources.'
plans:
- name: FOREX.com Plans Pricing
  plan_count: 3
  slug: forex-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 4
  name: FOREX.com Rate Limits
  slug: forex-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: FOREX.com API Rules
  rule_count: 67
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 1
  slug: forex-com-rules
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 20.6
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.4
  coverage:
    artifact_dirs: 31
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 55.2
    discoverability: 58.9
    operational_transparency: 16.7
  previous_composite: 46.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/forex-com/forex-com-2026-06-20T181434.png
security:
- kind: authentication
  name: FOREX.com Authentication
  slug: forex-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: FOREX.com Domain Security
  slug: forex-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: FOREX.com Vulnerability Disclosure
  slug: forex-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: forex-com-place-and-manage-order
  slug: forex-com-place-and-manage-order
  url: https://artifacts.apis.io/forex-com/skills/forex-com-place-and-manage-order.md
slug: forex-com
tags:
- Foreign Exchange
- FX Trading
- CFD Trading
- Algorithmic Trading
- Financial Services
- Trading APIs
website: https://www.forex.com/
---
