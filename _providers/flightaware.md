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
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: FlightAware Agentic Access
  operation_count: 69
  slug: flightaware-agentic-access
  summary_line: 69 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'AeroAPI is FlightAware''s query-based REST API for accessing aviation data on demand. It exposes 60+ endpoints across flights, airports, operators, alerts, history, and Foresight predictive analytics, '
  name: FlightAware AeroAPI
  slug: aeroapi
- description: Firehose is FlightAware's real-time streaming feed of global flight data, delivering ADS-B, radar, and ATC-derived position, status, and event messages over a persistent TLS connection for enterprise-
  name: FlightAware Firehose
  slug: firehose
- baseURL: https://aeroapi.flightaware.com/aeroapi
  baseurl_source: declared
  description: The airports API from FlightAware — 17 operation(s) for airports.
  name: FlightAware Airports API
  phrasing_intents:
  - id: get_all_airports
    intent: List all airports
    question: What are the ICAO codes of every airport in the world?
  - id: get_nearby_airports
    intent: Find airports near a location
    question: Which airports are within a given radius of a latitude and longitude?
  - id: get_delays_for_all_airports
    intent: List airports with delays
    question: Which airports are currently experiencing delays?
  - id: get_airport
    intent: Get static airport information
    question: What is the name, city and timezone of a given airport?
  - id: get_airports_canonical
    intent: Find an airport's canonical ICAO code
    question: Which ICAO code corresponds to an IATA or LID airport code?
  - id: get_airports_near_airport
    intent: Find airports near one airport
    question: Which airports are within 200 miles of JFK?
  - id: get_airport_delays
    intent: Get delay reasons for an airport
    question: What reasons are given for delays at a specific airport?
  - id: get_airport_flights
    intent: List all flights in and out of an airport
    question: What flights are arriving at or departing from an airport right now?
  phrasing_ops: 19
  slug: flightaware-airports-api
- baseURL: https://aeroapi.flightaware.com/aeroapi
  baseurl_source: declared
  description: AeroAPI alerting can be used to configure and receive real-time alerts on key flight events. With customizable alerting offered by our alert endpoints, AeroAPI empowers users to selectively pick vario
  name: FlightAware Alerts API
  phrasing_intents:
  - id: get_all_alerts
    intent: List all flight alerts
    question: Which flight alerts are configured on my AeroAPI account?
  - id: create_alert
    intent: Create a flight alert
    question: How do I get notified when a flight arrives late?
  - id: get_alert
    intent: Get a flight alert
    question: What are the settings of one flight alert?
  - id: update_alert
    intent: Enable or disable a flight alert
    question: How do I pause a flight alert without deleting it?
  - id: delete_alert
    intent: Delete a flight alert
    question: How do I remove a flight alert?
  - id: get_alerts_endpoint
    intent: Get the default alert callback URL
    question: Where are my flight alerts delivered by default?
  - id: set_alerts_endpoint
    intent: Set the default alert callback URL
    question: How do I change where all my flight alerts are delivered?
  - id: delete_alerts_endpoint
    intent: Remove the default alert callback URL
    question: How do I stop alerts from being delivered anywhere by default?
  phrasing_ops: 8
  slug: flightaware-alerts-api
- baseURL: https://aeroapi.flightaware.com/aeroapi
  baseurl_source: declared
  description: The flights API from FlightAware — 11 operation(s) for flights.
  name: FlightAware Flights API
  phrasing_intents:
  - id: get_flights_by_search
    intent: Search airborne flights by keyword
    question: How do I find flights matching a keyword like a flight number or airport?
  - id: get_flights_by_position_search
    intent: Find flights within a latitude/longitude box
    question: How do I locate flights that flew within a specific area?
  - id: get_flights_count_by_search
    intent: Count flights matching a search
    question: How many flights match a given search query?
  - id: get_flights_by_advanced_search
    intent: Search flights with advanced geospatial filters
    question: How do I find flights using advanced geospatial search terms?
  - id: get_flight
    intent: Get flight information by ident
    question: How do I look up a flight by its flight number?
  - id: get_flights_canonical
    intent: Resolve an ambiguous flight ident
    question: How do I find the canonical ident for a flight number that matches several aircraft?
  - id: post_flights_by_ident
    intent: Submit a flight intent
    question: How do I tell FlightAware about an upcoming flight?
  - id: get_flight_position
    intent: Get a flight's latest position
    question: Where is a flight right now?
  phrasing_ops: 11
  slug: flightaware-flights-api
