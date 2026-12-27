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
    agentic_access: false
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
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Real-time streaming service for MAX Exchange. Public channels cover order book (book), trade, ticker, kline, market_status and m-wallet pool_quota; private channels stream order snapshots/updates, tra
  name: MAX Exchange WebSocket API
  slug: maicoin-max-websocket
- description: Unauthenticated system status endpoint reporting whether the MAX API is online or in maintenance, with an ISO 8601 last_changed_at timestamp. Documented in the MAX V3 API reference; status updates may
  name: MAX System Status API
  slug: maicoin-max-status
- baseURL: https://max-api.maicoin.com
  baseurl_source: declared
  description: Operations about Converts
  name: MaiCoin Convert API
  phrasing_intents:
  - id: postApiV3Convert
    intent: Convert currency between two currencies
    question: How do I swap one currency for another instantly?
  - id: getApiV3Convert
    intent: Get a currency convert order
    question: How do I check the status of a specific currency conversion I placed?
  - id: getApiV3Converts
    intent: List currency convert orders
    question: What currency conversions have I made recently?
  phrasing_ops: 3
  slug: maicoin-convert-api
- baseURL: https://max-api.maicoin.com
  baseurl_source: declared
  description: Requires authentication
  name: MaiCoin Order API
  phrasing_intents:
  - id: getApiV3WalletPathWalletTypeOrdersOpen
    intent: List my open orders in a wallet
    question: Which of my orders are still open and unfilled?
  - id: getApiV3WalletPathWalletTypeOrdersClosed
    intent: List my closed orders in a wallet
    question: What orders of mine have already closed?
  - id: getApiV3WalletPathWalletTypeOrdersHistory
    intent: Page order history from an order id
    question: Can I page through my order history starting from a given order id?
  - id: postApiV3WalletPathWalletTypeOrder
    intent: Place a buy or sell order
    question: How do I buy or sell an asset on MAX?
  - id: deleteApiV3WalletPathWalletTypeOrders
    intent: Cancel all orders in a wallet
    question: How do I cancel all my orders at once?
  - id: getApiV3Order
    intent: Get an order's details
    question: What is the status of a specific order?
  - id: deleteApiV3Order
    intent: Cancel an order
    question: How do I cancel one open order?
  phrasing_ops: 7
  slug: maicoin-order-api
- baseURL: https://max-api.maicoin.com
  baseurl_source: declared
  conformant_ops: 3
  description: Public endpoints
  name: MaiCoin Public API
  phrasing_intents:
  - id: getApiV3WalletMIndexPrices
    intent: Get the latest index prices of m-wallet
    question: What is the current index price of my m-wallet?
  - id: getApiV3WalletMHistoricalIndexPrices
    intent: Get historical index prices for m-wallet
    question: Can I pull historical index prices for m-wallet over a time range?
  - id: getApiV3WalletMLimits
    intent: Get my total available loan amount
    question: How much can I borrow on m-wallet right now?
  - id: getApiV3WalletMInterestRates
    intent: Get the latest interest rates of m-wallet
    question: What are the current interest rates on m-wallet?
  - id: getApiV3Markets
    intent: List all available markets
    question: Which markets are available on MAX?
  - id: getApiV3Currencies
    intent: List all available currencies
    question: Which currencies can I trade on MAX?
  - id: getApiV3Timestamp
    intent: Get the server's current time
    question: What is the current server time in seconds since Unix epoch?
  - id: getApiV3K
    intent: Get OHLC k-line data for a market
    question: Can I get candlestick data for a market over a period?
  phrasing_ops: 12
  slug: maicoin-public-api
- baseURL: https://max-api.maicoin.com
  baseurl_source: declared
  description: Requires authentication
  name: MaiCoin Trade API
  phrasing_intents:
  - id: getApiV3WalletPathWalletTypeTrades
    intent: List my wallet trades
    question: How do I see my trade history for a wallet?
  - id: getApiV3OrderTrades
    intent: Get trades for an order
    question: Which trades filled my order?
  phrasing_ops: 2
  slug: maicoin-trade-api
