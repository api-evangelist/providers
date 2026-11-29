---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Open-Meteo Agentic Access
  operation_count: 9
  slug: open-meteo-agentic-access
  summary_line: 9 operations
api_count: 9
apis:
- description: Converts place names and city searches into geographic coordinates and returns metadata such as country, timezone, population, and elevation to facilitate location lookup within weather application wo
  name: Geocoding API
  slug: geocoding-api
- baseURL: https://api.open-meteo.com
  baseurl_source: declared
  description: The Air Quality APIs API from Open-Meteo — 1 operation(s) for air quality apis.
  name: Open-Meteo Air Quality APIs API
  phrasing_intents:
  - id: getV1AirQuality
    intent: Get hourly air quality forecasts
    question: What is the current PM2.5 and ozone level for a location?
  phrasing_ops: 1
  slug: open-meteo-air-quality-apis-api
- baseURL: https://api.open-meteo.com
  baseurl_source: declared
  description: The Climate Change APIs API from Open-Meteo — 1 operation(s) for climate change apis.
  name: Open-Meteo Climate Change APIs API
  phrasing_intents:
  - id: getV1Climate
    intent: Get daily climate data for a location
    question: What daily temperature and precipitation did a location see historically and into the future?
  phrasing_ops: 1
  slug: open-meteo-climate-change-apis-api
- baseURL: https://api.open-meteo.com
  baseurl_source: declared
  description: The Elevation API API from Open-Meteo — 1 operation(s) for elevation api.
  name: Open-Meteo Elevation API
  phrasing_intents:
  - id: getV1Elevation
    intent: Get terrain elevation for coordinates
    question: What is the elevation of a point on the terrain?
  phrasing_ops: 1
  slug: open-meteo-elevation-api-api
- baseURL: https://api.open-meteo.com
  baseurl_source: declared
  description: The Ensemble Forecast APIs API from Open-Meteo — 1 operation(s) for ensemble forecast apis.
  name: Open-Meteo Ensemble Forecast APIs API
  phrasing_intents:
  - id: getV1Ensemble
    intent: Get an ensemble weather forecast
    question: Can I get probabilistic weather forecasts from several models for a location?
  phrasing_ops: 1
  slug: open-meteo-ensemble-forecast-apis-api
- baseURL: https://api.open-meteo.com
  baseurl_source: declared
  description: The Flood APIs API from Open-Meteo — 1 operation(s) for flood apis.
  name: Open-Meteo Flood APIs API
  phrasing_intents:
  - id: getV1Flood
    intent: Get a river discharge forecast
    question: What is the forecasted river discharge for a location?
  phrasing_ops: 1
  slug: open-meteo-flood-apis-api
- baseURL: https://api.open-meteo.com
  baseurl_source: declared
  description: The Historical Weather APIs API from Open-Meteo — 1 operation(s) for historical weather apis.
  name: Open-Meteo Historical Weather APIs API
  phrasing_intents:
  - id: getV1Archive
    intent: Get historical weather for a location
    question: What was the weather like at a location over a past date range?
  phrasing_ops: 1
  slug: open-meteo-historical-weather-apis-api
- baseURL: https://api.open-meteo.com
  baseurl_source: declared
  description: The Marine Weather APIs API from Open-Meteo — 1 operation(s) for marine weather apis.
  name: Open-Meteo Marine Weather APIs API
  phrasing_intents:
  - id: getV1Marine
    intent: Get hourly marine weather forecasts
    question: What wave height, direction and period does the ocean have at a coastal location?
  phrasing_ops: 1
  slug: open-meteo-marine-weather-apis-api
- baseURL: https://api.open-meteo.com
  baseurl_source: declared
  description: The Seasonal Forecast APIs API from Open-Meteo — 1 operation(s) for seasonal forecast apis.
  name: Open-Meteo Seasonal Forecast APIs API
  phrasing_intents:
  - id: getV1Seasonal
    intent: Get a seasonal weather forecast
    question: Can I get a seasonal forecast for a location up to 9 months ahead?
  phrasing_ops: 1
  slug: open-meteo-seasonal-forecast-apis-api
- baseURL: https://api.open-meteo.com
  baseurl_source: declared
  description: The Weather Forecast APIs API from Open-Meteo — 1 operation(s) for weather forecast apis.
  name: Open-Meteo Weather Forecast APIs API
  phrasing_intents:
  - id: getV1Forecast
    intent: Get a weather forecast for a location
    question: What will the weather be like in Paris over the next week?
  phrasing_ops: 1
  slug: open-meteo-weather-forecast-apis-api
artifact_total: 33
collections:
- collection_type: open
  name: Open-Meteo Air Quality Air Quality APIs API
  slug: open-open-meteo-air-quality-apis-api
- collection_type: open
  name: Open-Meteo Air Quality Air Quality APIs Climate Change APIs API
  slug: open-open-meteo-climate-change-apis-api
- collection_type: open
  name: Open-Meteo Air Quality Air Quality APIs Elevation API API
  slug: open-open-meteo-elevation-api-api
