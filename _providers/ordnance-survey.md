---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    openapi_examples: partial
    operation_distinctiveness: mostly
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Ordnance Survey Agentic Access
  operation_count: 62
  slug: ordnance-survey-agentic-access
  summary_line: 62 operations · 1 acting
api_count: 10
apis:
- description: 'Matched and cleansed supplied address strings against OS authoritative addressing data, returning a matched AddressBase record and confidence score. WITHDRAWN: end of life 31 March 2026, announced 24 '
  name: OS Match & Cleanse API (withdrawn)
  slug: os-match-and-cleanse-api
- description: OAuth 2.0 client credentials token service issuing time-limited access tokens for OS Data Hub APIs, so project API keys need not be embedded in browser code. The token URL is https://api.os.uk/oauth2/
  name: OS OAuth 2 API
  slug: os-oauth2-api
- baseURL: https://api.os.uk/search/places/v1
  baseurl_source: contract
  description: Find all addresses inside a bounding box.
  name: Ordnance Survey Bounding box API
  phrasing_intents:
  - id: getBbox
    intent: Find addresses inside a bounding box
    question: How do I find every address inside a rectangle on the map?
  phrasing_ops: 1
  slug: ordnance-survey-bounding-box-api
- baseURL: https://api.os.uk/features/ngd/ofa/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Retrieve information about collections
  name: Ordnance Survey Collections API
  phrasing_intents:
  - id: getAllCollections
    intent: List NGD feature collections
    question: Which feature collections are available in OS Next Generation Data?
  - id: getCollectionById
    intent: Get an NGD feature collection
    question: What is the description and extent of a particular NGD feature collection?
  - id: getSchema
    intent: Get the schema of an NGD collection
    question: What fields does each feature in an NGD collection have?
  - id: getCollectionQueryables
    intent: List queryable attributes of an NGD collection
    question: Which attributes of an NGD feature collection can I filter on?
  phrasing_ops: 4
  slug: ordnance-survey-collections-api
- baseURL: https://api.os.uk/maps/vector/ngd/ota/v1
  baseurl_source: contract
  conformant_ops: 2
  description: The Data Collections API from Ordnance Survey — 2 operation(s) for data collections.
  name: Ordnance Survey Data Collections API
  phrasing_intents:
  - id: getCollectionsList
    intent: List geospatial data collections
    question: Which geospatial data collections does this service offer?
  - id: getCollection
    intent: Describe a geospatial data collection
    question: What does a particular collection contain?
  phrasing_ops: 2
  slug: ordnance-survey-data-collections-api
- baseURL: https://api.os.uk/downloads/v1
  baseurl_source: contract
  description: Operations providing access to data packages. To access data packages you must supply a valid API key or OAuth 2 access token.
  name: Ordnance Survey Data Packages API
  phrasing_intents:
  - id: getDataPackages
    intent: List data packages available to me
    question: Which OS data packages can I download?
  - id: getDataPackagesByDataPackageId
    intent: Get a data package
    question: How do I look up one data package by its id?
  - id: getDataPackagesByDataPackageIdVersions
    intent: List versions of a data package
    question: Which versions exist for a data package?
  - id: getDataPackagesByDataPackageIdVersionsByVersionId
    intent: Get one version of a data package
    question: Where can I download a specific version of a data package?
  - id: getDataPackagesByDataPackageIdVersionsByVersionIdDownloads
    intent: Download a file from a data package version
    question: How do I download a specific file from a data package version?
  phrasing_ops: 5
  slug: ordnance-survey-data-packages-api
- baseURL: https://api.os.uk/features/ngd/ofa/v1
  baseurl_source: declared
  description: Retrieve features
  name: Ordnance Survey Features API
  phrasing_intents:
  - id: getItems
    intent: List features in a feature collection
    question: Can I get all the features in a feature collection?
  - id: getItemById
    intent: Get one feature from a collection
    question: Can I fetch a single feature by its ID?
  phrasing_ops: 2
  slug: ordnance-survey-features-api
- baseURL: https://api.os.uk/search/places/v1
  baseurl_source: contract
  description: A free string text search of OS Names, intended to be an ambiguous/fuzzy search.
  name: Ordnance Survey Find API
  phrasing_intents:
  - id: getFind
    intent: Find addresses by free text
    question: How do I find a UK address by typing its name?
  phrasing_ops: 1
  slug: ordnance-survey-find-api
