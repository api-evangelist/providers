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
  type: Blog
  url: https://www.kairospower.com/updates
- group: auth
  href: https://artifacts.apis.io/kairos-power/security/kairos-power-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kairos-power-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kairospower.com
- group: other
  title: ''
  type: Technology
  url: https://kairospower.com/technology/
- group: other
  title: ''
  type: Hermes
  url: https://kairospower.com/hermes/
- group: other
  title: ''
  type: Company
  url: https://kairospower.com/about/
- group: other
  title: ''
  type: Team
  url: https://kairospower.com/team/
- group: company
  title: ''
  type: News
  url: https://kairospower.com/external_updates/
- group: company
  title: ''
  type: Careers
  url: https://kairospower.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://kairospower.com/contact/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Kairos-Power
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kairos-power
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/KairosPower
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@KairosPower
created: '2026-05-24'
description: Kairos Power is an Alameda, California-based advanced nuclear fission company developing the KP-FHR (Kairos Power Fluoride salt-cooled High-temperature Reactor), a Generation IV reactor design that uses TRISO (tri-structural isotropic) fuel pebbles cooled by molten fluoride salt (FLiBe) at low pressure and high temperature. Kairos Power is building Hermes, a low-power demonstration reactor at the East Tennessee Technology Park in Oak Ridge, Tennessee, which became the first non-light-water reactor authorized for construction by the U.S. Nuclear Regulatory Commission in over 50 years (construction permit issued December 2023). A second unit, Hermes 2, will pair two reactors with a 28 MWe electricity-generating turbine. In October 2024 Google signed a corporate power purchase agreement with Kairos Power for up to 500 MW of nuclear electricity from multiple small modular reactors, with the first deployment targeted by 2030 and additional capacity through 2035 — the first corporate
  PPA for new advanced nuclear in the United States. The company's revenue model is reactor sales, electricity PPAs, and federal cost-share partnerships (DOE Advanced Reactor Demonstration Program). Kairos Power is privately held, does not expose a public developer API or SDK, and operates under NRC regulatory oversight as a safety-critical nuclear licensee.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kairos-power.png
layout: provider
modified: '2026-10-06'
name: Kairos Power
nav: Providers
network: true
overview: 'Kairos Power is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Nuclear, Advanced Nuclear, Nuclear Fission, Small Modular Reactor, and Generation IV.


  Kairos Power''s developer surface includes engineering blog, product news, GitHub presence, YouTube channel, and 10 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 6.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.52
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kairos-power/kairos-power-2026-06-20T183855.png
security:
- kind: domain-security
  name: Kairos Power Domain Security
  slug: kairos-power-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kairos-power
tags:
- Nuclear
- Advanced Nuclear
- Nuclear Fission
- Small Modular Reactor
- Generation IV
- KP-FHR
- Fluoride Salt
- TRISO Fuel
- Hermes Reactor
- Energy
- Clean Energy
- Power Generation
- Hyperscaler Power
website: https://kairospower.com
---
