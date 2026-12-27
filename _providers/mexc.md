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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 4
  name: MEXC Agentic Access
  operation_count: 142
  slug: mexc-agentic-access
  summary_line: 142 operations · 49 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: The MEXC Spot WebSocket Streams deliver real-time market data and user account updates via persistent WebSocket connections. Public channels provide ticker data, order book depth, trade feeds, and kli
  name: MEXC Spot WebSocket Streams
  slug: spot-websocket-streams
- description: The MEXC Futures WebSocket API streams real-time derivatives market data and account events over persistent WebSocket connections. Public channels include ticker data, trade transactions, order book d
  name: MEXC Futures WebSocket API
  slug: futures-websocket-api
- description: 'The MEXC Broker API enables institutional partners to manage sub-accounts and provide trading services to their users. MEXC supports three broker modes: API Broker for copy-trading and trading bot pla'
  name: MEXC Broker API
  slug: broker-api
- baseURL: https://contract.mexc.com
  baseurl_source: contract
  description: The Accounts and Transactions API from MEXC — 59 operation(s) for accounts and transactions.
  name: MEXC Accounts and Transactions API
  phrasing_intents:
  - id: assets
    intent: List my account assets
    question: What assets do I hold across all currencies?
  - id: assetbycurrency
    intent: Get my balance in one currency
    question: How much USDT do I have in my account?
  - id: transferrecord
    intent: List my transfer history
    question: Where have I moved funds to or from my account?
  - id: fundingrecords
    intent: List my funding history
    question: What funding payments have I received or paid?
  - id: openorders
    intent: List my open orders
    question: Which of my orders are still open?
  - id: open_orders
    intent: List my closed orders
    question: What orders have I closed recently?
  - id: historyorders
    intent: List my order history
    question: What has my order history looked like over time?
  - id: externalbyexternaloid
    intent: Look up a futures order by external id
    question: Can I find a single BTC_USDT futures order using the external order id my own system assigned?
  phrasing_ops: 59
  slug: mexc-accounts-and-transactions-api
- baseURL: https://api.mexc.com
  baseurl_source: declared
  conformant_ops: 0
  description: The EFT API from MEXC — 1 operation(s) for eft.
  name: MEXC EFT API
  phrasing_intents:
  - id: etf_info
    intent: Get ETF information
    question: What is the latest info on the ETFs available on MEXC?
  phrasing_ops: 1
  slug: mexc-eft-api
- baseURL: https://api.mexc.com
  baseurl_source: declared
  description: The Margin API from MEXC — 14 operation(s) for margin.
  name: MEXC Margin API
  phrasing_intents:
  - id: change_trade_mode
    intent: Switch margin trade mode
    question: How do I switch a margin account between cross and isolated mode?
  - id: margin_account_new_order
    intent: Place a margin order
    question: How do I buy or sell a coin on margin?
  - id: margin_account_cancel_order
    intent: Cancel a margin order
    question: How do I cancel a margin order I no longer want?
  - id: query_margin_account_s_order
    intent: Get a margin order
    question: What is the status of one margin order?
  - id: margin_account_borrow
    intent: Borrow on margin
    question: How do I borrow funds on margin to trade?
  - id: query_loan_record
    intent: List margin loans
    question: Which coins have I borrowed on margin?
  - id: margin_account_repay
    intent: Repay a margin loan
    question: How do I pay back borrowed funds on margin?
  - id: query_repay_record
    intent: List margin repayments
    question: Which borrowed funds have I repaid on margin?
  phrasing_ops: 19
  slug: mexc-margin-api
- baseURL: https://api.mexc.com
  baseurl_source: declared
  description: The Market Date Endpoints API from MEXC — 13 operation(s) for market date endpoints.
  name: MEXC Market Date Endpoints API
  phrasing_intents:
  - id: test_connectivity
    intent: Test the API server is reachable
    question: Is the MEXC API server up and reachable?
  - id: check_server_time
    intent: Get the exchange server time
    question: What time does the MEXC exchange server think it is?
  - id: exchange_information
    intent: Get exchange information
    question: What is the exchange's current status and limits?
  - id: order_book
    intent: Get the order book for a symbol
    question: What are the current buy and sell orders for BTC/USDT?
  - id: recent_trades_list
    intent: List recent trades for a symbol
    question: What were the most recent trades on BTC/USDT?
  - id: old_trade_lookup
    intent: Look up historical trades for a symbol
    question: Can I fetch trades from a past date for BTC/USDT?
  - id: compressed_aggregate_trades_list
    intent: Get compressed aggregate trades for a symbol
    question: Can I get compressed trade aggregates for BTC/USDT?
  - id: kline_candlestick_data
    intent: Get candlestick data for a symbol
    question: What are the OHLC candles for BTC/USDT on 1-hour intervals?
  phrasing_ops: 13
  slug: mexc-market-date-endpoints-api
