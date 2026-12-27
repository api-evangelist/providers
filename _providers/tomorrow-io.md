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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Tomorrow.io Agentic Access
  operation_count: 33
  slug: tomorrow-io-agentic-access
  summary_line: 33 operations · 16 acting
api_count: 2
apis:
- baseURL: https://api.tomorrow.io/v4
  baseurl_source: declared
  description: Retrieve historical weather observations and monthly climate normals for any point or polygon on Earth using the same field catalog as the realtime and forecast APIs.
  name: Tomorrow.io Historical Weather API
  phrasing_intents:
  - id: postHistorical
    intent: Get a historical weather timeline
    question: How do I pull historical weather data for a point over a time range?
  - id: getClimateNormals
    intent: Get monthly climate normals for a point
    question: What are the long-term average temperatures for a location?
  phrasing_ops: 2
  slug: tomorrow-io-historical-api
- baseURL: https://api.tomorrow.io/v4
  baseurl_source: declared
  description: Retrieve severe weather events, fires, floods, lightning swarms, and custom vector events affecting a point or geometry.
  name: Tomorrow.io Events API
  phrasing_intents:
  - id: getEvents
    intent: List weather events at a point
    question: What severe weather events are happening at a location right now?
  - id: postEvents
    intent: Query weather events with a geometry
    question: Can I run weather event queries over a polygon or polyline?
  phrasing_ops: 2
  slug: tomorrow-io-events-api
- baseURL: https://api.tomorrow.io/v4
  baseurl_source: declared
  description: Retrieve weather along an arbitrary polyline of waypoints at the times each segment is expected to be traversed — powers route optimization, logistics planning, and ETA-aware hazard detection.
  name: Tomorrow.io Weather on Routes API
  phrasing_intents:
  - id: postRoute
    intent: Get weather along a route
    question: What weather will it be like at each stop along a delivery route?
  phrasing_ops: 1
  slug: tomorrow-io-route-api
- baseURL: https://api.tomorrow.io/v4
  baseurl_source: declared
  description: Manage saved locations (points, polygons, lines) referenced by ``locationId`` across the Tomorrow.io APIs, with tag-based cohorts for fleet, customer, or asset organization.
  name: Tomorrow.io Locations API
  phrasing_intents:
  - id: listLocations
    intent: List saved weather locations
    question: Which places have I saved for weather alerts?
  - id: createLocation
    intent: Save a new weather location
    question: How do I add a new place for weather alerts?
  - id: getLocation
    intent: Get a saved weather location
    question: What coordinates and tags does one saved location have?
  - id: updateLocation
    intent: Update a saved weather location
    question: How do I change the coordinates of a saved location?
  - id: deleteLocation
    intent: Delete a saved weather location
    question: How do I remove a location from my saved list?
  - id: addLocationTags
    intent: Tag saved weather locations
    question: How do I attach tags to several saved locations at once?
  - id: removeLocationTags
    intent: Untag saved weather locations
    question: How do I remove tags from several saved locations?
  phrasing_ops: 7
  slug: tomorrow-io-locations-api
- baseURL: https://api.tomorrow.io/v4
  baseurl_source: declared
  description: Create and manage threshold-based weather alerts that evaluate Tomorrow.io data layers against custom rules for linked locations and deliver notifications via webhook, email, and the Tomorrow.io app.
  name: Tomorrow.io Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List weather alerts
    question: Which weather alerts have I set up?
  - id: createAlert
    intent: Create a weather alert
    question: How do I get an alert when the temperature drops below freezing?
  - id: getAlert
    intent: Retrieve a weather alert
    question: What condition and locations does one alert cover?
  - id: updateAlert
    intent: Update a weather alert
    question: How do I change the condition of an existing alert?
  - id: deleteAlert
    intent: Delete a weather alert
    question: How do I remove an alert I no longer need?
  - id: listAlertLocations
    intent: List locations linked to an alert
    question: Which locations is a given alert watching?
  - id: linkAlertLocations
    intent: Link locations to an alert
    question: How do I add more locations to an existing alert?
  - id: unlinkAlertLocations
    intent: Unlink locations from an alert
    question: How do I stop an alert from watching a location?
  phrasing_ops: 10
  slug: tomorrow-io-alerts-api
