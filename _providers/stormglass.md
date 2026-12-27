---
access_model:
  confidence: high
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
  - rate-limits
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
    openapi_examples: partial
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
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Stormglass Agentic Access
  operation_count: 10
  slug: stormglass-agentic-access
  summary_line: 10 operations
api_count: 2
apis:
- baseURL: https://api.stormglass.io/v2
  baseurl_source: declared
  description: Solar and lunar astronomical data including sunrise, sunset, moon phases
  name: Stormglass Astronomy API
  phrasing_intents:
  - id: getAstronomyPoint
    intent: Get sunrise, sunset and moon data for a location
    question: When does the sun rise and set at a given latitude and longitude?
  phrasing_ops: 1
  slug: stormglass-astronomy-api
- baseURL: https://api.stormglass.io/v2
  baseurl_source: declared
  description: Biological and oceanographic data including chlorophyll and nutrients
  name: Stormglass Bio API
  phrasing_intents:
  - id: getBioPoint
    intent: Get biological oceanographic data for a point
    question: What chlorophyll, oxygen and salinity values are forecast for a spot?
  phrasing_ops: 1
  slug: stormglass-bio-api
- baseURL: https://api.stormglass.io/v2
  baseurl_source: declared
  description: Global elevation and bathymetry data
  name: Stormglass Elevation API
  phrasing_intents:
  - id: getElevationPoint
    intent: Get elevation for a coordinate
    question: What is the elevation of a point on land or sea?
  phrasing_ops: 1
  slug: stormglass-elevation-api
- baseURL: https://api.stormglass.io/v2
  baseurl_source: declared
  description: Marine environment data including waves, currents, and water temperature
  name: Stormglass Marine API
  phrasing_intents:
  - id: getMarinePoint
    intent: Get hourly marine data for a point
    question: What wave height and water temperature will a boat see at a point over the next 24 hours?
  phrasing_ops: 1
  slug: stormglass-marine-api
- baseURL: https://api.stormglass.io/v2
  baseurl_source: declared
  description: Solar radiation and UV index data
  name: Stormglass Solar API
  phrasing_intents:
  - id: getSolarPoint
    intent: Get solar radiation for a point
    question: What UV index and solar radiation will a location get today?
  phrasing_ops: 1
  slug: stormglass-solar-api
- baseURL: https://api.stormglass.io/v2
  baseurl_source: declared
  description: Tidal data including extremes, sea level, and tide station listings
  name: Stormglass Tides API
  phrasing_intents:
  - id: getTideExtremes
    intent: Get high and low tide extremes
    question: When will the highest and lowest tides be at a location?
  - id: getTideSeaLevel
    intent: Get hourly sea level
    question: What is the sea level at a location hour by hour?
  - id: getTideStations
    intent: List all tide stations
    question: Which tide stations are available worldwide?
  - id: getTideStationsArea
    intent: List tide stations in a bounding box
    question: Which tide stations are in a given area?
  phrasing_ops: 4
  slug: stormglass-tides-api
- baseURL: https://api.stormglass.io/v2
  baseurl_source: declared
  description: Point weather forecasts and historical weather data
  name: Stormglass Weather API
  phrasing_intents:
  - id: getWeatherPoint
    intent: Get an hourly weather forecast for a point
    question: What will the wind and waves be like at a marina over the next 24 hours?
  phrasing_ops: 1
  slug: stormglass-weather-api
- baseURL: https://api.stormglass.io/v2
  baseurl_source: declared
  description: The Elevation & Bathymetry API from Stormglass, for elevation & bathymetry.
  name: Stormglass Elevation & Bathymetry API
  phrasing_intents:
  - id: getElevationPoint
    intent: Get elevation or ocean depth at a point
    question: What is the elevation of a point on land?
  phrasing_ops: 1
  slug: stormglass-elevation-bathymetry-api
- baseURL: https://api.stormglass.io/v2
  baseurl_source: declared
  description: The Historical Weather API from Stormglass, for historical weather.
  name: Stormglass Historical Weather API
  phrasing_intents:
  - id: getHistoricalPoint
    intent: Get historical weather for a point
    question: What was the wind speed and wave height at a location last month?
  phrasing_ops: 1
  slug: stormglass-historical-weather-api
