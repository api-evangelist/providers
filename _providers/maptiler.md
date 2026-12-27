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
    agent_skills: partial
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: partial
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
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MapTiler Agentic Access
  operation_count: 32
  slug: maptiler-agentic-access
  summary_line: 32 operations
api_count: 1
apis:
- baseURL: https://api.maptiler.com/
  baseurl_source: spec
  description: Provides access to MapTiler Cloud map styles including embeddable viewers, style configuration, raster tiles, and OGC-compatible endpoints for rendering and serving customizable map styles.
  name: MapTiler Maps API
  phrasing_intents:
  - id: getMapsByMapId
    intent: Get the embeddable viewer for a map
    question: How do I embed a map in a webpage with its own viewer?
  - id: getMapsByMapIdStyleJson
    intent: Get a map's style JSON
    question: How do I get the style JSON for a vector map to use with Mapbox GL JS?
  - id: getMapsByMapIdSprite{scale}{format}
    intent: Get a map's sprites
    question: How do I get the map symbols (sprites) for a vector map?
  - id: getMapsByMapId{tileSize}ByZByXByY}{scale}{format
    intent: Get raster tiles of a map
    question: How do I fetch a raster tile of a map at a zoom level and tile coordinates?
  - id: getMapsByMapId{tileSize}TilesJson
    intent: Get a map's TileJSON
    question: How do I get the TileJSON for a map to use with Leaflet or OpenLayers?
  - id: getMapsByMapIdTiles
    intent: Get the OGC API - Tiles endpoint for a map
    question: How do I get the OGC API - Tiles landing page for a map?
  - id: getMapsByMapIdTileMatrixSet
    intent: Get a map's tile matrix sets
    question: How do I get the tile matrix sets for a map's OGC API?
  - id: getMapsByMapIdWMTSCapabilitiesXml
    intent: Get a map's WMTS Capabilities XML
    question: How do I get the WMTS Capabilities XML for a map to use in QGIS?
  phrasing_ops: 8
  slug: maptiler-maps-api
- baseURL: https://api.maptiler.com/
  baseurl_source: spec
  description: Delivers map tile datasets including satellite imagery, terrain, and other raster or vector tile collections via XYZ, OGC API - Tiles, and WMTS-compatible endpoints.
  name: MapTiler Tiles API
  phrasing_intents:
  - id: getTilesByTilesId
    intent: Open an embeddable map viewer
    question: How do I open a map tiles set in a browser viewer?
  - id: getTilesByTilesIdByZByXByY
    intent: Get a single XYZ tile
    question: How do I fetch one tile at a specific zoom, x and y?
  - id: getTilesByTilesIdTilesJson
    intent: Get TileJSON metadata for tiles
    question: Where do I get the TileJSON for a custom tileset?
  - id: getTilesByTilesIdTiles
    intent: Get the OGC API - Tiles landing page
    question: What does the OGC API - Tiles endpoint return for my tiles?
  - id: getTilesByTilesIdTileMatrixSet
    intent: Get OGC tile matrix sets
    question: Which tile matrix sets does my tileset support?
  - id: getTilesByTilesIdWMTSCapabilitiesXml
    intent: Get WMTS capabilities for tiles
    question: How do I load my tiles into QGIS with WMTS?
  phrasing_ops: 6
  slug: maptiler-tiles-api
- baseURL: https://api.maptiler.com/
  baseurl_source: spec
  description: Enables forward and reverse geocoding to search for places and addresses anywhere on Earth and convert coordinates to location data. Supports batch geocoding of up to 50 queries per request with filte
  name: MapTiler Geocoding API
  phrasing_intents:
  - id: getGeocoding{query}Json
    intent: Geocode a place name
    question: How do I turn a city name into coordinates?
  - id: getGeocoding{longitude},{latitude}Json
    intent: Reverse geocode coordinates
    question: How do I get the address for a latitude and longitude?
  - id: getGeocoding{id}Json
    intent: Get a feature's geometry by ID
    question: How do I fetch the full geometry of a place I already geocoded?
  - id: getGeocoding{queries}Json
    intent: Batch geocode several addresses
    question: How do I geocode a list of places in one call?
  phrasing_ops: 4
  slug: maptiler-geocoding-api
- baseURL: https://api.maptiler.com/
  baseurl_source: spec
  description: 'Generates static non-interactive map images in PNG, JPG, or WebP formats. Supports center-based, bounding-box-based, and auto-fitted viewports with optional markers and path overlays. Requires a paid '
  name: MapTiler Static Maps API
  phrasing_intents:
  - id: getMapsByMapIdStaticByLon},{lat},{zoomByWidth}x{height}{scale}{format
    intent: Center a static map on a coordinate
    question: Can I generate a static map centered on a latitude and longitude at a given zoom level?
  - id: getMapsByMapIdStaticByMinx},{miny},{maxx},{maxyByWidth}x{height}{scale}{format
    intent: Fit a static map to viewport bounds
    question: Can I generate a static map of a rectangular viewport?
  - id: getMapsByMapIdStaticAutoByWidth}x{height}{scale}{format
    intent: Autofit a static map to its features
    question: Can MapTiler automatically fit a static map to its markers and polylines?
  phrasing_ops: 3
  slug: maptiler-static-maps-api
- baseURL: https://api.maptiler.com/
  baseurl_source: spec
  description: Provides accurate altitude above mean sea level for any location on Earth. Accepts up to 50 coordinate pairs per request and returns elevation in meters or feet.
  name: MapTiler Elevation API
  phrasing_intents:
  - id: getElevation{locations}Json
    intent: Get elevation at locations
    question: What is the elevation at a set of coordinates?
  phrasing_ops: 1
  slug: maptiler-elevation-api
- baseURL: https://api.maptiler.com/
  baseurl_source: spec
  description: Returns approximate geographic location based on the incoming request's IP address, including country, city, coordinates, timezone, and optional elevation data. Useful for localizing maps and applicat
  name: MapTiler Geolocation API
  phrasing_intents:
  - id: getGeolocationIpJson
    intent: Get the location of the request's IP address
    question: Where is the visitor located based on their IP address?
  phrasing_ops: 1
  slug: maptiler-geolocation-api
- baseURL: https://api.maptiler.com/
  baseurl_source: spec
  description: Enables searching the EPSG coordinate system database and transforming coordinates between different projections and coordinate reference systems. Supports up to 50 coordinate pairs per transformation
  name: MapTiler Coordinates API
  phrasing_intents:
  - id: getCoordinatesSearch{query}Json
    intent: Search coordinate systems
    question: What coordinate system does a given place use?
  - id: getCoordinatesTransform{coordinates}Json
    intent: Transform coordinates between CRS
    question: How do I convert coordinates from one CRS to another?
  phrasing_ops: 2
  slug: maptiler-coordinates-api
- baseURL: https://api.maptiler.com/
  baseurl_source: spec
  description: The Coordinates API from MapTiler — 2 operation(s) for coordinates.
  name: MapTiler Coordinates API
  phrasing_intents:
  - id: getCoordinatesSearch{query}Json
    intent: Search coordinate systems
    question: What coordinate system does a given place use?
  - id: getCoordinatesTransform{coordinates}Json
    intent: Transform coordinates between CRS
    question: How do I convert coordinates from one CRS to another?
  phrasing_ops: 2
  slug: maptiler-coordinates-api
- baseURL: https://api.maptiler.com/
  baseurl_source: spec
  description: The Data API from MapTiler — 1 operation(s) for data.
  name: MapTiler Data API
  phrasing_intents:
  - id: getDataByDataIdFeaturesJson
    intent: Download vector features as GeoJSON
    question: How do I download the vector features of a dataset as GeoJSON?
  phrasing_ops: 1
  slug: maptiler-data-api
- baseURL: https://api.maptiler.com/
  baseurl_source: spec
  description: The Elevation API from MapTiler — 1 operation(s) for elevation.
  name: MapTiler Elevation API
  phrasing_intents:
  - id: getElevation{locations}Json
    intent: Get elevation at locations
    question: What is the elevation at a set of coordinates?
  phrasing_ops: 1
  slug: maptiler-elevation-api
- baseURL: https://api.maptiler.com/
  baseurl_source: spec
  description: The Geocoding API from MapTiler — 4 operation(s) for geocoding.
  name: MapTiler Geocoding API
  phrasing_intents:
  - id: getGeocoding{query}Json
    intent: Geocode a place name
    question: How do I turn a city name into coordinates?
  - id: getGeocoding{longitude},{latitude}Json
    intent: Reverse geocode coordinates
    question: How do I get the address for a latitude and longitude?
  - id: getGeocoding{id}Json
    intent: Get a feature's geometry by ID
    question: How do I fetch the full geometry of a place I already geocoded?
  - id: getGeocoding{queries}Json
    intent: Batch geocode several addresses
    question: How do I geocode a list of places in one call?
  phrasing_ops: 4
  slug: maptiler-geocoding-api
- baseURL: https://api.maptiler.com/
  baseurl_source: spec
  description: The Geolocation API from MapTiler — 1 operation(s) for geolocation.
  name: MapTiler Geolocation API
  phrasing_intents:
  - id: getGeolocationIpJson
    intent: Get the location of the request's IP address
    question: Where is the visitor located based on their IP address?
  phrasing_ops: 1
  slug: maptiler-geolocation-api
- baseURL: https://api.maptiler.com/
  baseurl_source: spec
  description: The Images API from MapTiler — 2 operation(s) for images.
  name: MapTiler Images API
  phrasing_intents:
  - id: getImagesByImageIdImageJson
    intent: Get an image's metadata
    question: What metadata is stored for a custom image?
  - id: getImagesByImageIdByZByXByY
    intent: Get a tile of a custom image
    question: How do I fetch a tile of a custom image?
  phrasing_ops: 2
  slug: maptiler-images-api
- baseURL: https://api.maptiler.com/
  baseurl_source: spec
  description: The Maps API from MapTiler — 8 operation(s) for maps.
  name: MapTiler Maps API
  phrasing_intents:
  - id: getMapsByMapId
    intent: Get the embeddable viewer for a map
    question: How do I embed a map in a webpage with its own viewer?
  - id: getMapsByMapIdStyleJson
    intent: Get a map's style JSON
    question: How do I get the style JSON for a vector map to use with Mapbox GL JS?
  - id: getMapsByMapIdSprite{scale}{format}
    intent: Get a map's sprites
    question: How do I get the map symbols (sprites) for a vector map?
  - id: getMapsByMapId{tileSize}ByZByXByY}{scale}{format
    intent: Get raster tiles of a map
    question: How do I fetch a raster tile of a map at a zoom level and tile coordinates?
  - id: getMapsByMapId{tileSize}TilesJson
    intent: Get a map's TileJSON
    question: How do I get the TileJSON for a map to use with Leaflet or OpenLayers?
  - id: getMapsByMapIdTiles
    intent: Get the OGC API - Tiles endpoint for a map
    question: How do I get the OGC API - Tiles landing page for a map?
  - id: getMapsByMapIdTileMatrixSet
    intent: Get a map's tile matrix sets
    question: How do I get the tile matrix sets for a map's OGC API?
  - id: getMapsByMapIdWMTSCapabilitiesXml
    intent: Get a map's WMTS Capabilities XML
    question: How do I get the WMTS Capabilities XML for a map to use in QGIS?
  phrasing_ops: 8
  slug: maptiler-maps-api
- baseURL: https://api.maptiler.com/
  baseurl_source: spec
  conformant_ops: 0
  description: The Other API from MapTiler — 3 operation(s) for other.
  name: MapTiler Other API
  phrasing_intents:
  - id: getSpritesBySpriteIdSprite{scale}{format}
    intent: Download a map sprite
    question: How do I download a map icon sprite at a given scale and format?
  - id: getFontsByFontstack{start}{end}Pbf
    intent: Download font glyphs for a range
    question: How do I download the glyphs for a font stack over a character range?
  - id: getOgcConformance
    intent: List OGC API conformance classes
    question: Which OGC API conformance classes does the server support?
  phrasing_ops: 3
  slug: maptiler-other-api
- baseURL: https://api.maptiler.com/
  baseurl_source: spec
  description: The Static maps API from MapTiler — 3 operation(s) for static maps.
  name: MapTiler Static maps API
  phrasing_intents:
  - id: getMapsByMapIdStaticByLon},{lat},{zoomByWidth}x{height}{scale}{format
    intent: Center a static map on a coordinate
    question: Can I generate a static map centered on a latitude and longitude at a given zoom level?
  - id: getMapsByMapIdStaticByMinx},{miny},{maxx},{maxyByWidth}x{height}{scale}{format
    intent: Fit a static map to viewport bounds
    question: Can I generate a static map of a rectangular viewport?
  - id: getMapsByMapIdStaticAutoByWidth}x{height}{scale}{format
    intent: Autofit a static map to its features
    question: Can MapTiler automatically fit a static map to its markers and polylines?
  phrasing_ops: 3
  slug: maptiler-static-maps-api
- baseURL: https://api.maptiler.com/
  baseurl_source: spec
  description: The Tiles API from MapTiler — 6 operation(s) for tiles.
  name: MapTiler Tiles API
  phrasing_intents:
  - id: getTilesByTilesId
    intent: Open an embeddable map viewer
    question: How do I open a map tiles set in a browser viewer?
  - id: getTilesByTilesIdByZByXByY
    intent: Get a single XYZ tile
    question: How do I fetch one tile at a specific zoom, x and y?
  - id: getTilesByTilesIdTilesJson
    intent: Get TileJSON metadata for tiles
    question: Where do I get the TileJSON for a custom tileset?
  - id: getTilesByTilesIdTiles
    intent: Get the OGC API - Tiles landing page
    question: What does the OGC API - Tiles endpoint return for my tiles?
  - id: getTilesByTilesIdTileMatrixSet
    intent: Get OGC tile matrix sets
    question: Which tile matrix sets does my tileset support?
  - id: getTilesByTilesIdWMTSCapabilitiesXml
    intent: Get WMTS capabilities for tiles
    question: How do I load my tiles into QGIS with WMTS?
  phrasing_ops: 6
  slug: maptiler-tiles-api
- baseURL: https://api.maptiler.com/
  baseurl_source: spec
  description: The Weather API from MapTiler — 1 operation(s) for weather.
  name: MapTiler Weather API
  phrasing_intents:
  - id: getWeatherLatestJson
    intent: List current weather variables and keyframes
    question: What current weather variables are available in my account?
  phrasing_ops: 1
  slug: maptiler-weather-api
artifact_total: 45
collections:
- collection_type: open
  name: MapTiler Coordinates API
  slug: open-maptiler-coordinates-api
- collection_type: open
  name: MapTiler Coordinates Data API
  slug: open-maptiler-data-api
- collection_type: open
  name: MapTiler Coordinates Elevation API
  slug: open-maptiler-elevation-api
- collection_type: open
  name: MapTiler Coordinates Geocoding API
  slug: open-maptiler-geocoding-api
- collection_type: open
  name: MapTiler Coordinates Geolocation API
  slug: open-maptiler-geolocation-api
- collection_type: open
  name: MapTiler Coordinates Images API
  slug: open-maptiler-images-api
- collection_type: open
  name: MapTiler Coordinates Maps API
  slug: open-maptiler-maps-api
- collection_type: open
  name: MapTiler Coordinates Other API
  slug: open-maptiler-other-api
- collection_type: open
  name: MapTiler Coordinates Static maps API
  slug: open-maptiler-static-maps-api
- collection_type: open
  name: MapTiler Coordinates Tiles API
  slug: open-maptiler-tiles-api
- collection_type: open
  name: MapTiler Coordinates Weather API
  slug: open-maptiler-weather-api
common:
- group: other
  href: https://artifacts.apis.io/maptiler/capabilities/maptiler-capability-edges.yml
  title: MapTiler Business Capability Map
  type: CapabilityMap
  url: capabilities/maptiler-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/maptiler/agentic-access/maptiler-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/maptiler-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/maptiler/security/maptiler-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/maptiler-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/maptiler/security/maptiler-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/maptiler-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/maptiler/security/maptiler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maptiler-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/maptiler/authentication/maptiler-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maptiler-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.maptiler.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.maptiler.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/maptiler
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/maptiler/
- group: company
  title: ''
  type: Blog
  url: https://www.maptiler.com/news/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.maptiler.com/cloud/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.maptiler.com
- group: other
  title: ''
  type: X
  url: https://x.com/MapTiler
- group: commercial
  href: https://artifacts.apis.io/maptiler/plans/maptiler-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maptiler-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/maptiler/rate-limits/maptiler-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maptiler-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/maptiler/finops/maptiler-finops.yml
  title: ''
  type: FinOps
  url: finops/maptiler-finops.yml
- group: docs
  href: https://artifacts.apis.io/maptiler/openapi/_original/maptiler-maptiler-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/maptiler-maptiler-openapi.yml
- group: design
  href: https://artifacts.apis.io/maptiler/vocabulary/maptiler-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/maptiler-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/maptiler/json-ld/maptiler-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/maptiler-context.jsonld
- group: docs
  href: https://artifacts.apis.io/maptiler/json-schema/maptiler-geocoding-result.json
  title: ''
  type: JSONSchema
  url: json-schema/maptiler-geocoding-result.json
- group: docs
  href: https://artifacts.apis.io/maptiler/json-schema/maptiler-geolocation-result.json
  title: ''
  type: JSONSchema
  url: json-schema/maptiler-geolocation-result.json
- group: build
  href: https://artifacts.apis.io/maptiler/examples/maptiler-geocoding-forward.json
  title: ''
  type: Examples
  url: examples/maptiler-geocoding-forward.json
- group: build
  href: https://artifacts.apis.io/maptiler/examples/maptiler-geolocation-ip.json
  title: ''
  type: Examples
  url: examples/maptiler-geolocation-ip.json
- group: build
  href: https://artifacts.apis.io/maptiler/examples/maptiler-elevation.json
  title: ''
  type: Examples
  url: examples/maptiler-elevation.json
- group: build
  href: https://artifacts.apis.io/maptiler/examples/maptiler-static-map.json
  title: ''
  type: Examples
  url: examples/maptiler-static-map.json
- group: other
  href: https://artifacts.apis.io/maptiler/compliance/maptiler-compliance.yml
  title: ''
  type: Attestations
  url: compliance/maptiler-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/maptiler/maptiler-skills
created: '2026-06-12'
description: MapTiler is a map hosting and geospatial API platform providing vector tiles, satellite imagery, geocoding, reverse geocoding, static maps, elevation data, geolocation, and coordinate transformation via REST APIs and SDKs for web, mobile, and server-side developers.
examples:
- key_count: 5
  name: MapTiler Elevation
  slug: maptiler-elevation
- key_count: 4
  name: MapTiler Geocoding Forward
  slug: maptiler-geocoding-forward
- key_count: 4
  name: MapTiler Geolocation Ip
  slug: maptiler-geolocation-ip
- key_count: 3
  name: MapTiler Static Map
  slug: maptiler-static-map
finops:
- has_sources: false
  method: generated
  name: MapTiler Finops
  primary_unit: ''
  service_category: ''
  slug: maptiler-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maptiler.png
json_schemas:
- name: SearchResults
  property_count: 4
  slug: maptiler-geocoding-result
- name: GeolocationResult
  property_count: 15
  slug: maptiler-geolocation-result
jsonld:
- class_count: 0
  name: Maptiler Context
  property_count: 36
  slug: maptiler-context
layout: provider
modified: '2026-06-12'
name: MapTiler
nav: Providers
network: true
overview: 'MapTiler publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Maps API, Tiles API, Geocoding API, and 15 more. Tagged areas include Maps, Geospatial, Tiles, Vector Tiles, and Satellite Imagery.


  The MapTiler catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MapTiler''s developer surface includes authentication, documentation, GitHub presence, engineering blog, pricing, code examples, and 22 more developer resources.'
plans:
- name: MapTiler Plans Pricing
  plan_count: 4
  slug: maptiler-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 4
  name: MapTiler Rate Limits
  slug: maptiler-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: MapTiler — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: maptiler-jsonschema-spectral-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    base: 42.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.65
  coverage:
    artifact_dirs: 27
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 23.5
    contract_quality: 70.9
    developer_ergonomics: 29.5
    discoverability: 55.4
    operational_transparency: 40.5
  previous_composite: 44.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/maptiler/maptiler-2026-06-20T184936.png
security:
- kind: authentication
  name: MapTiler Authentication
  slug: maptiler-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: MapTiler Domain Security
  slug: maptiler-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MapTiler Vulnerability Disclosure
  slug: maptiler-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: MapTiler Trust Center
  slug: maptiler-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: maptiler
tags:
- Maps
- Geospatial
- Tiles
- Vector Tiles
- Satellite Imagery
- Geocoding
- Reverse Geocoding
- Static Maps
- Elevation
- Geolocation
- Coordinate Transformation
- GIS
- Mapping Platform
website: https://www.maptiler.com/
---
