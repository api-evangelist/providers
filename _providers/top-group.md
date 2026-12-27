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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://tonapi.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Accounts API from TOP Group (The Open Platform) — 22 operation(s) for accounts.
  name: TOP Group (The Open Platform) Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: Look up several accounts at once
    question: How do I get human-friendly info for a batch of TON accounts in one call?
  - id: getAccount
    intent: Get human-friendly info for one account
    question: What human-readable info is available for a single TON account?
  - id: accountDnsBackResolve
    intent: Find the domains owned by an account
    question: Which domain names does a given TON account own?
  - id: getAccountJettonsBalances
    intent: Get all Jetton balances for an account
    question: What Jetton balances does an account hold?
  - id: getAccountJettonBalance
    intent: Get one Jetton balance for an account
    question: How much of a specific Jetton does an account own?
  - id: getAccountJettonsHistory
    intent: Get Jetton transfer history for an account
    question: What Jetton transfers has an account made recently?
  - id: getAccountJettonHistoryByID
    intent: Get one account's jetton history (legacy)
    question: How do I see the jetton history for an account under the older path?
  - id: getAccountNftItems
    intent: List an account's NFT items
    question: Which NFTs does an account own?
  phrasing_ops: 22
  slug: top-group-accounts-api
- baseURL: https://tonapi.io
  baseurl_source: declared
  conformant_ops: 4
  description: The Blockchain API from TOP Group (The Open Platform) — 22 operation(s) for blockchain.
  name: TOP Group (The Open Platform) Blockchain API
  phrasing_intents:
  - id: getReducedBlockchainBlocks
    intent: Get a range of reduced blocks
    question: How do I get a range of reduced blockchain blocks between two seqnos?
  - id: getBlockchainBlock
    intent: Get a full blockchain block
    question: How do I read a full TON block by its ID?
  - id: downloadBlockchainBlockBoc
    intent: Download a block's BOC
    question: How do I download the BOC of a block?
  - id: getBlockchainMasterchainShards
    intent: List shards of a masterchain block
    question: Which shards made up a particular masterchain block?
  - id: getBlockchainMasterchainBlocks
    intent: Get all blocks in masterchain shards
    question: How do I get every block across all shards and workchains since a masterchain block?
  - id: getBlockchainMasterchainTransactions
    intent: Get all transactions since a masterchain block
    question: How do I get every transaction across all shards since a masterchain block?
  - id: getBlockchainConfigFromBlock
    intent: Get the config from a masterchain block
    question: How do I read the blockchain config stored in a specific masterchain block?
  - id: getRawBlockchainConfigFromBlock
    intent: Get raw config bytes from a block
    question: How do I read the raw config bytes stored in a masterchain block?
  phrasing_ops: 23
  slug: top-group-blockchain-api
- baseURL: https://tonapi.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Connect API from TOP Group (The Open Platform) — 2 operation(s) for connect.
  name: TOP Group (The Open Platform) Connect API
  phrasing_intents:
  - id: getTonConnectPayload
    intent: Get a payload for a TON Connect receipt
    question: How do I get a payload for a user to receive a TON Connect token?
  - id: getAccountInfoByStateInit
    intent: Get account info from a state init
    question: Can I look up an account's info using only its state init?
  phrasing_ops: 2
  slug: top-group-connect-api
- baseURL: https://tonapi.io
  baseurl_source: declared
  conformant_ops: 1
  description: The DNS API from TOP Group (The Open Platform) — 4 operation(s) for dns.
  name: TOP Group (The Open Platform) DNS API
  phrasing_intents:
  - id: getDnsInfo
    intent: Get full DNS info for a .ton domain
    question: What does the DNS record for a .ton domain contain?
  - id: dnsResolve
    intent: Resolve a .ton domain to its address
    question: How do I resolve a .ton domain to its address?
  - id: getDomainBids
    intent: List bids on a .ton domain
    question: Who has bid on a particular .ton domain?
  - id: getAllAuctions
    intent: List DNS auctions
    question: Which .ton domains are up for auction?
  phrasing_ops: 4
  slug: top-group-dns-api
