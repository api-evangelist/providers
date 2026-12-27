---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 1
  name: blindpay-com Agentic Access
  operation_count: 105
  slug: blindpay-com-agentic-access
  summary_line: 105 operations · 55 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Available API from blindpay-com — 4 operation(s) for available.
  name: blindpay-com Available API
  phrasing_intents:
  - id: getV1AvailableBankDetails
    intent: Get the bank fields a payout rail needs
    question: What fields does a bank account need for a given payout rail?
  - id: getV1AvailableRails
    intent: List payout rails and their countries
    question: Which payout rails does BlindPay support, like ACH or SEPA?
  - id: getV1AvailableNaics
    intent: List NAICS industry codes
    question: What NAICS codes can I use for a business?
  - id: getV1AvailableSwiftBySwift
    intent: Look up a bank from its SWIFT code
    question: What bank does a SWIFT code belong to?
  phrasing_ops: 4
  slug: blindpay-com-available-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Bank Accounts API from blindpay-com — 3 operation(s) for bank accounts.
  name: blindpay-com Bank Accounts API
  phrasing_intents:
  - id: postV1InstancesByInstanceIdCustomersByCustomerIdBankAccountsPlaid
    intent: Create a Plaid link for a customer
    question: How do I send a customer to Plaid to connect their bank account?
  - id: postV1InstancesByInstanceIdCustomersByCustomerIdBankAccounts
    intent: Add a payout bank account for a customer
    question: How do I add a bank account so I can pay a customer?
  - id: getV1InstancesByInstanceIdCustomersByCustomerIdBankAccounts
    intent: List a customer's bank accounts
    question: Which bank accounts are connected to a customer?
  - id: getV1InstancesByInstanceIdCustomersByCustomerIdBankAccountsById
    intent: Retrieve one bank account
    question: What routing and account numbers are on a specific bank account?
  - id: deleteV1InstancesByInstanceIdCustomersByCustomerIdBankAccountsById
    intent: Remove a bank account
    question: How do I disconnect a bank account from a customer?
  phrasing_ops: 5
  slug: blindpay-com-bank-accounts-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The BlindPay API API from blindpay-com — 0 operation(s) for blindpay api.
  name: blindpay-com BlindPay API
  slug: blindpay-com-blindpay-api-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Blockchain Wallets API from blindpay-com — 3 operation(s) for blockchain wallets.
  name: blindpay-com Blockchain Wallets API
  phrasing_intents:
  - id: getV1InstancesByInstanceIdCustomersByCustomerIdBlockchainWalletsSignMessage
    intent: Get a blockchain wallet sign message
    question: How do I generate a message my wallet will sign to prove ownership?
  - id: postV1InstancesByInstanceIdCustomersByCustomerIdBlockchainWallets
    intent: Add a blockchain wallet for a customer
    question: How do I add a new wallet address for a customer?
  - id: getV1InstancesByInstanceIdCustomersByCustomerIdBlockchainWallets
    intent: List a customer's blockchain wallets
    question: Which blockchain wallets does a customer have on my instance?
  - id: getV1InstancesByInstanceIdCustomersByCustomerIdBlockchainWalletsById
    intent: Get one blockchain wallet
    question: What network and address does a specific wallet have?
  - id: deleteV1InstancesByInstanceIdCustomersByCustomerIdBlockchainWalletsById
    intent: Remove a blockchain wallet
    question: How do I remove a wallet address from a customer?
  - id: patchV1InstancesByInstanceIdCustomersByCustomerIdBlockchainWalletsById
    intent: Set whether a wallet is self-custody
    question: How do I mark a wallet as self-custody?
  phrasing_ops: 6
  slug: blindpay-com-blockchain-wallets-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Customers API from blindpay-com — 5 operation(s) for customers.
  name: blindpay-com Customers API
  phrasing_intents:
  - id: postV1InstancesByInstanceIdCustomersByCustomerIdLimitIncrease
    intent: Request a customer's transaction limit be raised
    question: How do I ask for a higher daily or monthly limit for a customer?
  - id: getV1InstancesByInstanceIdCustomersByCustomerIdLimitIncrease
    intent: Check a customer's limit increase request
    question: Has a customer's request to raise their transaction limit been approved?
  - id: postV1InstancesByInstanceIdCustomers
    intent: Create a customer and start KYC
    question: How do I onboard a new customer and start KYC?
  - id: getV1InstancesByInstanceIdCustomers
    intent: List customers on an instance
    question: Which customers are on my instance?
  - id: getV1InstancesByInstanceIdCustomersById
    intent: Retrieve a customer
    question: What are the details of one customer?
  - id: putV1InstancesByInstanceIdCustomersById
    intent: Update a customer's details
    question: Can I update a customer's email or address?
  - id: deleteV1InstancesByInstanceIdCustomersById
    intent: Delete a customer
    question: How do I remove a customer from my instance?
  - id: getV1InstancesByInstanceIdLimitsCustomersById
    intent: Get a customer's limits
    question: What are the current transaction limits for a customer?
  phrasing_ops: 10
  slug: blindpay-com-customers-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Fees API from blindpay-com — 1 operation(s) for fees.
  name: blindpay-com Fees API
  phrasing_intents:
  - id: getV1InstancesByInstanceIdBillingFees
    intent: List an instance's billing fees
    question: What fees has my instance been charged?
  phrasing_ops: 1
  slug: blindpay-com-fees-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Instances API from blindpay-com — 8 operation(s) for instances.
  name: blindpay-com Instances API
  phrasing_intents:
  - id: getV1InstancesByInstanceIdOnboardingBusinessDetails
    intent: Get a merchant's business details
    question: What business details are on file for my merchant?
  - id: getV1InstancesByInstanceIdOnboardingBusinessProfile
    intent: Get a merchant's business profile
    question: What is on the business profile of my merchant?
  - id: getV1InstancesByInstanceIdOnboardingOwnershipDocuments
    intent: Get a merchant's ownership documents
    question: What ownership documents are on file for my merchant?
  - id: getV1InstancesById
    intent: Get my instance and its onboarding status
    question: Is my instance onboarding complete?
  - id: putV1InstancesById
    intent: Update an instance's name and settings
    question: How do I rename my instance?
  - id: deleteV1InstancesById
    intent: Delete an instance
    question: How do I delete an instance?
  - id: getV1InstancesByIdMembers
    intent: List members of an instance
    question: Who are the members of my instance?
  - id: deleteV1InstancesByIdMembersByUserId
    intent: Remove a member from an instance
    question: How do I remove a user from my instance?
  phrasing_ops: 12
  slug: blindpay-com-instances-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Offramp Wallets API from blindpay-com — 2 operation(s) for offramp wallets.
  name: blindpay-com Offramp Wallets API
  phrasing_intents:
  - id: postV1InstancesByInstanceIdCustomersByCustomerIdBankAccountsByBankAccountIdOfframpWallets
    intent: Create an offramp wallet on a bank account
    question: How do I set up a payout wallet on a customer's bank account?
  - id: getV1InstancesByInstanceIdCustomersByCustomerIdBankAccountsByBankAccountIdOfframpWallets
    intent: List offramp wallets for a bank account
    question: Which offramp wallets are set up on a customer's bank account?
  - id: getV1InstancesByInstanceIdCustomersByCustomerIdBankAccountsByBankAccountIdOfframpWalletsById
    intent: Get one offramp wallet
    question: What network and partner fee does a specific offramp wallet use?
  - id: putV1InstancesByInstanceIdCustomersByCustomerIdBankAccountsByBankAccountIdOfframpWalletsById
    intent: Update an offramp wallet
    question: Can I change the partner fee on an existing offramp wallet?
  phrasing_ops: 4
  slug: blindpay-com-offramp-wallets-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Partner Fees API from blindpay-com — 2 operation(s) for partner fees.
  name: blindpay-com Partner Fees API
  phrasing_intents:
  - id: postV1InstancesByInstanceIdPartnerFees
    intent: Add a partner fee
    question: How do I charge a partner a percentage fee on each payout?
  - id: getV1InstancesByInstanceIdPartnerFees
    intent: List partner fees for an instance
    question: Which partner fees are set up for my instance?
  - id: getV1InstancesByInstanceIdPartnerFeesById
    intent: Retrieve a partner fee
    question: What are the details of one partner fee?
  - id: deleteV1InstancesByInstanceIdPartnerFeesById
    intent: Remove a partner fee
    question: How do I stop charging a partner a fee?
  phrasing_ops: 4
  slug: blindpay-com-partner-fees-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Payables API from blindpay-com — 2 operation(s) for payables.
  name: blindpay-com Payables API
  phrasing_intents:
  - id: postV1InstancesByInstanceIdPayables
    intent: Create a payable
    question: How do I create a payable for a customer?
  - id: getV1InstancesByInstanceIdPayables
    intent: List payables
    question: Which payables are owed by a customer?
  - id: getV1InstancesByInstanceIdPayablesById
    intent: Retrieve a payable
    question: What are the details of a payable?
  - id: deleteV1InstancesByInstanceIdPayablesById
    intent: Delete a payable
    question: How do I delete a payable?
  phrasing_ops: 4
  slug: blindpay-com-payables-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Payin Quotes API from blindpay-com — 2 operation(s) for payin quotes.
  name: blindpay-com Payin Quotes API
  phrasing_intents:
  - id: postV1InstancesByInstanceIdPayinQuotes
    intent: Price a payin into a wallet
    question: How do I price a local bank transfer into a stablecoin wallet?
  - id: postV1InstancesByInstanceIdPayinQuotesFx
    intent: Get a forex rate for a pay-in quote
    question: What exchange rate will a pay-in quote use?
  phrasing_ops: 2
  slug: blindpay-com-payin-quotes-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Payins API from blindpay-com — 6 operation(s) for payins.
  name: blindpay-com Payins API
  phrasing_intents:
  - id: getV1InstancesByInstanceIdPayinsById
    intent: Get a payin by ID
    question: How do I look up one payin by its ID?
  - id: getV1EPayinsById
    intent: Get a payin track
    question: How do I retrieve a payin track?
  - id: getV1InstancesByInstanceIdPayins
    intent: List payins
    question: Which payins have been received on an instance?
  - id: postV1InstancesByInstanceIdPayinsEvm
    intent: Create a payin from a quote
    question: How do I turn a payin quote into a payin?
  - id: postV1InstancesByInstanceIdPayinsByPayinIdCardPayment
    intent: Pay a payin with a card
    question: How do I pay a payin with a card?
  - id: postV1EPayinsByPayinIdCardPayment
    intent: Pay a payin with a card (hosted checkout)
    question: Can I pay a payin with a card through hosted checkout?
  phrasing_ops: 6
  slug: blindpay-com-payins-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Payouts API from blindpay-com — 8 operation(s) for payouts.
  name: blindpay-com Payouts API
  phrasing_intents:
  - id: getV1InstancesByInstanceIdPayoutsById
    intent: Get a payout by ID
    question: How do I look up one payout by its ID?
  - id: getV1EPayoutsById
    intent: Get a payout track
    question: What does the payout track for a payout look like?
  - id: getV1InstancesByInstanceIdPayouts
    intent: List payouts
    question: Which payouts have been sent from an instance?
  - id: postV1InstancesByInstanceIdPayoutsStellarAuthorize
    intent: Authorize a Stellar payout
    question: How do I authorize a payout using a Stellar quote?
  - id: postV1InstancesByInstanceIdPayoutsStellar
    intent: Send a Stellar payout
    question: How do I send a payout on the Stellar network?
  - id: postV1InstancesByInstanceIdPayoutsSolana
    intent: Send a payout on Solana
    question: How do I send a payout on the Solana network?
  - id: postV1InstancesByInstanceIdPayoutsEvm
    intent: Send a payout on EVM chains
    question: How do I send a payout on an EVM chain like Ethereum?
  - id: postV1InstancesByInstanceIdPayoutsByIdDocuments
    intent: Submit a compliance document for a payout
    question: How do I submit an invoice for a payout waiting on documents?
  phrasing_ops: 8
  slug: blindpay-com-payouts-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Payouts Quotes API from blindpay-com — 2 operation(s) for payouts quotes.
  name: blindpay-com Payouts Quotes API
  phrasing_intents:
  - id: postV1InstancesByInstanceIdQuotes
    intent: Price a payout quote
    question: How much will a payout cost me in a given currency?
  - id: postV1InstancesByInstanceIdQuotesFx
    intent: Get a payout FX rate
    question: What is the exchange rate for a payout from one currency to another?
  phrasing_ops: 2
  slug: blindpay-com-payouts-quotes-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Solana API from blindpay-com — 2 operation(s) for solana.
  name: blindpay-com Solana API
  phrasing_intents:
  - id: postV1InstancesByInstanceIdMintUsdbSolana
    intent: Mint USDB on Solana
    question: How do I mint USDB tokens on Solana for a recipient address?
  - id: postV1InstancesByInstanceIdPrepareDelegateSolana
    intent: Prepare a Solana delegation
    question: How do I prepare a transaction to delegate SPL tokens on Solana?
  phrasing_ops: 2
  slug: blindpay-com-solana-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Stellar API from blindpay-com — 2 operation(s) for stellar.
  name: blindpay-com Stellar API
  phrasing_intents:
  - id: postV1InstancesByInstanceIdCreateAssetTrustline
    intent: Create a trustline for an asset
    question: How do I let a user trust a new token on my instance?
  - id: postV1InstancesByInstanceIdMintUsdbStellar
    intent: Mint USDB tokens on Stellar
    question: How do I mint USDB tokens for a user on Stellar?
  phrasing_ops: 2
  slug: blindpay-com-stellar-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Terms Of Service API from blindpay-com — 2 operation(s) for terms of service.
  name: blindpay-com Terms Of Service API
  phrasing_intents:
  - id: postV1EInstancesByInstanceIdTos
    intent: Start a Terms of Service acceptance flow
    question: How do I get a customer to accept the terms of service?
  - id: postV1InstancesByInstanceIdTosPassthrough
    intent: Record a passthrough TOS acceptance
    question: How do I record a TOS acceptance that my own page collected?
  phrasing_ops: 2
  slug: blindpay-com-terms-of-service-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Transfer Quotes API from blindpay-com — 1 operation(s) for transfer quotes.
  name: blindpay-com Transfer Quotes API
  phrasing_intents:
  - id: postV1InstancesByInstanceIdTransferQuotes
    intent: Quote a transfer from a wallet
    question: How do I get a quote to send money from a wallet to a customer?
  phrasing_ops: 1
  slug: blindpay-com-transfer-quotes-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Transfers API from blindpay-com — 3 operation(s) for transfers.
  name: blindpay-com Transfers API
  phrasing_intents:
  - id: getV1InstancesByInstanceIdTransfersById
    intent: Get a transfer between instances
    question: How do I see one transfer that moved funds between two instances?
  - id: getV1ETransfersById
    intent: Track a transfer
    question: How do I track a transfer by its ID?
  - id: getV1InstancesByInstanceIdTransfers
    intent: List transfers
    question: Which transfers have gone out on my instance?
  - id: postV1InstancesByInstanceIdTransfers
    intent: Create a transfer from a quote
    question: How do I create a transfer from a transfer quote?
  phrasing_ops: 4
  slug: blindpay-com-transfers-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Upload API from blindpay-com — 4 operation(s) for upload.
  name: blindpay-com Upload API
  phrasing_intents:
  - id: postV1Upload
    intent: Upload a file to a bucket
    question: How do I upload a scanned invoice to a bucket?
  - id: postV1UploadAnalyze
    intent: Analyze a document with a rule set
    question: How do I analyze a passport or ID document?
  - id: postV1UploadExtract
    intent: Extract fields from an invoice
    question: How do I read the amount, currency and due date off an invoice?
  - id: postV1Presign
    intent: Presign a file URL for an instance
    question: How do I get a presigned URL for a file I uploaded?
  phrasing_ops: 4
  slug: blindpay-com-upload-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Virtual Accounts API from blindpay-com — 4 operation(s) for virtual accounts.
  name: blindpay-com Virtual Accounts API
  phrasing_intents:
  - id: postV1InstancesByInstanceIdCustomersByCustomerIdVirtualAccounts
    intent: Create a virtual account
    question: How do I create a virtual account that auto-converts deposits into stablecoins?
  - id: getV1InstancesByInstanceIdCustomersByCustomerIdVirtualAccounts
    intent: List a customer's virtual accounts
    question: Which virtual accounts does a customer have?
  - id: getV1InstancesByInstanceIdCustomersByCustomerIdVirtualAccountsById
    intent: Retrieve a virtual account
    question: What are the details of one virtual account?
  - id: putV1InstancesByInstanceIdCustomersByCustomerIdVirtualAccountsById
    intent: Update a virtual account
    question: Can I change the wallet a virtual account sends to?
  - id: postV1InstancesByInstanceIdCustomersByCustomerIdVirtualAccountsByIdSimulateBrebDeposit
    intent: Simulate a COP deposit on a virtual account
    question: Can I test a Colombian peso deposit on a virtual account?
  - id: postV1InstancesByInstanceIdCustomersByCustomerIdVirtualAccountsByIdSimulateSpeiDeposit
    intent: Simulate an MXN deposit on a virtual account
    question: Can I test a Mexican peso deposit on a virtual account?
  phrasing_ops: 6
  slug: blindpay-com-virtual-accounts-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Wallets API from blindpay-com — 9 operation(s) for wallets.
  name: blindpay-com Wallets API
  phrasing_intents:
  - id: postV1InstancesByInstanceIdCustomersByCustomerIdWallets
    intent: Create a managed wallet
    question: How do I open a managed wallet for a customer?
  - id: getV1InstancesByInstanceIdCustomersByCustomerIdWallets
    intent: List a customer's managed wallets
    question: Which managed wallets does a customer have?
  - id: getV1InstancesByInstanceIdCustomersByCustomerIdWalletsById
    intent: Retrieve a managed wallet
    question: What are the details of one managed wallet?
  - id: deleteV1InstancesByInstanceIdCustomersByCustomerIdWalletsById
    intent: Remove a managed wallet
    question: How do I close a managed wallet?
  - id: getV1InstancesByInstanceIdCustomersByCustomerIdWalletsByIdBalance
    intent: Get a wallet's balance
    question: How many USDC, USDT and USDB tokens are in a customer's wallet?
  - id: getV1InstancesByInstanceIdCustomersByCustomerIdWalletsByIdDeposits
    intent: List a managed wallet's deposits
    question: Which deposits have come into a managed wallet?
  - id: postV1InstancesByInstanceIdCustomersByCustomerIdWalletsByIdYieldEnable
    intent: Turn on yield for a wallet
    question: How do I start earning yield on a managed wallet?
  - id: postV1InstancesByInstanceIdCustomersByCustomerIdWalletsByIdYieldDisable
    intent: Turn off wallet yield
    question: How do I stop a customer wallet from earning yield?
  phrasing_ops: 11
  slug: blindpay-com-wallets-api
