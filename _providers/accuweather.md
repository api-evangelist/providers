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
    auth_clarity: bearer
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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: AccuWeather Agentic Access
  operation_count: 21
  slug: accuweather-agentic-access
  summary_line: 21 operations
api_count: 1
apis:
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The Active Storms API from AccuWeather — 1 operation(s) for active storms.
  name: AccuWeather Active Storms API
  phrasing_intents:
  - id: getApiActiveStormsByLocationKey
    intent: List active storms for a location
    question: What tropical storms are active near a given location?
  phrasing_ops: 1
  slug: accuweather-active-storms-api
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The Ads API from AccuWeather — 1 operation(s) for ads.
  name: AccuWeather Ads API
  phrasing_intents:
  - id: getApiAdsByLocationKey
    intent: Get ad data for ad slots at a location
    question: Which ad slots are available at a given location key?
  phrasing_ops: 1
  slug: accuweather-ads-api
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The Autocomplete API from AccuWeather — 1 operation(s) for autocomplete.
  name: AccuWeather Autocomplete API
  phrasing_intents:
  - id: getApiAutocomplete
    intent: Autocomplete a location name
    question: How do I suggest city names as a user types a location?
  phrasing_ops: 1
  slug: accuweather-autocomplete-api
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The Current API from AccuWeather — 1 operation(s) for current.
  name: AccuWeather Current API
  phrasing_intents:
  - id: getApiCurrentByLocationKey
    intent: Get the latest weather for a location
    question: What is the current temperature and conditions for a city?
  phrasing_ops: 1
  slug: accuweather-current-api
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The Current Conditions API from AccuWeather — 1 operation(s) for current conditions.
  name: AccuWeather Current Conditions API
  phrasing_intents:
  - id: getApiCurrentConditionsByLocationKey
    intent: Get current weather conditions for a location
    question: What is the current weather like for a city or location key?
  phrasing_ops: 1
  slug: accuweather-current-conditions-api
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The Daily API from AccuWeather — 1 operation(s) for daily.
  name: AccuWeather Daily API
  phrasing_intents:
  - id: getApiDailyByLocationKey
    intent: Get the daily forecast for a location
    question: What will the weather be like each day at a location?
  phrasing_ops: 1
  slug: accuweather-daily-api
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The Daily Indices API from AccuWeather — 1 operation(s) for daily indices.
  name: AccuWeather Daily Indices API
  phrasing_intents:
  - id: getApiDailyIndicesByLocationKey
    intent: Get daily weather indices for a location
    question: What daily weather indices are available for a location key?
  phrasing_ops: 1
  slug: accuweather-daily-indices-api
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The Favorite API from AccuWeather — 1 operation(s) for favorite.
  name: AccuWeather Favorite API
  phrasing_intents:
  - id: getApiFavorite
    intent: Resolve the user's favorite location
    question: How does the weather app decide which location is my favorite?
  phrasing_ops: 1
  slug: accuweather-favorite-api
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The Hourly API from AccuWeather — 1 operation(s) for hourly.
  name: AccuWeather Hourly API
  phrasing_intents:
  - id: getApiHourlyByLocationKey
    intent: Get the hourly forecast for a location
    question: What will the weather be like hour by hour at a location?
  phrasing_ops: 1
  slug: accuweather-hourly-api
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The Hourlyaq API from AccuWeather — 1 operation(s) for hourlyaq.
  name: AccuWeather Hourlyaq API
  phrasing_intents:
  - id: getApiHourlyaqByLocationKey
    intent: Get hourly air quality for a location
    question: What is the hourly air quality forecast for a city?
  phrasing_ops: 1
  slug: accuweather-hourlyaq-api
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The Minutecast API from AccuWeather — 1 operation(s) for minutecast.
  name: AccuWeather Minutecast API
  phrasing_intents:
  - id: getApiMinutecastByLocationKey
    intent: Get a minute-by-minute forecast for a location
    question: What will the weather be like minute by minute at a location over the next hour?
  phrasing_ops: 1
  slug: accuweather-minutecast-api
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The Partner API from AccuWeather — 1 operation(s) for partner.
  name: AccuWeather Partner API
  phrasing_intents:
  - id: getApiPartnerByLocationKey
    intent: Get the partner for a location
    question: Which partner is configured for a given location key?
  phrasing_ops: 1
  slug: accuweather-partner-api
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The Raine API from AccuWeather — 1 operation(s) for raine.
  name: AccuWeather Raine API
  phrasing_intents:
  - id: getApiRaine
    intent: Get the Raine configuration for a page
    question: How do I get the Raine configuration for a page?
  phrasing_ops: 1
  slug: accuweather-raine-api
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The Resolve Location API from AccuWeather — 1 operation(s) for resolve location.
  name: AccuWeather Resolve Location API
  phrasing_intents:
  - id: getApiResolveLocation
    intent: Resolve a location by name or coordinates
    question: How do I get the location key for a city by its name?
  phrasing_ops: 1
  slug: accuweather-resolve-location-api
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The Resolve Location Redirect API from AccuWeather — 1 operation(s) for resolve location redirect.
  name: AccuWeather Resolve Location Redirect API
  phrasing_intents:
  - id: getApiResolveLocationRedirect
    intent: Resolve a location to a location key
    question: How do I get an AccuWeather location key for a postal code?
  phrasing_ops: 1
  slug: accuweather-resolve-location-redirect-api
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The StaticMap API from AccuWeather — 1 operation(s) for staticmap.
  name: AccuWeather StaticMap API
  phrasing_intents:
  - id: getApiStaticMapByLocationKey
    intent: Get a static map for a location
    question: Can I get a static map showing the latest weather for a city?
  phrasing_ops: 1
  slug: accuweather-staticmap-api
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The Storm API from AccuWeather — 1 operation(s) for storm.
  name: AccuWeather Storm API
  phrasing_intents:
  - id: getApiStormByYearByBasinIdByDepressionNumber
    intent: Get a specific storm's data
    question: How do I look up one storm by its depression number in a basin?
  phrasing_ops: 1
  slug: accuweather-storm-api
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The Test API from AccuWeather — 1 operation(s) for test.
  name: AccuWeather Test API
  phrasing_intents:
  - id: getApiTestLinkedScope
    intent: Get the linked scope for testing
    question: What scope is my test linked to?
  phrasing_ops: 1
  slug: accuweather-test-api
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The Tropical API from AccuWeather — 1 operation(s) for tropical.
  name: AccuWeather Tropical API
  phrasing_intents:
  - id: getApiTropicalByLocationKey
    intent: Get the latest tropical weather for a location
    question: What tropical weather is happening right now at a location?
  phrasing_ops: 1
  slug: accuweather-tropical-api
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The Wintercast API from AccuWeather — 1 operation(s) for wintercast.
  name: AccuWeather Wintercast API
  phrasing_intents:
  - id: getApiWintercastByLocationKey
    intent: Get the latest winter weather forecast for a location
    question: What is the latest winter forecast for a location?
  phrasing_ops: 1
  slug: accuweather-wintercast-api
