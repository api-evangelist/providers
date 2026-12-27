---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    error_semantics: documented
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: ShipFinder AIS Data API Agentic Access
  operation_count: 40
  slug: shipfinder-ais-data-api-agentic-access
  summary_line: 40 operations · 11 acting
api_count: 2
apis:
- baseURL: https://api.elaneglobal.com
  baseurl_source: declared
  description: The 1 AIS Dataset/1.1 Vessel Position API from ShipFinder AIS Data API — 3 operation(s) for 1 ais dataset/1.1 vessel position.
  name: ShipFinder AIS Data API 1 AIS Dataset/1.1 Vessel Position API
  phrasing_intents:
  - id: getV1AISFleetPosition
    intent: Get every vessel position in a fleet
    question: How do I see the current positions of all vessels in my fleet?
  - id: getV1AISVesselPositionMulti
    intent: Get positions for several vessels
    question: How do I look up the positions of many ships at once by MMSI?
  - id: getV1AISVesselPositionSingle
    intent: Get one vessel's position
    question: Where is a single ship right now?
  phrasing_ops: 3
  slug: shipfinder-ais-data-api-1-ais-dataset-1-1-vessel-position-api
- baseURL: https://api.elaneglobal.com
  baseurl_source: declared
  description: The 1 AIS Dataset API from ShipFinder AIS Data API — 4 operation(s) for 1 ais dataset.
  name: ShipFinder AIS Data API 1 AIS Dataset API
  phrasing_intents:
  - id: getV1AISVesselFlagInfo
    intent: Get a vessel's flag state
    question: Which country or region is a vessel registered in, by its MMSI?
  - id: getV1AISVesselSearch
    intent: Search vessels by name, call sign or MMSI
    question: How do I find a vessel's static record by its name or call sign?
  - id: getV1AISVesselsInZone
    intent: List vessels in a geographic area
    question: Which vessels are currently in a given area?
  - id: getV1AISVesselsNearby
    intent: Find vessels near a target vessel
    question: Which vessels are within 10 nautical miles of a ship?
  phrasing_ops: 4
  slug: shipfinder-ais-data-api-1-ais-dataset-api
- baseURL: https://api.elaneglobal.com
  baseurl_source: declared
  description: The 2 Voyage Dataset API from ShipFinder AIS Data API — 4 operation(s) for 2 voyage dataset.
  name: ShipFinder AIS Data API 2 Voyage Dataset API
  phrasing_intents:
  - id: getV1VoyagePortAnchoredVessels
    intent: List vessels currently anchored at a port
    question: How many vessels are waiting at a port's anchorage right now?
  - id: getV1VoyagePortBerthedVessels
    intent: List vessels currently berthed at a port
    question: Which vessels are currently docked at a port?
  - id: getV1VoyagePortExpectedArrivals
    intent: List vessels expected to arrive at a port
    question: Which vessels are expected to arrive at a port in the next week?
  - id: getV1VoyagePortInfo
    intent: Search port information by name or code
    question: What is the five-digit code for a port, given its name?
  phrasing_ops: 4
  slug: shipfinder-ais-data-api-2-voyage-dataset-api
- baseURL: https://api.elaneglobal.com
  baseurl_source: declared
  description: The 3 History Dataset API from ShipFinder AIS Data API — 6 operation(s) for 3 history dataset.
  name: ShipFinder AIS Data API 3 History Dataset API
  phrasing_intents:
  - id: getV1HistoryPortCallRecordsByPort
    intent: List port calls at a port
    question: How many vessels called at a port during a given period?
  - id: getV1HistoryPortCallRecordsByVessel
    intent: Get a vessel's port call history
    question: What ports has a given vessel called at?
  - id: getV1HistoryPortCallRecordsByVesselAtPort
    intent: Get a vessel's calls at one port
    question: When did a vessel arrive at and depart from a specific port?
  - id: getV1HistoryVesselCurrentPortCall
    intent: Check a vessel's active port call
    question: Is a vessel currently berthed at a port?
  - id: getV1HistoryVesselHistoryTrack
    intent: Get a vessel's historical track points
    question: How do I pull the historical track points for a ship over a time range?
  - id: getV1HistoryVesselStsEvents
    intent: List ship-to-ship events for a vessel
    question: Did a vessel carrying my cargo transfer goods to another ship at sea?
  phrasing_ops: 6
  slug: shipfinder-ais-data-api-3-history-dataset-api
