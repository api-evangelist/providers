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
  href: https://artifacts.apis.io/senmuleishi/hosts/senmuleishi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/senmuleishi-hosts.yml
- group: auth
  href: https://artifacts.apis.io/senmuleishi/security/senmuleishi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/senmuleishi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://senmuleishi.com
created: '2026-12-21'
description: Wuhan Senmu Leishi Technology (森木磊石, SenMuLeiShi, SMLS) is a power electronics company founded in 2017 in Wuhan, Hubei, China. It develops high-performance power supply systems for fusion energy research, including DC and pulse excitation power for superconducting magnets in tokamak and field-reversed configuration devices, along with PPEC controllers, PPEC digital power supplies and EasyGo semi-physical (hardware-in-the-loop) simulation products for electric power, new energy, research and industrial use. It does not publish a public developer API.
layout: provider
modified: '2026-12-24'
name: Wuhan Senmu Leishi Technology
nav: Providers
network: true
overview: Wuhan Senmu Leishi Technology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Power Electronics, Fusion Energy, Power Supplies, and Simulation.
plans:
- name: Wuhan Senmu Leishi Technology Plans Pricing
  plan_count: 0
  slug: senmuleishi-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Wuhan Senmu Leishi Technology Rate Limits
  slug: senmuleishi-rate-limits
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 13.2
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.48
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wuhan Senmu Leishi Technology Domain Security
  slug: senmuleishi-domain-security
  summary_line: TLSv1.3
slug: senmuleishi
tags:
- Company
- Power Electronics
- Fusion Energy
- Power Supplies
- Simulation
- China
- Hardware
website: https://senmuleishi.com
---
