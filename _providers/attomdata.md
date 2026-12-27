---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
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
    error_semantics: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ATTOM Agentic Access
  operation_count: 47
  slug: attomdata-agentic-access
  summary_line: 47 operations
api_count: 5
apis:
- baseURL: https://api.gateway.attomdata.com/propertyapi/v1.0.0
  baseurl_source: declared
  description: Combined assessment, AVM, and sales-transaction events.
  name: ATTOM All Events API
  slug: attomdata-all-events-api
- baseURL: https://api.gateway.attomdata.com/propertyapi/v1.0.0
  baseurl_source: declared
  description: Assessed value, tax liability, and assessment history.
  name: ATTOM Assessment API
  slug: attomdata-assessment-api
- baseURL: https://api.gateway.attomdata.com/propertyapi/v1.0.0
  baseurl_source: declared
  description: Automated Valuation Model — current AVM, AVM history, and rental AVM.
  name: ATTOM AVM API
  slug: attomdata-avm-api
- baseURL: https://api.gateway.attomdata.com
  baseurl_source: contract
  description: GeoJSON boundary polygons by geography identifier.
  name: ATTOM Boundary API
  slug: attomdata-boundary-api
- baseURL: https://api.gateway.attomdata.com/propertyapi/v1.0.0
  baseurl_source: declared
  description: Building permit records associated with a property.
  name: ATTOM Building Permits API
  slug: attomdata-building-permits-api
- baseURL: https://api.gateway.attomdata.com
  baseurl_source: contract
  description: Neighborhood community profile (demographics, crime, weather, commute).
  name: ATTOM Community API
  slug: attomdata-community-api
- baseURL: https://api.gateway.attomdata.com
  baseurl_source: contract
  description: Geographic hierarchy lookup from coordinates.
  name: ATTOM Hierarchy API
  slug: attomdata-hierarchy-api
- baseURL: https://api.gateway.attomdata.com/propertyapi/v1.0.0
  baseurl_source: declared
  description: Estimated home equity calculations.
  name: ATTOM Home Equity API
  slug: attomdata-home-equity-api
- baseURL: https://api.gateway.attomdata.com
  baseurl_source: contract
  description: Resolve a location by geoIdV4.
  name: ATTOM Location API
  slug: attomdata-location-api
- baseURL: https://api.gateway.attomdata.com
  baseurl_source: contract
  description: Lookup of state, county, CBSA, and geoID metadata.
  name: ATTOM Lookup API
  slug: attomdata-lookup-api
- baseURL: https://api.gateway.attomdata.com
  baseurl_source: contract
  description: Vector parcel boundary tiles.
  name: ATTOM Parcel Tiles API
  slug: attomdata-parcel-tiles-api
- baseURL: https://api.gateway.attomdata.com
  baseurl_source: contract
  description: Lookup of POI categories, lines of business, and industries.
  name: ATTOM POI Categories API
  slug: attomdata-poi-categories-api
- baseURL: https://api.gateway.attomdata.com
  baseurl_source: contract
  description: Search points of interest by point or address.
  name: ATTOM POI Search API
  slug: attomdata-poi-search-api
- baseURL: https://api.gateway.attomdata.com/propertyapi/v1.0.0
  baseurl_source: declared
  description: Pre-foreclosure status and notice records.
  name: ATTOM Pre-Foreclosure API
  slug: attomdata-pre-foreclosure-api
- baseURL: https://api.gateway.attomdata.com/propertyapi/v1.0.0
  baseurl_source: declared
  description: Property characteristics, ownership, mortgage, and address resolution.
  name: ATTOM Property API
  slug: attomdata-property-api
- baseURL: https://api.gateway.attomdata.com/propertyapi/v1.0.0
  baseurl_source: declared
  description: Sales transactions, sales history, and comparable sales.
  name: ATTOM Sale API
  slug: attomdata-sale-api
