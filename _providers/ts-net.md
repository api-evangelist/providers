---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 0
coverage:
  checked: '2026-09-19'
  detail: The only surface this individual developer ever published, the "Star Guard" A2A agent card at localhost-0.tail351ad9.ts.net (a Tailscale Funnel hostname), is NXDOMAIN and a2aregistry.org itself records "host appears to be down or decommissioned" with 8% uptime; the harvested Website https://ts.net/ was removed because ts.net is Tailscale Inc.'s domain (whois registrant, security.txt canonical tailscale.com), already profiled at all/tailscale, and there is no first-party site to point at.
  evidence:
  - status: 0
    url: https://localhost-0.tail351ad9.ts.net/.well-known/agent-card.json
  - status: 200
    url: https://a2aregistry.org/api/agents?search=xiaoyueguang
  - status: 200
    url: https://ts.net/.well-known/security.txt
  - status: 200
    url: https://github.com/xiaoyueguang
  reason: defunct
  state: none
created: '2026-09-19'
description: xiaoyueguang (小月光) is an individual developer, not a company, who listed a single A2A agent, "Star Guard" (an x402-paid text-generation, translation, code-review, content-writing and data-analysis agent), on a2aregistry.org in August 2026. The agent was served from a Tailscale Funnel hostname (localhost-0.tail351ad9.ts.net) that no longer resolves; the registry marks the host decommissioned. The registrable domain ts.net belongs to Tailscale Inc. and is profiled separately.
layout: provider
modified: '2026-09-19'
name: xiaoyueguang
nav: Providers
network: true
overview: xiaoyueguang is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, A2A, Agents, x402, and Individual Developer.
random_paper: 3
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 1
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: ts-net
tags:
- Company
- A2A
- Agents
- x402
- Individual Developer
---
