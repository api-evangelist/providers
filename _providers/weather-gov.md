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
  band: agent-aware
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
    error_semantics: derived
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Weather.gov Agentic Access
  operation_count: 65
  slug: weather-gov-agentic-access
  summary_line: 65 operations
api_count: 2
apis:
- baseURL: https://api.weather.gov
  baseurl_source: declared
  conformant_ops: 2
  description: The Alerts API from Weather.gov — 8 operation(s) for alerts.
  name: Weather.gov Alerts API
  phrasing_intents:
  - id: alerts_query
    intent: List all weather alerts
    question: What weather alerts are currently in effect across the country?
  - id: alerts_active
    intent: List currently active weather alerts
    question: Which weather warnings are active right now?
  - id: alerts_active_count
    intent: Count active weather alerts
    question: How many weather alerts are currently active?
  - id: alerts_active_zone
    intent: List active alerts for a public zone or county
    question: What active weather alerts affect a particular NWS public zone?
  - id: alerts_active_area
    intent: List active alerts for a state or marine area
    question: What weather alerts are active in a given state?
  - id: alerts_active_region
    intent: List active alerts for a marine region
    question: What active alerts affect a specific marine region?
  - id: alerts_types
    intent: List alert types
    question: What alert types does weather.gov support?
  - id: alerts_single
    intent: Get a specific weather alert
    question: What does a particular weather alert say?
  phrasing_ops: 8
  slug: weather-gov-alerts-api
- baseURL: https://api.weather.gov
  baseurl_source: declared
  conformant_ops: 1
  description: The Aviation API from Weather.gov — 7 operation(s) for aviation.
  name: Weather.gov Aviation API
  phrasing_intents:
  - id: cwsu
    intent: Get a Center Weather Service Unit
    question: What does a given Center Weather Service Unit do?
  - id: cwas
    intent: List Center Weather Advisories for a CWSU
    question: What weather advisories has a Center Weather Service Unit issued?
  - id: cwa
    intent: Get one Center Weather Advisory
    question: What does a specific Center Weather Advisory say?
  - id: sigmetQuery
    intent: List SIGMET and AIRMET advisories
    question: What SIGMET and AIRMET advisories are in effect right now?
  - id: sigmetsByATSU
    intent: List SIGMET and AIRMETs for an ATSU
    question: What severe weather SIGMET and AIRMET messages are issued for an airspace control facility?
  - id: sigmetsByATSUByDate
    intent: List a day's SIGMETs and AIRMETs for an ATSU
    question: What SIGMETs and AIRMETs did a given ATS unit put out on one particular date?
  - id: sigmet
    intent: Get one SIGMET or AIRMET advisory
    question: What does a specific SIGMET or AIRMET advisory say?
  phrasing_ops: 7
  slug: weather-gov-aviation-api
- baseURL: https://api.weather.gov
  baseurl_source: declared
  conformant_ops: 1
  description: The Glossary API from Weather.gov — 1 operation(s) for glossary.
  name: Weather.gov Glossary API
  phrasing_intents:
  - id: glossary
    intent: Look up weather glossary terms
    question: What does a meteorological term like dew point or wind chill mean?
  phrasing_ops: 1
  slug: weather-gov-glossary-api
- baseURL: https://api.weather.gov
  baseurl_source: declared
  description: The Gridpoints API from Weather.gov — 4 operation(s) for gridpoints.
  name: Weather.gov Gridpoints API
  phrasing_intents:
  - id: gridpoint
    intent: Get numerical forecast data for a grid point
    question: What numerical forecast values does a 2.5km grid area report?
  - id: gridpoint_forecast
    intent: Get a textual forecast for a grid point
    question: What does the textual forecast say for a 2.5km grid area?
  - id: gridpoint_forecast_hourly
    intent: Get an hourly forecast for a grid point
    question: What will the weather be like, hour by hour, at a forecast grid point?
  - id: gridpoint_stations
    intent: List observation stations for a grid point
    question: Which weather stations can I use to verify a 2.5km grid area's forecast?
  phrasing_ops: 4
  slug: weather-gov-gridpoints-api
- baseURL: https://api.weather.gov
  baseurl_source: declared
  conformant_ops: 0
  description: The Icons API from Weather.gov — 3 operation(s) for icons.
  name: Weather.gov Icons API
  phrasing_intents:
  - id: icons
    intent: Get a weather forecast icon
    question: Can I get a weather icon for a forecast?
  - id: iconsDualCondition
    intent: Get a forecast icon
    question: Can I get a weather forecast icon for two conditions, like partly cloudy and high wind?
  - id: icons_summary
    intent: List weather icon codes and descriptions
    question: What icon codes and descriptions does the weather icon service use?
  phrasing_ops: 3
  slug: weather-gov-icons-api
- baseURL: https://api.weather.gov
  baseurl_source: declared
  description: The Offices API from Weather.gov — 8 operation(s) for offices.
  name: Weather.gov Offices API
  phrasing_intents:
  - id: office
    intent: Get a forecast office's metadata
    question: What are the details of a National Weather Service forecast office?
  - id: office_briefing
    intent: Get an office's active briefing
    question: What briefing is currently active for a forecast office?
  - id: office_briefing_download_latest
    intent: Get the latest briefing for an office
    question: What was the most recent briefing issued by a forecast office?
  - id: office_briefing_download
    intent: Get a specific briefing for an office
    question: Can I retrieve an archived briefing by its ID for a forecast office?
  - id: office_headline
    intent: Get one news headline for an office
    question: What does a specific news headline from a forecast office say?
  - id: office_headlines
    intent: List an office's news headlines
    question: What news headlines has a forecast office posted?
  - id: office_weatherstory
    intent: Get an office's active weather stories
    question: What weather stories are currently active for a forecast office?
  - id: office_weatherstory_image
    intent: Get the image for a weather story
    question: Can I download the image that accompanies a weather story?
  phrasing_ops: 8
  slug: weather-gov-offices-api
- baseURL: https://api.weather.gov
  baseurl_source: declared
  description: The Points API from Weather.gov — 3 operation(s) for points.
  name: Weather.gov Points API
  phrasing_intents:
  - id: point
    intent: Get forecast metadata for a point
    question: What forecast and observation metadata does weather.gov return for a latitude and longitude?
  - id: point_radio
    intent: Get the NOAA Weather Radio script for a point
    question: Where can I get the NOAA Weather Radio broadcast script for a location?
  - id: point_stations
    intent: List observation stations near a point
    question: Which observation stations are near a given latitude and longitude?
  phrasing_ops: 3
  slug: weather-gov-points-api
- baseURL: https://api.weather.gov
  baseurl_source: declared
  conformant_ops: 3
  description: The Products API from Weather.gov — 9 operation(s) for products.
  name: Weather.gov Products API
  phrasing_intents:
  - id: products_query
    intent: List text weather products
    question: What text products has a weather office issued in a location?
  - id: product_locations
    intent: List issuance locations for text products
    question: Which offices issue text weather products?
  - id: product_types
    intent: List text product types and codes
    question: What product codes are used for text weather products?
  - id: product
    intent: Get a text weather product
    question: How do I read the text of a specific weather product?
  - id: products_type
    intent: List text products of a type
    question: What text products are issued under a given type?
  - id: products_type_locations
    intent: List issuance locations for a product type
    question: Which issuing locations can issue text products of a given type?
  - id: location_products
    intent: List product types for an issuance location
    question: What product types does a given issuance location produce?
  - id: products_type_location
    intent: List text products from one location of a type
    question: What text products has a specific location issued for a product type?
  phrasing_ops: 9
  slug: weather-gov-products-api
