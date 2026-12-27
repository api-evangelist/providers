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
    agent_skills: partial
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: TomTom Agentic Access
  operation_count: 39
  slug: tomtom-agentic-access
  summary_line: 39 operations · 5 acting
api_count: 4
apis:
- description: The TomTom Fuel Prices API provides current fuel price information at specific fueling stations, including price by fuel type.
  name: TomTom Fuel Prices API
  slug: tomtom-fuel-prices-api
- description: The TomTom Parking Availability API provides real-time availability status of parking sites and on-street parking, including pricing information.
  name: TomTom Parking Availability API
  slug: tomtom-parking-availability-api
- description: The TomTom Geofencing API enables creation and management of geofence boundaries, location history tracking, and notification delivery when assets enter or exit defined perimeters.
  name: TomTom Geofencing API
  slug: tomtom-geofencing-api
- description: TomTom AutoStream is a map data delivery platform optimized for on-demand and over-the-air cloud-to-device and cloud-to-cloud data streaming for automotive applications.
  name: TomTom AutoStream API
  slug: tomtom-autostream-api
- baseURL: https://api.tomtom.com
  baseurl_source: declared
  description: The Additional Data API from TomTom — 1 operation(s) for additional data.
  name: TomTom Additional Data API
  phrasing_intents:
  - id: getSearchByVersionNumberAdditionalData{ext}
    intent: Get additional data for geometries
    question: Can I get additional data for geometries returned by a search?
  phrasing_ops: 1
  slug: tomtom-additional-data-api
- baseURL: https://api.tomtom.com
  baseurl_source: declared
  description: Multiple route requests in a single call
  name: TomTom Batch Routing API
  phrasing_intents:
  - id: submitBatchRouting
    intent: Submit a batch of route requests
    question: How do I send many route calculations in one batch?
  phrasing_ops: 1
  slug: tomtom-batch-routing-api
