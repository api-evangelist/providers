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
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Radar Agentic Access
  operation_count: 26
  slug: radar-io-agentic-access
  summary_line: 26 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.radar.io/v1
  baseurl_source: declared
  description: Validate and verify addresses.
  name: Radar Addresses API
  phrasing_intents:
  - id: validateAddress
    intent: Validate and standardize an address
    question: Is this address valid and properly formatted for a given country?
  phrasing_ops: 1
  slug: radar-io-addresses-api
- baseURL: https://api.radar.io/v1
  baseurl_source: declared
  description: List and manage geofence and place events.
  name: Radar Events API
  phrasing_intents:
  - id: listEvents
    intent: List geofence, place and trip events
    question: Which geofences, places or trips have triggered events recently?
  - id: getEvent
    intent: Get a geofence, place or trip event
    question: What happened in a specific geofence, place or trip event?
  phrasing_ops: 2
  slug: radar-io-events-api
- baseURL: https://api.radar.io/v1
  baseurl_source: declared
  description: Forward, reverse, and IP geocoding.
  name: Radar Geocoding API
  phrasing_intents:
  - id: forwardGeocode
    intent: Geocode an address to coordinates
    question: How do I turn an address string into latitude and longitude?
  - id: reverseGeocode
    intent: Reverse geocode coordinates to an address
    question: How do I get the address for a latitude and longitude?
  - id: ipGeocode
    intent: Geocode an IP address to a city and country
    question: How do I find the city and country of the IP address my user is connecting from?
  phrasing_ops: 3
  slug: radar-io-geocoding-api
- baseURL: https://api.radar.io/v1
  baseurl_source: declared
  description: Create, read, update, and delete geofences.
  name: Radar Geofences API
  phrasing_intents:
  - id: listGeofences
    intent: List geofences
    question: Which geofences have I set up?
  - id: upsertGeofence
    intent: Create or update a geofence
    question: How do I create a geofence for a store location?
  - id: getGeofence
    intent: Get a geofence
    question: What type and radius does a given geofence have?
  - id: deleteGeofence
    intent: Delete a geofence
    question: Can I remove a geofence I set up for a map tag?
  phrasing_ops: 4
  slug: radar-io-geofences-api
- baseURL: https://api.radar.io/v1
  baseurl_source: declared
  description: Distance, matrix, directions, and route matching.
  name: Radar Routing API
  phrasing_intents:
  - id: routeDistance
    intent: Calculate travel distance and duration
    question: How far and how long does it take to drive from one point to another?
  - id: routeMatrix
    intent: Calculate a travel distance matrix
    question: Can I get travel times between several origins and destinations in one request?
  - id: routeDirections
    intent: Get turn-by-turn directions
    question: Can I get step-by-step directions along a route?
  - id: routeMatch
    intent: Snap GPS coordinates to roads
    question: How do I clean up a noisy GPS track and snap it to the road network?
  phrasing_ops: 4
  slug: radar-io-routing-api
- baseURL: https://api.radar.io/v1
  baseurl_source: declared
  description: Address and place autocomplete, place search, and geofence search.
  name: Radar Search API
  phrasing_intents:
  - id: autocomplete
    intent: Autocomplete an address or place name
    question: How do I suggest full addresses as a user types a partial one?
  - id: searchPlaces
    intent: Find places near a location
    question: Which coffee shops are near a given point?
  - id: searchGeofences
    intent: Find geofences near a location
    question: Which geofences are near a point?
  phrasing_ops: 3
  slug: radar-io-search-api
- baseURL: https://api.radar.io/v1
  baseurl_source: declared
  description: Raster and vector map tiles.
  name: Radar Tiles API
  phrasing_intents:
  - id: getRasterTile
    intent: Get a PNG map tile
    question: How do I fetch a map tile at a given zoom, x and y?
  phrasing_ops: 1
  slug: radar-io-tiles-api
