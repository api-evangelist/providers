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
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: twmarketdata-com Agentic Access
  operation_count: 9
  slug: twmarketdata-com-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://api.twmarketdata.com
  baseurl_source: declared
  description: The Capital Flow API from twmarketdata-com — 1 operation(s) for capital flow.
  name: twmarketdata-com Capital Flow API
  phrasing_intents:
  - id: get_institutional_flow
    intent: Get institutional flow data
    question: How much are the three institutional investors buying or selling for a stock?
  phrasing_ops: 1
  slug: twmarketdata-com-capital-flow-api
- baseURL: https://api.twmarketdata.com
  baseurl_source: declared
  description: The Datasets API from twmarketdata-com — 4 operation(s) for datasets.
  name: twmarketdata-com Datasets API
  phrasing_intents:
  - id: get_tpex_daily_price
    intent: Get daily prices for over-the-counter stocks
    question: Where can I get daily prices and volume for TPEX-listed stocks?
  - id: get_technical_indicators
    intent: Get technical indicators from price data
    question: What technical indicators can I compute from price data?
  - id: get_valuation_data
    intent: Get valuation metrics for a stock
    question: What P/E, P/B and dividend yield are available for a stock?
  - id: get_issuer_profile
    intent: Get issuer profile and listing information
    question: What industry and listing type is a company in?
  phrasing_ops: 4
  slug: twmarketdata-com-datasets-api
- baseURL: https://api.twmarketdata.com
  baseurl_source: declared
  description: The Fundamentals API from twmarketdata-com — 3 operation(s) for fundamentals.
  name: twmarketdata-com Fundamentals API
  phrasing_intents:
  - id: get_monthly_revenue
    intent: Get a company's monthly revenue
    question: How much revenue has a company made each month?
  - id: get_income_statement
    intent: Get a company's quarterly income statement
    question: What are a company's quarterly earnings and expenses?
  - id: get_balance_sheet
    intent: Get a company's quarterly balance sheet
    question: What does a company's balance sheet look like each quarter?
  phrasing_ops: 3
  slug: twmarketdata-com-fundamentals-api
- baseURL: https://api.twmarketdata.com
  baseurl_source: declared
  description: The Market Prices API from twmarketdata-com — 1 operation(s) for market prices.
  name: twmarketdata-com Market Prices API
  phrasing_intents:
  - id: get_twse_daily_price
    intent: Get daily prices for a listed stock
    question: Can I get daily closing prices for a TWSE stock to chart its price trend?
  phrasing_ops: 1
  slug: twmarketdata-com-market-prices-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/twmarketdata-com/capabilities/twmarketdata-com-capability-edges.yml
  title: twmarketdata-com Business Capability Map
  type: CapabilityMap
  url: capabilities/twmarketdata-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/twmarketdata-com/agentic-access/twmarketdata-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/twmarketdata-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/twmarketdata-com/rules/twmarketdata-com-rules.yml
  title: ''
  type: Spectral
  url: rules/twmarketdata-com-rules.yml
- group: design
  href: https://artifacts.apis.io/twmarketdata-com/json-ld/twmarketdata-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/twmarketdata-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/twmarketdata-com/vocabulary/twmarketdata-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/twmarketdata-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/twmarketdata-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/twmarketdata-com/data-model/twmarketdata-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/twmarketdata-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/twmarketdata-com/authentication/twmarketdata-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/twmarketdata-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/twmarketdata-com/lifecycle/twmarketdata-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/twmarketdata-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/twmarketdata-com/lifecycle/twmarketdata-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/twmarketdata-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/twmarketdata-com/errors/twmarketdata-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/twmarketdata-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/twmarketdata-com/conformance/twmarketdata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/twmarketdata-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/twmarketdata-com/llms/twmarketdata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/twmarketdata-com-llms.txt