- baseURL: https://api.blindpay.com
  baseurl_source: declared
  description: The Webhook Endpoints API from blindpay-com — 4 operation(s) for webhook endpoints.
  name: blindpay-com Webhook Endpoints API
  phrasing_intents:
  - id: postV1InstancesByInstanceIdWebhookEndpoints
    intent: Register a webhook endpoint
    question: How do I get payment events sent to an HTTPS URL of my own?
  - id: getV1InstancesByInstanceIdWebhookEndpoints
    intent: List webhook endpoints
    question: Which HTTPS endpoints are registered to receive my webhook events?
  - id: deleteV1InstancesByInstanceIdWebhookEndpointsById
    intent: Remove a webhook endpoint
    question: How do I stop a webhook endpoint from receiving events?
  - id: getV1InstancesByInstanceIdWebhookEndpointsByIdSecret
    intent: Get a webhook endpoint's signing secret
    question: Where do I find the signing secret for a webhook endpoint?
  - id: getV1InstancesByInstanceIdWebhookEndpointsPortalAccess
    intent: Get access to the webhook portal
    question: How do I open the webhook portal for an instance?
  phrasing_ops: 5
  slug: blindpay-com-webhook-endpoints-api
artifact_total: 96
asyncapis:
- description: ''
  name: Blindpay Com Webhooks
  slug: blindpay-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/blindpay-com/capabilities/blindpay-com-capability-edges.yml
  title: blindpay-com Business Capability Map
  type: CapabilityMap
  url: capabilities/blindpay-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/blindpay-com/agentic-access/blindpay-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blindpay-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/blindpay-com/plans/blindpay-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blindpay-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/blindpay-com/rules/blindpay-com-rules.yml
  title: ''
  type: Spectral
  url: rules/blindpay-com-rules.yml
