---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: osrmroute-com Agentic Access
  operation_count: 54
  slug: osrmroute-com-agentic-access
  summary_line: 54 operations · 22 acting
api_count: 1
apis:
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Autocomplete API API from osrmroute-com — 1 operation(s) for autocomplete api.
  name: osrmroute-com Autocomplete API
  phrasing_intents:
  - id: get_autocomplete
    intent: Suggest place names as the user types
    question: How do I build a type-ahead place search box?
  phrasing_ops: 1
  slug: osrmroute-com-autocomplete-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Background Jobs API API from osrmroute-com — 2 operation(s) for background jobs api.
  name: osrmroute-com Background Jobs API
  phrasing_intents:
  - id: createBackgroundJob
    intent: Queue a background job
    question: How do I send a long-running job without waiting?
  - id: listBackgroundJobs
    intent: List my background jobs
    question: Which long-running jobs have I queued?
  - id: getBackgroundJob
    intent: Check a background job's status or result
    question: Has my background job finished?
  - id: cancelQueuedJob
    intent: Cancel a queued background job
    question: Can I cancel a background job before it starts?
  phrasing_ops: 4
  slug: osrmroute-com-background-jobs-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Batch Geocoding API API from osrmroute-com — 1 operation(s) for batch geocoding api.
  name: osrmroute-com Batch Geocoding API
  phrasing_intents:
  - id: post_batch_geocoding
    intent: Geocode a batch of addresses
    question: How do I turn a list of addresses into coordinates in one request?
  phrasing_ops: 1
  slug: osrmroute-com-batch-geocoding-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Boundary Lookup API API from osrmroute-com — 1 operation(s) for boundary lookup api.
  name: osrmroute-com Boundary Lookup API
  phrasing_intents:
  - id: get_boundary
    intent: Look up the administrative area a coordinate falls in
    question: Which country, state and city is a given coordinate in?
  phrasing_ops: 1
  slug: osrmroute-com-boundary-lookup-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Coordinate Conversion API API from osrmroute-com — 1 operation(s) for coordinate conversion api.
  name: osrmroute-com Coordinate Conversion API
  phrasing_intents:
  - id: get_coordinate_conversion
    intent: Convert coordinates between lat/lon, UTM and MGRS
    question: How do I convert a latitude and longitude into a UTM northing and easting?
  phrasing_ops: 1
  slug: osrmroute-com-coordinate-conversion-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Country Info API API from osrmroute-com — 1 operation(s) for country info api.
  name: osrmroute-com Country Info API
  phrasing_intents:
  - id: get_country_info
    intent: Look up country metadata
    question: What currency, calling code and capital does a country have?
  phrasing_ops: 1
  slug: osrmroute-com-country-info-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Dataset Query API API from osrmroute-com — 1 operation(s) for dataset query api.
  name: osrmroute-com Dataset Query API
  phrasing_intents:
  - id: queryMapDataset
    intent: Query a map dataset for nearby points
    question: How do I find the nearest points to a coordinate in a map dataset?
  phrasing_ops: 1
  slug: osrmroute-com-dataset-query-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Directions API API from osrmroute-com — 1 operation(s) for directions api.
  name: osrmroute-com Directions API
  phrasing_intents:
  - id: get_directions
    intent: Get turn-by-turn directions between points
    question: How do I get driving directions between two waypoints?
  phrasing_ops: 1
  slug: osrmroute-com-directions-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Elevation API API from osrmroute-com — 1 operation(s) for elevation api.
  name: osrmroute-com Elevation API
  phrasing_intents:
  - id: get_elevation
    intent: Get elevation for a point or route
    question: How high is a given point above sea level?
  phrasing_ops: 1
  slug: osrmroute-com-elevation-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Elevation Profile API API from osrmroute-com — 1 operation(s) for elevation profile api.
  name: osrmroute-com Elevation Profile API
  phrasing_intents:
  - id: post_elevation_profile
    intent: Get an elevation profile for a path
    question: How do I get elevation and climb data for a cycling route?
  phrasing_ops: 1
  slug: osrmroute-com-elevation-profile-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Geocoding API API from osrmroute-com — 1 operation(s) for geocoding api.
  name: osrmroute-com Geocoding API
  phrasing_intents:
  - id: get_geocoding
    intent: Geocode an address or reverse geocode a coordinate
    question: How do I turn an address into latitude and longitude?
  phrasing_ops: 1
  slug: osrmroute-com-geocoding-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Geofencing API API from osrmroute-com — 1 operation(s) for geofencing api.
  name: osrmroute-com Geofencing API
  phrasing_intents:
  - id: post_geofencing
    intent: Check which geofence a point is in
    question: Which of my delivery zones contains a given GPS point?
  phrasing_ops: 1
  slug: osrmroute-com-geofencing-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Geometry Utilities API API from osrmroute-com — 1 operation(s) for geometry utilities api.
  name: osrmroute-com Geometry Utilities API
  phrasing_intents:
  - id: post_geometry
    intent: Compute geometry utilities
    question: How do I compute the distance between two points?
  phrasing_ops: 1
  slug: osrmroute-com-geometry-utilities-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Isochrones API API from osrmroute-com — 1 operation(s) for isochrones api.
  name: osrmroute-com Isochrones API
  phrasing_intents:
  - id: get_isochrones
    intent: Draw reachability polygons
    question: How far can I reach from a point in a given time?
  phrasing_ops: 1
  slug: osrmroute-com-isochrones-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Location Clustering API from osrmroute-com — 1 operation(s) for location clustering.
  name: osrmroute-com Location Clustering API
  phrasing_intents:
  - id: post_location_clustering
    intent: Cluster a set of locations into groups
    question: How do I split a large set of delivery stops into balanced clusters?
  phrasing_ops: 1
  slug: osrmroute-com-location-clustering-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Map Matching API API from osrmroute-com — 1 operation(s) for map matching api.
  name: osrmroute-com Map Matching API
  phrasing_intents:
  - id: get_map_matching
    intent: Snap GPS coordinates to the road network
    question: How do I turn a noisy GPS track into a clean road-aligned path?
  phrasing_ops: 1
  slug: osrmroute-com-map-matching-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Map Styles and Tiles API API from osrmroute-com — 5 operation(s) for map styles and tiles api.
  name: osrmroute-com Map Styles and Tiles API
  phrasing_intents:
  - id: getBasemapStyle
    intent: Get a public basemap style
    question: Where do I get the public MapLibre style JSON for a basemap preset?
  - id: getPublishedMapStyle
    intent: Get a published Studio map style
    question: How do I get the public style of a Studio-published map?
  - id: getPublishedDatasetTile
    intent: Get a published dataset vector tile
    question: How do I fetch a vector tile of a published dataset?
  - id: getPrivateMapStyle
    intent: Get an owned private draft style
    question: How do I read an owned private draft map style?
  - id: getPrivateDatasetTile
    intent: Get an owned private dataset vector tile
    question: How do I fetch a vector tile of an owned private dataset?
  phrasing_ops: 5
  slug: osrmroute-com-map-styles-and-tiles-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Matrix API API from osrmroute-com — 1 operation(s) for matrix api.
  name: osrmroute-com Matrix API
  phrasing_intents:
  - id: get_matrix
    intent: Calculate travel times and distances between points
    question: How do I get travel times and distances between a set of origins and destinations?
  phrasing_ops: 1
  slug: osrmroute-com-matrix-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The MCP API API from osrmroute-com — 1 operation(s) for mcp api.
  name: osrmroute-com MCP API
  phrasing_intents:
  - id: mcpRequest
    intent: Initialize MCP or call an MCP tool
    question: How do I start an MCP session to call place details or get a route?
  phrasing_ops: 1
  slug: osrmroute-com-mcp-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Mobile Access API API from osrmroute-com — 2 operation(s) for mobile access api.
  name: osrmroute-com Mobile Access API
  phrasing_intents:
  - id: createMobileChallenge
    intent: Start device verification for a mobile app
    question: How does a mobile app register a device before using the OSRMRoute API?
  - id: exchangeMobileProof
    intent: Exchange a device attestation for a Bearer token
    question: How does a mobile app turn a device attestation into a short-lived API token?
  phrasing_ops: 2
  slug: osrmroute-com-mobile-access-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Natural Language Search API from osrmroute-com — 1 operation(s) for natural language search.
  name: osrmroute-com Natural Language Search API
  phrasing_intents:
  - id: naturalSearch
    intent: Search places by natural language
    question: How do I find cafes or gas stations near a place using a sentence?
  phrasing_ops: 1
  slug: osrmroute-com-natural-language-search-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Nearest API API from osrmroute-com — 1 operation(s) for nearest api.
  name: osrmroute-com Nearest API
  phrasing_intents:
  - id: get_nearest
    intent: Snap a coordinate to the nearest road
    question: How do I find the closest road point to a user's address?
  phrasing_ops: 1
  slug: osrmroute-com-nearest-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Place details API from osrmroute-com — 1 operation(s) for place details.
  name: osrmroute-com Place details API
  phrasing_intents:
  - id: placeDetails
    intent: Read attributes of a place from its search result ID
    question: How do I read the attributes of a place from an OpenStreetMap search result ID?
  phrasing_ops: 1
  slug: osrmroute-com-place-details-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Places API API from osrmroute-com — 1 operation(s) for places api.
  name: osrmroute-com Places API
  phrasing_intents:
  - id: get_places
    intent: Find points of interest near a location
    question: How do I find cafes, shops or hotels near a point?
  phrasing_ops: 1
  slug: osrmroute-com-places-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Road Data API from osrmroute-com — 4 operation(s) for road data.
  name: osrmroute-com Road Data API
  phrasing_intents:
  - id: road_data_lookup
    intent: Look up a road's speed limit
    question: What is the posted speed limit on the road at a given latitude and longitude?
  - id: road_data_batch
    intent: Look up speed limits for many points
    question: Can I fetch speed limits for up to 50 road points in one request?
  - id: road_data_signs
    intent: Read road sign observations
    question: What speed signs have been observed in a country?
  - id: road_data_usage
    intent: Check Road Data quota usage
    question: How many Road Data operations are left on my account?
  phrasing_ops: 4
  slug: osrmroute-com-road-data-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Road speed limits API from osrmroute-com — 1 operation(s) for road speed limits.
  name: osrmroute-com Road speed limits API
  phrasing_intents:
  - id: get_speed_limit
    intent: Get the mapped speed limit for a road
    question: What is the mapped speed limit for a passenger car near a point?
  phrasing_ops: 1
  slug: osrmroute-com-road-speed-limits-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Route Optimization API API from osrmroute-com — 1 operation(s) for route optimization api.
  name: osrmroute-com Route Optimization API
  phrasing_intents:
  - id: post_route_optimization
    intent: Optimize a fleet's delivery routes
    question: How do I assign delivery stops to a fleet of vehicles and order them to save drive time?
  phrasing_ops: 1
  slug: osrmroute-com-route-optimization-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Routing API API from osrmroute-com — 1 operation(s) for routing api.
  name: osrmroute-com Routing API
  phrasing_intents:
  - id: get_routing
    intent: Calculate a route between points
    question: How do I get a driving route between two coordinates?
  phrasing_ops: 1
  slug: osrmroute-com-routing-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Sandbox API API from osrmroute-com — 1 operation(s) for sandbox api.
  name: osrmroute-com Sandbox API
  slug: osrmroute-com-sandbox-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Search Along Route API API from osrmroute-com — 1 operation(s) for search along route api.
  name: osrmroute-com Search Along Route API
  phrasing_intents:
  - id: searchAlongRoute
    intent: Find places along a route with detours
    question: Can I find gas stations along a route with a maximum detour?
  phrasing_ops: 1
  slug: osrmroute-com-search-along-route-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Snap to Road API API from osrmroute-com — 1 operation(s) for snap to road api.
  name: osrmroute-com Snap to Road API
  phrasing_intents:
  - id: get_snap_to_road
    intent: Snap GPS points to the road network
    question: How do I clean up noisy GPS tracking data by snapping points to the nearest road?
  phrasing_ops: 1
  slug: osrmroute-com-snap-to-road-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Solar API API from osrmroute-com — 1 operation(s) for solar api.
  name: osrmroute-com Solar API
  phrasing_intents:
  - id: get_solar
    intent: Get sunrise, sunset and solar times
    question: When does the sun rise and set at a location on a given day?
  phrasing_ops: 1
  slug: osrmroute-com-solar-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Source Metadata API API from osrmroute-com — 1 operation(s) for source metadata api.
  name: osrmroute-com Source Metadata API
  phrasing_intents:
  - id: getSourceMetadata
    intent: Read source metadata and review counts
    question: What source metadata is recorded for my OSRMRoute key?
  phrasing_ops: 1
  slug: osrmroute-com-source-metadata-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Static Maps API API from osrmroute-com — 1 operation(s) for static maps api.
  name: osrmroute-com Static Maps API
  phrasing_intents:
  - id: createStaticMap
    intent: Render a static map image
    question: How do I get a PNG map centered on a location?
  phrasing_ops: 1
  slug: osrmroute-com-static-maps-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Structured Geocoding API API from osrmroute-com — 1 operation(s) for structured geocoding api.
  name: osrmroute-com Structured Geocoding API
  phrasing_intents:
  - id: structuredGeocode
    intent: Geocode an address from its components
    question: How do I turn a house number and street into a coordinate?
  phrasing_ops: 1
  slug: osrmroute-com-structured-geocoding-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Studio API API from osrmroute-com — 1 operation(s) for studio api.
  name: osrmroute-com Studio API
  phrasing_intents:
  - id: listStudioResources
    intent: List Studio styles and datasets
    question: Which styles and datasets do I own in Studio?
  - id: manageStudioResource
    intent: Create, save or publish a Studio style
    question: How do I create a new style in Studio?
  phrasing_ops: 2
  slug: osrmroute-com-studio-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Suggest & Retrieve API API from osrmroute-com — 2 operation(s) for suggest & retrieve api.
  name: osrmroute-com Suggest & Retrieve API
  phrasing_intents:
  - id: suggestPlaces
    intent: Get place suggestions and retrieval tokens
    question: How do I get address suggestions for a place name?
  - id: retrievePlace
    intent: Retrieve a place suggestion snapshot
    question: Can I fetch the full suggestion snapshot behind a retrieval token?
  phrasing_ops: 2
  slug: osrmroute-com-suggest-retrieve-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Text-to-style preview API from osrmroute-com — 1 operation(s) for text-to-style preview.
  name: osrmroute-com Text-to-style preview API
  phrasing_intents:
  - id: previewTextStyle
    intent: Preview a map style from text commands
    question: 'Can I see how a style command like dark or water #123456 renders before saving it?'
  phrasing_ops: 1
  slug: osrmroute-com-text-to-style-preview-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Timezone API API from osrmroute-com — 1 operation(s) for timezone api.
  name: osrmroute-com Timezone API
  phrasing_intents:
  - id: get_timezone
    intent: Look up the time zone for a coordinate
    question: What time zone is a given latitude and longitude in?
  phrasing_ops: 1
  slug: osrmroute-com-timezone-api-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Trip API (TSP) API from osrmroute-com — 1 operation(s) for trip api (tsp).
  name: osrmroute-com Trip API (TSP) API
  phrasing_intents:
  - id: get_trip
    intent: Order stops into the shortest round trip
    question: How do I sequence a delivery loop into the shortest round trip?
  phrasing_ops: 1
  slug: osrmroute-com-trip-api-tsp-api
