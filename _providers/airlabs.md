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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Airlabs Agentic Access
  operation_count: 12
  slug: airlabs-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- description: Track live aircraft positions worldwide with latitude, longitude, altitude, speed, direction, and flight identifiers. Supports filtering by bounding box, airline, airport, aircraft registration, and f
  name: Airlabs Real-Time Flights API
  slug: airlabs-real-time-flights-api
- description: 'Retrieve departure and arrival schedules for any airport including flight status, terminal and gate information, estimated and actual times, and delay information. Free tier limited to 50 results per '
  name: Airlabs Airport Schedules API
  slug: airlabs-airport-schedules-api
- description: Look up detailed information for a specific flight by IATA or ICAO code, combining schedule data, real-time position, and aircraft specifications into a single response for the closest matching flight
  name: Airlabs Flight Information API
  slug: airlabs-flight-information-api
- description: Query flights exceeding a specified delay threshold (minimum 30 minutes) filtered by departure or arrival direction, designed for airport transfer services and flight delay compensation use cases. Sup
  name: Airlabs Flight Delays API
  slug: airlabs-flight-delays-api
- description: Access a comprehensive global airport database with IATA and ICAO codes, coordinates, elevation, runway count, timezone, city and country data, and social media profiles. Filter by IATA, ICAO, city, o
  name: Airlabs Airports Database API
  slug: airlabs-airports-database-api
- description: Look up airline information including IATA and ICAO codes, callsign, country, fleet size, average fleet age, safety data including accidents and crashes over the past 5 years, and IOSA certification s
  name: Airlabs Airlines Database API
  slug: airlabs-airlines-database-api
- description: 'Query airline routes between airports with departure and arrival times in local and UTC, operating days of week, terminal information, flight duration, and the last aircraft type used. Supports up to '
  name: Airlabs Routes Database API
  slug: airlabs-routes-database-api
- description: 'Access global aircraft fleet data with registration numbers, ICAO hex codes, manufacturer serial numbers, aircraft type, engine count and type, build year, age, and current airline operator. Optional '
  name: Airlabs Aircraft Fleet Database API
  slug: airlabs-aircraft-fleet-database-api
- description: 'Retrieve city data including IATA city codes, coordinates, country, timezone, population, and multilingual names. Enables destination mapping and grouping airports into city clusters independently of '
  name: Airlabs Cities Database API
  slug: airlabs-cities-database-api
- description: Find airports and cities closest to given latitude and longitude coordinates within a specified kilometer radius, sorted by distance. Used for nearest-airport lookup and smart assistant applications.
  name: Airlabs NearBy Airports API
  slug: airlabs-nearby-airports-api
- description: Autocomplete airport, city, and country search queries in any language and spelling variant. Returns matched airports, cities, and countries with IATA codes, coordinates, timezone, and popularity metr
  name: Airlabs Name Suggestion API
  slug: airlabs-name-suggestion-api
- baseURL: https://airlabs.co/api/v9
  baseurl_source: declared
  conformant_ops: 1
  description: Airline reference data
  name: Airlabs Airlines API
  slug: airlabs-airlines-api
- baseURL: https://airlabs.co/api/v9
  baseurl_source: declared
  conformant_ops: 1
  description: Airport reference data
  name: Airlabs Airports API
  slug: airlabs-airports-api
- baseURL: https://airlabs.co/api/v9
  baseurl_source: declared
  conformant_ops: 1
  description: Flight monitoring
  name: Airlabs Alert API
  slug: airlabs-alert-api
- baseURL: https://airlabs.co/api/v9
  baseurl_source: declared
  conformant_ops: 1
  description: City reference data
  name: Airlabs Cities API
  slug: airlabs-cities-api
- baseURL: https://airlabs.co/api/v9
  baseurl_source: declared
  conformant_ops: 1
  description: Currently delayed flights
  name: Airlabs Delays API
  slug: airlabs-delays-api
- baseURL: https://airlabs.co/api/v9
  baseurl_source: declared
  conformant_ops: 1
  description: Aircraft fleet records
  name: Airlabs Fleets API
  slug: airlabs-fleets-api
- baseURL: https://airlabs.co/api/v9
  baseurl_source: declared
  conformant_ops: 1
  description: Single flight information
  name: Airlabs Flight API
  slug: airlabs-flight-api
