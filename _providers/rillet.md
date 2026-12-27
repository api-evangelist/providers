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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 0
  name: Rillet Agentic Access
  operation_count: 110
  slug: rillet-agentic-access
  summary_line: 110 operations · 60 acting
api_count: 1
apis:
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The API Key API from Rillet — 1 operation(s) for api key.
  name: Rillet API Key API
  phrasing_intents:
  - id: get-api-key-information
    intent: Check my API key is valid
    question: Is my API key still valid?
  phrasing_ops: 1
  slug: rillet-api-key-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Bank accounts API from Rillet — 2 operation(s) for bank accounts.
  name: Rillet Bank accounts API
  phrasing_intents:
  - id: list-all-bank-accounts
    intent: List bank accounts
    question: Which bank accounts are configured for my organization?
  - id: create-a-bank-account
    intent: Create a bank account
    question: How do I register a new bank account for transaction import?
  - id: retrieve-a-bank-account
    intent: Get a bank account's details
    question: What identifiers does a bank account need for balance refresh?
  - id: delete-a-bank-account
    intent: Delete a bank account
    question: How do I remove a bank account definition?
  phrasing_ops: 4
  slug: rillet-bank-accounts-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Bank Transactions API from Rillet — 2 operation(s) for bank transactions.
  name: Rillet Bank Transactions API
  phrasing_intents:
  - id: list-all-bank-transactions
    intent: List bank transactions for reconciliation
    question: Which bank transactions were imported from my statement?
  - id: create-a-bank-transaction
    intent: Add a missing bank transaction
    question: How do I add a wire or ACH that my bank feed missed?
  - id: retrieve-a-bank-transaction
    intent: Get a bank transaction's details
    question: What merchant, amount and memo does a bank transaction show?
  - id: update-a-bank-transaction
    intent: Edit a bank transaction
    question: Can I change the memo on a bank transaction without re-importing?
  - id: delete-a-bank-transaction
    intent: Delete a duplicate bank transaction
    question: How do I remove a bank transaction that was imported twice?
  phrasing_ops: 5
  slug: rillet-bank-transactions-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Bill Payments API from Rillet — 2 operation(s) for bill payments.
  name: Rillet Bill Payments API
  phrasing_intents:
  - id: list-bill-payments
    intent: List payments made against a bill
    question: Which payments have been recorded against a vendor bill?
  - id: create-a-bill-payment
    intent: Pay a bill
    question: How do I pay a vendor bill from my treasury?
  - id: delete-a-bill-payment
    intent: Reverse a bill payment
    question: How do I reverse a failed payment I recorded against a bill?
  phrasing_ops: 3
  slug: rillet-bill-payments-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Bills API from Rillet — 2 operation(s) for bills.
  name: Rillet Bills API
  phrasing_intents:
  - id: list-all-bills
    intent: List accounts payable bills
    question: Which bills are still open and due?
  - id: create-a-bill
    intent: Accrue a new accounts payable bill
    question: How do I record a new vendor bill?
  - id: retrieve-a-bill
    intent: Get an accounts payable bill
    question: What is the current balance and approval state of a bill?
  - id: update-a-bill
    intent: Replace an accounts payable bill
    question: Why does updating a bill wipe fields I leave out?
  - id: upload-document
    intent: Attach a document to a bill
    question: How do I attach an invoice PDF to a bill?
  - id: delete-a-bill
    intent: Delete an accounts payable bill
    question: Can I remove a draft bill that was created by mistake?
  phrasing_ops: 6
  slug: rillet-bills-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Books periods API from Rillet — 1 operation(s) for books periods.
  name: Rillet Books periods API
  phrasing_intents:
  - id: retrieve-last-book-closed-period
    intent: Get the last closed accounting period
    question: When was the most recent accounting period closed?
  phrasing_ops: 1
  slug: rillet-books-periods-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Charges API from Rillet — 2 operation(s) for charges.
  name: Rillet Charges API
  phrasing_intents:
  - id: list-all-charges
    intent: List charges awaiting review or conversion
    question: Which card and out-of-pocket charges are waiting for policy review?
  - id: create-a-charge
    intent: Record a card or out-of-pocket charge
    question: How do I record a vendor charge against a credit card account code?
  - id: retrieve-a-charge
    intent: Get a charge with its workflow state
    question: What amounts and merchant metadata does a charge have before reimbursement?
  - id: delete-a-charge
    intent: Delete a duplicate charge
    question: How do I remove a charge that was duplicated from a card feed?
  phrasing_ops: 4
  slug: rillet-charges-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Chart of Accounts API from Rillet — 1 operation(s) for chart of accounts.
  name: Rillet Chart of Accounts API
  phrasing_intents:
  - id: list-all-accounts
    intent: List the chart of accounts
    question: What accounts are in my chart of accounts?
  phrasing_ops: 1
  slug: rillet-chart-of-accounts-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Contract Items API from Rillet — 1 operation(s) for contract items.
  name: Rillet Contract Items API
  phrasing_intents:
  - id: upsert-a-usage-record
    intent: Record usage for a contract item
    question: How do I record usage for a contract item?
  - id: list-all-contract-item-usage-records
    intent: List a contract item's usage history
    question: What usage quantities have been recorded for a contract item?
  - id: delete-a-usage-record
    intent: Delete a contract item's usage for one day
    question: How do I remove a single day's usage from a contract item?
  phrasing_ops: 3
  slug: rillet-contract-items-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Contracts API from Rillet — 5 operation(s) for contracts.
  name: Rillet Contracts API
  phrasing_intents:
  - id: create-a-contract
    intent: Create a contract
    question: How do I create a contract that Rillet issues invoices for?
  - id: list-all-contracts
    intent: List contracts
    question: Which contracts are still open-ended?
  - id: retrieve-a-contract
    intent: Get a contract
    question: What items and schedules does a contract include?
  - id: delete-a-contract
    intent: Delete a contract
    question: Can I permanently remove a contract?
  - id: amend-a-contract
    intent: Amend a contract
    question: How do I add items to a contract after it goes live?
  - id: preview-contract-amendment
    intent: Preview a contract amendment
    question: What will a contract amendment do to invoices and revenue?
  - id: end-an-open-ended-contract
    intent: End an open-ended contract
    question: How do I set an end date on a contract that has none?
  phrasing_ops: 7
  slug: rillet-contracts-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Credit Memos API from Rillet — 4 operation(s) for credit memos.
  name: Rillet Credit Memos API
  phrasing_intents:
  - id: list-all-credit-memos
    intent: List credit memos
    question: Which credit memos have been issued to customers?
  - id: create-a-credit-memo
    intent: Open a customer credit memo
    question: How do I open a credit memo for a customer before applying it to invoices?
  - id: retrieve-a-credit-memo
    intent: Get a credit memo's full record
    question: What is the remaining balance and tax metadata on a credit memo?
  - id: delete-a-credit-memo
    intent: Delete a credit memo
    question: How do I remove a credit memo that is still draft?
  - id: update-a-credit-memo
    intent: Replace a credit memo's items and date
    question: Why does updating a credit memo replace the whole record?
  - id: update-taxes-for-a-credit-memo
    intent: Recalculate taxes on a credit memo
    question: How do I refresh the tax amounts on a credit memo?
  - id: delete-credit-memo-applications
    intent: Unapply a credit memo from all invoices
    question: How do I undo every invoice application of a credit memo?
  - id: apply-credit-memo
    intent: Apply a credit memo to invoices
    question: How do I apply a credit memo to specific invoices?
  phrasing_ops: 8
  slug: rillet-credit-memos-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Customer Payments API from Rillet — 1 operation(s) for customer payments.
  name: Rillet Customer Payments API
  phrasing_intents:
  - id: setup-auto-payment
    intent: Start auto-payment setup for a customer
    question: How do I get a customer to set up auto-payment?
  - id: get-payment-method
    intent: Get a customer's auto-payment method
    question: Which payment method is set up for auto-pay on a customer?
  phrasing_ops: 2
  slug: rillet-customer-payments-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Customers API from Rillet — 2 operation(s) for customers.
  name: Rillet Customers API
  phrasing_intents:
  - id: list-all-customers
    intent: List customers
    question: Which customers are in my accounts receivable?
  - id: create-a-customer
    intent: Create a customer
    question: How do I add a new customer to accounts receivable?
  - id: retrieve-a-customer
    intent: Get a customer
    question: What billing profile does a customer have?
  - id: update-a-customer
    intent: Update a customer
    question: Why does updating a customer wipe fields I leave out?
  - id: delete-a-customer
    intent: Delete a customer
    question: How do I permanently remove a customer?
  phrasing_ops: 5
  slug: rillet-customers-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Draft Contracts API from Rillet — 2 operation(s) for draft contracts.
  name: Rillet Draft Contracts API
  phrasing_intents:
  - id: retrieve-a-draft-contract
    intent: Get a draft contract
    question: How do I see the line items on a contract draft?
  - id: update-a-draft-contract
    intent: Replace a draft contract
    question: How do I change the amount or close date on a draft contract?
  - id: delete-a-draft-contract
    intent: Delete a draft contract
    question: How do I permanently remove a contract draft?
  - id: list-all-draft-contracts
    intent: List draft contracts
    question: Which contract drafts are waiting for approval?
  - id: create-a-draft-contract
    intent: Stage a contract draft
    question: How do I stage a contract for human approval instead of creating it right away?
  phrasing_ops: 5
  slug: rillet-draft-contracts-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Fields API from Rillet — 4 operation(s) for fields.
  name: Rillet Fields API
  phrasing_intents:
  - id: get-fields
    intent: List custom fields and pick-list values
    question: What custom fields and pick-list values exist in my organization?
  - id: create-field
    intent: Create a custom field
    question: How do I add a new custom field to my accounting system?
  - id: update-field
    intent: Rename or reconfigure a custom field
    question: Can I rename a custom field without breaking historical values?
  - id: create-field-value
    intent: Add a pick-list value to a field
    question: How do I add a new option to a pick-list field?
  - id: update-field-value
    intent: Rename or reorder a pick-list value
    question: Can I rename a pick-list option without losing historical records?
  - id: delete-field-value
    intent: Retire a pick-list value
    question: How do I retire an old option from a pick-list field?
  phrasing_ops: 6
  slug: rillet-fields-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Health API from Rillet — 1 operation(s) for health.
  name: Rillet Health API
  phrasing_intents:
  - id: health
    intent: Check that the service process is running
    question: Is the service process up and responding?
  phrasing_ops: 1
  slug: rillet-health-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Invoice payments API from Rillet — 3 operation(s) for invoice payments.
  name: Rillet Invoice payments API
  phrasing_intents:
  - id: list-all-invoices-payments
    intent: List all invoice payments across the org
    question: Which payments have been recorded against invoices across the whole company?
  - id: list-all-invoice-payments
    intent: List payments for one invoice
    question: What payments have been made against a specific invoice?
  - id: create-an-invoice-payment
    intent: Record a cash receipt against an invoice
    question: How do I record a customer's cash payment against an open invoice?
  - id: delete-an-invoice-payment
    intent: Delete an uncleared invoice payment
    question: How do I reverse a cash receipt I recorded against an invoice?
  - id: update-an-invoice-payment
    intent: Change an uncleared invoice payment
    question: Can I correct the amount or date of an invoice payment that hasn't cleared yet?
  phrasing_ops: 5
  slug: rillet-invoice-payments-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Invoices API from Rillet — 4 operation(s) for invoices.
  name: Rillet Invoices API
  phrasing_intents:
  - id: list-all-invoices
    intent: List AR invoices
    question: Which of my customers' invoices are overdue?
  - id: create-an-invoice
    intent: Create an invoice
    question: How do I create an invoice that is sent straight from Rillet?
  - id: retrieve-an-invoice
    intent: Get an invoice's details
    question: What line items and tax breakdown does a specific invoice have?
  - id: delete-an-invoice
    intent: Delete an invoice
    question: Can I permanently remove an invoice?
  - id: update-an-invoice
    intent: Replace an invoice's fields
    question: Why does leaving out a field on an invoice update wipe it?
  - id: update-taxes-for-an-invoice
    intent: Recalculate an invoice's taxes
    question: How do I recalculate taxes on an invoice after changing the customer's address?
  - id: update-invoice-sent-status
    intent: Mark an invoice as sent
    question: How do I mark an invoice as delivered to the customer?
  phrasing_ops: 7
  slug: rillet-invoices-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Journal Entries API from Rillet — 2 operation(s) for journal entries.
  name: Rillet Journal Entries API
  phrasing_intents:
  - id: create-a-journal-entry
    intent: Create a manual journal entry
    question: How do I post a balanced correction to the general ledger?
  - id: list-all-journal-entries
    intent: List journal entries
    question: Can I filter journal entries by posting date range?
  - id: retrieve-a-journal-entry
    intent: Get a journal entry
    question: What lines and reconciliation flags does a journal entry have?
  - id: update-a-journal-entry
    intent: Replace a journal entry
    question: How do I correct an existing journal entry?
  - id: delete-a-journal-entry
    intent: Delete a journal entry
    question: How do I remove a journal entry from the ledger before period lock?
  phrasing_ops: 5
  slug: rillet-journal-entries-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Organizations API from Rillet — 1 operation(s) for organizations.
  name: Rillet Organizations API
  phrasing_intents:
  - id: retrieve-an-organization
    intent: Get the current organization profile
    question: Which organization do my API credentials belong to?
  phrasing_ops: 1
  slug: rillet-organizations-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Products API from Rillet — 2 operation(s) for products.
  name: Rillet Products API
  phrasing_intents:
  - id: list-all-products
    intent: List sellable products
    question: What products are available to bill customers?
  - id: create-a-product
    intent: Create a sellable product
    question: How do I add a new product to the catalog?
  - id: retrieve-a-product
    intent: Get a product's pricing
    question: How is a particular product priced for contracts and invoices?
  - id: update-a-product
    intent: Replace a product's catalog definition
    question: How do I change a product's price or revenue pattern?
  - id: delete-a-product
    intent: Delete a product
    question: Can I permanently remove a product from the catalog?
  phrasing_ops: 5
  slug: rillet-products-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Reimbursements API from Rillet — 2 operation(s) for reimbursements.
  name: Rillet Reimbursements API
  phrasing_intents:
  - id: create-a-reimbursement
    intent: Submit an employee reimbursement
    question: How do I reimburse an employee for a business expense?
  - id: list-all-reimbursements
    intent: List reimbursement requests
    question: Which employee reimbursements were submitted this payroll cycle?
  - id: retrieve-a-reimbursement
    intent: Get a reimbursement's full details
    question: What employee and funding instructions are on a specific reimbursement?
  - id: delete-a-reimbursement
    intent: Delete a duplicate reimbursement
    question: How do I remove a reimbursement that was submitted twice?
  phrasing_ops: 4
  slug: rillet-reimbursements-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Reports API from Rillet — 7 operation(s) for reports.
  name: Rillet Reports API
  phrasing_intents:
  - id: retrieve-waterfall-report
    intent: Get the ARR waterfall for a month
    question: How did ARR change between two periods, with new business, expansion and churn?
  - id: retrieve-trial-balance-report
    intent: Get a trial balance for a date range
    question: What does the trial balance look like for a given month?
  - id: retrieve-balance-sheet-report
    intent: Get a balance sheet as of a date
    question: What does the balance sheet look like as of a specific date?
  - id: retrieve-income-statement-report
    intent: Get an income statement for a date range
    question: What were our revenues and expenses for a period?
  - id: retrieve-cash-flow-statement-report
    intent: Get a cash flow statement for a date range
    question: How much cash did we generate or use in a period?
  - id: retrieve-executive-pl-report
    intent: Get an executive P&L with margins
    question: What does the executive P&L look like for a period?
  - id: list-reports-journal-entries
    intent: List journal entries in reporting currency
    question: What did my ledger record in reporting currency on a given day?
  phrasing_ops: 7
  slug: rillet-reports-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Subsidiaries API from Rillet — 2 operation(s) for subsidiaries.
  name: Rillet Subsidiaries API
  phrasing_intents:
  - id: list-all-subsidiaries
    intent: List legal-entity subsidiaries
    question: Which subsidiaries does my organization have?
  - id: retrieve-a-subsidiary
    intent: Get a subsidiary
    question: How do I look up one subsidiary by id?
  phrasing_ops: 2
  slug: rillet-subsidiaries-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Tax rates API from Rillet — 1 operation(s) for tax rates.
  name: Rillet Tax rates API
  phrasing_intents:
  - id: list-all-tax-rates
    intent: List all tax rates
    question: What tax rates are available for a country?
  phrasing_ops: 1
  slug: rillet-tax-rates-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Vendor Credit Applications API from Rillet — 1 operation(s) for vendor credit applications.
  name: Rillet Vendor Credit Applications API
  phrasing_intents:
  - id: apply-vendor-credit
    intent: Apply a vendor credit to open bills
    question: How do I use a vendor credit to pay down open bills?
  phrasing_ops: 1
  slug: rillet-vendor-credit-applications-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Vendor Credits API from Rillet — 2 operation(s) for vendor credits.
  name: Rillet Vendor Credits API
  phrasing_intents:
  - id: list-all-vendor-credits
    intent: List vendor credit memos
    question: Which vendor credit memos exist for a vendor?
  - id: create-a-vendor-credit
    intent: Record a vendor credit memo
    question: How do I record a vendor credit memo that reduces future payables?
  - id: retrieve-a-vendor-credit
    intent: Get a vendor credit and its balance
    question: How much of a vendor credit is still available to apply to bills?
  - id: update-a-vendor-credit
    intent: Replace a vendor credit memo
    question: How do I change a vendor credit memo I already recorded?
  - id: delete-a-vendor-credit
    intent: Delete a vendor credit
    question: How do I permanently remove a vendor credit from the subledger?
  phrasing_ops: 5
  slug: rillet-vendor-credits-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Vendors API from Rillet — 2 operation(s) for vendors.
  name: Rillet Vendors API
  phrasing_intents:
  - id: list-all-vendors
    intent: List vendors
    question: Which vendors do we pay?
  - id: create-a-vendor
    intent: Add a vendor
    question: How do I add a new vendor to pay?
  - id: retrieve-a-vendor
    intent: Get a vendor
    question: What payment terms and tax ID does a vendor have?
  - id: update-a-vendor
    intent: Update a vendor
    question: How do I change a vendor's address or payment terms?
  - id: delete-a-vendor
    intent: Delete a vendor
    question: How do I remove a vendor we no longer pay?
  phrasing_ops: 5
  slug: rillet-vendors-api
