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
  - scopes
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
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Pennylane Agentic Access
  operation_count: 64
  slug: pennylane-agentic-access
  summary_line: 64 operations · 31 acting
api_count: 1
apis:
- baseURL: https://app.pennylane.com/api/external/v2
  baseurl_source: declared
  description: The Account API from Pennylane — 1 operation(s) for account.
  name: Pennylane Account API
  phrasing_intents:
  - id: getMe
    intent: Get my company and user profile
    question: Which company and user does my token belong to?
  phrasing_ops: 1
  slug: pennylane-account-api
- baseURL: https://app.pennylane.com/api/external/v2
  baseurl_source: declared
  description: The Accounting Exports API from Pennylane — 2 operation(s) for accounting exports.
  name: Pennylane Accounting Exports API
  phrasing_intents:
  - id: exportGeneralLedger
    intent: Export the general ledger as Excel
    question: Can I download the company's general ledger as an Excel file?
  - id: exportFec
    intent: Export FEC accounting files
    question: Can I create a FEC export for French accounting compliance?
  phrasing_ops: 2
  slug: pennylane-accounting-exports-api
- baseURL: https://app.pennylane.com/api/external/v2
  baseurl_source: declared
  description: The Bank Accounts API from Pennylane — 2 operation(s) for bank accounts.
  name: Pennylane Bank Accounts API
  phrasing_intents:
  - id: getBankAccounts
    intent: List bank accounts
    question: Which bank accounts are connected to my Pennylane company?
  - id: postBankAccount
    intent: Create a bank account
    question: How do I add a new bank account to Pennylane?
  - id: getBankAccount
    intent: Retrieve a bank account
    question: How do I look up one bank account by id?
  phrasing_ops: 3
  slug: pennylane-bank-accounts-api
- baseURL: https://app.pennylane.com/api/external/v2
  baseurl_source: declared
  description: The Billing Subscriptions API from Pennylane — 1 operation(s) for billing subscriptions.
  name: Pennylane Billing Subscriptions API
  phrasing_intents:
  - id: getBillingSubscriptions
    intent: List billing subscriptions
    question: Which billing subscriptions are set up for my company?
  - id: postBillingSubscriptions
    intent: Create a billing subscription
    question: How do I set up a new billing subscription?
  phrasing_ops: 2
  slug: pennylane-billing-subscriptions-api
- baseURL: https://app.pennylane.com/api/external/v2
  baseurl_source: declared
  description: The Categories API from Pennylane — 2 operation(s) for categories.
  name: Pennylane Categories API
  phrasing_intents:
  - id: getCategories
    intent: List chart of accounts categories
    question: What expense and income categories are set up in Pennylane?
  - id: postCategories
    intent: Create a category
    question: How do I add a new expense category?
  - id: getCategoryGroups
    intent: List category groups
    question: What category groups exist?
  phrasing_ops: 3
  slug: pennylane-categories-api
- baseURL: https://app.pennylane.com/api/external/v2
  baseurl_source: declared
  description: The Change Events API from Pennylane — 2 operation(s) for change events.
  name: Pennylane Change Events API
  phrasing_intents:
  - id: getCustomerInvoicesChanges
    intent: List customer invoice change events
    question: Which customer invoices changed since a given date?
  - id: getSupplierInvoicesChanges
    intent: List supplier invoice change events
    question: Which supplier invoices changed since a given date?
  phrasing_ops: 2
  slug: pennylane-change-events-api
