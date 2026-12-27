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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Ava Labs Agentic Access
  operation_count: 141
  slug: ava-labs-agentic-access
  summary_line: 141 operations · 11 acting
api_count: 2
apis:
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  conformant_ops: 0
  description: Find information about AVAX supply.
  name: Ava Labs AVAX Supply API
  phrasing_intents:
  - id: getAvaxSupply
    intent: Get AVAX supply information
    question: What is the total AVAX supply and how much is staked?
  phrasing_ops: 1
  slug: ava-labs-avax-supply-api
- baseURL: https://metrics.avax.network
  baseurl_source: contract
  description: Get network level staking and usage metrics.
  name: Ava Labs Chain Metrics API
  phrasing_intents:
  - id: getEvmChainMetrics
    intent: Get on-chain metrics for an EVM chain
    question: How many transactions happened on a given EVM chain last week?
  - id: getEvmChainRollingWindowMetrics
    intent: Get rolling window metrics for an EVM chain
    question: What were the active addresses on a chain over the last hour, day and week?
  - id: getTeleporterMetricsByChain
    intent: Get teleporter metrics for an EVM chain
    question: How many cross-chain teleporter messages went through a chain?
  - id: getICMTimeseries
    intent: Get ICM message counts over time
    question: How many ICM messages went from one blockchain to another each day?
  - id: getICMSummary
    intent: Get ICM message volume rolling metrics
    question: How many ICM messages went from one blockchain to another over the last day?
  - id: getStakingMetrics
    intent: Get staking metrics for a subnet
    question: What is the staking yield on a subnet?
  phrasing_ops: 6
  slug: ava-labs-chain-metrics-api
- baseURL: https://metrics.avax.network
  baseurl_source: contract
  description: Get throughput metrics for a given chain.
  name: Ava Labs Chain Throughput API
  phrasing_intents:
  - id: getActiveSenders
    intent: Count addresses that sent transactions
    question: How many unique senders sent transactions on a chain last month?
  - id: getActiveAddresses
    intent: Count active addresses
    question: How many addresses were active on a chain over a period?
  - id: getGasUsed
    intent: Get total gas consumed
    question: How much gas has been consumed on a chain?
  - id: getTxCount
    intent: Count transactions
    question: How many transactions happened on a chain?
  - id: getAvgGps
    intent: Get average gas per second
    question: How much average gas per second is my chain consuming?
  - id: getMaxGps
    intent: Get maximum gas per second
    question: What is the highest gas per second my chain hit?
  - id: getAvgTps
    intent: Get average transactions per second
    question: How many transactions per second is my chain averaging?
  - id: getMaxTps
    intent: Get maximum transactions per second
    question: What was the highest transaction per second my chain achieved?
  phrasing_ops: 18
  slug: ava-labs-chain-throughput-api
