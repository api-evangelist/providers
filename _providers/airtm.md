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
  - rate-limits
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 1
  name: Airtm Agentic Access
  operation_count: 69
  slug: airtm-agentic-access
  summary_line: 69 operations · 28 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: The OAuth 2.0 resource server that lets a partner application move USDC in and out of an individual Airtm user's wallet on that user's behalf, read the wallet balance, and check KYC status. Authorized
  name: Airtm Wallet Resource (Connect) API
  slug: airtm-wallet-resource-connect-api
- baseURL: https://payments.air-pay.io
  baseurl_source: contract
  description: '## Overview The Account Status endpoint enables your organization to verify recipient account information before initiating payments. This powerful verification tool helps prevent payment failures, re'
  name: Airtm Account Status API
  phrasing_intents:
  - id: AccountStatus_account-status/get-account-status
    intent: Check a user's account status
    question: Is a user's account verified and what country is it registered in?
  phrasing_ops: 1
  slug: airtm-account-status-api
- baseURL: https://payments.air-pay.io
  baseurl_source: contract
  description: '## Overview Bulk Payments enable your organization to process multiple payouts simultaneously through a single API operation. This powerful feature is designed for businesses that need to send payment'
  name: Airtm Bulk Payments API
  phrasing_intents:
  - id: BulkPayments_bulk-payments/new-bulk-payment
    intent: Send a bulk payment
    question: How do I send many payouts in one bulk payment?
  - id: BulkPayments_bulk-payments/get-bulk-payments-history
    intent: List my bulk payments history
    question: What bulk payments have I posted over time?
  - id: BulkPayments_bulk-payments/get-bulk-payments-details
    intent: Check a bulk payment's status
    question: Has my bulk payment finished processing?
  - id: BulkPayments_bulk-payments/get-failed-bulk-payments
    intent: List failed payments in a bulk payment
    question: Which individual payouts in my bulk payment failed?
  - id: BulkPayments_bulk-payments/get-bulk-payments-by-id
    intent: Check individual payouts in a bulk payment
    question: Did each payout in my bulk payment succeed?
  - id: BulkPayments_bulk-payments/cancel-pending-payments-1
    intent: Cancel pending bulk payouts
    question: Can I cancel individual pending payouts within a bulk payment?
  phrasing_ops: 6
  slug: airtm-bulk-payments-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: '# Bulk Payouts Process multiple payouts efficiently in a single batch operation. Ideal for payroll, affiliate payments, or mass distributions. ## Overview Bulk payouts allow you to submit hundreds or '
  name: Airtm Bulk Payouts API
  phrasing_intents:
  - id: CreateBulkPayout
    intent: Send a bulk payout
    question: How do I send payouts to many recipients at once?
  - id: ListBulkPayouts
    intent: List bulk payouts
    question: Which bulk payouts have I sent?
  - id: GetBulkPayout
    intent: Check a bulk payout's status
    question: Has my bulk payout finished processing?
  phrasing_ops: 3
  slug: airtm-bulk-payouts-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: '# Deposits The Deposits API provides comprehensive tracking and management of funding transactions for your Airtm Enterprise account. This endpoint enables you to monitor incoming funds, track deposit'
  name: Airtm Deposits API
  phrasing_intents:
  - id: ListDeposits
    intent: List deposits
    question: Which deposits have I received?
  - id: GetDeposit
    intent: Get a deposit
    question: What are the details of one deposit?
  phrasing_ops: 2
  slug: airtm-deposits-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: The Embedded Catalog API from Airtm — 1 operation(s) for embedded catalog.
  name: Airtm Embedded Catalog API
  phrasing_intents:
  - id: ListCatalog
    intent: List payment rails for embedded payouts
    question: Which payout rails are available for embedded payouts in a given country?
  phrasing_ops: 1
  slug: airtm-embedded-catalog-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: The Embedded Quotes API from Airtm — 1 operation(s) for embedded quotes.
  name: Airtm Embedded Quotes API
  phrasing_intents:
  - id: CreateQuote
    intent: Create an embedded payment quote
    question: How do I get a quote for a payment my app will send to a receiver?
  phrasing_ops: 1
  slug: airtm-embedded-quotes-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: The Embedded Receivers API from Airtm — 4 operation(s) for embedded receivers.
  name: Airtm Embedded Receivers API
  phrasing_intents:
  - id: CreateReceiver
    intent: Create an embedded receiver
    question: How do I create an embedded receiver for a customer?
  - id: GetReceiverByExternalId
    intent: Look up an embedded receiver by external ID
    question: How do I find an embedded receiver using the external ID I gave it?
  - id: GetReceiverById
    intent: Look up an embedded receiver by ID
    question: How do I fetch an embedded receiver when I only have its receiver ID?
  - id: UpdateReceiver
    intent: Update an embedded receiver
    question: How do I change the address or contact details of an existing embedded receiver?
  - id: AddPaymentRailInstance
    intent: Add a payment rail to a receiver
    question: How do I add a bank payout destination to an existing receiver?
  - id: RemovePaymentRailInstance
    intent: Remove a payment rail from a receiver
    question: How do I remove a bank account from a receiver?
  phrasing_ops: 6
  slug: airtm-embedded-receivers-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: The Embedded Senders API from Airtm — 2 operation(s) for embedded senders.
  name: Airtm Embedded Senders API
  phrasing_intents:
  - id: CreateSender
    intent: Create an embedded sender
    question: How do I onboard a new sender into the embedded sender flow?
  - id: GetSenderByExternalId
    intent: Look up an embedded sender by external ID
    question: How do I find an embedded sender using the ID my partner system gave it?
  - id: GetSenderById
    intent: Look up an embedded sender by ID
    question: How do I fetch an embedded sender when I have its sender ID?
  - id: UpdateSenderById
    intent: Update an embedded sender
    question: How do I change an embedded sender's enabled funding rails?
  phrasing_ops: 4
  slug: airtm-embedded-senders-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: The Embedded Transactions API from Airtm — 2 operation(s) for embedded transactions.
  name: Airtm Embedded Transactions API
  phrasing_intents:
  - id: ListTransactions
    intent: List embedded transactions
    question: Which transactions has my partner sent or received?
  - id: CreateTransaction
    intent: Send an embedded payment
    question: How do I send a payment through an embedded transaction?
  - id: GetTransactionById
    intent: Get an embedded transaction
    question: What are the details of one embedded transaction?
  phrasing_ops: 3
  slug: airtm-embedded-transactions-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: '# External Bank Account The external bank account API provides the capability to register an external bank account where you can withdraw your funds to.'
  name: Airtm External Bank Account API
  phrasing_intents:
  - id: CreateExternalBankAccount
    intent: Link a US or EUR bank account
    question: How do I link a US bank account for payouts?
  - id: ListExternalBankAccounts
    intent: List external bank accounts
    question: Which bank accounts are linked to my enterprise?
  phrasing_ops: 2
  slug: airtm-external-bank-account-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: '# External Crypto Account The external crypto account API provides the capability to register an external crypto account where you can withdraw your funds to.'
  name: Airtm External Crypto Account API
  phrasing_intents:
  - id: CreateExternalCryptoAccount
    intent: Create an external crypto account
    question: How do I add a crypto wallet as an external account?
  - id: ListExternalCryptoAccounts
    intent: List external crypto accounts
    question: Which external crypto accounts does my enterprise hold?
  phrasing_ops: 2
  slug: airtm-external-crypto-account-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: '# Account Management The Account Management API provides essential information about your Airtm Enterprise account, including account details, balance information, and configuration settings. This end'
  name: Airtm Me API
  phrasing_intents:
  - id: GetMe
    intent: Get my enterprise details
    question: Which enterprise account is my API key tied to?
  - id: GeBalance
    intent: Get my enterprise balance
    question: What is my current enterprise balance?
  phrasing_ops: 2
  slug: airtm-me-api
