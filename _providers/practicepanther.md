---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 0
  name: PracticePanther Agentic Access
  operation_count: 107
  slug: practicepanther-agentic-access
  summary_line: 107 operations · 53 acting
api_count: 1
apis:
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The Account API from PracticePanther — 2 operation(s) for account.
  name: PracticePanther Account API
  phrasing_intents:
  - id: Account_GetAccount
    intent: Get an account (contact)
    question: How do I look up a client account by its GUID?
  - id: Account_GetAccounts
    intent: List accounts (contacts)
    question: Which client accounts can I see?
  - id: Account_PutAccount
    intent: Update an account (contact)
    question: How do I change the currency or website on an existing account?
  - id: Account_PostAccount
    intent: Create an account (contact)
    question: How do I add a new client account?
  - id: Account_DeleteAccount
    intent: Delete an account (mark as deleted)
    question: How do I mark a client account as deleted?
  phrasing_ops: 5
  slug: practicepanther-account-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The AccountingSnapshot API from PracticePanther — 1 operation(s) for accountingsnapshot.
  name: PracticePanther AccountingSnapshot API
  phrasing_intents:
  - id: AccountingSnapshot_GetSnapshot
    intent: Get a tenant's accounting snapshot
    question: What does the current accounting snapshot look like for my tenant?
  - id: AccountingSnapshot_GenerateSnapshot
    intent: Generate a new accounting snapshot for a tenant
    question: How do I create a fresh accounting snapshot for a tenant?
  phrasing_ops: 2
  slug: practicepanther-accountingsnapshot-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The Activity API from PracticePanther — 2 operation(s) for activity.
  name: PracticePanther Activity API
  phrasing_intents:
  - id: Activity_GetActivity
    intent: Get one task, event, email or call
    question: How do I look up a single activity by its GUID?
  - id: Activity_GetActivities
    intent: List tasks, events, emails and calls
    question: What tasks, events, emails and calls exist in my practice?
  - id: Activity_PutActivity
    intent: Update an existing activity
    question: How do I edit a task or event that already exists?
  - id: Activity_PostActivity
    intent: Create a task, event, email or call
    question: How do I create a new task or event for a client?
  - id: Activity_DeleteActivity
    intent: Mark an activity as deleted
    question: How do I delete a task or event from the practice?
  phrasing_ops: 5
  slug: practicepanther-activity-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The Expense API from PracticePanther — 2 operation(s) for expense.
  name: PracticePanther Expense API
  phrasing_intents:
  - id: Expense_GetExpense
    intent: Get one expense
    question: How do I look up a single expense by its ID?
  - id: Expense_GetExpenses
    intent: List all expenses
    question: Which expenses have I recorded?
  - id: Expense_PutExpense
    intent: Update an existing expense
    question: How do I change an expense I already recorded?
  - id: Expense_PostExpense
    intent: Record a new expense
    question: How do I record a new expense for a client?
  - id: Expense_DeleteExpense
    intent: Delete an expense
    question: How do I delete an expense I no longer need?
  phrasing_ops: 5
  slug: practicepanther-expense-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The IntegrationBulkContactLookup API from PracticePanther — 2 operation(s) for integrationbulkcontactlookup.
  name: PracticePanther IntegrationBulkContactLookup API
  phrasing_intents:
  - id: IntegrationBulkContactLookup_Test
    intent: Test the bulk contact lookup integration
    question: Is the bulk contact lookup integration working?
  - id: IntegrationBulkContactLookup_BulkLookup
    intent: Look up many contacts by email at once
    question: How do I find several contacts in Practice Panther by their email addresses in one call?
  phrasing_ops: 2
  slug: practicepanther-integrationbulkcontactlookup-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The IntegrationContacts API from PracticePanther — 2 operation(s) for integrationcontacts.
  name: PracticePanther IntegrationContacts API
  phrasing_intents:
  - id: IntegrationContacts_Search
    intent: Search integration contacts
    question: How do I find a contact in Practice Panther by name?
  - id: IntegrationContacts_GetById
    intent: Get an integration contact
    question: How do I look up one integration contact by ID?
  phrasing_ops: 2
  slug: practicepanther-integrationcontacts-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The Invoice API from PracticePanther — 2 operation(s) for invoice.
  name: PracticePanther Invoice API
  phrasing_intents:
  - id: Invoice_GetInvoice
    intent: Get one invoice
    question: How do I fetch a single invoice by its ID?
  - id: Invoice_GetInvoices
    intent: List all invoices
    question: Which invoices can I see across my whole account?
  - id: Invoice_DeleteInvoice
    intent: Delete an invoice
    question: How do I mark an invoice as deleted?
  phrasing_ops: 3
  slug: practicepanther-invoice-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The Item API from PracticePanther — 2 operation(s) for item.
  name: PracticePanther Item API
  phrasing_intents:
  - id: Item_GetItem
    intent: Get an item
    question: What is the sale price of a specific item?
  - id: Item_GetItems
    intent: List all items
    question: What items are set up in Practice Panther?
  - id: Item_PutItem
    intent: Update an existing item
    question: How do I change the sale price of an item I already have?
  - id: Item_PostItem
    intent: Create a new item
    question: How do I add a new item to Practice Panther?
  - id: Item_DeleteItem
    intent: Delete an item
    question: How do I remove an item I no longer use?
  phrasing_ops: 5
  slug: practicepanther-item-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The Payment API from PracticePanther — 2 operation(s) for payment.
  name: PracticePanther Payment API
  phrasing_intents:
  - id: Payment_GetPayment
    intent: Get a payment
    question: How do I look up one payment by its ID?
  - id: Payment_GetPayments
    intent: List payments
    question: Which payments have been recorded in Practice Panther?
  - id: Payment_PostPayment
    intent: Record a payment
    question: How do I record a client's payment for an invoice?
  - id: Payment_DeletePayment
    intent: Delete a payment
    question: How do I delete a payment I recorded by mistake?
  phrasing_ops: 4
  slug: practicepanther-payment-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The Project API from PracticePanther — 2 operation(s) for project.
  name: PracticePanther Project API
  phrasing_intents:
  - id: Project_GetProject
    intent: Get a project (matter)
    question: How do I look up one matter by its GUID?
  - id: Project_GetProjects
    intent: List projects (matters)
    question: Which matters can I see as a user?
  - id: Project_PutProject
    intent: Update a project (matter)
    question: How do I change the hourly rate on an existing matter?
  - id: Project_PostProject
    intent: Create a project (matter)
    question: How do I open a new matter for a client?
  - id: Project_DeleteProject
    intent: Delete a project (matter)
    question: How do I delete a matter?
  phrasing_ops: 5
  slug: practicepanther-project-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The Relationship API from PracticePanther — 2 operation(s) for relationship.
  name: PracticePanther Relationship API
  phrasing_intents:
  - id: Relationship_GetRelationship
    intent: Get a contact relationship
    question: How do I look up the relationship between two contacts?
  - id: Relationship_GetRelationships
    intent: List contact relationships
    question: Which relationships exist between my contacts?
  - id: Relationship_PutRelationship
    intent: Update a contact relationship
    question: How do I change the name of an existing contact relationship?
  - id: Relationship_PostRelationship
    intent: Create a contact relationship
    question: How do I link a contact to a project with a relationship?
  - id: Relationship_DeleteRelationship
    intent: Delete a contact relationship
    question: How do I remove a relationship between two contacts?
  phrasing_ops: 5
  slug: practicepanther-relationship-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The Tag API from PracticePanther — 1 operation(s) for tag.
  name: PracticePanther Tag API
  phrasing_intents:
  - id: Tag_GetTags
    intent: List all tags
    question: What tags are defined in Practice Panther?
  phrasing_ops: 1
  slug: practicepanther-tag-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The User API from PracticePanther — 1 operation(s) for user.
  name: PracticePanther User API
  phrasing_intents:
  - id: User_GetUsers
    intent: List all users
    question: How do I get a list of every user in Practice Panther?
  phrasing_ops: 1
  slug: practicepanther-user-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1AccountPayeeSettings API from PracticePanther — 1 operation(s) for v1accountpayeesettings.
  name: PracticePanther V1AccountPayeeSettings API
  phrasing_intents:
  - id: V1AccountPayeeSettings_Get
    intent: Get an account's payee settings
    question: What payee settings are configured for a practice account?
  phrasing_ops: 1
  slug: practicepanther-v1accountpayeesettings-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1AccountsDropdown API from PracticePanther — 1 operation(s) for v1accountsdropdown.
  name: PracticePanther V1AccountsDropdown API
  phrasing_intents:
  - id: V1AccountsDropdown_GetAsync
    intent: List client accounts for a dropdown
    question: Which client accounts can I pick from a dropdown in the app?
  phrasing_ops: 1
  slug: practicepanther-v1accountsdropdown-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1AllPaymentsGrid API from PracticePanther — 2 operation(s) for v1allpaymentsgrid.
  name: PracticePanther V1AllPaymentsGrid API
  phrasing_intents:
  - id: V1AllPaymentsGrid_GetPaymentsStats
    intent: Get totals for the payments grid
    question: How much money has been paid into trust accounts this month?
  - id: V1AllPaymentsGrid_GetPayments
    intent: List payments in the payments grid
    question: Which payments have been made to a particular payee?
  phrasing_ops: 2
  slug: practicepanther-v1allpaymentsgrid-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1AnyPaymentsBulk API from PracticePanther — 3 operation(s) for v1anypaymentsbulk.
  name: PracticePanther V1AnyPaymentsBulk API
  phrasing_intents:
  - id: V1AnyPaymentsBulk_DepositSlipPaymentsUpdate
    intent: Set deposit slip status for payments
    question: How do I mark several payments as having a deposit slip printed?
  - id: V1AnyPaymentsBulk_MakePaymentsAvailableForDepositSlips
    intent: Make payments available for deposit slips
    question: How do I make a batch of payments eligible for deposit slips?
  - id: V1AnyPaymentsBulk_MakePaymentAvailableForDepositSlips
    intent: Make one payment available for deposit slips
    question: How do I make a single payment eligible for deposit slips?
  phrasing_ops: 3
  slug: practicepanther-v1anypaymentsbulk-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1BankAccount API from PracticePanther — 4 operation(s) for v1bankaccount.
  name: PracticePanther V1BankAccount API
  phrasing_intents:
  - id: V1BankAccount_Get
    intent: Get a bank account
    question: How do I look up one bank account by its GUID?
  - id: V1BankAccount_GetPaymentsStats
    intent: Get payment stats for a bank account
    question: What are the total payments and totals for a bank account?
  - id: V1BankAccount_GetPayments
    intent: List payments on a bank account
    question: Which payments have been posted to a bank account?
  - id: V1BankAccount_GetBankAccounts
    intent: List a tenant's bank accounts
    question: Which bank accounts does a tenant have?
  phrasing_ops: 4
  slug: practicepanther-v1bankaccount-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1BankAccountsDropdown API from PracticePanther — 1 operation(s) for v1bankaccountsdropdown.
  name: PracticePanther V1BankAccountsDropdown API
  phrasing_intents:
  - id: V1BankAccountsDropdown_Get
    intent: List bank accounts for a dropdown
    question: Which bank accounts can I pick from in the dropdown?
  phrasing_ops: 1
  slug: practicepanther-v1bankaccountsdropdown-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1BarReportGrid API from PracticePanther — 1 operation(s) for v1barreportgrid.
  name: PracticePanther V1BarReportGrid API
  phrasing_intents:
  - id: V1BarReportGrid_GetLineItems
    intent: Get time and billing lines for the bar report
    question: How do I pull time and billing lines for the bar report grid?
  phrasing_ops: 1
  slug: practicepanther-v1barreportgrid-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1ChartOfAccountsDropdown API from PracticePanther — 1 operation(s) for v1chartofaccountsdropdown.
  name: PracticePanther V1ChartOfAccountsDropdown API
  phrasing_intents:
  - id: V1ChartOfAccountsDropdown_Get
    intent: Get a chart of accounts dropdown
    question: What account codes and names can I pick from for a new transaction?
  phrasing_ops: 1
  slug: practicepanther-v1chartofaccountsdropdown-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1ContactPayments API from PracticePanther — 3 operation(s) for v1contactpayments.
  name: PracticePanther V1ContactPayments API
  phrasing_intents:
  - id: V1ContactPayments_Create
    intent: Record a contact payment
    question: How do I record a payment a client made to a contact?
  - id: V1ContactPayments_UpdateReconcilationStatus
    intent: Mark a contact payment reconciled
    question: How do I mark a contact payment as reconciled?
  - id: V1ContactPayments_UpdateCheckIsPrinted
    intent: Mark a contact payment check as printed
    question: How do I mark a check on a contact payment as printed?
  - id: V1ContactPayments_SyncContactPaymentToTrustbooks
    intent: Sync a contact payment to TrustBooks
    question: How do I push a contact payment into TrustBooks?
  phrasing_ops: 4
  slug: practicepanther-v1contactpayments-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1DepositSlips API from PracticePanther — 3 operation(s) for v1depositslips.
  name: PracticePanther V1DepositSlips API
  phrasing_intents:
  - id: V1DepositSlips_GetAll
    intent: List deposit slips
    question: Which checks have been deposited into a bank account this month?
  - id: V1DepositSlips_Delete
    intent: Delete deposit slips
    question: Can I delete all deposit slips for a tenant?
  - id: V1DepositSlips_Get
    intent: Get a deposit slip
    question: Who received the funds on a specific deposit slip?
  - id: V1DepositSlips_Update
    intent: Change a deposit slip
    question: Can I change the bank account on a deposit slip?
  - id: V1DepositSlips_Create
    intent: Create a deposit slip
    question: How do I record a deposit of checks into a bank account?
  phrasing_ops: 5
  slug: practicepanther-v1depositslips-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1DepositSlipsPayments API from PracticePanther — 2 operation(s) for v1depositslipspayments.
  name: PracticePanther V1DepositSlipsPayments API
  phrasing_intents:
  - id: V1DepositSlipsPayments_PaymentsAvailableForDepositSlip
    intent: List payments eligible for a deposit slip
    question: Which payments are still available to put on a deposit slip?
  - id: V1DepositSlipsPayments_PaymentsForDepositSlip
    intent: Get payments on a deposit slip
    question: What payments are on a particular deposit slip?
  phrasing_ops: 2
  slug: practicepanther-v1depositslipspayments-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1DepositSlipsPdf API from PracticePanther — 1 operation(s) for v1depositslipspdf.
  name: PracticePanther V1DepositSlipsPdf API
  phrasing_intents:
  - id: V1DepositSlipsPdf_Download
    intent: Download a deposit slip PDF
    question: Can I download a deposit slip as a PDF for a bank deposit?
  phrasing_ops: 1
  slug: practicepanther-v1depositslipspdf-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1FirmPayments API from PracticePanther — 6 operation(s) for v1firmpayments.
  name: PracticePanther V1FirmPayments API
  phrasing_intents:
  - id: V1FirmPayments_Get
    intent: Get a firm payment
    question: How do I look up a firm payment by its GUID?
  - id: V1FirmPayments_Delete
    intent: Delete a firm payment
    question: How do I remove a trust account payment?
  - id: V1FirmPayments_UpdateReconcilationStatus
    intent: Mark a firm payment as reconciled
    question: How do I mark a trust payment as reconciled?
  - id: V1FirmPayments_GetTransfer
    intent: Get a firm payment transfer
    question: How do I look up a firm payment transfer?
  - id: V1FirmPayments_UpdateTransfer
    intent: Record a firm payment transfer
    question: How do I record a transfer between trust accounts?
  - id: V1FirmPayments_Create
    intent: Create a firm payment
    question: How do I create a trust account payment?
  - id: V1FirmPayments_Update
    intent: Update a firm payment
    question: How do I edit an existing firm payment?
  - id: V1FirmPayments_SyncFirmPaymentsToTrustbooks
    intent: Sync a firm payment to TrustBooks
    question: How do I push a firm payment to TrustBooks?
  phrasing_ops: 11
  slug: practicepanther-v1firmpayments-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1InvoiceProcessingTracker API from PracticePanther — 2 operation(s) for v1invoiceprocessingtracker.
  name: PracticePanther V1InvoiceProcessingTracker API
  phrasing_intents:
  - id: V1InvoiceProcessingTracker_GetAsync
    intent: Get a matter's invoice processing tracker
    question: Has a matter's invoices been processed yet?
  - id: V1InvoiceProcessingTracker_PostAsync
    intent: Track invoice processing for a matter
    question: How do I record that a matter's invoices have been processed?
  - id: V1InvoiceProcessingTracker_DeleteAsync
    intent: Clear the invoice processing tracker
    question: Can I clear the invoice processing tracker for a tenant?
  phrasing_ops: 3
  slug: practicepanther-v1invoiceprocessingtracker-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1Me API from PracticePanther — 1 operation(s) for v1me.
  name: PracticePanther V1Me API
  phrasing_intents:
  - id: V1Me_Get
    intent: Get the current user
    question: Who am I logged in as on Practice Panther?
  phrasing_ops: 1
  slug: practicepanther-v1me-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1MergeFields API from PracticePanther — 1 operation(s) for v1mergefields.
  name: PracticePanther V1MergeFields API
  phrasing_intents:
  - id: V1MergeFields_GetMergeFields
    intent: List merge fields for a tenant
    question: What merge fields are available for a tenant?
  - id: V1MergeFields_MergeHtmlDocument
    intent: Render a legacy HTML document with merge fields
    question: How do I render an old Word or HTML template with merge fields in one call?
  phrasing_ops: 2
  slug: practicepanther-v1mergefields-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1PaymentGridColumns API from PracticePanther — 1 operation(s) for v1paymentgridcolumns.
  name: PracticePanther V1PaymentGridColumns API
  phrasing_intents:
  - id: V1PaymentGridColumns_GetColumns
    intent: Get the payment grid columns
    question: Which columns appear in the payment grid for a bank account type?
  phrasing_ops: 1
  slug: practicepanther-v1paymentgridcolumns-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1PaymentMethodDropdown API from PracticePanther — 1 operation(s) for v1paymentmethoddropdown.
  name: PracticePanther V1PaymentMethodDropdown API
  phrasing_intents:
  - id: V1PaymentMethodDropdown_Get
    intent: List payment methods for a payment page
    question: Which saved cards and bank accounts can a client choose from on a payment page?
  phrasing_ops: 1
  slug: practicepanther-v1paymentmethoddropdown-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1PrintChecksPdf API from PracticePanther — 1 operation(s) for v1printcheckspdf.
  name: PracticePanther V1PrintChecksPdf API
  phrasing_intents:
  - id: V1PrintChecksPdf_Download
    intent: Print checks as a PDF
    question: How do I print a batch of checks as a PDF?
  phrasing_ops: 1
  slug: practicepanther-v1printcheckspdf-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1SignatureRequest API from PracticePanther — 1 operation(s) for v1signaturerequest.
  name: PracticePanther V1SignatureRequest API
  phrasing_intents:
  - id: V1SignatureRequest_CreateSignatureRequest
    intent: Request a signature on a document
    question: How do I ask someone to sign a document through the v1 API?
  phrasing_ops: 1
  slug: practicepanther-v1signaturerequest-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1SiteWideBanner API from PracticePanther — 1 operation(s) for v1sitewidebanner.
  name: PracticePanther V1SiteWideBanner API
  phrasing_intents:
  - id: V1SiteWideBanner_GetSiteWideBanner
    intent: Get the site-wide banner
    question: What banner is shown site-wide to all users?
  phrasing_ops: 1
  slug: practicepanther-v1sitewidebanner-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The V1TrustbooksOnboardingNotifications API from PracticePanther — 1 operation(s) for v1trustbooksonboardingnotifications.
  name: PracticePanther V1TrustbooksOnboardingNotifications API
  phrasing_intents:
  - id: V1TrustbooksOnboardingNotifications_Post
    intent: Send a trustbook onboarding notification
    question: How do I notify a client that their trustbook onboarding is ready?
  phrasing_ops: 1
  slug: practicepanther-v1trustbooksonboardingnotifications-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The Custom Field API from PracticePanther — 1 operation(s) for custom field.
  name: PracticePanther Custom Field API
  phrasing_intents:
  - id: CustomField_GetCustomFields
    intent: List custom fields for an object
    question: What custom fields are available for contacts or projects?
  phrasing_ops: 1
  slug: practicepanther-custom-field-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The Email Template API from PracticePanther — 1 operation(s) for email template.
  name: PracticePanther Email Template API
  phrasing_intents:
  - id: EmailTemplate_Post
    intent: Create an email template
    question: How do I save a reusable email template for clients?
  phrasing_ops: 1
  slug: practicepanther-email-template-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The Sales tax API from PracticePanther — 2 operation(s) for sales tax.
  name: PracticePanther Sales tax API
  phrasing_intents:
  - id: SalesTax_GetSalesTax
    intent: Get a sales tax rate
    question: What is the rate of a specific sales tax?
  - id: SalesTax_GetSalesTaxs
    intent: List sales tax rates
    question: Which sales tax rates are available to me?
  - id: SalesTax_PutSalesTax
    intent: Update a sales tax rate
    question: How do I change an existing sales tax rate?
  - id: SalesTax_PostSalesTax
    intent: Create a sales tax rate
    question: How do I add a new sales tax rate?
  - id: SalesTax_DeleteSalesTax
    intent: Delete a sales tax rate
    question: How do I remove a sales tax rate?
  phrasing_ops: 5
  slug: practicepanther-sales-tax-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The Time entry API from PracticePanther — 2 operation(s) for time entry.
  name: PracticePanther Time entry API
  phrasing_intents:
  - id: TimeEntry_GetTimeEntry
    intent: Get one time entry
    question: Can I look up a single time entry by its GUID?
  - id: TimeEntry_GetTimeEntries
    intent: List time entries
    question: Which time entries have I logged?
  - id: TimeEntry_PutTimeEntry
    intent: Update a time entry
    question: Can I change the hours or rate on an existing time entry?
  - id: TimeEntry_PostTimeEntry
    intent: Create a time entry
    question: How do I log a new time entry for a client?
  - id: TimeEntry_DeleteTimeEntry
    intent: Delete a time entry
    question: Can I delete a time entry I recorded by mistake?
  phrasing_ops: 5
  slug: practicepanther-time-entry-api
