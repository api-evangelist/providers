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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Bi-directional JSON-RPC 2.0 interface between a Live App (dApp) and a wallet implementing the Wallet API Server, such as Ledger Wallet. Currency-agnostic modules for accounts, currencies, transactions
  name: Ledger Wallet API
  slug: ledger-wallet-api
- description: TypeScript SDK for discovering, connecting to and driving Ledger hardware signers over WebHID, Bluetooth, USB and Speculos — sessions, device state, app management, APDU exchange and chain-specific si
  name: Ledger Device Management Kit
  slug: ledger-device-management-kit
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Accounts API from Ledger — 17 operation(s) for accounts.
  name: Ledger Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: Search accounts
    question: How do I find accounts by label or currency?
  - id: getAccountsByAccountId
    intent: Get an account by ID
    question: What are the details of a specific account?
  - id: getAccountsByAccountIdAddress
    intent: Get an account's address as a JWT
    question: How do I get the address of a non-UTXO account as a JWT?
  - id: getAccountsByAccountIdAddressByIndex
    intent: Get a UTXO receive or change address by index
    question: How do I get the next receiving address for a UTXO account?
  - id: getAccountsByAccountIdAddresses
    intent: Get fresh addresses (deprecated)
    question: Can I still get fresh addresses for a UTXO account with the old endpoint?
  - id: getAccountsByAccountIdAddressesByIndex
    intent: Get an address by index (deprecated)
    question: Can I still fetch an address by index with the old endpoint?
  - id: getAccountsByAccountIdBalances
    intent: Get an account's balances
    question: What are the current balances of an account?
  - id: getAccountsByAccountIdBalancesHistory
    intent: Get an account's balance history
    question: How has an account's balance changed over time?
  phrasing_ops: 17
  slug: ledger-accounts-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Authentication API from Ledger — 2 operation(s) for authentication.
  name: Ledger Authentication API
  phrasing_intents:
  - id: postAuthToken
    intent: Exchange an API key for a JWT token
    question: How do I get a JWT access token from my API key?
  - id: postAuthTokenRefresh
    intent: Refresh a JWT token with a refresh token
    question: How do I renew my JWT token before it expires?
  phrasing_ops: 2
  slug: ledger-authentication-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Buy Redirect API from Ledger — 1 operation(s) for buy redirect.
  name: Ledger Buy Redirect API
  phrasing_intents:
  - id: buy-redirect
    intent: Get a buy redirect URL for a fiat-to-crypto purchase
    question: How do I send a user to the on-ramp widget to buy crypto?
  phrasing_ops: 1
  slug: ledger-buy-redirect-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Capabilities API from Ledger — 1 operation(s) for capabilities.
  name: Ledger Capabilities API
  phrasing_intents:
  - id: getCapabilities
    intent: List the ledger's capabilities
    question: Which capabilities does the ledger support?
  phrasing_ops: 1
  slug: ledger-capabilities-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Cardano API from Ledger — 4 operation(s) for cardano.
  name: Ledger Cardano API
  phrasing_intents:
  - id: getCardanoAccountsByAccountIdPeriodicRewards
    intent: Get an account's aggregated periodic rewards
    question: How much periodic reward has an account earned over a period?
  - id: getCardanoAccountsByAccountIdRewards
    intent: List an account's staking rewards
    question: What staking rewards has an account earned across all stakes?
  - id: getCardanoAccountsByAccountIdStakes
    intent: List an account's stakes
    question: Which stake pools has an account staked to?
  - id: getCardanoAccountsByAccountIdStakesByStakeUidRewards
    intent: Get rewards for one stake
    question: What rewards has a single stake earned?
  phrasing_ops: 4
  slug: ledger-cardano-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Compliance API from Ledger — 2 operation(s) for compliance.
  name: Ledger Compliance API
  phrasing_intents:
  - id: getComplianceAddressRiskByAddress
    intent: Get an address's risk score
    question: Is this address flagged as high risk?
  - id: getComplianceSanctionsByAddress
    intent: Check an address against sanctions
    question: Has this address been sanctioned?
  phrasing_ops: 2
  slug: ledger-compliance-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Crypto Currencies API from Ledger — 1 operation(s) for crypto currencies.
  name: Ledger Crypto Currencies API
  phrasing_intents:
  - id: getCrypto-currencies
    intent: List supported crypto currencies
    question: Which cryptocurrencies can I buy or sell?
  phrasing_ops: 1
  slug: ledger-crypto-currencies-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Currencies API from Ledger — 5 operation(s) for currencies.
  name: Ledger Currencies API
  phrasing_intents:
  - id: getCurrencies
    intent: List currencies supported on Vault
    question: Which fiat and crypto currencies does Ledger Vault support?
  - id: getCurrenciesTokens
    intent: List tokens supported on Vault
    question: Which ERC-20 and other tokens can I hold on Vault?
  - id: getCurrenciesByCurrencyName
    intent: Get a currency by name
    question: What is the decimal precision of a given currency?
  - id: getCurrenciesByCurrencyNameTokensByContractAddress
    intent: Get a token by currency and contract address
    question: Is a specific token contract address valid for a currency?
  - id: getCurrenciesByCurrencyNameByAddress
    intent: Check if an address is valid for a currency
    question: Is a given address valid for a currency?
  phrasing_ops: 5
  slug: ledger-currencies-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The delegates API from Ledger — 2 operation(s) for delegates.
  name: Ledger Delegates API
  phrasing_intents:
  - id: delegates_list_2
    intent: List Safe delegates
    question: Who is delegated to send transactions for a Safe?
  - id: delegates_create_2
    intent: Delegate a signer to a Safe
    question: How do I let someone else send transactions on my Safe?
  - id: delegates_destroy_2
    intent: Revoke a delegate
    question: How do I stop a delegate from sending transactions?
  phrasing_ops: 3
  slug: ledger-delegates-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Digests API from Ledger — 3 operation(s) for digests.
  name: Ledger Digests API
  phrasing_intents:
  - id: getDigests
    intent: Search digests
    question: Which digests were signed by a given account?
  - id: getDigestsByDigestsId
    intent: Get a digest
    question: How do I fetch one digest by its ID?
  - id: getDigestsByDigestsIdHistory
    intent: Get a digest's history
    question: Can I see the history of changes made to a digest?
  phrasing_ops: 3
  slug: ledger-digests-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Entities API from Ledger — 4 operation(s) for entities.
  name: Ledger Entities API
  phrasing_intents:
  - id: getEntities
    intent: Search entities
    question: Which entities belong to a particular account?
  - id: getEntitiesByEntityId
    intent: Get an entity by ID
    question: What details are stored on a single entity?
  - id: getEntitiesByEntityIdHistory
    intent: Get an entity's history
    question: What changes have been made to an entity over time?
  - id: getEntitiesByEntityIdUsers
    intent: List users of an entity
    question: Who are the users of a given entity?
  phrasing_ops: 4
  slug: ledger-entities-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Ethereum API from Ledger — 3 operation(s) for ethereum.
  name: Ledger Ethereum API
  phrasing_intents:
  - id: getEthereumAccountsByAccountIdRewards
    intent: Get an account's staking rewards
    question: How much staking reward has an account earned?
  - id: getEthereumAccountsByAccountIdStakes
    intent: List an account's stakes
    question: Which validator stakes does an account hold?
  - id: getEthereumAccountsByAccountIdStakesByStakeUidRewards
    intent: Get rewards for one stake
    question: How much reward did a single stake earn?
  phrasing_ops: 3
  slug: ledger-ethereum-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Groups API from Ledger — 3 operation(s) for groups.
  name: Ledger Groups API
  phrasing_intents:
  - id: getGroups
    intent: Search vault groups
    question: Which vault groups exist?
  - id: getGroupsByGroupId
    intent: Get a vault group
    question: What are the details of one vault group?
  - id: getGroupsByGroupIdHistory
    intent: Get a vault group's history
    question: What has changed on a vault group over time?
  phrasing_ops: 3
  slug: ledger-groups-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Grow API from Ledger — 1 operation(s) for grow.
  name: Ledger Grow API
  phrasing_intents:
  - id: getV0Grow
    intent: Get interest rates for all networks
    question: What interest rates are available on all networks right now?
  phrasing_ops: 1
  slug: ledger-grow-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Labels API from Ledger — 2 operation(s) for labels.
  name: Ledger Labels API
  phrasing_intents:
  - id: getLabels
    intent: Search label names
    question: How do I look up a label by its name?
  - id: getLabelsByLabelId
    intent: Get a label by ID
    question: What does a specific label contain?
  phrasing_ops: 2
  slug: ledger-labels-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Messages API from Ledger — 3 operation(s) for messages.
  name: Ledger Messages API
  phrasing_intents:
  - id: getMessages
    intent: Search signed messages
    question: Which messages were signed by a particular account?
  - id: getMessagesByMessageId
    intent: Get a signed message
    question: How do I read one message by its ID?
  - id: getMessagesByMessageIdHistory
    intent: Get a message's history
    question: Can I see the history of a signed message?
  phrasing_ops: 3
  slug: ledger-messages-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The modules API from Ledger — 1 operation(s) for modules.
  name: Ledger Modules API
  phrasing_intents:
  - id: modules_safes_retrieve
    intent: List Safes with a module enabled
    question: Which Safe accounts use a particular module?
  phrasing_ops: 1
  slug: ledger-modules-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The notification feature allows you to be notified when an API user receives an important event. To receive a webhook notification, you must first register your target endpoint via `PUT /notifications
  name: Ledger Notifications API
  phrasing_intents:
  - id: getNotificationsConfiguration
    intent: Get my notification settings
    question: Which notifications am I currently set up to receive?
  - id: putNotificationsConfiguration
    intent: Set my notification settings
    question: How do I turn on or off notifications for all kinds of events?
  phrasing_ops: 2
  slug: ledger-notifications-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Organizations API from Ledger — 1 operation(s) for organizations.
  name: Ledger Organizations API
  phrasing_intents:
  - id: getOrganization
    intent: Get my default organization
    question: Which organization is my default one?
  phrasing_ops: 1
  slug: ledger-organizations-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The owners API from Ledger — 1 operation(s) for owners.
  name: Ledger Owners API
  phrasing_intents:
  - id: owners_safes_retrieve
    intent: List Safes where I am an owner
    question: Which Safe accounts does a given address own?
  phrasing_ops: 1
  slug: ledger-owners-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Pairs API from Ledger — 1 operation(s) for pairs.
  name: Ledger Pairs API
  phrasing_intents:
  - id: getPairs
    intent: List supported currency pairs
    question: Which currency pairs can I trade?
  phrasing_ops: 1
  slug: ledger-pairs-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The PKI API from Ledger — 1 operation(s) for pki.
  name: Ledger PKI API
  phrasing_intents:
  - id: getCertificatesChain
    intent: Get the certificate chain
    question: What certificate chain does my Vault use?
  phrasing_ops: 1
  slug: ledger-pki-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Pledges API from Ledger — 2 operation(s) for pledges.
  name: Ledger Pledges API
  phrasing_intents:
  - id: getPledges
    intent: Search pledges
    question: Which pledges are on a given exchange?
  - id: getPledgesByPledgeId
    intent: Get a pledge
    question: What are the details of one pledge?
  phrasing_ops: 2
  slug: ledger-pledges-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Quote API from Ledger — 1 operation(s) for quote.
  name: Ledger Quote API
  phrasing_intents:
  - id: getQuote
    intent: Get a buy quote for a fiat amount
    question: How much crypto will I get for a set fiat amount?
  - id: postQuote
    intent: Get a swap quote for a pair and amount
    question: Can I get a quote for swapping one currency to another?
  phrasing_ops: 2
  slug: ledger-quote-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: 'A Request represents the intent of creating or changing an object in the system. For example, when you create a transaction, a *Create transaction* request is created. You can observe all the changes '
  name: Ledger Requests API
  phrasing_intents:
  - id: getRequests
    intent: Search vault requests
    question: Which vault requests have been approved by a given user?
  - id: postRequests
    intent: Create a vault request
    question: Can I create a vault request to move tokens?
  - id: getRequestsByRequestId
    intent: Get a vault request and its challenge
    question: What is the challenge for a specific vault request?
  - id: postRequestsByRequestIdApprove
    intent: Approve a vault request
    question: How do I approve a vault request with its signed challenge?
  - id: getRequestsByRequestIdChallenge
    intent: Get a vault request's challenge
    question: What challenge do I need to sign to approve a vault request?
  - id: getRequestsByRequestIdChallengeReject
    intent: Get the challenge to reject a vault request
    question: What does a vault request need before I can reject it?
  - id: getRequestsByRequestIdGovernanceStatus
    intent: Get a vault request's governance progress
    question: How far along is a vault request in governance?
  - id: postRequestsByRequestIdReject
    intent: Reject a vault request
    question: How do I reject a vault request with its signed challenge?
  phrasing_ops: 8
  slug: ledger-requests-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The safes API from Ledger — 6 operation(s) for safes.
  name: Ledger Safes API
  phrasing_intents:
  - id: safes_balances_retrieve_2
    intent: Get a Safe's Ether and ERC20 balances
    question: What does a particular Safe account hold in Ether and ERC20 tokens?
  - id: safes_collectibles_retrieve
    intent: Get a Safe's collectibles (ERC721 tokens)
    question: Which NFTs are held by a Safe account?
  - id: safes_retrieve
    intent: Get a Safe account's details
    question: What is the owner and setup of a given Safe account?
  - id: safes_creation_retrieve
    intent: Get a Safe's creation transaction
    question: How was a particular Safe account deployed?
  - id: safes_export_retrieve
    intent: Export a Safe's transactions as CSV
    question: Can I export a Safe's transaction history for a spreadsheet?
  - id: getTxServiceEthApiV2SafesByAddressBalances
    intent: Get a Safe's balances via the v2 endpoint
    question: Which v2 endpoint returns a Safe's Ether and ERC20 balances?
  phrasing_ops: 6
  slug: ledger-safes-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Sell API from Ledger — 1 operation(s) for sell.
  name: Ledger Sell API
  phrasing_intents:
  - id: postSell
    intent: Sell crypto for fiat
    question: How do I sell my crypto for fiat through the sell endpoint?
  phrasing_ops: 1
  slug: ledger-sell-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Sell Redirect API from Ledger — 1 operation(s) for sell redirect.
  name: Ledger Sell Redirect API
  phrasing_intents:
  - id: sell-redirect
    intent: Get a sell redirect URL
    question: Where does a user get sent to sell crypto on Ledger?
  phrasing_ops: 1
  slug: ledger-sell-redirect-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Settlements API from Ledger — 4 operation(s) for settlements.
  name: Ledger Settlements API
  phrasing_intents:
  - id: getSettlements
    intent: Search settlements
    question: Which settlements have been processed for a pledge?
  - id: postSettlements
    intent: Settle a pledge
    question: How do I settle a pledge from a pledge id?
  - id: getSettlementsBySettlementId
    intent: Get a settlement
    question: What is the status of one settlement?
  - id: postSettlementsBySettlementIdCancel
    intent: Cancel a failed settlement
    question: Can I cancel a settlement whose outbound transaction failed to broadcast?
  - id: postSettlementsBySettlementIdRecover
    intent: Accelerate a stuck settlement
    question: How do I speed up a settlement stuck in the mempool?
  phrasing_ops: 5
  slug: ledger-settlements-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Solana API from Ledger — 4 operation(s) for solana.
  name: Ledger Solana API
  phrasing_intents:
  - id: getSolanaAccountsByAccountIdPeriodicRewards
    intent: Get an account's aggregated periodic rewards
    question: How much periodic reward has an account earned overall?
  - id: getSolanaAccountsByAccountIdRewards
    intent: List an account's staking rewards
    question: What staking rewards has an account earned across all stakes?
  - id: getSolanaAccountsByAccountIdStakes
    intent: List an account's stakes
    question: Which stakes does an account hold?
  - id: getSolanaAccountsByAccountIdStakesByStakeUidRewards
    intent: Get rewards for one stake
    question: How much has a single stake earned in rewards?
  phrasing_ops: 4
  slug: ledger-solana-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Stakes API from Ledger — 1 operation(s) for stakes.
  name: Ledger Stakes API
  phrasing_intents:
  - id: getV0NetworkStakes
    intent: Get staking positions on a network
    question: How much am I staked on a given network?
  phrasing_ops: 1
  slug: ledger-stakes-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Status API from Ledger — 1 operation(s) for status.
  name: Ledger Status API
  phrasing_intents:
  - id: getStatus
    intent: Check the status of a swap
    question: Has my partner swap been executed yet?
  phrasing_ops: 1
  slug: ledger-status-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Swap API from Ledger — 2 operation(s) for swap.
  name: Ledger Swap API
  phrasing_intents:
  - id: postSwapFixed
    intent: Generate a binary swap payload for a fixed quote
    question: How do I generate the binary payload to authorize a fixed-rate swap?
  - id: postSwapFloat
    intent: Generate a floating-rate swap binary
    question: How do I generate a floating-rate swap binary for a given amount?
  phrasing_ops: 2
  slug: ledger-swap-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Tezos API from Ledger — 2 operation(s) for tezos.
  name: Ledger Tezos API
  phrasing_intents:
  - id: getTezosAccountsByAccountIdRewards
    intent: Get an account's staking rewards
    question: How much staking reward has an account earned?
  - id: getTezosAccountsByAccountIdStakes
    intent: Search an account's staking instances
    question: Which staking instances does an account hold?
  phrasing_ops: 2
  slug: ledger-tezos-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Transaction API from Ledger — 1 operation(s) for transaction.
  name: Ledger Transaction API
  phrasing_intents:
  - id: statusUpdate
    intent: Update a sell transaction's status
    question: How do I mark a sell transaction as completed?
  - id: getStatusUpdate
    intent: Get a sell transaction's status
    question: Has the user's sell transaction been processed yet?
  phrasing_ops: 2
  slug: ledger-transaction-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The transactions API from Ledger — 10 operation(s) for transactions.
  name: Ledger Transactions API
  phrasing_intents:
  - id: multisig_transactions_retrieve_2
    intent: Get a queued Safe transaction
    question: How do I look up a multi-signature transaction by its Safe transaction hash?
  - id: multisig_transactions_destroy_2
    intent: Delete a queued Safe transaction
    question: Can I remove a queued transaction from a Safe before it executes?
  - id: safes_all_transactions_list_2
    intent: List all executed transactions for a Safe
    question: What transactions have already executed on a Safe account?
  - id: safes_multisig_transactions_list_2
    intent: List a Safe's multi-signature transactions
    question: Which multi-signature transactions are queued for a Safe?
  - id: safes_multisig_transactions_create_2
    intent: Create a multi-signature transaction for a Safe
    question: How do I send funds from a Safe with a multi-signature transaction?
  - id: getAccountsByAccountIdSync
    intent: Sync a ledger account's transaction status
    question: How do I refresh a ledger account so its transaction status matches the blockchain?
  - id: getTransactions
    intent: Search ledger transactions
    question: How do I find a transaction by its hash or label?
  - id: postTransactionsEstimateFees
    intent: Estimate transaction fees
    question: How much will it cost to send a transaction?
  phrasing_ops: 12
  slug: ledger-transactions-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Users API from Ledger — 3 operation(s) for users.
  name: Ledger Users API
  phrasing_intents:
  - id: getUsers
    intent: Search users
    question: How do I find a user by username?
  - id: getUsersByUserId
    intent: Get a user
    question: How do I look up a user by ID?
  - id: getUsersByUserIdHistory
    intent: Get a user's history
    question: How do I see the audit history of a user?
  phrasing_ops: 3
  slug: ledger-users-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Webhook API from Ledger — 1 operation(s) for webhook.
  name: Ledger Webhook API
  phrasing_intents:
  - id: statusUpdate
    intent: Notify Ledger of a swap's status
    question: How do I tell Ledger the status of a swap transaction changed?
  phrasing_ops: 1
  slug: ledger-webhook-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Whitelists API from Ledger — 3 operation(s) for whitelists.
  name: Ledger Whitelists API
  phrasing_intents:
  - id: getWhitelists
    intent: Search whitelists
    question: Which whitelists are used in an account's governance rules?
  - id: getWhitelistsByWhitelistId
    intent: Get a whitelist
    question: What are the details of one whitelist?
  - id: getWhitelistsByWhitelistIdHistory
    intent: Get a whitelist's history
    question: What changes have been made to a whitelist over time?
  phrasing_ops: 3
  slug: ledger-whitelists-api
- baseURL: https://api.vault.ledger.com
  baseurl_source: declared
  description: The Tx Service API from Ledger — 5 operation(s) for tx service.
  name: Ledger Tx Service API
  phrasing_intents:
  - id: safe_operations_retrieve
    intent: Get a Safe transaction operation
    question: How do I look up a Safe transaction operation by its hash?
  - id: safe_operations_confirmations_list
    intent: List confirmations for a Safe transaction
    question: Which signers have confirmed a Safe transaction?
  - id: safe_operations_confirmations_create
    intent: Confirm a Safe transaction
    question: How do I confirm a Safe transaction with my signature?
  - id: safes_safe_operations_list
    intent: List Safe transaction operations
    question: What transactions are pending or executed on my Safe account?
  - id: safes_safe_operations_create
    intent: Submit a Safe op to the transaction service
    question: How do I send a Safe operation through the transaction service?
  - id: safes_user_operations_list
    intent: List user operations for a Safe
    question: What user operations are pending for my Safe account?
  - id: user_operations_retrieve
    intent: Get a user operation
    question: How do I look up a user operation by its hash?
  phrasing_ops: 7
  slug: ledger-tx-service-api
artifact_total: 55
asyncapis:
- description: ''
  name: Ledger Exchange Webhooks
  slug: ledger-exchange-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ledger/capabilities/ledger-capability-edges.yml
  title: Ledger Business Capability Map
  type: CapabilityMap
  url: capabilities/ledger-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ledger/overlays/ledger-swap-provider-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ledger-swap-provider-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ledger/overlays/ledger-enterprise-vault-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ledger-enterprise-vault-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.ledger.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.ledger.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.ledger.com/
- group: docs
  title: ''
  type: APIReference
  url: https://help.enterprise.ledger.com/api-documentation/reference/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.ledger.com/docs/device-app/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.ledger.com/
- group: operate
  title: ''
  type: Community
  url: https://developers.ledger.com/discord/
- group: company
  title: ''
  type: Blog
  url: https://www.ledger.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LedgerHQ
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ledger.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shop.ledger.com/pages/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ledger.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://vault.ledger.com/
- group: auth
  title: ''
  type: Security
  url: https://donjon.ledger.com/bounty/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.ledger.com/docs/news
- group: agent
  href: https://artifacts.apis.io/ledger/llms/ledger-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ledger-llms.txt
- group: agent
  href: https://artifacts.apis.io/ledger/well-known/ledger-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ledger-well-known.yml
- group: other
  href: https://artifacts.apis.io/ledger/well-known/ledger-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/ledger-api-catalog.json
- group: build
  href: https://artifacts.apis.io/ledger/packages/ledger-packages.yml
  title: ''
  type: Packages
  url: packages/ledger-packages.yml
- group: build
  href: https://artifacts.apis.io/ledger/packages/ledger-packages.yml
  title: ''
  type: SDKs
  url: packages/ledger-packages.yml
- group: build
  href: https://artifacts.apis.io/ledger/cli/ledger-cli.yml
  title: ''
  type: CLI
  url: cli/ledger-cli.yml
- group: agent
  href: https://artifacts.apis.io/ledger/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/ledger/authentication/ledger-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ledger-authentication.yml
- group: design
  href: https://artifacts.apis.io/ledger/conventions/ledger-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ledger-conventions.yml
- group: design
  href: https://artifacts.apis.io/ledger/conventions/ledger-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ledger-conventions.yml
- group: design
  href: https://artifacts.apis.io/ledger/errors/ledger-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ledger-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ledger/lifecycle/ledger-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ledger-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.ledger.com/docs/news
- group: design
  href: https://artifacts.apis.io/ledger/conformance/ledger-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ledger-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ledger/security/ledger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ledger-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ledger/security/ledger-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ledger-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ledger/data-model/ledger-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ledger-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ledger/security/ledger-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ledger-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://enterprise.ledger.com/about
- group: operate
  href: https://artifacts.apis.io/ledger/rate-limits/ledger-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ledger-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ledger/plans/ledger-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ledger-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ledger/changelog/ledger-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ledger-changelog.yml
- group: start
  href: https://artifacts.apis.io/ledger/sandbox/ledger-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ledger-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ledger/components/ledger-components.yml
  title: ''
  type: Components
  url: components/ledger-components.yml
- group: build
  href: https://artifacts.apis.io/ledger/mcp/ledger-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ledger-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/ledger/asyncapi/ledger-exchange-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ledger-exchange-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/ledger/terms/ledger-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ledger-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ledger/privacy/ledger-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ledger-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ledger/compliance/ledger-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ledger-compliance.yml
- group: other
  href: https://artifacts.apis.io/ledger/eligibility/ledger-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ledger-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ledger/data-license/ledger-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ledger-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ledgerhq/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ledgerhq/ledger-app-ai-instructions
created: '2026-08-25'
description: 'Ledger SAS is the Paris-headquartered maker of the Ledger hardware signer family (Nano, Flex, Stax) and the surrounding self-custody and institutional-custody platform. Its developer surface spans five distinct programs: the Ledger Wallet exchange-provider APIs (Swap, Buy, Sell, Earn and Card OpenAPI contracts an exchange partner implements so its service appears natively inside Ledger Wallet), the Ledger Enterprise "Vault API" for institutional custody — accounts, transactions, governance requests, whitelists, entities, staking, compliance digests and reporting/notification webhooks — the Ledger Enterprise Multisig transaction service for Ledger-secured Safe smart accounts, the Wallet API (a bi-directional JSON-RPC 2.0 bridge that lets a Live App talk to a Ledger signer), and the Device Management Kit plus Clear Signing stack for building native device apps and clear-signed transactions. Ledger also publishes an unusually complete agent surface for a hardware company: an RFC
  9727 /.well-known/api-catalog, an llms.txt on the developer portal, and first-party Agent Skills for coding agents and the Ledger Wallet CLI.'
finops:
- has_sources: true
  method: derived
  name: Ledger Finops
  primary_unit: ''
  service_category: ''
  slug: ledger-finops
  template: true
image: https://www.ledger.com/wp-content/themes/ledger-v2/public/images/ledger-logo-long.svg
layout: provider
modified: '2026-08-25'
name: Ledger
nav: Providers
network: true
overview: 'Ledger publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Accounts API, Authentication API, Buy Redirect API, and 39 more. Tagged areas include Ledger, Cryptocurrency, Digital Assets, Hardware Wallet, and Self-Custody.


  The Ledger catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ledger''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, CLI, and 44 more developer resources.'
plans:
- name: Ledger Plans Pricing
  plan_count: 0
  slug: ledger-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: Ledger Rate Limits
  slug: ledger-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Ledger API Rules
  rule_count: 54
  severity_counts:
    error: 31
    hint: 0
    info: 11
    warn: 12
  slug: ledger-rules
score:
  band: strong
  composite: 63.7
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
    base: 62.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.71
  coverage:
    artifact_dirs: 42
    catalog_earned: 47.5
    catalog_earned_first_party: 8.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 58.3
    developer_ergonomics: 86.0
    discoverability: 69.6
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 63.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 30.0
      total: 40
    mcp: derived
    skills: first-party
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
screenshot: https://apis.io/screenshots/ledger/ledger-2026-09-02T150235.png
security:
- kind: authentication
  name: Ledger Authentication
  slug: ledger-authentication
  summary_line: apiKey/http-bearer · 7 schemes
- kind: domain-security
  name: Ledger Domain Security
  slug: ledger-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ledger Vulnerability Disclosure
  slug: ledger-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Ledger Trust Center
  slug: ledger-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, ISO 22301, CSPN V4 (ANSSI security visa), FIPS 140 Level III, Common Criteria EAL5+
skill_count: 4
skills:
- name: dmk-business-logic
  slug: ledger-dmk-business-logic
  url: https://artifacts.apis.io/ledger/skills/ledger-dmk-business-logic.md
- name: ledger-dmk-implementation
  slug: ledger-dmk-implementation
  url: https://artifacts.apis.io/ledger/skills/ledger-dmk-implementation.md
- name: dmk-intent-vocabulary
  slug: ledger-dmk-intent-vocabulary
  url: https://artifacts.apis.io/ledger/skills/ledger-dmk-intent-vocabulary.md
- name: wallet-cli-usage
  slug: ledger-wallet-cli-usage
  url: https://artifacts.apis.io/ledger/skills/ledger-wallet-cli-usage.md
slug: ledger
tags:
- Ledger
- Cryptocurrency
- Digital Assets
- Hardware Wallet
- Self-Custody
- Institutional Custody
- Blockchain
- Payments
- Staking
- Security
- Agent Skills
- Agent-Native
website: https://www.ledger.com/
---
