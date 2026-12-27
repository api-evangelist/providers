---
access_model:
  confidence: high
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: Puzzle Agentic Access
  operation_count: 91
  slug: puzzle-agentic-access
  summary_line: 91 operations · 37 acting
api_count: 2
apis:
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The Accounts API from Puzzle — 3 operation(s) for accounts.
  name: Puzzle Accounts API
  phrasing_intents:
  - id: createFinancialAccount
    intent: Create a financial account
    question: How do I add a new bank or card account to a company?
  - id: financialAccounts
    intent: List a company's financial accounts
    question: Which financial accounts does a company have?
  - id: createAccountBalance
    intent: Record a balance for a financial account
    question: How do I record a balance for a financial account?
  - id: balances
    intent: Get balances on a company's financial accounts
    question: What is the balance on a company's accounts on a given date?
  - id: ledgerAccount
    intent: Get a ledger account
    question: How do I look up one account in a company's chart of accounts?
  - id: listAccounts
    intent: List a company's chart of accounts
    question: What are the ledger accounts in a company's chart of accounts?
  phrasing_ops: 6
  slug: puzzle-accounts-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The Attachments API from Puzzle — 1 operation(s) for attachments.
  name: Puzzle Attachments API
  phrasing_intents:
  - id: createDocument
    intent: Attach a file to a bill, invoice or transaction
    question: How do I attach a scanned receipt to a bill?
  phrasing_ops: 1
  slug: puzzle-attachments-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The Bills API from Puzzle — 3 operation(s) for bills.
  name: Puzzle Bills API
  phrasing_intents:
  - id: billsApi
    intent: List a company's bills
    question: Which bills are still unpaid at my company?
  - id: createBillApi
    intent: Create a bill
    question: How do I record a new vendor bill?
  - id: billApi
    intent: Get a bill
    question: What are the details of one bill?
  - id: updateBillApi
    intent: Update a bill
    question: Can I change the due date on an existing bill?
  - id: updateBillStatusApi
    intent: Change a bill's status
    question: How do I mark a bill as paid?
  phrasing_ops: 5
  slug: puzzle-bills-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The Company API from Puzzle — 10 operation(s) for company.
  name: Puzzle Company API
  phrasing_intents:
  - id: createCompanyApi
    intent: Prefill onboarding for a new company
    question: How do I let a new customer skip a few onboarding steps?
  - id: companiesApi
    intent: List companies I have access to
    question: Which companies can I see?
  - id: company
    intent: Get a company
    question: What details are stored for one company?
  - id: createIntegrationConnection
    intent: Create an integration connection for a company
    question: How do I push data into Puzzle for a company?
  - id: disconnect
    intent: Disconnect a company
    question: How do I disconnect a company?
  - id: chartOfAccounts
    intent: Get a company's chart of accounts
    question: What accounts are in a company's chart of accounts?
  - id: classifications
    intent: List a company's classifications
    question: What classifications exist for a company?
  - id: createClassification
    intent: Create a classification for a company
    question: How do I add a new classification to a company?
  phrasing_ops: 11
  slug: puzzle-company-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The Customers API from Puzzle — 2 operation(s) for customers.
  name: Puzzle Customers API
  phrasing_intents:
  - id: customersApi
    intent: List a company's customers
    question: Which customers does a company have?
  - id: createCustomerApi
    intent: Create a customer
    question: How do I add a new customer to a company?
  - id: updateCustomerApi
    intent: Update a customer
    question: Can I change a customer's email or phone number?
  phrasing_ops: 3
  slug: puzzle-customers-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The Departments API from Puzzle — 1 operation(s) for departments.
  name: Puzzle Departments API
  phrasing_intents:
  - id: departments
    intent: List a company's departments
    question: What departments exist in a company?
  - id: createDepartment
    intent: Create a department
    question: How do I add a new department to a company?
  phrasing_ops: 2
  slug: puzzle-departments-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The Documents API from Puzzle — 1 operation(s) for documents.
  name: Puzzle Documents API
  phrasing_intents:
  - id: documentApi
    intent: Get documents for a bill, invoice or transaction
    question: Where are the documents attached to a bill or invoice?
  phrasing_ops: 1
  slug: puzzle-documents-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The Invoices API from Puzzle — 2 operation(s) for invoices.
  name: Puzzle Invoices API
  phrasing_intents:
  - id: invoicesApi
    intent: List a company's invoices
    question: Which invoices have been issued to a customer?
  - id: createInvoiceApi
    intent: Create an invoice
    question: How do I create an invoice for a customer?
  - id: invoiceApi
    intent: Get an invoice
    question: What are the details of one invoice?
  - id: updateInvoiceApi
    intent: Update an invoice
    question: How do I change the status of an existing invoice?
  phrasing_ops: 4
  slug: puzzle-invoices-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The Locations API from Puzzle — 1 operation(s) for locations.
  name: Puzzle Locations API
  phrasing_intents:
  - id: locations
    intent: List a company's locations
    question: Which locations does a company have?
  - id: createLocation
    intent: Create a company location
    question: How do I add a new location to a company?
  phrasing_ops: 2
  slug: puzzle-locations-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The Metrics API from Puzzle — 5 operation(s) for metrics.
  name: Puzzle Metrics API
  phrasing_intents:
  - id: expenseMetrics
    intent: Summarize a company's expenses over time
    question: How much has a company spent each month over a period?
  - id: categorizationMetrics
    intent: Summarize a company's spend by category
    question: How is a company's spending distributed across categories?
  - id: revenueMetrics
    intent: Summarize a company's revenue over time
    question: How much revenue has a company made each month?
  - id: employeeMetrics
    intent: Summarize a company's employees over time
    question: How has a company's headcount changed over time?
  - id: spendingMetrics
    intent: Summarize payroll and non-payroll spending
    question: What has a company spent on payroll versus other costs?
  - id: getMetrics
    intent: Get a company's derived finance metrics
    question: What is a company's cash balance, burn and runway?
  phrasing_ops: 6
  slug: puzzle-metrics-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The Onboarding API from Puzzle — 1 operation(s) for onboarding.
  name: Puzzle Onboarding API
  phrasing_intents:
  - id: initiatePrefilledOnboarding
    intent: Prefill onboarding with company details
    question: Can I pre-fill a new user's Puzzle onboarding with our company details?
  phrasing_ops: 1
  slug: puzzle-onboarding-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The Payroll API from Puzzle — 6 operation(s) for payroll.
  name: Puzzle Payroll API
  phrasing_intents:
  - id: workersList
    intent: List a company's employees and contractors
    question: Who are all the employees and contractors at my company?
  - id: createContractor
    intent: Add a contractor to a company
    question: How do I add a contractor to my company?
  - id: createEmployee
    intent: Add an employee to a company
    question: How do I hire a new employee for my company?
  - id: benefits
    intent: List a company's benefits
    question: What benefits does my company offer?
  - id: createBenefit
    intent: Add a company benefit
    question: How do I add a new benefit to my company?
  - id: createDetailedPayroll
    intent: Create a payroll with compensations
    question: How do I create a payroll that pays employees and contractors?
  - id: getPayroll
    intent: Get a single payroll
    question: How do I view one payroll's details?
  phrasing_ops: 7
  slug: puzzle-payroll-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The Products API from Puzzle — 2 operation(s) for products.
  name: Puzzle Products API
  phrasing_intents:
  - id: productsApi
    intent: List a company's products
    question: What products does a company offer?
  - id: createProductApi
    intent: Create a product for a company
    question: How do I add a new product to a company?
  - id: productApi
    intent: Get a company product
    question: How do I look up one product by ID?
  - id: updateProductApi
    intent: Update a company product
    question: Can I change the price of an existing product?
  phrasing_ops: 4
  slug: puzzle-products-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The Reports API from Puzzle — 7 operation(s) for reports.
  name: Puzzle Reports API
  phrasing_intents:
  - id: vendorSpendingReportApi
    intent: Get a company's vendor spending report
    question: How much has my company spent with vendors over a period?
  - id: financialStatements
    intent: Get a company's financial statements
    question: Can I get the income statement, balance sheet and cash activity report for a company in one request?
  - id: incomeStatementApi
    intent: Get a company's income statement
    question: What were a company's revenues and expenses over a period?
  - id: incomeStatementInteropFormatApi
    intent: Get an income statement in QuickBooks format
    question: Can I get the income statement in a format QuickBooks Online accepts?
  - id: balanceSheetStatementApi
    intent: Get a company's balance sheet
    question: What does a company's balance sheet look like for a period?
  - id: balanceSheetInteropFormatApi
    intent: Get a balance sheet in QuickBooks format
    question: Can I get the balance sheet in a format QuickBooks Online accepts?
  - id: cashActivityStatementApi
    intent: Get a company's cash activity statement
    question: How has a company's cash balance changed over a period?
  - id: getIncomeStatement
    intent: Get a real-time income statement
    question: Can I generate a profit and loss statement for a company in real time?
  phrasing_ops: 9
  slug: puzzle-reports-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The Requests API from Puzzle — 1 operation(s) for requests.
  name: Puzzle Requests API
  phrasing_intents:
  - id: requests
    intent: List requests in a company
    question: Which requests have been made in my company?
  - id: createRequests
    intent: Request category, documentation or message for a transaction
    question: How do I request a category or documentation for a transaction?
  phrasing_ops: 2
  slug: puzzle-requests-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The Tasks API from Puzzle — 2 operation(s) for tasks.
  name: Puzzle Tasks API
  phrasing_intents:
  - id: tasks
    intent: List a company's tasks
    question: What tasks are open for a company?
  - id: createTask
    intent: Create a task for a company
    question: How do I create a task for a transaction?
  - id: updateTask
    intent: Update a company task
    question: How do I mark a task done?
  phrasing_ops: 3
  slug: puzzle-tasks-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The Transactions API from Puzzle — 3 operation(s) for transactions.
  name: Puzzle Transactions API
  phrasing_intents:
  - id: getTransactions
    intent: List a company's transactions over a date range
    question: How do I pull all transactions for a company between two dates?
  - id: createTransactions
    intent: Create transactions for a financial account
    question: How do I bulk import transactions into a depository or credit account?
  - id: getTransaction
    intent: Get one transaction
    question: How do I look up a single transaction by its ID?
  - id: updateTransaction
    intent: Update a transaction's category, vendor or finalize it
    question: How do I change the category or vendor on an existing transaction?
  - id: createTransactionDocument
    intent: Attach a document to a transaction
    question: How do I attach a receipt or invoice to a transaction?
  - id: listTransactions
    intent: List normalized transactions from connected sources
    question: Which transactions has Puzzle pulled from my bank, card and payroll sources?
  phrasing_ops: 6
  slug: puzzle-transactions-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The User API from Puzzle — 3 operation(s) for user.
  name: Puzzle User API
  phrasing_intents:
  - id: createTemporaryLinkToken
    intent: Get a Link Token for a user
    question: How do I get a link token for a user to connect their Puzzle account?
  - id: me
    intent: Get the current user
    question: Who is the user behind my current OAuth connection?
  - id: puzzleCategories
    intent: List Puzzle transaction categories
    question: What categories can I use to categorize transactions?
  phrasing_ops: 3
  slug: puzzle-user-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The Vendors API from Puzzle — 2 operation(s) for vendors.
  name: Puzzle Vendors API
  phrasing_intents:
  - id: vendors
    intent: List a company's vendors
    question: Which vendors does a company have?
  - id: createVendorApi
    intent: Create a vendor for a company
    question: How do I add a new vendor to a company?
  - id: updateVendorApi
    intent: Update a vendor
    question: How do I change a vendor's name or status?
  phrasing_ops: 3
  slug: puzzle-vendors-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: Categories, classes, departments, and projects for classification.
  name: Puzzle Categories API
  phrasing_intents:
  - id: listCategories
    intent: List a company's accounting categories
    question: What categories, classes, departments and projects are used to code transactions for a company?
  phrasing_ops: 1
  slug: puzzle-categories-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: Companies connected to a Puzzle partner account.
  name: Puzzle Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List companies I can access
    question: Which companies can my partner account see?
  - id: getCompany
    intent: Get a company and its accounting config
    question: What accounting settings does a company have?
  phrasing_ops: 2
  slug: puzzle-companies-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: Upstream data connections that feed the ledger.
  name: Puzzle Integrations API
  phrasing_intents:
  - id: listIntegrations
    intent: List upstream data connections
    question: Which data connections feed my company's ledger, and are they syncing?
  phrasing_ops: 1
  slug: puzzle-integrations-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: Double-entry journal entries against the general ledger.
  name: Puzzle Journal Entries API
  phrasing_intents:
  - id: listJournalEntries
    intent: List a company's general ledger entries
    question: What journal entries have been posted to a company's general ledger?
  - id: journalEntries
    intent: Get a company's journal entries
    question: Can I fetch a company's journal entries by cursor?
  - id: upsertJournalEntries
    intent: Post ledger journal entries
    question: How do I post double-entry entries to a company's ledger?
  - id: createJournalEntryDocument
    intent: Attach a document to a journal entry
    question: Can I attach a file to a journal entry?
  phrasing_ops: 4
  slug: puzzle-journal-entries-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The OAuth API from Puzzle — 2 operation(s) for oauth.
  name: Puzzle O Auth API
  phrasing_intents:
  - id: oauthAuthorize
    intent: Start an OAuth 2.0 authorization
    question: How do I send a user to the Puzzle login screen?
  - id: oauthGetToken
    intent: Exchange an authorization code for tokens
    question: How do I turn an authorization code into access and refresh tokens?
  phrasing_ops: 2
  slug: puzzle-oauth-api
