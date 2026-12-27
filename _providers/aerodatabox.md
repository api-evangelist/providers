---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    consent_identity: signal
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
    operation_distinctiveness: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: AeroDataBox Agentic Access
  operation_count: 42
  slug: aerodatabox-agentic-access
  summary_line: 42 operations · 4 acting
api_count: 2
apis:
- baseURL: https://prod.api.market/api/v1/aedbx/aerodatabox
  baseurl_source: declared
  description: The Aircraft API API from AeroDataBox — 6 operation(s) for aircraft api.
  name: AeroDataBox Aircraft API
  phrasing_intents:
  - id: GetAircraft
    intent: Look up one aircraft by tail number or Mode-S
    question: How do I find the details of a single aircraft by its registration?
  - id: GetAircraftRegistrations
    intent: Get an aircraft's registration history
    question: What registrations has a given aircraft held over time?
  - id: GetAllAircraft
    intent: Find all aircraft matching a tail number or Mode-S
    question: Which aircraft have ever flown under a particular tail number?
  - id: GetAirlineFleet
    intent: List an airline's active fleet
    question: What aircraft does a given airline currently operate?
  - id: GetAircraftImageByRegistration
    intent: Get a photo of an aircraft by registration
    question: Can I get a photo of an aircraft from its tail number?
  - id: SearchAircraftByTerm
    intent: Search active aircraft tail numbers
    question: Which active aircraft registrations start with a given term?
  phrasing_ops: 6
  slug: aerodatabox-aircraft-api-api
- baseURL: https://prod.api.market/api/v1/aedbx/aerodatabox
  baseurl_source: declared
  description: The Airport API API from AeroDataBox — 5 operation(s) for airport api.
  name: AeroDataBox Airport API
  phrasing_intents:
  - id: GetAirport
    intent: Look up an airport by code
    question: What are the details of an airport with a given IATA or ICAO code?
  - id: GetAirportRunways
    intent: List the runways of an airport
    question: Which runways does a specific airport have?
  - id: SearchAirportsByLocation
    intent: Find airports near a coordinate
    question: What airports are closest to a given latitude and longitude?
  - id: SearchAirportsByIpGeoLocation
    intent: Find airports near a visitor's IP location
    question: Which airports are closest to the country a visitor's IP address is located in?
  - id: SearchAirportByTerm
    intent: Search airports by free text
    question: Can I search airports by name or city with a keyword?
  phrasing_ops: 5
  slug: aerodatabox-airport-api-api
- baseURL: https://prod.api.market/api/v1/aedbx/aerodatabox
  baseurl_source: declared
  description: The Flight Alert API API from AeroDataBox — 6 operation(s) for flight alert api.
  name: AeroDataBox Flight Alert API
  phrasing_intents:
  - id: SubscribeWebhook
    intent: Subscribe a webhook to flight alerts
    question: How do I get notified by webhook when a flight's status changes?
  - id: GetWebhook
    intent: Get a webhook subscription
    question: Where can I see the details of one webhook subscription?
  - id: UnsubscribeWebhook
    intent: Remove a webhook subscription
    question: How do I stop webhook notifications for a flight?
  - id: GetWebhookList
    intent: List active webhook subscriptions
    question: Which flight alert webhooks am I subscribed to?
  - id: RefreshWebhook
    intent: Extend a webhook subscription's expiry
    question: Can I renew a webhook subscription before it expires?
  - id: GetBalance
    intent: Check the webhook subscription balance
    question: How many webhook subscription units are left on my account?
  - id: RefillBalance
    intent: Add credits to the webhook subscription balance
    question: How do I top up my webhook subscription balance?
  phrasing_ops: 7
  slug: aerodatabox-flight-alert-api-api
- baseURL: https://prod.api.market/api/v1/aedbx/aerodatabox
  baseurl_source: declared
  description: The Flight API API from AeroDataBox — 8 operation(s) for flight api.
  name: AeroDataBox Flight API
  phrasing_intents:
  - id: GetFlight_FlightNearest
    intent: Get a flight's status for the nearest date
    question: Is a flight operating today or tomorrow?
  - id: GetFlight_FlightOnSpecificDate
    intent: Get a flight's status on a specific date
    question: What was the status of a flight on a particular day?
  - id: GetFlightHistory_FlightHistory
    intent: Get a flight's history over a date range
    question: What is the schedule history of a flight over a period of days?
  - id: GetFlightDates_FlightDatesAll
    intent: List all days a flight operates
    question: On which days does a flight operate?
  - id: GetFlightDates_FlightDatesInRange
    intent: List operating days of a flight in a date range
    question: Which days in a range does a flight operate?
  - id: GetAirportFlights
    intent: List airport departures and arrivals over a time range
    question: What flights are departing or arriving at an airport in a given time window?
  - id: GetAirportFlightsRelative
    intent: List airport departures and arrivals relative to now
    question: What flights are departing or arriving at an airport in the next few hours?
  - id: SearchFlightsByTerm
    intent: Search flight numbers by a term
    question: Which flight numbers start with a given term?
  phrasing_ops: 8
  slug: aerodatabox-flight-api-api
- baseURL: https://prod.api.market/api/v1/aedbx/aerodatabox
  baseurl_source: declared
  description: The Healthcheck API API from AeroDataBox — 3 operation(s) for healthcheck api.
  name: AeroDataBox Healthcheck API
  phrasing_intents:
  - id: GetFeedServiceStatus
    intent: Check the general health of a data feed service
    question: Is a particular data feed service up overall, regardless of airport?
  - id: GetAirportFeedStatus
    intent: Check the data feed status for an airport
    question: Are live flight updates and schedules working for a specific airport?
  - id: GetFeedAirports
    intent: List airports supporting a data feed service
    question: Which airports support live flight updates?
  phrasing_ops: 3
  slug: aerodatabox-healthcheck-api-api
- baseURL: https://prod.api.market/api/v1/aedbx/aerodatabox
  baseurl_source: declared
  description: The Industry API API from AeroDataBox — 1 operation(s) for industry api.
  name: AeroDataBox Industry API
  phrasing_intents:
  - id: GetFaaLaddAircraftStatus
    intent: Check an aircraft's FAA LADD status
    question: Is a particular aircraft on the FAA LADD industry list?
  phrasing_ops: 1
  slug: aerodatabox-industry-api-api
- baseURL: https://prod.api.market/api/v1/aedbx/aerodatabox
  baseurl_source: declared
  description: The Miscellaneous API API from AeroDataBox — 4 operation(s) for miscellaneous api.
  name: AeroDataBox Miscellaneous API
  phrasing_intents:
  - id: GetAirportLocalTime
    intent: Get the local time at an airport
    question: What time is it right now at a given airport?
  - id: GetAirportSolarTime_SolarTimeCurrent
    intent: Get the sun position and sunrise/sunset at an airport
    question: Is it day or night at an airport right now?
  - id: GetAirportSolarTime_SolarTimeSpecificDate
    intent: Get sunrise and sunset for an airport on a date
    question: What time did the sun rise and set at an airport on a specific day?
  - id: GetAirportDistanceTime
    intent: Get distance and flight time between airports
    question: How far apart are two airports and how long does a flight between them take?
  phrasing_ops: 4
  slug: aerodatabox-miscellaneous-api-api
