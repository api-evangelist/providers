---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: thinair-co Agentic Access
  operation_count: 34
  slug: thinair-co-agentic-access
  summary_line: 34 operations · 14 acting
api_count: 2
apis:
- baseURL: https://geo.thinair.co
  baseurl_source: declared
  description: The Account API from thinair-co — 1 operation(s) for account.
  name: thinair-co Account API
  phrasing_intents:
  - id: getV1Quota
    intent: Check my daily quota and plan
    question: How many queries have I used today and how many remain?
  phrasing_ops: 1
  slug: thinair-co-account-api
- baseURL: https://data.thinair.co
  baseurl_source: declared
  description: The billing API from thinair-co — 1 operation(s) for billing.
  name: thinair-co Billing API
  phrasing_intents:
  - id: getV1Quota
    intent: Check my current query quota
    question: How many queries have I used today and how many remain?
  phrasing_ops: 1
  slug: thinair-co-billing-api
- baseURL: https://geo.thinair.co
  baseurl_source: declared
  description: The Conditions API from thinair-co — 2 operation(s) for conditions.
  name: thinair-co Conditions API
  phrasing_intents:
  - id: getV1Weather
    intent: Get current weather and forecast
    question: What is the current weather at a location and is there a forecast?
  - id: getV1Traffic
    intent: Get live traffic speed at a point
    question: How fast is traffic moving right now at a coordinate?
  phrasing_ops: 2
  slug: thinair-co-conditions-api
- baseURL: https://data.thinair.co
  baseurl_source: declared
  description: The connections API from thinair-co — 3 operation(s) for connections.
  name: thinair-co Connections API
  phrasing_intents:
  - id: getV1Connections
    intent: List my database connections
    question: Which databases have I registered as connections?
  - id: getV1ConnectionsByIdHealth
    intent: Check a connection's health
    question: Is my database connection up and responding?
  - id: getV1ConnectionsByIdSchema
    intent: Introspect a connection's schema
    question: What tables and columns does my database connection expose?
  phrasing_ops: 3
  slug: thinair-co-connections-api
- baseURL: https://geo.thinair.co
  baseurl_source: declared
  description: The Geocoding API from thinair-co — 7 operation(s) for geocoding.
  name: thinair-co Geocoding API
  phrasing_intents:
  - id: getV1Geocode
    intent: Geocode a free-text address or place name
    question: How do I turn an address like 'Pike Place Market' into latitude and longitude?
  - id: getV1Place
    intent: Look up a place by its stable place ID
    question: How do I fetch a place I already got back from a geocode or autocomplete call?
  - id: getV1Autocomplete
    intent: Suggest places as the user types
    question: How do I build a typeahead search for addresses or places?
  - id: getV1Reverse
    intent: Reverse geocode coordinates to an address
    question: How do I find the nearest address to a latitude and longitude?
  - id: postV1SearchStructured
    intent: Geocode an address from its component parts
    question: How do I geocode an address when I already have the house number, street, city and country separately?
  - id: postV1Batch
    intent: Geocode many addresses in one request
    question: How do I geocode a whole list of addresses in a single call?
  - id: postV1GeocodeBatch
    intent: Geocode many addresses in one request (alias)
    question: Is there an alias for the canonical batch geocoding endpoint?
  phrasing_ops: 7
  slug: thinair-co-geocoding-api
- baseURL: https://geo.thinair.co
  baseurl_source: declared
  description: The Geofences API from thinair-co — 2 operation(s) for geofences.
  name: thinair-co Geofences API
  phrasing_intents:
  - id: postV1GeofencesContains
    intent: Test points against a polygon
    question: How do I check whether a set of coordinates lies inside a polygon?
  - id: postV1GeofencesValidate
    intent: Validate a GeoJSON polygon
    question: How do I check that a polygon is well-formed before using it?
  phrasing_ops: 2
  slug: thinair-co-geofences-api
- baseURL: https://geo.thinair.co
  baseurl_source: declared
  description: The Intersections API from thinair-co — 2 operation(s) for intersections.
  name: thinair-co Intersections API
  phrasing_intents:
  - id: postV1Intersection
    intent: Resolve a named cross-street to a coordinate
    question: How do I get the coordinates of a cross-street like Main and 5th?
  - id: postV1IntersectionsSearch
    intent: Search for street intersections by text
    question: Can I search for intersections by free text like 'Broadway and 42nd Street'?
  phrasing_ops: 2
  slug: thinair-co-intersections-api
- baseURL: https://geo.thinair.co
  baseurl_source: declared
  description: The Learning API from thinair-co — 2 operation(s) for learning.
  name: thinair-co Learning API
  phrasing_intents:
  - id: postV1Feedback
    intent: Submit map feedback into the learning loop
    question: How do I report a wrong or moved place in the map data?
  - id: postGeoFeedback
    intent: Submit a map correction or verdict
    question: How do I correct a place's coordinates in the map?
  phrasing_ops: 2
  slug: thinair-co-learning-api