- group: design
  href: https://artifacts.apis.io/blindpay-com/json-ld/blindpay-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blindpay-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/blindpay-com/vocabulary/blindpay-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blindpay-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/blindpay-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/blindpay-com/asyncapi/blindpay-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/blindpay-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/blindpay-com/data-model/blindpay-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blindpay-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/blindpay-com/cli/blindpay-com-cli.yml
  title: ''
  type: CLI
  url: cli/blindpay-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/blindpay-com/changelog/blindpay-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/blindpay-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/blindpay-com/conventions/blindpay-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/blindpay-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/blindpay-com/conventions/blindpay-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blindpay-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://blindpay.com/security
- group: auth
  href: https://artifacts.apis.io/blindpay-com/authentication/blindpay-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blindpay-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/blindpay-com/errors/blindpay-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blindpay-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blindpay-com/conformance/blindpay-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blindpay-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blindpay-com/llms/blindpay-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blindpay-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/blindpay-com/well-known/blindpay-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blindpay-com-security.txt
- group: agent
  href: https://artifacts.apis.io/blindpay-com/well-known/blindpay-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blindpay-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/blindpay-com/hosts/blindpay-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blindpay-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/blindpay-com/vendors/blindpay-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blindpay-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/blindpay-com/packages/blindpay-com-packages.yml
  title: ''
  type: SDKs
  url: packages/blindpay-com-packages.yml
