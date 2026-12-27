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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Flightradar24 Agentic Access
  operation_count: 16
  slug: flightradar24-agentic-access
  summary_line: 16 operations
api_count: 2
apis:
- description: 'Returns a lightweight snapshot of real-time aircraft positions worldwide, including latitude, longitude, altitude, speed, heading, callsign, and aircraft registration. Optimised for mapping use cases '
  name: Live Flights Light
  slug: live-flights-light
- description: Returns complete real-time aircraft flight movement records including latitude, longitude, speed, altitude, and heading alongside enriched flight information such as origin and destination airports, c
  name: Live Flights Full
  slug: live-flights-full
- description: Provides historical aircraft positional data using Unix timestamp ranges. Returns lightweight position records (latitude, longitude, altitude, speed, heading, callsign, registration) for past flights.
  name: Historical Flights Light
  slug: historical-flights-light
- description: Returns full historical aircraft flight movement records for a given time window, combining positional data with enriched flight metadata including origin, destination, callsign, registration, aircraf
  name: Historical Flights Full
  slug: historical-flights-full
- description: Returns synopses of individual flights including key event timings and locations such as actual takeoff and landing times, departure and arrival airports, and primary flight, aircraft, and operator id
  name: Flight Summaries
  slug: flight-summaries
- description: Returns the full positional track of a specific flight identified by its FR24 flight ID. Provides a time-ordered sequence of latitude, longitude, altitude, speed, and heading records spanning the enti
  name: Flight Tracks
  slug: flight-tracks
- description: Returns detailed reference data for airports worldwide, including full airport name, IATA and ICAO codes, geographic coordinates, elevation, country, city, state, and timezone. Supports lookup by IATA
  name: Airports
  slug: airports
- description: Returns reference data for airlines including airline name, IATA code, and ICAO code. Supports lookup by identifier. Useful for resolving callsign prefixes and operator codes present in flight data in
  name: Airlines
  slug: airlines
- baseURL: https://fr24api.flightradar24.com/api
  baseurl_source: declared
  description: Reference data for airlines
  name: Flightradar24 Airlines API
  slug: flightradar24-airlines-api
- baseURL: https://fr24api.flightradar24.com/api
  baseurl_source: declared
  description: Reference data for airports worldwide
  name: Flightradar24 Airports API
  slug: flightradar24-airports-api
- baseURL: https://fr24api.flightradar24.com/api
  baseurl_source: declared
  description: Synopses of individual flights including event timings and key identifiers
  name: Flightradar24 Flight Summary API
  slug: flightradar24-flight-summary-api
- baseURL: https://fr24api.flightradar24.com/api
  baseurl_source: declared
  description: Full positional track of a specific flight by FR24 flight ID
  name: Flightradar24 Flight Tracks API
  slug: flightradar24-flight-tracks-api
- baseURL: https://fr24api.flightradar24.com/api
  baseurl_source: declared
  description: Historical flight event data (takeoff, landing, gate movements, airspace transitions)
  name: Flightradar24 Historic Events API
  slug: flightradar24-historic-events-api
- baseURL: https://fr24api.flightradar24.com/api
  baseurl_source: declared
  description: Historical aircraft position data (back to May 11, 2016)
  name: Flightradar24 Historic Positions API
  slug: flightradar24-historic-positions-api
- baseURL: https://fr24api.flightradar24.com/api
  baseurl_source: declared
  description: Real-time aircraft position data
  name: Flightradar24 Live Positions API
  slug: flightradar24-live-positions-api
- baseURL: https://fr24api.flightradar24.com/api
  baseurl_source: declared
  description: API account usage and credit consumption
  name: Flightradar24 Usage API
  slug: flightradar24-usage-api
- baseURL: https://fr24api.flightradar24.com
  baseurl_source: declared
  description: The Airlines light API from Flightradar24 — 1 operation(s) for airlines light.
  name: Flightradar24 Airlines light API
  slug: flightradar24-airlines-light-api