- baseURL: https://api.elaneglobal.com
  baseurl_source: declared
  description: The 4 Prediction Dataset API from ShipFinder AIS Data API — 3 operation(s) for 4 prediction dataset.
  name: ShipFinder AIS Data API 4 Prediction Dataset API
  phrasing_intents:
  - id: getV1PredictionETA
    intent: Predict a vessel's ETA to its next port
    question: When will a vessel arrive at its next destination port?
  - id: getV1PredictionRoutePlanPointToPoint
    intent: Plan a vessel's route between two coordinates
    question: What is the planned route between two waypoints?
  - id: getV1PredictionRoutePlanPortToPort
    intent: Plan a vessel's route between two ports
    question: What is the planned route between two ports?
  phrasing_ops: 3
  slug: shipfinder-ais-data-api-4-prediction-dataset-api
- baseURL: https://api.elaneglobal.com
  baseurl_source: declared
  description: The 5 Meteorology Dataset/5.1 Global Tropical Cyclone API from ShipFinder AIS Data API — 2 operation(s) for 5 meteorology dataset/5.1 global tropical cyclone.
  name: ShipFinder AIS Data API 5 Meteorology Dataset/5.1 Global Tropical Cyclone API
  phrasing_intents:
  - id: getV1MeteorologyCycloneInfo
    intent: Get a tropical cyclone's details
    question: What wind speed and pressure did a specific typhoon have at its peak?
  - id: getV1MeteorologyCyclonesList
    intent: List global tropical cyclones
    question: Which tropical cyclones were detected this month?
  phrasing_ops: 2
  slug: shipfinder-ais-data-api-5-meteorology-dataset-5-1-global-tropical-cyclone-api
- baseURL: https://api.elaneglobal.com
  baseurl_source: declared
  description: The 5 Meteorology Dataset/5.2 Global Port Tide Predictions API from ShipFinder AIS Data API — 2 operation(s) for 5 meteorology dataset/5.2 global port tide predictions.
  name: ShipFinder AIS Data API 5 Meteorology Dataset/5.2 Global Port Tide Predictions API
  phrasing_intents:
  - id: getV1MeteorologyTideStationInfo
    intent: Get details for one tide gauge station
    question: What is the name and location of a single tide gauge station?
  - id: getV1MeteorologyTideStationList
    intent: List the world's tide gauge stations
    question: Which tide gauge stations are recorded around the world?
  phrasing_ops: 2
  slug: shipfinder-ais-data-api-5-meteorology-dataset-5-2-global-port-tide-predictions-api
- baseURL: https://api.elaneglobal.com
  baseurl_source: declared
  description: The 5 Meteorology Dataset API from ShipFinder AIS Data API — 1 operation(s) for 5 meteorology dataset.
  name: ShipFinder AIS Data API 5 Meteorology Dataset API
  phrasing_intents:
  - id: getV1MeteorologyMarineWeather
    intent: Get marine weather for a location
    question: What wind speed and direction are forecast for a ship's position?
  phrasing_ops: 1
  slug: shipfinder-ais-data-api-5-meteorology-dataset-api
- baseURL: https://api.elaneglobal.com
  baseurl_source: declared
  description: The 6 China Region Coastline Warning Dataset API from ShipFinder AIS Data API — 1 operation(s) for 6 china region coastline warning dataset.
  name: ShipFinder AIS Data API 6 China Region Coastline Warning Dataset API
  phrasing_intents:
  - id: getV1WarningNavigationalWarnings
    intent: Get navigational warnings for China's coast
    question: Are there military drills or live-fire exercises in China's coastal waters right now?
  phrasing_ops: 1
  slug: shipfinder-ais-data-api-6-china-region-coastline-warning-dataset-api
