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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 1
  name: WOO X Agentic Access
  operation_count: 68
  slug: woox-agentic-access
  summary_line: 68 operations · 27 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Hosted documentation MCP server exposing search and read-only query over the WOO developer documentation.
  name: WOO Developer Docs MCP Server
  slug: woox-docs-mcp
- baseURL: https://api.woox.io
  baseurl_source: declared
  description: The Account API from WOO X — 9 operation(s) for account.
  name: WOO X Account API
  phrasing_intents:
  - id: getV3AccountReferralSummary
    intent: Get my referral summary
    question: How many users have I referred and how much have they earned?
  - id: getV3AccountReferralRewardHistory
    intent: Get my referral reward history
    question: What rewards have I earned from referring others?
  - id: getV3AccountTokenConfig
    intent: Get my token-level config
    question: What token-level configurations are set on my account?
  - id: getV3AccountSymbolConfig
    intent: Get my symbol-level config
    question: What symbol-level configurations are set on my account?
  - id: getV3AccountInfo
    intent: Get my account information
    question: What is my account information?
  - id: postV3AccountTradingMode
    intent: Set my account trading mode
    question: Can I switch my account to margin or futures trading?
  - id: getV3AccountCredentials
    intent: List my API credentials
    question: Which API keys does my account have?
  - id: getV3AccountSubAccountsAll
    intent: List all my sub-accounts
    question: What sub-accounts exist under my account?
  phrasing_ops: 9
  slug: woox-account-api
- baseURL: https://api.woox.io
  baseurl_source: declared
  description: The Asset API from WOO X — 9 operation(s) for asset.
  name: WOO X Asset API
  phrasing_intents:
  - id: getV3AssetTokenHistory
    intent: Get token history
    question: How do I see the token history for a wallet?
  - id: getV3AssetTransferHistory
    intent: Get transfer history
    question: How do I see transfers between wallets?
  - id: postV3AssetTransfer
    intent: Transfer assets between wallets
    question: How do I move assets from one wallet to another?
  - id: getV3AssetWalletHistory
    intent: Get wallet transaction history
    question: How do I see all transactions in a wallet?
  - id: getV3AssetWalletDeposit
    intent: Get a deposit address for a token
    question: Where do I deposit my tokens to the asset wallet?
  - id: deleteV3AssetWalletWithdrawByWithdrawId
    intent: Cancel a wallet withdrawal
    question: How do I cancel a withdrawal I requested?
  - id: postV3AssetWalletWithdraw
    intent: Withdraw assets from a wallet
    question: How do I withdraw assets from my wallet?
  - id: getV3AssetStakingYieldHistory
    intent: Get staking yield history
    question: How do I see the yields I earned staking a token?
  phrasing_ops: 9
  slug: woox-asset-api
- baseURL: https://api.woox.io
  baseurl_source: declared
  description: The Futures API from WOO X — 7 operation(s) for futures.
  name: WOO X Futures API
  phrasing_intents:
  - id: getV3FuturesDefaultMarginMode
    intent: Get the account's default futures margin mode
    question: What is my account's default futures margin mode?
  - id: putV3FuturesDefaultMarginMode
    intent: Set the account's default futures margin mode
    question: How do I change my account's default futures margin mode?
  - id: putV3FuturesDefaultMarginModeBySymbol
    intent: Set a futures contract's default margin mode
    question: Can I set the default margin mode for just one futures contract?
  - id: postV3FuturesDefaultMarginModeReset
    intent: Reset the account default futures margin mode
    question: How do I reset my account's default futures margin mode?
  - id: getV3FuturesLeverage
    intent: Get leverage for a futures position
    question: What leverage am I using on a particular futures contract?
  - id: putV3FuturesLeverage
    intent: Set leverage for a futures position
    question: How do I change my leverage on a futures contract?
  - id: getV3FuturesFundingFeeHistory
    intent: Get futures funding fee history
    question: What funding fees have I paid or received on a futures contract?
  - id: getV3FuturesPositions
    intent: Get my futures positions
    question: What futures positions do I currently hold?
  phrasing_ops: 9
  slug: woox-futures-api
- baseURL: https://api.woox.io
  baseurl_source: declared
  description: The IsolatedMargin API from WOO X — 1 operation(s) for isolatedmargin.
  name: WOO X Isolated Margin API
  phrasing_intents:
  - id: postV3IsolatedMarginMargin
    intent: Adjust isolated margin on a futures position
    question: How do I add or remove isolated margin from a futures position?
  phrasing_ops: 1
  slug: woox-isolatedmargin-api