- baseURL: https://api.os.uk/features/ngd/ofa/v1
  baseurl_source: declared
  conformant_ops: 2
  description: Ordnance Survey NGD API – Features
  name: Ordnance Survey Landing Page API
  phrasing_intents:
  - id: getLandingPageResponse
    intent: Open the Features landing page
    question: Where is the Features landing page for the New Geographies Data API?
  - id: getConformanceResponse
    intent: Open the Features conformance page
    question: Where is the Features conformance document?
  phrasing_ops: 2
  slug: ordnance-survey-landing-page-api
- baseURL: https://api.os.uk/search/places/v1
  baseurl_source: contract
  description: Find the features closest to a given point.
  name: Ordnance Survey Nearest API
  phrasing_intents:
  - id: getNearest
    intent: Find the nearest address to a point
    question: What is the closest address to a given coordinate?
  phrasing_ops: 1
  slug: ordnance-survey-nearest-api
- baseURL: https://api.os.uk/downloads/v1
  baseurl_source: contract
  conformant_ops: 1
  description: Operations providing access to OpenData products.
  name: Ordnance Survey Open Data API
  phrasing_intents:
  - id: getProducts
    intent: List OpenData products available to download
    question: Which OpenData products can I download from Ordnance Survey?
  - id: getProductsByProductId
    intent: Get details of one OpenData product
    question: What are the details of a specific OpenData product?
  - id: getProductsByProductIdDownloads
    intent: List downloads for an OpenData product
    question: Where can I download files for a specific OpenData product?
  - id: getProductsByProductIdImagesByIndex
    intent: Get a thumbnail image of an OpenData product
    question: Can I get a thumbnail image of an OpenData product?
  phrasing_ops: 4
  slug: ordnance-survey-opendata-api
- baseURL: https://api.os.uk/search/links/v1
  baseurl_source: contract
  description: Operations available to customers using the OpenData plan
  name: Ordnance Survey OS OpenData Users API
  phrasing_intents:
  - id: getFeatureTypesByFeatureTypeById
    intent: Look up a linked identifier by feature type
    question: How do I find the linked identifier for a feature when I know its feature type?
  - id: getIdentifierTypesByIdentifierTypeById
    intent: Look up a feature by known identifier type
    question: How do I find the linked identifiers for a feature when I already know the identifier type?
  - id: getIdentifiersById
    intent: Look up all linked identifiers for an ID
    question: How do I find every linked identifier for a given feature ID?
  - id: getProductVersionInfoByCorrelationMethod
    intent: Get version info for a correlation method
    question: What is the current version of the identifier relationships for a correlation method?
  phrasing_ops: 4
  slug: ordnance-survey-os-opendata-users-api
- baseURL: https://api.os.uk/search/places/v1
  baseurl_source: contract
  description: Find all addresses in a polygon or multi-polygon object.
  name: Ordnance Survey Polygon API
  phrasing_intents:
  - id: postPolygon
    intent: Find addresses inside a polygon
    question: Which addresses fall within a drawn polygon on the map?
  phrasing_ops: 1
  slug: ordnance-survey-polygon-api
- baseURL: https://api.os.uk/search/places/v1
  baseurl_source: contract
  description: Find all addresses that intersect a given circle.
  name: Ordnance Survey Radius API
  phrasing_intents:
  - id: getRadius
    intent: Find addresses within a radius of a point
    question: Which addresses fall within a 100-metre circle of a coordinate?
  phrasing_ops: 1
  slug: ordnance-survey-radius-api
- baseURL: https://api.os.uk/positioning/osnet/v1
  baseurl_source: contract
  description: The Rinex API from Ordnance Survey — 5 operation(s) for rinex.
  name: Ordnance Survey Rinex API
  phrasing_intents:
  - id: GetStationData
    intent: Get RINEX files for a station
    question: Can I download the RINEX v3 files for a specific Ordnance Survey station?
  - id: GetRinexDataYears
    intent: List years with RINEX data
    question: Which years have RINEX data available?
  - id: GetRinexDataDays
    intent: List days with RINEX data for a year
    question: Which days in a given year have RINEX data?
  - id: GetRinexDataFiles
    intent: List RINEX files for a day
    question: What RINEX files are available for a specific day of the year?
  - id: GetRinexFile
    intent: Download a RINEX file
    question: Can I download a specific RINEX v3 file for a day?
  phrasing_ops: 5
  slug: ordnance-survey-rinex-api