- baseURL: https://api.rillet.com
  baseurl_source: declared
  description: The Webhooks API from Rillet — 0 operation(s) for webhooks.
  name: Rillet Webhooks API
  slug: rillet-webhooks-api
artifact_total: 67
asyncapis:
- description: ''
  name: Rillet Webhooks
  slug: rillet-webhooks
collections:
- collection_type: open
  name: Rillet Accounting API Key API
  slug: open-rillet-api-key-api
- collection_type: open
  name: Rillet Accounting API Key Bank accounts API
  slug: open-rillet-bank-accounts-api
- collection_type: open
  name: Rillet Accounting API Key Bank Transactions API
  slug: open-rillet-bank-transactions-api
- collection_type: open
  name: Rillet Accounting API Key Bill Payments API
  slug: open-rillet-bill-payments-api
- collection_type: open
  name: Rillet Accounting API Key Bills API
  slug: open-rillet-bills-api
- collection_type: open
  name: Rillet Accounting API Key Books periods API
  slug: open-rillet-books-periods-api
- collection_type: open
  name: Rillet Accounting API Key Charges API
  slug: open-rillet-charges-api
- collection_type: open
  name: Rillet Accounting API Key Chart of Accounts API
  slug: open-rillet-chart-of-accounts-api
- collection_type: open
  name: Rillet Accounting API Key Contract Items API
  slug: open-rillet-contract-items-api
