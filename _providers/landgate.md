---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Landgate Agentic Access
  operation_count: 27
  slug: landgate-agentic-access
  summary_line: 27 operations
api_count: 10
apis:
- description: Landgate's customer identity provider, running PingFederate. The OpenID Connect discovery document is served anonymously (HTTP 200, 2026-07-26) at /.well-known/openid-configuration and is saved verbat
  name: MyLandgate OpenID Connect / OAuth 2.0 (PingFederate)
  slug: mylandgate-openid-connect
- baseURL: https://public-services.slip.wa.gov.au/public/rest/services
  baseurl_source: declared
  conformant_ops: 3
  description: Dataset (package) discovery and retrieval
  name: Landgate Datasets API
  slug: landgate-datasets-api
- baseURL: https://public-services.slip.wa.gov.au/public/rest/services
  baseurl_source: declared
  conformant_ops: 0
  description: Autocomplete, resource search and the DCAT catalog
  name: Landgate Discovery API
  slug: landgate-discovery-api
- baseURL: https://public-services.slip.wa.gov.au/public/rest/services
  baseurl_source: declared
  conformant_ops: 2
  description: Publishing organizations and groups
  name: Landgate Organizations API
  slug: landgate-organizations-api
- baseURL: https://public-services.slip.wa.gov.au/public/rest/services
  baseurl_source: declared
  description: Feature query, identify and image export
  name: Landgate Query API
  slug: landgate-query-api
- baseURL: https://public-services.slip.wa.gov.au/public/rest/services
  baseurl_source: declared
  description: Server-level information and the services directory
  name: Landgate Server API
  slug: landgate-server-api
- baseURL: https://public-services.slip.wa.gov.au/public/rest/services
  baseurl_source: declared
  description: Map service and layer metadata
  name: Landgate Services API
  slug: landgate-services-api
- baseURL: https://public-services.slip.wa.gov.au/public/rest/services
  baseurl_source: declared
  conformant_ops: 4
  description: Catalogue-level status and reference lists
  name: Landgate Site API
  slug: landgate-site-api
- baseURL: https://public-services.slip.wa.gov.au/public/rest/services
  baseurl_source: declared
  description: OGC Web Feature Service 2.0.0
  name: Landgate WFS API
  slug: landgate-wfs-api
- baseURL: https://public-services.slip.wa.gov.au/public/rest/services
  baseurl_source: declared
  description: OGC Web Map Service 1.3.0
  name: Landgate WMS API
  slug: landgate-wms-api
artifact_total: 33
collections:
- collection_type: open
  name: Data WA CKAN Action API (operated by Landgate)
  slug: open-landgate-data-wa-ckan
- collection_type: open
  name: API Collection
  slug: open-landgate-mylandgate-openid-configuration
- collection_type: open
  name: API Collection
  slug: open-landgate-slip-public-arcgis-rest-services
- collection_type: open
  name: Landgate SLIP Public Services (ArcGIS REST)
  slug: open-landgate-slip-public-arcgis
- collection_type: open
  name: Landgate SLIP Public OGC Web Services (WMS / WFS)
  slug: open-landgate-slip-public-ogc
- collection_type: open
  name: API Collection
  slug: open-landgate-slip-public-services-folder
common:
- group: design
  href: https://artifacts.apis.io/landgate/rules/landgate-rules.yml
  title: ''
  type: Spectral
  url: rules/landgate-rules.yml
- group: design
  href: https://artifacts.apis.io/landgate/json-ld/landgate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/landgate-context.jsonld
- group: design
  href: https://artifacts.apis.io/landgate/vocabulary/landgate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/landgate-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/landgate/lifecycle/landgate-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/landgate-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/landgate/hosts/landgate-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/landgate-hosts.yml
- group: build
  href: https://artifacts.apis.io/landgate/integrations/landgate-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/landgate-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/landgate/vendors/landgate-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/landgate-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.data.wa.gov.au/
- group: other
  href: https://artifacts.apis.io/landgate/overlays/landgate-slip-public-arcgis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/landgate-slip-public-arcgis-overlay.yaml
- group: other
  href: https://artifacts.apis.io/landgate/overlays/landgate-slip-public-ogc-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/landgate-slip-public-ogc-overlay.yaml
- group: other
  href: https://artifacts.apis.io/landgate/overlays/landgate-data-wa-ckan-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/landgate-data-wa-ckan-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/landgate/mcp/landgate-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/landgate-mcp.yml
- group: agent
  href: https://artifacts.apis.io/landgate/agentic-access/landgate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/landgate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/landgate/security/landgate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/landgate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.landgate.wa.gov.au/
- group: company
  title: ''
  type: About
  url: https://www.landgate.wa.gov.au/about-us/
- group: docs
  title: ''
  type: Documentation
  url: https://www.landgate.wa.gov.au/location-data-and-services/discovering-landgate-data/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.landgate.wa.gov.au/location-data-and-services/discovering-landgate-data/licensing/
- group: other
  title: ''
  type: Licensing
  url: https://www.landgate.wa.gov.au/location-data-and-services/discovering-landgate-data/licensing/
- group: operate
  title: ''
  type: Support
  url: https://www.landgate.wa.gov.au/help-centre/
- group: start
  title: ''
  type: Login
  url: https://land-enquiry.app.landgate.wa.gov.au/
- group: start
  title: ''
  type: Portal
  url: https://www.data.wa.gov.au/
- group: agent
  title: ''
  type: WellKnown
  url: https://sign-on.app.landgate.wa.gov.au/.well-known/openid-configuration
