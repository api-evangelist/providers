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
    agent_skills: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: Felt Agentic Access
  operation_count: 51
  slug: felt-agentic-access
  summary_line: 51 operations · 34 acting
api_count: 1
apis:
- description: 'JavaScript SDK for embedding, controlling, and extending Felt maps in external web applications. Supports two integration modes: Extensions (custom code inside Felt) and Embed (Felt maps inside extern'
  name: Felt JavaScript SDK
  slug: felt-javascript-sdk
- description: Official Python client for the Felt REST API providing convenient wrappers for map creation, file and DataFrame uploads, layer styling and refreshing, and element management. Supports Pandas and GeoPa
  name: Felt Python SDK
  slug: felt-python-sdk
- baseURL: https://felt.com/api/v2
  baseurl_source: declared
  description: Comments bring conversations to mapping. With these APIs, you can export, resolve, and delete map comments and collaboration threads.
  name: Felt Comments API
  slug: felt-comments-api
- baseURL: https://felt.com/api/v2
  baseurl_source: declared
  description: Elements enable you to annotate maps with custom shapes, text, and markers. With these APIs, you can create, update, and delete map elements.
  name: Felt Elements API
  slug: felt-elements-api
- baseURL: https://felt.com/api/v2
  baseurl_source: declared
  description: Embed tokens enable safely sharing your private maps. With these APIs, you can generate secure tokens for embedding maps.
  name: Felt Embed Tokens API
  slug: felt-embed-tokens-api
- baseURL: https://felt.com/api/v2
  baseurl_source: declared
  description: With these APIs, you can export data to CSV, GeoJSON, and other formats.
  name: Felt Layer Exports API
  slug: felt-layer-exports-api
- baseURL: https://felt.com/api/v2
  baseurl_source: declared
  description: With these APIs, you can publish your layers to your workspace library.
  name: Felt Layer Library API
  slug: felt-layer-library-api
- baseURL: https://felt.com/api/v2
  baseurl_source: declared
  description: With these APIs, you can upload your data to create new layers.
  name: Felt Layer Uploads API
  slug: felt-layer-uploads-api
- baseURL: https://felt.com/api/v2
  baseurl_source: declared
  description: Layers enable you to visualize, style and interact with your spatial data. With these APIs, you can upload data, manage layer styling, publish and refresh live data layers.
  name: Felt Layers API
  slug: felt-layers-api
- baseURL: https://felt.com/api/v2
  baseurl_source: declared
  description: Maps are the centerpiece of Felt. With these APIs, you can create, retrieve, update, delete, move, and duplicate maps programmatically.
  name: Felt Maps API
  slug: felt-maps-api
- baseURL: https://felt.com/api/v2
  baseurl_source: declared
  description: Projects help you organize maps and manage team permissions. With these APIs, you can manage the projects in your workspace.
  name: Felt Projects API
  slug: felt-projects-api
- baseURL: https://felt.com/api/v2
  baseurl_source: declared
  description: Sources connect your databases to Felt. With these APIs, you can configure data source connections, credentials, and sync settings to create live maps.
  name: Felt Sources API
  slug: felt-sources-api
- baseURL: https://felt.com/api/v2
  baseurl_source: declared
  description: Users represent the people in your workspace. With these APIs, you can retrieve user profile information.
  name: Felt Users API
  slug: felt-users-api
artifact_total: 58
collections:
- collection_type: open
  name: Felt Comments API
  slug: open-felt-comments-api
- collection_type: open
  name: Felt Comments Elements API
  slug: open-felt-elements-api
- collection_type: open
  name: Felt Comments Embed Tokens API
  slug: open-felt-embed-tokens-api
- collection_type: open
  name: Felt Comments Layer Exports API
  slug: open-felt-layer-exports-api
- collection_type: open
  name: Felt Comments Layer Library API
  slug: open-felt-layer-library-api
- collection_type: open
  name: Felt Comments Layer Uploads API
  slug: open-felt-layer-uploads-api
- collection_type: open
  name: Felt Comments Layers API
  slug: open-felt-layers-api
- collection_type: open
  name: Felt Comments Maps API
  slug: open-felt-maps-api
- collection_type: open
  name: Felt Comments Projects API
  slug: open-felt-projects-api
- collection_type: open
  name: Felt Comments Sources API
  slug: open-felt-sources-api
- collection_type: open
  name: Felt Comments Users API
  slug: open-felt-users-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/felt/overview
- group: agent
  href: https://artifacts.apis.io/felt/agentic-access/felt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/felt-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/felt/security/felt-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/felt-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/felt/security/felt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/felt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/felt/security/felt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/felt-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/felt/authentication/felt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/felt-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://felt.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.felt.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/felt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/feltmaps