- baseURL: https://api.puzzle.io/rest/v0
  baseurl_source: declared
  description: The Journal Entry API from Puzzle — 2 operation(s) for journal entry.
  name: Puzzle Journal Entry API
  phrasing_intents:
  - id: upsertJournalEntry
    intent: Create a journal entry
    question: How do I post a journal entry into Puzzle?
  - id: deleteJournalEntry
    intent: Delete a journal entry
    question: Can I delete a posted journal entry?
  phrasing_ops: 2
  slug: puzzle-journal-entry-api
artifact_total: 67
collections:
- collection_type: open
  name: Puzzle Api Accounts API
  slug: open-puzzle-accounts-api
- collection_type: open
  name: Puzzle Api Accounts Attachments API
  slug: open-puzzle-attachments-api
- collection_type: open
  name: Puzzle Api Accounts Bills API
  slug: open-puzzle-bills-api
- collection_type: open
  name: Puzzle Accounting Accounts Categories API
  slug: open-puzzle-categories-api
- collection_type: open
  name: Puzzle Accounting Accounts Companies API
  slug: open-puzzle-companies-api
- collection_type: open
  name: Puzzle Api Accounts Company API
  slug: open-puzzle-company-api
- collection_type: open
  name: Puzzle Api Accounts Customers API
  slug: open-puzzle-customers-api
