---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: BlackSky Agentic Access
  operation_count: 57
  slug: blacksky-agentic-access
  summary_line: 57 operations · 16 acting
api_count: 1
apis:
- description: Access-controlled API behind BlackSky's Spectra platform for satellite tasking, imagery delivery and analytics. The API host api.blacksky.com answers anonymous requests with 403 and the tasking portal
  name: BlackSky Spectra Tasking and Imagery API
  slug: spectra-api
- baseURL: https://api.blacksky.com
  baseurl_source: declared
  description: The Budgets API from BlackSky — 4 operation(s) for budgets.
  name: BlackSky Budgets API
  slug: blacksky-budgets-api
- baseURL: https://api.blacksky.com
  baseurl_source: declared
  description: The Catalog API from BlackSky — 3 operation(s) for catalog.
  name: BlackSky Catalog API
  slug: blacksky-catalog-api
- baseURL: https://api.blacksky.com
  baseurl_source: declared
  description: The Data management API from BlackSky — 8 operation(s) for data management.
  name: BlackSky Data management API
  slug: blacksky-data-management-api
- baseURL: https://api.blacksky.com
  baseurl_source: declared
  description: The EULAs API from BlackSky — 4 operation(s) for eulas.
  name: BlackSky EULAs API
  slug: blacksky-eulas-api
- baseURL: https://api.blacksky.com
  baseurl_source: declared
  description: The Geometries API from BlackSky — 2 operation(s) for geometries.
  name: BlackSky Geometries API
  slug: blacksky-geometries-api
- baseURL: https://api.blacksky.com
  baseurl_source: declared
  conformant_ops: 3
  description: The Glossary API from BlackSky — 6 operation(s) for glossary.
  name: BlackSky Glossary API
  slug: blacksky-glossary-api
- baseURL: https://api.blacksky.com
  baseurl_source: declared
  description: The Orders API from BlackSky — 6 operation(s) for orders.
  name: BlackSky Orders API
  slug: blacksky-orders-api
- baseURL: https://api.blacksky.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Processing API from BlackSky — 7 operation(s) for processing.
  name: BlackSky Processing API
  slug: blacksky-processing-api
- baseURL: https://api.blacksky.com
  baseurl_source: declared
  description: The Tasking API from BlackSky — 8 operation(s) for tasking.
  name: BlackSky Tasking API
  slug: blacksky-tasking-api
artifact_total: 67
common:
- group: commercial
  href: https://artifacts.apis.io/blacksky/plans/blacksky-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blacksky-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/blacksky/changelog/blacksky-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/blacksky-changelog.yml
- group: operate
  href: https://artifacts.apis.io/blacksky/rate-limits/blacksky-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blacksky-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/blacksky/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/blacksky/integrations/blacksky-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/blacksky-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/blacksky/capabilities/blacksky-capability-edges.yml
  title: BlackSky Business Capability Map
  type: CapabilityMap
  url: capabilities/blacksky-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/blacksky/agentic-access/blacksky-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blacksky-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/blacksky/rules/blacksky-rules.yml
  title: ''
  type: Spectral
  url: rules/blacksky-rules.yml
- group: design
  href: https://artifacts.apis.io/blacksky/json-ld/blacksky-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blacksky-context.jsonld
- group: design
  href: https://artifacts.apis.io/blacksky/vocabulary/blacksky-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blacksky-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/blacksky/data-model/blacksky-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blacksky-data-model.yml
- group: auth
  href: https://artifacts.apis.io/blacksky/authentication/blacksky-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blacksky-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blacksky/scopes/blacksky-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/blacksky-scopes.yml
- group: design
  href: https://artifacts.apis.io/blacksky/errors/blacksky-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blacksky-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blacksky/conformance/blacksky-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blacksky-conformance.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sa.up42.com/getting-started/account-management
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sa.up42.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.up42.com/reference/overview
- group: agent
  href: https://artifacts.apis.io/blacksky/well-known/blacksky-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blacksky-well-known.yml
- group: other
  href: https://artifacts.apis.io/blacksky/hosts/blacksky-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blacksky-hosts.yml
- group: other
  href: https://artifacts.apis.io/blacksky/vendors/blacksky-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blacksky-vendors.yml
- group: auth
  href: https://artifacts.apis.io/blacksky/security/blacksky-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blacksky-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blacksky.com
- group: other
  title: ''
  type: Technology
  url: https://blacksky.com/technology/
- group: other
  title: ''
  type: Offerings
  url: https://blacksky.com/offerings/
- group: other
  title: ''
  type: Spectra
  url: https://blacksky.com/technology/
- group: start
  title: ''
  type: TaskingPortal
  url: https://tasking.blacksky.com
- group: other
  title: ''
  type: Company
  url: https://blacksky.com/company/
