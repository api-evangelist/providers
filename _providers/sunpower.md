---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: pvfactors is an open-source Python library for modeling diffuse shading and bifacial photovoltaic (PV) irradiance. It implements 2D geometry and view-factor mathematics to account for reflections betw
  name: pvfactors
  slug: pvfactors
- description: PVMismatch is an open-source Python library for calculating mismatch losses in photovoltaic systems. It models I-V and P-V curves for PV cells, modules, and strings to quantify power loss from cell-to
  name: PVMismatch
  slug: pvmismatch
- description: SolarUtils is an open-source Python package providing solar position algorithms and utility functions for solar energy calculations, including sun position (azimuth, elevation, zenith), sunrise/sunset
  name: SolarUtils
  slug: solar-utils
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/sunpower/plans/sunpower-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sunpower-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sunpower/rate-limits/sunpower-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sunpower-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sunpower/finops/sunpower-finops.yml
  title: ''
  type: FinOps
  url: finops/sunpower-finops.yml
- group: auth
  href: https://artifacts.apis.io/sunpower/security/sunpower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunpower-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sunpower-corporation
- group: company
  title: ''
  type: Website
  url: https://www.sunpower.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SunPower
- group: company
  title: ''
  type: Blog
  url: https://us.sunpower.com/blog
created: '2026-05-02'
description: 'SunPower is a residential solar energy company (Nasdaq: SPWR) that designs, installs, and finances solar systems and battery storage for homeowners. The original SunPower Corporation filed for Chapter 11 bankruptcy in August 2024; its assets were acquired by Complete Solaria in September 2024, which rebranded as SunPower Inc. in April 2025. SunPower maintains the GitHub org github.com/SunPower, hosting open-source solar modeling tools including pvfactors (view-factor model for bifacial PV modeling), PVMismatch (mismatch loss calculations), and SolarUtils. These Python libraries are used by solar energy professionals and researchers for photovoltaic system modeling and simulation.'
finops:
- has_sources: false
  method: generated
  name: SunPower Finops
  primary_unit: request
  service_category: API
  slug: sunpower-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sunpower.png
layout: provider
modified: '2026-05-02'
name: SunPower
nav: Providers
network: true
overview: 'SunPower is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Solar Energy, Renewable Energy, Photovoltaics, Open Source, and Python.


  SunPower''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: SunPower Plans Pricing
  plan_count: 3
  slug: sunpower-plans-pricing
press:
- date: ''
  title: Our Chairman and CEO, T.J. Rodgers, is leading ...
  url: https://www.facebook.com/sunpower/posts/our-chairman-and-ceo-tj-rodgers-is-leading-sunpower-into-a-new-era-of-innovation/1021881723476273/
- date: ''
  title: SunPower and EagleView partner for precise, faster solar ...
  url: https://www.eagleview.com/solar/sunpower-eagleview-partnership-automate-faster-precise-solar-installations/
- date: ''
  title: 'Sony Vs SUNPOWER: Which is a Better Buy? AI Stock ...'
  url: https://danelfin.com/stocks/SONY-sony-vs-SPWR-sunpower-compare
- date: ''
  title: SunPower and EagleView Automate Home Survey ...
  url: https://www.prnewswire.com/news-releases/sunpower-and-eagleview-automate-home-survey-process-for-faster-more-precise-solar-installations-301218922.html
- date: ''
  title: SunPower Adds $5M to Recent $41M Offering
  url: https://natlawreview.com/press-releases/sunpower-adds-5m-recent-41m-offering
random_paper: 19
rate_limits:
- limit_count: 5
  name: SunPower Rate Limits
  slug: sunpower-rate-limits
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 11.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.84
  coverage:
    artifact_dirs: 11
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 11.9
  previous_composite: 9.8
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
screenshot: https://apis.io/screenshots/sunpower/sunpower-2026-06-20T194655.png
security:
- kind: domain-security
  name: SunPower Domain Security
  slug: sunpower-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sunpower
tags:
- Solar Energy
- Renewable Energy
- Photovoltaics
- Open Source
- Python
website: https://www.sunpower.com
---
