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
  - sandbox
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Bolsai Agentic Access
  operation_count: 78
  slug: bolsai-agentic-access
  summary_line: 78 operations · 11 acting
api_count: 3
apis:
- baseURL: https://api.usebolsai.com/api/v1
  baseurl_source: declared
  description: The admin API from Bolsai — 2 operation(s) for admin.
  name: Bolsai Admin API
  slug: bolsai-admin-api
- baseURL: https://api.usebolsai.com/api/v1
  baseurl_source: declared
  description: Register and manage API keys (no auth required)
  name: Bolsai API Keys API
  slug: bolsai-api-keys-api
- baseURL: https://api.usebolsai.com/api/v1
  baseurl_source: declared
  description: The auth API from Bolsai — 5 operation(s) for auth.
  name: Bolsai Auth API
  slug: bolsai-auth-api
- baseURL: https://api.usebolsai.com/api/v1
  baseurl_source: declared
  description: The billing API from Bolsai — 3 operation(s) for billing.
  name: Bolsai Billing API
  slug: bolsai-billing-api
- baseURL: https://api.usebolsai.com/api/v1
  baseurl_source: declared
  description: The Companies API from Bolsai — 5 operation(s) for companies.
  name: Bolsai Companies API
  slug: bolsai-companies-api
- baseURL: https://api.usebolsai.com/api/v1
  baseurl_source: declared
  description: The Dividends API from Bolsai — 2 operation(s) for dividends.
  name: Bolsai Dividends API
  slug: bolsai-dividends-api
- baseURL: https://api.usebolsai.com/api/v1
  baseurl_source: declared
  description: The feedback API from Bolsai — 6 operation(s) for feedback.
  name: Bolsai Feedback API
  slug: bolsai-feedback-api
- baseURL: https://api.usebolsai.com/api/v1
  baseurl_source: declared
  description: The Fiis API from Bolsai — 10 operation(s) for fiis.
  name: Bolsai Fiis API
  slug: bolsai-fiis-api
- baseURL: https://api.usebolsai.com/api/v1
  baseurl_source: declared
  description: The Financials API from Bolsai — 2 operation(s) for financials.
  name: Bolsai Financials API
  slug: bolsai-financials-api
- baseURL: https://api.usebolsai.com/api/v1
  baseurl_source: declared
  description: The Fundamentals API from Bolsai — 4 operation(s) for fundamentals.
  name: Bolsai Fundamentals API
  slug: bolsai-fundamentals-api
- baseURL: https://api.usebolsai.com/api/v1
  baseurl_source: declared
  description: The health API from Bolsai — 1 operation(s) for health.
  name: Bolsai Health API
  slug: bolsai-health-api
- baseURL: https://api.usebolsai.com/api/v1
  baseurl_source: declared
  description: The Macro API from Bolsai — 5 operation(s) for macro.
  name: Bolsai Macro API
  slug: bolsai-macro-api
- baseURL: https://api.usebolsai.com/api/v1
  baseurl_source: declared
  description: Screen stocks by fundamental metrics
  name: Bolsai Screener API
  slug: bolsai-screener-api
- baseURL: https://api.usebolsai.com/api/v1
  baseurl_source: declared
  description: The Stocks API from Bolsai — 13 operation(s) for stocks.
  name: Bolsai Stocks API
  slug: bolsai-stocks-api
- baseURL: https://api.usebolsai.com/api/v1
  baseurl_source: declared
  description: The oauth API from Bolsai — 7 operation(s) for oauth.
  name: Bolsai OAUTH API
  slug: bolsai-oauth-api
- baseURL: https://api.usebolsai.com/api/v1
  baseurl_source: declared
  description: The tesouro API from Bolsai — 2 operation(s) for tesouro.
  name: Bolsai Tesouro API
  slug: bolsai-tesouro-api
artifact_total: 44
common:
- group: agent
  href: https://artifacts.apis.io/bolsai/agentic-access/bolsai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bolsai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bolsai/rules/bolsai-rules.yml
  title: ''
  type: Spectral
  url: rules/bolsai-rules.yml
- group: design
  href: https://artifacts.apis.io/bolsai/json-ld/bolsai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bolsai-context.jsonld
- group: design
  href: https://artifacts.apis.io/bolsai/vocabulary/bolsai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bolsai-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/bolsai/hosts/bolsai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bolsai-hosts.yml
- group: other
  href: https://artifacts.apis.io/bolsai/vendors/bolsai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bolsai-vendors.yml
- group: build
  href: https://artifacts.apis.io/bolsai/packages/bolsai-packages.yml
  title: ''
  type: SDKs
  url: packages/bolsai-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://usebolsai.com/blog/mcp-server-b3-claude-ia-analise-acoes-2026
- group: commercial
  href: https://artifacts.apis.io/bolsai/plans/bolsai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bolsai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bolsai/rate-limits/bolsai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bolsai-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://usebolsai.com/rss.xml
- group: other
  href: https://artifacts.apis.io/bolsai/capabilities/bolsai-capability-edges.yml
  title: Bolsai Business Capability Map
  type: CapabilityMap
  url: capabilities/bolsai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bolsai/mcp/bolsai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bolsai-mcp.yml
- group: other
  href: https://artifacts.apis.io/bolsai/overlays/bolsai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bolsai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bolsai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.usebolsai.com/