- baseURL: https://api.gateway.attomdata.com/propertyapi/v1.0.0
  baseurl_source: declared
  description: Aggregated sales trends for a geography.
  name: ATTOM Sales Trends API
  slug: attomdata-sales-trends-api
- baseURL: https://api.gateway.attomdata.com/propertyapi/v1.0.0
  baseurl_source: declared
  description: School assignments and attendance-zone associations.
  name: ATTOM School API
  slug: attomdata-school-api
artifact_total: 60
collections:
- collection_type: open
  name: ATTOM Area API
  slug: open-attom-area-api
- collection_type: open
  name: ATTOM Community API
  slug: open-attom-community-api
- collection_type: open
  name: ATTOM Parcel Tiles API
  slug: open-attom-parcel-tiles-api
- collection_type: open
  name: ATTOM POI API
  slug: open-attom-poi-api
- collection_type: open
  name: ATTOM Property API
  slug: open-attom-property-api
- collection_type: open
  name: ATTOM Area All Events API
  slug: open-attomdata-all-events-api
- collection_type: open
  name: ATTOM Area All Events Assessment API
  slug: open-attomdata-assessment-api
- collection_type: open
  name: ATTOM Area All Events AVM API
  slug: open-attomdata-avm-api
- collection_type: open
  name: ATTOM Area All Events Boundary API
  slug: open-attomdata-boundary-api
- collection_type: open
  name: ATTOM Area All Events Building Permits API
  slug: open-attomdata-building-permits-api
- collection_type: open
  name: ATTOM Area All Events Community API
  slug: open-attomdata-community-api
- collection_type: open
  name: ATTOM Area All Events Hierarchy API
  slug: open-attomdata-hierarchy-api
- collection_type: open
  name: ATTOM Area All Events Home Equity API
  slug: open-attomdata-home-equity-api
- collection_type: open
  name: ATTOM Area All Events Location API
  slug: open-attomdata-location-api
- collection_type: open
  name: ATTOM Area All Events Lookup API
  slug: open-attomdata-lookup-api
- collection_type: open
  name: ATTOM Area All Events Parcel Tiles API
  slug: open-attomdata-parcel-tiles-api
- collection_type: open
  name: ATTOM Area All Events POI Categories API
  slug: open-attomdata-poi-categories-api
- collection_type: open
  name: ATTOM Area All Events POI Search API
  slug: open-attomdata-poi-search-api
- collection_type: open
  name: ATTOM Area All Events Pre-Foreclosure API
  slug: open-attomdata-pre-foreclosure-api
- collection_type: open
  name: ATTOM Area All Events Property API
  slug: open-attomdata-property-api
- collection_type: open
  name: ATTOM Area All Events Sale API
  slug: open-attomdata-sale-api
- collection_type: open
  name: ATTOM Area All Events Sales Trends API
  slug: open-attomdata-sales-trends-api
- collection_type: open
  name: ATTOM Area All Events School API
  slug: open-attomdata-school-api
common:
- group: build
  href: https://artifacts.apis.io/attomdata/packages/attomdata-packages.yml
  title: ''
  type: Packages
  url: packages/attomdata-packages.yml
- group: design
  href: https://artifacts.apis.io/attomdata/rules/attomdata-rules.yml
  title: ''
  type: Spectral
  url: rules/attomdata-rules.yml
- group: design
  href: https://artifacts.apis.io/attomdata/rules/attomdata-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/attomdata-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/attomdata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/attomdata/data-model/attomdata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/attomdata-data-model.yml
- group: design
  href: https://artifacts.apis.io/attomdata/errors/attomdata-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/attomdata-problem-types.yml
- group: design
  href: https://artifacts.apis.io/attomdata/conformance/attomdata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/attomdata-conformance.yml
- group: agent
  href: https://artifacts.apis.io/attomdata/llms/attomdata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/attomdata-llms.txt
- group: agent
  href: https://artifacts.apis.io/attomdata/well-known/attomdata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/attomdata-well-known.yml