- baseURL: https://airlabs.co/api/v9
  baseurl_source: declared
  conformant_ops: 1
  description: Real-time flight positions
  name: Airlabs Flights API
  slug: airlabs-flights-api
- baseURL: https://airlabs.co/api/v9
  baseurl_source: declared
  description: Geographic airport lookup
  name: Airlabs Nearby API
  slug: airlabs-nearby-api
- baseURL: https://airlabs.co/api/v9
  baseurl_source: declared
  conformant_ops: 1
  description: Route reference data
  name: Airlabs Routes API
  slug: airlabs-routes-api
- baseURL: https://airlabs.co/api/v9
  baseurl_source: declared
  conformant_ops: 1
  description: Airport departures and arrivals
  name: Airlabs Schedules API
  slug: airlabs-schedules-api
- baseURL: https://airlabs.co/api/v9
  baseurl_source: declared
  description: Autocomplete and search
  name: Airlabs Suggest API
  slug: airlabs-suggest-api
artifact_total: 67
collections:
- collection_type: open
  name: AirLabs Aviation Data Airlines API
  slug: open-airlabs-airlines-api
- collection_type: open
  name: AirLabs Aviation Data Airlines Airports API
  slug: open-airlabs-airports-api
- collection_type: open
  name: AirLabs Aviation Data Airlines Alert API
  slug: open-airlabs-alert-api
- collection_type: open
  name: AirLabs Aviation Data Airlines Cities API
  slug: open-airlabs-cities-api
- collection_type: open
  name: AirLabs Aviation Data Airlines Delays API
  slug: open-airlabs-delays-api
- collection_type: open
  name: AirLabs Aviation Data Airlines Fleets API
  slug: open-airlabs-fleets-api
- collection_type: open
  name: AirLabs Aviation Data Airlines Flight API
  slug: open-airlabs-flight-api
- collection_type: open
  name: AirLabs Aviation Data Airlines Flights API
  slug: open-airlabs-flights-api
- collection_type: open
  name: AirLabs Aviation Data Airlines Nearby API
  slug: open-airlabs-nearby-api
- collection_type: open
  name: AirLabs Aviation Data Airlines Routes API
  slug: open-airlabs-routes-api
- collection_type: open
  name: AirLabs Aviation Data Airlines Schedules API
  slug: open-airlabs-schedules-api
- collection_type: open
  name: AirLabs Aviation Data Airlines Suggest API
  slug: open-airlabs-suggest-api
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airlabs.co/terms-of-service
- group: design
  href: https://artifacts.apis.io/airlabs/rules/airlabs-rules.yml
  title: ''
  type: Spectral
  url: rules/airlabs-rules.yml
- group: design
  href: https://artifacts.apis.io/airlabs/rules/airlabs-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/airlabs-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/airlabs/json-ld/airlabs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/airlabs-context.jsonld
- group: design
  href: https://artifacts.apis.io/airlabs/vocabulary/airlabs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/airlabs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/airlabs/data-model/airlabs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/airlabs-data-model.yml
- group: design
  href: https://artifacts.apis.io/airlabs/errors/airlabs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/airlabs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/airlabs/conformance/airlabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airlabs-conformance.yml
- group: other
  href: https://artifacts.apis.io/airlabs/overlays/airlabs-airlines-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airlabs-airlines-api-certification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/airlabs/hosts/airlabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/airlabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/airlabs/vendors/airlabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/airlabs-vendors.yml
- group: build
  href: https://artifacts.apis.io/airlabs/packages/airlabs-packages.yml
  title: ''
  type: SDKs
  url: packages/airlabs-packages.yml
- group: build
  href: https://artifacts.apis.io/airlabs/packages/airlabs-packages.yml
  title: ''
  type: Packages
  url: packages/airlabs-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://airlabs.statuspage.io/
- group: start
  title: ''
  type: Login
  url: https://www.airlabs.co/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/airlabs-co
- group: operate
  href: https://artifacts.apis.io/airlabs/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/airlabs/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.airlabs.co/blog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://airlabs.co/docs
- group: company
  title: ''
  type: Website
  url: https://www.airlabs.co/
- group: agent
  href: https://artifacts.apis.io/airlabs/agentic-access/airlabs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/airlabs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/airlabs/security/airlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airlabs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/airlabs/authentication/airlabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airlabs-authentication.yml
- group: auth
  title: ''
  type: Authentication
  url: https://airlabs.co/docs
