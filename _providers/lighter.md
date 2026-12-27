---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
  band: agent-ready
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mainnet.zklighter.elliot.ai
  baseurl_source: declared
  conformant_ops: 3
  description: The account API from Lighter — 26 operation(s) for account.
  name: Lighter Account API
  phrasing_intents:
  - id: account
    intent: Look up an account by index or L1 address
    question: How do I find an account when I only know its L1 address?
  - id: accountLimits
    intent: Get an account's leverage and margin limits
    question: What leverage limits apply to my account?
  - id: accountMetadata
    intent: Get metadata for an account
    question: How do I fetch the metadata stored on an account?
  - id: accountsByL1Address
    intent: Find all accounts for an L1 address
    question: Which accounts belong to a given L1 address?
  - id: apikeys
    intent: Get an account's API keys
    question: What API keys are set up on my account?
  - id: changeAccountTier
    intent: Change an account's tier
    question: Can I upgrade my account tier?
  - id: l1Metadata
    intent: Get L1 metadata for an address
    question: What L1 metadata is stored for an address?
  - id: liquidations
    intent: Get liquidation info for an account
    question: Has my account been liquidated?
  phrasing_ops: 28
  slug: lighter-account-api
- baseURL: https://mainnet.zklighter.elliot.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The announcement API from Lighter — 1 operation(s) for announcement.
  name: Lighter Announcement API
  phrasing_intents:
  - id: announcement
    intent: Get the latest announcement
    question: What is the latest announcement from Lighter?
  phrasing_ops: 1
  slug: lighter-announcement-api
- baseURL: https://mainnet.zklighter.elliot.ai
  baseurl_source: declared
  conformant_ops: 2
  description: The bridge API from Lighter — 6 operation(s) for bridge.
  name: Lighter Bridge API
  phrasing_intents:
  - id: fastbridge_info
    intent: Get Fast Bridge info
    question: What does Fast Bridge support?
  - id: fastwithdraw
    intent: Fast withdraw funds
    question: How do I fast withdraw funds from my account?
  - id: fastwithdraw_info
    intent: Get fast withdraw info for an account
    question: What is my fast withdraw balance?
  - id: createIntentAddress
    intent: Create a CCTP bridge intent address
    question: How do I create an intent address for a CCTP deposit?
  - id: deposit_networks
    intent: List networks supporting intent deposits
    question: Which networks support deposits via intent address?
  - id: deposit_latest
    intent: Get the most recent deposit for an L1 address
    question: What was the most recent deposit to my L1 address?
  phrasing_ops: 6
  slug: lighter-bridge-api
- baseURL: https://mainnet.zklighter.elliot.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The candlestick API from Lighter — 2 operation(s) for candlestick.
  name: Lighter Candlestick API
  phrasing_intents:
  - id: candles
    intent: Get candlestick data for a market
    question: Can I pull OHLC candles for a perp market at a given resolution?
  - id: fundings
    intent: Get funding rates for a market
    question: Where do I get the funding rate history for a perp market?
  - id: markPriceCandles
    intent: Get mark price candles for a market
    question: Can I chart the mark price of a perp over time?
  - id: marketPriceCharts
    intent: Get hourly mark and index prices for markets
    question: What were the hourly mark prices for perps over the last 24 hours?
  phrasing_ops: 4
  slug: lighter-candlestick-api
- baseURL: https://mainnet.zklighter.elliot.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The funding API from Lighter — 1 operation(s) for funding.
  name: Lighter Funding API
  phrasing_intents:
  - id: funding-rates
    intent: Get funding rates across venues
    question: What are the current funding rates across my venues?
  phrasing_ops: 1
  slug: lighter-funding-api
- baseURL: https://mainnet.zklighter.elliot.ai
  baseurl_source: declared
  conformant_ops: 4
  description: The info API from Lighter — 5 operation(s) for info.
  name: Lighter Info API
  phrasing_intents:
  - id: transferFeeInfo
    intent: Get transfer fee info between accounts
    question: What fee do I pay to transfer funds from one account to another?
  - id: withdrawalDelay
    intent: Get the withdrawal delay in seconds
    question: How long do I have to wait before I can withdraw funds?
  - id: layer1BasicInfo
    intent: Get zkLighter layer 1 general info
    question: Where is the zkLighter layer 1 contract address?
  - id: systemConfig
    intent: Get the system configuration
    question: What system-wide settings are configured?
  - id: syntheticSpotInfo
    intent: Get synthetic spot info for a symbol
    question: What is the synthetic spot price for a given symbol?
  - id: priceOracleInfo
    intent: Get price oracle info for markets
    question: Which price oracle source is in use for a market?
  phrasing_ops: 6
  slug: lighter-info-api
