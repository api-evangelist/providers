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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Billing Terms API from Tabs — 1 operation(s) for billing terms.
  name: Tabs Billing Terms API
  phrasing_intents:
  - id: IntegratorsApiBillingTermsController_getBillingTerms
    intent: List billing terms across all contracts
    question: What billing terms apply across all my contracts?
  - id: listBillingTerms
    intent: List billing terms
    question: What billing terms are available for a customer?
  - id: listContractBillingTerms
    intent: List a contract's billing terms
    question: What billing terms are on a given contract?
  - id: createContractBillingTerm
    intent: Add a billing term to a contract
    question: How do I add a new billing term to a contract?
  - id: updateContractBillingTerm
    intent: Update a billing term on a contract
    question: Can I change an existing billing term on a contract?
  - id: deleteContractBillingTerm
    intent: Remove a billing term from a contract
    question: How do I remove a billing term from a contract?
  phrasing_ops: 6
  slug: tabs-billing-terms-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Categories API from Tabs — 2 operation(s) for categories.
  name: Tabs Categories API
  phrasing_intents:
  - id: IntegratorsApiCategoriesController_getCategories
    intent: List external categories
    question: What external categories are available for my tabs?
  - id: IntegratorsApiCategoriesController_createCategory
    intent: Create an external category
    question: How do I add a new category to the external categories list?
  - id: IntegratorsApiCategoriesController_getCategoryById
    intent: Get an external category
    question: How do I look up one external category by ID?
  - id: IntegratorsApiCategoriesController_deleteCategory
    intent: Delete an external category
    question: How do I remove a category from external categories?
  phrasing_ops: 4
  slug: tabs-categories-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Classes (QBO only) API from Tabs — 1 operation(s) for classes (qbo only).
  name: Tabs Classes (QBO only) API
  phrasing_intents:
  - id: IntegratorsApiClassesController_getClasses
    intent: List QuickBooks classes
    question: What classes exist in QuickBooks that I can assign to obligations?
  phrasing_ops: 1
  slug: tabs-classes-qbo-only-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Commitments API from Tabs — 2 operation(s) for commitments.
  name: Tabs Commitments API
  phrasing_intents:
  - id: IntegratorsApiCommitmentsController_getAllCommitments
    intent: List usage commitments
    question: Which usage commitments have I created for a customer?
  - id: IntegratorsApiCommitmentsController_createUsageCommitments
    intent: Create usage commitments
    question: How do I commit a customer to a usage amount?
  - id: IntegratorsApiCommitmentsController_updateUsageCommitment
    intent: Update a usage commitment
    question: Can I change the end date of a usage commitment?
  phrasing_ops: 3
  slug: tabs-commitments-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Contracts API from Tabs — 17 operation(s) for contracts.
  name: Tabs Contracts API
  phrasing_intents:
  - id: IntegratorsApiContractsv3Controller_getContracts
    intent: List contracts
    question: Which contracts have been created for a customer?
  - id: IntegratorsApiContractsv3Controller_createContract
    intent: Create a contract
    question: How do I create a contract for a customer?
  - id: IntegratorsApiContractsv3Controller_getContractById
    intent: Get a contract
    question: What are the details of one contract?
  - id: IntegratorsApiContractsv3Controller_updateContract
    intent: Update a contract
    question: Can I rename an existing contract?
  - id: IntegratorsApiContractsv3Controller_uploadContractFile
    intent: Upload a file to a contract
    question: How do I attach a file to a contract?
  - id: IntegratorsApiContractsv3Controller_getContractFile
    intent: Download a contract's file
    question: How do I download the file attached to a contract?
  - id: IntegratorsApiContractsv3Controller_createObligation
    intent: Add a billing obligation to a contract
    question: How do I add a recurring billing obligation to a contract?
  - id: IntegratorsApiContractsv3Controller_getObligation
    intent: Get a contract obligation
    question: What is the status of one obligation on a contract I'm tracking?
  phrasing_ops: 24
  slug: tabs-contracts-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Credit Memos API from Tabs — 3 operation(s) for credit memos.
  name: Tabs Credit Memos API
  phrasing_intents:
  - id: IntegratorsApiCreditMemosController_getCreditMemo
    intent: Get a credit memo
    question: How do I look up one credit memo by its ID?
  - id: IntegratorsApiCreditMemosController_getCreditMemos
    intent: List credit memos
    question: Which credit memos have been issued to a customer?
  - id: IntegratorsApiCreditMemosController_createCreditMemo
    intent: Create a credit memo
    question: How do I issue a credit memo to a customer?
  - id: IntegratorsApiCreditMemosController_applyCreditMemo
    intent: Apply a credit memo to an invoice
    question: How do I apply a credit memo to an invoice?
  - id: listCreditMemos
    intent: List credit memos (legacy)
    question: Is there an older, simpler endpoint for listing credit memos?
  - id: createCreditMemo
    intent: Create a credit memo (legacy)
    question: Is there a legacy endpoint for creating credit memos?
  - id: getCreditMemo
    intent: Get a credit memo (legacy)
    question: Is there an older endpoint for fetching a credit memo by ID?
  - id: applyCreditMemo
    intent: Apply a credit memo to an invoice (legacy)
    question: Is there a legacy endpoint for applying a credit memo?
  phrasing_ops: 8
  slug: tabs-credit-memos-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Custom Fields API from Tabs — 1 operation(s) for custom fields.
  name: Tabs Custom Fields API
  phrasing_intents:
  - id: IntegratorsApiCustomFieldsController_getCustomFields
    intent: List custom fields (v3)
    question: What custom fields are defined in the v3 API?
  - id: listCustomFields
    intent: List custom fields (legacy)
    question: Which custom fields exist in the legacy endpoint?
  phrasing_ops: 2
  slug: tabs-custom-fields-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Customers API from Tabs — 21 operation(s) for customers.
  name: Tabs Customers API
  phrasing_intents:
  - id: IntegratorsApiCustomersController_getCustomerById
    intent: Get a customer
    question: How do I look up a customer by ID?
  - id: IntegratorsApiCustomersController_deleteCustomer
    intent: Delete a customer
    question: How do I delete a customer?
  - id: IntegratorsApiCustomersController_getCustomers
    intent: List customers
    question: Which customers do I have?
  - id: IntegratorsApiCustomersController_createCustomer
    intent: Create a customer
    question: How do I add a new customer?
  - id: IntegratorsApiCustomersController_createSubCustomer
    intent: Create a sub-customer
    question: How do I create a sub-customer under a parent?
  - id: IntegratorsApiCustomersController_getInvoice
    intent: Get a customer's invoice
    question: How do I fetch one invoice for a customer?
  - id: IntegratorsApiCustomersController_updateInvoiceExternalIds
    intent: Update an invoice's external IDs
    question: How do I link an invoice to an external system ID?
  - id: IntegratorsApiCustomersController_getInvoiceAsPdf
    intent: Download an invoice as PDF
    question: How do I download an invoice as a PDF?
  phrasing_ops: 24
  slug: tabs-customers-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Departments API from Tabs — 1 operation(s) for departments.
  name: Tabs Departments API
  phrasing_intents:
  - id: IntegratorsApiDepartmentsController_getDepartments
    intent: List departments synced from the ERP
    question: Which departments have been synced from our QuickBooks, NetSuite or Sage Intacct account?
  phrasing_ops: 1
  slug: tabs-departments-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Events API from Tabs — 8 operation(s) for events.
  name: Tabs Events API
  phrasing_intents:
  - id: IntegratorsApiEventsController_createEvents
    intent: Bulk create usage events (legacy)
    question: How do I load many usage events into the legacy events endpoint at once?
  - id: IntegratorsApiEventsController_deleteEventsBulk
    intent: Bulk delete events (legacy)
    question: How do I remove many usage events at once with the v3 bulk endpoint?
  - id: IntegratorsApiEventsController_createEvent
    intent: Create a usage event (legacy)
    question: How do I record a single usage event through the v3 events endpoint?
  - id: IntegratorsApiEventsController_getEvents
    intent: List usage events (legacy)
    question: How do I page through usage events with the v3 events list?
  - id: IntegratorsApiEventsController_deleteEvents
    intent: Delete a usage event (legacy)
    question: How do I delete a single usage event with the v3 events endpoint?
  - id: IntegratorsApiEventsController_getEventTypes
    intent: List usage event types
    question: What event types are available for usage events?
  - id: IntegratorsApiEventsController_createEventType
    intent: Create a usage event type
    question: How do I add a new event type for usage events?
  - id: IntegratorsApiEventsController_getEventTypeByEventTypeId
    intent: Get a usage event type
    question: How do I look up one event type by its ID?
  phrasing_ops: 13
  slug: tabs-events-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Tabs — 3 operation(s) for health.
  name: Tabs Health API
  phrasing_intents:
  - id: HealthController_live
    intent: Check the liveness probe
    question: Is the service up right now?
  - id: HealthController_check
    intent: Check the service health
    question: Is the service healthy and responding?
  - id: info
    intent: Get application information
    question: What is the application's name, version and description?
  phrasing_ops: 3
  slug: tabs-health-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Invoices API from Tabs — 1 operation(s) for invoices.
  name: Tabs Invoices API
  phrasing_intents:
  - id: IntegratorsApiInvoicesController_getInvoices
    intent: List invoices
    question: Which invoices have I sent to a customer?
  phrasing_ops: 1
  slug: tabs-invoices-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Items API from Tabs — 2 operation(s) for items.
  name: Tabs Items API
  phrasing_intents:
  - id: IntegratorsApiItemsController_getItems
    intent: List external items
    question: How do I list the items synced from my accounting system?
  - id: IntegratorsApiItemsController_getItemById
    intent: Get an external item
    question: How do I look up one item by its ID?
  phrasing_ops: 2
  slug: tabs-items-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Jobs API from Tabs — 1 operation(s) for jobs.
  name: Tabs Jobs API
  phrasing_intents:
  - id: IntegratorsApiJobsControllerV3_getJobStatusById
    intent: Get a job's status
    question: Has my job finished yet?
  phrasing_ops: 1
  slug: tabs-jobs-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Merchant API from Tabs — 2 operation(s) for merchant.
  name: Tabs Merchant API
  phrasing_intents:
  - id: IntegratorsApiMerchantsControllerV3_getMerchantInfo
    intent: Get the merchant's business info
    question: What are my merchant's business details?
  - id: IntegratorsApiMerchantsControllerV3_getBookCloseDate
    intent: Get the merchant's book close date
    question: When is the merchant's book close date?
  phrasing_ops: 2
  slug: tabs-merchant-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Obligations API from Tabs — 1 operation(s) for obligations.
  name: Tabs Obligations API
  phrasing_intents:
  - id: IntegratorsApiObligationsController_getObligations
    intent: List obligations
    question: Which obligations are owed by a customer?
  phrasing_ops: 1
  slug: tabs-obligations-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Payments API from Tabs — 1 operation(s) for payments.
  name: Tabs Payments API
  phrasing_intents:
  - id: IntegratorsApiPaymentsController_getPayments
    intent: List payments
    question: Which payments have been received on my account?
  phrasing_ops: 1
  slug: tabs-payments-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Performance Obligations API from Tabs — 2 operation(s) for performance obligations.
  name: Tabs Performance Obligations API
  phrasing_intents:
  - id: IntegratorsApiPerformanceObligationsController_searchPerformanceObligations
    intent: List performance obligations
    question: Which performance obligations exist across my contracts?
  - id: IntegratorsApiPerformanceObligationsController_upsertRecognizedRevenue
    intent: Record recognized revenue for an obligation
    question: How do I record revenue recognized against a performance obligation?
  - id: listContractPerformanceObligations
    intent: List a contract's performance obligations
    question: What performance obligations are attached to a contract?
  - id: bulkSavePerformanceObligations
    intent: Save performance obligations in bulk
    question: Can I save several performance obligations for a contract in one call?
  - id: listPerformanceObligations
    intent: List all performance obligations
    question: What performance obligations exist across the whole system?
  - id: updatePerformanceObligation
    intent: Update a performance obligation
    question: How do I change an existing performance obligation?
  phrasing_ops: 6
  slug: tabs-performance-obligations-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Products API from Tabs — 2 operation(s) for products.
  name: Tabs Products API
  phrasing_intents:
  - id: IntegratorsApiProductsController_getProduct
    intent: Get a product by ID
    question: How do I look up one product in the external catalog by its ID?
  - id: IntegratorsApiProductsController_updateProduct
    intent: Update a product
    question: Can I deactivate a product without deleting it?
  - id: IntegratorsApiProductsController_createProduct
    intent: Create a product
    question: How do I add a new product to the external catalog?
  - id: IntegratorsApiProductsController_listProducts
    intent: List products for a merchant
    question: Which products are active in my external catalog?
  phrasing_ops: 4
  slug: tabs-products-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Projects API from Tabs — 1 operation(s) for projects.
  name: Tabs Projects API
  phrasing_intents:
  - id: IntegratorsApiProjectsController_getProjects
    intent: List projects from the connected ERP
    question: Which projects are synced from our ERP?
  phrasing_ops: 1
  slug: tabs-projects-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Renewals API from Tabs — 1 operation(s) for renewals.
  name: Tabs Renewals API
  phrasing_intents:
  - id: IntegratorsApiRenewalsController_getRenewals
    intent: List contract renewals
    question: Which contracts are up for renewal next quarter?
  phrasing_ops: 1
  slug: tabs-renewals-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Reports API from Tabs — 2 operation(s) for reports.
  name: Tabs Reports API
  phrasing_intents:
  - id: IntegratorsApiReportsController_getReport
    intent: Get a cash forecasting report
    question: How much cash is due and paid per customer each month?
  - id: IntegratorsApiReportsController_getARR
    intent: Get an annual recurring revenue report
    question: What is my annual recurring revenue for a given month?
  phrasing_ops: 2
  slug: tabs-reports-api
