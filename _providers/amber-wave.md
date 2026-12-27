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
  href: https://artifacts.apis.io/amber-wave/security/amber-wave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amber-wave-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amberwave.com/
created: '2026-07-17'
description: AmberWave, Inc. (formerly AmberWave Systems Corporation) is a Lowell, Massachusetts deep-technology company that researches, develops, and licenses semiconductor and photovoltaic materials technology. It originated strained-silicon and aspect-ratio-trapping techniques from MIT and Bell Labs research, and today develops Ultra-Thin Silicon (UTSi) flexible solar cells and modules that weigh roughly 90% less than conventional panels, targeting lightweight commercial rooftops, off-grid power, building integration, vehicle, and aerospace applications. AmberWave is a Battery Ventures portfolio company. It publishes a corporate website but exposes no public API, developer portal, SDKs, or technical documentation surface, so there are no machine-readable API artifacts to enrich.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amber-wave.png
layout: provider
modified: '2026-07-17'
name: Amber Wave
nav: Providers
network: true
overview: Amber Wave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Solar, Photovoltaics, and Materials Science.
random_paper: 39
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
screenshot: https://apis.io/screenshots/amber-wave/amber-wave-2026-07-25T200019.png
security:
- kind: domain-security
  name: Amber Wave Domain Security
  slug: amber-wave-domain-security
  summary_line: TLSv1.3 · HSTS
slug: amber-wave
tags:
- Company
- Semiconductors
- Solar
- Photovoltaics
- Materials Science
- Clean Energy
- Hardware
- Deep Tech
website: https://www.amberwave.com/
---