- baseURL: https://prod.api.market/api/v1/aedbx/aerodatabox
  baseurl_source: declared
  description: The Statistical API API from AeroDataBox — 8 operation(s) for statistical api.
  name: AeroDataBox Statistical API
  phrasing_intents:
  - id: GetAirportDelay_DelaysCurrent
    intent: Get an airport's current delay index
    question: What is the current delay index for an airport?
  - id: GetAirportDelay_DelaysHistorical
    intent: Get an airport's delay index at a past moment
    question: What was the delay index at an airport at a specific past time?
  - id: GetAirportDelays
    intent: Get an airport's delay index over a period
    question: How did an airport's delays change over a period of time?
  - id: GetRouteDailyStatistics_RoutesDailyCurrent
    intent: Get an airport's most popular routes today
    question: What are the most popular flight routes from an airport today?
  - id: GetRouteDailyStatistics_RoutesDailAtSpecificDate
    intent: Get an airport's routes for a past day
    question: What were the most popular routes from an airport on a specific past day?
  - id: GetGlobalDelays_GlobalDelaysCurent
    intent: Rank all airports worldwide by current delays
    question: Which airports around the world are the most delayed right now?
  - id: GetGlobalDelays_GlobalDelaysAtSpecificDate
    intent: Get the global airport delays index on a past date
    question: What was the airport delay index on a specific day last month?
  - id: GetFlightDelays
    intent: Get a flight's average delay
    question: By how much is a specific flight delayed on average?
  phrasing_ops: 8
  slug: aerodatabox-statistical-api-api
artifact_total: 374
collections:
- collection_type: open
  name: AeroDataBox API - Aviation and Flight Aircraft API API
  slug: open-aerodatabox-aircraft-api-api
- collection_type: open
  name: AeroDataBox API - Aviation and Flight Aircraft API Airport API API
  slug: open-aerodatabox-airport-api-api
- collection_type: open
  name: AeroDataBox API - Aviation and Flight Aircraft API Flight Alert API API
  slug: open-aerodatabox-flight-alert-api-api
- collection_type: open
  name: AeroDataBox API - Aviation and Flight Aircraft API Flight API API
  slug: open-aerodatabox-flight-api-api
- collection_type: open
  name: AeroDataBox API - Aviation and Flight Aircraft API Healthcheck API API
  slug: open-aerodatabox-healthcheck-api-api
- collection_type: open
  name: AeroDataBox API - Aviation and Flight Aircraft API Industry API API
  slug: open-aerodatabox-industry-api-api
- collection_type: open
  name: AeroDataBox API - Aviation and Flight Aircraft API Miscellaneous API API
  slug: open-aerodatabox-miscellaneous-api-api
- collection_type: open
  name: AeroDataBox API - Aviation and Flight Aircraft API Statistical API API
  slug: open-aerodatabox-statistical-api-api
- collection_type: open
  name: AeroDataBox API - Aviation and Flight API
  slug: open-aerodatabox
common:
- group: design
  href: https://artifacts.apis.io/aerodatabox/rules/aerodatabox-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/aerodatabox-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/aerodatabox/rules/aerodatabox-rules.yml
  title: ''
  type: Spectral
  url: rules/aerodatabox-rules.yml
- group: design
  href: https://artifacts.apis.io/aerodatabox/rules/aerodatabox-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/aerodatabox-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/aerodatabox/vocabulary/aerodatabox-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aerodatabox-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aerodatabox/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aerodatabox/data-model/aerodatabox-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aerodatabox-data-model.yml
- group: design
  href: https://artifacts.apis.io/aerodatabox/errors/aerodatabox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aerodatabox-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aerodatabox/conformance/aerodatabox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aerodatabox-conformance.yml
- group: other
  href: https://artifacts.apis.io/aerodatabox/overlays/aerodatabox-aircraft-api-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aerodatabox-aircraft-api-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/aerodatabox/llms/aerodatabox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aerodatabox-llms.txt
- group: agent
  href: https://artifacts.apis.io/aerodatabox/well-known/aerodatabox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aerodatabox-well-known.yml
- group: other
  href: https://artifacts.apis.io/aerodatabox/hosts/aerodatabox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aerodatabox-hosts.yml
- group: other
  href: https://artifacts.apis.io/aerodatabox/vendors/aerodatabox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aerodatabox-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aerodatabox.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.api.market/getting-started
- group: auth
  href: https://artifacts.apis.io/aerodatabox/authentication/aerodatabox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aerodatabox-authentication.yml
- group: other
  href: https://artifacts.apis.io/aerodatabox/capabilities/aerodatabox-capability-edges.yml
  title: AeroDataBox Business Capability Map
  type: CapabilityMap
  url: capabilities/aerodatabox-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/aerodatabox/plans/aerodatabox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aerodatabox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aerodatabox/rate-limits/aerodatabox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aerodatabox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aerodatabox/finops/aerodatabox-finops.yml
  title: ''
  type: FinOps
  url: finops/aerodatabox-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://aerodatabox.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://aerodatabox.com/news/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.aerodatabox.com/
- group: agent
  href: https://artifacts.apis.io/aerodatabox/agentic-access/aerodatabox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aerodatabox-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aerodatabox/security/aerodatabox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aerodatabox-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://doc.aerodatabox.com/
- group: start
  title: ''
  type: Portal
  url: https://www.aerodatabox.com/
- group: other
  title: RapidAPI
  type: Marketplace
  url: https://rapidapi.com/aerodatabox/api/aerodatabox
- group: other
  title: API.Market
  type: Marketplace
  url: https://api.market/store/aedbx/aerodatabox
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aerodatabox.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aerodatabox.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aerodatabox.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.aerodatabox.com/contact
- group: design
  href: https://artifacts.apis.io/aerodatabox/rules/aerodatabox-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/aerodatabox-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/aerodatabox/vocabulary/aerodatabox-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/aerodatabox-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/aerodatabox/json-ld/aerodatabox-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aerodatabox-context.jsonld
coverage:
  checked: '2026-12-07'
  detail: OpenAPI spec exists but could not be linked due to YAML formatting constraints preventing entry addition.
  evidence:
  - status: 200
    url: https://doc.aerodatabox.com/docs/openapi-direct-v1.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-02-24'
description: AeroDataBox is an affordable aviation and flight data API platform tailored for small and medium businesses, individual developers, researchers, and students. Founded in 2019, the platform provides real-time and historical flight status, aircraft information, airport data, delay statistics, and flight alert webhooks through a RESTful API available on RapidAPI and API.Market. AeroDataBox covers global aviation data across airlines, aircraft, airports, and flight operations.
examples:
- key_count: 26
  name: AeroDataBox Aircraft Contract Example
  slug: aerodatabox-aircraft-contract-example
- key_count: 6
  name: AeroDataBox Aircraft Contract Paged Collection Contract Example
  slug: aerodatabox-aircraft-contract-paged-collection-contract-example
- key_count: 5
  name: AeroDataBox Aircraft Registration Contract Example
  slug: aerodatabox-aircraft-registration-contract-example
- key_count: 14
  name: AeroDataBox Airport Contract Example
  slug: aerodatabox-airport-contract-example
- key_count: 5
  name: AeroDataBox Airport Delay Contract Example
  slug: aerodatabox-airport-delay-contract-example
- key_count: 4
  name: AeroDataBox Airport Distance Time Contract Example
  slug: aerodatabox-airport-distance-time-contract-example
