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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/vxb-aerospace/security/vxb-aerospace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vxb-aerospace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vxbaerospace.com/
- group: company
  title: ''
  type: Blog
  url: https://www.vxbaerospace.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.vxbaerospace.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/vxb-aerospace
created: '2026-07-17'
description: VXB Aerospace is an Australian space technology company founded in 2022 by Alexander Ryan, developing generative design software and Hall-effect plasma propulsion for the satellite market. Its platform automates the design, manufacturability analysis, multi-physics modeling and validation of complex aerospace hardware such as propulsion systems, antennas and satellite layouts, while its ZEPHYR-35 Hall-effect thruster (Argon/Krypton/Xenon) provides in-orbit mobility, refueling, servicing and de-orbiting. The company was surfaced as a Techstars portfolio lead and enriched in the API Evangelist network; it publishes no public developer API, SDK, or documentation surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vxb-aerospace.png
layout: provider
modified: '2026-07-21'
name: VXB Aerospace
nav: Providers
network: true
overview: 'VXB Aerospace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Space, Satellite, and Propulsion.


  VXB Aerospace''s developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.29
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vxb-aerospace/vxb-aerospace-2026-09-02T170338.png
security:
- kind: domain-security
  name: VXB Aerospace Domain Security
  slug: vxb-aerospace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vxb-aerospace
tags:
- Company
- Aerospace
- Space
- Satellite
- Propulsion
- Generative Design
- Hardware
website: https://www.vxbaerospace.com/
---
