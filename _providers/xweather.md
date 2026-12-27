---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Xweather Agentic Access
  operation_count: 10
  slug: xweather-agentic-access
  summary_line: 10 operations
api_count: 2
apis:
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Air quality index and pollutant data
  name: Xweather Air Quality API
  slug: xweather-air-quality-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Severe weather alerts and warnings
  name: Xweather Alerts API
  slug: xweather-alerts-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Current and historical weather conditions
  name: Xweather Conditions API
  slug: xweather-conditions-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Wildfire data
  name: Xweather Fires API
  slug: xweather-fires-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Weather forecasts
  name: Xweather Forecasts API
  slug: xweather-forecasts-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Lightning strike data and nowcasts
  name: Xweather Lightning API
  slug: xweather-lightning-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Marine and ocean weather data
  name: Xweather Maritime API
  slug: xweather-maritime-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Weather station observations
  name: Xweather Observations API
  slug: xweather-observations-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Tropical cyclone and hurricane data
  name: Xweather Tropical API
  slug: xweather-tropical-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Air Quality Index (AQI), Health Index (AQHI) and pollutant information globally. Update interval: 1 hour. Access multiplier: 5.'
  name: Xweather Airquality API
  slug: xweather-airquality-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'A historical dataset providing comprehensive air quality data around the globe. Update interval: 1 hour. Access multiplier: 5.'
  name: Xweather Airquality/archive API
  slug: xweather-airquality-archive-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Future air quality around the globe including each individual pollutant. Update interval: 1 hour. Access multiplier: 5.'
  name: Xweather Airquality/forecasts API
  slug: xweather-airquality-forecasts-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Air Quality Index for locations around the world Update interval: Hourly. Access multiplier: 1.'
  name: Xweather Airquality/index API
  slug: xweather-airquality-index-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Summary of active weather events across Canada, the US, and Europe. This endpoint is derived from the /alerts endpoint. Update interval: Near real-time. Access multiplier: 1.'
  name: Xweather Alerts/summary API
  slug: xweather-alerts-summary-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Global current and past conditions as a daily summary or a summary in specified intervals. Update interval: Near real-time. Access multiplier: 1.'
  name: Xweather Conditions/summary API
  slug: xweather-conditions-summary-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'SPC''s outlook for convective activity across the US. This includes the SPC''s convective, hail, tornado, wind, and thunderstorm product. Access multiplier: 1.'
  name: Xweather Convective/outlook API
  slug: xweather-convective-outlook-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Geographical data related to countries around the world. Update interval: Variable. Access multiplier: 1.'
  name: Xweather Countries API
  slug: xweather-countries-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Official drought areas per the National Drought Mitigation Center. Update interval: Weekly. Access multiplier: 1.'
  name: Xweather Droughts/monitor API
  slug: xweather-droughts-monitor-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Global earthquake data including magnitude, depth, and type. Update interval: Near real-time. Access multiplier: 1.'
  name: Xweather Earthquakes API
  slug: xweather-earthquakes-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'SPC''s outlook for weather conditions that will promote the spread of fires. Update interval: 2x/day. Access multiplier: 1.'
  name: Xweather Fires/outlook API
  slug: xweather-fires-outlook-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Historical data providing hail occurrence and severity insight Update interval: Hourly. Access multiplier: 12.'
  name: Xweather Hail/archive API
  slug: xweather-hail-archive-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Hail threats derived from Xweather''s nowcast data Update interval: Real-time. Access multiplier: 12.'
  name: Xweather Hail/threats API
  slug: xweather-hail-threats-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Global assessment of suboptimal weather conditions for a variety of business needs and activities. Update interval: Real-time. Access multiplier: 25.'
  name: Xweather Impacts/:activity API
  slug: xweather-impacts-activity-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Indices for health and outdoor activities as based on common weather observations and forecasts. Update interval: Real-time. Access multiplier: 1.'
  name: Xweather Indices/:type API
  slug: xweather-indices-type-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'An extension of the global lightning endpoint which includes damage potential and an error ellipse for each strike. Update interval: Real-time. Access multiplier: 12.'
  name: Xweather Lightning/analytics API
  slug: xweather-lightning-analytics-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Provides long-term lightning climatology by returning the 10-year average annual lightning strike density for a specific location, measured as strikes per square kilometer per year. Update interval: N'
  name: Xweather Lightning/density API
  slug: xweather-lightning-density-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Global lightning flash data based on location queries. Update interval: Real-time. Access multiplier: 1.'
  name: Xweather Lightning/flash API
  slug: xweather-lightning-flash-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'A summary of lightning strikes that took place across the globe. Search can be limited by intracloud, cloud-to-ground, or both. Update interval: Real-time. Access multiplier: 1.'
  name: Xweather Lightning/summary API
  slug: xweather-lightning-summary-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Lightning nowcasts providing global potential thunderstorm activity. Update interval: 2 minutes. Access multiplier: 10.'
  name: Xweather Lightning/threats API
  slug: xweather-lightning-threats-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Estimates the expected annual lightning strike frequency for a wind turbine at a specific location using long-term lightning climatology and turbine height. Update interval: N/A. Access multiplier: 1.'
  name: Xweather Lightning/turbinerisk API
  slug: xweather-lightning-turbinerisk-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Historical maritime data available around the globe. Update interval: 1 hour. Access multiplier: 5.'
  name: Xweather Maritime/archive API
  slug: xweather-maritime-archive-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Returns a catalog of the forecast models available through the API, including each model's accessible run times, forecast coverage, and the datasets (variables) it produces. Use this endpoint to disco
  name: Xweather Models/catalog API
  slug: xweather-models-catalog-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Returns raw forecast model data for a single forecast model at a requested location. Each response is a time series of forecast periods drawn from one model run. Use the Models Catalog endpoint to dis
  name: Xweather Models/:model API
  slug: xweather-models-model-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'The normals endpoint provides access to the 30-year climate normals for US locations. This endpoint allows the receipt of up to one month of information per request. Update interval: N/A. Access multi'
  name: Xweather Normals API
  slug: xweather-normals-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'The normals/stations dataset provides access to the complete co-op/station information that normals are available for. Update interval: N/A. Access multiplier: 1.'
  name: Xweather Normals/stations API
  slug: xweather-normals-stations-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Historical observations by day are available through 2011. Update interval: 1-60+ minutes (varies by station). Access multiplier: 1.'
  name: Xweather Observations/archive API
  slug: xweather-observations-archive-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Daily summaries based on previously recorded observations. Daily summaries are available through 2011. Update interval: 20 minutes. Access multiplier: 1.'
  name: Xweather Observations/summary API
  slug: xweather-observations-summary-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Geographical information about airports around the world. Update interval: Near Real Time. Access multiplier: 1.'
  name: Xweather Places/airports API
  slug: xweather-places-airports-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Geographical information for a given location. Including elevation, population, region, country, continent, etc. Update interval: Monthly. Access multiplier: 1.'
  name: Xweather Places API
  slug: xweather-places-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Provides geographical information for US and Canadian postal codes. Update interval: N/A. Access multiplier: 1.'
  name: Xweather Places/postalcodes API
  slug: xweather-places-postalcodes-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Retrieve historical solar irradiance data for any location and date range, including detailed time series of solar energy measurements to analyze past solar potential or validate solar performance. Up
  name: Xweather Renewables/irradiance/archive API
  slug: xweather-renewables-irradiance-archive-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Retrieve recent solar irradiance data for a specific location, time range, and resolution. This endpoint provides detailed information on how much solar energy reached a given point on Earth's surface
  name: Xweather Renewables/irradiance/monitoring API
  slug: xweather-renewables-irradiance-monitoring-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Retrieve historical irradiance averages for a specific location at monthly, annual, and overall resolutions. The fullYears summary provides daily average kWh m/2 and annual average kWh m/2. Update int
  name: Xweather Renewables/irradiance/summary API
  slug: xweather-renewables-irradiance-summary-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Retrieve historical solar irradiance data for a specific location and resolution represented as a typical meteorogical year (TMY) Update interval: N/A. Access multiplier: 1.'
  name: Xweather Renewables/irradiance/tmy API
  slug: xweather-renewables-irradiance-tmy-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'U.S. lake and river gauges collected and distributed by NOAA''s AHPS department. Update interval: 1 hour. Access multiplier: 1.'
  name: Xweather Rivers API
  slug: xweather-rivers-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Enhanced data from rivers and lake gauges per the /rivers endpoint. Data includes recent crests, historical crests, and flood impacts. Update interval: N/A. Access multiplier: 1.'
  name: Xweather Rivers/gauges API
  slug: xweather-rivers-gauges-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'The roadweather/analytics endpoint provides real-time road condition data based on Vaisala Xweather forecasts. Update interval: 6 hours. Every 15 minutes for the first 2 hours. Access multiplier: 10.'
  name: Xweather Roadweather/analytics API
  slug: xweather-roadweather-analytics-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'The roadweather endpoint provides real-time road condition data based on Vaisala Xweather forecasts. Update interval: 6 hours. Every 15 minutes for the first 2 hours. Access multiplier: 1.'
  name: Xweather Roadweather API
  slug: xweather-roadweather-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'The roadweather/conditions endpoint provides real-time road condition data based on Vaisala Xweather forecasts. Update interval: 6 hours. Every 15 minutes for the first 2 hours. Access multiplier: 5.'
  name: Xweather Roadweather/conditions API
  slug: xweather-roadweather-conditions-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Observed storm cells and their forecast tracks per the NEXRAD radar system in the U.S. Data will include general, hail, rotating, and tornadic storm cells. Update interval: 2-3 Minutes. Access multipl'
  name: Xweather Stormcells API
  slug: xweather-stormcells-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'A summary of active storm cells per the /stormcells endpoint. Update interval: 2-3 minutes. Access multiplier: 1.'
  name: Xweather Stormcells/summary API
  slug: xweather-stormcells-summary-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Local storm reports transmitted by the National Weather Service in the U.S. Update interval: 15 minutes. Access multiplier: 1.'
  name: Xweather Stormreports API
  slug: xweather-stormreports-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'A summary of storm reports derived from the /stormreports endpoint. Update interval: 15 minutes. Access multiplier: 1.'
  name: Xweather Stormreports/summary API
  slug: xweather-stormreports-summary-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Global sun and moon rise / set data. Update interval: N/A. Access multiplier: 1.'
  name: Xweather Sunmoon API
  slug: xweather-sunmoon-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Current phase of the moon. Update interval: N/A. Access multiplier: 1.'
  name: Xweather Sunmoon/moonphases API
  slug: xweather-sunmoon-moonphases-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Current and forecast tide levels for US coasts. Update interval: 1 month. Access multiplier: 1.'
  name: Xweather Tides API
  slug: xweather-tides-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'General information about a specific tides station. Update interval: N/A. Access multiplier: 1.'
  name: Xweather Tides/stations API
  slug: xweather-tides-stations-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Provides information on active tropical cyclones across the globe. Update interval: 6 hours. NHC storms may be updated every 1-3 hours near landfall. Access multiplier: 1.'
  name: Xweather Tropicalcyclones API
  slug: xweather-tropicalcyclones-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Provides archive information on global tropical cyclones. Update interval: 6 hours. NHC storms may be updated every 1-3 hours near landfall. Access multiplier: 1.'
  name: Xweather Tropicalcyclones/archive API
  slug: xweather-tropicalcyclones-archive-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: 'Hyperlocal forecast data derived from Xcast sensors Update interval: 1 hour. Access multiplier: 1.'
  name: Xweather Xcast/forecasts API
  slug: xweather-xcast-forecasts-api