- group: build
  href: https://artifacts.apis.io/blindpay-com/packages/blindpay-com-packages.yml
  title: ''
  type: Packages
  url: packages/blindpay-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blindpay.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.blindpay.com/
- group: auth
  title: ''
  type: Security
  url: https://blindpay.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blindpay.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://blindpay.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://blindpay.com/docs/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://blindpay.com/prompts/integrate-customer-onboarding
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.blindpay.com;
- group: docs
  title: ''
  type: APIReference
  url: https://blindpay.com/docs/api/reference
- group: auth
  href: https://artifacts.apis.io/blindpay-com/security/blindpay-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/blindpay-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/blindpay-com/security/blindpay-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blindpay-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blindpay-com/security/blindpay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blindpay-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blindpay.com/
- group: commercial
  href: https://artifacts.apis.io/blindpay-com/terms/blindpay-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blindpay-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blindpay-com/privacy/blindpay-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blindpay-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blindpay-com/compliance/blindpay-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/blindpay-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/blindpay-com/eligibility/blindpay-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blindpay-com-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://blindpay.com/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://blindpay.com/openapi.json
  - status: 401
    url: https://api.blindpay.com/mcp
  - status: 401
    url: https://api.blindpay.com/v1/graphql
  - status: 200
    url: https://blindpay.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: BlindPay provides a stablecoin‑based global payments API that enables businesses to move money instantly across borders, create virtual accounts, and integrate compliance tools such as KYC/KYB. The platform offers REST endpoints for payins, payouts, customers, wallets, and offers SDKs in multiple languages. Founded in 2024 in Delaware, BlindPay is registered as an MSB with FinCEN and partners with licensed financial institutions to handle regulated transactions.
