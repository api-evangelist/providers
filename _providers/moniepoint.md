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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: Moniepoint Agentic Access
  operation_count: 63
  slug: moniepoint-agentic-access
  summary_line: 63 operations · 32 acting
api_count: 13
apis:
- description: Asynchronous server-to-server notifications for nine event categories — successful collection, successful / failed / reversed disbursement, successful / failed refund, settlement completion, mandate s
  name: Monnify Webhooks
  slug: monnify-webhooks
- baseURL: https://api.monnify.com
  baseurl_source: spec
  description: Obtain a Bearer access token for the Monnify API.
  name: Moniepoint Authentication API
  phrasing_intents:
  - id: monnifyLogin
    intent: Log in and get an access token
    question: How do I get a bearer access token to call other Monnify endpoints?
  phrasing_ops: 1
  slug: moniepoint-authentication-api
- baseURL: https://api.monnify.com
  baseurl_source: spec
  conformant_ops: 1
  description: NIP bank directory and account validation.
  name: Moniepoint Banks API
  phrasing_intents:
  - id: listBanks
    intent: List banks supported for disbursements
    question: Which Nigerian banks can I send money to?
  - id: validateBankAccount
    intent: Look up a bank account name
    question: How do I check the name on a bank account before sending money?
  phrasing_ops: 2
  slug: moniepoint-banks-api
- baseURL: https://api.monnify.com
  baseurl_source: spec
  description: Bill categories, billers, validation, processing, and status.
  name: Moniepoint Bills Payment API
  phrasing_intents:
  - id: listBillCategories
    intent: List bill payment categories
    question: What categories of bills can I pay through Monnify?
  - id: listBillers
    intent: List billers in a category
    question: Which billers are available for a category?
  - id: listBillerItems
    intent: List bill items for a biller
    question: What bill items does a biller offer?
  - id: validateBillsCustomer
    intent: Validate a bill customer
    question: Can I check a smart-card number against a biller before paying?
  - id: processBill
    intent: Pay a bill
    question: How do I pay an electricity or cable bill?
  - id: getBillStatus
    intent: Check a bill payment status
    question: Has my bill payment gone through?
  phrasing_ops: 6
  slug: moniepoint-bills-payment-api
- baseURL: https://api.monnify.com
  baseurl_source: spec
  description: Initiate and query bulk transfer batches.
  name: Moniepoint Bulk Transfers API
  phrasing_intents:
  - id: initiateBulkTransfer
    intent: Send a batch of disbursements
    question: How do I send money to many Nigerian bank accounts in one batch?
  - id: getBulkTransferSummary
    intent: Get a bulk transfer summary
    question: How far along is a bulk disbursement batch?
  - id: listBulkTransferItems
    intent: List transactions in a bulk transfer
    question: Which individual payments made up a bulk transfer?
  phrasing_ops: 3
  slug: moniepoint-bulk-transfers-api
- baseURL: https://api.monnify.com
  baseurl_source: spec
  description: Initiate debits against an active mandate.
  name: Moniepoint Debits API
  phrasing_intents:
  - id: debitMandate
    intent: Debit an active direct debit mandate
    question: How do I pull money from a customer's account using a direct debit mandate?
  phrasing_ops: 1
  slug: moniepoint-debits-api
- baseURL: https://api.monnify.com
  baseurl_source: spec
  description: Create, list, and manage invoices.
  name: Moniepoint Invoices API
  phrasing_intents:
  - id: createInvoice
    intent: Create an invoice
    question: How do I create an invoice for a customer's payment?
  - id: getInvoice
    intent: Get an invoice's details
    question: What are the details of a specific invoice?
  - id: listInvoices
    intent: List all invoices
    question: Which invoices have I created?
  - id: cancelInvoice
    intent: Cancel an invoice
    question: How do I cancel an invoice before it is paid?
  phrasing_ops: 4
  slug: moniepoint-invoices-api
- baseURL: https://api.monnify.com
  baseurl_source: spec
  description: Per-account transaction limit profiles.
  name: Moniepoint Limit Profiles API
  phrasing_intents:
  - id: createLimitProfile
    intent: Create a reserved account limit profile
    question: How do I define a daily cap and per-transaction limit for reserved accounts?
  - id: listLimitProfiles
    intent: List reserved account limit profiles
    question: Which per-transaction and daily caps are set up for reserved accounts?
  - id: updateLimitProfile
    intent: Update a reserved account limit profile
    question: How do I raise the daily transaction volume for an existing limit profile?
  phrasing_ops: 3
  slug: moniepoint-limit-profiles-api
