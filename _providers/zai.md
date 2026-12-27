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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 0
  name: Zai Agentic Access
  operation_count: 127
  slug: zai-agentic-access
  summary_line: 127 operations · 52 acting
api_count: 4
apis:
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Addresses API from Zai — 1 operation(s) for addresses.
  name: Zai Addresses API
  phrasing_intents:
  - id: showAddress
    intent: Get an address
    question: How do I look up a saved address by its ID?
  phrasing_ops: 1
  slug: zai-addresses-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Authentication API from Zai — 1 operation(s) for authentication.
  name: Zai Authentication API
  phrasing_intents:
  - id: token
    intent: Get a bearer token for the API
    question: How do I get a bearer token to call the Assembly Payments API?
  phrasing_ops: 1
  slug: zai-authentication-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Bank Accounts API from Zai — 6 operation(s) for bank accounts.
  name: Zai Bank Accounts API
  phrasing_intents:
  - id: showBankAccount
    intent: Get a bank account's details
    question: What are the details of a bank account?
  - id: redactBankAccount
    intent: Redact a bank account
    question: Can I stop a bank account from being used for disbursements?
  - id: sendPennyAmount
    intent: Send penny transactions for verification
    question: How do I verify a bank account with two penny transactions?
  - id: createBankAccount
    intent: Create a bank account
    question: How do I add a bank account for disbursements?
  - id: verifyPennyAmount
    intent: Verify a bank account's pennies
    question: How do I confirm a bank account was verified by pennies?
  - id: showBankAccountUser
    intent: Get the user behind a bank account
    question: Which user owns a bank account?
  - id: validateRoutingNumber
    intent: Validate a US routing number
    question: Is this routing number valid for a US bank account?
  phrasing_ops: 7
  slug: zai-bank-accounts-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Batch Transactions API from Zai — 2 operation(s) for batch transactions.
  name: Zai Batch Transactions API
  phrasing_intents:
  - id: listBatchTransactions
    intent: List batch transactions
    question: Which batch transactions were paid out to a particular bank account?
  - id: showBatchTransaction
    intent: Get a batch transaction
    question: How do I look up one batch transaction by its ID?
  phrasing_ops: 2
  slug: zai-batch-transactions-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The BPay Accounts API from Zai — 3 operation(s) for bpay accounts.
  name: Zai BPay Accounts API
  phrasing_intents:
  - id: showBPayAccount
    intent: Get a BPay account
    question: What are the details of a BPay account?
  - id: createBPayAccount
    intent: Create a BPay account
    question: How do I add a BPay account as a disbursement destination?
  - id: showBPayAccountUser
    intent: Get the user behind a BPay account
    question: Which user owns a given BPay account?
  phrasing_ops: 3
  slug: zai-bpay-accounts-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Callbacks API from Zai — 4 operation(s) for callbacks.
  name: Zai Callbacks API
  phrasing_intents:
  - id: showCallback
    intent: Get a callback
    question: What URL and object type does a callback use?
  - id: deleteCallback
    intent: Delete a callback
    question: How do I stop a callback from notifying?
  - id: updateCallback
    intent: Update a callback
    question: Can I change the URL a callback notifies?
  - id: listCallbackResponse
    intent: List responses to a callback
    question: What has a callback returned so far?
  - id: showCallbackResponse
    intent: Get one callback response
    question: What did a specific callback response contain?
  - id: listCallbacks
    intent: List all callbacks
    question: Which callbacks have I created?
  - id: createCallback
    intent: Create a callback
    question: How do I get notified when a payment or transfer changes?
  phrasing_ops: 7
  slug: zai-callbacks-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Card Accounts API from Zai — 4 operation(s) for card accounts.
  name: Zai Card Accounts API
  phrasing_intents:
  - id: createCardAccount
    intent: Add a card account for a user
    question: How do I store a customer's card so I can charge it later?
  - id: showCardAccountUser
    intent: Find the user behind a card account
    question: Which user owns a given card account?
  - id: verifyCard
    intent: Verify a card account
    question: How do I confirm a card is valid before charging it?
  - id: showCardAccount
    intent: Show a card account's details
    question: What are the details of a stored card account?
  - id: redactCardAccount
    intent: Redact a card account
    question: How do I stop a stored card from being charged?
  phrasing_ops: 5
  slug: zai-card-accounts-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Charges API from Zai — 4 operation(s) for charges.
  name: Zai Charges API
  phrasing_intents:
  - id: listCharges
    intent: List charges
    question: Which charges have been processed on my platform?
  - id: createCharge
    intent: Charge a card or bank account
    question: How do I charge a customer's card or bank account?
  - id: showCharge
    intent: Get a charge's details
    question: What are the full details of a charge?
  - id: showChargeStatus
    intent: Check a charge's status
    question: Has a charge been captured or refunded yet?
  - id: showChargeBuyer
    intent: Get the buyer of a charge
    question: Who is the buyer behind a charge?
  phrasing_ops: 5
  slug: zai-charges-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Companies API from Zai — 2 operation(s) for companies.
  name: Zai Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List payout companies
    question: Which companies have I onboarded as payout users?
  - id: createCompany
    intent: Onboard a new payout company
    question: How do I onboard a new company as a payout user?
  - id: showCompany
    intent: Get a company's details
    question: What are the details of a specific company?
  - id: updateCompany
    intent: Update a company's details
    question: Can I change a company's address or phone number?
  phrasing_ops: 4
  slug: zai-companies-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Direct Debit Authorities API from Zai — 2 operation(s) for direct debit authorities.
  name: Zai Direct Debit Authorities API
  phrasing_intents:
  - id: listDirectDebitAuthorities
    intent: List direct debit authorities
    question: Which direct debit authorities exist for a bank account?
  - id: createDirectDebitAuthority
    intent: Create a direct debit authority
    question: How do I let a user pay by direct debit from their bank account?
  - id: showDirectDebitAuthority
    intent: Show a direct debit authority
    question: What are the details of a specific direct debit authority?
  phrasing_ops: 3
  slug: zai-direct-debit-authorities-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Disbursements API from Zai — 7 operation(s) for disbursements.
  name: Zai Disbursements API
  phrasing_intents:
  - id: listDisbursement
    intent: List disbursements
    question: Which disbursements have been sent out?
  - id: showDisbursement
    intent: Get a disbursement
    question: What is the status of a disbursement?
  - id: showDisbursementTransactions
    intent: List transactions for a disbursement
    question: Which transactions made up a disbursement?
  - id: showDisbursementWalletAccounts
    intent: List wallet accounts on a disbursement
    question: Which wallet accounts received a disbursement?
  - id: showDisbursementBankAccounts
    intent: List bank accounts on a disbursement
    question: Which bank accounts received a disbursement?
  - id: showDisbursementUsers
    intent: List users on a disbursement
    question: Which users are involved in a disbursement?
  - id: showDisbursementItems
    intent: List items on a disbursement
    question: What items make up a disbursement?
  phrasing_ops: 7
  slug: zai-disbursements-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Fees API from Zai — 2 operation(s) for fees.
  name: Zai Fees API
  phrasing_intents:
  - id: listFees
    intent: List fees
    question: What fees have been set up for my marketplace?
  - id: createFee
    intent: Create a fee
    question: How do I charge a percentage fee on top of an item?
  - id: showFee
    intent: Calculate a fee on an item
    question: How much would a buyer pay in fees on an item?
  phrasing_ops: 3
  slug: zai-fees-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Item Actions API from Zai — 8 operation(s) for item actions.
  name: Zai Item Actions API
  phrasing_intents:
  - id: makePayment
    intent: Pay for an item with a bank or card account
    question: How do I pay for an item with a bank account or card?
  - id: makePaymentAsync
    intent: Start a card payment with 3D Secure 2.0
    question: How do I start a card payment that supports 3D Secure 2.0?
  - id: cancelItem
    intent: Cancel an item
    question: Can I cancel an item that hasn't been actioned yet?
  - id: refund
    intent: Refund an item's funds
    question: How do I refund an item's funds?
  - id: authorizePayment
    intent: Pre-authorize a payment for an item
    question: How do I hold funds on a card for an item before it ships?
  - id: capturePayment
    intent: Capture an authorized card payment
    question: How do I capture the funds from an authorized item payment?
  - id: voidPayment
    intent: Void an authorized card payment
    question: Can I void a card payment that hasn't been captured yet?
  - id: releasePayment
    intent: Release escrow funds (legacy)
    question: Is the escrow release payment still supported for new customers?
  phrasing_ops: 8
  slug: zai-item-actions-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Items API from Zai — 9 operation(s) for items.
  name: Zai Items API
  phrasing_intents:
  - id: listItems
    intent: Search marketplace items
    question: How do I find a marketplace item by its description?
  - id: createItem
    intent: Create a marketplace item
    question: How do I list a product for sale between two users?
  - id: showItem
    intent: Get a marketplace item
    question: What are the details of a specific marketplace item?
  - id: deleteItem
    intent: Delete a marketplace item
    question: Can I remove a marketplace item I no longer sell?
  - id: updateItem
    intent: Update a pending marketplace item
    question: Can I change the price of an item before it's paid?
  - id: showItemSeller
    intent: Get the seller of an item
    question: Who is the seller on a marketplace item?
  - id: showItemBuyer
    intent: Get the buyer of an item
    question: Who bought a marketplace item?
  - id: showItemFees
    intent: List fees on an item
    question: What fees are charged on a marketplace item?
  phrasing_ops: 12
  slug: zai-items-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Marketplaces API from Zai — 1 operation(s) for marketplaces.
  name: Zai Marketplaces API
  phrasing_intents:
  - id: showMarketplace
    intent: Get my platform's details
    question: What configuration does my platform have?
  phrasing_ops: 1
  slug: zai-marketplaces-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The PayIDs API from Zai — 3 operation(s) for payids.
  name: Zai PayIDs API
  phrasing_intents:
  - id: registerPayID
    intent: Register a PayID for a virtual account
    question: How do I give a customer a PayID so they can pay into their virtual account?
  - id: updatePayIdStatus
    intent: Update a PayID's status
    question: Can I deactivate a PayID that is no longer in use?
  - id: getPayID
    intent: Retrieve a PayID
    question: How do I look up a PayID record by its id?
  phrasing_ops: 3
  slug: zai-payids-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: Agreement Management APIs
  name: Zai PayTo Agreements API
  phrasing_intents:
  - id: createAgreement
    intent: Create a PayTo agreement
    question: How do I create a PayTo agreement once the user has confirmed the details?
  - id: validateAgreement
    intent: Validate a PayTo agreement before creation
    question: Can I check that the debtor and creditor can reach each other before creating a PayTo agreement?
  - id: amendAgreementStatus
    intent: Suspend, cancel or resume a PayTo agreement
    question: How do I suspend a PayTo agreement?
  - id: recallAgreementAction
    intent: Recall a pending PayTo agreement
    question: How do I cancel a PayTo agreement authorisation request before the debtor approves it?
  - id: amendAgreementDetails
    intent: Amend a PayTo agreement
    question: How do I change the payment terms of an existing PayTo agreement?
  - id: getAgreementDetails
    intent: Get a PayTo agreement
    question: What are the current terms of a PayTo agreement?
  - id: getAgreementsByUser
    intent: List a user's PayTo agreements
    question: Which PayTo agreements does a user have?
  phrasing_ops: 7
  slug: zai-payto-agreements-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: Payment Initiation APIs
  name: Zai PayTo Payments API
  phrasing_intents:
  - id: initiatePaymentRequest
    intent: Collect funds from a payee
    question: How do I collect a payee's bank funds through PayTo?
  - id: getInitiatePaymentStatus
    intent: Check a payment initiation request
    question: Has the payment initiation request been cleared yet?
  - id: getInitiatePaymentStatusList
    intent: List payment requests for an agreement
    question: Which payments have been initiated under an agreement in a date range?
  phrasing_ops: 3
  slug: zai-payto-payments-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Requests API from Zai — 2 operation(s) for requests.
  name: Zai Requests API
  phrasing_intents:
  - id: getRequestByRequestIdStatus
    intent: Check the status of an asynchronous request
    question: Has my payment request finished processing yet?
  - id: getRequestByRequestIdCallbacks
    intent: Get callback details for an asynchronous request
    question: Which callbacks ran for my asynchronous request?
  phrasing_ops: 2
  slug: zai-requests-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Sub-wallets API from Zai — 9 operation(s) for sub-wallets.
  name: Zai Sub Wallets API
  phrasing_intents:
  - id: listSubWallets
    intent: List a user's sub-wallets
    question: Which sub-wallets belong to a user's wallet account?
  - id: createSubWallet
    intent: Create a sub-wallet
    question: How do I create a sub-wallet for a user's account?
  - id: showSubWallet
    intent: Get a sub-wallet's details
    question: What are the details of one sub-wallet?
  - id: deleteSubWallet
    intent: Redact a sub-wallet
    question: Can I delete a sub-wallet that still has a balance?
  - id: updateSubWallet
    intent: Rename or reactivate a sub-wallet
    question: Can I rename an existing sub-wallet?
  - id: transferSubWallet
    intent: Transfer funds between sub-wallets
    question: How do I move money from one sub-wallet to another?
  - id: showSubWalletTransactions
    intent: List a sub-wallet's transactions
    question: What transactions have happened in a sub-wallet?
  - id: billPaymentSubWallet
    intent: Pay a bill from a sub-wallet
    question: How do I pay a BPAY bill out of a sub-wallet?
  phrasing_ops: 11
  slug: zai-sub-wallets-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Token Auth API from Zai — 1 operation(s) for token auth.
  name: Zai Token Auth API
  phrasing_intents:
  - id: generateToken
    intent: Generate a token for a bank or card account
    question: How do I get a token for a buyer's bank account to send card details?
  phrasing_ops: 1
  slug: zai-token-auth-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Tools API from Zai — 1 operation(s) for tools.
  name: Zai Tools API
  phrasing_intents:
  - id: healthCheck
    intent: Check the service health
    question: Is the Assembly service up right now?
  phrasing_ops: 1
  slug: zai-tools-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Transactions API from Zai — 7 operation(s) for transactions.
  name: Zai Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List transactions
    question: How do I see all the payments and refunds that went through my platform?
  - id: showTransactionBankAccount
    intent: Show the bank account behind a transaction
    question: Which bank account received a particular transaction?
  - id: showTransaction
    intent: Get a transaction's details
    question: What are the full details of one transaction?
  - id: showTransactionCardAccount
    intent: Show the card account behind a transaction
    question: Which card account was used for a particular transaction?
  - id: showTransactionFees
    intent: Show the fees on a transaction
    question: How much did fees cost on a given transaction?
  - id: showTransactionWalletAccount
    intent: Show the wallet account behind a transaction
    question: Which wallet account received a particular transaction?
  - id: showTransactionUser
    intent: Show the user behind a transaction
    question: Who is the user behind a particular transaction?
  phrasing_ops: 7
  slug: zai-transactions-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Users API from Zai — 9 operation(s) for users.
  name: Zai Users API
  phrasing_intents:
  - id: listUserBPayAccounts
    intent: List a user's BPay accounts
    question: Which BPay accounts is a user linked to?
  - id: showUserCardAccount
    intent: Show a user's card account
    question: What card account does a user have?
  - id: showUser
    intent: Show a user's profile
    question: What details are stored for a user?
  - id: updateUser
    intent: Update a user's profile
    question: How do I change a user's name or email?
  - id: verifyUser
    intent: Verify a user (pre-live only)
    question: How do I mark a user as identity verified before live?
  - id: showUserBankAccount
    intent: Show a user's bank account
    question: What bank account does a user have?
  - id: setUserDisbursementAccount
    intent: Set a user's disbursement bank account
    question: How do I set which bank account a user gets paid into?
  - id: listUsers
    intent: Search users by text
    question: How do I find users whose name or email matches a search term?
  phrasing_ops: 11
  slug: zai-users-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Virtual Accounts API from Zai — 5 operation(s) for virtual accounts.
  name: Zai Virtual Accounts API
  phrasing_intents:
  - id: createVirtualAccount
    intent: Create a virtual account on a wallet
    question: How do I create a virtual account for a wallet account?
  - id: listVirtualAccountByWalletAccount
    intent: List virtual accounts on a wallet
    question: Which virtual accounts belong to a wallet account?
  - id: showVirtualAccount
    intent: Get a virtual account
    question: What are the details of one virtual account?
  - id: updateVirtualAccountAKAName
    intent: Replace a virtual account's AKA names
    question: How do I change the AKA names on a virtual account?
  - id: updateVirtualAccountAccountName
    intent: Rename a virtual account
    question: Can I change the account name of a virtual account?
  - id: updateVirtualAccount
    intent: Activate or deactivate a virtual account
    question: How do I activate a virtual account?
  phrasing_ops: 6
  slug: zai-virtual-accounts-api
