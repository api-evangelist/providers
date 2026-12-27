---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Steadybit's reliability testing platform
  name: Steadybit API
  slug: steadybit-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/steadybit/vendors/steadybit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/steadybit-vendors.yml
- group: agent
  href: https://artifacts.apis.io/steadybit/mcp/steadybit-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/steadybit-mcp.yml
- group: agent
  href: https://artifacts.apis.io/steadybit/well-known/steadybit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/steadybit-well-known.yml
- group: other
  href: https://artifacts.apis.io/steadybit/hosts/steadybit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/steadybit-hosts.yml
- group: auth
  href: https://artifacts.apis.io/steadybit/security/steadybit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/steadybit-domain-security.yml
created: '2026-12-18'
description: Steadybit provides a reliability testing platform that helps engineering teams detect, experiment on, and fix reliability risks. Their SaaS solution offers automated checks, no‑code experiment design, fine‑grained access management, and an open‑source hub of 200+ actions and extensions to ensure safe, continuous delivery.
layout: provider
mcp_servers:
- description: Remote MCP server at platform.steadybit.com requiring OAuth.
  name: Steadybit MCP Server
  slug: steadybit-mcp-yml
modified: '2026-12-18'
name: Steadybit
nav: Providers
network: true
overview: Steadybit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Reliability, Testing, Platform, Software-as-a-Service, and DevOps.
random_paper: 9
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 5.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.74
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 56.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Steadybit Domain Security
  slug: steadybit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: steadybit
tags:
- Reliability
- Testing
- Platform
- Software-as-a-Service
- DevOps
---
