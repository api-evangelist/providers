---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 1
  name: BTSE Agentic Access
  operation_count: 95
  slug: btse-agentic-access
  summary_line: 95 operations · 44 acting · 1 human-in-the-loop
api_count: 8
apis:
- baseURL: https://api.btse.com
  baseurl_source: declared
  description: Requires API key with Read permission
  name: BTSE Account API
  phrasing_intents:
  - id: getUserTradesFills
    intent: Get my trade history
    question: What trades have I filled on Btse?
  - id: getAccountFees
    intent: Get my maker and taker fees
    question: What maker and taker fees apply to my account?
  phrasing_ops: 2
  slug: btse-account-api
- baseURL: https://api.btse.com
  baseurl_source: declared
  conformant_ops: 1
  description: Investment product endpoints
  name: BTSE Earn API
  phrasing_intents:
  - id: getInvestmentProducts
    intent: List available earn investment products
    question: Which earn products can I invest in?
  - id: depositInvestment
    intent: Invest in an earn product
    question: How do I deposit money into an earn investment?
  - id: renewInvestment
    intent: Change an investment's auto-renew setting
    question: Can I turn auto-renew off for an investment I already placed?
  - id: redeemInvestment
    intent: Withdraw from an earn investment
    question: How do I withdraw money from an investment before it matures?
  - id: getInvestmentOrders
    intent: List my active investments
    question: Which investments am I currently invested in?
  - id: getInvestmentHistory
    intent: List investment transaction history
    question: What have I invested and redeemed over time?
  phrasing_ops: 6
  slug: btse-earn-api
- baseURL: https://api.btse.com
  baseurl_source: declared
  conformant_ops: 9
  description: Public market data shared by spot and futures markets
  name: BTSE Markets API
  phrasing_intents:
  - id: getExchangeInfo
    intent: Get exchange rule and symbol info
    question: What are the rate limits and supported symbols for the exchange?
  - id: getMarkets
    intent: List supported markets
    question: Which spot and futures markets are supported?
  - id: getOrderbook
    intent: Get the level 2 order book
    question: What are the best bid and ask prices for a symbol?
  - id: getRecentTrades
    intent: List recent trades
    question: What has traded on a symbol in the last few days?
  - id: getKlines
    intent: Get OHLCV candles
    question: Can I get hourly candles for a symbol over a date range?
  - id: get24hrTicker
    intent: Get 24-hour price change
    question: What is the 24-hour price change for a symbol?
  - id: getPriceTicker
    intent: Get the latest price
    question: What is the current price of BTC-USDT?
  - id: getIndicesTicker
    intent: Get index and mark prices
    question: What is the index price and mark price for a futures contract?
  phrasing_ops: 11
  slug: btse-markets-api
- baseURL: https://api.btse.com
  baseurl_source: declared
  conformant_ops: 1
  description: OTC trading endpoints
  name: BTSE OTC API
  phrasing_intents:
  - id: getOtcMarkets
    intent: List OTC markets
    question: Which OTC markets are available for over-the-counter trading?
  - id: requestQuote
    intent: Request an OTC quote
    question: How do I get a quote for an OTC order in a given size?
  - id: getQuote
    intent: Get an OTC quote
    question: What is the current OTC quote for a specific order?
  - id: acceptQuote
    intent: Accept an OTC quote
    question: How do I accept an OTC quote?
  phrasing_ops: 4
  slug: btse-otc-api
- baseURL: https://api.btse.com
  baseurl_source: declared
  description: Requires API key with Trading permission
  name: BTSE Trade API
  phrasing_intents:
  - id: createOrder
    intent: Place a new order
    question: How do I place a market or limit order?
  - id: getOrder
    intent: Get an order's details
    question: What are the details of a particular order?
  - id: amendOrder
    intent: Amend an order's price, size or trigger price
    question: Can I change the price of an order after placing it?
  - id: cancelOrder
    intent: Cancel an order
    question: How do I cancel a pending order?
  - id: createAlgoOrder
    intent: Place a peg (algo) order
    question: How do I place an order that tracks the market price within a deviation range?
  - id: cancelAllAfter
    intent: Set a dead man's switch on all open orders
    question: How do I make all my open orders cancel automatically if I stop sending keep-alives?
  - id: closePosition
    intent: Close a position at market or limit
    question: How do I close a futures position at the market price?
  - id: bindTpSl
    intent: Bind take-profit and stop-loss to a position
    question: How do I attach a take-profit and stop-loss to an existing position?
  phrasing_ops: 26
  slug: btse-trade-api