- baseURL: https://data.thinair.co
  baseurl_source: declared
  description: The migrations API from thinair-co — 1 operation(s) for migrations.
  name: thinair-co Migrations API
  phrasing_intents:
  - id: postV1MigrationsGenerate
    intent: Generate a SQL migration from plain-English intent
    question: How do I turn a plain-English request like 'add an index on trips' into up and down SQL?
  phrasing_ops: 1
  slug: thinair-co-migrations-api
- baseURL: https://geo.thinair.co
  baseurl_source: declared
  description: The Places API from thinair-co — 2 operation(s) for places.
  name: thinair-co Places API
  phrasing_intents:
  - id: getV1Explore
    intent: Explore administrative places near a point
    question: Which cities, boroughs or counties are near a location?
  - id: getV1Places
    intent: Search nearby points of interest by category
    question: How do I find gas stations or truck stops near a given address?
  phrasing_ops: 2
  slug: thinair-co-places-api
- baseURL: https://data.thinair.co
  baseurl_source: declared
  description: The query API from thinair-co — 3 operation(s) for query.
  name: thinair-co Query API
  phrasing_intents:
  - id: postV1QueryOptimize
    intent: Optimize a SQL query before running it
    question: How do I find out why my SQL query is slow before I run it?
  - id: postV1Query
    intent: Run a read-only SQL query
    question: How do I run a SELECT against my data connection?
  - id: getV1QueryHistory
    intent: List recent queries for the tenant
    question: What queries has my tenant run recently?
  phrasing_ops: 3
  slug: thinair-co-query-api
- baseURL: https://geo.thinair.co
  baseurl_source: declared
  description: The Routing API from thinair-co — 6 operation(s) for routing.
  name: thinair-co Routing API
  phrasing_intents:
  - id: getV1Isochrone
    intent: Generate travel-time reachability polygons
    question: How far can I drive from a point in 30 minutes?
  - id: postV1Directions
    intent: Get a route between two points
    question: How long will it take to drive from my starting point to a destination?
  - id: getV1Locate
    intent: Snap a coordinate to the road network
    question: Which road does a given latitude and longitude snap to?
  - id: postV1DistanceMatrix
    intent: Compute a distance and duration matrix
    question: How long does it take to drive between a set of origins and destinations?
  - id: postV1MapMatch
    intent: Snap GPS breadcrumbs to the road network
    question: How do I turn a noisy GPS trace into the road-accurate route driven?
  - id: postV1TraceAttributes
    intent: Get road attributes along a matched GPS trace
    question: What road class, speed limit and surface were driven on each segment of a GPS trace?
  phrasing_ops: 6
  slug: thinair-co-routing-api
- baseURL: https://data.thinair.co
  baseurl_source: declared
  description: The tables API from thinair-co — 2 operation(s) for tables.
  name: thinair-co Tables API
  phrasing_intents:
  - id: getV1TablesByTProfile
    intent: Profile a table's data
    question: What are the null rates and value distributions for each column in a table?
  - id: getV1TablesByTAnomalies
    intent: Detect anomalies in a table
    question: Has a table's data volume dropped or spiked recently?
  phrasing_ops: 2
  slug: thinair-co-tables-api
artifact_total: 46
common:
- group: other
  href: https://artifacts.apis.io/thinair-co/capabilities/thinair-co-capability-edges.yml
  title: thinair-co Business Capability Map
  type: CapabilityMap
  url: capabilities/thinair-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/thinair-co/mcp/thinair-co-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/thinair-co-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/thinair-co/agentic-access/thinair-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thinair-co-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/thinair-co/rules/thinair-co-rules.yml
  title: ''
  type: Spectral
  url: rules/thinair-co-rules.yml
- group: design
  href: https://artifacts.apis.io/thinair-co/json-ld/thinair-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thinair-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/thinair-co/vocabulary/thinair-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thinair-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/thinair-co/data-model/thinair-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thinair-co-data-model.yml
- group: start
  href: https://artifacts.apis.io/thinair-co/sandbox/thinair-co-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/thinair-co-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/thinair-co/security/thinair-co-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/thinair-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/thinair-co/authentication/thinair-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thinair-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/thinair-co/errors/thinair-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thinair-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thinair-co/conformance/thinair-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thinair-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thinair-co/llms/thinair-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thinair-co-llms.txt
- group: other
  href: https://artifacts.apis.io/thinair-co/a2a/thinair-co-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/thinair-co-a2a.yml
- group: auth
  href: https://artifacts.apis.io/thinair-co/well-known/thinair-co-geo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thinair-co-geo-security.txt
- group: auth
  href: https://artifacts.apis.io/thinair-co/well-known/thinair-co-data-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thinair-co-data-security.txt
- group: agent
  href: https://artifacts.apis.io/thinair-co/well-known/thinair-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thinair-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/thinair-co/hosts/thinair-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thinair-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/thinair-co/vendors/thinair-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thinair-co-vendors.yml
- group: build
  href: https://artifacts.apis.io/thinair-co/packages/thinair-co-packages.yml
  title: ''
  type: SDKs
  url: packages/thinair-co-packages.yml
