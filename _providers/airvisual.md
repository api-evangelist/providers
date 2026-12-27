---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: IQAir AirVisual Agentic Access
  operation_count: 9
  slug: airvisual-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://api.airvisual.com/v2
  baseurl_source: declared
  description: List supported cities and retrieve city air quality data
  name: IQAir AirVisual Cities API
  slug: airvisual-cities-api
- baseURL: https://api.airvisual.com/v2
  baseurl_source: declared
  description: List supported countries
  name: IQAir AirVisual Countries API
  slug: airvisual-countries-api
- baseURL: https://api.airvisual.com/v2
  baseurl_source: declared
  description: City air quality rankings
  name: IQAir AirVisual Rankings API
  slug: airvisual-rankings-api
- baseURL: https://api.airvisual.com/v2
  baseurl_source: declared
  description: List supported states within a country
  name: IQAir AirVisual States API
  slug: airvisual-states-api
- baseURL: https://api.airvisual.com/v2
  baseurl_source: declared
  description: List monitoring stations and retrieve station data
  name: IQAir AirVisual Stations API
  slug: airvisual-stations-api
artifact_total: 24
collections:
- collection_type: open
  name: IQAir AirVisual Cities API
  slug: open-airvisual-cities-api
- collection_type: open
  name: IQAir AirVisual Cities Countries API
  slug: open-airvisual-countries-api
- collection_type: open
  name: IQAir AirVisual Cities Rankings API
  slug: open-airvisual-rankings-api
- collection_type: open
  name: IQAir AirVisual Cities States API
  slug: open-airvisual-states-api
- collection_type: open
  name: IQAir AirVisual Cities Stations API
  slug: open-airvisual-stations-api
common:
- group: agent
  href: https://artifacts.apis.io/airvisual/agentic-access/airvisual-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/airvisual-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/airvisual/security/airvisual-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airvisual-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/airvisual/authentication/airvisual-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airvisual-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.iqair.com/us/air-pollution-data-api
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.iqair.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.iqair.com/us/air-pollution-data-api
- group: company
  title: ''
  type: Blog
  url: https://www.iqair.com/newsroom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-iqair-group/
- group: other
  title: ''
  type: X
  url: https://x.com/IQAir
- group: commercial
  href: https://artifacts.apis.io/airvisual/plans/airvisual-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airvisual-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/airvisual/rate-limits/airvisual-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airvisual-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/airvisual/finops/airvisual-finops.yml
  title: ''
  type: FinOps
  url: finops/airvisual-finops.yml
created: '2026-06-13'
description: IQAir AirVisual provides a real-time air quality REST API delivering PM2.5, PM10, AQI, weather data, and pollution forecasts for cities and GPS coordinates worldwide. The API aggregates data from over 80,000 ground-based sensors, satellite sources, and regulatory monitors, validated with AI-driven machine learning.
examples:
- key_count: 4
  name: City Ranking
  slug: city-ranking
- key_count: 4
  name: Get City Air Quality
  slug: get-city-air-quality
- key_count: 4
  name: Get Nearest City
  slug: get-nearest-city
- key_count: 4
  name: List Countries
  slug: list-countries
finops:
- has_sources: false
  method: generated
  name: IQAir AirVisual Finops
  primary_unit: ''
  service_category: ''
  slug: airvisual-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/airvisual.png
json_schemas:
- name: CityData
  property_count: 2
  slug: city-data
- name: StationData
  property_count: 2
  slug: station-data
jsonld:
- class_count: 33
  name: Airvisual Context
  property_count: 1
  slug: airvisual-context
layout: provider
modified: '2026-06-13'
name: IQAir AirVisual
nav: Providers
network: true
overview: 'IQAir AirVisual publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Cities API, Countries API, Rankings API, and 2 more. Tagged areas include Air Quality, AQI, PM2.5, Weather, and Pollution.


  The IQAir AirVisual catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IQAir AirVisual''s developer surface includes authentication, documentation, pricing, engineering blog, and 8 more developer resources.'
plans:
- name: IQAir AirVisual Plans Pricing
  plan_count: 3
  slug: airvisual-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: IQAir AirVisual Rate Limits
  slug: airvisual-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: IQAir AirVisual — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: airvisual-jsonschema-spectral-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 29.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.28
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 9.8
    contract_quality: 62.1
    developer_ergonomics: 22.1
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/airvisual/airvisual-2026-06-20T171441.png
security:
- kind: authentication
  name: IQAir AirVisual Authentication
  slug: airvisual-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: IQAir AirVisual Domain Security
  slug: airvisual-domain-security
  summary_line: TLSv1.3 · DMARC
slug: airvisual
tags:
- Air Quality
- AQI
- PM2.5
- Weather
- Pollution
- Environmental Data
- Real-Time Data
website: https://www.iqair.com/us/air-pollution-data-api
---