- key_count: 4
  name: AeroDataBox Airport Feed Service Status Contract Example
  slug: aerodatabox-airport-feed-service-status-contract-example
- key_count: 2
  name: AeroDataBox Airport Fids Contract Example
  slug: aerodatabox-airport-fids-contract-example
- key_count: 11
  name: AeroDataBox Airport Flight Contract Example
  slug: aerodatabox-airport-flight-contract-example
- key_count: 2
  name: AeroDataBox Airport Local Time Contract Example
  slug: aerodatabox-airport-local-time-contract-example
- key_count: 6
  name: AeroDataBox Airport Urls Contract Example
  slug: aerodatabox-airport-urls-contract-example
- key_count: 2
  name: AeroDataBox Angle Example
  slug: aerodatabox-angle-example
- key_count: 2
  name: AeroDataBox Azimuth Example
  slug: aerodatabox-azimuth-example
- key_count: 2
  name: AeroDataBox Continent Contract Example
  slug: aerodatabox-continent-contract-example
- key_count: 2
  name: AeroDataBox Country Contract Example
  slug: aerodatabox-country-contract-example
- key_count: 2
  name: AeroDataBox Create Web Hook Subscription Example
  slug: aerodatabox-create-web-hook-subscription-example
- key_count: 1
  name: AeroDataBox Daily Route Stat Contract Example
  slug: aerodatabox-daily-route-stat-contract-example
- key_count: 3
  name: AeroDataBox Daily Route Stat Record Contract Example
  slug: aerodatabox-daily-route-stat-record-contract-example
- key_count: 2
  name: AeroDataBox Date Time Contract Example
  slug: aerodatabox-date-time-contract-example
- key_count: 4
  name: AeroDataBox Delay Bracket Contract Example
  slug: aerodatabox-delay-bracket-contract-example
- key_count: 5
  name: AeroDataBox Distance Example
  slug: aerodatabox-distance-example
- key_count: 2
  name: AeroDataBox Distance Flight Plan Unit Contract Example
  slug: aerodatabox-distance-flight-plan-unit-contract-example
- key_count: 1
  name: AeroDataBox Error Contract Example
  slug: aerodatabox-error-contract-example
- key_count: 4
  name: AeroDataBox Faa Ladd Aircraft Status Contract Example
  slug: aerodatabox-faa-ladd-aircraft-status-contract-example
- key_count: 4
  name: AeroDataBox Feed Service Status Contract Example
  slug: aerodatabox-feed-service-status-contract-example
- key_count: 4
  name: AeroDataBox Flight Aircraft Contract Example
  slug: aerodatabox-flight-aircraft-contract-example
- key_count: 3
  name: AeroDataBox Flight Airline Contract Example
  slug: aerodatabox-flight-airline-contract-example
- key_count: 11
  name: AeroDataBox Flight Airport Movement Contract Example
  slug: aerodatabox-flight-airport-movement-contract-example
- key_count: 5
  name: AeroDataBox Flight Batch Delay Contract Example
  slug: aerodatabox-flight-batch-delay-contract-example
- key_count: 13
  name: AeroDataBox Flight Contract Example
  slug: aerodatabox-flight-contract-example
- key_count: 2
  name: AeroDataBox Flight Data General Availability Contract Example
  slug: aerodatabox-flight-data-general-availability-contract-example
- key_count: 9
  name: AeroDataBox Flight Delay Contract Example
  slug: aerodatabox-flight-delay-contract-example
- key_count: 3
  name: AeroDataBox Flight Leg Delay Contract Example
  slug: aerodatabox-flight-leg-delay-contract-example
- key_count: 9
  name: AeroDataBox Flight Location Contract Example
  slug: aerodatabox-flight-location-contract-example
- key_count: 3
  name: AeroDataBox Flight Notification Contract Example
  slug: aerodatabox-flight-notification-contract-example
- key_count: 15
  name: AeroDataBox Flight Notification Item Contract Example
  slug: aerodatabox-flight-notification-item-contract-example
- key_count: 8
  name: AeroDataBox Flight Plan Contract Example
  slug: aerodatabox-flight-plan-contract-example
- key_count: 1
  name: AeroDataBox Flight Search Item Contract Example
  slug: aerodatabox-flight-search-item-contract-example
- key_count: 2
  name: AeroDataBox Geo Coordinates Contract Example
  slug: aerodatabox-geo-coordinates-contract-example
- key_count: 3
  name: AeroDataBox Geo Coordinates Contract Listing Airport Contract Search Result Collection Contract Example
  slug: aerodatabox-geo-coordinates-contract-listing-airport-contract-search-result-collection-contract-example
- key_count: 6
  name: AeroDataBox Getaircraft Example
  slug: aerodatabox-getaircraft-example
- key_count: 6
  name: AeroDataBox Getaircraftimagebyregistration Example
  slug: aerodatabox-getaircraftimagebyregistration-example
- key_count: 6
  name: AeroDataBox Getaircraftregistrations Example
  slug: aerodatabox-getaircraftregistrations-example
- key_count: 6
  name: AeroDataBox Getairlinefleet Example
  slug: aerodatabox-getairlinefleet-example
- key_count: 6
  name: AeroDataBox Getairport Example
  slug: aerodatabox-getairport-example
- key_count: 6
  name: AeroDataBox Getairportdelay Delayscurrent Example
  slug: aerodatabox-getairportdelay-delayscurrent-example
- key_count: 6
  name: AeroDataBox Getairportdelay Delayshistorical Example
  slug: aerodatabox-getairportdelay-delayshistorical-example
- key_count: 6
  name: AeroDataBox Getairportdelays Example
  slug: aerodatabox-getairportdelays-example
- key_count: 6
  name: AeroDataBox Getairportdistancetime Example
  slug: aerodatabox-getairportdistancetime-example
- key_count: 6
  name: AeroDataBox Getairportfeedstatus Example
  slug: aerodatabox-getairportfeedstatus-example
- key_count: 6
  name: AeroDataBox Getairportflights Example
  slug: aerodatabox-getairportflights-example
- key_count: 6
  name: AeroDataBox Getairportflightsrelative Example
  slug: aerodatabox-getairportflightsrelative-example
- key_count: 6
  name: AeroDataBox Getairportlocaltime Example
  slug: aerodatabox-getairportlocaltime-example
- key_count: 6
  name: AeroDataBox Getairportrunways Example
  slug: aerodatabox-getairportrunways-example
- key_count: 6
  name: AeroDataBox Getairportsolartime Solartimecurrent Example
  slug: aerodatabox-getairportsolartime-solartimecurrent-example
- key_count: 6
  name: AeroDataBox Getairportsolartime Solartimespecificdate Example
  slug: aerodatabox-getairportsolartime-solartimespecificdate-example
- key_count: 6
  name: AeroDataBox Getallaircraft Example
  slug: aerodatabox-getallaircraft-example
- key_count: 6
  name: AeroDataBox Getbalance Example
  slug: aerodatabox-getbalance-example
- key_count: 6
  name: AeroDataBox Getfaaladdaircraftstatus Example
  slug: aerodatabox-getfaaladdaircraftstatus-example
- key_count: 6
  name: AeroDataBox Getfeedairports Example
  slug: aerodatabox-getfeedairports-example