- baseURL: https://integrators.prod.api.tabsplatform.com
  baseurl_source: declared
  description: The Revenue API from Tabs — 1 operation(s) for revenue.
  name: Tabs Revenue API
  phrasing_intents:
  - id: IntegratorsAPIRevenueV31Controller_getRevenues
    intent: List revenue
    question: How much revenue did I earn last month?
  phrasing_ops: 1
  slug: tabs-revenue-api
- description: REST API for the Tabs revenue automation platform that exposes the core data model of customers, contracts, items, revenue categories, obligations, invoices, payments, and usage events. The API lets f
  name: Tabs Platform API
  slug: tabs-platform-api
- baseURL: https://api.tabsplatform.com
  baseurl_source: contract
  description: The System API from Tabs — 1 operation(s) for system.
  name: Tabs System API
  phrasing_intents:
  - id: getVersion
    intent: Get the API version
    question: Which version of the Tabs API am I calling?
  phrasing_ops: 1
  slug: tabs-system-api
- baseURL: https://api.tabsplatform.com
  baseurl_source: contract
  description: The Event Types API from Tabs — 2 operation(s) for event types.
  name: Tabs Event Types API
  phrasing_intents:
  - id: listEventTypes
    intent: List usage event types
    question: What usage event types are defined for my account?
  - id: createEventType
    intent: Create an event type
    question: How do I define a new usage event type?
  - id: getEventType
    intent: Get an event type
    question: What are the details of one event type?
  - id: deleteEventType
    intent: Delete an event type
    question: How do I remove an event type?
  phrasing_ops: 4
  slug: tabs-event-types-api