- group: other
  href: https://artifacts.apis.io/attomdata/hosts/attomdata-hosts.yml
  title: ''
  type: Hosts
  url: hosts/attomdata-hosts.yml
- group: build
  href: https://artifacts.apis.io/attomdata/integrations/attomdata-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/attomdata-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/attomdata/vendors/attomdata-vendors.yml
  title: ''
  type: Vendors
  url: vendors/attomdata-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.attomdata.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.attomdata.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.attomdata.com/news/most-recent/20743-2/
- group: company
  title: ''
  type: Website
  url: https://www.attomdata.com
- group: other
  href: https://artifacts.apis.io/attomdata/capabilities/attomdata-capability-edges.yml
  title: ATTOM Business Capability Map
  type: CapabilityMap
  url: capabilities/attomdata-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/attomdata/agentic-access/attomdata-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/attomdata-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/attomdata/security/attomdata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/attomdata-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/attomdata/authentication/attomdata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/attomdata-authentication.yml
- group: start
  title: ATTOM Home
  type: Portal
  url: https://www.attomdata.com/
- group: start
  title: ATTOM Developer Platform
  type: DeveloperPortal
  url: https://api.developer.attomdata.com/
- group: docs
  title: ATTOM API Documentation
  type: Documentation
  url: https://api.developer.attomdata.com/docs
- group: docs
  title: ATTOM Developer Guides
  type: Documentation
  url: https://api.developer.attomdata.com/docs/guides
- group: start
  title: Sign Up — Free 30-Day Trial
  type: Signup
  url: https://api.developer.attomdata.com/signup
- group: start
  title: Developer Login
  type: Login
  url: https://api.developer.attomdata.com/login
- group: docs
  title: Property Data API
  type: Documentation
  url: https://www.attomdata.com/solutions/property-data-api/
- group: docs
  title: Bulk Data Licensing
  type: Documentation
  url: https://www.attomdata.com/solutions/bulk-data-licensing/
- group: docs
  title: Cloud Data Delivery (Snowflake, Databricks, MCP)
  type: Documentation
  url: https://www.attomdata.com/solutions/cloud-delivery/
- group: docs
  title: All Data Categories
  type: Documentation
  url: https://www.attomdata.com/data/
- group: company
  title: ATTOM Insights (Blog)
  type: Blog
  url: https://www.attomdata.com/news/most-recent/
- group: docs
  title: White Papers
  type: Documentation
  url: https://www.attomdata.com/insights/white-papers/
- group: docs
  title: Webinars
  type: Documentation
  url: https://www.attomdata.com/webinars/
- group: docs
  title: Glossary
  type: Documentation
  url: https://www.attomdata.com/glossary/
- group: operate
  title: Contact ATTOM
  type: Support
  url: https://www.attomdata.com/contact-us/
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/attomdata
- group: company
  title: X / Twitter
  type: Twitter
  url: https://twitter.com/attomdata
- group: company
  title: Facebook
  type: Facebook
  url: https://www.facebook.com/attomdata
- group: build
  title: ATTOM GitHub Org
  type: GitHub
  url: https://github.com/AttomDataSolutions
- group: build
  title: Postman Collections — Property and Area APIs
  type: Postman
  url: https://github.com/AttomDataSolutions/postman-collections
- group: build
  title: Sample Code Repository (PHP)
  type: SDKs
  url: https://github.com/AttomDataSolutions/Sample_Code
- group: build
  title: School Sample Code (PHP)
  type: SDKs
  url: https://github.com/AttomDataSolutions/School_Sample_Code
- group: build
  title: POI Sample Code (PHP)
  type: SDKs
  url: https://github.com/AttomDataSolutions/POI_Sample_Code
- group: build
  title: Community Sample Code (PHP)
  type: SDKs
  url: https://github.com/AttomDataSolutions/Community_Sample_Code
- group: operate
  title: ''
  type: ContactEmail
  url: mailto:datacustomercare@attomdata.com