- baseURL: https://api.weather.gov
  baseurl_source: declared
  conformant_ops: 0
  description: The Radar API from Weather.gov — 7 operation(s) for radar.
  name: Weather.gov Radar API
  phrasing_intents:
  - id: radar_servers
    intent: List radar servers
    question: Which radar servers are available for weather data?
  - id: radar_server
    intent: Get a radar server's metadata
    question: What metadata is available for one radar server?
  - id: radar_stations
    intent: List radar stations
    question: Which radar stations are operational?
  - id: radar_station
    intent: Get a radar station's metadata
    question: What metadata is available for one radar station?
  - id: radar_station_alarms
    intent: Get a radar station's alarms
    question: Are there any alarms on a radar station?
  - id: radar_queue
    intent: Get a radar queue's metadata
    question: What is in the radar data queue for a given LDM host?
  - id: radar_profiler
    intent: Get a radar wind profiler's metadata
    question: What wind profiler data is available for a radar station?
  phrasing_ops: 7
  slug: weather-gov-radar-api
- baseURL: https://api.weather.gov
  baseurl_source: declared
  description: The Radio API from Weather.gov — 1 operation(s) for radio.
  name: Weather.gov Radio API
  phrasing_intents:
  - id: area_radio
    intent: Get a NOAA Weather Radio broadcast script
    question: What script does a NOAA Weather Radio transmitter broadcast?
  phrasing_ops: 1
  slug: weather-gov-radio-api
- baseURL: https://api.weather.gov
  baseurl_source: declared
  conformant_ops: 0
  description: The Stations API from Weather.gov — 7 operation(s) for stations.
  name: Weather.gov Stations API
  phrasing_intents:
  - id: station_observation_list
    intent: List a weather station's observations
    question: What observations have been recorded at a weather station?
  - id: station_observation_latest
    intent: Get the latest observation from a station
    question: What is the most recent observation from a weather station?
  - id: station_observation_time
    intent: Get one observation at a specific time
    question: What did a weather station record at a given timestamp?
  - id: tafs
    intent: List a station's terminal forecasts
    question: What terminal aerodrome forecasts exist for an airport?
  - id: taf
    intent: Get one terminal forecast
    question: What does a specific terminal forecast say for an airport?
  - id: obs_stations
    intent: List weather observation stations
    question: Which weather observation stations are available?
  - id: obs_station
    intent: Get a weather station's metadata
    question: What is the name and location of a weather station?
  phrasing_ops: 7
  slug: weather-gov-stations-api
- baseURL: https://api.weather.gov
  baseurl_source: declared
  description: The Thumbnails API from Weather.gov — 1 operation(s) for thumbnails.
  name: Weather.gov Thumbnails API
  phrasing_intents:
  - id: satellite_thumbnails
    intent: Get a satellite region thumbnail
    question: Can I get a thumbnail image for a satellite region?
  phrasing_ops: 1
  slug: weather-gov-thumbnails-api
- baseURL: https://api.weather.gov
  baseurl_source: declared
  description: The Zones API from Weather.gov — 6 operation(s) for zones.
  name: Weather.gov Zones API
  phrasing_intents:
  - id: zone_list
    intent: List weather zones
    question: Which NWS forecast zones cover a given point?
  - id: zone_list_type
    intent: List zones of a given type
    question: What forecast zones exist for a particular area?
  - id: zone
    intent: Get metadata for a zone
    question: What is the name and description of a forecast zone?
  - id: zone_forecast
    intent: Get the current forecast for a zone
    question: What is the current forecast for a forecast zone?
  - id: zone_obs
    intent: Get weather observations for a zone
    question: What weather observations are available in my forecast zone?
  - id: zone_stations
    intent: List weather stations in a zone
    question: Which observation stations cover a given forecast zone?
  phrasing_ops: 6
  slug: weather-gov-zones-api
artifact_total: 371
collections:
- collection_type: open
  name: weather.gov API
  slug: open-openapi
- collection_type: open
  name: weather.gov Alerts API
  slug: open-weather-gov-alerts-api
- collection_type: open
  name: weather.gov Alerts Aviation API
  slug: open-weather-gov-aviation-api
- collection_type: open
  name: weather.gov Alerts Glossary API
  slug: open-weather-gov-glossary-api
- collection_type: open
  name: weather.gov Alerts Gridpoints API
  slug: open-weather-gov-gridpoints-api
- collection_type: open
  name: weather.gov Alerts Icons API
  slug: open-weather-gov-icons-api
- collection_type: open
  name: weather.gov Alerts Offices API
  slug: open-weather-gov-offices-api
- collection_type: open
  name: weather.gov Alerts Points API
  slug: open-weather-gov-points-api
- collection_type: open
  name: weather.gov Alerts Products API
  slug: open-weather-gov-products-api
- collection_type: open
  name: weather.gov Alerts Radar API
  slug: open-weather-gov-radar-api
- collection_type: open
  name: weather.gov Alerts Radio API
  slug: open-weather-gov-radio-api
- collection_type: open
  name: weather.gov Alerts Stations API
  slug: open-weather-gov-stations-api
- collection_type: open
  name: weather.gov Alerts Thumbnails API
  slug: open-weather-gov-thumbnails-api
- collection_type: open
  name: weather.gov Alerts Zones API
  slug: open-weather-gov-zones-api
common:
- group: design
  href: https://artifacts.apis.io/weather-gov/rules/weather-gov-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/weather-gov-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/weather-gov/rules/weather-gov-rules.yml
  title: ''
  type: Spectral
  url: rules/weather-gov-rules.yml
- group: design
  href: https://artifacts.apis.io/weather-gov/rules/weather-gov-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/weather-gov-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/weather-gov/json-ld/weather-gov-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/weather-gov-context.jsonld
- group: design
  href: https://artifacts.apis.io/weather-gov/data-model/weather-gov-data-model.yml
  title: ''
  type: DataModel
  url: data-model/weather-gov-data-model.yml
- group: design
  href: https://artifacts.apis.io/weather-gov/errors/weather-gov-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/weather-gov-problem-types.yml
- group: design
  href: https://artifacts.apis.io/weather-gov/conformance/weather-gov-conformance.yml
  title: ''
  type: Conformance
  url: conformance/weather-gov-conformance.yml
- group: other
  href: https://artifacts.apis.io/weather-gov/overlays/weather-gov-alerts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/weather-gov-alerts-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/weather-gov/hosts/weather-gov-hosts.yml
  title: ''
  type: Hosts
  url: hosts/weather-gov-hosts.yml
- group: build
  href: https://artifacts.apis.io/weather-gov/integrations/weather-gov-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/weather-gov-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/weather-gov/vendors/weather-gov-vendors.yml
  title: ''
  type: Vendors
  url: vendors/weather-gov-vendors.yml
