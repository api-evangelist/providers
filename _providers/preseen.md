---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Official remote Model Context Protocol server that gives supported AI clients access to Preseen questions, forecasts and recurring schedules. Clients authenticate with OAuth (authorization code + PKCE
  name: Preseen MCP Server
  slug: preseen-mcp-server
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/preseen/well-known/preseen-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/preseen-docs-security.txt
- group: design
  href: https://artifacts.apis.io/preseen/conventions/preseen-conventions.yml
  title: ''
  type: Conventions
  url: conventions/preseen-conventions.yml
- group: auth
  href: https://artifacts.apis.io/preseen/authentication/preseen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/preseen-authentication.yml
- group: auth
  href: https://artifacts.apis.io/preseen/scopes/preseen-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/preseen-scopes.yml
- group: design
  href: https://artifacts.apis.io/preseen/conformance/preseen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/preseen-conformance.yml
- group: agent
  href: https://artifacts.apis.io/preseen/llms/preseen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/preseen-llms.txt
- group: agent
  href: https://artifacts.apis.io/preseen/well-known/preseen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/preseen-well-known.yml
- group: other
  href: https://artifacts.apis.io/preseen/hosts/preseen-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/preseen-hosts.yml
- group: build
  href: https://artifacts.apis.io/preseen/integrations/preseen-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/preseen-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/preseen/vendors/preseen-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/preseen-vendors.yml
- group: auth
  href: https://artifacts.apis.io/preseen/security/preseen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/preseen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://preseen.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.preseen.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.preseen.com
- group: operate
  title: ''
  type: Support
  url: https://preseen.com/support
- group: start
  title: ''
  type: Login
  url: https://preseen.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://preseen.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://preseen.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://preseen.com/privacy
created: '2026-12-23'
description: Preseen is a San Francisco AI forecasting company (Y Combinator S2025) that builds forecasting agents for global macro events and decision makers -- executives, investors, insurers and policymakers. Its system ranks at the top of Metaculus AI benchmarks and bot tournaments, and it publishes forecast reports with clean-markdown alternates. Customers reach Preseen through its web app, a public API, and an official remote MCP server (OAuth or pre_ API keys) that lets ChatGPT, Claude.ai, Perplexity and developer tools create and track asynchronous forecast runs, questions and recurring schedules.
image: https://preseen.com/opengraph-image?1d95e8e97e2aeee5
layout: provider
mcp_servers:
- description: Preseen's official remote MCP server. Per the provider's AI connector guide it gives supported AI clients access to Preseen questions, forecasts, and recurring schedules. Forecast creation returns a t
  name: Preseen MCP Server
  slug: preseen-mcp-server
modified: '2026-12-23'
name: Preseen
nav: Providers
network: true
overview: 'Preseen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Forecasting, Predictions, and Decision Intelligence.


  Preseen''s developer surface includes authentication, documentation, engineering blog, support, and 15 more developer resources.'
plans:
- name: Preseen Plans Pricing
  plan_count: 0
  slug: preseen-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Preseen Rate Limits
  slug: preseen-rate-limits
scopes:
- name: Preseen Scopes
  scope_count: 4
  slug: preseen-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    base: 23.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.44
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 9.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Preseen Authentication
  slug: preseen-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Preseen Domain Security
  slug: preseen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: preseen
tags:
- Company
- Artificial Intelligence
- Forecasting
- Predictions
- Decision Intelligence
- MCP
- Y Combinator
website: https://preseen.com
---
