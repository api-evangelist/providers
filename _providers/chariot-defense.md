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
  href: https://artifacts.apis.io/chariot-defense/security/chariot-defense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chariot-defense-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.chariotdefense.com/
- group: company
  title: ''
  type: Careers
  url: https://job-boards.greenhouse.io/chariotdefense
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chariotdefense
created: '2026-07-17'
description: Chariot Defense is a San Francisco-area defense technology company building high-voltage, hybrid-electric power systems for the modern battlefield. Its AMPHORA family (the 24 VDC / 5 kW A24 and the 400 VDC / 35 kW A400) and the upcoming VANGUARD platform deliver quiet, high-density, transportable power that replaces loud, fuel-hungry diesel generators, cutting energy signature and fuel use while powering distributed systems such as drones, sensors, electronic warfare, command and control, additive manufacturing, and directed-energy weapons. Founded in 2022 by Adam Warmoth, the company has raised $41M (a $34M Series A led by Andreessen Horowitz plus an $8M seed) and its systems are fielded by the U.S. Army and the Defense Innovation Unit. This is a hardware/defense company profiled in the API Evangelist network; it publishes no public developer API, portal, or documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chariot-defense.png
layout: provider
modified: '2026-07-18'
name: Chariot Defense
nav: Providers
network: true
overview: Chariot Defense is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Defense Technology, Energy, and Power Systems.
random_paper: 1
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.85
  coverage:
    artifact_dirs: 5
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
  previous_composite: 3.8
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
screenshot: https://apis.io/screenshots/chariot-defense/chariot-defense-2026-07-25T205059.png
security:
- kind: domain-security
  name: Chariot Defense Domain Security
  slug: chariot-defense-domain-security
  summary_line: TLSv1.3 · HSTS
slug: chariot-defense
tags:
- Company
- Defense
- Defense Technology
- Energy
- Power Systems
- Battery
- Military
- Hardware
- Battlefield Power
website: https://www.chariotdefense.com/
---
