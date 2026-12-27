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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: XT.COM Agentic Access
  operation_count: 129
  slug: xt-com-agentic-access
  summary_line: 129 operations · 27 acting
api_count: 2
apis:
- description: XT.COM spot trading REST API (v4) for market data, orders, balances, deposits and withdrawals. Documented at doc.xt.com/spot; no machine-readable contract is published for it.
  name: XT.COM Spot API
  slug: spot-api
- description: Local stdio MCP server and agent skills published by XT.COM for market research and spot/futures trading from AI assistants.
  name: XT TradeKit MCP Server
  slug: tradekit-mcp
- baseURL: https://fapi.xt.com/future/market
  baseurl_source: declared
  conformant_ops: 0
  description: Basic Error Controller
  name: XT.COM Basic Error Controller API
  slug: xt-com-basic-error-controller-api
- baseURL: https://fapi.xt.com/future/market
  baseurl_source: declared
  conformant_ops: 0
  description: Contract Info Controller
  name: XT.COM 合约信息 API
  slug: xt-com-default-api
- baseURL: https://fapi.xt.com/future/market
  baseurl_source: declared
  conformant_ops: 0
  description: Listen Key Controller
  name: XT.COM Listen Key API
  slug: xt-com-listenkey-api
- baseURL: https://fapi.xt.com/future/market
  baseurl_source: declared
  conformant_ops: 0
  description: Smart Money Order Controller
  name: XT.COM 合约聪明钱 Order API
  slug: xt-com-order-api
- baseURL: https://fapi.xt.com/future/market
  baseurl_source: declared
  description: Symbol Controller
  name: XT.COM Symbol Controller API
  slug: xt-com-symbol-controller-api
- baseURL: https://fapi.xt.com/future/market
  baseurl_source: declared
  conformant_ops: 0
  description: Symbol V 2 Controller
  name: XT.COM 获取交易对配置信息(v2) API
  slug: xt-com-v2-api
- baseURL: https://fapi.xt.com/future/market
  baseurl_source: declared
  conformant_ops: 0
  description: Symbol V 3 Controller
  name: XT.COM 获取交易对配置信息(v3) API
  slug: xt-com-v3-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/xt-com/capabilities/xt-com-capability-edges.yml
  title: XT.COM Business Capability Map
  type: CapabilityMap
  url: capabilities/xt-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/xt-com/rate-limits/xt-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xt-com-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/xt-com/authentication/xt-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xt-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/xt-com/errors/xt-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/xt-com-error-codes.yml
- group: other
  href: https://artifacts.apis.io/xt-com/overlays/xt-com-futures-market-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/xt-com-futures-market-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/xt-com/agentic-access/xt-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xt-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/xt-com/rules/xt-com-rules.yml
  title: ''
  type: Spectral
  url: rules/xt-com-rules.yml
- group: design
  href: https://artifacts.apis.io/xt-com/json-ld/xt-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xt-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/xt-com/vocabulary/xt-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xt-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/xt-com/data-model/xt-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xt-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/xt-com/errors/xt-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xt-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xt-com/conformance/xt-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xt-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xt-com/well-known/xt-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xt-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/xt-com/hosts/xt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xt-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/xt-com/vendors/xt-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xt-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/xt-com/packages/xt-com-packages.yml
  title: ''
  type: SDKs
  url: packages/xt-com-packages.yml
- group: build
  href: https://artifacts.apis.io/xt-com/packages/xt-com-packages.yml
  title: ''
  type: Packages
  url: packages/xt-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/xt-com/security/xt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.xt.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://doc.xt.com
- group: docs
  title: ''
  type: Documentation
  url: https://doc.xt.com
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.xt.com/index/quick-start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/XtApis
- group: company
  title: ''
  type: Blog
  url: https://www.xt.com/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.xt.com/en/price
- group: start
  title: ''
  type: SignUp
  url: https://www.xt.com/en/accounts/register
- group: start
  title: ''
  type: Login
  url: https://www.xt.com/en/accounts/login
