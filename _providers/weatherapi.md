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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: WeatherAPI Agentic Access
  operation_count: 12
  slug: weatherapi-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://api.weatherapi.com/v1
  baseurl_source: declared
  description: Government weather alerts
  name: WeatherAPI Alerts API
  phrasing_intents:
  - id: getAlerts
    intent: Get weather alerts for a location
    question: Is there a severe weather warning for a city right now?
  phrasing_ops: 1
  slug: weatherapi-alerts-api
- baseURL: https://api.weatherapi.com/v1
  baseurl_source: declared
  description: Long-range future weather (14–300 days)
  name: WeatherAPI Future API
  phrasing_intents:
  - id: getFutureWeather
    intent: Get a long-range weather forecast
    question: Can I get a 3-hourly forecast for a date more than 14 days ahead?
  phrasing_ops: 1
  slug: weatherapi-future-api
- baseURL: https://api.weatherapi.com/v1
  baseurl_source: declared
  description: Location, IP lookup, timezone, astronomy
  name: WeatherAPI Geo API
  phrasing_intents:
  - id: searchLocations
    intent: Autocomplete a city or town name
    question: How do I suggest cities as a user types a location?
  - id: ipLookup
    intent: Geolocate an IP address
    question: How do I find the country and timezone of an IP address?
  - id: getTimezone
    intent: Get local time and timezone for a location
    question: What is the local time and timezone offset for a city?
  - id: getAstronomy
    intent: Get sunrise, sunset and moon data for a date
    question: When does the sun rise and set for a location on a given date?
  phrasing_ops: 4
  slug: weatherapi-geo-api
- baseURL: https://api.weatherapi.com/v1
  baseurl_source: declared
  description: Historical weather data
  name: WeatherAPI History API
  phrasing_intents:
  - id: getHistory
    intent: Get historical weather for a date
    question: What were the hourly temperatures and conditions for a city on a past day?
  phrasing_ops: 1
  slug: weatherapi-history-api
- baseURL: https://api.weatherapi.com/v1
  baseurl_source: declared
  description: Marine and sailing weather
  name: WeatherAPI Marine API
  phrasing_intents:
  - id: getMarine
    intent: Get marine and sailing weather
    question: What wind, wave and tide forecast do I have for a sailing area?
  phrasing_ops: 1
  slug: weatherapi-marine-api
- baseURL: https://api.weatherapi.com/v1
  baseurl_source: declared
  description: Upcoming sports events
  name: WeatherAPI Sports API
  phrasing_intents:
  - id: getSports
    intent: Get upcoming sports events
    question: What football, cricket and golf events are coming up in a city?
  phrasing_ops: 1
  slug: weatherapi-sports-api
- baseURL: https://api.weatherapi.com/v1
  baseurl_source: declared
  description: Real-time and forecast weather endpoints
  name: WeatherAPI Weather API
  phrasing_intents:
  - id: getCurrentWeather
    intent: Get current weather for a location
    question: What is the current temperature and conditions in Paris right now?
  - id: getForecast
    intent: Get a weather forecast
    question: What will the weather be like in London over the next week?
  - id: getBulkCurrentWeather
    intent: Get current weather for many locations at once
    question: Can I fetch current weather for a whole list of cities in one request?
  phrasing_ops: 3
  slug: weatherapi-weather-api
arazzos:
- description: Resolve a location, then fetch current and forecast weather with air quality and pollen enabled.
  name: WeatherAPI Current and Forecast Air Quality
  slug: weatherapi-air-quality-workflow
- description: Retrieve current weather for many locations in a single bulk request.
  name: WeatherAPI Bulk Current Weather
  slug: weatherapi-bulk-current-weather-workflow
- description: Resolve a location, pull a multi-day forecast, then enrich it with astronomy for the same date.
  name: WeatherAPI Forecast with Astronomy
  slug: weatherapi-forecast-with-astronomy-workflow
- description: Resolve a location, then fetch the long-range future forecast for a date 14-300 days out.
  name: WeatherAPI Future Weather
  slug: weatherapi-future-weather-workflow
- description: Resolve a location, then fetch historical weather for a past date.
  name: WeatherAPI Historical Weather
  slug: weatherapi-historical-weather-workflow
- description: Geolocate an IP address, then fetch current weather and a forecast for that point.
  name: WeatherAPI IP Geolocated Weather
  slug: weatherapi-ip-geolocated-weather-workflow