- baseURL: https://app.pennylane.com/api/external/v2
  baseurl_source: declared
  description: The Customer Invoices API from Pennylane — 7 operation(s) for customer invoices.
  name: Pennylane Customer Invoices API
  phrasing_intents:
  - id: getCustomerInvoices
    intent: List customer invoices and credit notes
    question: Which invoices and credit notes have I sent to my customers?
  - id: postCustomerInvoices
    intent: Create a customer invoice or credit note
    question: How do I create a draft invoice for a customer?
  - id: importCustomerInvoices
    intent: Import an invoice with a file attached
    question: Can I import an invoice from a scanned PDF?
  - id: getCustomerInvoice
    intent: Retrieve a customer invoice
    question: What are the line items and totals on a specific invoice?
  - id: updateCustomerInvoice
    intent: Update a customer invoice
    question: Can I edit an invoice after it's been created?
  - id: finalizeCustomerInvoice
    intent: Finalize a draft invoice
    question: How do I turn a draft invoice into a finalized one?
  - id: markAsPaidCustomerInvoice
    intent: Mark an invoice as paid
    question: How do I record that a customer has paid an invoice?
  - id: sendByEmailCustomerInvoice
    intent: Email a customer invoice
    question: Can I email a finalized invoice to a customer?
  phrasing_ops: 9
  slug: pennylane-customer-invoices-api
- baseURL: https://app.pennylane.com/api/external/v2
  baseurl_source: declared
  description: The Customers API from Pennylane — 4 operation(s) for customers.
  name: Pennylane Customers API
  phrasing_intents:
  - id: getCustomers
    intent: List customers
    question: Which customers are set up in Pennylane?
  - id: getCustomer
    intent: Retrieve a customer
    question: How do I look up one customer by id?
  - id: postCompanyCustomer
    intent: Create a company customer
    question: How do I add a company as a customer?
  - id: postIndividualCustomer
    intent: Create an individual customer
    question: How do I add a person as a customer?
  phrasing_ops: 4
  slug: pennylane-customers-api
- baseURL: https://app.pennylane.com/api/external/v2
  baseurl_source: declared
  description: The E-Invoicing API from Pennylane — 1 operation(s) for e-invoicing.
  name: Pennylane E-Invoicing API
  phrasing_intents:
  - id: getPaRegistrations
    intent: List PA registrations for e-invoicing
    question: Which French e-invoicing PA registrations does my company have?
  phrasing_ops: 1
  slug: pennylane-e-invoicing-api
- baseURL: https://app.pennylane.com/api/external/v2
  baseurl_source: declared
  description: The File Attachments API from Pennylane — 1 operation(s) for file attachments.
  name: Pennylane File Attachments API
  phrasing_intents:
  - id: postFileAttachments
    intent: Upload a file to attach to a resource
    question: How do I attach a scanned receipt to an invoice?
  phrasing_ops: 1
  slug: pennylane-file-attachments-api
- baseURL: https://app.pennylane.com/api/external/v2
  baseurl_source: declared
  description: The Journals API from Pennylane — 2 operation(s) for journals.
  name: Pennylane Journals API
  phrasing_intents:
  - id: getJournals
    intent: List journals
    question: Which journals have I posted?
  - id: postJournals
    intent: Create a journal
    question: How do I post a new journal entry?
  - id: getJournal
    intent: Retrieve a journal
    question: Can I fetch one journal by id?
  phrasing_ops: 3
  slug: pennylane-journals-api
- baseURL: https://app.pennylane.com/api/external/v2
  baseurl_source: declared
  description: The Ledger Accounts API from Pennylane — 2 operation(s) for ledger accounts.
  name: Pennylane Ledger Accounts API
  phrasing_intents:
  - id: getLedgerAccounts
    intent: List ledger accounts
    question: Which ledger accounts exist in my Pennylane company?
  - id: postLedgerAccounts
    intent: Create a ledger account
    question: How do I add a new ledger account for chart-of-accounts entries?
  - id: getLedgerAccount
    intent: Get a ledger account
    question: What are the details of one ledger account?
  - id: updateLedgerAccount
    intent: Update a ledger account
    question: Can I edit an existing ledger account's details?
  phrasing_ops: 4
  slug: pennylane-ledger-accounts-api
- baseURL: https://app.pennylane.com/api/external/v2
  baseurl_source: declared
  description: The Ledger Entries API from Pennylane — 4 operation(s) for ledger entries.
  name: Pennylane Ledger Entries API
  phrasing_intents:
  - id: getLedgerEntries
    intent: List ledger entries
    question: How do I pull the ledger entries for a customer?
  - id: postLedgerEntries
    intent: Create a ledger entry
    question: How do I post a new ledger entry?
  - id: getLedgerEntry
    intent: Retrieve a ledger entry
    question: How do I look up one ledger entry by id?
  - id: putLedgerEntries
    intent: Update a ledger entry
    question: How do I correct an existing ledger entry?
  - id: getTrialBalance
    intent: Get the trial balance
    question: What are the trial balance totals for a period?
  - id: getFiscalYears
    intent: List fiscal years
    question: Which fiscal years does the company have?
  phrasing_ops: 6
  slug: pennylane-ledger-entries-api
