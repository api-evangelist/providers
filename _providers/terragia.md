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
  href: https://artifacts.apis.io/terragia/security/terragia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terragia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.terragia.com/
- group: company
  title: ''
  type: Blog
  url: https://www.terragia.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://www.terragia.com/technology
- group: docs
  title: ''
  type: APIReference
  url: https://www.terragia.com/technology
- group: company
  title: ''
  type: Blog
  url: https://www.terragia.com/news
created: '2026-07-17'
description: Terragia is a cellulosic biofuel company developing technology to convert cellulosic biomass such as agricultural crop residues into ethanol and other low-carbon fuels at a cost competitive with petroleum. The company uses consolidated bioprocessing (CBP) with co-treatment, employing engineered thermophilic bacteria to reduce the capital expense and number of steps in bioprocessing, targeting difficult-to-electrify transportation sectors like aviation and maritime shipping. Founded on decades of research led by Dr. Lee Lynd and supported by the US Department of Energy's Center for Bioenergy Innovation, Terragia spun out of Enchi in 2022 and is based in Lebanon, New Hampshire. It is backed by General Catalyst. Terragia is a biotech and energy company and publishes no public developer, API, SDK, or webhook surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/terragia.png
layout: provider
modified: '2026-07-21'
name: Terragia
nav: Providers
network: true
overview: 'Terragia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biofuel, Cleantech, Energy, and Sustainability.


  Terragia''s developer surface includes engineering blog, documentation, API reference, and 3 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 8.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.98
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
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.0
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
screenshot: https://apis.io/screenshots/terragia/terragia-2026-09-02T163153.png
security:
- kind: domain-security
  name: Terragia Domain Security
  slug: terragia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: terragia
tags:
- Company
- Biofuel
- Cleantech
- Energy
- Sustainability
- Ethanol
- Biotechnology
- Biofuels
- Cellulosic Biomass
- Low‑Carbon Fuel
- Transportation Energy
website: https://www.terragia.com/
---