- baseURL: https://api.tomorrow.io/v4
  baseurl_source: declared
  description: Define and manage reusable Insights — named rules combining Tomorrow.io data layers, operators, and thresholds — that power the Events and Alerts APIs.
  name: Tomorrow.io Insights API
  phrasing_intents:
  - id: listInsights
    intent: List weather insights
    question: Which weather insights have I set up?
  - id: createInsight
    intent: Create a weather insight
    question: How do I get an alert when the wind blows above a threshold?
  - id: getInsight
    intent: Retrieve a weather insight
    question: What conditions does a specific weather insight use?
  - id: updateInsight
    intent: Update a weather insight
    question: How do I change the conditions of an existing weather insight?
  - id: deleteInsight
    intent: Delete a weather insight
    question: How do I stop a weather insight from firing?
  phrasing_ops: 5
  slug: tomorrow-io-insights-api
- baseURL: https://api.tomorrow.io/v4
  baseurl_source: declared
  description: 1h / 1d step weather forecast for the next 14 days.
  name: Tomorrow.io Forecast API
  phrasing_intents:
  - id: getWeatherForecast
    intent: Get a weather forecast for a location
    question: What will the weather be like in Paris over the next week?
  phrasing_ops: 1
  slug: tomorrow-io-forecast-api
- baseURL: https://api.tomorrow.io/v4
  baseurl_source: declared
  description: Web Mercator tile service for weather layers.
  name: Tomorrow.io Maps API
  phrasing_intents:
  - id: getMapTile
    intent: Get a weather map tile
    question: How do I display precipitation radar on a map?
  phrasing_ops: 1
  slug: tomorrow-io-maps-api
- baseURL: https://api.tomorrow.io/v4
  baseurl_source: declared
  description: Current weather conditions for a point or location.
  name: Tomorrow.io Realtime API
  phrasing_intents:
  - id: getRealtimeWeather
    intent: Get current weather for a location
    question: What is the current temperature and wind at a given latitude and longitude?
  phrasing_ops: 1
  slug: tomorrow-io-realtime-api
- baseURL: https://api.tomorrow.io/v4
  baseurl_source: declared
  description: Flexible timeline retrieval across any combination of fields and timesteps.
  name: Tomorrow.io Timelines API
  phrasing_intents:
  - id: getTimelines
    intent: Get weather data over a time range
    question: How do I get temperature and wind for a location over the next 24 hours?
  - id: postTimelines
    intent: Query weather over a polygon or polyline
    question: Can I request weather data for a whole route or polygon instead of a point?
  phrasing_ops: 2
  slug: tomorrow-io-timelines-api
- baseURL: https://api.tomorrow.io/v4
  baseurl_source: declared
  description: 30-year climate normals for a location.
  name: Tomorrow.io Climate API
  phrasing_intents:
  - id: postClimateNormals
    intent: Get 30-year climate normals for a location
    question: What were the average temperature and precipitation for a city over the last 30 years?
  phrasing_ops: 1
  slug: tomorrow-io-climate-api
arazzos:
- description: Inspect an existing alert, retune its threshold, and confirm the updated definition.
  name: Tomorrow.io Alert Threshold Tuning
  slug: tomorrow-io-alert-threshold-tuning-workflow
- description: Confirm a location exists, unlink it from an alert, then delete the saved location.
  name: Tomorrow.io Decommission a Monitored Location
  slug: tomorrow-io-decommission-location-workflow
- description: Save a location, pull its historical weather timeline, and compare against climate normals.
  name: Tomorrow.io Historical and Climate Normals Analysis
  slug: tomorrow-io-historical-and-normals-analysis-workflow
- description: Define a reusable insight, build an alert from it, bind locations, and activate monitoring.
  name: Tomorrow.io Insight-Driven Alert Setup
  slug: tomorrow-io-insight-driven-alert-setup-workflow
