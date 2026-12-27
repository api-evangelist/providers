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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: smarterweather-com Agentic Access
  operation_count: 78
  slug: smarterweather-com-agentic-access
  summary_line: 78 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.smarterweather.com
  baseurl_source: declared
  description: Agriculture-derived indices (Growing Degree Units / GDD) computed on read from stored daily temperature extremes.
  name: smarterweather-com Agriculture API
  phrasing_intents:
  - id: getGrowingDegreeDays
    intent: Get growing degree units for a crop
    question: How many growing degree units has a corn field accumulated since planting?
  phrasing_ops: 1
  slug: smarterweather-com-agriculture-api
- baseURL: https://api.smarterweather.com
  baseurl_source: declared
  description: NWS weather alert lookups.
  name: smarterweather-com Alerts API
  phrasing_intents:
  - id: searchAlerts
    intent: Search NWS weather alerts at a point or in a box
    question: What NWS weather alerts are in effect at a point right now?
  - id: getAlertById
    intent: Get full details of one NWS alert
    question: How do I get the full geometry and affected population for a single weather alert?
  - id: postPoisExposure
    intent: Count civic POIs inside a polygon
    question: How many schools and hospitals are inside a given polygon?
  phrasing_ops: 3
  slug: smarterweather-com-alerts-api
- baseURL: https://api.smarterweather.com
  baseurl_source: declared
  description: 'Climatology: long-period day-of-year statistics describing what is typical at a location, as distinct from what is forecast.'
  name: smarterweather-com Climate API
  phrasing_intents:
  - id: getClimateReports
    intent: Get daily climate reports as GeoJSON
    question: How do I get the daily climate report for a weather station?
  - id: getClimateNormals
    intent: Get 1991-2020 climate normals for a point
    question: What is the average high and low temperature for a ZIP code?
  phrasing_ops: 2
  slug: smarterweather-com-climate-api
- baseURL: https://api.smarterweather.com
  baseurl_source: declared
  description: Forward, reverse, and typeahead geocoding for locations within the 50 US states and DC. Forward and typeahead results omit places outside it (Puerto Rico, Guam and the other territories); reverse geoc
  name: smarterweather-com Geocode API
  phrasing_intents:
  - id: getGeocodeReverse
    intent: Reverse-geocode a coordinate to a location
    question: Which city, state and timezone is a given latitude and longitude in?
  - id: getGeocodeAutosuggest
    intent: Suggest locations as you type a place name
    question: How do I build a typeahead widget that suggests cities as a user types?
  - id: getGeocodeSearch
    intent: Geocode a US city or ZIP code
    question: How do I find a US ZIP code's city and state?
  phrasing_ops: 3
  slug: smarterweather-com-geocode-api
- baseURL: https://api.smarterweather.com
  baseurl_source: declared
  description: 'Forecaster guidance products (SPC mesoscale discussions, WPC precipitation discussions, area forecast discussions, hazardous weather outlooks, short-term NOW). GeoJSON overlays under `/v1/guidance/*` '
  name: smarterweather-com Guidance API
  phrasing_intents:
  - id: getGuidanceMesoscale
    intent: Get SPC mesoscale discussion polygons
    question: Where are the active SPC mesoscale discussion polygons?
  - id: getGuidancePrecipitation
    intent: Get mesoscale precipitation discussion polygons
    question: Which areas have active mesoscale precipitation discussions with geometry?
  - id: listTextProducts
    intent: List recent NWS text products
    question: What area forecast discussions has the National Weather Service issued recently?
  - id: getDiscussionsMesoscale
    intent: Get mesoscale discussions (temporary alias)
    question: Is there an older alias for mesoscale discussion polygons?
  phrasing_ops: 4
  slug: smarterweather-com-guidance-api
- baseURL: https://api.smarterweather.com
  baseurl_source: declared
  conformant_ops: 1
  description: Service health.
  name: smarterweather-com Health API
  phrasing_intents:
  - id: getHealth
    intent: Check service readiness and connectivity
    question: Is the service up and ready?
  phrasing_ops: 1
  slug: smarterweather-com-health-api
