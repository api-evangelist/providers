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
- group: company
  title: ''
  type: Blog
  url: https://konos-sound.com/press/
- group: company
  title: ''
  type: Website
  url: https://konos-sound.com/
- group: operate
  title: ''
  type: Support
  url: https://konos-sound.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://konos-sound.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/dotterel/security/dotterel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dotterel-domain-security.yml
- group: other
  href: https://artifacts.apis.io/dotterel/privacy/dotterel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dotterel-privacy-policy.yml
created: '2026-07-17'
description: Dotterel Technologies is an Auckland, New Zealand acoustics and audio-hardware company founded in 2015 out of the Callaghan Innovation C-Prize. It began by solving drone noise, building acoustic shrouds, low-noise propellers, and onboard active audio-recording systems for UAVs used in film, security, and noise mapping. That work led to Konos (now marketed as Konos Digital), an 80-element directional MEMS microphone array with a continuously variable 60-300 degree beam width that streams four channels of AES67 / SMPTE ST 2110 audio over a single Power-over-Ethernet cable, targeting film, broadcast, and live-sports production. The microphone exposes a firmware-updatable on-device HTTP control interface (a web page plus a POST control endpoint for beam steering) rather than a public developer web API. Dotterel is backed by Techstars (Adelaide 2017 cohort) and is tracked here as a hardware company; it publishes no public API specification, SDK, or developer portal.
image: https://konos-sound.com/assets/logos/konos-logo-white.svg
layout: provider
modified: '2026-10-06'
name: Dotterel
nav: Providers
network: true
overview: 'Dotterel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Audio, Microphones, Acoustics, and Hardware.


  Dotterel''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.96
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dotterel/dotterel-2026-07-25T212318.png
security:
- kind: domain-security
  name: Dotterel Domain Security
  slug: dotterel-domain-security
  summary_line: TLSv1.3 · HSTS
slug: dotterel
tags:
- Company
- Audio
- Microphones
- Acoustics
- Hardware
- Drones
- Broadcast
- Film Production
website: https://konos-sound.com/
---
