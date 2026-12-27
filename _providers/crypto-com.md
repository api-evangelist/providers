---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: WebSocket API for the Crypto.com Exchange, split into a Market Data stream (public channels for book, ticker, trade, candlestick, index, mark price, settlement, funding and open interest) and a User A
  name: Crypto.com Exchange WebSocket API v1
  slug: cryptocom-exchange-websocket-api-v1
- description: FIX 4.4-based API for institutional order entry, market data and drop copy on the Crypto.com Exchange, with tags borrowed from later FIX versions. Covers Logon/Logout, NewOrderSingle, MassOrder, Order
  name: Crypto.com Exchange FIX API
  slug: cryptocom-exchange-fix-api
- description: Merchant payments API for accepting cryptocurrency payments, issuing refunds, running subscriptions and recurring invoices, managing customers, products and sub-merchants, and reading transaction hist
  name: Crypto.com Pay API
  slug: cryptocom-pay-api
- description: On-chain developer platform service API for Cronos EVM and Cronos zkEVM, exposing native and ERC-20 token balances and transfers, smart contract ABI and bytecode lookup, transaction and block queries,
  name: Crypto.com Developer Platform API
  slug: cryptocom-developer-platform-api
- baseURL: https://api.crypto.com/exchange/v1
  baseurl_source: declared
  description: 'Retrieve real-time and historical snapshots of wallet balances, open positions, margin requirements, and collateral status. Use these endpoints to monitor account health, risk exposure, and available '
  name: Crypto.com Account Balance and Positions API
  phrasing_intents:
  - id: privateUserBalance
    intent: Get my wallet balance
    question: What is my current wallet balance?
  - id: privateUserBalanceHistory
    intent: Get my balance history
    question: How has my wallet balance changed over time?
  - id: privateGetAccounts
    intent: List my accounts and sub-accounts
    question: What accounts and sub-accounts do I have?
  - id: privateCreateSubaccountTransfer
    intent: Transfer between sub-accounts
    question: Can I move funds between my sub-accounts?
  - id: privateGetSubaccountBalances
    intent: Get balances of all sub-accounts
    question: What are the balances of all my sub-accounts?
  - id: privateGetPositions
    intent: Get my open positions
    question: What positions do I currently hold?
  - id: privateGetFeeCreditBalances
    intent: Get my fee credit balance
    question: How much fee credit do I have left?
  phrasing_ops: 7
  slug: crypto-com-account-balance-and-positions-api
- baseURL: https://api.crypto.com/exchange/v1
  baseurl_source: declared
  description: 'Advanced Order Management provides trigger orders and multi-leg execution strategies beyond basic LIMIT and MARKET orders. Use these endpoints for conditional order execution based on price triggers. '
  name: Crypto.com Advanced Order Management API
  phrasing_intents:
  - id: privateAdvancedCreateOrder
    intent: Place a trigger order
    question: How do I set a stop loss or take profit trigger order?
  - id: privateAdvancedAmendOrder
    intent: Amend a trigger order
    question: Can I change the price of a trigger order after placing it?
  - id: privateAdvancedCreateOco
    intent: Place an OCO order
    question: How do I place a stop loss and take profit as an OCO pair?
  - id: privateAdvancedCancelOco
    intent: Cancel an OCO order
    question: How do I cancel an OCO order I placed?
  - id: privateAdvancedCreateOto
    intent: Place an OTO order
    question: How do I place a limit order that triggers a stop loss when it fills?
  - id: privateAdvancedCancelOto
    intent: Cancel an OTO order
    question: How do I cancel an OTO order I placed?
  - id: privateAdvancedCreateOtoco
    intent: Place a one-triggers-a-one-cancels-the-other order
    question: How do I set up stop and take-profit orders that trigger when my main order fills?
  - id: privateAdvancedCancelOtoco
    intent: Cancel a SpotAttach or DerivAttach order
    question: How do I cancel a SpotAttach or DerivAttach OTOCO order?
  phrasing_ops: 16
  slug: crypto-com-advanced-order-management-api
