---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 75
  human_in_the_loop: 1
  name: Monoova Agentic Access
  operation_count: 141
  slug: monoova-agentic-access
  summary_line: 141 operations · 75 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.mpay.com.au
  baseurl_source: declared
  description: '<h3> Overview </h3> <p> Having customers paying you by bank transfer might be easy for your customers but contains a reconciliation risk for you. If your customer mistypes or forgets the reference to '
  name: Monoova Automatcher (Bank Account Receivables) API
  phrasing_intents:
  - id: ReceivablesCreate
    intent: Create a bank account for receiving payments
    question: How do I create a bank account number for a customer to pay into?
  - id: ReceivablesStatus
    intent: Open or close a bank account
    question: How do I close a bank account so payments are returned?
  - id: ReceivablesStatusByBank
    intent: Check a bank account's status
    question: Is a particular bank account currently active?
  - id: ReceivablesStatusByClientID
    intent: Check an account's status by its unique ID
    question: How do I look up an account's status when I only have its client unique ID?
  - id: ReceivablesReportDate
    intent: Report received transactions for a date
    question: How do I get a report of all payments received on a given day?
  - id: PayToReceivablesReportDate
    intent: Report PayTo transactions for a date
    question: How do I get a PayTo report for today?
  - id: ReceivablesReportLastSettlement
    intent: Check the latest settlement
    question: When was the last settlement of received funds?
  - id: ReceivablesListAccounts
    intent: List all bank accounts
    question: Which bank account numbers have I created?
  phrasing_ops: 15
  slug: monoova-automatcher-bank-account-receivables-api
- baseURL: https://api.mpay.com.au
  baseurl_source: declared
  description: <h3> Overview </h3> The BPAY APIs do not perform any financial transactions and are used to validate BPAY information that is used in the <a href="/payments#operation/TransactionExecute"> /financial/v
  name: Monoova BPAY API
  phrasing_intents:
  - id: BPAYValidate
    intent: Validate a BPAY biller code and amount
    question: Is a BPAY biller code valid before I send a payment?
  - id: BPAYGetBiller
    intent: Get details of a BPAY biller
    question: What are the details of a BPAY biller code?
  - id: BPAYGetReceipts
    intent: Get BPAY receipts
    question: Which BPAY receipts have been received on a given date?
  - id: BPAYGetBillers
    intent: Search BPAY billers
    question: Which BPAY billers match a company name?
  - id: BPAYGetHistory
    intent: Get a wallet's BPAY payment history
    question: What BPAY payments has a wallet made?
  - id: BPAYReceivablesReport
    intent: Get the BPAY receivables report for a day
    question: What BPAY payments were received on a given day?
  phrasing_ops: 6
  slug: monoova-bpay-api
- baseURL: https://api.monoova.com
  baseurl_source: contract
  description: The Create Payment Using Token API from Monoova — 1 operation(s) for create payment using token.
  name: Monoova Create Payment Using Token API
  phrasing_intents:
  - id: createPayment
    intent: Create a payment using a card token
    question: How do I charge a customer's card using a token?
  phrasing_ops: 1
  slug: monoova-create-payment-using-token-api
- baseURL: https://api.mpay.com.au
  baseurl_source: declared
  description: <h3> Overview </h3> <p> The Financial APIs enable you to process credits and debits, including transferring funds within Monoova to a Ledger Account, an mWallet (for BPAY transactions), or an mAccount
  name: Monoova Financial API
  phrasing_intents:
  - id: TransactionExecute
    intent: Debit a source and disburse funds
    question: How do I debit a customer's account and split the funds between several payees?
  - id: TransactionValidate
    intent: Validate a transaction before executing
    question: Can I test a transaction's parameters without actually moving any money?
  - id: TransactionStatusByUid
    intent: Check the status of a transaction
    question: Has a direct debit I executed been dishonoured yet?
  - id: TransactionStatusByDate
    intent: Get transaction statuses for a date range
    question: Which transactions were processed between two dates?
  - id: GetUnclearedFundsByDate
    intent: List uncleared direct debit transactions
    question: What direct debit transactions are still uncleared on a given date?
  phrasing_ops: 5
  slug: monoova-financial-api
