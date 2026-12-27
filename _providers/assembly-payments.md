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
  - rate-limits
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 0
  name: Assembly Payments Agentic Access
  operation_count: 139
  slug: assembly-payments-agentic-access
  summary_line: 139 operations · 57 acting
api_count: 7
apis:
- baseURL: https://au-0000.api.assemblypay.com
  baseurl_source: declared
  description: Configure and manage webhook subscriptions and delivery for Zai/Assembly platform events.
  name: Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Create a webhook
    question: How do I get notified at my URL when a payment or card changes?
  - id: getAllWebhooks
    intent: List webhooks
    question: Which webhooks are configured to notify me?
  - id: createSecretKey
    intent: Create a webhook secret key
    question: How do I authenticate the webhooks I receive?
  - id: getWebhookById
    intent: Show a webhook
    question: What URL and object type does a particular webhook use?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  - id: deleteWebhookById
    intent: Delete a webhook
    question: How do I stop a webhook from sending notifications?
  phrasing_ops: 6
  slug: webhooks-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Addresses API from Assembly Payments — 1 operation(s) for addresses.
  name: Assembly Payments Addresses API
  phrasing_intents:
  - id: showAddress
    intent: Get an address record
    question: What details are stored for a saved address?
  phrasing_ops: 1
  slug: assembly-payments-addresses-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Authentication API from Assembly Payments — 1 operation(s) for authentication.
  name: Assembly Payments Authentication API
  phrasing_intents:
  - id: token
    intent: Get a bearer token for the API
    question: How do I get a bearer token to call the Assembly Payments API?
  phrasing_ops: 1
  slug: assembly-payments-authentication-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Bank Accounts API from Assembly Payments — 6 operation(s) for bank accounts.
  name: Assembly Payments Bank Accounts API
  phrasing_intents:
  - id: createBankAccount
    intent: Store a bank account as a funding source
    question: How do I store a new bank account so I can pay out to it?
  - id: showBankAccount
    intent: Show a stored bank account
    question: What routing number and account number does a saved bank account have?
  - id: redactBankAccount
    intent: Redact a bank account
    question: How do I stop a bank account from being used for payouts?
  - id: sendPennyAmount
    intent: Send penny transactions for verification
    question: How do I verify a bank account with two penny transactions?
  - id: verifyPennyAmount
    intent: Verify the penny transactions
    question: How do I confirm the pennies I sent to a bank account?
  - id: showBankAccountUser
    intent: Show the user behind a bank account
    question: Which user owns a bank account I stored?
  - id: validateRoutingNumber
    intent: Validate a US routing number
    question: Is a routing number valid before I create a bank account?
  phrasing_ops: 7
  slug: assembly-payments-bank-accounts-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Batch Transactions API from Assembly Payments — 2 operation(s) for batch transactions.
  name: Assembly Payments Batch Transactions API
  phrasing_intents:
  - id: listBatchTransactions
    intent: List batch transactions
    question: Which batch transactions have been processed for a given batch ID?
  - id: showBatchTransaction
    intent: Get a batch transaction
    question: How do I look up one batch transaction by its ID?
  phrasing_ops: 2
  slug: assembly-payments-batch-transactions-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The BPay Accounts API from Assembly Payments — 3 operation(s) for bpay accounts.
  name: Assembly Payments BPay Accounts API
  phrasing_intents:
  - id: createBPayAccount
    intent: Create a BPay account for disbursements
    question: How do I set up a BPay account so I can pay a biller?
  - id: showBPayAccount
    intent: Show a BPay account
    question: What biller and CRN does a BPay account have?
  - id: showBPayAccountUser
    intent: Show who a BPay account belongs to
    question: Which user is a BPay account linked to?
  phrasing_ops: 3
  slug: assembly-payments-bpay-accounts-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Callbacks API from Assembly Payments — 4 operation(s) for callbacks.
  name: Assembly Payments Callbacks API
  phrasing_intents:
  - id: listCallbacks
    intent: List webhook callbacks
    question: Which webhook callbacks have I set up?
  - id: createCallback
    intent: Create a webhook callback
    question: How do I get notified when a payment or transfer changes?
  - id: showCallbackResponse
    intent: Show one callback response
    question: Did a specific callback actually reach my server?
  - id: showCallback
    intent: Show a webhook callback
    question: What URL and object type does a callback use?
  - id: deleteCallback
    intent: Delete a webhook callback
    question: How do I stop a callback from firing?
  - id: updateCallback
    intent: Update a webhook callback
    question: Can I change the URL a callback notifies?
  - id: listCallbackResponse
    intent: List responses from a callback
    question: Which deliveries has a callback made?
  phrasing_ops: 7
  slug: assembly-payments-callbacks-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Card Accounts API from Assembly Payments — 4 operation(s) for card accounts.
  name: Assembly Payments Card Accounts API
  phrasing_intents:
  - id: createCardAccount
    intent: Add a card as a funding source
    question: How do I store a customer's card so I can pay them later?
  - id: showCardAccount
    intent: Show a saved card
    question: What card number and expiry are stored for a card account?
  - id: redactCardAccount
    intent: Remove a card as a funding source
    question: How do I stop a saved card from being used?
  - id: showCardAccountUser
    intent: Find the user behind a card
    question: Which user is a saved card linked to?
  - id: verifyCard
    intent: Verify a card account
    question: How do I confirm a card is valid before charging it?
  phrasing_ops: 5
  slug: assembly-payments-card-accounts-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Charges API from Assembly Payments — 4 operation(s) for charges.
  name: Assembly Payments Charges API
  phrasing_intents:
  - id: listCharges
    intent: List charges
    question: Which charges have been processed on my platform?
  - id: createCharge
    intent: Charge a user's card or bank account
    question: How do I charge a user's card or bank account?
  - id: showCharge
    intent: Get a charge
    question: What are the details of a specific charge?
  - id: showChargeBuyer
    intent: Get the buyer of a charge
    question: Who is the buyer behind a charge?
  - id: showChargeStatus
    intent: Check a charge's status
    question: Has a charge been captured or failed?
  phrasing_ops: 5
  slug: assembly-payments-charges-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Companies API from Assembly Payments — 2 operation(s) for companies.
  name: Assembly Payments Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List payout companies
    question: Which companies are set up for payouts on my platform?
  - id: createCompany
    intent: Create a payout company
    question: How do I onboard a new seller company for payouts?
  - id: showCompany
    intent: Get a payout company
    question: What are the details of one company set up for payouts?
  - id: updateCompany
    intent: Update a payout company
    question: Can I change a company's address or phone number?
  phrasing_ops: 4
  slug: assembly-payments-companies-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Direct Debit Authorities API from Assembly Payments — 2 operation(s) for direct debit authorities.
  name: Assembly Payments Direct Debit Authorities API
  phrasing_intents:
  - id: listDirectDebitAuthorities
    intent: List a user's direct debit authorities
    question: Which bank accounts have direct debit authorities set up?
  - id: createDirectDebitAuthority
    intent: Authorize a bank account for direct debit
    question: How do I let a user pay by direct debit from their bank account?
  - id: showDirectDebitAuthority
    intent: Show a direct debit authority
    question: What are the details of one direct debit authority?
  phrasing_ops: 3
  slug: assembly-payments-direct-debit-authorities-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Disbursements API from Assembly Payments — 7 operation(s) for disbursements.
  name: Assembly Payments Disbursements API
  phrasing_intents:
  - id: listDisbursement
    intent: List disbursements
    question: Which disbursements have been sent out?
  - id: showDisbursement
    intent: Get a disbursement
    question: What is the status of a disbursement?
  - id: showDisbursementBankAccounts
    intent: List bank accounts on a disbursement
    question: Which bank accounts are tied to a disbursement?
  - id: showDisbursementItems
    intent: List items in a disbursement
    question: What items make up a disbursement?
  - id: showDisbursementTransactions
    intent: List transactions for a disbursement
    question: Which transactions are part of a disbursement?
  - id: showDisbursementUsers
    intent: List users on a disbursement
    question: Which users are involved in a disbursement?
  - id: showDisbursementWalletAccounts
    intent: List wallet accounts on a disbursement
    question: Which wallet accounts are on a disbursement?
  phrasing_ops: 7
  slug: assembly-payments-disbursements-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Failed NPP Payment Details API from Assembly Payments — 1 operation(s) for failed npp payment details.
  name: Assembly Payments Failed NPP Payment Details API
  phrasing_intents:
  - id: getPayInsByInstructionId
    intent: Get details of a failed PayTo payment
    question: Why did a PayTo payment fail, and what failed to reconcile?
  phrasing_ops: 1
  slug: assembly-payments-failed-npp-payment-details-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Fees API from Assembly Payments — 2 operation(s) for fees.
  name: Assembly Payments Fees API
  phrasing_intents:
  - id: listFees
    intent: List fees
    question: What fees have been set up on my marketplace?
  - id: createFee
    intent: Create a fee
    question: How do I charge a fixed or percentage fee on an item?
  - id: showFee
    intent: Calculate a fee on an item
    question: What would a percentage fee cost on a given item amount?
  phrasing_ops: 3
  slug: assembly-payments-fees-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Item Actions API from Assembly Payments — 8 operation(s) for item actions.
  name: Assembly Payments Item Actions API
  phrasing_intents:
  - id: authorizePayment
    intent: Authorize a card payment for an item
    question: How do I hold a buyer's card for an item before capturing it?
  - id: cancelItem
    intent: Cancel an item
    question: How do I cancel an item that hasn't been actioned yet?
  - id: capturePayment
    intent: Capture an authorized payment
    question: How do I capture the funds held by an authorized payment?
  - id: makePayment
    intent: Pay for an item from a bank or card account
    question: How do I pay for an item from a buyer's bank account?
  - id: makePaymentAsync
    intent: Start a 3D Secure 2.0 card payment
    question: How do I start a card payment that supports 3D Secure 2.0 authentication?
  - id: refund
    intent: Refund an item's funds
    question: How do I refund an item's funds back to the buyer?
  - id: releasePayment
    intent: Release escrow funds (legacy)
    question: How do I release funds held in escrow on an item?
  - id: voidPayment
    intent: Void an authorized payment
    question: How do I cancel a card payment that was authorized but never captured?
  phrasing_ops: 8
  slug: assembly-payments-item-actions-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Items API from Assembly Payments — 9 operation(s) for items.
  name: Assembly Payments Items API
  phrasing_intents:
  - id: listItems
    intent: Search marketplace items
    question: How do I find items on my marketplace by name?
  - id: createItem
    intent: Create a marketplace item
    question: How do I create an item between a buyer and a seller?
  - id: showItem
    intent: Get a marketplace item
    question: What are the details of a marketplace item?
  - id: deleteItem
    intent: Delete a marketplace item
    question: How do I delete an item from my marketplace?
  - id: updateItem
    intent: Update a pending marketplace item
    question: Can I change the amount of an item that hasn't started paying yet?
  - id: listItemBatchTransactions
    intent: List an item's batch transactions
    question: Which direct debits and disbursements are linked to an item?
  - id: showItemBuyer
    intent: Get the buyer of an item
    question: Who is the buyer on a marketplace item?
  - id: showItemFees
    intent: Get the fees on an item
    question: What fees are charged on a marketplace item?
  phrasing_ops: 12
  slug: assembly-payments-items-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Jobs API from Assembly Payments — 2 operation(s) for jobs.
  name: Assembly Payments Jobs API
  phrasing_intents:
  - id: getJobs
    intent: List jobs from a webhook
    question: Which jobs did a webhook fire?
  - id: getJob
    intent: Show one job from a webhook
    question: What happened when a webhook fired a job?
  phrasing_ops: 2
  slug: assembly-payments-jobs-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Marketplaces API from Assembly Payments — 1 operation(s) for marketplaces.
  name: Assembly Payments Marketplaces API
  phrasing_intents:
  - id: showMarketplace
    intent: Show my platform's details
    question: What configuration does my platform have?
  phrasing_ops: 1
  slug: assembly-payments-marketplaces-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The PayIDs API from Assembly Payments — 3 operation(s) for payids.
  name: Assembly Payments Pay IDs API
  phrasing_intents:
  - id: getPayID
    intent: Look up a PayID
    question: What are the details of a PayID I registered?
  - id: updatePayIdStatus
    intent: Change a PayID's status
    question: Can I deactivate a PayID?
  - id: registerPayID
    intent: Register a PayID for a virtual account
    question: How do I give a user a PayID for their virtual account?
  phrasing_ops: 3
  slug: assembly-payments-payids-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: Agreement Management APIs
  name: Assembly Payments PayTo Agreements API
  phrasing_intents:
  - id: getAgreementsByUser
    intent: List a user's PayTo agreements
    question: Which PayTo agreements does a user have set up?
  - id: validateAgreement
    intent: Validate PayTo agreement details before creation
    question: How do I check a PayTo agreement is valid before creating it?
  - id: getAgreementDetails
    intent: Get a PayTo agreement's details
    question: What are the details of a specific PayTo agreement?
  - id: amendAgreementDetails
    intent: Amend a PayTo agreement
    question: Can I change an existing PayTo agreement without the debtor's approval?
  - id: createAgreement
    intent: Create a PayTo agreement
    question: How do I create a PayTo agreement once it has been validated?
  - id: recallAgreementAction
    intent: Recall a pending PayTo agreement
    question: Can I cancel a pending PayTo agreement before the debtor approves it?
  - id: amendAgreementStatus
    intent: Suspend or cancel a PayTo agreement
    question: Can I suspend a PayTo agreement?
  phrasing_ops: 7
  slug: assembly-payments-payto-agreements-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: Payment Initiation APIs
  name: Assembly Payments PayTo Payments API
  phrasing_intents:
  - id: getInitiatePaymentStatusList
    intent: List payment requests on a PayTo agreement
    question: Which payments have been requested on a PayTo agreement over a date range?
  - id: initiatePaymentRequest
    intent: Collect a payment under a PayTo agreement
    question: How do I collect funds from a debtor's bank account under an existing PayTo agreement?
  - id: getInitiatePaymentStatus
    intent: Check a payment request's status
    question: Has a payment request been cleared yet?
  phrasing_ops: 3
  slug: assembly-payments-payto-payments-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Requests API from Assembly Payments — 2 operation(s) for requests.
  name: Assembly Payments Requests API
  phrasing_intents:
  - id: getRequestByRequestIdCallbacks
    intent: List callbacks executed on an asynchronous request
    question: Which callbacks were executed on a payment request I submitted asynchronously?
  - id: getRequestByRequestIdStatus
    intent: Check the status of an asynchronous request
    question: Has the asynchronous payment request I submitted finished processing?
  phrasing_ops: 2
  slug: assembly-payments-requests-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Status API from Assembly Payments — 1 operation(s) for status.
  name: Assembly Payments Status API
  phrasing_intents:
  - id: getStatus
    intent: Check the server health
    question: Is the server up and running?
  phrasing_ops: 1
  slug: assembly-payments-status-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Sub-wallets API from Assembly Payments — 9 operation(s) for sub-wallets.
  name: Assembly Payments Sub Wallets API
  phrasing_intents:
  - id: createSubWallet
    intent: Create a sub-wallet for a user
    question: How do I create a sub-wallet for a user's wallet account?
  - id: transferSubWallet
    intent: Move funds between sub-wallets
    question: How do I move money from one sub-wallet to another?
  - id: listSubWallets
    intent: List a user's sub-wallets
    question: What sub-wallets does a user have?
  - id: showSubWallet
    intent: Show a sub-wallet
    question: What are the details of a specific sub-wallet?
  - id: deleteSubWallet
    intent: Redact a sub-wallet
    question: How do I delete a sub-wallet?
  - id: updateSubWallet
    intent: Rename or reactivate a sub-wallet
    question: Can I rename a sub-wallet?
  - id: billPaymentSubWallet
    intent: Pay a bill from a sub-wallet
    question: How do I pay a bill from a sub-wallet?
  - id: showSubWalletTransactions
    intent: List a sub-wallet's transactions
    question: What transactions have happened in a sub-wallet?
  phrasing_ops: 11
  slug: assembly-payments-sub-wallets-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Token Auth API from Assembly Payments — 1 operation(s) for token auth.
  name: Assembly Payments Token Auth API
  phrasing_intents:
  - id: generateToken
    intent: Generate a token for a bank or card account
    question: How do I get a token to send credit card details with PromisePay.js?
  phrasing_ops: 1
  slug: assembly-payments-token-auth-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Tools API from Assembly Payments — 1 operation(s) for tools.
  name: Assembly Payments Tools API
  phrasing_intents:
  - id: healthCheck
    intent: Check the service health
    question: Is the Assembly service up and responding?
  phrasing_ops: 1
  slug: assembly-payments-tools-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Transaction supplementary data API from Assembly Payments — 1 operation(s) for transaction supplementary data.
  name: Assembly Payments Transaction supplementary data API
  phrasing_intents:
  - id: showTransactionSupplementaryData
    intent: Get supplementary data for a transaction
    question: What additional details are available for a successfully reconciled NPP or DE payment?
  phrasing_ops: 1
  slug: assembly-payments-transaction-supplementary-data-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Transactions API from Assembly Payments — 7 operation(s) for transactions.
  name: Assembly Payments Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List transactions
    question: How do I see all the payments, refunds and fees on a transaction?
  - id: showTransaction
    intent: Get a transaction
    question: What are the details of a specific transaction?
  - id: showTransactionBankAccount
    intent: Get a transaction's bank account
    question: Which bank account was used for a transaction?
  - id: showTransactionCardAccount
    intent: Get a transaction's card account
    question: Which card account was used for a transaction?
  - id: showTransactionFees
    intent: Get a transaction's fees
    question: What fees were charged on a transaction?
  - id: showTransactionUser
    intent: Get a transaction's user
    question: Who is the user behind a transaction?
  - id: showTransactionWalletAccount
    intent: Get a transaction's wallet account
    question: Which wallet account was used for a transaction?
  phrasing_ops: 7
  slug: assembly-payments-transactions-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Users API from Assembly Payments — 9 operation(s) for users.
  name: Assembly Payments Users API
  phrasing_intents:
  - id: listUsers
    intent: Search users by name
    question: How do I find a user by name?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to the platform?
  - id: showUser
    intent: Get a user's details
    question: What are the details of a user?
  - id: updateUser
    intent: Update a user's details
    question: How do I change a user's address or phone number?
  - id: showUserBankAccount
    intent: Get a user's active bank account
    question: Which bank account is a user's active disbursement account?
  - id: listUserBPayAccounts
    intent: List a user's BPay accounts
    question: What BPay accounts are linked to a user?
  - id: showUserCardAccount
    intent: Get a user's active card account
    question: Which card account is a user's active card?
  - id: setUserDisbursementAccount
    intent: Set a user's disbursement bank account
    question: How do I set which bank account a user gets paid into?
  phrasing_ops: 11
  slug: assembly-payments-users-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Virtual Accounts API from Assembly Payments — 5 operation(s) for virtual accounts.
  name: Assembly Payments Virtual Accounts API
  phrasing_intents:
  - id: showVirtualAccount
    intent: Get a virtual account's details
    question: What are the details of a virtual account?
  - id: updateVirtualAccountAccountName
    intent: Rename a virtual account
    question: How do I change the account name on a virtual account?
  - id: updateVirtualAccountAKAName
    intent: Replace a virtual account's AKA names
    question: How do I change the AKA names on a virtual account?
  - id: updateVirtualAccount
    intent: Close or reactivate a virtual account
    question: How do I close a virtual account?
  - id: createVirtualAccount
    intent: Create a virtual account for a wallet account
    question: How do I create a virtual account for a user?
  - id: listVirtualAccountByWalletAccount
    intent: List virtual accounts for a wallet account
    question: Which virtual accounts belong to a wallet account?
  phrasing_ops: 6
  slug: assembly-payments-virtual-accounts-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Wallet Accounts API from Assembly Payments — 7 operation(s) for wallet accounts.
  name: Assembly Payments Wallet Accounts API
  phrasing_intents:
  - id: showWalletAccount
    intent: Get a wallet account
    question: What are the details of a wallet account?
  - id: billPayment
    intent: Pay a bill from a wallet account
    question: How do I pay a bill by withdrawing funds from a wallet account?
  - id: showWalletAccountNBPAYDetails
    intent: Get a wallet account's BPAY details
    question: What BPAY details does a wallet account have?
  - id: showWalletAccountNPPDetails
    intent: Get a wallet account's NPP details
    question: What NPP details are set up on a wallet account?
  - id: nppLastDomesticLeg
    intent: Settle the last leg of an IFTI payout
    question: How do I settle the last domestic leg of an international funds transfer?
  - id: showWalletAccountUser
    intent: Get the user behind a wallet account
    question: Which user is a wallet account linked to?
  - id: withdrawFunds
    intent: Withdraw funds from a wallet account
    question: How do I withdraw money from a wallet account?
  phrasing_ops: 7
  slug: assembly-payments-wallet-accounts-api
