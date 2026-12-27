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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Workday Finance Agentic Access
  operation_count: 16
  slug: workday-finance-agentic-access
  summary_line: 16 operations · 3 acting
api_count: 2
apis:
- description: SOAP API for managing revenue recognition, contracts, and billing processes. Supports revenue accounting workflows and contract analysis within Workday Financial Management.
  name: Workday Revenue Management API
  slug: workday-revenue-management-api
- description: SOAP API for expense management, including expense reports, approval workflows, and reimbursements. Part of Workday Spend Management for tracking and controlling employee and organizational expenses.
  name: Workday Expenses API
  slug: workday-expenses-api
- description: SOAP API for managing cash positions, bank transactions, and treasury operations. Supports cash flow forecasting, bank account management, and financial reconciliation processes.
  name: Workday Cash Management API
  slug: workday-cash-management-api
- description: SOAP API for budget planning, tracking, and analysis. Enables programmatic management of budgets, budget amendments, and budget structure data within Workday Financial Management.
  name: Workday Budgets API
  slug: workday-budgets-api
- description: SOAP API for project management, tracking project costs, billing, and resource allocation. Supports project-based accounting, cost capture, and resource planning workflows.
  name: Workday Projects API
  slug: workday-projects-api
- description: SOAP API for settlement management and payment services. Supports payment processing, bank routing, settlement runs, direct debit mandates, payment acknowledgements, cash balance checks, and escheatme
  name: Workday Settlement Services API
  slug: workday-settlement-services-api
- description: SOAP API exposing Workday Financials Inventory data. Supports goods delivery, stock tracking, inventory adjustments, cycle counting, par management, directed picks, put-away operations, recalls, and r
  name: Workday Inventory API
  slug: workday-inventory-api
- description: SOAP API for Professional Services Automation integrations. Exposes Workday Financials data for managing client-facing projects, services billing, resource staffing, and expense reporting within profe
  name: Workday Professional Services Automation API
  slug: workday-professional-services-automation-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: General ledger accounts and account structures
  name: Workday Finance Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List general ledger accounts
    question: What general ledger accounts exist in my tenant?
  - id: getAccount
    intent: Get a general ledger account
    question: What are the details of a specific general ledger account?
  phrasing_ops: 2
  slug: workday-finance-accounts-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: Cost center management and reporting
  name: Workday Finance Cost Centers API
  phrasing_intents:
  - id: listCostCenters
    intent: List cost centers
    question: Which cost centers exist in my tenant?
  phrasing_ops: 1
  slug: workday-finance-cost-centers-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: Fiscal period and year management
  name: Workday Finance Financial Periods API
  phrasing_intents:
  - id: listFinancialPeriods
    intent: List fiscal periods and their open status
    question: Which fiscal periods are open for posting this year?
  phrasing_ops: 1
  slug: workday-finance-financial-periods-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: Journal entry creation and retrieval
  name: Workday Finance Journal Entries API
  phrasing_intents:
  - id: listJournalEntries
    intent: List journal entries
    question: Can I pull all journal entries posted in a given accounting period?
  - id: createJournalEntry
    intent: Post a journal entry to the general ledger
    question: How do I post a journal entry to the general ledger?
  - id: getJournalEntry
    intent: Get a journal entry
    question: What accounts and amounts are in a specific journal entry?
  phrasing_ops: 3
  slug: workday-finance-journal-entries-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: Purchase order creation and management
  name: Workday Finance Purchase Orders API
  phrasing_intents:
  - id: listPurchaseOrders
    intent: List purchase orders
    question: Which purchase orders have I created?
  - id: createPurchaseOrder
    intent: Create a purchase order
    question: How do I create a purchase order for a supplier?
  - id: getPurchaseOrder
    intent: Get a purchase order
    question: What are the details of a specific purchase order?
  phrasing_ops: 3
  slug: workday-finance-purchase-orders-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: Purchase requisition management
  name: Workday Finance Requisitions API
  phrasing_intents:
  - id: listRequisitions
    intent: List purchase requisitions
    question: Which purchase requisitions have I created?
  phrasing_ops: 1
  slug: workday-finance-requisitions-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: Supplier invoice processing
  name: Workday Finance Supplier Invoices API
  phrasing_intents:
  - id: listSupplierInvoices
    intent: List supplier invoices
    question: Which supplier invoices have I received?
  - id: createSupplierInvoice
    intent: Create a supplier invoice
    question: How do I record a supplier invoice in Workday?
  phrasing_ops: 2
  slug: workday-finance-supplier-invoices-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: Supplier account management
  name: Workday Finance Suppliers API
  phrasing_intents:
  - id: listSuppliers
    intent: List supplier accounts
    question: Which supplier accounts exist in my procurement tenant?
  - id: getSupplier
    intent: Get a supplier account
    question: What details are on file for one supplier account?
  phrasing_ops: 2
  slug: workday-finance-suppliers-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: Worktag dimension management
  name: Workday Finance Worktags API
  phrasing_intents:
  - id: listWorktags
    intent: List worktag dimension values
    question: What worktag values can I use for financial tagging?
  phrasing_ops: 1
  slug: workday-finance-worktags-api
