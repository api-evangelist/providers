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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 36.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Amazon Location Service Agentic Access
  operation_count: 64
  slug: amazon-location-service-agentic-access
  summary_line: 64 operations · 33 acting
api_count: 9
apis:
- baseURL: https://geo.amazonaws.com
  baseurl_source: declared
  description: Map resource management
  name: Amazon Location Service Maps API
  phrasing_intents:
  - id: CreateMap
    intent: Create a map resource (legacy)
    question: How do I create a map resource with the older Maps API?
  - id: DescribeMap
    intent: Describe a map resource (legacy)
    question: What configuration does an existing map resource have?
  - id: UpdateMap
    intent: Update a map resource (legacy)
    question: How do I change the description of an existing map resource?
  - id: DeleteMap
    intent: Delete a map resource (legacy)
    question: How do I delete a map resource with the older Maps API?
  - id: ListMaps
    intent: List map resources (legacy)
    question: Which map resources exist in my account with the older Maps API?
  - id: BatchUpdateDevicePosition
    intent: Upload device positions to a tracker
    question: How do I upload the latest positions of several devices to a tracker?
  - id: SearchPlaceIndexForText
    intent: Search a place index by text (legacy)
    question: How do I geocode an address with the older Places API?
  - id: CreateTracker
    intent: Create a tracker resource
    question: How do I create a tracker to track device locations?
  phrasing_ops: 9
  slug: amazon-location-service-maps-api
- baseURL: https://geo.amazonaws.com
  baseurl_source: declared
  description: The Location Service Geofencing API from Amazon Location Service — 3 operation(s) for location service geofencing.
  name: Amazon Location Service Location Service Geofencing API
  phrasing_intents:
  - id: CreateGeofenceCollection
    intent: Create a geofence collection
    question: How do I create a geofence collection to store geofences?
  - id: DescribeGeofenceCollection
    intent: Get a geofence collection's details
    question: What are the details of a geofence collection?
  - id: UpdateGeofenceCollection
    intent: Update a geofence collection
    question: Can I change the description of an existing geofence collection?
  - id: DeleteGeofenceCollection
    intent: Delete a geofence collection
    question: How do I delete a geofence collection?
  - id: ListGeofenceCollections
    intent: List geofence collections
    question: Which geofence collections exist in my account?
  phrasing_ops: 5
  slug: amazon-location-service-geofencing-api
- baseURL: https://geo.amazonaws.com
  baseurl_source: declared
  description: The Location Service Metadata API from Amazon Location Service — 7 operation(s) for location service metadata.
  name: Amazon Location Service Location Service Metadata API
  phrasing_intents:
  - id: CreateKey
    intent: Create an API key for Location Service
    question: How do I create an API key to authenticate requests to Amazon Location Service?
  - id: DescribeKey
    intent: Describe an API key
    question: What actions and expiry does a given API key allow?
  - id: UpdateKey
    intent: Update an API key's restrictions or expiry
    question: Can I change the restrictions on an API key I already created?
  - id: DeleteKey
    intent: Delete an API key
    question: How do I permanently delete an API key?
  - id: ListKeys
    intent: List API keys
    question: Which API keys exist in my account?
  - id: CancelJob
    intent: Cancel a running or pending job
    question: How do I stop a bulk processing job that is still running?
  - id: StartJob
    intent: Start a bulk processing job
    question: How do I import a large batch of geospatial data into Location Service?
  - id: GetJob
    intent: Get a job's status and results
    question: Has my bulk job finished, and what did it return?
  phrasing_ops: 9
  slug: amazon-location-service-metadata-api
- baseURL: https://geo.amazonaws.com
  baseurl_source: declared
  description: The Location Service Operations API from Amazon Location Service — 20 operation(s) for location service operations.
  name: Amazon Location Service Location Service Operations API
  phrasing_intents:
  - id: BatchDeleteGeofence
    intent: Delete several geofences from a collection
    question: How do I remove a batch of geofences from a geofence collection?
  - id: BatchPutGeofence
    intent: Store or update several geofences in a collection
    question: How do I store many geofences into a geofence collection at once?
  - id: ForecastGeofenceEvents
    intent: Forecast future geofence events
    question: If a device keeps moving at its current speed, which geofences will it enter or exit?
  - id: GetGeofence
    intent: Get a geofence's details
    question: What geometry does a specific geofence in my collection have?
  - id: PutGeofence
    intent: Store or update a geofence
    question: How do I store a geofence in a collection?
  - id: ListGeofences
    intent: List geofences in a collection
    question: Which geofences are stored in my geofence collection?
  - id: GetMapGlyphs
    intent: Get map glyphs (legacy)
    question: Can I still fetch map glyphs through the older Maps API v0?
  - id: GetGlyphs
    intent: Get map glyphs
    question: How do I get the font glyphs a map uses?
  phrasing_ops: 36
  slug: amazon-location-service-operations-api