- baseURL: https://dataservice.accuweather.com
  baseurl_source: declared
  description: The Air Quality API from AccuWeather — 1 operation(s) for air quality.
  name: AccuWeather Air Quality API
  phrasing_intents:
  - id: getApiAirQualityByLocationKey
    intent: Get current air quality for a location
    question: What is the current air quality index for a city?
  phrasing_ops: 1
  slug: accuweather-air-quality-api
artifact_total: 236
collections:
- collection_type: open
  name: AccuWeather One Active Storms API
  slug: open-accuweather-active-storms-api
- collection_type: open
  name: AccuWeather One Active Storms Ads API
  slug: open-accuweather-ads-api
- collection_type: open
  name: AccuWeather One Active Storms AirQuality API
  slug: open-accuweather-airquality-api
- collection_type: open
  name: AccuWeather One Active Storms Autocomplete API
  slug: open-accuweather-autocomplete-api
- collection_type: open
  name: AccuWeather One Active Storms Current API
  slug: open-accuweather-current-api
- collection_type: open
  name: AccuWeather One Active Storms Current Conditions API
  slug: open-accuweather-current-conditions-api
- collection_type: open
  name: AccuWeather One Active Storms Daily API
  slug: open-accuweather-daily-api
- collection_type: open
  name: AccuWeather One Active Storms Daily Indices API
  slug: open-accuweather-daily-indices-api