- baseURL: https://api.elaneglobal.com
  baseurl_source: declared
  description: The 7 Event Dataset/7.1 Monitored Fleet Management API from ShipFinder AIS Data API — 7 operation(s) for 7 event dataset/7.1 monitored fleet management.
  name: ShipFinder AIS Data API 7 Event Dataset/7.1 Monitored Fleet Management API
  phrasing_intents:
  - id: postV1EventAddFleet
    intent: Create a fleet from vessels
    question: How do I create a fleet and start monitoring vessels by MMSI?
  - id: postV1EventAddVesselToFleet
    intent: Add vessels to a fleet
    question: How do I add a new vessel to a fleet?
  - id: postV1EventDeleteFleet
    intent: Delete a fleet
    question: How do I delete a fleet and stop monitoring its vessels?
  - id: postV1EventDeleteFleetVessel
    intent: Remove vessels from a fleet
    question: How do I take vessels out of a fleet without deleting the fleet?
  - id: getV1EventGetFleet
    intent: Look up a fleet's vessels and settings
    question: Which vessels are in a particular fleet and what is its monitoring?
  - id: postV1EventUpdateFleetInfo
    intent: Update a fleet's vessels and monitoring
    question: How do I replace all vessels in a fleet and change its monitoring?
  - id: postV1EventUpdateFleetVessel
    intent: Replace a fleet's vessels
    question: How do I overwrite a fleet's vessels with a new list?
  phrasing_ops: 7
  slug: shipfinder-ais-data-api-7-event-dataset-7-1-monitored-fleet-management-api
- baseURL: https://api.elaneglobal.com
  baseurl_source: declared
  description: The 7 Event Dataset/7.2 Geofence Monitoring Push API from ShipFinder AIS Data API — 4 operation(s) for 7 event dataset/7.2 geofence monitoring push.
  name: ShipFinder AIS Data API 7 Event Dataset/7.2 Geofence Monitoring Push API
  phrasing_intents:
  - id: postV1EventAddGeofence
    intent: Create a geofence for vessel monitoring
    question: How do I get ShipFinder to alert me when a vessel enters a region?
  - id: deleteV1EventDeleteGeofence
    intent: Delete a geofence
    question: How do I stop vessel alerts for a region I no longer monitor?
  - id: getV1EventGetGeofence
    intent: Get a geofence's details
    question: What bounds and filter settings does a geofence have?
  - id: postV1EventUpdateGeofence
    intent: Update a geofence's bounds or URL
    question: How do I change the bounds of a geofence I already created?
  phrasing_ops: 4
  slug: shipfinder-ais-data-api-7-event-dataset-7-2-geofence-monitoring-push-api
- baseURL: https://api.elaneglobal.com
  baseurl_source: declared
  description: The 7 Event Dataset/7.3 Vessel Speed Alert Push API from ShipFinder AIS Data API — 3 operation(s) for 7 event dataset/7.3 vessel speed alert push.
  name: ShipFinder AIS Data API 7 Event Dataset/7.3 Vessel Speed Alert Push API
  phrasing_intents:
  - id: postV1EventAddVesselSpeedAlert
    intent: Subscribe to vessel speed alerts
    question: How do I get push alerts when a ship goes above a certain speed?
  - id: postV1EventDeleteVesselSpeedAlert
    intent: Remove a vessel speed alert
    question: How do I stop receiving speed alerts for a vessel?
  - id: getV1EventVesselSpeedAlertList
    intent: List vessel speed alert subscriptions
    question: Which vessels am I getting speed alerts for?
  phrasing_ops: 3
  slug: shipfinder-ais-data-api-7-event-dataset-7-3-vessel-speed-alert-push-api
arazzos:
- description: Native Arazzo workflow over the ShipFinder Global Maritime Data API. Generated by API Evangelist on 2026-08-09; every operationId is verified against openapi/shipfinder-ais-data-api-openapi.yml.
  name: Resolve a port and read berthed, anchored and inbound vessels
  slug: port-congestion-snapshot