artifact_total: 76
common:
- group: auth
  href: https://artifacts.apis.io/assembly-payments/well-known/assembly-payments-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/assembly-payments-status-security.txt
- group: other
  href: https://artifacts.apis.io/assembly-payments/capabilities/assembly-payments-capability-edges.yml
  title: Assembly Payments Business Capability Map
  type: CapabilityMap
  url: capabilities/assembly-payments-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/assembly-payments/agentic-access/assembly-payments-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/assembly-payments-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/assembly-payments/rate-limits/assembly-payments-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/assembly-payments-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/assembly-payments/plans/assembly-payments-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/assembly-payments-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/assembly-payments/rules/assembly-payments-rules.yml
  title: ''
  type: Spectral
  url: rules/assembly-payments-rules.yml
- group: design
  href: https://artifacts.apis.io/assembly-payments/json-ld/assembly-payments-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/assembly-payments-context.jsonld
- group: design
  href: https://artifacts.apis.io/assembly-payments/vocabulary/assembly-payments-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/assembly-payments-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/assembly-payments/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/assembly-payments/data-model/assembly-payments-data-model.yml
  title: ''
  type: DataModel
  url: data-model/assembly-payments-data-model.yml
- group: design
  href: https://artifacts.apis.io/assembly-payments/components/assembly-payments-components.yml
  title: ''
  type: Components
  url: components/assembly-payments-components.yml
