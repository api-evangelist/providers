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
  - scopes
  - security
  - sandbox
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 140
  human_in_the_loop: 3
  name: Earthmover Agentic Access
  operation_count: 364
  slug: earthmover-agentic-access
  summary_line: 364 operations · 140 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: OGC WMS 1.3.0 implementation (xpublish-backed) serving Arraylake datasets as WMS layers, with GetCapabilities, GetMap, GetFeatureInfo and GetLegendGraphic. The provider documents the GetCapabilities U
  name: Arraylake Web Map Service (WMS)
  slug: arraylake-web-map-service-wms
- description: openEO 1.2.0 server providing server-side processing of Arraylake/Icechunk datacubes. Landing page at /v1/services/openeo/{org}/ advertises conformsTo, api_version, STAC integration and endpoints[] (c
  name: Arraylake openEO
  slug: arraylake-openeo
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The API Clients API from Earthmover, for api clients.
  name: Earthmover API Clients API
  slug: earthmover-api-clients-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Apps API from Earthmover, for apps.
  name: Earthmover Apps API
  slug: earthmover-apps-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Buckets API from Earthmover, for buckets.
  name: Earthmover Buckets API
  slug: earthmover-buckets-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Default API from Earthmover, for default.
  name: Earthmover Default API
  slug: earthmover-default-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: 'What the service can serve: repos, refs, datasets and their schemas.'
  name: Earthmover Discovery API
  slug: earthmover-discovery-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: 'OGC API - Environmental Data Retrieval: values at points, in a polygon or in a box, as CoverageJSON, CSV or GeoJSON, and a box as GeoTIFF.'
  name: Earthmover Edr API
  slug: earthmover-edr-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Exchange Claims API from Earthmover, for exchange claims.
  name: Earthmover Exchange Claims API
  slug: earthmover-exchange-claims-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Exchange Listings API from Earthmover, for exchange listings.
  name: Earthmover Exchange Listings API
  slug: earthmover-exchange-listings-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Exchanges API from Earthmover, for exchanges.
  name: Earthmover Exchanges API
  slug: earthmover-exchanges-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Files API from Earthmover, for files.
  name: Earthmover Files API
  slug: earthmover-files-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Flux API from Earthmover, for flux.
  name: Earthmover Flux API
  slug: earthmover-flux-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Health API from Earthmover, for health.
  name: Earthmover Health API
  slug: earthmover-health-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Iceberg Catalog API from Earthmover, for iceberg catalog.
  name: Earthmover Iceberg Catalog API
  slug: earthmover-iceberg-catalog-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Iceberg Namespaces API from Earthmover, for iceberg namespaces.
  name: Earthmover Iceberg Namespaces API
  slug: earthmover-iceberg-namespaces-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Icechunk API from Earthmover, for icechunk.
  name: Earthmover Icechunk API
  slug: earthmover-icechunk-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Invites API from Earthmover, for invites.
  name: Earthmover Invites API
  slug: earthmover-invites-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Jobs API from Earthmover, for jobs.
  name: Earthmover Jobs API
  slug: earthmover-jobs-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Metrics API from Earthmover, for metrics.
  name: Earthmover Metrics API
  slug: earthmover-metrics-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The OIDC API from Earthmover, for oidc.
  name: Earthmover OIDC API
  slug: earthmover-oidc-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The openEO API from Earthmover, for openeo.
  name: Earthmover Open EO API
  slug: earthmover-openeo-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Organizations API from Earthmover, for organizations.
  name: Earthmover Organizations API
  slug: earthmover-organizations-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The PancakeJobs API from Earthmover, for pancakejobs.
  name: Earthmover Pancake Jobs API
  slug: earthmover-pancakejobs-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Plans Admin API from Earthmover, for plans admin.
  name: Earthmover Plans Admin API
  slug: earthmover-plans-admin-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Public API from Earthmover, for public.
  name: Earthmover Public API
  slug: earthmover-public-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Public Assets Admin API from Earthmover, for public assets admin.
  name: Earthmover Public Assets Admin API
  slug: earthmover-public-assets-admin-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Public Assets API from Earthmover, for public assets.
  name: Earthmover Public Assets API
  slug: earthmover-public-assets-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Queries API from Earthmover, for queries.
  name: Earthmover Queries API
  slug: earthmover-queries-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Repositories API from Earthmover, for repositories.
  name: Earthmover Repositories API
  slug: earthmover-repositories-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Search API from Earthmover, for search.
  name: Earthmover Search API
  slug: earthmover-search-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Teams API from Earthmover, for teams.
  name: Earthmover Teams API
  slug: earthmover-teams-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The User API from Earthmover, for user.
  name: Earthmover User API
  slug: earthmover-user-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Users API from Earthmover, for users.
  name: Earthmover Users API
  slug: earthmover-users-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Virtual Chunk Access Policies API from Earthmover, for virtual chunk access policies.
  name: Earthmover Virtual Chunk Access Policies API
  slug: earthmover-virtual-chunk-access-policies-api
- baseURL: https://api.earthmover.io/api/v1
  baseurl_source: declared
  description: The Virtual Chunks API from Earthmover, for virtual chunks.
  name: Earthmover Virtual Chunks API
  slug: earthmover-virtual-chunks-api
artifact_total: 66
asyncapis:
- description: ''
  name: Earthmover Webhooks
  slug: earthmover-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/earthmover/agentic-access/earthmover-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/earthmover-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/earthmover/plans/earthmover-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/earthmover-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/earthmover/rules/earthmover-rules.yml
  title: ''
  type: Spectral
  url: rules/earthmover-rules.yml
- group: design
  href: https://artifacts.apis.io/earthmover/json-ld/earthmover-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/earthmover-context.jsonld
- group: design
  href: https://artifacts.apis.io/earthmover/vocabulary/earthmover-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/earthmover-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/earthmover/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/earthmover/asyncapi/earthmover-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/earthmover-webhooks.yml
- group: design
  href: https://artifacts.apis.io/earthmover/data-model/earthmover-data-model.yml
  title: ''
  type: DataModel
  url: data-model/earthmover-data-model.yml
- group: build
  href: https://artifacts.apis.io/earthmover/cli/earthmover-cli.yml
  title: ''
  type: CLI
  url: cli/earthmover-cli.yml
- group: operate
  href: https://artifacts.apis.io/earthmover/changelog/earthmover-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/earthmover-changelog.yml
- group: design
  href: https://artifacts.apis.io/earthmover/conventions/earthmover-conventions.yml
  title: ''
  type: Conventions
  url: conventions/earthmover-conventions.yml
- group: start
  href: https://artifacts.apis.io/earthmover/sandbox/earthmover-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/earthmover-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.earthmover.io/
- group: auth
  href: https://artifacts.apis.io/earthmover/authentication/earthmover-authentication.yml
  title: ''
  type: Authentication
  url: authentication/earthmover-authentication.yml
- group: auth
  href: https://artifacts.apis.io/earthmover/scopes/earthmover-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/earthmover-scopes.yml
- group: operate
  href: https://artifacts.apis.io/earthmover/lifecycle/earthmover-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/earthmover-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/earthmover/lifecycle/earthmover-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/earthmover-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/earthmover/errors/earthmover-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/earthmover-problem-types.yml
- group: design
  href: https://artifacts.apis.io/earthmover/conformance/earthmover-conformance.yml
  title: ''
  type: Conformance
  url: conformance/earthmover-conformance.yml
- group: other
  href: https://artifacts.apis.io/earthmover/overlays/earthmover-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/earthmover-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/earthmover/llms/earthmover-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/earthmover-llms.txt
- group: build
  href: https://artifacts.apis.io/earthmover/mcp/earthmover-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/earthmover-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/earthmover/mcp/earthmover-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/earthmover-mcp.yml
- group: agent
  href: https://artifacts.apis.io/earthmover/well-known/earthmover-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/earthmover-well-known.yml
- group: other
  href: https://artifacts.apis.io/earthmover/hosts/earthmover-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/earthmover-hosts.yml
- group: build
  href: https://artifacts.apis.io/earthmover/integrations/earthmover-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/earthmover-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/earthmover/vendors/earthmover-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/earthmover-vendors.yml
- group: build
  href: https://artifacts.apis.io/earthmover/packages/earthmover-packages.yml
  title: ''
  type: SDKs
  url: packages/earthmover-packages.yml
- group: build
  href: https://artifacts.apis.io/earthmover/packages/earthmover-packages.yml
  title: ''
  type: Packages
  url: packages/earthmover-packages.yml
- group: auth
  href: https://artifacts.apis.io/earthmover/security/earthmover-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/earthmover-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/earthmover/security/earthmover-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/earthmover-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://earthmover.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.earthmover.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.earthmover.io/category/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.earthmover.io/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.earthmover.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.earthmover.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/earth-mover
- group: start
  title: ''
  type: Login
  url: https://app.earthmover.io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.earthmover.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.earthmover.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.earthmover.io/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.earthmover.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.earthmover.io/
- group: docs
  title: ''
  type: SwaggerUI
  url: https://api.earthmover.io/docs
created: '2026-12-15'
description: Earthmover provides a cloud-native database for scientific data, enabling researchers and AI developers to store, query, and analyze massive datasets such as NetCDF, HDF5, GRIB, TIFF, and Zarr. Their platform, Arraylake, offers domain-specific products for weather, climate, and ocean data, along with compute capabilities that bring data-proximate processing to accelerate scientific discovery and AI model training.
image: https://earthmover.io/og-image.png
json_schemas:
- name: _CommitTableRequest
  property_count: 3
  slug: earthmover-commit-table-request
- name: ComputeServiceCreate
  property_count: 26
  slug: earthmover-compute-service-create
- name: CreateExchangeListingBody
  property_count: 14
  slug: earthmover-create-exchange-listing-body
- name: Dict
  property_count: 4
  slug: earthmover-dict
- name: ExchangeListingProviderResponse
  property_count: 31
  slug: earthmover-exchange-listing-provider-response
- name: ExchangeListingResponse
  property_count: 26
  slug: earthmover-exchange-listing-response
- name: GetV1ServicesTilesEarthmoverPublicAifsOutputsMain2025033006Z
  property_count: 1
  slug: earthmover-get-v1-services-tiles-earthmover-public-aifs-outputs-main2025033006-z
- name: GetV1ServicesTilesEarthmoverPublicNoaaGfsForecastMainTilesLe
  property_count: 8
  slug: earthmover-get-v1-services-tiles-earthmover-public-noaa-gfs-forecast-main-tiles-le
- name: GetV1ServicesTilesEarthmoverPublicNoaaGfsForecastMainTilesWe
  property_count: 6
  slug: earthmover-get-v1-services-tiles-earthmover-public-noaa-gfs-forecast-main-tiles-we
- name: GetV1ServicesTilesEarthmoverPublicNoaaGfsForecastMainTilesWe2
  property_count: 6
  slug: earthmover-get-v1-services-tiles-earthmover-public-noaa-gfs-forecast-main-tiles-we2
- name: GetV1ServicesTilesEarthmoverPublicNoaaGfsForecastMainTilesWe3
  property_count: 10
  slug: earthmover-get-v1-services-tiles-earthmover-public-noaa-gfs-forecast-main-tiles-we3
- name: Info
  property_count: 3
  slug: earthmover-info
- name: OrgSubscriptionResponse
  property_count: 19
  slug: earthmover-org-subscription-response
- name: Refs
  property_count: 2
  slug: earthmover-refs
jsonld:
- class_count: 5
  name: Earthmover Context
  property_count: 25
  slug: earthmover-context
layout: provider
mcp_servers:
- description: Hosted MCP server fronting the Arraylake platform. Any MCP client that supports the Streamable HTTP transport and OAuth 2.1 authorization can connect to https://app.earthmover.io/mcp. The server accep
  name: Arraylake MCP server
  slug: arraylake-mcp-server
modified: '2026-12-24'
name: Earthmover
nav: Providers
network: true
overview: 'Earthmover publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including API Clients API, Apps API, Buckets API, and 33 more. Tagged areas include Scientific Data, Cloud Database, Geospatial, Weather, and Climate.


  The Earthmover catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Earthmover''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 38 more developer resources.'
plans:
- name: Earthmover Plans Pricing
  plan_count: 2
  slug: earthmover-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Earthmover Rate Limits
  slug: earthmover-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Earthmover API Rules
  rule_count: 47
  severity_counts:
    error: 26
    hint: 0
    info: 3
    warn: 18
  slug: earthmover-rules
scopes:
- name: Earthmover Scopes
  scope_count: 6
  slug: earthmover-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 64.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.74
      facet: regulatory
      mean: 15.1
      score: 33.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 61.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.88
  coverage:
    artifact_dirs: 31
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 57.5
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 65.1
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 47.6
  previous_composite: 7.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 34
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Earthmover Authentication
  slug: earthmover-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Earthmover Domain Security
  slug: earthmover-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Earthmover Trust Center
  slug: earthmover-trust-center
  summary_line: SOC 2
skill_count: 5
skills:
- name: author-and-run-an-openeo-saved-query
  slug: earthmover-author-and-run-an-openeo-query
  url: https://artifacts.apis.io/earthmover/skills/earthmover-author-and-run-an-openeo-query.md
- name: deploy-an-arraylake-app
  slug: earthmover-deploy-an-arraylake-app
  url: https://artifacts.apis.io/earthmover/skills/earthmover-deploy-an-arraylake-app.md
- name: explore-an-arraylake-repo
  slug: earthmover-explore-a-repo
  url: https://artifacts.apis.io/earthmover/skills/earthmover-explore-a-repo.md
- name: ingest-a-zarr-store-into-arraylake
  slug: earthmover-ingest-a-zarr-store-into-arraylake
  url: https://artifacts.apis.io/earthmover/skills/earthmover-ingest-a-zarr-store-into-arraylake.md
- name: subscribe-to-a-marketplace-listing
  slug: earthmover-subscribe-to-a-marketplace-listing
  url: https://artifacts.apis.io/earthmover/skills/earthmover-subscribe-to-a-marketplace-listing.md
slug: earthmover
tags:
- Scientific Data
- Cloud Database
- Geospatial
- Weather
- Climate
- Ocean
- Zarr
- Data Platform
- Earth Observation
- Artificial Intelligence
website: https://earthmover.io
---