- baseURL: https://api.tabsplatform.com
  baseurl_source: contract
  description: The Usage Events API from Tabs — 2 operation(s) for usage events.
  name: Tabs Usage Events API
  phrasing_intents:
  - id: listUsageEvents
    intent: List usage events
    question: What usage events have been recorded for my account?
  - id: createUsageEvent
    intent: Record a usage event
    question: How do I record a customer's usage of a product?
  - id: deleteUsageEvent
    intent: Delete a usage event
    question: Can I delete a usage event I recorded by mistake?
  phrasing_ops: 3
  slug: tabs-usage-events-api
artifact_total: 63
collections:
- collection_type: open
  name: Tabs External Billing Terms API
  slug: open-tabs-billing-terms-api
- collection_type: open
  name: Tabs External Billing Terms Categories API
  slug: open-tabs-categories-api
- collection_type: open
  name: Tabs External Billing Terms Classes (QBO only) API
  slug: open-tabs-classes-qbo-only-api
- collection_type: open
  name: Tabs External Billing Terms Commitments API
  slug: open-tabs-commitments-api
- collection_type: open
  name: Tabs External Billing Terms Contracts API
  slug: open-tabs-contracts-api
- collection_type: open
  name: Tabs External Billing Terms Credit Memos API
  slug: open-tabs-credit-memos-api