- key_count: 6
  name: AeroDataBox Getfeedservicestatus Example
  slug: aerodatabox-getfeedservicestatus-example
- key_count: 6
  name: AeroDataBox Getflight Flightnearest Example
  slug: aerodatabox-getflight-flightnearest-example
- key_count: 6
  name: AeroDataBox Getflight Flightonspecificdate Example
  slug: aerodatabox-getflight-flightonspecificdate-example
- key_count: 6
  name: AeroDataBox Getflightdates Flightdatesall Example
  slug: aerodatabox-getflightdates-flightdatesall-example
- key_count: 6
  name: AeroDataBox Getflightdates Flightdatesinrange Example
  slug: aerodatabox-getflightdates-flightdatesinrange-example
- key_count: 6
  name: AeroDataBox Getflightdelays Example
  slug: aerodatabox-getflightdelays-example
- key_count: 6
  name: AeroDataBox Getflighthistory Flighthistory Example
  slug: aerodatabox-getflighthistory-flighthistory-example
- key_count: 6
  name: AeroDataBox Getglobaldelays Globaldelaysatspecificdate Example
  slug: aerodatabox-getglobaldelays-globaldelaysatspecificdate-example
- key_count: 6
  name: AeroDataBox Getglobaldelays Globaldelayscurent Example
  slug: aerodatabox-getglobaldelays-globaldelayscurent-example
- key_count: 6
  name: AeroDataBox Getroutedailystatistics Routesdailatspecificdate Example
  slug: aerodatabox-getroutedailystatistics-routesdailatspecificdate-example
- key_count: 6
  name: AeroDataBox Getroutedailystatistics Routesdailycurrent Example
  slug: aerodatabox-getroutedailystatistics-routesdailycurrent-example
- key_count: 6
  name: AeroDataBox Getwebhook Example
  slug: aerodatabox-getwebhook-example
- key_count: 6
  name: AeroDataBox Getwebhooklist Example
  slug: aerodatabox-getwebhooklist-example
- key_count: 9
  name: AeroDataBox Listing Airport Contract Example
  slug: aerodatabox-listing-airport-contract-example
- key_count: 2
  name: AeroDataBox Percentile Bracket Contract Example
  slug: aerodatabox-percentile-bracket-contract-example
- key_count: 3
  name: AeroDataBox Pressure Example
  slug: aerodatabox-pressure-example
- key_count: 6
  name: AeroDataBox Refillbalance Example
  slug: aerodatabox-refillbalance-example
- key_count: 6
  name: AeroDataBox Refreshwebhook Example
  slug: aerodatabox-refreshwebhook-example
- key_count: 7
  name: AeroDataBox Resource Contract Example
  slug: aerodatabox-resource-contract-example
- key_count: 9
  name: AeroDataBox Runway Contract Example
  slug: aerodatabox-runway-contract-example
- key_count: 6
  name: AeroDataBox Searchaircraftbyterm Example
  slug: aerodatabox-searchaircraftbyterm-example
- key_count: 6
  name: AeroDataBox Searchairportbyterm Example
  slug: aerodatabox-searchairportbyterm-example
- key_count: 6
  name: AeroDataBox Searchairportsbyipgeolocation Example
  slug: aerodatabox-searchairportsbyipgeolocation-example
- key_count: 6
  name: AeroDataBox Searchairportsbylocation Example
  slug: aerodatabox-searchairportsbylocation-example
- key_count: 6
  name: AeroDataBox Searchflightsbyterm Example
  slug: aerodatabox-searchflightsbyterm-example
- key_count: 13
  name: AeroDataBox Solar State Contract Example
  slug: aerodatabox-solar-state-contract-example
- key_count: 4
  name: AeroDataBox Speed Example
  slug: aerodatabox-speed-example
- key_count: 2
  name: AeroDataBox Speed Flight Plan Unit Contract Example
  slug: aerodatabox-speed-flight-plan-unit-contract-example
- key_count: 3
  name: AeroDataBox String Aircraft Contract Search Result Collection Contract Example
  slug: aerodatabox-string-aircraft-contract-search-result-collection-contract-example
- key_count: 2
  name: AeroDataBox String Collection Contract Example
  slug: aerodatabox-string-collection-contract-example
- key_count: 3
  name: AeroDataBox String Flight Search Item Contract Search Result Collection Contract Example
  slug: aerodatabox-string-flight-search-item-contract-search-result-collection-contract-example
- key_count: 3
  name: AeroDataBox String Listing Airport Contract Search Result Collection Contract Example
  slug: aerodatabox-string-listing-airport-contract-search-result-collection-contract-example
- key_count: 2
  name: AeroDataBox Subscriber Contract Example
  slug: aerodatabox-subscriber-contract-example
- key_count: 6
  name: AeroDataBox Subscribewebhook Example
  slug: aerodatabox-subscribewebhook-example
- key_count: 3
  name: AeroDataBox Subscription Balance Contract Example
  slug: aerodatabox-subscription-balance-contract-example
- key_count: 9
  name: AeroDataBox Subscription Contract Example
  slug: aerodatabox-subscription-contract-example
- key_count: 2
  name: AeroDataBox Subscription Subject Contract Example
  slug: aerodatabox-subscription-subject-contract-example
- key_count: 1
  name: AeroDataBox Subscriptions Balance Refill Request Contract Example
  slug: aerodatabox-subscriptions-balance-refill-request-contract-example
- key_count: 6
  name: AeroDataBox Unsubscribewebhook Example
  slug: aerodatabox-unsubscribewebhook-example
features:
- description: Live flight tracking with departure and arrival times, current status, and delay information for flights worldwide.
  name: Real-Time Flight Status
- description: Flight Information Display System data showing all departures and arrivals at any airport for a given time window.
  name: FIDS Airport Departures and Arrivals
- description: Lookup aircraft by tail number, registration, or ICAO24 hex code with fleet data, registration history, and images.
  name: Aircraft Search and Profiles
- description: Find airports by geographic coordinates, IP address geolocation, or free-text search with runway data included.
  name: Airport Search by Location
- description: Current and historical delay data for airports and specific flight numbers enabling trend analysis and SLA monitoring.
  name: Flight Delay Statistics
- description: Push notification subscriptions for real-time flight status changes, supporting event-driven application architectures.
  name: Webhook Flight Alerts
- description: FAA Limiting Aircraft Data Displayed (LADD) status lookup to determine if an aircraft is opted out of public tracking.
  name: FAA LADD Status
- description: Sunrise, sunset, and solar position data for any airport and date, useful for scheduling and operations planning.
  name: Solar Time Calculations
- description: Daily route statistics for airports showing which routes operate and their frequency.
  name: Route Statistics
finops:
- has_sources: true
  method: generated
  name: AeroDataBox Finops
  primary_unit: ''
  service_category: Aviation Data
  slug: aerodatabox-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aerodatabox.png
integrations:
- description: Available on RapidAPI Hub with interactive API playground and usage metering for easy developer onboarding.
  name: RapidAPI
- description: Available on API.Market marketplace with official OpenAPI v3 specifications for download and code generation.
  name: API.Market
- description: Integrates with any webhook-capable endpoint for real-time flight status push notifications.
  name: Webhook Endpoints
json_schemas:
- name: AircraftContractPagedCollectionContract
  property_count: 6
  slug: aerodatabox-aircraft-contract-paged-collection-contract
