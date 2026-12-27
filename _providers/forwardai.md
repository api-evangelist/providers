---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Forwardly Agentic Access
  operation_count: 81
  slug: forwardai-agentic-access
  summary_line: 81 operations · 29 acting
api_count: 1
apis:
- baseURL: https://api.forwardai.com
  baseurl_source: declared
  description: The Account API from Forwardly — 3 operation(s) for account.
  name: Forwardly Account API
  phrasing_intents:
  - id: putV2BusinessByBusinessIdAccountingAccounts
    intent: Update a business accounting account
    question: How do I change the number or base currency of an existing accounting account?
  - id: postV2BusinessByBusinessIdAccountingAccounts
    intent: Create an accounting account for a business
    question: How do I add a new bank or expense account to a business?
  - id: getV2BusinessByBusinessIdAccountingAccounts
    intent: List a business's accounting accounts
    question: What accounts exist in a business's accounting system?
  - id: getV2BusinessByBusinessIdAccountingAccountsById
    intent: Get one accounting account
    question: How do I look up a single accounting account by its ID?
  phrasing_ops: 4
  slug: forwardai-account-api
- baseURL: https://api.forwardai.com
  baseurl_source: declared
  description: The Bill API from Forwardly — 5 operation(s) for bill.
  name: Forwardly Bill API
  phrasing_intents:
  - id: putV2BusinessByBusinessIdAccountingBills
    intent: Update a bill
    question: How do I change the line items or due date on a bill?
  - id: postV2BusinessByBusinessIdAccountingBills
    intent: Create a bill
    question: How do I create a new bill for a vendor?
  - id: getV2BusinessByBusinessIdAccountingBills
    intent: List a business's bills
    question: Which bills were issued to a vendor between two dates?
  - id: getV2BusinessByBusinessIdAccountingBillsById
    intent: Get a bill
    question: What are the details of one bill?
  - id: postV2BusinessByBusinessIdAccountingBillsByIdAttachment
    intent: Attach a file to a bill
    question: How do I attach an invoice image to a bill?
  - id: getV2BusinessByBusinessIdAccountingBillsByIdAttachmentDownload
    intent: Download a bill's attachment
    question: How do I download the file attached to a bill?
  phrasing_ops: 6
  slug: forwardai-bill-api
- baseURL: https://api.forwardai.com
  baseurl_source: declared
  description: The Bill Payment API from Forwardly — 3 operation(s) for bill payment.
  name: Forwardly Bill Payment API
  phrasing_intents:
  - id: putV2BusinessByBusinessIdAccountingBillPayments
    intent: Record a payment against a bill
    question: How do I record a payment against a specific bill?
  - id: postV2BusinessByBusinessIdAccountingBillPayments
    intent: Pay a bill
    question: How do I pay a bill from a business bank account?
  - id: getV2BusinessByBusinessIdAccountingBillPayments
    intent: List a business's bill payments
    question: What bill payments has a business made?
  - id: getV2BusinessByBusinessIdAccountingBillPaymentsById
    intent: Get a bill payment
    question: How do I look up one bill payment by its ID?
  phrasing_ops: 4
  slug: forwardai-bill-payment-api
- baseURL: https://api.forwardai.com
  baseurl_source: declared
  description: The Business API from Forwardly — 6 operation(s) for business.
  name: Forwardly Business API
  phrasing_intents:
  - id: postV2Business
    intent: Start onboarding a new business
    question: How do I onboard a new business?
  - id: getV2Business
    intent: List connected businesses
    question: Which businesses have connected to ForwardAI?
  - id: getV2BusinessByBusinessId
    intent: Get a business's details
    question: What are the details of a connected business?
  - id: getV2BusinessByBusinessIdConnections
    intent: List a business's connections
    question: Which connections does a business have?
  - id: getV2BusinessByBusinessIdConnectionsAccountingVerify
    intent: Check a business's accounting connection
    question: Is a business's accounting connection still active?
  - id: postV2BusinessByBusinessIdDisconnect
    intent: Disconnect a business
    question: How do I disconnect a business?
  - id: postV2BusinessByBusinessIdSync
    intent: Resync a business's data
    question: How do I force a business to resync its data?
  phrasing_ops: 7
  slug: forwardai-business-api