- baseURL: https://payments.air-pay.io
  baseurl_source: contract
  description: '## Overview The Operations endpoint serves as the central hub for tracking all transaction-related activities within the Airtm Enterprise ecosystem. This comprehensive endpoint consolidates informatio'
  name: Airtm Operations API
  phrasing_intents:
  - id: Operations_operations/list-operations
    intent: List all operations
    question: What purchase and payout operations exist in my account?
  - id: Operations_operations/get-operation-detail
    intent: Get a single operation
    question: What are the details of one operation?
  - id: Operations_operations/get-operation-by-code
    intent: Look up a payout by its code
    question: How do I find a payout I created using its code?
  phrasing_ops: 3
  slug: airtm-operations-api
- baseURL: https://payments.air-pay.io
  baseurl_source: contract
  description: '## Overview The Partner endpoint provides essential information about your Airtm Enterprise account, including account details, configuration settings, balance information, and operational status. Thi'
  name: Airtm Partner API
  phrasing_intents:
  - id: Partner_partner/my-balance
    intent: Get my partner account balance
    question: What is my current partner balance?
  phrasing_ops: 1
  slug: airtm-partner-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: '# Payins The Payins API enables you to collect payments from users worldwide through their Airtm accounts. This is ideal for e-commerce platforms, service providers, and any business that needs to acc'
  name: Airtm Payins API
  phrasing_intents:
  - id: CreatePayin
    intent: Create a payin
    question: How do I create a payin so a user can pay me?
  - id: ListPayins
    intent: List payins
    question: What payins have been created on my account?
  - id: GetPayinById
    intent: Get a payin
    question: What are the details of a specific payin?
  - id: CancelPayin
    intent: Cancel a pending payin
    question: Can I cancel a payin that hasn't been confirmed yet?
  - id: GetPayinByCode
    intent: Get a payin by its code
    question: How do I find a payin using the code I gave the user?
  phrasing_ops: 5
  slug: airtm-payins-api