- baseURL: https://api.btse.com
  baseurl_source: declared
  description: The Trade V3 API from BTSE — 11 operation(s) for trade v3.
  name: BTSE Trade V3 API
  phrasing_intents:
  - id: getOrders
    intent: List open futures orders
    question: What open futures orders do I have right now?
  - id: amendOrder
    intent: Amend a futures order
    question: How do I change the price of an existing futures order?
  - id: placeOrder
    intent: Place a limit or market order
    question: How do I open a new futures position with a limit order?
  - id: cancelOrder
    intent: Cancel a futures order
    question: How do I cancel a futures order I no longer want?
  - id: settleIn
    intent: Switch a position's settlement currency
    question: How do I hold my position collateral in a different currency?
  - id: getRiskLimit
    intent: Get a market's risk limit
    question: What risk limit tier am I on for a market?
  - id: changeRiskLimit
    intent: Change a market's risk limit
    question: How do I raise my risk limit on a market?
  - id: bindPositionTpSl
    intent: Attach take-profit and stop-loss to a position
    question: How do I protect a position with a take-profit and stop-loss?
  phrasing_ops: 18
  slug: btse-trade-v3-api
- baseURL: https://api.btse.com
  baseurl_source: declared
  description: The Trade V4 API from BTSE — 7 operation(s) for trade v4.
  name: BTSE Trade V4 API
  phrasing_intents:
  - id: getOrders
    intent: List open spot orders
    question: Which spot orders are still open on my account?
  - id: amendOrder
    intent: Amend an open spot order
    question: How do I change the price or size of an open spot order?
  - id: placeOrder
    intent: Place a market or limit spot order
    question: How do I buy or sell on a spot pair with a plain market or limit order?
  - id: cancelOrder
    intent: Cancel a single spot order
    question: How do I cancel one open spot order by its ID?
  - id: cancelAllAfter
    intent: Arm a dead-man switch on spot orders
    question: How do I automatically cancel all my open spot orders after a timeout?
  - id: placeAlgoOrder
    intent: Place an algorithmic spot order
    question: Can I place a TWAP, PEG, OCO, TRAILING or CONDITIONAL order on a spot pair?
  - id: getTradeHistory
    intent: Get recent spot trade executions
    question: What trades have I executed recently on a spot pair?
  - id: getOrder
    intent: Get a spot order
    question: What is the status of one of my spot orders?
  phrasing_ops: 10
  slug: btse-trade-v4-api
- baseURL: https://api.btse.com
  baseurl_source: declared
  description: Requires API key with Read or Transfer permission
  name: BTSE Wallet API
  phrasing_intents:
  - id: getWalletBalance
    intent: Check my futures wallet balance
    question: How much USDT is in my cross margin futures wallet?
  - id: getWalletHistory
    intent: List my futures wallet transaction history
    question: What has moved in and out of my cross margin wallet recently?
  - id: getUnifiedWalletMargin
    intent: Get margin for the unified wallet
    question: What margin does my upgraded unified wallet have?
  - id: getWalletMargin
    intent: Get margin for a legacy wallet
    question: How much margin does my legacy isolated wallet have?
  - id: transferFundsBetweenFuturesWallets
    intent: Transfer funds between futures wallets
    question: How do I move funds from my spot wallet into cross margin?
  - id: subAccountWalletTransfer
    intent: Transfer funds between main and sub-accounts
    question: How do I send funds from my main account to a sub-account?
  - id: getAssets
    intent: List supported wallet assets
    question: Which assets can I trade or hold in my wallet?
  - id: getCryptoList
    intent: List assets available for deposit or withdrawal
    question: Which coins can I deposit or withdraw?
  phrasing_ops: 18
  slug: btse-wallet-api
artifact_total: 58
asyncapis:
- description: Futures WebSocket streams for real-time market data and private user events. **OSS Endpoint (Orderbook):** `wss://ws.btse.com/ws/oss/futures` **Main Endpoint:** `wss://ws.btse.com/ws/futures` **Testne
  name: Futures WebSocket API
  slug: btse-futures-websocket-asyncapi
