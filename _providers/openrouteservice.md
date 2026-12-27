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
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: OpenRouteService Agentic Access
  operation_count: 17
  slug: openrouteservice-agentic-access
  summary_line: 17 operations · 1 acting
api_count: 1
apis:
- description: Calculates areas of reachability from given locations within specified time or distance ranges, supporting up to 5 locations and 10 intervals, for travel modes including driving, cycling, and walking.
  name: OpenRouteService Isochrones API
  slug: isochrones
- description: Computes one-to-many, many-to-one, and many-to-many time and distance matrices for logistics optimization, supporting up to 3,500 locations per standard request for route planning and fleet management
  name: OpenRouteService Matrix API
  slug: matrix
- description: 'Resolves addresses to geographic coordinates and vice versa using the Pelias geocoding engine, supporting forward geocoding, reverse geocoding, and autocomplete for address normalization and location '
  name: OpenRouteService Geocoding API
  slug: geocoding
- description: Returns elevation data for point or line geometries using SRTM data, supporting up to 2,000 vertices for enriching routes and locations with altitude information.
  name: OpenRouteService Elevation API
  slug: elevation
- description: Solves vehicle routing problems using the VROOM engine, optimizing routes for fleets of up to 3 vehicles and 50 routes, supporting time windows, capacity constraints, and multi-depot scenarios for log
  name: OpenRouteService Optimization API
  slug: optimization
- description: Returns points of interest in the area surrounding a given geometry, supporting search within a 2 km radius for areas up to 50 km2, filtered by category and keyword using OpenStreetMap POI data.
  name: OpenRouteService POI API
  slug: pois
- description: Snaps arbitrary coordinates to the nearest road network nodes, supporting up to 5,000 locations per request, useful for map matching and correcting GPS coordinates to the road network.
  name: OpenRouteService Snapping API
  slug: snapping
- baseURL: https://api.openrouteservice.org
  baseurl_source: declared
  description: Get routing directions for different modes of transport
  name: OpenRouteService Directions API
  phrasing_intents:
  - id: getDirectionsGet
    intent: Get a route between two points
    question: How do I get a simple route between two coordinates for a transport profile?
  - id: getDirectionsPost
    intent: Get a route with JSON coordinates
    question: How do I request a route with up to 50 waypoints sent in a JSON body?
  - id: getDirectionsGeoJson
    intent: Get a route as a GeoJSON FeatureCollection
    question: Can I get the route geometry back as a GeoJSON FeatureCollection?
  - id: getDirectionsGpx
    intent: Get a route as GPX for GPS devices
    question: How do I get a route in GPX format for my GPS device?
  phrasing_ops: 4
  slug: openrouteservice-directions-api
- baseURL: https://api.openrouteservice.org
  baseurl_source: declared
  description: Return elevation data for point or line geometries
  name: OpenRouteService Elevation API
  phrasing_intents:
  - id: getElevationPoint
    intent: Get elevation for a point
    question: What is the elevation at a single latitude and longitude?
  - id: postElevationPoint
    intent: Get elevation for a point (POST)
    question: Can I POST a point's coordinates to get its elevation?
  - id: getElevationLine
    intent: Get elevation along a line
    question: What is the elevation profile along a path?
  phrasing_ops: 3
  slug: openrouteservice-elevation-api
- baseURL: https://api.openrouteservice.org
  baseurl_source: declared
  description: Resolve addresses to coordinates and vice versa using Pelias engine
  name: OpenRouteService Geocoding API
  phrasing_intents:
  - id: geocodeSearch
    intent: Geocode an address to coordinates
    question: How do I turn an address like '1600 Amphitheatre Parkway' into latitude and longitude?
  - id: geocodeReverse
    intent: Reverse geocode coordinates to an address
    question: How do I get the address for a latitude and longitude?
  - id: geocodeAutocomplete
    intent: Suggest addresses as the user types
    question: How do I build a typeahead address picker?
  phrasing_ops: 3
  slug: openrouteservice-geocoding-api