- name: AircraftContract
  property_count: 26
  slug: aerodatabox-aircraft-contract
- name: AircraftRegistrationContract
  property_count: 5
  slug: aerodatabox-aircraft-registration-contract
- name: AircraftSearchByEnum
  property_count: 0
  slug: aerodatabox-aircraft-search-by-enum
- name: AircraftContract
  property_count: 26
  slug: aerodatabox-aircraftcontract
- name: AircraftContractPagedCollectionContract
  property_count: 6
  slug: aerodatabox-aircraftcontractpagedcollectioncontract
- name: AircraftRegistrationContract
  property_count: 5
  slug: aerodatabox-aircraftregistrationcontract
- name: AircraftSearchByEnum
  property_count: 0
  slug: aerodatabox-aircraftsearchbyenum
- name: AirportCodesByEnum
  property_count: 0
  slug: aerodatabox-airport-codes-by-enum
- name: AirportContract
  property_count: 14
  slug: aerodatabox-airport-contract
- name: AirportDelayContract
  property_count: 5
  slug: aerodatabox-airport-delay-contract
- name: AirportDistanceTimeContract
  property_count: 4
  slug: aerodatabox-airport-distance-time-contract
- name: AirportFeedServiceStatusContract
  property_count: 4
  slug: aerodatabox-airport-feed-service-status-contract
- name: AirportFidsContract
  property_count: 2
  slug: aerodatabox-airport-fids-contract
- name: AirportFlightContract
  property_count: 11
  slug: aerodatabox-airport-flight-contract
- name: AirportLocalTimeContract
  property_count: 2
  slug: aerodatabox-airport-local-time-contract
- name: AirportUrlsContract
  property_count: 6
  slug: aerodatabox-airport-urls-contract
- name: AirportCodesByEnum
  property_count: 0
  slug: aerodatabox-airportcodesbyenum
- name: AirportContract
  property_count: 14
  slug: aerodatabox-airportcontract
- name: AirportDelayContract
  property_count: 5
  slug: aerodatabox-airportdelaycontract
- name: AirportDistanceTimeContract
  property_count: 4
  slug: aerodatabox-airportdistancetimecontract
- name: AirportFeedServiceStatusContract
  property_count: 4
  slug: aerodatabox-airportfeedservicestatuscontract
- name: AirportFidsContract
  property_count: 2
  slug: aerodatabox-airportfidscontract
- name: AirportFlightContract
  property_count: 11
  slug: aerodatabox-airportflightcontract
- name: AirportLocalTimeContract
  property_count: 2
  slug: aerodatabox-airportlocaltimecontract
- name: AirportUrlsContract
  property_count: 6
  slug: aerodatabox-airporturlscontract
- name: Angle
  property_count: 2
  slug: aerodatabox-angle
- name: Azimuth
  property_count: 2
  slug: aerodatabox-azimuth
- name: CodeshareStatus
  property_count: 0
  slug: aerodatabox-codeshare-status
- name: CodeshareStatus
  property_count: 0
  slug: aerodatabox-codesharestatus
- name: ContinentContract
  property_count: 2
  slug: aerodatabox-continent-contract
- name: ContinentContract
  property_count: 2
  slug: aerodatabox-continentcontract
- name: CountryContract
  property_count: 2
  slug: aerodatabox-country-contract
- name: CountryContract
  property_count: 2
  slug: aerodatabox-countrycontract
- name: CreateWebHookSubscription
  property_count: 2
  slug: aerodatabox-create-web-hook-subscription
- name: CreateWebHookSubscription
  property_count: 2
  slug: aerodatabox-createwebhooksubscription
- name: DailyRouteStatContract
  property_count: 1
  slug: aerodatabox-daily-route-stat-contract
- name: DailyRouteStatRecordContract
  property_count: 3
  slug: aerodatabox-daily-route-stat-record-contract
- name: DailyRouteStatContract
  property_count: 1
  slug: aerodatabox-dailyroutestatcontract
- name: DailyRouteStatRecordContract
  property_count: 3
  slug: aerodatabox-dailyroutestatrecordcontract
- name: DateTimeContract
  property_count: 2
  slug: aerodatabox-date-time-contract
- name: DateTimeContract
  property_count: 2
  slug: aerodatabox-datetimecontract
- name: DayTime
  property_count: 0
  slug: aerodatabox-day-time
- name: DayTime
  property_count: 0
  slug: aerodatabox-daytime
- name: DelayBracketContract
  property_count: 4
  slug: aerodatabox-delay-bracket-contract
- name: DelayBracketContract
  property_count: 4
  slug: aerodatabox-delaybracketcontract
- name: DistanceFlightPlanUnitContract
  property_count: 2
  slug: aerodatabox-distance-flight-plan-unit-contract
- name: Distance
  property_count: 5
  slug: aerodatabox-distance
- name: DistanceFlightPlanUnitContract
  property_count: 2
  slug: aerodatabox-distanceflightplanunitcontract
- name: EngineType
  property_count: 0
  slug: aerodatabox-engine-type
- name: EngineType
  property_count: 0
  slug: aerodatabox-enginetype
- name: ErrorContract
  property_count: 1
  slug: aerodatabox-error-contract
- name: ErrorContract
  property_count: 1
  slug: aerodatabox-errorcontract
- name: FaaLaddAircraftStatusContract
  property_count: 4
  slug: aerodatabox-faa-ladd-aircraft-status-contract
- name: FaaLaddAircraftStatusContract
  property_count: 4
  slug: aerodatabox-faaladdaircraftstatuscontract
- name: FeedServiceEnum
  property_count: 0
  slug: aerodatabox-feed-service-enum
- name: FeedServiceStatusContract
  property_count: 4
  slug: aerodatabox-feed-service-status-contract
- name: FeedServiceStatus
  property_count: 0
  slug: aerodatabox-feed-service-status
- name: FeedServiceEnum
  property_count: 0
  slug: aerodatabox-feedserviceenum
- name: FeedServiceStatus
  property_count: 0
  slug: aerodatabox-feedservicestatus
- name: FeedServiceStatusContract
  property_count: 4
  slug: aerodatabox-feedservicestatuscontract
- name: FlightAircraftContract
  property_count: 4
  slug: aerodatabox-flight-aircraft-contract
- name: FlightAirlineContract
  property_count: 3
  slug: aerodatabox-flight-airline-contract
- name: FlightAirportMovementContract
  property_count: 11
  slug: aerodatabox-flight-airport-movement-contract
- name: FlightAirportMovementQualityEnum
  property_count: 0
  slug: aerodatabox-flight-airport-movement-quality-enum
- name: FlightBatchDelayContract
  property_count: 5
  slug: aerodatabox-flight-batch-delay-contract
- name: FlightContract
  property_count: 13
  slug: aerodatabox-flight-contract
- name: FlightDataGeneralAvailabilityContract
  property_count: 2
  slug: aerodatabox-flight-data-general-availability-contract
- name: FlightDelayContract
  property_count: 9
  slug: aerodatabox-flight-delay-contract
- name: FlightDirection
  property_count: 0
  slug: aerodatabox-flight-direction
- name: FlightLegDelayContract
  property_count: 3
  slug: aerodatabox-flight-leg-delay-contract
- name: FlightLocationContract
  property_count: 9
  slug: aerodatabox-flight-location-contract