- baseURL: https://app.pennylane.com/api/external/v2
  baseurl_source: declared
  description: The Mandates API from Pennylane — 2 operation(s) for mandates.
  name: Pennylane Mandates API
  phrasing_intents:
  - id: getSepaMandates
    intent: List SEPA direct debit mandates
    question: Which SEPA mandates exist for my customers?
  - id: postSepaMandates
    intent: Create a SEPA direct debit mandate
    question: How do I set up a SEPA direct debit for a customer?
  - id: getGocardlessMandates
    intent: List GoCardless mandates
    question: Which GoCardless mandates are set up for my customers?
  phrasing_ops: 3
  slug: pennylane-mandates-api
- baseURL: https://app.pennylane.com/api/external/v2
  baseurl_source: declared
  description: The Products API from Pennylane — 2 operation(s) for products.
  name: Pennylane Products API
  phrasing_intents:
  - id: getProducts
    intent: List products
    question: What products are available in Pennylane?
  - id: postProducts
    intent: Create a product
    question: How do I add a new product to Pennylane?
  - id: getProduct
    intent: Retrieve a product
    question: How do I look up one product by id?
  - id: putProduct
    intent: Update a product
    question: How do I update an existing product?
  phrasing_ops: 4
  slug: pennylane-products-api
- baseURL: https://app.pennylane.com/api/external/v2
  baseurl_source: declared
  description: The Quotes API from Pennylane — 2 operation(s) for quotes.
  name: Pennylane Quotes API
  phrasing_intents:
  - id: listQuotes
    intent: List quotes
    question: What quotes have I sent to customers?
  - id: postQuotes
    intent: Create a quote
    question: How do I create a quote for a customer?
  - id: getQuote
    intent: Retrieve a quote
    question: How do I look up one quote by id?
  phrasing_ops: 3
  slug: pennylane-quotes-api
- baseURL: https://app.pennylane.com/api/external/v2
  baseurl_source: declared
  description: The Supplier Invoices API from Pennylane — 4 operation(s) for supplier invoices.
  name: Pennylane Supplier Invoices API
  phrasing_intents:
  - id: getSupplierInvoices
    intent: List supplier invoices
    question: Which supplier invoices have I received from vendors?
  - id: importSupplierInvoice
    intent: Import a supplier invoice from a file
    question: How do I upload a scanned supplier invoice?
  - id: getSupplierInvoice
    intent: Retrieve a supplier invoice
    question: What are the details of one supplier invoice?
  - id: putSupplierInvoice
    intent: Update a supplier invoice
    question: Can I edit a supplier invoice after it is imported?
  - id: validateAccountingSupplierInvoice
    intent: Validate a supplier invoice
    question: How do I mark a supplier invoice as accounted for?
  phrasing_ops: 5
  slug: pennylane-supplier-invoices-api
- baseURL: https://app.pennylane.com/api/external/v2
  baseurl_source: declared
  description: The Suppliers API from Pennylane — 2 operation(s) for suppliers.
  name: Pennylane Suppliers API
  phrasing_intents:
  - id: getSuppliers
    intent: List suppliers
    question: Which suppliers are set up in Pennylane?
  - id: postSupplier
    intent: Create a supplier
    question: How do I add a new supplier?
  - id: getSupplier
    intent: Retrieve a supplier
    question: How do I look up one supplier by id?
  - id: putSupplier
    intent: Update a supplier
    question: Can I edit an existing supplier's details?
  phrasing_ops: 4
  slug: pennylane-suppliers-api