- baseURL: https://api.monoova.com
  baseurl_source: contract
  description: The Generate a Bearer Token API from Monoova — 1 operation(s) for generate a bearer token.
  name: Monoova Generate a Bearer Token API
  phrasing_intents:
  - id: oauth-v1/token
    intent: Get a bearer token for the credit card API
    question: How do I get a bearer token to call the credit card API?
  phrasing_ops: 1
  slug: monoova-generate-a-bearer-token-api
- baseURL: https://api.monoova.com
  baseurl_source: contract
  description: The Generate a Client Session API from Monoova — 1 operation(s) for generate a client session.
  name: Monoova Generate a Client Session API
  phrasing_intents:
  - id: generate-clientSession
    intent: Generate a client session token for payments
    question: How do I get a client session token to render the payment screen?
  phrasing_ops: 1
  slug: monoova-generate-a-client-session-api
- baseURL: https://api.monoova.com
  baseurl_source: contract
  description: The Get Async Request Status API from Monoova — 1 operation(s) for get async request status.
  name: Monoova Get Async Request Status API
  phrasing_intents:
  - id: async-request-status
    intent: Check an asynchronous refund request
    question: Has my asynchronous refund request been processed?
  phrasing_ops: 1
  slug: monoova-get-async-request-status-api
- baseURL: https://api.monoova.com
  baseurl_source: contract
  description: The Get Payment Method Token Details API from Monoova — 1 operation(s) for get payment method token details.
  name: Monoova Get Payment Method Token Details API
  phrasing_intents:
  - id: getPaymentMethodTokenDetails
    intent: Get details of saved payment method tokens
    question: How do I look up the card details behind a saved payment token?
  phrasing_ops: 1
  slug: monoova-get-payment-method-token-details-api
- baseURL: https://api.monoova.com
  baseurl_source: contract
  description: The Get Transaction By Date Range API from Monoova — 1 operation(s) for get transaction by date range.
  name: Monoova Get Transaction By Date Range API
  phrasing_intents:
  - id: get-transaction-by-date-range
    intent: Get card transactions in a date range
    question: How do I pull all credit card transactions created between two dates?
  phrasing_ops: 1
  slug: monoova-get-transaction-by-date-range-api
- baseURL: https://api.monoova.com
  baseurl_source: contract
  description: The Get Transaction By Id API from Monoova — 1 operation(s) for get transaction by id.
  name: Monoova Get Transaction By Id API
  phrasing_intents:
  - id: get-transaction-by-id
    intent: Get a card payment or refund
    question: How do I look up a payment or refund by the reference I gave it?
  phrasing_ops: 1
  slug: monoova-get-transaction-by-id-api
- baseURL: https://api.monoova.com
  baseurl_source: contract
  description: Once a payment agreement is created you can trigger payments against it
  name: Monoova Initiate a Payment API
  phrasing_intents:
  - id: post-paymentinstruction
    intent: Initiate a payment from a payment agreement
    question: How do I pull money from a payer's account once their agreement is approved?
  phrasing_ops: 1
  slug: monoova-initiate-a-payment-api
- baseURL: https://api.mpay.com.au
  baseurl_source: declared
  description: Monoova allows virtual ledgers to be created and linked to an Automatcher account number and optional PayID that can be used to track funds received and paid. Moving funds in and out of ledgers is acc
  name: Monoova Ledger Account API
  phrasing_intents:
  - id: LedgerCreate
    intent: Create a ledger account with an automatcher
    question: How do I set up a new ledger account linked to an automatcher?
  - id: LedgerClose
    intent: Close a ledger account
    question: How do I close a ledger account I no longer need?
  - id: LedgerBalance
    intent: Get a ledger's current balance
    question: What is the current balance of my ledger account?
  - id: LedgerTransactions
    intent: List transactions for a ledger
    question: How do I see the transactions on a ledger account between two dates?
  - id: LedgerFinancials
    intent: Get a ledger's financial limits and balance
    question: What is the allowed spend and maximum balance on my ledger?
  - id: LedgerAllAccounts
    intent: List all ledger accounts
    question: Which ledger accounts exist under my mAccount?
  phrasing_ops: 6
  slug: monoova-ledger-account-api