- baseURL: https://payments.air-pay.io
  baseurl_source: contract
  description: '## Overview The Payouts endpoint enables your organization to send payments to recipients worldwide through the Airtm platform. This powerful endpoint supports both individual and bulk payment process'
  name: Airtm Payments / Payouts API
  phrasing_intents:
  - id: Payments_Payouts_payments-payouts/create-payout
    intent: Create a payout instruction
    question: How do I set up a payout to a recipient's email without moving money yet?
  - id: Payments_Payouts_payments-payouts/commit-payout
    intent: Execute a committed payout
    question: How do I actually send the money after creating a payout?
  - id: Payments_Payouts_payments-payouts/one-step-payout
    intent: Send a payout in one call
    question: Can I send a payout and commit it in a single API call?
  - id: Payments_Payouts_payments-payouts/get-payout-event
    intent: Track a payout's status
    question: Has a recipient's payout succeeded or failed?
  - id: Payments_Payouts_payments-payouts/cancel-pending-payments-copy-1
    intent: Cancel a pending payout
    question: How do I cancel a payout before the recipient signs up?
  phrasing_ops: 5
  slug: airtm-payments-payouts-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: '# Payouts Send money to recipients worldwide through their Airtm accounts. Payouts use a secure two-step process to prevent accidental payments. ## How Payouts Work ### Two-Step Process 1. **Create** '
  name: Airtm Payouts API
  phrasing_intents:
  - id: CreatePayout
    intent: Create a payout
    question: How do I send a payout to a recipient's email?
  - id: ListPayouts
    intent: List payouts
    question: Which payouts have I sent?
  - id: GetPayout
    intent: Get a payout
    question: What is the status of a specific payout?
  - id: CancelPayout
    intent: Cancel a pending payout
    question: How do I cancel a payout that hasn't been committed yet?
  - id: GetPayoutByCode
    intent: Get a payout by code
    question: Can I find a payout using the code I set?
  - id: GetPayoutEvents
    intent: List a payout's status events
    question: What status changes has a payout gone through?
  - id: CommitPayout
    intent: Commit a payout
    question: How do I move the money after creating a payout?
  phrasing_ops: 7
  slug: airtm-payouts-api
