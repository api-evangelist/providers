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
  - scopes
  - rate-limits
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
    consent_identity: signal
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: The Forecasting Company Agentic Access
  operation_count: 2
  slug: the-forecasting-company-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: 'Hosted remote MCP server (Streamable HTTP, OAuth 2.0 via Clerk) that exposes a Retrocast workspace as tools: dataset and covariate uploads, column inspection, forecasts, group forecasts, backtests, sc'
  name: Retrocast MCP Server
  slug: retrocast-mcp
- description: Public, unauthenticated MCP server (Streamable HTTP) that searches The Forecasting Company API documentation and answers questions grounded in it.
  name: The Forecasting Company Docs MCP Server
  slug: docs-mcp
- baseURL: https://api.retrocast.com
  baseurl_source: declared
  description: Perform forecasts with foundation models over a timeseries family.
  name: The Forecasting Company API Reference API
  slug: the-forecasting-company-api-reference-api
artifact_total: 19
common:
- group: build
  href: https://artifacts.apis.io/the-forecasting-company/integrations/the-forecasting-company-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/the-forecasting-company-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/the-forecasting-company/agentic-access/the-forecasting-company-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/the-forecasting-company-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/the-forecasting-company/rate-limits/the-forecasting-company-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-forecasting-company-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/the-forecasting-company/plans/the-forecasting-company-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-forecasting-company-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/the-forecasting-company/rules/the-forecasting-company-rules.yml
  title: ''
  type: Spectral
  url: rules/the-forecasting-company-rules.yml
- group: design
  href: https://artifacts.apis.io/the-forecasting-company/json-ld/the-forecasting-company-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/the-forecasting-company-context.jsonld
- group: design
  href: https://artifacts.apis.io/the-forecasting-company/vocabulary/the-forecasting-company-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/the-forecasting-company-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/the-forecasting-company/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/the-forecasting-company/data-model/the-forecasting-company-data-model.yml
  title: ''
  type: DataModel
  url: data-model/the-forecasting-company-data-model.yml
- group: design
  href: https://artifacts.apis.io/the-forecasting-company/conventions/the-forecasting-company-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-forecasting-company-conventions.yml
- group: auth
  href: https://artifacts.apis.io/the-forecasting-company/scopes/the-forecasting-company-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/the-forecasting-company-scopes.yml
- group: design
  href: https://artifacts.apis.io/the-forecasting-company/lifecycle/the-forecasting-company-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/the-forecasting-company-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/the-forecasting-company/errors/the-forecasting-company-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/the-forecasting-company-problem-types.yml
- group: design
  href: https://artifacts.apis.io/the-forecasting-company/conformance/the-forecasting-company-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-forecasting-company-conformance.yml
- group: agent
  href: https://artifacts.apis.io/the-forecasting-company/llms/the-forecasting-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-forecasting-company-llms.txt
- group: build
  href: https://artifacts.apis.io/the-forecasting-company/mcp/the-forecasting-company-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/the-forecasting-company-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/the-forecasting-company/mcp/the-forecasting-company-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/the-forecasting-company-mcp.yml
- group: agent
  href: https://artifacts.apis.io/the-forecasting-company/well-known/the-forecasting-company-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-forecasting-company-well-known.yml
- group: other
  href: https://artifacts.apis.io/the-forecasting-company/hosts/the-forecasting-company-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/the-forecasting-company-hosts.yml
- group: other
  href: https://artifacts.apis.io/the-forecasting-company/vendors/the-forecasting-company-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/the-forecasting-company-vendors.yml
- group: build
  href: https://artifacts.apis.io/the-forecasting-company/packages/the-forecasting-company-packages.yml
  title: ''
  type: SDKs
  url: packages/the-forecasting-company-packages.yml
- group: build
  href: https://artifacts.apis.io/the-forecasting-company/packages/the-forecasting-company-packages.yml
  title: ''
  type: Packages
  url: packages/the-forecasting-company-packages.yml
- group: auth
  href: https://artifacts.apis.io/the-forecasting-company/authentication/the-forecasting-company-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-forecasting-company-authentication.yml