- group: company
  title: ''
  type: Newsroom
  url: https://blacksky.com/news/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.blacksky.com/
- group: company
  title: ''
  type: Careers
  url: https://blacksky.com/company/careers/
- group: operate
  title: ''
  type: Contact
  url: https://blacksky.com/company/contact-us/
- group: company
  title: ''
  type: Newsletter
  url: https://info.blacksky.com/subscribe
- group: company
  title: ''
  type: Partner
  url: https://docs.up42.com/data/blacksky
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/blackskyinc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blackskyinc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@BlackSkyInc
- group: company
  title: ''
  type: Blog
  url: https://blacksky.com/insights/
- group: other
  title: ''
  type: Leadership
  url: https://blacksky.com/company/leadership/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blacksky.com/privacy-statement/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blacksky.com/blacksky-terms-of-use/
- group: start
  title: ''
  type: Login
  url: https://login.blacksky.com/
- group: commercial
  href: https://artifacts.apis.io/blacksky/terms/blacksky-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blacksky-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blacksky/privacy/blacksky-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blacksky-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blacksky/eligibility/blacksky-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blacksky-eligibility.yml
coverage:
  checked: '2026-12-07'
  detail: api.blacksky.com/openapi.json returns 403, indicating the OpenAPI spec is behind authentication
  evidence:
  - status: 403
    url: https://api.blacksky.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-05-24'
description: 'BlackSky Technology (NYSE: BKSY) is a Herndon, Virginia headquartered real-time space-based intelligence company that operates a high-revisit Earth observation constellation and delivers AI-enhanced tactical ISR (intelligence, surveillance, and reconnaissance) imagery and analytics to defense, intelligence, and global security customers. BlackSky''s flagship product is the Spectra platform — a cloud-based intelligence hub that provides on-demand satellite tasking, sub-90-minute imagery delivery, automated AI-driven object detection and change monitoring, archived imagery access, and a secure tasking and delivery API. The company operates Gen-2 satellites at 83 cm resolution and a newer Gen-3 constellation delivering 35 cm class very-high-resolution imagery with infrared sensors, inter-satellite links, and on-board AI processing, manufactured at BlackSky''s facility in Tukwila, Washington. Commercial offerings include BlackSky ON-DEMAND (flexible global tasking) and BlackSky
  ASSURED (dedicated, contracted persistent monitoring capacity). BlackSky''s Spectra tasking and imagery API is integrated into partner platforms including Esri ArcGIS, UP42, and the STAT (Satellite Tasking API) community spec, however the API is access-controlled for vetted defense, intelligence, and enterprise customers and is not exposed as a public self-service developer portal — there is no public Spectra developer documentation site, OpenAPI specification, or open SDKs at the time of this entry. The customer revenue model is subscription-based Spectra ON-DEMAND and ASSURED contracts, Mission Solutions custom engagements, and through marketplace partners.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blacksky.png
json_schemas:
- name: AcquisitionDateExtensionRequest
  property_count: 1
  slug: blacksky-acquisition-date-extension-request
- name: AcquisitionDateExtensionResponse
  property_count: 7
  slug: blacksky-acquisition-date-extension-response
- name: areaJobPrice
  property_count: 4
  slug: blacksky-area-job-price
- name: BudgetResponse
  property_count: 13
  slug: blacksky-budget-response
- name: BudgetSettingsResponse
  property_count: 2
  slug: blacksky-budget-settings-response
- name: BudgetUsageResponse
  property_count: 2
  slug: blacksky-budget-usage-response
- name: CollectionFullAggregate
  property_count: 8
  slug: blacksky-collection-full-aggregate
- name: CreateGeometryRequest
  property_count: 2
  slug: blacksky-create-geometry-request
- name: CreateV2OrderRequest
  property_count: 6
  slug: blacksky-create-v2-order-request
- name: CreateV2OrderResponse
  property_count: 2
  slug: blacksky-create-v2-order-response
- name: DataProductAggregate
  property_count: 6
  slug: blacksky-data-product-aggregate
- name: EstimateV2OrderResponse
  property_count: 3
  slug: blacksky-estimate-v2-order-response
- name: EulaDocumentPatchRequest
  property_count: 1
  slug: blacksky-eula-document-patch-request
- name: EulaDocumentResponse
  property_count: 10
  slug: blacksky-eula-document-response
- name: EulaResponse
  property_count: 11
  slug: blacksky-eula-response
- name: execute
  property_count: 3
  slug: blacksky-execute
- name: FeasibilityRequirementsResponse
  property_count: 2
  slug: blacksky-feasibility-requirements-response
- name: GeometryResponse
  property_count: 7
  slug: blacksky-geometry-response
- name: inputs
  property_count: 1
  slug: blacksky-inputs
