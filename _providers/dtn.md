---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: DTN Agentic Access
  operation_count: 233
  slug: dtn-agentic-access
  summary_line: 233 operations · 14 acting
api_count: 39
apis:
- description: DTN Point Forecast API delivers high-quality weather forecasts for specified locations. Provides hourly and daily forecast data for agriculture, aviation, shipping, and utilities use cases. Uses the s
  name: DTN Point Forecast API
  slug: dtn-point-forecast-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Account API from DTN — 2 operation(s) for account.
  name: DTN Account API
  phrasing_intents:
  - id: getEeiThreshold
    intent: Get EEI thresholds for my account
    question: What weather-related thresholds does my account use for EEI levels?
  - id: getEeiSchedule
    intent: Get the EEI forecast schedule
    question: When are EEI forecasts published for my account?
  phrasing_ops: 2
  slug: dtn-account-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Agency API from DTN — 5 operation(s) for agency.
  name: DTN Agency API
  phrasing_intents:
  - id: agency_active_storms_tracks_and_cones_v1_agency_cyclones_get
    intent: Get forecast tracks and error cones for active storms
    question: Where are the forecast tracks and error cones for active tropical storms?
  - id: agency_get_radii_v1_agency_cyclone_radii_get
    intent: Get wind radii for active storms
    question: How far from a storm's center do 34-knot winds extend?
  - id: agency_get_swaths_v1_agency_cyclone_swaths_get
    intent: Get wind swaths for active storms
    question: Which areas are forecast to get hurricane-force winds from a storm?
  - id: get_spaghetti_models_v1_cyclone_models_get
    intent: Get spaghetti model forecast tracks
    question: What do different hurricane forecast models predict for a storm's track?
  - id: get_recon_v1_cyclone_recon_get
    intent: Get aircraft reconnaissance data for storms
    question: What did reconnaissance flights find inside a storm?
  phrasing_ops: 5
  slug: dtn-agency-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The alerts API from DTN — 1 operation(s) for alerts.
  name: DTN Alerts API
  phrasing_intents:
  - id: get_alerts_v2_alerts_get
    intent: Get weather and hazard alerts
    question: What flood warnings are active in the US right now?
  phrasing_ops: 1
  slug: dtn-alerts-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The API Endpoints API from DTN — 4 operation(s) for api endpoints.
  name: DTN API Endpoints API
  phrasing_intents:
  - id: get_observations_v2_observations_get
    intent: Get weather observations for stations
    question: Can I pull hourly wind speed and temperature for a weather station over a date range?
  - id: get_stations_v2_observations_stations_get
    intent: Find weather stations by location or code
    question: Which weather stations are within a 25-kilometre radius of a given latitude and longitude?
  - id: get_parameters_v2_observations_parameters_get
    intent: List supported observation parameters
    question: What parameters can I request for weather observations, and what units do they use?
  phrasing_ops: 3
  slug: dtn-api-endpoints-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Archive API from DTN — 2 operation(s) for archive.
  name: DTN Archive API
  phrasing_intents:
  - id: getV1Archive
    intent: Request historical lightning strikes
    question: How do I get all lightning strikes within a radius of a location?
  - id: getV1ArchiveBulkResult
    intent: Download historical lightning strikes as CSV
    question: How do I download the CSV of lightning strikes I requested?
  phrasing_ops: 2
  slug: dtn-archive-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  conformant_ops: 0
  description: Atmospheric Soundings
  name: DTN Atmospheric Soundings API
  phrasing_intents:
  - id: getFeedsV3Sounding
    intent: List stations with current soundings
    question: Which weather stations are reporting soundings right now?
  - id: getFeedsV3SoundingArchiveByYearByMonthByDay
    intent: List historic soundings for a day
    question: What soundings were recorded at weather stations on a past date?
  - id: getFeedsV3SoundingBySoundingEventTimeBySoundingStationId
    intent: Get a sounding for a station and time
    question: How do I fetch the sounding profile a station reported at a given time?
  - id: getFeedsV3SoundingRawBySoundingEventTimeBySoundingStationIdBySoundingProductId
    intent: Get a raw sounding product
    question: Can I download a sounding profile as raw data?
  phrasing_ops: 4
  slug: dtn-atmospheric-soundings-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Auth API from DTN — 1 operation(s) for auth.
  name: DTN Auth API
  phrasing_intents:
  - id: postOauthToken
    intent: Get a JWT token for Vessel Insights
    question: How do I get a JWT token to subscribe vessels to Vessel Insights?
  phrasing_ops: 1
  slug: dtn-auth-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Codes API from DTN — 3 operation(s) for codes.
  name: DTN Codes API
  phrasing_intents:
  - id: listCrops
    intent: List crop codes
    question: Which crop codes are available for filtering land data?
  - id: getCropById
    intent: Look up a crop code by LCI ID
    question: What is the name of the crop with Land Cover Index ID 20?
  - id: getCreditStatus
    intent: Check my credit balance and contract end date
    question: How many credits do I have left on my contract?
  phrasing_ops: 3
  slug: dtn-codes-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: On demand Convective SIGMETs via API
  name: DTN Convective SIGMET API
  phrasing_intents:
  - id: getV1ConvectiveSigmets
    intent: List convective SIGMETs
    question: Which convective SIGMETs are currently active over the US?
  phrasing_ops: 1
  slug: dtn-convective-sigmet-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Coverage Daily API from DTN — 1 operation(s) for coverage daily.
  name: DTN Coverage Daily API
  phrasing_intents:
  - id: GetDailyCoverages
    intent: Get daily refined product coverage factors
    question: What daily coverage factors are available for refined products at PADD or rack city level?
  phrasing_ops: 1
  slug: dtn-coverage-daily-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Current weather observations and conditions
  name: DTN Current Conditions API
  phrasing_intents:
  - id: getCurrentConditions
    intent: Get current weather conditions for a location
    question: What is the current temperature and wind at a given latitude and longitude?
  phrasing_ops: 1
  slug: dtn-current-conditions-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Consists of http methods for managing customer vessel subscriptions.
  name: DTN Customer Vessel Subscription API
  phrasing_intents:
  - id: getV1Subscriptions
    intent: List vessel subscriptions
    question: Which vessels am I subscribed to for Vessel Insights?
  - id: postV1Subscriptions
    intent: Subscribe vessels to Vessel Insights
    question: How do I subscribe several vessels to Vessel Insights at once?
  - id: deleteV1SubscriptionsByImo
    intent: Unsubscribe a vessel
    question: How do I stop a vessel from receiving Vessel Insights?
  phrasing_ops: 3
  slug: dtn-customervesselsubscription-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Cacheable route geometry endpoints (Mapbox Directions API)
  name: DTN Directions API
  phrasing_intents:
  - id: getDirections
    intent: Get route geometry between two points
    question: How do I get the road geometry between a start and end point for navigation?
  phrasing_ops: 1
  slug: dtn-directions-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The DTN API from DTN — 3 operation(s) for dtn.
  name: DTN API
  phrasing_intents:
  - id: active_storms_tracks_and_cones_v1_cyclones_get
    intent: Get storm tracks and error cones
    question: Where are the current positions and forecast tracks of active tropical storms?
  - id: get_radii_v1_cyclone_radii_get
    intent: Get wind radii for a storm
    question: How far from a storm's center do 34-knot winds extend?
  - id: get_swaths_v1_cyclone_swaths_get
    intent: Get wind swaths for a storm
    question: Where are the areas likely to get hurricane-force winds from a storm?
  phrasing_ops: 3
  slug: dtn-dtn-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The DTN Tropical Cyclone API API from DTN — 1 operation(s) for dtn tropical cyclone api.
  name: DTN Tropical Cyclone API
  phrasing_intents:
  - id: redirect_docs__get
    intent: Open the tropical cyclone API docs
    question: Where are the tropical cyclone API docs hosted?
  phrasing_ops: 1
  slug: dtn-dtn-tropical-cyclone-api-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Event Geojson API from DTN — 1 operation(s) for event geojson.
  name: DTN Event Geojson API
  phrasing_intents:
  - id: getEventGeoJson
    intent: Get region predictions for a weather event
    question: Which service regions are predicted to be affected by a storm event?
  phrasing_ops: 1
  slug: dtn-event-geojson-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Event Predictions API from DTN — 1 operation(s) for event predictions.
  name: DTN Event Predictions API
  phrasing_intents:
  - id: getEventPredictions
    intent: Get outage predictions for a weather event
    question: How likely is it that a storm will cause outages in my service territory?
  phrasing_ops: 1
  slug: dtn-event-predictions-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  conformant_ops: 0
  description: Excessive Rainfall Outlook
  name: DTN Excessive Rainfall Outlook API
  phrasing_intents:
  - id: getFeedsV3Ero
    intent: List current excessive rainfall outlooks
    question: What excessive rainfall outlooks are current?
  - id: getFeedsV3EroDay{eroHorizon}
    intent: Get an excessive rainfall outlook for a horizon
    question: What excessive rainfall outlook is issued for a 3-day horizon?
  - id: getFeedsV3EroByEroId
    intent: Get the text of an excessive rainfall outlook
    question: What does a specific excessive rainfall outlook say?
  - id: getFeedsV3EroDay{eroHorizon}ByYearByMonthByDayByHourByMinute
    intent: Get a historic excessive rainfall outlook
    question: What excessive rainfall outlook was issued at a past date and time?
  phrasing_ops: 4
  slug: dtn-excessive-rainfall-outlook-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Weather forecast data (hourly and daily)
  name: DTN Forecasts API
  phrasing_intents:
  - id: getHourlyForecast
    intent: Get hourly weather forecasts for a location
    question: What does the weather look like hour by hour at a location over the next two weeks?
  - id: getDailyForecast
    intent: Get daily weather forecasts for a location
    question: What are the daily highs, lows and precipitation chances for a location?
  phrasing_ops: 2
  slug: dtn-forecasts-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Returns location information or geographic coordinates from a geocoding service. Supports forward and reverse geocoding.
  name: DTN Geocoder API
  phrasing_intents:
  - id: getGeographicCoordinates
    intent: Geocode an address or place name
    question: How do I turn a place name into latitude and longitude?
  - id: getGeographicFeature
    intent: Reverse geocode a latitude and longitude
    question: How do I get the address for a given latitude and longitude?
  phrasing_ops: 2
  slug: dtn-geocoder-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Geographic Areas API from DTN — 2 operation(s) for geographic areas.
  name: DTN Geographic Areas API
  phrasing_intents:
  - id: listCounties
    intent: List US counties with FIPS codes
    question: What FIPS code corresponds to a given US county?
  - id: listStates
    intent: List US states with two-letter codes
    question: What two-letter code is assigned to each US state?
  phrasing_ops: 2
  slug: dtn-geographic-areas-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Get Eei Forecast API from DTN — 2 operation(s) for get eei forecast.
  name: DTN Get Eei Forecast API
  phrasing_intents:
  - id: getEEIData1
    intent: Get the full EEI forecast for regions
    question: What is the Energy Event Index forecast for my regions?
  - id: getEEIData2
    intent: Get one EEI forecast parameter for regions
    question: Can I pull just the wind-gust forecast for Iberdrola USA regions?
  phrasing_ops: 2
  slug: dtn-get-eei-forecast-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The History API from DTN — 4 operation(s) for history.
  name: DTN History API
  phrasing_intents:
  - id: getDailyHistory
    intent: Get end-of-day OHLC history
    question: Can I get daily open, high, low and close prices for a stock over a date range?
  - id: getMinuteHistory
    intent: Get minute-by-minute OHLC history
    question: Can I get minute-by-minute open, high, low and close bars for a stock?
  - id: getTickHistory
    intent: Get individual trade ticks
    question: Can I get every individual trade for a stock over a date range?
  - id: getForwardCurve
    intent: Get a futures chain's daily history
    question: Can I see the daily prices of every expiration in a futures contract chain?
  phrasing_ops: 4
  slug: dtn-history-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: On demand Hiwc via API
  name: DTN Hiwc API
  phrasing_intents:
  - id: getV1Hiwc
    intent: Get active high ice water content (HIWC) data
    question: What is the current high ice water content along a flight level?
  phrasing_ops: 1
  slug: dtn-hiwc-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Hourly Predictions API from DTN — 1 operation(s) for hourly predictions.
  name: DTN Hourly Predictions API
  phrasing_intents:
  - id: getHourlyPredictions
    intent: Get hourly storm impact predictions for the territory
    question: What is the storm impact prediction for each hour of the next week?
  phrasing_ops: 1
  slug: dtn-hourly-predictions-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: On demand Icing via API
  name: DTN Icing API
  phrasing_intents:
  - id: getV1Icing
    intent: Get active icing hazards
    question: Which flight levels and aircraft sizes can I request icing data for?
  phrasing_ops: 1
  slug: dtn-icing-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Allows generation of custom tailored map images
  name: DTN Image API
  phrasing_intents:
  - id: getImage
    intent: Render a static map image
    question: Can I render a static map image with my own basemap style?
  - id: postImage
    intent: Render a static image with overlays
    question: Can I render a static image with custom overlays?
  phrasing_ops: 2
  slug: dtn-image-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: On demand JetStreamAxis via API
  name: DTN Jet Stream Axis API
  phrasing_intents:
  - id: getV1JetStreamAxis
    intent: Get jet stream axis data
    question: Where is the strongest jet stream axis today?
  phrasing_ops: 1
  slug: dtn-jetstreamaxis-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Land Crop API from DTN — 1 operation(s) for land crop.
  name: DTN Land Crop API
  phrasing_intents:
  - id: getLandCropHistory
    intent: Get a land parcel's crop history
    question: What crops have been planted on a land parcel in past years?
  phrasing_ops: 1
  slug: dtn-land-crop-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Land Details API from DTN — 5 operation(s) for land details.
  name: DTN Land Details API
  phrasing_intents:
  - id: getLandById
    intent: Get a land parcel's metadata
    question: How big is a given land parcel and which county is it in?
  - id: getLandProducers
    intent: List producers linked to a land parcel
    question: Who owns or operates a particular field?
  - id: getLandGrainBins
    intent: List grain bins on a land parcel
    question: Where are the grain bins located on a field?
  - id: getLandSoil
    intent: Get soil types for a land parcel
    question: What soil series are on a field?
  - id: getLandSoilIntersection
    intent: Get soil coverage by map unit
    question: Which soil map units intersect a field boundary and how productive are they?
  phrasing_ops: 5
  slug: dtn-land-details-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Land Geospatial API from DTN — 2 operation(s) for land geospatial.
  name: DTN Land Geospatial API
  phrasing_intents:
  - id: getGeospatialLand
    intent: Get the boundary polygon of a land parcel
    question: Can I get the acreage and FIPS code for a specific land parcel?
  - id: getGeospatialProducer
    intent: Get boundary polygons for a producer's lands
    question: Can I see every field a producer owns on a map?
  phrasing_ops: 2
  slug: dtn-land-geospatial-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Land Search API from DTN — 2 operation(s) for land search.
  name: DTN Land Search API
  phrasing_intents:
  - id: searchLand
    intent: Search land parcels by location
    question: How do I find land parcels within a radius of a latitude and longitude?
  - id: getLandByIds
    intent: Get metadata for several land parcels
    question: Can I fetch the metadata for many land parcels in one request?
  phrasing_ops: 2
  slug: dtn-land-search-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Returns layer legends in either html or image format.
  name: DTN Legends API
  phrasing_intents:
  - id: getLayerLegend
    intent: Get a layer's legend
    question: How do I get the legend for a map layer?
  phrasing_ops: 1
  slug: dtn-legends-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Relates to lightning strike products
  name: DTN Lightning API
  phrasing_intents:
  - id: getBySiteIdLTGDirlistTxt
    intent: List lightning files for a site
    question: Which lightning strike files are available for a radar site from the last 24 hours?
  - id: getBySiteIdLTGByLightningFilename
    intent: Download a lightning strike file
    question: How do I download a CSV lightning strike file for a site?
  phrasing_ops: 2
  slug: dtn-lightning-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Local Storm Reports
  name: DTN Local Storm Reports API
  phrasing_intents:
  - id: getFeedsV3Lsr
    intent: List current local storm reports
    question: What severe weather reports are coming in right now?
  - id: getFeedsV3LsrById
    intent: Get a local storm report by ID
    question: Can I read the raw text of one local storm report?
  - id: getFeedsV3LsrArchiveByYearByMonthByDay
    intent: Get local storm reports for a day
    question: What local storm reports were issued on a given day?
  - id: getFeedsV3LsrArchiveByYearByMonthByDayByHourByMinute
    intent: Get local storm reports for a timestamp
    question: Can I get local storm reports for a specific hour and minute?
  phrasing_ops: 4
  slug: dtn-local-storm-reports-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Logistics-focused pavement data endpoints
  name: DTN Logistics API
  phrasing_intents:
  - id: getLogisticsV2
    intent: Get pavement logistics data over an area
    question: Can I get pavement temperature and condition data for a bounding box of roads?
  - id: getLogisticsByRoute
    intent: Get pavement conditions along a route
    question: How do I get pavement temperature and condition data along a route in a GeoJSON FeatureCollection?
  phrasing_ops: 2
  slug: dtn-logistics-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Mesoscale Discussions
  name: DTN Mesoscale Discussions API
  phrasing_intents:
  - id: getFeedsV3Discussion
    intent: List current mesoscale discussions
    question: What mesoscale discussions are active right now?
  - id: getFeedsV3DiscussionByMesoscaleDiscussionId
    intent: Get a mesoscale discussion's raw text
    question: What does a specific mesoscale discussion actually say?
  - id: getFeedsV3DiscussionArchiveByYearByMonthByDay
    intent: Get meso discussions for a day
    question: What mesoscale discussions were issued on a past day?
  - id: getFeedsV3DiscussionArchiveByYearByMonthByDayByHourByMinute
    intent: Get meso discussion for a timestamp
    question: What mesoscale discussion was issued at a given minute?
  phrasing_ops: 4
  slug: dtn-mesoscale-discussions-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Returns layer metadata such as zoom levels, bounding boxes, etc.
  name: DTN Metadata API
  phrasing_intents:
  - id: getMetadata
    intent: Get metadata for a map layer
    question: What does a given map layer contain?
  phrasing_ops: 1
  slug: dtn-metadata-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: On demand METARs via API
  name: DTN METAR API
  phrasing_intents:
  - id: getV1Metars
    intent: Get active METARs
    question: What wind, visibility and cloud cover do active METARs report?
  phrasing_ops: 1
  slug: dtn-metar-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: World wide NOTAMS available from various sources, FAA SWIM, EAD and others. Using a hierarchy to avoid duplicated NOTAMS
  name: DTN NOTAM API
  phrasing_intents:
  - id: getV1Notams
    intent: Get NOTAMs for an airport
    question: What NOTAMs are in effect for a particular airport?
  phrasing_ops: 1
  slug: dtn-notam-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: On demand Nowcast via API
  name: DTN Nowcast API
  phrasing_intents:
  - id: getV1Nowcast
    intent: Get active EFH nowcast data
    question: What turbulence, icing and thunderstorm nowcasts are active at a given flight level?
  phrasing_ops: 1
  slug: dtn-nowcast-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Historical weather observation data
  name: DTN Observations API
  phrasing_intents:
  - id: getObservations
    intent: Get historical weather observations
    question: What were the weather observations at a location for a past date?
  phrasing_ops: 1
  slug: dtn-observations-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Option Series API from DTN — 1 operation(s) for option series.
  name: DTN Option Series API
  phrasing_intents:
  - id: getOptionSeries
    intent: Get option series prices for a root
    question: What options are available for an option root and maturity?
  phrasing_ops: 1
  slug: dtn-option-series-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Order API from DTN — 1 operation(s) for order.
  name: DTN Order API
  phrasing_intents:
  - id: updateOrder
    intent: Update an order
    question: How do I change the details of an order?
  phrasing_ops: 1
  slug: dtn-order-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Convective and Fire Outlooks
  name: DTN Outlooks API
  phrasing_intents:
  - id: getFeedsV3OutlookDay{convectiveOutlookHorizon}
    intent: Get a convective outlook for a future day
    question: What does the Day 3 convective outlook look like for the next week?
  - id: getFeedsV3OutlookDay{horizon}ArchiveByYearByMonthByDayByHourByMinute
    intent: Get a historic convective outlook for a past time
    question: What did the Day 5 outlook say at 2 PM yesterday?
  - id: getFeedsV3Outlook
    intent: Get the current convective outlook
    question: What is the current convective outlook for today?
  - id: getFeedsV3OutlookByConvectiveOutlookId
    intent: Get the raw text of an outlook
    question: Can I read the raw text of a convective outlook by its ID?
  - id: getFeedsV3OutlookArchiveByYearByMonthByDayByHourByMinute
    intent: Get a historic convective outlook for a past time
    question: What did the default outlook say at 10 AM last Tuesday?
  phrasing_ops: 5
  slug: dtn-outlooks-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: On demand Ozone via API
  name: DTN Ozone API
  phrasing_intents:
  - id: getV1Ozone
    intent: Get active ozone hazard areas
    question: Where are current ozone hazards over the US?
  phrasing_ops: 1
  slug: dtn-ozone-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The PADD Daily API from DTN — 1 operation(s) for padd daily.
  name: DTN PADD Daily API
  phrasing_intents:
  - id: GetDailyPADDs
    intent: Get daily refined product volumes by PADD
    question: How much gasoline and distillate moved through US refineries each day?
  phrasing_ops: 1
  slug: dtn-padd-daily-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Pavement condition data endpoints
  name: DTN Pavement Conditions API
  phrasing_intents:
  - id: getPavementConditionsV2
    intent: Get pavement conditions for a bounding box or route
    question: How do I get pavement temperature and condition data for a region?
  - id: getConditionsByRoute
    intent: Get pavement conditions along a route
    question: What is the pavement temperature along a route I send as a GeoJSON LineString?
  phrasing_ops: 2
  slug: dtn-pavement-conditions-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: On demand PIREPS via API
  name: DTN PIREP API
  phrasing_intents:
  - id: getV1Pireps
    intent: Get PIREPs for a station
    question: What pilot reports are available for a weather station?
  phrasing_ops: 1
  slug: dtn-pirep-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Portfolios API from DTN — 2 operation(s) for portfolios.
  name: DTN Portfolios API
  phrasing_intents:
  - id: listPortfolios
    intent: List my producer portfolios
    question: Which curated producer lists have I saved?
  - id: getPortfolioProducers
    intent: List producers in a portfolio
    question: Who are the producers in one of my portfolios?
  phrasing_ops: 2
  slug: dtn-portfolios-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: List of possible FIR names that may be used with firNames parameter for SIGMET requests via API
  name: DTN Possible SIGMET FIR names API
  phrasing_intents:
  - id: getV1PossibleFirNames
    intent: List possible SIGMET FIR names
    question: Which Flight Information Regions could a SIGMET be issued for?
  phrasing_ops: 1
  slug: dtn-possible-sigmet-fir-names-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Radar-based precipitation forecasts
  name: DTN Precipitation API
  phrasing_intents:
  - id: getPrecipitationForecast
    intent: Get a short-term radar precipitation forecast
    question: How much rain is forecast for a location over the next few hours?
  phrasing_ops: 1
  slug: dtn-precipitation-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Predictions API from DTN — 3 operation(s) for predictions.
  name: DTN Predictions API
  phrasing_intents:
  - id: getPredictions
    intent: Get storm risk predictions for FIPS or a region
    question: How many customers are predicted to lose power in a storm, by FIPS?
  - id: getGeoSummary
    intent: Get a summary and map of storm predictions
    question: Can I get a map of predicted customers out for a storm, with a summary?
  - id: getPolygonPrediction
    intent: Get storm predictions for counties inside a polygon
    question: Can I get storm predictions for every county inside a drawn polygon?
  phrasing_ops: 3
  slug: dtn-predictions-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Energy Sales & Marketing Pricing API
  name: DTN Pricing API
  phrasing_intents:
  - id: getPricingRules
    intent: List pricing rules
    question: What pricing rules apply to a terminal SPLC?
  - id: putPricingRules
    intent: Create or update pricing rules
    question: How do I set the margin or cost pricing for a product?
  - id: deletePricingRules
    intent: Delete pricing rules
    question: How do I remove pricing rules?
  phrasing_ops: 3
  slug: dtn-pricing-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Producer Details API from DTN — 2 operation(s) for producer details.
  name: DTN Producer Details API
  phrasing_intents:
  - id: getProducerById
    intent: Get a producer's full details
    question: How do I get the full contact and address record for a producer?
  - id: getProducerConsumer
    intent: Get a producer's consumer demographics
    question: What is a producer's age, household composition and income?
  phrasing_ops: 2
  slug: dtn-producer-details-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Producer Relationships API from DTN — 4 operation(s) for producer relationships.
  name: DTN Producer Relationships API
  phrasing_intents:
  - id: getProducerLand
    intent: List land parcels linked to a producer
    question: Which fields are linked to a producer's land parcels?
  - id: getProducerGrainBins
    intent: List grain bins for a producer
    question: What grain bins are associated with a producer?
  - id: getProducerRelated
    intent: List parties related to a producer
    question: Who are the household members or business partners related to a producer?
  - id: searchGrainBinsByPartyIds
    intent: Search grain bins for several producers
    question: Can I find grain bins for multiple producers in one request?
  phrasing_ops: 4
  slug: dtn-producer-relationships-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Producer Search API from DTN — 3 operation(s) for producer search.
  name: DTN Producer Search API
  phrasing_intents:
  - id: searchProducersByRadius
    intent: Find producers within a radius of a point
    question: How do I find farmers within a 5-mile radius of a field?
  - id: searchProducersByPolygon
    intent: Find producers inside a polygon
    question: How do I find producers inside a field boundary drawn as a polygon?
  - id: matchProducer
    intent: Match a producer by name or address
    question: How do I find the right producer record from a partial name and address?
  phrasing_ops: 3
  slug: dtn-producer-search-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Quotes API from DTN — 3 operation(s) for quotes.
  name: DTN Quotes API
  phrasing_intents:
  - id: getQuoteSnap
    intent: Get the latest prices for symbols
    question: What is the most recent price for a stock or index?
  - id: getOptionGreeks
    intent: Get greeks for futures options
    question: What delta, gamma and theta values does a futures option have?
  - id: getMarketScans
    intent: Get stock exchange scans
    question: Which stocks are the biggest gainers on the NYSE?
  phrasing_ops: 3
  slug: dtn-quotes-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Quantitative Volcanic Ash (QVA) data ΓÇö ash cloud polygons, deterministic and probabilistic ash concentration forecasts, and active volcano listings.
  name: DTN QVA API
  phrasing_intents:
  - id: getV1AshcloudQvas
    intent: List volcanic ash cloud polygons
    question: Where is the current volcanic ash cloud over Europe?
  - id: getV1DeterministicQvas
    intent: List deterministic ash concentration polygons
    question: What is the deterministic forecast of ash concentration at a given flight level?
  - id: getV1ProbabilisticQvas
    intent: List probabilistic ash probability polygons
    question: What is the probability of volcanic ash in a given area?
  - id: getV1ActiveVolcanoQvas
    intent: List volcanoes with active QVA data
    question: Which volcanoes currently have active QVA forecast data?
  phrasing_ops: 4
  slug: dtn-qva-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Rack Daily API from DTN — 1 operation(s) for rack daily.
  name: DTN Rack Daily API
  phrasing_intents:
  - id: GetRacksDaily
    intent: Get daily refined product volumes and prices by rack
    question: What daily volumes and spot prices were traded at US rack terminals?
  phrasing_ops: 1
  slug: dtn-rack-daily-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Relates to NIDS radar products
  name: DTN Radar Products API
  phrasing_intents:
  - id: getSinglesiteBySiteIdByYearByMonthByDayByProductCodeDirlistTxt
    intent: List a radar site's files for one day
    question: Which NIDS files are available at a radar site for a given day?
  - id: getSinglesiteBySiteIdByYearByMonthByDayByProductCodeByNidsFilename
    intent: Download a NIDS radar file
    question: How do I download a NIDS-formatted radar file for a site?
  phrasing_ops: 2
  slug: dtn-radar-products-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Region API from DTN — 1 operation(s) for region.
  name: DTN Region API
  phrasing_intents:
  - id: getRegions
    intent: List regions in my EEI account
    question: Which regions are in my Energy Event Index account?
  phrasing_ops: 1
  slug: dtn-region-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Segments API from DTN — 2 operation(s) for segments.
  name: DTN Segments API
  phrasing_intents:
  - id: listSegments
    intent: List saved producer segments
    question: Which saved producer segments exist in my account?
  - id: getSegmentProducers
    intent: List producers in a segment
    question: Who are the producers inside one of my segments?
  phrasing_ops: 2
  slug: dtn-segments-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Relates to text-based weather products
  name: DTN Server Health API
  phrasing_intents:
  - id: getSinglesiteHealthHtml
    intent: Check the single-site server health
    question: Is the single-site NIDS webserver up and can it reach radar storage?
  - id: getFeedsByTextProductsVersionHealthcheck
    intent: Check the text products server health
    question: Is the text products server up and can it reach the text products database?
  phrasing_ops: 2
  slug: dtn-server-health-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Service Area Geojson API from DTN — 1 operation(s) for service area geojson.
  name: DTN Service Area Geojson API
  phrasing_intents:
  - id: getServiceAreaGeoJson
    intent: Get the service area as GeoJSON
    question: Can I get the whole service territory as a GeoJSON feature collection?
  phrasing_ops: 1
  slug: dtn-service-area-geojson-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: On demand Sierra (IFR) AIRMETs via API
  name: DTN Sierra (IFR) AIRMET API
  phrasing_intents:
  - id: getV1SierraAirmets
    intent: List active IFR AIRMETs
    question: What instrument flight rules (IFR) AIRMETs are active right now?
  phrasing_ops: 1
  slug: dtn-sierra-ifr-airmet-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: On demand SIGMETs via API
  name: DTN SIGMET API
  phrasing_intents:
  - id: getV1Sigmets
    intent: List active SIGMETs
    question: What severe weather SIGMETs are active right now?
  phrasing_ops: 1
  slug: dtn-sigmet-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Similar Storms API from DTN — 1 operation(s) for similar storms.
  name: DTN Similar Storms API
  phrasing_intents:
  - id: getSimilarStorms
    intent: Find historic storms similar to a weather event
    question: Which past storms most resemble a weather event I'm tracking?
  phrasing_ops: 1
  slug: dtn-similar-storms-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Space Weather Prediction Center (SWPC) NOAA Scales data via API
  name: DTN Space Weather API
  phrasing_intents:
  - id: getV1SwpcNoaaScalesData
    intent: Get parsed SWPC NOAA Scales data
    question: What does a parsed SWPC NOAA Scales event code mean?
  - id: getV1SwpcNoaaScalesRaw
    intent: Get raw SWPC space weather scale data
    question: Can I request raw NOAA Scales space weather data?
  - id: getV1SwpcNoaaScalesExplanation
    intent: Get SWPC NOAA Scales reference information
    question: What do the SWPC NOAA Scales event codes mean?
  phrasing_ops: 3
  slug: dtn-space-weather-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Special Weather Statements
  name: DTN Special Weather Statements API
  phrasing_intents:
  - id: getFeedsV3Sps
    intent: List current special weather statements
    question: What severe weather statements are active right now?
  - id: getFeedsV3SpsBySpecialWeatherStatementId
    intent: Get the raw text of a special weather statement
    question: Can I read the full text of a special weather statement by its ID?
  - id: getFeedsV3SpsArchiveByYearByMonthByDay
    intent: List historic special weather statements for a day
    question: What special weather statements were issued on a past date?
  - id: getFeedsV3SpsArchiveByYearByMonthByDayByHourByMinute
    intent: Get historic Special Weather Statements for a time
    question: Can I read the Special Weather Statements archived for a specific minute in the past?
  phrasing_ops: 4
  slug: dtn-special-weather-statements-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Weather station metadata
  name: DTN Stations API
  phrasing_intents:
  - id: listStations
    intent: List weather stations
    question: Which weather stations are in a given bounding box?
  phrasing_ops: 1
  slug: dtn-stations-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Strikes API from DTN — 1 operation(s) for strikes.
  name: DTN Strikes API
  phrasing_intents:
  - id: getV1Strikes
    intent: Get lightning strikes in an area and time
    question: How do I get lightning strikes within a radius of a location?
  phrasing_ops: 1
  slug: dtn-strikes-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Returns layer styles as defined by the MapBox Style Specification.
  name: DTN Styles API
  phrasing_intents:
  - id: getLayerStyles
    intent: Get the style of a map layer
    question: How do I get the style definition for a map layer by its ID?
  phrasing_ops: 1
  slug: dtn-styles-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Supplier Terminal Monthly Counts API from DTN — 1 operation(s) for supplier terminal monthly counts.
  name: DTN Supplier Terminal Monthly Counts API
  phrasing_intents:
  - id: GetSupplierTerminalCountsMontly
    intent: List refined product counts by supplier and terminal
    question: How many suppliers and terminals handle each refined product in a PADD region?
  phrasing_ops: 1
  slug: dtn-supplier-terminal-monthly-counts-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: On demand TAFs via API
  name: DTN TAF API
  phrasing_intents:
  - id: getV1Tafs
    intent: Get active TAFs
    question: What is the current TAF for a given airport?
  phrasing_ops: 1
  slug: dtn-taf-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: On demand Tango (Turbulence) AIRMETs via API
  name: DTN Tango (Turbulence) AIRMET API
  phrasing_intents:
  - id: getV1TangoAirmets
    intent: List active turbulence AIRMETs
    question: What turbulence AIRMETs are in effect right now?
  phrasing_ops: 1
  slug: dtn-tango-turbulence-airmet-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: On demand Thunderstorms via API
  name: DTN Thunderstorm API
  phrasing_intents:
  - id: getV1Thunderstorms
    intent: Get active thunderstorms
    question: Where are thunderstorms active right now?
  phrasing_ops: 1
  slug: dtn-thunderstorm-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: 'Returns layer tiles in either raster or vector format. ## Token passing methods <table> <tr> <th></th> <th>Authorization header</td> <th>Token query parameter</td> </tr> <tr> <td><b>Security</b></td> '
  name: DTN Tiles API
  phrasing_intents:
  - id: getLayerTile
    intent: Get a map tile by coordinates
    question: How do I fetch a single map tile at a zoom level and tile coordinates?
  - id: getLayerTileWithExtension
    intent: Get a map tile with an extension
    question: Can I request a map tile by its file extension instead of the path form?
  phrasing_ops: 2
  slug: dtn-tiles-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Returns each timestamp for each of the layers the system has tiles for.
  name: DTN Timestamps API
  phrasing_intents:
  - id: getLayerTimestamps
    intent: List timestamps available for a map layer
    question: When are the latest data timestamps for a map layer?
  phrasing_ops: 1
  slug: dtn-timestamps-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Returns handlebar templates to be used for displaying tooltips.
  name: DTN Tooltip templates API
  phrasing_intents:
  - id: getLayerTooltipTemplate
    intent: Get a layer's tooltip template
    question: How do I get the tooltip template for a map layer?
  phrasing_ops: 1
  slug: dtn-tooltip-templates-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Returns tooltips in either application/json or text/html from a certain location. When using the API from a browser, the recommended method is <b>Token query parameter</b> since it delivers higher thr
  name: DTN Tooltips API
  phrasing_intents:
  - id: getLayerTooltip
    intent: Get a map tooltip at a coordinate
    question: What does a map layer show at a given latitude and longitude?
  phrasing_ops: 1
  slug: dtn-tooltips-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Tropical Cyclones
  name: DTN Tropical Cyclones API
  phrasing_intents:
  - id: getFeedsV3TropicalCycloneAdvisories
    intent: Get current tropical cyclone advisories
    question: What advisory text is issued for each tropical cyclone right now?
  - id: getFeedsV3TropicalCycloneAdvisoriesArchiveByYearByMonthByDayByHourByMinute
    intent: Get a tropical cyclone advisory from a past time
    question: What advisory was issued for a tropical cyclone at a specific past time?
  - id: getFeedsV3TropicalCycloneAdvisoriesByYearByStormCodeByStormUpdateNumber
    intent: Get raw advisory text for a storm
    question: Can I read the raw advisory text issued for a specific storm update?
  - id: getFeedsV3TropicalCycloneForecasts
    intent: Get current tropical cyclone forecasts
    question: Where can I get the latest tropical cyclone forecasts?
  - id: getFeedsV3TropicalCycloneForecastsArchiveByYearByMonthByDayByHourByMinute
    intent: Get a tropical cyclone forecast from a past time
    question: What forecast was issued for a tropical cyclone at a specific past time?
  - id: getFeedsV3TropicalCycloneForecastsByYearByStormByUpdate
    intent: Get a tropical cyclone's raw forecast text
    question: How do I read the forecast for a named tropical storm from a specific update?
  - id: getFeedsV3TropicalCycloneSummaries
    intent: Get current tropical cyclone summaries
    question: Where can I get the latest tropical cyclone summaries?
  - id: getFeedsV3TropicalCycloneSummariesArchiveByYearByMonthByDayByHourByMinute
    intent: Get archived cyclone summaries for a time
    question: What did the tropical cyclone summary say at a precise past moment?
  phrasing_ops: 8
  slug: dtn-tropical-cyclones-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Tropical Events
  name: DTN Tropical Events API
  phrasing_intents:
  - id: getFeedsV3Tropical
    intent: List current tropical events
    question: Which tropical storms are active right now?
  - id: getFeedsV3TropicalArchiveByYearByMonthByDay
    intent: List tropical events for a date
    question: What tropical events happened on a given day in the past?
  - id: getFeedsV3TropicalArchiveByYearByMonthByDayByHourByMinute
    intent: List tropical events for a timestamp
    question: What tropical events were active at a specific hour and minute?
  - id: getFeedsV3TropicalWarn
    intent: List current tropical warnings
    question: Which tropical warnings are active today?
  - id: getFeedsV3TropicalWarnArchiveByYearByMonthByDay
    intent: List past tropical warning events for a day
    question: What tropical warning events were issued for a storm season on a given day?
  - id: getFeedsV3TropicalWarnArchiveByYearByMonthByDayByHourByMinute
    intent: List tropical warnings for a timestamp
    question: What tropical warnings were issued at a specific hour and minute?
  - id: getFeedsV3TropicalWatch
    intent: List current tropical watches
    question: Which tropical watches are in effect today?
  - id: getFeedsV3TropicalWatchArchiveByYearByMonthByDay
    intent: List tropical watches for a date
    question: What tropical watches were issued on a given day?
  phrasing_ops: 12
  slug: dtn-tropical-events-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: On demand Turbulence via API
  name: DTN Turbulence API
  phrasing_intents:
  - id: getV1Turbulence
    intent: Get turbulence hazard data for a flight level
    question: Is there turbulence forecast for a specific flight level?
  phrasing_ops: 1
  slug: dtn-turbulence-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Energy Sales & Marketing Users API
  name: DTN Users API
  phrasing_intents:
  - id: setupBuyerAccountsAndUsers
    intent: Create or update buyer accounts and users
    question: How do I onboard a new buyer account with its users and roles?
  phrasing_ops: 1
  slug: dtn-users-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Warnings
  name: DTN Warnings API
  phrasing_intents:
  - id: getFeedsV3Warn
    intent: List current severe weather warnings
    question: What severe weather warnings are active right now?
  - id: getFeedsV3WarnArchiveByYearByMonthByDay
    intent: List historical severe weather warnings for a day
    question: What severe weather warnings were issued on a past date?
  - id: getFeedsV3WarnArchiveByYearByMonthByDayByHourByMinute
    intent: Get archived warnings for a minute
    question: What tornado warnings were issued for a given minute last June?
  - id: getFeedsV3WarnByPath
    intent: Get the raw text of a severe weather warning
    question: Can I read the raw text of a specific severe weather warning file?
  phrasing_ops: 4
  slug: dtn-warnings-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: Watches
  name: DTN Watches API
  phrasing_intents:
  - id: getFeedsV3Watch
    intent: List current Storm Prediction Center watches
    question: What watches are currently active from the Storm Prediction Center?
  - id: getFeedsV3WatchArchiveByYearByMonthByDay
    intent: List historical watches for a date
    question: What watches were issued on a specific day in the past?
  - id: getFeedsV3WatchArchiveByYearByMonthByDayByHourByMinute
    intent: Get archived watches for a timestamp
    question: What watches were issued at a specific hour and minute?
  - id: getFeedsV3WatchByPath
    intent: Get a raw watch text file
    question: How do I read the raw text of a specific watch file?
  phrasing_ops: 4
  slug: dtn-watches-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: The Weather Events API from DTN — 1 operation(s) for weather events.
  name: DTN Weather Events API
  phrasing_intents:
  - id: geoWeatherEvents
    intent: List active weather events
    question: What weather events are currently active for my territory?
  phrasing_ops: 1
  slug: dtn-weather-events-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: On demand Winds Aloft data via API
  name: DTN Winds Aloft API
  phrasing_intents:
  - id: getV1Windsaloft
    intent: Get winds aloft for a flight level
    question: What wind speed and direction are forecast for a flight level over a region?
  phrasing_ops: 1
  slug: dtn-winds-aloft-api