- baseURL: https://metrics.avax.network
  baseurl_source: contract
  description: Get cumulative metrics for a given chain.
  name: Ava Labs Cumulative API
  phrasing_intents:
  - id: getCumulativeAddresses
    intent: Get cumulative addresses on a chain
    question: How many addresses have been created on a chain since a date?
  - id: getCumulativeContracts
    intent: Get cumulative contracts on a chain
    question: How many contracts have been deployed on a chain over time?
  - id: getCumulativeTxCount
    intent: Get cumulative transaction count on a chain
    question: How many transactions have happened on a chain cumulatively?
  - id: getCumulativeDeployers
    intent: Get cumulative deployers on a chain
    question: How many unique deployers have created contracts on a chain?
  phrasing_ops: 4
  slug: ava-labs-cumulative-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Usage metrics and logs for the Data API.
  name: Ava Labs Data API Usage Metrics API
  phrasing_intents:
  - id: getApiUsageMetrics
    intent: Get Data API usage metrics
    question: How many requests has my organization made to the Data API this month?
  - id: getApiLogs
    intent: Get logs for client requests
    question: Where can I see the actual requests my client made to the Data API?
  - id: getSubnetRpcUsageMetrics
    intent: Get Subnet RPC usage metrics
    question: How do I see how much Subnet RPC was used over a time period?
  - id: getRpcUsageMetrics
    intent: Get legacy public Subnet RPC usage metrics
    question: Is the old rpcUsageMetrics endpoint still around, or has it been replaced?
  - id: getPrimaryNetworkRpcUsageMetrics
    intent: Get Primary Network RPC usage metrics
    question: How much RPC usage did the mainnet Primary Network have?
  phrasing_ops: 5
  slug: ava-labs-data-api-usage-metrics-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Find information about balances on EVM-compatible chains, such as the Avalanche C-Chain.
  name: Ava Labs EVM Balances API
  phrasing_intents:
  - id: getNativeBalance
    intent: Get a wallet's native token balance
    question: How much native AVAX or ETH does a wallet hold?
  - id: listErc20Balances
    intent: List a wallet's ERC-20 token balances
    question: Which ERC-20 tokens does a wallet hold and how much of each?
  - id: listErc721Balances
    intent: List a wallet's ERC-721 balances
    question: Which NFTs does a wallet own?
  - id: listErc1155Balances
    intent: List a wallet's ERC-1155 balances
    question: Which multi-token (ERC-1155) balances does a wallet hold?
  - id: listCollectibleBalances
    intent: List a wallet's NFT and multi-token balances
    question: What NFTs and multi-token balances does a wallet hold?
  phrasing_ops: 5
  slug: ava-labs-evm-balances-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  conformant_ops: 2
  description: Find information about blocks on EVM-compatible chains, such as the Avalanche C-Chain.
  name: Ava Labs EVM Blocks API
  phrasing_intents:
  - id: listLatestBlocksAllChains
    intent: List the latest blocks across all EVM chains
    question: What is the most recent block across every EVM chain I can query?
  - id: getLatestBlocks
    intent: List the latest blocks on one EVM chain
    question: How do I see the most recent blocks on a single EVM chain?
  - id: getBlock
    intent: Get details of one block on an EVM chain
    question: What are the details of a specific block on an EVM chain?
  phrasing_ops: 3
  slug: ava-labs-evm-blocks-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  conformant_ops: 4
  description: Find information about indexed EVM-compatible chains, such as the Avalanche C-Chain.
  name: Ava Labs EVM Chains API
  phrasing_intents:
  - id: listAddressChains
    intent: List chains an address participated in
    question: On which EVM chains has a given address sent or received transactions?
  - id: supportedChains
    intent: List supported EVM chains
    question: Which EVM-compatible chains does AvaCloud support?
  - id: getChainInfo
    intent: Get information about an EVM chain
    question: What is the name and chain ID of a supported EVM chain?
  - id: getAddressChains
    intent: Get chains for an address (deprecated)
    question: Is the older endpoint for chains an address participated in still supported?
  - id: listAllLatestTransactions
    intent: List latest transactions across all chains (deprecated)
    question: Is there a deprecated way to see the latest transactions across every supported EVM chain?
  - id: listAllLatestBlocks
    intent: List latest blocks across all chains (deprecated)
    question: Is there a deprecated way to see the latest blocks across every supported EVM chain?
  - id: listChains
    intent: List supported blockchains (Metrics API)
    question: Which blockchains are supported by the Metrics API?
  - id: getChain
    intent: Get information for a supported blockchain (Metrics API)
    question: What details does the Metrics API return for a supported blockchain?
  phrasing_ops: 14
  slug: ava-labs-evm-chains-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Find information about contracts on EVM-compatible chains, such as the Avalanche C-Chain.
  name: Ava Labs EVM Contracts API
  phrasing_intents:
  - id: getContractMetadata
    intent: Get metadata for a contract address
    question: What is the name, symbol and decimals of a token contract?
  phrasing_ops: 1
  slug: ava-labs-evm-contracts-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  conformant_ops: 2
  description: Find information about transactions on EVM-compatible chains, such as the Avalanche C-Chain.
  name: Ava Labs EVM Transactions API
  phrasing_intents:
  - id: listLatestTransactionsAllChains
    intent: List the latest EVM transactions across all chains
    question: What were the most recent transactions across every EVM chain?
  - id: getDeploymentTransaction
    intent: Find the deployment transaction of a smart contract
    question: Which transaction deployed a particular smart contract?
  - id: listContractDeployments
    intent: List contracts deployed by an address
    question: Which smart contracts has a given wallet address deployed?
  - id: listTransfers
    intent: List ERC transfers for a token contract
    question: Which ERC-20, ERC-721 or ERC-1155 transfers happened for a token contract?
  - id: listTransactions
    intent: List all transactions for an address
    question: What transactions has a wallet address had on a chain?
  - id: listNativeTransactions
    intent: List native token transactions for an address
    question: Which native token transfers has an address made on a chain?
  - id: listErc20Transactions
    intent: List ERC-20 transfers for an address
    question: Which ERC-20 token transfers has an address made?
  - id: listErc721Transactions
    intent: List an address's ERC-721 NFT transfers
    question: What NFTs has a wallet received or sent on a chain?
  phrasing_ops: 13
  slug: ava-labs-evm-transactions-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  conformant_ops: 1
  description: The Health Check API from Ava Labs — 2 operation(s) for health check.
  name: Ava Labs Health Check API
  phrasing_intents:
  - id: data-health-check
    intent: Check the v1 data service health
    question: Is the v1 data service up and responding?
  - id: metrics-health-check
    intent: Check the v2 metrics service health
    question: Is the v2 metrics service up?
  phrasing_ops: 2
  slug: ava-labs-health-check-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Find information about Interchain Messaging transactions.
  name: Ava Labs Interchain Messaging API
  phrasing_intents:
  - id: getIcmMessage
    intent: Get an interchain message by ID
    question: How do I look up one interchain message by its teleporter message ID?
  - id: listIcmMessages
    intent: List interchain messages
    question: Which interchain messages were sent from a particular chain?
  - id: listIcmMessagesByAddress
    intent: List interchain messages sent to or from an address
    question: What interchain messages were sent to a given address?
  phrasing_ops: 3
  slug: ava-labs-interchain-messaging-api