- baseURL: https://api.mpay.com.au
  baseurl_source: declared
  description: <h3> Overview </h3> The mAccount is the name we have given our virtual account. It is at the centre of anything you do with our Payments Engine. In many ways, your mAccount(s) is you in the Engine, th
  name: Monoova M Account API
  phrasing_intents:
  - id: MAccountCreate
    intent: Open a new mAccount
    question: How do I open a new mAccount for a company?
  - id: MAccountClose
    intent: Close an mAccount
    question: How do I close an mAccount?
  - id: MAccountGetFinancials
    intent: Get an mAccount's balance
    question: What is the current balance of an mAccount?
  - id: MAccountGet
    intent: Get an mAccount's details
    question: What are the details of an mAccount?
  - id: MAccountList
    intent: List mAccounts I own
    question: Which mAccounts do I own?
  - id: MAccountSendStatement
    intent: Email an mAccount statement
    question: How do I email a company a detailed statement?
  - id: MAccountTransactions
    intent: Get an mAccount's transactions
    question: What transactions have been made to an mAccount?
  - id: MAccountUpdate
    intent: Update an mAccount's details
    question: How do I change the contact details on an mAccount?
  phrasing_ops: 8
  slug: monoova-maccount-api
- baseURL: https://api.monoova.com
  baseurl_source: contract
  description: Methods to handle the payment agreement lifecycle. There are 2 ways in which a payment agreement can be amended – unilaterally (no payer approval needed), and Bilaterally (payer approval required)
  name: Monoova Manage Payment Agreements API
  phrasing_intents:
  - id: post-paymentagreement
    intent: Create a payment agreement
    question: How do I set up a recurring payment agreement with a payer?
  - id: patch-paymentagreement-id-unilateral
    intent: Unilaterally change a payment agreement
    question: Can I change the payee details on an agreement without the payer's approval?
  - id: patch-paymentagreement-id-bilateral
    intent: Bilaterally change a payment agreement
    question: How do I change the payment terms of an agreement that the payer hasn't approved yet?
  - id: patch-paymentagreement-id-status
    intent: Change a payment agreement's status
    question: How do I pause or cancel a payment agreement?
  - id: patch-paymentagreement-id-recall
    intent: Recall a pending payment agreement
    question: How do I withdraw a payment agreement before the payer approves it?
  phrasing_ops: 5
  slug: monoova-manage-payment-agreements-api
- baseURL: https://api.mpay.com.au
  baseurl_source: declared
  description: <h3> Overview </h3> mWallet is the name we have given to the digital wallet required for our BPAY payments. For any other digital-wallet uses, we recommend our mAccount. The APIs in this section do no
  name: Monoova M Wallet API
  phrasing_intents:
  - id: MWalletCreate
    intent: Create an mWallet
    question: How do I create a new mWallet for a customer?
  - id: MWalletClose_V1
    intent: Close an mWallet
    question: How do I close an mWallet so no more transactions can be made?
  - id: MWalletGetFinancials
    intent: Get an mWallet's balance
    question: What is the current balance of an mWallet?
  - id: MWalletReopen
    intent: Reopen a closed mWallet
    question: How do I reopen an mWallet that was closed?
  - id: MWalletResetPin
    intent: Reset an mWallet PIN
    question: How do I reset a customer's mWallet PIN if they forgot it?
  - id: MWalletSearch
    intent: Find mWallets by identifier
    question: How do I find an mWallet by phone number, email or account number?
  - id: MWalletTransactions
    intent: Get an mWallet's transactions
    question: How do I get the transaction history of an mWallet?
  - id: MWalletUpdate
    intent: Update an mWallet's details
    question: How do I update a customer's name or phone on their mWallet?
  phrasing_ops: 8
  slug: monoova-mwallet-api
- baseURL: https://api.monoova.com
  baseurl_source: contract
  description: The Notification Management API from Monoova — 4 operation(s) for notification management.
  name: Monoova Notification Management API
  phrasing_intents:
  - id: post-subscription
    intent: Subscribe to payment agreement events
    question: How do I get payment agreement events sent to my webhook URL?
  - id: getAllSubscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions are set up for payment agreement events?
  - id: get-subscription
    intent: Get a webhook subscription
    question: What event and webhook does a specific subscription send to?
  - id: delete-subscription-id
    intent: Delete a webhook subscription
    question: How do I stop a webhook subscription from sending events?
  - id: put-subscription
    intent: Update a webhook subscription
    question: How do I change the webhook URL on an existing subscription?
  - id: get-webhookschedule
    intent: List sent webhook events
    question: Which webhook events have been sent over a date range?
  - id: post-webhookschedule-resend-eventid
    intent: Resend a webhook event
    question: How do I resend a webhook event that failed to deliver?
  phrasing_ops: 7
  slug: monoova-notification-management-api