- group: auth
  href: https://artifacts.apis.io/the-forecasting-company/security/the-forecasting-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-forecasting-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.theforecastingcompany.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.retrocast.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.retrocast.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.retrocast.com/api-v1/contents/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.retrocast.com/api-v1/contents/overview
- group: company
  title: ''
  type: Blog
  url: https://www.theforecastingcompany.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.theforecastingcompany.com/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/theforecastingcompany
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-forecasting-company/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theforecastingcompany.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theforecastingcompany.com/terms/
- group: operate
  title: ''
  type: Contact
  url: https://www.theforecastingcompany.com/contact/
- group: company
  title: ''
  type: About
  url: https://www.theforecastingcompany.com/company/
- group: operate
  title: ''
  type: Support
  url: https://docs.retrocast.com/mcp#getting-help
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.iubenda.com/privacy-policy/51743484/full-legal
created: '2026-12-21'
description: The Forecasting Company is a Paris-based, Y Combinator-backed research lab building foundation models for time series, starting with forecasting. It publishes the open-weights t0 model family (t0-alpha, t0-beta, t0-gamma) on Hugging Face and runs Retrocast, a forecasting product and REST API at api.retrocast.com that serves its own models alongside other open-source forecasting foundation models (Chronos-2, TimesFM, TiRex, Toto, TabPFN) behind one forecast endpoint, plus a hosted OAuth MCP server for Retrocast workspaces and a public documentation MCP server.
image: https://www.theforecastingcompany.com/og/default.png
json_schemas:
- name: ForecastRequest
  property_count: 17
  slug: the-forecasting-company-forecast-request
- name: ForecastResponse
  property_count: 2
  slug: the-forecasting-company-forecast-response
- name: SeriesForecast
  property_count: 12
  slug: the-forecasting-company-series-forecast
- name: StreamError
  property_count: 1
  slug: the-forecasting-company-stream-error
- name: StreamUsage
  property_count: 1
  slug: the-forecasting-company-stream-usage
jsonld:
- class_count: 36
  name: The Forecasting Company Context
  property_count: 102
  slug: the-forecasting-company-context
layout: provider
mcp_servers:
- description: 'The Forecasting Company runs two hosted remote MCP servers: the Retrocast MCP (OAuth-gated, workspace tools over your own datasets, forecasts and backtests) and a public Docs MCP that searches the API'
  name: The Forecasting Company MCP Server
  slug: retrocast
modified: '2026-12-24'
name: The Forecasting Company
nav: Providers
network: true
overview: 'The Forecasting Company publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including API Reference API, and 2 more. Tagged areas include Company, Forecasting, Time Series, Machine Learning, and Foundation Models.


  The The Forecasting Company catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  The Forecasting Company''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, and 33 more developer resources.'
plans:
- name: The Forecasting Company Plans Pricing
  plan_count: 2
  slug: the-forecasting-company-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: The Forecasting Company Rate Limits
  slug: the-forecasting-company-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: The Forecasting Company API Rules
  rule_count: 54
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 5
  slug: the-forecasting-company-rules
scopes:
- name: The Forecasting Company Scopes
  scope_count: 5
  slug: the-forecasting-company-scopes
  summary_line: 5 scopes
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 17.9
      score: 31.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.44
  coverage:
    artifact_dirs: 26
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 78.1
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 31.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: The Forecasting Company Authentication
  slug: the-forecasting-company-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: The Forecasting Company Domain Security
  slug: the-forecasting-company-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: backtest-forecasts
  slug: the-forecasting-company-backtest-forecasts
  url: https://artifacts.apis.io/the-forecasting-company/skills/the-forecasting-company-backtest-forecasts.md
- name: forecast-timeseries
  slug: the-forecasting-company-forecast-timeseries
  url: https://artifacts.apis.io/the-forecasting-company/skills/the-forecasting-company-forecast-timeseries.md
slug: the-forecasting-company
tags:
- Company
- Forecasting
- Time Series
- Machine Learning
- Foundation Models
- Artificial Intelligence
- MCP
website: https://www.theforecastingcompany.com
---
