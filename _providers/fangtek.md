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
- group: company
  title: ''
  type: Website
  url: http://www.fangtek.com.cn/
- group: auth
  href: https://artifacts.apis.io/fangtek/security/fangtek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fangtek-domain-security.yml
created: '2026-07-17'
description: FangTek (Shanghai Fangtek Electronics Co., Ltd.) is a Chinese fabless semiconductor company headquartered in Shanghai. It designs highly integrated analog and mixed-signal integrated circuits for mobile phones, portable devices and consumer electronics, with a product line spanning audio power amplifiers, voice and audio processing, image processing, LED drivers, power management ICs, analog switches and DC boost converters. Qiming Venture Partners lists FangTek in its portfolio as "a leading provider of highly integrated circuit solutions for cell phone, portable device, voice processing, audio processing and image processing." FangTek is a silicon component vendor that reaches customers through electronics distributors; it publishes no public developer platform, web API, SDK or machine-readable API surface, so this profile carries identity and domain-security data only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fangtek.png
layout: provider
modified: '2026-07-20'
name: FangTek
nav: Providers
network: true
overview: FangTek is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Integrated Circuits, Analog, and Mixed-Signal.
random_paper: 16
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 13.2
      score: 1.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.02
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.0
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
screenshot: https://apis.io/screenshots/fangtek/fangtek-2026-10-11T104400.png
security:
- kind: domain-security
  name: FangTek Domain Security
  slug: fangtek-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fangtek
tags:
- Company
- Semiconductors
- Integrated Circuits
- Analog
- Mixed-Signal
- Audio
- Power Management
- Consumer Electronics
- Hardware
- China
website: http://www.fangtek.com.cn/
---
