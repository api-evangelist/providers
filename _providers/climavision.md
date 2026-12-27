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
  href: https://artifacts.apis.io/climavision/security/climavision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/climavision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://climavision.com
- group: company
  title: ''
  type: About
  url: https://climavision.com/about/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.climavision.com/
- group: other
  title: ''
  type: APIAccess
  url: https://docs.climavision.com/docs/access-to-apim-climavision
- group: other
  title: ''
  type: WeatherAPI
  url: https://climavision.com/weather-api/
- group: operate
  title: ''
  type: RadarStatusAPI
  url: https://radardocs.climavision.com/
- group: other
  title: ''
  type: RadarAsAService
  url: https://climavision.com/radar-as-a-service/
- group: other
  title: ''
  type: HorizonPoint
  url: https://climavision.com/horizon-ai-point/
- group: other
  title: ''
  type: HorizonGlobal
  url: https://climavision.com/horizon-ai-global/
- group: other
  title: ''
  type: HorizonHIRES
  url: https://climavision.com/horizon-ai-hires/
- group: other
  title: ''
  type: HorizonS2S
  url: https://climavision.com/horizon-ai-subseasonal-and-seasonal/
- group: other
  title: ''
  type: RenewableEnergy
  url: https://climavision.com/renewable-energy-forecasting/
- group: company
  title: ''
  type: Blog
  url: https://climavision.com/blog/
- group: other
  title: ''
  type: CaseStudies
  url: https://climavision.com/resources/case-studies/
- group: company
  title: ''
  type: Careers
  url: https://climavision.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://climavision.com/contact/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Climavision
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/climavision
created: '2026-05-24'
description: Climavision is a Louisville, Kentucky weather intelligence company that combines a proprietary nationwide supplemental network of low-altitude X-band, dual-polarization gap-filling weather radars with AI-driven numerical weather prediction (NWP) to deliver enterprise-grade forecasts and observational data. Its Horizon AI product line includes Horizon Point for site-specific forecasts, Horizon Global for ground-to-high- altitude global models, Horizon HI-RES for custom high-resolution local forecasting, and Horizon S2S for subseasonal-to-seasonal prediction. Climavision exposes a Weather API hosted at point-forecast-api.climavision.com with 1,800+ parameters, 15-day forecasts, and bearer-token authentication, plus a separate Radar Status API and Radar-as-a-Service offering that supplies Level II files, NetCDF, and GeoTIFF radar data products (reflectivity, velocity, dual-pol-derived QPE at 1km, precipitation type, tornado debris detection) for coverage below 4,000 feet where
  NEXRAD cannot see due to Earth curvature. The company integrates its radar feed into MRMS and has provided supplemental data into the National Weather Service's AWIPS software. Climavision processes 1.5+ billion datasets daily, serves customers across agriculture, aviation, commodity trading, drones and Advanced Air Mobility, energy and utilities, government, insurance and reinsurance, media, and transportation and logistics, and raised a $100 million strategic investment from TPG's Rise Fund. API access is gated through a sales-led contact process; no public sandbox or open-source SDKs are published, and the Climavision GitHub organization (github.com/Climavision) currently has only two minor public repositories (an archived Azure Table Storage helper and a GeoServer Helm chart fork).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/climavision.png
layout: provider
modified: '2026-05-24'
name: Climavision
nav: Providers
network: true
overview: 'Climavision is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Weather, Weather Intelligence, Forecasting, Numerical Weather Prediction, and Weather Radar.


  Climavision''s developer surface includes documentation, engineering blog, GitHub presence, and 16 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 7.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.2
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 6.2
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
screenshot: https://apis.io/screenshots/climavision/climavision-2026-06-20T174525.png
security:
- kind: domain-security
  name: Climavision Domain Security
  slug: climavision-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: climavision
tags:
- Weather
- Weather Intelligence
- Forecasting
- Numerical Weather Prediction
- Weather Radar
- X-Band Radar
- Dual Polarization
- Gap-Filling Radar
- Radar as a Service
- AI Forecasting
- Horizon AI
- Renewable Energy
- Severe Weather
- Hurricane
- Aviation Weather
- Agriculture
- Energy
- Insurance
website: https://climavision.com
---