- baseURL: https://api.smarterweather.com
  baseurl_source: declared
  conformant_ops: 0
  description: 'Cross-cutting platform endpoints: the data catalog, platform status, deprecations.'
  name: smarterweather-com Meta API
  phrasing_intents:
  - id: getStatus
    intent: Check the weather platform's data freshness
    question: Is the weather data on the platform fresh right now?
  - id: listCatalog
    intent: List the data catalog's products
    question: What weather products does the data catalog serve?
  - id: getCatalogProduct
    intent: Describe one data catalog product
    question: What variables and units does a specific weather product provide?
  - id: getDeprecations
    intent: List active API deprecations
    question: Which API endpoints are scheduled for deprecation?
  phrasing_ops: 4
  slug: smarterweather-com-meta-api
- baseURL: https://api.smarterweather.com
  baseurl_source: declared
  description: Surface observations and upper-air soundings sampled at or nearest to a point.
  name: smarterweather-com Observations API
  phrasing_intents:
  - id: getObservations
    intent: Get the latest METAR weather observations
    question: What is the most recent METAR observation for a weather station?
  - id: getObservationsNearest
    intent: Get the nearest METAR stations to a point
    question: Which weather stations are closest to a city or ZIP code?
  - id: getLightning
    intent: Get recent lightning activity at a point
    question: How many lightning flashes happened near a location in the last hour?
  - id: getSoundings
    intent: Get the latest RAOB radiosonde soundings
    question: What is the latest radiosonde sounding for a weather station?
  - id: getSoundingsNearest
    intent: Get the nearest RAOB soundings to a point
    question: Which radiosonde soundings are closest to a location?
  phrasing_ops: 5
  slug: smarterweather-com-observations-api
- baseURL: https://api.smarterweather.com
  baseurl_source: declared
  description: Gridded / vector weather products and derived summaries, such as risk-zone population exposure.
  name: smarterweather-com Products API
  phrasing_intents:
  - id: getProductExposureSummary
    intent: Summarize population under a risk product's bands
    question: How many people are under major heat risk in a forecast zone?
  - id: getPointValue
    intent: Get a curated point value for stored data
    question: What is the current value of a stored variable at a point?
  - id: getSeries
    intent: Get a time series of stored data at a point
    question: What is the time series of a stored variable at a location?
  - id: postSeriesBatch
    intent: Get time series for many locations
    question: Can I get a time series for up to 25 locations at once?
  phrasing_ops: 4
  slug: smarterweather-com-products-api
- baseURL: https://api.smarterweather.com
  baseurl_source: declared
  description: Severe-weather tracking products (storm tracks, storm reports, record events).
  name: smarterweather-com Storms API
  phrasing_intents:
  - id: getStormTracks
    intent: Get active storm-cell tracks as GeoJSON
    question: Which storm cells are active right now, as tracks across the country?
  - id: getStormReports
    intent: Get recent NWS local storm reports as GeoJSON
    question: What tornadoes, hail and damaging wind reports did the National Weather Service issue in the last 24 hours?
  - id: getNexradFeatures
    intent: Get NEXRAD Level III detection overlays as GeoJSON
    question: Where is the hail index or mesocyclone detection over a radar site?
  - id: getTropical
    intent: Get the aggregated NHC tropical overlay as GeoJSON
    question: What are the forecast cones and watch/warning segments for active hurricanes?
  - id: getTropicalObservations
    intent: Get Hurricane Hunter aircraft observations as GeoJSON
    question: Where are the latest vortex fixes and flight-level observations from Hurricane Hunters?
  - id: getRecordEvents
    intent: Get NWS climate record events as GeoJSON
    question: What record high, low or precipitation records were set in a given area?
  phrasing_ops: 6
  slug: smarterweather-com-storms-api
- baseURL: https://api.smarterweather.com
  baseurl_source: declared
  description: Public weather data endpoints.
  name: smarterweather-com Weather API
  phrasing_intents:
  - id: getWeather
    intent: Get blended weather for a location
    question: What is the current weather, hourly forecast and daily forecast for a city?
  - id: postWeatherBatch
    intent: Get weather for many locations at once
    question: Can I fetch weather for a whole list of cities in one call?
  - id: postWeatherRoute
    intent: Forecast hazards along a route
    question: How do I get weather hazards at each point along a driving route?
  - id: getWindows
    intent: Find consecutive hours that meet activity criteria
    question: When are the best hours for an outdoor activity like fishing or sailing?
  - id: getOutlookDetail
    intent: Get a storm outlook for a location
    question: What is the severe weather risk level for a point today?
  - id: getClimateOutlooks
    intent: Get climate outlooks for a location
    question: What does the Climate Prediction Center say about temperature and precipitation for a US location?
  phrasing_ops: 6
  slug: smarterweather-com-weather-api