- baseURL: https://osrmroute.com
  baseurl_source: declared
  description: The Truck Routing API API from osrmroute-com — 1 operation(s) for truck routing api.
  name: osrmroute-com Truck Routing API
  phrasing_intents:
  - id: truckRoute
    intent: Route a truck with its dimensions and weight
    question: How do I route a truck that is 12 metres long and weighs 20 tonnes?
  phrasing_ops: 1
  slug: osrmroute-com-truck-routing-api-api
artifact_total: 48
common:
- group: other
  href: https://artifacts.apis.io/osrmroute-com/capabilities/osrmroute-com-capability-edges.yml
  title: osrmroute-com Business Capability Map
  type: CapabilityMap
  url: capabilities/osrmroute-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/osrmroute-com/agentic-access/osrmroute-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/osrmroute-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/osrmroute-com/plans/osrmroute-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/osrmroute-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/osrmroute-com/rules/osrmroute-com-rules.yml
  title: ''
  type: Spectral
  url: rules/osrmroute-com-rules.yml
- group: design
  href: https://artifacts.apis.io/osrmroute-com/vocabulary/osrmroute-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/osrmroute-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/osrmroute-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/osrmroute-com/cli/osrmroute-com-cli.yml
  title: ''
  type: CLI
  url: cli/osrmroute-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/osrmroute-com/changelog/osrmroute-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/osrmroute-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/osrmroute-com/conventions/osrmroute-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/osrmroute-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/osrmroute-com/conventions/osrmroute-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/osrmroute-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/osrmroute-com/authentication/osrmroute-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/osrmroute-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/osrmroute-com/errors/osrmroute-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/osrmroute-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/osrmroute-com/conformance/osrmroute-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/osrmroute-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/osrmroute-com/llms/osrmroute-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/osrmroute-com-llms.txt