- baseURL: https://metrics.avax.network
  baseurl_source: contract
  description: Get network level l1 validator metrics.
  name: Ava Labs L1 Validator Metrics API
  phrasing_intents:
  - id: getTotalL1ValidatorMetrics
    intent: Get a validator metric across all validators
    question: What is the network-wide value of a validator metric?
  - id: getMetricsByValidationId
    intent: Get a validator metric for one validation
    question: How do I see a validator metric for a single validation?
  - id: getMetricsByNodeId
    intent: Get a validator metric for one node
    question: What does a validator node report for a metric?
  - id: getMetricsBySubnetId
    intent: Get a validator metric for one subnet
    question: How do I see a validator metric for a subnet?
  phrasing_ops: 4
  slug: ava-labs-l1-validator-metrics-api
- baseURL: https://metrics.avax.network
  baseurl_source: contract
  description: Looking Glass is a tool that allows users to look up information for future airdrops.
  name: Ava Labs Looking Glass API
  phrasing_intents:
  - id: getNftHoldersByContractAddress
    intent: List holders of an NFT contract
    question: Who owns an NFT contract on a given chain?
  - id: getAddressesByBalanceOverTime
    intent: List addresses that held a token above a threshold
    question: Which addresses held more than a certain amount of a token over a time range?
  - id: getAddressesByBtcbBridged
    intent: List addresses that bridged BTCb over a threshold
    question: Which addresses have bridged more than 100 BTCb on Avalanche?
  - id: getValidatorsByDateRange
    intent: List validator addresses in a subnet
    question: Who ran validators on a subnet during a given time frame?
  - id: compositeQueryV1
    intent: Combine multiple Looking Glass queries
    question: Can I combine several Looking Glass queries into one result?
  - id: compositeQueryV2
    intent: Combine Looking Glass queries (v2)
    question: Is there a v2 endpoint for combining Looking Glass queries?
  phrasing_ops: 6
  slug: ava-labs-looking-glass-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: The Operations API from Ava Labs — 2 operation(s) for operations.
  name: Ava Labs Operations API
  phrasing_intents:
  - id: getOperationResult
    intent: Check a background operation
    question: Has my transaction export job finished?
  - id: postTransactionExportJob
    intent: Export transactions to a file
    question: How do I export transaction data for a date range?
  phrasing_ops: 2
  slug: ava-labs-operations-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: The Primary Network API from Ava Labs — 11 operation(s) for primary network.
  name: Ava Labs Primary Network API
  phrasing_intents:
  - id: getAssetDetails
    intent: Get details of an asset on the X-Chain
    question: What is the name and symbol of an asset on the X-Chain?
  - id: getChainIdsForAddresses
    intent: Find which chains an address has touched
    question: Which chains has a given X-Chain address interacted with?
  - id: getNetworkDetails
    intent: Get validator and delegator stats for a network
    question: What are the validator and delegator statistics for the mainnet?
  - id: listBlockchains
    intent: List blockchains registered on the network
    question: Which blockchains are registered on the network?
  - id: getBlockchainById
    intent: Get details of a registered blockchain
    question: What are the details of a blockchain registered on the network?
  - id: listSubnets
    intent: List subnets registered on the network
    question: Which subnets are registered on the network?
  - id: getSubnetById
    intent: Get details of a registered subnet
    question: What are the details of a subnet registered on the network?
  - id: listValidators
    intent: List validators on the network
    question: Who are the validators on the network?
  phrasing_ops: 11
  slug: ava-labs-primary-network-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Find information about balances on Avalanche's Primary Network Chains - the P-Chain, the X-Chain, and the C-Chain.
  name: Ava Labs Primary Network Balances API
  phrasing_intents:
  - id: getBalancesByAddresses
    intent: Get balances on a primary network chain
    question: How do I check the balances of several addresses on the C-Chain?
  phrasing_ops: 1
  slug: ava-labs-primary-network-balances-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Find information about blocks on Avalanche's Primary Network Chains - the P-Chain, the X-Chain, and the C-Chain.
  name: Ava Labs Primary Network Blocks API
  phrasing_intents:
  - id: getBlockById
    intent: Get a block by height or hash
    question: How do I fetch a block's details by its height on the Primary Network?
  - id: listPrimaryNetworkBlocksByNodeId
    intent: List blocks proposed by a node
    question: Which blocks has a specific node proposed on the Primary Network?
  - id: listLatestPrimaryNetworkBlocks
    intent: List the latest blocks on a Primary Network chain
    question: What are the most recent blocks on the Primary Network?
  phrasing_ops: 3
  slug: ava-labs-primary-network-blocks-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Find information about rewards on Avalanche's Primary Network.
  name: Ava Labs Primary Network Rewards API
  phrasing_intents:
  - id: listPendingPrimaryNetworkRewards
    intent: List pending Primary Network rewards
    question: Which staking rewards are still pending on the Primary Network?
  - id: listHistoricalPrimaryNetworkRewards
    intent: List historical Primary Network rewards
    question: How much staking rewards have I earned on the Primary Network over time?
  phrasing_ops: 2
  slug: ava-labs-primary-network-rewards-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Find information about transactions on Avalanche's Primary Network Chains - the P-Chain, the X-Chain, and the C-Chain.
  name: Ava Labs Primary Network Transactions API
  phrasing_intents:
  - id: getTxByHash
    intent: Get a transaction on the Primary Network
    question: How do I look up a single P-Chain or X-Chain transaction by hash?
  - id: listLatestPrimaryNetworkTransactions
    intent: List latest transactions on a Primary Network chain
    question: What were the latest transactions on the P-Chain or X-Chain?
  - id: listActivePrimaryNetworkStakingTransactions
    intent: List active staking transactions on P-Chain
    question: Which staking transactions are active on the P-Chain for my addresses?
  - id: listAssetTransactions
    intent: List transactions for an asset on the X-Chain
    question: How do I see all transactions for a specific asset on the X-Chain?
  phrasing_ops: 4
  slug: ava-labs-primary-network-transactions-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Find information about utxos on Avalanche's Primary Network Chains - the P-Chain, the X-Chain, and the C-Chain.
  name: Ava Labs Primary Network UTXOs API
  phrasing_intents:
  - id: getUtxosByAddresses
    intent: List UTXOs on a Primary Network chain
    question: Which UTXOs are held by a set of X-Chain or P-Chain addresses on the mainnet?
  - id: getUtxosByAddressesV2
    intent: List UTXOs for many addresses (v2)
    question: Can I query UTXOs for a large number of addresses in one request?
  phrasing_ops: 2
  slug: ava-labs-primary-network-utxos-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Find information about vertices on Avalanche's X-Chain.
  name: Ava Labs Primary Network Vertices API
  phrasing_intents:
  - id: listLatestXChainVertices
    intent: List the latest vertices on the X-Chain
    question: What are the most recent vertices on the X-Chain?
  - id: getVertexByHash
    intent: Get a vertex by hash on the X-Chain
    question: How do I look up a single vertex on the X-Chain by its hash?
  - id: getVertexByHeight
    intent: List vertices at a height on the X-Chain
    question: Which vertices sit at a given height on the X-Chain?
  phrasing_ops: 3
  slug: ava-labs-primary-network-vertices-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Request signatures for a Warp message from Subnet validators
  name: Ava Labs Signature Aggregator API
  phrasing_intents:
  - id: aggregateSignatures
    intent: Aggregate signatures for a Warp message
    question: How do I get a Warp message from a subnet signed off by validators?
  - id: getAggregatedSignatures
    intent: Get aggregated signatures for a Warp message
    question: What signatures were collected for a Warp message on the P-Chain?
  phrasing_ops: 2
  slug: ava-labs-signature-aggregator-api