artifact_total: 244
collections:
- collection_type: open
  name: Xweather Weather Air Quality API
  slug: open-xweather-air-quality-api
- collection_type: open
  name: Xweather Weather Air Quality Alerts API
  slug: open-xweather-alerts-api
- collection_type: open
  name: Xweather Weather Air Quality Conditions API
  slug: open-xweather-conditions-api
- collection_type: open
  name: Xweather Weather Air Quality Fires API
  slug: open-xweather-fires-api
- collection_type: open
  name: Xweather Weather Air Quality Forecasts API
  slug: open-xweather-forecasts-api
- collection_type: open
  name: Xweather Weather Air Quality Lightning API
  slug: open-xweather-lightning-api
- collection_type: open
  name: Xweather Weather Air Quality Maritime API
  slug: open-xweather-maritime-api
- collection_type: open
  name: Xweather Weather Air Quality Observations API
  slug: open-xweather-observations-api
- collection_type: open
  name: Xweather Weather Air Quality Tropical API
  slug: open-xweather-tropical-api
- collection_type: open
  name: Xweather Weather API
  slug: open-xweather-weather-api
common:
- group: design
  href: https://artifacts.apis.io/xweather/rules/xweather-rules.yml
  title: ''
  type: Spectral
  url: rules/xweather-rules.yml