- baseURL: https://geo.amazonaws.com
  baseurl_source: declared
  description: The Location Service Places API from Amazon Location Service — 4 operation(s) for location service places.
  name: Amazon Location Service Location Service Places API
  phrasing_intents:
  - id: GetPlace
    intent: Get a place by ID in the legacy Places API
    question: How do I look up a place by its ID in the older Places API?
  - id: CreatePlaceIndex
    intent: Create a place index (legacy)
    question: How do I create a place index for geocoding with the older Places API?
  - id: DescribePlaceIndex
    intent: Describe a place index (legacy)
    question: What data source and pricing plan does a legacy place index use?
  - id: UpdatePlaceIndex
    intent: Update a place index (legacy)
    question: Can I change the description of a legacy place index?
  - id: DeletePlaceIndex
    intent: Delete a place index (legacy)
    question: How do I delete a place index I no longer need with the older Places API?
  - id: ListPlaceIndexes
    intent: List place indexes (legacy)
    question: Which place indexes exist in my account according to the older Places API?
  - id: GetPlace
    intent: Get a place by ID (Places API v2)
    question: How do I look up a place by its ID with Places API v2?
  phrasing_ops: 7
  slug: amazon-location-service-places-api
- baseURL: https://geo.amazonaws.com
  baseurl_source: declared
  description: The Location Service Positions API from Amazon Location Service — 3 operation(s) for location service positions.
  name: Amazon Location Service Location Service Positions API
  phrasing_intents:
  - id: BatchEvaluateGeofences
    intent: Evaluate device positions against geofences
    question: How do I check whether a device has entered or exited a geofence?
  - id: BatchUpdateDevicePosition
    intent: Upload device position updates
    question: How do I report a batch of device positions to a tracker?
  - id: GetDevicePosition
    intent: Get a device's latest position
    question: What was the most recent position of a tracked device?
  - id: VerifyDevicePosition
    intent: Verify a device's position integrity
    question: Can I check whether a device's reported position is behind a proxy?
  phrasing_ops: 4
  slug: amazon-location-service-positions-api
- baseURL: https://geo.amazonaws.com
  baseurl_source: declared
  description: The Location Service Routes API from Amazon Location Service — 3 operation(s) for location service routes.
  name: Amazon Location Service Location Service Routes API
  phrasing_intents:
  - id: CreateRouteCalculator
    intent: Create a route calculator (legacy v1)
    question: How do I create a route calculator with a data source for the older v1 routes API?
  - id: DescribeRouteCalculator
    intent: Describe a route calculator (legacy v1)
    question: What data source and pricing plan does a legacy route calculator use?
  - id: UpdateRouteCalculator
    intent: Update a route calculator (legacy v1)
    question: Can I change the description of a route calculator on the older v1 API?
  - id: DeleteRouteCalculator
    intent: Delete a route calculator (legacy v1)
    question: How do I delete a route calculator I no longer need on the v1 API?
  - id: ListRouteCalculators
    intent: List route calculators (legacy v1)
    question: Which route calculators exist on my account in the older v1 API?
  - id: CalculateRoutes
    intent: Calculate a route (v2)
    question: How do I calculate a route between two coordinates with the v2 API?
  phrasing_ops: 6
  slug: amazon-location-service-routes-api
- baseURL: https://geo.amazonaws.com
  baseurl_source: declared
  description: The Location Service Tags API from Amazon Location Service — 1 operation(s) for location service tags.
  name: Amazon Location Service Location Service Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a Location resource
    question: Which tags are applied to a map or tracker resource?
  - id: TagResource
    intent: Tag a Location resource
    question: How do I add a department or owner tag to a map or tracker?
  - id: UntagResource
    intent: Remove tags from a Location resource
    question: How do I remove a tag from a map or tracker?
  phrasing_ops: 3
  slug: amazon-location-service-tags-api
