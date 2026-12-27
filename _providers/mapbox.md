---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Mapbox Agentic Access
  operation_count: 23
  slug: mapbox-agentic-access
  summary_line: 23 operations · 14 acting
api_count: 12
apis:
- description: The Mapbox Vector Tiles API serves vector tiles from Mapbox-hosted vector tilesets.
  name: Mapbox Vector Tiles API
  slug: vector-tiles-api
- description: The Mapbox Raster Tiles API serves raster tiles generated from satellite imagery tilesets and tilesets generated from raster data uploaded to Mapbox.com.
  name: Mapbox Raster Tiles API
  slug: mapbox-raster-tiles-api
- description: The Mapbox Static Images API serves standalone, static map images generated from Mapbox Studio styles. These images can be displayed on web and mobile devices without the aid of a mapping library or A
  name: Mapbox Static Images API
  slug: mapbox-static-images-api
- description: The Mapbox Static Tiles API serves raster tiles generated from Mapbox Studio styles. Raster tiles can be used in traditional web mapping libraries like Mapbox.js, Leaflet, OpenLayers, and others to cr
  name: Mapbox Static Tiles API
  slug: mapbox-static-tiles-api
- description: The Mapbox Styles API lets you read and change map styles, fonts, and images. This API is the basis for Mapbox Studio.
  name: Mapbox Styles API
  slug: mapbox-styles-api
- description: The Mapbox Tilequery API allows you to retrieve data about specific features from a vector tileset, based on a given latitude and longitude. The Tilequery API makes it possible to query for features w
  name: Mapbox Tilequery API
  slug: mapbox-tilequery-api
- description: The Mapbox Uploads API transforms geographic data into tilesets that can be used with maps and geographic applications. Given a wide variety of geospatial formats, it normalizes projections and genera
  name: Mapbox Uploads API
  slug: mapbox-uploads-api
- description: The Mapbox Datasets API supports reading, creating, updating, and removing features from a dataset. Datasets contain one or more collections of GeoJSON features.
  name: Mapbox Datasets API
  slug: mapbox-datasets-api
- description: 'The Mapbox Fonts API accepts fonts as raw binary data, allows those fonts to be deleted, and generates encoded letters for map renderers. Two types of fonts are supported: TrueType fonts (.ttf) and Op'
  name: Mapbox Fonts API
  slug: mapbox-fonts-api
- baseURL: https://api.mapbox.com
  baseurl_source: declared
  description: The Activity API from Mapbox — 1 operation(s) for activity.
  name: Mapbox Activity API
  phrasing_intents:
  - id: getTilesetActivity
    intent: List a user's tileset activity
    question: What tileset activity has a user done recently?
  phrasing_ops: 1
  slug: mapbox-activity-api
- baseURL: https://api.mapbox.com
  baseurl_source: declared
  description: The Mapbox Tiling Service API API from Mapbox — 1 operation(s) for mapbox tiling service api.
  name: Mapbox Tiling Service API
  phrasing_intents:
  - id: getTilesetTileJson
    intent: Get a tileset's TileJSON
    question: Where do I get the TileJSON for a map tileset?
  phrasing_ops: 1
  slug: mapbox-mapbox-tiling-service-api-api
- baseURL: https://api.mapbox.com
  baseurl_source: declared
  description: The Tilesets API from Mapbox — 13 operation(s) for tilesets.
  name: Mapbox Tilesets API
  phrasing_intents:
  - id: createSource
    intent: Create a tileset source
    question: How do I create a new tileset source?
  - id: getSource
    intent: Get a tileset source
    question: What is the status of a tileset source I created?
  - id: replaceSource
    intent: Replace a tileset source
    question: How do I overwrite an existing tileset source?
  - id: deleteSource
    intent: Delete a tileset source
    question: Can I delete a tileset source I no longer use?
  - id: listSources
    intent: List a user's tileset sources
    question: Which tileset sources does a user have?
  - id: createChangeset
    intent: Create a changeset
    question: How do I create a changeset for a tileset?
  - id: replaceChangeset
    intent: Replace a changeset
    question: How do I overwrite an existing changeset?
  - id: deleteChangeset
    intent: Delete a changeset
    question: Can I delete a changeset I no longer need?
  phrasing_ops: 21
  slug: mapbox-tilesets-api