- group: other
  href: https://artifacts.apis.io/osrmroute-com/hosts/osrmroute-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/osrmroute-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/osrmroute-com/vendors/osrmroute-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/osrmroute-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/osrmroute-com/packages/osrmroute-com-packages.yml
  title: ''
  type: SDKs
  url: packages/osrmroute-com-packages.yml
- group: build
  href: https://artifacts.apis.io/osrmroute-com/packages/osrmroute-com-packages.yml
  title: ''
  type: Packages
  url: packages/osrmroute-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://osrmroute.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://osrmroute.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://osrmroute.com/changelog
- group: auth
  href: https://artifacts.apis.io/osrmroute-com/security/osrmroute-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osrmroute-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://osrmroute.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://osrmroute.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://osrmroute.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://osrmroute.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://osrmroute.com/developers
- group: operate
  title: ''
  type: Support
  url: https://osrmroute.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://osrmroute.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://osrmroute.com/register
- group: commercial
  href: https://artifacts.apis.io/osrmroute-com/terms/osrmroute-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/osrmroute-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/osrmroute-com/privacy/osrmroute-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/osrmroute-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/osrmroute-com/eligibility/osrmroute-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/osrmroute-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/osrmroute-com/ai-preferences/osrmroute-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/osrmroute-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/osrmroute-com/data-license/osrmroute-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/osrmroute-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://osrmroute.com/openapi.yaml
  - status: null
    url: https://docs.osrmroute.com/openapi.yaml
  - status: 401
    url: https://osrmroute.com/api/mcp
  - status: 401
    url: https://docs.osrmroute.com/api/mcp
  - status: 200
    url: https://osrmroute.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: OSRMRoute provides a suite of mapping and routing APIs, including static maps, routing, truck routing, route optimization, matrix calculations, isochrones, map matching, geocoding, and more. The platform offers developer tools, SDKs, and a map studio for creating and publishing custom map styles. It targets developers building navigation, logistics, and location‑based services, delivering high‑performance routing powered by the Open Source Routing Machine.