- group: commercial
  title: ''
  type: Plans
  url: https://airlabs.co/#Pricing
- group: docs
  title: ''
  type: Documentation
  url: https://airlabs.co/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://airlabs.co/privacy-policy
- group: other
  href: https://artifacts.apis.io/airlabs/privacy/airlabs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airlabs-privacy-policy.yml
- group: company
  title: ''
  type: Blog
  url: https://airlabs.co/blog/
- group: company
  title: ''
  type: Website
  url: https://airlabs.co/
coverage:
  checked: '2026-12-06'
  detail: Documentation pages are rendered via JavaScript and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://airlabs.co/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-13'
description: Aviation data REST API delivering comprehensive, real‑time flight information, schedules, routes, airport details, airline data, aircraft specifications, and delay notifications. The service aggregates data from over 250 airlines and more than 3,500 airports worldwide, providing coverage of roughly 7,300 active flights at any moment. Designed for developers, businesses, and aviation enthusiasts, Airlabs offers fast, reliable JSON, XML, and CSV responses via a simple API key, enabling seamless integration of live tracking, historical data, and analytics into applications and services.
examples:
- key_count: 2
  name: Airlines Response
  slug: airlines-response
- key_count: 2
  name: Airports Response
  slug: airports-response
- key_count: 2
  name: Flights Response
  slug: flights-response
- key_count: 2
  name: Nearby Response
  slug: nearby-response
- key_count: 2
  name: Schedules Response
  slug: schedules-response
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/airlabs.png
json_schemas:
- name: AirlinesResponse
  property_count: 2
  slug: airlabs-airlines-response
- name: AirportsResponse
  property_count: 2
  slug: airlabs-airports-response
- name: CitiesResponse
  property_count: 2
  slug: airlabs-cities-response
- name: DelaysResponse
  property_count: 2
  slug: airlabs-delays-response
- name: FleetsResponse
  property_count: 2
  slug: airlabs-fleets-response
- name: FlightResponse
  property_count: 2
  slug: airlabs-flight-response
- name: FlightsResponse
  property_count: 2
  slug: airlabs-flights-response
- name: NearbyResponse
  property_count: 2
  slug: airlabs-nearby-response
- name: RoutesResponse
  property_count: 2
  slug: airlabs-routes-response
- name: SchedulesResponse
  property_count: 2
  slug: airlabs-schedules-response
- name: SuggestEnvelope
  property_count: 2
  slug: airlabs-suggest-envelope
- name: Airline
  property_count: 14
  slug: airline
- name: Airport
  property_count: 16
  slug: airport
- name: FleetAircraft
  property_count: 21
  slug: fleet-aircraft
- name: Flight
  property_count: 22
  slug: flight
- name: Route
  property_count: 20
  slug: route
- name: Schedule
  property_count: 34
  slug: schedule
jsonld:
- class_count: 24
  name: Airlabs Context
  property_count: 102
  slug: airlabs-context
- class_count: 0
  name: context Context
  property_count: 36
  slug: context
layout: provider
modified: '2026-10-06'
name: Airlabs
nav: Providers
network: true
overview: 'Airlabs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Airlines API, Airports API, Alert API, and 20 more. Tagged areas include Aviation, Flights, Airlines, Airports, and Flight Tracking.


  The Airlabs catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Airlabs'' developer surface includes engineering blog, authentication, documentation, and 28 more developer resources.'
plans:
- name: Plans
  plan_count: 4
  slug: plans
random_paper: 14
rate_limits:
- limit_count: 4
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Airlabs — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: airlabs-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Airlabs API Rules
  rule_count: 74
  severity_counts:
    error: 72
    hint: 0
    info: 1
    warn: 1
  slug: airlabs-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 42.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.87
  coverage:
    artifact_dirs: 31
    catalog_earned: 65.2
    catalog_earned_first_party: 0.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 64.8
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/airlabs/airlabs-2026-06-20T171424.png
security:
- kind: authentication
  name: Airlabs Authentication
  slug: airlabs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Airlabs Domain Security
  slug: airlabs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: airlabs
tags:
- Aviation
- Flights
- Airlines
- Airports
- Flight Tracking
- Flight Status
- Real-Time Data
- Cities
- Data
- Geography
- Location
- Reference Data
- Travel
website: https://www.airlabs.co/
---