- group: build
  href: https://artifacts.apis.io/weather-gov/packages/weather-gov-packages.yml
  title: ''
  type: SDKs
  url: packages/weather-gov-packages.yml
- group: build
  href: https://artifacts.apis.io/weather-gov/packages/weather-gov-packages.yml
  title: ''
  type: Packages
  url: packages/weather-gov-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.weather.gov/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.weather.gov/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.weather.gov/news
- group: other
  href: https://artifacts.apis.io/weather-gov/capabilities/weather-gov-capability-edges.yml
  title: Weather.gov Business Capability Map
  type: CapabilityMap
  url: capabilities/weather-gov-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/weather-gov/plans/weather-gov-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weather-gov-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/weather-gov/rate-limits/weather-gov-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/weather-gov-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/weather-gov/finops/weather-gov-finops.yml
  title: ''
  type: FinOps
  url: finops/weather-gov-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.weather.gov/news
- group: company
  title: ''
  type: Website
  url: https://www.weather.gov/
- group: agent
  href: https://artifacts.apis.io/weather-gov/agentic-access/weather-gov-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weather-gov-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/weather-gov/security/weather-gov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weather-gov-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/weather-gov/authentication/weather-gov-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weather-gov-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/noaa-nws
- group: docs
  title: ''
  type: Documentation
  url: https://www.weather.gov/documentation/services-web-api
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/weather-gov/api
- group: docs
  title: ''
  type: APIReference
  url: https://api.weather.gov/openapi.json
- group: start
  title: ''
  type: Portal
  url: https://www.weather.gov
- group: operate
  title: ''
  type: Contact
  url: https://www.weather.gov/contact
- group: other
  title: ''
  type: Glossary
  url: https://api.weather.gov/glossary
- group: design
  href: https://artifacts.apis.io/weather-gov/rules/weather-gov-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/weather-gov-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/weather-gov/vocabulary/weather-gov-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/weather-gov-vocabulary.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/weather-gov
created: '2024-07-02T00:00:00.000Z'
description: Weather.gov is the official website of the National Weather Service (NWS), operated by NOAA within the US Department of Commerce. The NWS provides weather, hydrologic, and climate forecasts and warnings for the United States, its territories, adjacent waters, and ocean areas. The Weather.gov API provides free, open access to forecasts, alerts, observations, radar data, aviation weather, and geographic zone information across all 50 states and territories.
examples:
- key_count: 19
  name: Weather.gov Alert Atom Entry Example
  slug: weather-gov-alert-atom-entry-example
- key_count: 6
  name: Weather.gov Alert Atom Feed Example
  slug: weather-gov-alert-atom-feed-example
- key_count: 0
  name: Weather.gov Alert Cap Example
  slug: weather-gov-alert-cap-example
- key_count: 0
  name: Weather.gov Alert Certainty Example
  slug: weather-gov-alert-certainty-example
- key_count: 2
  name: Weather.gov Alert Collection Example
  slug: weather-gov-alert-collection-example
- key_count: 0
  name: Weather.gov Alert Collection Geo Json Example
  slug: weather-gov-alert-collection-geo-json-example
- key_count: 0
  name: Weather.gov Alert Collection Json Ld Example
  slug: weather-gov-alert-collection-json-ld-example
- key_count: 19
  name: Weather.gov Alert Example
  slug: weather-gov-alert-example
- key_count: 0
  name: Weather.gov Alert Geo Json Example
  slug: weather-gov-alert-geo-json-example
- key_count: 0
  name: Weather.gov Alert Id Example
  slug: weather-gov-alert-id-example
- key_count: 1
  name: Weather.gov Alert Json Ld Example
  slug: weather-gov-alert-json-ld-example
- key_count: 0
  name: Weather.gov Alert Message Type Example
  slug: weather-gov-alert-message-type-example
- key_count: 0
  name: Weather.gov Alert Severity Example
  slug: weather-gov-alert-severity-example
- key_count: 0
  name: Weather.gov Alert Status Example
  slug: weather-gov-alert-status-example
- key_count: 0
  name: Weather.gov Alert Urgency Example
  slug: weather-gov-alert-urgency-example
- key_count: 2
  name: Weather.gov Alert Xml Parameter Example
  slug: weather-gov-alert-xml-parameter-example
- key_count: 0
  name: Weather.gov Area Code Example
  slug: weather-gov-area-code-example
- key_count: 9
  name: Weather.gov Astronomical Data Example
  slug: weather-gov-astronomical-data-example
- key_count: 0
  name: Weather.gov Atsu Identifier Example
  slug: weather-gov-atsu-identifier-example
- key_count: 0
  name: Weather.gov Binary File Example
  slug: weather-gov-binary-file-example
- key_count: 0
  name: Weather.gov Center Weather Advisory Collection Geo Json Example
  slug: weather-gov-center-weather-advisory-collection-geo-json-example
- key_count: 7
  name: Weather.gov Center Weather Advisory Example
  slug: weather-gov-center-weather-advisory-example
- key_count: 0
  name: Weather.gov Center Weather Advisory Geo Json Example
  slug: weather-gov-center-weather-advisory-geo-json-example
- key_count: 0
  name: Weather.gov Center Weather Service Unit Json Ld Example
  slug: weather-gov-center-weather-service-unit-json-ld-example
- key_count: 0
  name: Weather.gov Date Example
  slug: weather-gov-date-example
- key_count: 0
  name: Weather.gov Geo Json Bounding Box Example
  slug: weather-gov-geo-json-bounding-box-example
- key_count: 0
  name: Weather.gov Geo Json Coordinate Example
  slug: weather-gov-geo-json-coordinate-example
- key_count: 2
  name: Weather.gov Geo Json Feature Collection Example
  slug: weather-gov-geo-json-feature-collection-example
- key_count: 3
  name: Weather.gov Geo Json Feature Example
  slug: weather-gov-geo-json-feature-example
- key_count: 0
  name: Weather.gov Geo Json Geometry Example
  slug: weather-gov-geo-json-geometry-example
- key_count: 0
  name: Weather.gov Geo Json Line String Example
  slug: weather-gov-geo-json-line-string-example
- key_count: 0
  name: Weather.gov Geo Json Polygon Example
  slug: weather-gov-geo-json-polygon-example
- key_count: 0
  name: Weather.gov Geometry String Example
  slug: weather-gov-geometry-string-example
- key_count: 9
  name: Weather.gov Gridpoint Example
  slug: weather-gov-gridpoint-example
- key_count: 0
  name: Weather.gov Gridpoint Forecast Units Example
  slug: weather-gov-gridpoint-forecast-units-example
- key_count: 0
  name: Weather.gov Gridpoint Geo Json Example
  slug: weather-gov-gridpoint-geo-json-example
- key_count: 4
  name: Weather.gov Gridpoint Hourly Forecast Example
  slug: weather-gov-gridpoint-hourly-forecast-example
- key_count: 0
  name: Weather.gov Gridpoint Hourly Forecast Geo Json Example
  slug: weather-gov-gridpoint-hourly-forecast-geo-json-example
- key_count: 0
  name: Weather.gov Gridpoint Hourly Forecast Json Ld Example
  slug: weather-gov-gridpoint-hourly-forecast-json-ld-example