- baseURL: https://metrics.avax.network
  baseurl_source: contract
  description: Get staking information for a given chain.
  name: Ava Labs Staking Information API
  phrasing_intents:
  - id: getValidatorCount
    intent: Count validators on a subnet
    question: How many validators are on a subnet right now?
  - id: getValidatorWeight
    intent: Get validator weight on a subnet
    question: What is the total validator weight on a subnet?
  - id: getDelegatorCount
    intent: Count delegators on a subnet
    question: How many delegators are on a subnet?
  - id: getDelegatorWeight
    intent: Get delegator weight on a subnet
    question: What is the total delegator weight on a subnet?
  - id: getSubnetValidationPeriod
    intent: Get a subnet's validation period
    question: How long does a subnet validate for?
  - id: getNodeValidationPeriod
    intent: Get a node's validation period
    question: How long is a specific node validating?
  - id: getValidatorCountBySubnetId
    intent: Count validators on a subnet (short path)
    question: Can I get validator count for a subnet using only its ID?
  - id: getValidatorWeightBySubnetId
    intent: Get validator weight on a subnet (short path)
    question: Can I get validator weight for a subnet using only its ID?
  phrasing_ops: 10
  slug: ava-labs-staking-information-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Find information about Teleporter transactions.
  name: Ava Labs Teleporter API
  phrasing_intents:
  - id: getTeleporterMessage
    intent: Get a deprecated teleporter message
    question: How do I look up a teleporter message by its ID?
  - id: listTeleporterMessages
    intent: List deprecated teleporter messages
    question: Which teleporter messages have been sent from a given chain?
  - id: listTeleporterMessagesByAddress
    intent: List deprecated teleporter messages by address
    question: What teleporter messages were sent to or from a given address?
  phrasing_ops: 3
  slug: ava-labs-teleporter-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Manage webhooks and get notified for various onchain activities.
  name: Ava Labs Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Create an EVM activity webhook
    question: How do I get notified when a specific Ethereum address receives funds on C-Chain?
  - id: listWebhooks
    intent: List my webhooks
    question: Which webhooks have I configured for EVM activity?
  - id: getWebhook
    intent: Get a webhook
    question: What URL and status does a particular webhook have?
  - id: deactivateWebhook
    intent: Deactivate a webhook
    question: How do I stop a webhook from sending notifications?
  - id: updateWebhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: generateOrRotateSharedSecret
    intent: Generate or rotate a webhook shared secret
    question: How do I rotate the shared secret on a webhook?
  - id: getSharedSecret
    intent: Get a webhook shared secret
    question: Where can I read the shared secret a webhook uses?
  - id: addAddressesToWebhook
    intent: Add addresses to an EVM activity webhook
    question: How do I start an EVM activity webhook watching a new address?
  phrasing_ops: 10
  slug: ava-labs-webhooks-api