- baseURL: https://fr24api.flightradar24.com
  baseurl_source: declared
  description: The Airports full API from Flightradar24 — 1 operation(s) for airports full.
  name: Flightradar24 Airports full API
  slug: flightradar24-airports-full-api
- baseURL: https://fr24api.flightradar24.com
  baseurl_source: declared
  description: The Airports light API from Flightradar24 — 1 operation(s) for airports light.
  name: Flightradar24 Airports light API
  slug: flightradar24-airports-light-api
- baseURL: https://fr24api.flightradar24.com
  baseurl_source: declared
  description: The Flight summary count API from Flightradar24 — 1 operation(s) for flight summary count.
  name: Flightradar24 Flight summary count API
  slug: flightradar24-flight-summary-count-api
- baseURL: https://fr24api.flightradar24.com
  baseurl_source: declared
  description: The Flight summary full API from Flightradar24 — 1 operation(s) for flight summary full.
  name: Flightradar24 Flight summary full API
  slug: flightradar24-flight-summary-full-api
- baseURL: https://fr24api.flightradar24.com
  baseurl_source: declared
  description: The Flight summary light API from Flightradar24 — 1 operation(s) for flight summary light.
  name: Flightradar24 Flight summary light API
  slug: flightradar24-flight-summary-light-api
- baseURL: https://fr24api.flightradar24.com
  baseurl_source: declared
  description: The Historic flight events full API from Flightradar24 — 1 operation(s) for historic flight events full.
  name: Flightradar24 Historic flight events full API
  slug: flightradar24-historic-flight-events-full-api
- baseURL: https://fr24api.flightradar24.com
  baseurl_source: declared
  description: The Historic flight events light API from Flightradar24 — 1 operation(s) for historic flight events light.
  name: Flightradar24 Historic flight events light API
  slug: flightradar24-historic-flight-events-light-api
- baseURL: https://fr24api.flightradar24.com
  baseurl_source: declared
  description: The Historic flight positions count API from Flightradar24 — 1 operation(s) for historic flight positions count.
  name: Flightradar24 Historic flight positions count API
  slug: flightradar24-historic-flight-positions-count-api
- baseURL: https://fr24api.flightradar24.com
  baseurl_source: declared
  description: The Historic flight positions full API from Flightradar24 — 1 operation(s) for historic flight positions full.
  name: Flightradar24 Historic flight positions full API
  slug: flightradar24-historic-flight-positions-full-api
- baseURL: https://fr24api.flightradar24.com
  baseurl_source: declared
  description: The Historic flight positions light API from Flightradar24 — 1 operation(s) for historic flight positions light.
  name: Flightradar24 Historic flight positions light API
  slug: flightradar24-historic-flight-positions-light-api
- baseURL: https://fr24api.flightradar24.com
  baseurl_source: declared
  description: The Live flight positions count API from Flightradar24 — 1 operation(s) for live flight positions count.
  name: Flightradar24 Live flight positions count API
  slug: flightradar24-live-flight-positions-count-api
- baseURL: https://fr24api.flightradar24.com
  baseurl_source: declared
  description: The Live flight positions full API from Flightradar24 — 1 operation(s) for live flight positions full.
  name: Flightradar24 Live flight positions full API
  slug: flightradar24-live-flight-positions-full-api
- baseURL: https://fr24api.flightradar24.com
  baseurl_source: declared
  description: The Live flight positions light API from Flightradar24 — 1 operation(s) for live flight positions light.
  name: Flightradar24 Live flight positions light API
  slug: flightradar24-live-flight-positions-light-api
artifact_total: 68
collections:
- collection_type: open
  name: Flightradar24 Airlines API
  slug: open-flightradar24-airlines-api
- collection_type: open
  name: Flightradar24 Airlines Airports API
  slug: open-flightradar24-airports-api
- collection_type: open
  name: Flightradar24 Airlines Flight Summary API
  slug: open-flightradar24-flight-summary-api
- collection_type: open
  name: Flightradar24 Airlines Flight Tracks API
  slug: open-flightradar24-flight-tracks-api