- collection_type: open
  name: Open-Meteo Air Quality Air Quality APIs Ensemble Forecast APIs API
  slug: open-open-meteo-ensemble-forecast-apis-api
- collection_type: open
  name: Open-Meteo Air Quality Air Quality APIs Flood APIs API
  slug: open-open-meteo-flood-apis-api
- collection_type: open
  name: Open-Meteo Air Quality Air Quality APIs Historical Weather APIs API
  slug: open-open-meteo-historical-weather-apis-api
- collection_type: open
  name: Open-Meteo Air Quality Air Quality APIs Marine Weather APIs API
  slug: open-open-meteo-marine-weather-apis-api
- collection_type: open
  name: Open-Meteo Air Quality Air Quality APIs Seasonal Forecast APIs API
  slug: open-open-meteo-seasonal-forecast-apis-api
- collection_type: open
  name: Open-Meteo Air Quality Air Quality APIs Weather Forecast APIs API
  slug: open-open-meteo-weather-forecast-apis-api
common:
- group: other
  href: https://artifacts.apis.io/open-meteo/capabilities/open-meteo-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/open-meteo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/open-meteo/agentic-access/open-meteo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/open-meteo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/open-meteo/security/open-meteo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-meteo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://open-meteo.com
- group: docs
  title: ''
  type: Documentation
  url: https://open-meteo.com/en/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/open-meteo
- group: company
  title: ''
  type: Blog
  url: https://openmeteo.substack.com
- group: commercial
  title: ''
  type: Pricing
  url: https://open-meteo.com/en/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.open-meteo.com
- group: other
  title: ''
  type: X
  url: https://x.com/open_meteo
- group: commercial
  href: https://artifacts.apis.io/open-meteo/plans/open-meteo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-meteo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/open-meteo/rate-limits/open-meteo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/open-meteo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/open-meteo/finops/open-meteo-finops.yml
  title: ''
  type: FinOps
  url: finops/open-meteo-finops.yml
created: '2026-06-13'
description: Open-Meteo is an open-source weather API that provides free global weather forecasts, historical reanalysis data, marine conditions, air quality indexes, and long-range climate projections through a simple REST interface requiring no API key for non-commercial use. The service aggregates data from over 30 weather models provided by 15+ national meteorological services including ECMWF, NOAA GFS, DWD ICON, Météo-France, and JMA, delivering resolutions from 1 km to 11 km updated every 1 to 6 hours. Historical data extends back to 1940 via ERA5 reanalysis, giving developers and researchers access to consistent long-term climate records alongside real-time forecasts. Commercial users who need dedicated server capacity, higher throughput, and access to extended APIs such as ensemble forecasts, seasonal outlooks, satellite radiation, and climate change projections can subscribe to paid plans priced at a flat monthly rate with no per-call overage charges. The entire server infrastructure
  is open-source under the AGPLv3 license and can be self-hosted, while the underlying weather data is released under CC BY 4.0.
examples:
- key_count: 9
  name: Open-Meteo Air Quality Example
  slug: open-meteo-air-quality-example
- key_count: 1
  name: Open-Meteo Elevation Example
  slug: open-meteo-elevation-example
- key_count: 2
  name: Open-Meteo Geocoding Example
  slug: open-meteo-geocoding-example
- key_count: 9
  name: Open-Meteo Weather Forecast Example
  slug: open-meteo-weather-forecast-example
finops:
- has_sources: false
  method: generated
  name: Open-Meteo Finops
  primary_unit: ''
  service_category: ''
  slug: open-meteo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-meteo.png
json_schemas:
- name: Open-Meteo Air Quality Response
  property_count: 9
  slug: open-meteo-air-quality-response
- name: Open-Meteo Error Response
  property_count: 2
  slug: open-meteo-error-response
- name: Open-Meteo Weather Response
  property_count: 11
  slug: open-meteo-weather-response
jsonld:
- class_count: 10
  name: Open Meteo Context
  property_count: 59
  slug: open-meteo-context
layout: provider
modified: '2026-09-16'
name: Open-Meteo
nav: Providers
network: true
overview: 'Open-Meteo publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Air Quality APIs API, Climate Change APIs API, Elevation API, and 7 more. Tagged areas include Weather, Forecast, Historical Weather, Air Quality, and Marine.


  The Open-Meteo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Open-Meteo''s developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Open-Meteo Plans Pricing
  plan_count: 4
  slug: open-meteo-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 4
  name: Open-Meteo Rate Limits
  slug: open-meteo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Open-Meteo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: open-meteo-jsonschema-spectral-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    base: 30.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.38
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.3
    catalog_earned_first_party: 0.0
    catalog_gap: 54.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 52.8
    developer_ergonomics: 11.9
    discoverability: 71.4
    operational_transparency: 31.0
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/open-meteo/open-meteo-2026-06-20T190840.png
security:
- kind: domain-security
  name: Open-Meteo Domain Security
  slug: open-meteo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: open-meteo
tags:
- Weather
- Forecast
- Historical Weather
- Air Quality
- Marine
- Climate
- Open Source
- Free
website: https://open-meteo.com
---
