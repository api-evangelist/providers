---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/arcturus/security/arcturus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcturus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arcturus.io/
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/arcturus
created: '2026-07-17'
description: Arcturus (Arcturus Technologies) is a Los Angeles advanced-materials company founded by Amir Mashal that infuses carbon nanomaterials into metals to create a new class of conductors, using lasers to embed carbon into copper and dramatically improve its electrical, thermal, and mechanical performance. Positioned in frontier climate/energy tech, its drop-in materials target motor windings, bus bars, heat sinks, data-center infrastructure, electric motors, drones, robotics, and — over time — transmission lines and grid infrastructure. The company emerged from stealth in June 2026 with an $8M seed round led by Initialized Capital, with 1517, Breakthrough Energy Discovery, Toyota Ventures, and Wireframe Ventures participating. This is a deep-tech hardware/materials company with no public API or developer program; the profile is maintained as an API Evangelist network company record.
image: https://cdn.prod.website-files.com/69f99c9546e5f137d0578b7e/6a407d38f367a9d7830472e7_Thumnail_v6_1x_size_compressed.jpg
layout: provider
modified: '2026-07-18'
name: Arcturus
nav: Providers
network: true
overview: Arcturus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Advanced Materials, Carbon Nanomaterials, and Energy.
random_paper: 9
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
  coverage:
    artifact_dirs: 4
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
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arcturus/arcturus-2026-07-25T201108.png
security:
- kind: domain-security
  name: Arcturus Domain Security
  slug: arcturus-domain-security
  summary_line: TLSv1.3 · HSTS
slug: arcturus
tags:
- Company
- Frontier Tech
- Advanced Materials
- Carbon Nanomaterials
- Energy
- Climate Tech
- Hardware
- Deep Tech
website: https://arcturus.io/
---