- baseURL: https://api.crypto.com/exchange/v1
  baseurl_source: declared
  description: Manages the user's wallet. Most of the endpoints are only available at master account level. Some endpoints requires Withdrawal setting to be enabled for your API Key. If you do not see the option whe
  name: Crypto.com Crypto Wallet API
  phrasing_intents:
  - id: privateCreateWithdrawal
    intent: Withdraw crypto from my wallet
    question: How do I withdraw crypto from my wallet?
  - id: privateGetCurrencyNetworks
    intent: List networks available for a currency
    question: Which networks can I send a given token on?
  - id: privateGetDepositAddress
    intent: Get a deposit address for a currency
    question: Where should I send crypto to deposit it?
  - id: privateGetDepositHistory
    intent: List my deposit history
    question: What deposits have come into my wallet?
  - id: privateGetWithdrawalHistory
    intent: List my withdrawal history
    question: What withdrawals have I made?
  phrasing_ops: 5
  slug: crypto-com-crypto-wallet-api
- baseURL: https://api.crypto.com/exchange/v1
  baseurl_source: declared
  description: Manages the user's fiat wallet. Most of the endpoints are only available at master account level. Some endpoints requires Withdrawal setting to be enabled for your API Key. If you do not see the optio
  name: Crypto.com Fiat Wallet API
  phrasing_intents:
  - id: privateFiatFiatAccess
    intent: Check fiat deposit and withdrawal access
    question: Which fiat currencies and payment networks can my user deposit or withdraw?
  - id: privateFiatFiatDepositInfo
    intent: Get fiat deposit bank details
    question: What bank details do I need to deposit fiat into my account?
  - id: privateFiatFiatDepositHistory
    intent: List fiat deposit history
    question: Where are my fiat deposits on Crypto.com?
  - id: privateFiatFiatWithdrawHistory
    intent: List fiat withdrawal history
    question: Where did I withdraw fiat?
  - id: privateFiatFiatCreateWithdraw
    intent: Request a fiat withdrawal
    question: How do I withdraw fiat to my bank?
  - id: privateFiatFiatGetPlaidToken
    intent: Get a Plaid link token for a bank
    question: How do I start linking a bank account?
  - id: privateFiatFiatTransactionQuota
    intent: Get a payment network's transaction quota
    question: What is the transaction quota for a payment network?
  - id: privateFiatFiatTransactionLimit
    intent: Get a payment network's transaction limits
    question: What are the daily and monthly limits on a payment network?
  phrasing_ops: 10
  slug: crypto-com-fiat-wallet-api
- baseURL: https://api.crypto.com/exchange/v1
  baseurl_source: declared
  description: OTC RFQ (Request For Quote) enables takers to request block trade quotes from multiple liquidity providers, evaluate received quotes, and execute trades at the best available price. This workflow is d
  name: Crypto.com OTC RFQ for Taker API
  phrasing_intents:
  - id: privateOtcRequestQuote
    intent: Request an OTC quote
    question: How do I request a quote for an OTC trade?
  - id: privateOtcGetOtcInstruments
    intent: List OTC instruments
    question: Which instruments can I request OTC quotes for?
  - id: privateOtcGetOpenQuoteRequests
    intent: List my open OTC quote requests
    question: What OTC quote requests have I made that are still open?
  - id: privateOtcGetOpenQuotes
    intent: List my open OTC quotes
    question: Which OTC quotes have been sent to me and are still active?
  - id: privateOtcGetQuoteHistory
    intent: List my OTC quote history
    question: What OTC quotes have I received in the past?
  - id: privateOtcGetQuoteRequestHistory
    intent: List my closed OTC quote requests
    question: Which OTC quote requests of mine have been completed or rejected?
  - id: privateOtcRequestDeal
    intent: Request an OTC deal
    question: How do I request an OTC deal after getting a quote?
  - id: privateOtcGetOpenDeals
    intent: List my open OTC deals
    question: What OTC deals have I requested that are still open?
  phrasing_ops: 11
  slug: crypto-com-otc-rfq-for-taker-api
- baseURL: https://api.crypto.com/exchange/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Reference and market data endpoints provide public, unauthenticated access to instrument metadata, real-time market data, and historical pricing information. These endpoints form the foundation for pr
  name: Crypto.com Reference and Market Data API
  phrasing_intents:
  - id: publicGetRiskParameters
    intent: Get Smart Cross margin risk parameters
    question: What risk parameters does Smart Cross margin use?
  - id: publicGetInstruments
    intent: List supported instruments
    question: Which instruments can I trade on Crypto.com?
  - id: publicGetBook
    intent: Get the order book for an instrument
    question: What are the best bid and ask prices for an instrument?
  - id: publicGetCandlestick
    intent: Get candlestick history for an instrument
    question: What were the hourly candlesticks for BTCUSD-PERP last week?
  - id: publicGetTrades
    intent: Get recent public trades for an instrument
    question: What trades have happened on an instrument recently?
  - id: publicGetTickers
    intent: Get ticker prices for instruments
    question: What is the current best bid and ask for BTCUSD-PERP?
  - id: publicGetValuations
    intent: Get valuation data for an instrument
    question: What is the mark price of a contract?
  - id: publicGetExpiredSettlementPrice
    intent: Get settlement prices of expired contracts
    question: What were the settlement prices of expired futures contracts?
  phrasing_ops: 9
  slug: crypto-com-reference-and-market-data-api
