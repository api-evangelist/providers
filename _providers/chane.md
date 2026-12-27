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
  href: https://artifacts.apis.io/chane/hosts/chane-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chane-hosts.yml
- group: auth
  href: https://artifacts.apis.io/chane/security/chane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chane-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chane.eu
coverage:
  checked: '2026-12-13'
  detail: Chane provides liquid bulk storage services and has no public API.
  evidence:
  - status: 200
    url: https://chane.eu
  reason: not-a-software-company
  state: none
created: '2026-12-13'
description: Chane is a liquid bulk storage partner, specialising in end‑to‑end services for storage, processing and logistics. It provides reliable terminal, storage and logistics solutions, connecting supply and demand in innovative ways while supporting the energy transition and sustainability goals of its customers.
image: https://chane.eu/wp-content/uploads/2024/05/Terminal-shot.jpg
layout: provider
modified: '2026-12-13'
name: Chane
nav: Providers
network: true
overview: Chane is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Storage, Logistics, Energy Transition, and Sustainability.
random_paper: 31
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 13.2
      score: 4.7
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.27
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Chane Domain Security
  slug: chane-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: chane
tags:
- Company
- Storage
- Logistics
- Energy Transition
- Sustainability
website: https://chane.eu
---
