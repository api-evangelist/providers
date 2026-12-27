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
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 22.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: LBank Agentic Access
  operation_count: 19
  slug: lbank-agentic-access
  summary_line: 19 operations · 4 acting
api_count: 3
apis:
- description: Real-time WebSocket API for streaming live market data from LBank. Clients can subscribe to K-line (candlestick) data across multiple timeframes (1-minute to monthly), order book depth updates at conf
  name: LBank WebSocket Market Data API
  slug: websocket-market-api
- description: Authenticated WebSocket API for receiving real-time account balance and order status updates from LBank. Clients can subscribe to asset balance change notifications and live order execution updates in
  name: LBank WebSocket Account and Order API
  slug: websocket-account-order-api
- baseURL: https://api.lbkex.com
  baseurl_source: declared
  description: Account balance and transaction history
  name: LBank Account API
  phrasing_intents:
  - id: getUserInfo
    intent: Get my account balances
    question: How much money do I have across all my LBank balances?
  - id: getTransactionHistory
    intent: Get my trade fill history
    question: Which trades have filled against my account recently?
  phrasing_ops: 2
  slug: lbank-account-api
- baseURL: https://api.lbkex.com
  baseurl_source: declared
  conformant_ops: 4
  description: Public market data endpoints for ticker, depth, trades, and K-line data
  name: LBank Market Data API
  phrasing_intents:
  - id: getMarketTicker
    intent: Get 24-hour ticker data for a pair
    question: What is the 24-hour high, low and volume for BTC/USDT?
  - id: getCurrencyPairs
    intent: List available spot trading pairs
    question: Which spot trading pairs does LBank support?
  - id: getMarketDepth
    intent: Get the order book depth for a pair
    question: What are the best bid and ask prices for ETH/BTC right now?
  - id: getHistoricalTrades
    intent: Get recent trade history for a pair
    question: What were the last trades on BTC/USDT?
  - id: getKlineData
    intent: Get candlestick data for a pair
    question: What were the hourly OHLCV candles for ETH/BTC yesterday?
  - id: getTradingPairInfo
    intent: Get price and quantity accuracy for pairs
    question: How many decimal places does each trading pair quote price and amount to?
  - id: getUsdToCnyRate
    intent: Get the USD to CNY exchange rate
    question: What is today's USD to CNY rate?
  phrasing_ops: 7
  slug: lbank-market-data-api
- baseURL: https://api.lbkex.com
  baseurl_source: declared
  description: Order placement, cancellation, and query
  name: LBank Orders API
  phrasing_intents:
  - id: createOrder
    intent: Place a spot buy or sell order
    question: How do I buy or sell a cryptocurrency with a limit or market order?
  - id: cancelOrder
    intent: Cancel an open order
    question: Can I cancel an order that hasn't filled yet?
  - id: getOrderInfo
    intent: Check the status of an order
    question: Has my order been filled yet?
  - id: getOrderHistory
    intent: List my order history
    question: What trades have I made on a pair over the last week?
  - id: getOpenOrders
    intent: List my unfilled orders
    question: Which of my orders are still open and waiting to fill?
  - id: getOrderTransactionDetail
    intent: Get fill details for an order
    question: How many trades filled my order and at what prices?
  phrasing_ops: 6
  slug: lbank-orders-api
- baseURL: https://api.lbkex.com
  baseurl_source: declared
  conformant_ops: 0
  description: Deposit and withdrawal management endpoints
  name: LBank Wallet API
  phrasing_intents:
  - id: getWithdrawConfigs
    intent: Get withdrawal settings for an asset
    question: What is the minimum withdrawal amount and fee for BTC?
  - id: withdraw
    intent: Withdraw cryptocurrency
    question: How do I withdraw BTC to my wallet address?
  - id: cancelWithdraw
    intent: Cancel a pending withdrawal
    question: How do I stop a withdrawal that is still pending?
  - id: getWithdrawalHistory
    intent: List withdrawal history for an asset
    question: What BTC withdrawals have I made recently?
  phrasing_ops: 4
  slug: lbank-wallet-api
artifact_total: 56
collections:
- collection_type: open
  name: LBank Spot Market REST Account API
  slug: open-lbank-account-api
