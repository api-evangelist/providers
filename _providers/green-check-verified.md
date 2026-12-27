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
  - rate-limits
  - security
  - sandbox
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Green Check Verified Agentic Access
  operation_count: 49
  slug: green-check-verified-agentic-access
  summary_line: 49 operations · 12 acting
api_count: 1
apis:
- baseURL: https://prod-api.greencheckverified.com
  baseurl_source: declared
  description: The Authentication API from Green Check Verified — 1 operation(s) for authentication.
  name: Green Check Verified Authentication API
  phrasing_intents:
  - id: get-token
    intent: Get a bearer token for the API
    question: How do I get a bearer token to call the Green Check API?
  phrasing_ops: 1
  slug: green-check-verified-authentication-api
- baseURL: https://prod-api.greencheckverified.com
  baseurl_source: declared
  description: The CRB API from Green Check Verified — 1 operation(s) for crb.
  name: Green Check Verified CRB API
  phrasing_intents:
  - id: get-crb
    intent: Get a criminal record check
    question: How do I look up a criminal record check by its ID?
  phrasing_ops: 1
  slug: green-check-verified-crb-api
- baseURL: https://prod-api.greencheckverified.com
  baseurl_source: declared
  description: The CRB Customers API from Green Check Verified — 3 operation(s) for crb customers.
  name: Green Check Verified CRB Customers API
  phrasing_intents:
  - id: get-crb-customers
    intent: List customers on a CRB
    question: Which customers are on a particular CRB?
  - id: get-crb-customer-by-id
    intent: Get a CRB customer
    question: How do I look up one customer on a CRB by ID?
  - id: get-crb-customers-search
    intent: Search customers on a CRB
    question: Can I find a CRB customer by phone number?
  phrasing_ops: 3
  slug: green-check-verified-crb-customers-api
- baseURL: https://prod-api.greencheckverified.com
  baseurl_source: declared
  description: The CRB Documents API from Green Check Verified — 1 operation(s) for crb documents.
  name: Green Check Verified CRB Documents API
  phrasing_intents:
  - id: get-crb-document-download-link
    intent: Get a download link for a CRB document
    question: How do I download a document attached to a CRB check?
  phrasing_ops: 1
  slug: green-check-verified-crb-documents-api
- baseURL: https://prod-api.greencheckverified.com
  baseurl_source: declared
  description: The CRB Info API from Green Check Verified — 2 operation(s) for crb info.
  name: Green Check Verified CRB Info API
  phrasing_intents:
  - id: get-crb-info
    intent: Get a service provider's CRB
    question: What are the business details of a service provider's CRB?
  - id: update-crb-info
    intent: Update a CRB's business details
    question: How do I change the address or phone number on a CRB?
  - id: generate-crb-access-creds
    intent: Generate access credentials for a CRB
    question: How do I get API access credentials for a CRB?
  phrasing_ops: 3
  slug: green-check-verified-crb-info-api
- baseURL: https://prod-api.greencheckverified.com
  baseurl_source: declared
  description: The CRB Inventory API from Green Check Verified — 3 operation(s) for crb inventory.
  name: Green Check Verified CRB Inventory API
  phrasing_intents:
  - id: get-crb-inventory
    intent: List inventory for a CRB
    question: What stock does a CRB hold?
  - id: get-crb-inventory-by-id
    intent: Get one CRB inventory record
    question: How do I look up a single inventory record for a CRB?
  - id: get-crb-inventory-by-location
    intent: List inventory for a location
    question: What stock is held at a particular location of a CRB?
  phrasing_ops: 3
  slug: green-check-verified-crb-inventory-api
- baseURL: https://prod-api.greencheckverified.com
  baseurl_source: declared
  description: The CRB Inventory Locations API from Green Check Verified — 2 operation(s) for crb inventory locations.
  name: Green Check Verified CRB Inventory Locations API
  phrasing_intents:
  - id: get-crb-inventory-locations
    intent: List inventory locations for a CRB
    question: Which inventory locations does a CRB have?
  - id: get-crb-inventory-location-by-id
    intent: Get one CRB inventory location
    question: What are the details of a single inventory location?
  phrasing_ops: 2
  slug: green-check-verified-crb-inventory-locations-api