- collection_type: open
  name: AccuWeather One Active Storms Favorite API
  slug: open-accuweather-favorite-api
- collection_type: open
  name: AccuWeather One Active Storms Hourly API
  slug: open-accuweather-hourly-api
- collection_type: open
  name: AccuWeather One Active Storms Hourlyaq API
  slug: open-accuweather-hourlyaq-api
- collection_type: open
  name: AccuWeather One Active Storms Minutecast API
  slug: open-accuweather-minutecast-api
- collection_type: open
  name: AccuWeather One Active Storms Partner API
  slug: open-accuweather-partner-api
- collection_type: open
  name: AccuWeather One Active Storms Raine API
  slug: open-accuweather-raine-api
- collection_type: open
  name: AccuWeather One Active Storms Resolve Location API
  slug: open-accuweather-resolve-location-api
- collection_type: open
  name: AccuWeather One Active Storms Resolve Location Redirect API
  slug: open-accuweather-resolve-location-redirect-api
- collection_type: open
  name: AccuWeather One Active Storms StaticMap API
  slug: open-accuweather-staticmap-api
- collection_type: open
  name: AccuWeather One Active Storms Storm API
  slug: open-accuweather-storm-api
- collection_type: open
  name: AccuWeather One Active Storms Test API
  slug: open-accuweather-test-api
- collection_type: open
  name: AccuWeather One Active Storms Tropical API
  slug: open-accuweather-tropical-api
- collection_type: open
  name: AccuWeather One Active Storms Wintercast API
  slug: open-accuweather-wintercast-api
common:
- group: other
  href: https://artifacts.apis.io/accuweather/capabilities/accuweather-capability-edges.yml
  title: AccuWeather Business Capability Map
  type: CapabilityMap
  url: capabilities/accuweather-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/accuweather/overview
- group: commercial
  href: https://artifacts.apis.io/accuweather/plans/accuweather-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/accuweather-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/accuweather/rate-limits/accuweather-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/accuweather-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/accuweather/finops/accuweather-finops.yml
  title: ''
  type: FinOps
  url: finops/accuweather-finops.yml
- group: company
  title: ''
  type: Website
  url: https://accuweather.com
- group: agent
  href: https://artifacts.apis.io/accuweather/agentic-access/accuweather-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/accuweather-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/accuweather/security/accuweather-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accuweather-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/accuweather
- group: start
  title: ''
  type: Portal
  url: https://developer.accuweather.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.accuweather.com/
- group: other
  title: ''
  type: BestPractices
  url: https://developer.accuweather.com/best-practices
- group: operate
  title: ''
  type: StatusPage
  url: https://status.accuweather.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.accuweather.com/legal
- group: operate
  title: ''
  type: FAQ
  url: https://developer.accuweather.com/faq-page
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.accuweather.com/packages
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.accuweather.com/en/privacy
- group: design
  title: AccuWeather Spectral Rules
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/accuweather/refs/heads/main/rules/accuweather-spectral-rules.yml
- group: design
  title: AccuWeather JSON-LD Context
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/accuweather/refs/heads/main/json-ld/accuweather-context.jsonld
- group: design
  title: AccuWeather Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/accuweather/refs/heads/main/vocabulary/accuweather-vocabulary.yaml
created: '2023-11-22'
description: AccuWeather provides the world's most sophisticated weather intelligence to make lives simpler, safer, and better. Their mission is to save lives and protect property through accurate weather forecasting and data. The AccuWeather One Platform API delivers current conditions, forecasts (hourly, daily, minutecast), air quality, storm tracking, lifestyle indices, and imagery to tens of billions of API calls daily.
examples:
- key_count: 8
  name: AccuWeather Ad Data Example
  slug: accuweather-ad-data-example
- key_count: 5
  name: AccuWeather Ad Example
  slug: accuweather-ad-example
- key_count: 3
  name: AccuWeather Ad Info Example
  slug: accuweather-ad-info-example
- key_count: 0
  name: AccuWeather Ad Page Info Example
  slug: accuweather-ad-page-info-example
- key_count: 12
  name: AccuWeather Air Quality Example
  slug: accuweather-air-quality-example