- description: Define an insight, then run an advanced event query filtered to that insight over an area.
  name: Tomorrow.io Insight-Scoped Event Query
  slug: tomorrow-io-insight-scoped-event-query-workflow
- description: Save a location, scan it for severe weather events, and branch on whether any are active.
  name: Tomorrow.io Location Severe Weather Events
  slug: tomorrow-io-location-severe-weather-events-workflow
- description: Read realtime precipitation for a point, then fetch the matching weather map tile.
  name: Tomorrow.io Map Tile Precipitation Overlay
  slug: tomorrow-io-map-tile-precipitation-overlay-workflow
- description: Take a realtime reading, then pull a multi-field timeline window over the same location.
  name: Tomorrow.io Realtime Snapshot then Timelines Deep Dive
  slug: tomorrow-io-realtime-then-timelines-deep-dive-workflow
- description: Compare current conditions for a location against its long-term monthly climate normals.
  name: Tomorrow.io Realtime vs Climate Normals Benchmark
  slug: tomorrow-io-realtime-vs-climate-normals-workflow
- description: Retrieve weather along a planned route, then scan the destination for severe events.
  name: Tomorrow.io Route Weather Hazard Scan
  slug: tomorrow-io-route-weather-hazard-scan-workflow
- description: Create a reusable saved location, then pull realtime conditions and a multi-day forecast for it.
  name: Tomorrow.io Saved Location Realtime and Forecast
  slug: tomorrow-io-saved-location-realtime-forecast-workflow
- description: Create a location, tag it into a cohort, confirm the tag, and read its current conditions.
  name: Tomorrow.io Tag and Monitor a Location Cohort
  slug: tomorrow-io-tag-location-cohort-workflow
artifact_total: 110
asyncapis:
- description: ''
  name: Tomorrow Io Webhooks
  slug: tomorrow-io-webhooks
collections:
- collection_type: postman
  name: Tomorrow.io Alerts API
  slug: postman-tomorrow-io-alerts-api
- collection_type: postman
  name: Tomorrow.io Events API
  slug: postman-tomorrow-io-events-api
- collection_type: postman
  name: Tomorrow.io Historical Weather API
  slug: postman-tomorrow-io-historical-api
- collection_type: postman
  name: Tomorrow.io Insights API
  slug: postman-tomorrow-io-insights-api
- collection_type: postman
  name: Tomorrow.io Locations API
  slug: postman-tomorrow-io-locations-api
- collection_type: postman
  name: Tomorrow.io Weather Maps API
  slug: postman-tomorrow-io-map-tiles-api
- collection_type: postman
  name: Tomorrow.io Weather on Routes API
  slug: postman-tomorrow-io-route-api
- collection_type: postman
  name: Tomorrow.io Weather API
  slug: postman-tomorrow-io-weather-api
- collection_type: open
  name: Tomorrow.io Alerts API
  slug: open-tomorrow-io-alerts-api
- collection_type: open
  name: Tomorrow.io Alerts Events API
  slug: open-tomorrow-io-events-api
- collection_type: open
  name: Tomorrow.io Alerts Forecast API
  slug: open-tomorrow-io-forecast-api
- collection_type: open
  name: Tomorrow.io Alerts Historical API
  slug: open-tomorrow-io-historical-api
- collection_type: open
  name: Tomorrow.io Alerts Insights API
  slug: open-tomorrow-io-insights-api
- collection_type: open
  name: Tomorrow.io Alerts Locations API
  slug: open-tomorrow-io-locations-api
- collection_type: open
  name: Tomorrow.io Weather Maps API
  slug: open-tomorrow-io-map-tiles-api
- collection_type: open
  name: Tomorrow.io Alerts Maps API
  slug: open-tomorrow-io-maps-api
- collection_type: open
  name: Tomorrow.io Alerts Realtime API
  slug: open-tomorrow-io-realtime-api
- collection_type: open
  name: Tomorrow.io Alerts Route API
  slug: open-tomorrow-io-route-api