- baseURL: https://app.practicepanther.com
  baseurl_source: declared
  description: The v1 - Expenses API from PracticePanther — 1 operation(s) for v1 - expenses.
  name: PracticePanther v1 - Expenses API
  phrasing_intents:
  - id: V1Expenses_Create
    intent: Record a new expense
    question: How do I log a new expense for a client?
  phrasing_ops: 1
  slug: practicepanther-v1-expenses-api
artifact_total: 110
collections:
- collection_type: open
  name: Legacy API (v1) Account API
  slug: open-practicepanther-account-api
- collection_type: open
  name: Legacy API (v1) Account AccountingSnapshot API
  slug: open-practicepanther-accountingsnapshot-api
- collection_type: open
  name: Legacy API (v1) Account Activity API
  slug: open-practicepanther-activity-api
- collection_type: open
  name: Legacy API (v1) Account CustomField API
  slug: open-practicepanther-customfield-api
- collection_type: open
  name: Legacy API (v1) Account EmailTemplate API
  slug: open-practicepanther-emailtemplate-api
- collection_type: open
  name: Legacy API (v1) Account Expense API
  slug: open-practicepanther-expense-api
- collection_type: open
  name: Legacy API (v1) Account IntegrationBulkContactLookup API
  slug: open-practicepanther-integrationbulkcontactlookup-api