- baseURL: https://api.stormglass.io/v2
  baseurl_source: declared
  description: The Tide API from Stormglass, for tide.
  name: Stormglass Tide API
  phrasing_intents:
  - id: getTideExtremesPoint
    intent: Get high and low tide times and heights
    question: When will the next high and low tide be at a given latitude and longitude?
  - id: getTideExtremesSeaLevelPoint
    intent: Get hourly sea level for a point
    question: What is the sea level at a point hour by hour?
  - id: getTideStations
    intent: List all tide stations
    question: Which tide stations are available?
  - id: getTideStationsArea
    intent: List tide stations in a bounding box
    question: Which tide stations lie within a given area?
  phrasing_ops: 4
  slug: stormglass-tide-api
- baseURL: https://api.stormglass.io/v2
  baseurl_source: declared
  description: The Weather Forecast API from Stormglass, for weather forecast.
  name: Stormglass Weather Forecast API
  phrasing_intents:
  - id: getWeatherPoint
    intent: Get a weather forecast for a point
    question: What is the forecast for a single coordinate on land or at sea?
  phrasing_ops: 1
  slug: stormglass-weather-forecast-api
artifact_total: 50
collections:
- collection_type: postman
  name: Stormglass Astronomy API
  slug: postman-stormglass-astronomy-api
- collection_type: postman
  name: Stormglass Astronomy Bio API
  slug: postman-stormglass-bio-api
- collection_type: postman
  name: Stormglass Astronomy Elevation API
  slug: postman-stormglass-elevation-api
- collection_type: postman
  name: Stormglass Astronomy Marine API
  slug: postman-stormglass-marine-api
- collection_type: postman
  name: Stormglass Astronomy Solar API
  slug: postman-stormglass-solar-api
- collection_type: postman
  name: Stormglass Astronomy Tides API
  slug: postman-stormglass-tides-api
- collection_type: postman
  name: Stormglass Astronomy Weather API
  slug: postman-stormglass-weather-api
- collection_type: open
  name: Stormglass Astronomy API
  slug: open-stormglass-astronomy-api
- collection_type: open
  name: Stormglass Astronomy Bio API
  slug: open-stormglass-bio-api
- collection_type: open
  name: Stormglass Astronomy Elevation API
  slug: open-stormglass-elevation-api
- collection_type: open
  name: Stormglass Astronomy Marine API
  slug: open-stormglass-marine-api
- collection_type: open
  name: Stormglass Astronomy Solar API
  slug: open-stormglass-solar-api
- collection_type: open
  name: Stormglass Astronomy Tides API
  slug: open-stormglass-tides-api
- collection_type: open
  name: Stormglass Astronomy Weather API
  slug: open-stormglass-weather-api
- collection_type: open
  name: Stormglass API
  slug: open-stormglass
common:
- group: design
  href: https://artifacts.apis.io/stormglass/conventions/stormglass-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stormglass-conventions.yml
- group: design
  href: https://artifacts.apis.io/stormglass/lifecycle/stormglass-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stormglass-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stormglass/rules/stormglass-rules.yml
  title: ''
  type: Spectral
  url: rules/stormglass-rules.yml
- group: design
  href: https://artifacts.apis.io/stormglass/rules/stormglass-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/stormglass-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/stormglass/json-ld/stormglass-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stormglass-context.jsonld
- group: design
  href: https://artifacts.apis.io/stormglass/vocabulary/stormglass-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stormglass-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stormglass/data-model/stormglass-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stormglass-data-model.yml
- group: design
  href: https://artifacts.apis.io/stormglass/errors/stormglass-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stormglass-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stormglass/conformance/stormglass-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stormglass-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stormglass/llms/stormglass-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stormglass-llms.txt
- group: other
  href: https://artifacts.apis.io/stormglass/hosts/stormglass-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stormglass-hosts.yml
- group: build
  href: https://artifacts.apis.io/stormglass/integrations/stormglass-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/stormglass-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/stormglass/vendors/stormglass-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stormglass-vendors.yml
- group: build
  href: https://artifacts.apis.io/stormglass/packages/stormglass-packages.yml
  title: ''
  type: SDKs
  url: packages/stormglass-packages.yml
- group: build
  href: https://artifacts.apis.io/stormglass/packages/stormglass-packages.yml
  title: ''
  type: Packages
  url: packages/stormglass-packages.yml
- group: commercial
  href: https://artifacts.apis.io/stormglass/plans/stormglass-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stormglass-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stormglass/rate-limits/stormglass-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stormglass-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stormglass/finops/stormglass-finops.yml
  title: ''
  type: FinOps
  url: finops/stormglass-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/stormglass/overview
