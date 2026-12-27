---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Altruistiq Agentic Access
  operation_count: 44
  slug: altruistiq-agentic-access
  summary_line: 44 operations · 29 acting
api_count: 1
apis:
- baseURL: https://app.altruistiq.com/api/public/v1
  baseurl_source: declared
  description: '### Altruistiq’s Export API enables you to: - Export corporate data Exporting data is a key part of the Altruistiq platform. It allows you to take your data and use it in other systems, or to share it'
  name: Altruistiq Export API
  phrasing_intents:
  - id: createExport
    intent: Start an export of activity data
    question: How do I export my activity data for emissions reporting?
  - id: getDownloadUrls
    intent: Get download URLs for an export
    question: Where do I download the exported file once it's ready?
  phrasing_ops: 2
  slug: altruistiq-export-api
- baseURL: https://app.altruistiq.com/api/public/v1
  baseurl_source: declared
  description: 'Altruistiq''s Facility API enables you to: - Create new facilities in bulk - Update existing facility persistent properties - Update facility version - Create new facility version - Delete facility ver'
  name: Altruistiq Facility API
  phrasing_intents:
  - id: FacilitiesPublicController.getFacilities
    intent: List facilities
    question: Which facilities does my organization have?
  - id: FacilitiesPublicController.getFacility
    intent: Get a facility
    question: What are the details of one facility?
  - id: FacilitiesPublicController.deleteFacility
    intent: Delete a facility and all its versions
    question: How do I delete a facility and every version of it?
  - id: FacilitiesPublicController.getFacilityVersion
    intent: Get a facility version
    question: What did a facility look like in a past version?
  - id: FacilitiesPublicController.deleteFacilityVersion
    intent: Delete a facility version
    question: Can I delete just one version of a facility?
  - id: FacilitiesPublicController.updateFacilityVersion
    intent: Update a facility version
    question: Can I change the address or capacity of a facility version?
  - id: FacilitiesPublicController.bulkInsertFacilities
    intent: Create facilities in bulk
    question: Can I create many facilities in one request?
  - id: FacilitiesPublicController.updateFacilityPersistent
    intent: Update a facility's persistent properties
    question: Can I change a facility's tags or internal ID?
  phrasing_ops: 10
  slug: altruistiq-facility-api
- baseURL: https://app.altruistiq.com/api/public/v1
  baseurl_source: declared
  description: 'Altruistiq''s Location API enables you to: - Get a list of countries with their alpha_2 codes and names - Get country subdivisions for a specific country by its alpha-2 code'
  name: Altruistiq Location API
  phrasing_intents:
  - id: LocationController.getCountries
    intent: List countries with codes
    question: Which countries are available for emissions reporting?
  - id: LocationController.getCountrySubdivisions
    intent: List a country's subdivisions
    question: What states or provinces does a country have?
  phrasing_ops: 2
  slug: altruistiq-location-api
- baseURL: https://app.altruistiq.com/api/public/v1
  baseurl_source: declared
  description: 'Altruistiq''s Organization API enables you to: - Get organization details and business units The organization API provides access to organizational structure data including the root organization and it'
  name: Altruistiq Organization API
  phrasing_intents:
  - id: OrganizationPublicController.getOrganization
    intent: List my organization and its business units
    question: Which organization and business units does Altruistiq see for my account?
  phrasing_ops: 1
  slug: altruistiq-organization-api
- baseURL: https://app.altruistiq.com/api/public/v1
  baseurl_source: declared
  description: '### Altruistiq’s Product API enables you to: - Create new products - Update existing products - Delete products - Get a list of products - All the above in bulk'
  name: Altruistiq Product API
  phrasing_intents:
  - id: PublicProductController.createProduct
    intent: Create a product
    question: How do I add a new product with its declared unit and weight?
  - id: PublicProductsController.bulkGetProducts
    intent: List products
    question: Which products are available in the public product catalog?
  - id: PublicProductsController.bulkUpdateProducts
    intent: Update products in bulk
    question: Can I change several products' declared units or weights in one request?
  - id: PublicProductsController.bulkDeleteProducts
    intent: Delete products in bulk
    question: Can I delete several products at once?
  - id: PublicProductController.getProduct
    intent: Get a product
    question: What are the declared unit and weight of a product?
  - id: PublicProductController.updateProduct
    intent: Update a product
    question: Can I change a product's declared unit or weight?
  - id: PublicProductController.deleteProduct
    intent: Delete a product
    question: What happens to related structures when I delete a product?
  - id: PublicProductsController.bulkCreateProducts
    intent: Create products in bulk
    question: Can I add many products in one request?
  phrasing_ops: 8
  slug: altruistiq-product-api