- group: build
  href: https://artifacts.apis.io/thinair-co/packages/thinair-co-packages.yml
  title: ''
  type: Packages
  url: packages/thinair-co-packages.yml
- group: auth
  href: https://artifacts.apis.io/thinair-co/security/thinair-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thinair-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/thinair-co/security/thinair-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thinair-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thinair.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.thinair.co/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.thinair.co/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.thinair.co/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.thinair.co/discover
- group: operate
  title: ''
  type: Support
  url: https://www.thinair.co/contact
- group: company
  title: ''
  type: Blog
  url: https://www.thinair.co/resources
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thinair.co/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.thinair.co/purchase
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thinair.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thinair.co/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/thinair-co/terms/thinair-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thinair-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thinair-co/privacy/thinair-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thinair-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thinair-co/eligibility/thinair-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thinair-co-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/thinair-co/data-license/thinair-co-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thinair-co-data-license.yml
created: '2026-10-30'
description: ThinAir provides a unified fleet management platform that combines real‑time vehicle tracking, driver safety, dispatch routing, ELD/HOS compliance, asset tracking, maintenance, and analytics. Their solutions include ThinAir Fleet, Thinair ELD, ThinAir Geo, and ThinAir Data, delivering live operational visibility for trucking, construction, oil & gas, field service, utilities, and waste‑recycling industries. The platform offers APIs and MCP servers for developers to integrate location intelligence, operational data, and compliance services into their own applications.
image: https://www.thinair.co/favicon.ico
json_schemas:
- name: AutocompleteResponse
  property_count: 3
  slug: thinair-co-autocomplete-response
- name: ConnectionHealthResponse
  property_count: 8
  slug: thinair-co-connection-health-response
- name: DirectionsRequest
  property_count: 24
  slug: thinair-co-directions-request
- name: DirectionsResponse
  property_count: 39
  slug: thinair-co-directions-response
- name: ExploreResponse
  property_count: 4
  slug: thinair-co-explore-response
- name: FeedbackRequest
  property_count: 7
  slug: thinair-co-feedback-request
- name: FeedbackResponse
  property_count: 3
  slug: thinair-co-feedback-response
- name: FeedbackV1Request
  property_count: 5
  slug: thinair-co-feedback-v1-request
- name: FeedbackV1Response
  property_count: 5
  slug: thinair-co-feedback-v1-response
- name: GeofenceContainsRequest
  property_count: 2
  slug: thinair-co-geofence-contains-request
- name: GeofenceContainsResponse
  property_count: 4
  slug: thinair-co-geofence-contains-response
- name: GeofenceValidateRequest
  property_count: 1
  slug: thinair-co-geofence-validate-request
- name: GeofenceValidateResponse
  property_count: 3
  slug: thinair-co-geofence-validate-response
- name: IntersectionResolveRequest
  property_count: 6
  slug: thinair-co-intersection-resolve-request
- name: IntersectionResolveResponse
  property_count: 8
  slug: thinair-co-intersection-resolve-response
- name: IntersectionSearchRequest
  property_count: 5
  slug: thinair-co-intersection-search-request
- name: IntersectionSearchResponse
  property_count: 5
  slug: thinair-co-intersection-search-response
- name: LocateResponse
  property_count: 16
  slug: thinair-co-locate-response
- name: MapMatchResponse
  property_count: 12
  slug: thinair-co-map-match-response
- name: MigrationsGenerateRequest
  property_count: 4
  slug: thinair-co-migrations-generate-request
- name: OptimizeRequest
  property_count: 3
  slug: thinair-co-optimize-request
- name: QueryRequest
  property_count: 3
  slug: thinair-co-query-request
- name: QuotaResponse
  property_count: 2
  slug: thinair-co-quota-response
- name: TablesProfileResponse
  property_count: 4
  slug: thinair-co-tables-profile-response
- name: TrafficResponse
  property_count: 14
  slug: thinair-co-traffic-response
- name: WeatherResponse
  property_count: 12
  slug: thinair-co-weather-response
jsonld:
- class_count: 83
  name: Thinair Co Context
  property_count: 288
  slug: thinair-co-context
layout: provider
modified: '2026-10-30'
name: thinair-co
nav: Providers
network: true
overview: 'thinair-co publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Billing API, Conditions API, and 10 more. Tagged areas include Company, Fleet Management, Telematics, Logistics, and Compliance.


  The thinair-co catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  thinair-co''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 31 more developer resources.'
random_paper: 6
rate_limits:
- limit_count: 0
  name: thinair-co Rate Limits
  slug: thinair-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: thinair-co API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: thinair-co-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.79
  coverage:
    artifact_dirs: 40
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 69.8
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/thinair-co/thinair-co-2026-11-03T144651.png
security:
- kind: authentication
  name: thinair-co Authentication
  slug: thinair-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: thinair-co Domain Security
  slug: thinair-co-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: thinair-co Vulnerability Disclosure
  slug: thinair-co-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: thinair-co
tags:
- Company
- Fleet Management
- Telematics
- Logistics
- Compliance
website: https://thinair.co/
---