- baseURL: https://prod-api.greencheckverified.com
  baseurl_source: declared
  description: The CRB Products API from Green Check Verified — 3 operation(s) for crb products.
  name: Green Check Verified CRB Products API
  phrasing_intents:
  - id: get-crb-products
    intent: List a CRB's products
    question: What products are available in a CRB?
  - id: get-crb-products-by-barcode
    intent: Look up a CRB product by barcode
    question: Which product has a given barcode in a CRB?
  - id: get-crb-product-by-id
    intent: Get a CRB product by ID
    question: How do I fetch one product record from a CRB?
  phrasing_ops: 3
  slug: green-check-verified-crb-products-api
- baseURL: https://prod-api.greencheckverified.com
  baseurl_source: declared
  description: The CRB Sales API from Green Check Verified — 1 operation(s) for crb sales.
  name: Green Check Verified CRB Sales API
  phrasing_intents:
  - id: get-crb-sales
    intent: Get CRB sales for a service provider
    question: How do I see the sales for a service provider's CRB?
  phrasing_ops: 1
  slug: green-check-verified-crb-sales-api
- baseURL: https://prod-api.greencheckverified.com
  baseurl_source: declared
  description: The CRB Templates API from Green Check Verified — 3 operation(s) for crb templates.
  name: Green Check Verified CRB Templates API
  phrasing_intents:
  - id: get-crb-onboarding-template
    intent: Get a CRB's onboarding template
    question: What documents does a CRB require for a service provider's onboarding?
  - id: put-crb-onboarding-document
    intent: Add a document to an onboarding requirement
    question: How do I upload a signed form to an onboarding requirement?
  - id: update-crb-onboarding-document
    intent: Update an onboarding document's status
    question: How do I mark an uploaded document as reviewed?
  - id: delete-crb-onboarding-document
    intent: Delete an onboarding document
    question: How do I remove a document from an onboarding requirement?
  phrasing_ops: 4
  slug: green-check-verified-crb-templates-api
- baseURL: https://prod-api.greencheckverified.com
  baseurl_source: declared
  description: The Customers API from Green Check Verified — 2 operation(s) for customers.
  name: Green Check Verified Customers API
  phrasing_intents:
  - id: get-customers
    intent: List customers of a credit reference bureau
    question: Which customers are registered with a particular credit reference bureau?
  - id: get-customer-by-id
    intent: Get one customer of a credit reference bureau
    question: How do I look up a single customer record by ID?
  phrasing_ops: 2
  slug: green-check-verified-customers-api
- baseURL: https://prod-api.greencheckverified.com
  baseurl_source: declared
  description: The Documents API from Green Check Verified — 2 operation(s) for documents.
  name: Green Check Verified Documents API
  phrasing_intents:
  - id: get-documents
    intent: List documents for a CRB
    question: What documents are on file for a CRB?
  - id: get-document-by-id
    intent: Get one document on a CRB
    question: Can I fetch a single document from a CRB by its id?
  phrasing_ops: 2
  slug: green-check-verified-documents-api
- baseURL: https://prod-api.greencheckverified.com
  baseurl_source: declared
  description: The Inventory API from Green Check Verified — 3 operation(s) for inventory.
  name: Green Check Verified Inventory API
  phrasing_intents:
  - id: get-inventory
    intent: List inventory for a CRB
    question: What stock does a CRB have across all its locations?
  - id: get-inventory-by-id
    intent: Get one inventory record for a CRB
    question: How do I look up a single item in a CRB's inventory by its ID?
  - id: get-inventory-by-location
    intent: List inventory at a CRB location
    question: What stock is held at a specific location of a CRB?
  phrasing_ops: 3
  slug: green-check-verified-inventory-api
- baseURL: https://prod-api.greencheckverified.com
  baseurl_source: declared
  description: The Inventory Locations API from Green Check Verified — 2 operation(s) for inventory locations.
  name: Green Check Verified Inventory Locations API
  phrasing_intents:
  - id: get-inventory-locations
    intent: List inventory locations for a CRB
    question: Which inventory locations are set up for a CRB?
  - id: get-inventory-location-by-id
    intent: Get one inventory location
    question: How do I look up a single inventory location by ID?
  phrasing_ops: 2
  slug: green-check-verified-inventory-locations-api
- baseURL: https://prod-api.greencheckverified.com
  baseurl_source: declared
  description: The Products API from Green Check Verified — 3 operation(s) for products.
  name: Green Check Verified Products API
  phrasing_intents:
  - id: get-products
    intent: List products for a CRB
    question: Which products are available for a CRB?
  - id: get-products-by-barcode
    intent: Look up a product by barcode
    question: How do I find a product using its barcode?
  - id: get-product-by-id
    intent: Get a product record by ID
    question: What does a specific product record contain?
  phrasing_ops: 3
  slug: green-check-verified-products-api
