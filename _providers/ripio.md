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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Ripio Agentic Access
  operation_count: 47
  slug: ripio-agentic-access
  summary_line: 47 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The Book API from Ripio — 2 operation(s) for book.
  name: Ripio Book API
  phrasing_intents:
  - id: GetBookOrdersLevel3
    intent: Get the full order book at level 3
    question: How do I see every single order at level 3 for a currency pair?
  - id: GetBookOrdersLevel2
    intent: Get the aggregated order book at level 2
    question: What does the level 2 order book show for a currency pair?
  phrasing_ops: 2
  slug: ripio-book-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The Cryptocurrency Deposits API from Ripio — 2 operation(s) for cryptocurrency deposits.
  name: Ripio Cryptocurrency Deposits API
  phrasing_intents:
  - id: GetUserDeposits
    intent: List cryptocurrency deposits
    question: Which crypto deposits have I made?
  - id: GetUserDeposit
    intent: Get a cryptocurrency deposit
    question: How do I look up one crypto deposit by ID?
  phrasing_ops: 2
  slug: ripio-cryptocurrency-deposits-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The Cryptocurrency Withdrawals API from Ripio — 3 operation(s) for cryptocurrency withdrawals.
  name: Ripio Cryptocurrency Withdrawals API
  phrasing_intents:
  - id: GetUserWithdrawals
    intent: List my cryptocurrency withdrawals
    question: How do I see all my crypto withdrawals?
  - id: CreateWithdrawal
    intent: Withdraw cryptocurrency
    question: How do I send crypto from my Ripio account?
  - id: GetWithdrawalFee
    intent: Estimate a withdrawal fee
    question: How much will a crypto withdrawal cost?
  - id: GetUserCryptocurrencyWithdraw
    intent: Get a cryptocurrency withdrawal
    question: What is the status of a specific crypto withdrawal?
  phrasing_ops: 4
  slug: ripio-cryptocurrency-withdrawals-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The General endpoints API from Ripio — 3 operation(s) for general endpoints.
  name: Ripio General endpoints API
  phrasing_intents:
  - id: GetPairs
    intent: List currency pairs
    question: Which currency pairs can I trade on Ripio?
  - id: GetTrades
    intent: List trade history
    question: What trades have been executed on a currency pair?
  - id: GetCurrencies
    intent: List active currencies
    question: Which currencies are active on Ripio?
  phrasing_ops: 3
  slug: ripio-general-endpoints-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The Orders API from Ripio — 11 operation(s) for orders.
  name: Ripio Orders API
  phrasing_intents:
  - id: GetTrades
    intent: List trades for a currency pair
    question: What trades have been executed on a given currency pair?
  - id: GetUserOrders
    intent: List my user orders
    question: What buy and sell orders have I placed?
  - id: CreateOrder
    intent: Place a new buy or sell order
    question: How do I place a new market or limit order?
  - id: CancelOrder
    intent: Cancel an order by its id (DELETE)
    question: Can I cancel an order by its id with a DELETE request?
  - id: UpdatePriceAmountOrderOnMarket
    intent: Change an order's price or amount
    question: Can I change the price of an order that has already been placed?
  - id: GetUserOpenOrders
    intent: List my open orders
    question: Which of my orders are still open?
  - id: getOrdersTrades
    intent: List trades from one order
    question: Which trades executed against a specific order?
  - id: GetOrderById
    intent: Get an order by its id
    question: What are the details of a single order?
  phrasing_ops: 14
  slug: ripio-orders-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  conformant_ops: 5
  description: The public endpoints have a reduced requests limit and a 30 seconds cache. For increased limits, use the private endpoints.
  name: Ripio Public API
  phrasing_intents:
  - id: GetTicker
    intent: Get 24-hour stats for all pairs
    question: What are the 24-hour statistics for every currency pair?
  - id: GetTickerByPair
    intent: Get 24-hour stats for one pair
    question: What are the 24-hour stats for BTC/USD?
  - id: GetPublicOrdersLevel3
    intent: Get the full orderbook (level 3)
    question: Can I see every single order in the book for a pair?
  - id: GetPublicOrdersLevel2
    intent: Get the aggregated orderbook (level 2)
    question: Can I see aggregated buy and sell levels for a pair?
  - id: GetTrades
    intent: List recent trades
    question: What trades have happened on BTC/USD recently?
  - id: GetCurrencies
    intent: List active currencies
    question: Which currencies are active on the platform?
  - id: GetPairs
    intent: List active currency pairs
    question: Which currency pairs are active?
  - id: GetCountries
    intent: List active countries
    question: In which countries is the platform available?
  phrasing_ops: 9
  slug: ripio-public-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The Ticker API from Ripio — 2 operation(s) for ticker.
  name: Ripio Ticker API
  phrasing_intents:
  - id: GetTicker
    intent: Get 24-hour ticker statistics for all pairs
    question: What are the 24-hour trading stats for every currency pair?
  - id: GetTickerByPair
    intent: Get 24-hour ticker statistics for one pair
    question: What was the 24-hour volume and price change for BTC/USD?
  phrasing_ops: 2
  slug: ripio-ticker-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The Ticket API from Ripio — 1 operation(s) for ticket.
  name: Ripio Ticket API
  phrasing_intents:
  - id: GetWebSocketTicket
    intent: Get a WebSocket ticket for private topics
    question: How do I subscribe to private WebSocket topics?
  phrasing_ops: 1
  slug: ripio-ticket-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The Transactions API from Ripio — 1 operation(s) for transactions.
  name: Ripio Transactions API
  phrasing_intents:
  - id: SyncTransaction
    intent: Manually sync a cryptocurrency deposit
    question: How do I manually mark a crypto deposit as confirmed?
  phrasing_ops: 1
  slug: ripio-transactions-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The User API from Ripio — 6 operation(s) for user.
  name: Ripio User API
  phrasing_intents:
  - id: ListBalances
    intent: List my account balances
    question: What balances do I hold across all currencies?
  - id: GetUserBalanceOnDate
    intent: Get my balance on a past date
    question: What was my balance on a specific day?
  - id: GetUserPairFee
    intent: Get my trading fee for a pair
    question: What fee do I pay to trade a particular pair?
  - id: GetStatement
    intent: List my transaction statement
    question: What transactions have happened on my account?
  - id: GetStatementByCode
    intent: List my statement for one currency
    question: Can I see my transaction history for just one currency?
  - id: GetUserTrades
    intent: List my trades
    question: What trades have I made on a pair?
  phrasing_ops: 6
  slug: ripio-user-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: API to check addresses of wallets.
  name: Ripio Wallets API
  phrasing_intents:
  - id: IsInternalWallet
    intent: Check if a wallet is internal
    question: Is a given wallet address owned by Ripio Trade?
  - id: GetUserWallets
    intent: List the user's wallets
    question: Which wallets does the logged-in user have?
  - id: GetUserWalletAndCreateIfNotExists
    intent: Get or create a user wallet
    question: How do I get my wallet address for a currency on a network?
  phrasing_ops: 3
  slug: ripio-wallets-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The WebSocket API API from Ripio — 0 operation(s) for websocket api.
  name: Ripio WebSocket API
  slug: ripio-websocket-api-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The WebSocket Stream API from Ripio — 0 operation(s) for websocket stream.
  name: Ripio WebSocket Stream API
  slug: ripio-websocket-stream-api