- name: ItemCollection
  property_count: 4
  slug: blacksky-item-collection
- name: Item
  property_count: 10
  slug: blacksky-item
- name: JobPricinginputs
  property_count: 1
  slug: blacksky-job-pricinginputs
- name: LandingPage
  property_count: 8
  slug: blacksky-landing-page
- name: ListTaskingOrderOpportunitiesV2Response
  property_count: 2
  slug: blacksky-list-tasking-order-opportunities-v2-response
- name: OrderPatchRequest
  property_count: 2
  slug: blacksky-order-patch-request
- name: OrderV2Response
  property_count: 14
  slug: blacksky-order-v2-response
- name: OrdersV2PageResponse
  property_count: 11
  slug: blacksky-orders-v2-page-response
- name: PagableGeometryResponse
  property_count: 11
  slug: blacksky-pagable-geometry-response
- name: PageOfBudgets
  property_count: 11
  slug: blacksky-page-of-budgets
- name: PageOfCollections
  property_count: 11
  slug: blacksky-page-of-collections
- name: PageOfDataProducts
  property_count: 11
  slug: blacksky-page-of-data-products
- name: PageOfEulaDocuments
  property_count: 11
  slug: blacksky-page-of-eula-documents
- name: PageOfEulas
  property_count: 11
  slug: blacksky-page-of-eulas
- name: PageOfProviders
  property_count: 11
  slug: blacksky-page-of-providers
- name: PatchGeometryRequest
  property_count: 2
  slug: blacksky-patch-geometry-request
- name: PreviewResource
  property_count: 0
  slug: blacksky-preview-resource
- name: process
  property_count: 10
  slug: blacksky-process
- name: ProviderWithRoles
  property_count: 4
  slug: blacksky-provider-with-roles
- name: QueryablesResponse
  property_count: 6
  slug: blacksky-queryables-response
- name: SearchPayload
  property_count: 10
  slug: blacksky-search-payload
- name: SearchRequestDto
  property_count: 7
  slug: blacksky-search-request-dto
- name: StacResponse
  property_count: 3
  slug: blacksky-stac-response
- name: Collection
  property_count: 12
  slug: blacksky-staccollection
- name: statusInfo
  property_count: 13
  slug: blacksky-status-info
- name: TaskingQuotation
  property_count: 13
  slug: blacksky-tasking-quotation
jsonld:
- class_count: 120
  name: Blacksky Context
  property_count: 164
  slug: blacksky-context
layout: provider
modified: '2026-05-24'
name: BlackSky
nav: Providers
network: true
overview: 'BlackSky publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Budgets API, Catalog API, Data management API, and 7 more. Tagged areas include Earth Observation, Satellite Imagery, Remote Sensing, Geospatial Intelligence, and Space.


  The BlackSky catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BlackSky''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, YouTube channel, engineering blog, and 38 more developer resources.'
plans:
- name: BlackSky Plans Pricing
  plan_count: 3
  slug: blacksky-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: BlackSky Rate Limits
  slug: blacksky-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: BlackSky API Rules
  rule_count: 72
  severity_counts:
    error: 56
    hint: 0
    info: 9
    warn: 7
  slug: blacksky-rules
scopes:
- name: BlackSky Scopes
  scope_count: 3
  slug: blacksky-scopes
  summary_line: 3 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.41
  coverage:
    artifact_dirs: 33
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 79.1
    developer_ergonomics: 43.6
    discoverability: 69.6
    operational_transparency: 33.3
  previous_composite: 56.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/blacksky/blacksky-2026-06-20T173337.png
security:
- kind: authentication
  name: BlackSky Authentication
  slug: blacksky-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: BlackSky Domain Security
  slug: blacksky-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: blacksky-create-order
  slug: blacksky-create-order
  url: https://artifacts.apis.io/blacksky/skills/blacksky-create-order.md
- name: blacksky-data-management-retrieve-items
  slug: blacksky-data-management-retrieve-items
  url: https://artifacts.apis.io/blacksky/skills/blacksky-data-management-retrieve-items.md
- name: blacksky-execute-processing
  slug: blacksky-execute-processing
  url: https://artifacts.apis.io/blacksky/skills/blacksky-execute-processing.md
- name: blacksky-search-catalog-images
  slug: blacksky-search-catalog-images
  url: https://artifacts.apis.io/blacksky/skills/blacksky-search-catalog-images.md
slug: blacksky
tags:
- Earth Observation
- Satellite Imagery
- Remote Sensing
- Geospatial Intelligence
- Space
- ISR
- Intelligence Surveillance Reconnaissance
- Tasking
- AI Analytics
- Object Detection
- Defense
- Monitoring
- Spectra
- Gen-3
- NYSE BKSY
website: https://blacksky.com
---
