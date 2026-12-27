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
    pagination_ratio: partial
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
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Workday Financials Agentic Access
  operation_count: 71
  slug: workday-financials-agentic-access
  summary_line: 71 operations · 14 acting
api_count: 7
apis:
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Manage account reconciliation processes
  name: Workday Financials Account Reconciliations API
  slug: workday-financials-account-reconciliations-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Access and manage accounting journals
  name: Workday Financials Accounting Journals API
  slug: workday-financials-accounting-journals-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Manage accounting periods and period close
  name: Workday Financials Accounting Periods API
  slug: workday-financials-accounting-periods-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Manage supplier invoices and payment processing
  name: Workday Financials Accounts Payable API
  slug: workday-financials-accounts-payable-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Manage customer invoices and receivables
  name: Workday Financials Accounts Receivable API
  slug: workday-financials-accounts-receivable-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Access financial audit trail data
  name: Workday Financials Audit Logs API
  slug: workday-financials-audit-logs-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Manage bank accounts
  name: Workday Financials Bank Accounts API
  slug: workday-financials-bank-accounts-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Access and manage bank transactions
  name: Workday Financials Bank Transactions API
  slug: workday-financials-bank-transactions-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Manage billing schedules and invoice generation
  name: Workday Financials Billing Schedules API
  slug: workday-financials-billing-schedules-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Access cash forecasting data
  name: Workday Financials Cash Forecasts API
  slug: workday-financials-cash-forecasts-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: View and manage cash positions
  name: Workday Financials Cash Positions API
  slug: workday-financials-cash-positions-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Manage company entities within the financial system
  name: Workday Financials Companies API
  slug: workday-financials-companies-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Manage cost centers for financial allocation
  name: Workday Financials Cost Centers API
  slug: workday-financials-cost-centers-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Manage custom report definitions
  name: Workday Financials Custom Reports API
  slug: workday-financials-custom-reports-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Manage individual expense line items
  name: Workday Financials Expense Items API
  slug: workday-financials-expense-items-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Access expense policy configurations
  name: Workday Financials Expense Policies API
  slug: workday-financials-expense-policies-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Create and manage expense reports
  name: Workday Financials Expense Reports API
  slug: workday-financials-expense-reports-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Create and manage journal entries
  name: Workday Financials Journal Entries API
  slug: workday-financials-journal-entries-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Manage general ledger accounts and chart of accounts
  name: Workday Financials Ledger Accounts API
  slug: workday-financials-ledger-accounts-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Manage payment processing
  name: Workday Financials Payments API
  slug: workday-financials-payments-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Manage purchase orders
  name: Workday Financials Purchase Orders API
  slug: workday-financials-purchase-orders-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Create and manage purchase requisitions
  name: Workday Financials Purchase Requisitions API
  slug: workday-financials-purchase-requisitions-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Upload and manage expense receipts
  name: Workday Financials Receipts API
  slug: workday-financials-receipts-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Execute reports and retrieve results
  name: Workday Financials Report Execution API
  slug: workday-financials-report-execution-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Manage report prompt values
  name: Workday Financials Report Prompts API
  slug: workday-financials-report-prompts-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Access and manage report definitions
  name: Workday Financials Reports API
  slug: workday-financials-reports-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Manage revenue contracts and performance obligations
  name: Workday Financials Revenue Contracts API
  slug: workday-financials-revenue-contracts-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Revenue recognition events and processing
  name: Workday Financials Revenue Recognition API
  slug: workday-financials-revenue-recognition-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Access and manage revenue recognition schedules
  name: Workday Financials Revenue Schedules API
  slug: workday-financials-revenue-schedules-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Manage supplier contracts
  name: Workday Financials Supplier Contracts API
  slug: workday-financials-supplier-contracts-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Manage supplier records
  name: Workday Financials Suppliers API
  slug: workday-financials-suppliers-api
- baseURL: https://api.workday.com/financialManagement
  baseurl_source: declared
  description: Access trial balance data
  name: Workday Financials Trial Balances API
  slug: workday-financials-trial-balances-api