- group: design
  href: https://artifacts.apis.io/xweather/rules/xweather-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/xweather-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/xweather/json-ld/xweather-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xweather-context.jsonld
- group: design
  href: https://artifacts.apis.io/xweather/vocabulary/xweather-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xweather-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/xweather/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/xweather/data-model/xweather-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xweather-data-model.yml
- group: operate
  href: https://artifacts.apis.io/xweather/changelog/xweather-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/xweather-changelog.yml
- group: design
  href: https://artifacts.apis.io/xweather/errors/xweather-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xweather-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xweather/conformance/xweather-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xweather-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xweather/llms/xweather-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xweather-llms.txt
- group: other
  href: https://artifacts.apis.io/xweather/hosts/xweather-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xweather-hosts.yml
- group: build
  href: https://artifacts.apis.io/xweather/integrations/xweather-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/xweather-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/xweather/vendors/xweather-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xweather-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xweather.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.xweather.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.xweather.com/
- group: auth
  title: ''
  type: Security
  url: https://www.xweather.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xweather.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.xweather.com/company/media
- group: start
  title: ''
  type: Login
  url: https://www.xweather.com/products/horizon/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.xweather.com/blog/category/developer
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.xweather.com/docs/maps/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.xweather.com/docs/weather-api/getting-started/output-formats#output-formats
- group: other
  href: https://artifacts.apis.io/xweather/capabilities/xweather-capability-edges.yml
  title: Xweather Business Capability Map
  type: CapabilityMap
  url: capabilities/xweather-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/xweather/plans/xweather-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xweather-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/xweather/rate-limits/xweather-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xweather-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/xweather/finops/xweather-finops.yml
  title: ''
  type: FinOps
  url: finops/xweather-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.xweather.com/blog/category/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.xweather.com/feed.xml