- baseURL: https://secure.api.promisepay.com
  baseurl_source: declared
  description: The Wallet Accounts API from Zai — 6 operation(s) for wallet accounts.
  name: Zai Wallet Accounts API
  phrasing_intents:
  - id: billPayment
    intent: Pay a bill from a wallet account
    question: How do I pay a bill by withdrawing funds from a wallet account?
  - id: showWalletAccountUser
    intent: Show the user behind a wallet account
    question: Which user is a wallet account linked to?
  - id: withdrawFunds
    intent: Withdraw funds from a wallet account
    question: How do I withdraw money from a wallet account to a disbursement account?
  - id: showWalletAccount
    intent: Show a wallet account's details
    question: What are the details of a particular wallet account?
  - id: showWalletAccountNPPDetails
    intent: Show a wallet account's NPP details
    question: What is the New Payments Platform (NPP) account number of a wallet account?
  - id: showWalletAccountNBPAYDetails
    intent: Show a wallet account's BPAY details
    question: What is the BPAY account number of a wallet account?
  phrasing_ops: 6
  slug: zai-wallet-accounts-api
artifact_total: 47
asyncapis:
- description: ''
  name: Zai Webhooks
  slug: zai-webhooks
collections:
- collection_type: postman
  name: Assembly API
  slug: postman-zai-assembly-api