- collection_type: open
  name: Legacy API (v1) Account IntegrationContacts API
  slug: open-practicepanther-integrationcontacts-api
- collection_type: open
  name: Legacy API (v1) Account Invoice API
  slug: open-practicepanther-invoice-api
- collection_type: open
  name: Legacy API (v1) Account Item API
  slug: open-practicepanther-item-api
- collection_type: open
  name: Legacy API (v1) Account Payment API
  slug: open-practicepanther-payment-api
- collection_type: open
  name: Legacy API (v1) Account Project API
  slug: open-practicepanther-project-api
- collection_type: open
  name: Legacy API (v1) Account Relationship API
  slug: open-practicepanther-relationship-api
- collection_type: open
  name: Legacy API (v1) Account SalesTax API
  slug: open-practicepanther-salestax-api
- collection_type: open
  name: Legacy API (v1) Account Tag API
  slug: open-practicepanther-tag-api
- collection_type: open
  name: Legacy API (v1) Account TimeEntry API
  slug: open-practicepanther-timeentry-api
- collection_type: open
  name: Legacy API (v1) Account User API
  slug: open-practicepanther-user-api
- collection_type: open
  name: Legacy API (v1) Account V1AccountPayeeSettings API
  slug: open-practicepanther-v1accountpayeesettings-api