- baseURL: https://mainnet.zklighter.elliot.ai
  baseurl_source: declared
  description: The notification API from Lighter — 1 operation(s) for notification.
  name: Lighter Notification API
  phrasing_intents:
  - id: notification_ack
    intent: Acknowledge a notification
    question: How do I acknowledge a notification I received?
  phrasing_ops: 1
  slug: lighter-notification-api
- baseURL: https://mainnet.zklighter.elliot.ai
  baseurl_source: declared
  conformant_ops: 5
  description: The order API from Lighter — 12 operation(s) for order.
  name: Lighter Order API
  phrasing_intents:
  - id: accountActiveOrders
    intent: List active orders for an account
    question: Which orders are still open for my account?
  - id: accountInactiveOrders
    intent: List inactive orders for an account
    question: What orders has my account closed?
  - id: assetDetails
    intent: Get details of an asset
    question: What is the base and quote asset for a market?
  - id: exchangeStats
    intent: Get exchange-wide statistics
    question: What are the overall trading statistics for the exchange?
  - id: export
    intent: Export trades or funding payments
    question: Can I export my trades for a date range?
  - id: orderBookDetails
    intent: Get metadata for order books
    question: What are the maker and taker fees for each market?
  - id: orderBookOrders
    intent: List resting orders in a market's order book
    question: What buy and sell orders are currently sitting in the order book for a market?
  - id: orderBooks
    intent: Get order book metadata for markets
    question: What are the maker and taker fees for a market?
  phrasing_ops: 14
  slug: lighter-order-api
- baseURL: https://mainnet.zklighter.elliot.ai
  baseurl_source: declared
  description: The referral API from Lighter — 6 operation(s) for referral.
  name: Lighter Referral API
  phrasing_intents:
  - id: referral_create
    intent: Create a referral code
    question: How do I generate a referral code for a new user?
  - id: referral_get
    intent: Get a referral code
    question: What referral code was issued to an account?
  - id: referral_kickback_update
    intent: Set the referral kickback percentage
    question: How do I change the kickback percentage on a referral?
  - id: referral_update
    intent: Change a referral code
    question: Can I change a referral code after it's issued?
  - id: referral_use
    intent: Use a referral code
    question: How do I apply a referral code when signing up?
  - id: referral_stats
    intent: Get referral trade stats
    question: How many trades have my referred users made?
  phrasing_ops: 6
  slug: lighter-referral-api
- baseURL: https://mainnet.zklighter.elliot.ai
  baseurl_source: declared
  conformant_ops: 2
  description: The root API from Lighter — 2 operation(s) for root.
  name: Lighter Root API
  phrasing_intents:
  - id: status
    intent: Check the zklighter status
    question: Is the zklighter service up?
  - id: info
    intent: Get zklighter info
    question: What information does zklighter report about itself?
  phrasing_ops: 2
  slug: lighter-root-api
- baseURL: https://mainnet.zklighter.elliot.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The tokenlist API from Lighter — 1 operation(s) for tokenlist.
  name: Lighter Tokenlist API
  phrasing_intents:
  - id: tokenlist
    intent: List tokens with metadata
    question: What tokens are available and what metadata goes with each?
  phrasing_ops: 1
  slug: lighter-tokenlist-api
- baseURL: https://mainnet.zklighter.elliot.ai
  baseurl_source: declared
  description: The transaction API from Lighter — 12 operation(s) for transaction.
  name: Lighter Transaction API
  phrasing_intents:
  - id: deposit_history
    intent: List deposit history for an account
    question: How do I see the deposit history for a specific account?
  - id: nextNonce
    intent: Get the next nonce for an account
    question: What nonce should I use for the next transaction on an account?
  - id: sendTx
    intent: Send a single transaction
    question: How do I send a transaction that I've already signed?
  - id: sendTxBatch
    intent: Send a batch of transactions
    question: Can I send several transactions in one request?
  - id: transfer_history
    intent: List transfer history for an account
    question: How do I see the transfer history for an account?
  - id: tx
    intent: Look up a transaction by hash or sequence
    question: How do I check whether a transaction went through?
  - id: txFromL1TxHash
    intent: Look up an L1 transaction by its hash
    question: How do I find the L1 transaction for a given L1 hash?
  - id: withdraw_history
    intent: List withdrawal history for an account
    question: How do I see the withdrawal history for an account?
  phrasing_ops: 8
  slug: lighter-transaction-api