- collection_type: open
  name: Rillet Accounting API Key Contracts API
  slug: open-rillet-contracts-api
- collection_type: open
  name: Rillet Accounting API Key Credit Memos API
  slug: open-rillet-credit-memos-api
- collection_type: open
  name: Rillet Accounting API Key Customer Payments API
  slug: open-rillet-customer-payments-api
- collection_type: open
  name: Rillet Accounting API Key Customers API
  slug: open-rillet-customers-api
- collection_type: open
  name: Rillet Accounting API Key Draft Contracts API
  slug: open-rillet-draft-contracts-api
- collection_type: open
  name: Rillet Accounting API Key Fields API
  slug: open-rillet-fields-api
- collection_type: open
  name: Rillet Accounting API Key Health API
  slug: open-rillet-health-api
- collection_type: open
  name: Rillet Accounting API Key Invoice payments API
  slug: open-rillet-invoice-payments-api
- collection_type: open
  name: Rillet Accounting API Key Invoices API
  slug: open-rillet-invoices-api
- collection_type: open
  name: Rillet Accounting API Key Journal Entries API
  slug: open-rillet-journal-entries-api
- collection_type: open
  name: Rillet Accounting API Key Organizations API
  slug: open-rillet-organizations-api
- collection_type: open
  name: Rillet Accounting API Key Products API
  slug: open-rillet-products-api
