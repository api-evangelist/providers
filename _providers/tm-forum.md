---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 255
  human_in_the_loop: 0
  name: TM Forum Agentic Access
  operation_count: 335
  slug: tm-forum-agentic-access
  summary_line: 335 operations · 255 acting
api_count: 12
apis:
- baseURL: https://serverRoot/tmf-api/agreementManagement/v4/
  baseurl_source: spec
  description: The agreement API from TM Forum — 2 operation(s) for agreement.
  name: TM Forum Agreement API
  slug: tm-forum-agreement-api
- baseURL: https://serverRoot/tmf-api/agreementManagement/v4/
  baseurl_source: spec
  description: The agreementSpecification API from TM Forum — 2 operation(s) for agreementspecification.
  name: TM Forum Agreement Specification API
  slug: tm-forum-agreementspecification-api
- baseURL: https://serverRoot/tmf-api/accountManagement/v4/
  baseurl_source: spec
  description: The billFormat API from TM Forum — 2 operation(s) for billformat.
  name: TM Forum Bill Format API
  slug: tm-forum-billformat-api
- baseURL: https://serverRoot/tmf-api/accountManagement/v4/
  baseurl_source: spec
  description: The billingCycleSpecification API from TM Forum — 2 operation(s) for billingcyclespecification.
  name: TM Forum Billing Cycle Specification API
  slug: tm-forum-billingcyclespecification-api
- baseURL: https://serverRoot/tmf-api/accountManagement/v4/
  baseurl_source: spec
  description: The billPresentationMedia API from TM Forum — 2 operation(s) for billpresentationmedia.
  name: TM Forum Bill Presentation Media API
  slug: tm-forum-billpresentationmedia-api
- baseURL: https://serverRoot
  baseurl_source: spec
  description: Operations for CancelProductOrder Resource
  name: TM Forum Cancel Product Order API
  slug: tm-forum-cancelproductorder-api
- baseURL: https://serverRoot/tmf-api/serviceOrdering/v4
  baseurl_source: spec
  description: The cancelServiceOrder API from TM Forum — 2 operation(s) for cancelserviceorder.
  name: TM Forum Cancel Service Order API
  slug: tm-forum-cancelserviceorder-api
- baseURL: https://serverRoot/productCatalogManagement/v5/
  baseurl_source: spec
  description: Operations for Category Resource
  name: TM Forum Category API
  slug: tm-forum-category-api
- baseURL_template: '{apiRoot}/tmf-api/customer/v5/'
  baseurl_source: spec_template
  description: Operations for Customer Resource
  name: TM Forum Customer API
  slug: tm-forum-customer-api
- baseURL: https://serverRoot/partyManagement/v5/
  baseurl_source: spec
  description: Operations for Individual Resource
  name: TM Forum Individual API
  slug: tm-forum-individual-api
- baseURL: https://serverRoot/partyManagement/v5/
  baseurl_source: spec
  description: Operations for Organization Resource
  name: TM Forum Organization API
  slug: tm-forum-organization-api
- baseURL: https://serverRoot/tmf-api/accountManagement/v4/
  baseurl_source: spec
  description: The partyAccount API from TM Forum — 2 operation(s) for partyaccount.
  name: TM Forum Party Account API
  slug: tm-forum-partyaccount-api
- baseURL: https://serverRoot
  baseurl_source: spec
  description: Operations for Product Resource
  name: TM Forum Product API
  slug: tm-forum-product-api
- baseURL: https://serverRoot/productCatalogManagement/v5/
  baseurl_source: spec
  description: Operations for ProductOffering Resource
  name: TM Forum Product Offering API
  slug: tm-forum-productoffering-api
- baseURL: https://serverRoot/productCatalogManagement/v5/
  baseurl_source: spec
  description: Operations for ProductOfferingPrice Resource
  name: TM Forum Product Offering Price API
  slug: tm-forum-productofferingprice-api
- baseURL: https://serverRoot
  baseurl_source: spec
  description: Operations for ProductOrder Resource
  name: TM Forum Product Order API
  slug: tm-forum-productorder-api
- baseURL: https://serverRoot/tmf-api/quoteManagement/v4/
  baseurl_source: spec
  description: The quote API from TM Forum — 2 operation(s) for quote.
  name: TM Forum Quote API
  slug: tm-forum-quote-api
- baseURL: https://serverRoot/tmf-api/resourceCatalog/v4/
  baseurl_source: spec
  description: The resourceCandidate API from TM Forum — 2 operation(s) for resourcecandidate.
  name: TM Forum Resource Candidate API
  slug: tm-forum-resourcecandidate-api
- baseURL: https://serverRoot/tmf-api/resourceCatalog/v4/
  baseurl_source: spec
  description: The resourceCatalog API from TM Forum — 2 operation(s) for resourcecatalog.
  name: TM Forum Resource Catalog API
  slug: tm-forum-resourcecatalog-api
- baseURL: https://serverRoot/tmf-api/resourceCatalog/v4/
  baseurl_source: spec
  description: The resourceCategory API from TM Forum — 2 operation(s) for resourcecategory.
  name: TM Forum Resource Category API
  slug: tm-forum-resourcecategory-api
- baseURL: https://serverRoot/tmf-api/resourceCatalog/v4/
  baseurl_source: spec
  description: The resourceSpecification API from TM Forum — 2 operation(s) for resourcespecification.
  name: TM Forum Resource Specification API
  slug: tm-forum-resourcespecification-api
- baseURL: https://serverRoot/tmf-api/serviceCatalogManagement/v4/
  baseurl_source: spec
  description: The serviceCandidate API from TM Forum — 2 operation(s) for servicecandidate.
  name: TM Forum Service Candidate API
  slug: tm-forum-servicecandidate-api
- baseURL: https://serverRoot/tmf-api/accountManagement/v4/
  baseurl_source: spec
  description: The settlementAccount API from TM Forum — 2 operation(s) for settlementaccount.
  name: TM Forum Settlement Account API
  slug: tm-forum-settlementaccount-api
- baseURL_template: '{apiRoot}/tmf-api/troubleTicket/v5/'
  baseurl_source: spec_template
  description: Operations for TroubleTicketSpecification Resource
  name: TM Forum Trouble Ticket Specification API
  slug: tm-forum-troubleticketspecification-api
- baseURL: https://serverRoot/tmf-api/accountManagement/v4/
  baseurl_source: declared
  description: The Billing Account API from TM Forum, for billing account.
  name: TM Forum Billing Account API
  slug: tm-forum-billing-account-api
- baseURL: https://serverRoot/tmf-api/accountManagement/v4/
  baseurl_source: declared
  description: Endpoints to register and terminate an Event Listener
  name: TM Forum events subscription API
  slug: tm-forum-events-subscription-api
- baseURL: https://serverRoot/productCatalogManagement/v5/
  baseurl_source: declared
  description: Operations for ExportJob Resource
  name: TM Forum Export Job API
  slug: tm-forum-export-job-api
- baseURL: https://serverRoot/tmf-api/accountManagement/v4/
  baseurl_source: declared
  description: The Financial Account API from TM Forum, for financial account.
  name: TM Forum Financial Account API
  slug: tm-forum-financial-account-api
- baseURL: https://serverRoot/productCatalogManagement/v5/
  baseurl_source: declared
  description: Operations for ImportJob Resource
  name: TM Forum Import Job API
  slug: tm-forum-import-job-api
- baseURL: https://serverRoot/tmf-api/accountManagement/v4/
  baseurl_source: declared
  description: Notifications for Resource Lifecycle and event notifications
  name: TM Forum notification listener API
  slug: tm-forum-notification-listener-api
- baseURL: https://serverRoot/tmf-api/accountManagement/v4/
  baseurl_source: declared
  description: The notification listeners (client side) API from TM Forum, for notification listeners (client side).
  name: TM Forum notification listeners (client side) API
  slug: tm-forum-notification-listeners-client-side-api
- baseURL: https://serverRoot/productCatalogManagement/v5/
  baseurl_source: declared
  description: Operations for ProductCatalog Resource
  name: TM Forum Product Catalog API
  slug: tm-forum-product-catalog-api
- baseURL: https://serverRoot/productCatalogManagement/v5/
  baseurl_source: declared
  description: Operations for ProductSpecification Resource
  name: TM Forum Product Specification API
  slug: tm-forum-product-specification-api
- baseURL: https://serverRoot/tmf-api/serviceCatalogManagement/v4/
  baseurl_source: declared
  description: The Service Catalog API from TM Forum, for service catalog.
  name: TM Forum Service Catalog API
  slug: tm-forum-service-catalog-api
- baseURL: https://serverRoot/tmf-api/serviceCatalogManagement/v4/
  baseurl_source: declared
  description: The Service Category API from TM Forum, for service category.
  name: TM Forum Service Category API
  slug: tm-forum-service-category-api
- baseURL: https://serverRoot/tmf-api/serviceOrdering/v4
  baseurl_source: declared
  description: The Service Order API from TM Forum, for service order.
  name: TM Forum Service Order API
  slug: tm-forum-service-order-api
- baseURL: https://serverRoot/tmf-api/serviceCatalogManagement/v4/
  baseurl_source: declared
  description: The Service Specification API from TM Forum, for service specification.
  name: TM Forum Service Specification API
  slug: tm-forum-service-specification-api
- baseURL: https://serverRoot/tmf-api/accountManagement/v4/
  baseurl_source: declared
  description: Operations for TroubleTicket Resource
  name: TM Forum Trouble Ticket API
  slug: tm-forum-trouble-ticket-api
artifact_total: 1671
collections:
- collection_type: open
  name: Product Catalog Management agreement API
  slug: open-tm-forum-agreement-api
- collection_type: open
  name: Product Catalog Management agreement agreementSpecification API
  slug: open-tm-forum-agreementspecification-api
- collection_type: open
  name: Product Catalog Management agreement billFormat API
  slug: open-tm-forum-billformat-api
- collection_type: open
  name: Product Catalog Management agreement billingAccount API
  slug: open-tm-forum-billingaccount-api
- collection_type: open
  name: Product Catalog Management agreement billingCycleSpecification API
  slug: open-tm-forum-billingcyclespecification-api
- collection_type: open
  name: Product Catalog Management agreement billPresentationMedia API
  slug: open-tm-forum-billpresentationmedia-api
- collection_type: open
  name: Product Catalog Management agreement cancelProductOrder API
  slug: open-tm-forum-cancelproductorder-api
- collection_type: open
  name: Product Catalog Management agreement cancelServiceOrder API
  slug: open-tm-forum-cancelserviceorder-api
- collection_type: open
  name: Product Catalog Management agreement category API
  slug: open-tm-forum-category-api
- collection_type: open
  name: Product Catalog Management agreement customer API
  slug: open-tm-forum-customer-api
- collection_type: open
  name: Product Catalog Management agreement events subscription API
  slug: open-tm-forum-events-subscription-api
- collection_type: open
  name: Product Catalog Management agreement exportJob API
  slug: open-tm-forum-exportjob-api
- collection_type: open
  name: Product Catalog Management agreement financialAccount API
  slug: open-tm-forum-financialaccount-api
- collection_type: open
  name: Product Catalog Management agreement importJob API
  slug: open-tm-forum-importjob-api
- collection_type: open
  name: Product Catalog Management agreement individual API
  slug: open-tm-forum-individual-api
- collection_type: open
  name: Product Catalog Management agreement notification listener API
  slug: open-tm-forum-notification-listener-api
- collection_type: open
  name: Product Catalog Management agreement notification listeners (client side) API
  slug: open-tm-forum-notification-listeners-client-side-api
- collection_type: open
  name: Product Catalog Management agreement organization API
  slug: open-tm-forum-organization-api
- collection_type: open
  name: Product Catalog Management agreement partyAccount API
  slug: open-tm-forum-partyaccount-api
- collection_type: open
  name: Catalog Management agreement product API
  slug: open-tm-forum-product-api
- collection_type: open
  name: Product Catalog Management agreement productCatalog API
  slug: open-tm-forum-productcatalog-api
- collection_type: open
  name: Product Catalog Management agreement productOffering API
  slug: open-tm-forum-productoffering-api
- collection_type: open
  name: Product Catalog Management agreement productOfferingPrice API
  slug: open-tm-forum-productofferingprice-api
- collection_type: open
  name: Product Catalog Management agreement productOrder API
  slug: open-tm-forum-productorder-api
- collection_type: open
  name: Product Catalog Management agreement productSpecification API
  slug: open-tm-forum-productspecification-api
- collection_type: open
  name: Product Catalog Management agreement quote API
  slug: open-tm-forum-quote-api
- collection_type: open
  name: Product Catalog Management agreement resourceCandidate API
  slug: open-tm-forum-resourcecandidate-api
- collection_type: open
  name: Product Catalog Management agreement resourceCatalog API
  slug: open-tm-forum-resourcecatalog-api
- collection_type: open
  name: Product Catalog Management agreement resourceCategory API
  slug: open-tm-forum-resourcecategory-api
- collection_type: open
  name: Product Catalog Management agreement resourceSpecification API
  slug: open-tm-forum-resourcespecification-api
- collection_type: open
  name: Product Catalog Management agreement serviceCandidate API
  slug: open-tm-forum-servicecandidate-api
- collection_type: open
  name: Product Catalog Management agreement serviceCatalog API
  slug: open-tm-forum-servicecatalog-api
- collection_type: open
  name: Product Catalog Management agreement serviceCategory API
  slug: open-tm-forum-servicecategory-api
- collection_type: open
  name: Product Catalog Management agreement serviceOrder API
  slug: open-tm-forum-serviceorder-api
- collection_type: open
  name: Product Catalog Management agreement serviceSpecification API
  slug: open-tm-forum-servicespecification-api
- collection_type: open
  name: Product Catalog Management agreement settlementAccount API
  slug: open-tm-forum-settlementaccount-api
- collection_type: open
  name: Service Catalog Management
  slug: open-tm-forum-tmf633-service-catalog
- collection_type: open
  name: Resource Catalog Management
  slug: open-tm-forum-tmf634-resource-catalog
- collection_type: open
  name: API ServiceOrdering
  slug: open-tm-forum-tmf641-service-ordering
- collection_type: open
  name: Quote
  slug: open-tm-forum-tmf648-quote-management
- collection_type: open
  name: Agreement Management
  slug: open-tm-forum-tmf651-agreement-management
- collection_type: open
  name: Account Management
  slug: open-tm-forum-tmf666-account-management
- collection_type: open
  name: Product Catalog Management agreement troubleTicket API
  slug: open-tm-forum-troubleticket-api
- collection_type: open
  name: Product Catalog Management agreement troubleTicketSpecification API
  slug: open-tm-forum-troubleticketspecification-api
common:
- group: design
  href: https://artifacts.apis.io/tm-forum/rules/tm-forum-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tm-forum-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tm-forum/rules/tm-forum-rules.yml
  title: ''
  type: Spectral
  url: rules/tm-forum-rules.yml
- group: design
  href: https://artifacts.apis.io/tm-forum/rules/tm-forum-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tm-forum-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tm-forum/json-ld/tm-forum-tmf637-product-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tm-forum-tmf637-product-context.jsonld
- group: design
  href: https://artifacts.apis.io/tm-forum/json-ld/tm-forum-tmf632-party-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tm-forum-tmf632-party-context.jsonld
- group: design
  href: https://artifacts.apis.io/tm-forum/json-ld/tm-forum-tmf629-customer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tm-forum-tmf629-customer-context.jsonld
- group: design
  href: https://artifacts.apis.io/tm-forum/json-ld/tm-forum-tmf622-product-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tm-forum-tmf622-product-context.jsonld
- group: design
  href: https://artifacts.apis.io/tm-forum/json-ld/tm-forum-tmf621-trouble-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tm-forum-tmf621-trouble-context.jsonld
- group: design
  href: https://artifacts.apis.io/tm-forum/json-ld/tm-forum-tmf620-product-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tm-forum-tmf620-product-context.jsonld
- group: design
  href: https://artifacts.apis.io/tm-forum/json-ld/tm-forum-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tm-forum-context.jsonld
- group: design
  href: https://artifacts.apis.io/tm-forum/vocabulary/tm-forum-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tm-forum-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tm-forum/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tm-forum/data-model/tm-forum-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tm-forum-data-model.yml
- group: design
  href: https://artifacts.apis.io/tm-forum/errors/tm-forum-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tm-forum-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tm-forum/conformance/tm-forum-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tm-forum-conformance.yml
- group: other
  href: https://artifacts.apis.io/tm-forum/hosts/tm-forum-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tm-forum-hosts.yml
- group: other
  href: https://artifacts.apis.io/tm-forum/vendors/tm-forum-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tm-forum-vendors.yml
- group: build
  href: https://artifacts.apis.io/tm-forum/packages/tm-forum-packages.yml
  title: ''
  type: SDKs
  url: packages/tm-forum-packages.yml
- group: build
  href: https://artifacts.apis.io/tm-forum/packages/tm-forum-packages.yml
  title: ''
  type: Packages
  url: packages/tm-forum-packages.yml
- group: commercial
  href: https://artifacts.apis.io/tm-forum/plans/tm-forum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tm-forum-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tm-forum/rate-limits/tm-forum-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tm-forum-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tm-forum/finops/tm-forum-finops.yml
  title: ''
  type: FinOps
  url: finops/tm-forum-finops.yml
- group: other
  href: https://artifacts.apis.io/tm-forum/capabilities/tm-forum-capability-edges.yml
  title: TM Forum Business Capability Map
  type: CapabilityMap
  url: capabilities/tm-forum-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tm-forum/agentic-access/tm-forum-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tm-forum-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tm-forum/security/tm-forum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tm-forum-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tm-forum
- group: company
  title: ''
  type: Website
  url: https://www.tmforum.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tmforum.org/oda/open-apis/
- group: start
  title: ''
  type: Portal
  url: https://www.tmforum.org/open-digital-architecture/open-apis
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tmforum-apis
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tmforum-oda
- group: design
  href: https://artifacts.apis.io/tm-forum/rules/tm-forum-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/tm-forum-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tm-forum/vocabulary/tm-forum-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/tm-forum-vocabulary.yaml
- group: company
  title: ''
  type: Blog
  url: https://inform.tmforum.org/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tmforum-oda/oda-agent-skills-marketplace
created: '2024-11-27'
description: TM Forum is a global industry association that helps communications service providers (CSPs) and technology suppliers to digitally transform and thrive in the digital economy. Through collaboration across 850+ member organizations in 180 countries, TM Forum develops the Open API suite — a portfolio of 88+ standardized REST APIs (Apache 2.0 licensed) covering the full telecommunications business support systems (BSS) and operations support systems (OSS) landscape, including product catalog, ordering, customer management, inventory, billing, network resources, and partner management. The Open APIs implement consistent REST/JSON patterns aligned to the TM Forum Information Framework (SID) and enable interoperability across telecom ecosystems.
examples:
- key_count: 2
  name: Tmf620 Product Catalog Addressable Example
  slug: tmf620-product-catalog-addressable-example
- key_count: 2
  name: Tmf620 Product Catalog Allowed Product Action Example
  slug: tmf620-product-catalog-allowed-product-action-example
- key_count: 6
  name: Tmf620 Product Catalog Attachment Example
  slug: tmf620-product-catalog-attachment-example
- key_count: 1
  name: Tmf620 Product Catalog Boolean Array Characteristic Value Specification Example
  slug: tmf620-product-catalog-boolean-array-characteristic-value-specification-example
- key_count: 1
  name: Tmf620 Product Catalog Boolean Characteristic Value Specification Example
  slug: tmf620-product-catalog-boolean-characteristic-value-specification-example
- key_count: 4
  name: Tmf620 Product Catalog Bundled Group Product Offering Example
  slug: tmf620-product-catalog-bundled-group-product-offering-example
- key_count: 2
  name: Tmf620 Product Catalog Bundled Group Product Offering Option Example
  slug: tmf620-product-catalog-bundled-group-product-offering-option-example
- key_count: 3
  name: Tmf620 Product Catalog Bundled Product Offering Option Example
  slug: tmf620-product-catalog-bundled-product-offering-option-example
- key_count: 1
  name: Tmf620 Product Catalog Bundled Product Offering Price Relationship Example
  slug: tmf620-product-catalog-bundled-product-offering-price-relationship-example
- key_count: 5
  name: Tmf620 Product Catalog Bundled Product Specification Example
  slug: tmf620-product-catalog-bundled-product-specification-example
- key_count: 7
  name: Tmf620 Product Catalog Catalog Example
  slug: tmf620-product-catalog-catalog-example
- key_count: 8
  name: Tmf620 Product Catalog Category Example
  slug: tmf620-product-catalog-category-example
- key_count: 4
  name: Tmf620 Product Catalog Characteristic Example
  slug: tmf620-product-catalog-characteristic-example
- key_count: 2
  name: Tmf620 Product Catalog Characteristic Relationship Example
  slug: tmf620-product-catalog-characteristic-relationship-example
- key_count: 13
  name: Tmf620 Product Catalog Characteristic Specification Example
  slug: tmf620-product-catalog-characteristic-specification-example
- key_count: 5
  name: Tmf620 Product Catalog Characteristic Specification Relationship Example
  slug: tmf620-product-catalog-characteristic-specification-relationship-example
- key_count: 7
  name: Tmf620 Product Catalog Characteristic Value Specification Example
  slug: tmf620-product-catalog-characteristic-value-specification-example
- key_count: 2
  name: Tmf620 Product Catalog Duration Example
  slug: tmf620-product-catalog-duration-example
- key_count: 8
  name: Tmf620 Product Catalog Export Job Example
  slug: tmf620-product-catalog-export-job-example
- key_count: 3
  name: Tmf620 Product Catalog Extensible Example
  slug: tmf620-product-catalog-extensible-example
- key_count: 3
  name: Tmf620 Product Catalog External Identifier Example
  slug: tmf620-product-catalog-external-identifier-example
- key_count: 1
  name: Tmf620 Product Catalog Float Array Characteristic Value Specification Example
  slug: tmf620-product-catalog-float-array-characteristic-value-specification-example
- key_count: 1
  name: Tmf620 Product Catalog Float Characteristic Value Specification Example
  slug: tmf620-product-catalog-float-characteristic-value-specification-example
- key_count: 7
  name: Tmf620 Product Catalog Import Job Example
  slug: tmf620-product-catalog-import-job-example
- key_count: 1
  name: Tmf620 Product Catalog Integer Array Characteristic Value Specification Example
  slug: tmf620-product-catalog-integer-array-characteristic-value-specification-example
- key_count: 1
  name: Tmf620 Product Catalog Integer Characteristic Value Specification Example
  slug: tmf620-product-catalog-integer-characteristic-value-specification-example
- key_count: 4
  name: Tmf620 Product Catalog Json Patch Example
  slug: tmf620-product-catalog-json-patch-example
- key_count: 1
  name: Tmf620 Product Catalog Map Array Characteristic Value Specification Example
  slug: tmf620-product-catalog-map-array-characteristic-value-specification-example
- key_count: 1
  name: Tmf620 Product Catalog Map Characteristic Value Specification Example
  slug: tmf620-product-catalog-map-characteristic-value-specification-example
- key_count: 2
  name: Tmf620 Product Catalog Money Example
  slug: tmf620-product-catalog-money-example
- key_count: 1
  name: Tmf620 Product Catalog Number Array Characteristic Value Specification Example
  slug: tmf620-product-catalog-number-array-characteristic-value-specification-example
- key_count: 1
  name: Tmf620 Product Catalog Number Characteristic Value Specification Example
  slug: tmf620-product-catalog-number-characteristic-value-specification-example
- key_count: 1
  name: Tmf620 Product Catalog Object Array Characteristic Value Specification Example
  slug: tmf620-product-catalog-object-array-characteristic-value-specification-example
- key_count: 1
  name: Tmf620 Product Catalog Object Characteristic Value Specification Example
  slug: tmf620-product-catalog-object-characteristic-value-specification-example
- key_count: 3
  name: Tmf620 Product Catalog Pricing Logic Algorithm Example
  slug: tmf620-product-catalog-pricing-logic-algorithm-example
- key_count: 1
  name: Tmf620 Product Catalog Product Catalog Example
  slug: tmf620-product-catalog-product-catalog-example
- key_count: 16
  name: Tmf620 Product Catalog Product Offering Example
  slug: tmf620-product-catalog-product-offering-example
- key_count: 17
  name: Tmf620 Product Catalog Product Offering Price Example
  slug: tmf620-product-catalog-product-offering-price-example
- key_count: 3
  name: Tmf620 Product Catalog Product Offering Price Relationship Example
  slug: tmf620-product-catalog-product-offering-price-relationship-example
- key_count: 4
  name: Tmf620 Product Catalog Product Offering Relationship Example
  slug: tmf620-product-catalog-product-offering-relationship-example
- key_count: 2
  name: Tmf620 Product Catalog Product Offering Term Example
  slug: tmf620-product-catalog-product-offering-term-example
- key_count: 7
  name: Tmf620 Product Catalog Product Specification Characteristic Value Use Example
  slug: tmf620-product-catalog-product-specification-characteristic-value-use-example
- key_count: 17
  name: Tmf620 Product Catalog Product Specification Example
  slug: tmf620-product-catalog-product-specification-example
- key_count: 3
  name: Tmf620 Product Catalog Product Specification Relationship Example
  slug: tmf620-product-catalog-product-specification-relationship-example
- key_count: 2
  name: Tmf620 Product Catalog Quantity Example
  slug: tmf620-product-catalog-quantity-example
- key_count: 1
  name: Tmf620 Product Catalog String Array Characteristic Value Specification Example
  slug: tmf620-product-catalog-string-array-characteristic-value-specification-example
- key_count: 1
  name: Tmf620 Product Catalog String Characteristic Value Specification Example
  slug: tmf620-product-catalog-string-characteristic-value-specification-example
- key_count: 2
  name: Tmf620 Product Catalog Target Product Schema Example
  slug: tmf620-product-catalog-target-product-schema-example