- baseURL: https://api.monnify.com
  baseurl_source: spec
  description: Create and manage direct-debit mandates.
  name: Moniepoint Mandates API
  phrasing_intents:
  - id: createMandate
    intent: Create a direct debit mandate
    question: How do I set up a recurring direct debit from a customer's bank account?
  - id: getMandate
    intent: Get a direct debit mandate
    question: Is a direct debit mandate active or still pending?
  - id: cancelMandate
    intent: Cancel a direct debit mandate
    question: How do I stop a direct debit mandate from charging again?
  - id: activateMandate
    intent: Activate a pending direct debit mandate
    question: How do I activate a direct debit mandate after the customer sends the activation code?
  phrasing_ops: 4
  slug: moniepoint-mandates-api
- baseURL: https://pos.moniepoint.com
  baseurl_source: spec
  description: Initiate push payments to a registered POS terminal.
  name: Moniepoint Push Payments API
  phrasing_intents:
  - id: pushPaymentRequest
    intent: Push a payment to a POS terminal
    question: How do I push a card payment to a merchant's POS terminal?
  - id: pushPaymentStatus
    intent: Check a pushed payment's status
    question: Has the merchant accepted the payment I pushed to their terminal?
  phrasing_ops: 2
  slug: moniepoint-push-payments-api
- baseURL: https://api.monnify.com
  baseurl_source: spec
  description: Initiate and query refunds.
  name: Moniepoint Refunds API
  phrasing_intents:
  - id: initiateRefund
    intent: Refund a successful collection
    question: How do I refund a customer's successful collection?
  - id: listRefunds
    intent: List refunds
    question: Which refunds have been processed?
  - id: getRefundStatus
    intent: Check a refund's status
    question: Has my refund been processed yet?
  phrasing_ops: 3
  slug: moniepoint-refunds-api
- baseURL: https://api.monnify.com
  baseurl_source: spec
  description: Manage dedicated and invoice reserved NUBAN accounts.
  name: Moniepoint Reserved Accounts API
  phrasing_intents:
  - id: reserveAccountV2
    intent: Create a reserved account (v2)
    question: How do I create a permanent NUBAN virtual account for a customer with the v2 endpoint?
  - id: updateReservedAccountKyc
    intent: Update KYC on a reserved account
    question: How do I update a customer's BVN or NIN on their reserved account?
  - id: getReservedAccountV2
    intent: Get a reserved account's details
    question: What are the details of a reserved account I created?
  - id: deallocateReservedAccount
    intent: Permanently deallocate a reserved account
    question: How do I permanently delete a reserved account?
  - id: listReservedAccountTransactions
    intent: List transactions into a reserved account
    question: Which payments have come in to a reserved account?
  - id: reserveAccountWithLimit
    intent: Create a reserved account with a limit profile
    question: How do I create a reserved account and assign it a limit profile in one call?
  - id: updateReservedAccountLimit
    intent: Change a reserved account's limit profile
    question: How do I raise the transaction limit on an existing reserved account?
  phrasing_ops: 7
  slug: moniepoint-reserved-accounts-api
- baseURL: https://api.monnify.com
  baseurl_source: spec
  description: Settlement batches and transactions reporting.
  name: Moniepoint Settlements API
  phrasing_intents:
  - id: findTransactionsBySettlement
    intent: List transactions in a settlement payout
    question: Which transactions were included in a particular settlement payout?
  - id: listSettlements
    intent: List settlement payouts
    question: What settlement payouts have been made to my account?
  phrasing_ops: 2
  slug: moniepoint-settlements-api
- baseURL: https://api.monnify.com
  baseurl_source: spec
  description: Initiate, authorize, and query single transfers.
  name: Moniepoint Single Transfers API
  phrasing_intents:
  - id: initiateSingleTransfer
    intent: Send a single bank payout
    question: How do I pay a beneficiary into their Nigerian bank account?
  - id: authorizeSingleTransferOtp
    intent: Authorize a pending single transfer
    question: How do I confirm a single transfer with the OTP I received?
  - id: resendTransferOtp
    intent: Resend the transfer OTP
    question: Can I get the transfer OTP sent again?
  - id: getSingleTransferStatus
    intent: Check a single transfer's status
    question: Has my single bank payout gone through?
  - id: listSingleTransfers
    intent: List single transfers
    question: What single transfers have I sent recently?
  phrasing_ops: 5
  slug: moniepoint-single-transfers-api