- key_count: 10
  name: AccuWeather Autocomplete Location Example
  slug: accuweather-autocomplete-location-example
- key_count: 0
  name: AccuWeather Basin Id Example
  slug: accuweather-basin-id-example
- key_count: 3
  name: AccuWeather Bid Example
  slug: accuweather-bid-example
- key_count: 3
  name: AccuWeather Confidence Quantity Example
  slug: accuweather-confidence-quantity-example
- key_count: 5
  name: AccuWeather Confidence Range Example
  slug: accuweather-confidence-range-example
- key_count: 15
  name: AccuWeather Current Conditions Example
  slug: accuweather-current-conditions-example
- key_count: 10
  name: AccuWeather Daily Forecast Example
  slug: accuweather-daily-forecast-example
- key_count: 4
  name: AccuWeather Daily Index Example
  slug: accuweather-daily-index-example
- key_count: 0
  name: AccuWeather Default App Page Options Example
  slug: accuweather-default-app-page-options-example
- key_count: 4
  name: AccuWeather Device Info Example
  slug: accuweather-device-info-example
- key_count: 8
  name: AccuWeather Event Confidence Example
  slug: accuweather-event-confidence-example
- key_count: 21
  name: AccuWeather Extended Forecast Information Example
  slug: accuweather-extended-forecast-information-example
- key_count: 20
  name: AccuWeather Favorite Location Example
  slug: accuweather-favorite-location-example
- key_count: 8
  name: AccuWeather Half Day Forecast Example
  slug: accuweather-half-day-forecast-example
- key_count: 17
  name: AccuWeather Hourly Forecast Example
  slug: accuweather-hourly-forecast-example
- key_count: 10
  name: AccuWeather Index Day Example
  slug: accuweather-index-day-example
- key_count: 0
  name: AccuWeather Index Type Example
  slug: accuweather-index-type-example
- key_count: 2
  name: AccuWeather Landmark Reference Example
  slug: accuweather-landmark-reference-example
- key_count: 0
  name: AccuWeather Lifestyle Category Example
  slug: accuweather-lifestyle-category-example
- key_count: 11
  name: AccuWeather Location Settings Info Example
  slug: accuweather-location-settings-info-example
- key_count: 0
  name: AccuWeather Location Sources Example
  slug: accuweather-location-sources-example
- key_count: 0
  name: AccuWeather Measurement Display Type Example
  slug: accuweather-measurement-display-type-example
- key_count: 2
  name: AccuWeather Minute Cast Forecast Example
  slug: accuweather-minute-cast-forecast-example
- key_count: 5
  name: AccuWeather Minute Cast Minute Example
  slug: accuweather-minute-cast-minute-example
- key_count: 0
  name: AccuWeather Minute Cast Style Example
  slug: accuweather-minute-cast-style-example
- key_count: 9
  name: AccuWeather Ortb Content Example
  slug: accuweather-ortb-content-example
- key_count: 3
  name: AccuWeather Ortb Data Example
  slug: accuweather-ortb-data-example
- key_count: 3
  name: AccuWeather Ortb Publisher Example
  slug: accuweather-ortb-publisher-example
- key_count: 0
  name: AccuWeather Ortb Relationship Type Example
  slug: accuweather-ortb-relationship-type-example
- key_count: 2
  name: AccuWeather Ortb Segment Example
  slug: accuweather-ortb-segment-example
- key_count: 12
  name: AccuWeather Ortb Site Example
  slug: accuweather-ortb-site-example
- key_count: 3
  name: AccuWeather Page Info Example
  slug: accuweather-page-info-example
- key_count: 3
  name: AccuWeather Partner Example
  slug: accuweather-partner-example
- key_count: 5
  name: AccuWeather Pollutant Example
  slug: accuweather-pollutant-example
- key_count: 2
  name: AccuWeather Polygon Example
  slug: accuweather-polygon-example
- key_count: 12
  name: AccuWeather Prebid Timeout Out Vars Example
  slug: accuweather-prebid-timeout-out-vars-example
- key_count: 7
  name: AccuWeather Precipitation Summary Example
  slug: accuweather-precipitation-summary-example