- key_count: 2
  name: Tmf620 Product Catalog Tax Item Example
  slug: tmf620-product-catalog-tax-item-example
- key_count: 2
  name: Tmf620 Product Catalog Time Period Example
  slug: tmf620-product-catalog-time-period-example
- key_count: 2
  name: Tmf621 Trouble Ticket Addressable Example
  slug: tmf621-trouble-ticket-addressable-example
- key_count: 6
  name: Tmf621 Trouble Ticket Attachment Example
  slug: tmf621-trouble-ticket-attachment-example
- key_count: 1
  name: Tmf621 Trouble Ticket Boolean Array Characteristic Example
  slug: tmf621-trouble-ticket-boolean-array-characteristic-example
- key_count: 1
  name: Tmf621 Trouble Ticket Boolean Array Characteristic Value Specification Example
  slug: tmf621-trouble-ticket-boolean-array-characteristic-value-specification-example
- key_count: 1
  name: Tmf621 Trouble Ticket Boolean Characteristic Example
  slug: tmf621-trouble-ticket-boolean-characteristic-example
- key_count: 1
  name: Tmf621 Trouble Ticket Boolean Characteristic Value Specification Example
  slug: tmf621-trouble-ticket-boolean-characteristic-value-specification-example
- key_count: 4
  name: Tmf621 Trouble Ticket Characteristic Example
  slug: tmf621-trouble-ticket-characteristic-example
- key_count: 2
  name: Tmf621 Trouble Ticket Characteristic Relationship Example
  slug: tmf621-trouble-ticket-characteristic-relationship-example
- key_count: 13
  name: Tmf621 Trouble Ticket Characteristic Specification Example
  slug: tmf621-trouble-ticket-characteristic-specification-example
- key_count: 5
  name: Tmf621 Trouble Ticket Characteristic Specification Relationship Example
  slug: tmf621-trouble-ticket-characteristic-specification-relationship-example
- key_count: 7
  name: Tmf621 Trouble Ticket Characteristic Value Specification Example
  slug: tmf621-trouble-ticket-characteristic-value-specification-example
- key_count: 3
  name: Tmf621 Trouble Ticket Contact Medium Example
  slug: tmf621-trouble-ticket-contact-medium-example
- key_count: 1
  name: Tmf621 Trouble Ticket Email Contact Medium Example
  slug: tmf621-trouble-ticket-email-contact-medium-example
- key_count: 3
  name: Tmf621 Trouble Ticket Extensible Example
  slug: tmf621-trouble-ticket-extensible-example
- key_count: 3
  name: Tmf621 Trouble Ticket External Identifier Example
  slug: tmf621-trouble-ticket-external-identifier-example
- key_count: 1
  name: Tmf621 Trouble Ticket Fax Contact Medium Example
  slug: tmf621-trouble-ticket-fax-contact-medium-example
- key_count: 1
  name: Tmf621 Trouble Ticket Float Array Characteristic Value Specification Example
  slug: tmf621-trouble-ticket-float-array-characteristic-value-specification-example
- key_count: 1
  name: Tmf621 Trouble Ticket Float Characteristic Example
  slug: tmf621-trouble-ticket-float-characteristic-example
- key_count: 1
  name: Tmf621 Trouble Ticket Float Characteristic Value Specification Example
  slug: tmf621-trouble-ticket-float-characteristic-value-specification-example
- key_count: 6
  name: Tmf621 Trouble Ticket Geographic Address Contact Medium Example
  slug: tmf621-trouble-ticket-geographic-address-contact-medium-example
- key_count: 1
  name: Tmf621 Trouble Ticket Integer Array Characteristic Example
  slug: tmf621-trouble-ticket-integer-array-characteristic-example
- key_count: 1
  name: Tmf621 Trouble Ticket Integer Array Characteristic Value Specification Example
  slug: tmf621-trouble-ticket-integer-array-characteristic-value-specification-example
- key_count: 1
  name: Tmf621 Trouble Ticket Integer Characteristic Example
  slug: tmf621-trouble-ticket-integer-characteristic-example
- key_count: 1
  name: Tmf621 Trouble Ticket Integer Characteristic Value Specification Example
  slug: tmf621-trouble-ticket-integer-characteristic-value-specification-example
- key_count: 4
  name: Tmf621 Trouble Ticket Json Patch Example
  slug: tmf621-trouble-ticket-json-patch-example
- key_count: 1
  name: Tmf621 Trouble Ticket Map Array Characteristic Value Specification Example
  slug: tmf621-trouble-ticket-map-array-characteristic-value-specification-example
- key_count: 1
  name: Tmf621 Trouble Ticket Map Characteristic Value Specification Example
  slug: tmf621-trouble-ticket-map-characteristic-value-specification-example
- key_count: 4
  name: Tmf621 Trouble Ticket Note Example
  slug: tmf621-trouble-ticket-note-example
- key_count: 1
  name: Tmf621 Trouble Ticket Number Array Characteristic Example
  slug: tmf621-trouble-ticket-number-array-characteristic-example
- key_count: 1
  name: Tmf621 Trouble Ticket Number Array Characteristic Value Specification Example
  slug: tmf621-trouble-ticket-number-array-characteristic-value-specification-example
- key_count: 1
  name: Tmf621 Trouble Ticket Number Characteristic Example
  slug: tmf621-trouble-ticket-number-characteristic-example
- key_count: 1
  name: Tmf621 Trouble Ticket Number Characteristic Value Specification Example
  slug: tmf621-trouble-ticket-number-characteristic-value-specification-example
- key_count: 1
  name: Tmf621 Trouble Ticket Object Array Characteristic Example
  slug: tmf621-trouble-ticket-object-array-characteristic-example
- key_count: 1
  name: Tmf621 Trouble Ticket Object Array Characteristic Value Specification Example
  slug: tmf621-trouble-ticket-object-array-characteristic-value-specification-example
- key_count: 1
  name: Tmf621 Trouble Ticket Object Characteristic Example
  slug: tmf621-trouble-ticket-object-characteristic-example
- key_count: 1
  name: Tmf621 Trouble Ticket Object Characteristic Value Specification Example
  slug: tmf621-trouble-ticket-object-characteristic-value-specification-example
- key_count: 1
  name: Tmf621 Trouble Ticket Phone Contact Medium Example
  slug: tmf621-trouble-ticket-phone-contact-medium-example
- key_count: 2
  name: Tmf621 Trouble Ticket Quantity Example
  slug: tmf621-trouble-ticket-quantity-example
- key_count: 1
  name: Tmf621 Trouble Ticket Related Entity Example
  slug: tmf621-trouble-ticket-related-entity-example
- key_count: 2
  name: Tmf621 Trouble Ticket Status Change Example
  slug: tmf621-trouble-ticket-status-change-example
- key_count: 1
  name: Tmf621 Trouble Ticket String Array Characteristic Example
  slug: tmf621-trouble-ticket-string-array-characteristic-example
- key_count: 1
  name: Tmf621 Trouble Ticket String Array Characteristic Value Specification Example
  slug: tmf621-trouble-ticket-string-array-characteristic-value-specification-example
- key_count: 1
  name: Tmf621 Trouble Ticket String Characteristic Example
  slug: tmf621-trouble-ticket-string-characteristic-example
- key_count: 1
  name: Tmf621 Trouble Ticket String Characteristic Value Specification Example
  slug: tmf621-trouble-ticket-string-characteristic-value-specification-example
- key_count: 2
  name: Tmf621 Trouble Ticket Time Period Example
  slug: tmf621-trouble-ticket-time-period-example
- key_count: 18
  name: Tmf621 Trouble Ticket Trouble Ticket Example
  slug: tmf621-trouble-ticket-trouble-ticket-example
- key_count: 3
  name: Tmf621 Trouble Ticket Trouble Ticket Relationship Example
  slug: tmf621-trouble-ticket-trouble-ticket-relationship-example
features:
- description: Comprehensive portfolio of Apache 2.0 licensed REST APIs covering the full BSS/OSS stack for telecommunications.
  name: 88+ Open APIs
- description: All APIs implement data models aligned to the TM Forum SID ensuring semantic interoperability across implementations.
  name: TM Forum Information Framework (SID) Alignment
- description: All TMF APIs follow identical REST operation patterns with consistent endpoint naming, HTTP methods, and schema conventions.
  name: Consistent REST/JSON Patterns
- description: Component-based framework built on TM Forum Open APIs for cloud-native, modular telecom platform design.
  name: Open Digital Architecture (ODA)
- description: API conformance test kits (CTK) and static CTKs validate implementation compliance to TM Forum API specifications.
  name: Conformance Testing
- description: APIs published with semantic versioning; both Swagger 2.0 (v4.x) and OpenAPI 3.0 (v5.x) formats available.
  name: Versioned Specifications
finops:
- has_sources: true
  method: generated
  name: TM Forum Finops
  primary_unit: ''
  service_category: Industry Standards Body
  slug: tm-forum-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tm-forum.png
integrations:
- description: Salesforce implements TMF620 and other Open APIs natively in Communications Cloud for CSP deployments.
  name: Salesforce Communications Cloud
- description: Amdocs BSS/OSS products implement TM Forum Open API interfaces for interoperability.
  name: Amdocs
- description: Ericsson telecom platforms expose TM Forum Open APIs for cloud-native BSS/OSS integration.
  name: Ericsson
- description: Nokia network management products implement TM Forum Open APIs for multi-vendor environments.
  name: Nokia
- description: Huawei BSS/OSS solutions support TM Forum Open API compliance for operator deployments.
  name: Huawei
- description: Pega for Communications implements TM Forum Open APIs including TMF620 Product Catalog.
  name: Pega Systems
json_schemas:
- name: AccountRef_FVO
  property_count: 0
  slug: tm-forum-accountref-fvo
- name: AccountRef_MVO
  property_count: 0
  slug: tm-forum-accountref-mvo
- name: AccountRef
  property_count: 0
  slug: tm-forum-accountref
- name: Addressable_FVO
  property_count: 1
  slug: tm-forum-addressable-fvo
- name: Addressable_MVO
  property_count: 0
  slug: tm-forum-addressable-mvo
- name: Addressable
  property_count: 2
  slug: tm-forum-addressable
- name: AgreementCreateEvent
  property_count: 12
  slug: tm-forum-agreement-create-event
- name: Agreement_Create
  property_count: 19
  slug: tm-forum-agreement-create
- name: AgreementDeleteEvent
  property_count: 12
  slug: tm-forum-agreement-delete-event
- name: Agreement
  property_count: 21
  slug: tm-forum-agreement
- name: AgreementSpecificationCreateEvent
  property_count: 12
  slug: tm-forum-agreement-specification-create-event
- name: AgreementSpecification_Create
  property_count: 15
  slug: tm-forum-agreement-specification-create
- name: AgreementSpecificationDeleteEvent
  property_count: 12
  slug: tm-forum-agreement-specification-delete-event
- name: AgreementSpecification
  property_count: 17
  slug: tm-forum-agreement-specification
- name: AgreementSpecificationStateChangeEvent
  property_count: 12
  slug: tm-forum-agreement-specification-state-change-event
- name: AgreementSpecification_Update
  property_count: 15
  slug: tm-forum-agreement-specification-update
- name: AgreementStateChangeEvent
  property_count: 12
  slug: tm-forum-agreement-state-change-event
- name: Agreement_Update
  property_count: 18
  slug: tm-forum-agreement-update
- name: AgreementItemRef_FVO
  property_count: 5
  slug: tm-forum-agreementitemref-fvo
- name: AgreementItemRef_MVO
  property_count: 5
  slug: tm-forum-agreementitemref-mvo
- name: AgreementItemRef
  property_count: 5
  slug: tm-forum-agreementitemref
- name: AgreementRef_FVO
  property_count: 0
  slug: tm-forum-agreementref-fvo
- name: AgreementRef_MVO
  property_count: 0
  slug: tm-forum-agreementref-mvo
- name: AgreementRef
  property_count: 0
  slug: tm-forum-agreementref
- name: AllowedProductAction_FVO
  property_count: 3
  slug: tm-forum-allowedproductaction-fvo
- name: AllowedProductAction_MVO
  property_count: 3
  slug: tm-forum-allowedproductaction-mvo
- name: AllowedProductAction
  property_count: 3
  slug: tm-forum-allowedproductaction
- name: AppointmentRef_FVO
  property_count: 1
  slug: tm-forum-appointmentref-fvo
- name: AppointmentRef_MVO
  property_count: 1
  slug: tm-forum-appointmentref-mvo
- name: AppointmentRef
  property_count: 1
  slug: tm-forum-appointmentref
- name: Attachment_FVO
  property_count: 8
  slug: tm-forum-attachment-fvo
- name: Attachment_MVO
  property_count: 8
  slug: tm-forum-attachment-mvo
- name: Attachment
  property_count: 8
  slug: tm-forum-attachment
- name: AttachmentRef_FVO
  property_count: 2
  slug: tm-forum-attachmentref-fvo
- name: AttachmentRef_MVO
  property_count: 2
  slug: tm-forum-attachmentref-mvo
- name: AttachmentRef
  property_count: 2
  slug: tm-forum-attachmentref
- name: AttachmentRefOrValue_FVO
  property_count: 0
  slug: tm-forum-attachmentreforvalue-fvo
- name: AttachmentRefOrValue_MVO
  property_count: 0
  slug: tm-forum-attachmentreforvalue-mvo
- name: AttachmentRefOrValue
  property_count: 0
  slug: tm-forum-attachmentreforvalue
- name: BaseEvent_FVO
  property_count: 10
  slug: tm-forum-baseevent-fvo
- name: BaseEvent_MVO
  property_count: 10
  slug: tm-forum-baseevent-mvo
- name: BaseEvent
  property_count: 10
  slug: tm-forum-baseevent
- name: BillFormat_Create
  property_count: 5
  slug: tm-forum-bill-format-create
- name: BillFormat
  property_count: 7
  slug: tm-forum-bill-format
- name: BillFormat_Update
  property_count: 5
  slug: tm-forum-bill-format-update
- name: BillPresentationMedia_Create
  property_count: 5
  slug: tm-forum-bill-presentation-media-create
- name: BillPresentationMedia
  property_count: 7
  slug: tm-forum-bill-presentation-media
- name: BillPresentationMedia_Update
  property_count: 5
  slug: tm-forum-bill-presentation-media-update
- name: BillingAccount_Create
  property_count: 19
  slug: tm-forum-billing-account-create
- name: BillingAccount
  property_count: 21
  slug: tm-forum-billing-account
- name: BillingAccount_Update
  property_count: 18
  slug: tm-forum-billing-account-update
- name: BillingCycleSpecification_Create
  property_count: 13
  slug: tm-forum-billing-cycle-specification-create
- name: BillingCycleSpecification
  property_count: 15
  slug: tm-forum-billing-cycle-specification
- name: BillingCycleSpecification_Update
  property_count: 13
  slug: tm-forum-billing-cycle-specification-update
- name: BillingAccountRef_FVO
  property_count: 1
  slug: tm-forum-billingaccountref-fvo
- name: BillingAccountRef_MVO
  property_count: 1
  slug: tm-forum-billingaccountref-mvo
- name: BillingAccountRef
  property_count: 1
  slug: tm-forum-billingaccountref
- name: BooleanArrayCharacteristic_FVO
  property_count: 1
  slug: tm-forum-booleanarraycharacteristic-fvo
- name: BooleanArrayCharacteristic_MVO
  property_count: 1
  slug: tm-forum-booleanarraycharacteristic-mvo
- name: BooleanArrayCharacteristic
  property_count: 1
  slug: tm-forum-booleanarraycharacteristic
- name: BooleanArrayCharacteristicValueSpecification_FVO
  property_count: 1
  slug: tm-forum-booleanarraycharacteristicvaluespecification-fvo
- name: BooleanArrayCharacteristicValueSpecification_MVO
  property_count: 1
  slug: tm-forum-booleanarraycharacteristicvaluespecification-mvo
- name: BooleanArrayCharacteristicValueSpecification
  property_count: 1
  slug: tm-forum-booleanarraycharacteristicvaluespecification
- name: BooleanCharacteristic_FVO
  property_count: 1
  slug: tm-forum-booleancharacteristic-fvo
- name: BooleanCharacteristic_MVO
  property_count: 1
  slug: tm-forum-booleancharacteristic-mvo
- name: BooleanCharacteristic
  property_count: 1
  slug: tm-forum-booleancharacteristic
- name: BooleanCharacteristicValueSpecification_FVO
  property_count: 1
  slug: tm-forum-booleancharacteristicvaluespecification-fvo
- name: BooleanCharacteristicValueSpecification_MVO
  property_count: 1
  slug: tm-forum-booleancharacteristicvaluespecification-mvo
- name: BooleanCharacteristicValueSpecification
  property_count: 1
  slug: tm-forum-booleancharacteristicvaluespecification
- name: BundledGroupProductOffering_FVO
  property_count: 5
  slug: tm-forum-bundledgroupproductoffering-fvo
- name: BundledGroupProductOffering_MVO
  property_count: 5
  slug: tm-forum-bundledgroupproductoffering-mvo
- name: BundledGroupProductOffering
  property_count: 5
  slug: tm-forum-bundledgroupproductoffering
- name: BundledGroupProductOfferingOption_FVO
  property_count: 2
  slug: tm-forum-bundledgroupproductofferingoption-fvo
- name: BundledGroupProductOfferingOption_MVO
  property_count: 2
  slug: tm-forum-bundledgroupproductofferingoption-mvo
- name: BundledGroupProductOfferingOption
  property_count: 2
  slug: tm-forum-bundledgroupproductofferingoption
- name: BundledProductOffering_FVO
  property_count: 1
  slug: tm-forum-bundledproductoffering-fvo
- name: BundledProductOffering_MVO
  property_count: 1
  slug: tm-forum-bundledproductoffering-mvo
- name: BundledProductOffering
  property_count: 1
  slug: tm-forum-bundledproductoffering
- name: BundledProductOfferingOption_FVO
  property_count: 3
  slug: tm-forum-bundledproductofferingoption-fvo
- name: BundledProductOfferingOption_MVO
  property_count: 3
  slug: tm-forum-bundledproductofferingoption-mvo
- name: BundledProductOfferingOption
  property_count: 3
  slug: tm-forum-bundledproductofferingoption
- name: BundledProductOfferingPriceRelationship_FVO
  property_count: 1
  slug: tm-forum-bundledproductofferingpricerelationship-fvo
- name: BundledProductOfferingPriceRelationship_MVO
  property_count: 1
  slug: tm-forum-bundledproductofferingpricerelationship-mvo
- name: BundledProductOfferingPriceRelationship
  property_count: 1
  slug: tm-forum-bundledproductofferingpricerelationship
- name: BundledProductSpecification_FVO
  property_count: 5
  slug: tm-forum-bundledproductspecification-fvo
- name: BundledProductSpecification_MVO
  property_count: 5
  slug: tm-forum-bundledproductspecification-mvo
- name: BundledProductSpecification
  property_count: 5
  slug: tm-forum-bundledproductspecification
- name: BusinessPartner_FVO
  property_count: 0
  slug: tm-forum-businesspartner-fvo
- name: BusinessPartner_MVO
  property_count: 0
  slug: tm-forum-businesspartner-mvo
- name: BusinessPartner
  property_count: 0
  slug: tm-forum-businesspartner
- name: CalendarPeriod_FVO
  property_count: 4
  slug: tm-forum-calendarperiod-fvo
- name: CalendarPeriod_MVO
  property_count: 4
  slug: tm-forum-calendarperiod-mvo
- name: CalendarPeriod
  property_count: 4
  slug: tm-forum-calendarperiod
- name: CancelServiceOrder_Create
  property_count: 6
  slug: tm-forum-cancel-service-order-create
- name: CancelServiceOrder
  property_count: 12
  slug: tm-forum-cancel-service-order
- name: CancelProductOrder_FVO
  property_count: 3
  slug: tm-forum-cancelproductorder-fvo
- name: CancelProductOrder_MVO
  property_count: 6
  slug: tm-forum-cancelproductorder-mvo
- name: CancelProductOrder
  property_count: 6
  slug: tm-forum-cancelproductorder
- name: CancelProductOrderCreateEvent
  property_count: 1
  slug: tm-forum-cancelproductordercreateevent
- name: CancelProductOrderCreateEventPayload
  property_count: 1
  slug: tm-forum-cancelproductordercreateeventpayload
- name: CancelProductOrderInformationRequiredEvent
  property_count: 1
  slug: tm-forum-cancelproductorderinformationrequiredevent
- name: CancelProductOrderInformationRequiredEventPayload
  property_count: 2
  slug: tm-forum-cancelproductorderinformationrequiredeventpayload
- name: CancelProductOrderRef_FVO
  property_count: 0
  slug: tm-forum-cancelproductorderref-fvo
- name: CancelProductOrderRef_MVO
  property_count: 0
  slug: tm-forum-cancelproductorderref-mvo
- name: CancelProductOrderRef
  property_count: 0
  slug: tm-forum-cancelproductorderref
- name: CancelProductOrderStateChangeEvent
  property_count: 1
  slug: tm-forum-cancelproductorderstatechangeevent
- name: CancelProductOrderStateChangeEventPayload
  property_count: 1
  slug: tm-forum-cancelproductorderstatechangeeventpayload
- name: Catalog_FVO
  property_count: 8
  slug: tm-forum-catalog-fvo
- name: Catalog_MVO
  property_count: 8
  slug: tm-forum-catalog-mvo
- name: Catalog
  property_count: 8
  slug: tm-forum-catalog
- name: Category_FVO
  property_count: 10
  slug: tm-forum-category-fvo
- name: Category_MVO
  property_count: 9
  slug: tm-forum-category-mvo
- name: Category
  property_count: 10
  slug: tm-forum-category
- name: CategoryAttributeValueChangeEvent
  property_count: 1
  slug: tm-forum-categoryattributevaluechangeevent
- name: CategoryAttributeValueChangeEventPayload
  property_count: 1
  slug: tm-forum-categoryattributevaluechangeeventpayload
- name: CategoryCreateEvent
  property_count: 1
  slug: tm-forum-categorycreateevent
- name: CategoryCreateEventPayload
  property_count: 1
  slug: tm-forum-categorycreateeventpayload
- name: CategoryDeleteEvent
  property_count: 1
  slug: tm-forum-categorydeleteevent
- name: CategoryDeleteEventPayload
  property_count: 1
  slug: tm-forum-categorydeleteeventpayload
- name: CategoryRef_FVO
  property_count: 1
  slug: tm-forum-categoryref-fvo
- name: CategoryRef_MVO
  property_count: 1
  slug: tm-forum-categoryref-mvo
- name: CategoryRef
  property_count: 1
  slug: tm-forum-categoryref
- name: CategoryStateChangeEvent
  property_count: 1
  slug: tm-forum-categorystatechangeevent
- name: CategoryStateChangeEventPayload
  property_count: 1
  slug: tm-forum-categorystatechangeeventpayload
- name: ChannelRef_FVO
  property_count: 0
  slug: tm-forum-channelref-fvo
- name: ChannelRef_MVO
  property_count: 0
  slug: tm-forum-channelref-mvo
- name: ChannelRef
  property_count: 0
  slug: tm-forum-channelref
- name: Characteristic_FVO
  property_count: 4
  slug: tm-forum-characteristic-fvo
- name: Characteristic_MVO
  property_count: 4
  slug: tm-forum-characteristic-mvo
- name: Characteristic
  property_count: 4
  slug: tm-forum-characteristic
- name: CharacteristicRelationship_FVO
  property_count: 2
  slug: tm-forum-characteristicrelationship-fvo
- name: CharacteristicRelationship_MVO
  property_count: 2
  slug: tm-forum-characteristicrelationship-mvo
- name: CharacteristicRelationship
  property_count: 2
  slug: tm-forum-characteristicrelationship
- name: CharacteristicSpecification_FVO
  property_count: 14
  slug: tm-forum-characteristicspecification-fvo
- name: CharacteristicSpecification_MVO
  property_count: 14
  slug: tm-forum-characteristicspecification-mvo
- name: CharacteristicSpecification
  property_count: 14
  slug: tm-forum-characteristicspecification
- name: CharacteristicSpecificationRelationship_FVO
  property_count: 6
  slug: tm-forum-characteristicspecificationrelationship-fvo
- name: CharacteristicSpecificationRelationship_MVO
  property_count: 6
  slug: tm-forum-characteristicspecificationrelationship-mvo
- name: CharacteristicSpecificationRelationship
  property_count: 6
  slug: tm-forum-characteristicspecificationrelationship
- name: CharacteristicValueSpecification_FVO
  property_count: 8
  slug: tm-forum-characteristicvaluespecification-fvo
- name: CharacteristicValueSpecification_MVO
  property_count: 8
  slug: tm-forum-characteristicvaluespecification-mvo
- name: CharacteristicValueSpecification
  property_count: 8
  slug: tm-forum-characteristicvaluespecification
- name: Consumer_FVO
  property_count: 0
  slug: tm-forum-consumer-fvo
- name: Consumer_MVO
  property_count: 0
  slug: tm-forum-consumer-mvo
- name: Consumer
  property_count: 0
  slug: tm-forum-consumer
- name: ContactMedium_FVO
  property_count: 4
  slug: tm-forum-contactmedium-fvo
- name: ContactMedium_MVO
  property_count: 4
  slug: tm-forum-contactmedium-mvo
- name: ContactMedium
  property_count: 4
  slug: tm-forum-contactmedium
- name: CreditProfile_FVO
  property_count: 4
  slug: tm-forum-creditprofile-fvo
- name: CreditProfile_MVO
  property_count: 4
  slug: tm-forum-creditprofile-mvo
- name: CreditProfile
  property_count: 4
  slug: tm-forum-creditprofile
- name: Customer_FVO
  property_count: 0
  slug: tm-forum-customer-fvo
- name: Customer_MVO
  property_count: 0
  slug: tm-forum-customer-mvo
- name: Customer
  property_count: 0
  slug: tm-forum-customer
