---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Azure Maps Agentic Access
  operation_count: 69
  slug: microsoft-azure-maps-agentic-access
  summary_line: 69 operations · 17 acting
api_count: 9
apis:
- description: Performs spatial computations such as distance, closest point, point in polygon, geofence evaluation, and great circle distance. Enables location analytics and spatial reasoning workloads.
  name: Azure Maps Spatial API
  slug: azure-maps-spatial-api
- description: Returns elevation data in meters above sea level for points, polylines, and bounding boxes. Useful for terrain analysis, topographic visualization, and elevation profile calculations along a route.
  name: Azure Maps Elevation API
  slug: azure-maps-elevation-api
- description: Indoor maps service for creating, managing, and rendering custom indoor maps. Supports drawing package conversion, dataset and tileset management, feature state, and wayfinding for indoor environments
  name: Azure Maps Creator API
  slug: azure-maps-creator-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Search API from Azure Maps — 2 operation(s) for search.
  name: Azure Maps Search API
  phrasing_intents:
  - id: Search_GetPolygon
    intent: Get the polygon outline of a place
    question: Can I get the boundary outline of a city or country as a polygon?
  phrasing_ops: 1
  slug: microsoft-azure-maps-search-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Geocode API from Azure Maps — 1 operation(s) for geocode.
  name: Azure Maps Geocode API
  phrasing_intents:
  - id: Search_GetGeocoding
    intent: Geocode an address to coordinates
    question: How do I turn a street address into latitude and longitude?
  phrasing_ops: 1
  slug: microsoft-azure-maps-geocode-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Geocode:autocomplete API from Azure Maps — 1 operation(s) for geocode:autocomplete.
  name: Azure Maps Geocode:autocomplete API
  phrasing_intents:
  - id: Search_GetGeocodeAutocomplete
    intent: Autocomplete a place name
    question: How do I suggest full place names as a user types a partial address?
  phrasing_ops: 1
  slug: microsoft-azure-maps-geocode-autocomplete-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Geocode:batch API from Azure Maps — 1 operation(s) for geocode:batch.
  name: Azure Maps Geocode:batch API
  phrasing_intents:
  - id: Search_GetGeocodingBatch
    intent: Geocode a batch of addresses
    question: How do I geocode a list of addresses in one request?
  phrasing_ops: 1
  slug: microsoft-azure-maps-geocode-batch-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Geolocation API from Azure Maps — 1 operation(s) for geolocation.
  name: Azure Maps Geolocation API
  phrasing_intents:
  - id: Geolocation_GetIPToLocation
    intent: Get ISO country code for an IP address
    question: Which country is an incoming IP address from?
  phrasing_ops: 1
  slug: microsoft-azure-maps-geolocation-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Map API from Azure Maps — 9 operation(s) for map.
  name: Azure Maps Map API
  phrasing_intents:
  - id: Render_GetMapAttribution
    intent: Get map copyright attribution for a tileset
    question: How do I get the copyright attribution text for a tileset at a given zoom and bounds?
  - id: Render_GetCopyrightFromBoundingBox
    intent: Get map copyright for a bounding box
    question: What map copyright applies to a given bounding box?
  - id: Render_GetCopyrightCaption
    intent: Get a caption to display on a map tile
    question: How do I get the text to display as a caption on a map tile?
  - id: Render_GetCopyrightForTile
    intent: Get map copyright for a tile
    question: How do I get the copyright for a single map tile at a zoom level and tile coordinates?
  - id: Render_GetCopyrightForWorld
    intent: Get world-level map copyright
    question: What is the default copyright for the whole world?
  - id: Render_GetMapStateTile
    intent: Get a state tile for indoor maps
    question: How do I fetch state tiles for indoor maps in vector format?
  - id: Render_GetMapStaticImage
    intent: Render a static map image
    question: How do I render a static map image of an area for a report or email?
  - id: Render_GetMapTile
    intent: Request map tiles in vector or raster format
    question: How do I request a map tile in vector format for my map control?
  phrasing_ops: 9
  slug: microsoft-azure-maps-map-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The ReverseGeocode API from Azure Maps — 1 operation(s) for reversegeocode.
  name: Azure Maps Reverse Geocode API
  phrasing_intents:
  - id: Search_GetReverseGeocoding
    intent: Get an address from a coordinate
    question: How do I turn GPS coordinates into a street address?
  phrasing_ops: 1
  slug: microsoft-azure-maps-reversegeocode-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The ReverseGeocode:batch API from Azure Maps — 1 operation(s) for reversegeocode:batch.
  name: Azure Maps Reverse Geocode:batch API
  phrasing_intents:
  - id: Search_GetReverseGeocodingBatch
    intent: Reverse geocode a batch of locations
    question: How do I turn a batch of coordinates into addresses in one request?
  phrasing_ops: 1
  slug: microsoft-azure-maps-reversegeocode-batch-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Route API from Azure Maps — 10 operation(s) for route.
  name: Azure Maps Route API
  phrasing_intents:
  - id: Route_PostRouteDirections
    intent: Get directions between two points
    question: How do I get the fastest driving route between two points?
  - id: Route_PostRouteDirectionsBatch
    intent: Send a batch of route direction queries
    question: Can I send up to 100 route direction requests in one call?
  - id: Route_PostRouteMatrix
    intent: Calculate a route matrix
    question: How do I get travel times from a set of origins to a set of destinations?
  - id: Route_PostRouteMatrixAsync
    intent: Calculate a route matrix asynchronously
    question: Can I calculate a large route matrix and fetch the results later?
  - id: Route_GetRouteOperationsStatus
    intent: Check the status of an async route operation
    question: Has my long-running route calculation finished?
  - id: Route_GetRouteOperationsResult
    intent: Get the result of an async route operation
    question: Where do I get the result of a completed async route calculation?
  - id: Route_PostRouteRange
    intent: Create an isochrone polygon
    question: How do I draw the area reachable from a point within a time budget?
  - id: Route_PostRouteRangeBatch
    intent: Create isochrone polygons in bulk
    question: Can I generate several isochrone polygons in one request?
  phrasing_ops: 10
  slug: microsoft-azure-maps-route-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Timezone API from Azure Maps — 6 operation(s) for timezone.
  name: Azure Maps Timezone API
  phrasing_intents:
  - id: Timezone_GetTimezoneByCoordinates
    intent: Get the time zone for a location
    question: What time zone is a given latitude and longitude in, including DST?
  - id: Timezone_GetTimezoneByID
    intent: Get the time zone for an IANA ID
    question: What does a particular IANA time zone ID report for the current time?
  - id: Timezone_GetTimezoneEnumIANA
    intent: List all IANA time zone IDs
    question: Which IANA time zone IDs are available?
  - id: Timezone_GetTimezoneEnumWindows
    intent: List all Windows time zone IDs
    question: What Windows time zone IDs exist?
  - id: Timezone_GetTimezoneIANAVersion
    intent: Get the current IANA time zone version
    question: Which IANA time zone version is the service on?
  - id: Timezone_GetTimezoneWindowsToIANA
    intent: Find the IANA ID for a Windows time zone
    question: Which IANA time zone ID corresponds to a given Windows time zone?
  phrasing_ops: 6
  slug: microsoft-azure-maps-timezone-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Traffic API from Azure Maps — 1 operation(s) for traffic.
  name: Azure Maps Traffic API
  phrasing_intents:
  - id: Traffic_GetTrafficIncident
    intent: Get traffic incidents in a bounding box
    question: Are there traffic incidents like accidents or construction in a given area?
  phrasing_ops: 1
  slug: microsoft-azure-maps-traffic-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Weather API from Azure Maps — 18 operation(s) for weather.
  name: Azure Maps Weather API
  phrasing_intents:
  - id: Weather_GetCurrentAirQuality
    intent: Get current air quality at a location
    question: What are the current air pollution levels and AQI for a city today?
  - id: Weather_GetAirQualityDailyForecasts
    intent: Get daily air quality forecasts
    question: How polluted will it be each day over the next week?
  - id: Weather_GetAirQualityHourlyForecasts
    intent: Get hourly air quality forecasts
    question: How bad will the air quality be hour by hour over the next 24 hours?
  - id: Weather_GetCurrentConditions
    intent: Get current weather conditions
    question: What is the current temperature, wind and UV index at a location?
  - id: Weather_GetDailyForecast
    intent: Get a daily weather forecast
    question: What will the temperature and wind be each day over the next 10 days?
  - id: Weather_GetHourlyForecast
    intent: Get an hourly weather forecast
    question: How does the temperature and wind change hour by hour over the next 24 hours?
  - id: Weather_GetMinuteForecast
    intent: Get a minute-by-minute precipitation forecast
    question: What is the precipitation intensity minute by minute over the next two hours?
  - id: Weather_GetQuarterDayForecast
    intent: Get a quarter-day weather forecast
    question: What is the weather like in the morning, afternoon, evening and overnight for the next 15 days?
  phrasing_ops: 18
  slug: microsoft-azure-maps-weather-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Accounts API from Azure Maps — 6 operation(s) for accounts.
  name: Azure Maps Accounts API
  phrasing_intents:
  - id: Accounts_CreateOrUpdate
    intent: Create or update an Azure Maps account
    question: How do I create an Azure Maps account with a managed identity?
  - id: Accounts_Update
    intent: Update an Azure Maps account
    question: Can I change the tags on an existing Azure Maps account?
  - id: Accounts_Delete
    intent: Delete an Azure Maps account
    question: How do I delete an Azure Maps account?
  - id: Accounts_Get
    intent: Get an Azure Maps account
    question: How do I look up the details of an Azure Maps account?
  - id: Accounts_ListByResourceGroup
    intent: List Maps accounts in a resource group
    question: Which Azure Maps accounts exist in my resource group?
  - id: Accounts_ListBySubscription
    intent: List Maps accounts in a subscription
    question: What Azure Maps accounts do I have across my subscription?
  - id: Accounts_ListSas
    intent: Create a shared access signature for a Maps account
    question: How do I generate a shared access signature for an Azure Maps account?
  - id: Accounts_ListKeys
    intent: Get the keys for a Maps account
    question: How do I get the primary and secondary keys for an Azure Maps account?
  phrasing_ops: 9
  slug: microsoft-azure-maps-accounts-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Creators API from Azure Maps — 2 operation(s) for creators.
  name: Azure Maps Creators API
  phrasing_intents:
  - id: Creators_ListByAccount
    intent: List Creator instances in a Maps account
    question: Which Creator instances exist in my Azure Maps account?
  - id: Creators_CreateOrUpdate
    intent: Create or replace a Maps Creator
    question: How do I create a new Creator instance to manage custom map data?
  - id: Creators_Update
    intent: Update a Maps Creator's tags
    question: Can I change the tags on an existing Creator instance?
  - id: Creators_Delete
    intent: Delete a Maps Creator
    question: Can I delete a Creator instance I no longer use?
  - id: Creators_Get
    intent: Get a Maps Creator instance
    question: What are the details of one Creator instance in my Maps account?
  phrasing_ops: 5
  slug: microsoft-azure-maps-creators-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Maps — 2 operation(s) for operations.
  name: Azure Maps Operations API
  phrasing_intents:
  - id: Maps_ListOperations
    intent: List Azure Maps provider operations
    question: Which operations does the Azure Maps resource provider support?
  - id: Maps_ListSubscriptionOperations
    intent: List Maps operations for my subscription
    question: Which Maps operations can I use in my subscription?
  phrasing_ops: 2
  slug: microsoft-azure-maps-operations-api