- baseURL: https://weather.api.dtn.com
  baseurl_source: declared
  description: On demand Zulu (Icing) AIRMETs via API
  name: DTN Zulu (Icing) AIRMET API
  phrasing_intents:
  - id: getV1ZuluAirmets
    intent: Get active icing AIRMETs
    question: What icing AIRMETs are currently in effect?
  phrasing_ops: 1
  slug: dtn-zulu-icing-airmet-api
- baseURL: https://point-forecast.weather.mg
  baseurl_source: declared
  description: Endpoints for the api/catalog resources
  name: DTN APIs API
  phrasing_intents:
  - id: getV1Apis
    intent: List all APIs on the system
    question: Which APIs are published on the system?
  - id: getV1ApisBySlug
    intent: Get an API by slug
    question: How do I look up an API by its slug?
  - id: getV1ApisBySlugSpecByVersion
    intent: Get an API's specification for a version
    question: Where do I get the OpenAPI spec for a specific version of an API?
  - id: getV1ApisBySlugChangelogByVersion
    intent: Get an API's changelog for a version
    question: What changed in a particular version of an API?
  - id: patchV1ApisBySlugVersionsById
    intent: Update an API version's spec or changelog link
    question: How do I point an API version's spec at a new link?
  phrasing_ops: 5
  slug: dtn-apis-api
