---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Bitvavo Agentic Access
  operation_count: 41
  slug: bitvavo-agentic-access
  summary_line: 41 operations · 12 acting
api_count: 2
apis:
- description: Real-time WebSocket API for market data, trading, transfers, and account management on Bitvavo.
  name: Bitvavo WebSocket API
  slug: websocket-api
- description: Market Data Pro WebSocket API published by Bitvavo.
  name: Bitvavo Market Data Pro WebSocket API
  slug: market-data-pro-api
- description: FIX protocol API; the FIX dictionary is published at docs.bitvavo.com/api-specs/2026-04-28.fix.xml.
  name: Bitvavo FIX API
  slug: fix-api
- baseURL: https://api.bitvavo.com/v2
  baseurl_source: declared
  description: Get information about your Bitvavo account.
  name: Bitvavo Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my current trading fees
    question: What are my current trading fees on Bitvavo?
  - id: getBalance
    intent: Get my account balance
    question: How much of each asset do I have in my account?
  - id: getStakingBalance
    intent: Get my staked crypto balance
    question: How much of my crypto is locked in fixed staking?
  - id: getAccountFees
    intent: Get my fees on a specific market
    question: What fees do I pay on a particular market?
  - id: getAccountHistory
    intent: Get my transaction history
    question: What trades and withdrawals have I made?
  phrasing_ops: 5
  slug: bitvavo-account-api
- baseURL: https://api.bitvavo.com/v2
  baseurl_source: declared
  description: Create and manage multiple subaccounts under one main account and transfer funds between them.
  name: Bitvavo Account Management API
  phrasing_intents:
  - id: postSubaccounts
    intent: Create a subaccount
    question: How do I create a new subaccount under my main account?
  - id: getSubaccounts
    intent: List subaccounts under the main account
    question: Which subaccounts exist under my main account?
  - id: postSubaccountsTransfers
    intent: Transfer assets between subaccounts and main account
    question: How do I deposit or withdraw assets between a subaccount and my main account?
  - id: getSubaccountsTransfers
    intent: List transfers between subaccounts and main account
    question: How do I see transfers between my subaccounts and the main account?
  - id: getSubaccountsTransfersByTransferId
    intent: Get one transfer between subaccounts and main account
    question: How do I look up a single transfer between a subaccount and my main account?
  phrasing_ops: 5
  slug: bitvavo-account-management-api
- baseURL: https://api.bitvavo.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Get the latest information about markets, trades, and candles on Bitvavo.
  name: Bitvavo Market data API
  phrasing_intents:
  - id: getByMarketBook
    intent: Get the order book for a market
    question: What are the current bids and asks for BTC/USD?
  - id: getReportByMarketBook
    intent: Get the MiCA-compliant order book
    question: Can I get the order book data that complies with MiCA?
  - id: getByMarketTrades
    intent: Get recent trades for a market
    question: What trades have been made on BTC/USD in the last 24 hours?
  - id: getReportByMarketTrades
    intent: Get trades for a market
    question: Can I get every trade that happened on a market?
  - id: getTickerPrice
    intent: Get the latest trade price for a market
    question: What is the latest trade price for ETH/BTC?
  - id: getTickerBook
    intent: Get the best buy and sell prices for a market
    question: What is the highest bid and lowest ask on BTC/USD right now?
  - id: getByMarketCandles
    intent: Get candlestick data for a market
    question: Can I get OHLCV candlestick data for BTC/USD?
  - id: getTicker24h
    intent: Get 24-hour OHLCV data for a market
    question: What has happened on BTC/USD over the last 24 hours?
  phrasing_ops: 8
  slug: bitvavo-market-data-api
- baseURL: https://api.bitvavo.com/v2
  baseurl_source: declared
  description: Get information about your subaccounts and manage orders.
  name: Bitvavo Subaccounts API
  phrasing_intents:
  - id: getInstitutionalSubaccountsBalance
    intent: Get a subaccount's balance
    question: How much crypto does a subaccount hold right now?
  - id: getInstitutionalSubaccountsHistory
    intent: Get a subaccount's transaction history
    question: What deposits and withdrawals has a subaccount had?
  - id: getInstitutionalSubaccountsOrdersOpen
    intent: List open institutional orders
    question: Which open orders exist on my institutional subaccount?
  - id: deleteInstitutionalSubaccountsOrder
    intent: Cancel one open order on a subaccount
    question: How do I cancel a single order on a subaccount?
  - id: deleteInstitutionalSubaccountsOrders
    intent: Cancel several orders on a subaccount
    question: Can I cancel all open orders on a subaccount at once?
  phrasing_ops: 5
  slug: bitvavo-subaccounts-api
- baseURL: https://api.bitvavo.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Synchronize markets and assets data with your app.
  name: Bitvavo Synchronization API
  phrasing_intents:
  - id: getTime
    intent: Get the server time
    question: What time is it on the Bitvavo servers?
  - id: getMarkets
    intent: Get market information
    question: What markets are available on Bitvavo?
  - id: getAssets
    intent: Get asset information
    question: What assets does Bitvavo support?
  phrasing_ops: 3
  slug: bitvavo-synchronization-api