- baseURL: https://api.mpay.com.au
  baseurl_source: declared
  description: <h3> Overview </h3> <p> A PayID is an alias for a bank account number that makes paying into account easier. A PayID can be an email address, phone number or ABN. PayIDs are issued and associated with
  name: Monoova Pay ID API
  phrasing_intents:
  - id: ReceivablesRegisterPayID
    intent: Register a PayID for a bank account
    question: How do I register a PayID for my bank account?
  - id: ReceivablesUpdatePayIdStatus
    intent: Change a PayID's status
    question: How do I disable or deregister a PayID?
  - id: ReceivablesUpdatePayIdName
    intent: Change a PayID's display name
    question: How do I change the name shown on a PayID?
  - id: ReceivablesPayIdEnquiry
    intent: Look up a PayID's details
    question: What account and status does a PayID point to?
  phrasing_ops: 4
  slug: monoova-payid-api
- baseURL: https://api.monoova.com
  baseurl_source: contract
  description: The `AsyncResponse` is used in operations where the request is accepted, but the processing is not immediate. This response format provides information for tracking and checking the request status. Th
  name: Monoova PayTo Async API
  phrasing_intents:
  - id: get-async-paymentagreement-status
    intent: Check a payment agreement creation request
    question: Has my payment agreement been created yet?
  - id: get-async-paymentinitiation-status
    intent: Check a payment initiation request
    question: Has my payment been initiated yet?
  - id: post-paymentagreement-async
    intent: Create a payment agreement asynchronously
    question: How do I set up a recurring payment agreement without waiting for it to be created?
  - id: post-async-paymentinstruction
    intent: Initiate a payment asynchronously
    question: How do I pay someone without waiting for the payment to go through?
  - id: patch-async-paymentagreement-id-unilateral
    intent: Unilaterally amend a payment agreement
    question: Can I change a payment agreement without the payer's approval?
  - id: patch-async-paymentagreement-id-bilateral
    intent: Bilaterally amend a payment agreement
    question: Can I change a payment agreement and require payer approval?
  - id: patch-async-paymentagreement-id-status
    intent: Change a payment agreement's status
    question: Can I pause or cancel a payment agreement?
  - id: patch-async-paymentagreement-id-recall
    intent: Recall a pending payment agreement action
    question: Can I cancel a payment agreement creation or amendment before the payer acts?
  phrasing_ops: 8
  slug: monoova-payto-async-api-api
- baseURL: https://api.mpay.com.au
  baseurl_source: declared
  conformant_ops: 1
  description: The Public Endpoints API from Monoova — 3 operation(s) for public endpoints.
  name: Monoova Public Endpoints API
  phrasing_intents:
  - id: PublicPing
    intent: Check that the public API is up
    question: Is the public payments API up and running?
  - id: PublicCertificate
    intent: Get the webhook signing certificate
    question: Where do I get the X.509 certificate to verify webhook messages?
  - id: PublicCertificatePublicKey
    intent: Get the webhook signing public key
    question: What public key is used to sign webhook messages?
  phrasing_ops: 3
  slug: monoova-public-endpoints-api
- baseURL: https://api.mpay.com.au
  baseurl_source: declared
  description: <h3> Overview </h3> <p> This feature enables customers to specify the criteria for accepting incoming NPP and DE payments in real time. The customer will be able to advise Monoova about the exact amou
  name: Monoova Reconciliation Rules API
  phrasing_intents:
  - id: ReconciliationRulesCreate
    intent: Create a reconciliation rule for a BSB or PayID
    question: How do I tell the system to return payments that don't match a payee's BSB or PayID?
  - id: ReconciliationRulesCancel
    intent: Cancel a reconciliation rule
    question: What happens to payments that match a reconciliation rule I cancel?
  - id: ReconciliationRulesSearchByDate
    intent: List reconciliation rules for a date
    question: Which reconciliation rules were created on a given day?
  - id: ReconciliationRulesSearchByID
    intent: Get one reconciliation rule
    question: What are the details of a single reconciliation rule?
  phrasing_ops: 4
  slug: monoova-reconciliation-rules-api