arazzos:
- description: Find an open financial period, then list and inspect its journal entries.
  name: Workday Finance Audit Open Period Journals
  slug: workday-finance-audit-open-period-journals-workflow
- description: Resolve a supplier, confirm it is active, then raise a purchase order against it.
  name: Workday Finance Onboard Supplier and Raise Purchase Order
  slug: workday-finance-onboard-supplier-purchase-order-workflow
- description: Confirm a supplier, list its outstanding invoices, then trace one back to its purchase order.
  name: Workday Finance Reconcile Supplier Invoices
  slug: workday-finance-reconcile-supplier-invoices-workflow
- description: Confirm the target period is open, post a journal entry, then read it back.
  name: Workday Finance Record Balanced Journal Entry
  slug: workday-finance-record-balanced-journal-entry-workflow
- description: Create a supplier invoice in procurement, then post the matching expense journal entry to the general ledger.
  name: Workday Finance Record Supplier Invoice Expense
  slug: workday-finance-record-supplier-invoice-expense-workflow
- description: Find an approved requisition, confirm the supplier, then raise a purchase order.
  name: Workday Finance Requisition to Purchase Order
  slug: workday-finance-requisition-to-purchase-order-workflow
- description: Read a purchase order, confirm its supplier, then create a matching supplier invoice.
  name: Workday Finance Supplier Invoice From Purchase Order
  slug: workday-finance-supplier-invoice-from-purchase-order-workflow
- description: Resolve a supplier from the directory, then list its purchase orders and invoices.
  name: Workday Finance Supplier Spend Overview
  slug: workday-finance-supplier-spend-overview-workflow
- description: Resolve cost center and worktag dimensions, then post a tagged journal entry.
  name: Workday Finance Tag Journal Entry With Worktags
  slug: workday-finance-tag-journal-entry-with-worktags-workflow
- description: Find a general ledger account by type, then read its full detail and balance.
  name: Workday Finance Verify Account Balance
  slug: workday-finance-verify-account-balance-workflow
artifact_total: 73
collections:
- collection_type: postman
  name: Workday Finance Financial Management API
  slug: postman-workday-finance-financial-management
- collection_type: postman
  name: Workday Finance Procurement API
  slug: postman-workday-finance-procurement
- collection_type: open
  name: Workday Finance Financial Management Accounts API
  slug: open-workday-finance-accounts-api
- collection_type: open
  name: Workday Finance Financial Management Accounts Cost Centers API
  slug: open-workday-finance-cost-centers-api
- collection_type: open
  name: Workday Finance Financial Management API
  slug: open-workday-finance-financial-management
- collection_type: open
  name: Workday Finance Financial Management Accounts Financial Periods API
  slug: open-workday-finance-financial-periods-api
- collection_type: open
  name: Workday Finance Financial Management Accounts Journal Entries API
  slug: open-workday-finance-journal-entries-api
- collection_type: open
  name: Workday Finance Procurement API
  slug: open-workday-finance-procurement
- collection_type: open
  name: Workday Finance Financial Management Accounts Purchase Orders API
  slug: open-workday-finance-purchase-orders-api
- collection_type: open
  name: Workday Finance Financial Management Accounts Requisitions API
  slug: open-workday-finance-requisitions-api
- collection_type: open
  name: Workday Finance Financial Management Accounts Supplier Invoices API
  slug: open-workday-finance-supplier-invoices-api
- collection_type: open
  name: Workday Finance Financial Management Accounts Suppliers API
  slug: open-workday-finance-suppliers-api
- collection_type: open
  name: Workday Finance Financial Management Accounts Worktags API
  slug: open-workday-finance-worktags-api
common:
- group: commercial
  href: https://artifacts.apis.io/workday-finance/plans/workday-finance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workday-finance-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/workday-finance/finops/workday-finance-finops.yml
  title: ''
  type: FinOps
  url: finops/workday-finance-finops.yml
- group: other
  href: https://artifacts.apis.io/workday-finance/capabilities/workday-finance-capability-edges.yml
  title: Workday Finance Business Capability Map
  type: CapabilityMap
  url: capabilities/workday-finance-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/workday-finance/agentic-access/workday-finance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workday-finance-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workday-finance/security/workday-finance-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workday-finance-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workday-finance/security/workday-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workday-finance-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workday-finance/authentication/workday-finance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workday-finance-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/workday-finance/overview