artifact_total: 45
asyncapis:
- description: ''
  name: Ripio Trade Webhooks
  slug: ripio-trade-webhooks
collections:
- collection_type: postman
  name: Ripio Trade - API Documentation Book API
  slug: postman-ripio-book-api
- collection_type: postman
  name: Ripio Trade - API Documentation Book Cryptocurrency Deposits API
  slug: postman-ripio-cryptocurrency-deposits-api
- collection_type: postman
  name: Ripio Trade - API Documentation Book Cryptocurrency Withdrawals API
  slug: postman-ripio-cryptocurrency-withdrawals-api
- collection_type: postman
  name: Ripio Trade - API Documentation Book General endpoints API
  slug: postman-ripio-general-endpoints-api
- collection_type: postman
  name: Ripio Trade - API Documentation Book Orders API
  slug: postman-ripio-orders-api
- collection_type: postman
  name: Ripio Trade - API Documentation Book Public API
  slug: postman-ripio-public-api
- collection_type: postman
  name: Ripio Trade - API Documentation Book Ticker API
  slug: postman-ripio-ticker-api
- collection_type: postman
  name: Ripio Trade - API Documentation Book Ticket API
  slug: postman-ripio-ticket-api
- collection_type: postman
  name: Ripio Trade - API Documentation Book Transactions API
  slug: postman-ripio-transactions-api