- name: CustomerAttributeValueChangeEvent
  property_count: 1
  slug: tm-forum-customerattributevaluechangeevent
- name: CustomerAttributeValueChangeEventPayload
  property_count: 1
  slug: tm-forum-customerattributevaluechangeeventpayload
- name: CustomerCreateEvent
  property_count: 1
  slug: tm-forum-customercreateevent
- name: CustomerCreateEventPayload
  property_count: 1
  slug: tm-forum-customercreateeventpayload
- name: CustomerDeleteEvent
  property_count: 1
  slug: tm-forum-customerdeleteevent
- name: CustomerDeleteEventPayload
  property_count: 1
  slug: tm-forum-customerdeleteeventpayload
- name: CustomerStateChangeEvent
  property_count: 1
  slug: tm-forum-customerstatechangeevent
- name: CustomerStateChangeEventPayload
  property_count: 1
  slug: tm-forum-customerstatechangeeventpayload
- name: Disability
  property_count: 3
  slug: tm-forum-disability
- name: Duration
  property_count: 2
  slug: tm-forum-duration
- name: EmailContactMedium_FVO
  property_count: 1
  slug: tm-forum-emailcontactmedium-fvo
- name: EmailContactMedium_MVO
  property_count: 1
  slug: tm-forum-emailcontactmedium-mvo
- name: EmailContactMedium
  property_count: 1
  slug: tm-forum-emailcontactmedium
- name: Entity_FVO
  property_count: 0
  slug: tm-forum-entity-fvo
- name: Entity_MVO
  property_count: 0
  slug: tm-forum-entity-mvo
- name: Entity
  property_count: 0
  slug: tm-forum-entity
- name: EntityRef_FVO
  property_count: 4
  slug: tm-forum-entityref-fvo
- name: EntityRef_MVO
  property_count: 4
  slug: tm-forum-entityref-mvo
- name: EntityRef
  property_count: 4
  slug: tm-forum-entityref
- name: EntityRelationship_FVO
  property_count: 11
  slug: tm-forum-entityrelationship-fvo
- name: EntityRelationship_MVO
  property_count: 11
  slug: tm-forum-entityrelationship-mvo
- name: EntityRelationship
  property_count: 11
  slug: tm-forum-entityrelationship
- name: Error
  property_count: 5
  slug: tm-forum-error
- name: ErrorMessage_FVO
  property_count: 5
  slug: tm-forum-errormessage-fvo
- name: ErrorMessage_MVO
  property_count: 5
  slug: tm-forum-errormessage-mvo
- name: ErrorMessage
  property_count: 5
  slug: tm-forum-errormessage
- name: Event_FVO
  property_count: 16
  slug: tm-forum-event-fvo
- name: Event_MVO
  property_count: 16
  slug: tm-forum-event-mvo
- name: Event
  property_count: 16
  slug: tm-forum-event
- name: EventSubscriptionInput
  property_count: 2
  slug: tm-forum-event-subscription-input
- name: EventSubscription
  property_count: 3
  slug: tm-forum-event-subscription
- name: ExportJob_FVO
  property_count: 9
  slug: tm-forum-exportjob-fvo
- name: ExportJob_MVO
  property_count: 9
  slug: tm-forum-exportjob-mvo
- name: ExportJob
  property_count: 9
  slug: tm-forum-exportjob
- name: ExportJobCreateEvent
  property_count: 1
  slug: tm-forum-exportjobcreateevent
- name: ExportJobCreateEventPayload
  property_count: 1
  slug: tm-forum-exportjobcreateeventpayload
- name: ExportJobStateChangeEvent
  property_count: 1
  slug: tm-forum-exportjobstatechangeevent
- name: ExportJobStateChangeEventPayload
  property_count: 1
  slug: tm-forum-exportjobstatechangeeventpayload
- name: Expression_FVO
  property_count: 3
  slug: tm-forum-expression-fvo
- name: Expression_MVO
  property_count: 3
  slug: tm-forum-expression-mvo
- name: Expression
  property_count: 3
  slug: tm-forum-expression
- name: ExpressionLanguageEnum
  property_count: 0
  slug: tm-forum-expressionlanguageenum
- name: Extensible_FVO
  property_count: 3
  slug: tm-forum-extensible-fvo
- name: Extensible_MVO
  property_count: 0
  slug: tm-forum-extensible-mvo
- name: Extensible
  property_count: 3
  slug: tm-forum-extensible
- name: ExternalIdentifier_FVO
  property_count: 3
  slug: tm-forum-externalidentifier-fvo
- name: ExternalIdentifier_MVO
  property_count: 3
  slug: tm-forum-externalidentifier-mvo
- name: ExternalIdentifier
  property_count: 3
  slug: tm-forum-externalidentifier
- name: FaxContactMedium_FVO
  property_count: 1
  slug: tm-forum-faxcontactmedium-fvo
- name: FaxContactMedium_MVO
  property_count: 1
  slug: tm-forum-faxcontactmedium-mvo
- name: FaxContactMedium
  property_count: 1
  slug: tm-forum-faxcontactmedium
- name: FinancialAccount_Create
  property_count: 14
  slug: tm-forum-financial-account-create
- name: FinancialAccount
  property_count: 16
  slug: tm-forum-financial-account
- name: FinancialAccount_Update
  property_count: 13
  slug: tm-forum-financial-account-update
- name: FloatArrayCharacteristic_FVO
  property_count: 1
  slug: tm-forum-floatarraycharacteristic-fvo
- name: FloatArrayCharacteristic_MVO
  property_count: 1
  slug: tm-forum-floatarraycharacteristic-mvo
- name: FloatArrayCharacteristic
  property_count: 1
  slug: tm-forum-floatarraycharacteristic
- name: FloatArrayCharacteristicValueSpecification_FVO
  property_count: 1
  slug: tm-forum-floatarraycharacteristicvaluespecification-fvo
- name: FloatArrayCharacteristicValueSpecification_MVO
  property_count: 1
  slug: tm-forum-floatarraycharacteristicvaluespecification-mvo
- name: FloatArrayCharacteristicValueSpecification
  property_count: 1
  slug: tm-forum-floatarraycharacteristicvaluespecification
- name: FloatCharacteristic_FVO
  property_count: 1
  slug: tm-forum-floatcharacteristic-fvo
- name: FloatCharacteristic_MVO
  property_count: 1
  slug: tm-forum-floatcharacteristic-mvo
- name: FloatCharacteristic
  property_count: 1
  slug: tm-forum-floatcharacteristic
- name: FloatCharacteristicValueSpecification_FVO
  property_count: 1
  slug: tm-forum-floatcharacteristicvaluespecification-fvo
- name: FloatCharacteristicValueSpecification_MVO
  property_count: 1
  slug: tm-forum-floatcharacteristicvaluespecification-mvo
- name: FloatCharacteristicValueSpecification
  property_count: 1
  slug: tm-forum-floatcharacteristicvaluespecification
- name: GeographicAddress_FVO
  property_count: 17
  slug: tm-forum-geographicaddress-fvo
- name: GeographicAddress_MVO
  property_count: 17
  slug: tm-forum-geographicaddress-mvo
- name: GeographicAddress
  property_count: 17
  slug: tm-forum-geographicaddress
- name: GeographicAddressContactMedium_FVO
  property_count: 7
  slug: tm-forum-geographicaddresscontactmedium-fvo
- name: GeographicAddressContactMedium_MVO
  property_count: 7
  slug: tm-forum-geographicaddresscontactmedium-mvo
- name: GeographicAddressContactMedium
  property_count: 7
  slug: tm-forum-geographicaddresscontactmedium
- name: GeographicAddressRef_FVO
  property_count: 0
  slug: tm-forum-geographicaddressref-fvo
- name: GeographicAddressRef_MVO
  property_count: 0
  slug: tm-forum-geographicaddressref-mvo
- name: GeographicAddressRef
  property_count: 0
  slug: tm-forum-geographicaddressref
- name: GeographicLocation_FVO
  property_count: 4
  slug: tm-forum-geographiclocation-fvo
- name: GeographicLocation_MVO
  property_count: 4
  slug: tm-forum-geographiclocation-mvo
- name: GeographicLocation
  property_count: 4
  slug: tm-forum-geographiclocation
- name: GeographicLocationRef_FVO
  property_count: 0
  slug: tm-forum-geographiclocationref-fvo
- name: GeographicLocationRef_MVO
  property_count: 0
  slug: tm-forum-geographiclocationref-mvo
- name: GeographicLocationRef
  property_count: 0
  slug: tm-forum-geographiclocationref
- name: GeographicLocationRefOrValue_FVO
  property_count: 0
  slug: tm-forum-geographiclocationreforvalue-fvo
- name: GeographicLocationRefOrValue_MVO
  property_count: 0
  slug: tm-forum-geographiclocationreforvalue-mvo
- name: GeographicLocationRefOrValue
  property_count: 0
  slug: tm-forum-geographiclocationreforvalue
- name: GeographicSite_FVO
  property_count: 9
  slug: tm-forum-geographicsite-fvo
- name: GeographicSite_MVO
  property_count: 9
  slug: tm-forum-geographicsite-mvo
- name: GeographicSite
  property_count: 9
  slug: tm-forum-geographicsite
- name: GeographicSiteRelationship_FVO
  property_count: 5
  slug: tm-forum-geographicsiterelationship-fvo
- name: GeographicSiteRelationship_MVO
  property_count: 5
  slug: tm-forum-geographicsiterelationship-mvo
- name: GeographicSiteRelationship
  property_count: 5
  slug: tm-forum-geographicsiterelationship
- name: GeographicSubAddress_FVO
  property_count: 10
  slug: tm-forum-geographicsubaddress-fvo
- name: GeographicSubAddress_MVO
  property_count: 10
  slug: tm-forum-geographicsubaddress-mvo
- name: GeographicSubAddress
  property_count: 10
  slug: tm-forum-geographicsubaddress
- name: GeographicSubAddressUnit_FVO
  property_count: 2
  slug: tm-forum-geographicsubaddressunit-fvo
- name: GeographicSubAddressUnit_MVO
  property_count: 2
  slug: tm-forum-geographicsubaddressunit-mvo
- name: GeographicSubAddressUnit
  property_count: 2
  slug: tm-forum-geographicsubaddressunit
- name: HourPeriod_FVO
  property_count: 2
  slug: tm-forum-hourperiod-fvo
- name: HourPeriod_MVO
  property_count: 2
  slug: tm-forum-hourperiod-mvo
- name: HourPeriod
  property_count: 2
  slug: tm-forum-hourperiod
- name: Hub_FVO
  property_count: 2
  slug: tm-forum-hub-fvo
- name: Hub
  property_count: 3
  slug: tm-forum-hub
- name: ImportJob_FVO
  property_count: 8
  slug: tm-forum-importjob-fvo
- name: ImportJob_MVO
  property_count: 8
  slug: tm-forum-importjob-mvo
- name: ImportJob
  property_count: 8
  slug: tm-forum-importjob
- name: ImportJobCreateEvent
  property_count: 1
  slug: tm-forum-importjobcreateevent
- name: ImportJobCreateEventPayload
  property_count: 1
  slug: tm-forum-importjobcreateeventpayload
- name: ImportJobStateChangeEvent
  property_count: 1
  slug: tm-forum-importjobstatechangeevent
- name: ImportJobStateChangeEventPayload
  property_count: 1
  slug: tm-forum-importjobstatechangeeventpayload
- name: Individual_FVO
  property_count: 25
  slug: tm-forum-individual-fvo
- name: Individual_MVO
  property_count: 25
  slug: tm-forum-individual-mvo
- name: Individual
  property_count: 25
  slug: tm-forum-individual
- name: IndividualAttributeValueChangeEvent
  property_count: 1
  slug: tm-forum-individualattributevaluechangeevent
- name: IndividualAttributeValueChangeEventPayload
  property_count: 1
  slug: tm-forum-individualattributevaluechangeeventpayload
- name: IndividualCreateEvent
  property_count: 1
  slug: tm-forum-individualcreateevent
- name: IndividualCreateEventPayload
  property_count: 1
  slug: tm-forum-individualcreateeventpayload
- name: IndividualDeleteEvent
  property_count: 1
  slug: tm-forum-individualdeleteevent
- name: IndividualDeleteEventPayload
  property_count: 1
  slug: tm-forum-individualdeleteeventpayload
- name: IndividualIdentification_FVO
  property_count: 6
  slug: tm-forum-individualidentification-fvo
- name: IndividualIdentification_MVO
  property_count: 6
  slug: tm-forum-individualidentification-mvo
- name: IndividualIdentification
  property_count: 6
  slug: tm-forum-individualidentification
- name: IndividualStateChangeEvent
  property_count: 1
  slug: tm-forum-individualstatechangeevent
- name: IndividualStateChangeEventPayload
  property_count: 1
  slug: tm-forum-individualstatechangeeventpayload
- name: IndividualStateType
  property_count: 0
  slug: tm-forum-individualstatetype
- name: InitialProductOrderStateType
  property_count: 0
  slug: tm-forum-initialproductorderstatetype
- name: IntegerArrayCharacteristic_FVO
  property_count: 1
  slug: tm-forum-integerarraycharacteristic-fvo
- name: IntegerArrayCharacteristic_MVO
  property_count: 1
  slug: tm-forum-integerarraycharacteristic-mvo
- name: IntegerArrayCharacteristic
  property_count: 1
  slug: tm-forum-integerarraycharacteristic
- name: IntegerArrayCharacteristicValueSpecification_FVO
  property_count: 1
  slug: tm-forum-integerarraycharacteristicvaluespecification-fvo
- name: IntegerArrayCharacteristicValueSpecification_MVO
  property_count: 1
  slug: tm-forum-integerarraycharacteristicvaluespecification-mvo
- name: IntegerArrayCharacteristicValueSpecification
  property_count: 1
  slug: tm-forum-integerarraycharacteristicvaluespecification
- name: IntegerCharacteristic_FVO
  property_count: 1
  slug: tm-forum-integercharacteristic-fvo
- name: IntegerCharacteristic_MVO
  property_count: 1
  slug: tm-forum-integercharacteristic-mvo
- name: IntegerCharacteristic
  property_count: 1
  slug: tm-forum-integercharacteristic
- name: IntegerCharacteristicValueSpecification_FVO
  property_count: 1
  slug: tm-forum-integercharacteristicvaluespecification-fvo
- name: IntegerCharacteristicValueSpecification_MVO
  property_count: 1
  slug: tm-forum-integercharacteristicvaluespecification-mvo
- name: IntegerCharacteristicValueSpecification
  property_count: 1
  slug: tm-forum-integercharacteristicvaluespecification
- name: Intent_FVO
  property_count: 17
  slug: tm-forum-intent-fvo
- name: Intent_MVO
  property_count: 17
  slug: tm-forum-intent-mvo
- name: Intent
  property_count: 17
  slug: tm-forum-intent
- name: IntentRef_FVO
  property_count: 0
  slug: tm-forum-intentref-fvo
- name: IntentRef_MVO
  property_count: 0
  slug: tm-forum-intentref-mvo
- name: IntentRef
  property_count: 0
  slug: tm-forum-intentref
- name: IntentRefOrValue_FVO
  property_count: 0
  slug: tm-forum-intentreforvalue-fvo
- name: IntentRefOrValue_MVO
  property_count: 0
  slug: tm-forum-intentreforvalue-mvo
- name: IntentRefOrValue
  property_count: 0
  slug: tm-forum-intentreforvalue
- name: IntentSpecificationRef_FVO
  property_count: 0
  slug: tm-forum-intentspecificationref-fvo
- name: IntentSpecificationRef_MVO
  property_count: 0
  slug: tm-forum-intentspecificationref-mvo
- name: IntentSpecificationRef
  property_count: 0
  slug: tm-forum-intentspecificationref
- name: ItemActionType
  property_count: 0
  slug: tm-forum-itemactiontype
- name: JeopardyAlert_FVO
  property_count: 6
  slug: tm-forum-jeopardyalert-fvo
- name: JeopardyAlert_MVO
  property_count: 6
  slug: tm-forum-jeopardyalert-mvo
- name: JeopardyAlert
  property_count: 6
  slug: tm-forum-jeopardyalert
- name: JobStateType
  property_count: 0
  slug: tm-forum-jobstatetype
- name: JsonPatch
  property_count: 4
  slug: tm-forum-jsonpatch
- name: JsonPatchOperations
  property_count: 0
  slug: tm-forum-jsonpatchoperations
- name: LanguageAbility
  property_count: 8
  slug: tm-forum-languageability
- name: MapArrayCharacteristicValueSpecification_FVO
  property_count: 1
  slug: tm-forum-maparraycharacteristicvaluespecification-fvo
- name: MapArrayCharacteristicValueSpecification_MVO
  property_count: 1
  slug: tm-forum-maparraycharacteristicvaluespecification-mvo
- name: MapArrayCharacteristicValueSpecification
  property_count: 1
  slug: tm-forum-maparraycharacteristicvaluespecification
- name: MapCharacteristicValueSpecification_FVO
  property_count: 1
  slug: tm-forum-mapcharacteristicvaluespecification-fvo
- name: MapCharacteristicValueSpecification_MVO
  property_count: 1
  slug: tm-forum-mapcharacteristicvaluespecification-mvo
- name: MapCharacteristicValueSpecification
  property_count: 1
  slug: tm-forum-mapcharacteristicvaluespecification
- name: MarketSegmentRef_FVO
  property_count: 0
  slug: tm-forum-marketsegmentref-fvo
- name: MarketSegmentRef_MVO
  property_count: 0
  slug: tm-forum-marketsegmentref-mvo
- name: MarketSegmentRef
  property_count: 0
  slug: tm-forum-marketsegmentref
- name: Milestone_FVO
  property_count: 6
  slug: tm-forum-milestone-fvo
- name: Milestone_MVO
  property_count: 6
  slug: tm-forum-milestone-mvo
- name: Milestone
  property_count: 6
  slug: tm-forum-milestone
- name: Money
  property_count: 2
  slug: tm-forum-money
- name: Note_FVO
  property_count: 4
  slug: tm-forum-note-fvo
- name: Note_MVO
  property_count: 4
  slug: tm-forum-note-mvo
- name: Note
  property_count: 4
  slug: tm-forum-note
- name: NumberArrayCharacteristic_FVO
  property_count: 1
  slug: tm-forum-numberarraycharacteristic-fvo
- name: NumberArrayCharacteristic_MVO
  property_count: 1
  slug: tm-forum-numberarraycharacteristic-mvo
- name: NumberArrayCharacteristic
  property_count: 1
  slug: tm-forum-numberarraycharacteristic
- name: NumberArrayCharacteristicValueSpecification_FVO
  property_count: 1
  slug: tm-forum-numberarraycharacteristicvaluespecification-fvo
- name: NumberArrayCharacteristicValueSpecification_MVO
  property_count: 1
  slug: tm-forum-numberarraycharacteristicvaluespecification-mvo
- name: NumberArrayCharacteristicValueSpecification
  property_count: 1
  slug: tm-forum-numberarraycharacteristicvaluespecification
- name: NumberCharacteristic_FVO
  property_count: 1
  slug: tm-forum-numbercharacteristic-fvo
- name: NumberCharacteristic_MVO
  property_count: 1
  slug: tm-forum-numbercharacteristic-mvo
- name: NumberCharacteristic
  property_count: 1
  slug: tm-forum-numbercharacteristic
- name: NumberCharacteristicValueSpecification_FVO
  property_count: 1
  slug: tm-forum-numbercharacteristicvaluespecification-fvo
- name: NumberCharacteristicValueSpecification_MVO
  property_count: 1
  slug: tm-forum-numbercharacteristicvaluespecification-mvo
- name: NumberCharacteristicValueSpecification
  property_count: 1
  slug: tm-forum-numbercharacteristicvaluespecification
- name: ObjectArrayCharacteristic_FVO
  property_count: 1
  slug: tm-forum-objectarraycharacteristic-fvo
- name: ObjectArrayCharacteristic_MVO
  property_count: 1
  slug: tm-forum-objectarraycharacteristic-mvo
- name: ObjectArrayCharacteristic
  property_count: 1
  slug: tm-forum-objectarraycharacteristic
- name: ObjectArrayCharacteristicValueSpecification_FVO
  property_count: 1
  slug: tm-forum-objectarraycharacteristicvaluespecification-fvo
- name: ObjectArrayCharacteristicValueSpecification_MVO
  property_count: 1
  slug: tm-forum-objectarraycharacteristicvaluespecification-mvo
- name: ObjectArrayCharacteristicValueSpecification
  property_count: 1
  slug: tm-forum-objectarraycharacteristicvaluespecification
- name: ObjectCharacteristic_FVO
  property_count: 1
  slug: tm-forum-objectcharacteristic-fvo
- name: ObjectCharacteristic_MVO
  property_count: 1
  slug: tm-forum-objectcharacteristic-mvo
- name: ObjectCharacteristic
  property_count: 1
  slug: tm-forum-objectcharacteristic
- name: ObjectCharacteristicValueSpecification_FVO
  property_count: 1
  slug: tm-forum-objectcharacteristicvaluespecification-fvo
- name: ObjectCharacteristicValueSpecification_MVO
  property_count: 1
  slug: tm-forum-objectcharacteristicvaluespecification-mvo
- name: ObjectCharacteristicValueSpecification
  property_count: 1
  slug: tm-forum-objectcharacteristicvaluespecification
- name: OrderItemRelationship_FVO
  property_count: 2
  slug: tm-forum-orderitemrelationship-fvo
- name: OrderItemRelationship_MVO
  property_count: 2
  slug: tm-forum-orderitemrelationship-mvo
- name: OrderItemRelationship
  property_count: 2
  slug: tm-forum-orderitemrelationship
- name: OrderPrice_FVO
  property_count: 9
  slug: tm-forum-orderprice-fvo
- name: OrderPrice_MVO
  property_count: 9
  slug: tm-forum-orderprice-mvo
- name: OrderPrice
  property_count: 9
  slug: tm-forum-orderprice
- name: OrderRelationship_FVO
  property_count: 3
  slug: tm-forum-orderrelationship-fvo
- name: OrderRelationship_MVO
  property_count: 3
  slug: tm-forum-orderrelationship-mvo
- name: OrderRelationship
  property_count: 3
  slug: tm-forum-orderrelationship
- name: OrderTerm_FVO
  property_count: 3
  slug: tm-forum-orderterm-fvo
- name: OrderTerm_MVO
  property_count: 3
  slug: tm-forum-orderterm-mvo
- name: OrderTerm
  property_count: 3
  slug: tm-forum-orderterm
- name: Organization_FVO
  property_count: 12
  slug: tm-forum-organization-fvo
- name: Organization_MVO
  property_count: 12
  slug: tm-forum-organization-mvo
- name: Organization
  property_count: 12
  slug: tm-forum-organization
- name: OrganizationAttributeValueChangeEvent
  property_count: 1
  slug: tm-forum-organizationattributevaluechangeevent
- name: OrganizationAttributeValueChangeEventPayload
  property_count: 1
  slug: tm-forum-organizationattributevaluechangeeventpayload
- name: OrganizationChildRelationship_FVO
  property_count: 2
  slug: tm-forum-organizationchildrelationship-fvo
- name: OrganizationChildRelationship_MVO
  property_count: 2
  slug: tm-forum-organizationchildrelationship-mvo
- name: OrganizationChildRelationship
  property_count: 2
  slug: tm-forum-organizationchildrelationship
- name: OrganizationCreateEvent
  property_count: 1
  slug: tm-forum-organizationcreateevent
- name: OrganizationCreateEventPayload
  property_count: 1
  slug: tm-forum-organizationcreateeventpayload
- name: OrganizationDeleteEvent
  property_count: 1
  slug: tm-forum-organizationdeleteevent
- name: OrganizationDeleteEventPayload
  property_count: 1
  slug: tm-forum-organizationdeleteeventpayload
- name: OrganizationIdentification_FVO
  property_count: 6
  slug: tm-forum-organizationidentification-fvo
- name: OrganizationIdentification_MVO
  property_count: 6
  slug: tm-forum-organizationidentification-mvo
- name: OrganizationIdentification
  property_count: 6
  slug: tm-forum-organizationidentification
- name: OrganizationParentRelationship_FVO
  property_count: 2
  slug: tm-forum-organizationparentrelationship-fvo
- name: OrganizationParentRelationship_MVO
  property_count: 2
  slug: tm-forum-organizationparentrelationship-mvo
- name: OrganizationParentRelationship
  property_count: 2
  slug: tm-forum-organizationparentrelationship
- name: OrganizationRef_FVO
  property_count: 0
  slug: tm-forum-organizationref-fvo
- name: OrganizationRef_MVO
  property_count: 0
  slug: tm-forum-organizationref-mvo
- name: OrganizationRef
  property_count: 0
  slug: tm-forum-organizationref
- name: OrganizationStateChangeEvent
  property_count: 1
  slug: tm-forum-organizationstatechangeevent
- name: OrganizationStateChangeEventPayload
  property_count: 1
  slug: tm-forum-organizationstatechangeeventpayload
- name: OrganizationStateType
  property_count: 0
  slug: tm-forum-organizationstatetype
- name: OtherNameIndividual
  property_count: 12
  slug: tm-forum-othernameindividual
- name: OtherNameOrganization_FVO
  property_count: 4
  slug: tm-forum-othernameorganization-fvo
- name: OtherNameOrganization_MVO
  property_count: 4
  slug: tm-forum-othernameorganization-mvo
- name: OtherNameOrganization
  property_count: 4
  slug: tm-forum-othernameorganization
- name: PartyAccount_Create
  property_count: 19
  slug: tm-forum-party-account-create
- name: PartyAccount
  property_count: 21
  slug: tm-forum-party-account
- name: PartyAccount_Update
  property_count: 18
  slug: tm-forum-party-account-update
- name: Party_FVO
  property_count: 6
  slug: tm-forum-party-fvo
- name: Party_MVO
  property_count: 6
  slug: tm-forum-party-mvo