- baseURL: https://api.monnify.com
  baseurl_source: spec
  description: Initialize, charge, query, and list collection transactions.
  name: Moniepoint Transactions API
  phrasing_intents:
  - id: initializeTransaction
    intent: Create a pending transaction with a checkout URL
    question: How do I create a pending transaction and get a checkout URL for a customer?
  - id: payWithBankTransfer
    intent: Generate a NUBAN for a bank transfer payment
    question: How do I get a bank account number for a customer to pay an initialized transaction by bank transfer?
  - id: chargeCard
    intent: Charge a card server-to-server
    question: How do I capture a card payment on my own server instead of using the checkout page?
  - id: authorizeOtp
    intent: Submit a cardholder's OTP to complete a card charge
    question: How do I confirm the one-time password a cardholder received to complete a charge?
  - id: chargeCardToken
    intent: Charge a stored card token
    question: How do I charge a customer's saved card token?
  - id: getTransactionStatus
    intent: Check a transaction's status by reference
    question: Has a specific payment reference been paid yet?
  - id: searchTransactions
    intent: Search collection transactions by date and status
    question: Which transactions were paid in a given date range?
  phrasing_ops: 7
  slug: moniepoint-transactions-api
- baseURL: https://api.monnify.com
  baseurl_source: spec
  description: Identity, BVN, NIN, and account verification.
  name: Moniepoint Verification API
  phrasing_intents:
  - id: validateAccount
    intent: Check a bank account name
    question: Is this bank account number really held by the name I have?
  - id: matchBvnToAccount
    intent: Link a BVN to a bank account
    question: Does this BVN actually belong to the person who owns the bank account?
  - id: getBvnDetails
    intent: Get demographic details for a BVN
    question: What name and date of birth are on file for this BVN?
  - id: verifyNin
    intent: Verify a National ID number
    question: Is this National ID number valid and does it match the person's name?
  phrasing_ops: 4
  slug: moniepoint-verification-api
- baseURL: https://api.monnify.com
  baseurl_source: spec
  description: Disbursement wallet balance and metadata.
  name: Moniepoint Wallet API
  phrasing_intents:
  - id: getWalletBalance
    intent: Check the disbursement wallet balance
    question: How much money is left in my disbursement wallet?
  phrasing_ops: 1
  slug: moniepoint-wallet-api
- baseURL: https://api.monnify.com
  baseurl_source: spec
  description: Manage wallets and sub-wallets.
  name: Moniepoint Wallets API
  phrasing_intents:
  - id: createWallet
    intent: Create a disbursement wallet
    question: How do I create a wallet for a customer to pay out to?
  - id: listWallets
    intent: List disbursement wallets
    question: Which disbursement wallets exist for a customer?
  - id: getWalletBalance
    intent: Get a disbursement wallet balance
    question: What is the current balance of a disbursement wallet?
  - id: listWalletTransactions
    intent: List a disbursement wallet's transactions
    question: What transactions have happened in a disbursement wallet?
  phrasing_ops: 4
  slug: moniepoint-wallets-api
- baseURL: https://api.monnify.com
  baseurl_source: declared
  description: Manage settlement sub-accounts.
  name: Moniepoint Subaccounts API
  phrasing_intents:
  - id: createSubAccounts
    intent: Create sub-accounts for third-party payouts
    question: How do I set up sub-accounts for a marketplace or franchise?
  - id: updateSubAccount
    intent: Update a sub-account
    question: How do I change the bank details of an existing sub-account?
  - id: listSubAccounts
    intent: List sub-accounts
    question: Which sub-accounts have I created for splitting collections?
  - id: deleteSubAccount
    intent: Delete a sub-account
    question: How do I remove a sub-account I no longer use?
  phrasing_ops: 4
  slug: moniepoint-subaccounts-api
arazzos:
- description: Initiate a batch of transfers, poll the batch summary to completion, then list per-item results.
  name: Moniepoint Bulk Disbursement
  slug: moniepoint-bulk-disbursement-workflow
- description: Initialize a transaction, capture a card, branch on the 3-D Secure / OTP step, and confirm.
  name: Moniepoint Card Charge With OTP
  slug: moniepoint-card-charge-otp-workflow
- description: Initialize a collection, generate a one-time NUBAN to pay it, then poll the transaction until paid.
  name: Moniepoint Collect Via Bank Transfer
  slug: moniepoint-collect-bank-transfer-workflow
