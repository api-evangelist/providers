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
    event_surface_described: verified
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 2
  name: Versapay Agentic Access
  operation_count: 106
  slug: versapay-agentic-access
  summary_line: 106 operations · 53 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: The Agreements API from Versapay — 7 operation(s) for agreements.
  name: Versapay Agreements API
  phrasing_intents:
  - id: postApiDebitAgreements
    intent: Create a direct debit agreement
    question: How do I set up a recurring debit from a customer's bank account?
  - id: getApiDebitAgreementsSent
    intent: List agreements I've sent
    question: Which debit agreements have I sent out?
  - id: getApiDebitAgreementsReceived
    intent: List agreements I've received
    question: What debit agreements have been sent to me?
  - id: postApiDebitAgreementsByTokenApprove
    intent: Approve a received debit agreement
    question: How do I accept a debit agreement sent to my account?
  - id: postApiDebitAgreementsByTokenCancel
    intent: Cancel a sent debit agreement
    question: Can I cancel a debit agreement I sent before it's approved?
  - id: postApiDebitAgreementsByTokenReject
    intent: Reject a pending debit agreement
    question: How do I turn down a debit agreement that's still pending?
  - id: revokeAgreement
    intent: Revoke an approved debit agreement
    question: How do I stop a customer from debiting my account under an agreement?
  phrasing_ops: 7
  slug: versapay-agreements-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: 'Visit your account settings in `UAT` (https://uat.versapay.com/account) or `Production` (https://secure.versapay.com/account) to setup API credentials needed for authentication as well as webhooks to '
  name: Versapay Authentication API
  phrasing_intents:
  - id: whoami
    intent: Check which account my API key is for
    question: Which Versapay account does my current API key belong to?
  phrasing_ops: 1
  slug: versapay-authentication-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: Autopays are a digital analog to paper pre-authorized debit agreements that businesses could use, for instance, for monthly billing.
  name: Versapay Autopay API
  phrasing_intents:
  - id: postApiAutopay
    intent: Set up an autopay
    question: How do I set up a recurring autopay for a customer?
  - id: putApiAutopay
    intent: Change the fund behind an autopay
    question: How do I switch the bank account an autopay debits?
  - id: getApiAutopay
    intent: List a customer's autopays
    question: Which autopay agreements does a customer have set up?
  - id: revokeAutopay
    intent: Revoke an approved autopay
    question: How do I stop an autopay from charging my account?
  phrasing_ops: 4
  slug: versapay-autopay-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: Card Present EMV payment transactions require a Versapay certified point-of-sale terminal. Contact support@versapay.com for support & setup for POS/CP EMV enablement.
  name: Versapay Card Present EMV API
  phrasing_intents:
  - id: postApiGatewayV1Terminal
    intent: Send a command to a card-present terminal
    question: How do I send a command to a card-present terminal?
  phrasing_ops: 1
  slug: versapay-card-present-emv-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: As a supplier your customers collaborate with you through comments about invoices and/or payments.
  name: Versapay Collaboration API
  phrasing_intents:
  - id: postApiInvoicesByInvoiceNumberDisputesClose
    intent: Close an invoice dispute
    question: How do I close a dispute on an invoice?
  - id: getApiExportsDisputes
    intent: Export open and closed disputes
    question: Which disputes are open or closed on my invoices?
  - id: getApiExportsComments
    intent: Export customer and invoice comments
    question: Can I export customer comments on invoices?
  phrasing_ops: 3
  slug: versapay-collaboration-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: 'As a supplier your customers are the entities that are invoiced. ## Webhooks When using Webhooks, your application will be notified when key events are triggered for a customer.'
  name: Versapay Customers API
  phrasing_intents:
  - id: postApiImportsCustomer
    intent: Create or update a customer record
    question: How do I add a new customer to Versapay with their billing address and credit limit?
  - id: getApiExportsCustomerByIdentifier
    intent: Get a customer record
    question: What are the details of a customer with a given identifier?
  - id: getApiExportsCustomers
    intent: Export customers created since a watermark
    question: How do I pull all new customers created since my last sync?
  - id: getApiExportsCustomersRecent
    intent: Export customers updated in the last 7 days
    question: Which customers have been updated in the past week?
  - id: getApiExportsCustomerByIdentifierOpenInvoices
    intent: List open invoices for a customer
    question: What invoices still have a balance for a particular customer?
  - id: postApiInvitations
    intent: Invite a contact to a customer
    question: How do I invite a new contact to a customer's account?
  - id: deleteApiInvitations
    intent: Cancel a customer contact invitation
    question: How do I cancel an invitation sent to a customer contact?
  - id: postApiImportsCustomersByIdentifierUpdateIdentifier
    intent: Rename a customer's identifier
    question: How do I change a customer's identifier?
  phrasing_ops: 8
  slug: versapay-customers-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: Operations available to developers
  name: Versapay Developers API
  phrasing_intents:
  - id: createSession
    intent: Start a payment session
    question: How do I start a payment session for a guest checkout?
  - id: createWallet
    intent: Create a wallet for a known customer
    question: How do I create a wallet for a logged-in customer?
  - id: createSale
    intent: Process an order with a payment
    question: How do I send an order to Versapay and pay for it in one step?
  - id: finalizeSale
    intent: Finalize an order
    question: How do I mark an order as finalized so it can be imported?
  - id: createPayment
    intent: Authorize a payment on an order
    question: How do I authorize a card payment against an existing order?
  - id: getGiftCardBalance
    intent: Check a gift card balance
    question: How much is left on a gift card fund token?
  - id: postSessionsByIdApplepayValidatemerchant
    intent: Validate an Apple Pay merchant session
    question: How do I validate an Apple Pay merchant session?
  phrasing_ops: 7
  slug: versapay-developers-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: As a supplier divisions are used to group your invoices.
  name: Versapay Divisions API
  phrasing_intents:
  - id: postApiImportsDivision
    intent: Create or update a division
    question: How do I add a new division to my Versapay account?
  phrasing_ops: 1
  slug: versapay-divisions-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: As a supplier you can upload customer, invoice, and payment data in CSV file formats.
  name: Versapay File Imports API
  phrasing_intents:
  - id: postApiImports
    intent: Import a CSV file of payments
    question: How do I upload a CSV file of payments to import?
  - id: getApiImports
    intent: List recent import batches
    question: What import batches have I run recently?
  - id: viewInProgressBatches
    intent: List in-progress import batches
    question: Which import batches are still processing?
  - id: viewCompletedBatches
    intent: List completed import batches
    question: Which import batches finished successfully?
  - id: viewBatchDetail
    intent: View an import batch
    question: What happened in a particular import batch?
  - id: viewEchoResults
    intent: View tokenized results of imported payments
    question: Where can I see the wallet, fund and vault tokens from a payment import?
  - id: viewBatchError
    intent: View errors in an import batch
    question: Why did an import batch fail?
  - id: getApiExportsInvoiceReconByBatchFileId
    intent: Export invoice reconciliation results
    question: Did the invoices in my import reconcile?
  phrasing_ops: 9
  slug: versapay-file-imports-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: The Fund Sources API from Versapay — 2 operation(s) for fund sources.
  name: Versapay Fund Sources API
  phrasing_intents:
  - id: getApiFunds
    intent: List my fund sources
    question: Which bank accounts and cards are on file as fund sources?
  - id: postApiVaultBank
    intent: Vault a bank account for transactions
    question: How do I save a bank account so I can pay from it later?
  phrasing_ops: 2
  slug: versapay-fund-sources-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: Provisioned gift cards can be activated/enabled (or deactivated/disabled) as well as have their balances loaded/re-loaded with an amount. Contact support@versapay.com for support & setup for Gift Card
  name: Versapay Gift Cards API
  phrasing_intents:
  - id: postApiGatewayV1GiftCard
    intent: Activate and load a gift card
    question: How do I activate a gift card and load it with an amount?
  - id: postApiGatewayV1GiftCardRead
    intent: Read a gift card balance
    question: What is the current balance of a gift card?
  phrasing_ops: 2
  slug: versapay-gift-cards-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: Operations intended only to the iframe front end
  name: Versapay Internal API
  phrasing_intents:
  - id: getSessionById
    intent: Get a payment session
    question: What options does a payment session offer for building the iframe?
  - id: getToken
    intent: Tokenize a card or bank account
    question: How do I tokenize a card number so I can pay with it?
  - id: updateWalletCreditCard
    intent: Update a credit card in a wallet
    question: Can I change the expiration date on a saved credit card?
  - id: deleteWalletCreditCard
    intent: Remove a credit card from a wallet
    question: How do I remove a saved credit card from a customer's wallet?
  - id: updateWalletBankAccount
    intent: Update a bank account in a wallet
    question: Can I change the name on a saved bank account?
  - id: deleteWalletBankAccount
    intent: Remove a bank account from a wallet
    question: How do I remove a saved bank account from a customer's wallet?
  phrasing_ops: 6
  slug: versapay-internal-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: 'As a supplier invoices are your receivables. ## Webhooks When using Webhooks, your application will be notified when key events are triggered for an invoice.'
  name: Versapay Invoices API
  phrasing_intents:
  - id: postApiImportsInvoice
    intent: Import an invoice from a file
    question: How do I import an invoice from a file into Versapay?
  - id: postApiImportsInvoiceByInvoiceNumberAttachment
    intent: Attach a PDF to an invoice
    question: How do I add a PDF attachment to an existing invoice?
  - id: getApiExportsInvoiceByNumberOrId
    intent: View an invoice
    question: How do I view a single invoice by its number?
  - id: getApiExportsInvoicesRecent
    intent: Export invoices updated in the last 7 days
    question: Which invoices were updated in the past week?
  - id: getApiExportsOpenInvoices
    intent: Export open invoices
    question: What invoices still have an open balance?
  phrasing_ops: 5
  slug: versapay-invoices-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: 'As a supplier a payments are made by customers for invoices issued to them. ## Webhooks When using Webhooks, your application will be notified when key events are triggered for a payment.'
  name: Versapay Invoicing Payments API
  phrasing_intents:
  - id: postApiImportsPayment
    intent: Record a customer payment against an invoice
    question: How do I post a payment a customer made against an invoice?
  - id: getApiExportsPaymentByReferenceOrToken
    intent: View a recorded payment
    question: What details are stored for a payment I posted?
  - id: getApiExportsPaymentAmounts
    intent: Export payment allocations
    question: Which invoice amounts were paid in each payment?
  - id: getApiExportsPayments
    intent: Export payments received
    question: Which payments have been received on my account?
  - id: getApiExportsPaymentsRecent
    intent: Export payments updated in the last 7 days
    question: Which payments were updated in the last week?
  phrasing_ops: 5
  slug: versapay-invoicing-payments-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: As a supplier you can notify customers about their invoices.
  name: Versapay Notifications API
  phrasing_intents:
  - id: postApiNotificationsRemindByNumberOrId
    intent: Remind a customer about one invoice
    question: How do I remind a customer about a single overdue invoice?
  - id: postApiNotificationsRemind
    intent: Remind customers about several invoices
    question: Can I send reminders to recipients of many invoices in one request?
  - id: postApiNotificationsDirectMessage
    intent: Send a direct email notification
    question: How do I email a customer directly about an invoice?
  phrasing_ops: 3
  slug: versapay-notifications-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: Onboarding supports the automated process of applying for merchant services. Contact support@versapay.com for support & setup of supplier onboarding partner credentials.
  name: Versapay Onboarding API
  phrasing_intents:
  - id: getTerms
    intent: Get merchant service rates and terms
    question: What are the rates and terms for merchant services?
  - id: addApplication
    intent: Apply for merchant services
    question: How do I apply for a merchant account?
  - id: getApplicationStatus
    intent: Check a merchant application's status
    question: Has my merchant application been approved?
  - id: getApplicationToken
    intent: Find an application's token from its reference
    question: How do I find the application token when I only have the reference token?
  - id: addApplicationSteps
    intent: Record a step of a merchant application
    question: How do I record that I completed a step of the merchant application?
  phrasing_ops: 5
  slug: versapay-onboarding-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: Order-based card/ACH and card present EMV payment transactions include verify, authorize, capture, sale, void, return refund, and return credit transaction types. If participating in a gift card progr
  name: Versapay Order Transactions API
  phrasing_intents:
  - id: postApiGatewayV1OrdersVerify
    intent: Verify a card or bank account before charging
    question: How do I check a customer's card is valid before taking their payment?
  - id: postApiGatewayV1OrdersSale
    intent: Charge a customer's card or bank account
    question: How do I charge a customer for an order right away?
  - id: postApiGatewayV1OrdersCredit
    intent: Issue a return credit (unlinked)
    question: How do I issue a return credit that isn't tied to a specific sale?
  - id: postApiGatewayV1OrdersAuth
    intent: Reserve funds on a card
    question: How do I hold funds on a card before shipping the goods?
  - id: postApiGatewayV1OrdersCapture
    intent: Collect reserved funds
    question: How do I collect the funds a customer's card was authorized for?
  - id: postApiGatewayV1OrdersRefund
    intent: Refund a sale or capture
    question: How do I refund a customer after a sale or capture?
  - id: postApiGatewayV1OrdersVoid
    intent: Reverse a transaction the same day
    question: Can I void a sale or capture before the batch settles?
  - id: getApiExportsTransactionByTokenOrReference
    intent: View an order transaction
    question: How do I look up an order transaction by its token or reference?
  phrasing_ops: 8
  slug: versapay-order-transactions-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: The Order entity represents the sales document in the ERP system. The fields in the ERP system should be aligned as closely as possible with the fields in the order entity, as the gateway will use the
  name: Versapay Orders API
  phrasing_intents:
  - id: createOrder
    intent: Create a sales order
    question: How do I import a new order into Versapay?
  - id: updateOrder
    intent: Update an existing order
    question: Can I change the billing address on an order I already imported?
  - id: getApiExportsOrders
    intent: Export orders since a watermark
    question: How do I pull all orders created since a given watermark?
  - id: getApiExportsOrdersPublished
    intent: Export published orders in batches
    question: Which published orders have come in since my last export, leaving out drafts?
  - id: getApiExportsOrderByIdentifier
    intent: View an order by identifier
    question: How do I look up an order by its identifier?
  phrasing_ops: 5
  slug: versapay-orders-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  conformant_ops: 1
  description: For convenience purposes only, Versapay can supply third party reference data to its partners and users. This data can be used to implement client-side tooling (e.g., fraud mitigation services), but i
  name: Versapay Reference Data API
  phrasing_intents:
  - id: getApiReferenceDataV1ResponseCodes
    intent: List error response codes
    question: Which error codes can the Order Transactions API return?
  - id: getApiReferenceDataV1CountryCodes
    intent: List countries and provinces
    question: Which country codes and provinces are supported?
  - id: getApiReferenceDataV1Bin
    intent: List BIN reference data
    question: Which bank names and card types are mapped to BINs?
  - id: getApiReferenceDataV1BinByBin
    intent: Look up BIN reference data
    question: What bank and card type does a specific BIN belong to?
  phrasing_ops: 4
  slug: versapay-reference-data-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: Settlement Reporting includes retrieval of monthly statements, daily deposit amounts (including fee information), transaction exceptions (ACH reject/return & CC chargeback), and transaction details. C
  name: Versapay Settlement Reporting API
  phrasing_intents:
  - id: getApiGatewayV1SettlementStatements
    intent: List monthly settlement statements
    question: What did I settle last month?
  - id: getApiGatewayV1SettlementStatementsByStatementIdentifier}{format
    intent: Download a monthly statement as PDF or JSON
    question: Can I download my monthly statement as a PDF?
  - id: getApiGatewayV1SettlementBatches
    intent: List daily settlement batches
    question: How much did I settle each day?
  - id: getApiGatewayV1SettlementExceptions
    intent: List ACH and chargeback exceptions
    question: Which ACH returns or chargebacks did I get?
  - id: getApiGatewayV1TransactionsByToken
    intent: View a transaction's details
    question: What happened on a specific transaction?
  - id: getApiGatewayV1OrdersByToken
    intent: View an order's details
    question: What's in a specific order?
  - id: getApiGatewayV1PaymentsByToken
    intent: View an invoicing payment's details
    question: Did an invoicing payment go through?
  phrasing_ops: 7
  slug: versapay-settlement-reporting-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: The Transactions API from Versapay — 4 operation(s) for transactions.
  name: Versapay Transactions API
  phrasing_intents:
  - id: postApiTransactions
    intent: Send a transaction
    question: How do I send money to someone's email?
  - id: getApiTransactions
    intent: List transactions
    question: What transactions have I sent through Versapay?
  - id: getApiTransactionsByTokenOrUniqueReference
    intent: View a transaction
    question: What is the status of a transaction I sent?
  - id: postApiTransactionsByTokenApprove
    intent: Approve a pending transaction
    question: How do I approve a transaction that is waiting for my approval?
  - id: postApiTransactionsByTokenCancel
    intent: Cancel a pending transaction
    question: Can I cancel a transaction before it goes to the bank?
  phrasing_ops: 5
  slug: versapay-transactions-api
- baseURL: https://secure.versapay.com
  baseurl_source: declared
  description: The Wallet entity holds vaulted & secured payment methods owned by a customer (buyer/payor) that can be used to make payments via Collaborative AR (online Portals, AutoPay, Pay Now), Order Transaction
  name: Versapay Wallets API
  phrasing_intents:
  - id: getApiGatewayV1WalletsSearch
    intent: Search a customer's wallets
    question: Which wallets belong to a customer's email address?
  - id: postApiGatewayV1Wallets
    intent: Create a wallet with a payment method
    question: How do I create a wallet and add a card to it in one call?
  - id: getApiGatewayV1WalletsByWalletToken
    intent: View a wallet
    question: What payment methods are on a particular wallet?
  - id: postApiGatewayV1WalletsByWalletTokenMethods
    intent: Add a payment method to a wallet
    question: How do I add a card to an existing wallet?
  - id: patchApiGatewayV1WalletsByWalletTokenMethodsByFundToken
    intent: Update a payment method in a wallet
    question: How do I change the details of a card on a wallet?
  - id: deleteApiGatewayV1WalletsByWalletTokenMethodsByFundToken
    intent: Remove a payment method from a wallet
    question: How do I remove a card from a wallet?
  - id: getApiExportsWallets
    intent: Export all wallets
    question: How do I export every wallet in my account?
  - id: getApiExportsWalletsRecent
    intent: Export wallets updated in the last 7 days
    question: Which wallets were updated in the last week?
  phrasing_ops: 8
  slug: versapay-wallets-api
artifact_total: 94
asyncapis:
- description: ''
  name: Versapay Webhooks
  slug: versapay-webhooks
collections:
- collection_type: open
  name: Versapay API Reference
  slug: open-versapay-api-reference
- collection_type: open
  name: Versapay Ecommerce API
  slug: open-versapay-ecommerce-api
common:
- group: design
  href: https://artifacts.apis.io/versapay/conventions/versapay-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/versapay-conventions.yml
- group: design
  href: https://artifacts.apis.io/versapay/rules/versapay-rules.yml
  title: ''
  type: Spectral
  url: rules/versapay-rules.yml
- group: design
  href: https://artifacts.apis.io/versapay/json-ld/versapay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/versapay-context.jsonld
- group: design
  href: https://artifacts.apis.io/versapay/vocabulary/versapay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/versapay-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/versapay/hosts/versapay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/versapay-hosts.yml
- group: build
  href: https://artifacts.apis.io/versapay/integrations/versapay-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/versapay-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/versapay/vendors/versapay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/versapay-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.versapay.com/
- group: operate
  title: ''
  type: Support
  url: https://help.versapay.com/en/
- group: other
  title: ''
  type: Leadership
  url: https://www.versapay.com/leadership
- group: other
  href: https://artifacts.apis.io/versapay/capabilities/versapay-capability-edges.yml
  title: Versapay Business Capability Map
  type: CapabilityMap
  url: capabilities/versapay-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/versapay/overlays/versapay-api-reference-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/versapay-api-reference-overlay.yaml
- group: other
  href: https://artifacts.apis.io/versapay/overlays/versapay-ecommerce-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/versapay-ecommerce-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/versapay/agentic-access/versapay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/versapay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/versapay/security/versapay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/versapay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/versapay/authentication/versapay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/versapay-authentication.yml
- group: auth
  href: https://artifacts.apis.io/versapay/scopes/versapay-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/versapay-scopes.yml
- group: agent
  href: https://artifacts.apis.io/versapay/well-known/versapay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/versapay-well-known.yml
- group: agent
  href: https://artifacts.apis.io/versapay/mcp/versapay-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/versapay-mcp.yml
- group: agent
  href: https://artifacts.apis.io/versapay/llms/versapay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/versapay-llms.txt
- group: design
  href: https://artifacts.apis.io/versapay/conventions/versapay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/versapay-conventions.yml
- group: design
  href: https://artifacts.apis.io/versapay/errors/versapay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/versapay-problem-types.yml
- group: build
  href: https://artifacts.apis.io/versapay/errors/versapay-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/versapay-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/versapay/lifecycle/versapay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/versapay-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/versapay/lifecycle/versapay-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/versapay-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/versapay/conformance/versapay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/versapay-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://versapay.com/security
- group: start
  href: https://artifacts.apis.io/versapay/sandbox/versapay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/versapay-sandbox.yml
- group: design
  href: https://artifacts.apis.io/versapay/components/versapay-components.yml
  title: ''
  type: Components
  url: components/versapay-components.yml
- group: design
  href: https://artifacts.apis.io/versapay/data-model/versapay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/versapay-data-model.yml
- group: design
  href: https://artifacts.apis.io/versapay/asyncapi/versapay-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/versapay-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/versapay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://versapay.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.versapay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.versapay.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.versapay.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.versapay.com
- group: company
  title: ''
  type: Blog
  url: https://versapay.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://secure.versapay.com/account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://versapay.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://versapay.com/legal/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://versapay.com/security
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/versapay
- group: commercial
  href: https://artifacts.apis.io/versapay/terms/versapay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/versapay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/versapay/privacy/versapay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/versapay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/versapay/eligibility/versapay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/versapay-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/versapay/ai-preferences/versapay-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/versapay-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/versapay/data-license/versapay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/versapay-data-license.yml
created: '2026-07-24'
description: 'Versapay is a Toronto, Canada based B2B payments company focused on accounts receivable (AR) automation and integrated payment acceptance for suppliers and their buyers. Its "Collaborative AR" platform combines electronic invoicing, customer collaboration, cash application, and embedded payment processing so businesses can invoice, get paid, and reconcile inside one workflow, with ERP-adjacent integrations for order-to-cash. Versapay serves the North American mid-market and enterprise segment and, unlike consumer money-movement players in Canada''s Interac-dominated market, sits in the API-native B2B acquiring and AR/AP money-movement layer. Its API posture is genuinely public and honest: developers.versapay.com hosts a Redocly-rendered reference for a broad REST platform API (onboarding, wallets, orders, order transactions, gift cards, card-present EMV, settlement reporting, autopay, customers, invoices, divisions, notifications, and webhooks) plus a separate hosted-iframe
  Ecommerce API for PCI-reduced payment sessions. Authentication is HTTPS Basic access authentication using an API Token and Key issued from the account console, with a UAT sandbox alongside production and a documented webhook event model.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: Agreement
  property_count: 10
  slug: versapay-agreement
- name: ApplePayMerchantValidationRequest
  property_count: 2
  slug: versapay-apple-pay-merchant-validation-request
- name: ApplePayMerchantValidationResponse
  property_count: 11
  slug: versapay-apple-pay-merchant-validation-response
- name: ApplicationCreatedResponse
  property_count: 1
  slug: versapay-application-created-response
- name: ApplicationParameters
  property_count: 4
  slug: versapay-application-parameters
- name: Application
  property_count: 31
  slug: versapay-application
- name: ApplicationStatusResponse
  property_count: 2
  slug: versapay-application-status-response
- name: AutopayCreated
  property_count: 1
  slug: versapay-autopay-created
- name: AutopayResponse
  property_count: 7
  slug: versapay-autopay-response
- name: BankAccount
  property_count: 14
  slug: versapay-bank-account
- name: BankAccountTokenUpdate
  property_count: 1
  slug: versapay-bank-account-token-update
- name: BIN
  property_count: 8
  slug: versapay-bin
- name: BulkReminderResponse
  property_count: 11
  slug: versapay-bulk-reminder-response
- name: Comment
  property_count: 11
  slug: versapay-comment
- name: CreditCardTokenUpdate
  property_count: 4
  slug: versapay-credit-card-token-update
- name: CustomerResponse
  property_count: 61
  slug: versapay-customer-response
- name: Customer
  property_count: 36
  slug: versapay-customer
- name: CustomersResponse
  property_count: 49
  slug: versapay-customers-response
- name: Dispute
  property_count: 18
  slug: versapay-dispute
- name: FileImport
  property_count: 9
  slug: versapay-file-import
- name: FundSource
  property_count: 4
  slug: versapay-fund-source
- name: GiftCardReadRequest
  property_count: 4
  slug: versapay-gift-card-read-request
- name: GiftCardReadResponse
  property_count: 6
  slug: versapay-gift-card-read-response
- name: GiftCardRequest
  property_count: 6
  slug: versapay-gift-card-request
- name: GiftCardResponse
  property_count: 1
  slug: versapay-gift-card-response
- name: InvoiceReconResponse
  property_count: 11
  slug: versapay-invoice-recon-response
- name: InvoiceResponse
  property_count: 40
  slug: versapay-invoice-response
- name: Invoice
  property_count: 54
  slug: versapay-invoice
- name: MonthlyStatementResponse
  property_count: 7
  slug: versapay-monthly-statement-response
- name: Order
  property_count: 36
  slug: versapay-order
- name: OrderTransactionRequest
  property_count: 11
  slug: versapay-order-transaction-request
- name: OrderTransactionResponse
  property_count: 8
  slug: versapay-order-transaction-response
- name: OrderTransaction
  property_count: 41
  slug: versapay-order-transaction
- name: PaymentAmount
  property_count: 60
  slug: versapay-payment-amount
- name: PaymentImport
  property_count: 18
  slug: versapay-payment-import
- name: PaymentReconResponse
  property_count: 15
  slug: versapay-payment-recon-response
- name: PaymentResponse
  property_count: 8
  slug: versapay-payment-response
- name: Payment
  property_count: 5
  slug: versapay-payment
- name: PaymentUrls
  property_count: 0
  slug: versapay-payment-urls
- name: ResponseCode
  property_count: 2
  slug: versapay-response-code
- name: ResponseCountryCodes
  property_count: 2
  slug: versapay-response-country-codes
- name: SaleResponse
  property_count: 3
  slug: versapay-sale-response
- name: Sale
  property_count: 25
  slug: versapay-sale
- name: SessionOptionGet
  property_count: 4
  slug: versapay-session-option-get
- name: SettlementBatchResponse
  property_count: 17
  slug: versapay-settlement-batch-response
- name: SettlementExceptionResponse
  property_count: 6
  slug: versapay-settlement-exception-response
- name: SingleReminderResponse
  property_count: 11
  slug: versapay-single-reminder-response
- name: TerminalRequest
  property_count: 2
  slug: versapay-terminal-request
- name: TerminalResponse
  property_count: 1
  slug: versapay-terminal-response
- name: TokenRequest
  property_count: 3
  slug: versapay-token-request
- name: TokenResponse
  property_count: 1
  slug: versapay-token-response
- name: TransactionResponse
  property_count: 19
  slug: versapay-transaction-response
- name: Transaction
  property_count: 8
  slug: versapay-transaction
- name: VaultResponse
  property_count: 4
  slug: versapay-vault-response
- name: WalletPaymentMethodPatch
  property_count: 2
  slug: versapay-wallet-payment-method-patch
- name: WalletRequest
  property_count: 4
  slug: versapay-wallet-request
- name: WalletResponse
  property_count: 3
  slug: versapay-wallet-response
- name: Wallet
  property_count: 4
  slug: versapay-wallet
- name: Watermark
  property_count: 0
  slug: versapay-watermark
- name: Whoami
  property_count: 28
  slug: versapay-whoami
jsonld:
- class_count: 120
  name: Versapay Context
  property_count: 579
  slug: versapay-context
layout: provider
modified: '2026-07-24'
name: Versapay
nav: Providers
network: true
overview: 'Versapay publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Agreements API, Authentication API, Autopay API, and 19 more. Tagged areas include Payments, Canada, Accounts Receivable, AR Automation, and Order-to-Cash.


  The Versapay catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Versapay''s developer surface includes support, authentication, sandbox, documentation, API reference, engineering blog, signup flow, and 41 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Versapay API Rules
  rule_count: 63
  severity_counts:
    error: 39
    hint: 0
    info: 9
    warn: 15
  slug: versapay-rules
scopes:
- name: Versapay Scopes
  scope_count: 5
  slug: versapay-scopes
  summary_line: 5 scopes · authorizationCode/clientCredentials/password
score:
  band: strong
  composite: 62.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.75
      facet: regulatory
      mean: 19.5
      score: 44.5
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 55.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.64
  coverage:
    artifact_dirs: 42
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 55.3
    contract_governance: 35.6
    contract_quality: 68.6
    developer_ergonomics: 57.4
    discoverability: 67.9
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 62.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 44.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/versapay/versapay-2026-08-17T082740.png
security:
- kind: authentication
  name: Versapay Authentication
  slug: versapay-authentication
  summary_line: http/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: Versapay Domain Security
  slug: versapay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: accept-a-hosted-iframe-ecommerce-payment
  slug: versapay-hosted-ecommerce-payment
  url: https://artifacts.apis.io/versapay/skills/versapay-hosted-ecommerce-payment.md
- name: import-an-invoice-and-record-a-payment
  slug: versapay-invoice-and-collect
  url: https://artifacts.apis.io/versapay/skills/versapay-invoice-and-collect.md
- name: onboard-a-merchant-for-payment-acceptance
  slug: versapay-onboard-merchant
  url: https://artifacts.apis.io/versapay/skills/versapay-onboard-merchant.md
slug: versapay
tags:
- Payments
- Canada
- Accounts Receivable
- AR Automation
- Order-to-Cash
- Payment Acceptance
- Payment Processing
- B2B Payments
- Invoicing
- E-Commerce
- Card Present
- Webhook
website: https://versapay.com
---