- collection_type: open
  name: Rillet Accounting API Key Reimbursements API
  slug: open-rillet-reimbursements-api
- collection_type: open
  name: Rillet Accounting API Key Reports API
  slug: open-rillet-reports-api
- collection_type: open
  name: Rillet Accounting API Key Subsidiaries API
  slug: open-rillet-subsidiaries-api
- collection_type: open
  name: Rillet Accounting API Key Tax rates API
  slug: open-rillet-tax-rates-api
- collection_type: open
  name: Rillet Accounting API Key Vendor Credit Applications API
  slug: open-rillet-vendor-credit-applications-api
- collection_type: open
  name: Rillet Accounting API Key Vendor Credits API
  slug: open-rillet-vendor-credits-api
- collection_type: open
  name: Rillet Accounting API Key Vendors API
  slug: open-rillet-vendors-api
common:
- group: other
  href: https://artifacts.apis.io/rillet/capabilities/rillet-capability-edges.yml
  title: Rillet Business Capability Map
  type: CapabilityMap
  url: capabilities/rillet-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.api.rillet.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api.rillet.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.api.rillet.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.api.rillet.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://rillet.com/blog
- group: operate
  title: ''
  type: Support
  url: https://rillet.com/help-center
- group: start
  title: ''
  type: SignUp
  url: https://rillet.com/talk-to-sales