- collection_type: open
  name: Puzzle Api Accounts Departments API
  slug: open-puzzle-departments-api
- collection_type: open
  name: Puzzle Api Accounts Documents API
  slug: open-puzzle-documents-api
- collection_type: open
  name: Puzzle Accounting Accounts Integrations API
  slug: open-puzzle-integrations-api
- collection_type: open
  name: Puzzle Api Accounts Invoices API
  slug: open-puzzle-invoices-api
- collection_type: open
  name: Puzzle Accounting API
  slug: open-puzzle-io
- collection_type: open
  name: Puzzle Accounting Accounts Journal Entries API
  slug: open-puzzle-journal-entries-api
- collection_type: open
  name: Puzzle Api Accounts JournalEntries API
  slug: open-puzzle-journalentries-api
- collection_type: open
  name: Puzzle Api Accounts JournalEntry API
  slug: open-puzzle-journalentry-api
- collection_type: open
  name: Puzzle Api Accounts Locations API
  slug: open-puzzle-locations-api
- collection_type: open
  name: Puzzle Api Accounts Metrics API
  slug: open-puzzle-metrics-api
- collection_type: open
  name: Puzzle Api Accounts OAuth API
  slug: open-puzzle-oauth-api
- collection_type: open
  name: Puzzle Api Accounts Onboarding API
  slug: open-puzzle-onboarding-api
