---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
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
    pagination_ratio: false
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
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Bitstamp Agentic Access
  operation_count: 7
  slug: bitstamp-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Real-time WebSocket API providing live market data streams including order book updates, live trades, ticker data, and private account event channels via authenticated token-based subscriptions.
  name: Bitstamp WebSocket API
  slug: bitstamp-websocket-api
- baseURL: https://www.bitstamp.net
  baseurl_source: spec
  conformant_ops: 2
  description: Public market data endpoints (no authentication required)
  name: Bitstamp Market Data API
  phrasing_intents:
  - id: getticker
    intent: Get the ticker for a currency pair
    question: What is the last price, bid and ask for BTC/USD?
  - id: gethourlyticker
    intent: Get hourly ticker data for a currency pair
    question: What were the hourly price changes for ETH/USD?
  - id: getorderbook
    intent: Get the order book for a currency pair
    question: What are the best bid and ask prices for BTC/USD?
  - id: gettransactions
    intent: Get recent trades for a currency pair
    question: What are the most recent trades for ETH/USD?
  - id: gettradingpairsinfo
    intent: List all trading pairs with details
    question: Which trading pairs are available and what are their minimum order sizes?
  - id: getohlcdata
    intent: Get OHLC candlestick data for a currency pair
    question: What were the daily open, high, low and close prices for BTC/USD?
  - id: getcurrencies
    intent: List available currencies
    question: Which currencies can I trade on Bitstamp?
  phrasing_ops: 7
  slug: bitstamp-market-data-api
artifact_total: 34
asyncapis:
- description: ''
  name: Bitstamp Webhooks
  slug: bitstamp-webhooks
collections:
- collection_type: open
  name: Bitstamp Market Data API
  slug: open-bitstamp-market-data-api
common:
- group: design
  href: https://artifacts.apis.io/bitstamp/asyncapi/bitstamp-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bitstamp-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/bitstamp/changelog/bitstamp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bitstamp-changelog.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hackerone.com/
- group: commercial
  href: https://artifacts.apis.io/bitstamp/plans/bitstamp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bitstamp-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bitstamp/rules/bitstamp-rules.yml
  title: ''
  type: Spectral
  url: rules/bitstamp-rules.yml
- group: design
  href: https://artifacts.apis.io/bitstamp/rules/bitstamp-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bitstamp-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bitstamp/json-ld/bitstamp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bitstamp-context.jsonld
- group: design
  href: https://artifacts.apis.io/bitstamp/vocabulary/bitstamp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bitstamp-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bitstamp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bitstamp/data-model/bitstamp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitstamp-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/robinhood
- group: design
  href: https://artifacts.apis.io/bitstamp/errors/bitstamp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bitstamp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bitstamp/conformance/bitstamp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitstamp-conformance.yml
- group: other
  href: https://artifacts.apis.io/bitstamp/overlays/bitstamp-market-data-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bitstamp-market-data-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/bitstamp/well-known/bitstamp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bitstamp-security.txt
- group: agent
  href: https://artifacts.apis.io/bitstamp/well-known/bitstamp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bitstamp-well-known.yml
- group: other
  href: https://artifacts.apis.io/bitstamp/hosts/bitstamp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bitstamp-hosts.yml
- group: build
  href: https://artifacts.apis.io/bitstamp/integrations/bitstamp-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bitstamp-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bitstamp/vendors/bitstamp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bitstamp-vendors.yml
- group: build
  href: https://artifacts.apis.io/bitstamp/packages/bitstamp-packages.yml
  title: ''
  type: SDKs
  url: packages/bitstamp-packages.yml
- group: build
  href: https://artifacts.apis.io/bitstamp/packages/bitstamp-packages.yml
  title: ''
  type: Packages
  url: packages/bitstamp-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://blog.bitstamp.net/category/getting-started/
- group: other
  href: https://artifacts.apis.io/bitstamp/capabilities/bitstamp-capability-edges.yml
  title: Bitstamp Business Capability Map
  type: CapabilityMap
  url: capabilities/bitstamp-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/bitstamp/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/bitstamp/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bitstamp/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.bitstamp.net/
- group: agent
  href: https://artifacts.apis.io/bitstamp/agentic-access/bitstamp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitstamp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bitstamp/security/bitstamp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bitstamp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bitstamp/security/bitstamp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitstamp-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bitstamp/authentication/bitstamp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitstamp-authentication.yml
- group: auth
  title: ''
  type: Authentication
  url: https://www.bitstamp.net/api/#authentication
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bitstamp.net/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bitstamp.net/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bitstamp.net/
- group: operate
  title: ''
  type: Support
  url: https://www.bitstamp.net/support/