finops:
- has_sources: true
  method: derived
  name: blindpay-com Finops
  primary_unit: subscription
  service_category: ''
  slug: blindpay-com-finops
  template: false
image: https://blindpay.com/og/index.png
json_schemas:
- name: AcceptTosOut
  property_count: 4
  slug: blindpay-com-accept-tos-out
- name: AvailableBankDetails
  property_count: 0
  slug: blindpay-com-available-bank-details
- name: AvailableNaicsList
  property_count: 0
  slug: blindpay-com-available-naics-list
- name: AvailableRails
  property_count: 0
  slug: blindpay-com-available-rails
- name: BankAccountOut
  property_count: 84
  slug: blindpay-com-bank-account-out
- name: BlockchainWalletMessageOut
  property_count: 1
  slug: blindpay-com-blockchain-wallet-message-out
- name: BlockchainWalletOut
  property_count: 8
  slug: blindpay-com-blockchain-wallet-out
- name: CreateBankAccountIn
  property_count: 83
  slug: blindpay-com-create-bank-account-in
- name: CreateBlockchainWalletIn
  property_count: 6
  slug: blindpay-com-create-blockchain-wallet-in
- name: CreateCardPaymentIn
  property_count: 4
  slug: blindpay-com-create-card-payment-in
- name: CreateCardPaymentOut
  property_count: 3
  slug: blindpay-com-create-card-payment-out
