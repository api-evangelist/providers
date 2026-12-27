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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: FundSpec Data Agentic Access
  operation_count: 28
  slug: fundspecdata-io-agentic-access
  summary_line: 28 operations · 8 acting
api_count: 1
apis:
- description: Remote streamable-HTTP Model Context Protocol server that lets AI assistants search companies, read statements, ratios, valuation models, the momentum signal and technical indicators, screen and compa
  name: FundSpec Data MCP Server
  slug: fundspec-data-mcp
- baseURL: https://fundspecdata.io
  baseurl_source: declared
  description: The account API from FundSpec Data, for account.
  name: FundSpec Data Account API
  slug: fundspecdata-io-account-api
- baseURL: https://fundspecdata.io
  baseurl_source: declared
  description: The billing API from FundSpec Data, for billing.
  name: FundSpec Data Billing API
  slug: fundspecdata-io-billing-api
- baseURL: https://fundspecdata.io
  baseurl_source: declared
  description: The bulk API from FundSpec Data, for bulk.
  name: FundSpec Data Bulk API
  slug: fundspecdata-io-bulk-api
- baseURL: https://fundspecdata.io
  baseurl_source: declared
  description: The contact API from FundSpec Data, for contact.
  name: FundSpec Data Contact API
  slug: fundspecdata-io-contact-api
- baseURL: https://fundspecdata.io
  baseurl_source: declared
  description: The explore API from FundSpec Data, for explore.
  name: FundSpec Data Explore API
  slug: fundspecdata-io-explore-api
- baseURL: https://fundspecdata.io
  baseurl_source: declared
  description: The fair-value API from FundSpec Data, for fair-value.
  name: FundSpec Data Fair Value API
  slug: fundspecdata-io-fair-value-api
- baseURL: https://fundspecdata.io
  baseurl_source: declared
  description: The fundamentals API from FundSpec Data, for fundamentals.
  name: FundSpec Data Fundamentals API
  slug: fundspecdata-io-fundamentals-api
- baseURL: https://fundspecdata.io
  baseurl_source: declared
  description: The keys API from FundSpec Data, for keys.
  name: FundSpec Data Keys API
  slug: fundspecdata-io-keys-api
- baseURL: https://fundspecdata.io
  baseurl_source: declared
  description: The metrics API from FundSpec Data, for metrics.
  name: FundSpec Data Metrics API
  slug: fundspecdata-io-metrics-api
- baseURL: https://fundspecdata.io
  baseurl_source: declared
  description: The momentum API from FundSpec Data, for momentum.
  name: FundSpec Data Momentum API
  slug: fundspecdata-io-momentum-api
- baseURL: https://fundspecdata.io
  baseurl_source: declared
  description: The relative-value API from FundSpec Data, for relative-value.
  name: FundSpec Data Relative Value API
  slug: fundspecdata-io-relative-value-api
- baseURL: https://fundspecdata.io
  baseurl_source: declared
  description: The status API from FundSpec Data, for status.
  name: FundSpec Data Status API
  slug: fundspecdata-io-status-api
- baseURL: https://fundspecdata.io
  baseurl_source: declared
  description: The technicals API from FundSpec Data, for technicals.
  name: FundSpec Data Technicals API
  slug: fundspecdata-io-technicals-api
- baseURL: https://fundspecdata.io
  baseurl_source: declared
  description: The tickers API from FundSpec Data, for tickers.
  name: FundSpec Data Tickers API
  slug: fundspecdata-io-tickers-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/fundspecdata-io/agentic-access/fundspecdata-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fundspecdata-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fundspecdata-io/rate-limits/fundspecdata-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fundspecdata-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fundspecdata-io/plans/fundspecdata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fundspecdata-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fundspecdata-io/rules/fundspecdata-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fundspecdata-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fundspecdata-io/json-ld/fundspecdata-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fundspecdata-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fundspecdata-io/vocabulary/fundspecdata-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fundspecdata-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fundspecdata-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fundspecdata-io/data-model/fundspecdata-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fundspecdata-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fundspecdata-io/changelog/fundspecdata-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fundspecdata-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/fundspecdata-io/conventions/fundspecdata-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fundspecdata-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/fundspecdata-io/sandbox/fundspecdata-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fundspecdata-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/fundspecdata-io/scopes/fundspecdata-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fundspecdata-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://fundspecdata.io/docs