- baseURL: https://tonapi.io
  baseurl_source: declared
  description: The Emulation API from TOP Group (The Open Platform) — 5 operation(s) for emulation.
  name: TOP Group (The Open Platform) Emulation API
  phrasing_intents:
  - id: decodeMessage
    intent: Decode a TON message
    question: How do I decode an incoming TON message from its BOC?
  - id: emulateMessageToEvent
    intent: Emulate a message and get general events
    question: Can I send a message to the blockchain and get the general events it triggers?
  - id: emulateMessageToTrace
    intent: Emulate a message and get a detailed trace
    question: Can I see the full execution trace of a message on the TON blockchain?
  - id: emulateMessageToWallet
    intent: Simulate a message on a wallet
    question: How do I see what a wallet would do if it received a message?
  - id: emulateMessageToAccountEvent
    intent: Emulate a message on an account
    question: Can I send a message to a specific account and see the events it would trigger?
  phrasing_ops: 5
  slug: top-group-emulation-api
- baseURL: https://tonapi.io
  baseurl_source: declared
  description: The Events API from TOP Group (The Open Platform) — 2 operation(s) for events.
  name: TOP Group (The Open Platform) Events API
  phrasing_intents:
  - id: getEvent
    intent: Look up a blockchain event by ID or hash
    question: Can I look up a TON trace by its event ID?
  - id: emulateMessageToEvent
    intent: Simulate sending a message to get events
    question: How do I emulate a message on the TON blockchain to see the events it triggers?
  phrasing_ops: 2
  slug: top-group-events-api
- baseURL: https://tonapi.io
  baseurl_source: declared
  conformant_ops: 1
  description: The ExtraCurrency API from TOP Group (The Open Platform) — 1 operation(s) for extracurrency.
  name: TOP Group (The Open Platform) ExtraCurrency API
  phrasing_intents:
  - id: getExtraCurrencyInfo
    intent: Get extra currency info
    question: What is the info for an extra currency on TON?
  phrasing_ops: 1
  slug: top-group-extracurrency-api
- baseURL: https://tonapi.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Gasless API from TOP Group (The Open Platform) — 3 operation(s) for gasless.
  name: TOP Group (The Open Platform) Gasless API
  phrasing_intents:
  - id: gaslessConfig
    intent: Get gasless transfer config
    question: What gasless transfer settings does TonConnect use?
  - id: gaslessEstimate
    intent: Estimate gasless transfer cost
    question: How much will a gasless transfer cost for my wallet?
  - id: gaslessSend
    intent: Submit a signed gasless transaction
    question: How do I send a gasless transaction I already signed?
  phrasing_ops: 3
  slug: top-group-gasless-api
- baseURL: https://tonapi.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Jettons API from TOP Group (The Open Platform) — 6 operation(s) for jettons.
  name: TOP Group (The Open Platform) Jettons API
  phrasing_intents:
  - id: getJettons
    intent: List indexed jetton masters
    question: Which jetton masters are indexed on the TON blockchain?
  - id: getJettonInfo
    intent: Get jetton metadata by master address
    question: What is the name and symbol of a jetton master?
  - id: getJettonInfosByAddresses
    intent: Get jetton metadata for several masters
    question: Can I fetch metadata for several jetton masters in one request?
  - id: getJettonHolders
    intent: List holders of a jetton
    question: Who holds a particular jetton?
  - id: getJettonTransferPayload
    intent: Get payload for transferring a jetton
    question: What payload and state init does a jetton transfer need?
  - id: getJettonsEvents
    intent: List jetton transfers in an event
    question: Which jetton transfers happened in a given event?
  phrasing_ops: 6
  slug: top-group-jettons-api
- baseURL: https://tonapi.io
  baseurl_source: declared
  conformant_ops: 3
  description: The Lite Server API from TOP Group (The Open Platform) — 16 operation(s) for lite server.
  name: TOP Group (The Open Platform) Lite Server API
  phrasing_intents:
  - id: getRawMasterchainInfo
    intent: Get the masterchain info
    question: What is the current masterchain info from the TON Lite Server?
  - id: getRawMasterchainInfoExt
    intent: Get a block header from the masterchain
    question: How do I get the raw masterchain info from the Lite Server?
  - id: getRawTime
    intent: Get the current time from the Lite Server
    question: What time does the TON Lite Server report?
  - id: getRawBlockchainBlock
    intent: Get a raw blockchain block
    question: Can I fetch a raw block by its block ID?
  - id: getRawBlockchainBlockState
    intent: Get the state of a blockchain block
    question: Can I read the state of a block at a given block ID?
  - id: getRawBlockchainBlockHeader
    intent: Get a raw block header by block ID
    question: How do I fetch one block header from the Lite Server by block ID?
  - id: sendRawMessage
    intent: Send a raw message to the blockchain
    question: How do I send a raw message to the TON blockchain?
  - id: getRawAccountState
    intent: Get an account's state at a block
    question: What is the state of an account at a given block?
  phrasing_ops: 16
  slug: top-group-lite-server-api