- description: Resolve a coastal location, then fetch its marine and tide forecast.
  name: WeatherAPI Marine Forecast
  slug: weatherapi-marine-forecast-workflow
- description: Resolve a location with autocomplete search, then fetch sun and moon data for a date.
  name: WeatherAPI Search to Astronomy
  slug: weatherapi-search-to-astronomy-workflow
- description: Resolve a location with autocomplete search, then fetch its current weather.
  name: WeatherAPI Search to Current Weather
  slug: weatherapi-search-to-current-workflow
- description: Resolve a location, list its upcoming sports events, then fetch current weather context.
  name: WeatherAPI Sports Events with Weather
  slug: weatherapi-sports-events-weather-workflow
- description: Resolve a location, read its timezone and local time, then fetch current weather.
  name: WeatherAPI Timezone and Local Conditions
  slug: weatherapi-timezone-localtime-workflow
- description: Build a full travel briefing for a destination — current, forecast, astronomy, and alerts.
  name: WeatherAPI Travel Briefing
  slug: weatherapi-travel-briefing-workflow
- description: Resolve a location, probe its forecast for alerts, then branch to pull full alert detail.
  name: WeatherAPI Weather Alerts Check
  slug: weatherapi-weather-alerts-workflow
artifact_total: 151
collections:
- collection_type: postman
  name: WeatherAPI.com
  slug: postman-weatherapi-openapi-original
- collection_type: open
  name: WeatherAPI.com Alerts API
  slug: open-weatherapi-alerts-api
- collection_type: open
  name: WeatherAPI.com Alerts Future API
  slug: open-weatherapi-future-api
- collection_type: open
  name: WeatherAPI.com Alerts Geo API
  slug: open-weatherapi-geo-api
- collection_type: open
  name: WeatherAPI.com Alerts History API
  slug: open-weatherapi-history-api
- collection_type: open
  name: WeatherAPI.com Alerts Marine API
  slug: open-weatherapi-marine-api
- collection_type: open
  name: WeatherAPI.com Alerts Sports API
  slug: open-weatherapi-sports-api
- collection_type: open
  name: WeatherAPI.com Alerts Weather API
  slug: open-weatherapi-weather-api
common:
- group: other
  href: https://artifacts.apis.io/weatherapi/capabilities/weatherapi-capability-edges.yml
  title: WeatherAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/weatherapi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/weatherapi/agentic-access/weatherapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weatherapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/weatherapi/security/weatherapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weatherapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/weatherapi/authentication/weatherapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weatherapi-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/weatherapi/overview
- group: design
  href: https://artifacts.apis.io/weatherapi/arazzo/weatherapi-air-quality-workflow.yml
  title: WeatherAPI Current and Forecast Air Quality
  type: Arazzo
  url: arazzo/weatherapi-air-quality-workflow.yml
- group: design
  href: https://artifacts.apis.io/weatherapi/arazzo/weatherapi-bulk-current-weather-workflow.yml
  title: WeatherAPI Bulk Current Weather
  type: Arazzo
  url: arazzo/weatherapi-bulk-current-weather-workflow.yml
- group: design
  href: https://artifacts.apis.io/weatherapi/arazzo/weatherapi-forecast-with-astronomy-workflow.yml
  title: WeatherAPI Forecast with Astronomy
  type: Arazzo
  url: arazzo/weatherapi-forecast-with-astronomy-workflow.yml
- group: design
  href: https://artifacts.apis.io/weatherapi/arazzo/weatherapi-future-weather-workflow.yml
  title: WeatherAPI Future Weather
  type: Arazzo
  url: arazzo/weatherapi-future-weather-workflow.yml
- group: design
  href: https://artifacts.apis.io/weatherapi/arazzo/weatherapi-historical-weather-workflow.yml
  title: WeatherAPI Historical Weather
  type: Arazzo
  url: arazzo/weatherapi-historical-weather-workflow.yml
- group: design
  href: https://artifacts.apis.io/weatherapi/arazzo/weatherapi-ip-geolocated-weather-workflow.yml
  title: WeatherAPI IP Geolocated Weather
  type: Arazzo
  url: arazzo/weatherapi-ip-geolocated-weather-workflow.yml
- group: design
  href: https://artifacts.apis.io/weatherapi/arazzo/weatherapi-marine-forecast-workflow.yml
  title: WeatherAPI Marine Forecast
  type: Arazzo
  url: arazzo/weatherapi-marine-forecast-workflow.yml