- baseURL: https://aeroapi.flightaware.com/aeroapi
  baseurl_source: declared
  description: 'Foresight endpoints provide access to FlightAware''s Foresight predictive models and predictions for key events. Our advanced machine learning (ML) models identify key influencing factors for a flight '
  name: FlightAware Foresight API
  phrasing_intents:
  - id: get_flight_with_foresight
    intent: Get a flight with Foresight predictions
    question: What does Foresight predict for a flight's departure and arrival times?
  - id: get_flights_by_advanced_search_with_foresight
    intent: Search currently airborne flights with Foresight
    question: Which flights are airborne right now near a location?
  - id: get_flight_position_with_foresight
    intent: Get a flight's current position with Foresight
    question: Where is a flight currently, and what does Foresight predict for it?
  phrasing_ops: 3
  slug: flightaware-foresight-api
- baseURL: https://aeroapi.flightaware.com/aeroapi
  baseurl_source: declared
  description: The history API from FlightAware — 5 operation(s) for history.
  name: FlightAware History API
  phrasing_intents:
  - id: get_history_flight
    intent: Look up a historical flight by registration or flight number
    question: How do I get the status summary of a flight I flew last month?
  - id: get_history_flight_track
    intent: Get a flight's track as positions
    question: Can I get the actual airborne positions of a flight's track?
  - id: get_history_flight_map
    intent: Get a map image of a flight's track
    question: Can I get a map image of a flight's track with airport labels?
  - id: get_history_flight_route
    intent: Get a flight's filed route
    question: Can I see the filed route and fixes a flight flew?
  - id: get_history_airports_flights_arrived
    intent: List flights planned to arrive at an airport
    question: Which flights were scheduled to arrive at an airport yesterday?
  - id: get_history_airports_flights_arrivals_cancellations
    intent: List cancelled flights that were planned to arrive
    question: Which flights were planned to land at an airport but were cancelled?
  - id: get_history_airports_flights_departed
    intent: List flights planned to depart from an airport
    question: Which flights were scheduled to depart from an airport today?
  - id: get_history_airports_flights_departures_cancellations
    intent: List cancelled flights that were planned to depart
    question: Which flights were scheduled to depart from an airport but were cancelled?
  phrasing_ops: 12
  slug: flightaware-history-api
- baseURL: https://aeroapi.flightaware.com/aeroapi
  baseurl_source: declared
  description: The miscellaneous API from FlightAware — 6 operation(s) for miscellaneous.
  name: FlightAware Miscellaneous API
  phrasing_intents:
  - id: get_aircraft_blocked
    intent: Check whether an aircraft is blocked from tracking
    question: Is a particular aircraft registration blocked from public tracking?
  - id: get_aircraft_owner
    intent: Look up the owner of an aircraft
    question: Who owns a given aircraft registration?
  - id: get_flight_type
    intent: Get details about an aircraft type
    question: What manufacturer and engine count does a given aircraft type have?
  - id: get_schedules_by_date
    intent: Get published airline flight schedules
    question: Which airline flights are scheduled between two dates?
  - id: get_all_disruption_counts
    intent: Get global flight disruption counts
    question: How many flights were cancelled or delayed globally in a period?
  - id: get_disruption_counts
    intent: Get disruption counts for one airline or airport
    question: How many flights were delayed or cancelled for a specific airline?
  phrasing_ops: 6
  slug: flightaware-miscellaneous-api
- baseURL: https://aeroapi.flightaware.com/aeroapi
  baseurl_source: declared
  description: The operators API from FlightAware — 8 operation(s) for operators.
  name: FlightAware Operators API
  phrasing_intents:
  - id: get_all_operators
    intent: List all airline operators
    question: Which airline operators are available in FlightAware?
  - id: get_operator
    intent: Look up an airline operator
    question: What is the headquarter location of a specific airline?
  - id: get_operators_canonical
    intent: Find the canonical airline code
    question: Which airline does a given IATA code refer to?
  - id: get_operator_flights
    intent: List all flights for an airline
    question: What flights has a given airline operated recently?
  - id: get_operator_flights_scheduled
    intent: List an airline's scheduled flights
    question: Which flights has an airline scheduled to depart?
  - id: get_operator_flights_arrived
    intent: List an airline's arrived flights
    question: Which flights has an airline already arrived?
  - id: get_operator_flights_enroute
    intent: List an airline's en route flights
    question: Which flights is an airline currently flying?
  - id: get_operator_flights_cancellations
    intent: List an airline's cancelled flights
    question: Which flights has an airline cancelled recently?
  phrasing_ops: 9
  slug: flightaware-operators-api
