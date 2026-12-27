---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NOAA — National Oceanic and Atmospheric Administration Agentic Access
  operation_count: 106
  slug: noaa-gov-agentic-access
  summary_line: 106 operations
api_count: 2
apis:
- description: SWPC publishes solar wind, geomagnetic, X-ray flux, aurora forecast, radiation storm, and coronal mass ejection products through a static-file data service organised by format. JSON, text, and image f
  name: Space Weather Prediction Center (SWPC) Data Service
  slug: swpc-data-service
- description: The National Centers for Environmental Information (NCEI) Access Data Service is the modern, token-free replacement for the legacy CDO web service. It exposes daily summaries (GHCND), hourly summaries
  name: NCEI Access Data Service (v1)
  slug: ncei-access-data-service
- description: The legacy Climate Data Online v2 REST API exposes datasets, datatypes, stations, locations, data categories, and observation records. Requires a free token from ncei.noaa.gov/cdo-web/token in the `to
  name: NCEI Climate Data Online (CDO) v2 API
  slug: ncei-cdo-v2-api
- description: ERDDAP (Environmental Research Division Data Access Program) is a NOAA-funded, open-source server that unifies access to gridded (`griddap`) and tabular (`tabledap`) scientific datasets across OPeNDAP
  name: NOAA CoastWatch ERDDAP Server
  slug: erddap-coastwatch
- description: NODD is NOAA's bulk-data dissemination program, providing free, low-latency public access to tens of terabytes per day of forecast model output, satellite imagery, radar, and observation archives thro
  name: NOAA Open Data Dissemination (NODD)
  slug: nodd-open-data
- description: The Fisheries One Stop Shop (FOSS) Operational Data Store, hosted on Oracle REST Data Services (ORDS), exposes US commercial fisheries landings, foreign trade, fishing gear, and species reference data
  name: NOAA Fisheries One Stop Shop (FOSS) ODS / ORDS
  slug: foss-landings-api
- description: InPort is the authoritative metadata repository for NOAA Fisheries and the National Ocean Service and the NOAA-wide platform for data management plans. Catalog records describe data products, services
  name: NOAA InPort Metadata Catalog
  slug: inport-metadata-api
- baseURL: https://services.swpc.noaa.gov
  baseurl_source: declared
  conformant_ops: 2
  description: The Alerts API from NOAA — National Oceanic and Atmospheric Administration — 8 operation(s) for alerts.
  name: NOAA — National Oceanic and Atmospheric Administration Alerts API
  phrasing_intents:
  - id: alerts_query
    intent: List all weather alerts
    question: What weather alerts are currently in effect across the country?
  - id: alerts_active
    intent: List currently active weather alerts
    question: Which weather alerts are active right now?
  - id: alerts_active_count
    intent: Count active weather alerts
    question: How many weather alerts are active right now?
  - id: alerts_active_zone
    intent: List active alerts for a public zone or county
    question: What active weather alerts affect a particular NWS public zone?
  - id: alerts_active_area
    intent: List active alerts for a state or marine area
    question: What active weather alerts are in effect for a given state?
  - id: alerts_active_region
    intent: List active alerts for a marine region
    question: What active weather alerts affect a specific marine region?
  - id: alerts_types
    intent: List weather alert types
    question: What types of weather alerts does the National Weather Service issue?
  - id: alerts_single
    intent: Get one weather alert
    question: Can I look up a single weather alert by its ID?
  phrasing_ops: 8
  slug: noaa-gov-alerts-api
- baseURL: https://services.swpc.noaa.gov
  baseurl_source: declared
  conformant_ops: 1
  description: The Aviation API from NOAA — National Oceanic and Atmospheric Administration — 7 operation(s) for aviation.
  name: NOAA — National Oceanic and Atmospheric Administration Aviation API
  phrasing_intents:
  - id: cwsu
    intent: Get a Center Weather Service Unit
    question: What does a particular CWSU cover?
  - id: cwas
    intent: List Center Weather Advisories for a CWSU
    question: What weather advisories has a CWSU issued?
  - id: cwa
    intent: Get one Center Weather Advisory
    question: What does a specific CWA say?
  - id: sigmetQuery
    intent: List SIGMETs and AIRMETs
    question: What SIGMET and AIRMET messages are out today?
  - id: sigmetsByATSU
    intent: List SIGMETs for an ATS unit
    question: What SIGMETs has a particular ATS unit issued?
  - id: sigmetsByATSUByDate
    intent: List SIGMETs for an ATS unit on a date
    question: What SIGMETs were issued by an ATS unit on a given day?
  - id: sigmet
    intent: Get one SIGMET or AIRMET
    question: What does a specific SIGMET say?
  phrasing_ops: 7
  slug: noaa-gov-aviation-api
- baseURL: https://services.swpc.noaa.gov
  baseurl_source: declared
  conformant_ops: 1
  description: The Glossary API from NOAA — National Oceanic and Atmospheric Administration — 1 operation(s) for glossary.
  name: NOAA — National Oceanic and Atmospheric Administration Glossary API
  phrasing_intents:
  - id: glossary
    intent: Look up weather terms
    question: What does a meteorological term mean?
  phrasing_ops: 1
  slug: noaa-gov-glossary-api
- baseURL: https://services.swpc.noaa.gov
  baseurl_source: declared
  description: The Gridpoints API from NOAA — National Oceanic and Atmospheric Administration — 4 operation(s) for gridpoints.
  name: NOAA — National Oceanic and Atmospheric Administration Gridpoints API
  phrasing_intents:
  - id: gridpoint
    intent: Get numerical forecast data for a grid point
    question: What numerical forecast values are available for a 2.5km grid area?
  - id: gridpoint_forecast
    intent: Get a textual forecast for a grid point
    question: What will the weather be like in a 2.5km area near a grid point?
  - id: gridpoint_forecast_hourly
    intent: Get an hourly forecast for a grid point
    question: What does the hourly forecast look like for a 2.5km grid area?
  - id: gridpoint_stations
    intent: List observation stations for a grid point
    question: Which weather stations can I use to verify a forecast for a grid point?
  phrasing_ops: 4
  slug: noaa-gov-gridpoints-api
- baseURL: https://services.swpc.noaa.gov
  baseurl_source: declared
  conformant_ops: 0
  description: The Icons API from NOAA — National Oceanic and Atmospheric Administration — 3 operation(s) for icons.
  name: NOAA — National Oceanic and Atmospheric Administration Icons API
  phrasing_intents:
  - id: icons
    intent: Get a weather forecast icon
    question: How do I get a weather icon for a given time of day?
  - id: iconsDualCondition
    intent: Get a dual-condition weather icon
    question: How do I get a weather icon for a forecast with two conditions?
  - id: icons_summary
    intent: List weather icon codes
    question: What icon codes and descriptions does the weather icon set use?
  phrasing_ops: 3
  slug: noaa-gov-icons-api
- baseURL: https://services.swpc.noaa.gov
  baseurl_source: declared
  description: The Offices API from NOAA — National Oceanic and Atmospheric Administration — 8 operation(s) for offices.
  name: NOAA — National Oceanic and Atmospheric Administration Offices API
  phrasing_intents:
  - id: office
    intent: Get a forecast office's metadata
    question: What does a particular NWS forecast office cover?
  - id: office_briefing
    intent: Get an office's active briefing
    question: What is the current briefing for a forecast office?
  - id: office_briefing_download_latest
    intent: Get the latest briefing for an office
    question: What is the most recent briefing file for an office?
  - id: office_briefing_download
    intent: Download a specific briefing for an office
    question: Can I download a specific briefing file by its ID?
  - id: office_headline
    intent: Get a forecast office headline
    question: What is a specific news headline from a forecast office?
  - id: office_headlines
    intent: List a forecast office's headlines
    question: What news headlines has a forecast office posted?
  - id: office_weatherstory
    intent: Get an office's active weather stories
    question: What weather stories are currently active for a forecast office?
  - id: office_weatherstory_image
    intent: Get a weather story image
    question: Can I download the image that goes with a weather story?
  phrasing_ops: 8
  slug: noaa-gov-offices-api
- baseURL: https://services.swpc.noaa.gov
  baseurl_source: declared
  description: The Points API from NOAA — National Oceanic and Atmospheric Administration — 3 operation(s) for points.
  name: NOAA — National Oceanic and Atmospheric Administration Points API
  phrasing_intents:
  - id: point
    intent: Get weather metadata for a point
    question: What weather data is available for a given latitude and longitude?
  - id: point_radio
    intent: Get the NOAA Weather Radio script for a point
    question: Where can I read the NOAA Weather Radio script for a location?
  - id: point_stations
    intent: List observation stations near a point
    question: Which observation stations are near a given latitude and longitude?
  phrasing_ops: 3
  slug: noaa-gov-points-api
- baseURL: https://services.swpc.noaa.gov
  baseurl_source: declared
  conformant_ops: 2
  description: The Products API from NOAA — National Oceanic and Atmospheric Administration — 9 operation(s) for products.
  name: NOAA — National Oceanic and Atmospheric Administration Products API
  phrasing_intents:
  - id: products_query
    intent: List text weather products for a location
    question: What text products has a weather office issued for a location?
  - id: product_locations
    intent: List valid text product issuance locations
    question: Which offices issue text weather products?
  - id: product_types
    intent: List text product types and codes
    question: What product codes exist for text weather products?
  - id: product
    intent: Get a specific text weather product
    question: How do I read the full text of one weather product?
  - id: products_type
    intent: List text products of a given type
    question: What products of a given type has an office issued?
  - id: products_type_locations
    intent: List issuance locations for a product type
    question: Which offices issue a particular product type?
  - id: location_products
    intent: List product types an office issues
    question: What product types does a given issuance location issue?
  - id: products_type_location
    intent: List text products of a type for a location
    question: What text products of a given type has a weather office issued?
  phrasing_ops: 9
  slug: noaa-gov-products-api
- baseURL: https://services.swpc.noaa.gov
  baseurl_source: declared
  conformant_ops: 0
  description: The Radar API from NOAA — National Oceanic and Atmospheric Administration — 8 operation(s) for radar.
  name: NOAA — National Oceanic and Atmospheric Administration Radar API
  phrasing_intents:
  - id: radar_servers
    intent: List radar servers
    question: Which radar servers are available for weather data?
  - id: radar_server
    intent: Get a radar server
    question: What metadata is available for one radar server?
  - id: radar_spgds
    intent: List radar SPGD records
    question: What SPGD records have been published for radar data?
  - id: radar_stations
    intent: List radar stations
    question: Which radar stations cover a given region?
  - id: radar_station
    intent: Get a radar station
    question: What metadata is available for one radar station?
  - id: radar_station_alarms
    intent: List alarms for a radar station
    question: What alarms have been raised for a radar station?
  - id: radar_queue
    intent: List records in a radar queue
    question: What records are waiting in a radar queue?
  - id: radar_profiler
    intent: Get a radar wind profiler
    question: What wind profiler data does a radar station provide?
  phrasing_ops: 8
  slug: noaa-gov-radar-api
- baseURL: https://services.swpc.noaa.gov
  baseurl_source: declared
  description: The Radio API from NOAA — National Oceanic and Atmospheric Administration — 1 operation(s) for radio.
  name: NOAA — National Oceanic and Atmospheric Administration Radio API
  phrasing_intents:
  - id: area_radio
    intent: Get a weather radio broadcast script
    question: What does the weather radio transmitter at a given call sign broadcast?
  phrasing_ops: 1
  slug: noaa-gov-radio-api
- baseURL: https://services.swpc.noaa.gov
  baseurl_source: declared
  conformant_ops: 0
  description: The Stations API from NOAA — National Oceanic and Atmospheric Administration — 7 operation(s) for stations.
  name: NOAA — National Oceanic and Atmospheric Administration Stations API
  phrasing_intents:
  - id: station_observation_list
    intent: List a weather station's observations
    question: What observations has a weather station recorded over a period?
  - id: station_observation_latest
    intent: Get a weather station's latest observation
    question: What is the most recent weather reading from a station?
  - id: station_observation_time
    intent: Get one weather observation at a time
    question: What was the weather at a station at a specific time?
  - id: tafs
    intent: List a station's Terminal Aerodrome Forecasts
    question: What Terminal Aerodrome Forecasts are issued for an airport?
  - id: taf
    intent: Get one Terminal Aerodrome Forecast
    question: What does the TAF say for an airport at a given date and time?
  - id: obs_stations
    intent: List weather observation stations
    question: Which weather stations are in a state?
  - id: obs_station
    intent: Get a weather station's metadata
    question: What is the name and location of a weather station?
  phrasing_ops: 7
  slug: noaa-gov-stations-api
- baseURL: https://services.swpc.noaa.gov
  baseurl_source: declared
  description: The Thumbnails API from NOAA — National Oceanic and Atmospheric Administration — 1 operation(s) for thumbnails.
  name: NOAA — National Oceanic and Atmospheric Administration Thumbnails API
  phrasing_intents:
  - id: satellite_thumbnails
    intent: Get a satellite region thumbnail
    question: Can I get a thumbnail image for a satellite region?
  phrasing_ops: 1
  slug: noaa-gov-thumbnails-api
- baseURL: https://services.swpc.noaa.gov
  baseurl_source: declared
  description: The Zones API from NOAA — National Oceanic and Atmospheric Administration — 6 operation(s) for zones.
  name: NOAA — National Oceanic and Atmospheric Administration Zones API
  phrasing_intents:
  - id: zone_list
    intent: List weather zones
    question: Which NWS forecast zones cover a given point?
  - id: zone_list_type
    intent: List zones of one type
    question: What marine zones are in effect for a state?
  - id: zone
    intent: Get a weather zone's metadata
    question: What is the name and description of a forecast zone?
  - id: zone_forecast
    intent: Get a zone's current forecast
    question: What is the current forecast for a forecast zone?
  - id: zone_obs
    intent: List observations for a zone
    question: What weather observations have been recorded for a zone?
  - id: zone_stations
    intent: List observation stations for a zone
    question: Which weather stations observe a given zone?
  phrasing_ops: 6
  slug: noaa-gov-zones-api
- baseURL: https://services.swpc.noaa.gov
  baseurl_source: declared
  description: Decoded navigational information
  name: NOAA — National Oceanic and Atmospheric Administration Navigational Data API
  phrasing_intents:
  - id: getApiDataStationinfo
    intent: Get weather station location info
    question: Where is a given weather station located?
  - id: getApiDataAirport
    intent: Get airport information
    question: What are the details of a specific airport?
  - id: getApiDataNavaid
    intent: Get navigational aid data
    question: What navigational aids are near a location?
  - id: getApiDataFix
    intent: Get navigational fix or waypoint data
    question: Where is a particular navigational fix located?
  - id: getApiDataFeature
    intent: Get additional geographic features
    question: What other geographic features are shown on aviation charts?
  - id: getApiDataObstacle
    intent: Get aviation obstacle information
    question: Where are aviation obstacles located?
  phrasing_ops: 6
  slug: noaa-gov-navigational-data-api
- baseURL: https://services.swpc.noaa.gov
  baseurl_source: declared
  description: Decoded weather information
  name: NOAA — National Oceanic and Atmospheric Administration Weather Data API
  phrasing_intents:
  - id: getApiDataMetar
    intent: Get decoded METARs for stations
    question: Can I decode METARs for a set of weather stations?
  - id: getApiDataTaf
    intent: Get decoded TAFs for airports
    question: What will the weather be at KATL over the next 24 hours?
  - id: getApiDataPirep
    intent: Get pilot reports for a region
    question: Can I get pilot reports within a radius of an airport?
  - id: getApiDataAirsigmet
    intent: Get domestic SIGMETs for the contiguous US
    question: What domestic SIGMETs are in effect over the contiguous United States?
  - id: getApiDataIsigmet
    intent: Get international SIGMETs
    question: What international SIGMETs are in effect?
  - id: getApiDataGairmet
    intent: Get US graphical AIRMETs
    question: What graphical AIRMETs cover the contiguous United States?
  - id: getApiDataAirmet
    intent: Get domestic AIRMETs for Alaska
    question: What domestic AIRMETs are in effect over Alaska?
  - id: getApiDataTcf
    intent: Get the TFM convective forecast
    question: What does the Traffic Flow Management convective forecast say?
  phrasing_ops: 14
  slug: noaa-gov-weather-data-api
- baseURL: https://aviationweather.gov
  baseurl_source: declared
  conformant_ops: 0
  description: Decoded weather information
  name: NOAA — National Oceanic and Atmospheric Administration Weather Data API
  phrasing_intents:
  - id: getApiDataMetar
    intent: Get decoded METARs for stations
    question: Can I decode METARs for a list of weather stations?
  - id: getApiDataTaf
    intent: Get decoded TAFs for stations
    question: Can I decode TAFs for a list of weather stations?
  - id: getApiDataPirep
    intent: Get pilot reports (PIREPs)
    question: Can I get pilot reports within a radius of an airport?
  - id: getApiDataAirsigmet
    intent: Get domestic SIGMETs
    question: Can I get domestic SIGMETs for the contiguous US?
  - id: getApiDataIsigmet
    intent: Get international SIGMETs
    question: Can I get international SIGMETs for a hazard?
  - id: getApiDataGairmet
    intent: Get US graphical AIRMETs
    question: Can I get graphical AIRMETs for a hazard over the contiguous US?
  - id: getApiDataAirmet
    intent: Get Alaska AIRMETs
    question: Can I get AIRMETs for Alaska?
  - id: getApiDataTcf
    intent: Get the TFM convective forecast
    question: Can I get the Traffic Flow Management convective forecast?
  phrasing_ops: 14
  slug: noaa-gov-aviationweather-data-api
- baseURL: https://aviationweather.gov
  baseurl_source: declared
  description: Decoded navigational information
  name: NOAA — National Oceanic and Atmospheric Administration Navigational Data API
  phrasing_intents:
  - id: getApiDataStationinfo
    intent: Get station observation location info
    question: Where are the weather stations located?
  - id: getApiDataAirport
    intent: Get airport information
    question: What are the details of a given airport?
  - id: getApiDataNavaid
    intent: Get navigational aid data
    question: What navigational aids are available?
  - id: getApiDataFix
    intent: Get navigational fix and waypoint data
    question: Where are the navigational fixes and waypoints?
  - id: getApiDataFeature
    intent: Get additional geographic features
    question: What other geographic features are mapped?
  - id: getApiDataObstacle
    intent: Get aviation obstacle information
    question: Where are aviation obstacles located?
  phrasing_ops: 6
  slug: noaa-gov-aviationweather-navigational-data-api
artifact_total: 75
collections:
- collection_type: open
  name: weather.gov Alerts API
  slug: open-noaa-gov-alerts-api
- collection_type: open
  name: weather.gov Alerts Aviation API
  slug: open-noaa-gov-aviation-api
- collection_type: open
  name: weather.gov Alerts Glossary API
  slug: open-noaa-gov-glossary-api
- collection_type: open
  name: weather.gov Alerts Gridpoints API
  slug: open-noaa-gov-gridpoints-api
- collection_type: open
  name: weather.gov Alerts Icons API
  slug: open-noaa-gov-icons-api
- collection_type: open
  name: weather.gov Alerts Offices API
  slug: open-noaa-gov-offices-api
- collection_type: open
  name: weather.gov Alerts Points API
  slug: open-noaa-gov-points-api
- collection_type: open
  name: weather.gov Alerts Products API
  slug: open-noaa-gov-products-api
- collection_type: open
  name: weather.gov Alerts Radar API
  slug: open-noaa-gov-radar-api
- collection_type: open
  name: weather.gov Alerts Radio API
  slug: open-noaa-gov-radio-api
- collection_type: open
  name: weather.gov Alerts Stations API
  slug: open-noaa-gov-stations-api
- collection_type: open
  name: weather.gov Alerts Thumbnails API
  slug: open-noaa-gov-thumbnails-api
- collection_type: open
  name: weather.gov Alerts Zones API
  slug: open-noaa-gov-zones-api
- collection_type: open
  name: weather.gov API
  slug: open-weather-gov-api
common:
- group: design
  href: https://artifacts.apis.io/noaa-gov/rules/noaa-gov-rules.yml
  title: ''
  type: Spectral
  url: rules/noaa-gov-rules.yml
- group: design
  href: https://artifacts.apis.io/noaa-gov/rules/noaa-gov-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/noaa-gov-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/noaa-gov/json-ld/noaa-gov-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/noaa-gov-context.jsonld
- group: design
  href: https://artifacts.apis.io/noaa-gov/vocabulary/noaa-gov-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/noaa-gov-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/noaa-gov/data-model/noaa-gov-data-model.yml
  title: ''
  type: DataModel
  url: data-model/noaa-gov-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.commerce.gov/vulnerability-disclosure-policy
- group: design
  href: https://artifacts.apis.io/noaa-gov/errors/noaa-gov-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/noaa-gov-problem-types.yml
- group: design
  href: https://artifacts.apis.io/noaa-gov/conformance/noaa-gov-conformance.yml
  title: ''
  type: Conformance
  url: conformance/noaa-gov-conformance.yml
- group: other
  href: https://artifacts.apis.io/noaa-gov/overlays/noaa-gov-alerts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/noaa-gov-alerts-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/noaa-gov/well-known/noaa-gov-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/noaa-gov-security.txt
- group: agent
  href: https://artifacts.apis.io/noaa-gov/well-known/noaa-gov-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/noaa-gov-well-known.yml
- group: other
  href: https://artifacts.apis.io/noaa-gov/hosts/noaa-gov-hosts.yml
  title: ''
  type: Hosts
  url: hosts/noaa-gov-hosts.yml
- group: build
  href: https://artifacts.apis.io/noaa-gov/integrations/noaa-gov-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/noaa-gov-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/noaa-gov/vendors/noaa-gov-vendors.yml
  title: ''
  type: Vendors
  url: vendors/noaa-gov-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.noaa.gov/news/join-us-for-coralsweek-2026-ext
- group: auth
  href: https://artifacts.apis.io/noaa-gov/security/noaa-gov-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/noaa-gov-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/noaa-gov/capabilities/noaa-gov-capability-edges.yml
  title: NOAA — National Oceanic and Atmospheric Administration Business Capability Map
  type: CapabilityMap
  url: capabilities/noaa-gov-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.noaa.gov/
- group: agent
  href: https://artifacts.apis.io/noaa-gov/agentic-access/noaa-gov-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/noaa-gov-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/noaa-gov/security/noaa-gov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noaa-gov-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/noaa-gov/authentication/noaa-gov-authentication.yml
  title: ''
  type: Authentication
  url: authentication/noaa-gov-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.noaa.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://www.noaa.gov/organization
- group: docs
  title: ''
  type: Documentation
  url: https://www.noaa.gov/information-technology/open-data-dissemination
- group: docs
  title: ''
  type: Documentation
  url: https://catalog.data.gov/organization/noaa-gov
- group: start
  title: ''
  type: Portal
  url: https://data.noaa.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://www.noaa.gov/foia
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.noaa.gov/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.noaa.gov/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.noaa.gov/news
- group: company
  title: ''
  type: Blog
  url: https://www.weather.gov/news
- group: company
  title: ''
  type: Blog
  url: https://www.swpc.noaa.gov/news
- group: operate
  title: ''
  type: Support
  url: https://www.weather.gov/contact
- group: operate
  title: ''
  type: Support
  url: https://www.ncei.noaa.gov/contact
- group: docs
  title: ''
  type: Documentation
  url: https://www.noaa.gov/jobs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NOAA-EMC
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NOAA-GFDL
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NOAA-GSL
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NOAA-OWP
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NOAA-PSL
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NOAA-PMEL
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NOAAGFDL
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/weather-gov
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/weather-gov/api
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/weather-gov/weather.gov
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/NOAA-EMC/global-workflow
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/NOAA-GSL/Rocoto
- group: docs
  title: ''
  type: Documentation
  url: https://www.weather.gov/sti/
- group: docs
  title: ''
  type: Documentation
  url: https://www.weather.gov/about/who-we-are
- group: start
  title: ''
  type: Portal
  url: https://www.nesdis.noaa.gov/
- group: start
  title: ''
  type: Portal
  url: https://oceanservice.noaa.gov/
- group: start
  title: ''
  type: Portal
  url: https://www.fisheries.noaa.gov/
- group: start
  title: ''
  type: Portal
  url: https://research.noaa.gov/
- group: start
  title: ''
  type: Portal
  url: https://www.omao.noaa.gov/
- group: start
  title: ''
  type: Portal
  url: https://www.ncei.noaa.gov/
- group: other
  title: ''
  type: BaseURL
  url: https://www.ncei.noaa.gov/erddap/
- group: design
  title: ''
  type: JSONLD
  url: https://json-ld/noaa-gov-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://vocabulary/noaa-gov-vocabulary.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://rate-limits/noaa-gov-rate-limits.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.weather.gov/documentation
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NOAAGov
- group: start
  title: ''
  type: Portal
  url: https://www.ncdc.noaa.gov/cdo-web/webservices/v2
- group: company
  title: ''
  type: Blog
  url: https://www.noaa.gov/rss.xml
coverage:
  checked: '2026-12-10'
  detail: Weather.gov API documentation provides a spec URL but the repository could not store a parsable OpenAPI file.
  evidence:
  - status: 200
    url: https://api.weather.gov/openOpenAPI.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-25'
description: The National Oceanic and Atmospheric Administration (NOAA) is the United States scientific and regulatory agency within the Department of Commerce charged with monitoring oceanic and atmospheric conditions, charting the seas, conducting deep-sea exploration, managing fishing and protection of marine mammals, and providing weather, climate, space weather, and ecosystem forecasts and warnings. NOAA's developer surface spans six line offices — the National Weather Service (NWS), the National Environmental Satellite, Data, and Information Service (NESDIS) including the National Centers for Environmental Information (NCEI), the National Ocean Service (NOS) including Tides & Currents (CO-OPS), the National Marine Fisheries Service (NMFS / NOAA Fisheries), the Office of Oceanic and Atmospheric Research (OAR), and the Office of Marine and Aviation Operations (OMAO). NOAA exposes free, open APIs at api.weather.gov, services.swpc.noaa.gov, api.tidesandcurrents.noaa.gov, ncei.noaa.gov/access,
  ERDDAP servers across line offices, the National Data Buoy Center (NDBC), and bulk forecast model output (GFS, GEFS, HRRR, GOES) through the NOAA Open Data Dissemination (NODD) program on AWS, GCP, and Azure.
examples:
- key_count: 2
  name: Noaa Aviation Metar Example
  slug: noaa-aviation-metar-example
features:
- Free and open weather, climate, ocean, fisheries, and space-weather APIs — no payment required and most endpoints require no API key
- National Weather Service api.weather.gov — alerts (CAP), gridded forecasts, observations, aviation (SIGMETs/AIRMETs/TAFs), radar, zones, points, glossary — 66 documented endpoints in OpenAPI 3.9.2
- GeoJSON, JSON-LD, CAP, ATOM, and DWML response formats via content negotiation on NWS API
- Space Weather Prediction Center JSON, text, and image feeds for solar wind, geomagnetic, X-ray flux, aurora, and CME products at services.swpc.noaa.gov
- CO-OPS Tides & Currents — data, metadata, and derived-product APIs covering 200+ coastal, Great Lakes, and territorial stations with selectable datums and units
- NCEI Access Data Service v1 — token-free climate data access (GHCND, hourly/monthly summaries, normals, SST archives) in CSV, JSON, NetCDF
- NCEI CDO v2 — token-based legacy climate API with 5 req/sec, 10k req/day rate limits
- National Data Buoy Center (NDBC) — 900+ buoys and coastal stations with real-time + historical oceanographic and meteorological observations via HTTP, THREDDS, and OGC API Features
- ERDDAP servers across CoastWatch, NCEI, IOOS, and line offices — unified gridded/tabular access via griddap and tabledap REST endpoints
- NOAA Open Data Dissemination (NODD) — GFS, GEFS, HRRR, RAP, NAM, RRFS, GraphCast, GOES, NEXRAD on AWS, GCP, and Azure (S3/GCS/Azure Blob)
- NOAA Fisheries FOSS Landings — Oracle REST Data Services exposing commercial landings, foreign trade, gear, and species data
- InPort metadata catalog — authoritative data inventory for NOAA Fisheries and NOS, beta API for machine-to-machine catalog access
- User-Agent header required on api.weather.gov for identification and security contact
- Hundreds of NOAA GitHub orgs (NOAA-EMC, NOAA-GFDL, NOAA-GSL, NOAA-OWP, NOAA-PMEL, NOAA-PSL, weather-gov) publishing forecast model code, workflow systems, scientific libraries, and tools
image: https://www.noaa.gov/themes/custom/noaa_components/logo.svg
json_schemas:
- name: AirSigmetJSON
  property_count: 0
  slug: noaa-aviation-airsigmetjson
- name: METARJSON
  property_count: 0
  slug: noaa-aviation-metarjson
- name: PIREPtext
  property_count: 0
  slug: noaa-aviation-pireptext
- name: TAFJSON
  property_count: 0
  slug: noaa-aviation-tafjson
- name: AirSigmetGeoJSON
  property_count: 2
  slug: noaa-gov-air-sigmet-geo-json
- name: AirSigmetJSON
  property_count: 0
  slug: noaa-gov-air-sigmet-json
- name: NWS Alert
  property_count: 4
  slug: noaa-gov-alert
- name: METARXML
  property_count: 7
  slug: noaa-gov-metarxml
- name: PIREPGeoJSON
  property_count: 2
  slug: noaa-gov-pirepgeo-json
- name: PIREPJSON
  property_count: 0
  slug: noaa-gov-pirepjson
- name: PIREPXML
  property_count: 7
  slug: noaa-gov-pirepxml
- name: StationInfoGeoJSON
  property_count: 2
  slug: noaa-gov-station-info-geo-json
- name: StationInfoJSON
  property_count: 0
  slug: noaa-gov-station-info-json
- name: StationInfoXML
  property_count: 7
  slug: noaa-gov-station-info-xml
jsonld:
- class_count: 51
  name: Noaa Gov Context
  property_count: 3
  slug: noaa-gov-context
layout: provider
modified: '2026-05-25'
name: NOAA — National Oceanic and Atmospheric Administration
nav: Providers
network: true
overview: 'NOAA — National Oceanic and Atmospheric Administration publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Alerts API, Aviation API, Glossary API, and 21 more. Tagged areas include Weather, Climate, Ocean, Space Weather, and Government.


  The NOAA — National Oceanic and Atmospheric Administration catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  NOAA — National Oceanic and Atmospheric Administration''s developer surface includes authentication, developer portal, documentation, engineering blog, support, and 58 more developer resources.'
random_paper: 32
rate_limits:
- limit_count: 0
  name: NOAA — National Oceanic and Atmospheric Administration Rate Limits
  slug: noaa-gov-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: NOAA — National Oceanic and Atmospheric Administration — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: noaa-gov-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: NOAA — National Oceanic and Atmospheric Administration API Rules
  rule_count: 46
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 9
  slug: noaa-gov-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 13.3
      score: 33.1
      weight: 0.15
    base: 44.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.78
  coverage:
    artifact_dirs: 31
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 74.3
    developer_ergonomics: 37.2
    discoverability: 78.6
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 47.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 76.5
      total: 17
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/noaa-gov/noaa-gov-2026-08-17T124233.png
security:
- kind: authentication
  name: NOAA — National Oceanic and Atmospheric Administration Authentication
  slug: noaa-gov-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: NOAA — National Oceanic and Atmospheric Administration Domain Security
  slug: noaa-gov-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: NOAA — National Oceanic and Atmospheric Administration Vulnerability Disclosure
  slug: noaa-gov-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: noaa-gov
tags:
- Weather
- Climate
- Ocean
- Space Weather
- Government
- Open Data
- Forecast
- Marine
- Atmospheric
- Hydrology
- Satellite
- Fisheries
- Aviation
- Emergency Management
- Alerts
- Tides
- Aviation Weather
- Environmental
- Government Data
- Atmosphere
- Federal Government
website: https://www.noaa.gov/
---