- baseURL: https://api.radar.io/v1
  baseurl_source: declared
  description: Track device location and manage users.
  name: Radar Track API
  phrasing_intents:
  - id: track
    intent: Track a device's location
    question: How do I send a device's location to Radar so it shows up on the map?
  - id: listUsers
    intent: List users
    question: Who are the users in my Radar account?
  - id: getUser
    intent: Get a user
    question: How do I look up a user by their Radar ID?
  - id: deleteUser
    intent: Delete a user and their location data
    question: How do I delete a user and all their location history?
  phrasing_ops: 4
  slug: radar-io-track-api
- baseURL: https://api.radar.io/v1
  baseurl_source: declared
  description: Create, update, and list trips for trip tracking.
  name: Radar Trips API
  phrasing_intents:
  - id: listTrips
    intent: List trips
    question: Which trips are still in progress?
  - id: upsertTrip
    intent: Create or update a trip
    question: How do I create a trip with a destination geofence?
  - id: getTrip
    intent: Get a trip
    question: How do I look up one trip by its external ID?
  - id: updateTrip
    intent: Update a trip's status or metadata
    question: How do I mark an existing trip as completed?
  phrasing_ops: 4
  slug: radar-io-trips-api
artifact_total: 52
asyncapis:
- description: ''
  name: Radar Io Webhooks
  slug: radar-io-webhooks
collections:
- collection_type: open
  name: Radar Addresses API
  slug: open-radar-io-addresses-api
- collection_type: open
  name: Radar Addresses Events API
  slug: open-radar-io-events-api
- collection_type: open
  name: Radar Addresses Geocoding API
  slug: open-radar-io-geocoding-api
- collection_type: open
  name: Radar Addresses Geofences API
  slug: open-radar-io-geofences-api
- collection_type: open
  name: Radar Addresses Routing API
  slug: open-radar-io-routing-api
- collection_type: open
  name: Radar Addresses Search API
  slug: open-radar-io-search-api
- collection_type: open
  name: Radar Addresses Tiles API
  slug: open-radar-io-tiles-api
- collection_type: open
  name: Radar Addresses Track API
  slug: open-radar-io-track-api
- collection_type: open
  name: Radar Addresses Trips API
  slug: open-radar-io-trips-api
- collection_type: open
  name: Radar API
  slug: open-radar-io
common:
- group: design
  href: https://artifacts.apis.io/radar-io/rules/radar-io-rules.yml
  title: ''
  type: Spectral
  url: rules/radar-io-rules.yml
- group: design
  href: https://artifacts.apis.io/radar-io/json-ld/radar-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/radar-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/radar-io/vocabulary/radar-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/radar-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/radar-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/radar-io/asyncapi/radar-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/radar-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/radar-io/data-model/radar-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/radar-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/radar-io/conformance/radar-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/radar-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/radar-io/overlays/radar-io-addresses-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/radar-io-addresses-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/radar-io/llms/radar-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/radar-io-llms.txt
- group: other
  href: https://artifacts.apis.io/radar-io/a2a/radar-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/radar-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/radar-io/well-known/radar-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/radar-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/radar-io/hosts/radar-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/radar-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/radar-io/integrations/radar-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/radar-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/radar-io/vendors/radar-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/radar-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/radar-io/packages/radar-io-packages.yml
  title: ''
  type: SDKs
  url: packages/radar-io-packages.yml
- group: build
  href: https://artifacts.apis.io/radar-io/packages/radar-io-packages.yml
  title: ''
  type: Packages
  url: packages/radar-io-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.radar.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://radar.com/terms
- group: operate
  title: ''
  type: Support
  url: https://radar.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://radar.com/privacy
- group: start
  title: ''
  type: Login
  url: https://dashboard.radar.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://radar.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.radar.com/geo-compliance/overview
- group: other
  href: https://artifacts.apis.io/radar-io/capabilities/radar-io-capability-edges.yml
  title: Radar Business Capability Map
  type: X-CapabilityMap
  url: capabilities/radar-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/radar-io/agentic-access/radar-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/radar-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/radar-io/security/radar-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radar-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/radar-io/authentication/radar-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/radar-io-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/radarlabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/radarlabs
- group: company
  title: ''
  type: Website
  url: https://radar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://radar.com/documentation
- group: commercial
  href: https://artifacts.apis.io/radar-io/plans/radar-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/radar-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/radar-io/rate-limits/radar-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/radar-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/radar-io/finops/radar-io-finops.yml
  title: ''
  type: FinOps
  url: finops/radar-io-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://radar.com/blog