- group: agent
  href: https://artifacts.apis.io/xweather/agentic-access/xweather-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xweather-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/xweather/security/xweather-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xweather-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/xweather/authentication/xweather-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xweather-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vaisala-xweather
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xweather
- group: company
  title: ''
  type: Website
  url: https://xweather.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.xweather.com/docs/weather-api
- group: docs
  title: ''
  type: APIReference
  url: https://www.xweather.com/docs/weather-api/endpoints
- group: auth
  title: ''
  type: Authentication
  url: https://www.xweather.com/docs/weather-api/getting-started/authentication
- group: start
  title: ''
  type: Signup
  url: https://www.xweather.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.xweather.com/weather-api
- group: company
  title: ''
  type: Blog
  url: https://www.xweather.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vaisala-xweather/xweather-agent-skills
created: '2024-11-08'
description: Xweather, a Vaisala company, provides weather data APIs delivering science-backed, hyper-local weather intelligence for operational applications. The Xweather Weather API exposes current conditions, forecasts, severe weather alerts, lightning data, air quality, observations, wildfire information, tropical cyclone tracks, and maritime weather through a single REST API. Authentication uses a client_id and client_secret passed as query parameters or HTTP headers.
examples:
- key_count: 3
  name: Xweather Get Air Quality Example
  slug: xweather-get-air-quality-example
- key_count: 3
  name: Xweather Get Alerts Example
  slug: xweather-get-alerts-example
- key_count: 3
  name: Xweather Get Conditions Example
  slug: xweather-get-conditions-example
- key_count: 3
  name: Xweather Get Forecasts Example
  slug: xweather-get-forecasts-example
- key_count: 3
  name: Xweather Get Lightning Example
  slug: xweather-get-lightning-example
- key_count: 3
  name: Xweather Get Maritime Example
  slug: xweather-get-maritime-example
- key_count: 3
  name: Xweather List Tropical Cyclones Example
  slug: xweather-list-tropical-cyclones-example
features:
- description: Current surface weather observations for any location worldwide.
  name: Real-Time Conditions
- description: Forecast records out to 15 days with hourly and daily granularity.
  name: Hourly and Daily Forecasts
- description: Government-issued alerts, watches, and warnings with severity, urgency, and certainty.
  name: Severe Weather Alerts
- description: Cloud-to-ground and in-cloud lightning strike data from Vaisala's global detection network.
  name: Global Lightning Network
- description: Probabilistic short-term lightning threat used to drive stop-work and all-clear automation.
  name: Lightning Threat Nowcast
- description: AQI values, primary pollutant, and detailed pollutant breakdowns for monitoring and reporting.
  name: Air Quality
- description: Marine weather including waves, swell, sea-surface temperature, and sea state.
  name: Maritime Weather
- description: Active wildfire incident records and perimeters for situational awareness.
  name: Wildfire Data