- baseURL: https://api.openrouteservice.org
  baseurl_source: declared
  description: Service health and status endpoints
  name: OpenRouteService Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the OpenRouteService API health
    question: Is the OpenRouteService API up and responding?
  - id: getStatus
    intent: Get the OpenRouteService status and loaded profiles
    question: Which routing profiles are currently loaded on OpenRouteService?
  phrasing_ops: 2
  slug: openrouteservice-health-api
- baseURL: https://api.openrouteservice.org
  baseurl_source: declared
  description: Obtain areas of reachability from given locations
  name: OpenRouteService Isochrones API
  phrasing_intents:
  - id: getIsochrones
    intent: Draw reachable areas around locations
    question: How far can I reach from a city center in 30 minutes by car?
  phrasing_ops: 1
  slug: openrouteservice-isochrones-api
- baseURL: https://api.openrouteservice.org
  baseurl_source: declared
  description: Obtain one-to-many, many-to-one and many-to-many matrices for time and distance
  name: OpenRouteService Matrix API
  phrasing_intents:
  - id: getMatrix
    intent: Compute time and distance matrices between coordinates
    question: How do I get travel time and distance between a set of pickup and delivery points?
  phrasing_ops: 1
  slug: openrouteservice-matrix-api
- baseURL: https://api.openrouteservice.org
  baseurl_source: declared
  description: Solve vehicle routing problems using the VROOM engine
  name: OpenRouteService Optimization API
  phrasing_intents:
  - id: getOptimization
    intent: Optimize delivery routes for a fleet
    question: How do I plan the best routes for my delivery vehicles?
  phrasing_ops: 1
  slug: openrouteservice-optimization-api
- baseURL: https://api.openrouteservice.org
  baseurl_source: declared
  description: Return points of interest using OpenStreetMap data
  name: OpenRouteService POI API
  phrasing_intents:
  - id: getPOIs
    intent: Find points of interest near a location
    question: What restaurants or cafes are near a given point?
  phrasing_ops: 1
  slug: openrouteservice-poi-api
- baseURL: https://api.openrouteservice.org
  baseurl_source: declared
  description: Snap coordinates to the nearest road network nodes
  name: OpenRouteService Snapping API
  phrasing_intents:
  - id: snapCoordinates
    intent: Snap GPS coordinates to the road network
    question: How do I fix GPS coordinates so they lie on the road network?
  phrasing_ops: 1
  slug: openrouteservice-snapping-api
artifact_total: 63
collections:
- collection_type: open
  name: OpenRouteService Directions API
  slug: open-openrouteservice-directions-api
- collection_type: open
  name: OpenRouteService Directions Elevation API
  slug: open-openrouteservice-elevation-api
- collection_type: open
  name: OpenRouteService Directions Geocoding API
  slug: open-openrouteservice-geocoding-api
- collection_type: open
  name: OpenRouteService Directions Health API
  slug: open-openrouteservice-health-api
- collection_type: open
  name: OpenRouteService Directions Isochrones API
  slug: open-openrouteservice-isochrones-api
- collection_type: open
  name: OpenRouteService Directions Matrix API
  slug: open-openrouteservice-matrix-api
- collection_type: open
  name: OpenRouteService Directions Optimization API
  slug: open-openrouteservice-optimization-api
- collection_type: open
  name: OpenRouteService Directions POI API
  slug: open-openrouteservice-poi-api
- collection_type: open
  name: OpenRouteService Directions Snapping API
  slug: open-openrouteservice-snapping-api
common:
- group: start
  title: ''
  type: SignUp
  url: https://account.heigit.org/signup
- group: company
  title: ''
  type: Blog
  url: https://heigit.org/blog/
- group: design
  href: https://artifacts.apis.io/openrouteservice/rules/openrouteservice-rules.yml
  title: ''
  type: Spectral
  url: rules/openrouteservice-rules.yml
- group: design
  href: https://artifacts.apis.io/openrouteservice/rules/openrouteservice-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/openrouteservice-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/openrouteservice/json-ld/openrouteservice-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openrouteservice-context.jsonld
- group: design
  href: https://artifacts.apis.io/openrouteservice/vocabulary/openrouteservice-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openrouteservice-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openrouteservice/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openrouteservice/data-model/openrouteservice-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openrouteservice-data-model.yml
