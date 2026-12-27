---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: quantsonar-com Agentic Access
  operation_count: 46
  slug: quantsonar-com-agentic-access
  summary_line: 46 operations
api_count: 1
apis:
- baseURL: https://quantsonar.com
  baseurl_source: declared
  description: The 分红送股 API from quantsonar-com — 38 operation(s) for 分红送股.
  name: quantsonar-com 分红送股 API
  phrasing_intents:
  - id: handler_v1_shareholders_dividend_get
    intent: Get dividends and stock dividends
    question: What dividends and stock dividends has a company paid?
  - id: handler_v1_reference_stocks_get
    intent: List stocks
    question: Which stocks trade on the Shanghai or Shenzhen exchanges?
  - id: handler_v1_reference_industries_get
    intent: Get a stock's industry classification
    question: Which industry does a given stock belong to?
  - id: handler_v1_reference_trade_calendar_get
    intent: Get a stock exchange's trading calendar
    question: Is a particular date a trading day on the Shanghai exchange?
  - id: handler_v1_fx_daily_get
    intent: Get forex daily data
    question: What was the daily forex rate for USDCNH?
  - id: get_news_flash_v1_news_flash_get
    intent: Get real-time financial news flashes
    question: What are the latest financial news flashes from财联社, 金十 or 新浪?
  - id: get_realtime_v1_market_realtime_get
    intent: Get real-time market snapshots
    question: What is the latest real-time snapshot for a stock?
  - id: handler_v1_indices_daily_get
    intent: Get index daily data
    question: What were the daily values of the CSI 300 index?
  phrasing_ops: 38
  slug: quantsonar-com-default-api
- baseURL: https://quantsonar.com
  baseurl_source: declared
  description: The ETF API from quantsonar-com — 7 operation(s) for etf.
  name: quantsonar-com ETF API
  phrasing_intents:
  - id: handler_v1_etf_basic_get
    intent: Get basic information for an ETF
    question: What is the name and type of a given ETF?
  - id: handler_v1_etf_daily_get
    intent: Get daily price history for an ETF
    question: What were an ETF's daily prices over a date range?
  - id: handler_v1_etf_adj_factor_get
    intent: Get ETF daily price adjustment factors
    question: What are the daily adjustment factors for an ETF?
  - id: handler_v1_etf_nav_get
    intent: Get an ETF's net asset value
    question: What is an ETF's net asset value?
  - id: handler_v1_etf_portfolio_get
    intent: Get an ETF's holdings
    question: Which stocks make up a given ETF?
  - id: handler_v1_etf_share_size_get
    intent: Get an ETF's shares and size
    question: How many shares does an ETF have and what is its size?
  - id: handler_v1_etf_tracking_indices_get
    intent: Get the index an ETF tracks
    question: Which index does a given ETF track?
  phrasing_ops: 7
  slug: quantsonar-com-etf-api
- baseURL: https://quantsonar.com
  baseurl_source: declared
  description: The Health API from quantsonar-com — 1 operation(s) for health.
  name: quantsonar-com Health API
  phrasing_intents:
  - id: health_health_get
    intent: Check the agent data health service
    question: Is the agent data health service up?
  phrasing_ops: 1
  slug: quantsonar-com-health-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/quantsonar-com/capabilities/quantsonar-com-capability-edges.yml
  title: quantsonar-com Business Capability Map
  type: CapabilityMap
  url: capabilities/quantsonar-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/quantsonar-com/agentic-access/quantsonar-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quantsonar-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/quantsonar-com/rate-limits/quantsonar-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quantsonar-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quantsonar-com/plans/quantsonar-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quantsonar-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/quantsonar-com/rules/quantsonar-com-rules.yml
  title: ''
  type: Spectral
  url: rules/quantsonar-com-rules.yml