- key_count: 11
  name: Weather.gov Gridpoint Hourly Forecast Period Example
  slug: weather-gov-gridpoint-hourly-forecast-period-example
- key_count: 0
  name: Weather.gov Gridpoint Json Ld Example
  slug: weather-gov-gridpoint-json-ld-example
- key_count: 1
  name: Weather.gov Gridpoint Quantitative Value Layer Example
  slug: weather-gov-gridpoint-quantitative-value-layer-example
- key_count: 4
  name: Weather.gov Gridpoint12H Forecast Example
  slug: weather-gov-gridpoint12h-forecast-example
- key_count: 0
  name: Weather.gov Gridpoint12H Forecast Geo Json Example
  slug: weather-gov-gridpoint12h-forecast-geo-json-example
- key_count: 0
  name: Weather.gov Gridpoint12H Forecast Json Ld Example
  slug: weather-gov-gridpoint12h-forecast-json-ld-example
- key_count: 11
  name: Weather.gov Gridpoint12H Forecast Period Example
  slug: weather-gov-gridpoint12h-forecast-period-example
- key_count: 0
  name: Weather.gov Iso8601 Duration Example
  slug: weather-gov-iso8601-duration-example
- key_count: 0
  name: Weather.gov Iso8601 Interval Example
  slug: weather-gov-iso8601-interval-example
- key_count: 0
  name: Weather.gov Json Ld Context Example
  slug: weather-gov-json-ld-context-example
- key_count: 0
  name: Weather.gov Land Region Code Example
  slug: weather-gov-land-region-code-example
- key_count: 0
  name: Weather.gov Marine Area Code Example
  slug: weather-gov-marine-area-code-example
- key_count: 0
  name: Weather.gov Marine Region Code Example
  slug: weather-gov-marine-region-code-example
- key_count: 5
  name: Weather.gov Metar Phenomenon Example
  slug: weather-gov-metar-phenomenon-example
- key_count: 0
  name: Weather.gov Metar Sky Coverage Example
  slug: weather-gov-metar-sky-coverage-example
- key_count: 0
  name: Weather.gov Nws Center Weather Service Unit Id Example
  slug: weather-gov-nws-center-weather-service-unit-id-example
- key_count: 8
  name: Weather.gov Nws Connect Document Metadata Example
  slug: weather-gov-nws-connect-document-metadata-example
- key_count: 0
  name: Weather.gov Nws Forecast Office Id Example
  slug: weather-gov-nws-forecast-office-id-example
- key_count: 0
  name: Weather.gov Nws National Hq Id Example
  slug: weather-gov-nws-national-hq-id-example
- key_count: 0
  name: Weather.gov Nws Office Id Example
  slug: weather-gov-nws-office-id-example
- key_count: 0
  name: Weather.gov Nws Regional Hq Id Example
  slug: weather-gov-nws-regional-hq-id-example
- key_count: 0
  name: Weather.gov Nws Zone Id Example
  slug: weather-gov-nws-zone-id-example
- key_count: 0
  name: Weather.gov Nws Zone Type Example
  slug: weather-gov-nws-zone-type-example
- key_count: 0
  name: Weather.gov Observation Collection Geo Json Example
  slug: weather-gov-observation-collection-geo-json-example
- key_count: 1
  name: Weather.gov Observation Collection Json Ld Example
  slug: weather-gov-observation-collection-json-ld-example
- key_count: 9
  name: Weather.gov Observation Example
  slug: weather-gov-observation-example
- key_count: 0
  name: Weather.gov Observation Geo Json Example
  slug: weather-gov-observation-geo-json-example
- key_count: 0
  name: Weather.gov Observation Json Ld Example
  slug: weather-gov-observation-json-ld-example
- key_count: 0
  name: Weather.gov Observation Station Collection Geo Json Example
  slug: weather-gov-observation-station-collection-geo-json-example
- key_count: 2
  name: Weather.gov Observation Station Collection Json Ld Example
  slug: weather-gov-observation-station-collection-json-ld-example
- key_count: 10
  name: Weather.gov Observation Station Example
  slug: weather-gov-observation-station-example
- key_count: 0
  name: Weather.gov Observation Station Geo Json Example
  slug: weather-gov-observation-station-geo-json-example
- key_count: 0
  name: Weather.gov Observation Station Json Ld Example
  slug: weather-gov-observation-station-json-ld-example
- key_count: 0
  name: Weather.gov Office Briefing Example
  slug: weather-gov-office-briefing-example
- key_count: 15
  name: Weather.gov Office Example
  slug: weather-gov-office-example
- key_count: 1
  name: Weather.gov Office Headline Collection Example
  slug: weather-gov-office-headline-collection-example
- key_count: 9
  name: Weather.gov Office Headline Example
  slug: weather-gov-office-headline-example
- key_count: 0
  name: Weather.gov Office Weather Story Collection Example
  slug: weather-gov-office-weather-story-collection-example
- key_count: 0
  name: Weather.gov Office Weather Story Example
  slug: weather-gov-office-weather-story-example
- key_count: 1
  name: Weather.gov Pagination Info Example
  slug: weather-gov-pagination-info-example
- key_count: 16
  name: Weather.gov Point Example
  slug: weather-gov-point-example
- key_count: 0
  name: Weather.gov Point Geo Json Example
  slug: weather-gov-point-geo-json-example
- key_count: 0
  name: Weather.gov Point Json Ld Example
  slug: weather-gov-point-json-ld-example
- key_count: 0
  name: Weather.gov Point String Example
  slug: weather-gov-point-string-example
- key_count: 3
  name: Weather.gov Quantitative Value Example
  slug: weather-gov-quantitative-value-example
- key_count: 0
  name: Weather.gov Region Code Example
  slug: weather-gov-region-code-example
- key_count: 2
  name: Weather.gov Relative Location Example
  slug: weather-gov-relative-location-example
- key_count: 0
  name: Weather.gov Relative Location Geo Json Example
  slug: weather-gov-relative-location-geo-json-example
- key_count: 0
  name: Weather.gov Relative Location Json Ld Example
  slug: weather-gov-relative-location-json-ld-example
- key_count: 0
  name: Weather.gov Sigmet Collection Geo Json Example
  slug: weather-gov-sigmet-collection-geo-json-example
- key_count: 4
  name: Weather.gov Sigmet Example
  slug: weather-gov-sigmet-example
- key_count: 0
  name: Weather.gov Sigmet Geo Json Example
  slug: weather-gov-sigmet-geo-json-example
- key_count: 0
  name: Weather.gov Sigmet Sequence Number Example
  slug: weather-gov-sigmet-sequence-number-example
- key_count: 0
  name: Weather.gov State Territory Code Example
  slug: weather-gov-state-territory-code-example
- key_count: 1
  name: Weather.gov Text Product Collection Example
  slug: weather-gov-text-product-collection-example
- key_count: 8
  name: Weather.gov Text Product Example
  slug: weather-gov-text-product-example
- key_count: 1
  name: Weather.gov Text Product Location Collection Example
  slug: weather-gov-text-product-location-collection-example
- key_count: 1
  name: Weather.gov Text Product Type Collection Example
  slug: weather-gov-text-product-type-collection-example
- key_count: 0
  name: Weather.gov Time Example
  slug: weather-gov-time-example