- description: Match a customer BVN to their bank account, then reserve a KYC-bound virtual account and confirm it.
  name: Moniepoint KYC Verified Virtual Account
  slug: moniepoint-kyc-reserve-account-workflow
- description: List billers for a category, validate the customer, process the bill, then poll the bill status.
  name: Moniepoint Pay A Bill
  slug: moniepoint-pay-bill-workflow
- description: Push a payment request to a Moniepoint POS terminal, then poll the terminal until the customer completes it.
  name: Moniepoint POS Push Payment
  slug: moniepoint-pos-push-payment-workflow
- description: Create a direct-debit mandate, activate it, debit it, then read the mandate back.
  name: Moniepoint Recurring Mandate Debit
  slug: moniepoint-recurring-mandate-debit-workflow
- description: Confirm a collection is paid, initiate a refund against it, then poll the refund to completion.
  name: Moniepoint Refund A Collected Payment
  slug: moniepoint-refund-collected-payment-workflow
- description: Reserve a permanent NUBAN virtual account for a customer, confirm it, and read its inbound transactions.
  name: Moniepoint Reserve Virtual Account
  slug: moniepoint-reserve-virtual-account-workflow
- description: Initiate a single transfer, branch on whether OTP authorization is required, authorize it, and confirm.
  name: Moniepoint Single Transfer With OTP
  slug: moniepoint-single-transfer-otp-workflow
- description: Name-inquiry a beneficiary bank account, then disburse to it and poll the transfer to a final state.
  name: Moniepoint Verify And Disburse
  slug: moniepoint-verify-and-disburse-workflow
- description: Define a transaction limit profile, then reserve a virtual account bound to that profile.
  name: Moniepoint Virtual Account With Limit Profile
  slug: moniepoint-virtual-account-with-limit-workflow
- description: Create a customer wallet, read its available and ledger balance, then list its transactions.
  name: Moniepoint Create Wallet And Check Balance
  slug: moniepoint-wallet-balance-check-workflow
artifact_total: 121
asyncapis:
- description: ''
  name: Moniepoint Webhooks
  slug: moniepoint-webhooks
collections:
- collection_type: postman
  name: Moniepoint POS Push Payment API
  slug: postman-moniepoint-pos-api
- collection_type: postman
  name: Monnify Authentication API
  slug: postman-monnify-authentication-api
- collection_type: postman
  name: Monnify Bills Payment API
  slug: postman-monnify-bills-payment-api
- collection_type: postman
  name: Monnify Collections API
  slug: postman-monnify-collections-api
- collection_type: postman
  name: Monnify Direct Debit API
  slug: postman-monnify-direct-debit-api
- collection_type: postman
  name: Monnify Disbursements API
  slug: postman-monnify-disbursements-api
- collection_type: postman
  name: Monnify Invoices API
  slug: postman-monnify-invoices-api
- collection_type: postman
  name: Monnify Refunds API
  slug: postman-monnify-refunds-api
- collection_type: postman
  name: Monnify Reserved Accounts API
  slug: postman-monnify-reserved-accounts-api
- collection_type: postman
  name: Monnify Settlements API
  slug: postman-monnify-settlements-api
- collection_type: postman
  name: Monnify Sub-Accounts API
  slug: postman-monnify-sub-accounts-api
- collection_type: postman
  name: Monnify Verification API
  slug: postman-monnify-verification-api
- collection_type: postman
  name: Monnify Wallets API
  slug: postman-monnify-wallets-api
- collection_type: open
  name: Moniepoint POS Push Payment Authentication API
  slug: open-moniepoint-authentication-api
- collection_type: open
  name: Moniepoint POS Push Payment Authentication Banks API
  slug: open-moniepoint-banks-api
- collection_type: open
  name: Moniepoint POS Push Payment Authentication Bills Payment API
  slug: open-moniepoint-bills-payment-api
- collection_type: open
  name: Moniepoint POS Push Payment Authentication Bulk Transfers API
  slug: open-moniepoint-bulk-transfers-api
- collection_type: open
  name: Moniepoint POS Push Payment Authentication Debits API
  slug: open-moniepoint-debits-api
- collection_type: open
  name: Moniepoint POS Push Payment Authentication Invoices API
  slug: open-moniepoint-invoices-api
- collection_type: open
  name: Moniepoint POS Push Payment Authentication Limit Profiles API
  slug: open-moniepoint-limit-profiles-api