- group: design
  href: https://artifacts.apis.io/quantsonar-com/json-ld/quantsonar-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quantsonar-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/quantsonar-com/vocabulary/quantsonar-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quantsonar-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/quantsonar-com/data-model/quantsonar-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quantsonar-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/quantsonar-com/changelog/quantsonar-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/quantsonar-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/quantsonar-com/conventions/quantsonar-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quantsonar-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/quantsonar-com/authentication/quantsonar-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quantsonar-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/quantsonar-com/lifecycle/quantsonar-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quantsonar-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/quantsonar-com/errors/quantsonar-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quantsonar-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quantsonar-com/conformance/quantsonar-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quantsonar-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quantsonar-com/llms/quantsonar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quantsonar-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/quantsonar-com/mcp/quantsonar-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/quantsonar-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/quantsonar-com/hosts/quantsonar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quantsonar-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/quantsonar-com/packages/quantsonar-com-packages.yml
  title: ''
  type: SDKs
  url: packages/quantsonar-com-packages.yml
- group: build
  href: https://artifacts.apis.io/quantsonar-com/packages/quantsonar-com-packages.yml
  title: ''
  type: Packages
  url: packages/quantsonar-com-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://quantsonar.com/changelog
- group: auth
  href: https://artifacts.apis.io/quantsonar-com/security/quantsonar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantsonar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quantsonar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://quantsonar.com/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://quantsonar.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://quantsonar.com/en/docs
- group: operate
  title: ''
  type: Support
  url: mailto:support@quantsonar.com
- group: commercial
  title: ''
  type: Pricing
  url: https://quantsonar.com/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://quantsonar.com/en/register
- group: start
  title: ''
  type: Login
  url: https://quantsonar.com/en/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quantsonar.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quantsonar.com/en/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/QuantSonar
- group: other
  title: ''
  type: Image
  url: https://quantsonar.com/favicon.svg
- group: commercial
  href: https://artifacts.apis.io/quantsonar-com/terms/quantsonar-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quantsonar-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quantsonar-com/privacy/quantsonar-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quantsonar-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/quantsonar-com/eligibility/quantsonar-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quantsonar-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/quantsonar-com/ai-preferences/quantsonar-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/quantsonar-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/quantsonar-com/data-license/quantsonar-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/quantsonar-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/quantsonar/quantsonar-skills
created: '2026-10-31'
description: QuantSonar provides a hosted China stock data API for A-shares, ETFs and financials, available through a Python SDK, MCP server and REST for research and AI agents. The service delivers real-time and historical market data, supports integration with AI agents, and offers comprehensive documentation, pricing details, and support channels for developers and analysts.
finops:
- has_sources: true
  method: derived
  name: quantsonar-com Finops
  primary_unit: ''
  service_category: ''
  slug: quantsonar-com-finops
  template: true
jsonld:
- class_count: 9
  name: Quantsonar Com Context
  property_count: 17
  slug: quantsonar-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at quantsonar.com requiring an API key.
  name: quantsonar-com MCP Server
  slug: quantsonar-com-mcp-yml
modified: '2026-10-31'
name: quantsonar-com
nav: Providers
network: true
overview: 'quantsonar-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: 分红送股 API, ETF API, and Health API. Tagged areas include Company, Finance, Data, China, and Stock Market.


  The quantsonar-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  quantsonar-com''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, pricing, and 32 more developer resources.'
plans:
- name: quantsonar-com Plans Pricing
  plan_count: 4
  slug: quantsonar-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 4
  name: quantsonar-com Rate Limits
  slug: quantsonar-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: quantsonar-com API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 3
  slug: quantsonar-com-rules
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 57.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.26
  coverage:
    artifact_dirs: 38
    catalog_earned: 75.8
    catalog_earned_first_party: 24.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 59.7
    developer_ergonomics: 57.4
    discoverability: 71.7
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/quantsonar-com/quantsonar-com-2026-11-03T141817.png
security:
- kind: authentication
  name: quantsonar-com Authentication
  slug: quantsonar-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: quantsonar-com Domain Security
  slug: quantsonar-com-domain-security
  summary_line: TLSv1.3
slug: quantsonar-com
tags:
- Company
- Finance
- Data
- China
- Stock Market
website: https://quantsonar.com/
---