- collection_type: open
  name: Tabs External Billing Terms Custom Fields API
  slug: open-tabs-custom-fields-api
- collection_type: open
  name: Tabs External Billing Terms Customers API
  slug: open-tabs-customers-api
- collection_type: open
  name: Tabs External Billing Terms Departments API
  slug: open-tabs-departments-api
- collection_type: open
  name: Tabs External Billing Terms Events API
  slug: open-tabs-events-api
- collection_type: open
  name: Tabs External Billing Terms Health API
  slug: open-tabs-health-api
- collection_type: open
  name: Tabs External Billing Terms Invoices API
  slug: open-tabs-invoices-api
- collection_type: open
  name: Tabs External Billing Terms Items API
  slug: open-tabs-items-api
- collection_type: open
  name: Tabs External Billing Terms Jobs API
  slug: open-tabs-jobs-api
- collection_type: open
  name: Tabs External Billing Terms Merchant API
  slug: open-tabs-merchant-api
- collection_type: open
  name: Tabs External Billing Terms Obligations API
  slug: open-tabs-obligations-api
- collection_type: open
  name: Tabs External Billing Terms Payments API
  slug: open-tabs-payments-api
- collection_type: open
  name: Tabs External Billing Terms Performance Obligations API
  slug: open-tabs-performance-obligations-api
