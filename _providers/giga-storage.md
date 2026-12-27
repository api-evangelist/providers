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
api_count: 1
apis:
- description: Public API reference not found; provider has no published machine‑readable contract.
  name: Giga Storage API
  slug: giga-storage-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/giga-storage/security/giga-storage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/giga-storage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://giga-storage.com
coverage:
  checked: 2026-12-13
  detail: Giga Storage provides energy storage hardware and services, not a software API.
  evidence:
  - status: 200
    url: https://giga-storage.com
  reason: not-a-software-company
  state: none
created: '2026-12-13'
description: GIGA Storage is the energy company that develops, realizes and deploys large‑scale energy storage projects. Their solutions combine innovative battery technology with smart management systems to support the energy transition, providing reliable power when wind and sun are not available. The company emphasizes sustainability, efficiency, and integration with renewable energy sources, aiming to reduce reliance on fossil fuels and enhance grid stability across Europe.
layout: provider
modified: '2026-12-13'
name: Giga Storage
nav: Providers
network: true
overview: Giga Storage is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Storage, Renewables, Sustainability, and Europe.
random_paper: 10
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 13.2
      score: 1.2
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.56
  coverage:
    artifact_dirs: 3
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
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Giga Storage Domain Security
  slug: giga-storage-domain-security
  summary_line: TLSv1.3 · DMARC
slug: giga-storage
tags:
- Energy
- Storage
- Renewables
- Sustainability
- Europe
website: https://giga-storage.com
---