- baseURL: https://api.avax.network/ext/bc
  baseurl_source: declared
  description: The Data API API from Ava Labs — 0 operation(s) for data api.
  name: Ava Labs Data API
  slug: ava-labs-data-api-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: The NFTs API from Ava Labs — 3 operation(s) for nfts.
  name: Ava Labs NF Ts API
  phrasing_intents:
  - id: reindexNft
    intent: Reindex an NFT token's metadata
    question: How do I force a refresh of metadata for one NFT token?
  - id: listTokens
    intent: List tokens on an NFT contract
    question: What tokens are in an NFT collection?
  - id: getTokenDetails
    intent: Get details for one NFT token
    question: What are the attributes of a specific NFT token?
  phrasing_ops: 3
  slug: ava-labs-nfts-api
artifact_total: 64
asyncapis:
- description: ''
  name: Ava Labs Webhooks
  slug: ava-labs-webhooks
collections:
- collection_type: open
  name: Data AVAX Supply API
  slug: open-ava-labs-avax-supply-api
- collection_type: open
  name: Data AVAX Supply Chain Metrics API
  slug: open-ava-labs-chain-metrics-api
- collection_type: open
  name: Data AVAX Supply Chain Throughput API
  slug: open-ava-labs-chain-throughput-api
- collection_type: open
  name: Data AVAX Supply Cumulative API
  slug: open-ava-labs-cumulative-api