- group: design
  href: https://artifacts.apis.io/assembly-payments/conventions/assembly-payments-conventions.yml
  title: ''
  type: Conventions
  url: conventions/assembly-payments-conventions.yml
- group: start
  href: https://artifacts.apis.io/assembly-payments/sandbox/assembly-payments-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/assembly-payments-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/assembly-payments/lifecycle/assembly-payments-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/assembly-payments-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/assembly-payments/lifecycle/assembly-payments-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/assembly-payments-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/assembly-payments/errors/assembly-payments-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/assembly-payments-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/assembly-payments/errors/assembly-payments-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/assembly-payments-problem-types.yml
- group: design
  href: https://artifacts.apis.io/assembly-payments/conformance/assembly-payments-conformance.yml
  title: ''
  type: Conformance
  url: conformance/assembly-payments-conformance.yml
- group: other
  href: https://artifacts.apis.io/assembly-payments/overlays/assembly-payments-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/assembly-payments-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/assembly-payments/llms/assembly-payments-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/assembly-payments-llms.txt
- group: agent
  href: https://artifacts.apis.io/assembly-payments/well-known/assembly-payments-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/assembly-payments-well-known.yml
- group: other
  href: https://artifacts.apis.io/assembly-payments/hosts/assembly-payments-hosts.yml
  title: ''
  type: Hosts
  url: hosts/assembly-payments-hosts.yml
