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
  band_gated_from: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: WazirX Agentic Access
  operation_count: 27
  slug: wazirx-agentic-access
  summary_line: 27 operations · 6 acting
api_count: 1
apis:
- description: The WazirX WebSocket API provides real-time streaming for market data including trades, 24hr tickers, candlestick (kline) data, and order book depth updates. Private streams for account balance change
  name: WazirX WebSocket API
  slug: wazirx-websocket-api-2
- baseURL: https://api.wazirx.com
  baseurl_source: declared
  description: Authenticated endpoints for account information and balances
  name: WazirX Account API
  slug: wazirx-account-api
- baseURL: https://api.wazirx.com
  baseurl_source: declared
  conformant_ops: 2
  description: General API endpoints for connectivity and system information
  name: WazirX General API
  slug: wazirx-general-api
- baseURL: https://api.wazirx.com
  baseurl_source: declared
  conformant_ops: 1
  description: Public market data endpoints for price, volume, and order book information
  name: WazirX Market Data API
  slug: wazirx-market-data-api
- baseURL: https://api.wazirx.com
  baseurl_source: declared
  description: Authenticated endpoints for sub-account management and fund transfers
  name: WazirX Sub-Account API
  slug: wazirx-sub-account-api
- baseURL: https://api.wazirx.com
  baseurl_source: declared
  description: Authenticated endpoints for order management and trade history
  name: WazirX Trading API
  slug: wazirx-trading-api
- baseURL: https://api.wazirx.com
  baseurl_source: declared
  description: Authenticated endpoints for coin and withdrawal/deposit management
  name: WazirX Wallet API
  slug: wazirx-wallet-api
- baseURL: https://api.wazirx.com
  baseurl_source: declared
  description: Endpoints for WebSocket authentication token generation
  name: WazirX WebSocket API
  slug: wazirx-websocket-api
artifact_total: 54
collections:
- collection_type: open
  name: WazirX REST Account API
  slug: open-wazirx-account-api
- collection_type: open
  name: WazirX REST Account General API
  slug: open-wazirx-general-api
- collection_type: open
  name: WazirX REST Account Market Data API
  slug: open-wazirx-market-data-api
- collection_type: open
  name: WazirX REST Account Sub-Account API
  slug: open-wazirx-sub-account-api
- collection_type: open
  name: WazirX REST Account Trading API
  slug: open-wazirx-trading-api
- collection_type: open
  name: WazirX REST Account Wallet API
  slug: open-wazirx-wallet-api
- collection_type: open
  name: WazirX REST Account WebSocket API
  slug: open-wazirx-websocket-api
common:
- group: design
  href: https://artifacts.apis.io/wazirx/rules/wazirx-rules.yml
  title: ''
  type: Spectral
  url: rules/wazirx-rules.yml
- group: design
  href: https://artifacts.apis.io/wazirx/rules/wazirx-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/wazirx-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/wazirx/json-ld/wazirx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wazirx-context.jsonld
- group: design
  href: https://artifacts.apis.io/wazirx/vocabulary/wazirx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wazirx-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wazirx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wazirx/data-model/wazirx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wazirx-data-model.yml
- group: design
  href: https://artifacts.apis.io/wazirx/errors/wazirx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wazirx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wazirx/conformance/wazirx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wazirx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wazirx/well-known/wazirx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wazirx-well-known.yml
- group: other
  href: https://artifacts.apis.io/wazirx/hosts/wazirx-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wazirx-hosts.yml
- group: build
  href: https://artifacts.apis.io/wazirx/integrations/wazirx-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wazirx-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wazirx/vendors/wazirx-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wazirx-vendors.yml
- group: other
  href: https://artifacts.apis.io/wazirx/capabilities/wazirx-capability-edges.yml
  title: WazirX Business Capability Map
  type: X-CapabilityMap
  url: capabilities/wazirx-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wazirx/agentic-access/wazirx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wazirx-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wazirx/security/wazirx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wazirx-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wazirx/authentication/wazirx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wazirx-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://wazirx.com/
- group: company
  title: ''
  type: Blog
  url: https://wazirx.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.wazirx.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/WazirX
- group: operate
  title: ''
  type: Status
  url: https://wazirx.statuspage.io/
- group: start
  title: ''
  type: Signup
  url: https://wazirx.com/register
- group: start
  title: ''
  type: Login
  url: https://wazirx.com/login