- baseURL: https://max-api.maicoin.com
  baseurl_source: declared
  description: Requires authentication
  name: MaiCoin Transaction API
  phrasing_intents:
  - id: postApiV3WalletMTransfer
    intent: Move funds between spot and M wallets
    question: How do I move crypto from my spot wallet into my M wallet?
  - id: getApiV3WalletMTransfers
    intent: List spot-to-M wallet transfers
    question: What transfers have I made between my spot and M wallets?
  - id: getApiV3Withdrawal
    intent: Get a single withdrawal
    question: How do I check the status of one withdrawal?
  - id: postApiV3Withdrawal
    intent: Withdraw crypto
    question: How do I withdraw crypto from my MAX account?
  - id: postApiV3WithdrawalTwd
    intent: Withdraw TWD to a bank account
    question: How do I withdraw New Taiwan Dollars to my bank account?
  - id: getApiV3Withdrawals
    intent: List withdrawals
    question: What crypto withdrawals have I made?
  - id: getApiV3Deposit
    intent: Get a single deposit
    question: How do I check the status of one deposit?
  - id: getApiV3Deposits
    intent: List deposits
    question: What deposits have I made?
  phrasing_ops: 18
  slug: maicoin-transaction-api
- baseURL: https://max-api.maicoin.com
  baseurl_source: declared
  description: Operations about Users
  name: MaiCoin User API
  phrasing_intents:
  - id: getApiV3Info
    intent: Get my user information
    question: How do I fetch my user account details with the v3 API?
  phrasing_ops: 1
  slug: maicoin-user-api
- baseURL: https://max-api.maicoin.com
  baseurl_source: declared
  description: Requires authentication
  name: MaiCoin Wallet API
  phrasing_intents:
  - id: getApiV3WalletPathWalletTypeAccounts
    intent: Get account balances for a wallet type
    question: What is my balance across all supported currencies for a given wallet type?
  - id: getApiV3WalletMAdRatio
    intent: Get my m-wallet AD ratio
    question: What is the current AD ratio of my m-wallet?
  - id: postApiV3WalletMLoan
    intent: Borrow against my m-wallet
    question: How do I take out a loan against my m-wallet?
  - id: getApiV3WalletMLoans
    intent: List my m-wallet loan history
    question: What loans have I taken out on my m-wallet?
  - id: getApiV3WalletMInterests
    intent: List my m-wallet interest history
    question: How much interest has my m-wallet earned?
  - id: postApiV3WalletMRepayment
    intent: Repay a loan on my m-wallet
    question: How do I repay a loan on my m-wallet?
  - id: getApiV3WalletMRepayments
    intent: List my m-wallet repayment history
    question: What repayments have I made on my m-wallet?
  - id: getApiV3WalletMLiquidations
    intent: List my m-wallet liquidation history
    question: Has my m-wallet been liquidated?
  phrasing_ops: 11
  slug: maicoin-wallet-api
artifact_total: 19
asyncapis:
- description: 'Real-time streaming for MAX Exchange (MaiCoin). One WebSocket endpoint carries both public market-data channels and, after authentication, private account channels. Field names are abbreviated on the '
  name: MAX Exchange WebSocket API
  slug: maicoin-max-websocket-asyncapi
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.maicoin.com/feed/
- group: other
  href: https://artifacts.apis.io/maicoin/capabilities/maicoin-capability-edges.yml
  title: MaiCoin Business Capability Map
  type: CapabilityMap
  url: capabilities/maicoin-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/maicoin/security/maicoin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maicoin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://max.maicoin.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://campaign.maicoin.com/en/api
- group: docs
  title: ''
  type: Documentation
  url: https://campaign.maicoin.com/en/api-document
- group: docs
  title: ''
  type: APIReference
  url: https://max-api.maicoin.com/doc/v3.html
- group: start
  title: ''
  type: GettingStarted
  url: https://campaign.maicoin.com/en/api
- group: operate
  title: ''
  type: Support
  url: https://support.maicoin.com
- group: company
  title: ''
  type: Blog
  url: https://blog.maicoin.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/maicoin
- group: operate
  title: ''
  type: StatusPage
  url: https://status-max.maicoin.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://campaign.maicoin.com/en/vip
- group: start
  title: ''
  type: SignUp
  url: https://max.maicoin.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://assets.maicoin.com/max/MAX-Terms-of-Use.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://assets.maicoin.com/max/max-privacy-policy.html
- group: agent
  href: https://artifacts.apis.io/maicoin/llms/maicoin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maicoin-llms.txt
- group: build
  href: https://artifacts.apis.io/maicoin/packages/maicoin-packages.yml
  title: ''
  type: Packages
  url: packages/maicoin-packages.yml
- group: build
  href: https://artifacts.apis.io/maicoin/packages/maicoin-packages.yml
  title: ''
  type: SDKs
  url: packages/maicoin-packages.yml
- group: auth
  href: https://artifacts.apis.io/maicoin/authentication/maicoin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maicoin-authentication.yml