- collection_type: open
  name: Legacy API (v1) Account V1AccountsDropdown API
  slug: open-practicepanther-v1accountsdropdown-api
- collection_type: open
  name: Legacy API (v1) Account V1AllPaymentsGrid API
  slug: open-practicepanther-v1allpaymentsgrid-api
- collection_type: open
  name: Legacy API (v1) Account V1AnyPaymentsBulk API
  slug: open-practicepanther-v1anypaymentsbulk-api
- collection_type: open
  name: Legacy API (v1) Account V1BankAccount API
  slug: open-practicepanther-v1bankaccount-api
- collection_type: open
  name: Legacy API (v1) Account V1BankAccountsDropdown API
  slug: open-practicepanther-v1bankaccountsdropdown-api
- collection_type: open
  name: Legacy API (v1) Account V1BarReportGrid API
  slug: open-practicepanther-v1barreportgrid-api
- collection_type: open
  name: Legacy API (v1) Account V1ChartOfAccountsDropdown API
  slug: open-practicepanther-v1chartofaccountsdropdown-api
- collection_type: open
  name: Legacy API (v1) Account V1ContactPayments API
  slug: open-practicepanther-v1contactpayments-api
- collection_type: open
  name: Legacy API (v1) Account V1DepositSlips API
  slug: open-practicepanther-v1depositslips-api