- name: CreateCustomerIn
  property_count: 48
  slug: blindpay-com-create-customer-in
- name: CreatePassthroughTosIn
  property_count: 4
  slug: blindpay-com-create-passthrough-tos-in
- name: CreatePayinIn
  property_count: 1
  slug: blindpay-com-create-payin-in
- name: CreatePayinOut
  property_count: 16
  slug: blindpay-com-create-payin-out
- name: CreatePayinQuoteIn
  property_count: 11
  slug: blindpay-com-create-payin-quote-in
- name: CreatePayinQuoteOut
  property_count: 10
  slug: blindpay-com-create-payin-quote-out
- name: CreateTransferIn
  property_count: 1
  slug: blindpay-com-create-transfer-in
- name: CreateTransferOut
  property_count: 7
  slug: blindpay-com-create-transfer-out
- name: CreateTransferQuoteIn
  property_count: 11
  slug: blindpay-com-create-transfer-quote-in
- name: CreateTransferQuoteOut
  property_count: 10
  slug: blindpay-com-create-transfer-quote-out
- name: CreateVirtualAccountIn
  property_count: 7
  slug: blindpay-com-create-virtual-account-in
- name: CreateWalletIn
  property_count: 3
  slug: blindpay-com-create-wallet-in
- name: CustomerOut
  property_count: 64
  slug: blindpay-com-customer-out