finops:
- has_sources: true
  method: derived
  name: osrmroute-com Finops
  primary_unit: subscription
  service_category: ''
  slug: osrmroute-com-finops
  template: false
image: https://osrmroute.com/og.png
layout: provider
modified: '2026-10-30'
name: osrmroute-com
nav: Providers
network: true
overview: 'osrmroute-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Autocomplete API, Background Jobs API, Batch Geocoding API, and 38 more. Tagged areas include Company, Mapping, Routing, and Geocoding.


  The osrmroute-com catalog on APIs.io includes 1 Spectral governance ruleset.


  osrmroute-com''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 28 more developer resources.'
plans:
- name: osrmroute-com Plans Pricing
  plan_count: 5
  slug: osrmroute-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: osrmroute-com API Rules
  rule_count: 17
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 3
  slug: osrmroute-com-rules
score:
  band: strong
  composite: 58.0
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
    base: 58.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.02
  coverage:
    artifact_dirs: 34
    catalog_earned: 52.8
    catalog_earned_first_party: 12.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 55.3
    developer_ergonomics: 76.0
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 41
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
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
screenshot: https://apis.io/screenshots/osrmroute-com/osrmroute-com-2026-11-03T140750.png
security:
- kind: authentication
  name: osrmroute-com Authentication
  slug: osrmroute-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: osrmroute-com Domain Security
  slug: osrmroute-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: routing-skill
  slug: osrmroute-com-routing-skill
  url: https://artifacts.apis.io/osrmroute-com/skills/osrmroute-com-routing-skill.md
slug: osrmroute-com
tags:
- Company
- Mapping
- Routing
- Geocoding
website: https://osrmroute.com/
---
