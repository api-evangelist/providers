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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 2
  name: Maxar Technologies Agentic Access
  operation_count: 43
  slug: maxar-technologies-agentic-access
  summary_line: 43 operations · 18 acting · 2 human-in-the-loop
- acting_count: 21
  human_in_the_loop: 2
  name: Vantor Agentic Access
  operation_count: 59
  slug: vantor-agentic-access
  summary_line: 59 operations · 21 acting · 2 human-in-the-loop
api_count: 31
apis:
- description: Vivid is Maxar's cloud-free, color-balanced basemap product — a global mosaic refreshed from the WorldView archive. The Vivid Basemap API exposes the basemap as OGC tile and feature services through t
  name: Maxar Vivid Basemap API
  slug: basemaps
- description: Legacy Maxar Content Catalog API — the canonical search index against the WorldView / GeoEye / IKONOS / QuickBird archive. Generated from Maxar's published OpenAPI spec (doc.content.maxar.com/maxar-co
  name: Maxar Content Catalog API
  slug: catalog
- description: Free, public STAC (SpatioTemporal Asset Catalog) of pre- and post-event high-resolution Maxar imagery published in support of emergency planning, risk assessment, damage assessment and recovery. Hoste
  name: Maxar Open Data STAC Catalog
  slug: open-data-stac
- description: Transform API exposes image transformation primitives (reproject, tile, mosaic, format-convert) over Maxar imagery. A TypeScript client (@maxar/transform-api) and OpenLayers helpers are published from
  name: Maxar Transform API
  slug: transform-api
- description: OAuth2-style token service that mints bearer access tokens (and 180-day default API keys) for use against all Vantor Hub / MGP APIs.
  name: Maxar Technologies Authentication / Token Service
  slug: authentication
- description: OGC-compliant WFS / WMS / WMTS streaming services for delivering online imagery strips into web mapping clients and GIS workflows.
  name: Maxar Technologies Streaming Imagery API
  slug: streaming-imagery
- description: OGC service delivering Maxar Vivid basemap products and their metadata for cartographic and analytic use.
  name: Maxar Technologies Streaming Basemap API
  slug: streaming-basemap
- description: Streams 3D surface models derived from Maxar's stereo and tri-stereo collections for visualization and 3D analysis.
  name: Maxar Technologies Streaming 3D API
  slug: streaming-3d
- description: Register Areas of Interest and receive alerts when new imagery or analytic outputs match. Drives standing tip-and-cue workflows over the Maxar catalog.
  name: Maxar Technologies Monitoring API
  slug: monitoring
- description: Request new imagery collection from the WorldView Legion and legacy WorldView constellations within a target geometry and time window. Supports Fastview and Flexview tasking tiers.
  name: Maxar Technologies Tasking API
  slug: tasking
- description: Server-side raster processing - band manipulation, classification, and index models (NDVI, NDWI, etc.) - composed as analysis graphs over the Maxar catalog.
  name: Maxar Technologies Raster Analytics API
  slug: raster-analytics
- description: Vector deliveries of change monitoring outputs through OGC WMS / WMTS for downstream analytic and GIS consumption.
  name: Maxar Technologies Vector Analytics API
  slug: vector-analytics
- description: Official Python SDK (maxar-platform on PyPI) wrapping the MGP / Vantor Hub APIs for discovery, ordering, monitoring, streaming, and tasking workflows.
  name: Maxar Technologies Geospatial Platform Python SDK
  slug: python-sdk
- description: Public Postman workspace documenting the Maxar Geospatial Platform API surface for quick exploration and testing.
  name: Maxar Technologies MGP Postman Collection
  slug: postman
- baseURL: https://api.maxar.com/admin/v1
  baseurl_source: contract
  description: The Accounts API from Vantor — 2 operation(s) for accounts.
  name: Vantor Accounts API
  slug: vantor-accounts-api
