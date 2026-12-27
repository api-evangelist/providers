---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Coupa Agentic Access
  operation_count: 27
  slug: coupa-agentic-access
  summary_line: 27 operations · 19 acting
api_count: 1
apis:
- description: API designed for enterprise integrations with ERP systems and other third-party applications.
  name: Coupa Integration API
  slug: coupa-integration-api
- description: API for supplier-specific operations including supplier information management, catalogs, and supplier collaboration.
  name: Coupa Supplier API
  slug: coupa-supplier-api
- description: API for accessing Coupa's analytics and reporting data for business intelligence and custom reporting needs.
  name: Coupa Analytics API
  slug: coupa-analytics-api
- description: The Coupa Contingent Workforce (CCW) REST API enables customers and partners to build applications and integrate with CCW for managing contingent workforce operations including candidate lookup, worke
  name: Coupa CCW API
  slug: coupa-ccw-api
- description: The Coupa Sourcing Optimization (CSO) API is a RESTful web service for importing and exporting fact sheet data, enabling integration between CSO and third-party systems for sourcing optimization workf
  name: Coupa CSO API
  slug: coupa-cso-api
- baseURL: https://instance.ctm.coupahost.com/api
  baseurl_source: declared
  description: REST API for retrieving and updating Coupa Treasury Management data such as cash flows, account balances and statements, GL entries, reconciliation, financial instruments (FX, money market, loans, gua
  name: Coupa Treasury API
  phrasing_intents:
  - id: getAccountBalances
    intent: Get bank account balances
    question: What is the balance of a particular bank account?
  - id: getAccountStatementsByCreationDate
    intent: List bank account statements
    question: Which bank statements were created on a given date?
  - id: getOriginalAccountStatementsByCreationDate
    intent: List original bank statements
    question: Where can I get the original bank statements for a date?
  - id: getOrginialBankFilesByCreationDateAndType
    intent: List original bank files
    question: What original bank files were created on a certain date?
  - id: postCreateCashFlow
    intent: Record a realized cash flow
    question: How do I record a cash flow that has already happened?
  - id: getRealizedCashFlowsByDateAndAccount
    intent: Get realized cash flows
    question: What cash flows were realized on a given value date?
  - id: deleteCashFlow
    intent: Delete a realized cash flow
    question: How do I remove a cash flow I recorded by mistake?
  - id: putUpdateRealizedCashFlows
    intent: Update a realized cash flow
    question: Can I correct a cash flow I already recorded?
  phrasing_ops: 57
  slug: coupa-treasury-api
- description: The Open Buy API provides a faster, standard, and secure interface for searching and purchasing items in real-time. It follows common eCommerce API patterns and supports authentication, search, detail
  name: Coupa Open Buy API
  slug: coupa-open-buy-api
- description: API for managing Coupa Pay invoice payments and expense payments, including retrieval, export tracking, and payment status management. Accessed through the Coupa Pay payments endpoint.
  name: Coupa Payments API
  slug: coupa-payments-api
- description: The Coupa Procurement API provides RESTful endpoints for managing the full procure-to-order lifecycle including requisitions, purchase orders, contracts, and sourcing (quote requests). It enables prog
  name: Coupa Procurement API
  slug: coupa-procurement-api
- description: The Coupa Invoicing API provides RESTful endpoints for creating, updating, and querying invoices associated with purchase orders. It supports the full invoice lifecycle including invoice lines, charge
  name: Coupa Invoicing API
  slug: coupa-invoicing-api
- description: The Coupa Expenses API provides RESTful endpoints for managing expense reports, expense lines, expense categories, and related data. It supports creation, querying, and updating of expense transaction
  name: Coupa Expenses API
  slug: coupa-expenses-api
- description: The Coupa Inventory and Receipts API provides RESTful endpoints for managing receiving transactions, inventory adjustments, inventory consumptions, pick lists, fulfillment reservations, warehouse oper
  name: Coupa Inventory and Receipts API
  slug: coupa-inventory-and-receipts-api
- baseURL: https://instance.coupahost.com/api
  baseurl_source: declared
  description: Create, retrieve, update, and manage invoices. Invoices represent billing documents from suppliers for goods or services delivered.
  name: Coupa Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices
    question: Which invoices are still pending approval?
  - id: createInvoice
    intent: Create an invoice
    question: How do I record a new invoice from a supplier?
  - id: getInvoice
    intent: Get an invoice
    question: What are the details of a specific invoice?
  - id: updateInvoice
    intent: Update an invoice
    question: Can I change the payment term on an existing invoice?
  - id: submitInvoice
    intent: Submit a draft invoice for approval
    question: How do I send a draft invoice into the approval workflow?
  - id: abandonInvoice
    intent: Abandon an invoice
    question: Can I remove an invoice from processing without voiding it?
  - id: voidInvoice
    intent: Void an approved or pending invoice
    question: How do I cancel an invoice that is already approved?
  - id: disputeInvoice
    intent: Dispute an invoice
    question: How do I dispute an invoice with the supplier?
  phrasing_ops: 8
  slug: coupa-invoices-api
- baseURL: https://instance.coupahost.com/api
  baseurl_source: declared
  description: Create, retrieve, update, and manage purchase orders. Purchase orders represent commitments to buy goods or services from suppliers.
  name: Coupa Purchase Orders API
  phrasing_intents:
  - id: listPurchaseOrders
    intent: List purchase orders
    question: Which purchase orders have I created in Coupa?
  - id: createPurchaseOrder
    intent: Create an external purchase order
    question: How do I create a new purchase order for a supplier?
  - id: getPurchaseOrder
    intent: Get a purchase order
    question: How do I view one purchase order by its internal ID?
  - id: updatePurchaseOrder
    intent: Update a purchase order
    question: Can I change the shipping address on an existing purchase order?
  - id: cancelPurchaseOrder
    intent: Cancel a purchase order
    question: How do I cancel a purchase order I no longer need?
  - id: closePurchaseOrder
    intent: Close a purchase order
    question: How do I close a purchase order that is no longer active?
  - id: issuePurchaseOrder
    intent: Issue a purchase order to the supplier
    question: How do I send a purchase order to my supplier?
  - id: reopenPurchaseOrder
    intent: Reopen a closed purchase order
    question: How do I reopen a purchase order I closed by mistake?
  phrasing_ops: 8
  slug: coupa-purchase-orders-api
- baseURL: https://instance.coupahost.com/api
  baseurl_source: declared
  description: Create, retrieve, update, and manage requisitions. Requisitions are internal requests to purchase goods or services that go through approval workflows before becoming purchase orders.
  name: Coupa Requisitions API
  phrasing_intents:
  - id: listRequisitions
    intent: List requisitions
    question: Which requisitions are still in draft or pending approval?
  - id: createRequisition
    intent: Create a requisition
    question: How do I create a requisition with line items?
  - id: getRequisition
    intent: Get a requisition
    question: What lines and totals are on a specific requisition?
  - id: updateRequisition
    intent: Update a requisition
    question: Can I change the need-by date on an existing requisition?
  - id: deleteRequisition
    intent: Delete a requisition
    question: Can I delete a requisition that hasn't been approved yet?
  - id: submitRequisitionForApproval
    intent: Submit a requisition for approval
    question: How do I send a requisition to my buyer for approval?
  - id: updateAndSubmitRequisition
    intent: Update a requisition and submit it for approval
    question: Can I change a requisition's lines and submit it for approval in one call?
  phrasing_ops: 7
  slug: coupa-requisitions-api
- baseURL: https://instance.coupahost.com/api
  baseurl_source: declared
  description: Create, retrieve, update, and manage supplier records. Suppliers represent vendor organizations that provide goods or services.
  name: Coupa Suppliers API
  phrasing_intents:
  - id: listSuppliers
    intent: List suppliers
    question: Which suppliers have we worked with in the last quarter?
  - id: createSupplier
    intent: Create a supplier
    question: How do I add a new supplier to Coupa?
  - id: getSupplier
    intent: Get a supplier
    question: What details are stored for one supplier?
  - id: updateSupplier
    intent: Update a supplier
    question: Can I change a supplier's payment method?
  phrasing_ops: 4
  slug: coupa-suppliers-api
artifact_total: 63
collections:
- collection_type: open
  name: Coupa Core API
  slug: open-coupa-core-api
- collection_type: open
  name: Coupa Core Invoices API
  slug: open-coupa-invoices-api
- collection_type: open
  name: Coupa Core Invoices Purchase Orders API
  slug: open-coupa-purchase-orders-api
- collection_type: open
  name: Coupa Core Invoices Requisitions API
  slug: open-coupa-requisitions-api
- collection_type: open
  name: Coupa Core Invoices Suppliers API
  slug: open-coupa-suppliers-api
common:
- group: other
  href: https://artifacts.apis.io/coupa/overlays/coupa-invoices-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coupa-invoices-api-phrasing-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/coupa/rate-limits/coupa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coupa-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/coupa/rules/coupa-rules.yml
  title: ''
  type: Spectral
  url: rules/coupa-rules.yml
- group: design
  href: https://artifacts.apis.io/coupa/rules/coupa-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/coupa-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/coupa/rules/coupa-core-api-rules.yml
  title: ''
  type: Spectral
  url: rules/coupa-core-api-rules.yml
- group: agent
  href: https://artifacts.apis.io/coupa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coupa/data-model/coupa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coupa-data-model.yml
- group: auth
  href: https://artifacts.apis.io/coupa/security/coupa-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/coupa-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/coupa/errors/coupa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coupa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coupa/conformance/coupa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coupa-conformance.yml
- group: other
  href: https://artifacts.apis.io/coupa/hosts/coupa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coupa-hosts.yml
- group: build
  href: https://artifacts.apis.io/coupa/integrations/coupa-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coupa-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coupa/vendors/coupa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coupa-vendors.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/coupa/overview
- group: commercial
  href: https://artifacts.apis.io/coupa/plans/coupa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coupa-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/coupa/finops/coupa-finops.yml
  title: ''
  type: FinOps
  url: finops/coupa-finops.yml
- group: company
  title: ''
  type: Website
  url: https://coupa.com/
- group: other
  href: https://artifacts.apis.io/coupa/capabilities/coupa-capability-edges.yml
  title: Coupa Business Capability Map
  type: CapabilityMap
  url: capabilities/coupa-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coupa/agentic-access/coupa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coupa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coupa/security/coupa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coupa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coupa/security/coupa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coupa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/coupa/authentication/coupa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coupa-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coupa/scopes/coupa-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coupa-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coupa
- group: start
  title: ''
  type: DeveloperPortal
  url: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation
- group: auth
  title: ''
  type: Authentication
  url: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/coupa-core-api/authentication
- group: docs
  title: ''
  type: OAuth2TransitionGuide
  url: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/oauth-2.0-and-oidc/oauth-2.0-transition-guide
- group: other
  title: ''
  type: OpenIDConnect
  url: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/oauth-2.0-and-oidc/openid-connect-clients
- group: start
  title: ''
  type: GettingStarted
  url: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/get-started-with-the-api
- group: operate
  title: ''
  type: RateLimits
  url: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/api-rate-limits
- group: design
  title: ''
  type: ErrorCodes
  url: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/get-started-with-the-api/exception-handling-and-error-codes
- group: other
  title: ''
  type: APIResources
  url: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources
- group: other
  title: ''
  type: TransactionalResources
  url: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/transactional-resources
- group: docs
  title: ''
  type: ReferenceDataResources
  url: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/reference-data-resources
- group: other
  title: ''
  type: IPAddresses
  url: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/coupa-core-application-ip-addresses
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://compass.coupa.com/en-us/products/release-notes
- group: build
  title: ''
  type: IntegrationKnowledgeBase
  url: https://compass.coupa.com/en-us/products/total-spend-management-platform/integration-playbooks-and-resources/integration-knowledge-articles
- group: operate
  title: ''
  type: StatusPage
  url: https://trust.coupa.com/
- group: auth
  title: ''
  type: Trust
  url: https://compass.coupa.com/en-us/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coupa.com/company/trust/agreements
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coupa.com/company/trust/privacy
- group: operate
  title: ''
  type: Support
  url: https://compass.coupa.com/en-us/support
- group: operate
  title: ''
  type: Community
  url: https://compass.coupa.com/en-us/community
- group: company
  title: ''
  type: Blog
  url: https://www.coupa.com/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coupa-software
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Coupa
- group: auth
  title: ''
  type: OAuth2AndOIDC
  url: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/oauth-2.0-and-oidc
- group: start
  title: ''
  type: OAuth2GettingStarted
  url: https://compass.coupa.com/en-us/products/total-spend-management-platform/integration-playbooks-and-resources/integration-knowledge-articles/oauth-2.0-getting-started-with-coupa-api
- group: other
  title: ''
  type: SharedResources
  url: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/shared-resources
- group: other
  title: ''
  type: APIReturnFormats
  url: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/get-started-with-the-api/api-return-formats
- group: other
  title: ''
  type: XMLvsJSON
  url: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/get-started-with-the-api/differences-between-xml-and-json-in-coupa
- group: build
  title: ''
  type: SampleRequestsResponses
  url: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/get-started-with-the-api/sample-requestsresponses-xml-vs-json
- group: other
  title: ''
  type: SpecialActions
  url: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/get-started-with-the-api/special-actions-and-api-notes
- group: other
  title: ''
  type: FlatFileCSV
  url: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/coupa-core-flat-files-(csv)
- group: other
  title: ''
  type: FlatFileImport
  url: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/coupa-core-flat-files-(csv)/flat-file-(csv)-import
- group: other
  title: ''
  type: FlatFileExport
  url: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/coupa-core-flat-files-(csv)/flat-file-(csv)-export
- group: build
  title: ''
  type: IntegrationPlaybooks
  url: https://compass.coupa.com/en-us/products/total-spend-management-platform/integration-playbooks-and-resources/other-integration-playbooks
- group: build
  title: ''
  type: RESTAPIIntegration
  url: https://compass.coupa.com/en-us/products/total-spend-management-platform/integration-playbooks-and-resources/other-integration-playbooks/erp-integration-adapters/build-your-integration/integration-methods/coupa-rest-api-integration
- group: build
  title: ''
  type: Integrations
  url: https://compass.coupa.com/integrations
- group: other
  href: https://artifacts.apis.io/coupa/compliance/coupa-compliance.yml
  title: ''
  type: Attestations
  url: compliance/coupa-compliance.yml
created: '2024-01-01'
description: Coupa is a leading Business Spend Management (BSM) platform that provides cloud-based solutions for procurement, invoicing, expenses, payments, sourcing, contracts, and supply chain design & planning. It helps enterprises automate and control their spend, offering tools for purchasing, invoicing, expense management, supplier management, and analytics, all delivered via a secure, scalable SaaS platform that integrates with ERP, finance, and HR systems to improve visibility, compliance, and cost savings across the organization.
finops:
- has_sources: true
  method: generated
  name: Coupa Finops
  primary_unit: ''
  service_category: Business Spend Management
  slug: coupa-finops
  template: false
image: https://www.coupa.com/wp-content/themes/coupa/images/coupa-logo.svg
json_schemas:
- name: AddressReference
  property_count: 8
  slug: coupa-addressreference
- name: ApprovalReference
  property_count: 2
  slug: coupa-approvalreference
- name: CurrencyReference
  property_count: 2
  slug: coupa-currencyreference
- name: DepartmentReference
  property_count: 2
  slug: coupa-departmentreference
- name: Error
  property_count: 1
  slug: coupa-error
- name: Coupa Invoice
  property_count: 85
  slug: coupa-invoice
- name: InvoiceCreate
  property_count: 22
  slug: coupa-invoicecreate
- name: InvoiceLine
  property_count: 16
  slug: coupa-invoiceline
- name: InvoiceUpdate
  property_count: 11
  slug: coupa-invoiceupdate
- name: OrderLine
  property_count: 17
  slug: coupa-orderline
- name: PaymentTermReference
  property_count: 2
  slug: coupa-paymenttermreference
- name: Coupa Purchase Order
  property_count: 42
  slug: coupa-purchase-order
- name: PurchaseOrder
  property_count: 39
  slug: coupa-purchaseorder
- name: PurchaseOrderCreate
  property_count: 14
  slug: coupa-purchaseordercreate
- name: PurchaseOrderUpdate
  property_count: 12
  slug: coupa-purchaseorderupdate
- name: Requisition
  property_count: 34
  slug: coupa-requisition
- name: RequisitionCreate
  property_count: 14
  slug: coupa-requisitioncreate
- name: RequisitionLine
  property_count: 17
  slug: coupa-requisitionline
- name: RequisitionUpdate
  property_count: 12
  slug: coupa-requisitionupdate
- name: ShippingTermReference
  property_count: 2
  slug: coupa-shippingtermreference
- name: Supplier
  property_count: 56
  slug: coupa-supplier
- name: SupplierCreate
  property_count: 23
  slug: coupa-suppliercreate
- name: SupplierReference
  property_count: 3
  slug: coupa-supplierreference
- name: SupplierUpdate
  property_count: 24
  slug: coupa-supplierupdate
- name: UserReference
  property_count: 3
  slug: coupa-userreference
json_structures:
- name: Coupa Structure
  property_count: 0
  slug: coupa-structure
jsonld:
- class_count: 0
  name: Coupa Context
  property_count: 13
  slug: coupa-context
layout: provider
modified: '2026-05-19'
name: Coupa
nav: Providers
network: true
overview: 'Coupa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Treasury API, Invoices API, Purchase Orders API, and 13 more. Tagged areas include BSM, Business Spend Management, Cloud Platform, Enterprise, and Financial Management.


  The Coupa catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Coupa''s developer surface includes authentication, getting-started guide, release notes, support, engineering blog, and 55 more developer resources.'
plans:
- name: Coupa Plans Pricing
  plan_count: 1
  slug: coupa-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Coupa Rate Limits
  slug: coupa-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Coupa — core api rules
  rule_count: 13
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 6
  slug: coupa-core-api-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Coupa — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: coupa-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Coupa API Rules
  rule_count: 69
  severity_counts:
    error: 57
    hint: 0
    info: 4
    warn: 8
  slug: coupa-rules
scopes:
- name: Coupa Scopes
  scope_count: 8
  slug: coupa-scopes
  summary_line: 8 scopes · clientCredentials
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.2
  coverage:
    artifact_dirs: 37
    catalog_earned: 67.5
    catalog_earned_first_party: 5.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 33.3
    contract_quality: 68.2
    developer_ergonomics: 62.2
    discoverability: 66.1
    operational_transparency: 52.4
  previous_composite: 57.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coupa/coupa-2026-06-20T175107.png
security:
- kind: authentication
  name: Coupa Authentication
  slug: coupa-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Coupa Domain Security
  slug: coupa-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Coupa Vulnerability Disclosure
  slug: coupa-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: coupa-create-and-issue-purchase-order
  slug: coupa-create-and-issue-purchase-order
  url: https://artifacts.apis.io/coupa/skills/coupa-create-and-issue-purchase-order.md
- name: coupa-create-and-submit-invoice
  slug: coupa-create-and-submit-invoice
  url: https://artifacts.apis.io/coupa/skills/coupa-create-and-submit-invoice.md
- name: coupa-create-and-submit-requisition
  slug: coupa-create-and-submit-requisition
  url: https://artifacts.apis.io/coupa/skills/coupa-create-and-submit-requisition.md
- name: coupa-supplier-management
  slug: coupa-supplier-management
  url: https://artifacts.apis.io/coupa/skills/coupa-supplier-management.md
slug: coupa
tags:
- BSM
- Business Spend Management
- Cloud Platform
- Enterprise
- Financial Management
- Invoicing
- Procurement
- Supply Chain
website: https://coupa.com/
---