- collection_type: open
  name: Moniepoint POS Push Payment Authentication Mandates API
  slug: open-moniepoint-mandates-api
- collection_type: open
  name: Moniepoint POS Push Payment API
  slug: open-moniepoint-pos-api
- collection_type: open
  name: Moniepoint POS Push Payment Authentication Push Payments API
  slug: open-moniepoint-push-payments-api
- collection_type: open
  name: Moniepoint POS Push Payment Authentication Refunds API
  slug: open-moniepoint-refunds-api
- collection_type: open
  name: Moniepoint POS Push Payment Authentication Reserved Accounts API
  slug: open-moniepoint-reserved-accounts-api
- collection_type: open
  name: Moniepoint POS Push Payment Authentication Settlements API
  slug: open-moniepoint-settlements-api
- collection_type: open
  name: Moniepoint POS Push Payment Authentication Single Transfers API
  slug: open-moniepoint-single-transfers-api
- collection_type: open
  name: Moniepoint POS Push Payment Authentication Sub-Accounts API
  slug: open-moniepoint-sub-accounts-api
- collection_type: open
  name: Moniepoint POS Push Payment Authentication Transactions API
  slug: open-moniepoint-transactions-api
- collection_type: open
  name: Moniepoint POS Push Payment Authentication Verification API
  slug: open-moniepoint-verification-api
- collection_type: open
  name: Moniepoint POS Push Payment Authentication Wallet API
  slug: open-moniepoint-wallet-api
- collection_type: open
  name: Moniepoint POS Push Payment Authentication Wallets API
  slug: open-moniepoint-wallets-api
- collection_type: open
  name: Monnify Authentication API
  slug: open-monnify-authentication-api
- collection_type: open
  name: Monnify Bills Payment API
  slug: open-monnify-bills-payment-api
- collection_type: open
  name: Monnify Collections API
  slug: open-monnify-collections-api
- collection_type: open
  name: Monnify Direct Debit API
  slug: open-monnify-direct-debit-api
- collection_type: open
  name: Monnify Disbursements API
  slug: open-monnify-disbursements-api
- collection_type: open
  name: Monnify Invoices API
  slug: open-monnify-invoices-api
- collection_type: open
  name: Monnify Refunds API
  slug: open-monnify-refunds-api
- collection_type: open
  name: Monnify Reserved Accounts API
  slug: open-monnify-reserved-accounts-api
- collection_type: open
  name: Monnify Settlements API
  slug: open-monnify-settlements-api
- collection_type: open
  name: Monnify Sub-Accounts API
  slug: open-monnify-sub-accounts-api
- collection_type: open
  name: Monnify Verification API
  slug: open-monnify-verification-api
- collection_type: open
  name: Monnify Wallets API
  slug: open-monnify-wallets-api
common:
- group: operate
  href: https://artifacts.apis.io/moniepoint/changelog/moniepoint-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/moniepoint-changelog.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.monnify.com/docs/collections/quickstart
- group: design
  href: https://artifacts.apis.io/moniepoint/rules/moniepoint-rules.yml
  title: ''
  type: Spectral
  url: rules/moniepoint-rules.yml
- group: design
  href: https://artifacts.apis.io/moniepoint/rules/moniepoint-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/moniepoint-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/moniepoint/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/moniepoint/asyncapi/moniepoint-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/moniepoint-webhooks.yml
- group: design
  href: https://artifacts.apis.io/moniepoint/data-model/moniepoint-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moniepoint-data-model.yml
- group: start
  href: https://artifacts.apis.io/moniepoint/sandbox/moniepoint-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/moniepoint-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.moniepoint.com/
- group: design
  href: https://artifacts.apis.io/moniepoint/errors/moniepoint-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/moniepoint-problem-types.yml
- group: design
  href: https://artifacts.apis.io/moniepoint/conformance/moniepoint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moniepoint-conformance.yml
- group: other
  href: https://artifacts.apis.io/moniepoint/overlays/moniepoint-banks-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/moniepoint-banks-api-certification-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/moniepoint/well-known/moniepoint-teamapt-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/moniepoint-teamapt-security.txt
- group: agent
  href: https://artifacts.apis.io/moniepoint/well-known/moniepoint-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moniepoint-well-known.yml
- group: other
  href: https://artifacts.apis.io/moniepoint/hosts/moniepoint-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moniepoint-hosts.yml