- group: other
  href: https://artifacts.apis.io/twmarketdata-com/a2a/twmarketdata-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/twmarketdata-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/twmarketdata-com/mcp/twmarketdata-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/twmarketdata-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/twmarketdata-com/well-known/twmarketdata-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/twmarketdata-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/twmarketdata-com/hosts/twmarketdata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/twmarketdata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/twmarketdata-com/vendors/twmarketdata-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/twmarketdata-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://twmarketdata.com/zh-TW/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/twmarketdata
- group: auth
  href: https://artifacts.apis.io/twmarketdata-com/security/twmarketdata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twmarketdata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://twmarketdata.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://twmarketdata.com/en/docs/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://twmarketdata.com/en/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://twmarketdata.com/en/docs/data-access
- group: start
  title: ''
  type: GettingStarted
  url: https://twmarketdata.com/en/docs/quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://twmarketdata.com/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://twmarketdata.com/en/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://twmarketdata.com/en/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://twmarketdata.com/en/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://twmarketdata.com/en/legal/privacy-notice
- group: operate
  title: ''
  type: Support
  url: https://twmarketdata.com/en/faqs
- group: commercial
  href: https://artifacts.apis.io/twmarketdata-com/terms/twmarketdata-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/twmarketdata-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/twmarketdata-com/privacy/twmarketdata-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/twmarketdata-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/twmarketdata-com/eligibility/twmarketdata-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/twmarketdata-com-eligibility.yml
created: '2026-10-31'
description: TW Market Data (TWMD) provides comprehensive Taiwan stock market data APIs designed for AI agents and developers. It offers real‑time and historical data on equities, ETFs, indices, and financial metrics, sourced from official exchanges such as TWSE and TPEx. The platform includes free 30‑day trial access, detailed documentation, and tools for data integration, supporting quantitative analysis and automated workflows.
image: https://twmarketdata.com/brand/logo-mark.png
json_schemas:
- name: BalanceSheetRow
  property_count: 8
  slug: twmarketdata-com-balance-sheet-row
- name: DatasetResponseEnvelope
  property_count: 4
  slug: twmarketdata-com-dataset-response-envelope
- name: IncomeStatementRow
  property_count: 9
  slug: twmarketdata-com-income-statement-row
- name: InstitutionalFlowRow
  property_count: 10
  slug: twmarketdata-com-institutional-flow-row
- name: MonthlyRevenueRow
  property_count: 7
  slug: twmarketdata-com-monthly-revenue-row
- name: TwseDailyPriceRow
  property_count: 10
  slug: twmarketdata-com-twse-daily-price-row
jsonld:
- class_count: 11
  name: Twmarketdata Com Context
  property_count: 53
  slug: twmarketdata-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.twmarketdata.com.
  name: twmarketdata-com MCP Server
  slug: twmarketdata-com-mcp-yml
modified: '2026-10-31'
name: twmarketdata-com
nav: Providers
network: true
overview: 'twmarketdata-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Capital Flow API, Datasets API, Fundamentals API, and 1 more. Tagged areas include Company, Finance, Market Data, and Taiwan.


  The twmarketdata-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  twmarketdata-com''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, support, and 28 more developer resources.'
plans:
- name: twmarketdata-com Plans Pricing
  plan_count: 0
  slug: twmarketdata-com-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: twmarketdata-com Rate Limits
  slug: twmarketdata-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: twmarketdata-com API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: twmarketdata-com-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    base: 53.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.18
  coverage:
    artifact_dirs: 43
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 62.1
    discoverability: 66.7
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/twmarketdata-com/twmarketdata-com-2026-11-03T145326.png
security:
- kind: authentication
  name: twmarketdata-com Authentication
  slug: twmarketdata-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: twmarketdata-com Domain Security
  slug: twmarketdata-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: twmarketdata-com-main
  slug: twmarketdata-com-main
  url: https://artifacts.apis.io/twmarketdata-com/skills/twmarketdata-com-main.md
slug: twmarketdata-com
tags:
- Company
- Finance
- Market Data
- Taiwan
website: https://twmarketdata.com/
---
