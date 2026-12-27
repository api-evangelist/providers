---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: TransitLand Agentic Access
  operation_count: 37
  slug: transitland-agentic-access
  summary_line: 37 operations · 4 acting
api_count: 2
apis:
- description: Flexible GraphQL query API over the Transitland datastore; available on Enterprise plans (introspection returns 401 without a key).
  name: Transitland GraphQL API
  slug: transitland-graphql-api
- baseURL: https://transit.land/api/v2/rest
  baseurl_source: declared
  description: The Agencies API from TransitLand — 2 operation(s) for agencies.
  name: TransitLand Agencies API
  phrasing_intents:
  - id: getAgencies
    intent: Search transit agencies
    question: Which transit agencies operate in a given city?
  - id: getAgenciesByAgencyKey
    intent: Get one transit agency
    question: How do I look up a single transit agency by its key?
  phrasing_ops: 2
  slug: transitland-agencies-api
- baseURL: https://transit.land/api/v2/rest
  baseurl_source: declared
  description: The Feed Versions API from TransitLand — 4 operation(s) for feed versions.
  name: TransitLand Feed Versions API
  phrasing_intents:
  - id: getFeedVersions
    intent: Search GTFS feed versions
    question: Which GTFS feed versions have a given SHA1 hash?
  - id: postFeedVersionsExport
    intent: Export feed versions as GTFS
    question: Can I export several feed versions as a GTFS zip with transformations?
  - id: getFeedVersionsByFeedVersionKey
    intent: Get a feed version
    question: What are the details of one feed version?
  - id: getFeedVersionsByFeedVersionKeyDownload
    intent: Download a feed version GTFS
    question: Can I download the GTFS zip for a feed version?
  phrasing_ops: 4
  slug: transitland-feed-versions-api