- baseURL: https://payments.air-pay.io
  baseurl_source: contract
  description: '## Overview The Payins endpoint (also known as Purchases) enables your organization to accept payments from users for products, services, or any other transactions. This endpoint is essential for e-co'
  name: Airtm Purchases / Payins API
  phrasing_intents:
  - id: Purchases_Payins_purchases-payins/create-purchase
    intent: Create a pay-in purchase
    question: How do I let a user pay me through Airtm?
  - id: Purchases_Payins_purchases-payins/get-purchase
    intent: List pay-in purchases
    question: Which pay-in purchases have I created?
  phrasing_ops: 2
  slug: airtm-purchases-payins-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: '# Reports Generate detailed financial reports for your Airtm Enterprise account. Reports provide transaction data, audit trails, and downloadable CSV files for accounting and compliance. ## How Report'
  name: Airtm Reports API
  phrasing_intents:
  - id: GenerateReport
    intent: Generate a report for a year and month
    question: How do I generate a PDF or CSV report for a past month?
  - id: ListReports
    intent: List reports
    question: Which reports have been generated for a given year and month?
  - id: GetReport
    intent: Get a report's details
    question: What is the status of a report I generated?
  - id: GetReportFile
    intent: Download a report file
    question: How do I download the PDF or CSV file of a report?
  phrasing_ops: 4
  slug: airtm-reports-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: '# Users The Users API provides essential user management capabilities for your Airtm Enterprise integration. This endpoint allows you to verify recipient information, check account status, and ensure '
  name: Airtm Users API
  phrasing_intents:
  - id: GetUserByEmail
    intent: Get a user's account status by email
    question: Is a particular user's account active?
  phrasing_ops: 1
  slug: airtm-users-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: Webhooks are how services notify each other of events. At their core they are just a POST request to a pre-determined endpoint. The endpoint can be whatever you want, and you can just add them from th
  name: Airtm Webhooks API
  phrasing_intents:
  - id: GetPortalUrl
    intent: Get the webhook configuration portal URL
    question: Where do I configure my webhook endpoints?
  phrasing_ops: 1
  slug: airtm-webhooks-api
- baseURL: https://api.enterprise.airtm.com/v2
  baseurl_source: declared
  description: '# Withdrawals The withdrawals API provides the capability to withdraw your funds to a previously registered external account (Bank or Crypto)'
  name: Airtm Withdrawals API
  phrasing_intents:
  - id: CreateWithdrawal
    intent: Withdraw funds to a bank or crypto account
    question: How do I send money from my enterprise account to a bank?
  - id: ListWithdrawals
    intent: List withdrawal requests
    question: Which withdrawal requests have I made?
  - id: GetWithdrawalById
    intent: Get a withdrawal request
    question: What is the status of one withdrawal?
  phrasing_ops: 3
  slug: airtm-withdrawals-api
- baseURL: https://api.enterprise.airtm.com/api/connect/v1
  baseurl_source: declared
  description: The API Keys API from Airtm — 3 operation(s) for api keys.
  name: Airtm API Keys API
  phrasing_intents:
  - id: CreateApiKey
    intent: Create an API key
    question: How do I create a new API key for my account?
  - id: ListApiKeys
    intent: List API keys
    question: Which API keys does my account have?
  - id: RevokeApiKey
    intent: Revoke an API key
    question: How do I revoke an API key that leaked?
  - id: ToggleAllowedIp
    intent: Allow or block an IP on an API key
    question: How do I restrict an API key to a single IP address?
  phrasing_ops: 4
  slug: airtm-api-keys-api
artifact_total: 61
asyncapis:
- description: ''
  name: Airtm Webhooks
  slug: airtm-webhooks
collections:
- collection_type: open
  name: Airtm Enterprise API V1 Account Status API
  slug: open-airtm-account-status-api
- collection_type: open
  name: Airtm Enterprise API V2 API Keys API
  slug: open-airtm-apikeys-api
- collection_type: open
  name: Airtm Enterprise API V1 Bulk Payments API
  slug: open-airtm-bulk-payments-api
- collection_type: open
  name: Airtm Enterprise API V2 Bulk Payouts API
  slug: open-airtm-bulk-payouts-api
- collection_type: open
  name: Airtm Enterprise API V2 Deposits API
  slug: open-airtm-deposits-api
- collection_type: open
  name: Airtm Enterprise API V2 Embedded Catalog API
  slug: open-airtm-embedded-catalog-api
- collection_type: open
  name: Airtm Enterprise API V2 Embedded Quotes API
  slug: open-airtm-embedded-quotes-api
- collection_type: open
  name: Airtm Enterprise API V2 Embedded Receivers API
  slug: open-airtm-embedded-receivers-api
- collection_type: open
  name: Airtm Enterprise API V2 Embedded Senders API
  slug: open-airtm-embedded-senders-api