artifact_total: 50
common:
- group: other
  href: https://artifacts.apis.io/smarterweather-com/capabilities/smarterweather-com-capability-edges.yml
  title: smarterweather-com Business Capability Map
  type: CapabilityMap
  url: capabilities/smarterweather-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/smarterweather-com/agentic-access/smarterweather-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smarterweather-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/smarterweather-com/rate-limits/smarterweather-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smarterweather-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smarterweather-com/plans/smarterweather-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smarterweather-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/smarterweather-com/rules/smarterweather-com-rules.yml
  title: ''
  type: Spectral
  url: rules/smarterweather-com-rules.yml
- group: design
  href: https://artifacts.apis.io/smarterweather-com/json-ld/smarterweather-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smarterweather-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/smarterweather-com/vocabulary/smarterweather-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smarterweather-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/smarterweather-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/smarterweather-com/data-model/smarterweather-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smarterweather-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/smarterweather-com/conventions/smarterweather-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/smarterweather-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://developers.smarterweather.com/authentication/leaked-keys/
- group: auth
  href: https://artifacts.apis.io/smarterweather-com/authentication/smarterweather-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smarterweather-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/smarterweather-com/lifecycle/smarterweather-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/smarterweather-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/smarterweather-com/lifecycle/smarterweather-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/smarterweather-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/smarterweather-com/errors/smarterweather-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smarterweather-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smarterweather-com/conformance/smarterweather-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smarterweather-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smarterweather-com/llms/smarterweather-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smarterweather-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/smarterweather-com/mcp/smarterweather-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/smarterweather-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/smarterweather-com/well-known/smarterweather-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/smarterweather-com-security.txt
- group: auth
  href: https://artifacts.apis.io/smarterweather-com/well-known/smarterweather-com-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/smarterweather-com-developers-security.txt
- group: auth
  href: https://artifacts.apis.io/smarterweather-com/well-known/smarterweather-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/smarterweather-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/smarterweather-com/well-known/smarterweather-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smarterweather-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/smarterweather-com/hosts/smarterweather-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smarterweather-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/smarterweather-com/vendors/smarterweather-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smarterweather-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/smarterweather-com/packages/smarterweather-com-packages.yml
  title: ''
  type: SDKs
  url: packages/smarterweather-com-packages.yml
- group: build
  href: https://artifacts.apis.io/smarterweather-com/packages/smarterweather-com-packages.yml
  title: ''
  type: Packages
  url: packages/smarterweather-com-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://smarterweather.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://developers.smarterweather.com/api/reference
- group: auth
  href: https://artifacts.apis.io/smarterweather-com/security/smarterweather-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/smarterweather-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/smarterweather-com/security/smarterweather-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smarterweather-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smarterweather.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.smarterweather.com/overview/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.smarterweather.com/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.smarterweather.com/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://smarterweather.com/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://smarterweather.com/app-pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.smarterweather.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smarterweather.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smarterweather.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/smarterweather-com/terms/smarterweather-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smarterweather-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smarterweather-com/privacy/smarterweather-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smarterweather-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smarterweather-com/eligibility/smarterweather-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smarterweather-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/smarterweather-com/data-license/smarterweather-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smarterweather-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://smarterweather.com/.well-known/skills/index.json
created: '2026-10-30'
description: Smarter Weather LLC provides weather data and forecasting services built on NOAA and National Weather Service observations. Their mission is to understand the impact of weather on every person and organization, delivering proactive, personalized, and trusted guidance. They turn raw weather data into clear, actionable insights through products such as a weather app, a meteorologist agent, and a developer platform offering APIs for agents. Based in Chicago, Illinois, they also publish forecast accuracy scores and operate a status page.
finops:
- has_sources: true
  method: derived
  name: smarterweather-com Finops
  primary_unit: subscription
  service_category: ''
  slug: smarterweather-com-finops
  template: false
image: https://smarterweather.com/logo.svg
json_schemas:
- name: AlertDetail
  property_count: 30
  slug: smarterweather-com-alert-detail
- name: CatalogList
  property_count: 1
  slug: smarterweather-com-catalog-list
- name: CatalogProduct
  property_count: 28
  slug: smarterweather-com-catalog-product
- name: ClimateNormals
  property_count: 4
  slug: smarterweather-com-climate-normals
- name: ClimateReportsFeatureCollection
  property_count: 2
  slug: smarterweather-com-climate-reports-feature-collection