- group: company
  title: ''
  type: Blog
  url: https://felt.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://felt.com/pricing
- group: other
  title: ''
  type: X
  url: https://x.com/felt
- group: commercial
  href: https://artifacts.apis.io/felt/plans/felt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/felt-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/felt/rate-limits/felt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/felt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/felt/finops/felt-finops.yml
  title: ''
  type: FinOps
  url: finops/felt-finops.yml
- group: design
  href: https://artifacts.apis.io/felt/vocabulary/felt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/felt-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/felt/json-ld/felt-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/felt-context.jsonld
- group: company
  title: ''
  type: BlogRSS
  url: https://felt.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/felt/compliance/felt-compliance.yml
  title: ''
  type: Attestations
  url: compliance/felt-compliance.yml
created: '2026-06-12'
description: Felt is a collaborative mapping platform with a REST API for creating and managing maps, layers, elements, and sharing settings programmatically. The Enterprise-tier REST API and JavaScript SDK enable developers to build custom mapping applications, automate geospatial workflows, embed maps, and integrate with data pipelines using Bearer token authentication against the https://felt.com/api/v2 base URL.
examples:
- key_count: 1
  name: Felt Api Examples
  slug: felt-api-examples
finops:
- has_sources: true
  method: derived
  name: Felt Finops
  primary_unit: workspace
  service_category: ''
  slug: felt-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/felt.png
json_schemas:
- name: AddSourceLayerAccepted
  property_count: 2
  slug: felt-add-source-layer-accepted
- name: AddSourceLayerParams
  property_count: 0
  slug: felt-add-source-layer-params
- name: CommentExport
  property_count: 0
  slug: felt-comment-export
- name: CommentResolved
  property_count: 1
  slug: felt-comment-resolved
- name: CustomExportParams
  property_count: 3
  slug: felt-custom-export-params
- name: CustomExportRequestStatus
  property_count: 4
  slug: felt-custom-export-request-status
- name: CustomExportResponse
  property_count: 2
  slug: felt-custom-export-response
- name: ElementGroupList
  property_count: 0
  slug: felt-element-group-list
- name: ElementGroupParamsList
  property_count: 0
  slug: felt-element-group-params-list
- name: EmbedToken
  property_count: 2
  slug: felt-embedtoken
- name: ExportLink
  property_count: 1
  slug: felt-export-link
- name: GeoJSON
  property_count: 2
  slug: felt-geo-json
- name: Layer
  property_count: 23
  slug: felt-layer
- name: LayerGroup
  property_count: 10
  slug: felt-layergroup
- name: Map
  property_count: 18
  slug: felt-map
- name: Project
  property_count: 6
  slug: felt-project
- name: Source
  property_count: 13
  slug: felt-source
- name: UploadLayerParams
  property_count: 7
  slug: felt-upload-layer-params
- name: UploadResponse
  property_count: 5
  slug: felt-upload-response
- name: User
  property_count: 3
  slug: felt-user
- name: User
  property_count: 3
  slug: felt-user
jsonld:
- class_count: 25
  name: Felt Context
  property_count: 9
  slug: felt-context
layout: provider
mcp_servers:
- description: Remote MCP server at felt.com over HTTP.
  name: Felt MCP Server
  slug: felt
modified: '2026-06-12'
name: Felt
nav: Providers
network: true
overview: 'Felt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Comments API, Elements API, Embed Tokens API, and 10 more. Tagged areas include Maps, GIS, Geospatial, Collaborative, and Mapping.


  The Felt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Felt''s developer surface includes authentication, documentation, GitHub presence, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Felt Plans Pricing
  plan_count: 7
  slug: felt-plans-pricing
- name: Felt Price Estimates
  plan_count: 0
  slug: felt-price-estimates
random_paper: 27
rate_limits:
- limit_count: 3
  name: Felt Rate Limits
  slug: felt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Felt — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: felt-jsonschema-spectral-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 47.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.16
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 23.5
    contract_quality: 78.9
    developer_ergonomics: 31.4
    discoverability: 60.0
    operational_transparency: 21.4
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/felt/felt-2026-06-20T181135.png
security:
- kind: authentication
  name: Felt Authentication
  slug: felt-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Felt Domain Security
  slug: felt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Felt Vulnerability Disclosure
  slug: felt-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Felt Trust Center
  slug: felt-trust-center
  summary_line: SOC 2, GDPR
slug: felt
tags:
- Maps
- GIS
- Geospatial
- Collaborative
- Mapping
- Layers
- Embeddings
website: https://felt.com
---