- group: design
  href: https://artifacts.apis.io/maicoin/conventions/maicoin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/maicoin-conventions.yml
- group: design
  href: https://artifacts.apis.io/maicoin/conventions/maicoin-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/maicoin-conventions.yml
- group: design
  href: https://artifacts.apis.io/maicoin/errors/maicoin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/maicoin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/maicoin/errors/maicoin-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/maicoin-error-codes.yml
- group: design
  href: https://artifacts.apis.io/maicoin/lifecycle/maicoin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/maicoin-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/maicoin/changelog/maicoin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/maicoin-changelog.yml
- group: operate
  href: https://artifacts.apis.io/maicoin/rate-limits/maicoin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maicoin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/maicoin/plans/maicoin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maicoin-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/maicoin/data-model/maicoin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/maicoin-data-model.yml
- group: design
  href: https://artifacts.apis.io/maicoin/conformance/maicoin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maicoin-conformance.yml
- group: docs
  href: https://artifacts.apis.io/maicoin/asyncapi/maicoin-max-websocket-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/maicoin-max-websocket-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/maicoin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/maicoin/overlays/maicoin-max-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/maicoin-max-v3-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/maicoin/mcp/maicoin-mcp.yml
  title: ''
  type: MCPCandidate
  url: mcp/maicoin-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/maicoin/terms/maicoin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/maicoin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/maicoin/privacy/maicoin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/maicoin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/maicoin/eligibility/maicoin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/maicoin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/maicoin/ai-preferences/maicoin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/maicoin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/maicoin/data-license/maicoin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/maicoin-data-license.yml
created: '2026-08-25'
description: MaiCoin is a Taiwan-based digital asset group that operates MAX (MaiCoin Assets eXchange), a regulated cryptocurrency exchange offering spot trading, margin borrowing (m-wallet), staking, and fiat TWD on/off-ramps. MAX publishes a public V3 RESTful trading API with 54 operations spanning public market data (markets, tickers, order book depth, k-line, public trades), order management, trade history, wallet and account balances, deposits and withdrawals, internal transfers, currency conversion, and margin loan/repayment/liquidation. A companion WebSocket streaming service delivers real-time order book, ticker, k-line, trade, market status and private order/trade/account events. Authentication uses HMAC-SHA256 request signing over a base64 payload with X-MAX-ACCESSKEY, X-MAX-PAYLOAD and X-MAX-SIGNATURE headers.
finops:
- has_sources: true
  method: derived
  name: MaiCoin Finops
  primary_unit: ''
  service_category: ''
  slug: maicoin-finops
  template: true
image: https://cdn.prod.website-files.com/61c42c1d462b6844a0915d9b/6a7160b6139bc8cdd5e3cf27_logo_MAX.png
layout: provider
modified: '2026-10-06'
name: MaiCoin
nav: Providers
network: true
overview: 'MaiCoin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Convert API, Order API, Public API, and 6 more. Tagged areas include Company, Cryptocurrency, Digital Assets, Exchange, and Trading.


  The MaiCoin catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  MaiCoin''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 32 more developer resources.'
plans:
- name: MaiCoin Plans Pricing
  plan_count: 10
  slug: maicoin-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 6
  name: MaiCoin Rate Limits
  slug: maicoin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: MaiCoin API Rules
  rule_count: 54
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 7
  slug: maicoin-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 20.6
      score: 26.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.52
  coverage:
    artifact_dirs: 37
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 58.5
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 60.5
  provenance:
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
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/maicoin/maicoin-2026-09-02T150513.png
security:
- kind: authentication
  name: MaiCoin Authentication
  slug: maicoin-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: MaiCoin Domain Security
  slug: maicoin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: maicoin-authenticate-private-channels
  slug: maicoin-authenticate-private-channels
  url: https://artifacts.apis.io/maicoin/skills/maicoin-authenticate-private-channels.md
- name: maicoin-place-and-confirm-order
  slug: maicoin-place-and-confirm-order
  url: https://artifacts.apis.io/maicoin/skills/maicoin-place-and-confirm-order.md
- name: maicoin-stream-market-data
  slug: maicoin-stream-market-data
  url: https://artifacts.apis.io/maicoin/skills/maicoin-stream-market-data.md
slug: maicoin
tags:
- Company
- Cryptocurrency
- Digital Assets
- Exchange
- Trading
- Financial Services
- Market Data
- Blockchain
- Taiwan
- WebSocket
- Real-Time
website: https://max.maicoin.com
---
