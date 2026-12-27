---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 0
  name: Slash Agentic Access
  operation_count: 124
  slug: joinslash-com-agentic-access
  summary_line: 124 operations · 53 acting
api_count: 1
apis:
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Account API from Slash — 4 operation(s) for account.
  name: Slash Account API
  phrasing_intents:
  - id: getAccount
    intent: List accounts I have access to
    question: Which accounts can I see across all my legal entities?
  - id: getAccountByAccountId
    intent: Get a single account
    question: What details are stored for one account?
  - id: getAccountByAccountIdBalance
    intent: Get an account's balances
    question: What cash and credit balances does a charge card account have?
  - id: getAccountByAccountIdAuthorizationWebhook
    intent: Get an account's authorization webhook
    question: Where is the real-time authorization webhook for an account pointing?
  - id: putAccountByAccountIdAuthorizationWebhook
    intent: Replace an account's authorization webhook
    question: How do I set the real-time authorization webhook for an account?
  - id: patchAccountByAccountIdAuthorizationWebhook
    intent: Update an account's authorization webhook
    question: Can I change just the URL of an existing authorization webhook?
  phrasing_ops: 6
  slug: joinslash-com-account-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Agent Requests API from Slash — 2 operation(s) for agent requests.
  name: Slash Agent Requests API
  phrasing_intents:
  - id: getAgentRequest
    intent: List agent requests
    question: Which write requests made by my read-only key are still pending?
  - id: getAgentRequestByAgentRequestId
    intent: Check an agent request
    question: Has my deferred write request been approved yet?
  phrasing_ops: 2
  slug: joinslash-com-agent-requests-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Analytics API from Slash — 1 operation(s) for analytics.
  name: Slash Analytics API
  phrasing_intents:
  - id: postAnalytics
    intent: Run a SQL query against my data
    question: How do I run a SQL query against my transactions and cards?
  phrasing_ops: 1
  slug: joinslash-com-analytics-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Card API from Slash — 5 operation(s) for card.
  name: Slash Card API
  phrasing_intents:
  - id: getCard
    intent: List cards
    question: Which cards do I have access to?
  - id: postCard
    intent: Create a card
    question: How do I create a virtual card for a cardholder?
  - id: patchCardByCardId
    intent: Update a card
    question: How do I rename a card or change its status?
  - id: getCardByCardId
    intent: Get a card
    question: What are the details of one card?
  - id: getCardByCardIdUtilization
    intent: Get a card's utilization
    question: How much of a card's limit has been used?
  - id: getCardByCardIdModifier
    intent: Get a card's modifiers
    question: Which modifiers are set on a card?
  - id: putCardByCardIdModifier
    intent: Set a card modifier
    question: How do I turn on a modifier like only allow recurring payments?
  - id: patchCardByCardIdSpendingConstraint
    intent: Update a card's spending constraint
    question: Can I add a merchant rule to a card without replacing its other spending rules?
  phrasing_ops: 9
  slug: joinslash-com-card-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Card Group API from Slash — 4 operation(s) for card group.
  name: Slash Card Group API
  phrasing_intents:
  - id: getCardGroup
    intent: List card groups
    question: Which card groups do I own?
  - id: postCardGroup
    intent: Create a card group
    question: How do I create a card group?
  - id: patchCardGroupByCardGroupId
    intent: Rename or update a card group
    question: How do I rename a card group?
  - id: getCardGroupByCardGroupId
    intent: Get a card group
    question: What are the details of one card group?
  - id: getCardGroupByCardGroupIdUtilization
    intent: Get a card group's utilization
    question: How much of my card group's limit have I used?
  - id: patchCardGroupByCardGroupIdSpendingConstraint
    intent: Partially update a card group's spending constraint
    question: Can I add a merchant rule to a card group without replacing the rest?
  - id: putCardGroupByCardGroupIdSpendingConstraint
    intent: Replace a card group's spending constraint
    question: How do I fully replace a card group's spending constraint?
  phrasing_ops: 7
  slug: joinslash-com-card-group-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Card Product API from Slash — 1 operation(s) for card product.
  name: Slash Card Product API
  phrasing_intents:
  - id: getCardProduct
    intent: List card products
    question: What card products are available for issuing?
  phrasing_ops: 1
  slug: joinslash-com-card-product-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Cardholder API from Slash — 1 operation(s) for cardholder.
  name: Slash Cardholder API
  phrasing_intents:
  - id: getCardholder
    intent: List cardholders for my legal entity
    question: Which cardholders exist under my legal entity?
  phrasing_ops: 1
  slug: joinslash-com-cardholder-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Checkout Session API from Slash — 2 operation(s) for checkout session.
  name: Slash Checkout Session API
  phrasing_intents:
  - id: getCheckoutSession
    intent: List checkout sessions
    question: Which hosted checkout sessions have been created?
  - id: postCheckoutSession
    intent: Create a hosted checkout session
    question: How do I collect a card payment through the hosted checkout?
  - id: getCheckoutSessionByCheckoutSessionId
    intent: Get a checkout session
    question: Has the payment on a checkout session settled?
  - id: patchCheckoutSessionByCheckoutSessionId
    intent: Change an open checkout session
    question: Can I change the amount on a checkout session before the buyer pays?
  phrasing_ops: 4
  slug: joinslash-com-checkout-session-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Contact API from Slash — 3 operation(s) for contact.
  name: Slash Contact API
  phrasing_intents:
  - id: getContact
    intent: List contacts
    question: Which customers and vendors can I bill?
  - id: postContact
    intent: Create a contact
    question: How do I add a new customer to bill?
  - id: getContactByContactId
    intent: Get a contact
    question: What are the details of one contact?
  - id: patchContactByContactId
    intent: Update a contact
    question: How do I change a customer's email?
  - id: getContactByContactIdAchDebitRecurring
    intent: Check recurring ACH debit
    question: Is a contact's bank account set up for recurring ACH debits?
  phrasing_ops: 5
  slug: joinslash-com-contact-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Crypto API from Slash — 1 operation(s) for crypto.
  name: Slash Crypto API
  phrasing_intents:
  - id: postCryptoOfframp
    intent: List crypto offramp options
    question: Which rails can I offramp crypto to from a virtual account?
  phrasing_ops: 1
  slug: joinslash-com-crypto-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Customer API from Slash — 3 operation(s) for customer.
  name: Slash Customer API
  phrasing_intents:
  - id: getCustomer
    intent: List customers
    question: Which customers have been set up as billing recipients?
  - id: postCustomer
    intent: Create a customer
    question: How do I add a new customer to my legal entity?
  - id: getCustomerByCustomerId
    intent: Get a customer
    question: What are the details of one customer?
  - id: patchCustomerByCustomerId
    intent: Update a customer
    question: How do I change a customer's email or phone?
  - id: getCustomerByCustomerIdAchDebitRecurring
    intent: Check recurring ACH debit
    question: Is there an active recurring ACH debit for this customer?
  phrasing_ops: 5
  slug: joinslash-com-customer-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Developer Account API from Slash — 1 operation(s) for developer account.
  name: Slash Developer Account API
  phrasing_intents:
  - id: postDeveloperAccountByDeveloperAccountIdApplication
    intent: Create a developer application
    question: How do I register a new developer application under my account?
  phrasing_ops: 1
  slug: joinslash-com-developer-account-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Developer Application API from Slash — 2 operation(s) for developer application.
  name: Slash Developer Application API
  phrasing_intents:
  - id: getDeveloperApplicationByDeveloperApplicationId
    intent: Get a developer application
    question: How do I look up a developer application by its ID?
  - id: patchDeveloperApplicationByDeveloperApplicationId
    intent: Rename or update a developer application
    question: Can I rename a developer application?
  - id: postDeveloperApplicationByDeveloperApplicationIdSecret
    intent: Create or regenerate a developer app's client secret
    question: How do I get a new OAuth client secret for a developer application?
  phrasing_ops: 3
  slug: joinslash-com-developer-application-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Expense Report API from Slash — 7 operation(s) for expense report.
  name: Slash Expense Report API
  phrasing_intents:
  - id: getExpenseReport
    intent: List expense reports
    question: Which employee expense reports have been submitted?
  - id: postExpenseReport
    intent: Submit an expense report
    question: How do I submit an expense report for reimbursement?
  - id: getExpenseReportByExpenseReportId
    intent: Get an expense report
    question: What are the details of one expense report?
  - id: patchExpenseReportByExpenseReportId
    intent: Update an expense report
    question: Can I edit an expense report that is still pending review?
  - id: postExpenseReportByExpenseReportIdApprove
    intent: Approve an expense report
    question: How do I approve an expense report and start the payout?
  - id: postExpenseReportByExpenseReportIdReject
    intent: Reject an expense report
    question: How do I reject an expense report with a reason?
  - id: postExpenseReportReceipt
    intent: Upload a receipt for an expense report
    question: Can I upload a receipt image so the amount and merchant are extracted automatically?
  - id: patchExpenseReportBulkAction
    intent: Bulk approve, reject or cancel expense reports
    question: Can I approve several expense reports in one request?
  phrasing_ops: 9
  slug: joinslash-com-expense-report-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Fdx API from Slash — 8 operation(s) for fdx.
  name: Slash Fdx API
  phrasing_intents:
  - id: getFdxCustomersCurrent
    intent: Get my current customer ID
    question: Which customer ID is my current user authenticated as?
  - id: getFdxAccounts
    intent: List all FDX accounts
    question: What FDX accounts exist in my organization?
  - id: getFdxAccountsByAccountId
    intent: Get an account's balances and liabilities
    question: What are the balances and liabilities for a specific FDX account?
  - id: getFdxAccountsByAccountIdContact
    intent: Get an account's contact information
    question: Who is the contact person for a given FDX account?
  - id: getFdxAccountsByAccountIdStatements
    intent: Search an account's statements
    question: Can I pull the statements for an FDX account between two dates?
  - id: getFdxAccountsByAccountIdStatementsByStatementId
    intent: Get an account statement as a PDF
    question: Can I download a specific statement for an FDX account as a PDF?
  - id: getFdxAccountsByAccountIdTransactions
    intent: Search an account's transactions
    question: Can I pull the transactions for an FDX account between two dates?
  - id: getFdxAccountsByAccountIdPaymentNetworks
    intent: List payment networks supported by an account
    question: Which payment networks can an FDX account send and receive on?
  phrasing_ops: 8
  slug: joinslash-com-fdx-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Invoice API from Slash — 14 operation(s) for invoice.
  name: Slash Invoice API
  phrasing_intents:
  - id: getInvoice
    intent: List invoices
    question: Which invoices have I sent to a customer?
  - id: postInvoice
    intent: Create an invoice for a customer
    question: How do I bill a customer for a service?
  - id: getInvoiceByInvoiceId
    intent: Get an invoice
    question: What are the details of one invoice?
  - id: patchInvoiceByInvoiceId
    intent: Update an invoice
    question: Can I change the payment methods on an invoice?
  - id: getInvoiceByInvoiceIdPaymentDetails
    intent: Get payment details for an invoice
    question: Which transactions have been paid on an invoice?
  - id: postInvoiceByInvoiceIdVoid
    intent: Void an invoice
    question: Can I cancel an invoice so it can't be paid?
  - id: postInvoiceByInvoiceIdReconcile
    intent: Link transactions to an invoice
    question: How do I mark an invoice as paid by linking transactions?
  - id: postInvoiceByInvoiceIdUnreconcile
    intent: Unlink transactions from an invoice
    question: Can I remove the payment link from an invoice?
  phrasing_ops: 20
  slug: joinslash-com-invoice-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Legal Entity API from Slash — 1 operation(s) for legal entity.
  name: Slash Legal Entity API
  phrasing_intents:
  - id: getLegalEntity
    intent: List legal entities I can access
    question: Which legal entities do I have access to?
  phrasing_ops: 1
  slug: joinslash-com-legal-entity-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Merchant API from Slash — 2 operation(s) for merchant.
  name: Slash Merchant API
  phrasing_intents:
  - id: getMerchant
    intent: List available merchant IDs
    question: Which merchant IDs are available to list?
  - id: getMerchantByMerchantId
    intent: Get a merchant by ID
    question: How do I fetch the details of one merchant?
  phrasing_ops: 2
  slug: joinslash-com-merchant-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Merchant Category API from Slash — 1 operation(s) for merchant category.
  name: Slash Merchant Category API
  phrasing_intents:
  - id: getMerchantCategory
    intent: List merchant category IDs
    question: Which merchant category IDs can I use for a payment?
  phrasing_ops: 1
  slug: joinslash-com-merchant-category-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Oauth2 API from Slash — 2 operation(s) for oauth2.
  name: Slash Oauth2 API
  phrasing_intents:
  - id: postOauth2Token
    intent: Get or refresh an OAuth access token
    question: How do I exchange an authorization code for an access token?
  - id: getOauth2Userinfo
    intent: Get the signed-in user's profile
    question: How do I get the profile of the user who is signed in?
  - id: postOauth2Userinfo
    intent: Send a user profile update to userinfo
    question: Can I post a user profile update to the userinfo endpoint?
  phrasing_ops: 3
  slug: joinslash-com-oauth2-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Payment Intent API from Slash — 2 operation(s) for payment intent.
  name: Slash Payment Intent API
  phrasing_intents:
  - id: getPaymentIntent
    intent: List payment intents
    question: Which payment intents have I created for my legal entity?
  - id: getPaymentIntentByPaymentIntentId
    intent: Get a payment intent
    question: Has a specific payment intent settled yet?
  phrasing_ops: 2
  slug: joinslash-com-payment-intent-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Payments API from Slash — 4 operation(s) for payments.
  name: Slash Payments API
  phrasing_intents:
  - id: getPaymentsPaymentIntent
    intent: List payment intents
    question: Which payment intents have been created for my legal entity?
  - id: postPaymentsPaymentIntent
    intent: Create a payment intent
    question: How do I create a payment intent for a customer?
  - id: getPaymentsPaymentIntentByPaymentIntentId
    intent: Get a payment intent
    question: Has a specific payment intent settled?
  - id: patchPaymentsPaymentIntentByPaymentIntentId
    intent: Update a pending payment intent
    question: Can I change the amount of a payment intent that is still pending?
  - id: getPaymentsRefund
    intent: List refunds
    question: What refunds have been issued for a payment?
  - id: postPaymentsRefund
    intent: Refund a payment
    question: How do I refund a customer's payment?
  - id: getPaymentsRefundByRefundId
    intent: Get a refund
    question: Has a particular refund been processed?
  phrasing_ops: 7
  slug: joinslash-com-payments-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Refund API from Slash — 2 operation(s) for refund.
  name: Slash Refund API
  phrasing_intents:
  - id: getRefund
    intent: List refunds
    question: Which refunds have I issued?
  - id: postRefund
    intent: Refund a payment
    question: How do I refund part of a payment?
  - id: getRefundByRefundId
    intent: Get a refund
    question: What is the status of one refund?
  phrasing_ops: 3
  slug: joinslash-com-refund-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Slash Public API API from Slash — 0 operation(s) for slash public api.
  name: Slash Slash Public API
  slug: joinslash-com-slash-public-api-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Task API from Slash — 4 operation(s) for task.
  name: Slash Task API
  phrasing_intents:
  - id: getTask
    intent: List tasks assigned to me
    question: Which tasks have I been assigned to?
  - id: getTaskSchema
    intent: List task types and their filters
    question: What task types are registered and what can I filter them by?
  - id: getTaskByTaskId
    intent: Get a single task
    question: What are the details of one task?
  - id: postTaskByTaskIdAct
    intent: Approve or reject a task
    question: How do I approve a payment approval task?
  phrasing_ops: 4
  slug: joinslash-com-task-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Tokens API from Slash — 1 operation(s) for tokens.
  name: Slash Tokens API
  phrasing_intents:
  - id: getTokensPrices
    intent: Get real-time prices for crypto tokens
    question: What is the current price of Bitcoin and Ethereum?
  phrasing_ops: 1
  slug: joinslash-com-tokens-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Transaction API from Slash — 5 operation(s) for transaction.
  name: Slash Transaction API
  phrasing_intents:
  - id: getTransaction
    intent: List transactions
    question: Which transactions have been authorized on a given card?
  - id: getTransactionAggregation
    intent: Aggregate transactions
    question: What is the total spend on a card over a date range?
  - id: getTransactionByTransactionId
    intent: Get a transaction
    question: What are the details of one transaction?
  - id: patchTransactionByTransactionIdNote
    intent: Add a note to a transaction
    question: Can I annotate a transaction with a note?
  - id: getTransactionByTransactionIdFeeDetails
    intent: Get a transaction's fee breakdown
    question: How are the fees broken down on a transaction?
  phrasing_ops: 5
  slug: joinslash-com-transaction-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Transfer API from Slash — 1 operation(s) for transfer.
  name: Slash Transfer API
  phrasing_intents:
  - id: postTransferVirtualAccount
    intent: Transfer money between virtual accounts
    question: How do I move money from one virtual account to another?
  phrasing_ops: 1
  slug: joinslash-com-transfer-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Transfers API from Slash — 1 operation(s) for transfers.
  name: Slash Transfers API
  phrasing_intents:
  - id: postTransfersBookTransfer
    intent: Move money instantly between two accounts
    question: How do I send money instantly from one Slash account to another?
  phrasing_ops: 1
  slug: joinslash-com-transfers-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Virtual Account API from Slash — 2 operation(s) for virtual account.
  name: Slash Virtual Account API
  phrasing_intents:
  - id: getVirtualAccount
    intent: List virtual accounts
    question: Which virtual accounts exist under my account?
  - id: postVirtualAccount
    intent: Create a virtual account
    question: How do I create a virtual account under an account?
  - id: getVirtualAccountByVirtualAccountId
    intent: Get a virtual account
    question: What are the details of one virtual account?
  - id: patchVirtualAccountByVirtualAccountId
    intent: Update a virtual account
    question: How do I rename an existing virtual account?
  phrasing_ops: 4
  slug: joinslash-com-virtual-account-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  description: The Webhook API from Slash — 2 operation(s) for webhook.
  name: Slash Webhook API
  phrasing_intents:
  - id: getWebhook
    intent: List webhook endpoints
    question: Which webhook endpoints are configured for my account?
  - id: postWebhook
    intent: Create a webhook endpoint
    question: How do I receive payment notifications at my own URL?
  - id: getWebhookByWebhookId
    intent: Get a webhook endpoint
    question: What URL and events does one webhook endpoint deliver to?
  - id: patchWebhookByWebhookId
    intent: Pause, archive or change a webhook's events
    question: How do I pause a webhook that keeps failing?
  phrasing_ops: 4
  slug: joinslash-com-webhook-api
