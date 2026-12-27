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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/cobbles-ai/hosts/cobbles-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cobbles-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/cobbles-ai/vendors/cobbles-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cobbles-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cobbles-ai/security/cobbles-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cobbles-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cobbles.ai/
- group: start
  title: ''
  type: Login
  url: https://app.cobbles.ai/login
- group: other
  title: ''
  type: Email
  url: mailto:contact@cobbles.ai
created: '2026-11-04'
description: 'Cobbles (cobbles.ai) is infrastructure for AI agent teams: workspaces where you spin up agents with roles, instructions and scoped tool permissions, put them to work alongside people, and set per-tool policy (Allow, Ask first, Deny). Agents request human approval before gated actions, every action and decision is recorded in an Activity log, agents can be halted, and usage is metered in credits. The ai.cobbles listing in the official MCP Registry is marked deprecated (2026-10-17): it described the Robells task board, whose api.cobbles.ai/mcp endpoint was retired on 2026-08-02, and the namespace is reserved for a future Cobbles MCP server.'
image: https://cobbles.ai/brand/og-1200x630.png?v=gatehouse
layout: provider
modified: '2026-11-04'
name: Cobbles
nav: Providers
network: true
overview: Cobbles is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Agent Orchestration, Human-in-the-loop, and Approvals.
plans:
- name: Cobbles Plans Pricing
  plan_count: 0
  slug: cobbles-ai-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Cobbles Rate Limits
  slug: cobbles-ai-rate-limits
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.01
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cobbles Domain Security
  slug: cobbles-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cobbles-ai
tags:
- Company
- AI Agents
- Agent Orchestration
- Human-in-the-loop
- Approvals
- Audit Logs
- Permissions
- MCP
website: https://cobbles.ai/
---