- baseURL: https://api.forwardai.com
  baseurl_source: declared
  description: The Credit Note API from Forwardly — 3 operation(s) for credit note.
  name: Forwardly Credit Note API
  phrasing_intents:
  - id: putV2BusinessByBusinessIdAccountingCreditNotes
    intent: Update a credit note
    question: Can I change the line items on a credit note I already issued?
  - id: postV2BusinessByBusinessIdAccountingCreditNotes
    intent: Create a credit note
    question: How do I issue a credit note to a customer?
  - id: getV2BusinessByBusinessIdAccountingCreditNotes
    intent: List a business's credit notes
    question: Which credit notes has a customer received?
  - id: getV2BusinessByBusinessIdAccountingCreditNotesById
    intent: Get a credit note
    question: What are the details of a specific credit note?
  phrasing_ops: 4
  slug: forwardai-credit-note-api
- baseURL: https://api.forwardai.com
  baseurl_source: declared
  description: The Customer Analysis API from Forwardly — 2 operation(s) for customer analysis.
  name: Forwardly Customer Analysis API
  phrasing_intents:
  - id: getV2BusinessByBusinessIdAccountingCustomerAnalysisByIdDueOverdueTrend
    intent: Get a customer's due and overdue trend
    question: How much of a customer's invoices are overdue versus past due?
  - id: getV2BusinessByBusinessIdAccountingCustomerAnalysisByIdInsights
    intent: Get insights about a customer
    question: What does the customer analysis reveal about a customer's behavior?
  phrasing_ops: 2
  slug: forwardai-customer-analysis-api
- baseURL: https://api.forwardai.com
  baseurl_source: declared
  description: The Customer API from Forwardly — 3 operation(s) for customer.
  name: Forwardly Customer API
  phrasing_intents:
  - id: putV2BusinessByBusinessIdAccountingCustomers
    intent: Update a customer's details
    question: How do I change a customer's name or phone numbers in a business's accounting?
  - id: postV2BusinessByBusinessIdAccountingCustomers
    intent: Create a customer for a business
    question: How do I add a new customer to a business's accounting system?
  - id: getV2BusinessByBusinessIdAccountingCustomers
    intent: List a business's customers
    question: Which customers belong to a business?
  - id: getV2BusinessByBusinessIdAccountingCustomersById
    intent: Get a customer's details
    question: What are the details of one customer at a business?
  phrasing_ops: 4
  slug: forwardai-customer-api
- baseURL: https://api.forwardai.com
  baseurl_source: declared
  description: The Debit Note API from Forwardly — 3 operation(s) for debit note.
  name: Forwardly Debit Note API
  phrasing_intents:
  - id: putV2BusinessByBusinessIdAccountingDebitNotes
    intent: Update a debit note
    question: How do I change the date or line items on an existing debit note?
  - id: postV2BusinessByBusinessIdAccountingDebitNotes
    intent: Create a debit note
    question: How do I send a customer a debit note for extra charges?
  - id: getV2BusinessByBusinessIdAccountingDebitNotes
    intent: List a business's debit notes
    question: Which debit notes has my business issued?
  - id: getV2BusinessByBusinessIdAccountingDebitNotesById
    intent: Get one debit note
    question: What are the details of a specific debit note?
  phrasing_ops: 4
  slug: forwardai-debit-note-api
- baseURL: https://api.forwardai.com
  baseurl_source: declared
  description: The Derived Data API from Forwardly — 3 operation(s) for derived data.
  name: Forwardly Derived Data API
  phrasing_intents:
  - id: getV2BusinessByBusinessIdAccountingExpensesRecurringExpenses
    intent: List recurring expenses
    question: What recurring expenses has my business incurred over a period?
  - id: getV2BusinessByBusinessIdAccountingIncomeRecurringIncome
    intent: List recurring income
    question: What recurring income has my business generated?
  - id: getV2BusinessByBusinessIdAccountingKpiEBITDA
    intent: Calculate EBITDA
    question: What is my EBITDA for a period?
  phrasing_ops: 3
  slug: forwardai-derived-data-api