- baseURL: https://api.crypto.com/exchange/v1
  baseurl_source: declared
  description: 'Stake crypto assets on-chain to earn rewards directly from the Exchange. Staking locks your tokens for a period, during which you earn periodic rewards. Liquid staking tokens (e.g., CDCETH) allow you '
  name: Crypto.com Staking API
  phrasing_intents:
  - id: publicStakingGetConversionRate
    intent: Get the staked-to-liquid token conversion rate
    question: How many liquid staking tokens do I get for each staked token?
  - id: privateStakingStake
    intent: Stake tokens on the exchange
    question: How do I stake tokens on the Crypto.com Exchange?
  - id: privateStakingUnstake
    intent: Unlock staked tokens
    question: How do I unlock staked tokens?
  - id: privateStakingGetStakingPosition
    intent: Get my total staking position
    question: How much of each token do I have staked?
  - id: privateStakingGetStakingInstruments
    intent: List staking instruments
    question: Which tokens can I stake on the exchange?
  - id: privateStakingGetOpenStake
    intent: List pending stake and unstake requests
    question: Are there any stake or unstake requests still pending?
  - id: privateStakingGetStakeHistory
    intent: Get my stake and unstake request history
    question: What stake and unstake requests have I made?
  - id: privateStakingGetRewardHistory
    intent: Get my staking reward history
    question: How much staking reward have I earned?
  phrasing_ops: 11
  slug: crypto-com-staking-api
- baseURL: https://api.crypto.com/exchange/v1
  baseurl_source: declared
  description: Private trading endpoints manage order placement and lifecycle. All order operations (create, amend, cancel) are asynchronous — the REST response confirms the request was received, but order lifecycle
  name: Crypto.com Trading API
  phrasing_intents:
  - id: privateCreateOrder
    intent: Place a buy or sell order
    question: How do I place a market or limit order on Crypto.com?
  - id: privateAmendOrder
    intent: Amend an existing order
    question: Can I change an order I already placed?
  - id: privateCancelOrder
    intent: Cancel an order
    question: How do I cancel a single order I placed?
  - id: privateCancelAllOrders
    intent: Cancel all orders for an instrument
    question: Can I cancel every order I have open for one instrument at once?
  - id: privateClosePosition
    intent: Close a position
    question: How do I close an open position on an instrument?
  - id: privateGetOpenOrders
    intent: List my open orders
    question: Which of my orders are still open?
  - id: privateGetOrderDetail
    intent: Get an order's detail
    question: What is the status of one specific order?
  - id: privateCreateOrderList
    intent: Place a list of orders
    question: Can I submit several orders in one request?
  phrasing_ops: 19
  slug: crypto-com-trading-api
- baseURL: https://api.crypto.com/exchange/v1
  baseurl_source: declared
  description: 'Manage automated trading bots including DCA (Dollar-Cost Averaging), TWAP (Time-Weighted Average Price), GRID, and Funding Arbitrage strategies. ## Bot Types | Type | Description | |------|-----------'
  name: Crypto.com Trading Bot API
  phrasing_intents:
  - id: privateBotCreateTradingBot
    intent: Create a trading bot
    question: How do I set up a DCA bot to buy crypto at regular intervals?
  - id: privateBotUpdateTradingBot
    intent: Update a trading bot's settings
    question: Can I change the settings of a bot that is already running?
  - id: privateBotTerminateTradingBot
    intent: Terminate a trading bot
    question: How do I stop a trading bot and cancel its open orders?
  - id: privateBotPauseTradingBot
    intent: Pause a trading bot
    question: Can I pause a running bot without terminating it?
  - id: privateBotResumeTradingBot
    intent: Resume a paused trading bot
    question: How do I restart a bot I paused?
  - id: privateBotGetTradingBots
    intent: List my trading bots
    question: Which trading bots do I have set up?
  - id: privateBotGetTradingBotExecutions
    intent: Get a bot's order history
    question: What orders has a specific bot placed?
  phrasing_ops: 7
  slug: crypto-com-trading-bot-api-api