artifact_total: 72
collections:
- collection_type: open
  name: Azure Maps Search REST Geocoding API
  slug: open-microsoft-azure-maps-geocoding-api
- collection_type: open
  name: Azure Maps REST Geocoding Search API
  slug: open-microsoft-azure-maps-search-api
- collection_type: open
  name: Azure Maps Search REST API
  slug: open-microsoft-azure-maps
common:
- group: other
  href: https://artifacts.apis.io/microsoft-azure-maps/capabilities/microsoft-azure-maps-capability-edges.yml
  title: Azure Maps Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-maps-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-maps/json-ld/microsoft-azure-maps-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-maps-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-maps/components/microsoft-azure-maps-components.yml
  title: ''
  type: Components
  url: components/microsoft-azure-maps-components.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-maps/changelog/microsoft-azure-maps-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-azure-maps-changelog.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-maps/llms/microsoft-azure-maps-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-maps-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-maps/well-known/microsoft-azure-maps-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-maps-www-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-maps/well-known/microsoft-azure-maps-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-maps-well-known.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-maps/rules/microsoft-azure-maps-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-maps-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-maps/vocabulary/microsoft-azure-maps-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-maps-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-maps/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-maps/data-model/microsoft-azure-maps-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-maps-data-model.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-maps/conventions/microsoft-azure-maps-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-maps-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-maps/lifecycle/microsoft-azure-maps-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-maps-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-maps/errors/microsoft-azure-maps-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-maps-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-maps/conformance/microsoft-azure-maps-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-maps-conformance.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-maps/hosts/microsoft-azure-maps-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-maps-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-maps/vendors/microsoft-azure-maps-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-maps-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-maps/packages/microsoft-azure-maps-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-maps-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/azure-maps/overview
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-maps/plans/microsoft-azure-maps-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-maps-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-maps/rate-limits/microsoft-azure-maps-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-maps-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-maps/finops/microsoft-azure-maps-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-maps-finops.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-maps/agentic-access/microsoft-azure-maps-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-maps-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-maps/security/microsoft-azure-maps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-maps-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-maps/authentication/microsoft-azure-maps-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-maps-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-maps/scopes/microsoft-azure-maps-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-maps-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/azure-maps/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/azure-maps/quick-demo-map-app
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/azure/azure-maps/azure-maps-authentication
- group: build
  title: ''
  type: SDKs
  url: https://learn.microsoft.com/en-us/azure/azure-maps/about-azure-maps
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/azure-maps/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/options/
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://learn.microsoft.com/en-us/azure/azure-maps/release-notes-map-control
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azure.microsoft.com/en-us/support/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/azure-maps
- group: start
  title: ''
  type: Login
  url: https://portal.azure.com
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free
- group: agent
  title: ''
  type: LlmsText
  url: https://portal.azure.com/llms.txt