- collection_type: open
  name: Tabs External Billing Terms Products API
  slug: open-tabs-products-api
- collection_type: open
  name: Tabs External Billing Terms Projects API
  slug: open-tabs-projects-api
- collection_type: open
  name: Tabs External Billing Terms Renewals API
  slug: open-tabs-renewals-api
- collection_type: open
  name: Tabs External Billing Terms Reports API
  slug: open-tabs-reports-api
- collection_type: open
  name: Tabs External Billing Terms Revenue API
  slug: open-tabs-revenue-api
common:
- group: commercial
  href: https://artifacts.apis.io/tabs/plans/tabs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tabs-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/tabs/overlays/tabs-external-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tabs-external-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.tabs.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tabsplatform.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tabsplatform.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tabsplatform.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tabsplatform.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/tabs/authentication/tabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tabs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tabs/security/tabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tabs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tabs/security/tabs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tabs-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tabs.com/
- group: agent
  href: https://artifacts.apis.io/tabs/mcp/tabs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tabs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tabs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tabs/llms/tabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tabs-llms.txt
- group: agent
  href: https://artifacts.apis.io/tabs/well-known/tabs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tabs-well-known.yml
- group: design
  href: https://artifacts.apis.io/tabs/conventions/tabs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tabs-conventions.yml
- group: design
  href: https://artifacts.apis.io/tabs/conventions/tabs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tabs-conventions.yml
- group: design
  href: https://artifacts.apis.io/tabs/errors/tabs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tabs-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/tabs/rate-limits/tabs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tabs-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/tabs/lifecycle/tabs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tabs-lifecycle.yml
- group: operate
  title: ''
  type: SLA
  url: https://docs.tabsplatform.com/docs/slas-and-uptime
- group: operate
  href: https://artifacts.apis.io/tabs/changelog/tabs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tabs-changelog.yml
- group: design
  href: https://artifacts.apis.io/tabs/conformance/tabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tabs-conformance.yml
- group: design
  href: https://artifacts.apis.io/tabs/data-model/tabs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tabs-data-model.yml
- group: build
  href: https://artifacts.apis.io/tabs/packages/tabs-packages.yml
  title: ''
  type: Packages
  url: packages/tabs-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.tabs.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tabs.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tabs-Platform
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/teamtabs
- group: other
  title: ''
  type: X
  url: https://x.com/get_tabs
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@TabsPlatform
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tabs.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.tabsplatform.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tabs.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tabs.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/tabs/terms/tabs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tabs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tabs/privacy/tabs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tabs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tabs/compliance/tabs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tabs-compliance.yml
- group: other
  href: https://artifacts.apis.io/tabs/eligibility/tabs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tabs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tabs/data-license/tabs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tabs-data-license.yml