- collection_type: open
  name: Airtm Enterprise API V2 Embedded Transactions API
  slug: open-airtm-embedded-transactions-api
- collection_type: open
  name: Airtm Enterprise API V2 External Bank Account API
  slug: open-airtm-external-bank-account-api
- collection_type: open
  name: Airtm Enterprise API V2 External Crypto Account API
  slug: open-airtm-external-crypto-account-api
- collection_type: open
  name: Airtm Enterprise API V2 Me API
  slug: open-airtm-me-api
- collection_type: open
  name: Airtm Enterprise API V1 Operations API
  slug: open-airtm-operations-api
- collection_type: open
  name: Airtm Enterprise API V1 Partner API
  slug: open-airtm-partner-api
- collection_type: open
  name: Airtm Enterprise API V2 Payins API
  slug: open-airtm-payins-api
- collection_type: open
  name: Airtm Enterprise API V1 Payments / Payouts API
  slug: open-airtm-payments-payouts-api
- collection_type: open
  name: Airtm Enterprise API V2 Payouts API
  slug: open-airtm-payouts-api
- collection_type: open
  name: Airtm Enterprise API V1 Purchases / Payins API
  slug: open-airtm-purchases-payins-api
- collection_type: open
  name: Airtm Enterprise API V2 Reports API
  slug: open-airtm-reports-api
- collection_type: open
  name: Airtm Enterprise API V2 Users API
  slug: open-airtm-users-api
- collection_type: open
  name: Airtm Enterprise API V2 Webhooks API
  slug: open-airtm-webhooks-api
- collection_type: open
  name: Airtm Enterprise API V2 Withdrawals API
  slug: open-airtm-withdrawals-api
common:
- group: other
  href: https://artifacts.apis.io/airtm/capabilities/airtm-capability-edges.yml
  title: Airtm Business Capability Map
  type: CapabilityMap
  url: capabilities/airtm-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/airtm/overlays/airtm-enterprise-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airtm-enterprise-v1-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.airtm.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.airtm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.airtm.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.airtm.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.airtm.com/en/support/solutions/folders/47000770266
- group: operate
  title: ''
  type: Support
  url: https://help.airtm.com/en/support/home
- group: company
  title: ''
  type: Blog
  url: https://www.airtm.com/en/blog/
- group: start
  title: ''
  type: SignUp
  url: https://www.airtm.com/en/select-account/
- group: start
  title: ''
  type: Login
  url: https://app.airtm.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airtm.com/en/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airtm.com/en/terms-and-conditions/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.airtm.com/
- group: auth
  href: https://artifacts.apis.io/airtm/security/airtm-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/airtm-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/airtm/changelog/airtm-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/airtm-changelog.yml
- group: design
  href: https://artifacts.apis.io/airtm/lifecycle/airtm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/airtm-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/airtm/authentication/airtm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airtm-authentication.yml
- group: auth
  href: https://artifacts.apis.io/airtm/scopes/airtm-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/airtm-scopes.yml
- group: design
  href: https://artifacts.apis.io/airtm/conventions/airtm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/airtm-conventions.yml
- group: design
  href: https://artifacts.apis.io/airtm/conventions/airtm-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/airtm-conventions.yml
- group: operate
  href: https://artifacts.apis.io/airtm/rate-limits/airtm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airtm-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/airtm/errors/airtm-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/airtm-error-codes.yml
- group: design
  href: https://artifacts.apis.io/airtm/errors/airtm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/airtm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/airtm/conformance/airtm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airtm-conformance.yml
- group: build
  href: https://artifacts.apis.io/airtm/packages/airtm-packages.yml
  title: ''
  type: Packages
  url: packages/airtm-packages.yml
- group: build
  href: https://artifacts.apis.io/airtm/packages/airtm-packages.yml
  title: ''
  type: SDKs
  url: packages/airtm-packages.yml
- group: start
  href: https://artifacts.apis.io/airtm/sandbox/airtm-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/airtm-sandbox.yml
- group: design
  href: https://artifacts.apis.io/airtm/components/airtm-components.yml
  title: ''
  type: Components
  url: components/airtm-components.yml
- group: design
  href: https://artifacts.apis.io/airtm/data-model/airtm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/airtm-data-model.yml