- baseURL: https://tonapi.io
  baseurl_source: declared
  description: The Migration API from TOP Group (The Open Platform) — 2 operation(s) for migration.
  name: TOP Group (The Open Platform) Migration API
  phrasing_intents:
  - id: getMigrationWallets
    intent: Get migratable assets for several wallets
    question: How much TON, jettons and NFTs can I migrate from a batch of wallets?
  - id: prepareMigration
    intent: Prepare transactions to migrate assets
    question: How do I prepare signed transactions to move every asset from a legacy wallet to a new TON address?
  phrasing_ops: 2
  slug: top-group-migration-api
- baseURL: https://tonapi.io
  baseurl_source: declared
  description: The Multisig API from TOP Group (The Open Platform) — 2 operation(s) for multisig.
  name: TOP Group (The Open Platform) Multisig API
  phrasing_intents:
  - id: getMultisigAccount
    intent: Get a multisig account
    question: What are the details of a multisig wallet on TON?
  - id: getMultisigOrder
    intent: Get a multisig order
    question: What is the status of a multisig transaction on a wallet?
  phrasing_ops: 2
  slug: top-group-multisig-api
- baseURL: https://tonapi.io
  baseurl_source: declared
  conformant_ops: 1
  description: The NFT API from TOP Group (The Open Platform) — 8 operation(s) for nft.
  name: TOP Group (The Open Platform) NFT API
  phrasing_intents:
  - id: getAccountNftHistory
    intent: Get an account's NFT transfer history
    question: How do I see every NFT transfer for an account?
  - id: getNftCollections
    intent: List NFT collections
    question: Which NFT collections exist on TON?
  - id: getNftCollection
    intent: Get an NFT collection
    question: What is the metadata of a single NFT collection?
  - id: getNftCollectionItemsByAddresses
    intent: Get NFT items from several collections
    question: Can I fetch NFT items from multiple collections in one request?
  - id: getItemsFromCollection
    intent: List items in an NFT collection
    question: What NFTs are in a particular collection?
  - id: getNftItemsByAddresses
    intent: Get NFT items by address
    question: How do I look up several NFT items by their addresses?
  - id: getNftItemByAddress
    intent: Get an NFT item
    question: What is the metadata of a single NFT?
  - id: getNftHistoryByID
    intent: Get an NFT item's transfer history
    question: How do I see the transfer history of one NFT?
  phrasing_ops: 8
  slug: top-group-nft-api
- baseURL: https://tonapi.io
  baseurl_source: declared
  description: The Purchases API from TOP Group (The Open Platform) — 1 operation(s) for purchases.
  name: TOP Group (The Open Platform) Purchases API
  phrasing_intents:
  - id: getPurchaseHistory
    intent: Get a user's purchase history
    question: What has a user purchased on TON recently?
  phrasing_ops: 1
  slug: top-group-purchases-api
- baseURL: https://tonapi.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Rates API from TOP Group (The Open Platform) — 3 operation(s) for rates.
  name: TOP Group (The Open Platform) Rates API
  phrasing_intents:
  - id: getRates
    intent: Get token prices in a currency
    question: What is the price of Gram in USD?
  - id: getChartRates
    intent: Get a price chart for a token
    question: How has the price of a Jetton changed over time?
  - id: getMarketsRates
    intent: Get the Gram price from markets
    question: What is the current Gram price on the markets?
  phrasing_ops: 3
  slug: top-group-rates-api
- baseURL: https://tonapi.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Rewards API from TOP Group (The Open Platform) — 5 operation(s) for rewards.
  name: TOP Group (The Open Platform) Rewards API
  phrasing_intents:
  - id: getValidators
    intent: List validators and their stakes
    question: Which validators are currently staking on TON and what are their stakes?
  - id: getValidationRounds
    intent: Get metadata for past and current rounds
    question: What are the boundaries and stakes for past validation rounds?
  - id: getRoundRewards
    intent: Get per-validator rewards for a finished round
    question: How were rewards distributed to validators and nominators in a finished round?
  - id: getRewardsStats
    intent: Get historical APY and stake statistics
    question: How has APY and total stake changed over past rounds?
  - id: getRewardsApy
    intent: Get the current TON APY
    question: What is the current TON blockchain APY?
  phrasing_ops: 5
  slug: top-group-rewards-api