- collection_type: open
  name: Flightradar24 Airlines Historic Events API
  slug: open-flightradar24-historic-events-api
- collection_type: open
  name: Flightradar24 Airlines Historic Positions API
  slug: open-flightradar24-historic-positions-api
- collection_type: open
  name: Flightradar24 Airlines Live Positions API
  slug: open-flightradar24-live-positions-api
- collection_type: open
  name: Flightradar24 Airlines Usage API
  slug: open-flightradar24-usage-api
common:
- group: agent
  href: https://artifacts.apis.io/flightradar24/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flightradar24/lifecycle/flightradar24-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flightradar24-lifecycle.yml
- group: docs
  title: ''
  type: APIReference
  url: https://fr24api.flightradar24.com/docs/endpoints/overview
- group: design
  href: https://artifacts.apis.io/flightradar24/rules/flightradar24-rules.yml
  title: ''
  type: Spectral
  url: rules/flightradar24-rules.yml
- group: design
  href: https://artifacts.apis.io/flightradar24/rules/flightradar24-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/flightradar24-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/flightradar24/json-ld/flightradar24-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flightradar24-context.jsonld
- group: design
  href: https://artifacts.apis.io/flightradar24/vocabulary/flightradar24-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flightradar24-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flightradar24/data-model/flightradar24-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flightradar24-data-model.yml
- group: design
  href: https://artifacts.apis.io/flightradar24/errors/flightradar24-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flightradar24-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flightradar24/conformance/flightradar24-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flightradar24-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flightradar24/llms/flightradar24-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flightradar24-llms.txt
- group: other
  href: https://artifacts.apis.io/flightradar24/hosts/flightradar24-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flightradar24-hosts.yml
- group: other
  href: https://artifacts.apis.io/flightradar24/vendors/flightradar24-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flightradar24-vendors.yml
- group: build
  href: https://artifacts.apis.io/flightradar24/packages/flightradar24-packages.yml
  title: ''
  type: SDKs
  url: packages/flightradar24-packages.yml
- group: build
  href: https://artifacts.apis.io/flightradar24/packages/flightradar24-packages.yml
  title: ''
  type: Packages
  url: packages/flightradar24-packages.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/flightradar24/overview
- group: commercial
  href: https://artifacts.apis.io/flightradar24/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/flightradar24/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flightradar24/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://flightradar24.com
- group: other
  href: https://artifacts.apis.io/flightradar24/capabilities/flightradar24-capability-edges.yml
  title: Flightradar24 Business Capability Map
  type: CapabilityMap
  url: capabilities/flightradar24-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flightradar24/agentic-access/flightradar24-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flightradar24-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/flightradar24/security/flightradar24-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flightradar24-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flightradar24/authentication/flightradar24-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flightradar24-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://fr24api.flightradar24.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fr24api.flightradar24.com/docs/endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://fr24api.flightradar24.com/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://fr24api.flightradar24.com/docs/authentication
- group: start
  title: ''
  type: Sandbox
  url: https://fr24api.flightradar24.com/docs/sandbox-environment
- group: commercial
  title: ''
  type: Pricing
  url: https://fr24api.flightradar24.com/subscriptions-and-credits
- group: operate
  title: ''
  type: FAQ
  url: https://fr24api.flightradar24.com/docs/faq
- group: other
  title: ''
  type: UseCases
  url: https://fr24api.flightradar24.com/docs/examples-and-use-cases
- group: company
  title: ''
  type: Blog
  url: https://www.flightradar24.com/blog/b2b/
- group: operate
  title: ''
  type: Support
  url: https://support.fr24.com/support/solutions/folders/3000022922
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Flightradar24
- group: build
  title: ''
  type: SDKPython
  url: https://fr24api.flightradar24.com/docs/sdk/python
- group: build
  title: ''
  type: SDKJavaScript
  url: https://github.com/Flightradar24/fr24api-sdk-js
- group: agent
  title: ''
  type: MCPServer
  url: https://github.com/Flightradar24/fr24api-mcp