- baseURL: https://api.crypto.com/exchange/v1
  baseurl_source: declared
  description: History will be stored for recent 6 months record only. For records over 6 months, please contact our support team.
  name: Crypto.com Transaction History API
  phrasing_intents:
  - id: privateGetOrderDetail
    intent: Get a single order's details
    question: How do I look up one order by its ID?
  - id: privateGetOrderHistory
    intent: Get the order history for an instrument
    question: What has been the history of all orders placed on an instrument?
  - id: privateGetTrades
    intent: Get executed trades for an instrument
    question: Which trades have actually executed on an instrument?
  - id: privateGetTransactions
    intent: Get recent account transactions
    question: What recent transactions have happened on my account?
  phrasing_ops: 4
  slug: crypto-com-transaction-history-api
artifact_total: 27
asyncapis:
- description: ''
  name: Crypto Com Event Surface
  slug: crypto-com-event-surface
collections:
- collection_type: open
  name: Crypto.com Exchange API v1
  slug: open-crypto-com-exchange
common:
- group: other
  href: https://artifacts.apis.io/crypto-com/capabilities/crypto-com-capability-edges.yml
  title: Crypto.com Business Capability Map
  type: CapabilityMap
  url: capabilities/crypto-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/crypto-com/security/crypto-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/crypto-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/crypto-com/security/crypto-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crypto-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crypto.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://exchange-developer.crypto.com/exchange/v1
- group: docs
  title: ''
  type: Documentation
  url: https://exchange-developer.crypto.com/exchange/v1/docs/api/rest-introduction
- group: docs
  title: ''
  type: APIReference
  url: https://exchange-developer.crypto.com/exchange/v1/docs/api/rest/crypto-com-exchange-api-v-1
- group: start
  title: ''
  type: GettingStarted
  url: https://exchange-developer.crypto.com/exchange/v1/docs/api/rest-common-api-reference
- group: operate
  title: ''
  type: Support
  url: https://help.crypto.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.crypto.com/en/
- group: company
  title: ''
  type: Blog
  url: https://crypto.com/en/product-news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/crypto-com
- group: commercial
  title: ''
  type: Pricing
  url: https://crypto.com/exchange/fee
- group: start
  title: ''
  type: SignUp
  url: https://crypto.com/exchange/signup
- group: start
  title: ''
  type: Login
  url: https://crypto.com/exchange/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crypto.com/exchange/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crypto.com/en/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.crypto.com/
- group: operate
  href: https://artifacts.apis.io/crypto-com/changelog/crypto-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crypto-com-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://exchange-developer.crypto.com/exchange/v1/docs/api/rest-breaking-change-schedule
- group: auth
  title: ''
  type: Security
  url: https://help.crypto.com/en/articles/9154034-vulnerability-disclosure-and-bug-bounty
- group: auth
  title: ''
  type: Compliance
  url: https://crypto.com/en/security
- group: docs
  href: https://artifacts.apis.io/crypto-com/openapi/_original/crypto-com-exchange-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/crypto-com-exchange-openapi.yml
- group: agent
  href: https://artifacts.apis.io/crypto-com/mcp/crypto-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crypto-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/crypto-com/mcp/crypto-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/crypto-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/crypto-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/crypto-com/cli/crypto-com-cli.yml
  title: ''
  type: CLI
  url: cli/crypto-com-cli.yml
- group: build
  href: https://artifacts.apis.io/crypto-com/packages/crypto-com-packages.yml
  title: ''
  type: Packages
  url: packages/crypto-com-packages.yml
- group: build
  href: https://artifacts.apis.io/crypto-com/packages/crypto-com-packages.yml
  title: ''
  type: SDKs
  url: packages/crypto-com-packages.yml
- group: agent
  href: https://artifacts.apis.io/crypto-com/llms/crypto-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crypto-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/crypto-com/authentication/crypto-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crypto-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/crypto-com/conventions/crypto-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crypto-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/crypto-com/conventions/crypto-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/crypto-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/crypto-com/errors/crypto-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/crypto-com-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/crypto-com/rate-limits/crypto-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crypto-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crypto-com/plans/crypto-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crypto-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/crypto-com/lifecycle/crypto-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crypto-com-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/crypto-com/sandbox/crypto-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/crypto-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/crypto-com/asyncapi/crypto-com-event-surface.yml
  title: ''
  type: Webhooks
  url: asyncapi/crypto-com-event-surface.yml