- baseURL: https://api.slash.com
  baseurl_source: declared
  conformant_ops: 2
  description: The .well Known API from Slash — 2 operation(s) for .well known.
  name: Slash .well Known API
  phrasing_intents:
  - id: getWellKnownOpenidConfiguration
    intent: Get the OpenID configuration document
    question: Where is the OpenID configuration document for my client?
  - id: getWellKnownOauthAuthorizationServer
    intent: Get the OAuth authorization server metadata
    question: Where can an OAuth client find the authorization server metadata?
  phrasing_ops: 2
  slug: joinslash-com-well-known-api
artifact_total: 41
asyncapis:
- description: ''
  name: Joinslash Com Webhooks
  slug: joinslash-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/joinslash-com/capabilities/joinslash-com-capability-edges.yml
  title: Slash Business Capability Map
  type: CapabilityMap
  url: capabilities/joinslash-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/joinslash-com/agentic-access/joinslash-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/joinslash-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/joinslash-com/plans/joinslash-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/joinslash-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/joinslash-com/rules/joinslash-com-rules.yml
  title: ''
  type: Spectral
  url: rules/joinslash-com-rules.yml
- group: design
  href: https://artifacts.apis.io/joinslash-com/json-ld/joinslash-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/joinslash-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/joinslash-com/vocabulary/joinslash-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/joinslash-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/joinslash-com/asyncapi/joinslash-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/joinslash-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/joinslash-com/data-model/joinslash-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/joinslash-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/joinslash-com/changelog/joinslash-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/joinslash-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/joinslash-com/conventions/joinslash-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/joinslash-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/joinslash-com/conventions/joinslash-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/joinslash-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/joinslash-com/authentication/joinslash-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/joinslash-com-authentication.yml