- name: Party
  property_count: 6
  slug: tm-forum-party
- name: PartyCreditProfile_FVO
  property_count: 5
  slug: tm-forum-partycreditprofile-fvo
- name: PartyCreditProfile_MVO
  property_count: 5
  slug: tm-forum-partycreditprofile-mvo
- name: PartyCreditProfile
  property_count: 5
  slug: tm-forum-partycreditprofile
- name: PartyOrPartyRole_FVO
  property_count: 0
  slug: tm-forum-partyorpartyrole-fvo
- name: PartyOrPartyRole_MVO
  property_count: 0
  slug: tm-forum-partyorpartyrole-mvo
- name: PartyOrPartyRole
  property_count: 0
  slug: tm-forum-partyorpartyrole
- name: PartyRef_FVO
  property_count: 0
  slug: tm-forum-partyref-fvo
- name: PartyRef_MVO
  property_count: 0
  slug: tm-forum-partyref-mvo
- name: PartyRef
  property_count: 0
  slug: tm-forum-partyref
- name: PartyRefOrPartyRoleRef_FVO
  property_count: 0
  slug: tm-forum-partyreforpartyroleref-fvo
- name: PartyRefOrPartyRoleRef_MVO
  property_count: 0
  slug: tm-forum-partyreforpartyroleref-mvo
- name: PartyRefOrPartyRoleRef
  property_count: 0
  slug: tm-forum-partyreforpartyroleref
- name: PartyRole_FVO
  property_count: 15
  slug: tm-forum-partyrole-fvo
- name: PartyRole_MVO
  property_count: 15
  slug: tm-forum-partyrole-mvo
- name: PartyRole
  property_count: 15
  slug: tm-forum-partyrole
- name: PartyRoleRef_FVO
  property_count: 2
  slug: tm-forum-partyroleref-fvo
- name: PartyRoleRef_MVO
  property_count: 2
  slug: tm-forum-partyroleref-mvo
- name: PartyRoleRef
  property_count: 2
  slug: tm-forum-partyroleref
- name: PartyRoleSpecificationRef_FVO
  property_count: 0
  slug: tm-forum-partyrolespecificationref-fvo
- name: PartyRoleSpecificationRef_MVO
  property_count: 0
  slug: tm-forum-partyrolespecificationref-mvo
- name: PartyRoleSpecificationRef
  property_count: 0
  slug: tm-forum-partyrolespecificationref
- name: PaymentMethodRef_FVO
  property_count: 0
  slug: tm-forum-paymentmethodref-fvo
- name: PaymentMethodRef_MVO
  property_count: 0
  slug: tm-forum-paymentmethodref-mvo
- name: PaymentMethodRef
  property_count: 0
  slug: tm-forum-paymentmethodref
- name: PaymentRef_FVO
  property_count: 0
  slug: tm-forum-paymentref-fvo
- name: PaymentRef_MVO
  property_count: 0
  slug: tm-forum-paymentref-mvo
- name: PaymentRef
  property_count: 0
  slug: tm-forum-paymentref
- name: PhoneContactMedium_FVO
  property_count: 1
  slug: tm-forum-phonecontactmedium-fvo
- name: PhoneContactMedium_MVO
  property_count: 1
  slug: tm-forum-phonecontactmedium-mvo
- name: PhoneContactMedium
  property_count: 1
  slug: tm-forum-phonecontactmedium
- name: Place_FVO
  property_count: 0
  slug: tm-forum-place-fvo
- name: Place_MVO
  property_count: 0
  slug: tm-forum-place-mvo
- name: Place
  property_count: 0
  slug: tm-forum-place
- name: PlaceRef_FVO
  property_count: 0
  slug: tm-forum-placeref-fvo
- name: PlaceRef_MVO
  property_count: 0
  slug: tm-forum-placeref-mvo
- name: PlaceRef
  property_count: 0
  slug: tm-forum-placeref
- name: PlaceRefOrValue_FVO
  property_count: 0
  slug: tm-forum-placereforvalue-fvo
- name: PlaceRefOrValue_MVO
  property_count: 0
  slug: tm-forum-placereforvalue-mvo
- name: PlaceRefOrValue
  property_count: 0
  slug: tm-forum-placereforvalue
- name: PolicyRef_FVO
  property_count: 6
  slug: tm-forum-policyref-fvo
- name: PolicyRef_MVO
  property_count: 6
  slug: tm-forum-policyref-mvo
- name: PolicyRef
  property_count: 6
  slug: tm-forum-policyref
- name: Price_FVO
  property_count: 4
  slug: tm-forum-price-fvo
- name: Price_MVO
  property_count: 4
  slug: tm-forum-price-mvo
- name: Price
  property_count: 4
  slug: tm-forum-price
- name: PriceAlteration_FVO
  property_count: 9
  slug: tm-forum-pricealteration-fvo
- name: PriceAlteration_MVO
  property_count: 9
  slug: tm-forum-pricealteration-mvo
- name: PriceAlteration
  property_count: 9
  slug: tm-forum-pricealteration
- name: PricingLogicAlgorithm_FVO
  property_count: 4
  slug: tm-forum-pricinglogicalgorithm-fvo
- name: PricingLogicAlgorithm_MVO
  property_count: 4
  slug: tm-forum-pricinglogicalgorithm-mvo
- name: PricingLogicAlgorithm
  property_count: 4
  slug: tm-forum-pricinglogicalgorithm
- name: Producer_FVO
  property_count: 0
  slug: tm-forum-producer-fvo
- name: Producer_MVO
  property_count: 0
  slug: tm-forum-producer-mvo
- name: Producer
  property_count: 0
  slug: tm-forum-producer
- name: Product_FVO
  property_count: 25
  slug: tm-forum-product-fvo
- name: Product_MVO
  property_count: 25
  slug: tm-forum-product-mvo
- name: Product
  property_count: 25
  slug: tm-forum-product
- name: ProductAttributeValueChangeEvent
  property_count: 1
  slug: tm-forum-productattributevaluechangeevent
- name: ProductAttributeValueChangePayload
  property_count: 1
  slug: tm-forum-productattributevaluechangepayload
- name: ProductBatchEvent
  property_count: 1
  slug: tm-forum-productbatchevent
- name: ProductBatchEventPayload
  property_count: 1
  slug: tm-forum-productbatcheventpayload
- name: ProductCatalog_FVO
  property_count: 1
  slug: tm-forum-productcatalog-fvo
- name: ProductCatalog_MVO
  property_count: 1
  slug: tm-forum-productcatalog-mvo
- name: ProductCatalog
  property_count: 1
  slug: tm-forum-productcatalog
- name: ProductCatalogAttributeValueChangeEvent
  property_count: 1
  slug: tm-forum-productcatalogattributevaluechangeevent
- name: ProductCatalogAttributeValueChangeEventPayload
  property_count: 1
  slug: tm-forum-productcatalogattributevaluechangeeventpayload
- name: ProductCatalogCreateEvent
  property_count: 1
  slug: tm-forum-productcatalogcreateevent
- name: ProductCatalogCreateEventPayload
  property_count: 1
  slug: tm-forum-productcatalogcreateeventpayload
- name: ProductCatalogDeleteEvent
  property_count: 1
  slug: tm-forum-productcatalogdeleteevent
- name: ProductCatalogDeleteEventPayload
  property_count: 1
  slug: tm-forum-productcatalogdeleteeventpayload
- name: ProductCatalogStateChangeEvent
  property_count: 1
  slug: tm-forum-productcatalogstatechangeevent
- name: ProductCatalogStateChangeEventPayload
  property_count: 1
  slug: tm-forum-productcatalogstatechangeeventpayload
- name: ProductCreateEvent
  property_count: 1
  slug: tm-forum-productcreateevent
- name: ProductCreateEventPayload
  property_count: 1
  slug: tm-forum-productcreateeventpayload
- name: ProductDeleteEvent
  property_count: 1
  slug: tm-forum-productdeleteevent
- name: ProductDeleteEventPayload
  property_count: 1
  slug: tm-forum-productdeleteeventpayload
- name: ProductOffering_FVO
  property_count: 29
  slug: tm-forum-productoffering-fvo
- name: ProductOffering_MVO
  property_count: 28
  slug: tm-forum-productoffering-mvo
- name: ProductOffering
  property_count: 29
  slug: tm-forum-productoffering
- name: ProductOfferingAttributeValueChangeEvent
  property_count: 1
  slug: tm-forum-productofferingattributevaluechangeevent
- name: ProductOfferingAttributeValueChangeEventPayload
  property_count: 1
  slug: tm-forum-productofferingattributevaluechangeeventpayload
- name: ProductOfferingCreateEvent
  property_count: 1
  slug: tm-forum-productofferingcreateevent
- name: ProductOfferingCreateEventPayload
  property_count: 1
  slug: tm-forum-productofferingcreateeventpayload
- name: ProductOfferingDeleteEvent
  property_count: 1
  slug: tm-forum-productofferingdeleteevent
- name: ProductOfferingDeleteEventPayload
  property_count: 1
  slug: tm-forum-productofferingdeleteeventpayload
- name: ProductOfferingPrice_FVO
  property_count: 22
  slug: tm-forum-productofferingprice-fvo
- name: ProductOfferingPrice_MVO
  property_count: 21
  slug: tm-forum-productofferingprice-mvo
- name: ProductOfferingPrice
  property_count: 22
  slug: tm-forum-productofferingprice
- name: ProductOfferingPriceAttributeValueChangeEvent
  property_count: 1
  slug: tm-forum-productofferingpriceattributevaluechangeevent
- name: ProductOfferingPriceAttributeValueChangeEventPayload
  property_count: 1
  slug: tm-forum-productofferingpriceattributevaluechangeeventpayload
- name: ProductOfferingPriceCreateEvent
  property_count: 1
  slug: tm-forum-productofferingpricecreateevent
- name: ProductOfferingPriceCreateEventPayload
  property_count: 1
  slug: tm-forum-productofferingpricecreateeventpayload
- name: ProductOfferingPriceDeleteEvent
  property_count: 1
  slug: tm-forum-productofferingpricedeleteevent
- name: ProductOfferingPriceDeleteEventPayload
  property_count: 1
  slug: tm-forum-productofferingpricedeleteeventpayload
- name: ProductOfferingPriceRef_FVO
  property_count: 1
  slug: tm-forum-productofferingpriceref-fvo
- name: ProductOfferingPriceRef_MVO
  property_count: 1
  slug: tm-forum-productofferingpriceref-mvo
- name: ProductOfferingPriceRef
  property_count: 1
  slug: tm-forum-productofferingpriceref
- name: ProductOfferingPriceRefOrValue_FVO
  property_count: 0
  slug: tm-forum-productofferingpricereforvalue-fvo
- name: ProductOfferingPriceRefOrValue_MVO
  property_count: 0
  slug: tm-forum-productofferingpricereforvalue-mvo
- name: ProductOfferingPriceRefOrValue
  property_count: 0
  slug: tm-forum-productofferingpricereforvalue
- name: ProductOfferingPriceRelationship_FVO
  property_count: 3
  slug: tm-forum-productofferingpricerelationship-fvo
- name: ProductOfferingPriceRelationship_MVO
  property_count: 3
  slug: tm-forum-productofferingpricerelationship-mvo
- name: ProductOfferingPriceRelationship
  property_count: 3
  slug: tm-forum-productofferingpricerelationship
- name: ProductOfferingPriceStateChangeEvent
  property_count: 1
  slug: tm-forum-productofferingpricestatechangeevent
- name: ProductOfferingPriceStateChangeEventPayload
  property_count: 1
  slug: tm-forum-productofferingpricestatechangeeventpayload
- name: ProductOfferingQualificationItemRef_FVO
  property_count: 5
  slug: tm-forum-productofferingqualificationitemref-fvo
- name: ProductOfferingQualificationItemRef_MVO
  property_count: 5
  slug: tm-forum-productofferingqualificationitemref-mvo
- name: ProductOfferingQualificationItemRef
  property_count: 5
  slug: tm-forum-productofferingqualificationitemref
- name: ProductOfferingQualificationRef_FVO
  property_count: 0
  slug: tm-forum-productofferingqualificationref-fvo
- name: ProductOfferingQualificationRef_MVO
  property_count: 0
  slug: tm-forum-productofferingqualificationref-mvo
- name: ProductOfferingQualificationRef
  property_count: 0
  slug: tm-forum-productofferingqualificationref
- name: ProductOfferingRef_FVO
  property_count: 1
  slug: tm-forum-productofferingref-fvo
- name: ProductOfferingRef_MVO
  property_count: 1
  slug: tm-forum-productofferingref-mvo
- name: ProductOfferingRef
  property_count: 1
  slug: tm-forum-productofferingref
- name: ProductOfferingRelationship_FVO
  property_count: 5
  slug: tm-forum-productofferingrelationship-fvo
- name: ProductOfferingRelationship_MVO
  property_count: 5
  slug: tm-forum-productofferingrelationship-mvo
- name: ProductOfferingRelationship
  property_count: 5
  slug: tm-forum-productofferingrelationship
- name: ProductOfferingStateChangeEvent
  property_count: 1
  slug: tm-forum-productofferingstatechangeevent
- name: ProductOfferingStateChangeEventPayload
  property_count: 1
  slug: tm-forum-productofferingstatechangeeventpayload
- name: ProductOfferingTerm_FVO
  property_count: 4
  slug: tm-forum-productofferingterm-fvo
- name: ProductOfferingTerm_MVO
  property_count: 4
  slug: tm-forum-productofferingterm-mvo
- name: ProductOfferingTerm
  property_count: 4
  slug: tm-forum-productofferingterm
- name: ProductOrder_FVO
  property_count: 22
  slug: tm-forum-productorder-fvo
- name: ProductOrder_MVO
  property_count: 26
  slug: tm-forum-productorder-mvo
- name: ProductOrder
  property_count: 28
  slug: tm-forum-productorder
- name: ProductOrderAttributeValueChangeEvent
  property_count: 1
  slug: tm-forum-productorderattributevaluechangeevent
- name: ProductOrderAttributeValueChangePayload
  property_count: 1
  slug: tm-forum-productorderattributevaluechangepayload
- name: ProductOrderCreateEvent
  property_count: 1
  slug: tm-forum-productordercreateevent
- name: ProductOrderCreateEventPayload
  property_count: 1
  slug: tm-forum-productordercreateeventpayload
- name: ProductOrderDeleteEvent
  property_count: 1
  slug: tm-forum-productorderdeleteevent
- name: ProductOrderDeleteEventPayload
  property_count: 1
  slug: tm-forum-productorderdeleteeventpayload
- name: ProductOrderErrorMessage_FVO
  property_count: 2
  slug: tm-forum-productordererrormessage-fvo
- name: ProductOrderErrorMessage_MVO
  property_count: 2
  slug: tm-forum-productordererrormessage-mvo
- name: ProductOrderErrorMessage
  property_count: 2
  slug: tm-forum-productordererrormessage
- name: ProductOrderErrorMessageEvent
  property_count: 1
  slug: tm-forum-productordererrormessageevent
- name: ProductOrderErrorMessagePayload
  property_count: 1
  slug: tm-forum-productordererrormessagepayload
- name: ProductOrderInformationRequiredEvent
  property_count: 1
  slug: tm-forum-productorderinformationrequiredevent
- name: ProductOrderInformationRequiredEventPayload
  property_count: 2
  slug: tm-forum-productorderinformationrequiredeventpayload
- name: ProductOrderItem_FVO
  property_count: 18
  slug: tm-forum-productorderitem-fvo
- name: ProductOrderItem_MVO
  property_count: 18
  slug: tm-forum-productorderitem-mvo
- name: ProductOrderItem
  property_count: 18
  slug: tm-forum-productorderitem
- name: ProductOrderItemRef_FVO
  property_count: 4
  slug: tm-forum-productorderitemref-fvo
- name: ProductOrderItemRef_MVO
  property_count: 4
  slug: tm-forum-productorderitemref-mvo
- name: ProductOrderItemRef
  property_count: 4
  slug: tm-forum-productorderitemref
- name: ProductOrderItemRelationshipType
  property_count: 0
  slug: tm-forum-productorderitemrelationshiptype
- name: ProductOrderItemStateType
  property_count: 0
  slug: tm-forum-productorderitemstatetype
- name: ProductOrderJeopardyAlert_FVO
  property_count: 1
  slug: tm-forum-productorderjeopardyalert-fvo
- name: ProductOrderJeopardyAlert_MVO
  property_count: 1
  slug: tm-forum-productorderjeopardyalert-mvo
- name: ProductOrderJeopardyAlert
  property_count: 1
  slug: tm-forum-productorderjeopardyalert
- name: ProductOrderJeopardyAlertEvent
  property_count: 1
  slug: tm-forum-productorderjeopardyalertevent
- name: ProductOrderJeopardyAlertPayload
  property_count: 1
  slug: tm-forum-productorderjeopardyalertpayload
- name: ProductOrderMilestone_FVO
  property_count: 1
  slug: tm-forum-productordermilestone-fvo
- name: ProductOrderMilestone_MVO
  property_count: 1
  slug: tm-forum-productordermilestone-mvo
- name: ProductOrderMilestone
  property_count: 1
  slug: tm-forum-productordermilestone
- name: ProductOrderMilestoneEvent
  property_count: 1
  slug: tm-forum-productordermilestoneevent
- name: ProductOrderMilestonePayload
  property_count: 1
  slug: tm-forum-productordermilestonepayload
- name: ProductOrderRef_FVO
  property_count: 0
  slug: tm-forum-productorderref-fvo
- name: ProductOrderRef_MVO
  property_count: 0
  slug: tm-forum-productorderref-mvo
- name: ProductOrderRef
  property_count: 0
  slug: tm-forum-productorderref
- name: ProductOrderStateChangeEvent
  property_count: 1
  slug: tm-forum-productorderstatechangeevent
- name: ProductOrderStateChangeEventPayload
  property_count: 1
  slug: tm-forum-productorderstatechangeeventpayload
- name: ProductOrderStateType
  property_count: 0
  slug: tm-forum-productorderstatetype
- name: ProductPrice_FVO
  property_count: 8
  slug: tm-forum-productprice-fvo
- name: ProductPrice_MVO
  property_count: 8
  slug: tm-forum-productprice-mvo
- name: ProductPrice
  property_count: 8
  slug: tm-forum-productprice
- name: ProductRef_FVO
  property_count: 0
  slug: tm-forum-productref-fvo
- name: ProductRef_MVO
  property_count: 0
  slug: tm-forum-productref-mvo
- name: ProductRef
  property_count: 0
  slug: tm-forum-productref
- name: ProductRefOrValue_FVO
  property_count: 0
  slug: tm-forum-productreforvalue-fvo
- name: ProductRefOrValue_MVO
  property_count: 0
  slug: tm-forum-productreforvalue-mvo
- name: ProductRefOrValue
  property_count: 0
  slug: tm-forum-productreforvalue
- name: ProductRelationship_FVO
  property_count: 2
  slug: tm-forum-productrelationship-fvo
- name: ProductRelationship_MVO
  property_count: 2
  slug: tm-forum-productrelationship-mvo
- name: ProductRelationship
  property_count: 2
  slug: tm-forum-productrelationship
- name: ProductRelationshipType
  property_count: 0
  slug: tm-forum-productrelationshiptype
- name: ProductSpecification_FVO
  property_count: 21
  slug: tm-forum-productspecification-fvo
- name: ProductSpecification_MVO
  property_count: 20
  slug: tm-forum-productspecification-mvo
- name: ProductSpecification
  property_count: 21
  slug: tm-forum-productspecification
- name: ProductSpecificationAttributeValueChangeEvent
  property_count: 1
  slug: tm-forum-productspecificationattributevaluechangeevent
- name: ProductSpecificationAttributeValueChangeEventPayload
  property_count: 1
  slug: tm-forum-productspecificationattributevaluechangeeventpayload
- name: ProductSpecificationCharacteristicValueUse_FVO
  property_count: 9
  slug: tm-forum-productspecificationcharacteristicvalueuse-fvo
- name: ProductSpecificationCharacteristicValueUse_MVO
  property_count: 9
  slug: tm-forum-productspecificationcharacteristicvalueuse-mvo
- name: ProductSpecificationCharacteristicValueUse
  property_count: 9
  slug: tm-forum-productspecificationcharacteristicvalueuse
- name: ProductSpecificationCreateEvent
  property_count: 1
  slug: tm-forum-productspecificationcreateevent
- name: ProductSpecificationCreateEventPayload
  property_count: 1
  slug: tm-forum-productspecificationcreateeventpayload
- name: ProductSpecificationDeleteEvent
  property_count: 1
  slug: tm-forum-productspecificationdeleteevent
- name: ProductSpecificationDeleteEventPayload
  property_count: 1
  slug: tm-forum-productspecificationdeleteeventpayload
- name: ProductSpecificationRef_FVO
  property_count: 2
  slug: tm-forum-productspecificationref-fvo
- name: ProductSpecificationRef_MVO
  property_count: 2
  slug: tm-forum-productspecificationref-mvo
- name: ProductSpecificationRef
  property_count: 2
  slug: tm-forum-productspecificationref
- name: ProductSpecificationRelationship_FVO
  property_count: 4
  slug: tm-forum-productspecificationrelationship-fvo
- name: ProductSpecificationRelationship_MVO
  property_count: 4
  slug: tm-forum-productspecificationrelationship-mvo
- name: ProductSpecificationRelationship
  property_count: 4
  slug: tm-forum-productspecificationrelationship
- name: ProductSpecificationStateChangeEvent
  property_count: 1
  slug: tm-forum-productspecificationstatechangeevent
- name: ProductSpecificationStateChangeEventPayload
  property_count: 1
  slug: tm-forum-productspecificationstatechangeeventpayload
- name: ProductStateChangeEvent
  property_count: 1
  slug: tm-forum-productstatechangeevent
- name: ProductStateChangeEventPayload
  property_count: 1
  slug: tm-forum-productstatechangeeventpayload
- name: ProductStatusType
  property_count: 0
  slug: tm-forum-productstatustype
- name: ProductTerm_FVO
  property_count: 4
  slug: tm-forum-productterm-fvo
- name: ProductTerm_MVO
  property_count: 4
  slug: tm-forum-productterm-mvo
- name: ProductTerm
  property_count: 4
  slug: tm-forum-productterm
- name: Quantity
  property_count: 2
  slug: tm-forum-quantity
- name: Quote_Create
  property_count: 19
  slug: tm-forum-quote-create
- name: Quote
  property_count: 26
  slug: tm-forum-quote
- name: Quote_Update
  property_count: 23
  slug: tm-forum-quote-update
- name: QuoteItemRef_FVO
  property_count: 4
  slug: tm-forum-quoteitemref-fvo
- name: QuoteItemRef_MVO
  property_count: 4
  slug: tm-forum-quoteitemref-mvo
- name: QuoteItemRef
  property_count: 4
  slug: tm-forum-quoteitemref
- name: QuoteRef_FVO
  property_count: 0
  slug: tm-forum-quoteref-fvo
- name: QuoteRef_MVO
  property_count: 0
  slug: tm-forum-quoteref-mvo
- name: QuoteRef
  property_count: 0
  slug: tm-forum-quoteref
- name: RelatedChannel_FVO
  property_count: 2
  slug: tm-forum-relatedchannel-fvo
- name: RelatedChannel_MVO
  property_count: 2
  slug: tm-forum-relatedchannel-mvo
- name: RelatedChannel
  property_count: 2
  slug: tm-forum-relatedchannel
- name: RelatedEntity_FVO
  property_count: 2
  slug: tm-forum-relatedentity-fvo
- name: RelatedEntity_MVO
  property_count: 2
  slug: tm-forum-relatedentity-mvo
- name: RelatedEntity
  property_count: 2
  slug: tm-forum-relatedentity
- name: RelatedOrderItem_FVO
  property_count: 6
  slug: tm-forum-relatedorderitem-fvo
- name: RelatedOrderItem_MVO
  property_count: 6
  slug: tm-forum-relatedorderitem-mvo
- name: RelatedOrderItem
  property_count: 6
  slug: tm-forum-relatedorderitem
- name: RelatedPartyOrPartyRole_FVO
  property_count: 2
  slug: tm-forum-relatedpartyorpartyrole-fvo
- name: RelatedPartyOrPartyRole_MVO
  property_count: 2
  slug: tm-forum-relatedpartyorpartyrole-mvo
- name: RelatedPartyOrPartyRole
  property_count: 2
  slug: tm-forum-relatedpartyorpartyrole
- name: RelatedPartyRefOrPartyRoleRef_FVO
  property_count: 2
  slug: tm-forum-relatedpartyreforpartyroleref-fvo
- name: RelatedPartyRefOrPartyRoleRef_MVO
  property_count: 2
  slug: tm-forum-relatedpartyreforpartyroleref-mvo
- name: RelatedPartyRefOrPartyRoleRef
  property_count: 2
  slug: tm-forum-relatedpartyreforpartyroleref
- name: RelatedPlaceRefOrValue_FVO
  property_count: 2
  slug: tm-forum-relatedplacereforvalue-fvo
- name: RelatedPlaceRefOrValue_MVO
  property_count: 2
  slug: tm-forum-relatedplacereforvalue-mvo
- name: RelatedPlaceRefOrValue
  property_count: 2
  slug: tm-forum-relatedplacereforvalue
- name: ResourceCandidate_Create
  property_count: 11
  slug: tm-forum-resource-candidate-create
- name: ResourceCandidate
  property_count: 13
  slug: tm-forum-resource-candidate
- name: ResourceCandidate_Update
  property_count: 11
  slug: tm-forum-resource-candidate-update
- name: ResourceCatalog_Create
  property_count: 11
  slug: tm-forum-resource-catalog-create
- name: ResourceCatalog
  property_count: 13
  slug: tm-forum-resource-catalog
- name: ResourceCatalog_Update
  property_count: 11
  slug: tm-forum-resource-catalog-update
- name: ResourceCategory_Create
  property_count: 14
  slug: tm-forum-resource-category-create
