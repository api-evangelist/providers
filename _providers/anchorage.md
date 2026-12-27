---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 78
  human_in_the_loop: 0
  name: Anchorage Digital Agentic Access
  operation_count: 185
  slug: anchorage-agentic-access
  summary_line: 185 operations · 78 acting
api_count: 2
apis:
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: 'These endpoints allow the user to create and retrieve deposit addresses for specific assets. # Verifying Deposit Addresses The addresses REST API endpoints return signatures of the address strings and'
  name: Anchorage Digital Addresses API
  phrasing_intents:
  - id: getAddresses
    intent: List addresses in a vault
    question: Which deposit addresses exist for an asset type in a vault?
  - id: provisionWalletAddress
    intent: Provision a deposit address for a wallet
    question: How do I get a deposit address for a wallet?
  - id: listAddresses
    intent: List addresses across the organization
    question: What addresses exist across all wallets in my organization?
  - id: createAddressesBatch
    intent: Create many addresses in a batch
    question: Can I generate a batch of addresses for a wallet at once?
  - id: getAddressesBatchStatus
    intent: Check a batch address creation
    question: Did my batch of addresses finish creating?
  - id: validateDestinationAddress
    intent: Validate a transfer destination address
    question: Is a given address valid as a transfer destination on a network?
  phrasing_ops: 6
  slug: anchorage-addresses-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Anti-Money Laundering compliance endpoints
  name: Anchorage Digital AML API
  phrasing_intents:
  - id: submitAMLInfo
    intent: Submit AML information for a transaction
    question: How do I submit structured AML information for a withdrawal?
  phrasing_ops: 1
  slug: anchorage-aml-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: These endpoints allow querying information about the current API key in use.
  name: Anchorage Digital API Key API
  phrasing_intents:
  - id: getAPIKeyInfo
    intent: Get information about my API key
    question: Which user and permissions does my current API key belong to?
  phrasing_ops: 1
  slug: anchorage-api-key-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Descriptions of supported asset types
  name: Anchorage Digital Asset Types API
  phrasing_intents:
  - id: getAssetTypes
    intent: List supported asset types
    question: Which cryptocurrencies and tokens does Anchorage support?
  phrasing_ops: 1
  slug: anchorage-asset-types-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Operations for querying supported asset types, networks, and wallet key compatibility
  name: Anchorage Digital Asset Types & Networks API
  phrasing_intents:
  - id: listAssetTypes
    intent: List supported asset types
    question: Which cryptocurrencies and tokens can I send or receive?
  - id: listNetworks
    intent: List supported blockchain networks
    question: What blockchain networks does Anchorage support?
  phrasing_ops: 2
  slug: anchorage-asset-types-networks-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: The Atlas Settlement Network API from Anchorage Digital — 9 operation(s) for atlas settlement network.
  name: Anchorage Digital Atlas Settlement Network API
  phrasing_intents:
  - id: proposeSNSettlement
    intent: Propose an Atlas settlement
    question: How do I propose a multi-asset settlement with a counterparty?
  - id: getSNSettlements
    intent: List Atlas settlement proposals
    question: Which settlement proposals have I made or received on Atlas?
  - id: rejectSNSettlement
    intent: Reject an Atlas settlement proposal
    question: Can I turn down a settlement proposal I received?
  - id: authorizeSNSettlement
    intent: Authorize an Atlas settlement
    question: How do I authorize a settlement after my participant proposed it?
  - id: acceptSNSettlement
    intent: Accept an Atlas settlement proposal
    question: How do I accept a settlement proposal and choose my wallets?
  - id: getSNSettlement
    intent: Get an Atlas settlement by ID
    question: What are the details of a specific settlement?
  - id: proposeSNTrustedCounterparty
    intent: Propose a trusted counterparty
    question: How do I propose adding a new counterparty to my trusted list?
  - id: getSNTrustedCounterparties
    intent: List trusted Atlas counterparties
    question: Which counterparties are trusted by my participant?
  phrasing_ops: 11
  slug: anchorage-atlas-settlement-network-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Operations for querying wallet balances and staking positions
  name: Anchorage Digital Balances API
  phrasing_intents:
  - id: getWalletBalances
    intent: Get a wallet's balances
    question: What are the current balances in my wallet?
  - id: getStakingPositionBalances
    intent: Get a staking position's balances
    question: What are the current balances of a staking position?
  - id: getWalletStakingPositions
    intent: List a wallet's staking positions
    question: Which staking positions does my wallet have?
  phrasing_ops: 3
  slug: anchorage-balances-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: The Collateral Management API from Anchorage Digital — 8 operation(s) for collateral management.
  name: Anchorage Digital Collateral Management API
  phrasing_intents:
  - id: getCMPackages
    intent: List collateral packages
    question: Which collateral packages exist in my collateral management service?
  - id: createCMPackage
    intent: Create a collateral package
    question: How do I create a new collateral package backed by specific assets?
  - id: updateCMPackage
    intent: Update a collateral package
    question: Can I change the margin call or critical levels on an existing collateral package?
  - id: getCMExposures
    intent: List collateral exposures
    question: What exposures are recorded in collateral management?
  - id: createCMExposure
    intent: Create a collateral exposure
    question: How do I record a new exposure against a collateral package?
  - id: updateCMOperation
    intent: Update a collateral operation
    question: Can I change the notes on an operation that was already booked?
  - id: createCMOperation
    intent: Record a collateral operation
    question: How do I record an initial funding or pay-down operation?
  - id: getCMOperations
    intent: List collateral and exposure operations
    question: What operations have been booked against my collateral packages and exposures?
  phrasing_ops: 11
  slug: anchorage-collateral-management-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Deposit Attribution is the process of gathering information about the originator of a given deposit. Once a deposit is initiated this process is automatically started being represented by a Deposit At
  name: Anchorage Digital Deposit Attribution API
  phrasing_intents:
  - id: getDepositAttributions
    intent: List deposit attributions
    question: Which deposits are still pending attribution?
  - id: performDepositAttribution
    intent: Attribute a deposit to its originator
    question: How do I attribute a deposit to the person who sent it?
  - id: performSpamAttribution
    intent: Mark a deposit as spam
    question: How do I flag a deposit as spam so its funds are frozen?
  phrasing_ops: 3
  slug: anchorage-deposit-attribution-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Operations for managing fiat bank payments and accounts
  name: Anchorage Digital Fiat Banking Operations API
  phrasing_intents:
  - id: createWire
    intent: Send a wire transfer
    question: How do I wire funds from my Anchorage vault to a bank account?
  - id: listWires
    intent: List wire transfers
    question: Which wire transfers have I sent recently?
  - id: getWire
    intent: Get a wire transfer
    question: What is the status of a wire I sent?
  - id: createACH
    intent: Send an ACH transfer
    question: How do I send funds by ACH?
  - id: listACHTransfers
    intent: List ACH transfers
    question: Which ACH payments have I sent?
  - id: getACH
    intent: Get an ACH transfer
    question: What is the status of an ACH payment I sent?
  - id: createBook
    intent: Move funds between internal accounts
    question: How do I move funds from one internal account to another?
  - id: listBookTransfers
    intent: List book transfers
    question: Which book transfers have I made between internal accounts?
  phrasing_ops: 17
  slug: anchorage-fiat-banking-operations-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: These endpoints allow clients/partner institutions to start the customer onboarding process for a B2B2B/B2B2C end customer who would not be using the Anchorage Digital applications directly. They coll
  name: Anchorage Digital Onboarding API
  phrasing_intents:
  - id: createKYCApplication
    intent: Start a new customer onboarding application
    question: How do I begin onboarding a new customer?
  - id: getKYCAffiliates
    intent: List customers onboarding
    question: Which customers are currently onboarding?
  - id: getKYCApplication
    intent: Get a customer's onboarding status
    question: What is the status of a specific customer's onboarding application?
  - id: updateKYCApplication
    intent: Update a customer's onboarding application
    question: Can I change the answers on a customer's onboarding application?
  - id: createKYCDocument
    intent: Request a signed URL for a customer document
    question: How do I upload a document for a customer's onboarding?
  - id: submitKYCApplication
    intent: Submit a customer onboarding application
    question: How do I submit a completed customer onboarding application?
  - id: createKYCAgreement
    intent: Create an agreement questionnaire
    question: How do I create a new agreement questionnaire for a customer?
  - id: getKYCAgreements
    intent: List agreement questionnaires
    question: What agreements are available for a given agreement type?
  phrasing_ops: 14
  slug: anchorage-onboarding-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Endpoints for stablecoin conversion operations including issuance and redemption
  name: Anchorage Digital Stablecoins API
  phrasing_intents:
  - id: convertStablecoins
    intent: Issue or redeem a stablecoin
    question: How do I convert USD into a stablecoin?
  - id: getStablecoinHistory
    intent: List stablecoin issuance and redemption history
    question: What stablecoin conversions has my organization made?
  - id: getStablecoinReserves
    intent: Get a stablecoin's daily reserves history
    question: How much collateral backs a stablecoin each day?
  - id: getStablecoinReservesEntitledStablecoins
    intent: List stablecoins I can view reserves for
    question: Which stablecoins can my organization view reserves for?
  phrasing_ops: 4
  slug: anchorage-stablecoins-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: The Statements API from Anchorage Digital — 4 operation(s) for statements.
  name: Anchorage Digital Statements API
  phrasing_intents:
  - id: listStatementTypes
    intent: List statement types
    question: What kinds of statements can I request?
  - id: listStatements
    intent: List statements
    question: Which statements have been issued for my account?
  - id: getStatement
    intent: Get a statement
    question: What are the details of a specific statement?
  - id: downloadStatement
    intent: Download a statement as PDF
    question: How do I download a statement as a PDF?
  phrasing_ops: 4
  slug: anchorage-statements-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: These endpoints allow the organization to manage subaccounts.
  name: Anchorage Digital Subaccounts API
  phrasing_intents:
  - id: getSubaccountWallets
    intent: List wallets linked to a subaccount
    question: Which wallets are linked to a subaccount?
  - id: subaccountBankInfo
    intent: Get a subaccount's bank information
    question: What bank account details are on file for a subaccount?
  - id: createSubaccount
    intent: Open a new subaccount for a customer
    question: How do I open a new subaccount for a program customer?
  - id: getSubaccountsByCustomerId
    intent: List a customer's subaccounts
    question: Which subaccounts belong to a program customer?
  - id: getAllSubaccounts
    intent: List all subaccounts in the organization
    question: What subaccounts exist across the whole organization?
  - id: updateSubaccount
    intent: Update a subaccount
    question: How do I change the fees on an existing subaccount?
  - id: createSubaccountTransaction
    intent: Move funds between subaccounts
    question: How do I move funds between subaccounts of the same program customer?
  - id: getSubaccountTransactions
    intent: List transactions for a subaccount
    question: What transactions have happened on a subaccount?
  phrasing_ops: 17
  slug: anchorage-subaccounts-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: These endpoints allow creating, applying, removing, and searching tags on operations.
  name: Anchorage Digital Tagging API
  phrasing_intents:
  - id: listTags
    intent: List tagging tags
    question: Which tags have been created for my vaults?
  - id: createTag
    intent: Create a tag
    question: How do I define a new tag like client or backoffice?
  - id: applyTags
    intent: Apply tags to an entity
    question: How do I tag a withdrawal or transfer with a client label?
  - id: deleteAppliedTag
    intent: Remove a tag from an entity
    question: How do I untag a transfer I labeled by mistake?
  - id: searchTags
    intent: Search entities by tag
    question: Which transfers carry a particular tag?
  phrasing_ops: 5
  slug: anchorage-tagging-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: These endpoints allow the organization to manage tax. ** UNDER DEVELOPMENT **
  name: Anchorage Digital Tax API
  phrasing_intents:
  - id: getTaxTransactions
    intent: List a subaccount's tax transactions
    question: Which deposits and withdrawals count as taxable transactions on a subaccount?
  - id: updateTaxTransaction
    intent: Set cost basis for a tax transaction
    question: How do I set the cost basis on a deposit or withdrawal for tax reporting?
  - id: tagTaxTransaction
    intent: Tag a transaction for tax reporting
    question: How do I mark a prior transaction as a tax distribution?
  - id: untagTaxTransaction
    intent: Remove a tax tag from a transaction
    question: How do I remove a tax tag from a transaction?
  - id: getTaxInventoryForAsset
    intent: List a subaccount's inventory of an asset
    question: What is my cost basis and lots for one asset type?
  - id: getTaxInventorySummary
    intent: Summarize a subaccount's tax inventory
    question: What is my total cost basis across all assets?
  - id: getTaxGainsCostBasis
    intent: Break down cost basis, proceeds and gains/losses
    question: What is my combined cost basis, proceeds and gains/losses for a period?
  - id: getTaxGains
    intent: Summarize short- and long-term gains
    question: What are my short-term and long-term gains for a period?
  phrasing_ops: 10
  slug: anchorage-tax-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Operations for managing tax accounts and cost basis reporting
  name: Anchorage Digital Tax Reporting API
  phrasing_intents:
  - id: getTaxAccounts
    intent: List tax accounts
    question: Which tax accounts does my organization have?
  - id: getTaxTransactionsForAccountId
    intent: List deposit transactions for a tax account
    question: What deposits went into a particular tax account?
  - id: updateTransactionCostBasis
    intent: Record cost basis for a deposit
    question: How do I tell Anchorage what I paid for a deposit?
  phrasing_ops: 3
  slug: anchorage-tax-reporting-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: API endpoints for managing RFQ, Market or Limit orders [Anchorage Digital websocket API documentation.](https://anchorage-wsapi.netlify.app/)
  name: Anchorage Digital Trading API
  phrasing_intents:
  - id: requestQuote
    intent: Request a quote for a trade
    question: Can I get a buy or sell quote for BTC-USD before placing an order?
  - id: acceptQuote
    intent: Accept a quote to trade
    question: How do I turn a quote into an actual trade?
  - id: newOrderSingle
    intent: Place a single market or limit order
    question: How do I place a market order to buy BTC?
  - id: getOrdersStatus
    intent: List trading orders
    question: Which trades have I placed recently?
  - id: getOrderStatus
    intent: Get one trading order
    question: What is the status of a specific order?
  - id: getTrades
    intent: List trading trades
    question: Which trades have executed on my account?
  - id: getTrade
    intent: Get one trading trade
    question: What details are in a single executed trade?
  - id: getCreditLimit
    intent: Get my credit limit
    question: How much credit do I have left for trading?
  phrasing_ops: 20
  slug: anchorage-trading-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Operations for constructing and signing transactions via the Construct API
  name: Anchorage Digital Transaction Construction API
  phrasing_intents:
  - id: listConstructAssetTypes
    intent: List asset types for transaction construction
    question: Which assets can I construct transactions for?
  - id: constructTransferTransaction
    intent: Construct and sign a transfer immediately
    question: How do I send funds from a wallet and have the transaction signed right away?
  - id: proposeConstructTransferTransaction
    intent: Propose a transfer for approval
    question: Can I submit a transfer for approval before it is signed?
  - id: constructTransaction
    intent: Construct and sign a specialized transaction
    question: Can I construct a non-transfer transaction and sign it right away?
  - id: proposeConstructTransaction
    intent: Propose a specialized transaction for approval
    question: Can I hold a specialized transaction for approval before signing?
  phrasing_ops: 5
  slug: anchorage-transaction-construction-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Operations for creating transactions with managed fees and replay protection
  name: Anchorage Digital Transaction Creation API
  phrasing_intents:
  - id: createTransaction
    intent: Create and sign a specialized transaction immediately
    question: How do I send a specialized transaction from a wallet right away?
  - id: proposeCreateTransaction
    intent: Propose a specialized transaction for approval
    question: How do I submit a specialized transaction that needs an approval workflow?
  - id: proposeRawTransaction
    intent: Propose a raw off-chain or on-chain transaction
    question: How do I propose an Ethereum EIP-712 or Solana raw transaction for approval?
  phrasing_ops: 3
  slug: anchorage-transaction-creation-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Transactions include all of the blockchain actions that affect your vault balances, such as withdrawals, deposits, transfers, and participation actions. Each transaction may have a corresponding block
  name: Anchorage Digital Transactions API
  phrasing_intents:
  - id: createWithdrawal
    intent: Withdraw crypto from a vault
    question: How do I send crypto from my Anchorage vault to an external address?
  - id: getTransactions
    intent: List vault transactions
    question: What transactions have happened in my vault this week?
  - id: getTransaction
    intent: Get a vault transaction
    question: What happened with a specific transaction in my vault?
  - id: createStake
    intent: Stake crypto from a wallet
    question: How do I stake tokens from my wallet?
  - id: createUnstake
    intent: Unstake staked crypto
    question: How do I unstake staked tokens back to my wallet?
  - id: collectStaking
    intent: Collect staking rewards back to wallet
    question: How do I move staked rewards back into my wallet?
  - id: createConsolidateStake
    intent: Consolidate staking positions
    question: How do I combine two staking validator positions?
  - id: getDelegationAddresses
    intent: List staking delegation addresses
    question: Which staking delegation addresses does a given asset support?
  phrasing_ops: 8
  slug: anchorage-transactions-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: These endpoints allow you to transfer assets from one of your API-enabled vaults to *another resource custodied by Anchorage Digital*.
  name: Anchorage Digital Transfers API
  phrasing_intents:
  - id: getTransfers
    intent: List transfers
    question: Which transfers have I created with my API key?
  - id: createTransfer
    intent: Send a crypto or fiat transfer
    question: How do I send crypto from my vault to another wallet?
  - id: getTransfer
    intent: Get a transfer
    question: What is the status of a transfer I created?
  - id: cancelTransfer
    intent: Cancel a transfer request
    question: Can I cancel a transfer that hasn't been broadcast yet?
  phrasing_ops: 4
  slug: anchorage-transfers-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: The Trusted Destinations API from Anchorage Digital — 4 operation(s) for trusted destinations.
  name: Anchorage Digital Trusted Destinations API
  phrasing_intents:
  - id: getTrustedDestinations
    intent: List trusted destinations
    question: Which addresses are on my trusted destination list?
  - id: createTrustedDestinations
    intent: Add trusted destinations
    question: How do I add a new address to my trusted destination list?
  - id: getCreateTDWorkflowStatus
    intent: Check trusted destination creation status
    question: Has my trusted destination creation request finished?
  - id: cancelTrustedDestinationCreation
    intent: Cancel a trusted destination creation
    question: Can I cancel a trusted destination creation request?
  - id: deleteTrustedDestination
    intent: Remove a trusted destination
    question: How do I remove an address from my trusted destinations?
  phrasing_ops: 5
  slug: anchorage-trusted-destinations-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: An Anchorage Digital organization has one or more vaults. Each vault may contain one or more assets which are held in wallets. Each wallet may be comprised of one or more addresses depending on the ty
  name: Anchorage Digital Vaults API
  phrasing_intents:
  - id: getVaults
    intent: List vaults
    question: Which vaults do I have access to and what assets are in each?
  - id: getVault
    intent: Get a vault
    question: What assets and details are in one vault?
  phrasing_ops: 2
  slug: anchorage-vaults-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: These endpoints allow access to vesting balance information for allocations.
  name: Anchorage Digital Vesting API
  phrasing_intents:
  - id: getVestingBalancesBatch
    intent: Get vesting balances for several allocations at once
    question: Can I check the available, unvested and locked balances for many vesting allocations in one request?
  - id: getVestingBalances
    intent: Get vesting balances for one allocation
    question: How much of a vesting allocation is available versus locked right now?
  - id: getOffchainVestingSchedules
    intent: List off-chain vesting schedules
    question: What vesting schedules exist for my organization's off-chain allocations?
  phrasing_ops: 3
  slug: anchorage-vesting-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: Operations for creating and signing transactions that your organization broadcasts on-chain
  name: Anchorage Digital Wallet Operations API
  phrasing_intents:
  - id: getWalletOperation
    intent: Get a wallet operation
    question: Has a transfer I signed been confirmed on-chain?
  - id: listWalletOperations
    intent: List wallet operations
    question: Which transfers and staking operations has my organization signed?
  phrasing_ops: 2
  slug: anchorage-wallet-operations-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: A vault has one or more wallets. Each wallet is a collection of one or more addresses depending on the asset type. A wallet is created for a particular blockchain network, e.g. Bitcoin, Ethereum, etc.
  name: Anchorage Digital Wallets API
  phrasing_intents:
  - id: getVaultWallets
    intent: List wallets in a vault
    question: Which wallets exist in a particular vault?
  - id: createVaultWallet
    intent: Create a wallet in a vault
    question: How do I create a new wallet for a vault?
  - id: getWallets
    intent: List all of my wallets
    question: What wallets do I have across all my vaults?
  - id: getWallet
    intent: Get a wallet's details
    question: What are the details of one wallet?
  - id: activateWallet
    intent: Activate a wallet on more networks
    question: How do I activate an existing wallet on additional networks?
  - id: getWalletRewards
    intent: Get a wallet's staking rewards
    question: How much staking reward has a wallet earned?
  - id: getWalletPositions
    intent: Get a wallet's staking positions
    question: What staking positions does a wallet hold?
  - id: createWalletsBatch
    intent: Create or activate many wallets in one batch
    question: Can I create a batch of wallets across several networks at once?
  phrasing_ops: 11
  slug: anchorage-wallets-api
- baseURL: https://api.anchorage.com/v2
  baseurl_source: declared
  description: The Webhook Notifications API from Anchorage Digital — 6 operation(s) for webhook notifications.
  name: Anchorage Digital Webhook Notifications API
  phrasing_intents:
  - id: getWebhookValidationKey
    intent: Get the key to validate webhook authenticity
    question: How do I verify that a webhook notification actually came from Anchorage?
  - id: listWebhookEventTypes
    intent: List webhook event types
    question: Which events can I subscribe to for webhooks?
  - id: createWebhookEndpoints
    intent: Create a webhook endpoint
    question: How do I set up a URL to receive webhook notifications?
  - id: listWebhookEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints have I configured?
  - id: getWebhookEndpoint
    intent: Get a webhook endpoint's configuration
    question: What URL and subscriptions does a given webhook endpoint have?
  - id: updateWebhookEndpoint
    intent: Update a webhook endpoint
    question: Can I change the URL or subscriptions of an existing webhook endpoint?
  - id: createWebhookEndpointSubscriptions
    intent: Subscribe a webhook endpoint to events
    question: How do I start receiving webhook notifications for a new event type?
  - id: listWebhookEndpointSubscriptions
    intent: List a webhook endpoint's subscriptions
    question: Which events is a webhook endpoint subscribed to?
  phrasing_ops: 9
  slug: anchorage-webhook-notifications-api
arazzos:
- description: Create a wallet in a vault, provision a deposit address, and watch for the inbound deposit.
  name: Anchorage Digital - Receive a crypto deposit
  slug: anchorage-receive-deposit
- description: Request a quote, accept it, and confirm the resulting order and trade.
  name: Anchorage Digital - Trade via RFQ
  slug: anchorage-trade-rfq
artifact_total: 70
asyncapis:
- description: ''
  name: Anchorage Webhooks
  slug: anchorage-webhooks
collections:
- collection_type: open
  name: Anchorage Digital API Reference Addresses API
  slug: open-anchorage-addresses-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses AML API
  slug: open-anchorage-aml-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses API Key API
  slug: open-anchorage-api-key-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Asset Types API
  slug: open-anchorage-asset-types-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Asset Types & Networks API
  slug: open-anchorage-asset-types-networks-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Atlas Settlement Network API
  slug: open-anchorage-atlas-settlement-network-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Balances API
  slug: open-anchorage-balances-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Collateral Management API
  slug: open-anchorage-collateral-management-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Deposit Attribution API
  slug: open-anchorage-deposit-attribution-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Fiat Banking Operations API
  slug: open-anchorage-fiat-banking-operations-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Onboarding API
  slug: open-anchorage-onboarding-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Stablecoins API
  slug: open-anchorage-stablecoins-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Statements API
  slug: open-anchorage-statements-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Subaccounts API
  slug: open-anchorage-subaccounts-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Tagging API
  slug: open-anchorage-tagging-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Tax API
  slug: open-anchorage-tax-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Tax Reporting API
  slug: open-anchorage-tax-reporting-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Trading API
  slug: open-anchorage-trading-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Transaction Construction API
  slug: open-anchorage-transaction-construction-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Transaction Creation API
  slug: open-anchorage-transaction-creation-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Transactions API
  slug: open-anchorage-transactions-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Transfers API
  slug: open-anchorage-transfers-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Trusted Destinations API
  slug: open-anchorage-trusted-destinations-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Vaults API
  slug: open-anchorage-vaults-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Vesting API
  slug: open-anchorage-vesting-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Wallet Operations API
  slug: open-anchorage-wallet-operations-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Wallets API
  slug: open-anchorage-wallets-api
- collection_type: open
  name: Anchorage Digital API Reference Addresses Webhook Notifications API
  slug: open-anchorage-webhook-notifications-api
common:
- group: other
  href: https://artifacts.apis.io/anchorage/capabilities/anchorage-capability-edges.yml
  title: Anchorage Digital Business Capability Map
  type: CapabilityMap
  url: capabilities/anchorage-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/anchorage/overlays/anchorage-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/anchorage-v2-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.anchorage.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.anchorage.com/knowledge-base/index
- group: docs
  title: ''
  type: APIReference
  url: https://docs.anchorage.com/knowledge-base/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.anchorage.com/knowledge-base/platform/developers/setting-up
- group: company
  title: ''
  type: Blog
  url: https://www.anchorage.com/insights
- group: start
  title: ''
  type: Login
  url: https://anchoragelogin.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anchorage.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anchorage.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/anchorage/authentication/anchorage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anchorage-authentication.yml
- group: docs
  href: https://artifacts.apis.io/anchorage/openapi/_original/anchorage-v2-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/anchorage-v2-openapi-original.yml
- group: agent
  href: https://artifacts.apis.io/anchorage/mcp/anchorage-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anchorage-mcp.yml
- group: agent
  href: https://artifacts.apis.io/anchorage/llms/anchorage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anchorage-llms.txt
- group: start
  href: https://artifacts.apis.io/anchorage/sandbox/anchorage-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/anchorage-sandbox.yml
- group: design
  href: https://artifacts.apis.io/anchorage/conventions/anchorage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anchorage-conventions.yml
- group: design
  href: https://artifacts.apis.io/anchorage/conventions/anchorage-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/anchorage-conventions.yml
- group: operate
  href: https://artifacts.apis.io/anchorage/rate-limits/anchorage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anchorage-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/anchorage/changelog/anchorage-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/anchorage-changelog.yml
- group: design
  href: https://artifacts.apis.io/anchorage/lifecycle/anchorage-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/anchorage-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://anchorage.statuspage.io
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.anchorage.com/knowledge-base/api-reference/changelog.md
- group: design
  href: https://artifacts.apis.io/anchorage/errors/anchorage-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anchorage-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anchorage/conformance/anchorage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anchorage-conformance.yml
- group: design
  href: https://artifacts.apis.io/anchorage/data-model/anchorage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anchorage-data-model.yml
- group: design
  href: https://artifacts.apis.io/anchorage/asyncapi/anchorage-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/anchorage-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/anchorage/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/anchorage/arazzo/anchorage-receive-deposit.yml
  title: Receive a crypto deposit
  type: Arazzo
  url: arazzo/anchorage-receive-deposit.yml
- group: design
  href: https://artifacts.apis.io/anchorage/arazzo/anchorage-trade-rfq.yml
  title: Trade via RFQ
  type: Arazzo
  url: arazzo/anchorage-trade-rfq.yml
- group: agent
  href: https://artifacts.apis.io/anchorage/agentic-access/anchorage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anchorage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/anchorage/security/anchorage-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anchorage-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.anchorage.com/vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/anchorage/security/anchorage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anchorage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anchorage.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anchorageoss
- group: commercial
  href: https://artifacts.apis.io/anchorage/terms/anchorage-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anchorage-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anchorage/privacy/anchorage-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anchorage-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anchorage/eligibility/anchorage-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anchorage-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anchorage/ai-preferences/anchorage-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anchorage-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/anchorage/data-license/anchorage-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anchorage-data-license.yml
created: '2026-07-17'
description: 'Anchorage Digital is the first federally chartered crypto bank in the U.S., providing institutional-grade digital asset infrastructure through its integrated Prime platform: qualified custody of crypto and USD, institutional trading with deep liquidity, staking across dozens of proof-of-stake networks, the Atlas on-chain settlement network, stablecoin issuance and conversion, and integrated cash-and-crypto banking. Its REST API v2.0 (and newer v3 surface) exposes 100+ operations across custody, wallets, addresses, transfers, transactions, trading, Atlas settlement, collateral management, onboarding, subaccounts, tax, stablecoins, and webhook notifications, secured with API keys plus Ed25519 request signing and quorum approval. Trusted by institutions including BlackRock, Goldman Sachs, and Grayscale.'
image: https://cdn.prod.website-files.com/649e7e19aca422fdfb636e26/64de142d90faade0441ac39c_favicon-256x256.png
layout: provider
mcp_servers:
- description: ''
  name: Anchorage Digital MCP Server
  slug: anchorage-mcp-yml
modified: '2026-07-17'
name: Anchorage Digital
nav: Providers
network: true
overview: 'Anchorage Digital publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Addresses API, AML API, API Key API, and 25 more. Tagged areas include Company, Cryptocurrency, Digital Assets, Custody, and Trading.


  The Anchorage Digital catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Anchorage Digital''s developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, sandbox, changelog, and 33 more developer resources.'
random_paper: 16
rate_limits:
- limit_count: 1
  name: Anchorage Digital Rate Limits
  slug: anchorage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Anchorage Digital API Rules
  rule_count: 65
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 13
  slug: anchorage-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 20.4
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 48.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.01
  coverage:
    artifact_dirs: 37
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 65.8
    developer_ergonomics: 22.7
    discoverability: 71.7
    operational_transparency: 76.2
  previous_composite: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 67.9
      total: 28
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/anchorage/anchorage-2026-07-25T200219.png
security:
- kind: authentication
  name: Anchorage Digital Authentication
  slug: anchorage-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Anchorage Digital Domain Security
  slug: anchorage-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Anchorage Digital Vulnerability Disclosure
  slug: anchorage-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: Receive a crypto deposit
  slug: anchorage-receive-crypto-deposit
  url: https://artifacts.apis.io/anchorage/skills/anchorage-receive-crypto-deposit.md
- name: Subscribe to webhook events
  slug: anchorage-subscribe-webhooks
  url: https://artifacts.apis.io/anchorage/skills/anchorage-subscribe-webhooks.md
- name: Execute a trade via RFQ
  slug: anchorage-trade-rfq
  url: https://artifacts.apis.io/anchorage/skills/anchorage-trade-rfq.md
- name: Withdraw crypto with quorum approval
  slug: anchorage-withdraw-crypto
  url: https://artifacts.apis.io/anchorage/skills/anchorage-withdraw-crypto.md
slug: anchorage
tags:
- Company
- Cryptocurrency
- Digital Assets
- Custody
- Trading
- Staking
- Settlement
- Stablecoins
- Banking
- Institutional
website: https://anchorage.com
---