- group: design
  href: https://artifacts.apis.io/crypto-com/conformance/crypto-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crypto-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/crypto-com/security/crypto-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crypto-com-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://crypto.com/en/security
- group: auth
  href: https://artifacts.apis.io/crypto-com/security/crypto-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crypto-com-domain-security.yml
- group: design
  href: https://artifacts.apis.io/crypto-com/data-model/crypto-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crypto-com-data-model.yml
- group: other
  href: https://artifacts.apis.io/crypto-com/overlays/crypto-com-exchange-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crypto-com-exchange-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/crypto-com/deprecation/crypto-com-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/crypto-com-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/crypto-com/compliance/crypto-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/crypto-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/crypto-com/eligibility/crypto-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crypto-com-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/crypto-com/crypto-agent-trading
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/crypto-com/cdcx-cli
created: '2026-08-11'
description: 'Crypto.com is a cryptocurrency exchange, brokerage and payments company serving retail and institutional customers across spot, margin and derivatives trading, staking, custody, card and payment acceptance, and on-chain development on the Cronos EVM and Cronos zkEVM networks. Its public developer surface spans four programmable products: the Crypto.com Exchange API v1 (REST, WebSocket and FIX 4.4) for market data, order entry, advanced OCO/OTO/OTOCO orders, trading bots, portfolio, wallet and staking operations; the Crypto.com Pay API for merchant payment acceptance, refunds, subscriptions and invoicing with webhooks and idempotent refunds; the Crypto.com Developer Platform API for Cronos tokens, contracts, transactions, blocks, wallets, CronosID and DeFi; and an agent layer consisting of a published MCP server, an agent-first Rust CLI, and provider-authored Agent Skills for trading through the Crypto.com App and Exchange.'
finops:
- has_sources: true
  method: derived
  name: Crypto.com Finops
  primary_unit: ''
  service_category: ''
  slug: crypto-com-finops
  template: true
image: https://crypto.com/images/meta-og/listing.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 9 tools listed.
  name: Crypto.com MCP Server
  slug: cdcx
modified: '2026-09-16'
name: Crypto.com
nav: Providers
network: true
overview: 'Crypto.com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account Balance and Positions API, Advanced Order Management API, Crypto Wallet API, and 11 more. Tagged areas include Cryptocurrency, Cryptocurrency Exchange, Trading, Derivatives, and Market Data.


  The Crypto.com catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Crypto.com''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 43 more developer resources.'
plans:
- name: Crypto.com Plans Pricing
  plan_count: 0
  slug: crypto-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 11
  name: Crypto.com Rate Limits
  slug: crypto-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Crypto.com API Rules
  rule_count: 52
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 6
  slug: crypto-com-rules
score:
  band: strong
  composite: 66.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 20.6
      score: 41.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.34
  coverage:
    artifact_dirs: 38
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 55.2
    developer_ergonomics: 86.0
    discoverability: 63.3
    operational_transparency: 90.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 66.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 41.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/crypto-com/crypto-com-2026-08-17T080411.png
security:
- kind: authentication
  name: Crypto.com Authentication
  slug: crypto-com-authentication
  summary_line: apiKey/http/custom-hmac · 6 schemes
- kind: domain-security
  name: Crypto.com Domain Security
  slug: crypto-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Crypto.com Vulnerability Disclosure
  slug: crypto-com-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Crypto.com Trust Center
  slug: crypto-com-trust-center
  summary_line: ISO 27001, PCI DSS
skill_count: 2
skills:
- name: crypto-com-app
  slug: crypto-com-app
  url: https://artifacts.apis.io/crypto-com/skills/crypto-com-app.md
- name: crypto-com-exchange
  slug: crypto-com-exchange
  url: https://artifacts.apis.io/crypto-com/skills/crypto-com-exchange.md
slug: crypto-com
tags:
- Cryptocurrency
- Cryptocurrency Exchange
- Trading
- Derivatives
- Market Data
- Digital Assets
- Payments
- Merchant Payments
- Blockchain
- cronos
- DeFi
- Staking
- Fintech
- MCP
- Agent-Native
website: https://crypto.com/
---