- baseURL: https://api.maxar.com/admin/v1
  baseurl_source: contract
  description: The API Keys API from Vantor — 2 operation(s) for api keys.
  name: Vantor API Keys API
  slug: vantor-api-keys-api
- baseURL: https://api.maxar.com
  baseurl_source: contract
  description: The Authentication API from Vantor — 2 operation(s) for authentication.
  name: Vantor Authentication API
  slug: vantor-authentication-api
- baseURL: https://api.maxar.com/admin/v1
  baseurl_source: contract
  description: The Credits API from Vantor — 1 operation(s) for credits.
  name: Vantor Credits API
  slug: vantor-credits-api
- baseURL: https://api.maxar.com/order/v1
  baseurl_source: contract
  description: The Deliveries API from Vantor — 1 operation(s) for deliveries.
  name: Vantor Deliveries API
  slug: vantor-deliveries-api
- baseURL: https://api.maxar.com
  baseurl_source: contract
  description: The Discovery API from Vantor — 5 operation(s) for discovery.
  name: Vantor Discovery API
  slug: vantor-discovery-api
- baseURL: https://api.maxar.com/order/v1
  baseurl_source: contract
  description: The Estimates API from Vantor — 1 operation(s) for estimates.
  name: Vantor Estimates API
  slug: vantor-estimates-api
- baseURL: https://api.maxar.com/monitoring/v1
  baseurl_source: contract
  description: The Events API from Vantor — 1 operation(s) for events.
  name: Vantor Events API
  slug: vantor-events-api
- baseURL: https://api.maxar.com/tasking/v1
  baseurl_source: contract
  description: The Feasibility API from Vantor — 1 operation(s) for feasibility.
  name: Vantor Feasibility API
  slug: vantor-feasibility-api
- baseURL: https://securewatch.maxar.com/earthservice
  baseurl_source: declared
  description: The Image API from Vantor — 1 operation(s) for image.
  name: Vantor Image API
  slug: vantor-image-api
- baseURL: https://api.maxar.com
  baseurl_source: contract
  description: Inspect tokens
  name: Vantor Introspection API
  slug: vantor-introspection-api
- baseURL: https://api.maxar.com/discovery/v1
  baseurl_source: contract
  description: Retrieve individual STAC items
  name: Vantor Items API
  slug: vantor-items-api
- baseURL: https://api.maxar.com/monitoring/v1
  baseurl_source: contract
  description: The Monitors API from Vantor — 2 operation(s) for monitors.
  name: Vantor Monitors API
  slug: vantor-monitors-api
- baseURL: https://api.maxar.com
  baseurl_source: contract
  description: The Ordering API from Vantor — 6 operation(s) for ordering.
  name: Vantor Ordering API
  slug: vantor-ordering-api
- baseURL: https://api.maxar.com/order/v1
  baseurl_source: contract
  description: The Orders API from Vantor — 2 operation(s) for orders.
  name: Vantor Orders API
  slug: vantor-orders-api
- baseURL: https://api.maxar.com/discovery/v1
  baseurl_source: contract
  description: Search and filter imagery and derivatives
  name: Vantor Search API
  slug: vantor-search-api
- baseURL: https://api.maxar.com/monitoring/v1
  baseurl_source: contract
  description: The Subscriptions API from Vantor — 1 operation(s) for subscriptions.
  name: Vantor Subscriptions API
  slug: vantor-subscriptions-api
- baseURL: https://api.maxar.com/tasking/v1
  baseurl_source: contract
  description: The Tasks API from Vantor — 2 operation(s) for tasks.
  name: Vantor Tasks API
  slug: vantor-tasks-api
- baseURL: https://api.maxar.com
  baseurl_source: contract
  description: Issue and refresh access tokens
  name: Vantor Tokens API
  slug: vantor-tokens-api
- baseURL: https://api.maxar.com/admin/v1
  baseurl_source: contract
  description: The Users API from Vantor — 2 operation(s) for users.
  name: Vantor Users API
  slug: vantor-users-api