- key_count: 0
  name: Weather.gov Unit Of Measure Example
  slug: weather-gov-unit-of-measure-example
- key_count: 0
  name: Weather.gov Zone Collection Geo Json Example
  slug: weather-gov-zone-collection-geo-json-example
- key_count: 1
  name: Weather.gov Zone Collection Json Ld Example
  slug: weather-gov-zone-collection-json-ld-example
- key_count: 12
  name: Weather.gov Zone Example
  slug: weather-gov-zone-example
- key_count: 3
  name: Weather.gov Zone Forecast Example
  slug: weather-gov-zone-forecast-example
- key_count: 0
  name: Weather.gov Zone Forecast Geo Json Example
  slug: weather-gov-zone-forecast-geo-json-example
- key_count: 0
  name: Weather.gov Zone Forecast Json Ld Example
  slug: weather-gov-zone-forecast-json-ld-example
- key_count: 0
  name: Weather.gov Zone Geo Json Example
  slug: weather-gov-zone-geo-json-example
- key_count: 0
  name: Weather.gov Zone Json Ld Example
  slug: weather-gov-zone-json-ld-example
features:
- description: No API key required (only a User-Agent header); completely free for any use.
  name: Free and Open
- description: 12-hour and hourly forecasts for 2.5km grid cells across the US.
  name: Forecast Gridpoints
- description: Live weather alerts and warnings including active counts by area, zone, and region.
  name: Real-Time Alerts
- description: Latest and historical observations from thousands of weather stations across the US.
  name: Observation Data
- description: Radar station metadata, alarms, queues, and wind profiler data.
  name: Radar Data
- description: SIGMETs, AIRMETs, Center Weather Advisories, and Terminal Aerodrome Forecasts for pilots.
  name: Aviation Weather
- description: All responses return GeoJSON or JSON-LD by default, suitable for mapping and linked data.
  name: GeoJSON Responses
- description: Supports GeoJSON, JSON-LD, DWML, OXML, CAP, and ATOM formats.
  name: Multiple Output Formats
finops:
- has_sources: false
  method: generated
  name: Weather.gov Finops
  primary_unit: request
  service_category: API
  slug: weather-gov-finops
  template: true
image: https://kinlane-productions2.s3.amazonaws.com/apis-json-icons/api-web-service.png
json_schemas:
- name: AlertAtomEntry
  property_count: 19
  slug: weather-gov-alert-atom-entry
- name: AlertAtomFeed
  property_count: 6
  slug: weather-gov-alert-atom-feed
- name: AlertCap
  property_count: 0
  slug: weather-gov-alert-cap
- name: AlertCertainty
  property_count: 0
  slug: weather-gov-alert-certainty
- name: AlertCollectionGeoJson
  property_count: 1
  slug: weather-gov-alert-collection-geo-json
- name: AlertCollectionJsonLd
  property_count: 2
  slug: weather-gov-alert-collection-json-ld
- name: AlertCollection
  property_count: 3
  slug: weather-gov-alert-collection
- name: AlertGeoJson
  property_count: 1
  slug: weather-gov-alert-geo-json
- name: AlertId
  property_count: 0
  slug: weather-gov-alert-id
- name: AlertJsonLd
  property_count: 1
  slug: weather-gov-alert-json-ld
- name: AlertMessageType
  property_count: 0
  slug: weather-gov-alert-message-type
- name: Alert
  property_count: 30
  slug: weather-gov-alert
- name: AlertSeverity
  property_count: 0
  slug: weather-gov-alert-severity
- name: AlertStatus
  property_count: 0
  slug: weather-gov-alert-status
- name: AlertUrgency
  property_count: 0
  slug: weather-gov-alert-urgency
- name: AlertXMLParameter
  property_count: 2
  slug: weather-gov-alert-xml-parameter
- name: AreaCode
  property_count: 0
  slug: weather-gov-area-code
- name: AstronomicalData
  property_count: 9
  slug: weather-gov-astronomical-data
- name: ATSUIdentifier
  property_count: 0
  slug: weather-gov-atsu-identifier
- name: BinaryFile
  property_count: 0
  slug: weather-gov-binary-file
- name: CenterWeatherAdvisoryCollectionGeoJson
  property_count: 1
  slug: weather-gov-center-weather-advisory-collection-geo-json
- name: CenterWeatherAdvisoryGeoJson
  property_count: 1
  slug: weather-gov-center-weather-advisory-geo-json
- name: CenterWeatherAdvisory
  property_count: 8
  slug: weather-gov-center-weather-advisory
- name: CenterWeatherServiceUnitJsonLd
  property_count: 0
  slug: weather-gov-center-weather-service-unit-json-ld
- name: Date
  property_count: 0
  slug: weather-gov-date
- name: GeoJsonBoundingBox
  property_count: 0
  slug: weather-gov-geo-json-bounding-box
- name: GeoJsonCoordinate
  property_count: 0
  slug: weather-gov-geo-json-coordinate
- name: GeoJsonFeatureCollection
  property_count: 3
  slug: weather-gov-geo-json-feature-collection
- name: GeoJsonFeature
  property_count: 5
  slug: weather-gov-geo-json-feature
- name: GeoJsonGeometry
  property_count: 0
  slug: weather-gov-geo-json-geometry
- name: GeoJsonLineString
  property_count: 0
  slug: weather-gov-geo-json-line-string
- name: GeoJsonPolygon
  property_count: 0
  slug: weather-gov-geo-json-polygon
- name: GeometryString
  property_count: 0
  slug: weather-gov-geometry-string
- name: GridpointForecastUnits
  property_count: 0
  slug: weather-gov-gridpoint-forecast-units
- name: GridpointGeoJson
  property_count: 1
  slug: weather-gov-gridpoint-geo-json
- name: GridpointHourlyForecastGeoJson
  property_count: 1
  slug: weather-gov-gridpoint-hourly-forecast-geo-json
- name: GridpointHourlyForecastJsonLd
  property_count: 2
  slug: weather-gov-gridpoint-hourly-forecast-json-ld
- name: GridpointHourlyForecastPeriod
  property_count: 17
  slug: weather-gov-gridpoint-hourly-forecast-period
- name: GridpointHourlyForecast
  property_count: 9
  slug: weather-gov-gridpoint-hourly-forecast
- name: GridpointJsonLd
  property_count: 0
  slug: weather-gov-gridpoint-json-ld
- name: GridpointQuantitativeValueLayer
  property_count: 2
  slug: weather-gov-gridpoint-quantitative-value-layer
- name: Gridpoint
  property_count: 13
  slug: weather-gov-gridpoint
- name: Gridpoint12hForecastGeoJson
  property_count: 1
  slug: weather-gov-gridpoint12h-forecast-geo-json
- name: Gridpoint12hForecastJsonLd
  property_count: 2
  slug: weather-gov-gridpoint12h-forecast-json-ld
- name: Gridpoint12hForecastPeriod
  property_count: 15
  slug: weather-gov-gridpoint12h-forecast-period
- name: Gridpoint12hForecast
  property_count: 9
  slug: weather-gov-gridpoint12h-forecast
- name: ISO8601Duration
  property_count: 0
  slug: weather-gov-iso8601-duration
- name: ISO8601Interval
  property_count: 0
  slug: weather-gov-iso8601-interval