created: '2026-03-13'
description: Azure Maps provides geospatial APIs for maps, routing, geocoding, traffic, weather, and spatial analysis. The service offers a comprehensive suite of REST APIs to embed location intelligence into applications spanning mobile, web, and IoT scenarios across multiple transport modes.
finops:
- has_sources: true
  method: derived
  name: Azure Maps Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-azure-maps-finops
  template: true
image: https://azure.microsoft.com/svghandler/azure-maps/
json_schemas:
- name: AccountSasParameters
  property_count: 6
  slug: microsoft-azure-maps-account-sas-parameters
- name: AutocompleteResponse
  property_count: 3
  slug: microsoft-azure-maps-autocomplete-response
- name: Boundary
  property_count: 3
  slug: microsoft-azure-maps-boundary
- name: CopyrightCaption
  property_count: 2
  slug: microsoft-azure-maps-copyright-caption
- name: Copyright
  property_count: 3
  slug: microsoft-azure-maps-copyright
- name: CreatorList
  property_count: 2
  slug: microsoft-azure-maps-creator-list
- name: Creator
  property_count: 4
  slug: microsoft-azure-maps-creator
- name: CreatorUpdateParameters
  property_count: 2
  slug: microsoft-azure-maps-creator-update-parameters
- name: DailyAirQualityForecastResult
  property_count: 2
  slug: microsoft-azure-maps-daily-air-quality-forecast-result