- baseURL: https://app.pennylane.com/api/external/v2
  baseurl_source: declared
  description: The Transactions API from Pennylane — 2 operation(s) for transactions.
  name: Pennylane Transactions API
  phrasing_intents:
  - id: getTransactions
    intent: List bank transactions
    question: What transactions have been posted to my bank account?
  - id: createTransaction
    intent: Record a bank transaction
    question: How do I post a new transaction to my bank account?
  - id: getTransaction
    intent: Retrieve a bank transaction
    question: How do I look up one transaction by its id?
  - id: updateTransaction
    intent: Update a bank transaction
    question: Can I edit an existing transaction I posted?
  phrasing_ops: 4
  slug: pennylane-transactions-api
- description: Pennylane's hosted remote MCP server at mcp.pennylane.com, OAuth-protected (RFC 9728 protected-resource metadata advertises read scopes such as mcp:customer_invoice:read and mcp:ledger_entry:read).
  name: Pennylane MCP Server
  slug: pennylane-mcp-server
artifact_total: 74
collections:
- collection_type: postman
  name: Pennylane Company Account API
  slug: postman-pennylane-account-api
- collection_type: postman
  name: Pennylane Company Account Accounting Exports API
  slug: postman-pennylane-accounting-exports-api
- collection_type: postman
  name: Pennylane Company Account Bank Accounts API
  slug: postman-pennylane-bank-accounts-api
- collection_type: postman
  name: Pennylane Company Account Billing Subscriptions API
  slug: postman-pennylane-billing-subscriptions-api
- collection_type: postman
  name: Pennylane Company Account Categories API
  slug: postman-pennylane-categories-api
- collection_type: postman
  name: Pennylane Company Account Change Events API
  slug: postman-pennylane-change-events-api
- collection_type: postman
  name: Pennylane Company Account Customer Invoices API
  slug: postman-pennylane-customer-invoices-api
- collection_type: postman
  name: Pennylane Company Account Customers API
  slug: postman-pennylane-customers-api
- collection_type: postman
  name: Pennylane Company Account E-Invoicing API
  slug: postman-pennylane-e-invoicing-api
- collection_type: postman
  name: Pennylane Company Account File Attachments API
  slug: postman-pennylane-file-attachments-api
- collection_type: postman
  name: Pennylane Company Account Journals API
  slug: postman-pennylane-journals-api
- collection_type: postman
  name: Pennylane Company Account Ledger Accounts API
  slug: postman-pennylane-ledger-accounts-api
- collection_type: postman
  name: Pennylane Company Account Ledger Entries API
  slug: postman-pennylane-ledger-entries-api
- collection_type: postman
  name: Pennylane Company Account Mandates API
  slug: postman-pennylane-mandates-api
- collection_type: postman
  name: Pennylane Company Account Products API
  slug: postman-pennylane-products-api
- collection_type: postman
  name: Pennylane Company Account Quotes API
  slug: postman-pennylane-quotes-api
- collection_type: postman
  name: Pennylane Company Account Supplier Invoices API
  slug: postman-pennylane-supplier-invoices-api
- collection_type: postman
  name: Pennylane Company Account Suppliers API
  slug: postman-pennylane-suppliers-api
- collection_type: postman
  name: Pennylane Company Account Transactions API
  slug: postman-pennylane-transactions-api
- collection_type: open
  name: Pennylane Company Account API
  slug: open-pennylane-account-api
- collection_type: open
  name: Pennylane Company Account Accounting Exports API
  slug: open-pennylane-accounting-exports-api
- collection_type: open
  name: Pennylane Company Account Bank Accounts API
  slug: open-pennylane-bank-accounts-api
- collection_type: open
  name: Pennylane Company Account Billing Subscriptions API
  slug: open-pennylane-billing-subscriptions-api
- collection_type: open
  name: Pennylane Company Account Categories API
  slug: open-pennylane-categories-api
- collection_type: open
  name: Pennylane Company Account Change Events API
  slug: open-pennylane-change-events-api
- collection_type: open
  name: Pennylane Company Account Customer Invoices API
  slug: open-pennylane-customer-invoices-api
- collection_type: open
  name: Pennylane Company Account Customers API
  slug: open-pennylane-customers-api