- collection_type: open
  name: Tomorrow.io Alerts Timelines API
  slug: open-tomorrow-io-timelines-api
- collection_type: open
  name: Tomorrow.io Weather API
  slug: open-tomorrow-io-weather-api
common:
- group: start
  title: ''
  type: SignUp
  url: https://app.tomorrow.io/signup
- group: design
  href: https://artifacts.apis.io/tomorrow-io/rules/tomorrow-io-rules.yml
  title: ''
  type: Spectral
  url: rules/tomorrow-io-rules.yml
- group: design
  href: https://artifacts.apis.io/tomorrow-io/rules/tomorrow-io-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tomorrow-io-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/tomorrow-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tomorrow-io/asyncapi/tomorrow-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tomorrow-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tomorrow-io/data-model/tomorrow-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tomorrow-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tomorrow-io/changelog/tomorrow-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tomorrow-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/tomorrow-io/conventions/tomorrow-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tomorrow-io-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.tomorrow.io/reference/api-deprecation-policy
- group: design
  href: https://artifacts.apis.io/tomorrow-io/lifecycle/tomorrow-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tomorrow-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tomorrow-io/errors/tomorrow-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tomorrow-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tomorrow-io/conformance/tomorrow-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tomorrow-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/tomorrow-io/overlays/tomorrow-io-alerts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tomorrow-io-alerts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tomorrow-io/llms/tomorrow-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tomorrow-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/tomorrow-io/mcp/tomorrow-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tomorrow-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tomorrow-io/well-known/tomorrow-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tomorrow-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/tomorrow-io/hosts/tomorrow-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tomorrow-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/tomorrow-io/integrations/tomorrow-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tomorrow-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tomorrow-io/vendors/tomorrow-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tomorrow-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/tomorrow-io/packages/tomorrow-io-packages.yml
  title: ''
  type: Packages
  url: packages/tomorrow-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tomorrow.io/
- group: company
  title: ''
  type: Newsroom
  url: https://www.tomorrow.io/newsroom/
- group: company
  title: ''
  type: Website
  url: https://www.tomorrow.io/
- group: agent
  href: https://artifacts.apis.io/tomorrow-io/agentic-access/tomorrow-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tomorrow-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tomorrow-io/security/tomorrow-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tomorrow-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tomorrow-io/authentication/tomorrow-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tomorrow-io-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tomorrowio/overview
- group: design
  href: https://artifacts.apis.io/tomorrow-io/arazzo/tomorrow-io-alert-threshold-tuning-workflow.yml
  title: Tomorrow.io Alert Threshold Tuning
  type: Arazzo
  url: arazzo/tomorrow-io-alert-threshold-tuning-workflow.yml
- group: design
  href: https://artifacts.apis.io/tomorrow-io/arazzo/tomorrow-io-decommission-location-workflow.yml
  title: Tomorrow.io Decommission a Monitored Location
  type: Arazzo
  url: arazzo/tomorrow-io-decommission-location-workflow.yml
- group: design
  href: https://artifacts.apis.io/tomorrow-io/arazzo/tomorrow-io-historical-and-normals-analysis-workflow.yml
  title: Tomorrow.io Historical and Climate Normals Analysis
  type: Arazzo
  url: arazzo/tomorrow-io-historical-and-normals-analysis-workflow.yml
- group: design
  href: https://artifacts.apis.io/tomorrow-io/arazzo/tomorrow-io-insight-driven-alert-setup-workflow.yml
  title: Tomorrow.io Insight-Driven Alert Setup
  type: Arazzo
  url: arazzo/tomorrow-io-insight-driven-alert-setup-workflow.yml
- group: design
  href: https://artifacts.apis.io/tomorrow-io/arazzo/tomorrow-io-insight-scoped-event-query-workflow.yml
  title: Tomorrow.io Insight-Scoped Event Query
  type: Arazzo
  url: arazzo/tomorrow-io-insight-scoped-event-query-workflow.yml
