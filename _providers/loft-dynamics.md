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
  url: https://loftdynamics.com
- group: company
  title: ''
  type: Blog
  url: https://www.loftdynamics.com/news/
- group: operate
  title: ''
  type: Support
  url: https://www.loftdynamics.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.loftdynamics.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.loftdynamics.com/legal-notice/
- group: start
  title: ''
  type: Login
  url: https://lofthub.loftdynamics.com/
- group: auth
  href: https://artifacts.apis.io/loft-dynamics/security/loft-dynamics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loft-dynamics-domain-security.yml
- group: other
  href: https://artifacts.apis.io/loft-dynamics/privacy/loft-dynamics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/loft-dynamics-privacy-policy.yml
created: '2026-07-17'
description: Loft Dynamics is a Swiss aviation technology company (founded 2016, headquartered in Dübendorf, Switzerland with a North American office in Santa Monica) that builds virtual reality flight simulation training devices (FSTDs) for helicopters, fixed-wing aircraft, and eVTOLs. Its simulators combine full-scale replica cockpits, dynamic motion platforms, 360-degree VR visuals, and advanced pose tracking, and were the first VR aircraft simulators to earn EASA and FAA qualification. Products include VR simulators for the Airbus H145, Airbus H125, and Robinson R22 helicopters, with Boeing 737 and eVTOL platforms in development. Customers include Alaska Airlines, the FAA, Airbus Helicopters, the LAPD, and Marshall University. The company operates the LoftHUB customer platform but publishes no public developer API, SDK, or API documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/loft-dynamics.png
layout: provider
modified: '2026-07-20'
name: Loft Dynamics
nav: Providers
network: true
overview: 'Loft Dynamics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Aviation, Flight Simulation, and Virtual Reality.


  Loft Dynamics'' developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.12
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loft-dynamics/loft-dynamics-2026-07-25T225451.png
security:
- kind: domain-security
  name: Loft Dynamics Domain Security
  slug: loft-dynamics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: loft-dynamics
tags:
- Company
- Infrastructure
- Aviation
- Flight Simulation
- Virtual Reality
- Pilot Training
- Simulation
website: https://loftdynamics.com
---
