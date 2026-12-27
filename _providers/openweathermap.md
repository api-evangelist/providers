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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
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
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: OpenWeatherMap Agentic Access
  operation_count: 44
  slug: openweathermap-agentic-access
  summary_line: 44 operations · 9 acting
api_count: 12
apis:
- baseURL: https://history.openweathermap.org/data/2.5/history
  baseurl_source: contract
  description: Accumulated temperature and precipitation totals for agriculture.
  name: OpenWeatherMap Accumulated Parameters API
  phrasing_intents:
  - id: getAccumulatedTemperature
    intent: Accumulate daily mean temperatures over a time window
    question: How many degree-days above a threshold accumulated at a location over a period?
  - id: getAccumulatedPrecipitation
    intent: Accumulate precipitation over a time window
    question: How much rain fell at a location over a time window?
  phrasing_ops: 2
  slug: openweathermap-accumulated-parameters-api
- baseURL: https://api.openweathermap.org/data/2.5
  baseurl_source: declared
  description: Current, forecast, and historical air pollution data with AQI.
  name: OpenWeatherMap Air Pollution API
  phrasing_intents:
  - id: getCurrentAirPollution
    intent: Get current air pollution for a location
    question: What is the current air quality index and pollutant levels at a given latitude and longitude?
  - id: getAirPollutionForecast
    intent: Get the next 5 days of air pollution forecast
    question: What does the air pollution forecast look like for the next five days at a location?
  - id: getAirPollutionHistory
    intent: Get historical air pollution data
    question: What were the air pollution levels at a location in the past?
  phrasing_ops: 3
  slug: openweathermap-air-pollution-api
- baseURL: https://api.openweathermap.org/data/2.5
  baseurl_source: declared
  description: Current weather data for any geographic coordinates worldwide.
  name: OpenWeatherMap Current Weather API
  phrasing_intents:
  - id: getCurrentWeather
    intent: Get current weather for a coordinate
    question: What is the current temperature and wind at a given latitude and longitude?
  phrasing_ops: 1
  slug: openweathermap-current-weather-api
- baseURL: https://api.openweathermap.org/data/2.5
  baseurl_source: declared
  description: Weather forecasts at multiple granularities and time horizons.
  name: OpenWeatherMap Forecast API
  phrasing_intents:
  - id: getForecastFiveDay
    intent: Get a 5-day 3-hour forecast
    question: Can I get 3-hourly weather for a location over the next 5 days?
  - id: getForecastHourly
    intent: Get a 4-day hourly forecast
    question: Can I get hourly weather for a location over the next 4 days?
  - id: getForecastDaily
    intent: Get a 16-day daily forecast
    question: Can I get daily high and low temperatures for a location over 16 days?
  - id: getForecastClimate
    intent: Get a 30-day climatic forecast
    question: Can I get a 30-day climatic forecast for a location?
  phrasing_ops: 4
  slug: openweathermap-forecast-api
- baseURL: https://api.openweathermap.org/geo/1.0
  baseurl_source: contract
  description: Direct and reverse geocoding between location names and coordinates.
  name: OpenWeatherMap Geocoding API
  phrasing_intents:
  - id: getDirectGeocoding
    intent: Geocode a city name to coordinates
    question: How do I get latitude and longitude for a city name?
  - id: getZipGeocoding
    intent: Geocode a zip code to coordinates
    question: What are the coordinates of a US zip code?
  - id: getReverseGeocoding
    intent: Get place names from coordinates
    question: How do I find the city name for a latitude and longitude?
  phrasing_ops: 3
  slug: openweathermap-geocoding-api
- baseURL: https://history.openweathermap.org/data/2.5
  baseurl_source: contract
  description: Historical weather records by coordinate with hourly granularity.
  name: OpenWeatherMap History API
  phrasing_intents:
  - id: getHistoricalWeatherCity
    intent: Get hourly historical weather for a location
    question: How do I pull hourly weather history for a city from a past date?
  phrasing_ops: 1
  slug: openweathermap-history-api
