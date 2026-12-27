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
  href: https://artifacts.apis.io/sunfarmer/security/sunfarmer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunfarmer-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.sunfarmer.org/blog/
- group: company
  title: ''
  type: Website
  url: https://sunfarmer.org
created: '2026-07-17'
description: SunFarmer is a solar energy company operating primarily in Nepal that designs, installs, finances, and services solar power systems for health facilities, schools, agriculture, and businesses. Its mission is to make reliable solar energy affordable across underserved communities, powering water pumping, clinics, and irrigation. SunFarmer reports over 3.2 million cubic meters of water pumped, 1.5+ million units of clean electricity generated, and nearly 1.8 million kilograms of CO2 offset. It offers a "Get Solar" customer path and a "Give Solar" donation program. It is a direct-to-customer solar services and social-impact provider with no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sunfarmer.png
layout: provider
modified: '2026-10-06'
name: SunFarmer
nav: Providers
network: true
overview: 'SunFarmer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solar Energy, Renewable Energy, Clean Energy, and Agriculture.


  SunFarmer''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.44
  coverage:
    artifact_dirs: 6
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nepal
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 3.4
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
screenshot: https://apis.io/screenshots/sunfarmer/sunfarmer-2026-09-02T161138.png
security:
- kind: domain-security
  name: SunFarmer Domain Security
  slug: sunfarmer-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sunfarmer
tags:
- Company
- Solar Energy
- Renewable Energy
- Clean Energy
- Agriculture
- Water Pumping
- Nepal
- Social Impact
website: https://sunfarmer.org
---