- name: GetFeesOut
  property_count: 24
  slug: blindpay-com-get-fees-out
- name: InitiateTosIn
  property_count: 3
  slug: blindpay-com-initiate-tos-in
- name: InitiateTosOut
  property_count: 1
  slug: blindpay-com-initiate-tos-out
- name: InstanceRfi
  property_count: 8
  slug: blindpay-com-instance-rfi
- name: MigrateInstanceOwnershipIn
  property_count: 1
  slug: blindpay-com-migrate-instance-ownership-in
- name: OfframpWallet
  property_count: 11
  slug: blindpay-com-offramp-wallet
- name: PaginationMetadata
  property_count: 3
  slug: blindpay-com-pagination-metadata
- name: PayinOut
  property_count: 44
  slug: blindpay-com-payin-out
- name: PayoutOut
  property_count: 91
  slug: blindpay-com-payout-out
- name: PortalAccessOut
  property_count: 1
  slug: blindpay-com-portal-access-out
- name: PresignIn
  property_count: 1
  slug: blindpay-com-presign-in
- name: PresignOut
  property_count: 2
  slug: blindpay-com-presign-out
- name: QuoteIn
  property_count: 10
  slug: blindpay-com-quote-in
- name: QuoteOut
  property_count: 12
  slug: blindpay-com-quote-out