- baseURL: https://api.os.uk/maps/vector/v1
  baseurl_source: contract
  description: Service Metadata for OS Vector Tiles API
  name: Ordnance Survey Service Metadata API
  phrasing_intents:
  - id: getServiceMetadata
    intent: Get service metadata for OS Vector Tiles
    question: What does the OS Vector Tiles service support?
  phrasing_ops: 1
  slug: ordnance-survey-service-metadata-api
- baseURL: https://api.os.uk/positioning/osnet/v1
  baseurl_source: contract
  description: The Stations API from Ordnance Survey — 5 operation(s) for stations.
  name: Ordnance Survey Stations API
  phrasing_intents:
  - id: GetStations
    intent: List OS Net GPS stations
    question: Which Ordnance Survey GPS stations are currently active?
  - id: GetNetworkHealth
    intent: Get OS Net network health for a day
    question: How healthy is the OS Net network on a given day?
  - id: GetStation
    intent: Get info for one OS Net station
    question: What is the status of a specific OS Net station?
  - id: GetStationHealth
    intent: Get health of one OS Net station
    question: Is a particular OS Net station healthy?
  - id: GetStationLogs
    intent: Get logs for an OS Net station
    question: Where can I read the logs for an OS Net station?
  phrasing_ops: 5
  slug: ordnance-survey-stations-api
- baseURL: https://api.os.uk/maps/vector/ngd/ota/v1
  baseurl_source: contract
  conformant_ops: 1
  description: The Styles API from Ordnance Survey — 5 operation(s) for styles.
  name: Ordnance Survey Styles API
  phrasing_intents:
  - id: getStylesList
    intent: List the styles available for a collection
    question: Which map styles can I use with a given OS OpenData collection?
  - id: getStyleRoot
    intent: Get a style's root properties
    question: What layers and tile sources does a style use?
  - id: getStyleResources
    intent: Download a style's fonts or sprites
    question: How do I download the fonts or sprites used by a style?
  - id: discoverStyles
    intent: Find styles compatible with a spatial reference system
    question: Which styles work with a given SRS?
  - id: discoverOverlayStyles
    intent: Find styles for a data overlay
    question: What stylesheets can I use for a data overlay layer?
  phrasing_ops: 5
  slug: ordnance-survey-styles-api
- baseURL: https://api.os.uk/maps/raster/v1
  baseurl_source: contract
  description: Access and download data for a specific tile
  name: Ordnance Survey Tile Request API
  phrasing_intents:
  - id: getWMTSTileData
    intent: Download a WMTS tile by matrix and row
    question: How do I download a single tile from a WMTS layer by matrix set, matrix and row?
  - id: getZXYTileData
    intent: Download a PNG tile from a ZXY tile layer
    question: How do I download a PNG tile from a ZXY tile layer?
  - id: getTileData
    intent: Download a Vector Tile Service tile
    question: How do I download a vector tile from the Vector Tile Service?
  - id: getOverlayTileData
    intent: Download a tile from a data overlay layer
    question: Can I download a single point-of-interest tile from a named overlay layer?
  phrasing_ops: 4
  slug: ordnance-survey-tile-request-api
- baseURL: https://api.os.uk/maps/vector/ngd/ota/v1
  baseurl_source: contract
  conformant_ops: 2
  description: The Tiling Schemes API from Ordnance Survey — 2 operation(s) for tiling schemes.
  name: Ordnance Survey Tiling Schemes API
  phrasing_intents:
  - id: getTileMatrixSetsList
    intent: List available tiling schemes
    question: Which tile matrix sets can I request tiles for?
  - id: getTileMatrixSet
    intent: Get a tiling scheme definition
    question: How do I read the definition of one tile matrix set?
  phrasing_ops: 2
  slug: ordnance-survey-tiling-schemes-api