- collection_type: open
  name: Pennylane Company Account E-Invoicing API
  slug: open-pennylane-e-invoicing-api
- collection_type: open
  name: Pennylane Company Account File Attachments API
  slug: open-pennylane-file-attachments-api
- collection_type: open
  name: Pennylane Company Account Journals API
  slug: open-pennylane-journals-api
- collection_type: open
  name: Pennylane Company Account Ledger Accounts API
  slug: open-pennylane-ledger-accounts-api
- collection_type: open
  name: Pennylane Company Account Ledger Entries API
  slug: open-pennylane-ledger-entries-api
- collection_type: open
  name: Pennylane Company Account Mandates API
  slug: open-pennylane-mandates-api
- collection_type: open
  name: Pennylane Company Account Products API
  slug: open-pennylane-products-api
- collection_type: open
  name: Pennylane Company Account Quotes API
  slug: open-pennylane-quotes-api
- collection_type: open
  name: Pennylane Company Account Supplier Invoices API
  slug: open-pennylane-supplier-invoices-api
- collection_type: open
  name: Pennylane Company Account Suppliers API
  slug: open-pennylane-suppliers-api
- collection_type: open
  name: Pennylane Company Account Transactions API
  slug: open-pennylane-transactions-api
common:
- group: design
  href: https://artifacts.apis.io/pennylane/rules/pennylane-rules.yml
  title: ''
  type: Spectral
  url: rules/pennylane-rules.yml
- group: design
  href: https://artifacts.apis.io/pennylane/json-ld/pennylane-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pennylane-context.jsonld
- group: design
  href: https://artifacts.apis.io/pennylane/vocabulary/pennylane-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pennylane-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pennylane/mcp/pennylane-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/pennylane-mcp.yml
- group: other
  href: https://artifacts.apis.io/pennylane/hosts/pennylane-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pennylane-hosts.yml
- group: build
  href: https://artifacts.apis.io/pennylane/integrations/pennylane-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pennylane-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pennylane/vendors/pennylane-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pennylane-vendors.yml
- group: other
  href: https://artifacts.apis.io/pennylane/capabilities/pennylane-capability-edges.yml
  title: Pennylane Business Capability Map
  type: CapabilityMap
  url: capabilities/pennylane-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/pennylane/overview
- group: agent
  href: https://artifacts.apis.io/pennylane/agentic-access/pennylane-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pennylane-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pennylane/security/pennylane-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pennylane-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.pennylane.com/fr/securite
- group: auth
  href: https://artifacts.apis.io/pennylane/security/pennylane-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pennylane-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://app.pennylane.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/pennylane/security/pennylane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pennylane-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pennylane/authentication/pennylane-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pennylane-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pennylane/scopes/pennylane-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pennylane-scopes.yml
- group: agent
  href: https://artifacts.apis.io/pennylane/mcp/pennylane-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pennylane-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pennylane/well-known/pennylane-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pennylane-well-known.yml
- group: auth
  href: https://artifacts.apis.io/pennylane/well-known/pennylane-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pennylane-security.txt
- group: agent
  href: https://artifacts.apis.io/pennylane/llms/pennylane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pennylane-llms.txt
- group: other
  href: https://artifacts.apis.io/pennylane/overlays/pennylane-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pennylane-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/pennylane/conformance/pennylane-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pennylane-conformance.yml
- group: design
  href: https://artifacts.apis.io/pennylane/errors/pennylane-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pennylane-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pennylane/lifecycle/pennylane-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pennylane-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pennylane.com
- group: operate
  title: ''
  type: Deprecation
  url: https://pennylane.readme.io/docs/migrate-from-api-v1-to-v2
- group: design
  href: https://artifacts.apis.io/pennylane/conventions/pennylane-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pennylane-conventions.yml
- group: operate
  href: https://artifacts.apis.io/pennylane/changelog/pennylane-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pennylane-changelog.yml
- group: design
  href: https://artifacts.apis.io/pennylane/data-model/pennylane-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pennylane-data-model.yml
- group: start
  href: https://artifacts.apis.io/pennylane/sandbox/pennylane-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pennylane-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/pennylane/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pennylane