- baseURL: https://geo.amazonaws.com
  baseurl_source: declared
  description: The Location Service Tracking API from Amazon Location Service — 1 operation(s) for location service tracking.
  name: Amazon Location Service Location Service Tracking API
  phrasing_intents:
  - id: CreateTracker
    intent: Create a tracker for device location
    question: How do I create a tracker so I can track devices?
  - id: DescribeTracker
    intent: Get a tracker's details
    question: What are the details of a tracker?
  - id: UpdateTracker
    intent: Update a tracker's settings
    question: How do I change a tracker's position filtering?
  - id: DeleteTracker
    intent: Delete a tracker
    question: How do I delete a tracker?
  - id: ListTrackers
    intent: List trackers
    question: Which trackers do I have?
  phrasing_ops: 5
  slug: amazon-location-service-tracking-api
arazzos:
- description: Reuse an existing map by name if present, otherwise create it.
  name: Amazon Location Service Find or Create Map
  slug: amazon-location-service-find-or-create-map-workflow
- description: Reuse a tracker if it exists, else create it, then push a position.
  name: Amazon Location Service Find or Create Tracker and Report Position
  slug: amazon-location-service-find-or-create-tracker-workflow
- description: Provision a map and a tracker, then report a first device position.
  name: Amazon Location Service Fleet Onboarding
  slug: amazon-location-service-fleet-onboarding-workflow
- description: Geocode free-form text and stand up a map to render the result.
  name: Amazon Location Service Geocode Address and Provision Map
  slug: amazon-location-service-geocode-and-map-workflow
- description: Geocode text to coordinates and record them as a device position.
  name: Amazon Location Service Geocode Address into Tracker Position
  slug: amazon-location-service-geocode-batch-positions-workflow
- description: List all map resources and pull full detail on the first entry.
  name: Amazon Location Service Map Inventory Audit
  slug: amazon-location-service-map-inventory-audit-workflow
- description: Create, inspect, and delete a map resource in a single guarded flow.
  name: Amazon Location Service Map Lifecycle Teardown
  slug: amazon-location-service-map-lifecycle-workflow
- description: Create a map resource and confirm it is queryable before use.
  name: Amazon Location Service Provision and Verify Map
  slug: amazon-location-service-provision-map-workflow
- description: Create a tracker then push an initial device position update to it.
  name: Amazon Location Service Provision Tracker and Update Position
  slug: amazon-location-service-provision-tracker-workflow
artifact_total: 109
collections:
- collection_type: postman
  name: Amazon Location Service API
  slug: postman-amazon-location-service
- collection_type: open
  name: Amazon Location Service Maps API
  slug: open-amazon-location-service-maps-api
- collection_type: open
  name: Amazon Location Service API
  slug: open-amazon-location-service
common:
- group: operate
  href: https://artifacts.apis.io/amazon-location-service/rate-limits/amazon-location-service-routes-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-location-service-routes-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/amazon-location-service/rate-limits/amazon-location-service-places-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-location-service-places-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/amazon-location-service/rules/amazon-location-service-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-location-service-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-location-service/rules/amazon-location-service-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-location-service-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-location-service/rules/amazon-location-service-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-location-service-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-location-service/vocabulary/amazon-location-service-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-location-service-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-location-service/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-location-service/data-model/amazon-location-service-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-location-service-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-location-service/cli/amazon-location-service-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-location-service-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-location-service/changelog/amazon-location-service-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-location-service-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-location-service/conventions/amazon-location-service-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-location-service-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-location-service/conventions/amazon-location-service-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-location-service-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-location-service/lifecycle/amazon-location-service-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-location-service-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-location-service/errors/amazon-location-service-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-location-service-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-location-service/conformance/amazon-location-service-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-location-service-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-location-service/llms/amazon-location-service-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-location-service-llms.txt
- group: build
  href: https://artifacts.apis.io/amazon-location-service/mcp/amazon-location-service-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-location-service-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-location-service/mcp/amazon-location-service-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-location-service-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-location-service/well-known/amazon-location-service-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-location-service-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-location-service/well-known/amazon-location-service-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-location-service-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-location-service/well-known/amazon-location-service-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-location-service-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-location-service/hosts/amazon-location-service-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-location-service-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-location-service/vendors/amazon-location-service-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-location-service-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-location-service/packages/amazon-location-service-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-location-service-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: other
  href: https://artifacts.apis.io/amazon-location-service/capabilities/amazon-location-service-capability-edges.yml
  title: Amazon Location Service Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-location-service-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-location-service/plans/amazon-location-service-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-location-service-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-location-service/rate-limits/amazon-location-service-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-location-service-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-location-service/finops/amazon-location-service-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-location-service-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/location/