- baseURL: https://app.altruistiq.com/api/public/v1
  baseurl_source: declared
  description: '### Altruistiq’s Product Structure API enables you to: - Create new product structures - Update existing product structures - Delete product structures - Get a list of all product structures - All the'
  name: Altruistiq Product structure API
  phrasing_intents:
  - id: PublicStructureController.createSingleStructure
    intent: Create a product structure
    question: How do I record the production structure of a product at a facility?
  - id: PublicStructureController.getSingleStructure
    intent: Get a product structure
    question: What facility and route does a product structure use?
  - id: PublicStructureController.updateSingleStructure
    intent: Update a product structure's route
    question: Can I change the route description of a structure?
  - id: PublicStructureController.deleteSingleStructure
    intent: Delete a product structure
    question: Can I delete a product structure and its inputs?
  - id: PublicStructuresController.bulkCreateStructures
    intent: Create product structures in bulk for a product
    question: Can I create several product structures for one product in one call?
  - id: PublicStructuresController.bulkGetStructures
    intent: List a product's structures
    question: Which production structures exist for a product?
  - id: PublicStructuresController.bulkUpdateStructures
    intent: Update several product structures
    question: Can I change the route descriptions of many structures in one call?
  - id: PublicStructuresController.bulkDeleteStructures
    intent: Delete several product structures
    question: Can I delete all structures of a product at once?
  phrasing_ops: 8
  slug: altruistiq-product-structure-api
- baseURL: https://app.altruistiq.com/api/public/v1
  baseurl_source: declared
  description: '### Altruistiq’s Product Structure API enables you to: - Create new product structure inputs - Update existing product structure inputs - Delete product structure inputs - Get a list of all product st'
  name: Altruistiq Product structure inputs API
  phrasing_intents:
  - id: PublicStructureInputController.createSingleStructureInput
    intent: Create a product structure input
    question: How do I record a single material or packaging input for a product structure?
  - id: PublicStructureInputController.getSingleStructureInput
    intent: Get a product structure input
    question: What weight and supplier does one product structure input have?
  - id: PublicStructureInputController.updateSingleStructureInput
    intent: Update a product structure input
    question: Can I update the supplier country on a product structure input?
  - id: PublicStructureInputController.deleteSingleStructureInput
    intent: Delete a product structure input
    question: How do I remove one input from a product structure?
  - id: PublicStructureInputsController.bulkCreateStructureInputs
    intent: Create inputs in a structure
    question: How do I add several inputs to one product structure at once?
  - id: PublicStructureInputsController.bulkGetStructureInputs
    intent: List inputs of a product structure
    question: Which inputs make up a product structure?
  - id: PublicStructureInputsController.bulkUpdateStructureInputs
    intent: Update inputs in a structure
    question: Can I change weights on many inputs of one structure at once?
  - id: PublicStructureInputsController.bulkDeleteStructureInputs
    intent: Delete inputs from a structure
    question: How do I remove several inputs from one product structure?
  phrasing_ops: 9
  slug: altruistiq-product-structure-inputs-api
- baseURL: https://app.altruistiq.com/api/public/v1
  baseurl_source: declared
  description: 'The Altruistiq API uses TLS and follows the OAuth 2.0 Client credentials flow as per [RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-4.4) ### Generating `client_id` and `client_secret'
  name: Altruistiq Security API
  phrasing_intents:
  - id: getOauth2Token
    intent: Get an access token for private API areas
    question: How do I get an access token to call the private API?
  phrasing_ops: 1
  slug: altruistiq-security-api
- baseURL: https://app.altruistiq.com/api/public/v1
  baseurl_source: declared
  description: '### Altruistiq’s datasource API enables you to: - Create new datasources - Manage existing datasources (read, update) - Upload data to a datasource A datasource is the place where you will share a sin'
  name: Altruistiq Data Source API
  phrasing_intents:
  - id: startMultipartUpload
    intent: Start a multipart upload for a datasource
    question: How do I begin a multipart upload to a datasource?
  - id: uploadFile
    intent: Upload a part of a file to a datasource
    question: How do I upload a chunk of a file to a datasource?
  - id: completeFileUpload
    intent: Complete a multipart file upload
    question: How do I finish a multipart upload and get the file?
  phrasing_ops: 3
  slug: altruistiq-data-source-api
artifact_total: 56
collections:
- collection_type: open
  name: Altruistiq Datasource API
  slug: open-altruistiq-datasource-api