- group: design
  href: https://artifacts.apis.io/weatherapi/arazzo/weatherapi-search-to-astronomy-workflow.yml
  title: WeatherAPI Search to Astronomy
  type: Arazzo
  url: arazzo/weatherapi-search-to-astronomy-workflow.yml
- group: design
  href: https://artifacts.apis.io/weatherapi/arazzo/weatherapi-search-to-current-workflow.yml
  title: WeatherAPI Search to Current Weather
  type: Arazzo
  url: arazzo/weatherapi-search-to-current-workflow.yml
- group: design
  href: https://artifacts.apis.io/weatherapi/arazzo/weatherapi-sports-events-weather-workflow.yml
  title: WeatherAPI Sports Events with Weather
  type: Arazzo
  url: arazzo/weatherapi-sports-events-weather-workflow.yml
- group: design
  href: https://artifacts.apis.io/weatherapi/arazzo/weatherapi-timezone-localtime-workflow.yml
  title: WeatherAPI Timezone and Local Conditions
  type: Arazzo
  url: arazzo/weatherapi-timezone-localtime-workflow.yml
- group: design
  href: https://artifacts.apis.io/weatherapi/arazzo/weatherapi-travel-briefing-workflow.yml
  title: WeatherAPI Travel Briefing
  type: Arazzo
  url: arazzo/weatherapi-travel-briefing-workflow.yml
- group: design
  href: https://artifacts.apis.io/weatherapi/arazzo/weatherapi-weather-alerts-workflow.yml
  title: WeatherAPI Weather Alerts Check
  type: Arazzo
  url: arazzo/weatherapi-weather-alerts-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://www.weatherapi.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.weatherapi.com/docs/
- group: start
  title: ''
  type: Portal
  url: https://www.weatherapi.com/my/
- group: start
  title: ''
  type: Signup
  url: https://www.weatherapi.com/signup.aspx
- group: commercial
  title: ''
  type: Pricing
  url: https://www.weatherapi.com/pricing.aspx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.weatherapi.com/terms.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.weatherapi.com/privacy.aspx
- group: operate
  title: ''
  type: Support
  url: https://www.weatherapi.com/contact.aspx
- group: company
  title: ''
  type: Blog
  url: https://blog.weatherapi.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/weatherapicom
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: build
  title: MCP Server (Official)
  type: Tools
  url: https://github.com/weatherapicom/weatherapi-mcp
- group: build
  title: weatherapi-mcp on npm
  type: Tools
  url: https://www.npmjs.com/package/weatherapi-mcp
- group: commercial
  href: https://artifacts.apis.io/weatherapi/plans/weatherapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weatherapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/weatherapi/rate-limits/weatherapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/weatherapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/weatherapi/finops/weatherapi-finops.yml
  title: ''
  type: FinOps
  url: finops/weatherapi-finops.yml
- group: design
  href: https://artifacts.apis.io/weatherapi/rules/weatherapi-rules.yml
  title: ''
  type: SpectralRules
  url: rules/weatherapi-rules.yml
- group: design
  href: https://artifacts.apis.io/weatherapi/vocabulary/weatherapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/weatherapi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/weatherapi/json-ld/weatherapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/weatherapi-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/weatherapi/terms/weatherapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/weatherapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/weatherapi/privacy/weatherapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/weatherapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/weatherapi/eligibility/weatherapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/weatherapi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/weatherapi/ai-preferences/weatherapi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/weatherapi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/weatherapi/data-license/weatherapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/weatherapi-data-license.yml
created: '2026-05-28'
description: WeatherAPI.com provides real-time, forecast, historical, marine, future, astronomy, air quality, pollen, sports, IP lookup, time zone, and geolocation data via a JSON/XML REST API. Trusted by 850,000+ developers worldwide with an average ~200ms response time.
examples:
- key_count: 8
  name: WeatherAPI Air Quality Example
  slug: weatherapi-air-quality-example
- key_count: 13
  name: WeatherAPI Alert Example
  slug: weatherapi-alert-example
- key_count: 2
  name: WeatherAPI Alerts Response Example
  slug: weatherapi-alerts-response-example
- key_count: 8
  name: WeatherAPI Astro Element Example
  slug: weatherapi-astro-element-example
- key_count: 2
  name: WeatherAPI Astronomy Response Example
  slug: weatherapi-astronomy-response-example