- group: operate
  title: ''
  type: Support
  url: https://support.xt.com/hc/zh-cn
created: '2026-10-13'
description: XT.COM is a centralized cryptocurrency exchange offering spot, margin, USDT-M and coin-M futures, copy trading, earn and loan products. Its developer program at doc.xt.com documents REST and WebSocket APIs on sapi.xt.com (spot) and fapi.xt.com (futures), publishes OpenAPI 3.0 contracts for the futures market-data and user APIs in github.com/XtApis/xt-api, an official Python connector (pyxt), and a local MCP server with agent skills (XT TradeKit).
image: https://a.static-global.com/home_seo/en.jpg
json_schemas:
- name: CommonResponse«List«EventFutureConfigVO»»
  property_count: 4
  slug: xt-com-common-response-list-event-future-config-vo
- name: CommonResponse«List«SatisfactionFeedbackTypeDTO»»
  property_count: 4
  slug: xt-com-common-response-list-satisfaction-feedback-type-dto
- name: CommonResponse«List«SymbolBracketCacheDTO»»
  property_count: 4
  slug: xt-com-common-response-list-symbol-bracket-cache-dto
- name: CommonResponse«MongoPageResult«AutoDeleverageHistoryVO»»
  property_count: 4
  slug: xt-com-common-response-mongo-page-result-auto-deleverage-history-vo
- name: CommonResponse«MongoPageResult«DepositCouponDetailVO»»
  property_count: 4
  slug: xt-com-common-response-mongo-page-result-deposit-coupon-detail-vo
- name: CommonResponse«MongoPageResult«FundRateRecordDetailVO»»
  property_count: 4
  slug: xt-com-common-response-mongo-page-result-fund-rate-record-detail-vo
- name: CommonResponse«MongoPageResult«FundRateRecordVO»»
  property_count: 4
  slug: xt-com-common-response-mongo-page-result-fund-rate-record-vo
- name: CommonResponse«MongoPageResult«RiskBalanceVO»»
  property_count: 4
  slug: xt-com-common-response-mongo-page-result-risk-balance-vo
- name: ContractVO
  property_count: 25
  slug: xt-com-contract-vo
- name: OrderBookVO
  property_count: 4
  slug: xt-com-order-book-vo
- name: UserCollectionDTO
  property_count: 1
  slug: xt-com-user-collection-dto
- name: UserStepApplyDTO
  property_count: 4
  slug: xt-com-user-step-apply-dto
jsonld:
- class_count: 120
  name: Xt Com Context
  property_count: 232
  slug: xt-com-context
layout: provider
mcp_servers:
- description: 'XT.COM publishes XT TradeKit (github.com/XtApis/AItradekit, the XtApis org linked from doc.xt.com), a local Python MCP server run over stdio plus seven agent skills. No hosted/remote MCP endpoint was '
  name: XT.COM MCP Server
  slug: xt-com-mcp-yml
modified: '2026-10-13'
name: XT.COM
nav: Providers
network: true
overview: 'XT.COM publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Basic Error Controller API, 合约信息 API, Listen Key API, and 6 more. Tagged areas include Company, Cryptocurrency, Exchange, Trading, and Futures.


  The XT.COM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  XT.COM''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, support, and 21 more developer resources.'
random_paper: 0
rate_limits:
- limit_count: 2
  name: XT.COM Rate Limits
  slug: xt-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: XT.COM API Rules
  rule_count: 16
  severity_counts:
    error: 13
    hint: 0
    info: 2
    warn: 1
  slug: xt-com-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.6
      score: 11.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.36
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 60.7
    developer_ergonomics: 55.8
    discoverability: 65.0
    operational_transparency: 23.8
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/xt-com/xt-com-2026-11-03T150315.png
security:
- kind: authentication
  name: XT.COM Authentication
  slug: xt-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: XT.COM Domain Security
  slug: xt-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xt-com
tags:
- Company
- Cryptocurrency
- Exchange
- Trading
- Futures
- Market Data
- Blockchain
website: https://www.xt.com
---