- baseURL: https://securewatch.maxar.com/earthservice
  baseurl_source: declared
  description: The WFS API from Vantor — 1 operation(s) for wfs.
  name: Vantor WFS API
  slug: vantor-wfs-api
- baseURL: https://securewatch.maxar.com/earthservice
  baseurl_source: declared
  description: The WMS API from Vantor — 1 operation(s) for wms.
  name: Vantor WMS API
  slug: vantor-wms-api
- baseURL: https://securewatch.maxar.com/earthservice
  baseurl_source: declared
  description: The WMTS API from Vantor — 1 operation(s) for wmts.
  name: Vantor WMTS API
  slug: vantor-wmts-api
- baseURL: https://api.maxar.com/discovery/v1
  baseurl_source: declared
  description: Browse and inspect collections
  name: Vantor Collections API
  slug: vantor-collections-api
artifact_total: 144
collections:
- collection_type: postman
  name: Vantor Hub Account Services Accounts API
  slug: postman-maxar-technologies-accounts-api
- collection_type: postman
  name: Vantor Hub Account Services Accounts API Keys API
  slug: postman-maxar-technologies-api-keys-api
- collection_type: postman
  name: Vantor Hub Account Services Accounts Collections API
  slug: postman-maxar-technologies-collections-api
- collection_type: postman
  name: Vantor Hub Account Services Accounts Credits API
  slug: postman-maxar-technologies-credits-api
- collection_type: postman
  name: Vantor Hub Account Services Accounts Deliveries API
  slug: postman-maxar-technologies-deliveries-api
- collection_type: postman
  name: Vantor Hub Account Services Accounts Estimates API
  slug: postman-maxar-technologies-estimates-api
- collection_type: postman
  name: Vantor Hub Account Services Accounts Events API
  slug: postman-maxar-technologies-events-api
- collection_type: postman
  name: Vantor Hub Account Services Accounts Feasibility API
  slug: postman-maxar-technologies-feasibility-api
- collection_type: postman
  name: Vantor Hub Account Services Accounts Image API
  slug: postman-maxar-technologies-image-api
- collection_type: postman
  name: Vantor Hub Account Services Accounts Introspection API
  slug: postman-maxar-technologies-introspection-api
- collection_type: postman
  name: Vantor Hub Account Services Accounts Items API
  slug: postman-maxar-technologies-items-api
- collection_type: postman
  name: Vantor Hub Account Services Accounts Monitors API
  slug: postman-maxar-technologies-monitors-api
- collection_type: postman
  name: Vantor Hub Account Services Accounts Orders API
  slug: postman-maxar-technologies-orders-api
- collection_type: postman
  name: Vantor Hub Account Services Accounts Search API
  slug: postman-maxar-technologies-search-api
- collection_type: postman
  name: Vantor Hub Account Services Accounts Subscriptions API
  slug: postman-maxar-technologies-subscriptions-api
- collection_type: postman
  name: Vantor Hub Account Services Accounts Tasks API
  slug: postman-maxar-technologies-tasks-api
- collection_type: postman
  name: Vantor Hub Account Services Accounts Tokens API
  slug: postman-maxar-technologies-tokens-api
- collection_type: postman
  name: Vantor Hub Account Services Accounts Users API
  slug: postman-maxar-technologies-users-api
- collection_type: postman
  name: Vantor Hub Account Services Accounts WFS API
  slug: postman-maxar-technologies-wfs-api
- collection_type: postman
  name: Vantor Hub Account Services Accounts WMS API
  slug: postman-maxar-technologies-wms-api
- collection_type: postman
  name: Vantor Hub Account Services Accounts WMTS API
  slug: postman-maxar-technologies-wmts-api
- collection_type: open
  name: Vantor Hub Account Services API
  slug: open-admin
- collection_type: open
  name: Vantor Hub Authentication API
  slug: open-authentication
- collection_type: open
  name: Vantor Hub Discovery API
  slug: open-discovery