- group: start
  title: ''
  type: Login
  url: https://app.rillet.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rillet.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rillet.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://rillet.com/product/security-and-permissions
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.api.rillet.com/changelog
- group: operate
  href: https://artifacts.apis.io/rillet/changelog/rillet-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rillet-changelog.yml
- group: agent
  href: https://artifacts.apis.io/rillet/mcp/rillet-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rillet-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rillet/llms/rillet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rillet-llms.txt
- group: agent
  href: https://artifacts.apis.io/rillet/well-known/rillet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rillet-well-known.yml
- group: auth
  href: https://artifacts.apis.io/rillet/authentication/rillet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rillet-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rillet/scopes/rillet-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rillet-scopes.yml
- group: auth
  href: https://artifacts.apis.io/rillet/security/rillet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rillet-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/rillet/agentic-access/rillet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rillet-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rillet/conventions/rillet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rillet-conventions.yml
- group: design
  href: https://artifacts.apis.io/rillet/conventions/rillet-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rillet-conventions.yml
- group: design
  href: https://artifacts.apis.io/rillet/errors/rillet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rillet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rillet/lifecycle/rillet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rillet-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.api.rillet.com/docs/getting-started
- group: design
  href: https://artifacts.apis.io/rillet/conformance/rillet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rillet-conformance.yml