- key_count: 5
  name: AccuWeather Quantity Range Estimate Example
  slug: accuweather-quantity-range-estimate-example
- key_count: 13
  name: AccuWeather Raine Page View Example
  slug: accuweather-raine-page-view-example
- key_count: 13
  name: AccuWeather Recent Location Example
  slug: accuweather-recent-location-example
- key_count: 3
  name: AccuWeather Session Info Example
  slug: accuweather-session-info-example
- key_count: 21
  name: AccuWeather Storm Example
  slug: accuweather-storm-example
- key_count: 0
  name: AccuWeather Storm Icon Example
  slug: accuweather-storm-icon-example
- key_count: 29
  name: AccuWeather Storm Position Example
  slug: accuweather-storm-position-example
- key_count: 0
  name: AccuWeather Theme Type Example
  slug: accuweather-theme-type-example
- key_count: 8
  name: AccuWeather User Info Example
  slug: accuweather-user-info-example
- key_count: 3
  name: AccuWeather User Network Example
  slug: accuweather-user-network-example
- key_count: 4
  name: AccuWeather Utm Info Example
  slug: accuweather-utm-info-example
- key_count: 2
  name: AccuWeather Uv Index Example
  slug: accuweather-uv-index-example
- key_count: 0
  name: AccuWeather Weather Event Type Example
  slug: accuweather-weather-event-type-example
- key_count: 1
  name: AccuWeather Weather Info Example
  slug: accuweather-weather-info-example
- key_count: 0
  name: AccuWeather Wind Direction Display Type Example
  slug: accuweather-wind-direction-display-type-example
features:
- description: Access weather data for 3.5 million+ locations worldwide with hyper-local precision pinpointed to exact latitude and longitude.
  name: Global Weather Coverage
- description: Proprietary minute-by-minute precipitation forecasts with start/stop timing for rain, snow, and ice at any location.
  name: MinuteCast Precipitation Forecasts
- description: Comprehensive data including RealFeel temperature, AccuLumen Brightness Index, 50+ lifestyle indices, and detailed atmospheric data.
  name: 250+ Weather Data Parameters
- description: Real-time and forecast air quality index (AQI) with pollutant breakdowns including PM2.5, PM10, ozone, NO2, SO2, and CO.
  name: Air Quality Monitoring
- description: Active storm tracking with positions, forecast tracks, and historical data for tropical cyclones in all global ocean basins.
  name: Tropical Storm Tracking
- description: Radar and satellite imagery maps in multiple resolutions (480x480, 640x480, 1024x1024) for integration into applications.
  name: Weather Imagery
finops:
- has_sources: false
  method: generated
  name: AccuWeather Finops
  primary_unit: request
  service_category: API
  slug: accuweather-finops
  template: true
image: /assets/icons/accuweather.png
integrations:
- description: AccuWeather data powers weather experiences on Apple platforms alongside native WeatherKit data.
  name: Apple WeatherKit
- description: Weather-based automation triggers in the Samsung SmartThings IoT ecosystem.
  name: Samsung SmartThings
- description: Weather data integration with Salesforce CRM for weather-aware sales and service workflows.
  name: Salesforce
- description: Azure Maps integration providing AccuWeather data within the Microsoft cloud ecosystem.
  name: Microsoft Azure
json_schemas:
- name: AdData
  property_count: 8
  slug: accuweather-ad-data
- name: AdInfo
  property_count: 3
  slug: accuweather-ad-info
- name: AdPageInfo
  property_count: 0
  slug: accuweather-ad-page-info
- name: Ad
  property_count: 5
  slug: accuweather-ad
- name: AirQuality
  property_count: 12
  slug: accuweather-air-quality
- name: AutocompleteLocation
  property_count: 10
  slug: accuweather-autocomplete-location
- name: BasinId
  property_count: 0
  slug: accuweather-basin-id
- name: Bid
  property_count: 3
  slug: accuweather-bid
- name: ConfidenceQuantity
  property_count: 3
  slug: accuweather-confidence-quantity
- name: ConfidenceRange
  property_count: 5
  slug: accuweather-confidence-range
- name: CurrentConditions
  property_count: 15
  slug: accuweather-current-conditions
- name: DailyForecast
  property_count: 10
  slug: accuweather-daily-forecast