- group: design
  href: https://artifacts.apis.io/tomorrow-io/arazzo/tomorrow-io-location-severe-weather-events-workflow.yml
  title: Tomorrow.io Location Severe Weather Events
  type: Arazzo
  url: arazzo/tomorrow-io-location-severe-weather-events-workflow.yml
- group: design
  href: https://artifacts.apis.io/tomorrow-io/arazzo/tomorrow-io-map-tile-precipitation-overlay-workflow.yml
  title: Tomorrow.io Map Tile Precipitation Overlay
  type: Arazzo
  url: arazzo/tomorrow-io-map-tile-precipitation-overlay-workflow.yml
- group: design
  href: https://artifacts.apis.io/tomorrow-io/arazzo/tomorrow-io-realtime-then-timelines-deep-dive-workflow.yml
  title: Tomorrow.io Realtime Snapshot then Timelines Deep Dive
  type: Arazzo
  url: arazzo/tomorrow-io-realtime-then-timelines-deep-dive-workflow.yml
- group: design
  href: https://artifacts.apis.io/tomorrow-io/arazzo/tomorrow-io-realtime-vs-climate-normals-workflow.yml
  title: Tomorrow.io Realtime vs Climate Normals Benchmark
  type: Arazzo
  url: arazzo/tomorrow-io-realtime-vs-climate-normals-workflow.yml
- group: design
  href: https://artifacts.apis.io/tomorrow-io/arazzo/tomorrow-io-route-weather-hazard-scan-workflow.yml
  title: Tomorrow.io Route Weather Hazard Scan
  type: Arazzo
  url: arazzo/tomorrow-io-route-weather-hazard-scan-workflow.yml
- group: design
  href: https://artifacts.apis.io/tomorrow-io/arazzo/tomorrow-io-saved-location-realtime-forecast-workflow.yml
  title: Tomorrow.io Saved Location Realtime and Forecast
  type: Arazzo
  url: arazzo/tomorrow-io-saved-location-realtime-forecast-workflow.yml
- group: design
  href: https://artifacts.apis.io/tomorrow-io/arazzo/tomorrow-io-tag-location-cohort-workflow.yml
  title: Tomorrow.io Tag and Monitor a Location Cohort
  type: Arazzo
  url: arazzo/tomorrow-io-tag-location-cohort-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://www.tomorrow.io
- group: docs
  title: Tomorrow.io API Documentation
  type: Documentation
  url: https://docs.tomorrow.io
- group: docs
  title: API Reference
  type: APIReference
  url: https://docs.tomorrow.io/reference/welcome
- group: auth
  title: API Keys
  type: Authentication
  url: https://app.tomorrow.io/development/keys
- group: start
  title: Sign Up
  type: Signup
  url: https://app.tomorrow.io/signup
- group: start
  title: Console
  type: Console
  url: https://app.tomorrow.io/signin
- group: start
  title: Recipes Sandbox
  type: Sandbox
  url: https://docs.tomorrow.io/recipes
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://docs.tomorrow.io/reference/getting-started
- group: operate
  title: Rate Limiting & Tokens
  type: RateLimits
  url: https://docs.tomorrow.io/reference/rate-limiting
- group: design
  title: Error Handling
  type: ErrorCodes
  url: https://docs.tomorrow.io/reference/error-handling
- group: operate
  title: Release Notes
  type: ChangeLog
  url: https://docs.tomorrow.io/reference/release-notes
- group: docs
  title: LLMs.txt
  type: Documentation
  url: https://docs.tomorrow.io/llms.txt
- group: docs
  title: Tomorrow.io MCP Server
  type: Documentation
  url: https://docs.tomorrow.io/reference/tomorrow-io-mcp
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.tomorrow.io/pricing/
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.tomorrow.io/legal/tos/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.tomorrow.io/legal/privacy-policy/
- group: operate
  title: Help Center
  type: Support
  url: https://support.tomorrow.io
- group: company
  title: Blog
  type: Blog
  url: https://www.tomorrow.io/blog/
- group: build
  title: Tomorrow.io API GitHub Organization
  type: GitHubOrganization
  url: https://github.com/Tomorrow-IO-API