created: '2026-07-17'
description: Tabs is an AI-native revenue automation platform for B2B companies that streamlines the entire contract-to-cash lifecycle — contract ingestion, billing generation, invoicing, collections, cash application, ASC 606 revenue recognition, and reporting. Its Universal (External) API v3 exposes the underlying revenue data model of customers, contracts, obligations, billing terms, performance obligations, invoices, payments, credit memos, products, commitments, and renewals, while a dedicated Usage API (Beta) ingests high-throughput usage events with strong idempotency. Tabs also operates an official read-only MCP server over its "Commercial Graph" so AI agents can query live billing, revenue, and contract data. Backed by Lightspeed Venture Partners and General Catalyst ($91M+ raised through its 2025 Series B), Tabs integrates with QuickBooks, NetSuite, Sage Intacct, Salesforce, HubSpot, Stripe, Plaid, Anrok, and Avalara.
finops:
- has_sources: true
  method: derived
  name: Tabs Finops
  primary_unit: subscription
  service_category: ''
  slug: tabs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tabs.png
layout: provider
mcp_servers:
- description: Tabs operates an official remote MCP server (announced 2026-04-22) exposing its "Commercial Graph" — customers, contracts, invoices, payments, credit memos, revenue, commitments, renewals, and reports
  name: Tabs MCP Server
  slug: tabs
modified: '2026-07-21'
name: Tabs
nav: Providers
network: true
overview: 'Tabs publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Billing Terms API, Categories API, Classes (QBO only) API, and 24 more. Tagged areas include Billing, Revenue Automation, Accounts Receivable, Revenue Recognition, and Usage-Based Billing.


  The Tabs catalog on APIs.io includes 1 Spectral governance ruleset.


  Tabs'' developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, engineering blog, and 33 more developer resources.'
plans:
- name: Tabs Plans Pricing
  plan_count: 4
  slug: tabs-plans-pricing
- name: Tabs Price Estimates
  plan_count: 0
  slug: tabs-price-estimates
random_paper: 26
rate_limits:
- limit_count: 1
  name: Tabs Rate Limits
  slug: tabs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Tabs API Rules
  rule_count: 52
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 9
  slug: tabs-rules
score:
  band: strong
  composite: 62.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 57.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.56
  coverage:
    artifact_dirs: 35
    catalog_earned: 59.5
    catalog_earned_first_party: 20.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 18.2
    contract_quality: 51.7
    developer_ergonomics: 57.6
    discoverability: 66.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.6
  provenance:
    conformance: derived
    contracts:
      callable: 88.5
      derived: 2
      marker_coverage: 88.5
      total: 26
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/tabs/tabs-2026-08-17T082234.png
security:
- kind: authentication
  name: Tabs Authentication
  slug: tabs-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Tabs Domain Security
  slug: tabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tabs Trust Center
  slug: tabs-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: Ingest usage events into Tabs idempotently
  slug: tabs-ingest-usage-events
  url: https://artifacts.apis.io/tabs/skills/tabs-ingest-usage-events.md
- name: Work an invoice from issue to cash in Tabs
  slug: tabs-invoice-to-cash
  url: https://artifacts.apis.io/tabs/skills/tabs-invoice-to-cash.md
- name: Onboard a customer and stand up their contract in Tabs
  slug: tabs-onboard-customer-and-contract
  url: https://artifacts.apis.io/tabs/skills/tabs-onboard-customer-and-contract.md
- name: Pull revenue recognition and reporting data from Tabs
  slug: tabs-revenue-reporting
  url: https://artifacts.apis.io/tabs/skills/tabs-revenue-reporting.md
slug: tabs
tags:
- Billing
- Revenue Automation
- Accounts Receivable
- Revenue Recognition
- Usage-Based Billing
- Invoicing
- Collection
- Fintech
- Software-as-a-Service
- ASC 606
- B2B Payments
- Subscription
- Contracts
- Finance
website: https://www.tabs.com/
---