- description: Native Arazzo workflow over the ShipFinder Global Maritime Data API. Generated by API Evangelist on 2026-08-09; every operationId is verified against openapi/shipfinder-ais-data-api-openapi.yml.
  name: Find a vessel and read its position and recent track
  slug: track-a-vessel
- description: Native Arazzo workflow over the ShipFinder Global Maritime Data API. Generated by API Evangelist on 2026-08-09; every operationId is verified against openapi/shipfinder-ais-data-api-openapi.yml.
  name: Plan a port-to-port route, predict ETA and check active tropical cyclones
  slug: voyage-plan-and-eta
artifact_total: 37
asyncapis:
- description: 'DERIVED artifact. ShipFinder documents seven push event types under its Event Dataset, each with a published JSON payload schema, but publishes no AsyncAPI document of its own. API Evangelist derived '
  name: ShipFinder Event Dataset (push)
  slug: shipfinder-ais-data-api-events-asyncapi
- description: ''
  name: Shipfinder Ais Data Api Webhooks
  slug: shipfinder-ais-data-api-webhooks
collections:
- collection_type: open
  name: ShipFinder Global Maritime Data AIS Dataset API
  slug: open-shipfinder-ais-data-api-ais-dataset-api
- collection_type: open
  name: ShipFinder Global Maritime Data China Coastline Warning Dataset API
  slug: open-shipfinder-ais-data-api-china-coastline-warning-dataset-api
- collection_type: open
  name: ShipFinder Global Maritime Data Event Dataset API
  slug: open-shipfinder-ais-data-api-event-dataset-api
- collection_type: open
  name: ShipFinder Global Maritime Data History Dataset API
  slug: open-shipfinder-ais-data-api-history-dataset-api
- collection_type: open
  name: ShipFinder Global Maritime Data Meteorology Dataset API
  slug: open-shipfinder-ais-data-api-meteorology-dataset-api
- collection_type: open
  name: ShipFinder Global Maritime Data Prediction Dataset API
  slug: open-shipfinder-ais-data-api-prediction-dataset-api
- collection_type: open
  name: ShipFinder Global Maritime Data Voyage Dataset API
  slug: open-shipfinder-ais-data-api-voyage-dataset-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.shipfinder.com/
- group: other
  href: https://artifacts.apis.io/shipfinder-ais-data-api/capabilities/shipfinder-ais-data-api-capability-edges.yml
  title: ShipFinder AIS Data API Business Capability Map
  type: CapabilityMap
  url: capabilities/shipfinder-ais-data-api-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.shipfinder.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shipfinder.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.shipfinder.com/8952919m0
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.shipfinder.com/9177505m0
- group: operate
  title: ''
  type: Support
  url: https://www.shipfinder.com/help-center
- group: start
  title: ''
  type: SignUp
  url: https://www.shipfinder.com/home/register
- group: start
  title: ''
  type: Login
  url: https://www.shipfinder.com/home/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shipfinder.com/home/plans_pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shipfinder.com/Home/TermsConditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shipfinder.com/Home/Privacy
- group: start
  title: ''
  type: Console
  url: https://open.shipfinder.com/v1/console/overview
- group: agent
  href: https://artifacts.apis.io/shipfinder-ais-data-api/llms/shipfinder-ais-data-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shipfinder-ais-data-api-llms.txt
- group: commercial
  href: https://artifacts.apis.io/shipfinder-ais-data-api/plans/shipfinder-ais-data-api-plans.yml
  title: ''
  type: Plans
  url: plans/shipfinder-ais-data-api-plans.yml
- group: operate
  href: https://artifacts.apis.io/shipfinder-ais-data-api/rate-limits/shipfinder-ais-data-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shipfinder-ais-data-api-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/shipfinder-ais-data-api/authentication/shipfinder-ais-data-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shipfinder-ais-data-api-authentication.yml