- group: build
  title: Official Postman Collection
  type: SDKs
  url: https://github.com/Tomorrow-IO-API/tomorrow-postman
- group: build
  title: Official Code Samples
  type: SDKs
  url: https://github.com/Tomorrow-IO-API/tomorrow-samples
- group: build
  title: Weather Navigator Sample (Mapbox)
  type: SDKs
  url: https://github.com/Tomorrow-IO-API/tomorrow-route-mapbox
- group: build
  title: Tomorrow.io Timelines Widget
  type: SDKs
  url: https://github.com/Tomorrow-IO-API/tomorrow-timelines-widget
- group: build
  title: Insights Dashboard Sample
  type: SDKs
  url: https://github.com/Tomorrow-IO-API/tomorrow-events-charts
- group: build
  title: Google Cloud Function API Proxy Sample
  type: SDKs
  url: https://github.com/Tomorrow-IO-API/tomorrow-api-proxy
- group: build
  title: Netlify Edge Sample
  type: SDKs
  url: https://github.com/Tomorrow-IO-API/tomorrow-netlify
- group: build
  title: Map Spectrums and Legends
  type: SDKs
  url: https://github.com/Tomorrow-IO-API/tomorrow-map-spectrums
- group: build
  title: Official Weather Icons
  type: SDKs
  url: https://github.com/Tomorrow-IO-API/tomorrow-weather-codes
- group: build
  title: Climate Normals Visualization (Python)
  type: SDKs
  url: https://github.com/Tomorrow-IO-API/climate-normals
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tomorrow-io
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/tomorrow_io
- group: design
  href: https://artifacts.apis.io/tomorrow-io/rules/tomorrow-io-rules.yml
  title: ''
  type: SpectralRules
  url: rules/tomorrow-io-rules.yml
- group: design
  href: https://artifacts.apis.io/tomorrow-io/vocabulary/tomorrow-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tomorrow-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tomorrow-io/json-ld/tomorrow-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tomorrow-io-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/tomorrow-io/plans/tomorrow-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tomorrow-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tomorrow-io/rate-limits/tomorrow-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tomorrow-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tomorrow-io/finops/tomorrow-io-finops.yml
  title: ''
  type: FinOps
  url: finops/tomorrow-io-finops.yml
- group: build
  title: Tomorrow.io (corporate org)
  type: GitHubOrganization
  url: https://github.com/tomorrowio
created: '2026-05-24'
description: Tomorrow.io is a Boston-based weather intelligence platform combining a global proprietary numerical weather model, a constellation of microsatellite weather radars, and a developer-facing v4 REST API. The platform exposes 60+ hyperlocal data layers — core weather, air quality, pollen, solar, soil, fire, flood, lightning, maritime, aviation, road — together with map tiles, severe-weather event detection, routable forecast queries, climate normals, historical archive access, customer-defined locations, named insights, and threshold-based webhook alerts. Used by airlines, on-demand logistics platforms, agriculture, energy, and the US Air Force, Tomorrow.io's API is designed for ETA-aware route planning, geofenced alerting, agentic workflows, and large-scale operational decisioning under weather risk.
examples:
- key_count: 2
  name: Tomorrow.io Alert Example
  slug: tomorrow-io-alert-example
- key_count: 2
  name: Tomorrow.io Events Example
  slug: tomorrow-io-events-example
- key_count: 2
  name: Tomorrow.io Realtime Example
  slug: tomorrow-io-realtime-example
- key_count: 2
  name: Tomorrow.io Route Example
  slug: tomorrow-io-route-example
- key_count: 2
  name: Tomorrow.io Timelines Example
  slug: tomorrow-io-timelines-example
features:
- description: Core weather, air quality, pollen, solar, soil, fire, flood, lightning, maritime, aviation, and road layers retrievable at point, polygon, or polyline geometry.
  name: 60+ Hyperlocal Data Layers
- description: Tomorrow.io operates its own constellation of space-based weather radars to fill gaps in terrestrial radar coverage, especially over oceans and the developing world.
  name: Proprietary Microsatellite Weather Radar Constellation