- name: ResourceCategory
  property_count: 16
  slug: tm-forum-resource-category
- name: ResourceCategory_Update
  property_count: 14
  slug: tm-forum-resource-category-update
- name: ResourceSpecification_Create
  property_count: 17
  slug: tm-forum-resource-specification-create
- name: ResourceSpecification
  property_count: 19
  slug: tm-forum-resource-specification
- name: ResourceSpecification_Update
  property_count: 17
  slug: tm-forum-resource-specification-update
- name: ResourceCandidateRef_FVO
  property_count: 1
  slug: tm-forum-resourcecandidateref-fvo
- name: ResourceCandidateRef_MVO
  property_count: 1
  slug: tm-forum-resourcecandidateref-mvo
- name: ResourceCandidateRef
  property_count: 1
  slug: tm-forum-resourcecandidateref
- name: ResourceRef_FVO
  property_count: 0
  slug: tm-forum-resourceref-fvo
- name: ResourceRef_MVO
  property_count: 0
  slug: tm-forum-resourceref-mvo
- name: ResourceRef
  property_count: 0
  slug: tm-forum-resourceref
- name: ResourceSpecificationRef_FVO
  property_count: 1
  slug: tm-forum-resourcespecificationref-fvo
- name: ResourceSpecificationRef_MVO
  property_count: 1
  slug: tm-forum-resourcespecificationref-mvo
- name: ResourceSpecificationRef
  property_count: 1
  slug: tm-forum-resourcespecificationref
- name: ServiceCandidate_Create
  property_count: 11
  slug: tm-forum-service-candidate-create
- name: ServiceCandidate
  property_count: 13
  slug: tm-forum-service-candidate
- name: ServiceCandidate_Update
  property_count: 10
  slug: tm-forum-service-candidate-update
- name: ServiceCatalog_Create
  property_count: 11
  slug: tm-forum-service-catalog-create
- name: ServiceCatalog
  property_count: 13
  slug: tm-forum-service-catalog
- name: ServiceCatalog_Update
  property_count: 10
  slug: tm-forum-service-catalog-update
- name: ServiceCategory_Create
  property_count: 13
  slug: tm-forum-service-category-create
- name: ServiceCategory
  property_count: 15
  slug: tm-forum-service-category
- name: ServiceCategory_Update
  property_count: 12
  slug: tm-forum-service-category-update
- name: ServiceOrder
  property_count: 27
  slug: tm-forum-service-order
- name: ServiceSpecification_Create
  property_count: 20
  slug: tm-forum-service-specification-create
- name: ServiceSpecification
  property_count: 22
  slug: tm-forum-service-specification
- name: ServiceSpecification_Update
  property_count: 19
  slug: tm-forum-service-specification-update
- name: ServiceCandidateRef_FVO
  property_count: 1
  slug: tm-forum-servicecandidateref-fvo
- name: ServiceCandidateRef_MVO
  property_count: 1
  slug: tm-forum-servicecandidateref-mvo
- name: ServiceCandidateRef
  property_count: 1
  slug: tm-forum-servicecandidateref
- name: ServiceRef_FVO
  property_count: 0
  slug: tm-forum-serviceref-fvo
- name: ServiceRef_MVO
  property_count: 0
  slug: tm-forum-serviceref-mvo
- name: ServiceRef
  property_count: 0
  slug: tm-forum-serviceref
- name: ServiceSpecificationRef_FVO
  property_count: 1
  slug: tm-forum-servicespecificationref-fvo
- name: ServiceSpecificationRef_MVO
  property_count: 1
  slug: tm-forum-servicespecificationref-mvo
- name: ServiceSpecificationRef
  property_count: 1
  slug: tm-forum-servicespecificationref
- name: SettlementAccount_Create
  property_count: 19
  slug: tm-forum-settlement-account-create
- name: SettlementAccount
  property_count: 21
  slug: tm-forum-settlement-account
- name: SettlementAccount_Update
  property_count: 18
  slug: tm-forum-settlement-account-update
- name: Skill
  property_count: 5
  slug: tm-forum-skill
- name: SLARef_FVO
  property_count: 0
  slug: tm-forum-slaref-fvo
- name: SLARef_MVO
  property_count: 0
  slug: tm-forum-slaref-mvo
- name: SLARef
  property_count: 0
  slug: tm-forum-slaref
- name: SocialContactMedium_FVO
  property_count: 1
  slug: tm-forum-socialcontactmedium-fvo
- name: SocialContactMedium_MVO
  property_count: 1
  slug: tm-forum-socialcontactmedium-mvo
- name: SocialContactMedium
  property_count: 1
  slug: tm-forum-socialcontactmedium
- name: StandardIdentifier_FVO
  property_count: 2
  slug: tm-forum-standardidentifier-fvo
- name: StandardIdentifier_MVO
  property_count: 2
  slug: tm-forum-standardidentifier-mvo
- name: StandardIdentifier
  property_count: 2
  slug: tm-forum-standardidentifier
- name: StatusChange_FVO
  property_count: 3
  slug: tm-forum-statuschange-fvo
- name: StatusChange_MVO
  property_count: 3
  slug: tm-forum-statuschange-mvo
- name: StatusChange
  property_count: 3
  slug: tm-forum-statuschange
- name: StringArrayCharacteristic_FVO
  property_count: 1
  slug: tm-forum-stringarraycharacteristic-fvo
- name: StringArrayCharacteristic_MVO
  property_count: 1
  slug: tm-forum-stringarraycharacteristic-mvo
- name: StringArrayCharacteristic
  property_count: 1
  slug: tm-forum-stringarraycharacteristic
- name: StringArrayCharacteristicValueSpecification_FVO
  property_count: 1
  slug: tm-forum-stringarraycharacteristicvaluespecification-fvo
- name: StringArrayCharacteristicValueSpecification_MVO
  property_count: 1
  slug: tm-forum-stringarraycharacteristicvaluespecification-mvo
- name: StringArrayCharacteristicValueSpecification
  property_count: 1
  slug: tm-forum-stringarraycharacteristicvaluespecification
- name: StringCharacteristic_FVO
  property_count: 1
  slug: tm-forum-stringcharacteristic-fvo
- name: StringCharacteristic_MVO
  property_count: 1
  slug: tm-forum-stringcharacteristic-mvo
- name: StringCharacteristic
  property_count: 1
  slug: tm-forum-stringcharacteristic
- name: StringCharacteristicValueSpecification_FVO
  property_count: 1
  slug: tm-forum-stringcharacteristicvaluespecification-fvo
- name: StringCharacteristicValueSpecification_MVO
  property_count: 1
  slug: tm-forum-stringcharacteristicvaluespecification-mvo
- name: StringCharacteristicValueSpecification
  property_count: 1
  slug: tm-forum-stringcharacteristicvaluespecification
- name: Supplier_FVO
  property_count: 0
  slug: tm-forum-supplier-fvo
- name: Supplier_MVO
  property_count: 0
  slug: tm-forum-supplier-mvo
- name: Supplier
  property_count: 0
  slug: tm-forum-supplier
- name: TargetProductSchema_FVO
  property_count: 2
  slug: tm-forum-targetproductschema-fvo
- name: TargetProductSchema_MVO
  property_count: 2
  slug: tm-forum-targetproductschema-mvo
- name: TargetProductSchema
  property_count: 2
  slug: tm-forum-targetproductschema
- name: TaskStateType
  property_count: 0
  slug: tm-forum-taskstatetype
- name: TaxDefinition_FVO
  property_count: 6
  slug: tm-forum-taxdefinition-fvo
- name: TaxDefinition_MVO
  property_count: 6
  slug: tm-forum-taxdefinition-mvo
- name: TaxDefinition
  property_count: 6
  slug: tm-forum-taxdefinition
- name: TaxExemptionCertificate_FVO
  property_count: 7
  slug: tm-forum-taxexemptioncertificate-fvo
- name: TaxExemptionCertificate_MVO
  property_count: 7
  slug: tm-forum-taxexemptioncertificate-mvo
- name: TaxExemptionCertificate
  property_count: 7
  slug: tm-forum-taxexemptioncertificate
- name: TaxItem_FVO
  property_count: 3
  slug: tm-forum-taxitem-fvo
- name: TaxItem_MVO
  property_count: 3
  slug: tm-forum-taxitem-mvo
- name: TaxItem
  property_count: 3
  slug: tm-forum-taxitem
- name: TimePeriod
  property_count: 2
  slug: tm-forum-timeperiod
- name: TroubleTicket_FVO
  property_count: 20
  slug: tm-forum-troubleticket-fvo
- name: TroubleTicket_MVO
  property_count: 20
  slug: tm-forum-troubleticket-mvo
- name: TroubleTicket_RES
  property_count: 0
  slug: tm-forum-troubleticket-res
- name: TroubleTicket
  property_count: 23
  slug: tm-forum-troubleticket
- name: TroubleTicketAttributeValueChangeEvent
  property_count: 1
  slug: tm-forum-troubleticketattributevaluechangeevent
- name: TroubleTicketAttributeValueChangeEventPayload
  property_count: 1
  slug: tm-forum-troubleticketattributevaluechangeeventpayload
- name: TroubleTicketCreateEvent
  property_count: 1
  slug: tm-forum-troubleticketcreateevent
- name: TroubleTicketCreateEventPayload
  property_count: 1
  slug: tm-forum-troubleticketcreateeventpayload
- name: TroubleTicketDeleteEvent
  property_count: 1
  slug: tm-forum-troubleticketdeleteevent
- name: TroubleTicketDeleteEventPayload
  property_count: 1
  slug: tm-forum-troubleticketdeleteeventpayload
- name: TroubleTicketInformationRequiredEvent
  property_count: 1
  slug: tm-forum-troubleticketinformationrequiredevent
- name: TroubleTicketInformationRequiredEventPayload
  property_count: 2
  slug: tm-forum-troubleticketinformationrequiredeventpayload
- name: TroubleTicketRef
  property_count: 0
  slug: tm-forum-troubleticketref
- name: TroubleTicketRelationship_FVO
  property_count: 3
  slug: tm-forum-troubleticketrelationship-fvo
- name: TroubleTicketRelationship_MVO
  property_count: 3
  slug: tm-forum-troubleticketrelationship-mvo
- name: TroubleTicketRelationship
  property_count: 3
  slug: tm-forum-troubleticketrelationship
- name: TroubleTicketResolvedEvent
  property_count: 1
  slug: tm-forum-troubleticketresolvedevent
- name: TroubleTicketResolvedEventPayload
  property_count: 1
  slug: tm-forum-troubleticketresolvedeventpayload
- name: TroubleTicketSpecification_FVO
  property_count: 7
  slug: tm-forum-troubleticketspecification-fvo
- name: TroubleTicketSpecification_MVO
  property_count: 7
  slug: tm-forum-troubleticketspecification-mvo
- name: TroubleTicketSpecification_RES
  property_count: 0
  slug: tm-forum-troubleticketspecification-res
- name: TroubleTicketSpecification
  property_count: 9
  slug: tm-forum-troubleticketspecification
- name: TroubleTicketSpecificationAttributeValueChangeEvent
  property_count: 1
  slug: tm-forum-troubleticketspecificationattributevaluechangeevent
- name: TroubleTicketSpecificationAttributeValueChangeEventPayload
  property_count: 1
  slug: tm-forum-troubleticketspecificationattributevaluechangeeventpayload
- name: TroubleTicketSpecificationCreateEvent
  property_count: 1
  slug: tm-forum-troubleticketspecificationcreateevent
- name: TroubleTicketSpecificationCreateEventPayload
  property_count: 1
  slug: tm-forum-troubleticketspecificationcreateeventpayload
- name: TroubleTicketSpecificationDeleteEvent
  property_count: 1
  slug: tm-forum-troubleticketspecificationdeleteevent
- name: TroubleTicketSpecificationDeleteEventPayload
  property_count: 1
  slug: tm-forum-troubleticketspecificationdeleteeventpayload
- name: TroubleTicketSpecificationRef_FVO
  property_count: 1
  slug: tm-forum-troubleticketspecificationref-fvo
- name: TroubleTicketSpecificationRef_MVO
  property_count: 1
  slug: tm-forum-troubleticketspecificationref-mvo
- name: TroubleTicketSpecificationRef
  property_count: 1
  slug: tm-forum-troubleticketspecificationref
- name: TroubleTicketSpecificationStatusChangeEvent
  property_count: 1
  slug: tm-forum-troubleticketspecificationstatuschangeevent
- name: TroubleTicketSpecificationStatusChangeEventPayload
  property_count: 1
  slug: tm-forum-troubleticketspecificationstatuschangeeventpayload
- name: TroubleTicketStatusChangeEvent
  property_count: 1
  slug: tm-forum-troubleticketstatuschangeevent
- name: TroubleTicketStatusChangeEventPayload
  property_count: 1
  slug: tm-forum-troubleticketstatuschangeeventpayload
- name: TroubleTicketStatusType
  property_count: 0
  slug: tm-forum-troubleticketstatustype
- name: Addressable
  property_count: 2
  slug: tmf620-product-catalog-addressable
- name: AllowedProductAction
  property_count: 3
  slug: tmf620-product-catalog-allowed-product-action
- name: Attachment
  property_count: 8
  slug: tmf620-product-catalog-attachment
- name: BooleanArrayCharacteristicValueSpecification
  property_count: 1
  slug: tmf620-product-catalog-boolean-array-characteristic-value-specification
- name: BooleanCharacteristicValueSpecification
  property_count: 1
  slug: tmf620-product-catalog-boolean-characteristic-value-specification
- name: BundledGroupProductOfferingOption
  property_count: 2
  slug: tmf620-product-catalog-bundled-group-product-offering-option
- name: BundledGroupProductOffering
  property_count: 5
  slug: tmf620-product-catalog-bundled-group-product-offering
- name: BundledProductOfferingOption
  property_count: 3
  slug: tmf620-product-catalog-bundled-product-offering-option
- name: BundledProductOfferingPriceRelationship
  property_count: 1
  slug: tmf620-product-catalog-bundled-product-offering-price-relationship
- name: BundledProductOffering
  property_count: 1
  slug: tmf620-product-catalog-bundled-product-offering
- name: BundledProductSpecification
  property_count: 5
  slug: tmf620-product-catalog-bundled-product-specification
- name: Catalog
  property_count: 8
  slug: tmf620-product-catalog-catalog
- name: Category
  property_count: 10
  slug: tmf620-product-catalog-category
- name: CharacteristicRelationship
  property_count: 2
  slug: tmf620-product-catalog-characteristic-relationship
- name: Characteristic
  property_count: 4
  slug: tmf620-product-catalog-characteristic
- name: CharacteristicSpecificationRelationship
  property_count: 6
  slug: tmf620-product-catalog-characteristic-specification-relationship
- name: CharacteristicSpecification
  property_count: 14
  slug: tmf620-product-catalog-characteristic-specification
- name: CharacteristicValueSpecification
  property_count: 8
  slug: tmf620-product-catalog-characteristic-value-specification
- name: Duration
  property_count: 2
  slug: tmf620-product-catalog-duration
- name: Entity
  property_count: 0
  slug: tmf620-product-catalog-entity
- name: ExportJob
  property_count: 9
  slug: tmf620-product-catalog-export-job
- name: Extensible
  property_count: 3
  slug: tmf620-product-catalog-extensible
- name: ExternalIdentifier
  property_count: 3
  slug: tmf620-product-catalog-external-identifier
- name: FloatArrayCharacteristicValueSpecification
  property_count: 1
  slug: tmf620-product-catalog-float-array-characteristic-value-specification
- name: FloatCharacteristicValueSpecification
  property_count: 1
  slug: tmf620-product-catalog-float-characteristic-value-specification
- name: ImportJob
  property_count: 8
  slug: tmf620-product-catalog-import-job
- name: IntegerArrayCharacteristicValueSpecification
  property_count: 1
  slug: tmf620-product-catalog-integer-array-characteristic-value-specification
- name: IntegerCharacteristicValueSpecification
  property_count: 1
  slug: tmf620-product-catalog-integer-characteristic-value-specification
- name: JsonPatch
  property_count: 4
  slug: tmf620-product-catalog-json-patch
- name: MapArrayCharacteristicValueSpecification
  property_count: 1
  slug: tmf620-product-catalog-map-array-characteristic-value-specification
- name: MapCharacteristicValueSpecification
  property_count: 1
  slug: tmf620-product-catalog-map-characteristic-value-specification
- name: Money
  property_count: 2
  slug: tmf620-product-catalog-money
- name: NumberArrayCharacteristicValueSpecification
  property_count: 1
  slug: tmf620-product-catalog-number-array-characteristic-value-specification
- name: NumberCharacteristicValueSpecification
  property_count: 1
  slug: tmf620-product-catalog-number-characteristic-value-specification
- name: ObjectArrayCharacteristicValueSpecification
  property_count: 1
  slug: tmf620-product-catalog-object-array-characteristic-value-specification
- name: ObjectCharacteristicValueSpecification
  property_count: 1
  slug: tmf620-product-catalog-object-characteristic-value-specification
- name: PricingLogicAlgorithm
  property_count: 4
  slug: tmf620-product-catalog-pricing-logic-algorithm
- name: ProductCatalog
  property_count: 1
  slug: tmf620-product-catalog-product-catalog
- name: ProductOfferingPriceRelationship
  property_count: 3
  slug: tmf620-product-catalog-product-offering-price-relationship
- name: ProductOfferingPrice
  property_count: 22
  slug: tmf620-product-catalog-product-offering-price
- name: ProductOfferingRelationship
  property_count: 5
  slug: tmf620-product-catalog-product-offering-relationship
- name: ProductOffering
  property_count: 29
  slug: tmf620-product-catalog-product-offering
- name: ProductOfferingTerm
  property_count: 4
  slug: tmf620-product-catalog-product-offering-term
- name: ProductSpecificationCharacteristicValueUse
  property_count: 9
  slug: tmf620-product-catalog-product-specification-characteristic-value-use
- name: ProductSpecificationRelationship
  property_count: 4
  slug: tmf620-product-catalog-product-specification-relationship
- name: ProductSpecification
  property_count: 21
  slug: tmf620-product-catalog-product-specification
- name: Quantity
  property_count: 2
  slug: tmf620-product-catalog-quantity
- name: StringArrayCharacteristicValueSpecification
  property_count: 1
  slug: tmf620-product-catalog-string-array-characteristic-value-specification
- name: StringCharacteristicValueSpecification
  property_count: 1
  slug: tmf620-product-catalog-string-characteristic-value-specification
- name: TargetProductSchema
  property_count: 2
  slug: tmf620-product-catalog-target-product-schema
- name: TaxItem
  property_count: 3
  slug: tmf620-product-catalog-tax-item
- name: TimePeriod
  property_count: 2
  slug: tmf620-product-catalog-time-period
- name: Addressable
  property_count: 2
  slug: tmf621-trouble-ticket-addressable
- name: Attachment
  property_count: 8
  slug: tmf621-trouble-ticket-attachment
- name: BooleanArrayCharacteristic
  property_count: 1
  slug: tmf621-trouble-ticket-boolean-array-characteristic
- name: BooleanArrayCharacteristicValueSpecification
  property_count: 1
  slug: tmf621-trouble-ticket-boolean-array-characteristic-value-specification
- name: BooleanCharacteristic
  property_count: 1
  slug: tmf621-trouble-ticket-boolean-characteristic
- name: BooleanCharacteristicValueSpecification
  property_count: 1
  slug: tmf621-trouble-ticket-boolean-characteristic-value-specification
- name: CharacteristicRelationship
  property_count: 2
  slug: tmf621-trouble-ticket-characteristic-relationship
- name: Characteristic
  property_count: 4
  slug: tmf621-trouble-ticket-characteristic
- name: CharacteristicSpecificationRelationship
  property_count: 6
  slug: tmf621-trouble-ticket-characteristic-specification-relationship
- name: CharacteristicSpecification
  property_count: 14
  slug: tmf621-trouble-ticket-characteristic-specification
- name: CharacteristicValueSpecification
  property_count: 8
  slug: tmf621-trouble-ticket-characteristic-value-specification
- name: ContactMedium
  property_count: 4
  slug: tmf621-trouble-ticket-contact-medium
- name: EmailContactMedium
  property_count: 1
  slug: tmf621-trouble-ticket-email-contact-medium
- name: Entity
  property_count: 0
  slug: tmf621-trouble-ticket-entity
- name: Extensible
  property_count: 3
  slug: tmf621-trouble-ticket-extensible
- name: ExternalIdentifier
  property_count: 3
  slug: tmf621-trouble-ticket-external-identifier
- name: FaxContactMedium
  property_count: 1
  slug: tmf621-trouble-ticket-fax-contact-medium
- name: FloatArrayCharacteristicValueSpecification
  property_count: 1
  slug: tmf621-trouble-ticket-float-array-characteristic-value-specification
- name: FloatCharacteristic
  property_count: 1
  slug: tmf621-trouble-ticket-float-characteristic
- name: FloatCharacteristicValueSpecification
  property_count: 1
  slug: tmf621-trouble-ticket-float-characteristic-value-specification
- name: GeographicAddressContactMedium
  property_count: 7
  slug: tmf621-trouble-ticket-geographic-address-contact-medium
- name: IntegerArrayCharacteristic
  property_count: 1
  slug: tmf621-trouble-ticket-integer-array-characteristic
- name: IntegerArrayCharacteristicValueSpecification
  property_count: 1
  slug: tmf621-trouble-ticket-integer-array-characteristic-value-specification
- name: IntegerCharacteristic
  property_count: 1
  slug: tmf621-trouble-ticket-integer-characteristic
- name: IntegerCharacteristicValueSpecification
  property_count: 1
  slug: tmf621-trouble-ticket-integer-characteristic-value-specification
- name: JsonPatch
  property_count: 4
  slug: tmf621-trouble-ticket-json-patch
- name: MapArrayCharacteristicValueSpecification
  property_count: 1
  slug: tmf621-trouble-ticket-map-array-characteristic-value-specification
- name: MapCharacteristicValueSpecification
  property_count: 1
  slug: tmf621-trouble-ticket-map-characteristic-value-specification
- name: Note
  property_count: 4
  slug: tmf621-trouble-ticket-note
- name: NumberArrayCharacteristic
  property_count: 1
  slug: tmf621-trouble-ticket-number-array-characteristic
- name: NumberArrayCharacteristicValueSpecification
  property_count: 1
  slug: tmf621-trouble-ticket-number-array-characteristic-value-specification
- name: NumberCharacteristic
  property_count: 1
  slug: tmf621-trouble-ticket-number-characteristic
- name: NumberCharacteristicValueSpecification
  property_count: 1
  slug: tmf621-trouble-ticket-number-characteristic-value-specification
- name: ObjectArrayCharacteristic
  property_count: 1
  slug: tmf621-trouble-ticket-object-array-characteristic
- name: ObjectArrayCharacteristicValueSpecification
  property_count: 1
  slug: tmf621-trouble-ticket-object-array-characteristic-value-specification
- name: ObjectCharacteristic
  property_count: 1
  slug: tmf621-trouble-ticket-object-characteristic
- name: ObjectCharacteristicValueSpecification
  property_count: 1
  slug: tmf621-trouble-ticket-object-characteristic-value-specification
- name: PhoneContactMedium
  property_count: 1
  slug: tmf621-trouble-ticket-phone-contact-medium
- name: Quantity
  property_count: 2
  slug: tmf621-trouble-ticket-quantity
- name: RelatedEntity
  property_count: 2
  slug: tmf621-trouble-ticket-related-entity
- name: StatusChange
  property_count: 3
  slug: tmf621-trouble-ticket-status-change
- name: StringArrayCharacteristic
  property_count: 1
  slug: tmf621-trouble-ticket-string-array-characteristic
- name: StringArrayCharacteristicValueSpecification
  property_count: 1
  slug: tmf621-trouble-ticket-string-array-characteristic-value-specification
- name: StringCharacteristic
  property_count: 1
  slug: tmf621-trouble-ticket-string-characteristic
- name: StringCharacteristicValueSpecification
  property_count: 1
  slug: tmf621-trouble-ticket-string-characteristic-value-specification
- name: TimePeriod
  property_count: 2
  slug: tmf621-trouble-ticket-time-period
- name: TroubleTicketRelationship
  property_count: 3
  slug: tmf621-trouble-ticket-trouble-ticket-relationship
- name: TroubleTicket
  property_count: 23
  slug: tmf621-trouble-ticket-trouble-ticket
- name: TroubleTicketSpecification
  property_count: 9
  slug: tmf621-trouble-ticket-trouble-ticket-specification
- name: TroubleTicketSpecification_RES
  property_count: 0
  slug: tmf621-trouble-ticket-trouble-ticket-specification_res
- name: TroubleTicket_RES
  property_count: 0
  slug: tmf621-trouble-ticket-trouble-ticket_res
- name: Addressable
  property_count: 2
  slug: tmf622-product-ordering-addressable
- name: Attachment
  property_count: 8
  slug: tmf622-product-ordering-attachment
- name: BooleanArrayCharacteristic
  property_count: 1
  slug: tmf622-product-ordering-boolean-array-characteristic
- name: BooleanCharacteristic
  property_count: 1
  slug: tmf622-product-ordering-boolean-characteristic
- name: BusinessPartner
  property_count: 0
  slug: tmf622-product-ordering-business-partner
- name: CalendarPeriod
  property_count: 4
  slug: tmf622-product-ordering-calendar-period
- name: CancelProductOrder
  property_count: 6
  slug: tmf622-product-ordering-cancel-product-order
- name: CharacteristicRelationship
  property_count: 2
  slug: tmf622-product-ordering-characteristic-relationship
- name: Characteristic
  property_count: 4
  slug: tmf622-product-ordering-characteristic
- name: Consumer
  property_count: 0
  slug: tmf622-product-ordering-consumer
- name: ContactMedium
  property_count: 4
  slug: tmf622-product-ordering-contact-medium