- baseURL: https://api.tomtom.com
  baseurl_source: declared
  description: The Copyrights API from TomTom — 4 operation(s) for copyrights.
  name: TomTom Copyrights API
  phrasing_intents:
  - id: getMapByVersionNumberCopyrights{format}
    intent: Get worldwide map copyright information
    question: Where do I get the copyright notice for the whole world map?
  - id: getMapByVersionNumberCopyrightsCaption{format}
    intent: Get map copyright captions
    question: What copyright captions does the map service use?
  - id: getMapByVersionNumberCopyrightsByMinLonByMinLatByMaxLonByMaxLat}{format
    intent: Get copyright info for a bounding box
    question: Which map copyrights apply to an entire area bounded by latitude and longitude?
  - id: getMapByVersionNumberCopyrightsByZoomByXByY}{format
    intent: Get copyright info for a map tile
    question: What copyright text belongs to one map tile?
  phrasing_ops: 4
  slug: tomtom-copyrights-api
- baseURL: https://api.tomtom.com
  baseurl_source: declared
  description: The Filters API from TomTom — 2 operation(s) for filters.
  name: TomTom Filters API
  phrasing_intents:
  - id: getSearchByVersionNumberGeometryFilter{ext}
    intent: Filter POIs by geometries
    question: Can I filter POIs within a circle or polygon?
  - id: postSearchByVersionNumberGeometryFilter{ext}
    intent: Filter POIs by geometries
    question: Can I send geometry-filter POI filters in a request body?
  - id: getSearchByVersionNumberRoutedFilterByPositionByHeading}{ext
    intent: Filter POIs along a route direction
    question: Can I see which POIs lie along a route heading from a position?
  - id: postSearchByVersionNumberRoutedFilterByPositionByHeading}{ext
    intent: Filter POIs along a route direction
    question: Can I send POIs along a route heading by post body?
  phrasing_ops: 4
  slug: tomtom-filters-api
- baseURL: https://api.tomtom.com
  baseurl_source: declared
  description: The TomTom Geocoding API converts structured addresses into geographic coordinates and supports reverse geocoding to translate coordinates into human-readable addresses. The Premium Geocoding API adds
  name: TomTom Geocoding API
  phrasing_intents:
  - id: getSearchByVersionNumberGeocodeByQuery}{ext
    intent: Geocode an address or place name
    question: How do I get a latitude and longitude for a street address or POI?
  - id: getSearchByVersionNumberStructuredGeocode{ext}
    intent: Geocode an address from structured fields
    question: Can I geocode a house number by street and city?
  phrasing_ops: 2
  slug: tomtom-geocoding-api
- baseURL: https://api.tomtom.com
  baseurl_source: declared
  description: The Raster API from TomTom — 2 operation(s) for raster.
  name: TomTom Raster API
  phrasing_intents:
  - id: getMapByVersionNumberStaticimage
    intent: Render a static map image
    question: Can I render a map image of a city at a given zoom level as a png?
  - id: getMapByVersionNumberTileByLayerByStyleByZoomByXByY}{format
    intent: Get a single map raster tile
    question: How do I fetch one map tile for overlaying on a web map?
  phrasing_ops: 2
  slug: tomtom-raster-api
- baseURL: https://api.tomtom.com
  baseurl_source: declared
  description: Calculate areas reachable within given constraints
  name: TomTom Reachable Range API
  phrasing_intents:
  - id: calculateReachableRange
    intent: Calculate how far a vehicle can drive from an origin
    question: How far can a car get from a given starting point in 30 minutes?
  phrasing_ops: 1
  slug: tomtom-reachable-range-api
- baseURL: https://api.tomtom.com
  baseurl_source: declared
  description: The Reverse Geocoding API from TomTom — 2 operation(s) for reverse geocoding.
  name: TomTom Reverse Geocoding API
  phrasing_intents:
  - id: getSearchByVersionNumberReverseGeocodeCrossStreetByPosition}{ext
    intent: Find the cross streets at a position
    question: Which streets cross at a given GPS coordinate?
  - id: getSearchByVersionNumberReverseGeocodeByPosition}{ext
    intent: Get address and place details from a position
    question: What address or place name is located at a latitude and longitude?
  phrasing_ops: 2
  slug: tomtom-reverse-geocoding-api
- baseURL: https://api.tomtom.com
  baseurl_source: declared
  description: Route calculation between locations
  name: TomTom Routing API
  phrasing_intents:
  - id: calculateRoute
    intent: Calculate a route between locations
    question: How far and how long will it take to drive from London to Manchester?
  - id: calculateRoutePost
    intent: Calculate a route with a POST request body
    question: How do I pass supporting points or avoid areas in a route request?
  phrasing_ops: 2
  slug: tomtom-routing-api
- baseURL: https://api.tomtom.com
  baseurl_source: declared
  description: The Search API from TomTom — 9 operation(s) for search.
  name: TomTom Search API
  phrasing_intents:
  - id: getSearchByVersionNumberCSByCategory}{ext
    intent: Search categories with a short path
    question: Is there a short-path category search for points of interest?
  - id: getSearchByVersionNumberCategorySearchByQuery}{ext
    intent: Search categories by query
    question: Can I search categories by a query string?
  - id: getSearchByVersionNumberGeometrySearchByQuery}{ext
    intent: Search geometry by query
    question: Can I search geometries with a query and a geometry list?
  - id: postSearchByVersionNumberGeometrySearchByQuery}{ext
    intent: Post geometry search
    question: Can I send a geometry list in a POST geometry search?
  - id: getSearchByVersionNumberNearbySearch{ext}
    intent: Find nearby places
    question: How do I find places near a coordinate?
  - id: getSearchByVersionNumberPoiSearchByQuery}{ext
    intent: Search points of interest
    question: Can I search points of interest by name?
  - id: getSearchByVersionNumberRoutedSearchByQueryByPositionByHeading}{ext
    intent: Search along a route from a position
    question: Can I search POIs along a route from a starting position?
  - id: getSearchByVersionNumberSByQuery}{ext
    intent: Run a low-bandwidth search for places
    question: How do I get coordinates for an address or POI with a lightweight, low-bandwidth search?
  phrasing_ops: 10
  slug: tomtom-search-api
- baseURL: https://api.tomtom.com
  baseurl_source: declared
  description: Real-time traffic speed and flow data
  name: TomTom Traffic Flow API
  phrasing_intents:
  - id: getFlowSegmentData
    intent: Get real-time traffic flow for a point
    question: How fast is traffic flowing right now on the road nearest my location?
  phrasing_ops: 1
  slug: tomtom-traffic-flow-api
- baseURL: https://api.tomtom.com
  baseurl_source: declared
  description: Real-time traffic incident data
  name: TomTom Traffic Incidents API
  phrasing_intents:
  - id: getIncidentDetails
    intent: Get details of traffic incidents in an area
    question: How long will each traffic jam or accident in an area be active?
  - id: getIncidentViewport
    intent: Get traffic incidents for a map viewport
    question: Can I overlay traffic incidents on a map at a given zoom level?
  phrasing_ops: 2
  slug: tomtom-traffic-incidents-api
- baseURL: https://api.tomtom.com
  baseurl_source: declared
  description: Raster and vector tiles for map display
  name: TomTom Traffic Tiles API
  phrasing_intents:
  - id: getRasterIncidentTile
    intent: Get a raster tile of traffic incidents
    question: How do I show traffic jams and accidents on a map as a raster tile?
  - id: getRasterFlowTile
    intent: Get a raster tile of traffic flow
    question: How do I display traffic flow conditions on a map as a raster tile?
  - id: getVectorFlowTile
    intent: Get a vector tile of traffic flow
    question: How do I get traffic flow data as a Protocol Buffer tile?
  phrasing_ops: 3
  slug: tomtom-traffic-tiles-api
- baseURL: https://api.tomtom.com
  baseurl_source: declared
  description: The Vector API from TomTom — 1 operation(s) for vector.
  name: TomTom Vector API
  phrasing_intents:
  - id: getMapByVersionNumberTileByLayerByStyleByZoomByX{Y}Pbf
    intent: Get a vector map tile by coordinates
    question: How do I fetch a vector tile for a given zoom level and grid position?
  phrasing_ops: 1
  slug: tomtom-vector-api
- baseURL: https://api.tomtom.com
  baseurl_source: declared
  description: The WMS / WMTS API from TomTom — 3 operation(s) for wms / wmts.
  name: TomTom WMS / WMTS API
  phrasing_intents:
  - id: GetMap
    intent: Get a WMS map image for a bounding box
    question: How do I get a raster map image for a specific bounding box from the TomTom WMS service?
  - id: GetCapabilities
    intent: Get WMS capabilities for a version
    question: What WMS calls are available for a version of the map service?
  - id: getMapByVersionNumberWmtsByKeyByWmtsVersionWMTSCapabilitiesXml
    intent: Get WMTS capabilities as XML
    question: Where do I get WMTS tile service metadata for a key?
  phrasing_ops: 3
  slug: tomtom-wms-wmts-api
artifact_total: 87
collections:
- collection_type: open
  name: Maps Additional Data API
  slug: open-tomtom-additional-data-api
- collection_type: open
  name: Maps Additional Data Batch Routing API
  slug: open-tomtom-batch-routing-api
- collection_type: open
  name: Maps Additional Data Copyrights API
  slug: open-tomtom-copyrights-api
- collection_type: open
  name: Maps Additional Data Filters API
  slug: open-tomtom-filters-api
- collection_type: open
  name: Maps Additional Data Geocoding API
  slug: open-tomtom-geocoding-api
- collection_type: open
  name: Maps
  slug: open-tomtom-maps
- collection_type: open
  name: Maps Additional Data Raster API
  slug: open-tomtom-raster-api
- collection_type: open
  name: Maps Additional Data Reachable Range API
  slug: open-tomtom-reachable-range-api
- collection_type: open
  name: Maps Additional Data Reverse Geocoding API
  slug: open-tomtom-reverse-geocoding-api
- collection_type: open
  name: Maps Additional Data Routing API
  slug: open-tomtom-routing-api
- collection_type: open
  name: TomTom Routing API
  slug: open-tomtom-routing
- collection_type: open
  name: Maps Additional Data Search API
  slug: open-tomtom-search-api
- collection_type: open
  name: Search
  slug: open-tomtom-search
- collection_type: open
  name: Maps Additional Data Traffic Flow API
  slug: open-tomtom-traffic-flow-api
- collection_type: open
  name: Maps Additional Data Traffic Incidents API
  slug: open-tomtom-traffic-incidents-api
- collection_type: open
  name: Maps Additional Data Traffic Tiles API
  slug: open-tomtom-traffic-tiles-api
- collection_type: open
  name: TomTom Traffic API
  slug: open-tomtom-traffic
- collection_type: open
  name: Maps Additional Data Vector API
  slug: open-tomtom-vector-api
- collection_type: open
  name: Maps Additional Data WMS / WMTS API
  slug: open-tomtom-wms-wmts-api
common:
- group: start
  title: ''
  type: Login
  url: https://move.tomtom.com/login
- group: design
  href: https://artifacts.apis.io/tomtom/rules/tomtom-rules.yml
  title: ''
  type: Spectral
  url: rules/tomtom-rules.yml
- group: design
  href: https://artifacts.apis.io/tomtom/rules/tomtom-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tomtom-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tomtom/json-ld/tomtom-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tomtom-context.jsonld
- group: design
  href: https://artifacts.apis.io/tomtom/vocabulary/tomtom-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tomtom-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tomtom/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tomtom/data-model/tomtom-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tomtom-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tomtom/changelog/tomtom-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tomtom-changelog.yml
- group: auth
  href: https://artifacts.apis.io/tomtom/security/tomtom-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tomtom-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/tomtom/errors/tomtom-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tomtom-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tomtom/conformance/tomtom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tomtom-conformance.yml
- group: other
  href: https://artifacts.apis.io/tomtom/overlays/tomtom-additional-data-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tomtom-additional-data-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tomtom/llms/tomtom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tomtom-llms.txt
- group: agent
  href: https://artifacts.apis.io/tomtom/mcp/tomtom-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tomtom-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tomtom/well-known/tomtom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tomtom-well-known.yml
- group: other
  href: https://artifacts.apis.io/tomtom/hosts/tomtom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tomtom-hosts.yml
- group: build
  href: https://artifacts.apis.io/tomtom/integrations/tomtom-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tomtom-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tomtom/vendors/tomtom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tomtom-vendors.yml
- group: build
  href: https://artifacts.apis.io/tomtom/packages/tomtom-packages.yml
  title: ''
  type: SDKs
  url: packages/tomtom-packages.yml
- group: build
  href: https://artifacts.apis.io/tomtom/packages/tomtom-packages.yml
  title: ''
  type: Packages
  url: packages/tomtom-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.tomtom.com/hc/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tomtom.com/csm
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tomtom.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.tomtom.com/newsroom/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.tomtom.com/search-api/documentation/product-information/release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tomtom.com/navigation/android/getting-started/project-setup
- group: other
  href: https://artifacts.apis.io/tomtom/capabilities/tomtom-capability-edges.yml
  title: TomTom Business Capability Map
  type: CapabilityMap
  url: capabilities/tomtom-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tomtom/overview
- group: commercial
  href: https://artifacts.apis.io/tomtom/plans/tomtom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tomtom-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tomtom/rate-limits/tomtom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tomtom-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tomtom/finops/tomtom-finops.yml
  title: ''
  type: FinOps
  url: finops/tomtom-finops.yml
- group: agent
  href: https://artifacts.apis.io/tomtom/agentic-access/tomtom-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tomtom-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tomtom/security/tomtom-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tomtom-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tomtom/security/tomtom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tomtom-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tomtom/authentication/tomtom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tomtom-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tomtom
- group: company
  title: ''
  type: Website
  url: https://www.tomtom.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.tomtom.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.tomtom.com/
- group: start
  title: ''
  type: Signup
  url: https://developer.tomtom.com/
- group: other
  title: ''
  type: API Explorer
  url: https://developer.tomtom.com/api-explorer-index/documentation/product-information/introduction
- group: company
  title: ''
  type: Blog
  url: https://developer.tomtom.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tomtom-international
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.tomtom.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.tomtom.com/terms-and-conditions
- group: commercial
  href: https://artifacts.apis.io/tomtom/terms/tomtom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tomtom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tomtom/eligibility/tomtom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tomtom-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tomtom/ai-preferences/tomtom-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tomtom-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tomtom/data-license/tomtom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tomtom-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tomtom-international/tomtom-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tomtom-international/tomtom-maps-mcp
coverage:
  checked: '2026-12-11'
  detail: TomTom documentation is served as HTML pages with no machine‑readable OpenAPI or other contract files.
  evidence:
  - status: 200
    url: https://docs.tomtom.com/traffic-api/
  reason: js-rendered-docs
  state: unreadable
created: '2025-01-07'
description: TomTom provides a comprehensive suite of location technology APIs and SDKs including maps, search, routing, traffic, navigation, and automotive data services. The TomTom developer platform is trusted by major automotive manufacturers, logistics companies, and application developers. APIs cover real-time traffic incidents and flow, route calculation, geocoding, points of interest search, geofencing, parking availability, fuel prices, and electric vehicle routing. TomTom also provides an MCP Server for AI integration with location intelligence.
examples:
- key_count: 2
  name: TomTom Calculate Route Example
  slug: tomtom-calculate-route-example
- key_count: 2
  name: TomTom Traffic Incidents Example
  slug: tomtom-traffic-incidents-example
features:
- 'Freemium: 50K tile + 2.5K non-tile requests/day across all APIs'
- 'Pay-as-you-grow: $0.08/1,000 tile requests above free'
- 'Enterprise: custom annual contract'
- Maps Display API (vector + raster tiles)
- Search API (geocoding, reverse geocoding, fuzzy search)
- Routing API (driving, traffic-aware, EV routing)
- Traffic API (real-time + historical)
- Geofencing API
- Map Matching API
- Snap to Roads
- Default 5 req/sec/key (can be raised)
- API key authentication
- TomTom Genesis Maps for automotive (Enterprise)
- AutoStream for vehicle streaming maps (Enterprise)
- Move Connected Services for fleet (Enterprise)
- Global map coverage with frequent updates
finops:
- has_sources: true
  method: derived
  name: TomTom Finops
  primary_unit: subscription
  service_category: ''
  slug: tomtom-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tomtom.png
json_schemas:
- name: BatchResponse
  property_count: 3
  slug: tomtom-batch-response
- name: BatchResponse
  property_count: 3
  slug: tomtom-batchresponse
- name: FlowSegmentResponse
  property_count: 1
  slug: tomtom-flow-segment-response
- name: FlowSegmentResponse
  property_count: 1
  slug: tomtom-flowsegmentresponse
- name: IncidentDetailsResponse
  property_count: 1
  slug: tomtom-incident-details-response
- name: Incident
  property_count: 3
  slug: tomtom-incident
- name: IncidentDetailsResponse
  property_count: 1
  slug: tomtom-incidentdetailsresponse
- name: IncidentProperties
  property_count: 15
  slug: tomtom-incidentproperties
- name: LatLon
  property_count: 2
  slug: tomtom-lat-lon
- name: LatLon
  property_count: 2
  slug: tomtom-latlon
- name: ReachableRangeResponse
  property_count: 2
  slug: tomtom-reachable-range-response
- name: ReachableRangeResponse
  property_count: 2
  slug: tomtom-reachablerangeresponse
- name: RouteResponse
  property_count: 2
  slug: tomtom-route-response
- name: TomTom Route
  property_count: 2
  slug: tomtom-route
- name: RouteLeg
  property_count: 2
  slug: tomtom-routeleg
- name: RouteResponse
  property_count: 2
  slug: tomtom-routeresponse
- name: RouteSummary
  property_count: 9
  slug: tomtom-routesummary
json_structures:
- name: TomTom Route Structure
  property_count: 0
  slug: tomtom-route-structure
- name: TomTom Structure
  property_count: 0
  slug: tomtom-structure
jsonld:
- class_count: 18
  name: Tomtom Context
  property_count: 4
  slug: tomtom-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tomtom.com over HTTP.
  name: TomTom MCP Server
  slug: tomtom
modified: '2026-05-19'
name: TomTom
nav: Providers
network: true
overview: 'TomTom publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Additional Data API, Batch Routing API, Copyrights API, and 16 more. Tagged areas include Maps, Traffic, Transportation, Navigation, and Location.


  The TomTom catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  TomTom''s developer surface includes changelog, support, getting-started guide, authentication, documentation, signup flow, engineering blog, and 44 more developer resources.'
plans:
- name: TomTom Plans Pricing
  plan_count: 4
  slug: tomtom-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: TomTom Rate Limits
  slug: tomtom-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TomTom — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tomtom-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: TomTom API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 5
  slug: tomtom-rules
score:
  band: strong
  composite: 64.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.02
  coverage:
    artifact_dirs: 44
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 64.9
    developer_ergonomics: 58.7
    discoverability: 81.7
    operational_transparency: 50.0
  previous_composite: 64.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tomtom/tomtom-2026-06-20T195447.png
security:
- kind: authentication
  name: TomTom Authentication
  slug: tomtom-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: TomTom Domain Security
  slug: tomtom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TomTom Vulnerability Disclosure
  slug: tomtom-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 1
skills:
- name: tomtom-calculate-route
  slug: tomtom-calculate-route
  url: https://artifacts.apis.io/tomtom/skills/tomtom-calculate-route.md
slug: tomtom
tags:
- Maps
- Traffic
- Transportation
- Navigation
- Location
- Geospatial
- Routing
- Geocoding
- Mobility
website: https://www.tomtom.com/
---