- description: Active tropical cyclone tracks, intensity, and forecast cones.
  name: Tropical Cyclones
finops:
- has_sources: true
  method: derived
  name: Xweather Finops
  primary_unit: ''
  service_category: ''
  slug: xweather-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/xweather.png
integrations:
- description: Tile and overlay services for visualizing Xweather data on web and mobile maps.
  name: AerisWeather Mapping
- description: Underlying global lightning detection infrastructure feeding the Xweather lightning APIs.
  name: Vaisala Lightning Network
- description: Severe-weather alert payloads align with CAP severity, urgency, and certainty fields.
  name: Common Alerting Protocol
- description: Surface observations are derived from the international METAR observation standard.
  name: METAR
json_schemas:
- name: AirQualityObservation
  property_count: 5
  slug: xweather-air-quality-observation
- name: AirQualityResponse
  property_count: 1
  slug: xweather-air-quality-response
- name: AirqualityArchiveGeoJson
  property_count: 2
  slug: xweather-airquality-archive-geo-json
- name: AirqualityArchiveResponse
  property_count: 3
  slug: xweather-airquality-archive-response
- name: AirqualityArchiveRouteResponse
  property_count: 3
  slug: xweather-airquality-archive-route-response
- name: AirqualityArchiveSingleResponse
  property_count: 3
  slug: xweather-airquality-archive-single-response
- name: AirqualityForecastsGeoJson
  property_count: 2
  slug: xweather-airquality-forecasts-geo-json
- name: AirqualityForecastsResponse
  property_count: 3
  slug: xweather-airquality-forecasts-response
- name: AirqualityForecastsRouteResponse
  property_count: 3
  slug: xweather-airquality-forecasts-route-response
- name: AirqualityForecastsSingleResponse
  property_count: 3
  slug: xweather-airquality-forecasts-single-response
- name: AirqualityGeoJson
  property_count: 2
  slug: xweather-airquality-geo-json
- name: AirqualityIndexGeoJson
  property_count: 2
  slug: xweather-airquality-index-geo-json
- name: AirqualityIndexResponse
  property_count: 3
  slug: xweather-airquality-index-response
- name: AirqualityIndexRouteResponse
  property_count: 3
  slug: xweather-airquality-index-route-response
- name: AirqualityIndexSingleResponse
  property_count: 3
  slug: xweather-airquality-index-single-response
- name: AirqualityResponse
  property_count: 3
  slug: xweather-airquality-response
- name: AirqualityRouteResponse
  property_count: 3
  slug: xweather-airquality-route-response
- name: AirqualitySingleResponse
  property_count: 3
  slug: xweather-airquality-single-response
- name: Alert
  property_count: 6
  slug: xweather-alert
- name: AlertsResponse
  property_count: 1
  slug: xweather-alerts-response
- name: AlertsSummaryGeoJson
  property_count: 2
  slug: xweather-alerts-summary-geo-json
- name: AlertsSummaryResponse
  property_count: 3
  slug: xweather-alerts-summary-response
- name: AlertsSummarySingleResponse
  property_count: 3
  slug: xweather-alerts-summary-single-response
- name: ConditionsObservation
  property_count: 26
  slug: xweather-conditions-observation
- name: ConditionsRecord
  property_count: 7
  slug: xweather-conditions-record
- name: ConditionsResponse
  property_count: 1
  slug: xweather-conditions-response
- name: ConditionsSummaryGeoJson
  property_count: 2
  slug: xweather-conditions-summary-geo-json
- name: ConditionsSummaryResponse
  property_count: 3
  slug: xweather-conditions-summary-response
- name: ConditionsSummaryRouteResponse
  property_count: 3
  slug: xweather-conditions-summary-route-response
- name: ConditionsSummarySingleResponse
  property_count: 3
  slug: xweather-conditions-summary-single-response
- name: ConvectiveOutlookGeoJson
  property_count: 2
  slug: xweather-convective-outlook-geo-json
- name: ConvectiveOutlookResponse
  property_count: 3
  slug: xweather-convective-outlook-response
- name: ConvectiveOutlookSingleResponse
  property_count: 3
  slug: xweather-convective-outlook-single-response
- name: CountriesResponse
  property_count: 3
  slug: xweather-countries-response
- name: CountriesSingleResponse
  property_count: 3
  slug: xweather-countries-single-response
- name: DroughtsMonitorGeoJson
  property_count: 2
  slug: xweather-droughts-monitor-geo-json