- name: FlightNotificationContract
  property_count: 3
  slug: aerodatabox-flight-notification-contract
- name: FlightNotificationItemContract
  property_count: 15
  slug: aerodatabox-flight-notification-item-contract
- name: FlightPlanContract
  property_count: 8
  slug: aerodatabox-flight-plan-contract
- name: FlightPlanStatus
  property_count: 0
  slug: aerodatabox-flight-plan-status
- name: FlightRules
  property_count: 0
  slug: aerodatabox-flight-rules
- name: FlightSearchByEnum
  property_count: 0
  slug: aerodatabox-flight-search-by-enum
- name: FlightSearchItemContract
  property_count: 1
  slug: aerodatabox-flight-search-item-contract
- name: FlightStatus
  property_count: 0
  slug: aerodatabox-flight-status
- name: FlightType
  property_count: 0
  slug: aerodatabox-flight-type
- name: FlightAircraftContract
  property_count: 4
  slug: aerodatabox-flightaircraftcontract
- name: FlightAirlineContract
  property_count: 3
  slug: aerodatabox-flightairlinecontract
- name: FlightAirportMovementContract
  property_count: 11
  slug: aerodatabox-flightairportmovementcontract
- name: FlightAirportMovementQualityEnum
  property_count: 0
  slug: aerodatabox-flightairportmovementqualityenum
- name: FlightBatchDelayContract
  property_count: 5
  slug: aerodatabox-flightbatchdelaycontract
- name: FlightContract
  property_count: 13
  slug: aerodatabox-flightcontract
- name: FlightDataGeneralAvailabilityContract
  property_count: 2
  slug: aerodatabox-flightdatageneralavailabilitycontract
- name: FlightDelayContract
  property_count: 9
  slug: aerodatabox-flightdelaycontract
- name: FlightDirection
  property_count: 0
  slug: aerodatabox-flightdirection
- name: FlightLegDelayContract
  property_count: 3
  slug: aerodatabox-flightlegdelaycontract
- name: FlightLocationContract
  property_count: 9
  slug: aerodatabox-flightlocationcontract
- name: FlightNotificationContract
  property_count: 3
  slug: aerodatabox-flightnotificationcontract
- name: FlightNotificationItemContract
  property_count: 15
  slug: aerodatabox-flightnotificationitemcontract
- name: FlightPlanContract
  property_count: 8
  slug: aerodatabox-flightplancontract
- name: FlightPlanStatus
  property_count: 0
  slug: aerodatabox-flightplanstatus
- name: FlightRules
  property_count: 0
  slug: aerodatabox-flightrules
- name: FlightSearchByEnum
  property_count: 0
  slug: aerodatabox-flightsearchbyenum
- name: FlightSearchItemContract
  property_count: 1
  slug: aerodatabox-flightsearchitemcontract
- name: FlightStatus
  property_count: 0
  slug: aerodatabox-flightstatus
- name: FlightType
  property_count: 0
  slug: aerodatabox-flighttype
- name: GeoCoordinatesContractListingAirportContractSearchResultCollectionContract
  property_count: 3
  slug: aerodatabox-geo-coordinates-contract-listing-airport-contract-search-result-collection-contract
- name: GeoCoordinatesContract
  property_count: 2
  slug: aerodatabox-geo-coordinates-contract
- name: GeoCoordinatesContract
  property_count: 2
  slug: aerodatabox-geocoordinatescontract
- name: GeoCoordinatesContractListingAirportContractSearchResultCollectionContract
  property_count: 3
  slug: aerodatabox-geocoordinatescontractlistingairportcontractsearchresultcoll
- name: LicenseType
  property_count: 0
  slug: aerodatabox-license-type
- name: LicenseType
  property_count: 0
  slug: aerodatabox-licensetype
- name: ListingAirportContract
  property_count: 9
  slug: aerodatabox-listing-airport-contract
- name: ListingAirportContract
  property_count: 9
  slug: aerodatabox-listingairportcontract
- name: ModelFlightTimeEnum
  property_count: 0
  slug: aerodatabox-model-flight-time-enum
- name: ModelFlightTimeEnum
  property_count: 0
  slug: aerodatabox-modelflighttimeenum
- name: PercentileBracketContract
  property_count: 2
  slug: aerodatabox-percentile-bracket-contract
- name: PercentileBracketContract
  property_count: 2
  slug: aerodatabox-percentilebracketcontract
- name: Pressure
  property_count: 3
  slug: aerodatabox-pressure
- name: ResourceContract
  property_count: 7
  slug: aerodatabox-resource-contract
- name: ResourceContract
  property_count: 7
  slug: aerodatabox-resourcecontract
- name: RunwayContract
  property_count: 9
  slug: aerodatabox-runway-contract
- name: RunwayContract
  property_count: 9
  slug: aerodatabox-runwaycontract
- name: SolarStateContract
  property_count: 13
  slug: aerodatabox-solar-state-contract
- name: SolarStateContract
  property_count: 13
  slug: aerodatabox-solarstatecontract
- name: SpeedFlightPlanUnitContract
  property_count: 2
  slug: aerodatabox-speed-flight-plan-unit-contract
- name: Speed
  property_count: 4
  slug: aerodatabox-speed
- name: SpeedFlightPlanUnitContract
  property_count: 2
  slug: aerodatabox-speedflightplanunitcontract
- name: StatisticClass
  property_count: 0
  slug: aerodatabox-statistic-class
- name: StatisticClass
  property_count: 0
  slug: aerodatabox-statisticclass
- name: StringAircraftContractSearchResultCollectionContract
  property_count: 3
  slug: aerodatabox-string-aircraft-contract-search-result-collection-contract
- name: StringCollectionContract
  property_count: 2
  slug: aerodatabox-string-collection-contract
- name: StringFlightSearchItemContractSearchResultCollectionContract
  property_count: 3
  slug: aerodatabox-string-flight-search-item-contract-search-result-collection-contract
- name: StringListingAirportContractSearchResultCollectionContract
  property_count: 3
  slug: aerodatabox-string-listing-airport-contract-search-result-collection-contract
- name: StringAircraftContractSearchResultCollectionContract
  property_count: 3
  slug: aerodatabox-stringaircraftcontractsearchresultcollectioncontract
- name: StringCollectionContract
  property_count: 2
  slug: aerodatabox-stringcollectioncontract
- name: StringFlightSearchItemContractSearchResultCollectionContract
  property_count: 3
  slug: aerodatabox-stringflightsearchitemcontractsearchresultcollectioncontract
- name: StringListingAirportContractSearchResultCollectionContract
  property_count: 3
  slug: aerodatabox-stringlistingairportcontractsearchresultcollectioncontract
- name: SubscriberContract
  property_count: 2
  slug: aerodatabox-subscriber-contract
- name: SubscriberContract
  property_count: 2
  slug: aerodatabox-subscribercontract
- name: SubscriptionBalanceContract
  property_count: 3
  slug: aerodatabox-subscription-balance-contract
- name: SubscriptionBillingType
  property_count: 0
  slug: aerodatabox-subscription-billing-type
- name: SubscriptionContract
  property_count: 9
  slug: aerodatabox-subscription-contract
- name: SubscriptionSubjectContract
  property_count: 2
  slug: aerodatabox-subscription-subject-contract
- name: SubscriptionSubjectType
  property_count: 0
  slug: aerodatabox-subscription-subject-type