- group: design
  href: https://artifacts.apis.io/shipfinder-ais-data-api/conventions/shipfinder-ais-data-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shipfinder-ais-data-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/shipfinder-ais-data-api/errors/shipfinder-ais-data-api-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/shipfinder-ais-data-api-error-codes.yml
- group: design
  href: https://artifacts.apis.io/shipfinder-ais-data-api/vocabulary/shipfinder-ais-data-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shipfinder-ais-data-api-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/shipfinder-ais-data-api/examples/shipfinder-ais-data-api-examples.yml
  title: ''
  type: Examples
  url: examples/shipfinder-ais-data-api-examples.yml
- group: design
  href: https://artifacts.apis.io/shipfinder-ais-data-api/data-model/shipfinder-ais-data-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shipfinder-ais-data-api-data-model.yml
- group: design
  href: https://artifacts.apis.io/shipfinder-ais-data-api/lifecycle/shipfinder-ais-data-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shipfinder-ais-data-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shipfinder-ais-data-api/conformance/shipfinder-ais-data-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shipfinder-ais-data-api-conformance.yml
- group: other
  href: https://artifacts.apis.io/shipfinder-ais-data-api/overlays/shipfinder-ais-data-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shipfinder-ais-data-api-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/shipfinder-ais-data-api/packages/shipfinder-ais-data-api-packages.yml
  title: ''
  type: Packages
  url: packages/shipfinder-ais-data-api-packages.yml
- group: agent
  href: https://artifacts.apis.io/shipfinder-ais-data-api/well-known/shipfinder-ais-data-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shipfinder-ais-data-api-well-known.yml
- group: docs
  href: https://artifacts.apis.io/shipfinder-ais-data-api/asyncapi/shipfinder-ais-data-api-events-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/shipfinder-ais-data-api-events-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/shipfinder-ais-data-api/asyncapi/shipfinder-ais-data-api-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shipfinder-ais-data-api-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/shipfinder-ais-data-api/mcp/shipfinder-ais-data-api-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/shipfinder-ais-data-api-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shipfinder-ais-data-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shipfinder-ais-data-api/arazzo/track-a-vessel.yml
  title: Find a vessel and read its position and recent track
  type: Arazzo
  url: arazzo/track-a-vessel.yml
- group: design
  href: https://artifacts.apis.io/shipfinder-ais-data-api/arazzo/port-congestion-snapshot.yml
  title: Resolve a port and read berthed, anchored and inbound vessels
  type: Arazzo
  url: arazzo/port-congestion-snapshot.yml
- group: design
  href: https://artifacts.apis.io/shipfinder-ais-data-api/arazzo/voyage-plan-and-eta.yml
  title: Plan a port-to-port route, predict ETA and check active tropical cyclones
  type: Arazzo
  url: arazzo/voyage-plan-and-eta.yml
- group: agent
  href: https://artifacts.apis.io/shipfinder-ais-data-api/agentic-access/shipfinder-ais-data-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shipfinder-ais-data-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shipfinder-ais-data-api/security/shipfinder-ais-data-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipfinder-ais-data-api-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/shipfinder-ais-data-api/terms/shipfinder-ais-data-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shipfinder-ais-data-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shipfinder-ais-data-api/privacy/shipfinder-ais-data-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shipfinder-ais-data-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shipfinder-ais-data-api/eligibility/shipfinder-ais-data-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shipfinder-ais-data-api-eligibility.yml
created: '2026-08-04'
description: 'ShipFinder, operated by Singapore-based ELANE GLOBAL PTE. LTD., publishes a REST/HTTP maritime data API that turns the global AIS feed into queryable vessel intelligence. Forty documented operations are organised into seven datasets: AIS (single, multi and fleet vessel positions, vessel search, vessels nearby, vessels in a zone, flag information), Voyage (port information, currently berthed and anchored vessels, expected arrivals), History (position tracks, ship-to-ship rendezvous, port-call records by vessel and by port), Prediction (point-to-point and port-to-port route planning with deviation-node constraints, and ETA), Meteorology (global tropical cyclones, tide gauge stations, marine weather), China region coastline navigational warnings, and an Event dataset whose fleet, geofence and speed-alert operations drive seven documented webhook push streams. Authentication is a single API key carried as the "key" query parameter (or body property on writes); every response is
  JSON in a {status, msg, data} envelope where status 0 means success and errors arrive with HTTP 200. ShipFinder publishes per-endpoint OpenAPI 3.0.1 fragments on its documentation host plus an llms.txt index, and several controlled vocabularies (AIS vessel type, navigation status, sea areas, deviation nodes, AtoN types, service return codes).'