- name: CreditProfile
  property_count: 4
  slug: tmf622-product-ordering-credit-profile
- name: Disability
  property_count: 3
  slug: tmf622-product-ordering-disability
- name: Duration
  property_count: 2
  slug: tmf622-product-ordering-duration
- name: EntityRelationship
  property_count: 11
  slug: tmf622-product-ordering-entity-relationship
- name: Entity
  property_count: 0
  slug: tmf622-product-ordering-entity
- name: Expression
  property_count: 3
  slug: tmf622-product-ordering-expression
- name: Extensible
  property_count: 3
  slug: tmf622-product-ordering-extensible
- name: ExternalIdentifier
  property_count: 3
  slug: tmf622-product-ordering-external-identifier
- name: FloatArrayCharacteristic
  property_count: 1
  slug: tmf622-product-ordering-float-array-characteristic
- name: FloatCharacteristic
  property_count: 1
  slug: tmf622-product-ordering-float-characteristic
- name: GeographicAddress
  property_count: 17
  slug: tmf622-product-ordering-geographic-address
- name: GeographicLocation
  property_count: 4
  slug: tmf622-product-ordering-geographic-location
- name: GeographicSiteRelationship
  property_count: 5
  slug: tmf622-product-ordering-geographic-site-relationship
- name: GeographicSite
  property_count: 9
  slug: tmf622-product-ordering-geographic-site
- name: GeographicSubAddress
  property_count: 10
  slug: tmf622-product-ordering-geographic-sub-address
- name: GeographicSubAddressUnit
  property_count: 2
  slug: tmf622-product-ordering-geographic-sub-address-unit
- name: HourPeriod
  property_count: 2
  slug: tmf622-product-ordering-hour-period
- name: IndividualIdentification
  property_count: 6
  slug: tmf622-product-ordering-individual-identification
- name: Individual
  property_count: 25
  slug: tmf622-product-ordering-individual
- name: IntegerArrayCharacteristic
  property_count: 1
  slug: tmf622-product-ordering-integer-array-characteristic
- name: IntegerCharacteristic
  property_count: 1
  slug: tmf622-product-ordering-integer-characteristic
- name: Intent
  property_count: 17
  slug: tmf622-product-ordering-intent
- name: JeopardyAlert
  property_count: 6
  slug: tmf622-product-ordering-jeopardy-alert
- name: JsonPatch
  property_count: 4
  slug: tmf622-product-ordering-json-patch
- name: LanguageAbility
  property_count: 8
  slug: tmf622-product-ordering-language-ability
- name: Milestone
  property_count: 6
  slug: tmf622-product-ordering-milestone
- name: Money
  property_count: 2
  slug: tmf622-product-ordering-money
- name: Note
  property_count: 4
  slug: tmf622-product-ordering-note
- name: NumberArrayCharacteristic
  property_count: 1
  slug: tmf622-product-ordering-number-array-characteristic
- name: NumberCharacteristic
  property_count: 1
  slug: tmf622-product-ordering-number-characteristic
- name: ObjectArrayCharacteristic
  property_count: 1
  slug: tmf622-product-ordering-object-array-characteristic
- name: ObjectCharacteristic
  property_count: 1
  slug: tmf622-product-ordering-object-characteristic
- name: OrderItemRelationship
  property_count: 2
  slug: tmf622-product-ordering-order-item-relationship
- name: OrderPrice
  property_count: 9
  slug: tmf622-product-ordering-order-price
- name: OrderRelationship
  property_count: 3
  slug: tmf622-product-ordering-order-relationship
- name: OrderTerm
  property_count: 3
  slug: tmf622-product-ordering-order-term
- name: OrganizationChildRelationship
  property_count: 2
  slug: tmf622-product-ordering-organization-child-relationship
- name: OrganizationIdentification
  property_count: 6
  slug: tmf622-product-ordering-organization-identification
- name: OrganizationParentRelationship
  property_count: 2
  slug: tmf622-product-ordering-organization-parent-relationship
- name: Organization
  property_count: 12
  slug: tmf622-product-ordering-organization
- name: OtherNameIndividual
  property_count: 12
  slug: tmf622-product-ordering-other-name-individual
- name: OtherNameOrganization
  property_count: 4
  slug: tmf622-product-ordering-other-name-organization
- name: PartyCreditProfile
  property_count: 5
  slug: tmf622-product-ordering-party-credit-profile
- name: PartyRole
  property_count: 15
  slug: tmf622-product-ordering-party-role
- name: Party
  property_count: 6
  slug: tmf622-product-ordering-party
- name: Place
  property_count: 0
  slug: tmf622-product-ordering-place
- name: PriceAlteration
  property_count: 9
  slug: tmf622-product-ordering-price-alteration
- name: Price
  property_count: 4
  slug: tmf622-product-ordering-price
- name: Producer
  property_count: 0
  slug: tmf622-product-ordering-producer
- name: ProductOrderAttributeValueChangePayload
  property_count: 1
  slug: tmf622-product-ordering-product-order-attribute-value-change-payload
- name: ProductOrderItem
  property_count: 18
  slug: tmf622-product-ordering-product-order-item
- name: ProductOrderJeopardyAlertPayload
  property_count: 1
  slug: tmf622-product-ordering-product-order-jeopardy-alert-payload
- name: ProductOrderJeopardyAlert
  property_count: 1
  slug: tmf622-product-ordering-product-order-jeopardy-alert
- name: ProductOrderMilestonePayload
  property_count: 1
  slug: tmf622-product-ordering-product-order-milestone-payload
- name: ProductOrderMilestone
  property_count: 1
  slug: tmf622-product-ordering-product-order-milestone
- name: ProductOrder
  property_count: 28
  slug: tmf622-product-ordering-product-order
- name: ProductPrice
  property_count: 8
  slug: tmf622-product-ordering-product-price
- name: ProductRelationship
  property_count: 2
  slug: tmf622-product-ordering-product-relationship
- name: Product
  property_count: 25
  slug: tmf622-product-ordering-product
- name: ProductTerm
  property_count: 4
  slug: tmf622-product-ordering-product-term
- name: Quantity
  property_count: 2
  slug: tmf622-product-ordering-quantity
- name: RelatedChannel
  property_count: 2
  slug: tmf622-product-ordering-related-channel
- name: RelatedOrderItem
  property_count: 6
  slug: tmf622-product-ordering-related-order-item
- name: RelatedPartyOrPartyRole
  property_count: 2
  slug: tmf622-product-ordering-related-party-or-party-role
- name: Skill
  property_count: 5
  slug: tmf622-product-ordering-skill
- name: StandardIdentifier
  property_count: 2
  slug: tmf622-product-ordering-standard-identifier
- name: StringArrayCharacteristic
  property_count: 1
  slug: tmf622-product-ordering-string-array-characteristic
- name: StringCharacteristic
  property_count: 1
  slug: tmf622-product-ordering-string-characteristic
- name: Supplier
  property_count: 0
  slug: tmf622-product-ordering-supplier
- name: TargetProductSchema
  property_count: 2
  slug: tmf622-product-ordering-target-product-schema
- name: TaxDefinition
  property_count: 6
  slug: tmf622-product-ordering-tax-definition
- name: TaxExemptionCertificate
  property_count: 7
  slug: tmf622-product-ordering-tax-exemption-certificate
- name: TimePeriod
  property_count: 2
  slug: tmf622-product-ordering-time-period
- name: Addressable
  property_count: 2
  slug: tmf629-customer-management-addressable
- name: Attachment
  property_count: 8
  slug: tmf629-customer-management-attachment
- name: BooleanArrayCharacteristic
  property_count: 1
  slug: tmf629-customer-management-boolean-array-characteristic
- name: BooleanCharacteristic
  property_count: 1
  slug: tmf629-customer-management-boolean-characteristic
- name: BusinessPartner
  property_count: 0
  slug: tmf629-customer-management-business-partner
- name: CharacteristicRelationship
  property_count: 2
  slug: tmf629-customer-management-characteristic-relationship
- name: Characteristic
  property_count: 4
  slug: tmf629-customer-management-characteristic
- name: Consumer
  property_count: 0
  slug: tmf629-customer-management-consumer
- name: ContactMedium
  property_count: 4
  slug: tmf629-customer-management-contact-medium
- name: CreditProfile
  property_count: 4
  slug: tmf629-customer-management-credit-profile
- name: Customer
  property_count: 0
  slug: tmf629-customer-management-customer
- name: Disability
  property_count: 3
  slug: tmf629-customer-management-disability
- name: EmailContactMedium
  property_count: 1
  slug: tmf629-customer-management-email-contact-medium
- name: Entity
  property_count: 0
  slug: tmf629-customer-management-entity
- name: Extensible
  property_count: 3
  slug: tmf629-customer-management-extensible
- name: ExternalIdentifier
  property_count: 3
  slug: tmf629-customer-management-external-identifier
- name: FaxContactMedium
  property_count: 1
  slug: tmf629-customer-management-fax-contact-medium
- name: FloatCharacteristic
  property_count: 1
  slug: tmf629-customer-management-float-characteristic
- name: GeographicAddressContactMedium
  property_count: 7
  slug: tmf629-customer-management-geographic-address-contact-medium
- name: IndividualIdentification
  property_count: 6
  slug: tmf629-customer-management-individual-identification
- name: Individual
  property_count: 25
  slug: tmf629-customer-management-individual
- name: IntegerArrayCharacteristic
  property_count: 1
  slug: tmf629-customer-management-integer-array-characteristic
- name: IntegerCharacteristic
  property_count: 1
  slug: tmf629-customer-management-integer-characteristic
- name: JsonPatch
  property_count: 4
  slug: tmf629-customer-management-json-patch
- name: LanguageAbility
  property_count: 8
  slug: tmf629-customer-management-language-ability
- name: NumberArrayCharacteristic
  property_count: 1
  slug: tmf629-customer-management-number-array-characteristic
- name: NumberCharacteristic
  property_count: 1
  slug: tmf629-customer-management-number-characteristic
- name: ObjectArrayCharacteristic
  property_count: 1
  slug: tmf629-customer-management-object-array-characteristic
- name: ObjectCharacteristic
  property_count: 1
  slug: tmf629-customer-management-object-characteristic
- name: OrganizationChildRelationship
  property_count: 2
  slug: tmf629-customer-management-organization-child-relationship
- name: OrganizationIdentification
  property_count: 6
  slug: tmf629-customer-management-organization-identification
- name: OrganizationParentRelationship
  property_count: 2
  slug: tmf629-customer-management-organization-parent-relationship
- name: Organization
  property_count: 12
  slug: tmf629-customer-management-organization
- name: OtherNameIndividual
  property_count: 12
  slug: tmf629-customer-management-other-name-individual
- name: OtherNameOrganization
  property_count: 4
  slug: tmf629-customer-management-other-name-organization
- name: PartyCreditProfile
  property_count: 5
  slug: tmf629-customer-management-party-credit-profile
- name: PartyRole
  property_count: 15
  slug: tmf629-customer-management-party-role
- name: Party
  property_count: 6
  slug: tmf629-customer-management-party
- name: PhoneContactMedium
  property_count: 1
  slug: tmf629-customer-management-phone-contact-medium
- name: Producer
  property_count: 0
  slug: tmf629-customer-management-producer
- name: Quantity
  property_count: 2
  slug: tmf629-customer-management-quantity
- name: RelatedPartyOrPartyRole
  property_count: 2
  slug: tmf629-customer-management-related-party-or-party-role
- name: Skill
  property_count: 5
  slug: tmf629-customer-management-skill
- name: SocialContactMedium
  property_count: 1
  slug: tmf629-customer-management-social-contact-medium
- name: StringArrayCharacteristic
  property_count: 1
  slug: tmf629-customer-management-string-array-characteristic
- name: StringCharacteristic
  property_count: 1
  slug: tmf629-customer-management-string-characteristic
- name: Supplier
  property_count: 0
  slug: tmf629-customer-management-supplier
- name: TaxDefinition
  property_count: 6
  slug: tmf629-customer-management-tax-definition
- name: TaxExemptionCertificate
  property_count: 7
  slug: tmf629-customer-management-tax-exemption-certificate
- name: TimePeriod
  property_count: 2
  slug: tmf629-customer-management-time-period
- name: Addressable
  property_count: 2
  slug: tmf632-party-management-addressable
- name: Attachment
  property_count: 8
  slug: tmf632-party-management-attachment
- name: BooleanArrayCharacteristic
  property_count: 1
  slug: tmf632-party-management-boolean-array-characteristic
- name: BooleanCharacteristic
  property_count: 1
  slug: tmf632-party-management-boolean-characteristic
- name: BusinessPartner
  property_count: 0
  slug: tmf632-party-management-business-partner
- name: CharacteristicRelationship
  property_count: 2
  slug: tmf632-party-management-characteristic-relationship
- name: Characteristic
  property_count: 4
  slug: tmf632-party-management-characteristic
- name: Consumer
  property_count: 0
  slug: tmf632-party-management-consumer
- name: ContactMedium
  property_count: 4
  slug: tmf632-party-management-contact-medium
- name: CreditProfile
  property_count: 4
  slug: tmf632-party-management-credit-profile
- name: Disability
  property_count: 3
  slug: tmf632-party-management-disability
- name: EmailContactMedium
  property_count: 1
  slug: tmf632-party-management-email-contact-medium
- name: Entity
  property_count: 0
  slug: tmf632-party-management-entity
- name: Extensible
  property_count: 3
  slug: tmf632-party-management-extensible
- name: ExternalIdentifier
  property_count: 3
  slug: tmf632-party-management-external-identifier
- name: FaxContactMedium
  property_count: 1
  slug: tmf632-party-management-fax-contact-medium
- name: FloatCharacteristic
  property_count: 1
  slug: tmf632-party-management-float-characteristic
- name: GeographicAddressContactMedium
  property_count: 7
  slug: tmf632-party-management-geographic-address-contact-medium
- name: IndividualIdentification
  property_count: 6
  slug: tmf632-party-management-individual-identification
- name: Individual
  property_count: 25
  slug: tmf632-party-management-individual
- name: IntegerArrayCharacteristic
  property_count: 1
  slug: tmf632-party-management-integer-array-characteristic
- name: IntegerCharacteristic
  property_count: 1
  slug: tmf632-party-management-integer-characteristic
- name: JsonPatch
  property_count: 4
  slug: tmf632-party-management-json-patch
- name: LanguageAbility
  property_count: 8
  slug: tmf632-party-management-language-ability
- name: NumberArrayCharacteristic
  property_count: 1
  slug: tmf632-party-management-number-array-characteristic
- name: NumberCharacteristic
  property_count: 1
  slug: tmf632-party-management-number-characteristic
- name: ObjectArrayCharacteristic
  property_count: 1
  slug: tmf632-party-management-object-array-characteristic
- name: ObjectCharacteristic
  property_count: 1
  slug: tmf632-party-management-object-characteristic
- name: OrganizationChildRelationship
  property_count: 2
  slug: tmf632-party-management-organization-child-relationship
- name: OrganizationIdentification
  property_count: 6
  slug: tmf632-party-management-organization-identification
- name: OrganizationParentRelationship
  property_count: 2
  slug: tmf632-party-management-organization-parent-relationship
- name: Organization
  property_count: 12
  slug: tmf632-party-management-organization
- name: OtherNameIndividual
  property_count: 12
  slug: tmf632-party-management-other-name-individual
- name: OtherNameOrganization
  property_count: 4
  slug: tmf632-party-management-other-name-organization
- name: PartyCreditProfile
  property_count: 5
  slug: tmf632-party-management-party-credit-profile
- name: PartyRole
  property_count: 15
  slug: tmf632-party-management-party-role
- name: Party
  property_count: 6
  slug: tmf632-party-management-party
- name: PhoneContactMedium
  property_count: 1
  slug: tmf632-party-management-phone-contact-medium
- name: Producer
  property_count: 0
  slug: tmf632-party-management-producer
- name: Quantity
  property_count: 2
  slug: tmf632-party-management-quantity
- name: RelatedPartyOrPartyRole
  property_count: 2
  slug: tmf632-party-management-related-party-or-party-role
- name: Skill
  property_count: 5
  slug: tmf632-party-management-skill
- name: SocialContactMedium
  property_count: 1
  slug: tmf632-party-management-social-contact-medium
- name: StringArrayCharacteristic
  property_count: 1
  slug: tmf632-party-management-string-array-characteristic
- name: StringCharacteristic
  property_count: 1
  slug: tmf632-party-management-string-characteristic
- name: Supplier
  property_count: 0
  slug: tmf632-party-management-supplier
- name: TaxDefinition
  property_count: 6
  slug: tmf632-party-management-tax-definition
- name: TaxExemptionCertificate
  property_count: 7
  slug: tmf632-party-management-tax-exemption-certificate
- name: TimePeriod
  property_count: 2
  slug: tmf632-party-management-time-period
- name: Addressable
  property_count: 2
  slug: tmf637-product-inventory-addressable
- name: Attachment
  property_count: 8
  slug: tmf637-product-inventory-attachment
- name: BooleanArrayCharacteristic
  property_count: 1
  slug: tmf637-product-inventory-boolean-array-characteristic
- name: BooleanCharacteristic
  property_count: 1
  slug: tmf637-product-inventory-boolean-characteristic
- name: BusinessPartner
  property_count: 0
  slug: tmf637-product-inventory-business-partner
- name: CalendarPeriod
  property_count: 4
  slug: tmf637-product-inventory-calendar-period
- name: CharacteristicRelationship
  property_count: 2
  slug: tmf637-product-inventory-characteristic-relationship
- name: Characteristic
  property_count: 4
  slug: tmf637-product-inventory-characteristic
- name: Consumer
  property_count: 0
  slug: tmf637-product-inventory-consumer
- name: ContactMedium
  property_count: 4
  slug: tmf637-product-inventory-contact-medium
- name: CreditProfile
  property_count: 4
  slug: tmf637-product-inventory-credit-profile
- name: Disability
  property_count: 3
  slug: tmf637-product-inventory-disability
- name: Duration
  property_count: 2
  slug: tmf637-product-inventory-duration
- name: EntityRelationship
  property_count: 11
  slug: tmf637-product-inventory-entity-relationship
- name: Entity
  property_count: 0
  slug: tmf637-product-inventory-entity
- name: Expression
  property_count: 3
  slug: tmf637-product-inventory-expression
- name: Extensible
  property_count: 3
  slug: tmf637-product-inventory-extensible
- name: ExternalIdentifier
  property_count: 3
  slug: tmf637-product-inventory-external-identifier
- name: GeographicAddress
  property_count: 17
  slug: tmf637-product-inventory-geographic-address
- name: GeographicLocation
  property_count: 4
  slug: tmf637-product-inventory-geographic-location
- name: GeographicSiteRelationship
  property_count: 5
  slug: tmf637-product-inventory-geographic-site-relationship
- name: GeographicSite
  property_count: 9
  slug: tmf637-product-inventory-geographic-site
- name: GeographicSubAddress
  property_count: 10
  slug: tmf637-product-inventory-geographic-sub-address
- name: GeographicSubAddressUnit
  property_count: 2
  slug: tmf637-product-inventory-geographic-sub-address-unit
- name: HourPeriod
  property_count: 2
  slug: tmf637-product-inventory-hour-period
- name: IndividualIdentification
  property_count: 6
  slug: tmf637-product-inventory-individual-identification
- name: Individual
  property_count: 25
  slug: tmf637-product-inventory-individual
- name: IntegerArrayCharacteristic
  property_count: 1
  slug: tmf637-product-inventory-integer-array-characteristic
- name: IntegerCharacteristic
  property_count: 1
  slug: tmf637-product-inventory-integer-characteristic
- name: Intent
  property_count: 17
  slug: tmf637-product-inventory-intent
- name: JsonPatch
  property_count: 4
  slug: tmf637-product-inventory-json-patch
- name: LanguageAbility
  property_count: 8
  slug: tmf637-product-inventory-language-ability
- name: Money
  property_count: 2
  slug: tmf637-product-inventory-money
- name: NumberArrayCharacteristic
  property_count: 1
  slug: tmf637-product-inventory-number-array-characteristic
- name: NumberCharacteristic
  property_count: 1
  slug: tmf637-product-inventory-number-characteristic
- name: ObjectArrayCharacteristic
  property_count: 1
  slug: tmf637-product-inventory-object-array-characteristic
- name: ObjectCharacteristic
  property_count: 1
  slug: tmf637-product-inventory-object-characteristic
- name: OrganizationChildRelationship
  property_count: 2
  slug: tmf637-product-inventory-organization-child-relationship
- name: OrganizationIdentification
  property_count: 6
  slug: tmf637-product-inventory-organization-identification
- name: OrganizationParentRelationship
  property_count: 2
  slug: tmf637-product-inventory-organization-parent-relationship
- name: Organization
  property_count: 12
  slug: tmf637-product-inventory-organization
- name: OtherNameIndividual
  property_count: 12
  slug: tmf637-product-inventory-other-name-individual
- name: OtherNameOrganization
  property_count: 4
  slug: tmf637-product-inventory-other-name-organization
- name: PartyCreditProfile
  property_count: 5
  slug: tmf637-product-inventory-party-credit-profile
- name: PartyRole
  property_count: 15
  slug: tmf637-product-inventory-party-role
- name: Party
  property_count: 6
  slug: tmf637-product-inventory-party
- name: Place
  property_count: 0
  slug: tmf637-product-inventory-place
- name: PriceAlteration
  property_count: 9
  slug: tmf637-product-inventory-price-alteration
- name: Price
  property_count: 4
  slug: tmf637-product-inventory-price
- name: Producer
  property_count: 0
  slug: tmf637-product-inventory-producer
- name: ProductAttributeValueChangePayload
  property_count: 1
  slug: tmf637-product-inventory-product-attribute-value-change-payload
- name: ProductPrice
  property_count: 8
  slug: tmf637-product-inventory-product-price
- name: ProductRelationship
  property_count: 2
  slug: tmf637-product-inventory-product-relationship
- name: Product
  property_count: 25
  slug: tmf637-product-inventory-product
- name: ProductTerm
  property_count: 4
  slug: tmf637-product-inventory-product-term
- name: Quantity
  property_count: 2
  slug: tmf637-product-inventory-quantity
- name: RelatedOrderItem
  property_count: 6
  slug: tmf637-product-inventory-related-order-item
- name: RelatedPartyOrPartyRole
  property_count: 2
  slug: tmf637-product-inventory-related-party-or-party-role
- name: Skill
  property_count: 5
  slug: tmf637-product-inventory-skill
- name: StandardIdentifier
  property_count: 2
  slug: tmf637-product-inventory-standard-identifier
- name: StringArrayCharacteristic
  property_count: 1
  slug: tmf637-product-inventory-string-array-characteristic
- name: StringCharacteristic
  property_count: 1
  slug: tmf637-product-inventory-string-characteristic
- name: Supplier
  property_count: 0
  slug: tmf637-product-inventory-supplier
- name: TargetProductSchema
  property_count: 2
  slug: tmf637-product-inventory-target-product-schema
- name: TaxDefinition
  property_count: 6
  slug: tmf637-product-inventory-tax-definition
- name: TaxExemptionCertificate
  property_count: 7
  slug: tmf637-product-inventory-tax-exemption-certificate
- name: TimePeriod
  property_count: 2
  slug: tmf637-product-inventory-time-period
json_structures:
- name: TM Forum Structure
  property_count: 0
  slug: tm-forum-structure
- name: Tmf620 Product Catalog Addressable Structure
  property_count: 2
  slug: tmf620-product-catalog-addressable-structure
- name: Tmf620 Product Catalog Allowed Product Action Structure
  property_count: 0
  slug: tmf620-product-catalog-allowed-product-action-structure
- name: Tmf620 Product Catalog Attachment Structure
  property_count: 0
  slug: tmf620-product-catalog-attachment-structure
- name: Tmf620 Product Catalog Boolean Array Characteristic Value Specification Structure
  property_count: 0
  slug: tmf620-product-catalog-boolean-array-characteristic-value-specification-structure
- name: Tmf620 Product Catalog Boolean Characteristic Value Specification Structure
  property_count: 0
  slug: tmf620-product-catalog-boolean-characteristic-value-specification-structure
- name: Tmf620 Product Catalog Bundled Group Product Offering Option Structure
  property_count: 0
  slug: tmf620-product-catalog-bundled-group-product-offering-option-structure
- name: Tmf620 Product Catalog Bundled Group Product Offering Structure
  property_count: 0
  slug: tmf620-product-catalog-bundled-group-product-offering-structure
- name: Tmf620 Product Catalog Bundled Product Offering Option Structure
  property_count: 0
  slug: tmf620-product-catalog-bundled-product-offering-option-structure
- name: Tmf620 Product Catalog Bundled Product Offering Price Relationship Structure
  property_count: 0
  slug: tmf620-product-catalog-bundled-product-offering-price-relationship-structure
- name: Tmf620 Product Catalog Bundled Product Offering Structure
  property_count: 0
  slug: tmf620-product-catalog-bundled-product-offering-structure
- name: Tmf620 Product Catalog Bundled Product Specification Structure
  property_count: 0
  slug: tmf620-product-catalog-bundled-product-specification-structure
- name: Tmf620 Product Catalog Catalog Structure
  property_count: 0
  slug: tmf620-product-catalog-catalog-structure
- name: Tmf620 Product Catalog Category Structure
  property_count: 0
  slug: tmf620-product-catalog-category-structure
- name: Tmf620 Product Catalog Characteristic Relationship Structure
  property_count: 0
  slug: tmf620-product-catalog-characteristic-relationship-structure
- name: Tmf620 Product Catalog Characteristic Specification Relationship Structure
  property_count: 0
  slug: tmf620-product-catalog-characteristic-specification-relationship-structure
- name: Tmf620 Product Catalog Characteristic Specification Structure
  property_count: 0
  slug: tmf620-product-catalog-characteristic-specification-structure
- name: Tmf620 Product Catalog Characteristic Structure
  property_count: 0
  slug: tmf620-product-catalog-characteristic-structure