- group: build
  href: https://artifacts.apis.io/joinslash-com/errors/joinslash-com-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/joinslash-com-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/joinslash-com/errors/joinslash-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/joinslash-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/joinslash-com/conformance/joinslash-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/joinslash-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/joinslash-com/llms/joinslash-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/joinslash-com-llms.txt
- group: other
  href: https://artifacts.apis.io/joinslash-com/a2a/joinslash-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/joinslash-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/joinslash-com/well-known/joinslash-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/joinslash-com-security.txt
- group: agent
  href: https://artifacts.apis.io/joinslash-com/well-known/joinslash-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/joinslash-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/joinslash-com/hosts/joinslash-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/joinslash-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/joinslash-com/vendors/joinslash-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/joinslash-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.slash.com/legal/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.slash.com/company/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.slash.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/joinslash-com/security/joinslash-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/joinslash-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/joinslash-com/security/joinslash-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joinslash-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.slash.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.slash.com/platform/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.slash.com/platform/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.slash.com/platform/api
- group: operate
  title: ''
  type: Support
  url: https://www.slash.com/help-center
- group: company
  title: ''
  type: Blog
  url: https://www.slash.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.slash.com/pricing
- group: company
  title: ''
  type: Website
  url: https://slash.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.slash.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.slash.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.slash.com/api-reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/slashfi