- baseURL: https://prod-api.greencheckverified.com
  baseurl_source: declared
  description: The Sales API from Green Check Verified — 1 operation(s) for sales.
  name: Green Check Verified Sales API
  phrasing_intents:
  - id: get-sales
    intent: Get CRB sales for a date range
    question: Can I pull sales for a CRB between two dates?
  phrasing_ops: 1
  slug: green-check-verified-sales-api
- baseURL: https://prod-api.greencheckverified.com
  baseurl_source: declared
  description: The Service Provider API from Green Check Verified — 7 operation(s) for service provider.
  name: Green Check Verified Service Provider API
  phrasing_intents:
  - id: get-service-provider
    intent: Get a service provider
    question: What details are stored for a cannabis service provider?
  - id: get-service-provider-crbs
    intent: List a service provider's CRBs
    question: Which cannabis retail businesses are connected to my service provider?
  - id: create-crb-for-service-provider
    intent: Onboard a cannabis retail business
    question: How do I add a new cannabis retail business to my service provider?
  - id: get-service-provider-pos-credentials-schema
    intent: Get the POS credentials schema
    question: What POS credentials does a cannabis retail business need to provide?
  - id: get-service-provider-licenses-search
    intent: Search a service provider's cannabis licenses
    question: Can I find a cannabis license by license number for my service provider?
  - id: get-service-provider-onboarding-templates
    intent: List a service provider's onboarding templates
    question: What onboarding templates does a service provider have?
  - id: get-crbs-by-ein
    intent: Find a cannabis retail business by EIN
    question: Does a cannabis retail business with a given EIN already exist in the system?
  - id: connect-crb-by-id
    intent: Connect a CRB to a service provider by ID
    question: How do I connect an existing cannabis retail business to my service provider?
  phrasing_ops: 8
  slug: green-check-verified-service-provider-api
- baseURL: https://prod-api.greencheckverified.com
  baseurl_source: declared
  description: The Trace API from Green Check Verified — 1 operation(s) for trace.
  name: Green Check Verified Trace API
  phrasing_intents:
  - id: ProxyOptions
    intent: Proxy trace requests over OPTIONS
    question: Does the trace proxy support OPTIONS requests?
  - id: ProxyGet
    intent: Proxy trace requests to the trace endpoint
    question: How do I proxy trace requests to the trace endpoint?
  - id: ProxyPatch
    intent: Proxy trace requests over PATCH
    question: Which method does the trace PATCH proxy use?
  - id: ProxyPost
    intent: Proxy trace requests over POST
    question: How does a proxy handle trace requests sent by POST?
  - id: ProxyPut
    intent: Proxy trace requests over PUT
    question: Can my proxy pass through PUT trace requests to the Green Check service?
  - id: ProxyDelete
    intent: Proxy trace requests over DELETE
    question: Can a proxy delete trace requests?
  phrasing_ops: 6
  slug: green-check-verified-trace-api
artifact_total: 59
common:
- group: agent
  href: https://artifacts.apis.io/green-check-verified/agentic-access/green-check-verified-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/green-check-verified-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/green-check-verified/rules/green-check-verified-rules.yml
  title: ''
  type: Spectral
  url: rules/green-check-verified-rules.yml
- group: design
  href: https://artifacts.apis.io/green-check-verified/json-ld/green-check-verified-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/green-check-verified-context.jsonld
- group: design
  href: https://artifacts.apis.io/green-check-verified/vocabulary/green-check-verified-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/green-check-verified-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/green-check-verified/lifecycle/green-check-verified-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/green-check-verified-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/green-check-verified/hosts/green-check-verified-hosts.yml
  title: ''
  type: Hosts
  url: hosts/green-check-verified-hosts.yml
- group: build
  href: https://artifacts.apis.io/green-check-verified/integrations/green-check-verified-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/green-check-verified-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/green-check-verified/vendors/green-check-verified-vendors.yml
  title: ''
  type: Vendors
  url: vendors/green-check-verified-vendors.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://greencheckverified.com/feed/