- name: DroughtsMonitorResponse
  property_count: 3
  slug: xweather-droughts-monitor-response
- name: DroughtsMonitorSingleResponse
  property_count: 3
  slug: xweather-droughts-monitor-single-response
- name: EarthquakesGeoJson
  property_count: 2
  slug: xweather-earthquakes-geo-json
- name: EarthquakesResponse
  property_count: 3
  slug: xweather-earthquakes-response
- name: EarthquakesSingleResponse
  property_count: 3
  slug: xweather-earthquakes-single-response
- name: FiresOutlookGeoJson
  property_count: 2
  slug: xweather-fires-outlook-geo-json
- name: FiresOutlookResponse
  property_count: 3
  slug: xweather-fires-outlook-response
- name: FiresOutlookSingleResponse
  property_count: 3
  slug: xweather-fires-outlook-single-response
- name: FiresResponse
  property_count: 1
  slug: xweather-fires-response
- name: ForecastPeriod
  property_count: 20
  slug: xweather-forecast-period
- name: ForecastsResponse
  property_count: 1
  slug: xweather-forecasts-response
- name: HailArchiveResponse
  property_count: 3
  slug: xweather-hail-archive-response
- name: HailArchiveSingleResponse
  property_count: 3
  slug: xweather-hail-archive-single-response
- name: HailThreatsGeoJson
  property_count: 2
  slug: xweather-hail-threats-geo-json
- name: HailThreatsResponse
  property_count: 3
  slug: xweather-hail-threats-response
- name: HailThreatsRouteResponse
  property_count: 3
  slug: xweather-hail-threats-route-response
- name: HailThreatsSingleResponse
  property_count: 3
  slug: xweather-hail-threats-single-response
- name: ImpactsGeoJson
  property_count: 2
  slug: xweather-impacts-geo-json
- name: ImpactsResponse
  property_count: 3
  slug: xweather-impacts-response
- name: ImpactsRouteResponse
  property_count: 3
  slug: xweather-impacts-route-response
- name: ImpactsSingleResponse
  property_count: 3
  slug: xweather-impacts-single-response
- name: IndicesGeoJson
  property_count: 2
  slug: xweather-indices-geo-json
- name: IndicesResponse
  property_count: 3
  slug: xweather-indices-response
- name: IndicesRouteResponse
  property_count: 3
  slug: xweather-indices-route-response
- name: IndicesSingleResponse
  property_count: 3
  slug: xweather-indices-single-response
- name: LightningAnalyticsGeoJson
  property_count: 2
  slug: xweather-lightning-analytics-geo-json
- name: LightningAnalyticsResponse
  property_count: 3
  slug: xweather-lightning-analytics-response
- name: LightningAnalyticsRouteResponse
  property_count: 3
  slug: xweather-lightning-analytics-route-response
- name: LightningAnalyticsSingleResponse
  property_count: 3
  slug: xweather-lightning-analytics-single-response
- name: LightningDensityGeoJson
  property_count: 2
  slug: xweather-lightning-density-geo-json
- name: LightningDensityResponse
  property_count: 3
  slug: xweather-lightning-density-response
- name: LightningDensitySingleResponse
  property_count: 3
  slug: xweather-lightning-density-single-response
- name: LightningFlashRouteResponse
  property_count: 3
  slug: xweather-lightning-flash-route-response
- name: LightningResponse
  property_count: 1
  slug: xweather-lightning-response
- name: LightningStrike
  property_count: 9
  slug: xweather-lightning-strike
- name: LightningSummaryGeoJson
  property_count: 2
  slug: xweather-lightning-summary-geo-json
- name: LightningSummaryResponse
  property_count: 3
  slug: xweather-lightning-summary-response
- name: LightningSummarySingleResponse
  property_count: 3
  slug: xweather-lightning-summary-single-response
- name: LightningThreatsGeoJson
  property_count: 2
  slug: xweather-lightning-threats-geo-json
- name: LightningThreatsResponse
  property_count: 1
  slug: xweather-lightning-threats-response
- name: LightningThreatsRouteResponse
  property_count: 3
  slug: xweather-lightning-threats-route-response
- name: LightningThreatsSingleResponse
  property_count: 3
  slug: xweather-lightning-threats-single-response
- name: LightningTurbineriskGeoJson
  property_count: 2
  slug: xweather-lightning-turbinerisk-geo-json