- baseURL: https://point-forecast.weather.mg
  baseurl_source: declared
  description: Returns layers and layer groups.
  name: DTN Catalog API
  phrasing_intents:
  - id: getApiCatalog
    intent: List APIs in the developer portal catalog
    question: Which APIs are listed in the developer portal catalog?
  - id: getCatalog
    intent: List layers and groups in a map catalog
    question: What map layers and groups are available in the DTN Map Tile Layer Catalog?
  - id: getCatalogId
    intent: List groups and layers in a catalog
    question: Which groups and layers belong to a specific catalog?
  phrasing_ops: 3
  slug: dtn-catalog-api
- baseURL: https://wxbulletin.api.dtn.com
  baseurl_source: declared
  description: The the Agency Bulletin API (ABA) is designed around two major endpoints, each offering unique functionalities tailored to your diverse weather bulletin data needs. Whether you require forecast and hi
  name: DTN Endpoints API
  phrasing_intents:
  - id: get_bulletins_v2_bulletins_get
    intent: List active weather bulletins
    question: What weather bulletins are active for a country right now?
  - id: get_metadata_v2_metadata_get
    intent: List bulletin metadata by country
    question: Which weather events does a national agency publish in a given language?
  - id: get_metadata_dtn_v2_metadata_dtn_get
    intent: Look up a DTN weather event
    question: What does a particular DTN event code mean?
  - id: get_v1_stream
    intent: Stream weather bulletins for a location
    question: Can I get the latest weather bulletins for a city over WebSocket?
  - id: sunMoon
    intent: Get sunrise, sunset and moon phase
    question: When does the sun rise and set at a location?
  - id: dailyClimatology
    intent: Get daily climatology for a location
    question: What are the average daily temperatures for a location over ten years?
  - id: parameters
    intent: List environmental parameters
    question: What environmental parameters do the endpoints support?
  - id: marineConditions
    intent: Get marine conditions for a point
    question: What wind and wave conditions are forecast for a point at sea?
  phrasing_ops: 21
  slug: dtn-endpoints-api