- group: commercial
  href: https://artifacts.apis.io/attomdata/plans/attomdata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/attomdata-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/attomdata/rate-limits/attomdata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/attomdata-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/attomdata/finops/attomdata-finops.yml
  title: ''
  type: FinOps
  url: finops/attomdata-finops.yml
- group: design
  href: https://artifacts.apis.io/attomdata/vocabulary/attomdata-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/attomdata-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/attomdata/rules/attomdata-rules.yml
  title: ''
  type: SpectralRules
  url: rules/attomdata-rules.yml
- group: docs
  title: MCP Documentation
  type: MCPDocumentation
  url: https://www.attomdata.com/news/company-news/delivery-solutions/connecting-ai-agents-to-property-data-with-mcp/
coverage:
  checked: '2026-12-07'
  detail: API documentation pages return JavaScript-rendered HTML shells, preventing machine-readable spec retrieval.
  evidence:
  - status: 200
    url: https://cloud.attomdata.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25'
description: ATTOM is the premier provider of AI‑ready property and real estate data, offering a one‑stop shop for premium property information with flexible delivery solutions. Its APIs deliver assessments, automated valuation models, sales and transaction history, building permits, foreclosures, owner and boundary data, school and community attributes, and property events, supporting AI agents, cloud delivery, and bulk licensing.
examples:
- key_count: 3
  name: Attom Area Hierarchy Example
  slug: attom-area-hierarchy-example
- key_count: 3
  name: Attom Community Neighborhood Example
  slug: attom-community-neighborhood-example
- key_count: 3
  name: Attom Poi Search Example
  slug: attom-poi-search-example
- key_count: 3
  name: Attom Property Detail Example
  slug: attom-property-detail-example
finops:
- has_sources: true
  method: generated
  name: ATTOM Finops
  primary_unit: ''
  service_category: ''
  slug: attomdata-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/attomdata.png
json_schemas:
- name: ATTOM Area
  property_count: 8
  slug: attom-area
- name: ATTOM Assessment
  property_count: 5
  slug: attom-assessment
- name: ATTOM AVM
  property_count: 3
  slug: attom-avm
- name: ATTOM Community
  property_count: 6
  slug: attom-community
- name: ATTOM Property
  property_count: 8
  slug: attom-property
- name: ATTOM Sale
  property_count: 5
  slug: attom-sale
jsonld:
- class_count: 0
  name: Attomdata Context
  property_count: 10
  slug: attomdata-context
layout: provider
modified: '2026-09-15'
name: ATTOM
nav: Providers
network: true
overview: 'ATTOM publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including All Events API, Assessment API, AVM API, and 15 more. Tagged areas include Real Estate, Property Data, Property Intelligence, Mortgage, and AVM.


  The ATTOM catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  ATTOM''s developer surface includes authentication, developer portal, documentation, signup flow, engineering blog, support, GitHub presence, and 44 more developer resources.'
plans:
- name: ATTOM Plans Pricing
  plan_count: 4
  slug: attomdata-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: ATTOM Rate Limits
  slug: attomdata-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ATTOM — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: attomdata-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: ATTOM API Rules
  rule_count: 10
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 3
  slug: attomdata-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 16.6
      score: 18.8
      weight: 0.15
    base: 52.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.63
  coverage:
    artifact_dirs: 35
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 45.5
    contract_quality: 74.0
    developer_ergonomics: 64.4
    discoverability: 80.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/attomdata/attomdata-2026-06-20T172541.png
security:
- kind: authentication
  name: ATTOM Authentication
  slug: attomdata-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ATTOM Domain Security
  slug: attomdata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: attomdata
tags:
- Real Estate
- Property Data
- Property Intelligence
- Mortgage
- AVM
- Foreclosure
- Transaction
- Owner Data
- Building Permits
- Geospatial
- Boundaries
- Demographics
- Neighborhood
- POI
- Insurance
- PropTech
website: https://www.attomdata.com
---