- group: other
  href: https://artifacts.apis.io/moniepoint/vendors/moniepoint-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moniepoint-vendors.yml
- group: other
  href: https://artifacts.apis.io/moniepoint/capabilities/moniepoint-capability-edges.yml
  title: Moniepoint Business Capability Map
  type: CapabilityMap
  url: capabilities/moniepoint-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/moniepoint/agentic-access/moniepoint-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moniepoint-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/moniepoint/security/moniepoint-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/moniepoint-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/moniepoint/security/moniepoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moniepoint-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/moniepoint/authentication/moniepoint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moniepoint-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/moniepoint/overview
- group: design
  href: https://artifacts.apis.io/moniepoint/arazzo/moniepoint-bulk-disbursement-workflow.yml
  title: Moniepoint Bulk Disbursement
  type: Arazzo
  url: arazzo/moniepoint-bulk-disbursement-workflow.yml
- group: design
  href: https://artifacts.apis.io/moniepoint/arazzo/moniepoint-card-charge-otp-workflow.yml
  title: Moniepoint Card Charge With OTP
  type: Arazzo
  url: arazzo/moniepoint-card-charge-otp-workflow.yml
- group: design
  href: https://artifacts.apis.io/moniepoint/arazzo/moniepoint-collect-bank-transfer-workflow.yml
  title: Moniepoint Collect Via Bank Transfer
  type: Arazzo
  url: arazzo/moniepoint-collect-bank-transfer-workflow.yml
- group: design
  href: https://artifacts.apis.io/moniepoint/arazzo/moniepoint-kyc-reserve-account-workflow.yml
  title: Moniepoint KYC Verified Virtual Account
  type: Arazzo
  url: arazzo/moniepoint-kyc-reserve-account-workflow.yml
- group: design
  href: https://artifacts.apis.io/moniepoint/arazzo/moniepoint-pay-bill-workflow.yml
  title: Moniepoint Pay A Bill
  type: Arazzo
  url: arazzo/moniepoint-pay-bill-workflow.yml
- group: design
  href: https://artifacts.apis.io/moniepoint/arazzo/moniepoint-pos-push-payment-workflow.yml
  title: Moniepoint POS Push Payment
  type: Arazzo
  url: arazzo/moniepoint-pos-push-payment-workflow.yml
- group: design
  href: https://artifacts.apis.io/moniepoint/arazzo/moniepoint-recurring-mandate-debit-workflow.yml
  title: Moniepoint Recurring Mandate Debit
  type: Arazzo
  url: arazzo/moniepoint-recurring-mandate-debit-workflow.yml
- group: design
  href: https://artifacts.apis.io/moniepoint/arazzo/moniepoint-refund-collected-payment-workflow.yml
  title: Moniepoint Refund A Collected Payment
  type: Arazzo
  url: arazzo/moniepoint-refund-collected-payment-workflow.yml
- group: design
  href: https://artifacts.apis.io/moniepoint/arazzo/moniepoint-reserve-virtual-account-workflow.yml
  title: Moniepoint Reserve Virtual Account
  type: Arazzo
  url: arazzo/moniepoint-reserve-virtual-account-workflow.yml
- group: design
  href: https://artifacts.apis.io/moniepoint/arazzo/moniepoint-single-transfer-otp-workflow.yml
  title: Moniepoint Single Transfer With OTP
  type: Arazzo
  url: arazzo/moniepoint-single-transfer-otp-workflow.yml
- group: design
  href: https://artifacts.apis.io/moniepoint/arazzo/moniepoint-verify-and-disburse-workflow.yml
  title: Moniepoint Verify And Disburse
  type: Arazzo
  url: arazzo/moniepoint-verify-and-disburse-workflow.yml
- group: design
  href: https://artifacts.apis.io/moniepoint/arazzo/moniepoint-virtual-account-with-limit-workflow.yml
  title: Moniepoint Virtual Account With Limit Profile
  type: Arazzo
  url: arazzo/moniepoint-virtual-account-with-limit-workflow.yml
- group: design
  href: https://artifacts.apis.io/moniepoint/arazzo/moniepoint-wallet-balance-check-workflow.yml
  title: Moniepoint Create Wallet And Check Balance
  type: Arazzo
  url: arazzo/moniepoint-wallet-balance-check-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://moniepoint.com
- group: start
  title: Monnify Developer Portal
  type: Portal
  url: https://developers.monnify.com