- baseURL: https://aviation.api.dtn.com
  baseurl_source: declared
  description: Utility endpoints used by K8s
  name: DTN Health API
  phrasing_intents:
  - id: getV1HealthCheck
    intent: Check the service health with the v1 endpoint
    question: Is the service up using the v1 health check?
  - id: healthCheck
    intent: Check service health at the plain path
    question: Can I ping the service health at the plain /health-check path?
  - id: liveness
    intent: Check liveness for Kubernetes
    question: Is the service alive according to Kubernetes?
  - id: readiness
    intent: Check readiness for Kubernetes
    question: Is the service ready to accept traffic?
  - id: healthCheck
    intent: Check the service health
    question: Is the service up?
  - id: getV1HealthCheck
    intent: Get the v1 health check report
    question: Can I get a v1 health check report?
  phrasing_ops: 6
  slug: dtn-health-api
- baseURL: https://eei.dtn.com
  baseurl_source: declared
  description: The Health Check API from DTN — 1 operation(s) for health check.
  name: DTN Health Check API
  phrasing_intents:
  - id: healthCheck
    intent: Check the API service health
    question: Is the API service up and responding?
  phrasing_ops: 1
  slug: dtn-health-check-api
- baseURL: https://pxweb.dtn.com
  baseurl_source: declared
  description: The Information API from DTN — 5 operation(s) for information.
  name: DTN Information API
  phrasing_intents:
  - id: symbolSearch
    intent: Search symbols by keyword
    question: How do I find symbols whose description matches a keyword?
  - id: getMarketHours
    intent: Get trading hours for a symbol
    question: When is a given symbol open for trading?
  - id: getNamedRegions
    intent: List predefined regions
    question: Which predefined regions are available for predictions?
  - id: getRegionFips
    intent: Get FIPS counties in a region
    question: Which counties are in a predefined region?
  - id: getStateFips
    intent: Get FIPS counties in a state
    question: Which counties are in a given state?
  phrasing_ops: 5
  slug: dtn-information-api