- group: other
  href: https://artifacts.apis.io/joinslash-com/privacy/joinslash-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/joinslash-com-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.slash.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.slash.com/.well-known/skills/index.json
created: '2026-10-25'
description: Slash provides a modern business banking platform offering corporate cards, treasury services, stablecoin payments, and global payments API. Founded to simplify financial operations for enterprises, Slash supports multi‑entity accounting, expense management, and working capital solutions. Backed by a $100M Series C round, the company serves e‑commerce, agencies, healthcare, and Web3 sectors, handling over $30 bn yearly payment volume. The platform emphasizes low fees, transparent pricing, and developer-friendly APIs for payments, invoicing, and analytics.
finops:
- has_sources: true
  method: derived
  name: Slash Finops
  primary_unit: subscription
  service_category: ''
  slug: joinslash-com-finops
  template: false
image: https://www.slash.com/images/social-previews/index.jpg
jsonld:
- class_count: 120
  name: Joinslash Com Context
  property_count: 315
  slug: joinslash-com-context
layout: provider
modified: '2026-10-25'
name: Slash
nav: Providers
network: true
overview: 'Slash publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Account API, Agent Requests API, Analytics API, and 29 more. Tagged areas include Fintech, Payments, Banking, and Enterprise.


  The Slash catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Slash''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 34 more developer resources.'
plans:
- name: Slash Plans Pricing
  plan_count: 2
  slug: joinslash-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Slash API Rules
  rule_count: 14
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 4
  slug: joinslash-com-rules
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 20.4
      score: 25.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 55.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.06
  coverage:
    artifact_dirs: 33
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 65.9
    developer_ergonomics: 62.1
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 57.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 33
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/joinslash-com/joinslash-com-2026-11-03T134224.png
security:
- kind: authentication
  name: Slash Authentication
  slug: joinslash-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Slash Domain Security
  slug: joinslash-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Slash Vulnerability Disclosure
  slug: joinslash-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: joinslash-com
tags:
- Fintech
- Payments
- Banking
- Enterprise
website: https://www.slash.com
---