- group: build
  href: https://artifacts.apis.io/assembly-payments/integrations/assembly-payments-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/assembly-payments-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/assembly-payments/vendors/assembly-payments-vendors.yml
  title: ''
  type: Vendors
  url: vendors/assembly-payments-vendors.yml
- group: build
  href: https://artifacts.apis.io/assembly-payments/packages/assembly-payments-packages.yml
  title: ''
  type: SDKs
  url: packages/assembly-payments-packages.yml
- group: build
  href: https://artifacts.apis.io/assembly-payments/packages/assembly-payments-packages.yml
  title: ''
  type: Packages
  url: packages/assembly-payments-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.hellozai.com/docs/onboarding-a-pay-in-user
- group: auth
  href: https://artifacts.apis.io/assembly-payments/authentication/assembly-payments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/assembly-payments-authentication.yml
- group: auth
  href: https://artifacts.apis.io/assembly-payments/security/assembly-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assembly-payments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://assemblypay.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hellozai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hellozai.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.hellozai.com/reference
- group: company
  title: ''
  type: Blog
  url: https://www.hellozai.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hellozai.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.hellozai.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.hellozai.com/contact-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hellozai.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hellozai.com/company/policies/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hellozai.com/company/policies/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.hellozai.com/company/leadership-team
- group: company
  title: ''
  type: Newsroom
  url: https://www.hellozai.com/news
