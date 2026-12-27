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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/fervo-energy/security/fervo-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fervo-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fervoenergy.com/
- group: company
  title: ''
  type: About
  url: https://fervoenergy.com/about/
- group: other
  title: ''
  type: Technology
  url: https://fervoenergy.com/technology/
- group: company
  title: ''
  type: Blog
  url: https://fervoenergy.com/newsroom/
- group: company
  title: ''
  type: Careers
  url: https://fervoenergy.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fervo-energy
created: '2026-07-17'
description: Fervo Energy is a next-generation geothermal power company headquartered in Houston, Texas, that generates carbon-free, always-on electricity through enhanced geothermal systems (EGS). Founded in 2017 by Tim Latimer and Jack Norbeck, Fervo adapts horizontal drilling, distributed fiber-optic sensing, and advanced subsurface data analytics from the oil and gas industry to make geothermal energy viable in previously uneconomic locations. Its projects include the Project Red pilot in Nevada and the flagship 500 MW Cape Station development in Beaver County, Utah. Fervo trades on Nasdaq under the ticker FRVO and is backed by investors including DCVC. This is a company profile in the API Evangelist network surfaced from the DCVC portfolio; Fervo Energy is a physical energy-infrastructure company and publishes no public developer API, SDK, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fervo-energy.png
layout: provider
modified: '2026-07-19'
name: Fervo Energy
nav: Providers
network: true
overview: 'Fervo Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Geothermal, Clean Energy, and Renewable Energy.


  Fervo Energy''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 5.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.37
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
    developer_ergonomics: 1.2
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.4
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
screenshot: https://apis.io/screenshots/fervo-energy/fervo-energy-2026-07-25T214352.png
security:
- kind: domain-security
  name: Fervo Energy Domain Security
  slug: fervo-energy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fervo-energy
tags:
- Company
- Energy
- Geothermal
- Clean Energy
- Renewable Energy
- Enhanced Geothermal Systems
- Climate Tech
- Power Generation
website: https://fervoenergy.com/
---