- group: design
  href: https://artifacts.apis.io/openrouteservice/errors/openrouteservice-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openrouteservice-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openrouteservice/conformance/openrouteservice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openrouteservice-conformance.yml
- group: other
  href: https://artifacts.apis.io/openrouteservice/overlays/openrouteservice-directions-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/openrouteservice-directions-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/openrouteservice/llms/openrouteservice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openrouteservice-llms.txt
- group: other
  href: https://artifacts.apis.io/openrouteservice/hosts/openrouteservice-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openrouteservice-hosts.yml
- group: build
  href: https://artifacts.apis.io/openrouteservice/integrations/openrouteservice-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/openrouteservice-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openrouteservice/vendors/openrouteservice-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openrouteservice-vendors.yml
- group: build
  href: https://artifacts.apis.io/openrouteservice/packages/openrouteservice-packages.yml
  title: ''
  type: SDKs
  url: packages/openrouteservice-packages.yml
- group: build
  href: https://artifacts.apis.io/openrouteservice/packages/openrouteservice-packages.yml
  title: ''
  type: Packages
  url: packages/openrouteservice-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heigit.org/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://heigit.org/press/
- group: other
  title: ''
  type: Leadership
  url: https://heigit.org/team/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.openrouteservice.org/docs
- group: other
  href: https://artifacts.apis.io/openrouteservice/capabilities/openrouteservice-capability-edges.yml
  title: OpenRouteService Business Capability Map
  type: CapabilityMap
  url: capabilities/openrouteservice-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/GIScience/openrouteservice/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/GIScience/openrouteservice/releases
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/GIScience/openrouteservice/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/openrouteservice/agentic-access/openrouteservice-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openrouteservice-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openrouteservice/security/openrouteservice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openrouteservice-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openrouteservice/authentication/openrouteservice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openrouteservice-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://heigit.org
- group: docs
  title: ''
  type: Documentation
  url: https://giscience.github.io/openrouteservice/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/GIScience
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/GIScience/openrouteservice
- group: commercial
  title: ''
  type: Pricing
  url: https://openrouteservice.org/plans/
- group: operate
  title: ''
  type: StatusPage
  url: https://ask.openrouteservice.org/c/announcements/
- group: other
  title: ''
  type: X
  url: https://twitter.com/ors_news
- group: operate
  title: ''
  type: Forums
  url: https://ask.openrouteservice.org
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/GIScience/openrouteservice/blob/main/CHANGELOG.md
- group: docs
  title: ''
  type: OpenAPI
  url: https://openrouteservice.org/wp-json/ors
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/GIScience/openrouteservice-py
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/GIScience/openrouteservice-js
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/GIScience/openrouteservice-r
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/GIScience/orstools-qgis-plugin
- group: commercial
  href: https://artifacts.apis.io/openrouteservice/plans/openrouteservice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openrouteservice-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/openrouteservice/finops/openrouteservice-finops.yml
  title: ''
  type: FinOps
  url: finops/openrouteservice-finops.yml
coverage:
  checked: '2026-12-10'
  detail: Documentation is hosted on giscience.github.io and rendered via JavaScript, blocking access to a provider‑owned OpenAPI spec.
  evidence:
  - status: 200
    url: https://giscience.github.io/openrouteservice/api-reference/endpoints/directions/
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-13'
description: OpenRouteService is a free, open-source geospatial API platform built on OpenStreetMap data, providing routing directions for multiple transport modes, isochrones for reachability analysis, time-distance matrices, geocoding, elevation data, points of interest, and vehicle route optimization for logistics and humanitarian use cases.
examples:
- key_count: 10
  name: Directions Driving Car Request
  slug: directions-driving-car-request
- key_count: 6
  name: Isochrones Request
  slug: isochrones-request
- key_count: 4
  name: Matrix Request
  slug: matrix-request
- key_count: 3
  name: Optimization Request
  slug: optimization-request
- key_count: 5
  name: Pois Request
  slug: pois-request
- key_count: 3
  name: Snapping Request
  slug: snapping-request