- baseURL: https://aeroapi.flightaware.com/aeroapi
  baseurl_source: declared
  description: The account surface of AeroAPI — GET /account/usage, added in AeroAPI 4.30.0. It reports the calling account's AeroAPI consumption over a requested period, and it is the only in-band signal a consumer
  name: FlightAware Account API
  phrasing_intents:
  - id: get_account_usage
    intent: Get AeroAPI usage statistics
    question: How much of my AeroAPI quota have I used this month?
  phrasing_ops: 1
  slug: flightaware-account-api
artifact_total: 31
asyncapis:
- description: ''
  name: Flightaware Events
  slug: flightaware-events
collections:
- collection_type: open
  name: Aero airports API
  slug: open-flightaware-airports-api
- collection_type: open
  name: Aero airports alerts API
  slug: open-flightaware-alerts-api
- collection_type: open
  name: Aero airports flights API
  slug: open-flightaware-flights-api
- collection_type: open
  name: Aero airports foresight API
  slug: open-flightaware-foresight-api
- collection_type: open
  name: Aero airports history API
  slug: open-flightaware-history-api
- collection_type: open
  name: Aero airports miscellaneous API
  slug: open-flightaware-miscellaneous-api
- collection_type: open
  name: Aero airports operators API
  slug: open-flightaware-operators-api
- collection_type: open
  name: AeroAPI
  slug: open-flightaware
common:
- group: other
  href: https://artifacts.apis.io/flightaware/capabilities/flightaware-capability-edges.yml
  title: FlightAware Business Capability Map
  type: CapabilityMap
  url: capabilities/flightaware-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flightaware/agentic-access/flightaware-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flightaware-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/flightaware/security/flightaware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flightaware-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flightaware/authentication/flightaware-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flightaware-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flightaware
- group: company
  title: ''
  type: Website
  url: https://www.flightaware.com/
- group: other
  title: ''
  type: CommercialData
  url: https://www.flightaware.com/commercial/data/
- group: docs
  title: ''
  type: Documentation
  url: https://www.flightaware.com/aeroapi/portal/documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://www.flightaware.com/commercial/aeroapi/
- group: company
  title: ''
  type: Blog
  url: https://blog.flightaware.com/
- group: operate
  title: ''
  type: Support
  url: https://www.flightaware.com/about/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flightaware.com/about/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flightaware.com/about/termsofuse
- group: build
  title: ''
  type: GitHub
  url: https://github.com/flightaware
- group: build
  title: ''
  type: Integrations
  url: https://www.flightaware.com/apps
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.flightaware.com/aeroapi/portal/
- group: docs
  title: ''
  type: APIReference
  url: https://www.flightaware.com/aeroapi/portal/documentation
- group: start
  title: ''
  type: SignUp
  url: https://www.flightaware.com/account/join/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flightaware.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://www.flightaware.com/commercial/firehose/documentation/revisionhistory
- group: design
  href: https://artifacts.apis.io/flightaware/lifecycle/flightaware-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flightaware-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/flightaware/changelog/flightaware-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flightaware-changelog.yml
- group: design
  href: https://artifacts.apis.io/flightaware/conventions/flightaware-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flightaware-conventions.yml
- group: design
  href: https://artifacts.apis.io/flightaware/errors/flightaware-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flightaware-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flightaware/conformance/flightaware-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flightaware-conformance.yml
- group: design
  href: https://artifacts.apis.io/flightaware/data-model/flightaware-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flightaware-data-model.yml
- group: design
  href: https://artifacts.apis.io/flightaware/asyncapi/flightaware-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/flightaware-events.yml
- group: build
  href: https://artifacts.apis.io/flightaware/packages/flightaware-packages.yml
  title: ''
  type: Packages
  url: packages/flightaware-packages.yml