- name: LightningTurbineriskResponse
  property_count: 3
  slug: xweather-lightning-turbinerisk-response
- name: LightningTurbineriskSingleResponse
  property_count: 3
  slug: xweather-lightning-turbinerisk-single-response
- name: Location
  property_count: 11
  slug: xweather-location
- name: MaritimeArchiveGeoJson
  property_count: 2
  slug: xweather-maritime-archive-geo-json
- name: MaritimeArchiveResponse
  property_count: 3
  slug: xweather-maritime-archive-response
- name: MaritimeArchiveRouteResponse
  property_count: 3
  slug: xweather-maritime-archive-route-response
- name: MaritimeArchiveSingleResponse
  property_count: 3
  slug: xweather-maritime-archive-single-response
- name: MaritimeResponse
  property_count: 1
  slug: xweather-maritime-response
- name: ModelsCatalogGeoJson
  property_count: 2
  slug: xweather-models-catalog-geo-json
- name: ModelsCatalogResponse
  property_count: 3
  slug: xweather-models-catalog-response
- name: ModelsGeoJson
  property_count: 2
  slug: xweather-models-geo-json
- name: ModelsResponse
  property_count: 3
  slug: xweather-models-response
- name: ModelsSingleResponse
  property_count: 3
  slug: xweather-models-single-response
- name: NormalsGeoJson
  property_count: 2
  slug: xweather-normals-geo-json
- name: NormalsResponse
  property_count: 3
  slug: xweather-normals-response
- name: NormalsRouteResponse
  property_count: 3
  slug: xweather-normals-route-response
- name: NormalsSingleResponse
  property_count: 3
  slug: xweather-normals-single-response
- name: NormalsStationsGeoJson
  property_count: 2
  slug: xweather-normals-stations-geo-json
- name: NormalsStationsResponse
  property_count: 3
  slug: xweather-normals-stations-response
- name: NormalsStationsRouteResponse
  property_count: 3
  slug: xweather-normals-stations-route-response
- name: NormalsStationsSingleResponse
  property_count: 3
  slug: xweather-normals-stations-single-response
- name: ObservationsArchiveGeoJson
  property_count: 2
  slug: xweather-observations-archive-geo-json
- name: ObservationsArchiveResponse
  property_count: 3
  slug: xweather-observations-archive-response
- name: ObservationsArchiveSingleResponse
  property_count: 3
  slug: xweather-observations-archive-single-response
- name: ObservationsResponse
  property_count: 1
  slug: xweather-observations-response
- name: ObservationsSummaryGeoJson
  property_count: 2
  slug: xweather-observations-summary-geo-json
- name: ObservationsSummaryResponse
  property_count: 3
  slug: xweather-observations-summary-response
- name: ObservationsSummarySingleResponse
  property_count: 3
  slug: xweather-observations-summary-single-response
- name: PlacesAirportsGeoJson
  property_count: 2
  slug: xweather-places-airports-geo-json
- name: PlacesAirportsResponse
  property_count: 3
  slug: xweather-places-airports-response
- name: PlacesAirportsSingleResponse
  property_count: 3
  slug: xweather-places-airports-single-response
- name: PlacesGeoJson
  property_count: 2
  slug: xweather-places-geo-json
- name: PlacesPostalcodesGeoJson
  property_count: 2
  slug: xweather-places-postalcodes-geo-json
- name: PlacesPostalcodesResponse
  property_count: 3
  slug: xweather-places-postalcodes-response
- name: PlacesPostalcodesSingleResponse
  property_count: 3
  slug: xweather-places-postalcodes-single-response
- name: PlacesResponse
  property_count: 3
  slug: xweather-places-response
- name: PlacesSingleResponse
  property_count: 3
  slug: xweather-places-single-response
- name: RenewablesIrradianceArchiveGeoJson
  property_count: 2
  slug: xweather-renewables-irradiance-archive-geo-json
- name: RenewablesIrradianceArchiveResponse
  property_count: 3
  slug: xweather-renewables-irradiance-archive-response
- name: RenewablesIrradianceArchiveSingleResponse
  property_count: 3
  slug: xweather-renewables-irradiance-archive-single-response
- name: RenewablesIrradianceMonitoringGeoJson
  property_count: 2
  slug: xweather-renewables-irradiance-monitoring-geo-json
- name: RenewablesIrradianceMonitoringResponse
  property_count: 3
  slug: xweather-renewables-irradiance-monitoring-response