- name: JsonLdContext
  property_count: 0
  slug: weather-gov-json-ld-context
- name: LandRegionCode
  property_count: 0
  slug: weather-gov-land-region-code
- name: MarineAreaCode
  property_count: 0
  slug: weather-gov-marine-area-code
- name: MarineRegionCode
  property_count: 0
  slug: weather-gov-marine-region-code
- name: MetarPhenomenon
  property_count: 5
  slug: weather-gov-metar-phenomenon
- name: MetarSkyCoverage
  property_count: 0
  slug: weather-gov-metar-sky-coverage
- name: NWSCenterWeatherServiceUnitId
  property_count: 0
  slug: weather-gov-nws-center-weather-service-unit-id
- name: NWSConnectDocumentMetadata
  property_count: 8
  slug: weather-gov-nws-connect-document-metadata
- name: NWSForecastOfficeId
  property_count: 0
  slug: weather-gov-nws-forecast-office-id
- name: NWSNationalHQId
  property_count: 0
  slug: weather-gov-nws-national-hq-id
- name: NWSOfficeId
  property_count: 0
  slug: weather-gov-nws-office-id
- name: NWSRegionalHQId
  property_count: 0
  slug: weather-gov-nws-regional-hq-id
- name: NWSZoneID
  property_count: 0
  slug: weather-gov-nws-zone-id
- name: NWSZoneType
  property_count: 0
  slug: weather-gov-nws-zone-type
- name: ObservationCollectionGeoJson
  property_count: 2
  slug: weather-gov-observation-collection-geo-json
- name: ObservationCollectionJsonLd
  property_count: 3
  slug: weather-gov-observation-collection-json-ld
- name: ObservationGeoJson
  property_count: 1
  slug: weather-gov-observation-geo-json
- name: ObservationJsonLd
  property_count: 0
  slug: weather-gov-observation-json-ld
- name: Observation
  property_count: 30
  slug: weather-gov-observation
- name: ObservationStationCollectionGeoJson
  property_count: 3
  slug: weather-gov-observation-station-collection-geo-json
- name: ObservationStationCollectionJsonLd
  property_count: 4
  slug: weather-gov-observation-station-collection-json-ld
- name: ObservationStationGeoJson
  property_count: 1
  slug: weather-gov-observation-station-geo-json
- name: ObservationStationJsonLd
  property_count: 2
  slug: weather-gov-observation-station-json-ld
- name: ObservationStation
  property_count: 15
  slug: weather-gov-observation-station
- name: OfficeBriefing
  property_count: 0
  slug: weather-gov-office-briefing
- name: OfficeHeadlineCollection
  property_count: 2
  slug: weather-gov-office-headline-collection
- name: OfficeHeadline
  property_count: 11
  slug: weather-gov-office-headline
- name: Office
  property_count: 16
  slug: weather-gov-office
- name: OfficeWeatherStoryCollection
  property_count: 0
  slug: weather-gov-office-weather-story-collection
- name: OfficeWeatherStory
  property_count: 2
  slug: weather-gov-office-weather-story
- name: PaginationInfo
  property_count: 1
  slug: weather-gov-pagination-info
- name: PointGeoJson
  property_count: 1
  slug: weather-gov-point-geo-json
- name: PointJsonLd
  property_count: 2
  slug: weather-gov-point-json-ld
- name: Point
  property_count: 22
  slug: weather-gov-point
- name: PointString
  property_count: 0
  slug: weather-gov-point-string
- name: QuantitativeValue
  property_count: 5
  slug: weather-gov-quantitative-value
- name: RegionCode
  property_count: 0
  slug: weather-gov-region-code
- name: RelativeLocationGeoJson
  property_count: 1
  slug: weather-gov-relative-location-geo-json
- name: RelativeLocationJsonLd
  property_count: 1
  slug: weather-gov-relative-location-json-ld
- name: RelativeLocation
  property_count: 4
  slug: weather-gov-relative-location
- name: SigmetCollectionGeoJson
  property_count: 1
  slug: weather-gov-sigmet-collection-geo-json
- name: SigmetGeoJson
  property_count: 1
  slug: weather-gov-sigmet-geo-json
- name: Sigmet
  property_count: 8
  slug: weather-gov-sigmet
- name: SigmetSequenceNumber
  property_count: 0
  slug: weather-gov-sigmet-sequence-number
- name: StateTerritoryCode
  property_count: 0
  slug: weather-gov-state-territory-code
- name: TextProductCollection
  property_count: 2
  slug: weather-gov-text-product-collection
- name: TextProductLocationCollection
  property_count: 2
  slug: weather-gov-text-product-location-collection
- name: TextProduct
  property_count: 9
  slug: weather-gov-text-product
- name: TextProductTypeCollection
  property_count: 2
  slug: weather-gov-text-product-type-collection
- name: Time
  property_count: 0
  slug: weather-gov-time
- name: UnitOfMeasure
  property_count: 0
  slug: weather-gov-unit-of-measure
- name: ZoneCollectionGeoJson
  property_count: 1
  slug: weather-gov-zone-collection-geo-json
- name: ZoneCollectionJsonLd
  property_count: 2
  slug: weather-gov-zone-collection-json-ld
- name: ZoneForecastGeoJson
  property_count: 1
  slug: weather-gov-zone-forecast-geo-json
- name: ZoneForecastJsonLd
  property_count: 0
  slug: weather-gov-zone-forecast-json-ld
- name: ZoneForecast
  property_count: 5
  slug: weather-gov-zone-forecast
- name: ZoneGeoJson
  property_count: 1
  slug: weather-gov-zone-geo-json
- name: ZoneJsonLd
  property_count: 0
  slug: weather-gov-zone-json-ld
- name: Zone
  property_count: 18
  slug: weather-gov-zone
json_structures:
- name: Weather.gov Alert Atom Entry Structure
  property_count: 19
  slug: weather-gov-alert-atom-entry-structure
- name: Weather.gov Alert Atom Feed Structure
  property_count: 6
  slug: weather-gov-alert-atom-feed-structure
- name: Weather.gov Alert Cap Structure
  property_count: 0
  slug: weather-gov-alert-cap-structure
- name: Weather.gov Alert Certainty Structure
  property_count: 0
  slug: weather-gov-alert-certainty-structure
- name: Weather.gov Alert Collection Geo Json Structure
  property_count: 0
  slug: weather-gov-alert-collection-geo-json-structure
- name: Weather.gov Alert Collection Json Ld Structure
  property_count: 0
  slug: weather-gov-alert-collection-json-ld-structure
- name: Weather.gov Alert Collection Structure
  property_count: 3
  slug: weather-gov-alert-collection-structure
- name: Weather.gov Alert Geo Json Structure
  property_count: 0
  slug: weather-gov-alert-geo-json-structure
- name: Weather.gov Alert Id Structure
  property_count: 0
  slug: weather-gov-alert-id-structure
- name: Weather.gov Alert Json Ld Structure
  property_count: 1
  slug: weather-gov-alert-json-ld-structure
- name: Weather.gov Alert Message Type Structure
  property_count: 0
  slug: weather-gov-alert-message-type-structure
- name: Weather.gov Alert Severity Structure
  property_count: 0
  slug: weather-gov-alert-severity-structure