- description: OTC WebSocket stream for real-time OTC quote data. **Production Endpoint:** `wss://ws.btse.com/ws/otc` **Testnet Endpoint:** `wss://testws.btse.io/ws/otc` **Authentication:** Private topics require se
  name: OTC WebSocket API
  slug: btse-otc-websocket-asyncapi
- description: 'Spot WebSocket streams for real-time market data and private user events. **OSS Endpoint (Orderbook):** `wss://ws.btse.com/ws/oss/spot` **Main Endpoint:** `wss://ws.btse.com/ws/spot` **Testnet OSS:** '
  name: Spot WebSocket API
  slug: btse-spot-websocket-asyncapi
common:
- group: other
  href: https://artifacts.apis.io/btse/capabilities/btse-capability-edges.yml
  title: BTSE Business Capability Map
  type: CapabilityMap
  url: capabilities/btse-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/btse/agentic-access/btse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/btse-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/btse/rate-limits/btse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/btse-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/btse/rules/btse-rules.yml
  title: ''
  type: Spectral
  url: rules/btse-rules.yml
- group: design
  href: https://artifacts.apis.io/btse/json-ld/btse-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/btse-context.jsonld
- group: design
  href: https://artifacts.apis.io/btse/vocabulary/btse-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/btse-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/btse/asyncapi/btse-spot-websocket-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/btse-spot-websocket-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/btse/asyncapi/btse-otc-websocket-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/btse-otc-websocket-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/btse/asyncapi/btse-futures-websocket-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/btse-futures-websocket-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/btse/data-model/btse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/btse-data-model.yml
- group: operate
  href: https://artifacts.apis.io/btse/changelog/btse-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/btse-changelog.yml
- group: start
  href: https://artifacts.apis.io/btse/sandbox/btse-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/btse-sandbox.yml
- group: design
  href: https://artifacts.apis.io/btse/errors/btse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/btse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/btse/conformance/btse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/btse-conformance.yml
- group: agent
  href: https://artifacts.apis.io/btse/llms/btse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/btse-llms.txt
- group: other
  href: https://artifacts.apis.io/btse/hosts/btse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/btse-hosts.yml
