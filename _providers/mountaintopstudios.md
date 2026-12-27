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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/mountaintopstudios/hosts/mountaintopstudios-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mountaintopstudios-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mountaintopstudios/security/mountaintopstudios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mountaintopstudios-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mountaintopstudios.com
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract was found on the provider's API host.
  evidence:
  - status: 0
    url: https://api.mountaintopstudios.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Mountaintopstudios is a technology company that develops and publishes interactive digital experiences and tools for creators. The company focuses on providing APIs that enable integration of its services into third‑party applications, offering features such as content management, user authentication, and analytics. While detailed public documentation is currently limited, the organization aims to expand its developer ecosystem and support partners through future API releases and documentation portals.
layout: provider
modified: '2026-12-16'
name: Mountaintopstudios
nav: Providers
network: true
overview: Mountaintopstudios is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Digital Experience, and Creator Tools.
random_paper: 33
score:
  band: minimal
  composite: 1.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.31
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.3
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Mountaintopstudios Domain Security
  slug: mountaintopstudios-domain-security
  summary_line: no transport/DNS hardening detected
slug: mountaintopstudios
tags:
- Company
- Technology
- Digital Experience
- Creator Tools
website: https://www.mountaintopstudios.com
---