- baseURL: https://transit.land/api/v2/rest
  baseurl_source: declared
  description: The Feeds API from TransitLand — 4 operation(s) for feeds.
  name: TransitLand Feeds API
  phrasing_intents:
  - id: getFeeds
    intent: Search transit feeds
    question: Which GTFS feeds are available for a city or region?
  - id: getFeedsByFeedKey
    intent: Get a feed's details
    question: What is the latest version of a GTFS feed?
  - id: getFeedsByFeedKeyDownloadLatestFeedVersion
    intent: Download a feed's latest GTFS zip
    question: How do I download the newest GTFS zip for a feed?
  - id: getFeedsByFeedKeyDownloadLatestRtByRtType}{format
    intent: Download a feed's latest GTFS Realtime data
    question: Can I download the latest vehicle positions feed for a feed?
  phrasing_ops: 4
  slug: transitland-feeds-api
- baseURL: https://transit.land/api/v2/rest
  baseurl_source: declared
  description: The Onestop Id API from TransitLand — 1 operation(s) for onestop id.
  name: TransitLand Onestop Id API
  phrasing_intents:
  - id: getOnestopIdByOnestopId
    intent: Look up an Onestop ID entity
    question: What does a given Onestop ID point to?
  phrasing_ops: 1
  slug: transitland-onestop-id-api
- baseURL: https://transit.land/api/v2/rest
  baseurl_source: declared
  description: The Operators API from TransitLand — 2 operation(s) for operators.
  name: TransitLand Operators API
  phrasing_intents:
  - id: getOperators
    intent: Search transit operators
    question: Which transit agencies operate in a given city?
  - id: getOperatorsByOperatorKey
    intent: Get one transit operator
    question: Can I look up a single transit agency by its Onestop ID?
  phrasing_ops: 2
  slug: transitland-operators-api
- baseURL: https://transit.land/api/v2/rest
  baseurl_source: declared
  description: The Routes API from TransitLand — 4 operation(s) for routes.
  name: TransitLand Routes API
  phrasing_intents:
  - id: getRoutes
    intent: Search GTFS routes
    question: How do I find a bus route by its GTFS route ID?
  - id: getRoutesByRouteKey
    intent: Get a route by key
    question: How do I look up a single route by its route key?
  - id: getRoutesByRouteKeyTrips
    intent: List trips on a route
    question: What trips run on a given route?
  - id: getRoutesByRouteKeyTripsById
    intent: Get one trip on a route
    question: How do I fetch a single trip on a route?
  phrasing_ops: 4
  slug: transitland-routes-api
- baseURL: https://transit.land/api/v2/rest
  baseurl_source: declared
  description: The Stops API from TransitLand — 3 operation(s) for stops.
  name: TransitLand Stops API
  phrasing_intents:
  - id: getStops
    intent: Search stops
    question: How do I find a stop by its GTFS stop ID?
  - id: getStopsByStopKey
    intent: Get a stop by key
    question: How do I look up a stop by its Onestop ID?
  - id: getStopsByStopKeyDepartures
    intent: Get departures from a stop
    question: What departures are leaving from a stop today?
  phrasing_ops: 3
  slug: transitland-stops-api
- baseURL: https://transit.land/api/v2/routing
  baseurl_source: contract
  description: Auto, pedestrian, and bicycle routing from Valhalla over OpenStreetMap.
  name: TransitLand Street routing API
  phrasing_intents:
  - id: valhallaCentroidGet
    intent: Find the convergence point of several locations
    question: How do I find the point where routes from several locations converge?
  - id: valhallaCentroidPost
    intent: Find the convergence point of several locations
    question: Where do routes from my locations converge with the least total cost?
  - id: valhallaExpansionGet
    intent: Trace the routing graph expansion
    question: Which edges did the routing search explore to answer a request?
  - id: valhallaExpansionPost
    intent: Trace the routing graph expansion
    question: Which edges did the routing search explore for a journey?
  - id: valhallaIsochroneGet
    intent: Calculate reachable areas within a time or distance limit
    question: How far can I drive from a location in a given time?
  - id: valhallaIsochronePost
    intent: Calculate reachable areas from a location
    question: How far can I reach from a place within a set time?
  - id: valhallaLocateGet
    intent: Snap coordinates to the nearest road
    question: How do I find the closest road to a set of coordinates?
  - id: valhallaLocatePost
    intent: Snap coordinates to the nearest road
    question: How close to the nearest road is a set of coordinates?
  phrasing_ops: 16
  slug: transitland-street-routing-api
- baseURL: https://transit.land/api/v2/routing
  baseurl_source: contract
  description: Transit and walking itineraries from the Transitland Routing API.
  name: TransitLand Transit routing API
  phrasing_intents:
  - id: otpPlan
    intent: Plan a transit itinerary between two points
    question: How do I get from one place to another by public transit?
  phrasing_ops: 1
  slug: transitland-transit-routing-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/transitland/capabilities/transitland-capability-edges.yml
  title: TransitLand Business Capability Map
  type: CapabilityMap
  url: capabilities/transitland-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/transitland/conventions/transitland-conventions.yml
  title: ''
  type: Conventions
  url: conventions/transitland-conventions.yml
- group: design
  href: https://artifacts.apis.io/transitland/lifecycle/transitland-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/transitland-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/transitland/agentic-access/transitland-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/transitland-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/transitland/rate-limits/transitland-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/transitland-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/transitland/plans/transitland-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transitland-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/transitland/rules/transitland-rules.yml
  title: ''
  type: Spectral
  url: rules/transitland-rules.yml
- group: design
  href: https://artifacts.apis.io/transitland/json-ld/transitland-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/transitland-context.jsonld
- group: design
  href: https://artifacts.apis.io/transitland/vocabulary/transitland-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/transitland-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/transitland/data-model/transitland-data-model.yml
  title: ''
  type: DataModel
  url: data-model/transitland-data-model.yml
- group: design
  href: https://artifacts.apis.io/transitland/errors/transitland-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/transitland-problem-types.yml
- group: design
  href: https://artifacts.apis.io/transitland/conformance/transitland-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transitland-conformance.yml
- group: agent
  href: https://artifacts.apis.io/transitland/llms/transitland-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transitland-llms.txt
- group: agent
  href: https://artifacts.apis.io/transitland/well-known/transitland-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transitland-well-known.yml
- group: other
  href: https://artifacts.apis.io/transitland/hosts/transitland-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transitland-hosts.yml
- group: other
  href: https://artifacts.apis.io/transitland/vendors/transitland-vendors.yml
  title: ''
  type: Vendors
  url: vendors/transitland-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.transit.land/
- group: company
  title: ''
  type: Newsroom
  url: https://www.transit.land/news/2015/11/05/citylab
- group: docs
  title: ''
  type: APIReference
  url: https://www.transit.land/llms.txt
- group: auth
  href: https://artifacts.apis.io/transitland/authentication/transitland-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transitland-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.transit.land
- group: auth
  href: https://artifacts.apis.io/transitland/security/transitland-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transitland-domain-security.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: docs
  title: ''
  type: Documentation
  url: https://www.transit.land/documentation
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/transitland
- group: commercial
  title: ''
  type: Pricing
  url: https://www.transit.land/plans-pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.transit.land/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.interline.io
- group: commercial
  href: https://artifacts.apis.io/transitland/terms/transitland-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/transitland-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/transitland/data-license/transitland-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/transitland-data-license.yml
created: '2026-05-28'
description: Transitland is an open, community-edited aggregation of public transit data from GTFS and GTFS Realtime feeds around the world, operated by Interline Technologies. It offers a REST API and a GraphQL API over agencies, routes, stops, trips, feeds and feed versions, real-time departures, plus the Interline Routing Platform for transit and street routing, isochrones and matrices.
finops:
- has_sources: true
  method: derived
  name: TransitLand Finops
  primary_unit: ''
  service_category: ''
  slug: transitland-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/transitland.png
json_schemas:
- name: PlanResponse
  property_count: 2
  slug: transitland-plan-response
- name: ValhallaIsochroneRequest
  property_count: 17
  slug: transitland-valhalla-isochrone-request
- name: ValhallaMatrixRequest
  property_count: 16
  slug: transitland-valhalla-matrix-request
- name: ValhallaMatrixResponse
  property_count: 5
  slug: transitland-valhalla-matrix-response
- name: ValhallaRouteRequest
  property_count: 23
  slug: transitland-valhalla-route-request
- name: ValhallaTraceAttributesResponse
  property_count: 14
  slug: transitland-valhalla-trace-attributes-response
- name: ValhallaTraceRouteRequest
  property_count: 22
  slug: transitland-valhalla-trace-route-request
jsonld:
- class_count: 75
  name: Transitland Context
  property_count: 365
  slug: transitland-context
layout: provider
modified: '2026-10-19'
name: TransitLand
nav: Providers
network: true
overview: 'TransitLand publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Agencies API, Feed Versions API, Feeds API, and 7 more. Tagged areas include Transportation, Public APIs, Transit, GTFS, and Open Data.


  The TransitLand catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TransitLand''s developer surface includes API reference, authentication, documentation, pricing, signup flow, and 25 more developer resources.'
plans:
- name: TransitLand Plans Pricing
  plan_count: 4
  slug: transitland-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 2
  name: TransitLand Rate Limits
  slug: transitland-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: TransitLand API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: transitland-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 13.3
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 52.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.76
  coverage:
    artifact_dirs: 34
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 77.1
    developer_ergonomics: 27.9
    discoverability: 85.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/transitland/transitland-2026-06-20T195546.png
security:
- kind: authentication
  name: TransitLand Authentication
  slug: transitland-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: TransitLand Domain Security
  slug: transitland-domain-security
  summary_line: TLSv1.3 · DMARC
slug: transitland
tags:
- Transportation
- Public APIs
- Transit
- GTFS
- Open Data
- Routing
- Geospatial
website: https://www.transit.land
---