- baseURL: https://api.bitvavo.com/v2
  baseurl_source: declared
  description: Manage your orders and trades on Bitvavo.
  name: Bitvavo Trading API
  phrasing_intents:
  - id: postOrder
    intent: Place a buy or sell order
    question: How do I buy or sell a cryptocurrency on Bitvavo?
  - id: putOrder
    intent: Update an existing order
    question: How do I change the price of a limit order I already placed?
  - id: getOrder
    intent: Get one order
    question: How do I look up a single order by its ID?
  - id: deleteOrder
    intent: Cancel one open order
    question: How do I cancel a single order I no longer want?
  - id: getOrdersOpen
    intent: List my open orders
    question: Which of my orders are still open?
  - id: getTrades
    intent: Get my recent trade history
    question: What trades has my account made recently?
  - id: getOrders
    intent: Get several past orders
    question: How do I look up a batch of past orders?
  - id: deleteOrders
    intent: Cancel several open orders
    question: How do I cancel all my open orders on a market?
  phrasing_ops: 10
  slug: bitvavo-trading-api
- baseURL: https://api.bitvavo.com/v2
  baseurl_source: declared
  description: Deposit and withdraw funds on Bitvavo.
  name: Bitvavo Transfer API
  phrasing_intents:
  - id: getDeposit
    intent: Get deposit details for an asset
    question: What bank or wallet details do I need to deposit a particular asset?
  - id: getDepositHistory
    intent: List past deposits
    question: Which deposits have I made recently?
  - id: postWithdrawal
    intent: Withdraw an asset to an address
    question: How do I withdraw fiat or crypto from my account?
  - id: postCryptoWithdrawal
    intent: Withdraw crypto over a network
    question: How do I withdraw crypto over a specific network?
  - id: getWithdrawalHistory
    intent: List past withdrawals
    question: What withdrawals have I made?
  phrasing_ops: 5
  slug: bitvavo-transfer-api
artifact_total: 16
asyncapis:
- description: Real-time WebSocket API for market data, trading, transfers, and account management on Bitvavo.
  name: Bitvavo WebSocket API
  slug: bitvavo-exchange-websocket-asyncapi
- description: Low-latency WebSocket feed for real-time market data on Bitvavo. Provides order book snapshots, ticker prices, trades, and streaming subscriptions for book updates, ticker events, and trade events.
  name: Bitvavo WS Market Data Pro API
  slug: bitvavo-market-data-pro-asyncapi
common:
- group: other
  href: https://artifacts.apis.io/bitvavo/capabilities/bitvavo-capability-edges.yml
  title: Bitvavo Business Capability Map
  type: CapabilityMap
  url: capabilities/bitvavo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bitvavo/agentic-access/bitvavo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitvavo-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bitvavo/rules/bitvavo-rules.yml
  title: ''
  type: Spectral
  url: rules/bitvavo-rules.yml
- group: design
  href: https://artifacts.apis.io/bitvavo/vocabulary/bitvavo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bitvavo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bitvavo/conventions/bitvavo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bitvavo-conventions.yml
- group: design
  href: https://artifacts.apis.io/bitvavo/conventions/bitvavo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitvavo-conventions.yml
- group: design
  href: https://artifacts.apis.io/bitvavo/errors/bitvavo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bitvavo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bitvavo/conformance/bitvavo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitvavo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bitvavo/well-known/bitvavo-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bitvavo-www-security.txt
- group: agent
  href: https://artifacts.apis.io/bitvavo/well-known/bitvavo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bitvavo-well-known.yml
- group: other
  href: https://artifacts.apis.io/bitvavo/hosts/bitvavo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bitvavo-hosts.yml
- group: other
  href: https://artifacts.apis.io/bitvavo/vendors/bitvavo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bitvavo-vendors.yml
- group: build
  href: https://artifacts.apis.io/bitvavo/packages/bitvavo-packages.yml
  title: ''
  type: SDKs
  url: packages/bitvavo-packages.yml
- group: build
  href: https://artifacts.apis.io/bitvavo/packages/bitvavo-packages.yml
  title: ''
  type: Packages
  url: packages/bitvavo-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bitvavo.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitvavo
- group: auth
  href: https://artifacts.apis.io/bitvavo/authentication/bitvavo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitvavo-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://bitvavo.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bitvavo.com/
- group: agent
  href: https://artifacts.apis.io/bitvavo/llms/bitvavo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitvavo-llms.txt
- group: start
  title: ''
  type: Portal
  url: https://account.bitvavo.com/user/api
- group: auth
  href: https://artifacts.apis.io/bitvavo/security/bitvavo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitvavo-domain-security.yml
created: '2026-10-13'
description: Bitvavo is a Netherlands-based European cryptocurrency exchange. It publishes a REST API, a WebSocket API, a Market Data Pro WebSocket API, an Institutional API and a FIX API for spot trading, market data, transfers and account management, authenticated with HMAC-SHA256 signed requests.
layout: provider
modified: '2026-10-13'
name: Bitvavo
nav: Providers
network: true
overview: 'Bitvavo publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including WebSocket API, Market Data Pro WebSocket API, Account API, and 7 more. Tagged areas include Company, Cryptocurrency, Exchange, Trading, and Market Data.


  The Bitvavo catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Bitvavo''s developer surface includes API reference, authentication, documentation, developer portal, and 18 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Bitvavo API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: bitvavo-rules
score:
  band: thin
  composite: 34.5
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
    base: 35.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.47
  coverage:
    artifact_dirs: 22
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 44.2
    discoverability: 71.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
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
screenshot: https://apis.io/screenshots/bitvavo/bitvavo-2026-11-03T121825.png
security:
- kind: authentication
  name: Bitvavo Authentication
  slug: bitvavo-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Bitvavo Domain Security
  slug: bitvavo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bitvavo
tags:
- Company
- Cryptocurrency
- Exchange
- Trading
- Market Data
- Netherlands
website: https://bitvavo.com
---