- group: docs
  title: Monnify API Reference
  type: Documentation
  url: https://developers.monnify.com/api
- group: docs
  title: Moniepoint POS API Documentation
  type: Documentation
  url: https://docs.pos.moniepoint.com
- group: docs
  title: Monnify Confluence Archive
  type: Documentation
  url: https://teamapt.atlassian.net/wiki/spaces/MON/pages
- group: docs
  title: Moniepoint POS Developer Support (Confluence)
  type: Documentation
  url: https://teamapt.atlassian.net/wiki/spaces/EI/pages
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.monnify.com/docs/change-logs
- group: company
  title: Monnify Developer Blog
  type: Blog
  url: https://developers.monnify.com/blog
- group: company
  title: Moniepoint Engineering Blog
  type: Blog
  url: https://engineering.moniepoint.com
- group: company
  title: ''
  type: Blog
  url: https://moniepoint.com/blog
- group: company
  title: ''
  type: Press
  url: https://moniepoint.com/press
- group: operate
  title: ''
  type: Support
  url: https://support.moniepoint.com
- group: learn
  title: ''
  type: Training
  url: https://learning.moniepoint.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.moniepoint.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moniepoint.com/ng/privacy-policy
- group: start
  title: Monnify Sign Up
  type: Signup
  url: https://app.monnify.com/create-account
- group: start
  title: Moniepoint Business Sign Up
  type: Signup
  url: https://app.moniepoint.com/signup
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.monnify.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Moniepoint
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/moniepointNG
- group: company
  title: ''
  type: Careers
  url: https://moniepoint.com/careers
- group: build
  title: dart-flow (Dart async stream library)
  type: SDKs
  url: https://github.com/Moniepoint/dart-flow
- group: build
  title: MonnifyEase (community Python wrapper)
  type: SDKs
  url: https://github.com/cla-bit/MonnifyEase
- group: design
  title: ''
  type: Webhooks
  url: https://developers.monnify.com/docs/webhooks
- group: commercial
  href: https://artifacts.apis.io/moniepoint/plans/moniepoint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moniepoint-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/moniepoint/rate-limits/moniepoint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moniepoint-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/moniepoint/finops/moniepoint-finops.yml
  title: ''
  type: FinOps
  url: finops/moniepoint-finops.yml
- group: design
  href: https://artifacts.apis.io/moniepoint/vocabulary/moniepoint-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/moniepoint-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/moniepoint/rules/moniepoint-rules.yml
  title: ''
  type: Rules
  url: rules/moniepoint-rules.yml
- group: commercial
  href: https://artifacts.apis.io/moniepoint/terms/moniepoint-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moniepoint-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moniepoint/privacy/moniepoint-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moniepoint-privacy-policy.yml
created: '2026-05-24T00:00:00.000Z'
description: Moniepoint is Africa's all-in-one financial platform for small and medium-sized businesses and individuals — Nigeria's largest merchant acquirer, with about 10 million business and individual accounts, $17B in monthly transaction volume, and 26M daily payments processed. Founded as TeamApt and rebranded under the Moniepoint name, the company became Africa's most valuable fintech unicorn after a 2024 raise led by Google, then expanded into Kenya and cross-border payments. The Monnify developer platform exposes the rails to third parties through a comprehensive REST API for authentication, collections (cards, bank transfer, USSD, reserved accounts), disbursements (single and bulk NIP), sub-accounts and settlement, direct-debit mandates, invoices, bills payment, KYC verification, wallets, refunds, and signed webhooks; the separate Moniepoint POS API enables push payments to registered terminals. Underlying products also include business bank accounts, working-capital credit, expense
  cards, and business-management tools.
examples:
- key_count: 4
  name: Moniepoint Push Payment Example
  slug: moniepoint-push-payment-example
- key_count: 4
  name: Monnify Initialize Transaction Example
  slug: monnify-initialize-transaction-example
- key_count: 4
  name: Monnify Reserve Account Example
  slug: monnify-reserve-account-example
- key_count: 4
  name: Monnify Single Transfer Example
  slug: monnify-single-transfer-example
- key_count: 4
  name: Monnify Webhook Successful Collection Example
  slug: monnify-webhook-successful-collection-example