- key_count: 2
  name: WeatherAPI Bulk Location Example
  slug: weatherapi-bulk-location-example
- key_count: 1
  name: WeatherAPI Bulk Request Example
  slug: weatherapi-bulk-request-example
- key_count: 1
  name: WeatherAPI Bulk Response Example
  slug: weatherapi-bulk-response-example
- key_count: 3
  name: WeatherAPI Condition Example
  slug: weatherapi-condition-example
- key_count: 33
  name: WeatherAPI Current Weather Example
  slug: weatherapi-current-weather-example
- key_count: 2
  name: WeatherAPI Current Weather Response Example
  slug: weatherapi-current-weather-response-example
- key_count: 5
  name: WeatherAPI Forecast Day Entry Example
  slug: weatherapi-forecast-day-entry-example
- key_count: 21
  name: WeatherAPI Forecast Day Example
  slug: weatherapi-forecast-day-example
- key_count: 4
  name: WeatherAPI Forecast Weather Response Example
  slug: weatherapi-forecast-weather-response-example
- key_count: 39
  name: WeatherAPI Hour Forecast Example
  slug: weatherapi-hour-forecast-example
- key_count: 15
  name: WeatherAPI Ip Lookup Response Example
  slug: weatherapi-ip-lookup-response-example
- key_count: 8
  name: WeatherAPI Location Example
  slug: weatherapi-location-example
- key_count: 6
  name: WeatherAPI Marine Forecast Day Example
  slug: weatherapi-marine-forecast-day-example
- key_count: 8
  name: WeatherAPI Marine Hour Example
  slug: weatherapi-marine-hour-example
- key_count: 2
  name: WeatherAPI Marine Weather Response Example
  slug: weatherapi-marine-weather-response-example
- key_count: 7
  name: WeatherAPI Pollen Example
  slug: weatherapi-pollen-example
- key_count: 7
  name: WeatherAPI Search Location Example
  slug: weatherapi-search-location-example
- key_count: 6
  name: WeatherAPI Sport Event Example
  slug: weatherapi-sport-event-example
- key_count: 3
  name: WeatherAPI Sports Response Example
  slug: weatherapi-sports-response-example
- key_count: 3
  name: WeatherAPI Tide Example
  slug: weatherapi-tide-example
- key_count: 1
  name: WeatherAPI Timezone Response Example
  slug: weatherapi-timezone-response-example
features:
- description: Current conditions refreshed every 10–15 minutes for any global location.
  name: Real-time Weather
- description: Daily and hourly forecast covering up to 14 days ahead (15-minute interval on Enterprise).
  name: 14-Day Forecast
- description: Past weather data from January 1, 2010 onwards.
  name: Historical Weather
- description: Long-range forecasts from 14 to 300 days ahead (Pro+ and above).
  name: Future Weather
- description: Wave height, swell direction, and tide tables for coastal and ocean locations.
  name: Marine Weather
- description: Sunrise, sunset, moonrise, moonset, moon phase, and illumination.
  name: Astronomy
- description: US EPA and UK DEFRA indices plus pollen data with current and forecast endpoints.
  name: Air Quality and Pollen
- description: Government-issued warnings worldwide (USA, UK, Europe, and global).
  name: Weather Alerts
- description: Upcoming football, cricket, and golf events tied to a location.
  name: Sports Events
- description: Location search/autocomplete, IP lookup, and time zone resolution.
  name: Geo Services
- description: POST /current.json#bulk accepts up to 50 locations per call (Pro+ and above).
  name: Bulk Requests
- description: Condition descriptions in 40+ languages via the `lang` parameter.
  name: Multilingual Conditions
- description: Every endpoint supports `.json` and `.xml` response variants.
  name: JSON and XML Responses
- description: Drop-in Model Context Protocol server for Claude Desktop, Cursor, and other agents.
  name: Official MCP Server
finops:
- has_sources: true
  method: generated
  name: WeatherAPI Finops
  primary_unit: ''
  service_category: Weather Data & Geolocation
  slug: weatherapi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/weatherapi.png
integrations:
- description: Drop-in MCP server (weatherapi-mcp) registered in claude_desktop_config.json.
  name: Claude Desktop
- description: MCP integration via .cursor/mcp.json.
  name: Cursor
- description: OpenAPI spec carries `x-microcks-operation` extensions for one-command mocking.
  name: Microcks