artifact_total: 145
collections:
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations API
  slug: open-workday-financials-account-reconciliations-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Accounting Journals API
  slug: open-workday-financials-accounting-journals-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Accounting Periods API
  slug: open-workday-financials-accounting-periods-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Accounts Payable API
  slug: open-workday-financials-accounts-payable-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Accounts Receivable API
  slug: open-workday-financials-accounts-receivable-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Audit Logs API
  slug: open-workday-financials-audit-logs-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Bank Accounts API
  slug: open-workday-financials-bank-accounts-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Bank Transactions API
  slug: open-workday-financials-bank-transactions-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Billing Schedules API
  slug: open-workday-financials-billing-schedules-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Cash Forecasts API
  slug: open-workday-financials-cash-forecasts-api
- collection_type: open
  name: Workday Financials Workday Cash Management API
  slug: open-workday-financials-cash-management
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Cash Positions API
  slug: open-workday-financials-cash-positions-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Companies API
  slug: open-workday-financials-companies-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Cost Centers API
  slug: open-workday-financials-cost-centers-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Custom Reports API
  slug: open-workday-financials-custom-reports-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Expense Items API
  slug: open-workday-financials-expense-items-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Expense Policies API
  slug: open-workday-financials-expense-policies-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Expense Reports API
  slug: open-workday-financials-expense-reports-api
- collection_type: open
  name: Workday Financials Workday Expenses API
  slug: open-workday-financials-expenses
- collection_type: open
  name: Workday Financials Workday Financial Accounting API
  slug: open-workday-financials-financial-accounting
- collection_type: open
  name: Workday Financials Workday Financial Management API
  slug: open-workday-financials-financial-management
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Journal Entries API
  slug: open-workday-financials-journal-entries-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Ledger Accounts API
  slug: open-workday-financials-ledger-accounts-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Payments API
  slug: open-workday-financials-payments-api
- collection_type: open
  name: Workday Financials Workday Procurement API
  slug: open-workday-financials-procurement
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Purchase Orders API
  slug: open-workday-financials-purchase-orders-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Purchase Requisitions API
  slug: open-workday-financials-purchase-requisitions-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Receipts API
  slug: open-workday-financials-receipts-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Report Execution API
  slug: open-workday-financials-report-execution-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Report Prompts API
  slug: open-workday-financials-report-prompts-api
- collection_type: open
  name: Workday Financials Workday Reporting API
  slug: open-workday-financials-reporting
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Reports API
  slug: open-workday-financials-reports-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Revenue Contracts API
  slug: open-workday-financials-revenue-contracts-api
- collection_type: open
  name: Workday Financials Workday Revenue Management API
  slug: open-workday-financials-revenue-management
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Revenue Recognition API
  slug: open-workday-financials-revenue-recognition-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Revenue Schedules API
  slug: open-workday-financials-revenue-schedules-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Supplier Contracts API
  slug: open-workday-financials-supplier-contracts-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Suppliers API
  slug: open-workday-financials-suppliers-api
- collection_type: open
  name: Workday Financials Workday Cash Management Account Reconciliations Trial Balances API
  slug: open-workday-financials-trial-balances-api
common:
- group: commercial
  href: https://artifacts.apis.io/workday-financials/plans/workday-financials-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workday-financials-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/workday-financials/finops/workday-financials-finops.yml
  title: ''
  type: FinOps
  url: finops/workday-financials-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.workday.com/
- group: other
  href: https://artifacts.apis.io/workday-financials/capabilities/workday-financials-capability-edges.yml
  title: Workday Financials Business Capability Map
  type: CapabilityMap
  url: capabilities/workday-financials-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/workday-financials/agentic-access/workday-financials-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workday-financials-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workday-financials/security/workday-financials-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workday-financials-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workday-financials/security/workday-financials-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workday-financials-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workday-financials/authentication/workday-financials-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workday-financials-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://newsroom.workday.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://community.workday.com/developer
- group: auth
  title: ''
  type: Authentication
  url: https://doc.workday.com/admin-guide/en-us/workday-web-services/wwsaas/authentication-and-authorization.html
- group: operate
  title: ''
  type: RateLimits
  url: https://doc.workday.com/admin-guide/en-us/workday-web-services/wwsaas/rate-limiting.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.workday.com/
- group: operate
  title: ''
  type: Support
  url: https://www.workday.com/en-us/company/latest/support.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workday.com/en-us/legal.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workday.com/en-us/privacy.html
- group: operate
  title: ''
  type: Contact
  url: https://www.workday.com/en-us/company/latest/contact-us.html
- group: design
  href: https://artifacts.apis.io/workday-financials/json-ld/workday-financials-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/workday-financials-context.jsonld