- group: other
  href: https://artifacts.apis.io/green-check-verified/capabilities/green-check-verified-capability-edges.yml
  title: Green Check Verified Business Capability Map
  type: CapabilityMap
  url: capabilities/green-check-verified-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/green-check-verified/security/green-check-verified-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/green-check-verified-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/green-check-verified/authentication/green-check-verified-authentication.yml
  title: ''
  type: Authentication
  url: authentication/green-check-verified-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://greencheckverified.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.greencheckverified.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.greencheckverified.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://developer.greencheckverified.com/apis/swagger
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.greencheckverified.com/guides/insights-quickstart
- group: operate
  title: ''
  type: Support
  url: https://support.greencheckverified.com/
- group: company
  title: ''
  type: Blog
  url: https://greencheckverified.com/knowledge-center/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/greencheckverified
- group: start
  title: ''
  type: SignUp
  url: https://greencheckverified.com/get-started/
- group: start
  title: ''
  type: Login
  url: https://app.greencheckverified.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://greencheckverified.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://greencheckverified.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/green-check-verified/well-known/green-check-verified-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/green-check-verified-well-known.yml
- group: agent
  href: https://artifacts.apis.io/green-check-verified/mcp/green-check-verified-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/green-check-verified-mcp.yml
- group: build
  href: https://artifacts.apis.io/green-check-verified/mcp/green-check-verified-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/green-check-verified-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/green-check-verified/llms/green-check-verified-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/green-check-verified-llms.txt
- group: other
  href: https://artifacts.apis.io/green-check-verified/overlays/green-check-verified-access-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/green-check-verified-access-overlay.yaml
- group: design
  href: https://artifacts.apis.io/green-check-verified/conformance/green-check-verified-conformance.yml
  title: ''
  type: Conformance
  url: conformance/green-check-verified-conformance.yml
- group: design
  href: https://artifacts.apis.io/green-check-verified/errors/green-check-verified-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/green-check-verified-problem-types.yml
- group: design
  href: https://artifacts.apis.io/green-check-verified/lifecycle/green-check-verified-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/green-check-verified-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/green-check-verified/scopes/green-check-verified-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/green-check-verified-scopes.yml
- group: start
  href: https://artifacts.apis.io/green-check-verified/sandbox/green-check-verified-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/green-check-verified-sandbox.yml
- group: design
  href: https://artifacts.apis.io/green-check-verified/data-model/green-check-verified-data-model.yml
  title: ''
  type: DataModel
  url: data-model/green-check-verified-data-model.yml
- group: agent
  href: https://artifacts.apis.io/green-check-verified/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/green-check-verified/terms/green-check-verified-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/green-check-verified-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/green-check-verified/privacy/green-check-verified-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/green-check-verified-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/green-check-verified/eligibility/green-check-verified-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/green-check-verified-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/green-check-verified/ai-preferences/green-check-verified-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/green-check-verified-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/green-check-verified/data-license/green-check-verified-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/green-check-verified-data-license.yml
created: '2026-08-22'
description: Green Check Verified (Green Check) is a New Haven, Connecticut specialty-banking compliance platform founded in 2017 that sits between financial institutions and the cannabis and other cash-intensive businesses they serve. Banks and credit unions use it to onboard cannabis-related businesses (CRBs), collect and review due-diligence documentation, validate that deposits trace to legally licensed sales, monitor licenses and negative news, and produce the BSA/AML oversight reporting examiners require. Its public developer product, Green Check Access, is a REST API suite that normalizes compliance, company and transactional data across more than twenty point-of-sale and seed-to-sale systems — Dutchie, Treez, Flowhub, Biotrack, Metrc, Cova, Canix, Greenbits and others — so service providers such as payroll companies, CRMs, lenders and fintechs can programmatically create and onboard CRBs and read their sales, products, inventory, customer and document data through one contract instead
  of one integration per POS.
image: https://greencheckverified.com/wp-content/uploads/2021/06/Feature-Image.png
json_schemas:
- name: AddDocumentToOnboardingTemplateRequest
  property_count: 3
  slug: green-check-verified-add-document-to-onboarding-template-request
- name: AddDocumentToOnboardingTemplateResponse
  property_count: 2
  slug: green-check-verified-add-document-to-onboarding-template-response
- name: AddExistingDocumentToOnboardingTemplateRequest
  property_count: 1
  slug: green-check-verified-add-existing-document-to-onboarding-template-request
- name: AuthResponse
  property_count: 6
  slug: green-check-verified-auth-response
- name: CrbCreationParams
  property_count: 4
  slug: green-check-verified-crb-creation-params