- name: SubscriptionBalanceContract
  property_count: 3
  slug: aerodatabox-subscriptionbalancecontract
- name: SubscriptionBillingType
  property_count: 0
  slug: aerodatabox-subscriptionbillingtype
- name: SubscriptionContract
  property_count: 9
  slug: aerodatabox-subscriptioncontract
- name: SubscriptionsBalanceRefillRequestContract
  property_count: 1
  slug: aerodatabox-subscriptions-balance-refill-request-contract
- name: SubscriptionsBalanceRefillRequestContract
  property_count: 1
  slug: aerodatabox-subscriptionsbalancerefillrequestcontract
- name: SubscriptionSubjectContract
  property_count: 2
  slug: aerodatabox-subscriptionsubjectcontract
- name: SubscriptionSubjectType
  property_count: 0
  slug: aerodatabox-subscriptionsubjecttype
- name: SurfaceType
  property_count: 0
  slug: aerodatabox-surface-type
- name: SurfaceType
  property_count: 0
  slug: aerodatabox-surfacetype
json_structures:
- name: AeroDataBox Aircraft Contract Paged Collection Contract Structure
  property_count: 6
  slug: aerodatabox-aircraft-contract-paged-collection-contract-structure
- name: AeroDataBox Aircraft Contract Structure
  property_count: 26
  slug: aerodatabox-aircraft-contract-structure
- name: AeroDataBox Aircraft Registration Contract Structure
  property_count: 5
  slug: aerodatabox-aircraft-registration-contract-structure
- name: AeroDataBox Aircraft Search By Enum Structure
  property_count: 0
  slug: aerodatabox-aircraft-search-by-enum-structure
- name: AeroDataBox Airport Codes By Enum Structure
  property_count: 0
  slug: aerodatabox-airport-codes-by-enum-structure
- name: AeroDataBox Airport Contract Structure
  property_count: 14
  slug: aerodatabox-airport-contract-structure
- name: AeroDataBox Airport Delay Contract Structure
  property_count: 5
  slug: aerodatabox-airport-delay-contract-structure
- name: AeroDataBox Airport Distance Time Contract Structure
  property_count: 4
  slug: aerodatabox-airport-distance-time-contract-structure
- name: AeroDataBox Airport Feed Service Status Contract Structure
  property_count: 4
  slug: aerodatabox-airport-feed-service-status-contract-structure
- name: AeroDataBox Airport Fids Contract Structure
  property_count: 2
  slug: aerodatabox-airport-fids-contract-structure
- name: AeroDataBox Airport Flight Contract Structure
  property_count: 11
  slug: aerodatabox-airport-flight-contract-structure
- name: AeroDataBox Airport Local Time Contract Structure
  property_count: 2
  slug: aerodatabox-airport-local-time-contract-structure
- name: AeroDataBox Airport Urls Contract Structure
  property_count: 6
  slug: aerodatabox-airport-urls-contract-structure
- name: AeroDataBox Angle Structure
  property_count: 2
  slug: aerodatabox-angle-structure
- name: AeroDataBox Azimuth Structure
  property_count: 2
  slug: aerodatabox-azimuth-structure
- name: AeroDataBox Codeshare Status Structure
  property_count: 0
  slug: aerodatabox-codeshare-status-structure
- name: AeroDataBox Continent Contract Structure
  property_count: 2
  slug: aerodatabox-continent-contract-structure
- name: AeroDataBox Country Contract Structure
  property_count: 2
  slug: aerodatabox-country-contract-structure
- name: AeroDataBox Create Web Hook Subscription Structure
  property_count: 2
  slug: aerodatabox-create-web-hook-subscription-structure
- name: AeroDataBox Daily Route Stat Contract Structure
  property_count: 1
  slug: aerodatabox-daily-route-stat-contract-structure
- name: AeroDataBox Daily Route Stat Record Contract Structure
  property_count: 3
  slug: aerodatabox-daily-route-stat-record-contract-structure
- name: AeroDataBox Date Time Contract Structure
  property_count: 2
  slug: aerodatabox-date-time-contract-structure
- name: AeroDataBox Day Time Structure
  property_count: 0
  slug: aerodatabox-day-time-structure
- name: AeroDataBox Delay Bracket Contract Structure
  property_count: 4
  slug: aerodatabox-delay-bracket-contract-structure
- name: AeroDataBox Distance Flight Plan Unit Contract Structure
  property_count: 2
  slug: aerodatabox-distance-flight-plan-unit-contract-structure
- name: AeroDataBox Distance Structure
  property_count: 5
  slug: aerodatabox-distance-structure
- name: AeroDataBox Engine Type Structure
  property_count: 0
  slug: aerodatabox-engine-type-structure
- name: AeroDataBox Error Contract Structure
  property_count: 1
  slug: aerodatabox-error-contract-structure
- name: AeroDataBox Faa Ladd Aircraft Status Contract Structure
  property_count: 4
  slug: aerodatabox-faa-ladd-aircraft-status-contract-structure
- name: AeroDataBox Feed Service Enum Structure
  property_count: 0
  slug: aerodatabox-feed-service-enum-structure
- name: AeroDataBox Feed Service Status Contract Structure
  property_count: 4
  slug: aerodatabox-feed-service-status-contract-structure
- name: AeroDataBox Feed Service Status Structure
  property_count: 0
  slug: aerodatabox-feed-service-status-structure
- name: AeroDataBox Flight Aircraft Contract Structure
  property_count: 4
  slug: aerodatabox-flight-aircraft-contract-structure
- name: AeroDataBox Flight Airline Contract Structure
  property_count: 3
  slug: aerodatabox-flight-airline-contract-structure
- name: AeroDataBox Flight Airport Movement Contract Structure
  property_count: 11
  slug: aerodatabox-flight-airport-movement-contract-structure
- name: AeroDataBox Flight Airport Movement Quality Enum Structure
  property_count: 0
  slug: aerodatabox-flight-airport-movement-quality-enum-structure
- name: AeroDataBox Flight Batch Delay Contract Structure
  property_count: 5
  slug: aerodatabox-flight-batch-delay-contract-structure
- name: AeroDataBox Flight Contract Structure
  property_count: 13
  slug: aerodatabox-flight-contract-structure
- name: AeroDataBox Flight Data General Availability Contract Structure
  property_count: 2
  slug: aerodatabox-flight-data-general-availability-contract-structure
- name: AeroDataBox Flight Delay Contract Structure
  property_count: 9
  slug: aerodatabox-flight-delay-contract-structure
- name: AeroDataBox Flight Direction Structure
  property_count: 0
  slug: aerodatabox-flight-direction-structure
- name: AeroDataBox Flight Leg Delay Contract Structure
  property_count: 3
  slug: aerodatabox-flight-leg-delay-contract-structure
- name: AeroDataBox Flight Location Contract Structure
  property_count: 9
  slug: aerodatabox-flight-location-contract-structure
- name: AeroDataBox Flight Notification Contract Structure
  property_count: 3
  slug: aerodatabox-flight-notification-contract-structure
- name: AeroDataBox Flight Notification Item Contract Structure
  property_count: 15
  slug: aerodatabox-flight-notification-item-contract-structure
- name: AeroDataBox Flight Plan Contract Structure
  property_count: 8
  slug: aerodatabox-flight-plan-contract-structure