- name: DailyHistoricalActualsResult
  property_count: 2
  slug: microsoft-azure-maps-daily-historical-actuals-result
- name: DailyHistoricalRecordsResult
  property_count: 2
  slug: microsoft-azure-maps-daily-historical-records-result
- name: DirectionsRequest
  property_count: 12
  slug: microsoft-azure-maps-directions-request
- name: GeocodingBatchRequestBody
  property_count: 1
  slug: microsoft-azure-maps-geocoding-batch-request-body
- name: GeocodingBatchResponse
  property_count: 3
  slug: microsoft-azure-maps-geocoding-batch-response
- name: GeocodingResponse
  property_count: 3
  slug: microsoft-azure-maps-geocoding-response
- name: IanaId
  property_count: 4
  slug: microsoft-azure-maps-iana-id
- name: IpAddressToLocationResult
  property_count: 2
  slug: microsoft-azure-maps-ip-address-to-location-result
- name: MapAttribution
  property_count: 1
  slug: microsoft-azure-maps-map-attribution
- name: MapTileset
  property_count: 15
  slug: microsoft-azure-maps-map-tileset
- name: MapsAccountKeys
  property_count: 4
  slug: microsoft-azure-maps-maps-account-keys
- name: MapsAccount
  property_count: 7
  slug: microsoft-azure-maps-maps-account
- name: MapsAccountUpdateParameters
  property_count: 5
  slug: microsoft-azure-maps-maps-account-update-parameters
- name: MapsAccounts
  property_count: 2
  slug: microsoft-azure-maps-maps-accounts