- baseURL: https://api.woox.io
  baseurl_source: declared
  conformant_ops: 4
  description: The Public API from WOO X — 14 operation(s) for public.
  name: WOO X Public API
  phrasing_intents:
  - id: getV3PublicSystemInfo
    intent: Check the system maintenance status
    question: Is the WOO X system currently under maintenance?
  - id: getV3PublicInstruments
    intent: List spot and USDT perpetual instruments
    question: Which spot and USDT perpetual instruments are available?
  - id: getV3PublicToken
    intent: List tokens WOO X supports
    question: Which tokens does WOO X support for trading?
  - id: getV3PublicTokenNetwork
    intent: Get deposit and withdrawal networks for tokens
    question: Which networks can I deposit or withdraw a given token on?
  - id: getV3PublicTokenInfo
    intent: Get spot token information
    question: What is the spot token information for a given token?
  - id: getV3PublicMarketTrades
    intent: Get the latest market trades
    question: What were the most recent trades on a market?
  - id: getV3PublicMarketTradesHistory
    intent: Get historical market trades
    question: Can I pull past market trades for a symbol?
  - id: getV3PublicOrderbook
    intent: Get the order book snapshot
    question: What are the current bids and asks for a symbol?
  phrasing_ops: 14
  slug: woox-public-api
- baseURL: https://api.woox.io
  baseurl_source: declared
  description: The SpotMargin API from WOO X — 5 operation(s) for spotmargin.
  name: WOO X Spot Margin API
  phrasing_intents:
  - id: postV3SpotMarginLeverage
    intent: Set spot margin leverage
    question: How do I increase my spot margin leverage?
  - id: getV3SpotMarginInterestRate
    intent: Get the spot margin interest rate
    question: What is the current interest rate for spot margin lending?
  - id: getV3SpotMarginInterestHistory
    intent: Get spot margin interest history
    question: How much interest have I paid on spot margin over time?
  - id: postV3SpotMarginInterestRepay
    intent: Repay spot margin interest
    question: How do I pay back the interest I owe on spot margin?
  - id: getV3SpotMarginMaxMargin
    intent: Get max spot margin available
    question: What is the maximum spot margin I can borrow for a token?
  phrasing_ops: 5
  slug: woox-spotmargin-api
- baseURL: https://api.woox.io
  baseurl_source: declared
  description: The Trade API from WOO X — 9 operation(s) for trade.
  name: WOO X Trade API
  phrasing_intents:
  - id: getV3TradeOrder
    intent: Get a single order
    question: How do I look up one order by its ID?
  - id: postV3TradeOrder
    intent: Place a trade order
    question: How do I buy or sell a coin with a limit order?
  - id: putV3TradeOrder
    intent: Replace an order
    question: How do I edit an existing order?
  - id: deleteV3TradeOrder
    intent: Cancel a single order
    question: How do I cancel one order by its ID?
  - id: getV3TradeOrders
    intent: List my open and filled orders
    question: What orders have I placed recently?
  - id: deleteV3TradeOrders
    intent: Cancel several orders at once
    question: How do I cancel all my open orders in one go?
  - id: getV3TradeAlgoOrder
    intent: Get an algorithmic order
    question: How do I look up one algorithmic order?
  - id: postV3TradeAlgoOrder
    intent: Place a single algo order
    question: How do I submit one new algorithmic order on WOO X?
  phrasing_ops: 21
  slug: woox-trade-api
artifact_total: 39
common:
- group: build
  href: https://artifacts.apis.io/woox/integrations/woox-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/woox-integration-edges.yml
- group: start
  title: ''
  type: Login
  url: https://woox.io/login
- group: other
  href: https://artifacts.apis.io/woox/capabilities/woox-capability-edges.yml
  title: WOO X Business Capability Map
  type: CapabilityMap
  url: capabilities/woox-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.woox.io/hc/en-us/articles/4403851854233-Terms-of-service
- group: agent
  href: https://artifacts.apis.io/woox/agentic-access/woox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/woox-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/woox/rules/woox-rules.yml
  title: ''
  type: Spectral
  url: rules/woox-rules.yml
- group: design
  href: https://artifacts.apis.io/woox/json-ld/woox-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woox-context.jsonld
- group: design
  href: https://artifacts.apis.io/woox/vocabulary/woox-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/woox-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/woox/data-model/woox-data-model.yml
  title: ''
  type: DataModel
  url: data-model/woox-data-model.yml
- group: design
  href: https://artifacts.apis.io/woox/errors/woox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/woox-problem-types.yml
- group: design
  href: https://artifacts.apis.io/woox/conformance/woox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/woox-conformance.yml
- group: agent
  href: https://artifacts.apis.io/woox/llms/woox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/woox-llms.txt
- group: other
  href: https://artifacts.apis.io/woox/a2a/woox-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/woox-a2a.yml
- group: agent
  href: https://artifacts.apis.io/woox/well-known/woox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/woox-well-known.yml
- group: other
  href: https://artifacts.apis.io/woox/hosts/woox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/woox-hosts.yml
- group: other
  href: https://artifacts.apis.io/woox/vendors/woox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/woox-vendors.yml
- group: auth
  href: https://artifacts.apis.io/woox/authentication/woox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/woox-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://woox.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.woox.io/home