- group: company
  title: ''
  type: About
  url: https://www.hellozai.com/about-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AssemblyPayments
- group: commercial
  href: https://artifacts.apis.io/assembly-payments/terms/assembly-payments-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/assembly-payments-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/assembly-payments/data-license/assembly-payments-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/assembly-payments-data-license.yml
created: '2026-10-22'
description: Assembly Payments was an Australian payments platform founded to give marketplaces, platforms and businesses embedded payment processing, digital wallets, escrow-style payment workflows and real-time payouts through an API. According to the company's own About page, Assembly Payments became the first non-bank to launch real-time payments in Australia and later merged with CurrencyFair to become Zai; assemblypay.com now redirects to hellozai.com, and the developer portal at developer.hellozai.com (still introduced as 'The Assembly Payments Developer Portal') documents the Zai payments API for payment processing, wallets, PayTo, payouts and workflow automation.
finops:
- has_sources: true
  method: derived
  name: Assembly Payments Finops
  primary_unit: ''
  service_category: ''
  slug: assembly-payments-finops
  template: true
image: https://www.hellozai.com/hubfs/zai01/assets/Featured%20images/Homepage-featured-image.png
json_schemas:
- name: AgreementDetailsResponse
  property_count: 9
  slug: assembly-payments-agreement-details-response