- baseURL: https://api.monoova.com
  baseurl_source: contract
  description: </br><h2>PayTo Reporting</h2> <p> A new report has been added specifically for NPP payments related to PayTo. Monoova’s PayTo NPP receivables – available <a href='https://api-docs.monoova.com/payments
  name: Monoova Reporting API
  phrasing_intents:
  - id: get-paymentagreement
    intent: List payment agreements created in a date range
    question: Which payment agreements were created between two dates?
  - id: get-paymentagreement-id
    intent: Get a payment agreement by unique ID
    question: How do I look up one payment agreement by its unique ID?
  - id: get-paymentinstruction
    intent: List payment instructions created in a date range
    question: Which payment instructions were created between two dates?
  - id: get-paymentinstruction-paymentinitiationid
    intent: Get a payment instruction by unique ID
    question: How do I look up one payment instruction by its unique ID?
  phrasing_ops: 4
  slug: monoova-reporting-api
- baseURL: https://api.mpay.com.au
  baseurl_source: declared
  description: <h3> Overview </h3> The APIs in the reports/v1 section help you keep track of balances and transactions. Payments automation is only helping you relax if you know where exactly your money is at any on
  name: Monoova Reports API
  phrasing_intents:
  - id: ReportSettlement
    intent: Get a daily settlement report
    question: Which transactions were actually disbursed on a given day?
  - id: ReportStatement
    intent: Get successful transactions for a date
    question: What successful transactions happened on a particular day?
  phrasing_ops: 2
  slug: monoova-reports-api
- baseURL: https://api.monoova.com
  baseurl_source: contract
  description: The Request Refund Transaction API from Monoova — 1 operation(s) for request refund transaction.
  name: Monoova Request Refund Transaction API
  phrasing_intents:
  - id: request-refund-transaction
    intent: Request a refund on a payment
    question: How do I refund a customer's card payment?
  phrasing_ops: 1
  slug: monoova-request-refund-transaction-api
- baseURL: https://api.mpay.com.au
  baseurl_source: declared
  description: <h3> Overview </h3> <p> The security/v1 APIs allows you to manage security tokens. This gives you an alternative to using signIn API KEY for BASIC authentication for each API call. Security tokens com
  name: Monoova Security API
  phrasing_intents:
  - id: SecurityCreateOneShotSecurityToken
    intent: Create a one-time security token
    question: How do I get a one-time token to call the engine without exposing my credentials?
  - id: SecuritySignInAccountSettings
    intent: Get sign-in account fees and permissions
    question: What fees and permissions does my sign-in account have?
  phrasing_ops: 2
  slug: monoova-security-api
- baseURL: https://api.mpay.com.au
  baseurl_source: declared
  description: The endpoints in this section allow subscription and management of webhooks for the purpose of receiving transaction notifications.</br>
  name: Monoova Subscriptions API
  phrasing_intents:
  - id: SubscriptionsCreate
    intent: Subscribe a URL to webhook events
    question: How do I start receiving webhook notifications for events like payment failed?
  - id: SubscriptionsUpdate
    intent: Update a webhook subscription
    question: How do I activate a webhook subscription that's currently off?
  - id: SubscriptionsList
    intent: List all webhook subscriptions
    question: Which URLs am I currently receiving webhook notifications on?
  - id: SubscriptionsDelete
    intent: Unsubscribe a webhook
    question: How do I stop a webhook from sending notifications?
  - id: SubscriptionsResendV2
    intent: Resend a webhook notification
    question: Can I resend a webhook notification that failed to deliver?
  - id: SubscriptionsReport
    intent: Get a history of sent webhooks
    question: What webhook notifications were sent on a given date?
  phrasing_ops: 6
  slug: monoova-subscriptions-api