- collection_type: open
  name: Legacy API (v1) Account V1DepositSlipsPayments API
  slug: open-practicepanther-v1depositslipspayments-api
- collection_type: open
  name: Legacy API (v1) Account V1DepositSlipsPdf API
  slug: open-practicepanther-v1depositslipspdf-api
- collection_type: open
  name: Legacy API (v1) Account V1Expenses API
  slug: open-practicepanther-v1expenses-api
- collection_type: open
  name: Legacy API (v1) Account V1FirmPayments API
  slug: open-practicepanther-v1firmpayments-api
- collection_type: open
  name: Legacy API (v1) Account V1InvoiceProcessingTracker API
  slug: open-practicepanther-v1invoiceprocessingtracker-api
- collection_type: open
  name: Legacy API (v1) Account V1Me API
  slug: open-practicepanther-v1me-api
- collection_type: open
  name: Legacy API (v1) Account V1MergeFields API
  slug: open-practicepanther-v1mergefields-api
- collection_type: open
  name: Legacy API (v1) Account V1PaymentGridColumns API
  slug: open-practicepanther-v1paymentgridcolumns-api
- collection_type: open
  name: Legacy API (v1) Account V1PaymentMethodDropdown API
  slug: open-practicepanther-v1paymentmethoddropdown-api