- name: Tmf620 Product Catalog Characteristic Value Specification Structure
  property_count: 0
  slug: tmf620-product-catalog-characteristic-value-specification-structure
- name: Tmf620 Product Catalog Duration Structure
  property_count: 2
  slug: tmf620-product-catalog-duration-structure
- name: Tmf620 Product Catalog Entity Structure
  property_count: 0
  slug: tmf620-product-catalog-entity-structure
- name: Tmf620 Product Catalog Export Job Structure
  property_count: 0
  slug: tmf620-product-catalog-export-job-structure
- name: Tmf620 Product Catalog Extensible Structure
  property_count: 3
  slug: tmf620-product-catalog-extensible-structure
- name: Tmf620 Product Catalog External Identifier Structure
  property_count: 0
  slug: tmf620-product-catalog-external-identifier-structure
- name: Tmf620 Product Catalog Float Array Characteristic Value Specification Structure
  property_count: 0
  slug: tmf620-product-catalog-float-array-characteristic-value-specification-structure
- name: Tmf620 Product Catalog Float Characteristic Value Specification Structure
  property_count: 0
  slug: tmf620-product-catalog-float-characteristic-value-specification-structure
- name: Tmf620 Product Catalog Import Job Structure
  property_count: 0
  slug: tmf620-product-catalog-import-job-structure
- name: Tmf620 Product Catalog Integer Array Characteristic Value Specification Structure
  property_count: 0
  slug: tmf620-product-catalog-integer-array-characteristic-value-specification-structure
- name: Tmf620 Product Catalog Integer Characteristic Value Specification Structure
  property_count: 0
  slug: tmf620-product-catalog-integer-characteristic-value-specification-structure
- name: Tmf620 Product Catalog Json Patch Structure
  property_count: 4
  slug: tmf620-product-catalog-json-patch-structure
- name: Tmf620 Product Catalog Map Array Characteristic Value Specification Structure
  property_count: 0
  slug: tmf620-product-catalog-map-array-characteristic-value-specification-structure
- name: Tmf620 Product Catalog Map Characteristic Value Specification Structure
  property_count: 0
  slug: tmf620-product-catalog-map-characteristic-value-specification-structure
- name: Tmf620 Product Catalog Money Structure
  property_count: 2
  slug: tmf620-product-catalog-money-structure
- name: Tmf620 Product Catalog Number Array Characteristic Value Specification Structure
  property_count: 0
  slug: tmf620-product-catalog-number-array-characteristic-value-specification-structure
- name: Tmf620 Product Catalog Number Characteristic Value Specification Structure
  property_count: 0
  slug: tmf620-product-catalog-number-characteristic-value-specification-structure
- name: Tmf620 Product Catalog Object Array Characteristic Value Specification Structure
  property_count: 0
  slug: tmf620-product-catalog-object-array-characteristic-value-specification-structure
- name: Tmf620 Product Catalog Object Characteristic Value Specification Structure
  property_count: 0
  slug: tmf620-product-catalog-object-characteristic-value-specification-structure
- name: Tmf620 Product Catalog Pricing Logic Algorithm Structure
  property_count: 0
  slug: tmf620-product-catalog-pricing-logic-algorithm-structure
- name: Tmf620 Product Catalog Product Catalog Structure
  property_count: 0
  slug: tmf620-product-catalog-product-catalog-structure
- name: Tmf620 Product Catalog Product Offering Price Relationship Structure
  property_count: 0
  slug: tmf620-product-catalog-product-offering-price-relationship-structure
- name: Tmf620 Product Catalog Product Offering Price Structure
  property_count: 0
  slug: tmf620-product-catalog-product-offering-price-structure
- name: Tmf620 Product Catalog Product Offering Relationship Structure
  property_count: 0
  slug: tmf620-product-catalog-product-offering-relationship-structure
- name: Tmf620 Product Catalog Product Offering Structure
  property_count: 0
  slug: tmf620-product-catalog-product-offering-structure
- name: Tmf620 Product Catalog Product Offering Term Structure
  property_count: 0
  slug: tmf620-product-catalog-product-offering-term-structure
- name: Tmf620 Product Catalog Product Specification Characteristic Value Use Structure
  property_count: 0
  slug: tmf620-product-catalog-product-specification-characteristic-value-use-structure
- name: Tmf620 Product Catalog Product Specification Relationship Structure
  property_count: 0
  slug: tmf620-product-catalog-product-specification-relationship-structure
- name: Tmf620 Product Catalog Product Specification Structure
  property_count: 0
  slug: tmf620-product-catalog-product-specification-structure
- name: Tmf620 Product Catalog Quantity Structure
  property_count: 2
  slug: tmf620-product-catalog-quantity-structure
- name: Tmf620 Product Catalog String Array Characteristic Value Specification Structure
  property_count: 0
  slug: tmf620-product-catalog-string-array-characteristic-value-specification-structure
- name: Tmf620 Product Catalog String Characteristic Value Specification Structure
  property_count: 0
  slug: tmf620-product-catalog-string-characteristic-value-specification-structure
- name: Tmf620 Product Catalog Target Product Schema Structure
  property_count: 2
  slug: tmf620-product-catalog-target-product-schema-structure
- name: Tmf620 Product Catalog Tax Item Structure
  property_count: 0
  slug: tmf620-product-catalog-tax-item-structure
- name: Tmf620 Product Catalog Time Period Structure
  property_count: 2
  slug: tmf620-product-catalog-time-period-structure
- name: Tmf621 Trouble Ticket Addressable Structure
  property_count: 2
  slug: tmf621-trouble-ticket-addressable-structure
- name: Tmf621 Trouble Ticket Attachment Structure
  property_count: 0
  slug: tmf621-trouble-ticket-attachment-structure
- name: Tmf621 Trouble Ticket Boolean Array Characteristic Structure
  property_count: 0
  slug: tmf621-trouble-ticket-boolean-array-characteristic-structure
- name: Tmf621 Trouble Ticket Boolean Array Characteristic Value Specification Structure
  property_count: 0
  slug: tmf621-trouble-ticket-boolean-array-characteristic-value-specification-structure
- name: Tmf621 Trouble Ticket Boolean Characteristic Structure
  property_count: 0
  slug: tmf621-trouble-ticket-boolean-characteristic-structure
- name: Tmf621 Trouble Ticket Boolean Characteristic Value Specification Structure
  property_count: 0
  slug: tmf621-trouble-ticket-boolean-characteristic-value-specification-structure
- name: Tmf621 Trouble Ticket Characteristic Relationship Structure
  property_count: 0
  slug: tmf621-trouble-ticket-characteristic-relationship-structure
- name: Tmf621 Trouble Ticket Characteristic Specification Relationship Structure
  property_count: 0
  slug: tmf621-trouble-ticket-characteristic-specification-relationship-structure
- name: Tmf621 Trouble Ticket Characteristic Specification Structure
  property_count: 0
  slug: tmf621-trouble-ticket-characteristic-specification-structure
- name: Tmf621 Trouble Ticket Characteristic Structure
  property_count: 0
  slug: tmf621-trouble-ticket-characteristic-structure
- name: Tmf621 Trouble Ticket Characteristic Value Specification Structure
  property_count: 0
  slug: tmf621-trouble-ticket-characteristic-value-specification-structure
- name: Tmf621 Trouble Ticket Contact Medium Structure
  property_count: 0
  slug: tmf621-trouble-ticket-contact-medium-structure
- name: Tmf621 Trouble Ticket Email Contact Medium Structure
  property_count: 0
  slug: tmf621-trouble-ticket-email-contact-medium-structure
- name: Tmf621 Trouble Ticket Entity Structure
  property_count: 0
  slug: tmf621-trouble-ticket-entity-structure
- name: Tmf621 Trouble Ticket Extensible Structure
  property_count: 3
  slug: tmf621-trouble-ticket-extensible-structure
- name: Tmf621 Trouble Ticket External Identifier Structure
  property_count: 0
  slug: tmf621-trouble-ticket-external-identifier-structure
- name: Tmf621 Trouble Ticket Fax Contact Medium Structure
  property_count: 0
  slug: tmf621-trouble-ticket-fax-contact-medium-structure
- name: Tmf621 Trouble Ticket Float Array Characteristic Value Specification Structure
  property_count: 0
  slug: tmf621-trouble-ticket-float-array-characteristic-value-specification-structure
- name: Tmf621 Trouble Ticket Float Characteristic Structure
  property_count: 0
  slug: tmf621-trouble-ticket-float-characteristic-structure
- name: Tmf621 Trouble Ticket Float Characteristic Value Specification Structure
  property_count: 0
  slug: tmf621-trouble-ticket-float-characteristic-value-specification-structure
- name: Tmf621 Trouble Ticket Geographic Address Contact Medium Structure
  property_count: 0
  slug: tmf621-trouble-ticket-geographic-address-contact-medium-structure
- name: Tmf621 Trouble Ticket Integer Array Characteristic Structure
  property_count: 0
  slug: tmf621-trouble-ticket-integer-array-characteristic-structure
- name: Tmf621 Trouble Ticket Integer Array Characteristic Value Specification Structure
  property_count: 0
  slug: tmf621-trouble-ticket-integer-array-characteristic-value-specification-structure
- name: Tmf621 Trouble Ticket Integer Characteristic Structure
  property_count: 0
  slug: tmf621-trouble-ticket-integer-characteristic-structure
- name: Tmf621 Trouble Ticket Integer Characteristic Value Specification Structure
  property_count: 0
  slug: tmf621-trouble-ticket-integer-characteristic-value-specification-structure
- name: Tmf621 Trouble Ticket Json Patch Structure
  property_count: 4
  slug: tmf621-trouble-ticket-json-patch-structure
- name: Tmf621 Trouble Ticket Map Array Characteristic Value Specification Structure
  property_count: 0
  slug: tmf621-trouble-ticket-map-array-characteristic-value-specification-structure
- name: Tmf621 Trouble Ticket Map Characteristic Value Specification Structure
  property_count: 0
  slug: tmf621-trouble-ticket-map-characteristic-value-specification-structure
- name: Tmf621 Trouble Ticket Note Structure
  property_count: 0
  slug: tmf621-trouble-ticket-note-structure
- name: Tmf621 Trouble Ticket Number Array Characteristic Structure
  property_count: 0
  slug: tmf621-trouble-ticket-number-array-characteristic-structure
- name: Tmf621 Trouble Ticket Number Array Characteristic Value Specification Structure
  property_count: 0
  slug: tmf621-trouble-ticket-number-array-characteristic-value-specification-structure
- name: Tmf621 Trouble Ticket Number Characteristic Structure
  property_count: 0
  slug: tmf621-trouble-ticket-number-characteristic-structure
- name: Tmf621 Trouble Ticket Number Characteristic Value Specification Structure
  property_count: 0
  slug: tmf621-trouble-ticket-number-characteristic-value-specification-structure
- name: Tmf621 Trouble Ticket Object Array Characteristic Structure
  property_count: 0
  slug: tmf621-trouble-ticket-object-array-characteristic-structure
- name: Tmf621 Trouble Ticket Object Array Characteristic Value Specification Structure
  property_count: 0
  slug: tmf621-trouble-ticket-object-array-characteristic-value-specification-structure
- name: Tmf621 Trouble Ticket Object Characteristic Structure
  property_count: 0
  slug: tmf621-trouble-ticket-object-characteristic-structure
- name: Tmf621 Trouble Ticket Object Characteristic Value Specification Structure
  property_count: 0
  slug: tmf621-trouble-ticket-object-characteristic-value-specification-structure
- name: Tmf621 Trouble Ticket Phone Contact Medium Structure
  property_count: 0
  slug: tmf621-trouble-ticket-phone-contact-medium-structure
- name: Tmf621 Trouble Ticket Quantity Structure
  property_count: 2
  slug: tmf621-trouble-ticket-quantity-structure
- name: Tmf621 Trouble Ticket Related Entity Structure
  property_count: 0
  slug: tmf621-trouble-ticket-related-entity-structure
- name: Tmf621 Trouble Ticket Status Change Structure
  property_count: 0
  slug: tmf621-trouble-ticket-status-change-structure
- name: Tmf621 Trouble Ticket String Array Characteristic Structure
  property_count: 0
  slug: tmf621-trouble-ticket-string-array-characteristic-structure
- name: Tmf621 Trouble Ticket String Array Characteristic Value Specification Structure
  property_count: 0
  slug: tmf621-trouble-ticket-string-array-characteristic-value-specification-structure
- name: Tmf621 Trouble Ticket String Characteristic Structure
  property_count: 0
  slug: tmf621-trouble-ticket-string-characteristic-structure
- name: Tmf621 Trouble Ticket String Characteristic Value Specification Structure
  property_count: 0
  slug: tmf621-trouble-ticket-string-characteristic-value-specification-structure
- name: Tmf621 Trouble Ticket Time Period Structure
  property_count: 2
  slug: tmf621-trouble-ticket-time-period-structure
- name: Tmf621 Trouble Ticket Trouble Ticket Relationship Structure
  property_count: 0
  slug: tmf621-trouble-ticket-trouble-ticket-relationship-structure
- name: Tmf621 Trouble Ticket Trouble Ticket Specification Structure
  property_count: 0
  slug: tmf621-trouble-ticket-trouble-ticket-specification-structure
- name: Tmf621 Trouble Ticket Trouble Ticket Specification_Res Structure
  property_count: 0
  slug: tmf621-trouble-ticket-trouble-ticket-specification_res-structure
- name: Tmf621 Trouble Ticket Trouble Ticket Structure
  property_count: 0
  slug: tmf621-trouble-ticket-trouble-ticket-structure
- name: Tmf621 Trouble Ticket Trouble Ticket_Res Structure
  property_count: 0
  slug: tmf621-trouble-ticket-trouble-ticket_res-structure
- name: Tmf622 Product Ordering Addressable Structure
  property_count: 2
  slug: tmf622-product-ordering-addressable-structure
- name: Tmf622 Product Ordering Attachment Structure
  property_count: 0
  slug: tmf622-product-ordering-attachment-structure
- name: Tmf622 Product Ordering Boolean Array Characteristic Structure
  property_count: 0
  slug: tmf622-product-ordering-boolean-array-characteristic-structure
- name: Tmf622 Product Ordering Boolean Characteristic Structure
  property_count: 0
  slug: tmf622-product-ordering-boolean-characteristic-structure
- name: Tmf622 Product Ordering Business Partner Structure
  property_count: 0
  slug: tmf622-product-ordering-business-partner-structure
- name: Tmf622 Product Ordering Calendar Period Structure
  property_count: 0
  slug: tmf622-product-ordering-calendar-period-structure
- name: Tmf622 Product Ordering Cancel Product Order Structure
  property_count: 0
  slug: tmf622-product-ordering-cancel-product-order-structure
- name: Tmf622 Product Ordering Characteristic Relationship Structure
  property_count: 0
  slug: tmf622-product-ordering-characteristic-relationship-structure
- name: Tmf622 Product Ordering Characteristic Structure
  property_count: 0
  slug: tmf622-product-ordering-characteristic-structure
- name: Tmf622 Product Ordering Consumer Structure
  property_count: 0
  slug: tmf622-product-ordering-consumer-structure
- name: Tmf622 Product Ordering Contact Medium Structure
  property_count: 0
  slug: tmf622-product-ordering-contact-medium-structure
- name: Tmf622 Product Ordering Credit Profile Structure
  property_count: 0
  slug: tmf622-product-ordering-credit-profile-structure
- name: Tmf622 Product Ordering Disability Structure
  property_count: 3
  slug: tmf622-product-ordering-disability-structure
- name: Tmf622 Product Ordering Duration Structure
  property_count: 2
  slug: tmf622-product-ordering-duration-structure
- name: Tmf622 Product Ordering Entity Relationship Structure
  property_count: 11
  slug: tmf622-product-ordering-entity-relationship-structure
- name: Tmf622 Product Ordering Entity Structure
  property_count: 0
  slug: tmf622-product-ordering-entity-structure
- name: Tmf622 Product Ordering Expression Structure
  property_count: 0
  slug: tmf622-product-ordering-expression-structure
- name: Tmf622 Product Ordering Extensible Structure
  property_count: 3
  slug: tmf622-product-ordering-extensible-structure
- name: Tmf622 Product Ordering External Identifier Structure
  property_count: 0
  slug: tmf622-product-ordering-external-identifier-structure
- name: Tmf622 Product Ordering Float Array Characteristic Structure
  property_count: 0
  slug: tmf622-product-ordering-float-array-characteristic-structure
- name: Tmf622 Product Ordering Float Characteristic Structure
  property_count: 0
  slug: tmf622-product-ordering-float-characteristic-structure
- name: Tmf622 Product Ordering Geographic Address Structure
  property_count: 0
  slug: tmf622-product-ordering-geographic-address-structure
- name: Tmf622 Product Ordering Geographic Location Structure
  property_count: 0
  slug: tmf622-product-ordering-geographic-location-structure
- name: Tmf622 Product Ordering Geographic Site Relationship Structure
  property_count: 0
  slug: tmf622-product-ordering-geographic-site-relationship-structure
- name: Tmf622 Product Ordering Geographic Site Structure
  property_count: 0
  slug: tmf622-product-ordering-geographic-site-structure
- name: Tmf622 Product Ordering Geographic Sub Address Structure
  property_count: 0
  slug: tmf622-product-ordering-geographic-sub-address-structure
- name: Tmf622 Product Ordering Geographic Sub Address Unit Structure
  property_count: 0
  slug: tmf622-product-ordering-geographic-sub-address-unit-structure
- name: Tmf622 Product Ordering Hour Period Structure
  property_count: 0
  slug: tmf622-product-ordering-hour-period-structure
- name: Tmf622 Product Ordering Individual Identification Structure
  property_count: 0
  slug: tmf622-product-ordering-individual-identification-structure
- name: Tmf622 Product Ordering Individual Structure
  property_count: 0
  slug: tmf622-product-ordering-individual-structure
- name: Tmf622 Product Ordering Integer Array Characteristic Structure
  property_count: 0
  slug: tmf622-product-ordering-integer-array-characteristic-structure
- name: Tmf622 Product Ordering Integer Characteristic Structure
  property_count: 0
  slug: tmf622-product-ordering-integer-characteristic-structure
- name: Tmf622 Product Ordering Intent Structure
  property_count: 0
  slug: tmf622-product-ordering-intent-structure
- name: Tmf622 Product Ordering Jeopardy Alert Structure
  property_count: 0
  slug: tmf622-product-ordering-jeopardy-alert-structure
- name: Tmf622 Product Ordering Json Patch Structure
  property_count: 4
  slug: tmf622-product-ordering-json-patch-structure
- name: Tmf622 Product Ordering Language Ability Structure
  property_count: 8
  slug: tmf622-product-ordering-language-ability-structure
- name: Tmf622 Product Ordering Milestone Structure
  property_count: 0
  slug: tmf622-product-ordering-milestone-structure
- name: Tmf622 Product Ordering Money Structure
  property_count: 2
  slug: tmf622-product-ordering-money-structure
- name: Tmf622 Product Ordering Note Structure
  property_count: 0
  slug: tmf622-product-ordering-note-structure
- name: Tmf622 Product Ordering Number Array Characteristic Structure
  property_count: 0
  slug: tmf622-product-ordering-number-array-characteristic-structure
- name: Tmf622 Product Ordering Number Characteristic Structure
  property_count: 0
  slug: tmf622-product-ordering-number-characteristic-structure
- name: Tmf622 Product Ordering Object Array Characteristic Structure
  property_count: 0
  slug: tmf622-product-ordering-object-array-characteristic-structure
- name: Tmf622 Product Ordering Object Characteristic Structure
  property_count: 0
  slug: tmf622-product-ordering-object-characteristic-structure
- name: Tmf622 Product Ordering Order Item Relationship Structure
  property_count: 0
  slug: tmf622-product-ordering-order-item-relationship-structure
- name: Tmf622 Product Ordering Order Price Structure
  property_count: 0
  slug: tmf622-product-ordering-order-price-structure
- name: Tmf622 Product Ordering Order Relationship Structure
  property_count: 0
  slug: tmf622-product-ordering-order-relationship-structure
- name: Tmf622 Product Ordering Order Term Structure
  property_count: 0
  slug: tmf622-product-ordering-order-term-structure
- name: Tmf622 Product Ordering Organization Child Relationship Structure
  property_count: 0
  slug: tmf622-product-ordering-organization-child-relationship-structure
- name: Tmf622 Product Ordering Organization Identification Structure
  property_count: 0
  slug: tmf622-product-ordering-organization-identification-structure
- name: Tmf622 Product Ordering Organization Parent Relationship Structure
  property_count: 0
  slug: tmf622-product-ordering-organization-parent-relationship-structure
- name: Tmf622 Product Ordering Organization Structure
  property_count: 0
  slug: tmf622-product-ordering-organization-structure
- name: Tmf622 Product Ordering Other Name Individual Structure
  property_count: 12
  slug: tmf622-product-ordering-other-name-individual-structure
- name: Tmf622 Product Ordering Other Name Organization Structure
  property_count: 0
  slug: tmf622-product-ordering-other-name-organization-structure
- name: Tmf622 Product Ordering Party Credit Profile Structure
  property_count: 0
  slug: tmf622-product-ordering-party-credit-profile-structure
- name: Tmf622 Product Ordering Party Role Structure
  property_count: 0
  slug: tmf622-product-ordering-party-role-structure
- name: Tmf622 Product Ordering Party Structure
  property_count: 0
  slug: tmf622-product-ordering-party-structure
- name: Tmf622 Product Ordering Place Structure
  property_count: 0
  slug: tmf622-product-ordering-place-structure
- name: Tmf622 Product Ordering Price Alteration Structure
  property_count: 0
  slug: tmf622-product-ordering-price-alteration-structure
- name: Tmf622 Product Ordering Price Structure
  property_count: 0
  slug: tmf622-product-ordering-price-structure
- name: Tmf622 Product Ordering Producer Structure
  property_count: 0
  slug: tmf622-product-ordering-producer-structure
- name: Tmf622 Product Ordering Product Order Attribute Value Change Payload Structure
  property_count: 1
  slug: tmf622-product-ordering-product-order-attribute-value-change-payload-structure
- name: Tmf622 Product Ordering Product Order Item Structure
  property_count: 0
  slug: tmf622-product-ordering-product-order-item-structure
- name: Tmf622 Product Ordering Product Order Jeopardy Alert Payload Structure
  property_count: 1
  slug: tmf622-product-ordering-product-order-jeopardy-alert-payload-structure
- name: Tmf622 Product Ordering Product Order Jeopardy Alert Structure
  property_count: 0
  slug: tmf622-product-ordering-product-order-jeopardy-alert-structure
- name: Tmf622 Product Ordering Product Order Milestone Payload Structure
  property_count: 1
  slug: tmf622-product-ordering-product-order-milestone-payload-structure
- name: Tmf622 Product Ordering Product Order Milestone Structure
  property_count: 0
  slug: tmf622-product-ordering-product-order-milestone-structure
- name: Tmf622 Product Ordering Product Order Structure
  property_count: 0
  slug: tmf622-product-ordering-product-order-structure
- name: Tmf622 Product Ordering Product Price Structure
  property_count: 0
  slug: tmf622-product-ordering-product-price-structure
- name: Tmf622 Product Ordering Product Relationship Structure
  property_count: 0
  slug: tmf622-product-ordering-product-relationship-structure
- name: Tmf622 Product Ordering Product Structure
  property_count: 0
  slug: tmf622-product-ordering-product-structure
- name: Tmf622 Product Ordering Product Term Structure
  property_count: 0
  slug: tmf622-product-ordering-product-term-structure
- name: Tmf622 Product Ordering Quantity Structure
  property_count: 2
  slug: tmf622-product-ordering-quantity-structure
- name: Tmf622 Product Ordering Related Channel Structure
  property_count: 0
  slug: tmf622-product-ordering-related-channel-structure
- name: Tmf622 Product Ordering Related Order Item Structure
  property_count: 0
  slug: tmf622-product-ordering-related-order-item-structure
- name: Tmf622 Product Ordering Related Party Or Party Role Structure
  property_count: 0
  slug: tmf622-product-ordering-related-party-or-party-role-structure
- name: Tmf622 Product Ordering Skill Structure
  property_count: 5
  slug: tmf622-product-ordering-skill-structure
- name: Tmf622 Product Ordering Standard Identifier Structure
  property_count: 0
  slug: tmf622-product-ordering-standard-identifier-structure
- name: Tmf622 Product Ordering String Array Characteristic Structure
  property_count: 0
  slug: tmf622-product-ordering-string-array-characteristic-structure
- name: Tmf622 Product Ordering String Characteristic Structure
  property_count: 0
  slug: tmf622-product-ordering-string-characteristic-structure
- name: Tmf622 Product Ordering Supplier Structure
  property_count: 0
  slug: tmf622-product-ordering-supplier-structure
- name: Tmf622 Product Ordering Target Product Schema Structure
  property_count: 2
  slug: tmf622-product-ordering-target-product-schema-structure
- name: Tmf622 Product Ordering Tax Definition Structure
  property_count: 0
  slug: tmf622-product-ordering-tax-definition-structure
- name: Tmf622 Product Ordering Tax Exemption Certificate Structure
  property_count: 0
  slug: tmf622-product-ordering-tax-exemption-certificate-structure
- name: Tmf622 Product Ordering Time Period Structure
  property_count: 2
  slug: tmf622-product-ordering-time-period-structure
- name: Tmf629 Customer Management Addressable Structure
  property_count: 2
  slug: tmf629-customer-management-addressable-structure
- name: Tmf629 Customer Management Attachment Structure
  property_count: 0
  slug: tmf629-customer-management-attachment-structure
- name: Tmf629 Customer Management Boolean Array Characteristic Structure
  property_count: 0
  slug: tmf629-customer-management-boolean-array-characteristic-structure
- name: Tmf629 Customer Management Boolean Characteristic Structure
  property_count: 0
  slug: tmf629-customer-management-boolean-characteristic-structure