- collection_type: open
  name: LBank Spot Market REST Account Market Data API
  slug: open-lbank-market-data-api
- collection_type: open
  name: LBank Spot Market REST Account Orders API
  slug: open-lbank-orders-api
- collection_type: open
  name: LBank Spot Market REST Account Wallet API
  slug: open-lbank-wallet-api
common:
- group: agent
  href: https://artifacts.apis.io/lbank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/lbank/packages/lbank-packages.yml
  title: ''
  type: SDKs
  url: packages/lbank-packages.yml
- group: build
  href: https://artifacts.apis.io/lbank/packages/lbank-packages.yml
  title: ''
  type: Packages
  url: packages/lbank-packages.yml
- group: design
  href: https://artifacts.apis.io/lbank/rules/lbank-rules.yml
  title: ''
  type: Spectral
  url: rules/lbank-rules.yml
- group: design
  href: https://artifacts.apis.io/lbank/rules/lbank-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/lbank-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/lbank/json-ld/lbank-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lbank-context.jsonld
- group: design
  href: https://artifacts.apis.io/lbank/vocabulary/lbank-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lbank-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lbank/data-model/lbank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lbank-data-model.yml
- group: design
  href: https://artifacts.apis.io/lbank/conformance/lbank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lbank-conformance.yml
- group: other
  href: https://artifacts.apis.io/lbank/overlays/lbank-account-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lbank-account-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/lbank/llms/lbank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lbank-llms.txt
- group: other
  href: https://artifacts.apis.io/lbank/hosts/lbank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lbank-hosts.yml
- group: build
  href: https://artifacts.apis.io/lbank/integrations/lbank-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lbank-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lbank/vendors/lbank-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lbank-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.lbank.com/support
- group: start
  title: ''
  type: SignUp
  url: https://www.lbank.com/signup
- group: company
  title: ''
  type: Newsroom
  url: https://www.lbank.com/news
- group: other
  href: https://artifacts.apis.io/lbank/capabilities/lbank-capability-edges.yml
  title: LBank Business Capability Map
  type: CapabilityMap
  url: capabilities/lbank-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.lbank.com/press
- group: agent
  href: https://artifacts.apis.io/lbank/agentic-access/lbank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lbank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lbank/security/lbank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lbank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lbank/authentication/lbank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lbank-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.lbank.com
- group: start
  title: ''
  type: Portal
  url: https://www.lbank.com/en-US/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://www.lbank.com/en-US/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LBank-exchange
- group: commercial
  href: https://artifacts.apis.io/lbank/plans/lbank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lbank-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lbank/rate-limits/lbank-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lbank-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lbank/finops/lbank-finops.yml
  title: ''
  type: FinOps
  url: finops/lbank-finops.yml
- group: design
  href: https://artifacts.apis.io/lbank/json-ld/lbank-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/lbank-context.jsonld
- group: design
  href: https://artifacts.apis.io/lbank/vocabulary/lbank-vocabulary.json
  title: ''
  type: Vocabulary
  url: vocabulary/lbank-vocabulary.json
created: '2026-06-13'
description: LBank is a global cryptocurrency exchange providing REST and WebSocket APIs for spot trading, ETF/leveraged token products, market data, order management, account information, and wallet operations. The platform supports multiple signature schemes (RSA and HmacSHA256) and offers public market data endpoints alongside authenticated trading and account management endpoints.
examples:
- key_count: 6
  name: Create Order Request
  slug: create-order-request
- key_count: 2
  name: Create Order Response
  slug: create-order-response
- key_count: 2
  name: Get Depth Response
  slug: get-depth-response
- key_count: 2
  name: Get Ticker Response
  slug: get-ticker-response
features:
- description: Place and manage limit, market, IOC, FOK, and maker-only orders across 500+ trading pairs.
  name: Spot Trading
- description: Access real-time ticker, depth, K-line, and trade history for all listed pairs.
  name: Market Data
- description: Query 24-hour ticker data for leveraged token products via dedicated ETF endpoints.
  name: ETF/Leveraged Tokens
- description: Subscribe to live K-line, depth, trade, and ticker streams with sub-second latency.
  name: WebSocket Streams
- description: Receive real-time push notifications for order fills and account balance changes.
  name: Account and Order Streaming