- collection_type: open
  name: Legacy API (v1) Account V1PrintChecksPdf API
  slug: open-practicepanther-v1printcheckspdf-api
- collection_type: open
  name: Legacy API (v1) Account V1SignatureRequest API
  slug: open-practicepanther-v1signaturerequest-api
- collection_type: open
  name: Legacy API (v1) Account V1SiteWideBanner API
  slug: open-practicepanther-v1sitewidebanner-api
- collection_type: open
  name: Legacy API (v1) Account V1TrustbooksOnboardingNotifications API
  slug: open-practicepanther-v1trustbooksonboardingnotifications-api
common:
- group: other
  href: https://artifacts.apis.io/practicepanther/capabilities/practicepanther-capability-edges.yml
  title: PracticePanther Business Capability Map
  type: CapabilityMap
  url: capabilities/practicepanther-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/practicepanther/agentic-access/practicepanther-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/practicepanther-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/practicepanther/security/practicepanther-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/practicepanther-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/practicepanther/authentication/practicepanther-authentication.yml
  title: ''
  type: Authentication
  url: authentication/practicepanther-authentication.yml
- group: auth
  href: https://artifacts.apis.io/practicepanther/scopes/practicepanther-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/practicepanther-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.practicepanther.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.practicepanther.com/en/collections/340699-api