- collection_type: open
  name: Puzzle Api Accounts Payroll API
  slug: open-puzzle-payroll-api
- collection_type: open
  name: Puzzle Api Accounts Products API
  slug: open-puzzle-products-api
- collection_type: open
  name: Puzzle Api Accounts Reports API
  slug: open-puzzle-reports-api
- collection_type: open
  name: Puzzle Api Accounts Requests API
  slug: open-puzzle-requests-api
- collection_type: open
  name: Puzzle Api Accounts Tasks API
  slug: open-puzzle-tasks-api
- collection_type: open
  name: Puzzle Api Accounts Transactions API
  slug: open-puzzle-transactions-api
- collection_type: open
  name: Puzzle Api Accounts User API
  slug: open-puzzle-user-api
- collection_type: open
  name: Puzzle Api Accounts Vendors API
  slug: open-puzzle-vendors-api
common:
- group: other
  href: https://artifacts.apis.io/puzzle/capabilities/puzzle-capability-edges.yml
  title: Puzzle Business Capability Map
  type: CapabilityMap
  url: capabilities/puzzle-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://puzzle-api.readme.io/docs/welcome
- group: docs
  title: ''
  type: Documentation
  url: https://puzzle-api.readme.io/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://puzzle-api.readme.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://puzzle-api.readme.io/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://puzzle.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://puzzle.io/blog