features:
- Africa's largest merchant acquirer — ~10M business and individual accounts, $17B monthly TPV, 26M daily payments processed
- POS terminal acquiring across Nigeria for in-person card and bank-transfer collections
- Monnify developer platform (formerly TeamApt) — embedded payments, banking, and disbursements for Nigerian businesses
- Collections API with Monnify Checkout, server-to-server card capture (3-D Secure / OTP), pay-with-transfer, and USSD
- Permanent NUBAN virtual accounts (Reserved Accounts) with V2 limit profiles, KYC, and income-split routing
- Single and bulk NIP transfers with mandatory name-inquiry pre-flight (April 2026) and sender-information support
- Sub-accounts for marketplaces, franchises, and multi-tenant settlement with per-transaction split percentages
- Direct-debit mandates with smart routing (TeamApt primary, NIBSS fallback) and incomeSplit on debit
- Static and dynamic invoices with hosted payment pages and per-invoice reserved accounts
- Unified Bills Payment service — airtime, data, electricity, cable TV, betting, education
- Verification services — bank account name inquiry, BVN-account match, NIN verification
- Wallet APIs for main and sub-wallet balances, statements, and transactions
- HMAC-SHA-512 signed webhooks across nine event categories including new low_balance_alert (Sept 2025)
- Sandbox environment at sandbox.monnify.com with separate API key / secret pair
- OAuth-style flow — Basic auth to /api/v1/auth/login returns short-lived Bearer accessToken
- Standard response envelope { requestSuccessful, responseMessage, responseCode, responseBody }
- Community SDKs and wrappers for PHP, Laravel, Python; official Dart utility library (dart-flow)
- Moniepoint POS Push Payment API for ISV-initiated payments to registered terminal serial numbers
- Working-capital credit, business bank accounts, expense cards, and bookkeeping tools alongside the payments rails
- Cross-border payments and Kenya expansion (2024-2026) extending the Nigerian core
finops:
- has_sources: true
  method: generated
  name: Moniepoint Finops
  primary_unit: transaction
  service_category: Financial Services
  slug: moniepoint-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moniepoint.png
json_schemas:
- name: SubAccountEnvelope
  property_count: 4
  slug: moniepoint-sub-account-envelope
- name: SubAccountListEnvelope
  property_count: 4
  slug: moniepoint-sub-account-list-envelope
- name: SubAccount
  property_count: 8
  slug: moniepoint-sub-account
- name: Monnify Reserved Account
  property_count: 15
  slug: monnify-reserved-account
- name: Monnify Transaction
  property_count: 20
  slug: monnify-transaction
- name: Monnify Transfer
  property_count: 14
  slug: monnify-transfer
- name: Monnify Webhook Notification
  property_count: 2
  slug: monnify-webhook
jsonld:
- class_count: 0
  name: Moniepoint Context
  property_count: 7
  slug: moniepoint-context
layout: provider
modified: '2026-05-24'
name: Moniepoint
nav: Providers
network: true
overview: 'Moniepoint publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Authentication API, Banks API, Bills Payment API, and 16 more. Tagged areas include Africa, Nigeria, Payments, Banking, and Fintech.


  The Moniepoint catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Moniepoint''s developer surface includes changelog, getting-started guide, sandbox, authentication, developer portal, documentation, engineering blog, and 59 more developer resources.'
plans:
- name: Moniepoint Plans Pricing
  plan_count: 3
  slug: moniepoint-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 9
  name: Moniepoint Rate Limits
  slug: moniepoint-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Moniepoint — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: moniepoint-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Moniepoint API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 1
    info: 0
    warn: 3
  slug: moniepoint-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 19.5
      score: 24.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.99
  coverage:
    artifact_dirs: 41
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 66.7
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 94.4
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/moniepoint/moniepoint-2026-06-20T185727.png
security:
- kind: authentication
  name: Moniepoint Authentication
  slug: moniepoint-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Moniepoint Domain Security
  slug: moniepoint-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Moniepoint Trust Center
  slug: moniepoint-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 2
skills:
- name: moniepoint-invoice-management
  slug: moniepoint-invoice-management
  url: https://artifacts.apis.io/moniepoint/skills/moniepoint-invoice-management.md
- name: moniepoint-single-transfers
  slug: moniepoint-single-transfers
  url: https://artifacts.apis.io/moniepoint/skills/moniepoint-single-transfers.md
slug: moniepoint
tags:
- Africa
- Nigeria
- Payments
- Banking
- Fintech
- Acquiring
- Point-of-Sale
- Collection
- Disbursements
- Virtual Accounts
- Direct Debit
- Bills Payment
- Small Business
- Working Capital
- Unicorn
website: https://moniepoint.com
---