- baseURL: https://api.os.uk/search/places/v1
  baseurl_source: contract
  description: A search that takes a UPRN as the search parameter.
  name: Ordnance Survey UPRN API
  phrasing_intents:
  - id: getUPRN
    intent: Look up an address by UPRN
    question: Can I find the address for a UPRN?
  phrasing_ops: 1
  slug: ordnance-survey-uprn-api
- baseURL: https://api.os.uk/maps/vector/ngd/ota/v1
  baseurl_source: contract
  description: The Vector Tiles API from Ordnance Survey — 2 operation(s) for vector tiles.
  name: Ordnance Survey Vector Tiles API
  phrasing_intents:
  - id: .collection.vector.getTile
    intent: Get a vector tile by matrix set
    question: How do I fetch a vector tile from an OS collection using its tile matrix set?
  - id: 3857.collection.vector.getTile
    intent: Get a Web Mercator vector tile
    question: How do I fetch a Web Mercator (EPSG:3857) vector tile by row and column?
  phrasing_ops: 2
  slug: ordnance-survey-vector-tiles-api
- baseURL: https://api.os.uk/search/match/v1
  baseurl_source: declared
  description: Returns a metadata document describing the WFS service provided by the server as well as valid WFS operations and parameters.
  name: Ordnance Survey Get Capabilities API
  phrasing_intents:
  - id: GetFeature
    intent: Get current OS features
    question: How do I get current OS features for a bounding box?
  - id: GetArchiveFeature
    intent: Get archived mapping features for a year
    question: Can I pull archived mapping features for an entire year?
  phrasing_ops: 2
  slug: ordnance-survey-get-capabilities-api
- baseURL: https://api.os.uk/search/match/v1
  baseurl_source: declared
  description: A search based on a property’s postcode
  name: Ordnance Survey Post Code API
  phrasing_intents:
  - id: getPostcode
    intent: Find addresses for a postcode
    question: How do I find all the addresses in a UK postcode?
  phrasing_ops: 1
  slug: ordnance-survey-post-code-api
- baseURL: https://api.os.uk/search/match/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Tilesets API from Ordnance Survey — 2 operation(s) for tilesets.
  name: Ordnance Survey Tilesets API
  phrasing_intents:
  - id: .collection.vector.getTileSetsList
    intent: List vector tilesets in a collection
    question: Which vector tilesets are available for a collection?
  - id: .collection.vector.getTileSet
    intent: Get vector tileset metadata
    question: What metadata is available for one vector tileset?
  phrasing_ops: 2
  slug: ordnance-survey-tilesets-api
artifact_total: 57
collections:
- collection_type: postman
  name: Ordnance Survey Download API
  slug: postman-ordnance-survey-downloads
- collection_type: postman
  name: OS Features API
  slug: postman-ordnance-survey-features-wfs-openapi
- collection_type: postman
  name: OS Linked Identifiers API
  slug: postman-ordnance-survey-linked-identifiers-openapi
- collection_type: postman
  name: OS Maps API
  slug: postman-ordnance-survey-maps-openapi
- collection_type: postman
  name: OS Names API
  slug: postman-ordnance-survey-names-openapi
- collection_type: postman
  name: OS NGD API – Features
  slug: postman-ordnance-survey-ngd-features-openapi
- collection_type: postman
  name: OS NGD API - Tiles
  slug: postman-ordnance-survey-ngd-tiles-openapi
- collection_type: postman
  name: OS Net API
  slug: postman-ordnance-survey-osnet
- collection_type: postman
  name: OS Places API
  slug: postman-ordnance-survey-places-openapi
- collection_type: postman
  name: OS Vector Tiles API
  slug: postman-ordnance-survey-vector-tile-openapi
- collection_type: open
  name: OS Features API
  slug: open-ordnance-survey-features-wfs
- collection_type: open
  name: OS Linked Identifiers API
  slug: open-ordnance-survey-linked-identifiers
- collection_type: open
  name: OS Maps API
  slug: open-ordnance-survey-maps
- collection_type: open
  name: OS Names API
  slug: open-ordnance-survey-names
- collection_type: open
  name: OS NGD API – Features
  slug: open-ordnance-survey-ngd-features
- collection_type: open
  name: OS NGD API - Tiles
  slug: open-ordnance-survey-ngd-tiles
- collection_type: open
  name: OS Places API
  slug: open-ordnance-survey-places