coverage:
  checked: '2026-12-08'
  detail: The provider's documentation pages return HTML without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://fr24api.flightradar24.com/docs/endpoints
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: Flightradar24 is the world's most popular real-time flight tracking platform, monitoring over 250,000 daily flights using data from a global network of ADS-B, MLAT, and radar receivers. The FR24 API provides developers with programmatic access to live aircraft positions, historical flight data, flight summaries, and reference data for airports and airlines. The credit-based subscription API uses Bearer token authentication and is available at https://fr24api.flightradar24.com/api with three tiers — Explorer, Essential, and Advanced — covering hobby projects through high-volume commercial applications.
examples:
- key_count: 11
  name: Airport Full
  slug: airport-full
- key_count: 1
  name: Flight Summary Full
  slug: flight-summary-full
- key_count: 1
  name: Flight Tracks
  slug: flight-tracks
- key_count: 1
  name: Live Positions Light
  slug: live-positions-light
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flightradar24.png
json_schemas:
- name: AirportFull
  property_count: 11
  slug: airport-full
- name: FlightPositionLight
  property_count: 12
  slug: flight-position-light
- name: FlightSummaryFull
  property_count: 25
  slug: flight-summary-full
- name: AirlineLight
  property_count: 3
  slug: flightradar24-airline-light
- name: AirportFull
  property_count: 11
  slug: flightradar24-airport-full
- name: AirportLight
  property_count: 3
  slug: flightradar24-airport-light
- name: CountResponse
  property_count: 1
  slug: flightradar24-count-response
- name: FlightEventsFullResponse
  property_count: 1
  slug: flightradar24-flight-events-full-response
- name: FlightEventsLightResponse
  property_count: 1
  slug: flightradar24-flight-events-light-response
- name: FlightPositionsFullResponse
  property_count: 1
  slug: flightradar24-flight-positions-full-response
- name: FlightPositionsLightResponse
  property_count: 1
  slug: flightradar24-flight-positions-light-response
- name: FlightSummaryFullResponse
  property_count: 1
  slug: flightradar24-flight-summary-full-response
- name: FlightSummaryLightResponse
  property_count: 1
  slug: flightradar24-flight-summary-light-response
- name: FlightTracksResponse
  property_count: 1
  slug: flightradar24-flight-tracks-response
- name: UsageLogSummaryResponse
  property_count: 1
  slug: flightradar24-usage-log-summary-response
jsonld:
- class_count: 62
  name: context Context
  property_count: 6
  slug: context
- class_count: 31
  name: Flightradar24 Context
  property_count: 72
  slug: flightradar24-context
layout: provider
mcp_servers:
- description: ''
  name: Flightradar24 MCP Server
  slug: fr24api-mcp
modified: '2026-09-16'
name: Flightradar24
nav: Providers
network: true
overview: 'Flightradar24 publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Airlines API, Airports API, Flight Summary API, and 27 more. Tagged areas include Aviation, Flight Tracking, Real-Time, Aircraft, and Airports.


  The Flightradar24 catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Flightradar24''s developer surface includes API reference, authentication, developer portal, documentation, getting-started guide, sandbox, pricing, and 31 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 22
rate_limits:
- limit_count: 2
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Flightradar24 — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: flightradar24-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Flightradar24 API Rules
  rule_count: 65
  severity_counts:
    error: 52
    hint: 0
    info: 7
    warn: 6
  slug: flightradar24-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 48.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.69
  coverage:
    artifact_dirs: 32
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 73.9
    developer_ergonomics: 77.2
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 47.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/flightradar24/flightradar24-2026-06-20T181313.png
security:
- kind: authentication
  name: Flightradar24 Authentication
  slug: flightradar24-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Flightradar24 Domain Security
  slug: flightradar24-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flightradar24
tags:
- Aviation
- Flight Tracking
- Real-Time
- Aircraft
- Airports
- Airlines
- ADS-B
- Historical Data
website: https://flightradar24.com
---