- collection_type: open
  name: Data AVAX Supply Data API Usage Metrics API
  slug: open-ava-labs-data-api-usage-metrics-api
- collection_type: open
  name: Data AVAX Supply EVM Balances API
  slug: open-ava-labs-evm-balances-api
- collection_type: open
  name: Data AVAX Supply EVM Blocks API
  slug: open-ava-labs-evm-blocks-api
- collection_type: open
  name: Data AVAX Supply EVM Chains API
  slug: open-ava-labs-evm-chains-api
- collection_type: open
  name: Data AVAX Supply EVM Contracts API
  slug: open-ava-labs-evm-contracts-api
- collection_type: open
  name: Data AVAX Supply EVM Transactions API
  slug: open-ava-labs-evm-transactions-api
- collection_type: open
  name: Data AVAX Supply Health Check API
  slug: open-ava-labs-health-check-api
- collection_type: open
  name: Data AVAX Supply Interchain Messaging API
  slug: open-ava-labs-interchain-messaging-api
- collection_type: open
  name: Data AVAX Supply L1 Validator Metrics API
  slug: open-ava-labs-l1-validator-metrics-api
- collection_type: open
  name: Data AVAX Supply Looking Glass API
  slug: open-ava-labs-looking-glass-api
- collection_type: open
  name: Data AVAX Supply NFTs API
  slug: open-ava-labs-nfts-api
- collection_type: open
  name: Data AVAX Supply Operations API
  slug: open-ava-labs-operations-api
- collection_type: open
  name: Data AVAX Supply platform API
  slug: open-ava-labs-platform-api
- collection_type: open
  name: Data AVAX Supply Primary Network API
  slug: open-ava-labs-primary-network-api
- collection_type: open
  name: Data AVAX Supply Primary Network Balances API
  slug: open-ava-labs-primary-network-balances-api
- collection_type: open
  name: Data AVAX Supply Primary Network Blocks API
  slug: open-ava-labs-primary-network-blocks-api
- collection_type: open
  name: Data AVAX Supply Primary Network Rewards API
  slug: open-ava-labs-primary-network-rewards-api
- collection_type: open
  name: Data AVAX Supply Primary Network Transactions API
  slug: open-ava-labs-primary-network-transactions-api
- collection_type: open
  name: Data AVAX Supply Primary Network UTXOs API
  slug: open-ava-labs-primary-network-utxos-api
- collection_type: open
  name: Data AVAX Supply Primary Network Vertices API
  slug: open-ava-labs-primary-network-vertices-api
- collection_type: open
  name: Data AVAX Supply Signature Aggregator API
  slug: open-ava-labs-signature-aggregator-api
- collection_type: open
  name: Data AVAX Supply Staking Information API
  slug: open-ava-labs-staking-information-api
- collection_type: open
  name: Data AVAX Supply Teleporter API
  slug: open-ava-labs-teleporter-api