coverage:
  detail: Documentation pages are HTML without a machine-readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://radar.com/documentation/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-01'
description: Radar is a geofencing and maps platform that gives developers a unified location infrastructure - forward and reverse geocoding, IP geocoding, address and place autocomplete, place and geofence search, routing (distance, matrix, directions, and route matching), geofence management, device tracking, events, trips, address verification, and map tiles - all under a single api.radar.io/v1 REST interface.
finops:
- has_sources: true
  method: generated
  name: Radar Finops
  primary_unit: ''
  service_category: Location and Mapping
  slug: radar-io-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/radar-io.png
json_schemas:
- name: AddressValidationResponse
  property_count: 3
  slug: radar-io-address-validation-response
- name: AutocompleteResponse
  property_count: 2
  slug: radar-io-autocomplete-response
- name: DirectionsResponse
  property_count: 2
  slug: radar-io-directions-response
- name: DistanceResponse
  property_count: 2
  slug: radar-io-distance-response
- name: EventListResponse
  property_count: 2
  slug: radar-io-event-list-response
- name: EventResponse
  property_count: 2
  slug: radar-io-event-response
- name: GeocodeResponse
  property_count: 2
  slug: radar-io-geocode-response
- name: GeofenceListResponse
  property_count: 2
  slug: radar-io-geofence-list-response
- name: GeofenceResponse
  property_count: 2
  slug: radar-io-geofence-response
- name: GeofenceUpsertRequest
  property_count: 6
  slug: radar-io-geofence-upsert-request
- name: IpGeocodeResponse
  property_count: 4
  slug: radar-io-ip-geocode-response
- name: MatrixResponse
  property_count: 4
  slug: radar-io-matrix-response
- name: PlaceSearchResponse
  property_count: 2
  slug: radar-io-place-search-response
- name: RouteMatchRequest
  property_count: 3
  slug: radar-io-route-match-request
- name: TrackRequest
  property_count: 9
  slug: radar-io-track-request
- name: TrackResponse
  property_count: 3
  slug: radar-io-track-response
- name: TripListResponse
  property_count: 2
  slug: radar-io-trip-list-response
- name: TripResponse
  property_count: 3
  slug: radar-io-trip-response
- name: TripUpdateRequest
  property_count: 2
  slug: radar-io-trip-update-request
- name: TripUpsertRequest
  property_count: 6
  slug: radar-io-trip-upsert-request
- name: UserListResponse
  property_count: 2
  slug: radar-io-user-list-response
- name: UserResponse
  property_count: 2
  slug: radar-io-user-response
jsonld:
- class_count: 31
  name: Radar Io Context
  property_count: 69
  slug: radar-io-context
layout: provider
modified: '2026-07-01'
name: Radar
nav: Providers
network: true
overview: 'Radar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Addresses API, Events API, Geocoding API, and 6 more. Tagged areas include Location, Geocoding, Geofencing, Maps, and Routing.


  The Radar catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Radar''s developer surface includes support, pricing, getting-started guide, authentication, documentation, engineering blog, and 29 more developer resources.'
plans:
- name: Radar Plans Pricing
  plan_count: 2
  slug: radar-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 4
  name: Radar Rate Limits
  slug: radar-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Radar API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: radar-io-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 50.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.47
  coverage:
    artifact_dirs: 33
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 22.7
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 71.8
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/radar-io/radar-io-2026-09-02T152742.png
security:
- kind: authentication
  name: Radar Authentication
  slug: radar-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Radar Domain Security
  slug: radar-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: radar-io-routing-workflow
  slug: radar-io-routing-workflow
  url: https://artifacts.apis.io/radar-io/skills/radar-io-routing-workflow.md
- name: radar-io-upsert-and-get-trip
  slug: radar-io-upsert-and-get-trip
  url: https://artifacts.apis.io/radar-io/skills/radar-io-upsert-and-get-trip.md
slug: radar-io
tags:
- Location
- Geocoding
- Geofencing
- Maps
- Routing
- Geospatial
website: https://radar.com/
---