- name: Tmf629 Customer Management Business Partner Structure
  property_count: 0
  slug: tmf629-customer-management-business-partner-structure
- name: Tmf629 Customer Management Characteristic Relationship Structure
  property_count: 0
  slug: tmf629-customer-management-characteristic-relationship-structure
- name: Tmf629 Customer Management Characteristic Structure
  property_count: 0
  slug: tmf629-customer-management-characteristic-structure
- name: Tmf629 Customer Management Consumer Structure
  property_count: 0
  slug: tmf629-customer-management-consumer-structure
- name: Tmf629 Customer Management Contact Medium Structure
  property_count: 0
  slug: tmf629-customer-management-contact-medium-structure
- name: Tmf629 Customer Management Credit Profile Structure
  property_count: 0
  slug: tmf629-customer-management-credit-profile-structure
- name: Tmf629 Customer Management Customer Structure
  property_count: 0
  slug: tmf629-customer-management-customer-structure
- name: Tmf629 Customer Management Disability Structure
  property_count: 3
  slug: tmf629-customer-management-disability-structure
- name: Tmf629 Customer Management Email Contact Medium Structure
  property_count: 0
  slug: tmf629-customer-management-email-contact-medium-structure
- name: Tmf629 Customer Management Entity Structure
  property_count: 0
  slug: tmf629-customer-management-entity-structure
- name: Tmf629 Customer Management Extensible Structure
  property_count: 3
  slug: tmf629-customer-management-extensible-structure
- name: Tmf629 Customer Management External Identifier Structure
  property_count: 0
  slug: tmf629-customer-management-external-identifier-structure
- name: Tmf629 Customer Management Fax Contact Medium Structure
  property_count: 0
  slug: tmf629-customer-management-fax-contact-medium-structure
- name: Tmf629 Customer Management Float Characteristic Structure
  property_count: 0
  slug: tmf629-customer-management-float-characteristic-structure
- name: Tmf629 Customer Management Geographic Address Contact Medium Structure
  property_count: 0
  slug: tmf629-customer-management-geographic-address-contact-medium-structure
- name: Tmf629 Customer Management Individual Identification Structure
  property_count: 0
  slug: tmf629-customer-management-individual-identification-structure
- name: Tmf629 Customer Management Individual Structure
  property_count: 0
  slug: tmf629-customer-management-individual-structure
- name: Tmf629 Customer Management Integer Array Characteristic Structure
  property_count: 0
  slug: tmf629-customer-management-integer-array-characteristic-structure
- name: Tmf629 Customer Management Integer Characteristic Structure
  property_count: 0
  slug: tmf629-customer-management-integer-characteristic-structure
- name: Tmf629 Customer Management Json Patch Structure
  property_count: 4
  slug: tmf629-customer-management-json-patch-structure
- name: Tmf629 Customer Management Language Ability Structure
  property_count: 8
  slug: tmf629-customer-management-language-ability-structure
- name: Tmf629 Customer Management Number Array Characteristic Structure
  property_count: 0
  slug: tmf629-customer-management-number-array-characteristic-structure
- name: Tmf629 Customer Management Number Characteristic Structure
  property_count: 0
  slug: tmf629-customer-management-number-characteristic-structure
- name: Tmf629 Customer Management Object Array Characteristic Structure
  property_count: 0
  slug: tmf629-customer-management-object-array-characteristic-structure
- name: Tmf629 Customer Management Object Characteristic Structure
  property_count: 0
  slug: tmf629-customer-management-object-characteristic-structure
- name: Tmf629 Customer Management Organization Child Relationship Structure
  property_count: 0
  slug: tmf629-customer-management-organization-child-relationship-structure
- name: Tmf629 Customer Management Organization Identification Structure
  property_count: 0
  slug: tmf629-customer-management-organization-identification-structure
- name: Tmf629 Customer Management Organization Parent Relationship Structure
  property_count: 0
  slug: tmf629-customer-management-organization-parent-relationship-structure
- name: Tmf629 Customer Management Organization Structure
  property_count: 0
  slug: tmf629-customer-management-organization-structure
- name: Tmf629 Customer Management Other Name Individual Structure
  property_count: 12
  slug: tmf629-customer-management-other-name-individual-structure
- name: Tmf629 Customer Management Other Name Organization Structure
  property_count: 0
  slug: tmf629-customer-management-other-name-organization-structure
- name: Tmf629 Customer Management Party Credit Profile Structure
  property_count: 0
  slug: tmf629-customer-management-party-credit-profile-structure
- name: Tmf629 Customer Management Party Role Structure
  property_count: 0
  slug: tmf629-customer-management-party-role-structure
- name: Tmf629 Customer Management Party Structure
  property_count: 0
  slug: tmf629-customer-management-party-structure
- name: Tmf629 Customer Management Phone Contact Medium Structure
  property_count: 0
  slug: tmf629-customer-management-phone-contact-medium-structure
- name: Tmf629 Customer Management Producer Structure
  property_count: 0
  slug: tmf629-customer-management-producer-structure
- name: Tmf629 Customer Management Quantity Structure
  property_count: 2
  slug: tmf629-customer-management-quantity-structure
- name: Tmf629 Customer Management Related Party Or Party Role Structure
  property_count: 0
  slug: tmf629-customer-management-related-party-or-party-role-structure
- name: Tmf629 Customer Management Skill Structure
  property_count: 5
  slug: tmf629-customer-management-skill-structure
- name: Tmf629 Customer Management Social Contact Medium Structure
  property_count: 0
  slug: tmf629-customer-management-social-contact-medium-structure
- name: Tmf629 Customer Management String Array Characteristic Structure
  property_count: 0
  slug: tmf629-customer-management-string-array-characteristic-structure
- name: Tmf629 Customer Management String Characteristic Structure
  property_count: 0
  slug: tmf629-customer-management-string-characteristic-structure
- name: Tmf629 Customer Management Supplier Structure
  property_count: 0
  slug: tmf629-customer-management-supplier-structure
- name: Tmf629 Customer Management Tax Definition Structure
  property_count: 0
  slug: tmf629-customer-management-tax-definition-structure
- name: Tmf629 Customer Management Tax Exemption Certificate Structure
  property_count: 0
  slug: tmf629-customer-management-tax-exemption-certificate-structure
- name: Tmf629 Customer Management Time Period Structure
  property_count: 2
  slug: tmf629-customer-management-time-period-structure
- name: Tmf632 Party Management Addressable Structure
  property_count: 2
  slug: tmf632-party-management-addressable-structure
- name: Tmf632 Party Management Attachment Structure
  property_count: 0
  slug: tmf632-party-management-attachment-structure
- name: Tmf632 Party Management Boolean Array Characteristic Structure
  property_count: 0
  slug: tmf632-party-management-boolean-array-characteristic-structure
- name: Tmf632 Party Management Boolean Characteristic Structure
  property_count: 0
  slug: tmf632-party-management-boolean-characteristic-structure
- name: Tmf632 Party Management Business Partner Structure
  property_count: 0
  slug: tmf632-party-management-business-partner-structure
- name: Tmf632 Party Management Characteristic Relationship Structure
  property_count: 0
  slug: tmf632-party-management-characteristic-relationship-structure
- name: Tmf632 Party Management Characteristic Structure
  property_count: 0
  slug: tmf632-party-management-characteristic-structure
- name: Tmf632 Party Management Consumer Structure
  property_count: 0
  slug: tmf632-party-management-consumer-structure
- name: Tmf632 Party Management Contact Medium Structure
  property_count: 0
  slug: tmf632-party-management-contact-medium-structure
- name: Tmf632 Party Management Credit Profile Structure
  property_count: 0
  slug: tmf632-party-management-credit-profile-structure
- name: Tmf632 Party Management Disability Structure
  property_count: 3
  slug: tmf632-party-management-disability-structure
- name: Tmf632 Party Management Email Contact Medium Structure
  property_count: 0
  slug: tmf632-party-management-email-contact-medium-structure
- name: Tmf632 Party Management Entity Structure
  property_count: 0
  slug: tmf632-party-management-entity-structure
- name: Tmf632 Party Management Extensible Structure
  property_count: 3
  slug: tmf632-party-management-extensible-structure
- name: Tmf632 Party Management External Identifier Structure
  property_count: 0
  slug: tmf632-party-management-external-identifier-structure
- name: Tmf632 Party Management Fax Contact Medium Structure
  property_count: 0
  slug: tmf632-party-management-fax-contact-medium-structure
- name: Tmf632 Party Management Float Characteristic Structure
  property_count: 0
  slug: tmf632-party-management-float-characteristic-structure
- name: Tmf632 Party Management Geographic Address Contact Medium Structure
  property_count: 0
  slug: tmf632-party-management-geographic-address-contact-medium-structure
- name: Tmf632 Party Management Individual Identification Structure
  property_count: 0
  slug: tmf632-party-management-individual-identification-structure
- name: Tmf632 Party Management Individual Structure
  property_count: 0
  slug: tmf632-party-management-individual-structure
- name: Tmf632 Party Management Integer Array Characteristic Structure
  property_count: 0
  slug: tmf632-party-management-integer-array-characteristic-structure
- name: Tmf632 Party Management Integer Characteristic Structure
  property_count: 0
  slug: tmf632-party-management-integer-characteristic-structure
- name: Tmf632 Party Management Json Patch Structure
  property_count: 4
  slug: tmf632-party-management-json-patch-structure
- name: Tmf632 Party Management Language Ability Structure
  property_count: 8
  slug: tmf632-party-management-language-ability-structure
- name: Tmf632 Party Management Number Array Characteristic Structure
  property_count: 0
  slug: tmf632-party-management-number-array-characteristic-structure
- name: Tmf632 Party Management Number Characteristic Structure
  property_count: 0
  slug: tmf632-party-management-number-characteristic-structure
- name: Tmf632 Party Management Object Array Characteristic Structure
  property_count: 0
  slug: tmf632-party-management-object-array-characteristic-structure
- name: Tmf632 Party Management Object Characteristic Structure
  property_count: 0
  slug: tmf632-party-management-object-characteristic-structure
- name: Tmf632 Party Management Organization Child Relationship Structure
  property_count: 0
  slug: tmf632-party-management-organization-child-relationship-structure
- name: Tmf632 Party Management Organization Identification Structure
  property_count: 0
  slug: tmf632-party-management-organization-identification-structure
- name: Tmf632 Party Management Organization Parent Relationship Structure
  property_count: 0
  slug: tmf632-party-management-organization-parent-relationship-structure
- name: Tmf632 Party Management Organization Structure
  property_count: 0
  slug: tmf632-party-management-organization-structure
- name: Tmf632 Party Management Other Name Individual Structure
  property_count: 12
  slug: tmf632-party-management-other-name-individual-structure
- name: Tmf632 Party Management Other Name Organization Structure
  property_count: 0
  slug: tmf632-party-management-other-name-organization-structure
- name: Tmf632 Party Management Party Credit Profile Structure
  property_count: 0
  slug: tmf632-party-management-party-credit-profile-structure
- name: Tmf632 Party Management Party Role Structure
  property_count: 0
  slug: tmf632-party-management-party-role-structure
- name: Tmf632 Party Management Party Structure
  property_count: 0
  slug: tmf632-party-management-party-structure
- name: Tmf632 Party Management Phone Contact Medium Structure
  property_count: 0
  slug: tmf632-party-management-phone-contact-medium-structure
- name: Tmf632 Party Management Producer Structure
  property_count: 0
  slug: tmf632-party-management-producer-structure
- name: Tmf632 Party Management Quantity Structure
  property_count: 2
  slug: tmf632-party-management-quantity-structure
- name: Tmf632 Party Management Related Party Or Party Role Structure
  property_count: 0
  slug: tmf632-party-management-related-party-or-party-role-structure
- name: Tmf632 Party Management Skill Structure
  property_count: 5
  slug: tmf632-party-management-skill-structure
- name: Tmf632 Party Management Social Contact Medium Structure
  property_count: 0
  slug: tmf632-party-management-social-contact-medium-structure
- name: Tmf632 Party Management String Array Characteristic Structure
  property_count: 0
  slug: tmf632-party-management-string-array-characteristic-structure
- name: Tmf632 Party Management String Characteristic Structure
  property_count: 0
  slug: tmf632-party-management-string-characteristic-structure
- name: Tmf632 Party Management Supplier Structure
  property_count: 0
  slug: tmf632-party-management-supplier-structure
- name: Tmf632 Party Management Tax Definition Structure
  property_count: 0
  slug: tmf632-party-management-tax-definition-structure
- name: Tmf632 Party Management Tax Exemption Certificate Structure
  property_count: 0
  slug: tmf632-party-management-tax-exemption-certificate-structure
- name: Tmf632 Party Management Time Period Structure
  property_count: 2
  slug: tmf632-party-management-time-period-structure
- name: Tmf637 Product Inventory Addressable Structure
  property_count: 2
  slug: tmf637-product-inventory-addressable-structure
- name: Tmf637 Product Inventory Attachment Structure
  property_count: 0
  slug: tmf637-product-inventory-attachment-structure
- name: Tmf637 Product Inventory Boolean Array Characteristic Structure
  property_count: 0
  slug: tmf637-product-inventory-boolean-array-characteristic-structure
- name: Tmf637 Product Inventory Boolean Characteristic Structure
  property_count: 0
  slug: tmf637-product-inventory-boolean-characteristic-structure
- name: Tmf637 Product Inventory Business Partner Structure
  property_count: 0
  slug: tmf637-product-inventory-business-partner-structure
- name: Tmf637 Product Inventory Calendar Period Structure
  property_count: 0
  slug: tmf637-product-inventory-calendar-period-structure
- name: Tmf637 Product Inventory Characteristic Relationship Structure
  property_count: 0
  slug: tmf637-product-inventory-characteristic-relationship-structure
- name: Tmf637 Product Inventory Characteristic Structure
  property_count: 0
  slug: tmf637-product-inventory-characteristic-structure
- name: Tmf637 Product Inventory Consumer Structure
  property_count: 0
  slug: tmf637-product-inventory-consumer-structure
- name: Tmf637 Product Inventory Contact Medium Structure
  property_count: 0
  slug: tmf637-product-inventory-contact-medium-structure
- name: Tmf637 Product Inventory Credit Profile Structure
  property_count: 0
  slug: tmf637-product-inventory-credit-profile-structure
- name: Tmf637 Product Inventory Disability Structure
  property_count: 3
  slug: tmf637-product-inventory-disability-structure
- name: Tmf637 Product Inventory Duration Structure
  property_count: 2
  slug: tmf637-product-inventory-duration-structure
- name: Tmf637 Product Inventory Entity Relationship Structure
  property_count: 11
  slug: tmf637-product-inventory-entity-relationship-structure
- name: Tmf637 Product Inventory Entity Structure
  property_count: 0
  slug: tmf637-product-inventory-entity-structure
- name: Tmf637 Product Inventory Expression Structure
  property_count: 0
  slug: tmf637-product-inventory-expression-structure
- name: Tmf637 Product Inventory Extensible Structure
  property_count: 3
  slug: tmf637-product-inventory-extensible-structure
- name: Tmf637 Product Inventory External Identifier Structure
  property_count: 0
  slug: tmf637-product-inventory-external-identifier-structure
- name: Tmf637 Product Inventory Geographic Address Structure
  property_count: 0
  slug: tmf637-product-inventory-geographic-address-structure
- name: Tmf637 Product Inventory Geographic Location Structure
  property_count: 0
  slug: tmf637-product-inventory-geographic-location-structure
- name: Tmf637 Product Inventory Geographic Site Relationship Structure
  property_count: 0
  slug: tmf637-product-inventory-geographic-site-relationship-structure
- name: Tmf637 Product Inventory Geographic Site Structure
  property_count: 0
  slug: tmf637-product-inventory-geographic-site-structure
- name: Tmf637 Product Inventory Geographic Sub Address Structure
  property_count: 0
  slug: tmf637-product-inventory-geographic-sub-address-structure
- name: Tmf637 Product Inventory Geographic Sub Address Unit Structure
  property_count: 0
  slug: tmf637-product-inventory-geographic-sub-address-unit-structure
- name: Tmf637 Product Inventory Hour Period Structure
  property_count: 0
  slug: tmf637-product-inventory-hour-period-structure
- name: Tmf637 Product Inventory Individual Identification Structure
  property_count: 0
  slug: tmf637-product-inventory-individual-identification-structure
- name: Tmf637 Product Inventory Individual Structure
  property_count: 0
  slug: tmf637-product-inventory-individual-structure
- name: Tmf637 Product Inventory Integer Array Characteristic Structure
  property_count: 0
  slug: tmf637-product-inventory-integer-array-characteristic-structure
- name: Tmf637 Product Inventory Integer Characteristic Structure
  property_count: 0
  slug: tmf637-product-inventory-integer-characteristic-structure
- name: Tmf637 Product Inventory Intent Structure
  property_count: 0
  slug: tmf637-product-inventory-intent-structure
- name: Tmf637 Product Inventory Json Patch Structure
  property_count: 4
  slug: tmf637-product-inventory-json-patch-structure
- name: Tmf637 Product Inventory Language Ability Structure
  property_count: 8
  slug: tmf637-product-inventory-language-ability-structure
- name: Tmf637 Product Inventory Money Structure
  property_count: 2
  slug: tmf637-product-inventory-money-structure
- name: Tmf637 Product Inventory Number Array Characteristic Structure
  property_count: 0
  slug: tmf637-product-inventory-number-array-characteristic-structure
- name: Tmf637 Product Inventory Number Characteristic Structure
  property_count: 0
  slug: tmf637-product-inventory-number-characteristic-structure
- name: Tmf637 Product Inventory Object Array Characteristic Structure
  property_count: 0
  slug: tmf637-product-inventory-object-array-characteristic-structure
- name: Tmf637 Product Inventory Object Characteristic Structure
  property_count: 0
  slug: tmf637-product-inventory-object-characteristic-structure
- name: Tmf637 Product Inventory Organization Child Relationship Structure
  property_count: 0
  slug: tmf637-product-inventory-organization-child-relationship-structure
- name: Tmf637 Product Inventory Organization Identification Structure
  property_count: 0
  slug: tmf637-product-inventory-organization-identification-structure
- name: Tmf637 Product Inventory Organization Parent Relationship Structure
  property_count: 0
  slug: tmf637-product-inventory-organization-parent-relationship-structure
- name: Tmf637 Product Inventory Organization Structure
  property_count: 0
  slug: tmf637-product-inventory-organization-structure
- name: Tmf637 Product Inventory Other Name Individual Structure
  property_count: 12
  slug: tmf637-product-inventory-other-name-individual-structure
- name: Tmf637 Product Inventory Other Name Organization Structure
  property_count: 0
  slug: tmf637-product-inventory-other-name-organization-structure
- name: Tmf637 Product Inventory Party Credit Profile Structure
  property_count: 0
  slug: tmf637-product-inventory-party-credit-profile-structure
- name: Tmf637 Product Inventory Party Role Structure
  property_count: 0
  slug: tmf637-product-inventory-party-role-structure
- name: Tmf637 Product Inventory Party Structure
  property_count: 0
  slug: tmf637-product-inventory-party-structure
- name: Tmf637 Product Inventory Place Structure
  property_count: 0
  slug: tmf637-product-inventory-place-structure
- name: Tmf637 Product Inventory Price Alteration Structure
  property_count: 0
  slug: tmf637-product-inventory-price-alteration-structure
- name: Tmf637 Product Inventory Price Structure
  property_count: 0
  slug: tmf637-product-inventory-price-structure
- name: Tmf637 Product Inventory Producer Structure
  property_count: 0
  slug: tmf637-product-inventory-producer-structure
- name: Tmf637 Product Inventory Product Attribute Value Change Payload Structure
  property_count: 1
  slug: tmf637-product-inventory-product-attribute-value-change-payload-structure
- name: Tmf637 Product Inventory Product Price Structure
  property_count: 0
  slug: tmf637-product-inventory-product-price-structure
- name: Tmf637 Product Inventory Product Relationship Structure
  property_count: 0
  slug: tmf637-product-inventory-product-relationship-structure
- name: Tmf637 Product Inventory Product Structure
  property_count: 0
  slug: tmf637-product-inventory-product-structure
- name: Tmf637 Product Inventory Product Term Structure
  property_count: 0
  slug: tmf637-product-inventory-product-term-structure
- name: Tmf637 Product Inventory Quantity Structure
  property_count: 2
  slug: tmf637-product-inventory-quantity-structure
- name: Tmf637 Product Inventory Related Order Item Structure
  property_count: 0
  slug: tmf637-product-inventory-related-order-item-structure
- name: Tmf637 Product Inventory Related Party Or Party Role Structure
  property_count: 0
  slug: tmf637-product-inventory-related-party-or-party-role-structure
- name: Tmf637 Product Inventory Skill Structure
  property_count: 5
  slug: tmf637-product-inventory-skill-structure
- name: Tmf637 Product Inventory Standard Identifier Structure
  property_count: 0
  slug: tmf637-product-inventory-standard-identifier-structure
- name: Tmf637 Product Inventory String Array Characteristic Structure
  property_count: 0
  slug: tmf637-product-inventory-string-array-characteristic-structure
- name: Tmf637 Product Inventory String Characteristic Structure
  property_count: 0
  slug: tmf637-product-inventory-string-characteristic-structure
- name: Tmf637 Product Inventory Supplier Structure
  property_count: 0
  slug: tmf637-product-inventory-supplier-structure
- name: Tmf637 Product Inventory Target Product Schema Structure
  property_count: 2
  slug: tmf637-product-inventory-target-product-schema-structure
- name: Tmf637 Product Inventory Tax Definition Structure
  property_count: 0
  slug: tmf637-product-inventory-tax-definition-structure
- name: Tmf637 Product Inventory Tax Exemption Certificate Structure
  property_count: 0
  slug: tmf637-product-inventory-tax-exemption-certificate-structure
- name: Tmf637 Product Inventory Time Period Structure
  property_count: 2
  slug: tmf637-product-inventory-time-period-structure
jsonld:
- class_count: 120
  name: Tm Forum Context
  property_count: 154
  slug: tm-forum-context
- class_count: 9
  name: Tm Forum Tmf620 Product Context
  property_count: 110
  slug: tm-forum-tmf620-product-context
- class_count: 8
  name: Tm Forum Tmf621 Trouble Context
  property_count: 80
  slug: tm-forum-tmf621-trouble-context
- class_count: 22
  name: Tm Forum Tmf622 Product Context
  property_count: 237
  slug: tm-forum-tmf622-product-context
- class_count: 15
  name: Tm Forum Tmf629 Customer Context
  property_count: 119
  slug: tm-forum-tmf629-customer-context
- class_count: 14
  name: Tm Forum Tmf632 Party Context
  property_count: 119
  slug: tm-forum-tmf632-party-context
- class_count: 20
  name: Tm Forum Tmf637 Product Context
  property_count: 195
  slug: tm-forum-tmf637-product-context
layout: provider
modified: '2026-05-19'
name: TM Forum
nav: Providers
network: true
overview: 'TM Forum publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Agreement API, Agreement Specification API, Bill Format API, and 35 more. Tagged areas include Telecommunications, BSS, OSS, Open APIs, and Standards.


  The TM Forum catalog on APIs.io includes 7 JSON-LD contexts and 3 Spectral governance rulesets.


  TM Forum''s developer surface includes documentation, developer portal, engineering blog, and 32 more developer resources.'
plans:
- name: TM Forum Plans Pricing
  plan_count: 1
  slug: tm-forum-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: TM Forum Rate Limits
  slug: tm-forum-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TM Forum — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tm-forum-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: TM Forum API Rules
  rule_count: 50
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 8
  slug: tm-forum-rules
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: TM Forum API Rules
  rule_count: 38
  severity_counts:
    error: 9
    hint: 0
    info: 12
    warn: 17
  slug: tm-forum-spectral-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 20.4
      score: 6.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.28
  coverage:
    artifact_dirs: 34
    catalog_earned: 68.0
    catalog_earned_first_party: 0.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 4.3
    contract_governance: 31.8
    contract_quality: 64.0
    developer_ergonomics: 29.7
    discoverability: 62.5
    operational_transparency: 9.5
  previous_composite: 31.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 38
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tm-forum/tm-forum-2026-06-20T195425.png
security:
- kind: domain-security
  name: TM Forum Domain Security
  slug: tm-forum-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: tm-forum-customer-lifecycle
  slug: tm-forum-customer-lifecycle
  url: https://artifacts.apis.io/tm-forum/skills/tm-forum-customer-lifecycle.md
- name: tm-forum-events-subscription
  slug: tm-forum-events-subscription
  url: https://artifacts.apis.io/tm-forum/skills/tm-forum-events-subscription.md
- name: tm-forum-settlement-account-lifecycle
  slug: tm-forum-settlement-account-lifecycle
  url: https://artifacts.apis.io/tm-forum/skills/tm-forum-settlement-account-lifecycle.md
slug: tm-forum
tags:
- Telecommunications
- BSS
- OSS
- Open APIs
- Standards
- TM Forum
use_cases:
- description: Telcos replace monolithic BSS systems with modular TM Forum Open API implementations for agile service delivery.
  name: BSS Modernization
- description: CSPs integrate products from multiple vendors using TM Forum Open APIs as a common integration layer.
  name: Multi-Vendor Interoperability
- description: End-to-end product ordering across digital channels using TMF622 Product Ordering and TMF648 Quote Management.
  name: Omnichannel Order Management
- description: Unified customer profile and interaction management using TMF629 Customer and TMF632 Party Management APIs.
  name: Customer Experience Management
- description: Expose network resources as programmable services using TMF634 Resource Catalog and TMF641 Service Ordering.
  name: Network-as-a-Service (NaaS)
- description: Manage commercial partnerships using TMF651 Agreement and TMF632 Party APIs for ecosystem orchestration.
  name: Partner Ecosystem Integration
website: https://www.tmforum.org/
---