- name: DailyIndex
  property_count: 4
  slug: accuweather-daily-index
- name: DefaultAppPageOptions
  property_count: 0
  slug: accuweather-default-app-page-options
- name: DeviceInfo
  property_count: 4
  slug: accuweather-device-info
- name: EventConfidence
  property_count: 8
  slug: accuweather-event-confidence
- name: ExtendedForecastInformation
  property_count: 21
  slug: accuweather-extended-forecast-information
- name: FavoriteLocation
  property_count: 20
  slug: accuweather-favorite-location
- name: HalfDayForecast
  property_count: 8
  slug: accuweather-half-day-forecast
- name: HourlyForecast
  property_count: 17
  slug: accuweather-hourly-forecast
- name: IndexDay
  property_count: 10
  slug: accuweather-index-day
- name: IndexType
  property_count: 0
  slug: accuweather-index-type
- name: LandmarkReference
  property_count: 2
  slug: accuweather-landmark-reference
- name: LifestyleCategory
  property_count: 0
  slug: accuweather-lifestyle-category
- name: LocationSettingsInfo
  property_count: 11
  slug: accuweather-location-settings-info
- name: LocationSources
  property_count: 0
  slug: accuweather-location-sources
- name: MeasurementDisplayType
  property_count: 0
  slug: accuweather-measurement-display-type
- name: MinuteCastForecast
  property_count: 2
  slug: accuweather-minute-cast-forecast
- name: MinuteCastMinute
  property_count: 5
  slug: accuweather-minute-cast-minute
- name: MinuteCastStyle
  property_count: 0
  slug: accuweather-minute-cast-style
- name: OrtbContent
  property_count: 9
  slug: accuweather-ortb-content
- name: OrtbData
  property_count: 3
  slug: accuweather-ortb-data
- name: OrtbPublisher
  property_count: 3
  slug: accuweather-ortb-publisher
- name: OrtbRelationshipType
  property_count: 0
  slug: accuweather-ortb-relationship-type
- name: OrtbSegment
  property_count: 2
  slug: accuweather-ortb-segment
- name: OrtbSite
  property_count: 12
  slug: accuweather-ortb-site
- name: PageInfo
  property_count: 3
  slug: accuweather-page-info
- name: Partner
  property_count: 3
  slug: accuweather-partner
- name: Pollutant
  property_count: 5
  slug: accuweather-pollutant
- name: Polygon
  property_count: 2
  slug: accuweather-polygon
- name: PrebidTimeoutOutVars
  property_count: 12
  slug: accuweather-prebid-timeout-out-vars
- name: PrecipitationSummary
  property_count: 7
  slug: accuweather-precipitation-summary
- name: QuantityRangeEstimate
  property_count: 5
  slug: accuweather-quantity-range-estimate
- name: RainePageView
  property_count: 13
  slug: accuweather-raine-page-view
- name: RecentLocation
  property_count: 13
  slug: accuweather-recent-location
- name: SessionInfo
  property_count: 3
  slug: accuweather-session-info
- name: StormIcon
  property_count: 0
  slug: accuweather-storm-icon
- name: StormPosition
  property_count: 29
  slug: accuweather-storm-position
- name: Storm
  property_count: 21
  slug: accuweather-storm
- name: ThemeType
  property_count: 0
  slug: accuweather-theme-type
- name: UserInfo
  property_count: 8
  slug: accuweather-user-info
- name: UserNetwork
  property_count: 3
  slug: accuweather-user-network
- name: UTMInfo
  property_count: 4
  slug: accuweather-utm-info
- name: UVIndex
  property_count: 2
  slug: accuweather-uv-index
- name: WeatherEventType
  property_count: 0
  slug: accuweather-weather-event-type
- name: WeatherInfo
  property_count: 1
  slug: accuweather-weather-info
- name: WindDirectionDisplayType
  property_count: 0
  slug: accuweather-wind-direction-display-type
json_structures:
- name: AccuWeather Ad Data Structure
  property_count: 8
  slug: accuweather-ad-data-structure
- name: AccuWeather Ad Info Structure
  property_count: 3
  slug: accuweather-ad-info-structure
- name: AccuWeather Ad Page Info Structure
  property_count: 0
  slug: accuweather-ad-page-info-structure