- group: start
  title: ''
  type: Login
  url: https://www.bitstamp.net/account/login/
- group: start
  title: ''
  type: Signup
  url: https://www.bitstamp.net/account/register/
- group: other
  title: ''
  type: FeeSchedule
  url: https://www.bitstamp.net/fee_schedule/
- group: company
  title: ''
  type: Blog
  url: https://www.bitstamp.net/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bitstamp/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Bitstamp/
- group: commercial
  href: https://artifacts.apis.io/bitstamp/terms/bitstamp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bitstamp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bitstamp/privacy/bitstamp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bitstamp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bitstamp/eligibility/bitstamp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bitstamp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bitstamp/ai-preferences/bitstamp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bitstamp-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bitstamp/data-license/bitstamp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bitstamp-data-license.yml
coverage:
  checked: '2026-12-07'
  detail: The main website returns a JavaScript shell with no readable HTML, preventing machine extraction of specs.
  evidence:
  - status: 200
    url: https://www.bitstamp.net/
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-13'
description: European cryptocurrency exchange offering REST and WebSocket APIs for spot trading, order management, market data, account balances, and transaction history across major crypto pairs. Founded in 2011, Bitstamp provides institutional-grade infrastructure with HMAC-SHA256 authenticated private endpoints, real-time WebSocket streaming, margin trading, derivatives, staking, and travel-rule compliance tooling.
examples:
- key_count: 5
  name: Getcurrencies
  slug: getcurrencies
- key_count: 5
  name: Gethourlyticker
  slug: gethourlyticker
- key_count: 5
  name: Getohlcdata
  slug: getohlcdata
- key_count: 5
  name: Getorderbook
  slug: getorderbook
- key_count: 5
  name: Getticker
  slug: getticker
- key_count: 5
  name: Gettradingpairsinfo
  slug: gettradingpairsinfo
- key_count: 5
  name: Gettransactions
  slug: gettransactions
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bitstamp.png
json_schemas:
- name: OhlcResponse
  property_count: 1
  slug: bitstamp-ohlc-response
- name: OrderBook
  property_count: 4
  slug: bitstamp-order-book
- name: Ticker
  property_count: 13
  slug: bitstamp-ticker
- name: TradingPairInfo
  property_count: 9
  slug: bitstamp-trading-pair-info
- name: Transaction
  property_count: 5
  slug: bitstamp-transaction
- name: ErrorResponse
  property_count: 3
  slug: errorresponse
- name: OhlcEntry
  property_count: 6
  slug: ohlcentry
- name: OhlcResponse
  property_count: 1
  slug: ohlcresponse
- name: OrderBook
  property_count: 4
  slug: orderbook
- name: Ticker
  property_count: 13
  slug: ticker
- name: TradingPairInfo
  property_count: 9
  slug: tradingpairinfo
- name: Transaction
  property_count: 5
  slug: transaction
jsonld:
- class_count: 7
  name: Bitstamp Context
  property_count: 35
  slug: bitstamp-context
layout: provider
modified: '2026-06-13'
name: Bitstamp
nav: Providers
network: true
overview: 'Bitstamp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Market Data API, and 1 more. Tagged areas include Cryptocurrency, Exchange, Trading, Bitcoin, and Ethereum.


  The Bitstamp catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Bitstamp''s developer surface includes changelog, documentation, getting-started guide, authentication, support, signup flow, engineering blog, and 40 more developer resources.'
plans:
- name: Bitstamp Plans Pricing
  plan_count: 1
  slug: bitstamp-plans-pricing
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 28
rate_limits:
- limit_count: 3
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Bitstamp — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: bitstamp-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Bitstamp API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: bitstamp-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 20.6
      score: 28.6
      weight: 0.15
    base: 53.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.35
  coverage:
    artifact_dirs: 38
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 70.4
    developer_ergonomics: 45.8
    discoverability: 67.9
    operational_transparency: 52.4
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 28.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bitstamp/bitstamp-2026-06-20T173325.png
security:
- kind: authentication
  name: Bitstamp Authentication
  slug: bitstamp-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Bitstamp Domain Security
  slug: bitstamp-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Bitstamp Vulnerability Disclosure
  slug: bitstamp-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: bitstamp
tags:
- Cryptocurrency
- Exchange
- Trading
- Bitcoin
- Ethereum
- Spot Trading
- WebSocket
- Market Data
- Order Management
- Finance
website: https://www.bitstamp.net/
---