- group: operate
  title: ''
  type: Support
  url: https://help.puzzle.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://puzzle.io/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://puzzle.io/legal/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.puzzle.io/
- group: company
  title: ''
  type: Website
  url: https://puzzle.io
- group: docs
  href: https://artifacts.apis.io/puzzle/openapi/_original/puzzle-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/puzzle-openapi-original.json
- group: agent
  href: https://artifacts.apis.io/puzzle/llms/puzzle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/puzzle-llms.txt
- group: agent
  href: https://artifacts.apis.io/puzzle/mcp/puzzle-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/puzzle-mcp.yml
- group: auth
  href: https://artifacts.apis.io/puzzle/authentication/puzzle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/puzzle-authentication.yml
- group: auth
  href: https://artifacts.apis.io/puzzle/scopes/puzzle-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/puzzle-scopes.yml
- group: design
  href: https://artifacts.apis.io/puzzle/errors/puzzle-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/puzzle-error-codes.yml
- group: design
  href: https://artifacts.apis.io/puzzle/conventions/puzzle-conventions.yml
  title: ''
  type: Conventions
  url: conventions/puzzle-conventions.yml
- group: design
  href: https://artifacts.apis.io/puzzle/lifecycle/puzzle-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/puzzle-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/puzzle/lifecycle/puzzle-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/puzzle-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/puzzle/sandbox/puzzle-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/puzzle-sandbox.yml
- group: design
  href: https://artifacts.apis.io/puzzle/data-model/puzzle-data-model.yml
  title: ''
  type: DataModel
  url: data-model/puzzle-data-model.yml
- group: design
  href: https://artifacts.apis.io/puzzle/conformance/puzzle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/puzzle-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://puzzle.io/security
- group: agent
  href: https://artifacts.apis.io/puzzle/well-known/puzzle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/puzzle-well-known.yml
- group: auth
  href: https://artifacts.apis.io/puzzle/well-known/puzzle-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/puzzle-security.txt
- group: auth
  href: https://artifacts.apis.io/puzzle/security/puzzle-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/puzzle-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/puzzle/well-known/puzzle-security.txt
  title: ''
  type: Security
  url: well-known/puzzle-security.txt
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.puzzle.io
- group: auth
  href: https://artifacts.apis.io/puzzle/security/puzzle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/puzzle-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/puzzle/agentic-access/puzzle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/puzzle-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/puzzle/overlays/puzzle-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/puzzle-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/puzzle/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/puzzle/components/puzzle-components.yml
  title: ''
  type: Components
  url: components/puzzle-components.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/puzzlefin
- group: commercial
  href: https://artifacts.apis.io/puzzle/plans/puzzle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/puzzle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/puzzle/rate-limits/puzzle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/puzzle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/puzzle/finops/puzzle-finops.yml
  title: ''
  type: FinOps
  url: finops/puzzle-finops.yml