- baseURL: https://api.openweathermap.org/data/3.0
  baseurl_source: contract
  description: Submit and retrieve aggregated weather station measurements.
  name: OpenWeatherMap Measurements API
  phrasing_intents:
  - id: getMeasurements
    intent: Get aggregated measurements from a station
    question: How do I pull minute, hour or day readings from my weather station?
  - id: postMeasurements
    intent: Submit measurements from a weather station
    question: How do I send weather readings from a personal weather station?
  phrasing_ops: 2
  slug: openweathermap-measurements-api
- baseURL: https://api.openweathermap.org/data/4.0/onecall
  baseurl_source: contract
  description: Unified timeline API with current, forecast, and historical weather plus alerts.
  name: OpenWeatherMap One Call API
  phrasing_intents:
  - id: getOneCallCurrent
    intent: Get current weather for a location
    question: What is the current temperature and wind at a given latitude and longitude?
  - id: getOneCallTimelineOneMinute
    intent: Get minute-by-minute precipitation forecast
    question: Can I get a minute-by-minute precipitation forecast for the next hour?
  - id: getOneCallTimelineFifteenMinute
    intent: Get 15-minute weather timeline
    question: Can I get weather forecasts every 15 minutes for the next 20 hours?
  - id: getOneCallTimelineHour
    intent: Get hourly weather history and forecast
    question: Can I get hourly weather data going back 47 years and forecasting the next 48 hours?
  - id: getOneCallTimelineDay
    intent: Get daily weather aggregates
    question: Can I get daily weather summaries with moon phase and sunrise/sunset?
  - id: getOneCallAlert
    intent: Get a weather alert
    question: Can I look up the details of one weather alert by its ID?
  - id: getOneCall
    intent: Get current and forecast weather for a location
    question: Can I get current weather, hourly forecast and daily forecast for a place in one call?
  - id: getOneCallTimemachine
    intent: Get historical weather for a timestamp
    question: Can I pull historical weather for a location at a specific past time?
  phrasing_ops: 8
  slug: openweathermap-one-call-api
- baseURL: https://api.openweathermap.org
  baseurl_source: contract
  description: Route weather, road surface state, and alerts for a track of waypoints.
  name: OpenWeatherMap Road Risk API
  phrasing_intents:
  - id: postRoadRisk
    intent: Get weather and road risk for a track
    question: How do I get road surface state and weather for a sequence of GPS waypoints?
  phrasing_ops: 1
  slug: openweathermap-road-risk-api
- baseURL: https://api.openweathermap.org/energy/2.0
  baseurl_source: contract
  description: Solar irradiance values for clear and cloudy sky models.
  name: OpenWeatherMap Solar Irradiance API
  phrasing_intents:
  - id: getSolarIrradianceIntervalData
    intent: Get solar irradiance for a date
    question: How much solar irradiance did a location get on a given day?
  phrasing_ops: 1
  slug: openweathermap-solar-irradiance-api
- baseURL: https://api.openweathermap.org/energy/2.0
  baseurl_source: contract
  description: Manage modeled locations and solar panel configurations and retrieve power output.
  name: OpenWeatherMap Solar Panels API
  phrasing_intents:
  - id: listSolarLocations
    intent: List modeled solar locations
    question: Which locations have solar irradiance models configured for us?
  - id: createSolarLocation
    intent: Create a modeled solar location
    question: How do I add a new modeled location for solar energy?
  - id: getSolarLocation
    intent: Retrieve a modeled solar location
    question: What coordinates and type does a modeled location have?
  - id: deleteSolarLocation
    intent: Delete a modeled solar location
    question: How do I remove a modeled solar location?
  - id: listSolarPanels
    intent: List solar panels at a location
    question: Which solar panels are installed at a modeled location?
  - id: createSolarPanel
    intent: Add a solar panel to a location
    question: How do I add a solar panel with a specific tilt and azimuth?
  - id: getSolarPanel
    intent: Retrieve a solar panel
    question: What are the configuration settings of one solar panel?
  - id: deleteSolarPanel
    intent: Delete a solar panel
    question: How do I remove a solar panel from a location?
  phrasing_ops: 9
  slug: openweathermap-solar-panels-api