- baseURL: https://digitalcommerce-integrations.dtn.com
  baseurl_source: declared
  description: The Orders API from DTN — 3 operation(s) for orders.
  name: DTN Orders API
  phrasing_intents:
  - id: getSpotOrders
    intent: List prompt (spot) orders
    question: Which prompt orders were placed between two dates?
  - id: getForwardOrders
    intent: List forward contracts
    question: What forward contracts are scheduled for a date range?
  - id: updateOrder
    intent: Update an order
    question: How do I change the quantity or lifting end date of an order?
  phrasing_ops: 3
  slug: dtn-orders-api
- baseURL: https://climatology.api.dtn.com
  baseurl_source: declared
  description: This API offers climatological data for any numerical month and day, including leap day (February 29). It’s possible to aggregate certain parameters over multiple days. To request an aggregation, just
  name: DTN Parameters API
  phrasing_intents:
  - id: getRoot
    intent: Get the root of the climatology API
    question: What does the root of the climatology API return?
  - id: getV1Parameters
    intent: List lightning strike parameters (v1)
    question: What properties does each lightning strike parameter have in the v1 API?
  - id: getParametersV2
    intent: List climatology parameters (v2)
    question: Which climatology parameters are available in the v2 API?
  phrasing_ops: 3
  slug: dtn-parameters-api