- baseURL: https://api.mpay.com.au
  baseurl_source: declared
  description: <h3> Overview </h3> <p> Using tokens is a way of increasing the security around sensitive information. A token can be used to obfuscate debit and credit details. The details of a token (its payload) a
  name: Monoova Token API
  phrasing_intents:
  - id: TokenCreateAustralianBankAccount
    intent: Create a bank account token
    question: How do I tokenize an Australian bank account for payments?
  - id: TokenCreateBPAY
    intent: Create a BPAY token
    question: How do I tokenize a BPAY bill payment?
  - id: TokenDelete
    intent: Delete a token
    question: How do I remove a stored bank account or BPAY token?
  - id: TokenGet
    intent: Get a token's details
    question: What bank account or BPAY details are stored in a token?
  - id: TokenList
    intent: List tokens for an account
    question: Which bank accounts and BPAY tokens are stored for my account?
  - id: TokenUpdateAustralianBankAccount
    intent: Update a bank account token
    question: How do I change the name or BSB on an existing bank account token?
  - id: TokenUpdateBPAY
    intent: Update a BPAY token
    question: How do I change the amount or reference on a BPAY token?
  - id: TokenValidate
    intent: Validate a token
    question: Is a stored bank account or BPAY token still valid?
  phrasing_ops: 8
  slug: monoova-token-api
- baseURL: https://api.mpay.com.au
  baseurl_source: declared
  description: <h3> Overview </h3> The APIs in the tools/v1/ section represent utilities that you may find useful while consuming the other APIs offered as part of the Engine other APIs.
  name: Monoova Tools API
  phrasing_intents:
  - id: ToolsPing
    intent: Check the payments engine is up
    question: Is the payments engine up and running?
  - id: ToolsBsbValidate
    intent: Look up a bank branch
    question: What bank and branch does a BSB number belong to?
  - id: ToolsAbnValidate
    intent: Validate an Australian business number
    question: Is this Australian Business Number valid?
  - id: ToolsSendEmailToIssuer
    intent: Email the sign-in accounts issuer
    question: How do I send an email to the sign-in accounts issuer?
  phrasing_ops: 4
  slug: monoova-tools-api
- baseURL: https://api.monoova.com
  baseurl_source: contract
  description: The Update Payment Method Token Status API from Monoova — 1 operation(s) for update payment method token status.
  name: Monoova Update Payment Method Token Status API
  phrasing_intents:
  - id: updatePaymentMethodTokenStatus
    intent: Update a payment method token's status
    question: How do I deactivate a customer's saved card token?
  phrasing_ops: 1
  slug: monoova-update-payment-method-token-status-api
- baseURL: https://api.mpay.com.au
  baseurl_source: declared
  description: <h3>Overview</h3> <h3>Bank Account Ownership Verification</h3> <p>The purpose of this API is to verify access to a bank account or PayID details, which has several compliance and risk-mitigation appli
  name: Monoova Verify API
  phrasing_intents:
  - id: VerifyNPPAccountPayIdInitiate
    intent: Verify a bank account or PayID via NPP
    question: How do I verify a customer's bank account using the New Payments Platform?
  - id: VerifyAccountInitiate
    intent: Start a direct debit bank account verification
    question: How do I verify a bank account for direct debit?
  - id: VerifyAccountValidate
    intent: Complete a bank account verification with a code
    question: How do I confirm the code I received for a bank account verification?
  - id: VerifyAccountGet
    intent: Get details of a bank account verification token
    question: What are the details of a bank account verification token?
  - id: VerifyAccountList
    intent: List verified bank accounts
    question: Which bank accounts have been verified for direct debit?
  - id: VerifyAccountUpdate
    intent: Update a verified bank account
    question: Can I change the title of a verified bank account without re-verifying it?
  phrasing_ops: 6
  slug: monoova-verify-api