- name: AmendAgreementDetailsRequest
  property_count: 4
  slug: assembly-payments-amend-agreement-details-request
- name: bank_account_requestBody_au
  property_count: 10
  slug: assembly-payments-bank-account-request-body-au
- name: callbacks
  property_count: 2
  slug: assembly-payments-callbacks
- name: charge_requestBody
  property_count: 14
  slug: assembly-payments-charge-request-body
- name: deregister_pay_id
  property_count: 3
  slug: assembly-payments-deregister-pay-id
- name: InitiatePaymentRequest
  property_count: 3
  slug: assembly-payments-initiate-payment-request
- name: InitiatePaymentResponse
  property_count: 7
  slug: assembly-payments-initiate-payment-response
- name: InitiatePaymentStatusResponse
  property_count: 13
  slug: assembly-payments-initiate-payment-status-response
- name: item_requestBody
  property_count: 13
  slug: assembly-payments-item-request-body
- name: Job
  property_count: 7
  slug: assembly-payments-job
- name: Jobs
  property_count: 2
  slug: assembly-payments-jobs
- name: make_payment_requestBody
  property_count: 5
  slug: assembly-payments-make-payment-request-body
- name: npp_last_domestic_leg_disbursement
  property_count: 22
  slug: assembly-payments-npp-last-domestic-leg-disbursement