- group: docs
  title: ''
  type: APIReference
  url: https://developer.woox.io/api-reference
- group: docs
  title: ''
  type: Documentation
  url: https://developer.woox.io/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.woox.io/api-reference/guide
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.woox.io/changelog/release_note_v3
- group: company
  title: ''
  type: Blog
  url: https://woox.io/blog
- group: other
  title: ''
  type: Leadership
  url: https://woox.io/team
- group: operate
  title: ''
  type: Support
  url: https://support.woox.io/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://support.woox.io/hc/en-us/articles/4404573651097--Privacy-Policy
- group: agent
  href: https://artifacts.apis.io/woox/mcp/woox-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/woox-mcp.yml
- group: auth
  href: https://artifacts.apis.io/woox/security/woox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/woox-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/woox/terms/woox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/woox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/woox/privacy/woox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/woox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/woox/eligibility/woox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/woox-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/woox/ai-preferences/woox-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/woox-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/woox/data-license/woox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/woox-data-license.yml
created: '2026-10-13'
description: WOO X is a centralized cryptocurrency exchange offering spot, margin and perpetual futures trading. Its V3 REST API at api.woox.io exposes public market data (instruments, orderbook, klines, trades, funding rates) and authenticated trading, account, asset/wallet, spot-margin and futures endpoints, documented at developer.woox.io with a published OpenAPI definition and a documentation MCP server.
image: https://oss.woonetwork.org/static/woox/SEO_20240724.png
json_schemas:
- name: AccountInfoResponse
  property_count: 3
  slug: woox-account-info-response
- name: AdjustMargin
  property_count: 5
  slug: woox-adjust-margin
- name: CommonResponse
  property_count: 2
  slug: woox-common-response
- name: CreateOrder
  property_count: 14
  slug: woox-create-order
- name: DefaultMarginModeResponse
  property_count: 3
  slug: woox-default-margin-mode-response
- name: FundingRateResponse
  property_count: 3
  slug: woox-funding-rate-response
- name: FuturesResponse
  property_count: 3
  slug: woox-futures-response
- name: GetAlgoOrderResponse
  property_count: 3
  slug: woox-get-algo-order-response
- name: GetBalancesResponse
  property_count: 3
  slug: woox-get-balances-response
- name: GetFundingFeeHistoryResponse
  property_count: 3
  slug: woox-get-funding-fee-history-response
- name: GetInterestHistoryResponse
  property_count: 3
  slug: woox-get-interest-history-response
- name: GetMaxMarginResponse
  property_count: 3
  slug: woox-get-max-margin-response
- name: GetPositionsResponse
  property_count: 3
  slug: woox-get-positions-response
- name: InstrumentsResponse
  property_count: 3
  slug: woox-instruments-response
- name: InterestRateResponse
  property_count: 3
  slug: woox-interest-rate-response
- name: InterestRepay
  property_count: 2
  slug: woox-interest-repay
- name: KlineHistoryResponse
  property_count: 3
  slug: woox-kline-history-response
- name: KlineResponse
  property_count: 3
  slug: woox-kline-response
- name: LeverageResponse
  property_count: 3
  slug: woox-leverage-response
- name: SetAccountMarginMode
  property_count: 1
  slug: woox-set-account-margin-mode
- name: SetFuturesLeverage
  property_count: 4
  slug: woox-set-futures-leverage
- name: SetLeverage
  property_count: 1
  slug: woox-set-leverage
- name: Stop bracket
  property_count: 15
  slug: woox-stop-bracket-stop-bracket
- name: TokenNetworkResponse
  property_count: 3
  slug: woox-token-network-response
- name: WalletHistoryResponse
  property_count: 3
  slug: woox-wallet-history-response
jsonld:
- class_count: 21
  name: Woox Context
  property_count: 68
  slug: woox-context
layout: provider
mcp_servers:
- description: Remote MCP server at developer.woox.io over HTTP; 3 tools listed.
  name: WOO X MCP Server
  slug: woo-docs
modified: '2026-10-13'
name: WOO X
nav: Providers
network: true
overview: 'WOO X publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Asset API, Futures API, and 5 more. Tagged areas include Company, Cryptocurrency, Exchange, Trading, and Derivatives.


  The WOO X catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WOO X''s developer surface includes authentication, API reference, documentation, getting-started guide, changelog, engineering blog, support, and 27 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: WOO X API Rules
  rule_count: 62
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 7
  slug: woox-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.6
      score: 25.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.22
  coverage:
    artifact_dirs: 33
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 77.6
    developer_ergonomics: 55.8
    discoverability: 76.7
    operational_transparency: 14.3
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/woox/woox-2026-11-03T150233.png
security:
- kind: authentication
  name: WOO X Authentication
  slug: woox-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: WOO X Domain Security
  slug: woox-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: woox
tags:
- Company
- Cryptocurrency
- Exchange
- Trading
- Derivatives
website: https://woox.io
---