- name: Deprecation
  property_count: 4
  slug: smarterweather-com-deprecation
- name: GeocodeResultsResponse
  property_count: 2
  slug: smarterweather-com-geocode-results-response
- name: GrowingDegreeDays
  property_count: 9
  slug: smarterweather-com-growing-degree-days
- name: Health
  property_count: 2
  slug: smarterweather-com-health
- name: Lightning
  property_count: 5
  slug: smarterweather-com-lightning
- name: MesoscaleDiscussionsFeatureCollection
  property_count: 2
  slug: smarterweather-com-mesoscale-discussions-feature-collection
- name: NexradFeaturesFeatureCollection
  property_count: 2
  slug: smarterweather-com-nexrad-features-feature-collection
- name: OutlookDetail
  property_count: 6
  slug: smarterweather-com-outlook-detail
- name: PlatformStatus
  property_count: 5
  slug: smarterweather-com-platform-status
- name: PointValue
  property_count: 9
  slug: smarterweather-com-point-value
- name: PrecipitationDiscussionsFeatureCollection
  property_count: 2
  slug: smarterweather-com-precipitation-discussions-feature-collection
- name: RecordEventsFeatureCollection
  property_count: 2
  slug: smarterweather-com-record-events-feature-collection
- name: ReverseGeocodeResponse
  property_count: 5
  slug: smarterweather-com-reverse-geocode-response
- name: RouteWeatherResponse
  property_count: 5
  slug: smarterweather-com-route-weather-response
- name: StormReportsFeatureCollection
  property_count: 2
  slug: smarterweather-com-storm-reports-feature-collection
- name: StormTracksFeatureCollection
  property_count: 2
  slug: smarterweather-com-storm-tracks-feature-collection
- name: TextProductsResponse
  property_count: 1
  slug: smarterweather-com-text-products-response
- name: TropicalFeatureCollection
  property_count: 3
  slug: smarterweather-com-tropical-feature-collection
- name: TropicalObservationsFeatureCollection
  property_count: 3
  slug: smarterweather-com-tropical-observations-feature-collection
- name: WeatherBatchRequest
  property_count: 9
  slug: smarterweather-com-weather-batch-request
- name: Weather
  property_count: 17
  slug: smarterweather-com-weather
jsonld:
- class_count: 120
  name: Smarterweather Com Context
  property_count: 481
  slug: smarterweather-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.smarterweather.com.
  name: smarterweather-com MCP Server
  slug: smarterweather-com-mcp-yml
modified: '2026-10-30'
name: smarterweather-com
nav: Providers
network: true
overview: 'smarterweather-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Agriculture API, Alerts API, Climate API, and 8 more. Tagged areas include Company, Weather, Data, Forecasting, and Climate.


  The smarterweather-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  smarterweather-com''s developer surface includes authentication, changelog, API reference, documentation, getting-started guide, support, pricing, and 37 more developer resources.'
plans:
- name: smarterweather-com Plans Pricing
  plan_count: 5
  slug: smarterweather-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 6
  name: smarterweather-com Rate Limits
  slug: smarterweather-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: smarterweather-com API Rules
  rule_count: 16
  severity_counts:
    error: 13
    hint: 0
    info: 2
    warn: 1
  slug: smarterweather-com-rules
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.65
  coverage:
    artifact_dirs: 42
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 76.8
    developer_ergonomics: 66.7
    discoverability: 85.0
    operational_transparency: 73.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/smarterweather-com/smarterweather-com-2026-11-03T143340.png
security:
- kind: authentication
  name: smarterweather-com Authentication
  slug: smarterweather-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: smarterweather-com Domain Security
  slug: smarterweather-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: smarterweather-com Vulnerability Disclosure
  slug: smarterweather-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: smarterweather-api
  slug: smarterweather-com-smarterweather-api
  url: https://artifacts.apis.io/smarterweather-com/skills/smarterweather-com-smarterweather-api.md
- name: smarterweather-mcp
  slug: smarterweather-com-smarterweather-mcp
  url: https://artifacts.apis.io/smarterweather-com/skills/smarterweather-com-smarterweather-mcp.md
- name: smarterweather-onboarding
  slug: smarterweather-com-smarterweather-onboarding
  url: https://artifacts.apis.io/smarterweather-com/skills/smarterweather-com-smarterweather-onboarding.md
slug: smarterweather-com
tags:
- Company
- Weather
- Data
- Forecasting
- Climate
website: https://smarterweather.com/
---