- name: AccuWeather Ad Structure
  property_count: 5
  slug: accuweather-ad-structure
- name: AccuWeather Air Quality Structure
  property_count: 12
  slug: accuweather-air-quality-structure
- name: AccuWeather Autocomplete Location Structure
  property_count: 10
  slug: accuweather-autocomplete-location-structure
- name: AccuWeather Basin Id Structure
  property_count: 0
  slug: accuweather-basin-id-structure
- name: AccuWeather Bid Structure
  property_count: 3
  slug: accuweather-bid-structure
- name: AccuWeather Confidence Quantity Structure
  property_count: 3
  slug: accuweather-confidence-quantity-structure
- name: AccuWeather Confidence Range Structure
  property_count: 5
  slug: accuweather-confidence-range-structure
- name: AccuWeather Current Conditions Structure
  property_count: 15
  slug: accuweather-current-conditions-structure
- name: AccuWeather Daily Forecast Structure
  property_count: 10
  slug: accuweather-daily-forecast-structure
- name: AccuWeather Daily Index Structure
  property_count: 4
  slug: accuweather-daily-index-structure
- name: AccuWeather Default App Page Options Structure
  property_count: 0
  slug: accuweather-default-app-page-options-structure
- name: AccuWeather Device Info Structure
  property_count: 4
  slug: accuweather-device-info-structure
- name: AccuWeather Event Confidence Structure
  property_count: 8
  slug: accuweather-event-confidence-structure
- name: AccuWeather Extended Forecast Information Structure
  property_count: 21
  slug: accuweather-extended-forecast-information-structure
- name: AccuWeather Favorite Location Structure
  property_count: 20
  slug: accuweather-favorite-location-structure
- name: AccuWeather Half Day Forecast Structure
  property_count: 8
  slug: accuweather-half-day-forecast-structure
- name: AccuWeather Hourly Forecast Structure
  property_count: 17
  slug: accuweather-hourly-forecast-structure
- name: AccuWeather Index Day Structure
  property_count: 10
  slug: accuweather-index-day-structure
- name: AccuWeather Index Type Structure
  property_count: 0
  slug: accuweather-index-type-structure
- name: AccuWeather Landmark Reference Structure
  property_count: 2
  slug: accuweather-landmark-reference-structure
- name: AccuWeather Lifestyle Category Structure
  property_count: 0
  slug: accuweather-lifestyle-category-structure
- name: AccuWeather Location Settings Info Structure
  property_count: 11
  slug: accuweather-location-settings-info-structure
- name: AccuWeather Location Sources Structure
  property_count: 0
  slug: accuweather-location-sources-structure
- name: AccuWeather Measurement Display Type Structure
  property_count: 0
  slug: accuweather-measurement-display-type-structure
- name: AccuWeather Minute Cast Forecast Structure
  property_count: 2
  slug: accuweather-minute-cast-forecast-structure
- name: AccuWeather Minute Cast Minute Structure
  property_count: 5
  slug: accuweather-minute-cast-minute-structure
- name: AccuWeather Minute Cast Style Structure
  property_count: 0
  slug: accuweather-minute-cast-style-structure
- name: AccuWeather Ortb Content Structure
  property_count: 9
  slug: accuweather-ortb-content-structure
- name: AccuWeather Ortb Data Structure
  property_count: 3
  slug: accuweather-ortb-data-structure
- name: AccuWeather Ortb Publisher Structure
  property_count: 3
  slug: accuweather-ortb-publisher-structure
- name: AccuWeather Ortb Relationship Type Structure
  property_count: 0
  slug: accuweather-ortb-relationship-type-structure
- name: AccuWeather Ortb Segment Structure
  property_count: 2
  slug: accuweather-ortb-segment-structure
- name: AccuWeather Ortb Site Structure
  property_count: 12
  slug: accuweather-ortb-site-structure
- name: AccuWeather Page Info Structure
  property_count: 3
  slug: accuweather-page-info-structure
- name: AccuWeather Partner Structure
  property_count: 3
  slug: accuweather-partner-structure
- name: AccuWeather Pollutant Structure
  property_count: 5
  slug: accuweather-pollutant-structure