- collection_type: open
  name: OS Vector Tiles API
  slug: open-ordnance-survey-vector-tile
common:
- group: operate
  title: ''
  type: Roadmap
  url: https://www.ordnancesurvey.co.uk/products/roadmap
- group: company
  title: ''
  type: Newsroom
  url: https://www.ordnancesurvey.co.uk/news
- group: other
  href: https://artifacts.apis.io/ordnance-survey/overlays/ordnance-survey-ngd-features-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ordnance-survey-ngd-features-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ordnance-survey/overlays/ordnance-survey-ngd-tiles-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ordnance-survey-ngd-tiles-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ordnance-survey/overlays/ordnance-survey-downloads-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ordnance-survey-downloads-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ordnance-survey/overlays/ordnance-survey-osnet-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ordnance-survey-osnet-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ordnance-survey/overlays/ordnance-survey-places-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ordnance-survey-places-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ordnance-survey/overlays/ordnance-survey-names-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ordnance-survey-names-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ordnance-survey/overlays/ordnance-survey-linked-identifiers-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ordnance-survey-linked-identifiers-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ordnance-survey/overlays/ordnance-survey-features-wfs-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ordnance-survey-features-wfs-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ordnance-survey/overlays/ordnance-survey-maps-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ordnance-survey-maps-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ordnance-survey/overlays/ordnance-survey-vector-tile-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ordnance-survey-vector-tile-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ordnance-survey/overview
- group: agent
  href: https://artifacts.apis.io/ordnance-survey/agentic-access/ordnance-survey-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ordnance-survey-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ordnance-survey/security/ordnance-survey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ordnance-survey-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ordnance-survey/authentication/ordnance-survey-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ordnance-survey-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ordnance-survey/scopes/ordnance-survey-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ordnance-survey-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.ordnancesurvey.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://osdatahub.os.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.os.uk/os-apis
- group: auth
  title: ''
  type: Authentication
  url: https://docs.os.uk/os-apis/core-concepts/authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.os.uk/os-apis/core-concepts/getting-started-with-an-api-project
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.os.uk/os-apis/core-concepts/rate-limiting-policy
- group: commercial
  title: ''
  type: Plans
  url: https://osdatahub.os.uk/plans
- group: other
  title: ''
  type: OpenData
  url: https://api.os.uk/downloads/v1/products
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OrdnanceSurvey
- group: build
  title: ''
  type: SDK
  url: https://github.com/OrdnanceSurvey/osdatahub
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.os.uk/os-apis/llms.txt
- group: build
  href: https://artifacts.apis.io/ordnance-survey/packages/ordnance-survey-packages.yml
  title: ''
  type: Packages
  url: packages/ordnance-survey-packages.yml
- group: build
  href: https://artifacts.apis.io/ordnance-survey/packages/ordnance-survey-packages.yml
  title: ''
  type: SDKs
  url: packages/ordnance-survey-packages.yml
- group: agent
  href: https://artifacts.apis.io/ordnance-survey/well-known/ordnance-survey-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ordnance-survey-well-known.yml
- group: other
  href: https://artifacts.apis.io/ordnance-survey/well-known/ordnance-survey-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/ordnance-survey-api-catalog.json
- group: other
  href: https://artifacts.apis.io/ordnance-survey/well-known/ordnance-survey-docs-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/ordnance-survey-docs-robots.txt
- group: agent
  href: https://artifacts.apis.io/ordnance-survey/mcp/ordnance-survey-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ordnance-survey-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ordnance-survey/llms/ordnance-survey-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ordnance-survey-llms.txt
- group: design
  href: https://artifacts.apis.io/ordnance-survey/conformance/ordnance-survey-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ordnance-survey-conformance.yml
- group: design
  href: https://artifacts.apis.io/ordnance-survey/errors/ordnance-survey-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ordnance-survey-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ordnance-survey/lifecycle/ordnance-survey-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ordnance-survey-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://osdatahub.os.uk/support/status
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.os.uk/os-apis/accessing-os-apis/os-match-and-cleanse-api/end-of-life-information
- group: auth
  href: https://artifacts.apis.io/ordnance-survey/security/ordnance-survey-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ordnance-survey-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.ordnancesurvey.co.uk/governance/policies/vulnerability-disclosure