- group: design
  href: https://artifacts.apis.io/workday-finance/arazzo/workday-finance-audit-open-period-journals-workflow.yml
  title: Workday Finance Audit Open Period Journals
  type: Arazzo
  url: arazzo/workday-finance-audit-open-period-journals-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-finance/arazzo/workday-finance-onboard-supplier-purchase-order-workflow.yml
  title: Workday Finance Onboard Supplier and Raise Purchase Order
  type: Arazzo
  url: arazzo/workday-finance-onboard-supplier-purchase-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-finance/arazzo/workday-finance-reconcile-supplier-invoices-workflow.yml
  title: Workday Finance Reconcile Supplier Invoices
  type: Arazzo
  url: arazzo/workday-finance-reconcile-supplier-invoices-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-finance/arazzo/workday-finance-record-balanced-journal-entry-workflow.yml
  title: Workday Finance Record Balanced Journal Entry
  type: Arazzo
  url: arazzo/workday-finance-record-balanced-journal-entry-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-finance/arazzo/workday-finance-record-supplier-invoice-expense-workflow.yml
  title: Workday Finance Record Supplier Invoice Expense
  type: Arazzo
  url: arazzo/workday-finance-record-supplier-invoice-expense-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-finance/arazzo/workday-finance-requisition-to-purchase-order-workflow.yml
  title: Workday Finance Requisition to Purchase Order
  type: Arazzo
  url: arazzo/workday-finance-requisition-to-purchase-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-finance/arazzo/workday-finance-supplier-invoice-from-purchase-order-workflow.yml
  title: Workday Finance Supplier Invoice From Purchase Order
  type: Arazzo
  url: arazzo/workday-finance-supplier-invoice-from-purchase-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-finance/arazzo/workday-finance-supplier-spend-overview-workflow.yml
  title: Workday Finance Supplier Spend Overview
  type: Arazzo
  url: arazzo/workday-finance-supplier-spend-overview-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-finance/arazzo/workday-finance-tag-journal-entry-with-worktags-workflow.yml
  title: Workday Finance Tag Journal Entry With Worktags
  type: Arazzo
  url: arazzo/workday-finance-tag-journal-entry-with-worktags-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-finance/arazzo/workday-finance-verify-account-balance-workflow.yml
  title: Workday Finance Verify Account Balance
  type: Arazzo
  url: arazzo/workday-finance-verify-account-balance-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://community.workday.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://community.workday.com/sites/default/files/file-hosting/productionapi/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.workday.com/r/Enterprise_Interface_API_Concepts_and_Resources/Getting_Started_with_Workday_Web_Services
- group: auth
  title: ''
  type: Authentication
  url: https://doc.workday.com/r/Enterprise_Interface_API_Concepts_and_Resources/Authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://doc.workday.com/r/Enterprise_Interface_API_Concepts_and_Resources/Rate_Limiting
- group: start
  title: ''
  type: Console
  url: https://developer.workday.com/about
- group: company
  title: ''
  type: Website
  url: https://www.workday.com/en-us/products/financial-management/overview.html
- group: start
  title: ''
  type: Signup
  url: https://resourcecenter.workday.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.workday.com/
- group: operate
  title: ''
  type: Support
  url: https://www.workday.com/en-us/services/support.html
- group: operate
  title: ''
  type: Community
  url: https://www.workday.com/en-us/services/community.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.workday.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workday.com/en-us/legal.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workday.com/en-us/privacy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Workday
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.workday.com/en-US/home
- group: operate
  title: ''
  type: ChangeLog
  url: https://community.workday.com/articles/16827
- group: docs
  title: ''
  type: Reference
  url: https://community.workday.com/sites/default/files/file-hosting/productionapi/index.html
- group: design
  href: https://artifacts.apis.io/workday-finance/rules/workday-finance-rules.yml
  title: ''
  type: SpectralRules
  url: rules/workday-finance-rules.yml
- group: design
  href: https://artifacts.apis.io/workday-finance/json-ld/workday-finance-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/workday-finance-context.jsonld
- group: docs
  href: https://artifacts.apis.io/workday-finance/json-schema/workday-finance-journal-entry-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/workday-finance-journal-entry-schema.json
- group: docs
  href: https://artifacts.apis.io/workday-finance/json-schema/workday-finance-supplier-invoice-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/workday-finance-supplier-invoice-schema.json
- group: docs
  href: https://artifacts.apis.io/workday-finance/json-schema/workday-finance-purchase-order-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/workday-finance-purchase-order-schema.json
