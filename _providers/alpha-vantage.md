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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Alpha Vantage Agentic Access
  operation_count: 1
  slug: alpha-vantage-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://www.alphavantage.co/query
  baseurl_source: declared
  description: The Query API from Alpha Vantage — 1 operation(s) for query.
  name: Alpha Vantage Query API
  phrasing_intents:
  - id: getQuery
    intent: Get financial data for a stock
    question: Can I get the income statement for a company?
  phrasing_ops: 1
  slug: alpha-vantage-query-api
artifact_total: 46
collections:
- collection_type: postman
  name: Alpha Vantage API
  slug: postman-alpha-vantage-plugin-openapi
- collection_type: postman
  name: Alpha Vantage Stock Time Series API
  slug: postman-alpha-vantage-stock-time-series-api
- collection_type: open
  name: Alpha Vantage API
  slug: open-alpha-vantage-plugin
- collection_type: open
  name: Alpha Vantage Stock Time Series API
  slug: open-alpha-vantage-stock-time-series-api
- collection_type: open
  name: Alpha Vantage API
  slug: open-alpha-vantage
common:
- group: agent
  href: https://artifacts.apis.io/alpha-vantage/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alpha-vantage/rules/alpha-vantage-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/alpha-vantage-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/alpha-vantage/rules/alpha-vantage-rules.yml
  title: ''
  type: Spectral
  url: rules/alpha-vantage-rules.yml
- group: design
  href: https://artifacts.apis.io/alpha-vantage/rules/alpha-vantage-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/alpha-vantage-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/alpha-vantage/json-ld/alpha-vantage-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alpha-vantage-context.jsonld
- group: design
  href: https://artifacts.apis.io/alpha-vantage/vocabulary/alpha-vantage-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alpha-vantage-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/alpha-vantage/lifecycle/alpha-vantage-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/alpha-vantage-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/alpha-vantage/hosts/alpha-vantage-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alpha-vantage-hosts.yml
- group: build
  href: https://artifacts.apis.io/alpha-vantage/integrations/alpha-vantage-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/alpha-vantage-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/alpha-vantage/vendors/alpha-vantage-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alpha-vantage-vendors.yml
- group: other
  href: https://artifacts.apis.io/alpha-vantage/capabilities/alpha-vantage-capability-edges.yml
  title: Alpha Vantage Business Capability Map
  type: CapabilityMap
  url: capabilities/alpha-vantage-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.alphavantage.co/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/alpha-vantage/overview
- group: agent
  href: https://artifacts.apis.io/alpha-vantage/agentic-access/alpha-vantage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alpha-vantage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/alpha-vantage/security/alpha-vantage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alpha-vantage-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/alpha-vantage/authentication/alpha-vantage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alpha-vantage-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alpha-vantage/scopes/alpha-vantage-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alpha-vantage-scopes.yml
- group: agent
  href: https://artifacts.apis.io/alpha-vantage/mcp/alpha-vantage-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alpha-vantage-mcp.yml
- group: build
  href: https://artifacts.apis.io/alpha-vantage/mcp/alpha-vantage-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/alpha-vantage-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/alpha-vantage/well-known/alpha-vantage-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alpha-vantage-well-known.yml
- group: other
  href: https://artifacts.apis.io/alpha-vantage/overlays/alpha-vantage-stock-time-series-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alpha-vantage-stock-time-series-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/alpha-vantage/conformance/alpha-vantage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alpha-vantage-conformance.yml
- group: design
  href: https://artifacts.apis.io/alpha-vantage/errors/alpha-vantage-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alpha-vantage-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alpha-vantage/lifecycle/alpha-vantage-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alpha-vantage-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alpha-vantage/conventions/alpha-vantage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alpha-vantage-conventions.yml
- group: start
  href: https://artifacts.apis.io/alpha-vantage/sandbox/alpha-vantage-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/alpha-vantage-sandbox.yml
- group: design
  href: https://artifacts.apis.io/alpha-vantage/data-model/alpha-vantage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alpha-vantage-data-model.yml