- group: agent
  href: https://artifacts.apis.io/amazon-location-service/agentic-access/amazon-location-service-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-location-service-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-location-service/security/amazon-location-service-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-location-service-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-location-service/security/amazon-location-service-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-location-service-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-location-service/security/amazon-location-service-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-location-service-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-location-service/authentication/amazon-location-service-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-location-service-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-location-service/overview
- group: design
  href: https://artifacts.apis.io/amazon-location-service/arazzo/amazon-location-service-find-or-create-map-workflow.yml
  title: Amazon Location Service Find or Create Map
  type: Arazzo
  url: arazzo/amazon-location-service-find-or-create-map-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-location-service/arazzo/amazon-location-service-find-or-create-tracker-workflow.yml
  title: Amazon Location Service Find or Create Tracker and Report Position
  type: Arazzo
  url: arazzo/amazon-location-service-find-or-create-tracker-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-location-service/arazzo/amazon-location-service-fleet-onboarding-workflow.yml
  title: Amazon Location Service Fleet Onboarding
  type: Arazzo
  url: arazzo/amazon-location-service-fleet-onboarding-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-location-service/arazzo/amazon-location-service-geocode-and-map-workflow.yml
  title: Amazon Location Service Geocode Address and Provision Map
  type: Arazzo
  url: arazzo/amazon-location-service-geocode-and-map-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-location-service/arazzo/amazon-location-service-geocode-batch-positions-workflow.yml
  title: Amazon Location Service Geocode Address into Tracker Position
  type: Arazzo
  url: arazzo/amazon-location-service-geocode-batch-positions-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-location-service/arazzo/amazon-location-service-map-inventory-audit-workflow.yml
  title: Amazon Location Service Map Inventory Audit
  type: Arazzo
  url: arazzo/amazon-location-service-map-inventory-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-location-service/arazzo/amazon-location-service-map-lifecycle-workflow.yml
  title: Amazon Location Service Map Lifecycle Teardown
  type: Arazzo
  url: arazzo/amazon-location-service-map-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-location-service/arazzo/amazon-location-service-provision-map-workflow.yml
  title: Amazon Location Service Provision and Verify Map
  type: Arazzo
  url: arazzo/amazon-location-service-provision-map-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-location-service/arazzo/amazon-location-service-provision-tracker-workflow.yml
  title: Amazon Location Service Provision Tracker and Update Position
  type: Arazzo
  url: arazzo/amazon-location-service-provision-tracker-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/location/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/location/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/mobile/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/location/
- group: start
  title: ''
  type: Signup
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: other
  title: ''
  type: Knowledge Center
  url: https://repost.aws/knowledge-center
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-location-service
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-location-service/rules/amazon-location-service-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-location-service-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-location-service/vocabulary/amazon-location-service-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-location-service-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/amazon-location-service/terms/amazon-location-service-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-location-service-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-location-service/privacy/amazon-location-service-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-location-service-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-location-service/compliance/amazon-location-service-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-location-service-compliance.yml
created: '2024-01-15'
description: Amazon Location Service provides location-based services including maps, places, routes, trackers, and geofences, enabling developers to add location functionality to applications securely and cost-effectively.
examples:
- key_count: 6
  name: Amazon Location Service Map Example
  slug: amazon-location-service-map-example
- key_count: 5
  name: Amazon Location Service Tracker Example
  slug: amazon-location-service-tracker-example
features:
- description: Render interactive maps with customizable styles using vector tiles and raster tiles.
  name: Maps
- description: Search for addresses, points of interest, and geographic coordinates.
  name: Places Search
- description: Calculate optimal routes with turn-by-turn directions and estimated travel time.
  name: Route Calculation
- description: Create virtual boundaries and detect when tracked devices enter or exit those areas.
  name: Geofencing
- description: Track the real-time position of assets, vehicles, and people.
  name: Asset Tracking
- description: Data does not leave AWS infrastructure, keeping location data private and secure.
  name: Data Privacy
finops:
- has_sources: true
  method: derived
  name: Amazon Location Service Finops
  primary_unit: 1,000 requests
  service_category: ''
  slug: amazon-location-service-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Authenticate map and location requests using Cognito identity pools.
  name: Amazon Cognito
- description: Ingest device location data from IoT Core into Location Service tracking.
  name: AWS IoT Core
- description: Trigger events when geofences are entered or exited via EventBridge.
  name: Amazon EventBridge