- name: CRB
  property_count: 23
  slug: green-check-verified-crb
- name: Customer
  property_count: 34
  slug: green-check-verified-customer
- name: Customers
  property_count: 0
  slug: green-check-verified-customers
- name: DocumentDownload
  property_count: 9
  slug: green-check-verified-document-download
- name: DocumentRequirementResponse
  property_count: 11
  slug: green-check-verified-document-requirement-response
- name: Document
  property_count: 7
  slug: green-check-verified-document
- name: ExpandedInventory
  property_count: 14
  slug: green-check-verified-expanded-inventory
- name: Inventory
  property_count: 13
  slug: green-check-verified-inventory
- name: Location
  property_count: 10
  slug: green-check-verified-location
- name: OnboardingTemplateResponse
  property_count: 17
  slug: green-check-verified-onboarding-template-response
- name: OnboardingTemplate
  property_count: 12
  slug: green-check-verified-onboarding-template
- name: PagedCustomers
  property_count: 2
  slug: green-check-verified-paged-customers
- name: PagedInventory
  property_count: 2
  slug: green-check-verified-paged-inventory
- name: PagedLocationInventory
  property_count: 2
  slug: green-check-verified-paged-location-inventory
- name: PagedLocations
  property_count: 2
  slug: green-check-verified-paged-locations
- name: PagedProducts
  property_count: 2
  slug: green-check-verified-paged-products
- name: PagedSales
  property_count: 2
  slug: green-check-verified-paged-sales
- name: PosCredentialInformation
  property_count: 19
  slug: green-check-verified-pos-credential-information
- name: Product
  property_count: 23
  slug: green-check-verified-product
- name: ServiceProviderCRB
  property_count: 29
  slug: green-check-verified-service-provider-crb
- name: ServiceProvider
  property_count: 12
  slug: green-check-verified-service-provider
- name: ThinCrbInfo
  property_count: 10
  slug: green-check-verified-thin-crb-info
- name: TokenRequestBody
  property_count: 4
  slug: green-check-verified-token-request-body
- name: UpdateCrbInput
  property_count: 20
  slug: green-check-verified-update-crb-input
- name: UpdateDocumentRequest
  property_count: 1
  slug: green-check-verified-update-document-request
jsonld:
- class_count: 114
  name: Green Check Verified Context
  property_count: 278
  slug: green-check-verified-context
layout: provider
mcp_servers:
- description: 'Green Check runs a live, anonymously reachable remote MCP server on its developer-portal host. It is the Redocly-portal documentation MCP: six tools that let an agent enumerate the APIs, list endpoint'
  name: Green Check Verified MCP Server
  slug: green-check-verified-mcp-yml
modified: '2026-10-06'
name: Green Check Verified
nav: Providers
network: true
overview: 'Green Check Verified publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Authentication API, CRB API, CRB Customers API, and 15 more. Tagged areas include Company, Cannabis, Compliance, Banking, and Financial Services.


  The Green Check Verified catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Green Check Verified''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 34 more developer resources.'
plans:
- name: Green Check Verified Plans Pricing
  plan_count: 0
  slug: green-check-verified-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Green Check Verified Rate Limits
  slug: green-check-verified-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Green Check Verified API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: green-check-verified-rules
scopes:
- name: Green Check Verified Scopes
  scope_count: 10
  slug: green-check-verified-scopes
  summary_line: 10 scopes · client_credentials
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.62
      facet: regulatory
      mean: 20.4
      score: 24.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.62
  coverage:
    artifact_dirs: 40
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 70.4
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 50.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/green-check-verified/green-check-verified-2026-09-02T145630.png
security:
- kind: authentication
  name: Green Check Verified Authentication
  slug: green-check-verified-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Green Check Verified Domain Security
  slug: green-check-verified-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: green-check-verified-onboard-crb
  slug: green-check-verified-onboard-crb
  url: https://artifacts.apis.io/green-check-verified/skills/green-check-verified-onboard-crb.md
- name: green-check-verified-pull-sales-data
  slug: green-check-verified-pull-sales-data
  url: https://artifacts.apis.io/green-check-verified/skills/green-check-verified-pull-sales-data.md
slug: green-check-verified
tags:
- Company
- Cannabis
- Compliance
- Banking
- Financial Services
- BSA/AML
- RegTech
- Point-of-Sale
- Onboarding
- Due Diligence
- KYC
- Data Aggregation
website: https://greencheckverified.com/
---