- baseURL: https://api.forwardai.com
  baseurl_source: declared
  description: The Employee API from Forwardly — 2 operation(s) for employee.
  name: Forwardly Employee API
  phrasing_intents:
  - id: getV2BusinessByBusinessIdAccountingEmployees
    intent: List employees of a business
    question: Who are the employees of a business?
  - id: getV2BusinessByBusinessIdAccountingEmployeesById
    intent: Get an employee's details
    question: What are the details of a specific employee?
  phrasing_ops: 2
  slug: forwardai-employee-api
- baseURL: https://api.forwardai.com
  baseurl_source: declared
  description: The Invoice API from Forwardly — 6 operation(s) for invoice.
  name: Forwardly Invoice API
  phrasing_intents:
  - id: getV2BusinessByBusinessIdAccountingInvoicePdfById
    intent: Download an invoice as a PDF
    question: How do I download an invoice as a PDF for a business?
  - id: putV2BusinessByBusinessIdAccountingInvoices
    intent: Update an existing invoice
    question: How do I change the due date or line items on an invoice I already sent?
  - id: postV2BusinessByBusinessIdAccountingInvoices
    intent: Create an invoice for a business
    question: How do I create an invoice for a customer?
  - id: getV2BusinessByBusinessIdAccountingInvoices
    intent: List invoices for a date range
    question: Which invoices were issued between two dates?
  - id: getV2BusinessByBusinessIdAccountingInvoicesById
    intent: Get an invoice's details
    question: What are the line items and totals on a specific invoice?
  - id: postV2BusinessByBusinessIdAccountingInvoicesByIdAttachment
    intent: Upload an attachment to an invoice
    question: How do I attach a file to an invoice?
  - id: getV2BusinessByBusinessIdAccountingInvoicesByIdAttachmentDownload
    intent: Download an invoice's attachments
    question: How do I download the files attached to an invoice?
  phrasing_ops: 7
  slug: forwardai-invoice-api
- baseURL: https://api.forwardai.com
  baseurl_source: declared
  description: The Invoice Payment API from Forwardly — 3 operation(s) for invoice payment.
  name: Forwardly Invoice Payment API
  phrasing_intents:
  - id: putV2BusinessByBusinessIdAccountingInvoicePayments
    intent: Record an invoice payment against an invoice
    question: How do I record a payment against an invoice?
  - id: postV2BusinessByBusinessIdAccountingInvoicePayments
    intent: Create a new invoice payment for a business
    question: How do I create a new payment on an invoice and choose which account it goes against?
  - id: getV2BusinessByBusinessIdAccountingInvoicePayments
    intent: List a business's invoice payments
    question: What payments have been recorded against invoices for a business?
  - id: getV2BusinessByBusinessIdAccountingInvoicePaymentsById
    intent: Get an invoice payment
    question: How do I look up one invoice payment by its id?
  phrasing_ops: 4
  slug: forwardai-invoice-payment-api
- baseURL: https://api.forwardai.com
  baseurl_source: declared
  description: The Item API from Forwardly — 3 operation(s) for item.
  name: Forwardly Item API
  phrasing_intents:
  - id: putV2BusinessByBusinessIdAccountingItems
    intent: Update an item's details
    question: How do I change the sale price of an item?
  - id: postV2BusinessByBusinessIdAccountingItems
    intent: Create an item
    question: How do I add a new product or service item?
  - id: getV2BusinessByBusinessIdAccountingItems
    intent: List a business's items
    question: Which items has a business created?
  - id: getV2BusinessByBusinessIdAccountingItemsById
    intent: Get an item
    question: What are the details of a single item?
  phrasing_ops: 4
  slug: forwardai-item-api