- group: company
  title: ''
  type: Blog
  url: https://www.practicepanther.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.practicepanther.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://practicepanther.statuspage.io/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/practicepanther-law-practice-management-software
- group: other
  title: ''
  type: X
  url: https://x.com/practicepanther
- group: commercial
  href: https://artifacts.apis.io/practicepanther/plans/practicepanther-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/practicepanther-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/practicepanther/rate-limits/practicepanther-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/practicepanther-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/practicepanther/finops/practicepanther-finops.yml
  title: ''
  type: FinOps
  url: finops/practicepanther-finops.yml
- group: design
  href: https://artifacts.apis.io/practicepanther/vocabulary/practicepanther-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/practicepanther-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/practicepanther/json-ld/practicepanther-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/practicepanther-context.jsonld
created: '2026-06-13'
description: Cloud-based legal practice management with a REST API for managing cases, contacts, tasks, time tracking, billing, and trust accounting.
examples:
- key_count: 8
  name: PracticePanther Account Example
  slug: practicepanther-account-example
- key_count: 9
  name: PracticePanther Expense Example
  slug: practicepanther-expense-example
- key_count: 9
  name: PracticePanther Payment Example
  slug: practicepanther-payment-example
- key_count: 11
  name: PracticePanther Project Example
  slug: practicepanther-project-example