- group: company
  title: ''
  type: Website
  url: https://www.pennylane.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pennylane.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://pennylane.readme.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://pennylane.readme.io/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pennylane-hq
- group: operate
  title: ''
  type: Support
  url: https://help.pennylane.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pennylane.readme.io/docs/api-contract-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pennylane.com/fr/legal/privacy
- group: start
  title: ''
  type: SignUp
  url: https://start.pennylane.com
- group: commercial
  href: https://artifacts.apis.io/pennylane/plans/pennylane-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pennylane-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pennylane/rate-limits/pennylane-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pennylane-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pennylane/finops/pennylane-finops.yml
  title: ''
  type: FinOps
  url: finops/pennylane-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://pennylane.readme.io/changelog
- group: other
  href: https://artifacts.apis.io/pennylane/privacy/pennylane-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pennylane-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pennylane/compliance/pennylane-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pennylane-compliance.yml
created: '2026-07-17'
description: Pennylane is a French financial and accounting operating system for SMEs and accounting firms. The Company API (v2) lets companies, firms, and integration partners access and sync invoicing, accounting, banking, and financial data over a REST interface, and automate end-to-end workflows. V2 is the stable version; V1 is deprecated. All amounts are in EUR and the platform is built around French accounting (FEC exports, Plateforme Agréée e-invoicing, SEPA/GoCardless mandates).
finops:
- has_sources: true
  method: generated
  name: Pennylane Finops
  primary_unit: ''
  service_category: Finance and Accounting Software
  slug: pennylane-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pennylane.png
jsonld:
- class_count: 1
  name: Pennylane Context
  property_count: 3
  slug: pennylane-context
layout: provider
modified: '2026-07-17'
name: Pennylane
nav: Providers
network: true
overview: 'Pennylane publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Account API, Accounting Exports API, Bank Accounts API, and 17 more. Tagged areas include Accounting, Invoicing, Fintech, Financial Data, and Banking.


  The Pennylane catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pennylane''s developer surface includes authentication, changelog, sandbox, documentation, getting-started guide, support, signup flow, and 41 more developer resources.'
plans:
- name: Pennylane Plans Pricing
  plan_count: 3
  slug: pennylane-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: Pennylane Rate Limits
  slug: pennylane-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Pennylane API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: pennylane-rules
scopes:
- name: Pennylane Scopes
  scope_count: 23
  slug: pennylane-scopes
  summary_line: 23 scopes
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.22
      facet: regulatory
      mean: 20.4
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.25
  coverage:
    artifact_dirs: 40
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 53.1
    developer_ergonomics: 65.7
    discoverability: 75.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pennylane/pennylane-2026-08-17T081155.png
security:
- kind: authentication
  name: Pennylane Authentication
  slug: pennylane-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Pennylane Domain Security
  slug: pennylane-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pennylane Vulnerability Disclosure
  slug: pennylane-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Pennylane Trust Center
  slug: pennylane-trust-center
  summary_line: ISO 27001, SOC 2, GDPR
skill_count: 5
skills:
- name: create-and-send-customer-invoice
  slug: pennylane-create-and-send-customer-invoice
  url: https://artifacts.apis.io/pennylane/skills/pennylane-create-and-send-customer-invoice.md
- name: export-french-accounting
  slug: pennylane-export-french-accounting
  url: https://artifacts.apis.io/pennylane/skills/pennylane-export-french-accounting.md
- name: import-and-validate-supplier-invoice
  slug: pennylane-import-and-validate-supplier-invoice
  url: https://artifacts.apis.io/pennylane/skills/pennylane-import-and-validate-supplier-invoice.md
- name: reconcile-bank-transactions
  slug: pennylane-reconcile-bank-transactions
  url: https://artifacts.apis.io/pennylane/skills/pennylane-reconcile-bank-transactions.md
- name: sync-changes
  slug: pennylane-sync-changes
  url: https://artifacts.apis.io/pennylane/skills/pennylane-sync-changes.md
slug: pennylane
tags:
- Accounting
- Invoicing
- Fintech
- Financial Data
- Banking
- France
- Small Business
website: https://www.pennylane.com/
---