- collection_type: open
  name: Vantor Hub Account Services Accounts API
  slug: open-maxar-technologies-accounts-api
- collection_type: open
  name: Vantor Hub Account Services Accounts API Keys API
  slug: open-maxar-technologies-api-keys-api
- collection_type: open
  name: Vantor Hub Account Services Accounts Collections API
  slug: open-maxar-technologies-collections-api
- collection_type: open
  name: Vantor Hub Account Services Accounts Credits API
  slug: open-maxar-technologies-credits-api
- collection_type: open
  name: Vantor Hub Account Services Accounts Deliveries API
  slug: open-maxar-technologies-deliveries-api
- collection_type: open
  name: Vantor Hub Account Services Accounts Estimates API
  slug: open-maxar-technologies-estimates-api
- collection_type: open
  name: Vantor Hub Account Services Accounts Events API
  slug: open-maxar-technologies-events-api
- collection_type: open
  name: Vantor Hub Account Services Accounts Feasibility API
  slug: open-maxar-technologies-feasibility-api
- collection_type: open
  name: Vantor Hub Account Services Accounts Image API
  slug: open-maxar-technologies-image-api
- collection_type: open
  name: Vantor Hub Account Services Accounts Introspection API
  slug: open-maxar-technologies-introspection-api
- collection_type: open
  name: Vantor Hub Account Services Accounts Items API
  slug: open-maxar-technologies-items-api
- collection_type: open
  name: Vantor Hub Account Services Accounts Monitors API
  slug: open-maxar-technologies-monitors-api
- collection_type: open
  name: Vantor Hub Account Services Accounts Orders API
  slug: open-maxar-technologies-orders-api
- collection_type: open
  name: Vantor Hub Account Services Accounts Search API
  slug: open-maxar-technologies-search-api
- collection_type: open
  name: Vantor Hub Account Services Accounts Subscriptions API
  slug: open-maxar-technologies-subscriptions-api
- collection_type: open
  name: Vantor Hub Account Services Accounts Tasks API
  slug: open-maxar-technologies-tasks-api
- collection_type: open
  name: Vantor Hub Account Services Accounts Tokens API
  slug: open-maxar-technologies-tokens-api
- collection_type: open
  name: Vantor Hub Account Services Accounts Users API
  slug: open-maxar-technologies-users-api
- collection_type: open
  name: Vantor Hub Account Services Accounts WFS API
  slug: open-maxar-technologies-wfs-api
- collection_type: open
  name: Vantor Hub Account Services Accounts WMS API
  slug: open-maxar-technologies-wms-api
- collection_type: open
  name: Vantor Hub Account Services Accounts WMTS API
  slug: open-maxar-technologies-wmts-api
- collection_type: open
  name: Maxar Geospatial Platform Monitoring API
  slug: open-monitoring
- collection_type: open
  name: Maxar Geospatial Platform Ordering API
  slug: open-ordering
- collection_type: open
  name: Maxar Geospatial Platform Streaming API
  slug: open-streaming
- collection_type: open
  name: Maxar Geospatial Platform Tasking API
  slug: open-tasking
common:
- group: agent
  href: https://artifacts.apis.io/vantor/agentic-access/vantor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vantor-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vantor/rules/vantor-rules.yml
  title: ''
  type: Spectral
  url: rules/vantor-rules.yml
- group: design
  href: https://artifacts.apis.io/vantor/rules/maxar-technologies-rules.yml
  title: ''
  type: Spectral
  url: rules/maxar-technologies-rules.yml
- group: design
  href: https://artifacts.apis.io/vantor/rules/maxar-technologies-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/maxar-technologies-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/vantor/json-ld/vantor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vantor-context.jsonld
- group: design
  href: https://artifacts.apis.io/vantor/vocabulary/vantor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vantor-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vantor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vantor/data-model/vantor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vantor-data-model.yml