- baseURL: https://api.openweathermap.org/data/3.0
  baseurl_source: contract
  description: Register, retrieve, update, and delete personal weather stations.
  name: OpenWeatherMap Stations API
  phrasing_intents:
  - id: listStations
    intent: List my weather stations
    question: Which weather stations have I registered?
  - id: createStation
    intent: Register a weather station
    question: How do I register my own weather station?
  - id: getStation
    intent: Get a weather station
    question: What are the details of one weather station?
  - id: updateStation
    intent: Update a weather station
    question: Can I change the name or location of an existing station?
  - id: deleteStation
    intent: Delete a weather station
    question: How do I remove a weather station I no longer use?
  phrasing_ops: 5
  slug: openweathermap-stations-api
- baseURL: https://history.openweathermap.org/data/2.5
  baseurl_source: contract
  description: Long-term statistical weather aggregates for any global location.
  name: OpenWeatherMap Statistical Weather API
  phrasing_intents:
  - id: getStatisticalAggregatedYear
    intent: Get yearly weather statistics for a location
    question: What were the average temperatures and wind speeds for every day of the year at a location?
  - id: getStatisticalAggregatedMonth
    intent: Get monthly weather statistics for a location
    question: What were the average temperature and precipitation for a month at a location?
  - id: getStatisticalAggregatedDay
    intent: Get daily weather stats for a day
    question: What was the average temperature for a specific day last year?
  phrasing_ops: 3
  slug: openweathermap-statistical-weather-api
- baseURL: https://tile.openweathermap.org
  baseurl_source: contract
  description: Weather layer tile service for map overlays.
  name: OpenWeatherMap Weather Maps API
  phrasing_intents:
  - id: getWeatherMapTile
    intent: Get a weather map tile
    question: How do I get a cloud or wind map tile for a Leaflet map?
  phrasing_ops: 1
  slug: openweathermap-weather-maps-api
arazzos:
- description: Geocode a city name, then fetch current air pollution and its hourly forecast.
  name: OpenWeatherMap Air Quality By City
  slug: openweathermap-air-quality-by-city-workflow
- description: From raw coordinates, gather current weather, One Call current conditions, and air pollution.
  name: OpenWeatherMap Coordinate Weather And Air Snapshot
  slug: openweathermap-coordinate-weather-and-air-snapshot-workflow
- description: Geocode a city, then fetch historical air pollution for a window and the current reading.
  name: OpenWeatherMap Historical Air Pollution Window
  slug: openweathermap-historical-air-pollution-window-workflow
- description: Geocode a city name, then fetch current weather and a five day forecast for it.
  name: OpenWeatherMap Locate And Report Current Weather
  slug: openweathermap-locate-and-report-current-weather-workflow
- description: Geocode a city, then stack hourly, daily, and climatic forecasts for it.
  name: OpenWeatherMap Multi Horizon Forecast
  slug: openweathermap-multi-horizon-forecast-workflow
- description: Turn coordinates into a place name, then fetch current weather and One Call conditions.
  name: OpenWeatherMap Reverse Geocode Weather
  slug: openweathermap-reverse-geocode-weather-workflow
- description: Geocode a city, read its current weather, then fetch a matching weather map tile.
  name: OpenWeatherMap Weather Map Overlay Context
  slug: openweathermap-weather-map-overlay-context-workflow
- description: Resolve a zip or postal code to coordinates, then return five day and sixteen day forecasts.
  name: OpenWeatherMap Zip To Forecast
  slug: openweathermap-zip-to-forecast-workflow
artifact_total: 124
collections:
- collection_type: postman
  name: OpenWeatherMap Accumulated Parameters API
  slug: postman-openweathermap-accumulated-parameters
- collection_type: postman
  name: OpenWeatherMap Air Pollution API
  slug: postman-openweathermap-air-pollution
- collection_type: postman
  name: OpenWeatherMap Current Weather Data API
  slug: postman-openweathermap-current-weather
- collection_type: postman
  name: OpenWeatherMap Forecast APIs
  slug: postman-openweathermap-forecast
- collection_type: postman
  name: OpenWeatherMap Geocoding API
  slug: postman-openweathermap-geocoding
- collection_type: postman
  name: OpenWeatherMap Historical Weather API
  slug: postman-openweathermap-history
- collection_type: postman
  name: OpenWeatherMap One Call API 4.0
  slug: postman-openweathermap-one-call
- collection_type: postman
  name: OpenWeatherMap Road Risk API
  slug: postman-openweathermap-road-risk