- group: agent
  href: https://artifacts.apis.io/flightaware/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/flightaware/llms/flightaware-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flightaware-llms.txt
- group: agent
  href: https://artifacts.apis.io/flightaware/mcp/flightaware-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/flightaware-mcp.yml
- group: other
  href: https://artifacts.apis.io/flightaware/wsdl/flightaware-flightxml2.wsdl
  title: FlightXML 2 (legacy SOAP)
  type: WSDL
  url: wsdl/flightaware-flightxml2.wsdl
- group: other
  href: https://artifacts.apis.io/flightaware/wsdl/flightaware-flightxml3.wsdl
  title: FlightXML 3 (legacy SOAP)
  type: WSDL
  url: wsdl/flightaware-flightxml3.wsdl
- group: operate
  href: https://artifacts.apis.io/flightaware/rate-limits/flightaware-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flightaware-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flightaware/plans/flightaware-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flightaware-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/flightaware/finops/flightaware-finops.yml
  title: ''
  type: FinOps
  url: finops/flightaware-finops.yml
- group: commercial
  href: https://artifacts.apis.io/flightaware/terms/flightaware-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flightaware-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flightaware/privacy/flightaware-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flightaware-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/flightaware/deprecation/flightaware-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/flightaware-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/flightaware/eligibility/flightaware-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flightaware-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flightaware/ai-preferences/flightaware-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flightaware-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flightaware/data-license/flightaware-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flightaware-data-license.yml
created: '2025-02-24'
description: FlightAware is a global flight tracking and data platform that provides real-time flight tracking, mapping, and predictive technology to both individual users and commercial aviation companies. The platform collects data from a variety of sources including air traffic control systems, radar, ADS-B, and satellite data, and exposes that data to developers and commercial customers through its AeroAPI query-based REST API and its Firehose streaming feed.
finops:
- has_sources: true
  method: derived
  name: FlightAware Finops
  primary_unit: monthly minimum fee
  service_category: ''
  slug: flightaware-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flightaware.png
layout: provider
modified: '2026-09-10'
name: FlightAware
nav: Providers
network: true
overview: 'FlightAware publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Airports API, Alerts API, Flights API, and 7 more. Tagged areas include Aviation, Flights, Flight Tracking, Mapping, and Radar.


  The FlightAware catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  FlightAware''s developer surface includes authentication, documentation, pricing, engineering blog, support, GitHub presence, API reference, and 35 more developer resources.'
plans:
- name: FlightAware Plans Pricing
  plan_count: 5
  slug: flightaware-plans-pricing
- name: FlightAware Price Estimates
  plan_count: 0
  slug: flightaware-price-estimates
random_paper: 6
rate_limits:
- limit_count: 6
  name: FlightAware Rate Limits
  slug: flightaware-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: FlightAware API Rules
  rule_count: 56
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 5
  slug: flightaware-rules
score:
  band: strong
  composite: 58.6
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
    base: 58.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.56
  coverage:
    artifact_dirs: 40
    catalog_earned: 63.5
    catalog_earned_first_party: 24.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 60.5
    developer_ergonomics: 45.9
    discoverability: 57.1
    operational_transparency: 73.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 58.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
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
screenshot: https://apis.io/screenshots/flightaware/flightaware-2026-10-11T185622.png
security:
- kind: authentication
  name: FlightAware Authentication
  slug: flightaware-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: FlightAware Domain Security
  slug: flightaware-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: Build an airport operations board with AeroAPI
  slug: flightaware-airport-operations-board
  url: https://artifacts.apis.io/flightaware/skills/flightaware-airport-operations-board.md
- name: Configure AeroAPI flight alerts (push webhooks)
  slug: flightaware-configure-flight-alerts
  url: https://artifacts.apis.io/flightaware/skills/flightaware-configure-flight-alerts.md
- name: Research historical flights with AeroAPI
  slug: flightaware-historical-flight-research
  url: https://artifacts.apis.io/flightaware/skills/flightaware-historical-flight-research.md
- name: Track a flight with AeroAPI
  slug: flightaware-track-a-flight
  url: https://artifacts.apis.io/flightaware/skills/flightaware-track-a-flight.md
slug: flightaware
tags:
- Aviation
- Flights
- Flight Tracking
- Mapping
- Radar
- Satellite
- Traffic Control
website: https://www.flightaware.com/
---