- description: Manage multi-chain deposits and withdrawals with fee queries and history retrieval.
  name: Wallet Management
- description: Supports both RSA asymmetric and HmacSHA256 symmetric signing for API requests.
  name: RSA and HMAC Authentication
- description: Three interchangeable REST base URLs for redundancy and regional access.
  name: Multiple Base URLs
finops:
- has_sources: true
  method: generated
  name: LBank Finops
  primary_unit: ''
  service_category: Financial Services / Trading
  slug: lbank-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lbank.png
json_schemas:
- name: AuthRequest
  property_count: 2
  slug: lbank-auth-request
- name: CancelOrderResponse
  property_count: 4
  slug: lbank-cancel-order-response
- name: CreateOrderResponse
  property_count: 2
  slug: lbank-create-order-response
- name: DepthResponse
  property_count: 2
  slug: lbank-depth-response
- name: LBank Market Ticker
  property_count: 3
  slug: lbank-market-ticker
- name: LBank Order
  property_count: 9
  slug: lbank-order
- name: OrdersHistoryResponse
  property_count: 5
  slug: lbank-orders-history-response
- name: OrdersInfoResponse
  property_count: 2
  slug: lbank-orders-info-response
- name: TickerResponseItem
  property_count: 3
  slug: lbank-ticker-response-item
- name: TickerResponse
  property_count: 2
  slug: lbank-ticker-response
- name: Trade
  property_count: 5
  slug: lbank-trade
- name: TradingPairAccuracy
  property_count: 3
  slug: lbank-trading-pair-accuracy
- name: TransactionDetailResponse
  property_count: 2
  slug: lbank-transaction-detail-response
- name: UserInfoResponse
  property_count: 2
  slug: lbank-user-info-response
- name: WithdrawConfig
  property_count: 4
  slug: lbank-withdraw-config
- name: WithdrawResponse
  property_count: 3
  slug: lbank-withdraw-response
- name: WithdrawalHistoryResponse
  property_count: 4
  slug: lbank-withdrawal-history-response
jsonld:
- class_count: 21
  name: Lbank Context
  property_count: 0
  slug: lbank-context
layout: provider
modified: '2026-10-06'
name: LBank
nav: Providers
network: true
overview: 'LBank publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Market Data API, Orders API, and 3 more. Tagged areas include Cryptocurrency, Exchange, Trading, Market Data, and Finance.


  The LBank catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  LBank''s developer surface includes support, signup flow, engineering blog, authentication, developer portal, documentation, and 25 more developer resources.'
plans:
- name: LBank Plans Pricing
  plan_count: 3
  slug: lbank-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: LBank Rate Limits
  slug: lbank-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: LBank — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: lbank-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: LBank API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: lbank-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 20.6
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.8
  coverage:
    artifact_dirs: 32
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 64.3
    developer_ergonomics: 45.9
    discoverability: 80.4
    operational_transparency: 11.9
  previous_composite: 39.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lbank/lbank-2026-06-20T184341.png
security:
- kind: authentication
  name: LBank Authentication
  slug: lbank-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: LBank Domain Security
  slug: lbank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: lbank-get-account-summary
  slug: lbank-get-account-summary
  url: https://artifacts.apis.io/lbank/skills/lbank-get-account-summary.md
- name: lbank-place-spot-order
  slug: lbank-place-spot-order
  url: https://artifacts.apis.io/lbank/skills/lbank-place-spot-order.md
- name: lbank-withdraw-funds
  slug: lbank-withdraw-funds
  url: https://artifacts.apis.io/lbank/skills/lbank-withdraw-funds.md
slug: lbank
tags:
- Cryptocurrency
- Exchange
- Trading
- Market Data
- Finance
- Blockchain
use_cases:
- description: Build automated trading bots using authenticated REST and WebSocket APIs.
  name: Algorithmic Trading
- description: Aggregate real-time pricing and order book data across LBank trading pairs.
  name: Market Data Aggregation
- description: Monitor account balances and order history programmatically.
  name: Portfolio Tracking
- description: Exploit price discrepancies using real-time WebSocket streams and fast REST order placement.
  name: Arbitrage
- description: Integrate LBank liquidity into multi-exchange trading platforms using the CCXT library.
  name: Exchange Integration
website: https://www.lbank.com
---