- baseURL: https://api.forwardai.com
  baseurl_source: declared
  description: The Journal Entries API from Forwardly — 3 operation(s) for journal entries.
  name: Forwardly Journal Entries API
  phrasing_intents:
  - id: postV2BusinessByBusinessIdAccountingJournals
    intent: Create a journal entry
    question: How do I post a journal entry for a business?
  - id: putV2BusinessByBusinessIdAccountingJournals
    intent: Update a journal entry
    question: How do I change the lines on a journal entry I already posted?
  - id: getV2BusinessByBusinessIdAccountingJournals
    intent: List journal entries for a date range
    question: What journal entries were posted between two dates?
  - id: getV2BusinessByBusinessIdAccountingJournalsById
    intent: Get a journal entry
    question: How do I look up one journal entry by its id?
  phrasing_ops: 4
  slug: forwardai-journal-entries-api
- baseURL: https://api.forwardai.com
  baseurl_source: declared
  description: The Purchase Order API from Forwardly — 3 operation(s) for purchase order.
  name: Forwardly Purchase Order API
  phrasing_intents:
  - id: putV2BusinessByBusinessIdAccountingPurchaseOrders
    intent: Update a purchase order
    question: Can I change the line items or tax lines on a purchase order after it's created?
  - id: postV2BusinessByBusinessIdAccountingPurchaseOrders
    intent: Create a purchase order
    question: How do I create a purchase order for a vendor?
  - id: getV2BusinessByBusinessIdAccountingPurchaseOrders
    intent: List purchase orders for a date range
    question: Which purchase orders were created between two dates?
  - id: getV2BusinessByBusinessIdAccountingPurchaseOrdersById
    intent: Get a purchase order
    question: What line items and tax lines are on a specific purchase order?
  phrasing_ops: 4
  slug: forwardai-purchase-order-api
- baseURL: https://api.forwardai.com
  baseurl_source: declared
  description: The Ratios API from Forwardly — 1 operation(s) for ratios.
  name: Forwardly Ratios API
  phrasing_intents:
  - id: getV2BusinessByBusinessIdAccountingAttributesRatios
    intent: Get a business's ratios
    question: What is the negative days proportion for a business?
  phrasing_ops: 1
  slug: forwardai-ratios-api
- baseURL: https://api.forwardai.com
  baseurl_source: declared
  description: The Reports API from Forwardly — 7 operation(s) for reports.
  name: Forwardly Reports API
  phrasing_intents:
  - id: getV2BusinessByBusinessIdAccountingReportsApAging
    intent: Get a payable aging report
    question: How much does each vendor owe my business right now?
  - id: getV2BusinessByBusinessIdAccountingReportsArAging
    intent: Get a receivable aging report
    question: Which customers owe my business money, and how old are the invoices?
  - id: getV2BusinessByBusinessIdAccountingReportsBalanceSheet
    intent: Get a balance sheet
    question: What is my business's net worth at a point in time?
  - id: getV2BusinessByBusinessIdAccountingReportsCashflowStatement
    intent: Get a cashflow statement
    question: Where did my business's cash come from and go during a period?
  - id: getV2BusinessByBusinessIdAccountingReportsGeneralLedgerById
    intent: Get a general ledger report
    question: Can I pull the detailed ledger entries for one general ledger report?
  - id: getV2BusinessByBusinessIdAccountingReportsProfitAndLoss
    intent: Get a profit and loss report
    question: Did my business make a profit or lose money over a period?
  - id: getV2BusinessByBusinessIdAccountingReportsTrialBalance
    intent: Get a trial balance
    question: What are my ledger accounts' balances before closing?
  phrasing_ops: 7
  slug: forwardai-reports-api
- baseURL: https://api.forwardai.com
  baseurl_source: declared
  description: The Short-Term Cash Flow API from Forwardly — 4 operation(s) for short-term cash flow.
  name: Forwardly Short-Term Cash Flow API
  phrasing_intents:
  - id: getV2BusinessByBusinessIdAccountingShortTermCashflowDetails
    intent: Get a business's short-term cash flow overview
    question: What is a business's short-term cash flow overview?
  - id: getV2BusinessByBusinessIdAccountingShortTermCashflowSummary
    intent: Get a business's short-term cash flow report
    question: How much cash came in and went out for a business over a period?
  - id: getV2BusinessByBusinessIdAccountingShortTermCashflowTopInflowHeads
    intent: List a business's top cash inflow heads
    question: Which categories bring in the most cash for a business?
  - id: getV2BusinessByBusinessIdAccountingShortTermCashflowTopOutflowHeads
    intent: List a business's top cash outflow heads
    question: Which categories cost the most for a business?
  phrasing_ops: 4
  slug: forwardai-short-term-cash-flow-api
