---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://planetiq.com/
- group: other
  title: ''
  type: Products
  url: https://planetiq.com/products/
- group: operate
  title: ''
  type: Support
  url: https://planetiq.com/company/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://planetiq.com/company/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://planetiq.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/planetiq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/planetiq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://planetiq.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://planetiq.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/planetiq/llms/planetiq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/planetiq-llms.txt
- group: commercial
  href: https://artifacts.apis.io/planetiq/plans/planetiq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/planetiq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/planetiq/rate-limits/planetiq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/planetiq-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/planetiq/security/planetiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planetiq-domain-security.yml
- group: build
  href: https://artifacts.apis.io/planetiq/packages/planetiq-packages.yml
  title: ''
  type: Packages
  url: packages/planetiq-packages.yml
- group: commercial
  href: https://artifacts.apis.io/planetiq/terms/planetiq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/planetiq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/planetiq/privacy/planetiq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/planetiq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/planetiq/eligibility/planetiq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/planetiq-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/planetiq/data-license/planetiq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/planetiq-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: PlanetiQ sells GNSS radio occultation data as netCDF files under NOAA and NASA contracts and redistributes it through NASA's own Satellite Data Explorer, so it operates no developer program of its own — api., data., portal., docs., developer. and app.planetiq.com all fail DNS resolution and every spec path on planetiq.com 404s, while the products page ends in a Contact Us form rather than an endpoint.
  evidence:
  - status: 404
    url: https://planetiq.com/openapi.json
  - status: 404
    url: https://planetiq.com/swagger.json
  - status: 404
    url: https://planetiq.com/api-docs
  - status: 0
    url: https://api.planetiq.com/
  - status: 200
    url: https://planetiq.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: PlanetiQ is a commercial space-weather and atmospheric data company headquartered in Golden, Colorado, operating the GNOMES constellation of small satellites carrying its Pyxis GNSS radio occultation (GNSS-RO) sensor. Pyxis receives signals from all four global navigation constellations (GPS, GLONASS, Galileo and BeiDou) and turns the refracted signal into vertical atmospheric profiles of temperature, pressure, density, refractivity and humidity at 100 m vertical resolution, plus ionospheric total electron content, scintillation phase and polarimetric precipitation observations. The data is sold as Level 1B calibrated phase/SNR and Level 2 bending angle/refractivity products, primarily under U.S. government contracts (NOAA Commercial Data Program radio occultation data buys, NASA Commercial Satellite Data Acquisition, U.S. Air Force STRATFI) and redistributed to authorized users in netCDF via NASA's Satellite Data Explorer. PlanetiQ publishes no public developer program, no
  API, and no machine-readable API contract; commercial and defense access runs through a sales conversation rather than self-service onboarding.
image: https://planetiq.com/wp-content/uploads/2025/07/planetIQ-white-color-logo.svg
layout: provider
modified: '2026-08-26'
name: PlanetiQ
nav: Providers
network: true
overview: 'PlanetiQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Weather, Satellite, Earth Observation, and Space Weather.


  PlanetiQ''s developer surface includes support, engineering blog, and 16 more developer resources.'
plans:
- name: PlanetiQ Plans Pricing
  plan_count: 0
  slug: planetiq-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: PlanetiQ Rate Limits
  slug: planetiq-rate-limits
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.7
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/planetiq/planetiq-2026-09-02T151419.png
security:
- kind: domain-security
  name: PlanetiQ Domain Security
  slug: planetiq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: planetiq
tags:
- Company
- Weather
- Satellite
- Earth Observation
- Space Weather
- Atmospheric Data
- GNSS Radio Occultation
- Climate
- Aerospace
- Defense
- Geospatial
website: https://planetiq.com/
---