- baseURL: https://api.monoova.com
  baseurl_source: contract
  description: <p> In addition to callable reporting endpoints, webhooks will also be available for state changes for payment agreements and funds received. </p> </br></br>
  name: Monoova Webhooks API
  phrasing_intents:
  - id: PaymentStatusNotification
    intent: Notify on payment status changes
    question: How do I know when a payment is declined or settled?
  - id: RefundStatusNotification
    intent: Notify on refund status changes
    question: How do I know when a refund is declined or settled?
  - id: AsyncRequestNotification
    intent: Notify on async request results
    question: How do I know when an asynchronous request completed or failed?
  - id: ReceivablesReceivePaymentWebhook
    intent: Handle an NPP payment received callback
    question: What does my server receive when an NPP payment lands in my Receivables account?
  - id: DirectDebitClearanceWebhook
    intent: Notify on daily direct debit clearances
    question: How do I get a daily list of direct debit transactions cleared?
  - id: PayToReceivePaymentWebhook
    intent: Handle a PayTo payment received callback
    question: What does my server receive when a PayTo payment is received?
  - id: InboundDirectCreditWebhook
    intent: Notify on inbound direct credits
    question: How do I get notified when an inbound direct credit is received?
  - id: InboundDirectDebitWebhook
    intent: Receive inbound direct debit batches
    question: How do I process direct debit payments that arrive in batches on my account?
  phrasing_ops: 16
  slug: monoova-webhooks-api
- baseURL: https://api.mpay.com.au
  baseurl_source: declared
  description: <h3> Overview </h3> <p> This feature enables whitelisting of bank accounts when receiving funds in automatcher accounts. Funds received from a non-whitelisted account will be automatically returned. U
  name: Monoova Whitelisting for Automatcher (Bank Account Receivables) API
  phrasing_intents:
  - id: ReceivablesCreateWhitelistSourceAccount
    intent: Whitelist a bank account for automatcher
    question: How do I stop automatcher from returning payments from a bank account?
  - id: ReceivablesUpdateWhitelistSourceAccount
    intent: Enable or disable a whitelisted account
    question: How do I stop automatcher accepting payments from a whitelisted account?
  - id: ReceivablesListWhitelistSourceAccounts
    intent: List whitelisted source accounts
    question: Which source accounts are whitelisted on a given Automatcher bank account?
  - id: ReceivablesRejectedTransactionsReport
    intent: Report rejected transactions
    question: Why was a payment returned by automatcher?
  phrasing_ops: 4
  slug: monoova-whitelisting-for-automatcher-bank-account-receivables-api
artifact_total: 44
asyncapis:
- description: ''
  name: Monoova Webhooks
  slug: monoova-webhooks
collections:
- collection_type: open
  name: Monoova Card Payments API
  slug: open-monoova-cc
- collection_type: open
  name: Monoova Payments API
  slug: open-monoova-payments
- collection_type: open
  name: Monoova PayTo API
  slug: open-monoova-payto
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/monoova/overview
- group: other
  href: https://artifacts.apis.io/monoova/capabilities/monoova-capability-edges.yml
  title: Monoova Business Capability Map
  type: CapabilityMap
  url: capabilities/monoova-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/monoova/overlays/monoova-cc-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/monoova-cc-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/monoova/security/monoova-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/monoova-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/monoova/security/monoova-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monoova-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/monoova/agentic-access/monoova-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/monoova-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/monoova/authentication/monoova-authentication.yml
  title: ''
  type: Authentication
  url: authentication/monoova-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.monoova.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.monoova.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.monoova.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.monoova.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.monoova.com/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://developer.monoova.com/authentication
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/monoova/monoova-api
- group: operate
  title: ''
  type: StatusPage
  url: https://monoova.statuspage.io
- group: company
  title: ''
  type: Blog
  url: https://www.monoova.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/monoova
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/monoova
- group: start
  title: ''
  type: SignUp
  url: https://sandbox.monoova.com/
- group: operate
  title: ''
  type: Support
  url: https://www.monoova.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.monoova.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.monoova.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.monoova.com/security
- group: build
  href: https://artifacts.apis.io/monoova/packages/monoova-packages.yml
  title: ''
  type: Packages
  url: packages/monoova-packages.yml
- group: build
  href: https://artifacts.apis.io/monoova/packages/monoova-packages.yml
  title: ''
  type: SDKs
  url: packages/monoova-packages.yml
- group: design
  href: https://artifacts.apis.io/monoova/conventions/monoova-conventions.yml
  title: ''
  type: Conventions
  url: conventions/monoova-conventions.yml
- group: design
  href: https://artifacts.apis.io/monoova/lifecycle/monoova-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/monoova-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/monoova/mcp/monoova-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/monoova-mcp.yml
- group: build
  href: https://artifacts.apis.io/monoova/mcp/monoova-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/monoova-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/monoova/llms/monoova-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monoova-llms.txt