- collection_type: postman
  name: Ripio Trade - API Documentation Book User API
  slug: postman-ripio-user-api
- collection_type: postman
  name: Ripio Trade - API Documentation Book Wallets API
  slug: postman-ripio-wallets-api
- collection_type: open
  name: Ripio Trade - API Documentation Book API
  slug: open-ripio-book-api
- collection_type: open
  name: Ripio Trade - API Documentation Book Cryptocurrency Deposits API
  slug: open-ripio-cryptocurrency-deposits-api
- collection_type: open
  name: Ripio Trade - API Documentation Book Cryptocurrency Withdrawals API
  slug: open-ripio-cryptocurrency-withdrawals-api
- collection_type: open
  name: Ripio Trade - API Documentation Book General endpoints API
  slug: open-ripio-general-endpoints-api
- collection_type: open
  name: Ripio Trade - API Documentation Book Orders API
  slug: open-ripio-orders-api
- collection_type: open
  name: Ripio Trade - API Documentation Book Public API
  slug: open-ripio-public-api
- collection_type: open
  name: Ripio Trade - API Documentation Book Ticker API
  slug: open-ripio-ticker-api
- collection_type: open
  name: Ripio Trade - API Documentation Book Ticket API
  slug: open-ripio-ticket-api
- collection_type: open
  name: Ripio Trade - API Documentation Book Transactions API
  slug: open-ripio-transactions-api
- collection_type: open
  name: Ripio Trade - API Documentation Book User API
  slug: open-ripio-user-api
- collection_type: open
  name: Ripio Trade - API Documentation Book Wallets API
  slug: open-ripio-wallets-api
common:
- group: other
  href: https://artifacts.apis.io/ripio/capabilities/ripio-capability-edges.yml
  title: Ripio Business Capability Map
  type: CapabilityMap
  url: capabilities/ripio-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ripio/overview
- group: company
  title: ''
  type: Website
  url: https://www.ripio.com/ar/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.ripiotrade.co/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.ripiotrade.co/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.ripiotrade.co/
- group: start
  title: ''
  type: GettingStarted
  url: https://trade.ripio.com/market/api/token
- group: operate
  title: ''
  type: Support
  url: https://help-ar.ripio.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ripio
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ripio.com/
- group: start
  title: ''
  type: SignUp
  url: https://auth.ripio.com/#/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terms.ripio.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://terms.ripio.com/
- group: auth
  href: https://artifacts.apis.io/ripio/authentication/ripio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ripio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ripio/security/ripio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ripio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ripio/agentic-access/ripio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ripio-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ripio/lifecycle/ripio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ripio-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://apidocs.ripiotrade.co/#tag/V3-Endpoint-Migrations
- group: design
  href: https://artifacts.apis.io/ripio/conventions/ripio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ripio-conventions.yml
- group: design
  href: https://artifacts.apis.io/ripio/conventions/ripio-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ripio-conventions.yml