- description: Use HERE maps and location data as a data provider within Location Service.
  name: HERE Technologies
- description: Access Esri basemaps and location data through Amazon Location Service.
  name: Esri
json_schemas:
- name: BatchEvaluateGeofencesRequest
  property_count: 2
  slug: amazon-location-service-batch-evaluate-geofences-request
- name: BatchEvaluateGeofencesResponse
  property_count: 1
  slug: amazon-location-service-batch-evaluate-geofences-response
- name: BatchUpdateDevicePositionRequest
  property_count: 2
  slug: amazon-location-service-batch-update-device-position-request
- name: CalculateIsolinesRequest
  property_count: 18
  slug: amazon-location-service-calculate-isolines-request
- name: CalculateRouteMatrixRequest
  property_count: 10
  slug: amazon-location-service-calculate-route-matrix-request
- name: CalculateRouteRequest
  property_count: 14
  slug: amazon-location-service-calculate-route-request
- name: CalculateRoutesRequest
  property_count: 25
  slug: amazon-location-service-calculate-routes-request
- name: CalculateRoutesResponse
  property_count: 4
  slug: amazon-location-service-calculate-routes-response
- name: CreateGeofenceCollectionRequest
  property_count: 6
  slug: amazon-location-service-create-geofence-collection-request
- name: CreateGeofenceCollectionResponse
  property_count: 3
  slug: amazon-location-service-create-geofence-collection-response
- name: CreateKeyRequest
  property_count: 6
  slug: amazon-location-service-create-key-request
- name: CreateKeyResponse
  property_count: 4
  slug: amazon-location-service-create-key-response
- name: CreatePlaceIndexRequest
  property_count: 6
  slug: amazon-location-service-create-place-index-request
- name: CreateRouteCalculatorRequest
  property_count: 5
  slug: amazon-location-service-create-route-calculator-request
- name: CreateRouteCalculatorResponse
  property_count: 3
  slug: amazon-location-service-create-route-calculator-response
- name: CreateTrackerRequest
  property_count: 9
  slug: amazon-location-service-create-tracker-request
- name: CreateTrackerResponse
  property_count: 3
  slug: amazon-location-service-create-tracker-response
- name: DescribeGeofenceCollectionResponse
  property_count: 10
  slug: amazon-location-service-describe-geofence-collection-response
- name: DescribeKeyResponse
  property_count: 9
  slug: amazon-location-service-describe-key-response
- name: DescribePlaceIndexResponse
  property_count: 9
  slug: amazon-location-service-describe-place-index-response
- name: DescribeRouteCalculatorResponse
  property_count: 8
  slug: amazon-location-service-describe-route-calculator-response
- name: DescribeTrackerResponse
  property_count: 12
  slug: amazon-location-service-describe-tracker-response
- name: GeoPlacesGetPlaceRequest
  property_count: 7
  slug: amazon-location-service-geo-places-get-place-request
- name: GeoPlacesGetPlaceResponse
  property_count: 24
  slug: amazon-location-service-geo-places-get-place-response
- name: GeocodeRequest
  property_count: 13
  slug: amazon-location-service-geocode-request
- name: Amazon Location Service Geofence
  property_count: 6
  slug: amazon-location-service-geofence
- name: GetDevicePositionResponse
  property_count: 6
  slug: amazon-location-service-get-device-position-response
- name: GetJobResponse
  property_count: 14
  slug: amazon-location-service-get-job-response
- name: GetPlaceRequest
  property_count: 4
  slug: amazon-location-service-get-place-request
- name: GetStaticMapRequest
  property_count: 20
  slug: amazon-location-service-get-static-map-request
- name: GetStyleDescriptorRequest
  property_count: 11
  slug: amazon-location-service-get-style-descriptor-request
- name: ListGeofenceCollectionsResponse
  property_count: 2
  slug: amazon-location-service-list-geofence-collections-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-location-service-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-location-service-list-tags-for-resource-response
- name: ListTrackersResponse
  property_count: 2
  slug: amazon-location-service-list-trackers-response
- name: MapResource
  property_count: 6
  slug: amazon-location-service-map
- name: StartJobRequest
  property_count: 8
  slug: amazon-location-service-start-job-request
- name: TagResourceRequest
  property_count: 2
  slug: amazon-location-service-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-location-service-tag-resource-response
- name: Tracker
  property_count: 5
  slug: amazon-location-service-tracker
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-location-service-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-location-service-untag-resource-response
- name: UpdateGeofenceCollectionRequest
  property_count: 4
  slug: amazon-location-service-update-geofence-collection-request