artifact_total: 41
collections:
- collection_type: open
  name: Mapbox Tiling Service Activity API
  slug: open-mapbox-activity-api
- collection_type: open
  name: Mapbox Tiling Service Activity Mapbox Tiling Service API API
  slug: open-mapbox-mapbox-tiling-service-api-api
- collection_type: open
  name: Mapbox Tiling Service Activity Tilesets API
  slug: open-mapbox-tilesets-api
- collection_type: open
  name: Mapbox Tiling Service API
  slug: open-mapbox
common:
- group: operate
  href: https://artifacts.apis.io/mapbox/rate-limits/mapbox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mapbox-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/mapbox/rules/mapbox-rules.yml
  title: ''
  type: Spectral
  url: rules/mapbox-rules.yml
- group: design
  href: https://artifacts.apis.io/mapbox/vocabulary/mapbox-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mapbox-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mapbox/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mapbox/conventions/mapbox-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mapbox-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.mapbox.com/
- group: design
  href: https://artifacts.apis.io/mapbox/errors/mapbox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mapbox-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mapbox/conformance/mapbox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mapbox-conformance.yml
- group: other
  href: https://artifacts.apis.io/mapbox/overlays/mapbox-activity-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mapbox-activity-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mapbox/llms/mapbox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mapbox-llms.txt
- group: agent
  href: https://artifacts.apis.io/mapbox/mcp/mapbox-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mapbox-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mapbox/well-known/mapbox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mapbox-well-known.yml
- group: other
  href: https://artifacts.apis.io/mapbox/hosts/mapbox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mapbox-hosts.yml
- group: build
  href: https://artifacts.apis.io/mapbox/integrations/mapbox-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mapbox-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mapbox/vendors/mapbox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mapbox-vendors.yml
- group: build
  href: https://artifacts.apis.io/mapbox/packages/mapbox-packages.yml
  title: ''
  type: Packages
  url: packages/mapbox-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mapbox.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mapbox.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.mapbox.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.mapbox.com/company/leadership
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.mapbox.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.mapbox.com/releases
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mapbox.com/
- group: other
  href: https://artifacts.apis.io/mapbox/capabilities/mapbox-capability-edges.yml
  title: Mapbox Business Capability Map
  type: CapabilityMap
  url: capabilities/mapbox-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/mapbox/plans/mapbox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mapbox-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/mapbox/finops/mapbox-finops.yml
  title: ''
  type: FinOps
  url: finops/mapbox-finops.yml
- group: agent
  href: https://artifacts.apis.io/mapbox/agentic-access/mapbox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mapbox-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mapbox/security/mapbox-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mapbox-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mapbox/security/mapbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mapbox-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mapbox
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mapbox
- group: operate
  title: ''
  type: Support
  url: https://docs.mapbox.com/help/
- group: build
  title: ''
  type: SDKs
  url: https://docs.mapbox.com/api/overview/#sdk-and-library-support
- group: auth
  title: ''
  type: Authentication
  url: https://docs.mapbox.com/api/overview/#access-tokens-and-token-scopes
- group: design
  title: ''
  type: Versioning
  url: https://docs.mapbox.com/api/overview/#api-versioning
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.mapbox.com/api/overview/#rate-limits
- group: other
  title: ''
  type: CORS
  url: https://docs.mapbox.com/api/overview/#https-and-cors
- group: design
  title: ''
  type: Pagination
  url: https://docs.mapbox.com/api/overview/#pagination
- group: start
  title: ''
  type: Login
  url: https://account.mapbox.com/auth/signin/
- group: start
  title: ''
  type: Signup
  url: https://account.mapbox.com/auth/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mapbox.com/tos/
- group: commercial
  title: ''
  type: Privacy
  url: https://www.mapbox.com/privacy/
- group: auth
  title: ''
  type: Security
  url: https://www.mapbox.com/platform/security/
- group: other
  title: ''
  type: Cheatsheet
  url: https://labs.mapbox.com/developer-cheatsheet/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mapbox.com/help/getting-started
- group: learn
  title: ''
  type: Tutorials
  url: https://docs.mapbox.com/help/tutorials
- group: learn
  title: ''
  type: Videos
  url: https://docs.mapbox.com/help/how-to-videos