finops:
- has_sources: false
  method: generated
  name: OpenRouteService Finops
  primary_unit: ''
  service_category: ''
  slug: openrouteservice-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openrouteservice.png
json_schemas:
- name: DirectionsRequest
  property_count: 20
  slug: openrouteservice-directions-request
- name: OpenRouteService Directions Request
  property_count: 23
  slug: openrouteservice-directions-request
- name: ElevationLineRequest
  property_count: 4
  slug: openrouteservice-elevation-line-request
- name: ElevationPointRequest
  property_count: 4
  slug: openrouteservice-elevation-point-request
- name: ElevationResponse
  property_count: 3
  slug: openrouteservice-elevation-response
- name: GeoJSONIsochronesResponse
  property_count: 4
  slug: openrouteservice-geo-jsonisochrones-response
- name: GeoJSONRouteResponse
  property_count: 4
  slug: openrouteservice-geo-jsonroute-response
- name: GeocodeResponse
  property_count: 4
  slug: openrouteservice-geocode-response
- name: HealthResponse
  property_count: 1
  slug: openrouteservice-health-response
- name: IsochronesRequest
  property_count: 13
  slug: openrouteservice-isochrones-request
- name: OpenRouteService Isochrones Request
  property_count: 13
  slug: openrouteservice-isochrones-request
- name: JSONMatrixResponse
  property_count: 5
  slug: openrouteservice-jsonmatrix-response
- name: JSONRouteResponse
  property_count: 3
  slug: openrouteservice-jsonroute-response
- name: MatrixRequest
  property_count: 7
  slug: openrouteservice-matrix-request
- name: OpenRouteService Matrix Request
  property_count: 7
  slug: openrouteservice-matrix-request
- name: OptimizationRequest
  property_count: 5
  slug: openrouteservice-optimization-request
- name: OptimizationResponse
  property_count: 4
  slug: openrouteservice-optimization-response
- name: POIRequest
  property_count: 5
  slug: openrouteservice-poirequest
- name: POIResponse
  property_count: 3
  slug: openrouteservice-poiresponse
- name: SnappingRequest
  property_count: 4
  slug: openrouteservice-snapping-request
- name: SnappingResponse
  property_count: 2
  slug: openrouteservice-snapping-response
- name: StatusResponse
  property_count: 4
  slug: openrouteservice-status-response
jsonld:
- class_count: 13
  name: Openrouteservice Context
  property_count: 73
  slug: openrouteservice-context
layout: provider
modified: '2026-06-13'
name: OpenRouteService
nav: Providers
network: true
overview: 'OpenRouteService publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Directions API, Elevation API, Geocoding API, and 13 more. Tagged areas include Routing, Geospatial, Directions, Isochrones, and Matrix.


  The OpenRouteService catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  OpenRouteService''s developer surface includes signup flow, engineering blog, API reference, authentication, documentation, pricing, changelog, and 37 more developer resources.'
plans:
- name: OpenRouteService Plans Pricing
  plan_count: 4
  slug: openrouteservice-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: OpenRouteService Rate Limits
  slug: openrouteservice-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: OpenRouteService — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: openrouteservice-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: OpenRouteService API Rules
  rule_count: 70
  severity_counts:
    error: 67
    hint: 0
    info: 2
    warn: 1
  slug: openrouteservice-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: base
      contribution: -2.31
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.25
  coverage:
    artifact_dirs: 33
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 71.8
    developer_ergonomics: 41.3
    discoverability: 69.6
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 25.0
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openrouteservice/openrouteservice-2026-06-20T191029.png
security:
- kind: authentication
  name: OpenRouteService Authentication
  slug: openrouteservice-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: OpenRouteService Domain Security
  slug: openrouteservice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: openrouteservice-directions
  slug: openrouteservice-directions
  url: https://artifacts.apis.io/openrouteservice/skills/openrouteservice-directions.md
slug: openrouteservice
tags:
- Routing
- Geospatial
- Directions
- Isochrones
- Matrix
- Geocoding
- Elevation
- Optimization
- OpenStreetMap
- Navigation
- Logistics
- Humanitarian
website: https://heigit.org
---