- baseURL: https://tonapi.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Staking API from TOP Group (The Open Platform) — 4 operation(s) for staking.
  name: TOP Group (The Open Platform) Staking API
  phrasing_intents:
  - id: getAccountNominatorsPools
    intent: List pools a staker participates in
    question: Which staking pools is a given account a nominator of?
  - id: getStakingPoolInfo
    intent: Get info about a staking pool
    question: What are the details of a staking pool?
  - id: getStakingPoolHistory
    intent: Get a staking pool's history
    question: What has happened in a staking pool over time?
  - id: getStakingPools
    intent: List staking pools on the network
    question: Which staking pools are available on the network?
  phrasing_ops: 4
  slug: top-group-staking-api
- baseURL: https://tonapi.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Storage API from TOP Group (The Open Platform) — 1 operation(s) for storage.
  name: TOP Group (The Open Platform) Storage API
  phrasing_intents:
  - id: getStorageProviders
    intent: List storage providers on TON
    question: Which storage providers are deployed on the TON blockchain?
  phrasing_ops: 1
  slug: top-group-storage-api
- baseURL: https://tonapi.io
  baseurl_source: declared
  description: The Traces API from TOP Group (The Open Platform) — 2 operation(s) for traces.
  name: TOP Group (The Open Platform) Traces API
  phrasing_intents:
  - id: getTrace
    intent: Get a trace by its ID or hash
    question: How do I look up a transaction trace by its trace ID?
  - id: emulateMessageToTrace
    intent: Simulate sending a message to a trace
    question: How do I simulate sending a message to a trace and get a detailed execution trace?
  phrasing_ops: 2
  slug: top-group-traces-api
- baseURL: https://rt.tonapi.io
  baseurl_source: contract
  description: The Usage Stats API from TOP Group (The Open Platform) — 1 operation(s) for usage stats.
  name: TOP Group (The Open Platform) Usage Stats API
  phrasing_intents:
  - id: getUsageStats
    intent: Get usage statistics
    question: How much have I used the API this month?
  phrasing_ops: 1
  slug: top-group-usage-stats-api
- baseURL: https://tonapi.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Utilities API from TOP Group (The Open Platform) — 4 operation(s) for utilities.
  name: TOP Group (The Open Platform) Utilities API
  phrasing_intents:
  - id: getOpenapiJson
    intent: Get the OpenAPI JSON file
    question: Where can I download the OpenAPI JSON for the explorer API?
  - id: getOpenapiYml
    intent: Get the OpenAPI YAML file
    question: Can I get the API specification as YAML instead of JSON?
  - id: status
    intent: Check the API status
    question: Is the TON explorer API up and responding?
  - id: addressParse
    intent: Parse a TON account address
    question: How do I convert a TON address into all its formats?
  phrasing_ops: 4
  slug: top-group-utilities-api
- baseURL: https://tonapi.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Wallet API from TOP Group (The Open Platform) — 6 operation(s) for wallet.
  name: TOP Group (The Open Platform) Wallet API
  phrasing_intents:
  - id: tonConnectProof
    intent: Verify a wallet address and issue a token
    question: How do I prove my wallet address to a dApp?
  - id: getAccountSeqno
    intent: Get a wallet's sequence number
    question: What is the current sequence number of a wallet?
  - id: getWalletInfo
    intent: Get human-friendly wallet information
    question: What is the name and balance of a wallet?
  - id: getWalletsByPublicKey
    intent: Find wallets by public key
    question: Which wallets belong to a public key?
  - id: getWalletsByPublicKeyBulk
    intent: Look up many wallets by public key
    question: Can I resolve a list of public keys to wallets at once?
  - id: emulateMessageToWallet
    intent: Simulate a message to a wallet
    question: What would a wallet's balance be after a message is sent?
  phrasing_ops: 6
  slug: top-group-wallet-api