- name: AccuWeather Polygon Structure
  property_count: 2
  slug: accuweather-polygon-structure
- name: AccuWeather Prebid Timeout Out Vars Structure
  property_count: 12
  slug: accuweather-prebid-timeout-out-vars-structure
- name: AccuWeather Precipitation Summary Structure
  property_count: 7
  slug: accuweather-precipitation-summary-structure
- name: AccuWeather Quantity Range Estimate Structure
  property_count: 5
  slug: accuweather-quantity-range-estimate-structure
- name: AccuWeather Raine Page View Structure
  property_count: 13
  slug: accuweather-raine-page-view-structure
- name: AccuWeather Recent Location Structure
  property_count: 13
  slug: accuweather-recent-location-structure
- name: AccuWeather Session Info Structure
  property_count: 3
  slug: accuweather-session-info-structure
- name: AccuWeather Storm Icon Structure
  property_count: 0
  slug: accuweather-storm-icon-structure
- name: AccuWeather Storm Position Structure
  property_count: 29
  slug: accuweather-storm-position-structure
- name: AccuWeather Storm Structure
  property_count: 21
  slug: accuweather-storm-structure
- name: AccuWeather Theme Type Structure
  property_count: 0
  slug: accuweather-theme-type-structure
- name: AccuWeather User Info Structure
  property_count: 8
  slug: accuweather-user-info-structure
- name: AccuWeather User Network Structure
  property_count: 3
  slug: accuweather-user-network-structure
- name: AccuWeather Utm Info Structure
  property_count: 4
  slug: accuweather-utm-info-structure
- name: AccuWeather Uv Index Structure
  property_count: 2
  slug: accuweather-uv-index-structure
- name: AccuWeather Weather Event Type Structure
  property_count: 0
  slug: accuweather-weather-event-type-structure
- name: AccuWeather Weather Info Structure
  property_count: 1
  slug: accuweather-weather-info-structure
- name: AccuWeather Wind Direction Display Type Structure
  property_count: 0
  slug: accuweather-wind-direction-display-type-structure
jsonld:
- class_count: 47
  name: Accuweather Context
  property_count: 250
  slug: accuweather-context
layout: provider
modified: '2026-09-16'
name: AccuWeather
nav: Providers
network: true
overview: 'AccuWeather publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Active Storms API, Ads API, Autocomplete API, and 18 more. Tagged areas include Weather, Forecast, Meteorology, Location Services, and Air Quality.


  The AccuWeather catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  AccuWeather''s developer surface includes developer portal, getting-started guide, FAQ, pricing, and 16 more developer resources.'
plans:
- name: AccuWeather Plans Pricing
  plan_count: 3
  slug: accuweather-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: AccuWeather Rate Limits
  slug: accuweather-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: AccuWeather — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: accuweather-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: AccuWeather API Rules
  rule_count: 29
  severity_counts:
    error: 11
    hint: 0
    info: 4
    warn: 14
  slug: accuweather-spectral-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 38.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.18
  coverage:
    artifact_dirs: 22
    catalog_earned: 58.5
    catalog_earned_first_party: 0.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 49.9
    developer_ergonomics: 43.0
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 39.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 21
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/accuweather/accuweather-2026-06-20T163703.png
security:
- kind: domain-security
  name: AccuWeather Domain Security
  slug: accuweather-domain-security
  summary_line: TLSv1.3 · DMARC
slug: accuweather
tags:
- Weather
- Forecast
- Meteorology
- Location Services
- Air Quality
- Storms
use_cases:
- description: Power mobile and web weather apps with accurate current conditions, forecasts, and location-aware weather data.
  name: Consumer Weather Applications
- description: Trigger IoT device actions based on real-time weather conditions, forecasts, and precipitation alerts.
  name: IoT and Smart Home Automation
- description: Integrate weather data into travel booking, outdoor activity planning, and event management platforms.
  name: Travel and Outdoor Planning
- description: Use storm tracking, severe weather alerts, and precipitation forecasts for emergency response and public safety.
  name: Emergency Management
- description: Access hyper-local weather data and forecasts for precision agriculture, crop management, and environmental monitoring.
  name: Agriculture and Environmental Monitoring
website: https://accuweather.com
---