- name: npp_last_domestic_leg_requestBody
  property_count: 6
  slug: assembly-payments-npp-last-domestic-leg-request-body
- name: pay_id_request
  property_count: 3
  slug: assembly-payments-pay-id-request
- name: pay_id
  property_count: 8
  slug: assembly-payments-pay-id
- name: paymentData
  property_count: 12
  slug: assembly-payments-payment-data
- name: single_item
  property_count: 1
  slug: assembly-payments-single-item
- name: status
  property_count: 4
  slug: assembly-payments-status
- name: supplementaryData
  property_count: 11
  slug: assembly-payments-supplementary-data
- name: update_user_requestBody
  property_count: 20
  slug: assembly-payments-update-user-request-body
- name: update_va_status_resp
  property_count: 3
  slug: assembly-payments-update-va-status-resp
- name: UpdateWebhookRequestBody
  property_count: 3
  slug: assembly-payments-update-webhook-request-body
- name: user_requestBody
  property_count: 22
  slug: assembly-payments-user-request-body
- name: ValidateAgreementRequest
  property_count: 4
  slug: assembly-payments-validate-agreement-request
- name: virtual_account
  property_count: 14
  slug: assembly-payments-virtual-account
- name: virtual_accounts_list
  property_count: 2
  slug: assembly-payments-virtual-accounts-list