- baseURL: https://api.forwardai.com
  baseurl_source: declared
  description: The Tax Rates API from Forwardly — 2 operation(s) for tax rates.
  name: Forwardly Tax Rates API
  phrasing_intents:
  - id: getV2BusinessByBusinessIdAccountingTaxRates
    intent: List a business's tax rates
    question: What tax rates does a business have?
  - id: getV2BusinessByBusinessIdAccountingTaxRatesById
    intent: Get a tax rate
    question: How do I look up one tax rate by its ID?
  phrasing_ops: 2
  slug: forwardai-tax-rates-api
- baseURL: https://api.forwardai.com
  baseurl_source: declared
  description: The Vendor API from Forwardly — 3 operation(s) for vendor.
  name: Forwardly Vendor API
  phrasing_intents:
  - id: putV2BusinessByBusinessIdAccountingVendors
    intent: Update a business's vendor details
    question: How do I change a vendor's email or phone number for my business?
  - id: postV2BusinessByBusinessIdAccountingVendors
    intent: Add a vendor to a business
    question: How do I add a new vendor to my business?
  - id: getV2BusinessByBusinessIdAccountingVendors
    intent: List a business's vendors
    question: Which vendors are set up for my business?
  - id: getV2BusinessByBusinessIdAccountingVendorsById
    intent: Get one vendor's details
    question: What are the details of a specific vendor?
  phrasing_ops: 4
  slug: forwardai-vendor-api
artifact_total: 93
common:
- group: other
  href: https://artifacts.apis.io/forwardai/capabilities/forwardai-capability-edges.yml
  title: Forwardly Business Capability Map
  type: CapabilityMap
  url: capabilities/forwardai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/forwardai/vendors/forwardai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/forwardai-vendors.yml
- group: agent
  href: https://artifacts.apis.io/forwardai/agentic-access/forwardai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/forwardai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/forwardai/plans/forwardai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forwardai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/forwardai/rules/forwardai-rules.yml
  title: ''
  type: Spectral
  url: rules/forwardai-rules.yml
- group: design
  href: https://artifacts.apis.io/forwardai/json-ld/forwardai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/forwardai-context.jsonld
- group: design
  href: https://artifacts.apis.io/forwardai/vocabulary/forwardai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/forwardai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/forwardai/data-model/forwardai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/forwardai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/forwardai/authentication/forwardai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forwardai-authentication.yml
- group: design
  href: https://artifacts.apis.io/forwardai/errors/forwardai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/forwardai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/forwardai/conformance/forwardai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forwardai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/forwardai/llms/forwardai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forwardai-llms.txt
- group: other
  href: https://artifacts.apis.io/forwardai/hosts/forwardai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/forwardai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.forwardai.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.forwardai.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.forwardai.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.forwardai.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.forwardai.com/knowledge-center/category/news
- group: docs
  title: ''
  type: APIReference
  url: https://docs.forwardai.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://forwardai.readme.io/reference/post_v2-business
- group: docs
  title: ''
  type: Documentation
  url: https://docs.forwardai.com/
- group: auth
  href: https://artifacts.apis.io/forwardai/security/forwardai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forwardai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forwardai.com/
- group: commercial
  href: https://artifacts.apis.io/forwardai/terms/forwardai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/forwardai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/forwardai/privacy/forwardai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/forwardai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/forwardai/eligibility/forwardai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/forwardai-eligibility.yml