- description: 60-minute minute-by-minute precipitation forecast in addition to hourly and daily timelines (Enterprise tier).
  name: Minutely Forecast Resolution
- description: Daily forecast out to 14 days on Enterprise plans, 5 days on Free.
  name: 14-Day Forecast Horizon
- description: Monthly long-term averages for benchmarking current conditions against typical patterns.
  name: Climate Normals
- description: First-class API for severe weather phenomena plus customer-defined vector events for proprietary hazard models.
  name: Severe Weather and Custom Events
- description: Define rule-based alerts that fire webhooks and emails when conditions cross thresholds for linked locations.
  name: Threshold Alerts with Webhooks
- description: Web Mercator PNG tiles for visualizing every data layer in Mapbox, MapLibre, Leaflet, OpenLayers, Google Maps.
  name: Weather Map Tiles
- description: ETA-aware weather retrieval along a polyline of waypoints for logistics, aviation, and maritime planning.
  name: Weather on Routes
- description: Official Tomorrow.io Model Context Protocol server for agentic AI access to the Weather API.
  name: MCP Server
- description: Enterprise SLA with rate-limit response headers exposed for programmatic monitoring.
  name: 99.9% Uptime SLA
- description: Tomorrow.io publishes an LLMs.txt index of every documentation page and endpoint for AI agents.
  name: LLMs.txt Indexed Documentation
finops:
- has_sources: true
  method: generated
  name: Tomorrow.io Finops
  primary_unit: request
  service_category: Weather Intelligence
  slug: tomorrow-io-finops
  template: false
integrations:
- description: Drop Tomorrow.io map tiles directly into Mapbox GL JS basemaps; official tomorrow-route-mapbox sample.
  name: Mapbox
- description: Open-source slippy-map client compatible with the Tomorrow.io Maps API.
  name: MapLibre
- description: Compatible with the Tomorrow.io Maps XYZ tile service.
  name: Leaflet
- description: Official tomorrow-api-proxy sample demonstrates key-safe proxy deployment on GCP.
  name: Google Cloud Functions
- description: Official tomorrow-netlify sample for serverless edge proxying.
  name: Netlify Edge
- description: Official Tomorrow.io Postman collection covering every v4 endpoint.
  name: Postman
- description: Official Tomorrow.io MCP server for plugging Weather, Forecast, Timelines, and Events into AI agents.
  name: Model Context Protocol (MCP)
- description: First-class webhook delivery for alert notifications.
  name: Webhooks
- description: tomorrow-events-charts open-source dashboard demonstrating the Events API.
  name: Insights Dashboard
json_schemas:
- name: Tomorrow.io Alert
  property_count: 7
  slug: tomorrow-io-alert
- name: ClimateNormalsRequest
  property_count: 3
  slug: tomorrow-io-climate-normals-request
- name: ClimateNormalsResponse
  property_count: 2
  slug: tomorrow-io-climate-normals-response
- name: Tomorrow.io Event
  property_count: 9
  slug: tomorrow-io-event
- name: HistoricalRequest
  property_count: 7
  slug: tomorrow-io-historical-request
- name: HistoricalResponse
  property_count: 1
  slug: tomorrow-io-historical-response
- name: Tomorrow.io Insight
  property_count: 5
  slug: tomorrow-io-insight
- name: Tomorrow.io Location
  property_count: 6
  slug: tomorrow-io-location
- name: RouteRequest
  property_count: 3
  slug: tomorrow-io-route-request
- name: RouteResponse
  property_count: 1
  slug: tomorrow-io-route-response
- name: Tomorrow.io Weather Values
  property_count: 20
  slug: tomorrow-io-weather-values
json_structures:
- name: Tomorrow.io Weather Values Structure
  property_count: 0
  slug: tomorrow-io-weather-values-structure
jsonld:
- class_count: 4
  name: Tomorrow Io Context
  property_count: 16
  slug: tomorrow-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.tomorrow.io over HTTP.
  name: Tomorrow.io MCP Server
  slug: tomorrow-io