- name: AeroDataBox Flight Plan Status Structure
  property_count: 0
  slug: aerodatabox-flight-plan-status-structure
- name: AeroDataBox Flight Rules Structure
  property_count: 0
  slug: aerodatabox-flight-rules-structure
- name: AeroDataBox Flight Search By Enum Structure
  property_count: 0
  slug: aerodatabox-flight-search-by-enum-structure
- name: AeroDataBox Flight Search Item Contract Structure
  property_count: 1
  slug: aerodatabox-flight-search-item-contract-structure
- name: AeroDataBox Flight Status Structure
  property_count: 0
  slug: aerodatabox-flight-status-structure
- name: AeroDataBox Flight Type Structure
  property_count: 0
  slug: aerodatabox-flight-type-structure
- name: AeroDataBox Geo Coordinates Contract Listing Airport Contract Search Result Collection Contract Structure
  property_count: 3
  slug: aerodatabox-geo-coordinates-contract-listing-airport-contract-search-result-collection-contract-structure
- name: AeroDataBox Geo Coordinates Contract Structure
  property_count: 2
  slug: aerodatabox-geo-coordinates-contract-structure
- name: AeroDataBox License Type Structure
  property_count: 0
  slug: aerodatabox-license-type-structure
- name: AeroDataBox Listing Airport Contract Structure
  property_count: 9
  slug: aerodatabox-listing-airport-contract-structure
- name: AeroDataBox Model Flight Time Enum Structure
  property_count: 0
  slug: aerodatabox-model-flight-time-enum-structure
- name: AeroDataBox Percentile Bracket Contract Structure
  property_count: 2
  slug: aerodatabox-percentile-bracket-contract-structure
- name: AeroDataBox Pressure Structure
  property_count: 3
  slug: aerodatabox-pressure-structure
- name: AeroDataBox Resource Contract Structure
  property_count: 7
  slug: aerodatabox-resource-contract-structure
- name: AeroDataBox Runway Contract Structure
  property_count: 9
  slug: aerodatabox-runway-contract-structure
- name: AeroDataBox Solar State Contract Structure
  property_count: 13
  slug: aerodatabox-solar-state-contract-structure
- name: AeroDataBox Speed Flight Plan Unit Contract Structure
  property_count: 2
  slug: aerodatabox-speed-flight-plan-unit-contract-structure
- name: AeroDataBox Speed Structure
  property_count: 4
  slug: aerodatabox-speed-structure
- name: AeroDataBox Statistic Class Structure
  property_count: 0
  slug: aerodatabox-statistic-class-structure
- name: AeroDataBox String Aircraft Contract Search Result Collection Contract Structure
  property_count: 3
  slug: aerodatabox-string-aircraft-contract-search-result-collection-contract-structure
- name: AeroDataBox String Collection Contract Structure
  property_count: 2
  slug: aerodatabox-string-collection-contract-structure
- name: AeroDataBox String Flight Search Item Contract Search Result Collection Contract Structure
  property_count: 3
  slug: aerodatabox-string-flight-search-item-contract-search-result-collection-contract-structure
- name: AeroDataBox String Listing Airport Contract Search Result Collection Contract Structure
  property_count: 3
  slug: aerodatabox-string-listing-airport-contract-search-result-collection-contract-structure
- name: AeroDataBox Structure
  property_count: 0
  slug: aerodatabox-structure
- name: AeroDataBox Subscriber Contract Structure
  property_count: 2
  slug: aerodatabox-subscriber-contract-structure
- name: AeroDataBox Subscription Balance Contract Structure
  property_count: 3
  slug: aerodatabox-subscription-balance-contract-structure
- name: AeroDataBox Subscription Billing Type Structure
  property_count: 0
  slug: aerodatabox-subscription-billing-type-structure
- name: AeroDataBox Subscription Contract Structure
  property_count: 9
  slug: aerodatabox-subscription-contract-structure
- name: AeroDataBox Subscription Subject Contract Structure
  property_count: 2
  slug: aerodatabox-subscription-subject-contract-structure
- name: AeroDataBox Subscription Subject Type Structure
  property_count: 0
  slug: aerodatabox-subscription-subject-type-structure
- name: AeroDataBox Subscriptions Balance Refill Request Contract Structure
  property_count: 1
  slug: aerodatabox-subscriptions-balance-refill-request-contract-structure
- name: AeroDataBox Surface Type Structure
  property_count: 0
  slug: aerodatabox-surface-type-structure
jsonld:
- class_count: 80
  name: Aerodatabox Context
  property_count: 200
  slug: aerodatabox-context
layout: provider
modified: '2026-10-06'
name: AeroDataBox
nav: Providers
network: true
overview: 'AeroDataBox publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Aircraft API, Airport API, Flight Alert API, and 5 more. Tagged areas include Aviation, Flights, Aerospace, Flight Data, and Airport Data.


  The AeroDataBox catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  AeroDataBox''s developer surface includes getting-started guide, authentication, engineering blog, documentation, developer portal, pricing, and 30 more developer resources.'
plans:
- name: AeroDataBox Plans Pricing
  plan_count: 1
  slug: aerodatabox-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: AeroDataBox Rate Limits
  slug: aerodatabox-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: AeroDataBox — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: aerodatabox-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: AeroDataBox API Rules
  rule_count: 56
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 5
  slug: aerodatabox-rules
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: AeroDataBox API Rules
  rule_count: 33
  severity_counts:
    error: 11
    hint: 0
    info: 4
    warn: 18
  slug: aerodatabox-spectral-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.14
  coverage:
    artifact_dirs: 34
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 75.3
    developer_ergonomics: 45.9
    discoverability: 85.7
    operational_transparency: 4.8
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aerodatabox/aerodatabox-2026-06-20T165508.png
security:
- kind: authentication
  name: AeroDataBox Authentication
  slug: aerodatabox-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AeroDataBox Domain Security
  slug: aerodatabox-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: get-aircraft
  slug: aerodatabox-get_aircraft
  url: https://artifacts.apis.io/aerodatabox/skills/aerodatabox-get_aircraft.md
- name: aerodatabox-manage-webhook-subscription
  slug: aerodatabox-manage-webhook-subscription
  url: https://artifacts.apis.io/aerodatabox/skills/aerodatabox-manage-webhook-subscription.md
slug: aerodatabox
tags:
- Aviation
- Flights
- Aerospace
- Flight Data
- Airport Data
use_cases:
- description: Build consumer or enterprise flight tracking apps using real-time status data for specific flights or all flights at an airport.
  name: Flight Tracking Applications
- description: Send flight status alerts to travelers by integrating webhook subscriptions for departure and arrival updates.
  name: Travel Booking Notifications
- description: Monitor airport performance, delay patterns, and route activity for operations research and capacity planning.
  name: Airport Operations Intelligence
- description: Analyze fleet composition, route networks, and on-time performance for competitive intelligence and market research.
  name: Airline Research and Analysis
- description: Access historical delay and route statistics for data-driven journalism and research on aviation trends.
  name: Aviation Data Journalism
- description: Track aircraft registrations and history for aviation finance, insurance, and asset management applications.
  name: Aircraft Valuation and Tracking
- description: Integrate airport search, local time, and solar data into travel planning applications to enhance itinerary building.
  name: Trip Planning Tools
website: https://www.aerodatabox.com/
---