- collection_type: postman
  name: OpenWeatherMap Solar Energy APIs
  slug: postman-openweathermap-solar
- collection_type: postman
  name: OpenWeatherMap Statistical Weather API
  slug: postman-openweathermap-statistical-weather
- collection_type: postman
  name: OpenWeatherMap Weather Maps 1.0 API
  slug: postman-openweathermap-weather-maps
- collection_type: postman
  name: OpenWeatherMap Weather Stations API
  slug: postman-openweathermap-weather-stations
- collection_type: open
  name: OpenWeatherMap Accumulated Parameters API
  slug: open-openweathermap-accumulated-parameters-api
- collection_type: open
  name: OpenWeatherMap Accumulated Parameters API
  slug: open-openweathermap-accumulated-parameters
- collection_type: open
  name: OpenWeatherMap Accumulated Parameters Air Pollution API
  slug: open-openweathermap-air-pollution-api
- collection_type: open
  name: OpenWeatherMap Air Pollution API
  slug: open-openweathermap-air-pollution
- collection_type: open
  name: OpenWeatherMap Accumulated Parameters Current Weather API
  slug: open-openweathermap-current-weather-api
- collection_type: open
  name: OpenWeatherMap Current Weather Data API
  slug: open-openweathermap-current-weather
- collection_type: open
  name: OpenWeatherMap Accumulated Parameters Forecast API
  slug: open-openweathermap-forecast-api
- collection_type: open
  name: OpenWeatherMap Forecast APIs
  slug: open-openweathermap-forecast
- collection_type: open
  name: OpenWeatherMap Accumulated Parameters Geocoding API
  slug: open-openweathermap-geocoding-api
- collection_type: open
  name: OpenWeatherMap Geocoding API
  slug: open-openweathermap-geocoding
- collection_type: open
  name: OpenWeatherMap Accumulated Parameters History API
  slug: open-openweathermap-history-api
- collection_type: open
  name: OpenWeatherMap Historical Weather API
  slug: open-openweathermap-history
- collection_type: open
  name: OpenWeatherMap Accumulated Parameters Measurements API
  slug: open-openweathermap-measurements-api
- collection_type: open
  name: OpenWeatherMap Accumulated Parameters One Call API
  slug: open-openweathermap-one-call-api
- collection_type: open
  name: OpenWeatherMap One Call API 4.0
  slug: open-openweathermap-one-call
- collection_type: open
  name: OpenWeatherMap Accumulated Parameters Road Risk API
  slug: open-openweathermap-road-risk-api
- collection_type: open
  name: OpenWeatherMap Road Risk API
  slug: open-openweathermap-road-risk
- collection_type: open
  name: OpenWeatherMap Accumulated Parameters Solar Irradiance API
  slug: open-openweathermap-solar-irradiance-api
- collection_type: open
  name: OpenWeatherMap Accumulated Parameters Solar Panels API
  slug: open-openweathermap-solar-panels-api
- collection_type: open
  name: OpenWeatherMap Solar Energy APIs
  slug: open-openweathermap-solar
- collection_type: open
  name: OpenWeatherMap Accumulated Parameters Stations API
  slug: open-openweathermap-stations-api
- collection_type: open
  name: OpenWeatherMap Accumulated Parameters Statistical Weather API
  slug: open-openweathermap-statistical-weather-api
- collection_type: open
  name: OpenWeatherMap Statistical Weather API
  slug: open-openweathermap-statistical-weather
- collection_type: open
  name: OpenWeatherMap Accumulated Parameters Weather Maps API
  slug: open-openweathermap-weather-maps-api
- collection_type: open
  name: OpenWeatherMap Weather Maps 1.0 API
  slug: open-openweathermap-weather-maps
- collection_type: open
  name: OpenWeatherMap Weather Stations API
  slug: open-openweathermap-weather-stations
common:
- group: build
  href: https://artifacts.apis.io/openweathermap/packages/openweathermap-packages.yml
  title: ''
  type: SDKs
  url: packages/openweathermap-packages.yml
- group: build
  href: https://artifacts.apis.io/openweathermap/packages/openweathermap-packages.yml
  title: ''
  type: Packages
  url: packages/openweathermap-packages.yml