- group: start
  href: https://artifacts.apis.io/rillet/sandbox/rillet-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rillet-sandbox.yml
- group: design
  href: https://artifacts.apis.io/rillet/data-model/rillet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rillet-data-model.yml
- group: design
  href: https://artifacts.apis.io/rillet/asyncapi/rillet-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rillet-webhooks.yml
- group: other
  href: https://artifacts.apis.io/rillet/overlays/rillet-accounting-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rillet-accounting-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/rillet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://rillet.com/
- group: commercial
  href: https://artifacts.apis.io/rillet/terms/rillet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rillet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rillet/privacy/rillet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rillet-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/rillet/deprecation/rillet-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/rillet-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/rillet/compliance/rillet-compliance.yml
  title: ''
  type: Attestations
  url: compliance/rillet-compliance.yml
- group: other
  href: https://artifacts.apis.io/rillet/eligibility/rillet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rillet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rillet/ai-preferences/rillet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rillet-ai-preferences.yml
created: '2026-07-17'
description: Rillet is an AI-native, cloud enterprise resource planning (ERP) and general-ledger platform built for modern finance teams. It automates core accounting workflows — general ledger, accounts receivable and payable, bank reconciliation, revenue and contract management, month-end close, and financial reporting — and layers on "Aura AI" for natural-language querying and workflow automation. The Rillet Accounting API (OpenAPI 3.1, 110 operations) exposes accounts, subsidiaries, customers, vendors, products, contracts, invoices, credit memos, bills, journal entries, bank accounts/transactions, reimbursements, and financial-statement reports, with bearer/OAuth2 auth, RFC 9457 errors, idempotency, keyset pagination, signed webhooks, and an official hosted MCP server. Rillet is backed by Creandum, First Round Capital, and ICONIQ.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rillet.png
layout: provider
mcp_servers:
- description: Rillet's official remote MCP server exposes the same features as the Rillet Public API, letting AI assistants (Claude Desktop, Claude Code, Cursor) operate on a Rillet account. Tool access is scoped t
  name: Rillet MCP Server
  slug: rillet-mcp