- collection_type: postman
  name: Asynchronous API
  slug: postman-zai-async-api
- collection_type: postman
  name: PayTo
  slug: postman-zai-payto
- collection_type: postman
  name: Virtual Accounts and PayIDs
  slug: postman-zai-virtual-accounts-payid
- collection_type: open
  name: Assembly API
  slug: open-zai-assembly-api
- collection_type: open
  name: Asynchronous API
  slug: open-zai-async-api
- collection_type: open
  name: PayTo
  slug: open-zai-payto
- collection_type: open
  name: Virtual Accounts and PayIDs
  slug: open-zai-virtual-accounts-payid
common:
- group: company
  title: ''
  type: Blog
  url: https://www.hellozai.com/blog/tag/company-news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.hellozai.com/blog/rss.xml
- group: operate
  href: https://artifacts.apis.io/zai/rate-limits/zai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zai/plans/zai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/zai/capabilities/zai-capability-edges.yml
  title: Zai Business Capability Map
  type: CapabilityMap
  url: capabilities/zai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/zai/overlays/zai-assembly-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zai-assembly-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zai/overlays/zai-virtual-accounts-payid-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zai-virtual-accounts-payid-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zai/overlays/zai-payto-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zai-payto-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zai/overlays/zai-async-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zai-async-api-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/zai/overview