- group: design
  href: https://artifacts.apis.io/openweathermap/rules/openweathermap-rules.yml
  title: ''
  type: Spectral
  url: rules/openweathermap-rules.yml
- group: design
  href: https://artifacts.apis.io/openweathermap/rules/openweathermap-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/openweathermap-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/openweathermap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/openweathermap/changelog/openweathermap-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openweathermap-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://openweathermap.org/faq
- group: agent
  href: https://artifacts.apis.io/openweathermap/mcp/openweathermap-hosted-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openweathermap-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/openweathermap/hosts/openweathermap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openweathermap-hosts.yml
- group: build
  href: https://artifacts.apis.io/openweathermap/integrations/openweathermap-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/openweathermap-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openweathermap/capabilities/openweathermap-capability-edges.yml
  title: OpenWeatherMap Business Capability Map
  type: CapabilityMap
  url: capabilities/openweathermap-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openweathermap/mcp/openweathermap-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/openweathermap-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/openweathermap/finops/openweathermap-finops.yml
  title: ''
  type: FinOps
  url: finops/openweathermap-finops.yml
- group: other
  href: https://artifacts.apis.io/openweathermap/overlays/openweathermap-accumulated-parameters-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/openweathermap-accumulated-parameters-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/openweathermap/agentic-access/openweathermap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openweathermap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openweathermap/security/openweathermap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openweathermap-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openweathermap/authentication/openweathermap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openweathermap-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/openweathermap/overview
- group: design
  href: https://artifacts.apis.io/openweathermap/arazzo/openweathermap-air-quality-by-city-workflow.yml
  title: OpenWeatherMap Air Quality By City
  type: Arazzo
  url: arazzo/openweathermap-air-quality-by-city-workflow.yml
- group: design
  href: https://artifacts.apis.io/openweathermap/arazzo/openweathermap-coordinate-weather-and-air-snapshot-workflow.yml
  title: OpenWeatherMap Coordinate Weather And Air Snapshot
  type: Arazzo
  url: arazzo/openweathermap-coordinate-weather-and-air-snapshot-workflow.yml
- group: design
  href: https://artifacts.apis.io/openweathermap/arazzo/openweathermap-historical-air-pollution-window-workflow.yml
  title: OpenWeatherMap Historical Air Pollution Window
  type: Arazzo
  url: arazzo/openweathermap-historical-air-pollution-window-workflow.yml
- group: design
  href: https://artifacts.apis.io/openweathermap/arazzo/openweathermap-locate-and-report-current-weather-workflow.yml
  title: OpenWeatherMap Locate And Report Current Weather
  type: Arazzo
  url: arazzo/openweathermap-locate-and-report-current-weather-workflow.yml
- group: design
  href: https://artifacts.apis.io/openweathermap/arazzo/openweathermap-multi-horizon-forecast-workflow.yml
  title: OpenWeatherMap Multi Horizon Forecast
  type: Arazzo
  url: arazzo/openweathermap-multi-horizon-forecast-workflow.yml
- group: design
  href: https://artifacts.apis.io/openweathermap/arazzo/openweathermap-reverse-geocode-weather-workflow.yml
  title: OpenWeatherMap Reverse Geocode Weather
  type: Arazzo
  url: arazzo/openweathermap-reverse-geocode-weather-workflow.yml
- group: design
  href: https://artifacts.apis.io/openweathermap/arazzo/openweathermap-weather-map-overlay-context-workflow.yml
  title: OpenWeatherMap Weather Map Overlay Context
  type: Arazzo
  url: arazzo/openweathermap-weather-map-overlay-context-workflow.yml
- group: design
  href: https://artifacts.apis.io/openweathermap/arazzo/openweathermap-zip-to-forecast-workflow.yml
  title: OpenWeatherMap Zip To Forecast
  type: Arazzo
  url: arazzo/openweathermap-zip-to-forecast-workflow.yml
- group: company
  title: Website
  type: Website
  url: https://openweathermap.org/
- group: start
  title: API Catalog
  type: DeveloperPortal
  url: https://openweathermap.org/api
- group: start
  title: Getting Started Guide
  type: GettingStarted
  url: https://openweathermap.org/guide
- group: docs
  title: API Reference
  type: APIReference
  url: https://openweathermap.org/api