- key_count: 11
  name: PracticePanther Timeentry Example
  slug: practicepanther-timeentry-example
finops:
- has_sources: false
  method: generated
  name: PracticePanther Finops
  primary_unit: ''
  service_category: ''
  slug: practicepanther-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/practicepanther.png
json_schemas:
- name: Account
  property_count: 89
  slug: practicepanther-account
- name: Activity
  property_count: 70
  slug: practicepanther-activity
- name: Address
  property_count: 26
  slug: practicepanther-address
- name: Attachment
  property_count: 10
  slug: practicepanther-attachment
- name: BankAccount
  property_count: 37
  slug: practicepanther-bankaccount
- name: Contact
  property_count: 29
  slug: practicepanther-contact
- name: CustomField
  property_count: 24
  slug: practicepanther-customfield
- name: Expense
  property_count: 45
  slug: practicepanther-expense
- name: Payment
  property_count: 81
  slug: practicepanther-payment
- name: Project
  property_count: 71
  slug: practicepanther-project
- name: SaleDocument
  property_count: 84
  slug: practicepanther-saledocument
- name: Tag
  property_count: 17
  slug: practicepanther-tag
- name: TimeEntry
  property_count: 37
  slug: practicepanther-timeentry
- name: User
  property_count: 83
  slug: practicepanther-user
- name: Workflow
  property_count: 16
  slug: practicepanther-workflow
jsonld:
- class_count: 0
  name: Practicepanther Context
  property_count: 56
  slug: practicepanther-context
layout: provider
modified: '2026-06-13'
name: PracticePanther
nav: Providers
network: true
overview: 'PracticePanther publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 40 APIs, including Account API, AccountingSnapshot API, Activity API, and 37 more. Tagged areas include Legal, Law Practice Management, Case Management, Billing, and Trust Accounting.


  The PracticePanther catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PracticePanther''s developer surface includes authentication, documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: PracticePanther Plans Pricing
  plan_count: 8
  slug: practicepanther-plans-pricing
- name: PracticePanther Price Estimates
  plan_count: 0
  slug: practicepanther-price-estimates
random_paper: 37
rate_limits:
- limit_count: 0
  name: PracticePanther Rate Limits
  slug: practicepanther-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: PracticePanther — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: practicepanther-jsonschema-spectral-rules
scopes:
- name: PracticePanther Scopes
  scope_count: 1
  slug: practicepanther-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.42
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 23.5
    contract_quality: 56.5
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 36.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 40
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/practicepanther/practicepanther-2026-06-20T192035.png
security:
- kind: authentication
  name: PracticePanther Authentication
  slug: practicepanther-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: PracticePanther Domain Security
  slug: practicepanther-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: practicepanther
tags:
- Legal
- Law Practice Management
- Case Management
- Billing
- Trust Accounting
- Time Tracking
- Legal Tech
website: https://www.practicepanther.com/
---