- description: Spec is also published on SwaggerHub under WeatherAPI.com / WeatherAPI.
  name: SwaggerHub
- description: Sibling product providing AI-summarised weather narrative.
  name: WeatherAI.io
- description: Sibling product for air-quality analytics.
  name: Miing.com
- description: Sibling product for solar forecasting.
  name: Azuce.com
json_schemas:
- name: AirQuality
  property_count: 8
  slug: weatherapi-air-quality
- name: Alert
  property_count: 13
  slug: weatherapi-alert
- name: AlertsResponse
  property_count: 2
  slug: weatherapi-alerts-response
- name: AstroElement
  property_count: 8
  slug: weatherapi-astro-element
- name: AstronomyResponse
  property_count: 2
  slug: weatherapi-astronomy-response
- name: BulkLocation
  property_count: 2
  slug: weatherapi-bulk-location
- name: BulkRequest
  property_count: 1
  slug: weatherapi-bulk-request
- name: BulkResponse
  property_count: 1
  slug: weatherapi-bulk-response
- name: Condition
  property_count: 3
  slug: weatherapi-condition
- name: CurrentWeatherResponse
  property_count: 2
  slug: weatherapi-current-weather-response
- name: CurrentWeather
  property_count: 33
  slug: weatherapi-current-weather
- name: ForecastDayEntry
  property_count: 5
  slug: weatherapi-forecast-day-entry
- name: ForecastDay
  property_count: 21
  slug: weatherapi-forecast-day
- name: ForecastWeatherResponse
  property_count: 4
  slug: weatherapi-forecast-weather-response
- name: HourForecast
  property_count: 39
  slug: weatherapi-hour-forecast
- name: IpLookupResponse
  property_count: 15
  slug: weatherapi-ip-lookup-response
- name: Location
  property_count: 8
  slug: weatherapi-location
- name: MarineForecastDay
  property_count: 6
  slug: weatherapi-marine-forecast-day
- name: MarineHour
  property_count: 47
  slug: weatherapi-marine-hour
- name: MarineWeatherResponse
  property_count: 2
  slug: weatherapi-marine-weather-response
- name: Pollen
  property_count: 7
  slug: weatherapi-pollen
- name: SearchLocation
  property_count: 7
  slug: weatherapi-search-location
- name: SportEvent
  property_count: 6
  slug: weatherapi-sport-event
- name: SportsResponse
  property_count: 3
  slug: weatherapi-sports-response
- name: Tide
  property_count: 3
  slug: weatherapi-tide
- name: TimezoneResponse
  property_count: 1
  slug: weatherapi-timezone-response
json_structures:
- name: WeatherAPI Air Quality Structure
  property_count: 8
  slug: weatherapi-air-quality-structure
- name: WeatherAPI Alert Structure
  property_count: 13
  slug: weatherapi-alert-structure
- name: WeatherAPI Alerts Response Structure
  property_count: 2
  slug: weatherapi-alerts-response-structure
- name: WeatherAPI Astro Element Structure
  property_count: 8
  slug: weatherapi-astro-element-structure
- name: WeatherAPI Astronomy Response Structure
  property_count: 2
  slug: weatherapi-astronomy-response-structure
- name: WeatherAPI Bulk Location Structure
  property_count: 2
  slug: weatherapi-bulk-location-structure
- name: WeatherAPI Bulk Request Structure
  property_count: 1
  slug: weatherapi-bulk-request-structure
- name: WeatherAPI Bulk Response Structure
  property_count: 1
  slug: weatherapi-bulk-response-structure
- name: WeatherAPI Condition Structure
  property_count: 3
  slug: weatherapi-condition-structure
- name: WeatherAPI Current Weather Response Structure
  property_count: 2
  slug: weatherapi-current-weather-response-structure
- name: WeatherAPI Current Weather Structure
  property_count: 33
  slug: weatherapi-current-weather-structure
- name: WeatherAPI Forecast Day Entry Structure
  property_count: 5
  slug: weatherapi-forecast-day-entry-structure
- name: WeatherAPI Forecast Day Structure
  property_count: 21
  slug: weatherapi-forecast-day-structure
- name: WeatherAPI Forecast Weather Response Structure
  property_count: 4
  slug: weatherapi-forecast-weather-response-structure
- name: WeatherAPI Hour Forecast Structure
  property_count: 39
  slug: weatherapi-hour-forecast-structure