modified: '2026-05-24'
name: Tomorrow.io
nav: Providers
network: true
overview: 'Tomorrow.io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Historical Weather API, Events API, Weather on Routes API, and 8 more. Tagged areas include Weather, Forecast, Climate, Risk Management, and Air Quality.


  The Tomorrow.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Tomorrow.io''s developer surface includes signup flow, changelog, authentication, developer portal, documentation, API reference, developer console, and 70 more developer resources.'
plans:
- name: Tomorrow.io Plans Pricing
  plan_count: 4
  slug: tomorrow-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 4
  name: Tomorrow.io Rate Limits
  slug: tomorrow-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tomorrow.io — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tomorrow-io-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Tomorrow.io API Rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 3
  slug: tomorrow-io-rules
score:
  band: strong
  composite: 63.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.56
  coverage:
    artifact_dirs: 41
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 72.1
    developer_ergonomics: 82.0
    discoverability: 83.3
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 63.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 9.1
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tomorrow-io/tomorrow-io-2026-06-20T195444.png
security:
- kind: authentication
  name: Tomorrow.io Authentication
  slug: tomorrow-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tomorrow.io Domain Security
  slug: tomorrow-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: tomorrow-io-events-retrieval
  slug: tomorrow-io-events-retrieval
  url: https://artifacts.apis.io/tomorrow-io/skills/tomorrow-io-events-retrieval.md
- name: tomorrow-io-insight-management
  slug: tomorrow-io-insight-management
  url: https://artifacts.apis.io/tomorrow-io/skills/tomorrow-io-insight-management.md
slug: tomorrow-io
solutions:
- description: Self-serve developer API with 60+ data layers, Postman collection, and MCP server.
  name: Weather API for Developers
- description: Operational dashboards, alerts, and decision automation built on top of the Tomorrow.io Weather API.
  name: Tomorrow.io Resilience Platform
- description: Vertical solution for airline operations centers, dispatch, and aerodrome operations.
  name: Aviation Resilience
- description: Vertical solution for utility load forecasting, generation forecasting, and outage management.
  name: Energy Resilience
- description: Vertical solution for fleet, freight, and last-mile delivery routing under weather risk.
  name: Logistics Resilience
- description: Tomorrow.io serves the US Air Force and other defense and government customers with operational weather intelligence and proprietary space-based weather radar.
  name: Government and Defense
tags:
- Weather
- Forecast
- Climate
- Risk Management
- Air Quality
- Pollen
- Lightning
- Severe Weather
- Maps
- Routing
- Satellite
- Microsatellites
- Radar
- Geospatial
- Alerts
- Historical Weather
- Fire
- Flood
- Routes
- Map Tiles
- Aviation
- Maritime
- Public APIs
use_cases:
- description: ETA-aware weather along truck, drone, and last-mile routes to avoid storms, ice, and visibility hazards.
  name: Route Optimization and Logistics
- description: Airline operations centers and dispatch use Tomorrow.io for icing, turbulence, low-level wind shear, and aerodrome forecasts.
  name: Aviation Planning
- description: Wind and solar generation forecasting, load forecasting under heat events, and outage management.
  name: Energy Forecasting
- description: Soil moisture, evapotranspiration, frost, and growing-degree-day analytics for farm operations.
  name: Agriculture
- description: Geofenced alerting for tropical storms, severe thunderstorms, hail, lightning, and flash floods.
  name: Severe Weather Alerting
- description: Game-day, race-day, and venue operations under lightning, heat, and precipitation risk.
  name: Sports and Outdoor Events
- description: Historical and climate-normals data for parametric insurance pricing and physical climate risk modeling.
  name: Insurance and Climate Risk
- description: Bulk historical timelines for training operational decision models and backtesting weather-sensitive workflows.
  name: Data Science
- description: Wave height, swell direction, and sea-state forecasting for shipping, offshore energy, and fisheries.
  name: Maritime Operations
- description: Surge demand modeling and worker-safety alerting for rideshare, delivery, and on-demand services.
  name: On-Demand Platforms
website: https://www.tomorrow.io/
---