- name: RenewablesIrradianceMonitoringSingleResponse
  property_count: 3
  slug: xweather-renewables-irradiance-monitoring-single-response
- name: RenewablesIrradianceSummaryGeoJson
  property_count: 2
  slug: xweather-renewables-irradiance-summary-geo-json
- name: RenewablesIrradianceSummaryResponse
  property_count: 3
  slug: xweather-renewables-irradiance-summary-response
- name: RenewablesIrradianceSummarySingleResponse
  property_count: 3
  slug: xweather-renewables-irradiance-summary-single-response
- name: RenewablesIrradianceTmyGeoJson
  property_count: 2
  slug: xweather-renewables-irradiance-tmy-geo-json
- name: RenewablesIrradianceTmyResponse
  property_count: 3
  slug: xweather-renewables-irradiance-tmy-response
- name: RenewablesIrradianceTmySingleResponse
  property_count: 3
  slug: xweather-renewables-irradiance-tmy-single-response
- name: RiversGaugesGeoJson
  property_count: 2
  slug: xweather-rivers-gauges-geo-json
- name: RiversGaugesSingleResponse
  property_count: 3
  slug: xweather-rivers-gauges-single-response
- name: RiversGeoJson
  property_count: 2
  slug: xweather-rivers-geo-json
- name: RiversResponse
  property_count: 3
  slug: xweather-rivers-response
- name: RiversSingleResponse
  property_count: 3
  slug: xweather-rivers-single-response
- name: RoutePoints
  property_count: 0
  slug: xweather-route-points
- name: TropicalCyclonesResponse
  property_count: 1
  slug: xweather-tropical-cyclones-response
json_structures:
- name: Xweather Weather Api Structure
  property_count: 3
  slug: xweather-weather-api-structure
jsonld:
- class_count: 0
  name: Xweather Context
  property_count: 66
  slug: xweather-context
layout: provider
modified: '2026-10-06'
name: Xweather
nav: Providers
network: true
overview: 'Xweather publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 60 APIs, including Air Quality API, Alerts API, Conditions API, and 57 more. Tagged areas include Air Quality, Company, Data, Forecast, and Lightning.


  The Xweather catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Xweather''s developer surface includes changelog, support, getting-started guide, engineering blog, authentication, documentation, API reference, and 35 more developer resources.'
plans:
- name: Xweather Plans Pricing
  plan_count: 1
  slug: xweather-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: Xweather Rate Limits
  slug: xweather-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Xweather — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: xweather-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Xweather API Rules
  rule_count: 11
  severity_counts:
    error: 4
    hint: 1
    info: 0
    warn: 6
  slug: xweather-rules
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.7
  coverage:
    artifact_dirs: 40
    catalog_earned: 71.5
    catalog_earned_first_party: 8.0
    catalog_gap: 43.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 24.2
    contract_quality: 83.2
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 60.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 98.3
      total: 60
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/xweather/xweather-2026-06-20T201723.png
security:
- kind: authentication
  name: Xweather Authentication
  slug: xweather-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Xweather Domain Security
  slug: xweather-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: xweather-forecasts-route
  slug: xweather-forecasts-route
  url: https://artifacts.apis.io/xweather/skills/xweather-forecasts-route.md
- name: xweather-observations-by-location
  slug: xweather-observations-by-location
  url: https://artifacts.apis.io/xweather/skills/xweather-observations-by-location.md
slug: xweather
tags:
- Air Quality
- Company
- Data
- Forecast
- Lightning
- Maritime
- Observations
- Severe Weather
- Weather
- Climate
- Satellite
- Mapping
- REST
use_cases:
- description: Automatically pause and resume outdoor construction work using lightning threat nowcasts.
  name: Construction Lightning Safety
- description: Drive ramp closures and re-openings around lightning, severe weather, and visibility thresholds.
  name: Aviation Ground Operations
- description: Manage stadium and event evacuations and re-entries based on lightning and severe weather.
  name: Outdoor Sports and Events
- description: Plan grid operations, crew dispatch, and storm restoration around forecasts and alerts.
  name: Energy and Utilities
- description: Optimize routing and dispatch decisions using maritime, road weather, and severe weather feeds.
  name: Logistics and Routing
- description: Use historical and real-time storm and lightning data for claims and underwriting.
  name: Insurance and Risk
- description: Aggregate AQI and pollutant feeds for ESG and regulatory reporting.
  name: Environmental Reporting
website: https://xweather.com
---