- group: design
  href: https://artifacts.apis.io/fundspecdata-io/lifecycle/fundspecdata-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fundspecdata-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fundspecdata-io/errors/fundspecdata-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/fundspecdata-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/fundspecdata-io/errors/fundspecdata-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fundspecdata-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fundspecdata-io/conformance/fundspecdata-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fundspecdata-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/fundspecdata-io/mcp/fundspecdata-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fundspecdata-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fundspecdata-io/well-known/fundspecdata-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fundspecdata-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fundspecdata-io/hosts/fundspecdata-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fundspecdata-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fundspecdata-io/integrations/fundspecdata-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fundspecdata-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/fundspecdata-io/authentication/fundspecdata-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fundspecdata-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://fundspecdata.io/
- group: auth
  href: https://artifacts.apis.io/fundspecdata-io/security/fundspecdata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fundspecdata-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://fundspecdata.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://fundspecdata.io/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://fundspecdata.io/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://fundspecdata.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://fundspecdata.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://fundspecdata.io/status
- group: start
  title: ''
  type: Login
  url: https://fundspecdata.io/account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fundspecdata.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fundspecdata.io/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://fundspecdata.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fundspecdata.io/legal/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://fundspecdata.io/legal/privacy
created: '2026-12-25'
description: 'FundSpec Data, operated by Vembar LLC, is a data API for US equities: complete financial statements computed from SEC filings, valuation, profitability, growth and quality ratios with ranks across the listed universe, technical indicators, sector and industry relative value, a model-based FundSpec fair value and a daily momentum signal, refreshed every trading day and delivered as JSON with point-in-time history. The same data is served to AI assistants through a remote Model Context Protocol server listed in the official MCP Registry.'
image: https://fundspecdata.io/og.png
json_schemas:
- name: ChangeIn
  property_count: 2
  slug: fundspecdata-io-change-in
- name: ContactIn
  property_count: 5
  slug: fundspecdata-io-contact-in
- name: LinkIn
  property_count: 2
  slug: fundspecdata-io-link-in
- name: SandboxIn
  property_count: 3
  slug: fundspecdata-io-sandbox-in
jsonld:
- class_count: 6
  name: Fundspecdata Io Context
  property_count: 13
  slug: fundspecdata-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at fundspecdata.io requiring OAuth; 13 tools listed.
  name: FundSpec Data MCP Server
  slug: fundspec-data-mcp-server
modified: '2026-12-25'
name: FundSpec Data
nav: Providers
network: true
overview: 'FundSpec Data publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account API, Billing API, Bulk API, and 12 more. Tagged areas include Company, Financial Data, Market Data, Stocks, and Fundamentals.


  The FundSpec Data catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FundSpec Data''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 29 more developer resources.'
plans:
- name: FundSpec Data Plans Pricing
  plan_count: 6
  slug: fundspecdata-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 10
  name: FundSpec Data Rate Limits
  slug: fundspecdata-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: FundSpec Data API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: fundspecdata-io-rules
scopes:
- name: FundSpec Data Scopes
  scope_count: 2
  slug: fundspecdata-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 60.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 20.6
      score: 39.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.62
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 52.9
    discoverability: 68.3
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 39.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FundSpec Data Authentication
  slug: fundspecdata-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: FundSpec Data Domain Security
  slug: fundspecdata-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: fundspecdata-io-build-a-history-series
  slug: fundspecdata-io-build-a-history-series
  url: https://artifacts.apis.io/fundspecdata-io/skills/fundspecdata-io-build-a-history-series.md
- name: fundspecdata-io-research-a-company
  slug: fundspecdata-io-research-a-company
  url: https://artifacts.apis.io/fundspecdata-io/skills/fundspecdata-io-research-a-company.md
slug: fundspecdata-io
tags:
- Company
- Financial Data
- Market Data
- Stocks
- Fundamentals
- Valuation
- SEC Filings
- MCP
- Fintech
website: https://fundspecdata.io/
---
