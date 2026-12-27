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
  href: https://artifacts.apis.io/nve/security/nve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nve-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nve.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NveCorporation
created: '2026-07-17'
description: 'NVE Corporation (nve.com, NASDAQ: NVEC) is a leader in the practical commercialization of spintronics, a nanotechnology that relies on electron spin rather than electron charge to acquire, store, and transmit information. NVE designs and manufactures spintronic GMR and TMR magnetic sensors (analog, angle/rotation, current, gear-tooth, and medical sensors), digital signal isolators (CAN, RS-422/485, PLC, battery-management, and power interfaces), and power-management ICs. Its developer surface is hardware-oriented: PDF datasheets, application notes, reference designs, magnetic-field calculators/web apps, a YouTube channel, and Arduino/embedded sample code on GitHub. NVE publishes no software/web API, OpenAPI or AsyncAPI specification, SDK, or developer API platform.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nve.png
layout: provider
modified: '2026-07-20'
name: NVE
nav: Providers
network: true
overview: NVE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Sensors, Spintronics, and Magnetic Sensors.
random_paper: 9
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.75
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
    operational_transparency: 4.8
  previous_composite: 3.7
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
screenshot: https://apis.io/screenshots/nve/nve-2026-08-07T185808.png
security:
- kind: domain-security
  name: NVE Domain Security
  slug: nve-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nve
tags:
- Company
- Semiconductors
- Sensors
- Spintronics
- Magnetic Sensors
- Isolators
- Power ICs
- Electronics
- Hardware
website: https://nve.com
---
