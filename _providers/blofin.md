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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 35.7
  scored_at: '2026-12-26'
api_count: 11
apis:
- description: OAuth-based broker API at oauth.blofin.com for brokers to obtain tokens and user info, create API keys on a user's behalf and query deposit addresses and status. Its operations are in the generated Bl
  name: BloFin Broker API
  slug: blofin-broker-api
- description: Public and private WebSocket channels for futures (wss://openapi.blofin.com/ws/public, /ws/private), spot (/ws/spot/public, /ws/spot/private) and copy trading (/ws/copytrading/private); demo equivalen
  name: BloFin WebSocket API
  slug: blofin-websocket-api
- baseURL: https://openapi.blofin.com
  baseurl_source: declared
  conformant_ops: 6
  description: The Account API from BloFin — 12 operation(s) for account.
  name: BloFin Account API
  slug: blofin-account-api
- baseURL: https://openapi.blofin.com
  baseurl_source: declared
  conformant_ops: 5
  description: The Affiliate API from BloFin — 6 operation(s) for affiliate.
  name: BloFin Affiliate API
  slug: blofin-affiliate-api
- baseURL: https://openapi.blofin.com
  baseurl_source: declared
  conformant_ops: 5
  description: The Asset API from BloFin — 9 operation(s) for asset.
  name: BloFin Asset API
  slug: blofin-asset-api
- baseURL: https://openapi.blofin.com
  baseurl_source: declared
  conformant_ops: 10
  description: The Copytrading API from BloFin — 23 operation(s) for copytrading.
  name: BloFin Copytrading API
  slug: blofin-copytrading-api
- baseURL: https://openapi.blofin.com
  baseurl_source: declared
  conformant_ops: 5
  description: The Market API from BloFin — 12 operation(s) for market.
  name: BloFin Market API
  slug: blofin-market-api
- baseURL: https://openapi.blofin.com
  baseurl_source: declared
  description: The Oauth API from BloFin — 6 operation(s) for oauth.
  name: BloFin OAuth API
  slug: blofin-oauth-api
- baseURL: https://openapi.blofin.com
  baseurl_source: declared
  description: The Spot API from BloFin — 18 operation(s) for spot.
  name: BloFin Spot API
  slug: blofin-spot-api
- baseURL: https://openapi.blofin.com
  baseurl_source: declared
  conformant_ops: 5
  description: The Trade API from BloFin — 23 operation(s) for trade.
  name: BloFin Trade API
  slug: blofin-trade-api
- baseURL: https://openapi.blofin.com
  baseurl_source: declared
  conformant_ops: 1
  description: The User API from BloFin — 1 operation(s) for user.
  name: BloFin User API
  slug: blofin-user-api
artifact_total: 51
common:
- group: operate
  href: https://artifacts.apis.io/blofin/rate-limits/blofin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blofin-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/blofin/rules/blofin-rules.yml
  title: ''
  type: Spectral
  url: rules/blofin-rules.yml
- group: design
  href: https://artifacts.apis.io/blofin/json-ld/blofin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blofin-context.jsonld
- group: design
  href: https://artifacts.apis.io/blofin/vocabulary/blofin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blofin-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/blofin/data-model/blofin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blofin-data-model.yml
- group: build
  href: https://artifacts.apis.io/blofin/cli/blofin-cli.yml
  title: ''
  type: CLI
  url: cli/blofin-cli.yml
- group: operate
  href: https://artifacts.apis.io/blofin/changelog/blofin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/blofin-changelog.yml
- group: design
  href: https://artifacts.apis.io/blofin/conventions/blofin-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/blofin-conventions.yml
- group: design
  href: https://artifacts.apis.io/blofin/conventions/blofin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blofin-conventions.yml
- group: start
  href: https://artifacts.apis.io/blofin/sandbox/blofin-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/blofin-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/blofin/authentication/blofin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blofin-authentication.yml
- group: design
  href: https://artifacts.apis.io/blofin/lifecycle/blofin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blofin-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blofin/errors/blofin-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/blofin-error-codes.yml
- group: design
  href: https://artifacts.apis.io/blofin/conformance/blofin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blofin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blofin/llms/blofin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blofin-llms.txt
- group: agent
  href: https://artifacts.apis.io/blofin/mcp/blofin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/blofin-mcp.yml
- group: agent
  href: https://artifacts.apis.io/blofin/well-known/blofin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blofin-well-known.yml
- group: other
  href: https://artifacts.apis.io/blofin/hosts/blofin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blofin-hosts.yml
- group: other
  href: https://artifacts.apis.io/blofin/vendors/blofin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blofin-vendors.yml
- group: build
  href: https://artifacts.apis.io/blofin/packages/blofin-packages.yml
  title: ''
  type: SDKs
  url: packages/blofin-packages.yml
- group: build
  href: https://artifacts.apis.io/blofin/packages/blofin-packages.yml
  title: ''
  type: Packages
  url: packages/blofin-packages.yml
- group: auth
  href: https://artifacts.apis.io/blofin/security/blofin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blofin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blofin.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.blofin.com/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.blofin.com/index.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.blofin.com/changelog.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blofin
- group: operate
  title: ''
  type: Support
  url: https://support.blofin.com/hc/en-us
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/blofin/blofin-skills-hub
created: '2026-10-13'
description: 'BloFin is a cryptocurrency exchange offering spot, perpetual futures and copy trading. Its public Open API (base https://openapi.blofin.com, demo https://demo-trading-openapi.blofin.com) exposes REST endpoints for public market data, account, trading, asset management, affiliate and copy trading, plus public and private WebSocket channels, authenticated with ACCESS-KEY / ACCESS-SIGN HMAC-signed headers; a separate OAuth broker API runs at oauth.blofin.com. BloFin also publishes an official MCP server (blofin-mcp), an agent-first CLI (blofin-cli), a Python SDK and an agent skills hub on GitHub. Surfaced via the API Evangelist harvest backlog (source: market-gap:crypto-exchanges).'
image: https://s2.blofin.com/icons/blofin/favicon-v2.ico
json_schemas:
- name: GetApiV1AccountBalanceResponse
  property_count: 14
  slug: blofin-get-api-v1-account-balance-response
- name: GetApiV1AccountFundingFeesResponse
  property_count: 8
  slug: blofin-get-api-v1-account-funding-fees-response
- name: GetApiV1AccountPositionsHistoryResponse
  property_count: 18
  slug: blofin-get-api-v1-account-positions-history-response
- name: GetApiV1AccountPositionsResponse
  property_count: 20
  slug: blofin-get-api-v1-account-positions-response
- name: GetApiV1AffiliateInviteesResponse
  property_count: 21
  slug: blofin-get-api-v1-affiliate-invitees-response
- name: GetApiV1AssetBillsResponse
  property_count: 7
  slug: blofin-get-api-v1-asset-bills-response
- name: GetApiV1AssetCurrenciesResponse
  property_count: 14
  slug: blofin-get-api-v1-asset-currencies-response
- name: GetApiV1AssetDepositHistoryResponse
  property_count: 10
  slug: blofin-get-api-v1-asset-deposit-history-response
- name: GetApiV1AssetWithdrawalHistoryResponse
  property_count: 14
  slug: blofin-get-api-v1-asset-withdrawal-history-response
- name: GetApiV1CopytradingTradeOrdersPendingResponse
  property_count: 21
  slug: blofin-get-api-v1-copytrading-trade-orders-pending-response
- name: GetApiV1MarketCandlesResponse
  property_count: 9
  slug: blofin-get-api-v1-market-candles-response
- name: GetApiV1MarketInstrumentsHistoryResponse
  property_count: 15
  slug: blofin-get-api-v1-market-instruments-history-response
- name: GetApiV1MarketInstrumentsResponse
  property_count: 18
  slug: blofin-get-api-v1-market-instruments-response
- name: GetApiV1MarketMarkPriceResponse
  property_count: 4
  slug: blofin-get-api-v1-market-mark-price-response
- name: GetApiV1MarketTickersResponse
  property_count: 13
  slug: blofin-get-api-v1-market-tickers-response
- name: GetApiV1MarketTradesResponse
  property_count: 6
  slug: blofin-get-api-v1-market-trades-response
- name: GetApiV1SpotTradeOrderDetailResponse
  property_count: 28
  slug: blofin-get-api-v1-spot-trade-order-detail-response
- name: GetApiV1SpotTradeOrdersAlgoHistoryResponse
  property_count: 18
  slug: blofin-get-api-v1-spot-trade-orders-algo-history-response
- name: GetApiV1SpotTradeOrdersAlgoPendingResponse
  property_count: 17
  slug: blofin-get-api-v1-spot-trade-orders-algo-pending-response
- name: GetApiV1SpotTradeOrdersHistoryResponse
  property_count: 29
  slug: blofin-get-api-v1-spot-trade-orders-history-response
- name: GetApiV1TradeOrdersHistoryResponse
  property_count: 31
  slug: blofin-get-api-v1-trade-orders-history-response
- name: GetApiV1UserQueryApikeyResponse
  property_count: 10
  slug: blofin-get-api-v1-user-query-apikey-response
- name: GetOauthResponse
  property_count: 2
  slug: blofin-get-oauth-response
- name: PostApiV1AccountSetLeverageRequest
  property_count: 5
  slug: blofin-post-api-v1-account-set-leverage-request
- name: PostApiV1AccountSetPositionModeRequest
  property_count: 2
  slug: blofin-post-api-v1-account-set-position-mode-request
- name: PostApiV1AssetTransferRequest
  property_count: 7
  slug: blofin-post-api-v1-asset-transfer-request
- name: PostApiV1AssetWithdrawalApplyRequest
  property_count: 9
  slug: blofin-post-api-v1-asset-withdrawal-apply-request
- name: PostApiV1SpotTradeBatchOrdersRequest
  property_count: 9
  slug: blofin-post-api-v1-spot-trade-batch-orders-request
- name: PostApiV1SpotTradeOrderRequest
  property_count: 9
  slug: blofin-post-api-v1-spot-trade-order-request
- name: PostApiV1TradeBatchOrdersRequest
  property_count: 17
  slug: blofin-post-api-v1-trade-batch-orders-request
- name: PostApiV1TradeOrderRequest
  property_count: 16
  slug: blofin-post-api-v1-trade-order-request
- name: PostApiV1TradeOrderTpslRequest
  property_count: 15
  slug: blofin-post-api-v1-trade-order-tpsl-request
- name: PostOauthTokenResponse
  property_count: 2
  slug: blofin-post-oauth-token-response
jsonld:
- class_count: 120
  name: Blofin Context
  property_count: 244
  slug: blofin-context
layout: provider
mcp_servers:
- description: Official MCP server for the BloFin exchange API (market data, account, trading, asset management), documented at https://docs.blofin.com/index.html#mcp-server.
  name: BloFin MCP Server
  slug: blofin-mcp-server
modified: '2026-10-13'
name: BloFin
nav: Providers
network: true
overview: 'BloFin is listed with 11 APIs on the [APIs.io](https://apis.io/) network, including Account API, Affiliate API, Asset API, and 8 more. Tagged areas include Company, Cryptocurrency, Cryptocurrency Exchange, Trading, and Futures.


  The BloFin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BloFin''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, support, and 22 more developer resources.'
plans:
- name: BloFin Plans Pricing
  plan_count: 0
  slug: blofin-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: BloFin Rate Limits
  slug: blofin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: BloFin API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 3
  slug: blofin-rules
score:
  band: thin
  composite: 35.3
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
    base: 36.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.26
  coverage:
    artifact_dirs: 29
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 29.7
    developer_ergonomics: 62.1
    discoverability: 76.7
    operational_transparency: 47.6
  previous_composite: 35.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 10
      marker_coverage: 100.0
      total: 10
    mcp: first-party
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
screenshot: https://apis.io/screenshots/blofin/blofin-2026-11-03T122031.png
security:
- kind: authentication
  name: BloFin Authentication
  slug: blofin-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: BloFin Domain Security
  slug: blofin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blofin
tags:
- Company
- Cryptocurrency
- Cryptocurrency Exchange
- Trading
- Futures
- Spot Trading
- Copy Trading
- WebSocket
website: https://blofin.com
---