- group: agent
  href: https://artifacts.apis.io/zai/agentic-access/zai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zai/security/zai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zai/scopes/zai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/zai/authentication/zai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.hellozai.com/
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
  url: https://developer.hellozai.com/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.hellozai.com/docs/developer-checklist
- group: auth
  title: ''
  type: Authentication
  url: https://developer.hellozai.com/reference/token
- group: design
  title: ''
  type: Webhooks
  url: https://developer.hellozai.com/docs/webhooks
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hellozai.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hellozai.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.hellozai.com/
- group: operate
  title: ''
  type: Support
  url: https://support.hellozai.com/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.hellozai.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hellozai.com/company/policies/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hellozai.com/company/policies/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.hellozai.com/company/compliance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hellozai/
- group: build
  href: https://artifacts.apis.io/zai/packages/zai-packages.yml
  title: ''
  type: Packages
  url: packages/zai-packages.yml
- group: build
  href: https://artifacts.apis.io/zai/packages/zai-packages.yml
  title: ''
  type: SDKs
  url: packages/zai-packages.yml
- group: agent
  href: https://artifacts.apis.io/zai/well-known/zai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/zai/mcp/zai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zai-mcp.yml
- group: build
  href: https://artifacts.apis.io/zai/mcp/zai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/zai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/zai/llms/zai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zai-llms.txt
