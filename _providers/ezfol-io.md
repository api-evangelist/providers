---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 48.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: EZFol.io Agentic Access
  operation_count: 63
  slug: ezfol-io-agentic-access
  summary_line: 63 operations · 14 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP) that lets an MCP client read an advisor's book, run portfolio analyses and Book Reviews, build client reports, import transactions, manage client
  name: EZFol.io MCP Connector
  slug: ezfol-io-mcp-connector
- baseURL: https://ezfolio-enterprise-server.herokuapp.com
  baseurl_source: declared
  description: 'On-demand portfolio analysis: the same run as **Run analysis** on a portfolio in the app. It prices every holding over the trailing three months, searches same-asset-class alternatives for each, appli'
  name: EZFol.io Analysis API
  slug: ezfol-io-analysis-api
- baseURL: https://ezfolio-enterprise-server.herokuapp.com
  baseurl_source: declared
  description: Price history and OHLCV chart data
  name: EZFol.io Chart API
  slug: ezfol-io-chart-api
- baseURL: https://ezfolio-enterprise-server.herokuapp.com
  baseurl_source: declared
  description: Cryptocurrency quotes and symbol search
  name: EZFol.io Crypto API
  slug: ezfol-io-crypto-api
- baseURL: https://ezfolio-enterprise-server.herokuapp.com
  baseurl_source: declared
  description: Market-wide data and symbol search
  name: EZFol.io Markets API
  slug: ezfol-io-markets-api
- baseURL: https://ezfolio-enterprise-server.herokuapp.com
  baseurl_source: declared
  description: Portfolio CRUD, analytics, and transaction management
  name: EZFol.io Portfolio API
  slug: ezfol-io-portfolio-api
- baseURL: https://ezfolio-enterprise-server.herokuapp.com
  baseurl_source: declared
  description: Financial data and stock detail queries
  name: EZFol.io Query API
  slug: ezfol-io-query-api
- baseURL: https://ezfolio-enterprise-server.herokuapp.com
  baseurl_source: declared
  description: Individual stock data, screeners, and analysis
  name: EZFol.io Stock API
  slug: ezfol-io-stock-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/ezfol-io/agentic-access/ezfol-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ezfol-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ezfol-io/rate-limits/ezfol-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ezfol-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ezfol-io/rules/ezfol-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ezfol-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ezfol-io/json-ld/ezfol-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ezfol-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ezfol-io/vocabulary/ezfol-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ezfol-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ezfol-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ezfol-io/data-model/ezfol-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ezfol-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/ezfol-io/conventions/ezfol-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ezfol-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ezfol-io/scopes/ezfol-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ezfol-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/ezfol-io/lifecycle/ezfol-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ezfol-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ezfol-io/lifecycle/ezfol-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ezfol-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ezfol-io/errors/ezfol-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ezfol-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ezfol-io/conformance/ezfol-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ezfol-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/ezfol-io/mcp/ezfol-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ezfol-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ezfol-io/well-known/ezfol-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ezfol-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ezfol-io/hosts/ezfol-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ezfol-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ezfol-io/integrations/ezfol-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ezfol-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/ezfol-io/authentication/ezfol-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ezfol-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ezfol-io/security/ezfol-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ezfol-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ezfol.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ezfol.io/docs/mcp/
- group: docs
  title: ''
  type: APIReference
  url: https://ezfolio-enterprise-server.herokuapp.com/docs
- group: start
  title: ''
  type: SignUp
  url: https://www.ezfol.io/welcome
- group: start
  title: ''
  type: Login
  url: https://www.ezfol.io/login
- group: operate
  title: ''
  type: Support
  url: https://www.ezfol.io/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ezfol.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ezfol.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.ezfol.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.ezfol.io/assets/docs/ezfolio-security-package.pdf
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.ezfol.io/assets/docs/ezfolio-security-package.pdf
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.ezfol.io/assets/docs/ezfolio-security-package.pdf
- group: other
  title: ''
  type: DataResidency
  url: https://www.ezfol.io/assets/docs/ezfolio-security-package.pdf
created: '2026-12-25'
description: EZFol.io is portfolio analysis and reporting software for financial advisors. It benchmarks each portfolio against a tailored index built from its own holdings, surfaces lagging positions with same-industry swap candidates, runs quarterly reviews and book reviews, and renders branded client reports. It publishes a REST API (keyed with an x-api-key header) covering market data, charts, portfolios, transactions, rebalancing and analysis, and a remote MCP connector at api.ezfol.io/mcp that lets Claude, ChatGPT, Cursor and other MCP clients work on an advisor's book over OAuth 2.1. EZFol.io is an Anti Softwares company.
image: https://www.ezfol.io/assets/ezfolio-secondary-logo.png
json_schemas:
- name: AnalysisResult
  property_count: 14
  slug: ezfol-io-analysis-result
- name: Holding
  property_count: 10
  slug: ezfol-io-holding
- name: PortfolioSettings
  property_count: 2
  slug: ezfol-io-portfolio-settings
- name: QuoteResult
  property_count: 21
  slug: ezfol-io-quote-result
- name: RateSensitivity
  property_count: 7
  slug: ezfol-io-rate-sensitivity
- name: Transaction
  property_count: 14
  slug: ezfol-io-transaction
jsonld:
- class_count: 31
  name: Ezfol Io Context
  property_count: 178
  slug: ezfol-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.ezfol.io over streamable HTTP requiring OAuth; 61 tools listed.
  name: EZFol.io MCP Connector
  slug: io-ezfol-ezfolio
modified: '2026-12-25'
name: EZFol.io
nav: Providers
network: true
overview: 'EZFol.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Analysis API, Chart API, Crypto API, and 5 more. Tagged areas include Company, Financial Advisors, Portfolio Management, Wealth Management, and Investment Analytics.


  The EZFol.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EZFol.io''s developer surface includes authentication, documentation, API reference, signup flow, support, and 27 more developer resources.'
plans:
- name: EZFol.io Plans Pricing
  plan_count: 0
  slug: ezfol-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: EZFol.io Rate Limits
  slug: ezfol-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: EZFol.io API Rules
  rule_count: 61
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 9
  slug: ezfol-io-rules
scopes:
- name: EZFol.io Scopes
  scope_count: 2
  slug: ezfol-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.47
      facet: regulatory
      mean: 20.6
      score: 50.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 43.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.99
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 70.9
    developer_ergonomics: 34.3
    discoverability: 68.3
    operational_transparency: 26.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 50.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: EZFol.io Authentication
  slug: ezfol-io-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: EZFol.io Domain Security
  slug: ezfol-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: import-transactions
  slug: ezfol-io-import-transactions
  url: https://artifacts.apis.io/ezfol-io/skills/ezfol-io-import-transactions.md
- name: rebalance-portfolio
  slug: ezfol-io-rebalance-portfolio
  url: https://artifacts.apis.io/ezfol-io/skills/ezfol-io-rebalance-portfolio.md
- name: run-portfolio-analysis
  slug: ezfol-io-run-portfolio-analysis
  url: https://artifacts.apis.io/ezfol-io/skills/ezfol-io-run-portfolio-analysis.md
slug: ezfol-io
tags:
- Company
- Financial Advisors
- Portfolio Management
- Wealth Management
- Investment Analytics
- Market Data
- MCP
- Reporting
website: https://www.ezfol.io/
---