- group: start
  href: https://artifacts.apis.io/ordnance-survey/sandbox/ordnance-survey-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ordnance-survey-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ordnance-survey/conventions/ordnance-survey-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ordnance-survey-conventions.yml
- group: operate
  href: https://artifacts.apis.io/ordnance-survey/changelog/ordnance-survey-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ordnance-survey-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.os.uk/os-apis/service-and-data-status/change-log
- group: design
  href: https://artifacts.apis.io/ordnance-survey/components/ordnance-survey-components.yml
  title: ''
  type: Components
  url: components/ordnance-survey-components.yml
- group: design
  href: https://artifacts.apis.io/ordnance-survey/data-model/ordnance-survey-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ordnance-survey-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ordnance-survey/rate-limits/ordnance-survey-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ordnance-survey-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ordnance-survey/plans/ordnance-survey-plans.yml
  title: ''
  type: Plans
  url: plans/ordnance-survey-plans.yml
- group: agent
  href: https://artifacts.apis.io/ordnance-survey/skills/ordnance-survey-authenticate.md
  title: ''
  type: AgentSkill
  url: skills/ordnance-survey-authenticate.md
- group: agent
  href: https://artifacts.apis.io/ordnance-survey/skills/ordnance-survey-resolve-address-to-uprn.md
  title: ''
  type: AgentSkill
  url: skills/ordnance-survey-resolve-address-to-uprn.md
- group: agent
  href: https://artifacts.apis.io/ordnance-survey/skills/ordnance-survey-join-property-identifiers.md
  title: ''
  type: AgentSkill
  url: skills/ordnance-survey-join-property-identifiers.md
- group: agent
  href: https://artifacts.apis.io/ordnance-survey/skills/ordnance-survey-query-ngd-features.md
  title: ''
  type: AgentSkill
  url: skills/ordnance-survey-query-ngd-features.md
- group: agent
  href: https://artifacts.apis.io/ordnance-survey/skills/ordnance-survey-download-opendata.md
  title: ''
  type: AgentSkill
  url: skills/ordnance-survey-download-opendata.md
- group: docs
  title: ''
  type: APIReference
  url: https://docs.os.uk/os-apis/accessing-os-apis
- group: start
  title: ''
  type: Quickstart
  url: https://docs.os.uk/os-apis/core-concepts/getting-started-with-an-api-project
- group: operate
  title: ''
  type: Support
  url: https://osdatahub.os.uk/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.os.uk/os-apis/core-concepts/faqs
- group: company
  title: ''
  type: Blog
  url: https://www.ordnancesurvey.co.uk/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://osdatahub.os.uk/plans
- group: start
  title: ''
  type: SignUp
  url: https://osdatahub.os.uk/register
- group: start
  title: ''
  type: Login
  url: https://osdatahub.os.uk/signIn
- group: commercial
  title: ''
  type: TermsOfService
  url: https://osdatahub.os.uk/legal/termsConditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ordnancesurvey.co.uk/governance/policies/privacy
- group: learn
  title: ''
  type: Tutorials
  url: https://labs.os.uk/public/os-data-hub-tutorials/
- group: other
  title: ''
  type: Accessibility
  url: https://docs.os.uk/os-apis/extra-links/accessibility
- group: commercial
  title: ''
  type: PlannedMaintenance
  url: https://docs.os.uk/os-apis/service-and-data-status/planned-maintenance
- group: commercial
  href: https://artifacts.apis.io/ordnance-survey/terms/ordnance-survey-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ordnance-survey-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ordnance-survey/privacy/ordnance-survey-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ordnance-survey-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ordnance-survey/eligibility/ordnance-survey-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ordnance-survey-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ordnance-survey/data-license/ordnance-survey-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ordnance-survey-data-license.yml