- collection_type: open
  name: Altruistiq Datasource Export API
  slug: open-altruistiq-export-api
- collection_type: open
  name: Altruistiq Datasource Facility API
  slug: open-altruistiq-facility-api
- collection_type: open
  name: Altruistiq Datasource Location API
  slug: open-altruistiq-location-api
- collection_type: open
  name: Altruistiq Datasource Organization API
  slug: open-altruistiq-organization-api
- collection_type: open
  name: Altruistiq Datasource Product API
  slug: open-altruistiq-product-api
- collection_type: open
  name: Altruistiq Datasource Product structure API
  slug: open-altruistiq-product-structure-api
- collection_type: open
  name: Altruistiq Datasource Product structure inputs API
  slug: open-altruistiq-product-structure-inputs-api
- collection_type: open
  name: Altruistiq Datasource Security API
  slug: open-altruistiq-security-api
- collection_type: open
  name: Altruistiq Datasource API
  slug: open-altruistiq
common:
- group: agent
  href: https://artifacts.apis.io/altruistiq/agentic-access/altruistiq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/altruistiq-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/altruistiq/security/altruistiq-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/altruistiq-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/altruistiq/security/altruistiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altruistiq-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/altruistiq/authentication/altruistiq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/altruistiq-authentication.yml
- group: auth
  href: https://artifacts.apis.io/altruistiq/scopes/altruistiq-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/altruistiq-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.altruistiq.com
- group: start
  title: ''
  type: Portal
  url: https://www.altruistiq.com/platform/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.altruistiq.com
- group: other
  title: ''
  type: Platform
  url: https://app.altruistiq.com
- group: start
  title: ''
  type: Signup
  url: https://www.altruistiq.com/get-in-touch
- group: other
  title: ''
  type: Company
  url: https://www.altruistiq.com/company
- group: company
  title: ''
  type: Careers
  url: https://www.altruistiq.com/careers
- group: company
  title: ''
  type: Blog
  url: https://www.altruistiq.com/insights
- group: other
  title: ''
  type: Customers
  url: https://www.altruistiq.com/customers
- group: other
  title: ''
  type: Capabilities
  url: https://www.altruistiq.com/data-capabilities
- group: other
  title: Corporate Carbon Footprint
  type: Solutions
  url: https://www.altruistiq.com/solutions/corporate-carbon-footprint
- group: other
  title: Product Carbon Footprint
  type: Solutions
  url: https://www.altruistiq.com/solutions/product-carbon-footprint
- group: other
  title: Supply Chain Decarbonisation
  type: Solutions
  url: https://www.altruistiq.com/solutions/supply-chain-decarbonisation
- group: other
  title: Evie AI
  type: Solutions
  url: https://www.altruistiq.com/evie
- group: auth
  title: ''
  type: Security
  url: https://www.altruistiq.com/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.altruistiq.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.altruistiq.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.altruistiq.com/terms-of-service
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/altruistiq
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/altruistiq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/altruistiq
- group: other
  title: PACT Pathfinder Framework
  type: Standards
  url: https://www.carbon-transparency.org
- group: other
  title: ISO 14064-1
  type: Standards
  url: https://www.iso.org/standard/66453.html
- group: other
  title: GHG Protocol
  type: Standards
  url: https://ghgprotocol.org
- group: other
  title: SBTi
  type: Standards
  url: https://sciencebasedtargets.org
- group: other
  title: CSRD
  type: Standards
  url: https://finance.ec.europa.eu/capital-markets-union-and-financial-markets/company-reporting-and-auditing/company-reporting/corporate-sustainability-reporting_en
- group: commercial
  href: https://artifacts.apis.io/altruistiq/plans/altruistiq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/altruistiq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/altruistiq/rate-limits/altruistiq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/altruistiq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/altruistiq/finops/altruistiq-finops.yml
  title: ''
  type: FinOps
  url: finops/altruistiq-finops.yml
- group: other
  href: https://artifacts.apis.io/altruistiq/compliance/altruistiq-compliance.yml
  title: ''
  type: Attestations
  url: compliance/altruistiq-compliance.yml