- group: commercial
  href: https://artifacts.apis.io/puzzle/terms/puzzle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/puzzle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/puzzle/privacy/puzzle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/puzzle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/puzzle/compliance/puzzle-compliance.yml
  title: ''
  type: Attestations
  url: compliance/puzzle-compliance.yml
- group: other
  href: https://artifacts.apis.io/puzzle/eligibility/puzzle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/puzzle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/puzzle/ai-preferences/puzzle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/puzzle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/puzzle/data-license/puzzle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/puzzle-data-license.yml
created: '2026-07-17'
description: 'Puzzle is an AI-powered accounting platform for startups, SMBs, and accounting firms, built around a real-time, append-only general ledger. Its agent-native architecture pairs deterministic Puzzle agents that draft categorization, reconciliation, and month-end close for human review with native integrations to banking, card, revenue, and payroll systems (Stripe, Brex, Mercury, Ramp, Gusto, Rippling, and more). The Puzzle Accounting API gives developers programmatic, OAuth 2.0 + PKCE-secured access to the same ledger: transactions, chart of accounts, journal entries, bills, invoices, vendors, customers, payroll, financial statements (income statement, balance sheet, cash activity), and metrics such as burn, runway, and revenue. A companion read-only MCP server connects AI tools like Claude, Cursor, and Windsurf to the ledger for natural-language financial analysis.'
finops:
- has_sources: true
  method: generated
  name: Puzzle Finops
  primary_unit: ''
  service_category: Accounting and Financial Management
  slug: puzzle-finops
  template: false
image: https://puzzle.io/favicon.ico
layout: provider
mcp_servers:
- description: Puzzle publishes a read-only Model Context Protocol (MCP) server that connects AI tools to a company's real-time general ledger for natural-language financial analysis and reporting. Because third-par
  name: Puzzle MCP Server
  slug: puzzle
modified: '2026-08-08'
name: Puzzle
nav: Providers
network: true
overview: 'Puzzle publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Accounts API, Attachments API, Bills API, and 22 more. Tagged areas include Company, Accounting, Finance, Bookkeeping, and Fintech.


  The Puzzle catalog on APIs.io includes 1 Spectral governance ruleset.


  Puzzle''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, support, signup flow, and 38 more developer resources.'
plans:
- name: Puzzle Plans Pricing
  plan_count: 4
  slug: puzzle-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: Puzzle Rate Limits
  slug: puzzle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Puzzle API Rules
  rule_count: 66
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 14
  slug: puzzle-rules
scopes:
- name: Puzzle Scopes
  scope_count: 21
  slug: puzzle-scopes
  summary_line: 21 scopes
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.18
      facet: regulatory
      mean: 18.8
      score: 53.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.28
  coverage:
    artifact_dirs: 38
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 62.8
    contract_governance: 18.2
    contract_quality: 50.5
    developer_ergonomics: 45.9
    discoverability: 71.7
    operational_transparency: 23.8
  previous_composite: 51.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 68.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 53.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/puzzle/puzzle-2026-08-17T081407.png
security:
- kind: authentication
  name: Puzzle Authentication
  slug: puzzle-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Puzzle Domain Security
  slug: puzzle-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Puzzle Vulnerability Disclosure
  slug: puzzle-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Puzzle Trust Center
  slug: puzzle-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: Create vendors and bills (accounts payable)
  slug: puzzle-accounts-payable
  url: https://artifacts.apis.io/puzzle/skills/puzzle-accounts-payable.md
- name: Generate financial statements and metrics
  slug: puzzle-generate-financial-statements
  url: https://artifacts.apis.io/puzzle/skills/puzzle-generate-financial-statements.md
- name: Onboard and connect a company to Puzzle
  slug: puzzle-onboard-and-connect
  url: https://artifacts.apis.io/puzzle/skills/puzzle-onboard-and-connect.md
- name: Sync financial accounts and transactions
  slug: puzzle-sync-financial-accounts-and-transactions
  url: https://artifacts.apis.io/puzzle/skills/puzzle-sync-financial-accounts-and-transactions.md
slug: puzzle
tags:
- Company
- Accounting
- Finance
- Bookkeeping
- Fintech
- General Ledger
- Payroll
- Agent-Native
- MCP
website: https://puzzle.io
---