- group: design
  href: https://artifacts.apis.io/vantor/errors/vantor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vantor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vantor/conformance/vantor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vantor-conformance.yml
- group: other
  href: https://artifacts.apis.io/vantor/hosts/vantor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vantor-hosts.yml
- group: build
  href: https://artifacts.apis.io/vantor/integrations/vantor-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/vantor-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vantor/vendors/vantor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vantor-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://vantor.com/media/
- group: other
  title: ''
  type: Leadership
  url: https://vantor.com/company/leadership/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.vantor.com/docs/monitoring/guides/monitoring-quickstart
- group: auth
  href: https://artifacts.apis.io/vantor/security/vantor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vantor-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://vantor.com/blog/
- group: other
  href: https://artifacts.apis.io/vantor/capabilities/vantor-capability-edges.yml
  title: Vantor Business Capability Map
  type: CapabilityMap
  url: capabilities/vantor-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/vantor/capabilities/maxar-technologies-capability-edges.yml
  title: Maxar Technologies Business Capability Map
  type: CapabilityMap
  url: capabilities/maxar-technologies-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/maxar-technologies/overview
- group: agent
  href: https://artifacts.apis.io/vantor/agentic-access/maxar-technologies-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/maxar-technologies-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vantor/security/maxar-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maxar-technologies-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vantor/authentication/maxar-technologies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maxar-technologies-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://vantor.com/
- group: company
  title: ''
  type: LegacyWebsite
  url: https://www.maxar.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hub.vantor.com/
- group: start
  title: ''
  type: LegacyDeveloperPortal
  url: https://pro.maxar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://hub.vantor.com/docs/
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Maxar-Corp/maxar-geospatial-platform
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Maxar-Corp/maxar-geospatial-platform-java
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Maxar-Corp/maxar-geospatial-platform-r
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Maxar-Corp/maxarcat
- group: build
  title: ''
  type: Package
  url: https://pypi.org/project/MGP-SDK/
- group: build
  title: ''
  type: Package
  url: https://cran.r-project.org/web/packages/MGPSDK/index.html
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Maxar-Corp
- group: build
  title: ''
  type: GitHubLegacy
  url: https://github.com/DigitalGlobe
- group: build
  title: ''
  type: GitHubAnalytics
  url: https://github.com/maxar-analytics
- group: operate
  title: ''
  type: StatusPage
  url: https://hub-status.vantor.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://hub.vantor.com/docs/release-notes
- group: build
  title: ''
  type: Integrations
  url: https://hub.vantor.com/docs/integrations/qgis
- group: build
  title: ''
  type: Integrations
  url: https://hub.vantor.com/docs/integrations/arcgispro
- group: build
  title: ''
  type: SampleProjects
  url: https://hub.vantor.com/sample-projects/
- group: build
  title: ''
  type: APICollection
  url: https://hub.vantor.com/docs/developer-tools/api-collection
- group: start
  title: ''
  type: Login
  url: https://hub.vantor.com/
- group: start
  title: ''
  type: Login
  url: https://discover.vantor.com/
- group: operate
  title: ''
  type: Contact
  url: https://vantor.com/get-started/
- group: other
  title: ''
  type: OpenData
  url: https://github.com/opengeos/maxar-open-data
- group: other
  title: ''
  type: SuccessorIntelligence
  url: https://vantor.com/
- group: other
  title: ''
  type: SuccessorSpaceSystems
  url: https://en.wikipedia.org/wiki/Lanteris_Space_Systems
- group: other
  title: ''
  type: Owner
  url: https://www.adventinternational.com/
- group: other
  title: ''
  type: AcquirerSpaceSystems
  url: https://www.intuitivemachines.com/
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Vantor_(company)
- group: other
  title: ''
  type: WikipediaLanteris
  url: https://en.wikipedia.org/wiki/Lanteris_Space_Systems