- group: other
  title: ''
  type: Troubleshooting
  url: https://docs.mapbox.com/help/troubleshooting
- group: other
  title: ''
  type: Glossary
  url: https://docs.mapbox.com/help/glossary
- group: company
  title: ''
  type: Website
  url: https://www.mapbox.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.mapbox.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.mapbox.com/blog
- group: commercial
  href: https://artifacts.apis.io/mapbox/terms/mapbox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mapbox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mapbox/privacy/mapbox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mapbox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mapbox/compliance/mapbox-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mapbox-compliance.yml
- group: other
  href: https://artifacts.apis.io/mapbox/eligibility/mapbox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mapbox-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mapbox/data-license/mapbox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mapbox-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mapbox/mapbox-agent-skills
coverage:
  checked: '2026-12-10'
  detail: Documentation is available but no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contract was found.
  evidence:
  - status: 200
    url: https://docs.mapbox.com/api/maps/datasets/
  reason: no-machine-readable-spec
  state: unreadable
created: '2023-11-22'
description: Mapbox is a leading mapping and location data platform that provides tools and services to help developers and businesses create custom maps, visualize geospatial data, and build location-aware applications. Their platform offers a wide range of mapping technologies, from interactive maps and map design tools to geocoding and routing services.
features:
- Maps SDKs for iOS and Android (free up to 25k MAU, then $4/1k MAU)
- Mapbox GL JS for web map loads (free up to 50k loads, then $5/1k)
- Static Images API (free up to 50k req, then $1/1k)
- Directions API for driving/walking/cycling routes (free up to 100k req, then $2/1k)
- Temporary Geocoding API ($0.75/1k above 100k free)
- Search Box API session-based pricing ($3/1k sessions)
- Address Autofill ($12.50/1k sessions above 1k free)
- Navigation SDK v3 metered ($0.30/MAU + $0.08/trip) or unlimited (custom)
- Per-token, per-endpoint rate limits (60-1,250 req/min defaults)
- Volume discounts at higher usage levels
- Statistics API for usage reporting
- Vector and raster tile services
- Mapbox Studio for custom map design
- Tilequery API for spatial point-in-polygon queries
- Map Matching API to snap GPS traces to road networks
finops:
- has_sources: true
  method: derived
  name: Mapbox Finops
  primary_unit: 1,000 requests
  service_category: ''
  slug: mapbox-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mapbox.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mapbox.com over HTTP.
  name: Mapbox MCP Server
  slug: mapbox
modified: '2026-09-16'
name: Mapbox
nav: Providers
network: true
overview: 'Mapbox is listed with 12 APIs on the [APIs.io](https://apis.io/) network, including Activity API, Tiling Service API, Tilesets API, and 9 more. Tagged areas include Mapping, Maps, Geospatial, Location, and Geocoding.


  The Mapbox catalog on APIs.io includes 1 Spectral governance ruleset.


  Mapbox''s developer surface includes pricing, changelog, documentation, support, authentication, signup flow, privacy policy, and 51 more developer resources.'
plans:
- name: Mapbox Plans Pricing
  plan_count: 16
  slug: mapbox-plans-pricing
- name: Mapbox Price Estimates
  plan_count: 0
  slug: mapbox-price-estimates
random_paper: 7
rate_limits:
- limit_count: 6
  name: Mapbox Rate Limits
  slug: mapbox-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Mapbox API Rules
  rule_count: 33
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 2
  slug: mapbox-rules
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.92
  coverage:
    artifact_dirs: 39
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 22.0
    contract_quality: 47.3
    developer_ergonomics: 57.6
    discoverability: 83.3
    operational_transparency: 50.0
  previous_composite: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mapbox/mapbox-2026-06-20T184931.png
security:
- kind: domain-security
  name: Mapbox Domain Security
  slug: mapbox-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: trust-center
  name: Mapbox Trust Center
  slug: mapbox-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, FedRAMP, GDPR
skill_count: 1
skills:
- name: mapbox-publish-tileset
  slug: mapbox-publish-tileset
  url: https://artifacts.apis.io/mapbox/skills/mapbox-publish-tileset.md
slug: mapbox
tags:
- Mapping
- Maps
- Geospatial
- Location
- Geocoding
- Routing
website: https://www.mapbox.com/
---