artifact_total: 221
asyncapis:
- description: Faithful AsyncAPI rendering of DTN's Agency Bulletin WebSocket API, which streams global weather agency bulletins in real time over a WebSocket upgrade (HTTP 101). Derived from the provider's publishe
  name: DTN Agency Bulletin WebSocket API (event surface)
  slug: dtn-agency-bulletin-websocket-asyncapi
- description: Faithful AsyncAPI rendering of DTN's Lightning Stream API, which delivers lightning strikes as a continuous HTTP stream (chunked delivery). Derived from the provider's published OpenAPI (openapi/dtn-l
  name: DTN Lightning Stream API (event surface)
  slug: dtn-lightning-stream-asyncapi
collections:
- collection_type: open
  name: Agency Bulletin API
  slug: open-dtn-agency-bulletin-api
- collection_type: open
  name: Agency Bulletin WebSocket API
  slug: open-dtn-agency-bulletin-websocket-api
- collection_type: open
  name: Agency Bulletin API
  slug: open-dtn-alerting-api
- collection_type: open
  name: DTN Astronomical API
  slug: open-dtn-astronomical-api
- collection_type: open
  name: DTN Climatology API
  slug: open-dtn-climatology-api
- collection_type: open
  name: Developer Portal Backend APIs
  slug: open-dtn-developer-portal-api
- collection_type: open
  name: External Orders Microservice
  slug: open-dtn-digital-commerce-orders
- collection_type: open
  name: Energy Sales & Marketing - Integrations Service
  slug: open-dtn-energy-digital-commerce-integrations-api
- collection_type: open
  name: Energy Event Index Customer API
  slug: open-dtn-energy-event-index-api
- collection_type: open
  name: DTN Aviation Enhanced Flight Hazards (EFH) API
  slug: open-dtn-enhanced-flight-hazards-api
- collection_type: open
  name: DTN Farm Intelligence API
  slug: open-dtn-farm-intel-api
- collection_type: open
  name: PXWeb Market Data API
  slug: open-dtn-financial-market-data
- collection_type: open
  name: DTN Lightning API
  slug: open-dtn-lightning-api
- collection_type: open
  name: DTN Lightning Stream API
  slug: open-dtn-lightning-websocket
- collection_type: open
  name: DTN Map Tile API
  slug: open-dtn-map-tile-api
- collection_type: open
  name: DTN Marine Weather API
  slug: open-dtn-marine-weather-api
- collection_type: open
  name: DTN METAR API
  slug: open-dtn-metars-api
- collection_type: open
  name: Aviation NOTAM API
  slug: open-dtn-notams-api
- collection_type: open
  name: DTN Observation API
  slug: open-dtn-observation-api
- collection_type: open
  name: Pavement Conditions API
  slug: open-dtn-pavement-conditions-api
- collection_type: open
  name: DTN PIREP API
  slug: open-dtn-pireps-api
- collection_type: open
  name: DTN Precipitation API
  slug: open-dtn-precipitation-api
- collection_type: open
  name: DTN Probabilistic Weather API
  slug: open-dtn-probabilistic-api
- collection_type: open
  name: RadarScope Radar Data
  slug: open-dtn-radarscope-radar-products
- collection_type: open
  name: Refined Fuels USMD API
  slug: open-dtn-refined-fuels-demand
- collection_type: open
  name: DTN Renewables API
  slug: open-dtn-renewables-api
- collection_type: open
  name: Vessel Insight Subscription API
  slug: open-dtn-shipping-api
- collection_type: open
  name: DTN Aviation SIGMET/AIRMET API
  slug: open-dtn-sigmets-airmets
- collection_type: open
  name: DTN Soil Conditions API V1
  slug: open-dtn-soil-api
- collection_type: open
  name: Storm Impact Analytics API
  slug: open-dtn-storm-impact-analytics
- collection_type: open
  name: Storm Risk Analytics API
  slug: open-dtn-storm-risk-analytics-api
- collection_type: open
  name: DTN TAF API
  slug: open-dtn-tafs-api
- collection_type: open
  name: DTN Tropical Cyclone API
  slug: open-dtn-tropical-api
- collection_type: open
  name: DTN Weather Conditions API
  slug: open-dtn-weather-conditions-api
- collection_type: open
  name: DTN Weather Conditions API
  slug: open-dtn-weather-conditions
- collection_type: open
  name: DTN Aviation Full API
  slug: open-dtn-websocket-api
- collection_type: open
  name: DTN Winds Aloft API
  slug: open-dtn-windsaloft-api
common:
- group: design
  href: https://artifacts.apis.io/dtn/rules/dtn-rules.yml
  title: ''
  type: Spectral
  url: rules/dtn-rules.yml
- group: design
  href: https://artifacts.apis.io/dtn/rules/dtn-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/dtn-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/dtn/json-ld/dtn-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dtn-context.jsonld
- group: design
  href: https://artifacts.apis.io/dtn/vocabulary/dtn-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dtn-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/dtn/hosts/dtn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dtn-hosts.yml
- group: build
  href: https://artifacts.apis.io/dtn/integrations/dtn-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dtn-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dtn/vendors/dtn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dtn-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://tims.dtn.com/Security/Accounts/Login
- group: company
  title: ''
  type: Newsroom
  url: https://www.dtn.com/resources/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.dtn.com/about-us/leadership/
- group: commercial
  href: https://artifacts.apis.io/dtn/plans/dtn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dtn-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dtn/rate-limits/dtn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dtn-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dtn/finops/dtn-finops.yml
  title: ''
  type: FinOps
  url: finops/dtn-finops.yml
- group: other
  href: https://artifacts.apis.io/dtn/capabilities/dtn-capability-edges.yml
  title: DTN Business Capability Map
  type: CapabilityMap
  url: capabilities/dtn-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/dtn/overview
- group: agent
  href: https://artifacts.apis.io/dtn/agentic-access/dtn-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dtn-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dtn/authentication/dtn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dtn-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dtn/scopes/dtn-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dtn-scopes.yml
- group: auth
  href: https://artifacts.apis.io/dtn/security/dtn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dtn-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dtnllc
- group: company
  title: ''
  type: Website
  url: https://www.dtn.com/
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/dtn/refs/heads/main/openapi/dtn-weather-conditions-api-openapi.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/dtn/refs/heads/main/json-schema/dtn-weather-observation-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/dtn/refs/heads/main/json-ld/dtn-context.jsonld
- group: start
  title: ''
  type: Portal
  url: https://devportal.dtn.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.dtn.com/resources/api-data-integrations/
- group: docs
  title: ''
  type: Reference
  url: https://api.weather.mg/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dtn.com/subscription-agreement-standard-terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dtn.com/wp-content/uploads/2020/04/DTN-External-Privacy-Statement.pdf
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dtn.com/weather/
- group: company
  title: ''
  type: Blog
  url: https://www.dtn.com/feed/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dtn.com/
- group: operate
  href: https://artifacts.apis.io/dtn/changelog/dtn-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dtn-changelog.yml
- group: design
  href: https://artifacts.apis.io/dtn/lifecycle/dtn-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dtn-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dtn/conformance/dtn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dtn-conformance.yml
- group: design
  href: https://artifacts.apis.io/dtn/conventions/dtn-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dtn-conventions.yml
- group: design
  href: https://artifacts.apis.io/dtn/errors/dtn-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dtn-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dtn/data-model/dtn-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dtn-data-model.yml
- group: agent
  href: https://artifacts.apis.io/dtn/mcp/dtn-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/dtn-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dtn/llms/dtn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dtn-llms.txt
- group: agent
  href: https://artifacts.apis.io/dtn/well-known/dtn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dtn-well-known.yml
- group: docs
  href: https://artifacts.apis.io/dtn/asyncapi/dtn-lightning-stream-asyncapi.yml
  title: DTN Lightning Stream (generated from published OpenAPI)
  type: AsyncAPI
  url: asyncapi/dtn-lightning-stream-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/dtn/asyncapi/dtn-agency-bulletin-websocket-asyncapi.yml
  title: DTN Agency Bulletin WebSocket (generated from published OpenAPI)
  type: AsyncAPI
  url: asyncapi/dtn-agency-bulletin-websocket-asyncapi.yml
- group: other
  href: https://artifacts.apis.io/dtn/overlays/dtn-weather-conditions-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dtn-weather-conditions-api-overlay.yaml
- group: start
  href: https://artifacts.apis.io/dtn/sandbox/dtn-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dtn-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/dtn/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: Postman
  url: https://dev-portal-api.prd.coreservices.zones.dtn.com/v1/apis/dtn-weather-conditions-api/postman-collection/2.2.0
- group: operate
  title: ''
  type: Support
  url: https://www.dtn.com/contact-us/
- group: docs
  title: ''
  type: APIReference
  url: https://devportal.dtn.com/catalog
- group: commercial
  href: https://artifacts.apis.io/dtn/terms/dtn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dtn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dtn/privacy/dtn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dtn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dtn/eligibility/dtn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dtn-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dtn/data-license/dtn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dtn-data-license.yml
created: '2026-05-01'
description: DTN is an operational intelligence company delivering weather, agriculture, energy, and commodity market data through a catalog of 36 published APIs on its developer portal. Coverage spans current conditions, point and probabilistic forecasts, 30-year station observation history, lightning, radar and map tiles, tropical cyclones, marine weather, aviation weather (METARs, TAFs, NOTAMs, PIREPs, SIGMETs, flight hazards), soil conditions, renewables production forecasting, refined fuels, and Prophet X commodity market data. All APIs authenticate with OAuth2 client credentials via the DTN Auth and Identity Service, publish OpenAPI specs and Postman collections, and stream real-time data over WebSocket and HTTP streaming surfaces.
finops:
- has_sources: true
  method: generated
  name: DTN Finops
  primary_unit: ''
  service_category: Weather & Industry Data
  slug: dtn-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dtn.png
json_schemas:
- name: APIs grouped by category
  property_count: 0
  slug: dtn-api-list-grouped-by-cat
- name: APIs
  property_count: 0
  slug: dtn-api-list
- name: Schema for an API
  property_count: 12
  slug: dtn-api
- name: Schema for an API specs version
  property_count: 9
  slug: dtn-api-version
- name: Catalog
  property_count: 0
  slug: dtn-catalog
- name: County
  property_count: 3
  slug: dtn-county
- name: Crop
  property_count: 2
  slug: dtn-crop
- name: CurrentConditionsResponse
  property_count: 4
  slug: dtn-current-conditions-response
- name: DailyCoverages
  property_count: 0
  slug: dtn-daily-coverages
- name: DailyForecastResponse
  property_count: 3
  slug: dtn-daily-forecast-response
- name: DailyHistory
  property_count: 12
  slug: dtn-daily-history
- name: DailyPADDs
  property_count: 0
  slug: dtn-daily-padds
- name: DailyRacks
  property_count: 0
  slug: dtn-daily-racks
- name: DirectionsResponse
  property_count: 2
  slug: dtn-directions-response
- name: eventFeatureCollection
  property_count: 2
  slug: dtn-event-feature-collection
- name: FeatureCollectionRoute
  property_count: 2
  slug: dtn-feature-collection-route
- name: featureCollection
  property_count: 2
  slug: dtn-feature-collection
- name: fips
  property_count: 8
  slug: dtn-fips
- name: ForwardCurve
  property_count: 8
  slug: dtn-forward-curve
- name: GeoJsonAlertResponse
  property_count: 3
  slug: dtn-geo-json-alert-response
- name: HourlyForecastResponse
  property_count: 4
  slug: dtn-hourly-forecast-response
- name: hourlyPrediction
  property_count: 7
  slug: dtn-hourly-prediction
- name: HoursSymbol
  property_count: 2
  slug: dtn-hours-symbol
- name: LandCrop
  property_count: 6
  slug: dtn-land-crop
- name: LandSearchResult
  property_count: 7
  slug: dtn-land-search-result
- name: LineStringRoute
  property_count: 2
  slug: dtn-line-string-route
- name: LogisticsResponse
  property_count: 2
  slug: dtn-logistics-response
- name: Meta
  property_count: 7
  slug: dtn-meta
- name: MetadataDTNResponse
  property_count: 2
  slug: dtn-metadata-dtnresponse
- name: MetadataResponse
  property_count: 2
  slug: dtn-metadata-response
- name: MinuteHistory
  property_count: 6
  slug: dtn-minute-history
- name: ObsDataRespModel
  property_count: 3
  slug: dtn-obs-data-resp-model
- name: ObservationsResponse
  property_count: 1
  slug: dtn-observations-response
- name: OptionSeries
  property_count: 3
  slug: dtn-option-series
- name: Pagination
  property_count: 2
  slug: dtn-pagination
- name: Parameter
  property_count: 7
  slug: dtn-parameter
- name: ParametersListResp
  property_count: 8
  slug: dtn-parameters-list-resp
- name: PavementConditionsResponse
  property_count: 2
  slug: dtn-pavement-conditions-response
- name: polygon
  property_count: 2
  slug: dtn-polygon
- name: Portfolio
  property_count: 5
  slug: dtn-portfolio
- name: PrecipitationForecastResponse
  property_count: 3
  slug: dtn-precipitation-forecast-response
- name: prediction
  property_count: 6
  slug: dtn-prediction
- name: PricingRulePut
  property_count: 6
  slug: dtn-pricing-rule-put
- name: PricingRule
  property_count: 7
  slug: dtn-pricing-rule
- name: ProducerDetail
  property_count: 12
  slug: dtn-producer-detail
- name: Producer
  property_count: 18
  slug: dtn-producer
- name: Quote
  property_count: 303
  slug: dtn-quote
- name: RequestToken
  property_count: 4
  slug: dtn-request-token
- name: RouteConditionsResponse
  property_count: 3
  slug: dtn-route-conditions-response
- name: RouteLogisticsResponse
  property_count: 3
  slug: dtn-route-logistics-response
- name: Segment
  property_count: 5
  slug: dtn-segment
- name: SetupBuyerRequestFailedItem
  property_count: 2
  slug: dtn-setup-buyer-request-failed-item
- name: SetupBuyerRequest
  property_count: 11
  slug: dtn-setup-buyer-request
- name: SetupBuyerRequestSuccessfulItem
  property_count: 3
  slug: dtn-setup-buyer-request-successful-item
- name: similarStorms
  property_count: 10
  slug: dtn-similar-storms
- name: State
  property_count: 2
  slug: dtn-state
- name: StationList
  property_count: 2
  slug: dtn-station-list
- name: StnDataRespModel
  property_count: 3
  slug: dtn-stn-data-resp-model
- name: SunMoon
  property_count: 3
  slug: dtn-sun-moon
- name: SupplierTerminalMonthlyCounts
  property_count: 0
  slug: dtn-supplier-terminal-monthly-counts
- name: SymbolSearchSymbol
  property_count: 3
  slug: dtn-symbol-search-symbol
- name: TerminalUpdate
  property_count: 3
  slug: dtn-terminal-update
- name: TickHistory
  property_count: 6
  slug: dtn-tick-history
- name: Token
  property_count: 2
  slug: dtn-token
- name: TropicalResponse
  property_count: 3
  slug: dtn-tropical-response
- name: VesselSubscriptionRequest
  property_count: 2
  slug: dtn-vessel-subscription-request
- name: VesselSubscriptionResponse
  property_count: 3
  slug: dtn-vessel-subscription-response
- name: weatherEventPredictions
  property_count: 7
  slug: dtn-weather-event-predictions
- name: weatherEvent
  property_count: 8
  slug: dtn-weather-event
- name: DTN Weather Observation
  property_count: 15
  slug: dtn-weather-observation
jsonld:
- class_count: 2
  name: Dtn Context
  property_count: 20
  slug: dtn-context
layout: provider
modified: '2026-09-16'
name: DTN
nav: Providers
network: true
overview: 'DTN publishes 39 API contracts, indexed on the [APIs.io](https://apis.io/) network as 99 APIs, including Account API, Agency API, Alerts API, and 96 more. Tagged areas include Weather, Agriculture, Energy, Market Data, and Aviation.


  The DTN catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  DTN''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, changelog, sandbox, and 46 more developer resources.'
plans:
- name: DTN Plans Pricing
  plan_count: 2
  slug: dtn-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: DTN Rate Limits
  slug: dtn-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: DTN — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: dtn-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: DTN API Rules
  rule_count: 62
  severity_counts:
    error: 31
    hint: 0
    info: 6
    warn: 25
  slug: dtn-rules
scopes:
- name: DTN Scopes
  scope_count: 1
  slug: dtn-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 13.2
      score: 29.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.06
  coverage:
    artifact_dirs: 45
    catalog_earned: 63.2
    catalog_earned_first_party: 0.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 65.5
    developer_ergonomics: 66.9
    discoverability: 82.1
    operational_transparency: 33.3
  previous_composite: 55.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 96.9
      derived: 0
      marker_coverage: 1.0
      total: 98
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 29.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dtn/dtn-2026-06-20T180300.png
security:
- kind: authentication
  name: DTN Authentication
  slug: dtn-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: DTN Domain Security
  slug: dtn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: get-current-conditions-and-forecast-weather-from-dtn
  slug: dtn-current-and-forecast-weather
  url: https://artifacts.apis.io/dtn/skills/dtn-current-and-forecast-weather.md
- name: pull-historical-station-observations-from-dtn
  slug: dtn-historical-station-observations
  url: https://artifacts.apis.io/dtn/skills/dtn-historical-station-observations.md
- name: Query commodity quotes and price history from DTN Market Data
  slug: dtn-market-data-quotes-and-history
  url: https://artifacts.apis.io/dtn/skills/dtn-market-data-quotes-and-history.md
slug: dtn
tags:
- Weather
- Agriculture
- Energy
- Market Data
- Aviation
- Marine
- Forecasting
- Observations
- Commodities
- Real-Time
website: https://www.dtn.com/
---