- baseURL: https://api.mexc.com
  baseurl_source: declared
  description: The Parent child account API from MEXC — 6 operation(s) for parent child account.
  name: MEXC Parent child account API
  phrasing_intents:
  - id: new_virtualsubaccount
    intent: Create a virtual sub-account
    question: How do I create a virtual sub-account under my master account?
  - id: query_sub_account_list
    intent: List sub-accounts
    question: Which sub-accounts exist under my master account?
  - id: new_sub_account_apikey
    intent: Create an API key for a sub-account
    question: How do I generate a new API key for a sub-account?
  - id: query_sub_account_apikey
    intent: Get an API key for a sub-account
    question: What API key has been issued to a particular sub-account?
  - id: delete_sub_account_apikey
    intent: Delete an API key from a sub-account
    question: How do I revoke an API key from a sub-account?
  - id: sub_account_universaltransfer
    intent: Transfer funds between sub-accounts
    question: How do I move funds from one sub-account to another?
  - id: query_sub_account_universaltransfer_record
    intent: List sub-account universal transfers
    question: How do I see transfers between my sub-accounts?
  - id: enable_futures_for_sub_account
    intent: Enable futures for a sub-account
    question: How do I turn on futures trading for a sub-account?
  phrasing_ops: 9
  slug: mexc-parent-child-account-api
- baseURL: https://contract.mexc.com
  baseurl_source: contract
  description: The Quote API from MEXC — 12 operation(s) for quote.
  name: MEXC Quote API
  phrasing_intents:
  - id: ping
    intent: Ping the contract API
    question: Is the MEXC Futures contract API up?
  - id: contractdetail
    intent: Get contract details
    question: What are the details of a perpetual futures contract?
  - id: depthbysymbol
    intent: List supported currencies for contracts
    question: Which currencies are supported for perpetual futures contracts?
  - id: fundingratebysymbol
    intent: Get a contract's funding rate
    question: What is the current funding rate for a contract?
  - id: klinebysymbol
    intent: Get candlesticks for a contract
    question: Can I get candlestick data for a perpetual futures contract?
  - id: indexpriceklinebysymbol
    intent: Get index price candlesticks
    question: Can I chart the index price of a contract?
  - id: fairpriceklinebysymbol
    intent: Get fair price candlesticks
    question: Can I chart a contract's fair price over time?
  - id: dealsbysymbol
    intent: Get recent contract trades
    question: What recent trades have happened on a contract?
  phrasing_ops: 12
  slug: mexc-quote-api
- baseURL: https://api.mexc.com
  baseurl_source: declared
  description: The Rebate API from MEXC — 4 operation(s) for rebate.
  name: MEXC Rebate API
  phrasing_intents:
  - id: get_rebate_history_records
    intent: Get rebate history
    question: How much rebate have I earned over time?
  - id: get_rebate_records_detail
    intent: Get rebate records for a period
    question: What rebate did I earn on a specific date?
  - id: get_self_rebate_records_detail
    intent: Get my own rebate records
    question: How much rebate have I earned as a self-referred user?
  - id: query_refercode
    intent: Get my referral code
    question: What is my referral code?
  phrasing_ops: 4
  slug: mexc-rebate-api
- baseURL: https://api.mexc.com
  baseurl_source: declared
  description: The Spot Account/Trade API from MEXC — 8 operation(s) for spot account/trade.
  name: MEXC Spot Account/Trade API
  phrasing_intents:
  - id: test_new_order
    intent: Test a new order without placing it
    question: Can I test a buy or sell order before actually placing it?
  - id: new_order
    intent: Place a new order
    question: How do I buy or sell a coin on MEXC?
  - id: cancel_orde
    intent: Cancel an order
    question: How do I cancel an order I no longer want?
  - id: query_order
    intent: Look up one order
    question: Has my order been filled yet?
  - id: cancel_all_open_orders_on_a_symbol
    intent: Cancel all open orders on a symbol
    question: Can I clear every open order on one coin at once?
  - id: current_open_orders
    intent: List my open orders
    question: Which of my orders are still open?
  - id: all_orders
    intent: List all my orders
    question: What has my account traded recently?
  - id: account_information
    intent: Get my account balance and settings
    question: What is my current balance and account status?
  phrasing_ops: 12
  slug: mexc-spot-account-trade-api