- group: auth
  title: How to Start Working with the API
  type: Authentication
  url: https://openweathermap.org/appid
- group: start
  title: Sign Up
  type: Signup
  url: https://home.openweathermap.org/users/sign_up
- group: start
  title: Sign In
  type: Login
  url: https://home.openweathermap.org/users/sign_in
- group: start
  title: Weather Dashboard
  type: Console
  url: https://dashboard.openweather.co.uk/
- group: commercial
  title: Pricing
  type: Pricing
  url: https://openweathermap.org/price
- group: commercial
  href: https://artifacts.apis.io/openweathermap/plans/openweathermap-plans-pricing.yml
  title: Plans and Pricing
  type: Plans
  url: plans/openweathermap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openweathermap/rate-limits/openweathermap-rate-limits.yml
  title: Rate Limits
  type: RateLimits
  url: rate-limits/openweathermap-rate-limits.yml
- group: other
  title: Marketplace
  type: Marketplace
  url: https://openweathermap.org/marketplace
- group: company
  title: Blog
  type: Blog
  url: https://openweather.co.uk/blog
- group: operate
  title: FAQ
  type: FAQ
  url: https://openweathermap.org/faq
- group: operate
  title: Support Centre
  type: Support
  url: https://openweathermap.org/support-centre
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://openweather.co.uk/privacy-policy
- group: build
  title: OpenWeatherMap GitHub Organization
  type: GitHubOrganization
  url: https://github.com/OpenWeatherMap
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/openweathermap
- group: design
  href: https://artifacts.apis.io/openweathermap/rules/openweathermap-rules.yml
  title: Spectral Ruleset
  type: SpectralRules
  url: rules/openweathermap-rules.yml
- group: design
  href: https://artifacts.apis.io/openweathermap/vocabulary/openweathermap-vocabulary.yml
  title: Vocabulary
  type: Vocabulary
  url: vocabulary/openweathermap-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openweathermap/json-ld/openweathermap-context.jsonld
  title: JSON-LD Context
  type: JSONLD
  url: json-ld/openweathermap-context.jsonld
- group: other
  title: Kubernetes Custom Resources
  type: KubernetesCRD
  url: ''
- group: build
  title: Packages and SDKs
  type: Tools
  url: ''
- group: agent
  href: https://artifacts.apis.io/openweathermap/well-known/openweathermap-well-known.yml
  title: Well-Known Discovery
  type: WellKnown
  url: well-known/openweathermap-well-known.yml
- group: agent
  href: https://artifacts.apis.io/openweathermap/mcp/openweathermap-mcp.yml
  title: MCP Server (candidate)
  type: X-MCPServerCandidate
  url: mcp/openweathermap-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openweathermap/llms/openweathermap-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/openweathermap-llms.txt
- group: design
  href: https://artifacts.apis.io/openweathermap/conformance/openweathermap-conformance.yml
  title: Standards Conformance
  type: Conformance
  url: conformance/openweathermap-conformance.yml
- group: design
  href: https://artifacts.apis.io/openweathermap/errors/openweathermap-problem-types.yml
  title: Error Catalog
  type: ErrorCatalog
  url: errors/openweathermap-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openweathermap/lifecycle/openweathermap-lifecycle.yml
  title: API Lifecycle
  type: Lifecycle
  url: lifecycle/openweathermap-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openweathermap/conventions/openweathermap-conventions.yml
  title: API Conventions
  type: Conventions
  url: conventions/openweathermap-conventions.yml
- group: design
  href: https://artifacts.apis.io/openweathermap/data-model/openweathermap-data-model.yml
  title: Data Model
  type: DataModel
  url: data-model/openweathermap-data-model.yml
- group: design
  href: https://artifacts.apis.io/openweathermap/components/openweathermap-components.yml
  title: Embedded Components
  type: Components
  url: components/openweathermap-components.yml
- group: docs
  title: Technology
  type: Documentation
  url: https://openweathermap.org/technology
- group: other
  href: https://artifacts.apis.io/openweathermap/privacy/openweathermap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openweathermap-privacy-policy.yml