- group: docs
  href: https://artifacts.apis.io/workday-financials/json-schema/workday-financials-journal-entry-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/workday-financials-journal-entry-schema.json
- group: docs
  href: https://artifacts.apis.io/workday-financials/json-schema/workday-financials-supplier-invoice-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/workday-financials-supplier-invoice-schema.json
- group: design
  href: https://artifacts.apis.io/workday-financials/rules/workday-financials-rules.yml
  title: ''
  type: SpectralRules
  url: rules/workday-financials-rules.yml
- group: design
  href: https://artifacts.apis.io/workday-financials/vocabulary/workday-financials-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/workday-financials-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/workday-financials/privacy/workday-financials-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workday-financials-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workday-financials/compliance/workday-financials-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workday-financials-compliance.yml
created: '2024-01-01'
description: Workday Financials is a cloud-based financial management system that provides comprehensive solutions for accounting, procurement, expenses, and financial reporting.
examples:
- key_count: 2
  name: Workday Financials Execute Report Example
  slug: workday-financials-execute-report-example
- key_count: 2
  name: Workday Financials List Ledger Accounts Example
  slug: workday-financials-list-ledger-accounts-example
finops:
- has_sources: true
  method: generated
  name: Workday Financials Finops
  primary_unit: ''
  service_category: Cloud ERP
  slug: workday-financials-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/workday-financials.png
json_schemas:
- name: AccountingJournal
  property_count: 4
  slug: workday-financials-accountingjournal
- name: AccountingPeriod
  property_count: 7
  slug: workday-financials-accountingperiod
- name: AccountReconciliation
  property_count: 9
  slug: workday-financials-accountreconciliation
- name: Address
  property_count: 6
  slug: workday-financials-address
- name: AuditLogEntry
  property_count: 9
  slug: workday-financials-auditlogentry
- name: BankAccount
  property_count: 10
  slug: workday-financials-bankaccount
- name: BankAccountRef
  property_count: 2
  slug: workday-financials-bankaccountref
- name: BankTransaction
  property_count: 7
  slug: workday-financials-banktransaction
- name: BillingSchedule
  property_count: 6
  slug: workday-financials-billingschedule
- name: CashForecast
  property_count: 7
  slug: workday-financials-cashforecast
- name: CashPosition
  property_count: 8
  slug: workday-financials-cashposition
- name: Company
  property_count: 5
  slug: workday-financials-company
- name: CompanyRef
  property_count: 2
  slug: workday-financials-companyref
- name: ContractRef
  property_count: 2
  slug: workday-financials-contractref
- name: CostCenter
  property_count: 5
  slug: workday-financials-costcenter
- name: CostCenterRef
  property_count: 2
  slug: workday-financials-costcenterref
- name: CurrencyRef
  property_count: 2
  slug: workday-financials-currencyref
- name: CustomerInvoice
  property_count: 9
  slug: workday-financials-customerinvoice
- name: CustomerRef
  property_count: 2
  slug: workday-financials-customerref
- name: CustomReport
  property_count: 7
  slug: workday-financials-customreport
- name: ExpenseItem
  property_count: 8
  slug: workday-financials-expenseitem
- name: ExpenseItemCreate
  property_count: 6
  slug: workday-financials-expenseitemcreate
- name: ExpensePolicy
  property_count: 6
  slug: workday-financials-expensepolicy
- name: ExpenseReport
  property_count: 10
  slug: workday-financials-expensereport
- name: ExpenseReportCreate
  property_count: 4
  slug: workday-financials-expensereportcreate
- name: ExpenseReportUpdate
  property_count: 2
  slug: workday-financials-expensereportupdate
- name: GoodsReceipt
  property_count: 5
  slug: workday-financials-goodsreceipt
- name: Workday Journal Entry
  property_count: 14
  slug: workday-financials-journal-entry
- name: JournalEntry
  property_count: 14
  slug: workday-financials-journalentry
- name: JournalEntryCreate
  property_count: 5
  slug: workday-financials-journalentrycreate
- name: JournalLine
  property_count: 5
  slug: workday-financials-journalline
- name: LedgerAccount
  property_count: 7
  slug: workday-financials-ledgeraccount
- name: LedgerAccountRef
  property_count: 2
  slug: workday-financials-ledgeraccountref
- name: Payment
  property_count: 9
  slug: workday-financials-payment
