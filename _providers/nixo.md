---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Model Context Protocol (MCP) endpoint that fronts the Nixo FDE Portal. The endpoint is advertised by the provider at https://dev.withnixo.com/.well-known/oauth-protected-resource, which declares the r
  name: Nixo MCP
  slug: nixo-mcp
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/nixo/authentication/nixo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nixo-authentication.yml
- group: agent
  href: https://artifacts.apis.io/nixo/well-known/nixo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nixo-well-known.yml
- group: other
  href: https://artifacts.apis.io/nixo/hosts/nixo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nixo-hosts.yml
- group: build
  href: https://artifacts.apis.io/nixo/integrations/nixo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nixo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nixo/vendors/nixo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nixo-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.withnixo.com/
- group: auth
  href: https://artifacts.apis.io/nixo/security/nixo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nixo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.withnixo.com/
coverage:
  checked: '2026-12-24'
  detail: The only API surface Nixo advertises is the MCP endpoint https://dev.withnixo.com/mcp (declared by /.well-known/oauth-protected-resource); it requires a Supabase-issued bearer token and returns 401 anonymously, and the company is in Limited Early Access with no public developer program, docs or self-serve onboarding.
  evidence:
  - status: 200
    url: https://dev.withnixo.com/.well-known/oauth-protected-resource
  - status: 401
    url: https://dev.withnixo.com/mcp
  - status: 200
    url: https://www.withnixo.com/docs
  - status: 0
    url: https://api.withnixo.com/
  reason: auth-required
  state: gated
created: '2026-12-23'
description: Nixo is an ops platform built for Forward Deployed Engineers (FDEs). It captures customer context from Slack, GitHub, Linear, and CRMs, pairs it with code intelligence across past work, and uses AI agents to intake, scope, and prioritize deployment work so FDE teams can carry more accounts from discovery through post-go-live. Founded in 2025 and based in San Francisco, Nixo is a Y Combinator Summer 2025 company.
image: https://www.withnixo.com/assets/nixo-logo-BEPTH0zT.png
layout: provider
mcp_servers:
- description: Model Context Protocol endpoint that fronts the Nixo FDE Portal. The resource is advertised by the provider at https://dev.withnixo.com/.well-known/oauth-protected-resource.
  name: Nixo MCP
  slug: nixo-mcp
modified: '2026-12-24'
name: Nixo
nav: Providers
network: true
overview: 'Nixo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Forward Deployed Engineering, Customer Context, AI Agents, Integration, and Workload Management.


  Nixo''s developer surface includes authentication, documentation, and 6 more developer resources.'
plans:
- name: Nixo Plans Pricing
  plan_count: 0
  slug: nixo-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Nixo Rate Limits
  slug: nixo-rate-limits
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 11.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.75
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 68.3
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nixo Authentication
  slug: nixo-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Nixo Domain Security
  slug: nixo-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nixo
tags:
- Forward Deployed Engineering
- Customer Context
- AI Agents
- Integration
- Workload Management
- Y Combinator
website: https://www.withnixo.com/
---