created: '2026-05-28'
description: OpenWeather (operating openweathermap.org) is a global weather data platform delivering current weather, multi-horizon forecasts, historical archives, climate statistics, air pollution, solar irradiance, road risk, geocoding, and weather map tiles. Data is sourced from satellites, weather models, radars, and a worldwide network of weather stations, served through REST APIs across a freemium, multi-tier, and pay-per-call commercial model.
examples:
- key_count: 3
  name: Accumulated Temperature Example
  slug: accumulated-temperature-example
- key_count: 3
  name: Air Pollution Current Example
  slug: air-pollution-current-example
- key_count: 3
  name: Current Weather Example
  slug: current-weather-example
- key_count: 3
  name: Forecast Five Day Example
  slug: forecast-five-day-example
- key_count: 3
  name: Geocoding Direct Example
  slug: geocoding-direct-example
- key_count: 3
  name: History City Example
  slug: history-city-example
- key_count: 3
  name: One Call Current Example
  slug: one-call-current-example
- key_count: 3
  name: Road Risk Example
  slug: road-risk-example
- key_count: 3
  name: Solar Irradiance Interval Example
  slug: solar-irradiance-interval-example
- key_count: 3
  name: Statistical Month Example
  slug: statistical-month-example
- key_count: 3
  name: Weather Maps Tile Example
  slug: weather-maps-tile-example
- key_count: 3
  name: Weather Stations Create Example
  slug: weather-stations-create-example
features:
- description: Real-time and forecast weather for any latitude/longitude on Earth.
  name: Global Weather Coverage
- description: Over 47 years of historical weather observations available via History, One Call 4.0, and Statistical APIs.
  name: Long-Range Historical Archive
- description: AQI plus eight pollutant concentrations covering current, forecast, and historical air pollution.
  name: Air Quality Telemetry
- description: GHI, DNI, DHI irradiance and per-panel power output predictions for solar projects.
  name: Solar Energy Modeling
- description: Direct integration with Leaflet, OpenLayers, and Google Maps via raster tile layers.
  name: Map Tile Overlays
- description: First 1,000 daily One Call requests free; additional calls billed per call for flexible cost control.
  name: Pay-Per-Call One Call 4.0
- description: Free, Startup, Developer, Professional, Expert, and Enterprise tiers tuned for varying volume and SLA.
  name: Multi-Tier Subscriptions
- description: Register stations, submit measurements, and retrieve aggregated readings.
  name: Personal Weather Stations
- description: Per-waypoint weather and road surface state with severity-tagged alerts for routing.
  name: Road and Route Risk
- description: Forecast and condition text returned in 40 plus languages.
  name: Multi-Lingual Output
finops:
- has_sources: true
  method: derived
  name: OpenWeatherMap Finops
  primary_unit: location
  service_category: ''
  slug: openweathermap-finops
  template: false
image: https://openweathermap.org/themes/openweathermap/assets/img/logo_white_cropped.png
integrations:
- description: Weather Maps 1.0 tile layers render directly inside Leaflet maps.
  name: Leaflet
- description: Tile layers compatible with OpenLayers raster sources.
  name: OpenLayers
- description: Weather tiles can be added as overlays in Google Maps.
  name: Google Maps
- description: OpenWeather integration is a first-class weather provider in the Home Assistant ecosystem.
  name: Home Assistant
- description: Numerous community Node-RED nodes wrap the OpenWeather APIs.
  name: Node-RED
- description: REST connectors and community templates ingest OpenWeather data for analytics dashboards.
  name: Power BI and Tableau
- description: Multiple community MCP servers (NimbleBrainInc, robertn702, fgladisch, jezweb, SaintDoresh, tristau) expose OpenWeather data to MCP-compatible agents and Claude.
  name: Model Context Protocol Servers
- description: ForecastSkill and OpenWeather API Automation skills add weather capabilities to Claude Code workflows.
  name: Claude Code Skills
json_schemas:
- name: OpenWeatherMap Air Pollution
  property_count: 2
  slug: openweathermap-air-pollution
- name: OpenWeatherMap Current Weather
  property_count: 14
  slug: openweathermap-current-weather
- name: OpenWeatherMap Forecast Item
  property_count: 9
  slug: openweathermap-forecast
- name: OpenWeatherMap Geocoding Result
  property_count: 7
  slug: openweathermap-geocoding