- name: MapsKeySpecification
  property_count: 1
  slug: microsoft-azure-maps-maps-key-specification
- name: MapsOperations
  property_count: 2
  slug: microsoft-azure-maps-maps-operations
- name: MinuteForecastResult
  property_count: 3
  slug: microsoft-azure-maps-minute-forecast-result
- name: ReverseGeocodingBatchRequestBody
  property_count: 1
  slug: microsoft-azure-maps-reverse-geocoding-batch-request-body
- name: RouteMatrixAsyncRequest
  property_count: 9
  slug: microsoft-azure-maps-route-matrix-async-request
- name: RouteMatrixRequest
  property_count: 9
  slug: microsoft-azure-maps-route-matrix-request
- name: RouteOperation
  property_count: 7
  slug: microsoft-azure-maps-route-operation
- name: RouteRangeRequest
  property_count: 3
  slug: microsoft-azure-maps-route-range-request
- name: SnapToRoadsRequest
  property_count: 5
  slug: microsoft-azure-maps-snap-to-roads-request
- name: StormForecastResult
  property_count: 2
  slug: microsoft-azure-maps-storm-forecast-result
- name: StormLocationsResult
  property_count: 2
  slug: microsoft-azure-maps-storm-locations-result
- name: TimezoneIanaVersionResult
  property_count: 1
  slug: microsoft-azure-maps-timezone-iana-version-result
- name: TimezoneResult
  property_count: 3
  slug: microsoft-azure-maps-timezone-result
- name: TimezoneWindows
  property_count: 3
  slug: microsoft-azure-maps-timezone-windows
- name: TrafficIncidentResponse
  property_count: 2
  slug: microsoft-azure-maps-traffic-incident-response
jsonld:
- class_count: 120
  name: Microsoft Azure Maps Context
  property_count: 173
  slug: microsoft-azure-maps-context
layout: provider
modified: '2026-05-19'
name: Azure Maps
nav: Providers
network: true
overview: 'Azure Maps publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Search API, Geocode API, Geocode:autocomplete API, and 15 more. Tagged areas include Geocoding, Geospatial, Location, Maps, and Mobility.


  The Azure Maps catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Maps'' developer surface includes changelog, authentication, developer portal, documentation, getting-started guide, pricing, support, and 37 more developer resources.'
plans:
- name: Azure Maps Plans Pricing
  plan_count: 1
  slug: microsoft-azure-maps-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Azure Maps Rate Limits
  slug: microsoft-azure-maps-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Azure Maps API Rules
  rule_count: 61
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 9
  slug: microsoft-azure-maps-rules
scopes:
- name: Azure Maps Scopes
  scope_count: 2
  slug: microsoft-azure-maps-scopes
  summary_line: 2 scopes · implicit
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.05
  coverage:
    artifact_dirs: 40
    catalog_earned: 76.8
    catalog_earned_first_party: 8.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 57.2
    developer_ergonomics: 65.7
    discoverability: 89.3
    operational_transparency: 50.0
  previous_composite: 59.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 20.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-azure-maps/microsoft-azure-maps-2026-06-20T185424.png
security:
- kind: authentication
  name: Azure Maps Authentication
  slug: microsoft-azure-maps-authentication
  summary_line: apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: Azure Maps Domain Security
  slug: microsoft-azure-maps-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: check-weather-at-a-location
  slug: microsoft-azure-maps-check-weather-at-a-location
  url: https://artifacts.apis.io/microsoft-azure-maps/skills/microsoft-azure-maps-check-weather-at-a-location.md
- name: geocode-an-address
  slug: microsoft-azure-maps-geocode-an-address
  url: https://artifacts.apis.io/microsoft-azure-maps/skills/microsoft-azure-maps-geocode-an-address.md
- name: plan-a-route
  slug: microsoft-azure-maps-plan-a-route
  url: https://artifacts.apis.io/microsoft-azure-maps/skills/microsoft-azure-maps-plan-a-route.md
- name: render-a-static-map
  slug: microsoft-azure-maps-render-a-static-map
  url: https://artifacts.apis.io/microsoft-azure-maps/skills/microsoft-azure-maps-render-a-static-map.md
slug: microsoft-azure-maps
tags:
- Geocoding
- Geospatial
- Location
- Maps
- Mobility
- Routing
- Traffic
- Weather
website: https://azure.microsoft.com/en-us/products/azure-maps
---