- group: design
  href: https://artifacts.apis.io/airtm/asyncapi/airtm-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/airtm-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/airtm/well-known/airtm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/airtm-well-known.yml
- group: auth
  href: https://artifacts.apis.io/airtm/well-known/airtm-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/airtm-security.txt
- group: agent
  href: https://artifacts.apis.io/airtm/llms/airtm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airtm-llms.txt
- group: build
  href: https://artifacts.apis.io/airtm/mcp/airtm-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/airtm-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/airtm/terms/airtm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/airtm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/airtm/privacy/airtm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airtm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/airtm/eligibility/airtm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/airtm-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/airtm/data-license/airtm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/airtm-data-license.yml
- group: agent
  href: https://artifacts.apis.io/airtm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/airtm/agentic-access/airtm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/airtm-agentic-access.yml
- group: auth
  title: ''
  type: Security
  url: https://www.airtm.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/airtm/security/airtm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/airtm-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/airtm/security/airtm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airtm-domain-security.yml
created: '2026-08-06'
description: 'Airtm is a US-registered (Airtm Inc., Delaware; FinCEN MSB #31000329787639) digital dollar wallet and cross-border payments network operating since 2015, built for freelancers, remote workers, contractors and businesses in emerging markets. Balances are held as USDC on Stellar and can be moved in and out through 500+ local payment methods, a US virtual account with ACH details, a USD virtual card, and peer-to-peer transfer. For businesses, Airtm publishes the Enterprise Payments API — a REST API for programmatic payouts to recipients in 190+ countries, hosted-checkout payins, bulk payouts, external bank and crypto accounts, withdrawals and reporting — plus an OAuth 2.0 / OIDC authorization server and a Wallet Resource (Connect) API that lets a partner application move value in and out of an individual user''s Airtm wallet on that user''s behalf.'
image: https://app.airtm.com/favicon.ico
layout: provider
modified: '2026-08-06'
name: Airtm
nav: Providers
network: true
overview: 'Airtm publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Account Status API, Bulk Payments API, Bulk Payouts API, and 21 more. Tagged areas include Payments, Payouts, Cross-Border Payments, Fintech, and Digital Wallet.


  The Airtm catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Airtm''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 37 more developer resources.'
random_paper: 21
rate_limits:
- limit_count: 1
  name: Airtm Rate Limits
  slug: airtm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Airtm API Rules
  rule_count: 58
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 11
  slug: airtm-rules
scopes:
- name: Airtm Scopes
  scope_count: 8
  slug: airtm-scopes
  summary_line: 8 scopes · authorizationCode/clientCredentials/refreshToken
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 19.5
      score: 42.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.9
  coverage:
    artifact_dirs: 38
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 66.5
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 42.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/airtm/airtm-2026-08-07T161117.png
security:
- kind: authentication
  name: Airtm Authentication
  slug: airtm-authentication
  summary_line: http/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Airtm Domain Security
  slug: airtm-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Airtm Vulnerability Disclosure
  slug: airtm-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Airtm Trust Center
  slug: airtm-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: Run a bulk payout with Airtm
  slug: airtm-bulk-payout
  url: https://artifacts.apis.io/airtm/skills/airtm-bulk-payout.md
- name: Collect a payment with an Airtm payin
  slug: airtm-collect-payin
  url: https://artifacts.apis.io/airtm/skills/airtm-collect-payin.md
- name: Generate and download an Airtm activity report
  slug: airtm-reporting-and-reconciliation
  url: https://artifacts.apis.io/airtm/skills/airtm-reporting-and-reconciliation.md
- name: Send a single payout with Airtm
  slug: airtm-single-payout
  url: https://artifacts.apis.io/airtm/skills/airtm-single-payout.md
- name: Move funds in an Airtm user's wallet via OAuth (Connect)
  slug: airtm-wallet-connect-transfer
  url: https://artifacts.apis.io/airtm/skills/airtm-wallet-connect-transfer.md
slug: airtm
tags:
- Payments
- Payouts
- Cross-Border Payments
- Fintech
- Digital Wallet
- Stablecoins
- USDC
- Stellar
- Mass Payouts
- Remittances
- Latin America
- Emerging Markets
- Money Services Business
- OAuth
- Authentication
website: https://www.airtm.com/
---