- group: design
  href: https://artifacts.apis.io/workday-finance/vocabulary/workday-finance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/workday-finance-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/workday-finance/privacy/workday-finance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workday-finance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workday-finance/compliance/workday-finance-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workday-finance-compliance.yml
created: '2024-01-01'
description: APIs for Workday's cloud-based financial management system, enabling enterprise resource planning, accounting, financial analytics, procurement, grants management, inventory, and settlement services.
examples:
- key_count: 2
  name: Workday Finance Create Supplier Invoice Example
  slug: workday-finance-create-supplier-invoice-example
- key_count: 2
  name: Workday Finance List Journal Entries Example
  slug: workday-finance-list-journal-entries-example
finops:
- has_sources: true
  method: generated
  name: Workday Finance Finops
  primary_unit: ''
  service_category: Financial Management SaaS
  slug: workday-finance-finops
  template: false
graphqls:
- description: This GraphQL schema represents the Workday Financial Management ERP domain, covering the full spectrum of enterprise financial operations. Workday Financial Management is a cloud-native ERP platform p
  name: Workday Financial Management GraphQL Schema
  slug: workday-finance-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/workday-finance.png
json_schemas:
- name: Account
  property_count: 8
  slug: workday-finance-account
- name: CostCenter
  property_count: 7
  slug: workday-finance-costcenter
- name: ErrorResponse
  property_count: 2
  slug: workday-finance-errorresponse
- name: FinancialPeriod
  property_count: 8
  slug: workday-finance-financialperiod
- name: Workday Finance Journal Entry
  property_count: 10
  slug: workday-finance-journal-entry
- name: JournalEntry
  property_count: 9
  slug: workday-finance-journalentry
- name: JournalEntryCreate
  property_count: 4
  slug: workday-finance-journalentrycreate
- name: JournalEntryLine
  property_count: 7
  slug: workday-finance-journalentryline
- name: Workday Finance Purchase Order
  property_count: 10
  slug: workday-finance-purchase-order
- name: PurchaseOrder
  property_count: 10
  slug: workday-finance-purchaseorder
- name: PurchaseOrderCreate
  property_count: 3
  slug: workday-finance-purchaseordercreate
- name: Requisition
  property_count: 9
  slug: workday-finance-requisition
- name: ResourceReference
  property_count: 3
  slug: workday-finance-resourcereference
- name: Workday Finance Supplier Invoice
  property_count: 11
  slug: workday-finance-supplier-invoice
- name: Supplier
  property_count: 8
  slug: workday-finance-supplier
- name: SupplierInvoice
  property_count: 11
  slug: workday-finance-supplierinvoice
- name: SupplierInvoiceCreate
  property_count: 6
  slug: workday-finance-supplierinvoicecreate
- name: Worktag
  property_count: 6
  slug: workday-finance-worktag
json_structures:
- name: Workday Finance Journal Entry Structure
  property_count: 0
  slug: workday-finance-journal-entry-structure
- name: Workday Finance Structure
  property_count: 0
  slug: workday-finance-structure
jsonld:
- class_count: 35
  name: Workday Finance Context
  property_count: 6
  slug: workday-finance-context
layout: provider
modified: '2026-05-19'
name: Workday Finance
nav: Providers
network: true
overview: 'Workday Finance publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Accounts API, Cost Centers API, Financial Periods API, and 14 more. Tagged areas include Accounting, Cloud, Enterprise, ERP, and Finance.


  The Workday Finance catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Workday Finance''s developer surface includes authentication, developer portal, documentation, getting-started guide, developer console, signup flow, engineering blog, and 37 more developer resources.'
plans:
- name: Workday Finance Plans Pricing
  plan_count: 1
  slug: workday-finance-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Workday Finance Rate Limits
  slug: workday-finance-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Workday Finance — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: workday-finance-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Workday Finance API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 1
    info: 0
    warn: 7
  slug: workday-finance-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.45
  coverage:
    artifact_dirs: 28
    catalog_earned: 53.0
    catalog_earned_first_party: 0.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 27.3
    contract_quality: 66.0
    developer_ergonomics: 33.7
    discoverability: 57.1
    operational_transparency: 16.7
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/workday-finance/workday-finance-2026-06-20T201558.png
security:
- kind: authentication
  name: Workday Finance Authentication
  slug: workday-finance-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Workday Finance Domain Security
  slug: workday-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Workday Finance Trust Center
  slug: workday-finance-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, GDPR
slug: workday-finance
tags:
- Accounting
- Cloud
- Enterprise
- ERP
- Finance
- Financial Management
website: https://www.workday.com/en-us/products/financial-management/overview.html
---