- group: build
  href: https://artifacts.apis.io/alpha-vantage/packages/alpha-vantage-packages.yml
  title: ''
  type: Packages
  url: packages/alpha-vantage-packages.yml
- group: build
  href: https://artifacts.apis.io/alpha-vantage/packages/alpha-vantage-packages.yml
  title: ''
  type: SDKs
  url: packages/alpha-vantage-packages.yml
- group: design
  href: https://artifacts.apis.io/alpha-vantage/vocabulary/alpha-vantage-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/alpha-vantage-vocabulary.yaml
- group: build
  href: https://artifacts.apis.io/alpha-vantage/collections/alpha-vantage.postman_collection.json
  title: ''
  type: Postman
  url: collections/alpha-vantage.postman_collection.json
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alpha-vantage-inc
- group: start
  title: ''
  type: Portal
  url: https://www.alphavantage.co/
- group: docs
  title: ''
  type: Documentation
  url: https://www.alphavantage.co/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://www.alphavantage.co/documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.alphavantage.co/support/
- group: operate
  title: ''
  type: Support
  url: https://www.alphavantage.co/support/#support
- group: start
  title: ''
  type: SignUp
  url: https://www.alphavantage.co/support/#api-key
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alphavantage.co/terms_of_service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alphavantage.co/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.alphavantage.co/premium/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alphavantage
- group: build
  title: ''
  type: GitHub
  url: https://github.com/RomelTorres/alpha_vantage
- group: commercial
  href: https://artifacts.apis.io/alpha-vantage/plans/alpha-vantage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alpha-vantage-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/alpha-vantage/rate-limits/alpha-vantage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alpha-vantage-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alpha-vantage/finops/alpha-vantage-finops.yml
  title: ''
  type: FinOps
  url: finops/alpha-vantage-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alphavantage/alpha_vantage_mcp
coverage:
  checked: '2026-12-07'
  detail: Provider's documentation pages are public HTML without any downloadable OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.alphavantage.co/documentation/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-08'
description: Alpha Vantage provides a single REST market-data API at https://www.alphavantage.co/query exposing 100+ functions across stocks (intraday/daily/weekly/monthly time series, global quote), fundamentals (income statement, balance sheet, cash flow, earnings), forex, crypto, commodities, economic indicators, technical indicators (50+ TA functions), Alpha Intelligence (news, sentiment, insider transactions, top gainers/losers), and options data. Authentication is by apikey query parameter; output is JSON or CSV.
examples:
- key_count: 1
  name: Alpha Vantage Api_Response Example
  slug: alpha-vantage-api_response-example
- key_count: 13
  name: Alpha Vantage Company_Overview Example
  slug: alpha-vantage-company_overview-example
- key_count: 2
  name: Alpha Vantage Economic_Data_Point Example
  slug: alpha-vantage-economic_data_point-example
- key_count: 3
  name: Alpha Vantage Error_Response Example
  slug: alpha-vantage-error_response-example
- key_count: 9
  name: Alpha Vantage Exchange_Rate Example
  slug: alpha-vantage-exchange_rate-example
- key_count: 10
  name: Alpha Vantage Global_Quote Example
  slug: alpha-vantage-global_quote-example
- key_count: 5
  name: Alpha Vantage News_Article Example
  slug: alpha-vantage-news_article-example
- key_count: 5
  name: Alpha Vantage Time_Series_Data Example
  slug: alpha-vantage-time_series_data-example
finops:
- has_sources: true
  method: derived
  name: Alpha Vantage Finops
  primary_unit: 75 requests/min
  service_category: ''
  slug: alpha-vantage-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alpha-vantage.png
json_schemas:
- name: ApiResponse
  property_count: 1
  slug: alpha-vantage-api_response
- name: CompanyOverview
  property_count: 13
  slug: alpha-vantage-company_overview
- name: EconomicDataPoint
  property_count: 2
  slug: alpha-vantage-economic_data_point
- name: ErrorResponse
  property_count: 3
  slug: alpha-vantage-error_response
- name: ExchangeRate
  property_count: 9
  slug: alpha-vantage-exchange_rate