modified: '2026-07-21'
name: Rillet
nav: Providers
network: true
overview: 'Rillet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including API Key API, Bank accounts API, Bank Transactions API, and 26 more. Tagged areas include Company, Fintech, ERP, Accounting, and Finance.


  The Rillet catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Rillet''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, changelog, and 32 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Rillet API Rules
  rule_count: 54
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 10
  slug: rillet-rules
scopes:
- name: Rillet Scopes
  scope_count: 2
  slug: rillet-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 53.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.99
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 62.5
    developer_ergonomics: 61.0
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/rillet/rillet-2026-08-17T081608.png
security:
- kind: authentication
  name: Rillet Authentication
  slug: rillet-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Rillet Domain Security
  slug: rillet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Invoice a customer and record a payment
  slug: rillet-invoice-customer-and-collect-payment
  url: https://artifacts.apis.io/rillet/skills/rillet-invoice-customer-and-collect-payment.md
- name: Post a journal entry and pull financial reports
  slug: rillet-post-journal-entry-and-pull-reports
  url: https://artifacts.apis.io/rillet/skills/rillet-post-journal-entry-and-pull-reports.md
- name: Record a vendor bill and pay it
  slug: rillet-record-and-pay-a-bill
  url: https://artifacts.apis.io/rillet/skills/rillet-record-and-pay-a-bill.md
slug: rillet
tags:
- Company
- Fintech
- ERP
- Accounting
- Finance
- General Ledger
- Accounts Receivable
- Accounts Payable
- Invoicing
- Software-as-a-Service
website: https://rillet.com/
---