- group: other
  href: https://artifacts.apis.io/btse/vendors/btse-vendors.yml
  title: ''
  type: Vendors
  url: vendors/btse-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.btse.com`
- group: auth
  href: https://artifacts.apis.io/btse/authentication/btse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/btse-authentication.yml
- group: auth
  href: https://artifacts.apis.io/btse/security/btse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/btse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.btse.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.btse.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.btse.com/quickstart/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.btse.com/api-explorer/markets/markets-api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/btsecom
- group: operate
  title: ''
  type: Support
  url: https://support.btse.com
- group: start
  title: ''
  type: Login
  url: https://www.btse.com/en/login
- group: start
  title: ''
  type: SignUp
  url: https://www.btse.com/en/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.btse.com/en/termsandconditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.btse.com/en/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.btse.com/spot/changelog
- group: commercial
  href: https://artifacts.apis.io/btse/terms/btse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/btse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/btse/privacy/btse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/btse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/btse/eligibility/btse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/btse-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/btse/data-license/btse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/btse-data-license.yml
created: '2026-10-13'
description: BTSE is a global cryptocurrency exchange offering spot, perpetual futures, OTC, earn and wallet services. Its developer program at docs.btse.com publishes OpenAPI 3 contracts for the Markets, Spot, Futures, Wallet, Earn and OTC REST APIs, AsyncAPI contracts for its WebSocket streams, a FIX protocol interface, HMAC-SHA384 request signing, and a testnet at testapi.btse.io.
image: https://docs.btse.com/img/logo.svg
json_schemas:
- name: AccountFee
  property_count: 3
  slug: btse-account-fee
- name: AmendOrderRequest
  property_count: 8
  slug: btse-amend-order-request
- name: AmendOrderResp
  property_count: 24
  slug: btse-amend-order-resp
- name: AssetExchangeRateResponse
  property_count: 5
  slug: btse-asset-exchange-rate-response
- name: ClosePositionResp
  property_count: 20
  slug: btse-close-position-resp
- name: Conditional
  property_count: 12
  slug: btse-conditional
- name: ConvertRequest
  property_count: 3
  slug: btse-convert-request
- name: CreateAddressRequest
  property_count: 3
  slug: btse-create-address-request
- name: CreateOrderRequest
  property_count: 15
  slug: btse-create-order-request
- name: DefaultResponse
  property_count: 5
  slug: btse-default-response
- name: DepositInvestmentRequest
  property_count: 4
  slug: btse-deposit-investment-request
- name: ExchangeInfoResponse
  property_count: 5
  slug: btse-exchange-info-response
- name: FundingRateHistoryResponse
  property_count: 5
  slug: btse-funding-rate-history-response
- name: FuturesOrderResponse
  property_count: 24
  slug: btse-futures-order-response
- name: FuturesUserTrade
  property_count: 21
  slug: btse-futures-user-trade
- name: InvestmentHistoryResponse
  property_count: 4
  slug: btse-investment-history-response
- name: InvestmentOrder
  property_count: 16
  slug: btse-investment-order
- name: InvestmentProduct
  property_count: 12
  slug: btse-investment-product
- name: MarketRiskLimitArrayResponse
  property_count: 5
  slug: btse-market-risk-limit-array-response
- name: MarketsResponse
  property_count: 5
  slug: btse-markets-response
- name: OHLCVResponse
  property_count: 5
  slug: btse-ohlcvresponse
- name: OpenOrderResponse
  property_count: 26
  slug: btse-open-order-response
- name: OrderResp
  property_count: 45
  slug: btse-order-resp
- name: OrderResponse
  property_count: 29
  slug: btse-order-response
- name: OTCAcceptQuoteRequest
  property_count: 3
  slug: btse-otcaccept-quote-request
- name: OTCMarketResponse
  property_count: 5
  slug: btse-otcmarket-response
- name: OTCQuoteResponse
  property_count: 5
  slug: btse-otcquote-response
- name: OTCRequestQuoteRequest
  property_count: 6
  slug: btse-otcrequest-quote-request
- name: PlaceOrderResp
  property_count: 23
  slug: btse-place-order-resp
- name: PositionResp
  property_count: 21
  slug: btse-position-resp
- name: Position
  property_count: 21
  slug: btse-position
- name: QueryOrderResp
  property_count: 40
  slug: btse-query-order-resp
- name: QueryOrderResponse
  property_count: 27
  slug: btse-query-order-response
- name: RedeemInvestmentRequest
  property_count: 2
  slug: btse-redeem-investment-request
- name: RenewInvestmentRequest
  property_count: 2
  slug: btse-renew-investment-request
- name: Ticker24HrFullArrayResponse
  property_count: 5
  slug: btse-ticker24-hr-full-array-response
- name: TradeHistoryResp
  property_count: 17
  slug: btse-trade-history-resp
- name: TransferRequest
  property_count: 4
  slug: btse-transfer-request
- name: Twap
  property_count: 14
  slug: btse-twap
- name: UserTrade
  property_count: 10
  slug: btse-user-trade
- name: WithdrawRequest
  property_count: 7
  slug: btse-withdraw-request
jsonld:
- class_count: 120
  name: Btse Context
  property_count: 279
  slug: btse-context
layout: provider
modified: '2026-10-13'
name: BTSE
nav: Providers
network: true
overview: 'BTSE publishes 8 API contracts indexed on the [APIs.io](https://apis.io/) network, including Account API, Earn API, Markets API, and 5 more. Tagged areas include Company, Cryptocurrency, Exchange, Trading, and Digital Assets.


  The BTSE catalog on APIs.io includes 3 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BTSE''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, API reference, support, and 28 more developer resources.'
random_paper: 30
rate_limits:
- limit_count: 4
  name: BTSE Rate Limits
  slug: btse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: BTSE API Rules
  rule_count: 15
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 2
  slug: btse-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 20.6
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.69
  coverage:
    artifact_dirs: 33
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 55.8
    discoverability: 78.6
    operational_transparency: 47.6
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 12.5
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/btse/btse-2026-11-03T122724.png
security:
- kind: authentication
  name: BTSE Authentication
  slug: btse-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: BTSE Domain Security
  slug: btse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: btse
tags:
- Company
- Cryptocurrency
- Exchange
- Trading
- Digital Assets
- Futures
- WebSocket
website: https://www.btse.com
---
