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
- group: auth
  href: https://artifacts.apis.io/fourth-power/security/fourth-power-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fourth-power-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gofourth.com/
created: '2026-07-17'
description: Fourth Power is a grid-scale thermal energy storage company building a "thermal battery" that stores electricity as heat. Surplus wind and solar power is used to heat blocks of graphite to roughly 2,400 degrees Celsius; molten tin, circulated by an all-ceramic pump, moves that heat in and out of storage, and thermophotovoltaic (TPV) cells convert the stored heat back into electricity when the grid needs it. The company positions the system as a cheaper, longer-duration alternative to lithium-ion for firming a clean grid, and operates a megawatt-scale demonstration facility near Boston. Fourth Power raised a Series A led by DCVC in 2023. This is a company profile in the API Evangelist network; Fourth Power is a hardware and energy company and does not publish a public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fourth-power.png
layout: provider
modified: '2026-07-19'
name: Fourth Power
nav: Providers
network: true
overview: Fourth Power is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Thermal Energy Storage, Grid Storage, and Long Duration Energy Storage.
random_paper: 26
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.13
  coverage:
    artifact_dirs: 3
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fourth-power/fourth-power-2026-07-25T215051.png
security:
- kind: domain-security
  name: Fourth Power Domain Security
  slug: fourth-power-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fourth-power
tags:
- Company
- Energy
- Thermal Energy Storage
- Grid Storage
- Long Duration Energy Storage
- Clean Energy
- Renewable Energy
- Thermophotovoltaics
- Climate Tech
website: https://gofourth.com/
---