- name: OpenWeatherMap Weather Station
  property_count: 9
  slug: openweathermap-station
json_structures:
- name: OpenWeatherMap Air Pollution Structure
  property_count: 0
  slug: openweathermap-air-pollution-structure
- name: OpenWeatherMap Current Weather Structure
  property_count: 0
  slug: openweathermap-current-weather-structure
- name: OpenWeatherMap Geocoding Structure
  property_count: 0
  slug: openweathermap-geocoding-structure
jsonld:
- class_count: 32
  name: Openweathermap Context
  property_count: 12
  slug: openweathermap-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.openweathermap.org.
  name: OpenWeatherMap MCP Server
  slug: openweathermap-hosted-mcp-yml
modified: '2026-06-20'
name: OpenWeatherMap
nav: Providers
network: true
overview: 'OpenWeatherMap publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Accumulated Parameters API, Air Pollution API, Current Weather API, and 11 more. Tagged areas include Weather, Forecast, Climate, Air Pollution, and Air Quality.


  The OpenWeatherMap catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  OpenWeatherMap''s developer surface includes changelog, authentication, getting-started guide, API reference, signup flow, developer console, pricing, and 51 more developer resources.'
plans:
- name: OpenWeatherMap Plans Pricing
  plan_count: 15
  slug: openweathermap-plans-pricing
- name: OpenWeatherMap Price Estimates
  plan_count: 0
  slug: openweathermap-price-estimates
random_paper: 24
rate_limits:
- limit_count: 12
  name: OpenWeatherMap Rate Limits
  slug: openweathermap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: OpenWeatherMap — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: openweathermap-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: OpenWeatherMap API Rules
  rule_count: 11
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 10
  slug: openweathermap-rules
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.14
  coverage:
    artifact_dirs: 45
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 77.0
    developer_ergonomics: 72.7
    discoverability: 80.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openweathermap/openweathermap-2026-06-20T191055.png
security:
- kind: authentication
  name: OpenWeatherMap Authentication
  slug: openweathermap-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: OpenWeatherMap Domain Security
  slug: openweathermap-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: openweathermap-measurements-workflow
  slug: openweathermap-measurements-workflow
  url: https://artifacts.apis.io/openweathermap/skills/openweathermap-measurements-workflow.md
- name: openweathermap-solar-panel-setup
  slug: openweathermap-solar-panel-setup
  url: https://artifacts.apis.io/openweathermap/skills/openweathermap-solar-panel-setup.md
- name: openweathermap-station-management
  slug: openweathermap-station-management
  url: https://artifacts.apis.io/openweathermap/skills/openweathermap-station-management.md
slug: openweathermap
solutions:
- description: OpenWeather's geospatial platform for working with weather grids and time series.
  name: VANE Geospatial Platform
- description: OpenWeather's open-source multidimensional array storage engine used internally for weather time series.
  name: Deker Storage Engine
- description: Bulk history, forecast, solar, and tile downloads for analytics and ML pipelines.
  name: Marketplace Bulk Data
- description: Contractual SLAs with dedicated account management and data residency options.
  name: Enterprise SLAs
tags:
- Weather
- Forecast
- Climate
- Air Pollution
- Air Quality
- Solar
- Geocoding
- History
- Maps
- Road Risk
- Public APIs
- Forecasting
use_cases:
- description: Power mobile and web weather apps with current, forecast, and alert data.
  name: Consumer Weather Apps
- description: Use Road Risk and forecast data to optimize fleet routing and arrival times.
  name: Logistics and Routing
- description: Forecast solar generation and demand with solar irradiance and panel energy prediction APIs.
  name: Energy and Utilities
- description: Use accumulated temperature and precipitation data to inform irrigation, planting, and harvest decisions.
  name: Agriculture
- description: Combine historical and statistical weather with air quality and road risk to underwrite and adjudicate claims.
  name: Insurance and Risk
- description: Surface AQI and pollutant concentrations in civic dashboards and citizen notification systems.
  name: Smart City and Air Quality
- description: Embed weather data in trip planning, ski resort, sailing, and outdoor recreation experiences.
  name: Outdoor and Travel
- description: Use high-frequency forecast and wind data for flight planning and marine operations.
  name: Aviation and Maritime
website: https://openweathermap.org/
---