- group: commercial
  href: https://artifacts.apis.io/vantor/plans/maxar-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maxar-technologies-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vantor/rate-limits/maxar-technologies-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maxar-technologies-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vantor/finops/maxar-technologies-finops.yml
  title: ''
  type: FinOps
  url: finops/maxar-technologies-finops.yml
- group: design
  href: https://artifacts.apis.io/vantor/vocabulary/maxar-technologies-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/maxar-technologies-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vantor/json-ld/maxar-technologies-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/maxar-technologies-context.jsonld
coverage:
  checked: '2026-12-13'
  detail: Documentation at https://hub.vantor.com/docs is rendered via Docusaurus and provides no machine‑readable OpenAPI or AsyncAPI spec.
  evidence:
  - status: 200
    url: https://hub.vantor.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-22'
description: 'Maxar Technologies was a publicly traded Earth-imaging and space-systems company formed from the 2017 merger of MacDonald, Dettwiler and Associates (MDA) with DigitalGlobe (founded 1992 in Oakland, California). In December 2022 private-equity firm Advent International agreed to take Maxar private in a USD 6.4 billion cash deal that closed in May 2023, after which Advent split the company into two operating units: Maxar Intelligence (imagery and geospatial software in Westminster, Colorado) and Maxar Space Systems (satellite manufacturing in Palo Alto, California). On 1 October 2025 both units rebranded — Maxar Intelligence became Vantor and Maxar Space Systems became Lanteris Space Systems. On 13 January 2026 Intuitive Machines completed the acquisition of Lanteris from Advent for approximately USD 800 million, leaving Vantor as the sole remaining Advent-owned successor of the Maxar brand. The public developer surface for the original Maxar APIs — imagery search, streaming
  (WMS/WMTS/WFS), tasking, ordering, monitoring, authentication and account services — is now delivered through the Vantor Hub (hub.vantor.com / pro.maxar.com) and the Maxar Geospatial Platform (MGP) SDKs (Python, Java, R). The Maxar Open Data Program continues to publish a public STAC catalog of pre-/post-event high-resolution imagery on AWS Open Data.'
examples:
- key_count: 2
  name: Auth Token Request
  slug: auth-token-request
- key_count: 5
  name: Auth Token Response
  slug: auth-token-response
- key_count: 5
  name: Discovery Search Request
  slug: discovery-search-request
- key_count: 4
  name: Discovery Search Response
  slug: discovery-search-response
- key_count: 4
  name: Monitor Create Request
  slug: monitor-create-request
- key_count: 5
  name: Order Place Request
  slug: order-place-request
- key_count: 7
  name: Order Place Response
  slug: order-place-response
- key_count: 9
  name: Task Submit Request
  slug: task-submit-request
finops:
- has_sources: false
  method: generated
  name: Maxar Technologies Finops
  primary_unit: ''
  service_category: ''
  slug: maxar-technologies-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maxar-technologies.png
json_schemas:
- name: Maxar Monitor
  property_count: 6
  slug: maxar-technologies-monitor
- name: Maxar Order
  property_count: 8
  slug: maxar-technologies-order
- name: Maxar STAC Item
  property_count: 9
  slug: maxar-technologies-stac-item
- name: Maxar Tasking Request
  property_count: 6
  slug: maxar-technologies-task
- name: Account
  property_count: 5
  slug: vantor-account
- name: ApiKey
  property_count: 7
  slug: vantor-api-key
- name: Collection_2
  property_count: 7
  slug: vantor-collection-2
- name: Collection
  property_count: 7
  slug: vantor-collection
- name: CreditBalance
  property_count: 5
  slug: vantor-credit-balance
- name: Delivery
  property_count: 7
  slug: vantor-delivery
- name: Event
  property_count: 5
  slug: vantor-event
- name: FeasibilityRequest
  property_count: 4
  slug: vantor-feasibility-request
- name: Feasibility
  property_count: 2
  slug: vantor-feasibility
- name: Introspection
  property_count: 7
  slug: vantor-introspection
