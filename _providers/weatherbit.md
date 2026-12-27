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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 22.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Weatherbit Agentic Access
  operation_count: 17
  slug: weatherbit-agentic-access
  summary_line: 17 operations
api_count: 1
apis:
- description: Returns severe weather alerts issued by local meteorological agencies. Covers the USA (NOAA), EU nations and UK (Meteoalarm), Canada (Environment Canada), and China (China Meteorological Administratio
  name: Weatherbit Severe Weather Alerts API
  slug: weatherbit-severe-weather-alerts-api
- description: Provides accurate weather forecasts using high-resolution global and regional weather models. Includes 16-day daily, 240-hour hourly, and 60-minute precipitation nowcasts.
  name: Weatherbit Weather Forecast API
  slug: weatherbit-weather-forecast-api
- description: High-resolution historical weather data backed by over 120,000 weather stations and gridded datasets. Includes daily, hourly, and sub-hourly observations, climate normals, and gap-free data.
  name: Weatherbit Historical Weather API
  slug: weatherbit-historical-weather-api
- description: Agricultural weather data using the GLDAS re-analysis with global coverage at 0.25-degree resolution. Includes evapotranspiration, soil moisture, and crop-specific weather parameters.
  name: Weatherbit Ag-Weather API
  slug: weatherbit-ag-weather-api
- description: High-quality air quality data derived from global and regional air quality models. Tracks six major pollutants (PM2.5, PM10, O3, NO2, SO2, CO) plus pollen levels and mold. Includes current and 72-hour
  name: Weatherbit Air Quality API
  slug: weatherbit-air-quality-api
- baseURL: https://api.weatherbit.io/v2.0
  baseurl_source: declared
  description: The 16 Day / Daily Forecast API from Weatherbit — 1 operation(s) for 16 day / daily forecast.
  name: Weatherbit 16 Day / Daily Forecast API
  phrasing_intents:
  - id: getForecastDaily
    intent: Get a 16-day daily forecast for a location
    question: What will the weather be like in a city over the next 16 days?
  phrasing_ops: 1
  slug: weatherbit-16-day-daily-forecast-api
- baseURL: https://api.weatherbit.io/v2.0
  baseurl_source: declared
  description: The 240 Hour / Hourly Forecast API from Weatherbit — 1 operation(s) for 240 hour / hourly forecast.
  name: Weatherbit 240 Hour / Hourly Forecast API
  phrasing_intents:
  - id: getForecastHourly
    intent: Get an hourly weather forecast
    question: What will the weather be like hour by hour for the next 24 hours?
  phrasing_ops: 1
  slug: weatherbit-240-hour-hourly-forecast-api
- baseURL: https://api.weatherbit.io/v2.0
  baseurl_source: declared
  description: The 60 Minute Rain/Snow Nowcast API from Weatherbit — 1 operation(s) for 60 minute rain/snow nowcast.
  name: Weatherbit 60 Minute Rain/Snow Nowcast API
  phrasing_intents:
  - id: getForecastMinutely
    intent: Get a 60-minute precipitation forecast
    question: Will it rain or snow in the next hour where I am?
  phrasing_ops: 1
  slug: weatherbit-60-minute-rain-snow-nowcast-api
- baseURL: https://api.weatherbit.io/v2.0
  baseurl_source: declared
  description: The AgWeather Forecast API from Weatherbit — 1 operation(s) for agweather forecast.
  name: Weatherbit AgWeather Forecast API
  phrasing_intents:
  - id: getForecastAgweather
    intent: Get an agricultural weather forecast
    question: What weather conditions are forecast for a farm's location over a period?
  phrasing_ops: 1
  slug: weatherbit-agweather-forecast-api
- baseURL: https://api.weatherbit.io/v2.0
  baseurl_source: declared
  description: The Air Quality Forecast API from Weatherbit — 1 operation(s) for air quality forecast.
  name: Weatherbit Air Quality Forecast API
  phrasing_intents:
  - id: getForecastAirquality
    intent: Get a 72-hour air quality forecast
    question: What is the air quality forecast for a city over the next 72 hours?
  phrasing_ops: 1
  slug: weatherbit-air-quality-forecast-api
- baseURL: https://api.weatherbit.io/v2.0
  baseurl_source: declared
  description: The Alerts API from Weatherbit — 1 operation(s) for alerts.
  name: Weatherbit Alerts API
  phrasing_intents:
  - id: getAlerts
    intent: Get severe weather alerts for a location
    question: What severe weather alerts are issued for a city or postal code?
  phrasing_ops: 1
  slug: weatherbit-alerts-api
- baseURL: https://api.weatherbit.io/v2.0
  baseurl_source: declared
  description: The Bulk Downloads API from Weatherbit — 1 operation(s) for bulk downloads.
  name: Weatherbit Bulk Downloads API
  phrasing_intents:
  - id: getBulkFiles
    intent: Download a bulk weather dataset
    question: Can I download a pre-generated CSV.gz file of current weather data?
  phrasing_ops: 1
  slug: weatherbit-bulk-downloads-api
- baseURL: https://api.weatherbit.io/v2.0
  baseurl_source: declared
  description: The Climate Normals (Averages) API from Weatherbit — 1 operation(s) for climate normals (averages).
  name: Weatherbit Climate Normals (Averages) API
  phrasing_intents:
  - id: getNormals
    intent: Get climate normals for a location
    question: What is the average temperature for a city over a given period?
  phrasing_ops: 1
  slug: weatherbit-climate-normals-averages-api
- baseURL: https://api.weatherbit.io/v2.0
  baseurl_source: declared
  description: The Current Air Quality API from Weatherbit — 1 operation(s) for current air quality.
  name: Weatherbit Current Air Quality API
  phrasing_intents:
  - id: getCurrentAirquality
    intent: Get current air quality for a location
    question: What is the current air quality index for London?
  phrasing_ops: 1
  slug: weatherbit-current-air-quality-api
- baseURL: https://api.weatherbit.io/v2.0
  baseurl_source: declared
  description: The Current Weather Data API from Weatherbit — 1 operation(s) for current weather data.
  name: Weatherbit Current Weather Data API
  phrasing_intents:
  - id: getCurrent
    intent: Get the current weather for a location
    question: What is the current temperature and conditions at a given latitude and longitude?
  phrasing_ops: 1
  slug: weatherbit-current-weather-data-api
- baseURL: https://api.weatherbit.io/v2.0
  baseurl_source: declared
  description: The Daily Historical Weather Data API from Weatherbit — 1 operation(s) for daily historical weather data.
  name: Weatherbit Daily Historical Weather Data API
  phrasing_intents:
  - id: getHistoryDaily
    intent: Get daily historical weather for a location
    question: What were the daily weather observations for a city last year?
  phrasing_ops: 1
  slug: weatherbit-daily-historical-weather-data-api
- baseURL: https://api.weatherbit.io/v2.0
  baseurl_source: declared
  description: The Forecast Degree Day API API from Weatherbit — 1 operation(s) for forecast degree day api.
  name: Weatherbit Forecast Degree Day API
  phrasing_intents:
  - id: getForecastEnergy
    intent: Get an energy sector forecast
    question: Can I get degree days and solar radiation for a wind or solar farm location?
  phrasing_ops: 1
  slug: weatherbit-forecast-degree-day-api-api
- baseURL: https://api.weatherbit.io/v2.0
  baseurl_source: declared
  description: The Historical AgWeather Data API from Weatherbit — 1 operation(s) for historical agweather data.
  name: Weatherbit Historical AgWeather Data API
  phrasing_intents:
  - id: getHistoryAgweather
    intent: Get historical agricultural weather data
    question: What historical weather data is available for a farm's location?
  phrasing_ops: 1
  slug: weatherbit-historical-agweather-data-api
- baseURL: https://api.weatherbit.io/v2.0
  baseurl_source: declared
  description: The Historical Air Quality API from Weatherbit — 1 operation(s) for historical air quality.
  name: Weatherbit Historical Air Quality API
  phrasing_intents:
  - id: getHistoryAirquality
    intent: Get 72 hours of historical air quality
    question: What were the air quality levels over the last three days in a city?
  phrasing_ops: 1
  slug: weatherbit-historical-air-quality-api
- baseURL: https://api.weatherbit.io/v2.0
  baseurl_source: declared
  description: The Historical Degree Day API API from Weatherbit — 1 operation(s) for historical degree day api.
  name: Weatherbit Historical Degree Day API
  phrasing_intents:
  - id: getHistoryEnergy
    intent: Get degree-day energy history for a location
    question: How do I get heating and cooling degree days for a city over a date range?
  phrasing_ops: 1
  slug: weatherbit-historical-degree-day-api-api
- baseURL: https://api.weatherbit.io/v2.0
  baseurl_source: declared
  description: The Hourly Historical Weather Data API from Weatherbit — 1 operation(s) for hourly historical weather data.
  name: Weatherbit Hourly Historical Weather Data API
  phrasing_intents:
  - id: getHistoryHourly
    intent: Get hourly historical weather for a location
    question: What were the hourly weather observations at a city last week?
  phrasing_ops: 1
  slug: weatherbit-hourly-historical-weather-data-api
- baseURL: https://api.weatherbit.io/v2.0
  baseurl_source: declared
  description: The Sub-Hourly Historical Weather Data API from Weatherbit — 1 operation(s) for sub-hourly historical weather data.
  name: Weatherbit Sub-Hourly Historical Weather Data API
  phrasing_intents:
  - id: getHistorySubhourly
    intent: Get sub-hourly historical weather observations
    question: Can I get minute-by-minute historical weather observations for a location?
  phrasing_ops: 1
  slug: weatherbit-sub-hourly-historical-weather-data-api
artifact_total: 190
collections:
- collection_type: open
  name: Weatherbit - Interactive Swagger UI Documentation 16 Day / Daily Forecast API
  slug: open-weatherbit-16-day-daily-forecast-api
- collection_type: open
  name: Weatherbit - Interactive Swagger UI Documentation 16 Day / Daily Forecast 240 Hour / Hourly Forecast API
  slug: open-weatherbit-240-hour-hourly-forecast-api
- collection_type: open
  name: Weatherbit - Interactive Swagger UI Documentation 16 Day / Daily Forecast 60 Minute Rain/Snow Nowcast API
  slug: open-weatherbit-60-minute-rain-snow-nowcast-api
- collection_type: open
  name: Weatherbit - Interactive Swagger UI Documentation 16 Day / Daily Forecast AgWeather Forecast API
  slug: open-weatherbit-agweather-forecast-api
- collection_type: open
  name: Weatherbit - Interactive Swagger UI Documentation 16 Day / Daily Forecast Air Quality Forecast API
  slug: open-weatherbit-air-quality-forecast-api
- collection_type: open
  name: Weatherbit - Interactive Swagger UI Documentation 16 Day / Daily Forecast Alerts API
  slug: open-weatherbit-alerts-api
- collection_type: open
  name: Weatherbit - Interactive Swagger UI Documentation 16 Day / Daily Forecast Bulk Downloads API
  slug: open-weatherbit-bulk-downloads-api
- collection_type: open
  name: Weatherbit - Interactive Swagger UI Documentation 16 Day / Daily Forecast Climate Normals (Averages) API
  slug: open-weatherbit-climate-normals-averages-api
- collection_type: open
  name: Weatherbit - Interactive Swagger UI Documentation 16 Day / Daily Forecast Current Air Quality API
  slug: open-weatherbit-current-air-quality-api
- collection_type: open
  name: Weatherbit - Interactive Swagger UI Documentation 16 Day / Daily Forecast Current Weather Data API
  slug: open-weatherbit-current-weather-data-api
- collection_type: open
  name: Weatherbit - Interactive Swagger UI Documentation 16 Day / Daily Forecast Daily Historical Weather Data API
  slug: open-weatherbit-daily-historical-weather-data-api
- collection_type: open
  name: Weatherbit - Interactive Swagger UI Documentation 16 Day / Daily Forecast Forecast Degree Day API API
  slug: open-weatherbit-forecast-degree-day-api-api
- collection_type: open
  name: Weatherbit - Interactive Swagger UI Documentation 16 Day / Daily Forecast Historical AgWeather Data API
  slug: open-weatherbit-historical-agweather-data-api
- collection_type: open
  name: Weatherbit - Interactive Swagger UI Documentation 16 Day / Daily Forecast Historical Air Quality API
  slug: open-weatherbit-historical-air-quality-api
- collection_type: open
  name: Weatherbit - Interactive Swagger UI Documentation 16 Day / Daily Forecast Historical Degree Day API API
  slug: open-weatherbit-historical-degree-day-api-api
- collection_type: open
  name: Weatherbit - Interactive Swagger UI Documentation 16 Day / Daily Forecast Hourly Historical Weather Data API
  slug: open-weatherbit-hourly-historical-weather-data-api
- collection_type: open
  name: Weatherbit - Interactive Swagger UI Documentation 16 Day / Daily Forecast Sub-Hourly Historical Weather Data API
  slug: open-weatherbit-sub-hourly-historical-weather-data-api
common:
- group: other
  href: https://artifacts.apis.io/weatherbit/capabilities/weatherbit-capability-edges.yml
  title: Weatherbit Business Capability Map
  type: CapabilityMap
  url: capabilities/weatherbit-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/weatherbit/rate-limits/weatherbit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/weatherbit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/weatherbit/finops/weatherbit-finops.yml
  title: ''
  type: FinOps
  url: finops/weatherbit-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.weatherbit.io/
- group: agent
  href: https://artifacts.apis.io/weatherbit/agentic-access/weatherbit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weatherbit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/weatherbit/security/weatherbit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weatherbit-domain-security.yml
- group: commercial
  title: ''
  type: Plans
  url: https://www.weatherbit.io/pricing
- group: other
  title: ''
  type: Features
  url: https://www.weatherbit.io/features
- group: operate
  title: ''
  type: FAQ
  url: https://help.weatherbit.io/faq/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.weatherbit.io/
- group: company
  title: ''
  type: Blog
  url: https://blog.weatherbit.io/
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://help.weatherbit.io/
- group: start
  title: ''
  type: Signup
  url: https://www.weatherbit.io/account/create
- group: start
  title: ''
  type: Login
  url: https://www.weatherbit.io/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.weatherbit.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.weatherbit.io/privacy
- group: operate
  title: ''
  type: Contact
  url: https://www.weatherbit.io/contact
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/weatherbit/weatherbit-python
- group: build
  title: Python SDK
  type: SDKs
  url: https://pypi.org/project/pyweatherbit/
- group: design
  href: https://artifacts.apis.io/weatherbit/rules/weatherbit-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/weatherbit-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/weatherbit/vocabulary/weatherbit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/weatherbit-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/weatherbit/terms/weatherbit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/weatherbit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/weatherbit/privacy/weatherbit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/weatherbit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/weatherbit/eligibility/weatherbit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/weatherbit-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/weatherbit/data-license/weatherbit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/weatherbit-data-license.yml
created: 2023/11/20
description: Weatherbit is a leading provider of weather data and forecasting services. They specialize in delivering accurate and up-to-date weather information to businesses and individuals around the world. Services include real-time current weather, 16-day daily and 240-hour hourly forecasts, historical weather data, severe alerts, air quality monitoring, agricultural weather, energy forecasts, and climate normals. Data is available globally via lat/lon, city name, postal code, and station ID.
examples:
- key_count: 0
  name: Weatherbit Alert Region Group Example
  slug: weatherbit-alert-region-group-example
- key_count: 6
  name: Weatherbit Aq Current Example
  slug: weatherbit-aq-current-example
- key_count: 7
  name: Weatherbit Aq Current Group Example
  slug: weatherbit-aq-current-group-example
- key_count: 9
  name: Weatherbit Aq Hour Example
  slug: weatherbit-aq-hour-example
- key_count: 7
  name: Weatherbit Aq Hourly Example
  slug: weatherbit-aq-hourly-example
- key_count: 36
  name: Weatherbit Current Obs Example
  slug: weatherbit-current-obs-example
- key_count: 2
  name: Weatherbit Current Obs Group Example
  slug: weatherbit-current-obs-group-example
- key_count: 22
  name: Weatherbit Energy Obs Example
  slug: weatherbit-energy-obs-example
- key_count: 4
  name: Weatherbit Energy Obs Group Example
  slug: weatherbit-energy-obs-group-example
- key_count: 9
  name: Weatherbit Energy Obs Group Forecast Example
  slug: weatherbit-energy-obs-group-forecast-example
- key_count: 15
  name: Weatherbit Energy Obs Series Example
  slug: weatherbit-energy-obs-series-example
- key_count: 2
  name: Weatherbit Error Example
  slug: weatherbit-error-example
- key_count: 7
  name: Weatherbit Fc Minutely Example
  slug: weatherbit-fc-minutely-example
- key_count: 6
  name: Weatherbit Fc Minutely Ob Example
  slug: weatherbit-fc-minutely-ob-example
- key_count: 3
  name: Weatherbit Forecast Ag Example
  slug: weatherbit-forecast-ag-example
- key_count: 30
  name: Weatherbit Forecast Ag Obj Example
  slug: weatherbit-forecast-ag-obj-example
- key_count: 7
  name: Weatherbit Forecast Day Example
  slug: weatherbit-forecast-day-example
- key_count: 30
  name: Weatherbit Forecast Example
  slug: weatherbit-forecast-example
- key_count: 27
  name: Weatherbit Forecast Hour Example
  slug: weatherbit-forecast-hour-example
- key_count: 7
  name: Weatherbit Forecast Hourly Example
  slug: weatherbit-forecast-hourly-example
- key_count: 3
  name: Weatherbit History Ag Example
  slug: weatherbit-history-ag-example
- key_count: 32
  name: Weatherbit History Ag Obj Example
  slug: weatherbit-history-ag-obj-example
- key_count: 8
  name: Weatherbit History Day Example
  slug: weatherbit-history-day-example
- key_count: 28
  name: Weatherbit History Day Obj Example
  slug: weatherbit-history-day-obj-example
- key_count: 8
  name: Weatherbit History Example
  slug: weatherbit-history-example
- key_count: 27
  name: Weatherbit History Obj Example
  slug: weatherbit-history-obj-example
- key_count: 8
  name: Weatherbit History Subhourly Example
  slug: weatherbit-history-subhourly-example
- key_count: 26
  name: Weatherbit History Subhourly Obj Example
  slug: weatherbit-history-subhourly-obj-example
- key_count: 3
  name: Weatherbit Normals Example
  slug: weatherbit-normals-example
- key_count: 9
  name: Weatherbit Normals Obj Example
  slug: weatherbit-normals-obj-example
- key_count: 3
  name: Weatherbit Weather Alert Example
  slug: weatherbit-weather-alert-example
- key_count: 9
  name: Weatherbit Weather Alert Group Example
  slug: weatherbit-weather-alert-group-example
features:
- description: Live observations updated every 5-30 minutes from global weather station network.
  name: Current Weather
- description: High-accuracy daily forecasts for up to 16 days ahead using state-of-the-art weather models.
  name: 16-Day Daily Forecasts
- description: Detailed hourly forecasts for up to 10 days (240 hours) ahead.
  name: 240-Hour Hourly Forecasts
- description: Real-time severe weather alerts from official agencies in the US, EU, Canada, and China.
  name: Severe Weather Alerts
- description: Gap-free historical weather data going back decades using ML and statistical backfilling.
  name: Historical Weather Data
- description: Current and forecast air quality data tracking PM2.5, PM10, O3, NO2, SO2, CO, and pollen levels.
  name: Air Quality Monitoring
- description: Specialized agricultural weather data including evapotranspiration, soil moisture, and growing degree days.
  name: Agricultural Weather
- description: Energy sector weather forecasts including heating and cooling degree days.
  name: Energy Forecasts
- description: 1991-2020 climate normals at 9km resolution for historical comparison.
  name: Climate Normals
- description: Access data by lat/lon, city name, city ID, station ID, ICAO code, or postal code.
  name: Multiple Lookup Methods
finops:
- has_sources: true
  method: generated
  name: Weatherbit Finops
  primary_unit: ''
  service_category: Weather Data API
  slug: weatherbit-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/weatherbit.png
integrations:
- description: Official Python SDK available on PyPI (pyweatherbit)
  name: Python
- description: RESTful JSON API compatible with any programming language
  name: REST API
json_schemas:
- name: AlertRegionGroup
  property_count: 0
  slug: weatherbit-alert-region-group
- name: AlertRegionGroup
  property_count: 0
  slug: weatherbit-alertregiongroup
- name: AQCurrentGroup
  property_count: 7
  slug: weatherbit-aq-current-group
- name: AQCurrent
  property_count: 6
  slug: weatherbit-aq-current
- name: AQHour
  property_count: 9
  slug: weatherbit-aq-hour
- name: AQHourly
  property_count: 7
  slug: weatherbit-aq-hourly
- name: AQCurrent
  property_count: 6
  slug: weatherbit-aqcurrent
- name: AQCurrentGroup
  property_count: 7
  slug: weatherbit-aqcurrentgroup
- name: AQHour
  property_count: 9
  slug: weatherbit-aqhour
- name: AQHourly
  property_count: 7
  slug: weatherbit-aqhourly
- name: CurrentObsGroup
  property_count: 2
  slug: weatherbit-current-obs-group
- name: CurrentObs
  property_count: 36
  slug: weatherbit-current-obs
- name: CurrentObs
  property_count: 36
  slug: weatherbit-currentobs
- name: CurrentObsGroup
  property_count: 2
  slug: weatherbit-currentobsgroup
- name: EnergyObsGroupForecast
  property_count: 9
  slug: weatherbit-energy-obs-group-forecast
- name: EnergyObsGroup
  property_count: 4
  slug: weatherbit-energy-obs-group
- name: EnergyObs
  property_count: 22
  slug: weatherbit-energy-obs
- name: EnergyObsSeries
  property_count: 15
  slug: weatherbit-energy-obs-series
- name: EnergyObs
  property_count: 22
  slug: weatherbit-energyobs
- name: EnergyObsGroup
  property_count: 4
  slug: weatherbit-energyobsgroup
- name: EnergyObsGroupForecast
  property_count: 9
  slug: weatherbit-energyobsgroupforecast
- name: EnergyObsSeries
  property_count: 15
  slug: weatherbit-energyobsseries
- name: Error
  property_count: 2
  slug: weatherbit-error
- name: FCMinutelyOb
  property_count: 6
  slug: weatherbit-fc-minutely-ob
- name: FCMinutely
  property_count: 7
  slug: weatherbit-fc-minutely
- name: FCMinutely
  property_count: 7
  slug: weatherbit-fcminutely
- name: FCMinutelyOb
  property_count: 6
  slug: weatherbit-fcminutelyob
- name: ForecastAGObj
  property_count: 30
  slug: weatherbit-forecast-ag-obj
- name: ForecastAG
  property_count: 3
  slug: weatherbit-forecast-ag
- name: ForecastDay
  property_count: 7
  slug: weatherbit-forecast-day
- name: ForecastHour
  property_count: 27
  slug: weatherbit-forecast-hour
- name: ForecastHourly
  property_count: 7
  slug: weatherbit-forecast-hourly
- name: Forecast
  property_count: 30
  slug: weatherbit-forecast
- name: ForecastAG
  property_count: 3
  slug: weatherbit-forecastag
- name: ForecastAGObj
  property_count: 30
  slug: weatherbit-forecastagobj
- name: ForecastDay
  property_count: 7
  slug: weatherbit-forecastday
- name: ForecastHour
  property_count: 27
  slug: weatherbit-forecasthour
- name: ForecastHourly
  property_count: 7
  slug: weatherbit-forecasthourly
- name: HistoryAGObj
  property_count: 32
  slug: weatherbit-history-ag-obj
- name: HistoryAG
  property_count: 3
  slug: weatherbit-history-ag
- name: HistoryDayObj
  property_count: 28
  slug: weatherbit-history-day-obj
- name: HistoryDay
  property_count: 8
  slug: weatherbit-history-day
- name: HistoryObj
  property_count: 27
  slug: weatherbit-history-obj
- name: History
  property_count: 8
  slug: weatherbit-history
- name: HistorySubhourlyObj
  property_count: 26
  slug: weatherbit-history-subhourly-obj
- name: HistorySubhourly
  property_count: 8
  slug: weatherbit-history-subhourly
- name: HistoryAG
  property_count: 3
  slug: weatherbit-historyag
- name: HistoryAGObj
  property_count: 32
  slug: weatherbit-historyagobj
- name: HistoryDay
  property_count: 8
  slug: weatherbit-historyday
- name: HistoryDayObj
  property_count: 28
  slug: weatherbit-historydayobj
- name: HistoryObj
  property_count: 27
  slug: weatherbit-historyobj
- name: HistorySubhourly
  property_count: 8
  slug: weatherbit-historysubhourly
- name: HistorySubhourlyObj
  property_count: 26
  slug: weatherbit-historysubhourlyobj
- name: NormalsObj
  property_count: 9
  slug: weatherbit-normals-obj
- name: Normals
  property_count: 3
  slug: weatherbit-normals
- name: NormalsObj
  property_count: 9
  slug: weatherbit-normalsobj
- name: WeatherAlertGroup
  property_count: 9
  slug: weatherbit-weather-alert-group
- name: WeatherAlert
  property_count: 3
  slug: weatherbit-weather-alert
- name: WeatherAlert
  property_count: 3
  slug: weatherbit-weatheralert
- name: WeatherAlertGroup
  property_count: 9
  slug: weatherbit-weatheralertgroup
json_structures:
- name: Weatherbit Alert Region Group Structure
  property_count: 0
  slug: weatherbit-alert-region-group-structure
- name: Weatherbit Aq Current Group Structure
  property_count: 7
  slug: weatherbit-aq-current-group-structure
- name: Weatherbit Aq Current Structure
  property_count: 6
  slug: weatherbit-aq-current-structure
- name: Weatherbit Aq Hour Structure
  property_count: 9
  slug: weatherbit-aq-hour-structure
- name: Weatherbit Aq Hourly Structure
  property_count: 7
  slug: weatherbit-aq-hourly-structure
- name: Weatherbit Current Obs Group Structure
  property_count: 2
  slug: weatherbit-current-obs-group-structure
- name: Weatherbit Current Obs Structure
  property_count: 36
  slug: weatherbit-current-obs-structure
- name: Weatherbit Energy Obs Group Forecast Structure
  property_count: 9
  slug: weatherbit-energy-obs-group-forecast-structure
- name: Weatherbit Energy Obs Group Structure
  property_count: 4
  slug: weatherbit-energy-obs-group-structure
- name: Weatherbit Energy Obs Series Structure
  property_count: 15
  slug: weatherbit-energy-obs-series-structure
- name: Weatherbit Energy Obs Structure
  property_count: 22
  slug: weatherbit-energy-obs-structure
- name: Weatherbit Error Structure
  property_count: 2
  slug: weatherbit-error-structure
- name: Weatherbit Fc Minutely Ob Structure
  property_count: 6
  slug: weatherbit-fc-minutely-ob-structure
- name: Weatherbit Fc Minutely Structure
  property_count: 7
  slug: weatherbit-fc-minutely-structure
- name: Weatherbit Forecast Ag Obj Structure
  property_count: 30
  slug: weatherbit-forecast-ag-obj-structure
- name: Weatherbit Forecast Ag Structure
  property_count: 3
  slug: weatherbit-forecast-ag-structure
- name: Weatherbit Forecast Day Structure
  property_count: 7
  slug: weatherbit-forecast-day-structure
- name: Weatherbit Forecast Hour Structure
  property_count: 27
  slug: weatherbit-forecast-hour-structure
- name: Weatherbit Forecast Hourly Structure
  property_count: 7
  slug: weatherbit-forecast-hourly-structure
- name: Weatherbit Forecast Structure
  property_count: 30
  slug: weatherbit-forecast-structure
- name: Weatherbit History Ag Obj Structure
  property_count: 32
  slug: weatherbit-history-ag-obj-structure
- name: Weatherbit History Ag Structure
  property_count: 3
  slug: weatherbit-history-ag-structure
- name: Weatherbit History Day Obj Structure
  property_count: 28
  slug: weatherbit-history-day-obj-structure
- name: Weatherbit History Day Structure
  property_count: 8
  slug: weatherbit-history-day-structure
- name: Weatherbit History Obj Structure
  property_count: 27
  slug: weatherbit-history-obj-structure
- name: Weatherbit History Structure
  property_count: 8
  slug: weatherbit-history-structure
- name: Weatherbit History Subhourly Obj Structure
  property_count: 26
  slug: weatherbit-history-subhourly-obj-structure
- name: Weatherbit History Subhourly Structure
  property_count: 8
  slug: weatherbit-history-subhourly-structure
- name: Weatherbit Normals Obj Structure
  property_count: 9
  slug: weatherbit-normals-obj-structure
- name: Weatherbit Normals Structure
  property_count: 3
  slug: weatherbit-normals-structure
- name: Weatherbit Structure
  property_count: 0
  slug: weatherbit-structure
- name: Weatherbit Weather Alert Group Structure
  property_count: 9
  slug: weatherbit-weather-alert-group-structure
- name: Weatherbit Weather Alert Structure
  property_count: 3
  slug: weatherbit-weather-alert-structure
jsonld:
- class_count: 32
  name: Weatherbit Context
  property_count: 121
  slug: weatherbit-context
layout: provider
modified: '2026-09-16'
name: Weatherbit
nav: Providers
network: true
overview: 'Weatherbit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including 16 Day / Daily Forecast API, 240 Hour / Hourly Forecast API, 60 Minute Rain/Snow Nowcast API, and 19 more. Tagged areas include Weather, Forecasting, Historical Data, Air Quality, and Alerts.


  The Weatherbit catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Weatherbit''s developer surface includes FAQ, engineering blog, signup flow, and 22 more developer resources.'
plans:
- name: Weatherbit Plans Pricing
  plan_count: 6
  slug: weatherbit-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 10
  name: Weatherbit Rate Limits
  slug: weatherbit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Weatherbit — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: weatherbit-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Weatherbit API Rules
  rule_count: 24
  severity_counts:
    error: 6
    hint: 0
    info: 4
    warn: 14
  slug: weatherbit-spectral-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 40.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.86
  coverage:
    artifact_dirs: 25
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 27.3
    contract_quality: 55.3
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 40.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/weatherbit/weatherbit-2026-06-20T201311.png
security:
- kind: domain-security
  name: Weatherbit Domain Security
  slug: weatherbit-domain-security
  summary_line: TLSv1.3 · DMARC
slug: weatherbit
tags:
- Weather
- Forecasting
- Historical Data
- Air Quality
- Alerts
- Agricultural Weather
use_cases:
- description: Power consumer weather applications with accurate forecasts and real-time conditions.
  name: Mobile Weather Apps
- description: Optimize crop management with specialized agricultural weather forecasts and historical data.
  name: Agricultural Planning
- description: Use degree-day forecasts for energy demand prediction and grid management.
  name: Energy Management
- description: Monitor severe weather alerts for disaster preparedness and emergency response.
  name: Emergency Management
- description: Access historical and forecast weather data for risk assessment and claims processing.
  name: Insurance and Risk
- description: Optimize routing and operations based on weather forecasts and real-time conditions.
  name: Logistics and Transportation
website: https://www.weatherbit.io/
---