- baseURL: https://mainnet.zklighter.elliot.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The event API from Lighter — 1 operation(s) for event.
  name: Lighter Event API
  phrasing_intents:
  - id: events
    intent: List scheduled events and order books
    question: Which scheduled events have order books?
  phrasing_ops: 1
  slug: lighter-event-api
- baseURL: https://mainnet.zklighter.elliot.ai
  baseurl_source: declared
  description: The portfolio API from Lighter — 1 operation(s) for portfolio.
  name: Lighter Portfolio API
  phrasing_intents:
  - id: portfolio_boPnl
    intent: Get binary options PnL per event
    question: How much has my account made or lost on binary options, grouped by event?
  phrasing_ops: 1
  slug: lighter-portfolio-api
- baseURL: https://mainnet.zklighter.elliot.ai
  baseurl_source: declared
  description: The updown API from Lighter — 1 operation(s) for updown.
  name: Lighter Updown API
  phrasing_intents:
  - id: upDownCandles
    intent: Get OHLC candles for an up/down market
    question: Can I get 1-second candles for an up/down market?
  phrasing_ops: 1
  slug: lighter-updown-api
artifact_total: 39
asyncapis:
- description: Real-time streaming surface for the zkLighter decentralized perpetuals exchange. Generated by the API Evangelist enrichment pipeline from Lighter's published WebSocket reference (https://apidocs.light
  name: Lighter zkLighter WebSocket API
  slug: lighter-zklighter-asyncapi
collections:
- collection_type: open
  name: Lighter account API
  slug: open-lighter-account-api
- collection_type: open
  name: Lighter account announcement API
  slug: open-lighter-announcement-api
- collection_type: open
  name: Lighter account block API
  slug: open-lighter-block-api
- collection_type: open
  name: Lighter account bridge API
  slug: open-lighter-bridge-api
- collection_type: open
  name: Lighter account candlestick API
  slug: open-lighter-candlestick-api
- collection_type: open
  name: Lighter account funding API
  slug: open-lighter-funding-api
- collection_type: open
  name: Lighter account info API
  slug: open-lighter-info-api
- collection_type: open
  name: Lighter account notification API
  slug: open-lighter-notification-api
- collection_type: open
  name: Lighter account order API
  slug: open-lighter-order-api
- collection_type: open
  name: Lighter account referral API
  slug: open-lighter-referral-api
- collection_type: open
  name: Lighter account root API
  slug: open-lighter-root-api
- collection_type: open
  name: Lighter account tokenlist API
  slug: open-lighter-tokenlist-api
- collection_type: open
  name: Lighter account transaction API
  slug: open-lighter-transaction-api
common:
- group: other
  href: https://artifacts.apis.io/lighter/capabilities/lighter-capability-edges.yml
  title: Lighter Business Capability Map
  type: CapabilityMap
  url: capabilities/lighter-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/lighter/overview
- group: company
  title: ''
  type: Blog
  url: https://lighter.xyz/blog
- group: other
  href: https://artifacts.apis.io/lighter/overlays/lighter-zklighter-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lighter-zklighter-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://lighter.xyz
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.lighter.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lighter.xyz/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.lighter.xyz/reference/systemconfig
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.lighter.xyz/docs/get-started
- group: start
  title: ''
  type: SignUp
  url: https://app.lighter.xyz/
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.lighter.xyz/trading/trading-fees
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lighter.xyz/terms
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/lighterxyz
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elliottech
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lighter.xyz/
- group: auth
  title: ''
  type: Security
  url: https://docs.lighter.xyz/security/security-vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/lighter/security/lighter-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lighter-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lighter/security/lighter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lighter-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lighter/authentication/lighter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lighter-authentication.yml
- group: design
  href: https://artifacts.apis.io/lighter/conventions/lighter-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lighter-conventions.yml
- group: design
  href: https://artifacts.apis.io/lighter/conventions/lighter-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lighter-conventions.yml
- group: design
  href: https://artifacts.apis.io/lighter/lifecycle/lighter-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lighter-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lighter/conformance/lighter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lighter-conformance.yml
- group: design
  href: https://artifacts.apis.io/lighter/errors/lighter-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/lighter-error-codes.yml
