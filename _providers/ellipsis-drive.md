---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Ellipsis Drive API v3 provides programmatic access to manage, use, and integrate spatial data: accounts and organizations, users, folders/paths, maps, vector and raster layers, point clouds, acces'
  name: Ellipsis Drive API v3
  slug: ellipsis-drive-api-v3
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://ellipsis-drive.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ellipsis-drive.com/developers/api-v3
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ellipsis-drive.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ellipsis-drive.com/developers/api-v3
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ellipsis-drive.com/getting-started/quick-start
- group: operate
  title: ''
  type: Support
  url: https://ellipsis-drive.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://ellipsis-drive.com/blogs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ellipsis-drive
- group: commercial
  title: ''
  type: Pricing
  url: https://ellipsis-drive.com/getting-started/
- group: start
  title: ''
  type: SignUp
  url: https://app.ellipsis-drive.com/register
- group: start
  title: ''
  type: Login
  url: https://app.ellipsis-drive.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ellipsis-drive.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ellipsis-drive.com/privacy/
- group: auth
  href: https://artifacts.apis.io/ellipsis-drive/authentication/ellipsis-drive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ellipsis-drive-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ellipsis-drive/scopes/ellipsis-drive-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ellipsis-drive-scopes.yml
- group: build
  href: https://artifacts.apis.io/ellipsis-drive/packages/ellipsis-drive-packages.yml
  title: ''
  type: Packages
  url: packages/ellipsis-drive-packages.yml
- group: build
  href: https://artifacts.apis.io/ellipsis-drive/packages/ellipsis-drive-packages.yml
  title: ''
  type: SDKs
  url: packages/ellipsis-drive-packages.yml
- group: agent
  href: https://artifacts.apis.io/ellipsis-drive/llms/ellipsis-drive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ellipsis-drive-llms.txt
- group: design
  href: https://artifacts.apis.io/ellipsis-drive/conformance/ellipsis-drive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ellipsis-drive-conformance.yml
- group: design
  href: https://artifacts.apis.io/ellipsis-drive/lifecycle/ellipsis-drive-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ellipsis-drive-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/ellipsis-drive/security/ellipsis-drive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ellipsis-drive-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ellipsis-drive/terms/ellipsis-drive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ellipsis-drive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ellipsis-drive/privacy/ellipsis-drive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ellipsis-drive-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ellipsis-drive/eligibility/ellipsis-drive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ellipsis-drive-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ellipsis-drive/data-license/ellipsis-drive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ellipsis-drive-data-license.yml
created: '2026-07-17'
description: Ellipsis Drive is a cloud-native spatial data management platform that lets teams upload, store, process, share, and serve raster, vector, and 3D point-cloud geospatial data through a single interoperable interface. Uploaded files are automatically processed into high-performance Tile Pyramid Archives (rasters) and Paged Vector Tiles (vectors) and served through standard OGC protocols (WMS, WMTS, WFS, WCS, XYZ, and vector tiles) alongside a REST API v3 with Bearer-token and OAuth2 authorization. Official SDKs and integrations cover Python, R, and JavaScript, plus plugins for QGIS, ArcGIS (JS, Pro, and Server), Mapbox GL, Leaflet, React-Leaflet, and Power BI. The platform offers storage-based pricing, license-free data sharing and consumption, subscriptions for selling spatial data, and both instant SaaS and private self-hosted deployments.
image: https://ellipsis-drive.com/ogImages/homepageHeaderImage.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ellipsis-drive.com over HTTP; 65 tools listed.
  name: Ellipsis Drive MCP Server
  slug: ellipsis-drive
modified: '2026-07-19'
name: Ellipsis Drive
nav: Providers
network: true
overview: 'Ellipsis Drive is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Geospatial, Spatial Data, GIS, and Mapping.


  Ellipsis Drive''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 18 more developer resources.'
random_paper: 12
scopes:
- name: Ellipsis Drive Scopes
  scope_count: 1
  slug: ellipsis-drive-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 30.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.63
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 32.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ellipsis-drive/ellipsis-drive-2026-07-25T213147.png
security:
- kind: authentication
  name: Ellipsis Drive Authentication
  slug: ellipsis-drive-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Ellipsis Drive Domain Security
  slug: ellipsis-drive-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ellipsis-drive
tags:
- Company
- Geospatial
- Spatial Data
- GIS
- Mapping
- Data Management
- Raster
- Vectors
- OGC
- Cloud Storage
- Remote Sensing
website: https://ellipsis-drive.com/
---