- collection_type: open
  name: Data AVAX Supply Webhooks API
  slug: open-ava-labs-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/ava-labs/capabilities/ava-labs-capability-edges.yml
  title: Ava Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/ava-labs-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ava-labs/overlays/ava-labs-platform-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ava-labs-platform-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://avalabs.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.avacloud.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.avacloud.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.avacloud.io/data-api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.avacloud.io/data-api/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ava-labs
- group: company
  title: ''
  type: Blog
  url: https://www.avax.network/blog
- group: start
  title: ''
  type: SignUp
  url: https://avacloud.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.avax.network
- group: operate
  href: https://artifacts.apis.io/ava-labs/changelog/ava-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ava-labs-changelog.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avalabs.org/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avalabs.org/privacy-policy
- group: agent
  href: https://artifacts.apis.io/ava-labs/llms/ava-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ava-labs-llms.txt
- group: build
  href: https://artifacts.apis.io/ava-labs/packages/ava-labs-packages.yml
  title: ''
  type: Packages
  url: packages/ava-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/ava-labs/packages/ava-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/ava-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/ava-labs/cli/ava-labs-cli.yml
  title: ''
  type: CLI
  url: cli/ava-labs-cli.yml
- group: start
  href: https://artifacts.apis.io/ava-labs/sandbox/ava-labs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ava-labs-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/ava-labs/mcp/ava-labs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ava-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ava-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ava-labs/well-known/ava-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ava-labs-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ava-labs/authentication/ava-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ava-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/ava-labs/conventions/ava-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ava-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/ava-labs/errors/ava-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ava-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ava-labs/lifecycle/ava-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ava-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ava-labs/conformance/ava-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ava-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/ava-labs/data-model/ava-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ava-labs-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ava-labs/security/ava-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ava-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ava-labs/agentic-access/ava-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ava-labs-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ava-labs/asyncapi/ava-labs-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ava-labs-webhooks.yml
created: '2026-07-17'
description: 'Ava Labs is the company behind Avalanche, a high-throughput, low-latency smart-contract blockchain platform. Through AvaCloud it ships a public developer surface for building on Avalanche and its L1s (subnets): a Data API (glacier-api.avax.network) for balances, tokens, transactions, blocks, NFTs and Interchain Messaging; a Metrics API for chain performance and staking analytics; a Webhooks API for real-time address-activity events; and standard JSON-RPC access to the Primary Network''s P-Chain, X-Chain and C-Chain. First-party SDKs (AvaCloud SDK for TypeScript, AvalancheJS, AvalancheGo in Go) and the Avalanche-CLI round out the toolchain. This profile was enriched from Ava Labs'' published OpenAPI specs and docs.'
image: https://avatars.githubusercontent.com/u/44277073?v=4
layout: provider
modified: '2026-07-18'
name: Ava Labs
nav: Providers
network: true
overview: 'Ava Labs publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including AVAX Supply API, Chain Metrics API, Chain Throughput API, and 25 more. Tagged areas include Company, Cryptocurrency, Blockchain, Avalanche, and Web3.


  The Ava Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ava Labs'' developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, changelog, CLI, and 24 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Ava Labs API Rules
  rule_count: 62
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 11
  slug: ava-labs-rules
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.2
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 63.4
    developer_ergonomics: 76.2
    discoverability: 73.2
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ava-labs/ava-labs-2026-07-25T201903.png
security:
- kind: authentication
  name: Ava Labs Authentication
  slug: ava-labs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ava Labs Domain Security
  slug: ava-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Monitor addresses with AvaCloud webhooks
  slug: ava-labs-address-webhooks
  url: https://artifacts.apis.io/ava-labs/skills/ava-labs-address-webhooks.md
- name: Pull chain and staking metrics
  slug: ava-labs-chain-metrics
  url: https://artifacts.apis.io/ava-labs/skills/ava-labs-chain-metrics.md
- name: Look up an address's wallet portfolio and history
  slug: ava-labs-wallet-portfolio
  url: https://artifacts.apis.io/ava-labs/skills/ava-labs-wallet-portfolio.md
slug: ava-labs
tags:
- Company
- Cryptocurrency
- Blockchain
- Avalanche
- Web3
- Data API
- Developer Platform
- Infrastructure
website: https://avalabs.org/
---