- group: design
  href: https://artifacts.apis.io/lighter/errors/lighter-problem-types.yml
  title: ''
  type: ErrorCodes
  url: errors/lighter-problem-types.yml
- group: build
  href: https://artifacts.apis.io/lighter/packages/lighter-packages.yml
  title: ''
  type: Packages
  url: packages/lighter-packages.yml
- group: build
  href: https://artifacts.apis.io/lighter/packages/lighter-packages.yml
  title: ''
  type: SDKs
  url: packages/lighter-packages.yml
- group: agent
  href: https://artifacts.apis.io/lighter/mcp/lighter-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/lighter-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lighter/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lighter/llms/lighter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lighter-llms.txt
- group: agent
  href: https://artifacts.apis.io/lighter/well-known/lighter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lighter-well-known.yml
- group: design
  href: https://artifacts.apis.io/lighter/data-model/lighter-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lighter-data-model.yml
- group: start
  href: https://artifacts.apis.io/lighter/sandbox/lighter-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lighter-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/lighter/rate-limits/lighter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lighter-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lighter/plans/lighter-plans.yml
  title: ''
  type: Plans
  url: plans/lighter-plans.yml
- group: commercial
  href: https://artifacts.apis.io/lighter/terms/lighter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lighter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lighter/eligibility/lighter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lighter-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lighter/ai-preferences/lighter-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lighter-ai-preferences.yml
created: '2026-07-17'
description: 'Lighter is a decentralized perpetual futures exchange built on zkLighter, a zero-knowledge rollup that produces verifiable proofs of order matching and liquidations while targeting the latency of a centralized venue. Traders register a Lighter account by signing with an Ethereum wallet, then operate it through up to 256 API keys across master and sub-accounts. The public zkLighter REST API exposes 78 operations covering order books, trades, candles, funding rates, accounts, positions, public pools, referrals, deposits, transfers and withdrawals, alongside a WebSocket stream carrying order book, trade, candle, position and account-transaction channels. Writes are signed transactions rather than plain authenticated calls: clients sign an order, cancel, modify or transfer body with an API private key and submit it via sendTx or sendTxBatch. Lighter ships first-party Python and Go SDKs, runs a full testnet deployment, publishes a 239-entry numeric error registry, weighted per-tier
  rate limits, and a vulnerability disclosure policy.'
finops:
- has_sources: true
  method: derived
  name: Lighter Finops
  primary_unit: ''
  service_category: ''
  slug: lighter-finops
  template: true
image: https://files.readme.io/2bd11e7-lighter_logo.svg
layout: provider
modified: '2026-10-06'
name: Lighter
nav: Providers
network: true
overview: 'Lighter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account API, Announcement API, Bridge API, and 12 more. Tagged areas include Company, Trading, Cryptocurrency, Decentralized Finance, and Perpetual Futures.


  The Lighter catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Lighter''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, pricing, support, and 31 more developer resources.'
plans:
- name: Lighter Plans
  plan_count: 4
  slug: lighter-plans
random_paper: 31
rate_limits:
- limit_count: 4
  name: Lighter Rate Limits
  slug: lighter-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Lighter API Rules
  rule_count: 48
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 7
  slug: lighter-rules
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 20.6
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.55
  coverage:
    artifact_dirs: 37
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 59.5
    developer_ergonomics: 44.8
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 51.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lighter/lighter-2026-07-25T225116.png
security:
- kind: authentication
  name: Lighter Authentication
  slug: lighter-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Lighter Domain Security
  slug: lighter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lighter Vulnerability Disclosure
  slug: lighter-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 3
skills:
- name: Manage Lighter account tier, API keys and withdrawals
  slug: lighter-manage-account-tier-and-keys
  url: https://artifacts.apis.io/lighter/skills/lighter-manage-account-tier-and-keys.md
- name: Pull Lighter market data and account history
  slug: lighter-market-data-and-history
  url: https://artifacts.apis.io/lighter/skills/lighter-market-data-and-history.md
- name: Onboard a Lighter account and place an order
  slug: lighter-onboard-and-place-order
  url: https://artifacts.apis.io/lighter/skills/lighter-onboard-and-place-order.md
slug: lighter
tags:
- Company
- Trading
- Cryptocurrency
- Decentralized Finance
- Perpetual Futures
- Exchange
- Blockchain
- Zero Knowledge
- Market Data
- WebSocket
- Real-Time
website: https://lighter.xyz
---