created: '2026-07-26'
description: 'Ordnance Survey is Great Britain''s national mapping agency, a government-owned company that maintains the addressing and mapping layer the UK property market runs on - the Unique Property Reference Number (UPRN), the TOID, AddressBase, and the OS National Geographic Database. The UK has no MLS; residential listings sit behind the Rightmove/Zoopla duopoly and agency CRM software, so the open layer in this market is public-sector rather than private, and OS is one half of it alongside HM Land Registry. Its API posture is unusually honest for this sector - the OS Data Hub is a self-serve developer portal with real machine-readable contracts, including OGC-conformant OpenAPI 3.0 documents served live and anonymously at api.os.uk for OS NGD API - Features and Tiles, plus published OpenAPI for the OS Downloads and OS Net APIs. The split that matters is licensing, not reachability: OS OpenData products (OS Open UPRN, OS Open TOID, Code-Point Open, OS Open Names, Boundary-Line, OS
  Open Linked Identifiers) are free and downloadable with no API key at all through the OS Downloads API, while the premium addressing and mapping products behind OS Places API, OS Features API, and the NGD collections require a paid Premium plan or Public Sector Geospatial Agreement (PSGA) membership. RESO plays no part here - the Real Estate Standards Organization standards are a US MLS construct and appear nowhere in the OS estate. Home market is the United Kingdom.'
finops:
- has_sources: true
  method: derived
  name: Ordnance Survey Finops
  primary_unit: premium feature request (up to 100 features)
  service_category: ''
  slug: ordnance-survey-finops
  template: false
layout: provider
modified: '2026-07-26'
name: Ordnance Survey
nav: Providers
network: true
overview: 'Ordnance Survey publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Bounding box API, Collections API, Data Collections API, and 22 more. Tagged areas include Real Estate, United Kingdom, Land Registry, Geospatial, and Addressing.


  The Ordnance Survey catalog on APIs.io includes 1 Spectral governance ruleset.


  Ordnance Survey''s developer surface includes authentication, documentation, getting-started guide, SDKs, sandbox, changelog, API reference, and 65 more developer resources.'
plans:
- name: Ordnance Survey Plans
  plan_count: 7
  slug: ordnance-survey-plans
random_paper: 13
rate_limits:
- limit_count: 3
  name: Ordnance Survey Rate Limits
  slug: ordnance-survey-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Ordnance Survey API Rules
  rule_count: 58
  severity_counts:
    error: 37
    hint: 0
    info: 9
    warn: 12
  slug: ordnance-survey-rules
scopes:
- name: Ordnance Survey Scopes
  scope_count: 1
  slug: ordnance-survey-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.48
      facet: regulatory
      mean: 13.3
      score: 36.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.46
  coverage:
    artifact_dirs: 41
    catalog_earned: 69.5
    catalog_earned_first_party: 24.0
    catalog_gap: 45.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 47.6
    developer_ergonomics: 63.4
    discoverability: 76.8
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 52.2
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ordnance-survey/ordnance-survey-2026-08-07T190917.png
security:
- kind: authentication
  name: Ordnance Survey Authentication
  slug: ordnance-survey-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Ordnance Survey Domain Security
  slug: ordnance-survey-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ordnance Survey Vulnerability Disclosure
  slug: ordnance-survey-vulnerability-disclosure
  summary_line: Hackerone · security.txt
skill_count: 5
skills:
- name: Authenticate against the OS Data Hub APIs
  slug: ordnance-survey-authenticate
  url: https://artifacts.apis.io/ordnance-survey/skills/ordnance-survey-authenticate.md
- name: Download OS OpenData with no API key
  slug: ordnance-survey-download-opendata
  url: https://artifacts.apis.io/ordnance-survey/skills/ordnance-survey-download-opendata.md
- name: Join UPRN, TOID and USRN with OS Linked Identifiers
  slug: ordnance-survey-join-property-identifiers
  url: https://artifacts.apis.io/ordnance-survey/skills/ordnance-survey-join-property-identifiers.md
- name: Query OS NGD features with OGC API - Features
  slug: ordnance-survey-query-ngd-features
  url: https://artifacts.apis.io/ordnance-survey/skills/ordnance-survey-query-ngd-features.md
- name: Resolve a UK address to a UPRN with OS Places
  slug: ordnance-survey-resolve-address-to-uprn
  url: https://artifacts.apis.io/ordnance-survey/skills/ordnance-survey-resolve-address-to-uprn.md
slug: ordnance-survey
tags:
- Real Estate
- United Kingdom
- Land Registry
- Geospatial
- Addressing
- Open Data
- Property Data
- PropTech
- Government
- Mapping
- OGC
- UPRN
- National Mapping
- GNSS
- Vector Tiles
website: https://www.ordnancesurvey.co.uk/
---