- group: design
  href: https://artifacts.apis.io/zai/conformance/zai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zai-conformance.yml
- group: design
  href: https://artifacts.apis.io/zai/errors/zai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/zai/lifecycle/zai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zai/conventions/zai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zai-conventions.yml
- group: design
  href: https://artifacts.apis.io/zai/asyncapi/zai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zai-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/zai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/zai/sandbox/zai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/zai/data-model/zai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zai-data-model.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AssemblyPayments
- group: commercial
  href: https://artifacts.apis.io/zai/terms/zai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zai/privacy/zai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zai/compliance/zai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zai-compliance.yml
created: '2026-07-24'
description: 'Zai (hellozai.com, formerly Assembly Payments / Assembly) is an Australian payments and Payments-as-a-Service provider headquartered in Melbourne. Zai gives platforms, marketplaces and vertical software companies a programmable way to onboard users, hold funds in managed wallet accounts, collect pay-ins (card, direct debit, BPAY, PayID), and disburse pay-outs across many parties in a single transaction flow. It is API-first: the Assembly API exposes wallet accounts, users, items, transactions, bank accounts, card accounts, fees, callbacks and batch disbursements, layered with Australia''s New Payments Platform rails through dedicated Virtual Accounts / PayID and PayTo APIs, plus an Asynchronous API for long-running operations. Authentication is OAuth2 client-credentials (bearer tokens on PayTo), with a Live and Pre-live (sandbox) environment, webhooks with signature verification, and a developer dashboard. Positioned as the embedded-payments and marketplace-money-movement layer
  for the Australian market and platforms operating there.'