- group: design
  href: https://artifacts.apis.io/ripio/errors/ripio-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ripio-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/ripio/rate-limits/ripio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ripio-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ripio/asyncapi/ripio-trade-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ripio-trade-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ripio/data-model/ripio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ripio-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ripio/mcp/ripio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ripio-mcp.yml
- group: build
  href: https://artifacts.apis.io/ripio/packages/ripio-packages.yml
  title: ''
  type: Packages
  url: packages/ripio-packages.yml
- group: build
  href: https://artifacts.apis.io/ripio/packages/ripio-packages.yml
  title: ''
  type: SDKs
  url: packages/ripio-packages.yml
- group: design
  href: https://artifacts.apis.io/ripio/conformance/ripio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ripio-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.ripio.com/es/seguridad
- group: auth
  href: https://artifacts.apis.io/ripio/security/ripio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ripio-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/ripio/security
- group: auth
  href: https://artifacts.apis.io/ripio/security/ripio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ripio-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/ripio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ripio/llms/ripio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ripio-llms.txt
- group: other
  href: https://artifacts.apis.io/ripio/overlays/ripio-trade-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ripio-trade-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/ripio/deprecation/ripio-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/ripio-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/ripio/compliance/ripio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ripio-compliance.yml
created: '2026-07-17'
description: Ripio is a Latin American cryptocurrency exchange founded in 2013, offering crypto trading, stablecoins, DeFi products, a Visa crypto card, and B2B infrastructure and liquidity across Brazil, Argentina, Chile, Uruguay, Colombia, Mexico, Peru and Spain. Its developer-facing product is the Ripio Trade API (v4) — a REST and WebSocket trading API covering market data, order management, balances, statements, cryptocurrency deposits and withdrawals, and real-time streaming. Authentication uses an API Token plus HMAC-SHA256 request signing. The platform is SOC 2 Type II certified with a HackerOne bug bounty. Backed by Pantera Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ripio.png
layout: provider
modified: '2026-07-21'
name: Ripio
nav: Providers
network: true
overview: 'Ripio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Book API, Cryptocurrency Deposits API, Cryptocurrency Withdrawals API, and 10 more. Tagged areas include Company, Cryptocurrency, Exchange, Trading, and Blockchain.


  The Ripio catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ripio''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, authentication, and 31 more developer resources.'
random_paper: 27
rate_limits:
- limit_count: 4
  name: Ripio Rate Limits
  slug: ripio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Ripio API Rules
  rule_count: 61
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 8
  slug: ripio-rules
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.12
      facet: regulatory
      mean: 20.6
      score: 34.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.12
  coverage:
    artifact_dirs: 31
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 39.4
    contract_governance: 31.8
    contract_quality: 58.3
    developer_ergonomics: 63.4
    discoverability: 73.2
    operational_transparency: 72.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 57.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 34.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ripio/ripio-2026-08-17T081611.png
security:
- kind: authentication
  name: Ripio Authentication
  slug: ripio-authentication
  summary_line: apiToken · 1 scheme
- kind: domain-security
  name: Ripio Domain Security
  slug: ripio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ripio Vulnerability Disclosure
  slug: ripio-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Ripio Trust Center
  slug: ripio-trust-center
  summary_line: SOC 2 Type II
skill_count: 2
skills:
- name: Withdraw cryptocurrency from Ripio Trade
  slug: ripio-crypto-withdrawal
  url: https://artifacts.apis.io/ripio/skills/ripio-crypto-withdrawal.md
- name: Place and manage a Ripio Trade order
  slug: ripio-place-and-manage-order
  url: https://artifacts.apis.io/ripio/skills/ripio-place-and-manage-order.md
slug: ripio
tags:
- Company
- Cryptocurrency
- Exchange
- Trading
- Blockchain
- Latin America
- Bitcoin
- Stablecoins
website: https://www.ripio.com/ar/
---