created: '2026-05-25'
description: Altruistiq is a London-based climate intelligence platform for food and beverage and other FMCG enterprises managing complex supply chains. The platform unifies corporate carbon footprint reporting, product carbon footprint (PCF) calculation, and supplier engagement on a single ISO 14064-1 assured calculation engine, drawing raw operational data from finance, procurement, and supply chain systems to produce activity-based Scope 1, 2, and 3 emissions measurements. Altruistiq exposes a public Datasource API and a PACT-conformant Product Carbon Footprint data exchange API (OAuth 2.0 client credentials) for uploading activity data, managing products, bills of materials, facilities, and exporting calculated emissions. Customers include Starbucks, Kraft Heinz, Huel, Nando's, Octopus Energy, and other FMCG and food and beverage brands.
examples:
- key_count: 3
  name: Altruistiq Create Export Example
  slug: altruistiq-create-export-example
- key_count: 3
  name: Altruistiq Create Product Example
  slug: altruistiq-create-product-example
- key_count: 3
  name: Altruistiq Get Export Example
  slug: altruistiq-get-export-example
- key_count: 3
  name: Altruistiq Oauth Token Example
  slug: altruistiq-oauth-token-example
features:
- Unified platform for corporate carbon footprint, product carbon footprint, and supplier decarbonisation programs
- ISO 14064-1 assured calculation engine across Scope 1, 2, and 3 emissions
- Public Datasource API for multipart upload of activity data into named datasources
- Public PACT API for PACT/Pathfinder-conformant Product Carbon Footprint data exchange
- OAuth 2.0 Client Credentials authentication against /api/public/v1/oauth2/token
- Corporate emissions Export API with filterable downloads and a documented 40-plus field data dictionary
- Bulk and single-record CRUD for Products, Product Structures (BOMs), and Product Structure Inputs
- Facility management with versioning (versioned facility records, persistent properties, facility types)
- Location reference endpoints for ISO countries and country subdivisions
- Organization endpoint exposing business units for multi-entity reporting
- 220,000+ curated emissions factors database for food and beverage, refreshed quarterly
- Ingredient-level Product Carbon Footprint calculation at scale
- Evie AI agent for climate data automation, analysis, and advisory
- Spreadsheet-style analytics workspace for modelling and dashboarding
- Supplier engagement and primary data collection workflows for Scope 3 accuracy
- Designed for CSRD, SBTi/CDP, eco-design, on-pack claims, and B2B PCF reporting use cases
- SOC 2 and ISO 27001 certified
- Customers include Starbucks, Kraft Heinz, Huel, Nando's, Urban Outfitters, Octopus Energy
finops:
- has_sources: true
  method: generated
  name: Altruistiq Finops
  primary_unit: organization
  service_category: Sustainability and ESG
  slug: altruistiq-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/altruistiq.png
json_schemas:
- name: Altruistiq Emission Record
  property_count: 13
  slug: altruistiq-emission-record
- name: Altruistiq Facility
  property_count: 8
  slug: altruistiq-facility
- name: Altruistiq Product
  property_count: 9
  slug: altruistiq-product
json_structures:
- name: Altruistiq Product Structure
  property_count: 0
  slug: altruistiq-product-structure
jsonld:
- class_count: 0
  name: Altruistiq Context
  property_count: 14
  slug: altruistiq-context
layout: provider
modified: '2026-05-25'
name: Altruistiq
nav: Providers
network: true
overview: 'Altruistiq publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Export API, Facility API, Location API, and 6 more. Tagged areas include Sustainability, Climate, Carbon Accounting, Emissions, and Greenhouse Gas.


  The Altruistiq catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Altruistiq''s developer surface includes authentication, developer portal, documentation, signup flow, engineering blog, and 30 more developer resources.'
plans:
- name: Altruistiq Plans Pricing
  plan_count: 4
  slug: altruistiq-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Altruistiq Rate Limits
  slug: altruistiq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Altruistiq — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: altruistiq-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Altruistiq API Rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 6
  slug: altruistiq-rules
scopes:
- name: Altruistiq Scopes
  scope_count: 0
  slug: altruistiq-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 13.2
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.95
  coverage:
    artifact_dirs: 26
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 27.3
    contract_quality: 72.4
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/altruistiq/altruistiq-2026-06-20T171616.png
security:
- kind: authentication
  name: Altruistiq Authentication
  slug: altruistiq-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Altruistiq Domain Security
  slug: altruistiq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Altruistiq Trust Center
  slug: altruistiq-trust-center
  summary_line: SOC 2, ISO 27001
slug: altruistiq
tags:
- Sustainability
- Climate
- Carbon Accounting
- Emissions
- Greenhouse Gas
- Scope 3
- Product Carbon Footprint
- Corporate Carbon Footprint
- Supply Chain
- Consumer Packaged Goods
- Food and Beverage
- ESG
- CSRD
- SBTi
- PACT
- Sustainability Intelligence
website: https://www.altruistiq.com
---