- group: auth
  href: https://artifacts.apis.io/bolsai/security/bolsai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bolsai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bolsai/authentication/bolsai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bolsai-authentication.yml
- group: build
  href: https://artifacts.apis.io/bolsai/packages/bolsai-packages.yml
  title: ''
  type: Packages
  url: packages/bolsai-packages.yml
- group: agent
  href: https://artifacts.apis.io/bolsai/well-known/bolsai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bolsai-well-known.yml
- group: company
  title: ''
  type: Blog
  url: https://usebolsai.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://usebolsai.com/#pricing
- group: operate
  title: ''
  type: Support
  url: mailto:vinicius.lazzari@usebolsai.com
created: '2026-07-06'
description: Brazilian financial-market data REST API serving equities, real-estate funds (FIIs), fundamentals, dividends, financial statements, and macroeconomic series sourced from official feeds (B3, CVM, BCB). Covers 350+ B3 stocks, 400+ FIIs and 40 years of price history, with an official MCP server (hosted OAuth endpoint and PyPI package) for AI agents.
finops:
- has_sources: true
  method: derived
  name: Bolsai Finops
  primary_unit: ''
  service_category: ''
  slug: bolsai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bolsai.png
json_schemas:
- name: Body_admin_reply_api_v1_feedback_admin__feedback_id__reply_post
  property_count: 1
  slug: bolsai-body-admin-reply-api-v1-feedback-admin-feedback-id-reply-post
- name: Body_submit_feedback_api_v1_feedback__post
  property_count: 3
  slug: bolsai-body-submit-feedback-api-v1-feedback-post
- name: CompanyDetail
  property_count: 17
  slug: bolsai-company-detail
- name: CreateKeyRequest
  property_count: 1
  slug: bolsai-create-key-request
- name: FinancialsResponse
  property_count: 5
  slug: bolsai-financials-response
- name: KeyListItem
  property_count: 6
  slug: bolsai-key-list-item
- name: KeySecretResponse
  property_count: 3
  slug: bolsai-key-secret-response
- name: MacroSeriesResponse
  property_count: 4
  slug: bolsai-macro-series-response
- name: PaginatedResponse[CompanySummary]
  property_count: 5
  slug: bolsai-paginated-response-company-summary
- name: ReplyRequest
  property_count: 1
  slug: bolsai-reply-request
- name: StockHistoryResponse
  property_count: 3
  slug: bolsai-stock-history-response
- name: StockQuote
  property_count: 9
  slug: bolsai-stock-quote
- name: TickersListResponse
  property_count: 3
  slug: bolsai-tickers-list-response
- name: UsageResponse
  property_count: 4
  slug: bolsai-usage-response
jsonld:
- class_count: 20
  name: Bolsai Context
  property_count: 67
  slug: bolsai-context
layout: provider
mcp_servers:
- description: Official Bolsai MCP server exposing Brazilian financial-market data (B3 stocks, FIIs, fundamentals, dividends, CVM financial statements, BCB macro series) to MCP clients. Available BOTH as a hosted re
  name: Bolsai MCP Server
  slug: bolsai-mcp-server
modified: '2026-10-06'
name: Bolsai
nav: Providers
network: true
overview: 'Bolsai publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Admin API, API Keys API, Auth API, and 13 more. Tagged areas include Finance, Financial Data, Market Data, Stocks/equities, and Real Estate Funds.


  The Bolsai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bolsai''s developer surface includes getting-started guide, authentication, engineering blog, pricing, support, and 18 more developer resources.'
plans:
- name: Bolsai Plans Pricing
  plan_count: 3
  slug: bolsai-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Bolsai Rate Limits
  slug: bolsai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Bolsai API Rules
  rule_count: 57
  severity_counts:
    error: 45
    hint: 0
    info: 5
    warn: 7
  slug: bolsai-rules
scopes:
- name: Bolsai Scopes
  scope_count: 0
  slug: bolsai-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.61
      facet: regulatory
      mean: 20.6
      score: 24.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.35
  coverage:
    artifact_dirs: 38
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 35.6
    contract_quality: 66.8
    developer_ergonomics: 55.2
    discoverability: 80.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 48.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 43.8
      derived: 0
      marker_coverage: 56.3
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bolsai/bolsai-2026-07-25T203539.png
security:
- kind: authentication
  name: Bolsai Authentication
  slug: bolsai-authentication
  summary_line: apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: Bolsai Domain Security
  slug: bolsai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: bolsai-analyze-fii
  slug: bolsai-analyze-fii
  url: https://artifacts.apis.io/bolsai/skills/bolsai-analyze-fii.md
- name: bolsai-dividend-portfolio
  slug: bolsai-dividend-portfolio
  url: https://artifacts.apis.io/bolsai/skills/bolsai-dividend-portfolio.md
- name: bolsai-macro-context
  slug: bolsai-macro-context
  url: https://artifacts.apis.io/bolsai/skills/bolsai-macro-context.md
- name: bolsai-screen-stocks
  slug: bolsai-screen-stocks
  url: https://artifacts.apis.io/bolsai/skills/bolsai-screen-stocks.md
slug: bolsai
tags:
- Finance
- Financial Data
- Market Data
- Stocks/equities
- Real Estate Funds
- Dividends
- Fundamentals
- Macroeconomic Data
- Brazil
- Developer Tools
- MCP
- AI Agents
website: https://www.usebolsai.com/
---