- name: GlobalQuote
  property_count: 10
  slug: alpha-vantage-global_quote
- name: NewsArticle
  property_count: 5
  slug: alpha-vantage-news_article
- name: TimeSeriesData
  property_count: 5
  slug: alpha-vantage-time_series_data
json_structures:
- name: Alpha Vantage Api_Response Structure
  property_count: 1
  slug: alpha-vantage-api_response-structure
- name: Alpha Vantage Company_Overview Structure
  property_count: 13
  slug: alpha-vantage-company_overview-structure
- name: Alpha Vantage Economic_Data_Point Structure
  property_count: 2
  slug: alpha-vantage-economic_data_point-structure
- name: Alpha Vantage Error_Response Structure
  property_count: 3
  slug: alpha-vantage-error_response-structure
- name: Alpha Vantage Exchange_Rate Structure
  property_count: 9
  slug: alpha-vantage-exchange_rate-structure
- name: Alpha Vantage Global_Quote Structure
  property_count: 10
  slug: alpha-vantage-global_quote-structure
- name: Alpha Vantage News_Article Structure
  property_count: 5
  slug: alpha-vantage-news_article-structure
- name: Alpha Vantage Time_Series_Data Structure
  property_count: 5
  slug: alpha-vantage-time_series_data-structure
jsonld:
- class_count: 0
  name: Alpha Vantage Context
  property_count: 35
  slug: alpha-vantage-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.alphavantage.co over HTTP; 129 tools listed.
  name: Alpha Vantage MCP Server
  slug: alphavantage
modified: '2026-07-22'
name: Alpha Vantage
nav: Providers
network: true
overview: 'Alpha Vantage publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Query API. Tagged areas include Fintech, Market Data, Stocks, Foreign Exchange, and Cryptocurrency.


  The Alpha Vantage catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Alpha Vantage''s developer surface includes authentication, sandbox, developer portal, documentation, API reference, getting-started guide, support, and 40 more developer resources.'
plans:
- name: Alpha Vantage Plans Pricing
  plan_count: 10
  slug: alpha-vantage-plans-pricing
- name: Alpha Vantage Price Estimates
  plan_count: 0
  slug: alpha-vantage-price-estimates
random_paper: 25
rate_limits:
- limit_count: 7
  name: Alpha Vantage Rate Limits
  slug: alpha-vantage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Alpha Vantage — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: alpha-vantage-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Alpha Vantage API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: alpha-vantage-rules
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Alpha Vantage API Rules
  rule_count: 20
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 11
  slug: alpha-vantage-spectral-rules
scopes:
- name: Alpha Vantage Scopes
  scope_count: 1
  slug: alpha-vantage-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 20.6
      score: 31.8
      weight: 0.15
    base: 50.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.77
  coverage:
    artifact_dirs: 42
    catalog_earned: 72.0
    catalog_earned_first_party: 12.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 34.5
    developer_ergonomics: 70.3
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 51.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 50.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 31.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/alpha-vantage/alpha-vantage-2026-06-20T171545.png
security:
- kind: authentication
  name: Alpha Vantage Authentication
  slug: alpha-vantage-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Alpha Vantage Domain Security
  slug: alpha-vantage-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: research-company-fundamentals
  slug: alpha-vantage-company-fundamentals
  url: https://artifacts.apis.io/alpha-vantage/skills/alpha-vantage-company-fundamentals.md
- name: get-a-stock-quote-and-price-history
  slug: alpha-vantage-quote-and-history
  url: https://artifacts.apis.io/alpha-vantage/skills/alpha-vantage-quote-and-history.md
- name: run-technical-analysis-on-a-ticker
  slug: alpha-vantage-technical-analysis
  url: https://artifacts.apis.io/alpha-vantage/skills/alpha-vantage-technical-analysis.md
slug: alpha-vantage
tags:
- Fintech
- Market Data
- Stocks
- Foreign Exchange
- Cryptocurrency
- Commodities
- Economic Indicators
- Technical Indicators
- Fundamentals
- News
- Sentiment
- Free
- Financial Data
website: https://www.alphavantage.co/
---