- group: auth
  href: https://artifacts.apis.io/landgate/authentication/landgate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/landgate-authentication.yml
- group: auth
  href: https://artifacts.apis.io/landgate/scopes/landgate-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/landgate-scopes.yml
- group: agent
  href: https://artifacts.apis.io/landgate/well-known/landgate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/landgate-well-known.yml
- group: design
  href: https://artifacts.apis.io/landgate/conventions/landgate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/landgate-conventions.yml
- group: design
  href: https://artifacts.apis.io/landgate/errors/landgate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/landgate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/landgate/lifecycle/landgate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/landgate-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/landgate/changelog/landgate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/landgate-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.landgate.wa.gov.au/about-us/customer-news-and-media/news-and-media-articles/
- group: design
  href: https://artifacts.apis.io/landgate/conformance/landgate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/landgate-conformance.yml
- group: design
  href: https://artifacts.apis.io/landgate/data-model/landgate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/landgate-data-model.yml
- group: agent
  href: https://artifacts.apis.io/landgate/llms/landgate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/landgate-llms.txt
- group: agent
  href: https://artifacts.apis.io/landgate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Landgate
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.landgate.wa.gov.au/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.landgate.wa.gov.au/about-us/customer-news-and-media/news-and-media-articles/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.landgate.wa.gov.au/help-centre/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.landgate.wa.gov.au/disclaimer
- group: commercial
  href: https://artifacts.apis.io/landgate/terms/landgate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/landgate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/landgate/privacy/landgate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/landgate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/landgate/eligibility/landgate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/landgate-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/landgate/data-license/landgate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/landgate-data-license.yml
created: '2026-07-26'
description: Landgate is the Western Australian Land Information Authority — the WA government agency that maintains the state land titles register, values every rateable property in Western Australia, and curates the state's foundational location data (cadastre, tenure, property addresses, sales evidence, imagery, elevation, geographic names). In the Australian real estate value chain Landgate sits underneath the listing portals (REA Group's realestate.com.au and Domain) and underneath PEXA's electronic conveyancing rail as the authoritative source of the public land record for WA; since 2019 the automated land titling and registry operations have been operated under a commercial services arrangement while Landgate retains the Registrar of Titles function and the data custodianship. Its API posture is genuinely split and should not be overstated — a real, anonymously callable public surface exists (the SLIP Shared Location Information Platform ArcGIS REST directory plus OGC WMS/WFS services,
  and the Data WA CKAN Action API that Landgate operates for the whole WA public sector), while the richer registry and subscription data sits behind SLIP subscription, transaction, publication, broker, distributor and value-added-reseller licences that must be signed and, for bulk downloads, behind a MyLandgate account login. There is no developer portal, no published OpenAPI, no API key self-service, and no RESO involvement of any kind — RESO is a North American MLS standard and is absent from this Australian government registry.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: Envelope
  property_count: 3
  slug: landgate-envelope
- name: EsriError
  property_count: 3
  slug: landgate-esri-error
- name: FeatureSet
  property_count: 6
  slug: landgate-feature-set
- name: Layer
  property_count: 5
  slug: landgate-layer
- name: MapService
  property_count: 4
  slug: landgate-map-service
- name: SearchEnvelope
  property_count: 3
  slug: landgate-search-envelope
- name: ServerInfo
  property_count: 4
  slug: landgate-server-info
- name: ServicesDirectory
  property_count: 3
  slug: landgate-services-directory
jsonld:
- class_count: 11
  name: Landgate Context
  property_count: 42
  slug: landgate-context
layout: provider
modified: '2026-07-26'
name: Landgate
nav: Providers
network: true
overview: 'Landgate is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including Datasets API, Discovery API, Organizations API, and 7 more. Tagged areas include Real Estate, Australia, Land Registry, Title, and Valuation.


  The Landgate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Landgate''s developer surface includes documentation, pricing, support, developer portal, authentication, changelog, engineering blog, and 37 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Landgate API Rules
  rule_count: 54
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 5
  slug: landgate-rules
scopes:
- name: Landgate Scopes
  scope_count: 6
  slug: landgate-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.65
      facet: regulatory
      mean: 13.3
      score: 37.6
      weight: 0.15
    base: 44.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.51
  coverage:
    artifact_dirs: 36
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.7
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 32.6
    developer_ergonomics: 50.5
    discoverability: 89.3
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 39.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 12
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/landgate/landgate-2026-07-27T125338.png
security:
- kind: authentication
  name: Landgate Authentication
  slug: landgate-authentication
  summary_line: none/oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Landgate Domain Security
  slug: landgate-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: consume-landgate-slip-data-through-ogc-wms-and-wfs
  slug: landgate-consume-slip-ogc-services
  url: https://artifacts.apis.io/landgate/skills/landgate-consume-slip-ogc-services.md
- name: find-western-australian-open-data-through-data-wa
  slug: landgate-find-wa-open-data
  url: https://artifacts.apis.io/landgate/skills/landgate-find-wa-open-data.md
- name: query-western-australian-boundaries-and-cadastral-layers-on-slip
  slug: landgate-query-slip-boundaries
  url: https://artifacts.apis.io/landgate/skills/landgate-query-slip-boundaries.md
slug: landgate
tags:
- Real Estate
- Australia
- Land Registry
- Title
- Valuation
- Property Data
- Open Data
- Geospatial
- Government
- Conveyancing
- PropTech
website: https://www.landgate.wa.gov.au/
---