- name: WebhookRequestBody
  property_count: 3
  slug: assembly-payments-webhook-request-body
- name: Webhook
  property_count: 9
  slug: assembly-payments-webhook
- name: Webhooks
  property_count: 2
  slug: assembly-payments-webhooks
jsonld:
- class_count: 120
  name: Assembly Payments Context
  property_count: 282
  slug: assembly-payments-context
layout: provider
modified: '2026-10-22'
name: Assembly Payments
nav: Providers
network: true
overview: 'Assembly Payments publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Webhooks API, Addresses API, Authentication API, and 28 more. Tagged areas include Company, Payments, Fintech, Marketplace, and Digital Wallet.


  The Assembly Payments catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Assembly Payments'' developer surface includes sandbox, getting-started guide, authentication, documentation, API reference, engineering blog, pricing, and 39 more developer resources.'
plans:
- name: Assembly Payments Plans Pricing
  plan_count: 2
  slug: assembly-payments-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: Assembly Payments Rate Limits
  slug: assembly-payments-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Assembly Payments API Rules
  rule_count: 65
  severity_counts:
    error: 42
    hint: 0
    info: 6
    warn: 17
  slug: assembly-payments-rules
scopes:
- name: Assembly Payments Scopes
  scope_count: 0
  slug: assembly-payments-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 64.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.96
      facet: regulatory
      mean: 19.5
      score: 39.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.73
  coverage:
    artifact_dirs: 42
    catalog_earned: 81.8
    catalog_earned_first_party: 16.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 78.3
    developer_ergonomics: 62.2
    discoverability: 92.9
    operational_transparency: 54.8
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
  previous_composite: 64.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 31
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 39.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/assembly-payments/assembly-payments-2026-11-03T121217.png
security:
- kind: authentication
  name: Assembly Payments Authentication
  slug: assembly-payments-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Assembly Payments Domain Security
  slug: assembly-payments-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 5
skills:
- name: assembly-payments-marketplace-payment
  slug: assembly-payments-marketplace-payment
  url: https://artifacts.apis.io/assembly-payments/skills/assembly-payments-marketplace-payment.md
- name: assembly-payments-payto-agreement
  slug: assembly-payments-payto-agreement
  url: https://artifacts.apis.io/assembly-payments/skills/assembly-payments-payto-agreement.md
- name: assembly-payments-refund-or-cancel
  slug: assembly-payments-refund-or-cancel
  url: https://artifacts.apis.io/assembly-payments/skills/assembly-payments-refund-or-cancel.md
- name: assembly-payments-wallet-payout
  slug: assembly-payments-wallet-payout
  url: https://artifacts.apis.io/assembly-payments/skills/assembly-payments-wallet-payout.md
- name: assembly-payments-webhook-setup
  slug: assembly-payments-webhook-setup
  url: https://artifacts.apis.io/assembly-payments/skills/assembly-payments-webhook-setup.md
slug: assembly-payments
tags:
- Company
- Payments
- Fintech
- Marketplace
- Digital Wallet
- Payouts
- Australia
- PayTo
website: https://assemblypay.com/
---