- baseURL: https://rt.tonapi.io
  baseurl_source: contract
  description: The Webhooks API from TOP Group (The Open Platform) — 15 operation(s) for webhooks.
  name: TOP Group (The Open Platform) Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks have I set up to receive notifications?
  - id: createWebhook
    intent: Create a webhook
    question: How do I create a webhook to receive notifications at my endpoint?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I remove a webhook and all its subscriptions?
  - id: webhookGenerateNewToken
    intent: Rotate a webhook's secret token
    question: How do I rotate the secret token on a webhook?
  - id: webhookBackOnline
    intent: Mark a webhook as back online
    question: How do I tell TONAPI my webhook is ready to receive notifications again?
  - id: getFailureLogs
    intent: Get a webhook's failed delivery logs
    question: Why haven't my webhook notifications been delivered?
  - id: webhookAccountTxSubscribe
    intent: Subscribe a webhook to account transactions
    question: How do I get a webhook to notify me about transactions on specific accounts?
  - id: webhookAccountTxUnsubscribe
    intent: Unsubscribe a webhook from account transactions
    question: How do I stop a webhook from receiving notifications about certain accounts?
  phrasing_ops: 16
  slug: top-group-webhooks-api
artifact_total: 55
asyncapis:
- description: ''
  name: Top Group Tonapi Webhooks
  slug: top-group-tonapi-webhooks
collections:
- collection_type: open
  name: REST api to TON blockchain explorer Accounts API
  slug: open-top-group-accounts-api
- collection_type: open
  name: REST api to TON explorer Accounts Blockchain API
  slug: open-top-group-blockchain-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts Connect API
  slug: open-top-group-connect-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts DNS API
  slug: open-top-group-dns-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts Emulation API
  slug: open-top-group-emulation-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts Events API
  slug: open-top-group-events-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts ExtraCurrency API
  slug: open-top-group-extracurrency-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts Gasless API
  slug: open-top-group-gasless-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts Jettons API
  slug: open-top-group-jettons-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts Lite Server API
  slug: open-top-group-lite-server-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts Migration API
  slug: open-top-group-migration-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts Multisig API
  slug: open-top-group-multisig-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts NFT API
  slug: open-top-group-nft-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts Purchases API
  slug: open-top-group-purchases-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts Rates API
  slug: open-top-group-rates-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts Rewards API
  slug: open-top-group-rewards-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts Staking API
  slug: open-top-group-staking-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts Storage API
  slug: open-top-group-storage-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts Traces API
  slug: open-top-group-traces-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts Usage Stats API
  slug: open-top-group-usage-stats-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts Utilities API
  slug: open-top-group-utilities-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts Wallet API
  slug: open-top-group-wallet-api
- collection_type: open
  name: REST api to TON blockchain explorer Accounts Webhooks API
  slug: open-top-group-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/top-group/capabilities/top-group-capability-edges.yml
  title: TOP Group (The Open Platform) Business Capability Map
  type: CapabilityMap
  url: capabilities/top-group-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/top-group/overlays/top-group-tonapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/top-group-tonapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://top.co
- group: company
  title: ''
  type: About
  url: https://top.co/about
- group: company
  title: ''
  type: Blog
  url: https://top.co/insights
- group: company
  title: ''
  type: Careers
  url: https://top.co/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://top.co/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://top.co/terms-of-use
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tonkeeper
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tonconsole.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tonconsole.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tonconsole.com/tonapi/rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tonconsole.com/tonapi
- group: commercial
  title: ''
  type: Pricing
  url: https://tonconsole.com/tonapi/pricing
- group: start
  title: ''
  type: SignUp
  url: https://tonconsole.com
- group: operate
  title: ''
  type: Support
  url: mailto:support@tonkeeper.com
- group: build
  href: https://artifacts.apis.io/top-group/packages/top-group-packages.yml
  title: ''
  type: Packages
  url: packages/top-group-packages.yml
- group: build
  href: https://artifacts.apis.io/top-group/packages/top-group-packages.yml
  title: ''
  type: SDKs
  url: packages/top-group-packages.yml
- group: agent
  href: https://artifacts.apis.io/top-group/well-known/top-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/top-group-well-known.yml
- group: agent
  href: https://artifacts.apis.io/top-group/mcp/top-group-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/top-group-mcp.yml
- group: agent
  href: https://artifacts.apis.io/top-group/llms/top-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/top-group-llms.txt
- group: design
  href: https://artifacts.apis.io/top-group/conformance/top-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/top-group-conformance.yml