finops:
- has_sources: true
  method: derived
  name: ShipFinder AIS Data API Finops
  primary_unit: subscription
  service_category: ''
  slug: shipfinder-ais-data-api-finops
  template: false
image: https://www.shipfinder.com/Content/images/newlogo.svg
layout: provider
modified: '2026-08-09'
name: ShipFinder AIS Data API
nav: Providers
network: true
overview: 'ShipFinder AIS Data API publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including 1 AIS Dataset/1.1 Vessel Position API, 1 AIS Dataset API, 2 Voyage Dataset API, and 9 more. Tagged areas include AIS, Maritime Data, Vessel Tracking, Ship Tracking, and Vessel Data.


  The ShipFinder AIS Data API catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  ShipFinder AIS Data API''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, pricing, developer console, and 32 more developer resources.'
plans:
- name: ShipFinder AIS Data API Plans
  plan_count: 4
  slug: shipfinder-ais-data-api-plans
- name: ShipFinder AIS Data API Price Estimates
  plan_count: 0
  slug: shipfinder-ais-data-api-price-estimates
random_paper: 4
rate_limits:
- limit_count: 0
  name: ShipFinder AIS Data API Rate Limits
  slug: shipfinder-ais-data-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: ShipFinder AIS Data API API Rules
  rule_count: 40
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 3
  slug: shipfinder-ais-data-api-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.28
  coverage:
    artifact_dirs: 36
    catalog_earned: 61.5
    catalog_earned_first_party: 17.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 33.3
    contract_quality: 44.1
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 51.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shipfinder-ais-data-api/shipfinder-ais-data-api-2026-08-17T081834.png
security:
- kind: authentication
  name: ShipFinder AIS Data API Authentication
  slug: shipfinder-ais-data-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ShipFinder AIS Data API Domain Security
  slug: shipfinder-ais-data-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Monitor a fleet and receive push events
  slug: shipfinder-ais-data-api-fleet-monitoring-and-push
  url: https://artifacts.apis.io/shipfinder-ais-data-api/skills/shipfinder-ais-data-api-fleet-monitoring-and-push.md
- name: Geofence a sea area and alert on entry and exit
  slug: shipfinder-ais-data-api-geofence-alerting
  url: https://artifacts.apis.io/shipfinder-ais-data-api/skills/shipfinder-ais-data-api-geofence-alerting.md
- name: Build port call intelligence for a port
  slug: shipfinder-ais-data-api-port-call-intelligence
  url: https://artifacts.apis.io/shipfinder-ais-data-api/skills/shipfinder-ais-data-api-port-call-intelligence.md
- name: Find and track a vessel
  slug: shipfinder-ais-data-api-track-a-vessel
  url: https://artifacts.apis.io/shipfinder-ais-data-api/skills/shipfinder-ais-data-api-track-a-vessel.md
- name: Plan a voyage and predict arrival
  slug: shipfinder-ais-data-api-voyage-eta-and-routing
  url: https://artifacts.apis.io/shipfinder-ais-data-api/skills/shipfinder-ais-data-api-voyage-eta-and-routing.md
slug: shipfinder-ais-data-api
tags:
- AIS
- Maritime Data
- Vessel Tracking
- Ship Tracking
- Vessel Data
- Historical AIS
- Geospatial
- GIS
- Logistics
- Supply Chain
- Weather
- Meteorology
- Trade
- Commodities
- Compliance
- Risk Management
- Event Streaming
- Webhook
website: https://www.shipfinder.com/
---