- name: Weather.gov Alert Status Structure
  property_count: 0
  slug: weather-gov-alert-status-structure
- name: Weather.gov Alert Structure
  property_count: 30
  slug: weather-gov-alert-structure
- name: Weather.gov Alert Urgency Structure
  property_count: 0
  slug: weather-gov-alert-urgency-structure
- name: Weather.gov Alert Xml Parameter Structure
  property_count: 2
  slug: weather-gov-alert-xml-parameter-structure
- name: Weather.gov Area Code Structure
  property_count: 0
  slug: weather-gov-area-code-structure
- name: Weather.gov Astronomical Data Structure
  property_count: 9
  slug: weather-gov-astronomical-data-structure
- name: Weather.gov Atsu Identifier Structure
  property_count: 0
  slug: weather-gov-atsu-identifier-structure
- name: Weather.gov Binary File Structure
  property_count: 0
  slug: weather-gov-binary-file-structure
- name: Weather.gov Center Weather Advisory Collection Geo Json Structure
  property_count: 0
  slug: weather-gov-center-weather-advisory-collection-geo-json-structure
- name: Weather.gov Center Weather Advisory Geo Json Structure
  property_count: 0
  slug: weather-gov-center-weather-advisory-geo-json-structure
- name: Weather.gov Center Weather Advisory Structure
  property_count: 8
  slug: weather-gov-center-weather-advisory-structure
- name: Weather.gov Center Weather Service Unit Json Ld Structure
  property_count: 0
  slug: weather-gov-center-weather-service-unit-json-ld-structure
- name: Weather.gov Date Structure
  property_count: 0
  slug: weather-gov-date-structure
- name: Weather.gov Geo Json Bounding Box Structure
  property_count: 0
  slug: weather-gov-geo-json-bounding-box-structure
- name: Weather.gov Geo Json Coordinate Structure
  property_count: 0
  slug: weather-gov-geo-json-coordinate-structure
- name: Weather.gov Geo Json Feature Collection Structure
  property_count: 3
  slug: weather-gov-geo-json-feature-collection-structure
- name: Weather.gov Geo Json Feature Structure
  property_count: 5
  slug: weather-gov-geo-json-feature-structure
- name: Weather.gov Geo Json Geometry Structure
  property_count: 0
  slug: weather-gov-geo-json-geometry-structure
- name: Weather.gov Geo Json Line String Structure
  property_count: 0
  slug: weather-gov-geo-json-line-string-structure
- name: Weather.gov Geo Json Polygon Structure
  property_count: 0
  slug: weather-gov-geo-json-polygon-structure
- name: Weather.gov Geometry String Structure
  property_count: 0
  slug: weather-gov-geometry-string-structure
- name: Weather.gov Gridpoint Forecast Units Structure
  property_count: 0
  slug: weather-gov-gridpoint-forecast-units-structure
- name: Weather.gov Gridpoint Geo Json Structure
  property_count: 0
  slug: weather-gov-gridpoint-geo-json-structure
- name: Weather.gov Gridpoint Hourly Forecast Geo Json Structure
  property_count: 0
  slug: weather-gov-gridpoint-hourly-forecast-geo-json-structure
- name: Weather.gov Gridpoint Hourly Forecast Json Ld Structure
  property_count: 0
  slug: weather-gov-gridpoint-hourly-forecast-json-ld-structure
- name: Weather.gov Gridpoint Hourly Forecast Period Structure
  property_count: 17
  slug: weather-gov-gridpoint-hourly-forecast-period-structure
- name: Weather.gov Gridpoint Hourly Forecast Structure
  property_count: 9
  slug: weather-gov-gridpoint-hourly-forecast-structure
- name: Weather.gov Gridpoint Json Ld Structure
  property_count: 0
  slug: weather-gov-gridpoint-json-ld-structure
- name: Weather.gov Gridpoint Quantitative Value Layer Structure
  property_count: 2
  slug: weather-gov-gridpoint-quantitative-value-layer-structure
- name: Weather.gov Gridpoint Structure
  property_count: 13
  slug: weather-gov-gridpoint-structure
- name: Weather.gov Gridpoint12H Forecast Geo Json Structure
  property_count: 0
  slug: weather-gov-gridpoint12h-forecast-geo-json-structure
- name: Weather.gov Gridpoint12H Forecast Json Ld Structure
  property_count: 0
  slug: weather-gov-gridpoint12h-forecast-json-ld-structure
- name: Weather.gov Gridpoint12H Forecast Period Structure
  property_count: 15
  slug: weather-gov-gridpoint12h-forecast-period-structure
- name: Weather.gov Gridpoint12H Forecast Structure
  property_count: 9
  slug: weather-gov-gridpoint12h-forecast-structure
- name: Weather.gov Iso8601 Duration Structure
  property_count: 0
  slug: weather-gov-iso8601-duration-structure
- name: Weather.gov Iso8601 Interval Structure
  property_count: 0
  slug: weather-gov-iso8601-interval-structure
- name: Weather.gov Json Ld Context Structure
  property_count: 0
  slug: weather-gov-json-ld-context-structure
- name: Weather.gov Land Region Code Structure
  property_count: 0
  slug: weather-gov-land-region-code-structure
- name: Weather.gov Marine Area Code Structure
  property_count: 0
  slug: weather-gov-marine-area-code-structure
- name: Weather.gov Marine Region Code Structure
  property_count: 0
  slug: weather-gov-marine-region-code-structure
- name: Weather.gov Metar Phenomenon Structure
  property_count: 5
  slug: weather-gov-metar-phenomenon-structure
- name: Weather.gov Metar Sky Coverage Structure
  property_count: 0
  slug: weather-gov-metar-sky-coverage-structure
- name: Weather.gov Nws Center Weather Service Unit Id Structure
  property_count: 0
  slug: weather-gov-nws-center-weather-service-unit-id-structure
- name: Weather.gov Nws Connect Document Metadata Structure
  property_count: 8
  slug: weather-gov-nws-connect-document-metadata-structure
- name: Weather.gov Nws Forecast Office Id Structure
  property_count: 0
  slug: weather-gov-nws-forecast-office-id-structure
- name: Weather.gov Nws National Hq Id Structure
  property_count: 0
  slug: weather-gov-nws-national-hq-id-structure
- name: Weather.gov Nws Office Id Structure
  property_count: 0
  slug: weather-gov-nws-office-id-structure
- name: Weather.gov Nws Regional Hq Id Structure
  property_count: 0
  slug: weather-gov-nws-regional-hq-id-structure
- name: Weather.gov Nws Zone Id Structure
  property_count: 0
  slug: weather-gov-nws-zone-id-structure
- name: Weather.gov Nws Zone Type Structure
  property_count: 0
  slug: weather-gov-nws-zone-type-structure
- name: Weather.gov Observation Collection Geo Json Structure
  property_count: 0
  slug: weather-gov-observation-collection-geo-json-structure
- name: Weather.gov Observation Collection Json Ld Structure
  property_count: 3
  slug: weather-gov-observation-collection-json-ld-structure
- name: Weather.gov Observation Geo Json Structure
  property_count: 0
  slug: weather-gov-observation-geo-json-structure