- baseURL: https://api.mexc.com
  baseurl_source: declared
  description: The Wallet API from MEXC — 10 operation(s) for wallet.
  name: MEXC Wallet API
  phrasing_intents:
  - id: withdraw_apply
    intent: Withdraw funds from my wallet
    question: How do I withdraw crypto from my MEXC wallet?
  - id: query_deposit_hisrec
    intent: List my deposit history
    question: Which deposits have come into my wallet?
  - id: query_all_coins
    intent: List all supported coins and networks
    question: Which coins and networks can I deposit or withdraw?
  - id: get_listen_key
    intent: Get a listen key for sub-accounts
    question: How do I get a listen key for a sub-account?
  - id: transfer
    intent: Transfer funds between account types
    question: How do I move funds from spot to futures?
  - id: transfer_record
    intent: List my account transfers
    question: What transfers have happened between my spot and futures accounts?
  - id: withdraw_history
    intent: List my withdrawal history
    question: Which withdrawals have I made?
  - id: query_transfer_by_tranid
    intent: Look up a transfer by transaction ID
    question: How do I check whether a transfer went through?
  phrasing_ops: 13
  slug: mexc-wallet-api
artifact_total: 51
collections:
- collection_type: open
  name: MEXC Futures REST API v1 Accounts and Transactions API
  slug: open-mexc-accounts-and-transactions-api
- collection_type: open
  name: MEXC Futures REST API v1 Accounts and Transactions EFT API
  slug: open-mexc-eft-api
- collection_type: open
  name: MEXC Futures REST API v1 Accounts and Transactions Margin API
  slug: open-mexc-margin-api
- collection_type: open
  name: MEXC Futures REST API v1 Accounts and Transactions Market Date Endpoints API
  slug: open-mexc-market-date-endpoints-api
- collection_type: open
  name: MEXC Futures REST API v1 Accounts and Transactions Parent child account API
  slug: open-mexc-parent-child-account-api
- collection_type: open
  name: MEXC Futures REST API v1 Accounts and Transactions Quote API
  slug: open-mexc-quote-api
- collection_type: open
  name: MEXC Futures REST API v1 Accounts and Transactions Rebate API
  slug: open-mexc-rebate-api
- collection_type: open
  name: MEXC Futures REST API v1 Accounts and Transactions Spot Account/Trade API
  slug: open-mexc-spot-account-trade-api
- collection_type: open
  name: MEXC Futures REST API v1 Accounts and Transactions Wallet API
  slug: open-mexc-wallet-api
common:
- group: design
  href: https://artifacts.apis.io/mexc/rules/mexc-rules.yml
  title: ''
  type: Spectral
  url: rules/mexc-rules.yml
- group: design
  href: https://artifacts.apis.io/mexc/rules/mexc-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/mexc-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/mexc/vocabulary/mexc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mexc-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mexc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mexc/conformance/mexc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mexc-conformance.yml
- group: other
  href: https://artifacts.apis.io/mexc/overlays/mexc-accounts-and-transactions-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mexc-accounts-and-transactions-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mexc/llms/mexc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mexc-llms.txt
- group: agent
  href: https://artifacts.apis.io/mexc/well-known/mexc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mexc-well-known.yml
- group: other
  href: https://artifacts.apis.io/mexc/hosts/mexc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mexc-hosts.yml
- group: build
  href: https://artifacts.apis.io/mexc/integrations/mexc-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mexc-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mexc/vendors/mexc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mexc-vendors.yml
- group: build
  href: https://artifacts.apis.io/mexc/packages/mexc-packages.yml
  title: ''
  type: Packages
  url: packages/mexc-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mexc.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mexc.com/privacypolicy
- group: start
  title: ''
  type: Login
  url: https://www.mexc.com/login
- group: company
  title: ''
  type: Blog
  url: https://blog.mexc.com/
- group: other
  href: https://artifacts.apis.io/mexc/capabilities/mexc-capability-edges.yml
  title: MEXC Business Capability Map
  type: CapabilityMap
  url: capabilities/mexc-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.mexc.com/
- group: agent
  href: https://artifacts.apis.io/mexc/agentic-access/mexc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mexc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mexc/security/mexc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mexc-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mexc/authentication/mexc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mexc-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.mexc.com/mexc-api
- group: docs
  title: ''
  type: Documentation
  url: https://mexcdevelop.github.io/apidocs/spot_v3_en/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mexc.com/api-docs/spot-v3/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mexcdevelop
- group: build
  title: ''
  type: SDKs
  url: https://github.com/mexcdevelop/mexc-api-sdk
- group: commercial
  href: https://artifacts.apis.io/mexc/plans/mexc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mexc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mexc/rate-limits/mexc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mexc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mexc/finops/mexc-finops.yml
  title: ''
  type: FinOps
  url: finops/mexc-finops.yml
- group: other
  title: ''
  type: Announcements
  url: https://www.mexc.com/announcements/api-updates
- group: operate
  title: ''
  type: Support
  url: https://t.me/MEXC_API