created: '2026-10-20'
description: Forwardly provides modern infrastructure for accounting and business data, offering APIs that enable businesses and financial institutions to access, monitor, and act on real-time accounting information and cash flow. Their platform includes products like Precise API for developers and Forwardly for accountants, with documentation, pricing, and support resources publicly available.
finops:
- has_sources: true
  method: derived
  name: Forwardly Finops
  primary_unit: ''
  service_category: ''
  slug: forwardai-finops
  template: true
image: https://www.forwardai.com/images/FI-ForwardAI-accounting-data-easier.webp
json_schemas:
- name: AccountByIdResponse
  property_count: 12
  slug: forwardai-account-by-id-response
- name: AccountsResponse
  property_count: 0
  slug: forwardai-accounts-response
- name: ActivityRatiosResponse
  property_count: 3
  slug: forwardai-activity-ratios-response
- name: BalanceSheetReport
  property_count: 3
  slug: forwardai-balance-sheet-report
- name: BillById
  property_count: 18
  slug: forwardai-bill-by-id
- name: BillPaymentByIdResponse
  property_count: 0
  slug: forwardai-bill-payment-by-id-response
- name: BusinessAccountingConnection
  property_count: 6
  slug: forwardai-business-accounting-connection
- name: BusinessAllBillPaymentResponse
  property_count: 0
  slug: forwardai-business-all-bill-payment-response
- name: BusinessAllCreditNotesResponse
  property_count: 0
  slug: forwardai-business-all-credit-notes-response
- name: BusinessAllDebitNotesResponse
  property_count: 0
  slug: forwardai-business-all-debit-notes-response
- name: BusinessAllInvoicePaymentResponse
  property_count: 0
  slug: forwardai-business-all-invoice-payment-response
- name: BusinessConnection
  property_count: 0
  slug: forwardai-business-connection
- name: BusinessCreditNotesResponse
  property_count: 18
  slug: forwardai-business-credit-notes-response
- name: BusinessDebitNotesResponse
  property_count: 18
  slug: forwardai-business-debit-notes-response
- name: BusinessSyncMetaData
  property_count: 2
  slug: forwardai-business-sync-meta-data
- name: ByIdRawDataMetadata
  property_count: 4
  slug: forwardai-by-id-raw-data-metadata
- name: CashFlowSummaryDetails
  property_count: 0
  slug: forwardai-cash-flow-summary-details
- name: ContactByIdResponse
  property_count: 9
  slug: forwardai-contact-by-id-response
- name: ContactsResponse
  property_count: 0
  slug: forwardai-contacts-response
- name: CreateAccount
  property_count: 4
  slug: forwardai-create-account
- name: CreateBillPayment
  property_count: 5
  slug: forwardai-create-bill-payment
- name: CreateBusiness
  property_count: 7
  slug: forwardai-create-business
- name: CreateCreditNotes
  property_count: 5
  slug: forwardai-create-credit-notes
- name: CreateCustomer
  property_count: 4
  slug: forwardai-create-customer
- name: CreateDebitNotes
  property_count: 5
  slug: forwardai-create-debit-notes
- name: CreateInvoicePayment
  property_count: 5
  slug: forwardai-create-invoice-payment
- name: CreateItem
  property_count: 8
  slug: forwardai-create-item
- name: CreateJournal
  property_count: 3
  slug: forwardai-create-journal
- name: CreatePurchaseOrders
  property_count: 8
  slug: forwardai-create-purchase-orders
- name: CustomerOverviewAnalysis
  property_count: 8
  slug: forwardai-customer-overview-analysis
- name: CustomerVendorAgingData
  property_count: 1
  slug: forwardai-customer-vendor-aging-data
- name: DailyDateWiseGroupByMetaData
  property_count: 7
  slug: forwardai-daily-date-wise-group-by-meta-data
- name: DailyDateWiseMetaData
  property_count: 6
  slug: forwardai-daily-date-wise-meta-data
- name: DueOverdueTrendAnalysis
  property_count: 0
  slug: forwardai-due-overdue-trend-analysis
- name: EarlyWarningIndicatorResponse
  property_count: 1
  slug: forwardai-early-warning-indicator-response
- name: EBITDA
  property_count: 6
  slug: forwardai-ebitda