- group: auth
  title: ''
  type: ApiKeysSettings
  url: https://wazirx.com/settings/keys
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wazirx.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wazirx.com/privacy
- group: other
  href: https://artifacts.apis.io/wazirx/eligibility/wazirx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wazirx-eligibility.yml
created: '2026-06-13'
description: WazirX is an Indian cryptocurrency exchange (transitioning to Zettai) providing REST and WebSocket APIs for spot trading on INR and crypto markets, order management, market data, account management, and wallet operations. The exchange supports automated trading via HMAC SHA256-authenticated endpoints and real-time streaming through WebSocket connections.
examples:
- key_count: 3
  name: Exchange Info Response
  slug: exchange-info-response
- key_count: 3
  name: Order Book Response
  slug: order-book-response
- key_count: 9
  name: Order Create Request
  slug: order-create-request
- key_count: 12
  name: Order Response
  slug: order-response
- key_count: 0
  name: Ping Response
  slug: ping-response
- key_count: 11
  name: Ticker 24Hr Response
  slug: ticker-24hr-response
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wazirx.png
json_schemas:
- name: WazirX Order
  property_count: 12
  slug: order
- name: WazirX 24hr Ticker
  property_count: 11
  slug: ticker
- name: WazirX Trade
  property_count: 6
  slug: trade
- name: AccountInfo
  property_count: 4
  slug: wazirx-account-info
- name: AuthToken
  property_count: 2
  slug: wazirx-auth-token
- name: CoinInfo
  property_count: 5
  slug: wazirx-coin-info
- name: DepositAddress
  property_count: 4
  slug: wazirx-deposit-address
- name: ExchangeInfo
  property_count: 3
  slug: wazirx-exchange-info
- name: Fund
  property_count: 4
  slug: wazirx-fund
- name: Kline
  property_count: 0
  slug: wazirx-kline
- name: MyTrade
  property_count: 11
  slug: wazirx-my-trade
- name: OrderBook
  property_count: 3
  slug: wazirx-order-book
- name: Order
  property_count: 12
  slug: wazirx-order
- name: ServerTime
  property_count: 1
  slug: wazirx-server-time
- name: SubAccount
  property_count: 7
  slug: wazirx-sub-account
- name: SubAccountTransferHistory
  property_count: 7
  slug: wazirx-sub-account-transfer-history
- name: SubAccountTransfer
  property_count: 2
  slug: wazirx-sub-account-transfer
- name: SystemStatus
  property_count: 2
  slug: wazirx-system-status
- name: Ticker24hr
  property_count: 11
  slug: wazirx-ticker24hr
- name: Trade
  property_count: 6
  slug: wazirx-trade
- name: Withdrawal
  property_count: 11
  slug: wazirx-withdrawal
jsonld:
- class_count: 0
  name: Api Context
  property_count: 0
  slug: api
- class_count: 21
  name: Wazirx Context
  property_count: 79
  slug: wazirx-context
layout: provider
modified: '2026-06-13'
name: WazirX
nav: Providers
network: true
overview: 'WazirX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, General API, Market Data API, and 5 more. Tagged areas include Cryptocurrency, Exchange, Trading, INR, and India.


  The WazirX catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  WazirX''s developer surface includes authentication, engineering blog, support, GitHub presence, status page, signup flow, and 21 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 37
rate_limits:
- limit_count: 5
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WazirX — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: wazirx-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: WazirX API Rules
  rule_count: 65
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 6
  slug: wazirx-rules
score:
  band: thin
  composite: 36.2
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
    base: 37.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.23
  coverage:
    artifact_dirs: 32
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.5
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 32.0
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 30.7
  provenance:
    agentic_access: derived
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
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wazirx/wazirx-2026-06-20T201306.png
security:
- kind: authentication
  name: WazirX Authentication
  slug: wazirx-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: WazirX Domain Security
  slug: wazirx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: wazirx-sub-account-fund-transfer-and-verify
  slug: wazirx-sub-account-fund-transfer-and-verify
  url: https://artifacts.apis.io/wazirx/skills/wazirx-sub-account-fund-transfer-and-verify.md
- name: wazirx-trading-place-and-manage-order
  slug: wazirx-trading-place-and-manage-order
  url: https://artifacts.apis.io/wazirx/skills/wazirx-trading-place-and-manage-order.md
slug: wazirx
tags:
- Cryptocurrency
- Exchange
- Trading
- INR
- India
- Bitcoin
- WebSocket
- Market Data
website: https://wazirx.com/
---