- group: design
  href: https://artifacts.apis.io/top-group/errors/top-group-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/top-group-problem-types.yml
- group: design
  href: https://artifacts.apis.io/top-group/lifecycle/top-group-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/top-group-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.tonconsole.com/tonapi/streaming-api
- group: auth
  href: https://artifacts.apis.io/top-group/authentication/top-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/top-group-authentication.yml
- group: auth
  href: https://artifacts.apis.io/top-group/security/top-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/top-group-domain-security.yml
- group: start
  href: https://artifacts.apis.io/top-group/sandbox/top-group-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/top-group-sandbox.yml
- group: design
  href: https://artifacts.apis.io/top-group/conventions/top-group-conventions.yml
  title: ''
  type: Conventions
  url: conventions/top-group-conventions.yml
- group: operate
  href: https://artifacts.apis.io/top-group/rate-limits/top-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/top-group-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/top-group/asyncapi/top-group-tonapi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/top-group-tonapi-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/top-group/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/top-group/data-model/top-group-data-model.yml
  title: ''
  type: DataModel
  url: data-model/top-group-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/top-group/terms/top-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/top-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/top-group/privacy/top-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/top-group-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/top-group/eligibility/top-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/top-group-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/top-group/data-license/top-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/top-group-data-license.yml
created: '2026-07-17'
description: 'TOP Group (The Open Platform, top.co) is the tech company fueling the Telegram economy, connecting Telegram''s billion-user audience to the TON blockchain through in-house retail products and builder solutions. TOP operates two flagship companies: Wallet in Telegram (100M+ users) and TOP Labs, a venture builder behind 25+ Telegram/TON ecosystem projects including Tonkeeper (acquired 100% in January 2026), TON API, Getgems, STON.fi, Notcoin, and Tribute. Founded by Andrew Rogozov and backed by Ribbit Capital, TOP is the first unicorn in the TON-Telegram ecosystem, valued at $1 billion. Its developer surface centers on TON API (tonapi.io) - the indexed REST, streaming, and webhooks API to the TON blockchain - and the TON Console developer platform (tonconsole.com). Surfaced as a portfolio company of ribbit-capital and enriched by the API Evangelist pipeline.'
graphqls:
- description: 'generated: ''2026-07-21'''
  name: TON API GraphQL
  slug: top-group-tonapi-graphql
image: https://top.co/icon.png
layout: provider
modified: '2026-07-21'
name: TOP Group (The Open Platform)
nav: Providers
network: true
overview: 'TOP Group (The Open Platform) publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Accounts API, Blockchain API, Connect API, and 20 more. Tagged areas include Company, Blockchain, TON, Telegram, and Cryptocurrency.


  The TOP Group (The Open Platform) catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  TOP Group (The Open Platform)''s developer surface includes engineering blog, documentation, API reference, getting-started guide, pricing, signup flow, support, and 30 more developer resources.'
random_paper: 21
rate_limits:
- limit_count: 2
  name: TOP Group (The Open Platform) Rate Limits
  slug: top-group-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: TOP Group (The Open Platform) API Rules
  rule_count: 48
  severity_counts:
    error: 32
    hint: 0
    info: 3
    warn: 13
  slug: top-group-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.56
  coverage:
    artifact_dirs: 35
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 62.2
    discoverability: 66.1
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 91.3
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/top-group/top-group-2026-08-17T082406.png
security:
- kind: authentication
  name: TOP Group (The Open Platform) Authentication
  slug: top-group-authentication
  summary_line: http-bearer/apiKey · 3 schemes
- kind: domain-security
  name: TOP Group (The Open Platform) Domain Security
  slug: top-group-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Inspect a TON account and its activity
  slug: top-group-account-activity
  url: https://artifacts.apis.io/top-group/skills/top-group-account-activity.md
- name: Emulate, send, and track a TON message
  slug: top-group-send-and-track-message
  url: https://artifacts.apis.io/top-group/skills/top-group-send-and-track-message.md
- name: Monitor TON accounts with webhooks
  slug: top-group-webhook-monitoring
  url: https://artifacts.apis.io/top-group/skills/top-group-webhook-monitoring.md
slug: top-group
tags:
- Company
- Blockchain
- TON
- Telegram
- Cryptocurrency
- Wallets
- Web3
- NFT
- Payments
website: https://top.co
---