- name: RetrieveInstanceOut
  property_count: 4
  slug: blindpay-com-retrieve-instance-out
- name: SimulateBrebDepositIn
  property_count: 5
  slug: blindpay-com-simulate-breb-deposit-in
- name: SimulateSpeiDepositIn
  property_count: 5
  slug: blindpay-com-simulate-spei-deposit-in
- name: Success
  property_count: 1
  slug: blindpay-com-success
- name: SwiftCodeResponse
  property_count: 0
  slug: blindpay-com-swift-code-response
- name: TransferOut
  property_count: 29
  slug: blindpay-com-transfer-out
- name: UpdateBlockchainWalletIn
  property_count: 1
  slug: blindpay-com-update-blockchain-wallet-in
- name: UpdateCustomerIn
  property_count: 46
  slug: blindpay-com-update-customer-in
- name: UpdateInstanceIn
  property_count: 11
  slug: blindpay-com-update-instance-in
- name: UpdateInstanceMemberIn
  property_count: 1
  slug: blindpay-com-update-instance-member-in
- name: UpdateOfframpWalletIn
  property_count: 1
  slug: blindpay-com-update-offramp-wallet-in
- name: UpdateVirtualAccountIn
  property_count: 3
  slug: blindpay-com-update-virtual-account-in
- name: UploadAnalyzeIn
  property_count: 3
  slug: blindpay-com-upload-analyze-in
- name: UploadAnalyzeOut
  property_count: 2
  slug: blindpay-com-upload-analyze-out
- name: UploadExtractOut
  property_count: 7
  slug: blindpay-com-upload-extract-out
- name: UploadIn
  property_count: 2
  slug: blindpay-com-upload-in
- name: VirtualAccountOut
  property_count: 11
  slug: blindpay-com-virtual-account-out
- name: WalletBalanceOut
  property_count: 5
  slug: blindpay-com-wallet-balance-out
- name: WalletDepositsOut
  property_count: 2
  slug: blindpay-com-wallet-deposits-out
- name: WalletOut
  property_count: 7
  slug: blindpay-com-wallet-out
- name: WebhookEndpointIn
  property_count: 2
  slug: blindpay-com-webhook-endpoint-in
- name: WebhookEndpointOut
  property_count: 1
  slug: blindpay-com-webhook-endpoint-out
- name: WebhookEndpoint
  property_count: 7
  slug: blindpay-com-webhook-endpoint
- name: YieldOut
  property_count: 4
  slug: blindpay-com-yield-out
- name: YieldTransactionsOut
  property_count: 2
  slug: blindpay-com-yield-transactions-out
jsonld:
- class_count: 120
  name: Blindpay Com Context
  property_count: 371
  slug: blindpay-com-context
layout: provider
modified: '2026-10-30'
name: blindpay-com
nav: Providers
network: true
overview: 'blindpay-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Available API, Bank Accounts API, BlindPay API, and 20 more. Tagged areas include Fintech, Payments, Stablecoins, and Global.


  The blindpay-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  blindpay-com''s developer surface includes CLI, changelog, authentication, pricing, documentation, getting-started guide, API reference, and 35 more developer resources.'
plans:
- name: blindpay-com Plans Pricing
  plan_count: 3
  slug: blindpay-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: blindpay-com API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: blindpay-com-rules
score:
  band: strong
  composite: 64.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.12
      facet: regulatory
      mean: 19.5
      score: 33.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.84
  coverage:
    artifact_dirs: 38
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 68.2
    developer_ergonomics: 66.7
    discoverability: 75.0
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 33.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/blindpay-com/blindpay-com-2026-11-03T121922.png
security:
- kind: authentication
  name: blindpay-com Authentication
  slug: blindpay-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: blindpay-com Domain Security
  slug: blindpay-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: blindpay-com Vulnerability Disclosure
  slug: blindpay-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: blindpay-com Trust Center
  slug: blindpay-com-trust-center
  summary_line: SOC 2, GDPR
slug: blindpay-com
tags:
- Fintech
- Payments
- Stablecoins
- Global
website: https://blindpay.com/
---