- group: design
  href: https://artifacts.apis.io/monoova/conformance/monoova-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monoova-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.monoova.com/security
- group: design
  href: https://artifacts.apis.io/monoova/errors/monoova-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/monoova-problem-types.yml
- group: build
  href: https://artifacts.apis.io/monoova/errors/monoova-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/monoova-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/monoova/asyncapi/monoova-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/monoova-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/monoova/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/monoova/data-model/monoova-data-model.yml
  title: ''
  type: DataModel
  url: data-model/monoova-data-model.yml
- group: start
  href: https://artifacts.apis.io/monoova/sandbox/monoova-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/monoova-sandbox.yml
- group: design
  href: https://artifacts.apis.io/monoova/components/monoova-components.yml
  title: ''
  type: Components
  url: components/monoova-components.yml
- group: agent
  href: https://artifacts.apis.io/monoova/well-known/monoova-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monoova-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/monoova/terms/monoova-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/monoova-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/monoova/privacy/monoova-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/monoova-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/monoova/compliance/monoova-compliance.yml
  title: ''
  type: Attestations
  url: compliance/monoova-compliance.yml
- group: other
  href: https://artifacts.apis.io/monoova/eligibility/monoova-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/monoova-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/monoova/data-license/monoova-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/monoova-data-license.yml
created: '2026-07-24'
description: 'Monoova is an Australian payments platform that lets businesses receive, manage, and pay funds in AUD across every domestic rail through a single set of RESTful JSON APIs. Operated by Monoova Global Payments Pty Ltd (AFSL 421414) and enrolled with AUSTRAC, it connects directly to the New Payments Platform (real-time account-to-account transfers via NPP/Osko, PayID addressing, and PayTo mandated debits) alongside BPAY, direct entry (credit/debit), card acquiring, and Apple Pay / Google Pay. Its Automatcher reconciliation engine, virtual mAccount/mWallet hierarchies, Confirmation of Payee, account verification, payment tokenisation, and webhook-driven reporting target fintechs, marketplaces, payroll, lending, remittance, and SaaS businesses (customers include Wise, Nium, Finder, and Sharesies). Monoova is genuinely API-first: it ships a public developer portal, a Redoc API reference, downloadable OpenAPI specifications, and a public Postman workspace, plus a free self-serve sandbox.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Monoova
nav: Providers
network: true
overview: 'Monoova publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Automatcher (Bank Account Receivables) API, BPAY API, Create Payment Using Token API, and 28 more. Tagged areas include Payments, Australia, Real-Time Payments, New Payments Platform, and PayTo.


  The Monoova catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Monoova''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, support, and 38 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Monoova API Rules
  rule_count: 59
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 13
  slug: monoova-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 19.5
      score: 36.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.48
  coverage:
    artifact_dirs: 35
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 60.8
    developer_ergonomics: 66.9
    discoverability: 78.6
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 31
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 36.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/monoova/monoova-2026-08-07T184216.png
security:
- kind: authentication
  name: Monoova Authentication
  slug: monoova-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Monoova Domain Security
  slug: monoova-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Monoova Trust Center
  slug: monoova-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 4
skills:
- name: Accept a tokenised card payment
  slug: monoova-accept-card-payment
  url: https://artifacts.apis.io/monoova/skills/monoova-accept-card-payment.md
- name: Make a real-time outbound payment (NPP/Osko)
  slug: monoova-pay-out-npp
  url: https://artifacts.apis.io/monoova/skills/monoova-pay-out-npp.md
- name: Create a PayTo agreement and debit against it
  slug: monoova-payto-mandate-and-debit
  url: https://artifacts.apis.io/monoova/skills/monoova-payto-mandate-and-debit.md
- name: Receive real-time funds into a virtual account via PayID
  slug: monoova-receive-via-payid
  url: https://artifacts.apis.io/monoova/skills/monoova-receive-via-payid.md
slug: monoova
tags:
- Payments
- Australia
- Real-Time Payments
- New Payments Platform
- PayTo
- PayID
- Account-to-Account
- BPAY
- Card Payments
- Money Movement
- Virtual Accounts
- Cross-Border
website: https://www.monoova.com/
---