- group: design
  href: https://artifacts.apis.io/mexc/json-ld/mexc-jsonld.json
  title: ''
  type: JSONLD
  url: json-ld/mexc-jsonld.json
- group: design
  href: https://artifacts.apis.io/mexc/vocabulary/mexc-vocabulary.json
  title: ''
  type: Vocabulary
  url: vocabulary/mexc-vocabulary.json
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.mexc.com/feed/
created: '2026-06-13'
description: MEXC is a global cryptocurrency exchange providing REST and WebSocket APIs for spot trading, perpetual futures, market data, order management, account management, and wallet operations across 1,200+ trading pairs. MEXC supports institutional users through a Broker API with sub-account management and a Market Maker Program with tiered rate limits and competitive fee schedules.
examples:
- key_count: 4
  name: MEXC Futures Place Order Example
  slug: mexc-futures-place-order-example
- key_count: 4
  name: MEXC Get Ticker Example
  slug: mexc-get-ticker-example
- key_count: 4
  name: MEXC Place Order Example
  slug: mexc-place-order-example
features:
- description: Buy and sell 1,200+ cryptocurrency pairs with limit, market, and stop-loss orders.
  name: Spot Trading
- description: Trade perpetual futures contracts with leverage via REST and WebSocket APIs.
  name: Futures Trading
- description: Real-time and historical price tickers, order book depth, klines, and funding rates.
  name: Market Data
- description: Low-latency real-time market data and account event streams.
  name: WebSocket Streams
- description: Manage deposits, withdrawals, deposit addresses, and currency information.
  name: Wallet Management
- description: Create and manage up to 30 sub-accounts per master account with independent API keys.
  name: Sub-Account Management
- description: API Broker, Independent Broker, and OAuth Broker modes for institutional partners.
  name: Broker Program
- description: Tiered market maker program with enhanced API rate limits and competitive fee rebates.
  name: Market Maker Program
finops:
- has_sources: true
  method: generated
  name: MEXC Finops
  primary_unit: ''
  service_category: Financial Services / Trading
  slug: mexc-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mexc.png
json_schemas:
- name: MEXC Order
  property_count: 16
  slug: mexc-order
- name: MEXC Ticker
  property_count: 17
  slug: mexc-ticker
layout: provider
modified: '2026-06-13'
name: MEXC
nav: Providers
network: true
overview: 'MEXC publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Accounts and Transactions API, EFT API, Margin API, and 9 more. Tagged areas include Cryptocurrency, Exchange, Trading, Futures, and Market Data.


  The MEXC catalog on APIs.io includes 2 Spectral governance rulesets.


  MEXC''s developer surface includes engineering blog, authentication, developer portal, documentation, getting-started guide, support, and 28 more developer resources.'
plans:
- name: MEXC Plans Pricing
  plan_count: 5
  slug: mexc-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 12
  name: MEXC Rate Limits
  slug: mexc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: MEXC — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: mexc-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: MEXC API Rules
  rule_count: 45
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 5
  slug: mexc-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 20.6
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.05
  coverage:
    artifact_dirs: 31
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 45.3
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mexc/mexc-2026-06-20T185344.png
security:
- kind: authentication
  name: MEXC Authentication
  slug: mexc-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: MEXC Domain Security
  slug: mexc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: mexc-create-virtual-subaccount-and-enable-futures
  slug: mexc-create-virtual-subaccount-and-enable-futures
  url: https://artifacts.apis.io/mexc/skills/mexc-create-virtual-subaccount-and-enable-futures.md
- name: mexc-get-account-summary
  slug: mexc-get-account-summary
  url: https://artifacts.apis.io/mexc/skills/mexc-get-account-summary.md
- name: mexc-margin-place-and-monitor-order
  slug: mexc-margin-place-and-monitor-order
  url: https://artifacts.apis.io/mexc/skills/mexc-margin-place-and-monitor-order.md
- name: mexc-place-and-manage-spot-order
  slug: mexc-place-and-manage-spot-order
  url: https://artifacts.apis.io/mexc/skills/mexc-place-and-manage-spot-order.md
slug: mexc
tags:
- Cryptocurrency
- Exchange
- Trading
- Futures
- Market Data
- Finance
- Blockchain
use_cases:
- description: Build automated trading bots using MEXC REST and WebSocket APIs for spot and futures.
  name: Algorithmic Trading
- description: Aggregate real-time prices, order books, and trade feeds across 1,200+ pairs.
  name: Market Data Aggregation
- description: Track and rebalance cryptocurrency portfolios across spot and futures accounts.
  name: Portfolio Management
- description: Exploit price differences across MEXC spot and futures markets programmatically.
  name: Arbitrage Trading
- description: Build copy-trading platforms, trading bots, and wallet apps using the Broker API.
  name: Broker Integration
website: https://www.mexc.com/
---