- name: WeatherAPI Ip Lookup Response Structure
  property_count: 15
  slug: weatherapi-ip-lookup-response-structure
- name: WeatherAPI Location Structure
  property_count: 8
  slug: weatherapi-location-structure
- name: WeatherAPI Marine Forecast Day Structure
  property_count: 6
  slug: weatherapi-marine-forecast-day-structure
- name: WeatherAPI Marine Hour Structure
  property_count: 8
  slug: weatherapi-marine-hour-structure
- name: WeatherAPI Marine Weather Response Structure
  property_count: 2
  slug: weatherapi-marine-weather-response-structure
- name: WeatherAPI Pollen Structure
  property_count: 7
  slug: weatherapi-pollen-structure
- name: WeatherAPI Search Location Structure
  property_count: 7
  slug: weatherapi-search-location-structure
- name: WeatherAPI Sport Event Structure
  property_count: 6
  slug: weatherapi-sport-event-structure
- name: WeatherAPI Sports Response Structure
  property_count: 3
  slug: weatherapi-sports-response-structure
- name: WeatherAPI Tide Structure
  property_count: 3
  slug: weatherapi-tide-structure
- name: WeatherAPI Timezone Response Structure
  property_count: 1
  slug: weatherapi-timezone-response-structure
jsonld:
- class_count: 29
  name: Weatherapi Context
  property_count: 151
  slug: weatherapi-context
layout: provider
modified: '2026-05-28'
name: WeatherAPI
nav: Providers
network: true
overview: 'WeatherAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Alerts API, Future API, Geo API, and 4 more. Tagged areas include Weather, Forecast, History, Marine, and Astronomy.


  The WeatherAPI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  WeatherAPI''s developer surface includes authentication, getting-started guide, developer portal, signup flow, pricing, support, engineering blog, and 35 more developer resources.'
plans:
- name: WeatherAPI Plans Pricing
  plan_count: 5
  slug: weatherapi-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 7
  name: WeatherAPI Rate Limits
  slug: weatherapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WeatherAPI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: weatherapi-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: WeatherAPI API Rules
  rule_count: 37
  severity_counts:
    error: 11
    hint: 0
    info: 5
    warn: 21
  slug: weatherapi-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.76
  coverage:
    artifact_dirs: 31
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 27.3
    contract_quality: 77.9
    developer_ergonomics: 73.3
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 57.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/weatherapi/weatherapi-2026-06-20T201311.png
security:
- kind: authentication
  name: WeatherAPI Authentication
  slug: weatherapi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: WeatherAPI Domain Security
  slug: weatherapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: weatherapi
solutions:
- description: 100K calls/month, 3-day forecast, 1-day history — for evaluation and hobby use.
  name: Free Tier
- description: 3M calls/month, 7-day forecast and history — small production workloads.
  name: Starter ($7/mo)
- description: 5M calls/month, marine weather, bulk requests, 365-day rolling history.
  name: Pro+ ($25/mo)
- description: 10M calls/month, 14-day forecast, marine with tides, IP allow/block lists, 99.9% SLA.
  name: Business ($65/mo)
- description: 15-minute intervals, full historical archives, 100% uptime SLA with contract.
  name: Enterprise (custom)
tags:
- Weather
- Forecast
- History
- Marine
- Astronomy
- Geolocation
- Sports
- Alerts
- Public APIs
use_cases:
- description: Power mobile and web weather apps with global coverage and 200ms response times.
  name: Consumer Weather Apps
- description: Show forecast, alerts, marine, and astronomy data for trip destinations.
  name: Travel & Trip Planning
- description: Avoid weather disruptions on routes using forecast and alerts endpoints.
  name: Logistics & Fleet Routing
- description: Drive thermostats, sprinklers, and shades from real-time and forecast data.
  name: Smart Home & IoT
- description: Use rainfall, evapotranspiration, and forecast data to plan irrigation and harvest.
  name: Agriculture
- description: Solar irradiance, wind, and temperature inputs for renewable-energy generation models.
  name: Energy Forecasting
- description: Historical archives for claims investigation and parametric weather insurance.
  name: Insurance & Risk
- description: Schedule outdoor events around forecast windows and alerts.
  name: Sports & Events
- description: Wave, swell, and tide data for coastal and ocean operations.
  name: Maritime & Shipping
- description: Give Claude and other LLM agents live weather context via the official MCP server.
  name: AI Agents
website: https://www.weatherapi.com/
---