- group: agent
  href: https://artifacts.apis.io/stormglass/agentic-access/stormglass-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stormglass-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stormglass/security/stormglass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stormglass-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stormglass/authentication/stormglass-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stormglass-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stormglassio
- group: start
  title: ''
  type: Portal
  url: https://stormglass.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stormglass.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://stormglass.io/pricing
- group: company
  title: ''
  type: Website
  url: https://stormglass.io/
- group: company
  title: ''
  type: Blog
  url: https://stormglass.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stormglass.io/terms-and-conditions/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stormglass
- group: docs
  title: ''
  type: APIReference
  url: https://docs.stormglass.io/
- group: operate
  title: ''
  type: Support
  url: https://docs.stormglass.io/resources/support
- group: start
  title: ''
  type: Login
  url: https://dashboard.stormglass.io/login
- group: commercial
  href: https://artifacts.apis.io/stormglass/terms/stormglass-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stormglass-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stormglass/eligibility/stormglass-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stormglass-eligibility.yml
created: '2025-05-02'
description: Stormglass provides a global marine and weather API delivering high-resolution forecasts, historical data, and environmental measurements for any coordinate on Earth. The platform aggregates data from multiple authoritative sources including NOAA, ECMWF, DWD, and others to provide weather point forecasts, marine data, tidal information, solar and astronomical data, biological oceanographic data, and elevation/bathymetry data. Used widely for maritime navigation, renewable energy forecasting, outdoor activity planning, and environmental monitoring applications.
examples:
- key_count: 2
  name: Stormglass Get Astronomy Point Example
  slug: stormglass-get-astronomy-point-example
- key_count: 2
  name: Stormglass Get Tide Extremes Example
  slug: stormglass-get-tide-extremes-example
- key_count: 2
  name: Stormglass Get Weather Point Example
  slug: stormglass-get-weather-point-example
finops:
- has_sources: true
  method: derived
  name: Stormglass Finops
  primary_unit: subscription
  service_category: ''
  slug: stormglass-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stormglass.png
json_schemas:
- name: AstronomyData
  property_count: 13
  slug: stormglass-astronomy-data
- name: BioData
  property_count: 19
  slug: stormglass-bio-data
- name: HistoricalData
  property_count: 51
  slug: stormglass-historical-data
- name: Meta
  property_count: 6
  slug: stormglass-meta
- name: SolarData
  property_count: 4
  slug: stormglass-solar-data
- name: TideExtreme
  property_count: 3
  slug: stormglass-tide-extreme
- name: Tide Extremes Response
  property_count: 2
  slug: stormglass-tide-extremes
- name: TideSeaLevel
  property_count: 2
  slug: stormglass-tide-sea-level
- name: WeatherData
  property_count: 61
  slug: stormglass-weather-data
- name: Weather Point Response
  property_count: 2
  slug: stormglass-weather-point
json_structures:
- name: Stormglass Weather Point Structure
  property_count: 0
  slug: stormglass-weather-point-structure
jsonld:
- class_count: 16
  name: Stormglass Context
  property_count: 19
  slug: stormglass-context
layout: provider
modified: '2026-12-06'
name: Stormglass
nav: Providers
network: true
overview: 'Stormglass publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Astronomy API, Bio API, Elevation API, and 8 more. Tagged areas include Astronomy, Bio, Climate, Elevation, and Forecasting.


  The Stormglass catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Stormglass'' developer surface includes authentication, developer portal, documentation, pricing, engineering blog, API reference, support, and 28 more developer resources.'
plans:
- name: Stormglass Plans Pricing
  plan_count: 5
  slug: stormglass-plans-pricing
- name: Stormglass Price Estimates
  plan_count: 0
  slug: stormglass-price-estimates
random_paper: 23
rate_limits:
- limit_count: 4
  name: Stormglass Rate Limits
  slug: stormglass-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Stormglass — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: stormglass-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Stormglass API Rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 5
  slug: stormglass-rules
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 57.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.86
  coverage:
    artifact_dirs: 41
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 79.7
    developer_ergonomics: 52.3
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 57.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 81.8
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/stormglass/stormglass-2026-06-20T194607.png
security:
- kind: authentication
  name: Stormglass Authentication
  slug: stormglass-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Stormglass Domain Security
  slug: stormglass-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stormglass
tags:
- Astronomy
- Bio
- Climate
- Elevation
- Forecasting
- Marine
- Ocean
- Solar
- Tides
- Weather
- Wind
website: https://stormglass.io/
---