finops:
- has_sources: true
  method: derived
  name: Zai Finops
  primary_unit: card transaction
  service_category: ''
  slug: zai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Zai
nav: Providers
network: true
overview: 'Zai publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Addresses API, Authentication API, Bank Accounts API, and 23 more. Tagged areas include Payments, Australia, Payment Gateway, Payment Processing, and Marketplace Payments.


  The Zai catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Zai''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, pricing, support, and 41 more developer resources.'
plans:
- name: Zai Plans Pricing
  plan_count: 3
  slug: zai-plans-pricing
- name: Zai Price Estimates
  plan_count: 0
  slug: zai-price-estimates
random_paper: 4
rate_limits:
- limit_count: 0
  name: Zai Rate Limits
  slug: zai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Zai API Rules
  rule_count: 67
  severity_counts:
    error: 43
    hint: 0
    info: 8
    warn: 16
  slug: zai-rules
scopes:
- name: Zai Scopes
  scope_count: 0
  slug: zai-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 62.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.23
      facet: regulatory
      mean: 19.5
      score: 41.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.43
  coverage:
    artifact_dirs: 40
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 64.5
    developer_ergonomics: 66.9
    discoverability: 78.6
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 62.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 96.2
      total: 26
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 41.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zai/zai-2026-08-17T083031.png
security:
- kind: authentication
  name: Zai Authentication
  slug: zai-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Zai Domain Security
  slug: zai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Create a PayTo agreement and collect a payment
  slug: zai-create-payto-agreement-and-collect
  url: https://artifacts.apis.io/zai/skills/zai-create-payto-agreement-and-collect.md
- name: Issue a Virtual Account and register a PayID
  slug: zai-issue-virtual-account-and-payid
  url: https://artifacts.apis.io/zai/skills/zai-issue-virtual-account-and-payid.md
- name: Onboard a user and collect a marketplace payment
  slug: zai-onboard-user-and-collect-payment
  url: https://artifacts.apis.io/zai/skills/zai-onboard-user-and-collect-payment.md
slug: zai
tags:
- Payments
- Australia
- Payment Gateway
- Payment Processing
- Marketplace Payments
- Payments-as-a-Service
- Real-Time Payments
- Account-to-Account
- Open Banking
- PayTo
- PayID
- New Payments Platform
- Direct Debit
- Digital Wallet
- Payouts
website: https://www.hellozai.com/
---