- name: InviteUserRequest
  property_count: 2
  slug: vantor-invite-user-request
- name: ItemCollection
  property_count: 5
  slug: vantor-item-collection
- name: Item
  property_count: 9
  slug: vantor-item
- name: MonitorRequest
  property_count: 4
  slug: vantor-monitor-request
- name: Monitor
  property_count: 5
  slug: vantor-monitor
- name: OrderRequest
  property_count: 5
  slug: vantor-order-request
- name: Order
  property_count: 6
  slug: vantor-order
- name: Pipeline
  property_count: 3
  slug: vantor-pipeline
- name: SearchRequest
  property_count: 6
  slug: vantor-search-request
- name: StacItemCollection
  property_count: 3
  slug: vantor-stac-item-collection
- name: Subscription
  property_count: 5
  slug: vantor-subscription
- name: TaskRequest
  property_count: 9
  slug: vantor-task-request
- name: Task
  property_count: 6
  slug: vantor-task
- name: TokenRequest
  property_count: 7
  slug: vantor-token-request
- name: TokenResponse
  property_count: 5
  slug: vantor-token-response
- name: Token
  property_count: 4
  slug: vantor-token
- name: User
  property_count: 5
  slug: vantor-user
json_structures:
- name: Maxar Technologies Order Structure
  property_count: 0
  slug: maxar-technologies-order-structure
- name: Maxar Technologies Stac Item Structure
  property_count: 0
  slug: maxar-technologies-stac-item-structure
- name: Maxar Technologies Task Structure
  property_count: 0
  slug: maxar-technologies-task-structure
jsonld:
- class_count: 28
  name: Maxar Technologies Context
  property_count: 0
  slug: maxar-technologies-context
- class_count: 33
  name: Vantor Context
  property_count: 90
  slug: vantor-context
layout: provider
modified: '2026-10-06'
name: Vantor
nav: Providers
network: true
overview: 'Vantor publishes 31 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Accounts API, API Keys API, Authentication API, and 35 more. Tagged areas include Satellite Imagery, Earth Observation, Geospatial, Remote Sensing, and Spatial Intelligence.


  The Vantor catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Vantor''s developer surface includes getting-started guide, engineering blog, authentication, documentation, GitHub presence, changelog, and 53 more developer resources.'
plans:
- name: Maxar Technologies Plans Pricing
  plan_count: 4
  slug: maxar-technologies-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 6
  name: Maxar Technologies Rate Limits
  slug: maxar-technologies-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vantor — maxar technologies jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: maxar-technologies-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Vantor — maxar technologies rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 5
  slug: maxar-technologies-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Vantor API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 7
  slug: vantor-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.85
  coverage:
    artifact_dirs: 37
    catalog_earned: 75.0
    catalog_earned_first_party: 0.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 69.0
    developer_ergonomics: 57.1
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 45.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 83.3
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vantor/maxar-technologies-2026-06-20T185049.png
security:
- kind: authentication
  name: Maxar Technologies Authentication
  slug: maxar-technologies-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Maxar Technologies Domain Security
  slug: maxar-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: domain-security
  name: Vantor Domain Security
  slug: vantor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: vantor-discover-stac-items-and-tiles
  slug: vantor-discover-stac-items-and-tiles
  url: https://artifacts.apis.io/vantor/skills/vantor-discover-stac-items-and-tiles.md
- name: vantor-submit-and-monitor-task
  slug: vantor-submit-and-monitor-task
  url: https://artifacts.apis.io/vantor/skills/vantor-submit-and-monitor-task.md
slug: vantor
tags:
- Satellite Imagery
- Earth Observation
- Geospatial
- Remote Sensing
- Spatial Intelligence
- Defense
- Intelligence
- WorldView
- STAC
- OGC
- WMS
- WMTS
- WFS
- Tasking
- Basemaps
- Vantor
- Lanteris
- Advent International
- Private Equity
- Satellite
website: https://vantor.com/
---