- name: PerformanceObligation
  property_count: 6
  slug: workday-financials-performanceobligation
- name: PeriodRef
  property_count: 2
  slug: workday-financials-periodref
- name: PurchaseOrder
  property_count: 8
  slug: workday-financials-purchaseorder
- name: PurchaseOrderLine
  property_count: 7
  slug: workday-financials-purchaseorderline
- name: PurchaseOrderRef
  property_count: 2
  slug: workday-financials-purchaseorderref
- name: PurchaseRequisition
  property_count: 9
  slug: workday-financials-purchaserequisition
- name: PurchaseRequisitionCreate
  property_count: 4
  slug: workday-financials-purchaserequisitioncreate
- name: Receipt
  property_count: 5
  slug: workday-financials-receipt
- name: ReceiptRef
  property_count: 2
  slug: workday-financials-receiptref
- name: ReportColumn
  property_count: 3
  slug: workday-financials-reportcolumn
- name: ReportDefinition
  property_count: 7
  slug: workday-financials-reportdefinition
- name: ReportExecutionRequest
  property_count: 1
  slug: workday-financials-reportexecutionrequest
- name: ReportPrompt
  property_count: 5
  slug: workday-financials-reportprompt
- name: ReportResult
  property_count: 5
  slug: workday-financials-reportresult
- name: RequisitionLineCreate
  property_count: 4
  slug: workday-financials-requisitionlinecreate
- name: RevenueContract
  property_count: 10
  slug: workday-financials-revenuecontract
- name: RevenueRecognitionEvent
  property_count: 6
  slug: workday-financials-revenuerecognitionevent
- name: RevenueSchedule
  property_count: 6
  slug: workday-financials-revenueschedule
- name: Workday Supplier Invoice
  property_count: 15
  slug: workday-financials-supplier-invoice
- name: Supplier
  property_count: 8
  slug: workday-financials-supplier
- name: SupplierContract
  property_count: 7
  slug: workday-financials-suppliercontract
- name: SupplierInvoice
  property_count: 9
  slug: workday-financials-supplierinvoice
- name: SupplierRef
  property_count: 2
  slug: workday-financials-supplierref
- name: SupplierShortRef
  property_count: 2
  slug: workday-financials-suppliershortref
- name: TrialBalanceEntry
  property_count: 7
  slug: workday-financials-trialbalanceentry
- name: WorkerRef
  property_count: 2
  slug: workday-financials-workerref
json_structures:
- name: Workday Financials Ledger Account Structure
  property_count: 0
  slug: workday-financials-ledger-account-structure
- name: Workday Financials Structure
  property_count: 0
  slug: workday-financials-structure
jsonld:
- class_count: 0
  name: Workday Financials Context
  property_count: 13
  slug: workday-financials-context
layout: provider
modified: '2026-05-19'
name: Workday Financials
nav: Providers
network: true
overview: 'Workday Financials publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Account Reconciliations API, Accounting Journals API, Accounting Periods API, and 29 more. Tagged areas include Accounting, Cloud ERP, Financial Management, and Procurement.


  The Workday Financials catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Workday Financials'' developer surface includes authentication, engineering blog, support, and 21 more developer resources.'
plans:
- name: Workday Financials Plans Pricing
  plan_count: 1
  slug: workday-financials-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Workday Financials Rate Limits
  slug: workday-financials-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Workday Financials — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: workday-financials-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Workday Financials API Rules
  rule_count: 12
  severity_counts:
    error: 5
    hint: 1
    info: 0
    warn: 6
  slug: workday-financials-rules
score:
  band: thin
  composite: 36.5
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
    base: 35.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.53
  coverage:
    artifact_dirs: 21
    catalog_earned: 51.0
    catalog_earned_first_party: 0.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 27.3
    contract_quality: 64.4
    developer_ergonomics: 11.6
    discoverability: 53.6
    operational_transparency: 11.9
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 32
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
screenshot: https://apis.io/screenshots/workday-financials/workday-financials-2026-06-20T201558.png
security:
- kind: authentication
  name: Workday Financials Authentication
  slug: workday-financials-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Workday Financials Domain Security
  slug: workday-financials-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Workday Financials Trust Center
  slug: workday-financials-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, GDPR
slug: workday-financials
tags:
- Accounting
- Cloud ERP
- Financial Management
- Procurement
website: https://www.workday.com/
---
