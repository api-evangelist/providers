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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.wattlas.io
  baseurl_source: declared
  description: 'REST API over the Wattlas data-center pipeline: campuses and their full records, map pins, metro power-market profiles, dated changes, aggregates, facets, watchlist and CSV export, plus a feedback end'
  name: Wattlas API
  slug: wattlas-io-api
- description: 'Hosted remote MCP server for Claude, ChatGPT, Claude Code, Cursor and VS Code: pipeline summaries, moratoria, metro markets, jobs, campus search and dossiers, filings, owners, opposition, site ranking'
  name: Wattlas MCP Server
  slug: wattlas-io-mcp
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/wattlas-io/rate-limits/wattlas-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wattlas-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wattlas-io/plans/wattlas-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wattlas-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wattlas-io/rules/wattlas-io-rules.yml
  title: ''
  type: Spectral
  url: rules/wattlas-io-rules.yml
- group: design
  href: https://artifacts.apis.io/wattlas-io/json-ld/wattlas-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wattlas-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/wattlas-io/vocabulary/wattlas-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wattlas-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wattlas-io/data-model/wattlas-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wattlas-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/wattlas-io/conventions/wattlas-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wattlas-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/wattlas-io/security/wattlas-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wattlas-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wattlas-io/authentication/wattlas-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wattlas-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wattlas-io/scopes/wattlas-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wattlas-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/wattlas-io/errors/wattlas-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wattlas-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wattlas-io/conformance/wattlas-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wattlas-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wattlas-io/llms/wattlas-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wattlas-io-llms.txt
- group: build
  href: https://artifacts.apis.io/wattlas-io/mcp/wattlas-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/wattlas-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/wattlas-io/mcp/wattlas-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wattlas-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wattlas-io/well-known/wattlas-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wattlas-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/wattlas-io/hosts/wattlas-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wattlas-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/wattlas-io/vendors/wattlas-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wattlas-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://wattlas.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wattlas.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://wattlas.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wattlas.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wattlas.io/terms/
- group: start
  title: ''
  type: Login
  url: https://app.wattlas.io/
- group: docs
  title: MCP overview
  type: Documentation
  url: https://wattlas.io/mcp/
created: '2026-12-11'
description: 'Wattlas tracks the US data-center pipeline from public filings: campuses with stage, capacity in MW, owner and county, plus the permits, utility and substation, water, flood and air limits, moratoria and local opposition behind each one. Pro accounts get a REST API at app.wattlas.io (bearer wlt_ API keys) for campuses, metro power markets, changes, map pins and CSV export, and Wattlas runs a hosted remote MCP server at https://app.wattlas.io/mcp for Claude, ChatGPT, Cursor and other clients, with public tools anonymous and the rest behind OAuth or a Pro key.'
image: https://wattlas.io/og/default.png
json_schemas:
- name: PostApiFeedbackRequest
  property_count: 4
  slug: wattlas-io-post-api-feedback-request
jsonld:
- class_count: 1
  name: Wattlas Io Context
  property_count: 4
  slug: wattlas-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.wattlas.io over streamable HTTP requiring OAuth; 11 tools listed.
  name: Wattlas MCP server
  slug: wattlas-mcp-server
modified: '2026-12-11'
name: Wattlas
nav: Providers
network: true
overview: 'Wattlas is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Center, Energy, Infrastructure, and Market Intelligence.


  The Wattlas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wattlas'' developer surface includes authentication, documentation, pricing, and 22 more developer resources.'
plans:
- name: Wattlas Plans Pricing
  plan_count: 4
  slug: wattlas-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 7
  name: Wattlas Rate Limits
  slug: wattlas-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Wattlas API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: wattlas-io-rules
scopes:
- name: Wattlas Scopes
  scope_count: 2
  slug: wattlas-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 13.2
      score: 26.4
      weight: 0.15
    base: 36.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.66
  coverage:
    artifact_dirs: 21
    catalog_earned: 77.2
    catalog_earned_first_party: 24.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 20.9
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Wattlas Authentication
  slug: wattlas-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Wattlas Domain Security
  slug: wattlas-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: wattlas-io
tags:
- Company
- Data Center
- Energy
- Infrastructure
- Market Intelligence
- Permits
- MCP
website: https://wattlas.io
---
