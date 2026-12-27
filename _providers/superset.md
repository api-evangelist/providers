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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/superset/skills/superset-create-workspace-and-run-agent.md
  title: ''
  type: AgentSkill
  url: skills/superset-create-workspace-and-run-agent.md
- group: agent
  href: https://artifacts.apis.io/superset/mcp/superset-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/superset-mcp.yml
- group: other
  href: https://artifacts.apis.io/superset/a2a/superset-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/superset-a2a.yml
created: '2026-07-17'
description: Superset is a company surfaced as a portfolio company of y-combinator and added to the API Evangelist network as a stub for enrichment. This profile is a lead awaiting the enrichment pipeline.
layout: provider
mcp_servers:
- description: Remote MCP server at api.superset.sh over HTTP; 17 tools listed.
  name: Superset MCP Server
  slug: superset
modified: '2026-07-17'
name: Superset
nav: Providers
network: true
overview: Superset is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company and A2A.
random_paper: 11
scopes:
- name: Superset Scopes
  scope_count: 4
  slug: superset-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 8.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.59
  coverage:
    artifact_dirs: 15
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.0
    discoverability: 38.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 8.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Superset Authentication
  slug: superset-authentication
  summary_line: oauth2/openIdConnect/apiKey · 3 schemes
- kind: domain-security
  name: Superset Domain Security
  slug: superset-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Create a workspace and run an agent
  slug: superset-create-workspace-and-run-agent
  url: https://artifacts.apis.io/superset/skills/superset-create-workspace-and-run-agent.md
- name: Create and track tasks
  slug: superset-manage-tasks
  url: https://artifacts.apis.io/superset/skills/superset-manage-tasks.md
- name: Schedule and run an automation
  slug: superset-schedule-automation
  url: https://artifacts.apis.io/superset/skills/superset-schedule-automation.md
slug: superset
tags:
- Company
- A2A
---