- name: UpdateGeofenceCollectionResponse
  property_count: 3
  slug: amazon-location-service-update-geofence-collection-response
- name: UpdateKeyRequest
  property_count: 6
  slug: amazon-location-service-update-key-request
- name: UpdatePlaceIndexResponse
  property_count: 3
  slug: amazon-location-service-update-place-index-response
- name: UpdateRouteCalculatorResponse
  property_count: 3
  slug: amazon-location-service-update-route-calculator-response
- name: UpdateTrackerRequest
  property_count: 7
  slug: amazon-location-service-update-tracker-request
- name: UpdateTrackerResponse
  property_count: 3
  slug: amazon-location-service-update-tracker-response
- name: VerifyDevicePositionRequest
  property_count: 3
  slug: amazon-location-service-verify-device-position-request
- name: VerifyDevicePositionResponse
  property_count: 5
  slug: amazon-location-service-verify-device-position-response
json_structures:
- name: Amazon Location Service Map Structure
  property_count: 6
  slug: amazon-location-service-map-structure
- name: Amazon Location Service Tracker Structure
  property_count: 5
  slug: amazon-location-service-tracker-structure
jsonld:
- class_count: 2
  name: Amazon Location Service Context
  property_count: 7
  slug: amazon-location-service-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 8 tools listed.
  name: Amazon Location Service MCP Server
  slug: amazon-location-service-mcp-server
modified: '2026-09-16'
name: Amazon Location Service
nav: Providers
network: true
overview: 'Amazon Location Service is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Maps API, Location Service Geofencing API, Location Service Metadata API, and 6 more. Tagged areas include Amazon Web Services, Geocoding, Geofencing, Location, and Maps.


  The Amazon Location Service catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Location Service''s developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, documentation, support, and 62 more developer resources.'
plans:
- name: Amazon Location Service Plans Pricing
  plan_count: 3
  slug: amazon-location-service-plans-pricing
- name: Amazon Location Service Price Estimates
  plan_count: 0
  slug: amazon-location-service-price-estimates
random_paper: 26
rate_limits:
- limit_count: 7
  name: Amazon Location Service Places Rate Limits
  slug: amazon-location-service-places-rate-limits
- limit_count: 5
  name: Amazon Location Service Rate Limits
  slug: amazon-location-service-rate-limits
- limit_count: 5
  name: Amazon Location Service Routes Rate Limits
  slug: amazon-location-service-routes-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Location Service — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-location-service-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Amazon Location Service API Rules
  rule_count: 60
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 4
  slug: amazon-location-service-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Amazon Location Service API Rules
  rule_count: 24
  severity_counts:
    error: 9
    hint: 0
    info: 0
    warn: 15
  slug: amazon-location-service-spectral-rules
score:
  band: exemplar
  composite: 80.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 77.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.96
  coverage:
    artifact_dirs: 48
    catalog_earned: 90.0
    catalog_earned_first_party: 24.0
    catalog_gap: 25.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 79.0
    developer_ergonomics: 82.0
    discoverability: 88.3
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 80.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-location-service/amazon-location-service-2026-06-20T171726.png
security:
- kind: authentication
  name: Amazon Location Service Authentication
  slug: amazon-location-service-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Location Service Domain Security
  slug: amazon-location-service-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Location Service Vulnerability Disclosure
  slug: amazon-location-service-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Location Service Trust Center
  slug: amazon-location-service-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: geocode-and-route
  slug: amazon-location-service-geocode-and-route
  url: https://artifacts.apis.io/amazon-location-service/skills/amazon-location-service-geocode-and-route.md
- name: track-devices-with-geofences
  slug: amazon-location-service-track-devices-with-geofences
  url: https://artifacts.apis.io/amazon-location-service/skills/amazon-location-service-track-devices-with-geofences.md
slug: amazon-location-service
tags:
- Amazon Web Services
- Geocoding
- Geofencing
- Location
- Maps
- Routing
use_cases:
- description: Track vehicle fleets in real time and optimize routes for delivery efficiency.
  name: Fleet Management
- description: Build store locators and proximity-based search for retail applications.
  name: Store Locator
- description: Send notifications when assets enter or exit defined geographic boundaries.
  name: Geofence Alerts
- description: Embed interactive maps in web and mobile applications.
  name: Map Visualization
website: https://aws.amazon.com/location/
---