- name: EmployeeByIdResponse
  property_count: 9
  slug: forwardai-employee-by-id-response
- name: EmployeeResponse
  property_count: 0
  slug: forwardai-employee-response
- name: InvoiceById
  property_count: 18
  slug: forwardai-invoice-by-id
- name: InvoicePaymentByIdResponse
  property_count: 0
  slug: forwardai-invoice-payment-by-id-response
- name: ItemsResponseById
  property_count: 14
  slug: forwardai-items-response-by-id
- name: ItemsResponse
  property_count: 0
  slug: forwardai-items-response
- name: LiquidityRatioResponse
  property_count: 1
  slug: forwardai-liquidity-ratio-response
- name: ManualJournalResponseById
  property_count: 8
  slug: forwardai-manual-journal-response-by-id
- name: ManualJournalResponse
  property_count: 0
  slug: forwardai-manual-journal-response
- name: ProfitLossDetailReport
  property_count: 7
  slug: forwardai-profit-loss-detail-report
- name: ProfitabilityRatioResponse
  property_count: 2
  slug: forwardai-profitability-ratio-response
- name: PurchaseOrderResponseById
  property_count: 15
  slug: forwardai-purchase-order-response-by-id
- name: PurchaseOrderResponse
  property_count: 0
  slug: forwardai-purchase-order-response
- name: RawDataMetadata
  property_count: 11
  slug: forwardai-raw-data-metadata
- name: RawDataMetadataSortByDate
  property_count: 11
  slug: forwardai-raw-data-metadata-sort-by-date
- name: RawDataMetadataSortByNumber
  property_count: 11
  slug: forwardai-raw-data-metadata-sort-by-number
- name: RawDataMetadataSortByPaidDate
  property_count: 11
  slug: forwardai-raw-data-metadata-sort-by-paid-date
- name: RecurringExpense
  property_count: 5
  slug: forwardai-recurring-expense
- name: RecurringIncome
  property_count: 5
  slug: forwardai-recurring-income
- name: TaxesResponse
  property_count: 0
  slug: forwardai-taxes-response
- name: TrendActualForecastedDateWiseMetaData
  property_count: 7
  slug: forwardai-trend-actual-forecasted-date-wise-meta-data
- name: UpdateAccount
  property_count: 5
  slug: forwardai-update-account
- name: UpdateBillPayment
  property_count: 6
  slug: forwardai-update-bill-payment
- name: UpdateCreditNotes
  property_count: 6
  slug: forwardai-update-credit-notes
- name: UpdateCustomer
  property_count: 5
  slug: forwardai-update-customer
- name: UpdateDebitNotes
  property_count: 6
  slug: forwardai-update-debit-notes
- name: UpdateInvoicePayment
  property_count: 6
  slug: forwardai-update-invoice-payment
- name: UpdateItem
  property_count: 9
  slug: forwardai-update-item
- name: UpdateJournal
  property_count: 4
  slug: forwardai-update-journal
- name: UpdatePurchaseOrders
  property_count: 9
  slug: forwardai-update-purchase-orders
jsonld:
- class_count: 69
  name: Forwardai Context
  property_count: 126
  slug: forwardai-context
layout: provider
modified: '2026-10-20'
name: Forwardly
nav: Providers
network: true
overview: 'Forwardly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Account API, Bill API, Bill Payment API, and 17 more. Tagged areas include Accounting, Fintech, Business Data, Software-as-a-Service, and Company.


  The Forwardly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Forwardly''s developer surface includes authentication, support, pricing, API reference, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: Forwardly Plans Pricing
  plan_count: 3
  slug: forwardai-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Forwardly API Rules
  rule_count: 14
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 5
  slug: forwardai-rules
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.13
  coverage:
    artifact_dirs: 31
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 46.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/forwardai/forwardai-2026-11-03T132303.png
security:
- kind: authentication
  name: Forwardly Authentication
  slug: forwardai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Forwardly Domain Security
  slug: forwardai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: forwardai
tags:
- Accounting
- Fintech
- Business Data
- Software-as-a-Service
- Company
website: https://forwardai.com/
---