- name: Weather.gov Observation Json Ld Structure
  property_count: 0
  slug: weather-gov-observation-json-ld-structure
- name: Weather.gov Observation Station Collection Geo Json Structure
  property_count: 0
  slug: weather-gov-observation-station-collection-geo-json-structure
- name: Weather.gov Observation Station Collection Json Ld Structure
  property_count: 4
  slug: weather-gov-observation-station-collection-json-ld-structure
- name: Weather.gov Observation Station Geo Json Structure
  property_count: 0
  slug: weather-gov-observation-station-geo-json-structure
- name: Weather.gov Observation Station Json Ld Structure
  property_count: 0
  slug: weather-gov-observation-station-json-ld-structure
- name: Weather.gov Observation Station Structure
  property_count: 15
  slug: weather-gov-observation-station-structure
- name: Weather.gov Observation Structure
  property_count: 30
  slug: weather-gov-observation-structure
- name: Weather.gov Office Briefing Structure
  property_count: 0
  slug: weather-gov-office-briefing-structure
- name: Weather.gov Office Headline Collection Structure
  property_count: 2
  slug: weather-gov-office-headline-collection-structure
- name: Weather.gov Office Headline Structure
  property_count: 11
  slug: weather-gov-office-headline-structure
- name: Weather.gov Office Structure
  property_count: 16
  slug: weather-gov-office-structure
- name: Weather.gov Office Weather Story Collection Structure
  property_count: 0
  slug: weather-gov-office-weather-story-collection-structure
- name: Weather.gov Office Weather Story Structure
  property_count: 0
  slug: weather-gov-office-weather-story-structure
- name: Weather.gov Pagination Info Structure
  property_count: 1
  slug: weather-gov-pagination-info-structure
- name: Weather.gov Point Geo Json Structure
  property_count: 0
  slug: weather-gov-point-geo-json-structure
- name: Weather.gov Point Json Ld Structure
  property_count: 0
  slug: weather-gov-point-json-ld-structure
- name: Weather.gov Point String Structure
  property_count: 0
  slug: weather-gov-point-string-structure
- name: Weather.gov Point Structure
  property_count: 22
  slug: weather-gov-point-structure
- name: Weather.gov Quantitative Value Structure
  property_count: 5
  slug: weather-gov-quantitative-value-structure
- name: Weather.gov Region Code Structure
  property_count: 0
  slug: weather-gov-region-code-structure
- name: Weather.gov Relative Location Geo Json Structure
  property_count: 0
  slug: weather-gov-relative-location-geo-json-structure
- name: Weather.gov Relative Location Json Ld Structure
  property_count: 0
  slug: weather-gov-relative-location-json-ld-structure
- name: Weather.gov Relative Location Structure
  property_count: 4
  slug: weather-gov-relative-location-structure
- name: Weather.gov Sigmet Collection Geo Json Structure
  property_count: 0
  slug: weather-gov-sigmet-collection-geo-json-structure
- name: Weather.gov Sigmet Geo Json Structure
  property_count: 0
  slug: weather-gov-sigmet-geo-json-structure
- name: Weather.gov Sigmet Sequence Number Structure
  property_count: 0
  slug: weather-gov-sigmet-sequence-number-structure
- name: Weather.gov Sigmet Structure
  property_count: 8
  slug: weather-gov-sigmet-structure
- name: Weather.gov State Territory Code Structure
  property_count: 0
  slug: weather-gov-state-territory-code-structure
- name: Weather.gov Text Product Collection Structure
  property_count: 2
  slug: weather-gov-text-product-collection-structure
- name: Weather.gov Text Product Location Collection Structure
  property_count: 2
  slug: weather-gov-text-product-location-collection-structure
- name: Weather.gov Text Product Structure
  property_count: 9
  slug: weather-gov-text-product-structure
- name: Weather.gov Text Product Type Collection Structure
  property_count: 2
  slug: weather-gov-text-product-type-collection-structure
- name: Weather.gov Time Structure
  property_count: 0
  slug: weather-gov-time-structure
- name: Weather.gov Unit Of Measure Structure
  property_count: 0
  slug: weather-gov-unit-of-measure-structure
- name: Weather.gov Zone Collection Geo Json Structure
  property_count: 0
  slug: weather-gov-zone-collection-geo-json-structure
- name: Weather.gov Zone Collection Json Ld Structure
  property_count: 2
  slug: weather-gov-zone-collection-json-ld-structure
- name: Weather.gov Zone Forecast Geo Json Structure
  property_count: 0
  slug: weather-gov-zone-forecast-geo-json-structure
- name: Weather.gov Zone Forecast Json Ld Structure
  property_count: 0
  slug: weather-gov-zone-forecast-json-ld-structure
- name: Weather.gov Zone Forecast Structure
  property_count: 5
  slug: weather-gov-zone-forecast-structure
- name: Weather.gov Zone Geo Json Structure
  property_count: 0
  slug: weather-gov-zone-geo-json-structure
- name: Weather.gov Zone Json Ld Structure
  property_count: 0
  slug: weather-gov-zone-json-ld-structure
- name: Weather.gov Zone Structure
  property_count: 18
  slug: weather-gov-zone-structure
jsonld:
- class_count: 42
  name: Weather Gov Context
  property_count: 181
  slug: weather-gov-context
layout: provider
modified: '2026-10-06'
name: Weather.gov
nav: Providers
network: true
overview: 'Weather.gov publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Alerts API, Aviation API, Glossary API, and 10 more. Tagged areas include Weather, Government, United States, Forecasting, and Alerts.


  The Weather.gov catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Weather.gov''s developer surface includes support, engineering blog, authentication, documentation, API reference, developer portal, and 29 more developer resources.'
plans:
- name: Weather.gov Plans Pricing
  plan_count: 3
  slug: weather-gov-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: Weather.gov Rate Limits
  slug: weather-gov-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Weather.gov — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: weather-gov-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Weather.gov API Rules
  rule_count: 50
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 9
  slug: weather-gov-rules
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Weather.gov API Rules
  rule_count: 29
  severity_counts:
    error: 8
    hint: 0
    info: 5
    warn: 16
  slug: weather-gov-spectral-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 13.3
      score: 16.7
      weight: 0.15
    base: 44.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.16
  coverage:
    artifact_dirs: 34
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 77.1
    developer_ergonomics: 51.2
    discoverability: 67.9
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/weather-gov/weather-gov-2026-06-20T201308.png
security:
- kind: authentication
  name: Weather.gov Authentication
  slug: weather-gov-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Weather.gov Domain Security
  slug: weather-gov-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: weather-gov
tags:
- Weather
- Government
- United States
- Forecasting
- Alerts
- Open Data
- Federal Government
- Public APIs
use_cases:
- description: Monitor active weather alerts and warnings for emergency response and public safety decisions.
  name: Emergency Management
- description: Integrate NWS weather data into mobile apps, websites, and IoT devices.
  name: Application Development
- description: Access SIGMETs, AIRMETs, and TAFs for flight planning and aviation safety.
  name: Aviation Planning
- description: Use zone forecasts and observation data for crop management and agricultural planning.
  name: Agricultural Monitoring
- description: Access historical observation data and forecast products for climate research and educational purposes.
  name: Research and Education
website: https://www.weather.gov/
---
