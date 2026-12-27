---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Covalent Agentic Access
  operation_count: 96
  slug: covalent-agentic-access
  summary_line: 96 operations · 10 acting
api_count: 6
apis:
- description: WebSocket channels for Hyperliquid markets including l2Book (wire-equal to the public feed), l2BookDiff (GoldRush-exclusive differential updates), and l4Book (order-level GoldRush-exclusive channel) p
  name: GoldRush Hyperliquid WebSocket API
  slug: goldrush-hyperliquid-websocket-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: Manage ABI definitions used for log and function decoding.
  name: Covalent ABI API
  phrasing_intents:
  - id: listAbis
    intent: List ABIs
    question: Which ABIs have I uploaded for decoding?
  - id: uploadAbi
    intent: Upload an ABI
    question: How do I add a new ABI for decoding events and functions?
  phrasing_ops: 2
  slug: covalent-abi-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: x402-priced data endpoints.
  name: Covalent Data API
  phrasing_intents:
  - id: getX402TokenBalancesForAddress
    intent: Get a wallet's token balances over x402
    question: How much x402 does a wallet hold on a given chain?
  - id: getX402RecentTransactionsForAddress
    intent: Get recent transactions for a wallet over x402
    question: What transactions has a wallet made recently using x402?
  phrasing_ops: 2
  slug: covalent-data-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: Manage destination connections (ClickHouse, Kafka, S3/GCS/R2, Postgres, SQS, Webhook).
  name: Covalent Destinations API
  phrasing_intents:
  - id: listDestinations
    intent: List data destinations
    question: Which destinations are configured for my GoldRush pipelines?
  - id: createDestination
    intent: Create a data destination
    question: How do I send decoded blockchain data to a ClickHouse table?
  - id: getDestination
    intent: Get a data destination
    question: What connection settings are configured on one destination?
  - id: deleteDestination
    intent: Delete a data destination
    question: How do I remove a destination I no longer use?
  phrasing_ops: 4
  slug: covalent-destinations-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: List and search x402 endpoints exposed by GoldRush.
  name: Covalent Discovery API
  phrasing_intents:
  - id: listX402Endpoints
    intent: List all x402 endpoints
    question: Which x402 endpoints are available for micropayments?
  - id: searchX402Endpoints
    intent: Search x402 endpoints
    question: How do I find an x402 endpoint by keyword?
  - id: getX402Endpoint
    intent: Get details for one x402 endpoint
    question: What does a specific x402 endpoint offer?
  phrasing_ops: 3
  slug: covalent-discovery-api
- baseURL: https://hypercore.goldrushdata.com
  baseurl_source: contract
  description: Dispatching POST endpoint for Hyperliquid info types.
  name: Covalent Info API
  phrasing_intents:
  - id: queryHyperliquidInfo
    intent: Query Hyperliquid info
    question: How do I get the clearinghouse state from Hyperliquid?
  phrasing_ops: 1
  slug: covalent-info-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: NFTs held by an address and collection ownership checks.
  name: Covalent NFT API
  phrasing_intents:
  - id: checkOwnershipInNftCollectionForToken
    intent: Check if a wallet owns a specific NFT token
    question: Does a given wallet hold a particular token in an NFT collection?
  - id: checkOwnershipInNftCollection
    intent: Check if a wallet owns any NFT in a collection
    question: Which NFTs in a collection does a wallet own?
  phrasing_ops: 2
  slug: covalent-nft-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: Create, list, update, and delete data pipelines.
  name: Covalent Pipelines API
  phrasing_intents:
  - id: listPipelines
    intent: List data pipelines
    question: Which data pipelines are running on GoldRush?
  - id: createPipeline
    intent: Create a data pipeline
    question: How do I stream blockchain data into ClickHouse or Kafka?
  - id: getPipeline
    intent: Get a data pipeline
    question: What source and destination does a specific pipeline use?
  - id: updatePipeline
    intent: Update a data pipeline
    question: How do I change the source or destination of an existing pipeline?
  - id: deletePipeline
    intent: Delete a data pipeline
    question: How do I remove a data pipeline I no longer need?
  - id: startPipeline
    intent: Start a data pipeline
    question: How do I start a paused data pipeline?
  - id: pausePipeline
    intent: Pause a data pipeline
    question: How do I pause a data pipeline without deleting it?
  phrasing_ops: 7
  slug: covalent-pipelines-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: Transaction lookups by address, block, and time bucket.
  name: Covalent Transactions API
  phrasing_intents:
  - id: getEarliestTransactionsForAddressV3
    intent: Get the first transaction for a wallet
    question: When did a wallet first send or receive a transaction on a chain?
  phrasing_ops: 1
  slug: covalent-transactions-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: Manage SQL transforms applied to decoded events before delivery.
  name: Covalent Transforms API
  phrasing_intents:
  - id: listTransforms
    intent: List SQL transforms
    question: Which SQL transforms are configured for my GoldRush pipelines?
  - id: createTransform
    intent: Create a SQL transform
    question: How do I add a new SQL transform to decode event data before it ships to a destination?
  phrasing_ops: 2
  slug: covalent-transforms-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The check-ownership-in-nft-collection API from Covalent — 1 operation(s) for check-ownership-in-nft-collection.
  name: Covalent Check Ownership In Nft Collection API
  phrasing_intents:
  - id: checkOwnershipInNft
    intent: Check if a wallet owns NFTs in a collection
    question: Does this wallet own any NFTs in a given collection?
  phrasing_ops: 1
  slug: covalent-check-ownership-in-nft-collection-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The check-ownership-in-nft-collection-token API from Covalent — 1 operation(s) for check-ownership-in-nft-collection-token.
  name: Covalent Check Ownership In Nft Collection Token API
  phrasing_intents:
  - id: checkOwnershipInNftForSpecificTokenId
    intent: Check if a wallet owns a specific NFT token
    question: Does this wallet own a particular token in an NFT collection?
  phrasing_ops: 1
  slug: covalent-check-ownership-in-nft-collection-token-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-a-block API from Covalent — 1 operation(s) for get-a-block.
  name: Covalent Get A Block API
  phrasing_intents:
  - id: getBlock
    intent: Get a block by height
    question: How do I fetch a block at a specific height for a chain?
  phrasing_ops: 1
  slug: covalent-get-a-block-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-a-transaction API from Covalent — 1 operation(s) for get-a-transaction.
  name: Covalent Get A Transaction API
  phrasing_intents:
  - id: getTransaction
    intent: Get a transaction with its logs
    question: Can I see the decoded event logs for a transaction?
  phrasing_ops: 1
  slug: covalent-get-a-transaction-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-address-activity API from Covalent — 1 operation(s) for get-address-activity.
  name: Covalent Get Address Activity API
  phrasing_intents:
  - id: getAddressActivity
    intent: Find chains a wallet is active on
    question: Which chains has a given wallet address been active on?
  phrasing_ops: 1
  slug: covalent-get-address-activity-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-all-chain-statuses API from Covalent — 1 operation(s) for get-all-chain-statuses.
  name: Covalent Get All Chain Statuses API
  phrasing_intents:
  - id: getAllChainStatus
    intent: Get the status of all supported chains
    question: Is every chain supported by GoldRush currently up?
  phrasing_ops: 1
  slug: covalent-get-all-chain-statuses-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-all-chains API from Covalent — 1 operation(s) for get-all-chains.
  name: Covalent Get All Chains API
  phrasing_intents:
  - id: getAllChains
    intent: List all supported chains
    question: Which blockchains does GoldRush support?
  phrasing_ops: 1
  slug: covalent-get-all-chains-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-all-transactions-in-a-block API from Covalent — 2 operation(s) for get-all-transactions-in-a-block.
  name: Covalent Get All Transactions In A Block API
  phrasing_intents:
  - id: getTransactionsForBlock
    intent: Get all transactions in a block
    question: How do I see every transaction that happened in a specific block?
  - id: getTransactionsForBlockHash
    intent: Get all transactions for a block hash
    question: Can I fetch a block's transactions from its hash instead of its height?
  phrasing_ops: 2
  slug: covalent-get-all-transactions-in-a-block-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-all-transactions-in-a-block-by-page API from Covalent — 1 operation(s) for get-all-transactions-in-a-block-by-page.
  name: Covalent Get All Transactions In A Block By Page API
  phrasing_intents:
  - id: getTransactionsForBlockByPage
    intent: List transactions in a block, page by page
    question: How do I page through every transaction in a block?
  phrasing_ops: 1
  slug: covalent-get-all-transactions-in-a-block-by-page-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-allchains-balances API from Covalent — 1 operation(s) for get-allchains-balances.
  name: Covalent Get Allchains Balances API
  phrasing_intents:
  - id: getTokenBalances
    intent: Get token balances across chains
    question: Can I get token balances for an address on multiple chains at once?
  phrasing_ops: 1
  slug: covalent-get-allchains-balances-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-allchains-transactions API from Covalent — 1 operation(s) for get-allchains-transactions.
  name: Covalent Get Allchains Transactions API
  phrasing_intents:
  - id: getTransactions
    intent: Get transactions across chains
    question: How do I see transaction activity for several addresses across EVM chains at once?
  phrasing_ops: 1
  slug: covalent-get-allchains-transactions-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-bitcoin-balance-for-address API from Covalent — 1 operation(s) for get-bitcoin-balance-for-address.
  name: Covalent Get Bitcoin Balance For Address API
  phrasing_intents:
  - id: getBitcoinBalanceForWalletAddress
    intent: Get a Bitcoin balance for an address
    question: What is the Bitcoin balance of a non-HD wallet address?
  phrasing_ops: 1
  slug: covalent-get-bitcoin-balance-for-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-bitcoin-balances-for-hd-address API from Covalent — 1 operation(s) for get-bitcoin-balances-for-hd-address.
  name: Covalent Get Bitcoin Balances For Hd Address API
  phrasing_intents:
  - id: getBitcoinHdWalletBalances
    intent: Get balances for a Bitcoin HD wallet
    question: What balances does each child address of my Bitcoin HD wallet hold?
  phrasing_ops: 1
  slug: covalent-get-bitcoin-balances-for-hd-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-block-heights API from Covalent — 1 operation(s) for get-block-heights.
  name: Covalent Get Block Heights API
  phrasing_intents:
  - id: getBlockHeights
    intent: Get block heights for a date range
    question: What block heights were mined on a chain between two dates?
  phrasing_ops: 1
  slug: covalent-get-block-heights-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-earliest-transactions-for-address-v3 API from Covalent — 1 operation(s) for get-earliest-transactions-for-address-v3.
  name: Covalent Get Earliest Transactions For Address V3 API
  phrasing_intents:
  - id: getEarliestTimeBucketTransactionsForAddress
    intent: Get the earliest transactions for a wallet
    question: What were the first transactions involving a wallet address?
  phrasing_ops: 1
  slug: covalent-get-earliest-transactions-for-address-v3-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-erc20-token-transfers-for-address API from Covalent — 1 operation(s) for get-erc20-token-transfers-for-address.
  name: Covalent Get Erc20 Token Transfers For Address API
  phrasing_intents:
  - id: getErc20TransfersForWalletAddress
    intent: Get ERC-20 transfers for an address
    question: How do I see all ERC-20 token transfers in and out of a wallet?
  phrasing_ops: 1
  slug: covalent-get-erc20-token-transfers-for-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-gas-prices API from Covalent — 1 operation(s) for get-gas-prices.
  name: Covalent Get Gas Prices API
  phrasing_intents:
  - id: getGasPrices
    intent: Get real-time gas prices for a chain event
    question: How much gas will a Uniswap V3 swap cost on Ethereum right now?
  phrasing_ops: 1
  slug: covalent-get-gas-prices-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-historical-bitcoin-balance-for-address API from Covalent — 1 operation(s) for get-historical-bitcoin-balance-for-address.
  name: Covalent Get Historical Bitcoin Balance For Address API
  phrasing_intents:
  - id: getHistoricalBitcoinBalanceForWalletAddress
    intent: Get a Bitcoin address's historical balance
    question: How much Bitcoin did an address hold at a past block height?
  phrasing_ops: 1
  slug: covalent-get-historical-bitcoin-balance-for-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-historical-portfolio-value-over-time API from Covalent — 1 operation(s) for get-historical-portfolio-value-over-time.
  name: Covalent Get Historical Portfolio Value Over Time API
  phrasing_intents:
  - id: getHistoricalPortfolioForWalletAddress
    intent: Get a wallet's historical portfolio value
    question: How has a wallet's portfolio value changed over time?
  phrasing_ops: 1
  slug: covalent-get-historical-portfolio-value-over-time-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-historical-token-balances-for-address API from Covalent — 1 operation(s) for get-historical-token-balances-for-address.
  name: Covalent Get Historical Token Balances For Address API
  phrasing_intents:
  - id: getHistoricalTokenBalancesForWalletAddress
    intent: Get a wallet's token balances at a past block
    question: How do I see how many tokens a wallet held on a past day?
  phrasing_ops: 1
  slug: covalent-get-historical-token-balances-for-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-historical-token-prices API from Covalent — 1 operation(s) for get-historical-token-prices.
  name: Covalent Get Historical Token Prices API
  phrasing_intents:
  - id: getTokenPrices
    intent: Get historical token prices
    question: What was the price of a token over a date range?
  phrasing_ops: 1
  slug: covalent-get-historical-token-prices-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-log-events-by-contract-address API from Covalent — 1 operation(s) for get-log-events-by-contract-address.
  name: Covalent Get Log Events By Contract Address API
  phrasing_intents:
  - id: getLogEventsByAddress
    intent: Get log events from a contract address
    question: How do I see every event log a contract address has emitted?
  phrasing_ops: 1
  slug: covalent-get-log-events-by-contract-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-log-events-by-topic-hash API from Covalent — 1 operation(s) for get-log-events-by-topic-hash.
  name: Covalent Get Log Events By Topic Hash API
  phrasing_intents:
  - id: getLogEventsByTopicHash
    intent: Get all log events for a topic hash
    question: How do I find every log event that emits a particular topic hash on a chain?
  phrasing_ops: 1
  slug: covalent-get-log-events-by-topic-hash-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-logs API from Covalent — 1 operation(s) for get-logs.
  name: Covalent Get Logs API
  phrasing_intents:
  - id: getLogs
    intent: Get event logs for a contract
    question: How do I get the latest event logs for a contract on a chain?
  phrasing_ops: 1
  slug: covalent-get-logs-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-native-token-balance API from Covalent — 1 operation(s) for get-native-token-balance.
  name: Covalent Get Native Token Balance API
  phrasing_intents:
  - id: getNativeTokenBalance
    intent: Get a wallet's native token balance
    question: What is the native token balance of an EVM wallet?
  phrasing_ops: 1
  slug: covalent-get-native-token-balance-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-nfts-for-address API from Covalent — 1 operation(s) for get-nfts-for-address.
  name: Covalent Get Nfts For Address API
  phrasing_intents:
  - id: getNftsForAddress
    intent: List NFTs held by an address
    question: Which NFTs does a wallet hold on a chain?
  phrasing_ops: 1
  slug: covalent-get-nfts-for-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-paginated-transactions-for-address-v3 API from Covalent — 1 operation(s) for get-paginated-transactions-for-address-v3.
  name: Covalent Get Paginated Transactions For Address V3 API
  phrasing_intents:
  - id: getTransactionsForAddressV3
    intent: Get a wallet's transactions across chains
    question: How do I see all the transactions a wallet made on a chain?
  phrasing_ops: 1
  slug: covalent-get-paginated-transactions-for-address-v3-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-pool-spot-prices API from Covalent — 1 operation(s) for get-pool-spot-prices.
  name: Covalent Get Pool Spot Prices API
  phrasing_intents:
  - id: getPoolSpotPrices
    intent: Get spot prices for a pool
    question: What is the current spot price of the tokens in a Uniswap V2 or V3 pool?
  phrasing_ops: 1
  slug: covalent-get-pool-spot-prices-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-recent-transactions-for-address-v3 API from Covalent — 1 operation(s) for get-recent-transactions-for-address-v3.
  name: Covalent Get Recent Transactions For Address V3 API
  phrasing_intents:
  - id: getRecentTransactionsForAddress
    intent: Get recent transactions for a wallet
    question: What are the latest transactions involving a wallet address?
  phrasing_ops: 1
  slug: covalent-get-recent-transactions-for-address-v3-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-resolved-address-for-registered-address API from Covalent — 1 operation(s) for get-resolved-address-for-registered-address.
  name: Covalent Get Resolved Address For Registered Address API
  phrasing_intents:
  - id: getResolvedAddress
    intent: Resolve a domain name to an address
    question: How do I turn an ENS name into an Ethereum address?
  phrasing_ops: 1
  slug: covalent-get-resolved-address-for-registered-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-time-bucket-transactions-for-address-v3 API from Covalent — 1 operation(s) for get-time-bucket-transactions-for-address-v3.
  name: Covalent Get Time Bucket Transactions For Address V3 API
  phrasing_intents:
  - id: getTimeBucketTransactionsForAddress
    intent: Get a wallet's transactions for a 15-minute bucket
    question: How do I see all transactions for a wallet in a 15-minute time window?
  phrasing_ops: 1
  slug: covalent-get-time-bucket-transactions-for-address-v3-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-token-approvals-for-address API from Covalent — 1 operation(s) for get-token-approvals-for-address.
  name: Covalent Get Token Approvals For Address API
  phrasing_intents:
  - id: getApprovals
    intent: List token approvals for a wallet
    question: Which token contracts has a wallet approved to spend?
  phrasing_ops: 1
  slug: covalent-get-token-approvals-for-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-token-balances-for-address API from Covalent — 1 operation(s) for get-token-balances-for-address.
  name: Covalent Get Token Balances For Address API
  phrasing_intents:
  - id: getTokenBalancesForWalletAddress
    intent: Get token balances for an address
    question: How much ETH and ERC20 token balance does an address hold?
  phrasing_ops: 1
  slug: covalent-get-token-balances-for-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-token-holders-as-of-any-block-height-v2 API from Covalent — 1 operation(s) for get-token-holders-as-of-any-block-height-v2.
  name: Covalent Get Token Holders As Of Any Block Height V2 API
  phrasing_intents:
  - id: getTokenHoldersV2ForTokenAddress
    intent: List holders of an ERC20 or ERC721 token
    question: Who holds a token right now?
  phrasing_ops: 1
  slug: covalent-get-token-holders-as-of-any-block-height-v2-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-transaction-summary-for-address API from Covalent — 1 operation(s) for get-transaction-summary-for-address.
  name: Covalent Get Transaction Summary For Address API
  phrasing_intents:
  - id: getTransactionSummary
    intent: Summarize a wallet's transaction activity
    question: How many transactions has a wallet done on a chain?
  phrasing_ops: 1
  slug: covalent-get-transaction-summary-for-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-transactions-for-bitcoin-address API from Covalent — 1 operation(s) for get-transactions-for-bitcoin-address.
  name: Covalent Get Transactions For Bitcoin Address API
  phrasing_intents:
  - id: getTransactionsForBtcAddress
    intent: Get a Bitcoin address's transaction history
    question: What transactions has a Bitcoin address received and sent?
  phrasing_ops: 1
  slug: covalent-get-transactions-for-bitcoin-address-api
- baseURL: https://streaming.goldrush.dev
  baseurl_source: declared
  description: Single GraphQL endpoint serving queries and subscriptions.
  name: Covalent Graph QL API
  phrasing_intents:
  - id: executeStreamingGraphQLOperation
    intent: Run a streaming GraphQL query over WebSocket
    question: How do I get live OHLCV data for a token over WebSocket?
  phrasing_ops: 1
  slug: covalent-graph-ql-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: Native, ERC20, ERC721, ERC1155, and historical token balances.
  name: Covalent Balances API
  phrasing_intents:
  - id: getTokenBalancesForAddress
    intent: Get native and ERC20 balances for an address
    question: What does a wallet hold across all chains?
  - id: getNativeTokenBalanceForAddress
    intent: Get an address's native token balance
    question: How much ETH does a wallet hold?
  - id: getHistoricalTokenBalancesForAddress
    intent: Get an address's balances at a past block
    question: What did a wallet hold at a past block height?
  - id: getHistoricalPortfolioValueOverTime
    intent: Get an address's portfolio value over time
    question: How has a wallet's portfolio value changed over time?
  - id: getErc20TokenTransfersForAddress
    intent: Get ERC20 transfers for an address
    question: Which ERC20 tokens has an address received or sent?
  - id: getTokenHoldersAsOfBlockHeight
    intent: List token holders at a past block height
    question: Who held a token at a past block height?
  phrasing_ops: 6
  slug: covalent-balances-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: Token approvals across ERC20 and NFT contracts.
  name: Covalent Security API
  phrasing_intents:
  - id: getTokenApprovalsForAddress
    intent: List token approvals for a wallet
    question: Which tokens has a wallet approved to spend?
  phrasing_ops: 1
  slug: covalent-security-api
artifact_total: 112
asyncapis:
- description: Real-time blockchain data from GoldRush (Covalent) delivered over a single WebSocket endpoint that speaks the GraphQL over WebSocket protocol (`graphql-transport-ws`, the protocol implemented by the `
  name: GoldRush Streaming API
  slug: covalent-asyncapi
collections:
- collection_type: postman
  name: GoldRush Foundational ABI API
  slug: postman-covalent-abi-api
- collection_type: postman
  name: GoldRush Foundational ABI Balances API
  slug: postman-covalent-balances-api
- collection_type: postman
  name: GoldRush Foundational ABI Base API
  slug: postman-covalent-base-api
- collection_type: postman
  name: GoldRush Foundational ABI Bitcoin API
  slug: postman-covalent-bitcoin-api
- collection_type: postman
  name: GoldRush Foundational ABI Cross-Chain API
  slug: postman-covalent-cross-chain-api
- collection_type: postman
  name: GoldRush Foundational ABI Data API
  slug: postman-covalent-data-api
- collection_type: postman
  name: GoldRush Foundational ABI Destinations API
  slug: postman-covalent-destinations-api
- collection_type: postman
  name: GoldRush Foundational ABI Discovery API
  slug: postman-covalent-discovery-api
- collection_type: postman
  name: GoldRush Foundational ABI GraphQL API
  slug: postman-covalent-graphql-api
- collection_type: postman
  name: GoldRush Foundational ABI Info API
  slug: postman-covalent-info-api
- collection_type: postman
  name: GoldRush Foundational ABI NFT API
  slug: postman-covalent-nft-api
- collection_type: postman
  name: GoldRush Foundational ABI Pipelines API
  slug: postman-covalent-pipelines-api
- collection_type: postman
  name: GoldRush Foundational ABI Pricing API
  slug: postman-covalent-pricing-api
- collection_type: postman
  name: GoldRush Foundational ABI Queries API
  slug: postman-covalent-queries-api
- collection_type: postman
  name: GoldRush Foundational ABI Security API
  slug: postman-covalent-security-api
- collection_type: postman
  name: GoldRush Foundational ABI Transactions API
  slug: postman-covalent-transactions-api
- collection_type: postman
  name: GoldRush Foundational ABI Transforms API
  slug: postman-covalent-transforms-api
- collection_type: open
  name: GoldRush Foundational ABI API
  slug: open-covalent-abi-api
- collection_type: open
  name: GoldRush Foundational ABI Balances API
  slug: open-covalent-balances-api
- collection_type: open
  name: GoldRush Foundational ABI Base API
  slug: open-covalent-base-api
- collection_type: open
  name: GoldRush Foundational ABI Bitcoin API
  slug: open-covalent-bitcoin-api
- collection_type: open
  name: GoldRush Foundational ABI Cross-Chain API
  slug: open-covalent-cross-chain-api
- collection_type: open
  name: GoldRush Foundational ABI Data API
  slug: open-covalent-data-api
- collection_type: open
  name: GoldRush Foundational ABI Destinations API
  slug: open-covalent-destinations-api
- collection_type: open
  name: GoldRush Foundational ABI Discovery API
  slug: open-covalent-discovery-api
- collection_type: open
  name: GoldRush Foundational API
  slug: open-covalent-foundational-api
- collection_type: open
  name: GoldRush Foundational ABI GraphQL API
  slug: open-covalent-graphql-api
- collection_type: open
  name: GoldRush Hyperliquid Info API
  slug: open-covalent-hyperliquid-info-api
- collection_type: open
  name: GoldRush Foundational ABI Info API
  slug: open-covalent-info-api
- collection_type: open
  name: GoldRush Foundational ABI NFT API
  slug: open-covalent-nft-api
- collection_type: open
  name: GoldRush Pipeline API
  slug: open-covalent-pipeline-api
- collection_type: open
  name: GoldRush Foundational ABI Pipelines API
  slug: open-covalent-pipelines-api
- collection_type: open
  name: GoldRush Foundational ABI Pricing API
  slug: open-covalent-pricing-api
- collection_type: open
  name: GoldRush Foundational ABI Queries API
  slug: open-covalent-queries-api
- collection_type: open
  name: GoldRush Foundational ABI Security API
  slug: open-covalent-security-api
- collection_type: open
  name: GoldRush Streaming API
  slug: open-covalent-streaming-api
- collection_type: open
  name: GoldRush Foundational ABI Transactions API
  slug: open-covalent-transactions-api
- collection_type: open
  name: GoldRush Foundational ABI Transforms API
  slug: open-covalent-transforms-api
- collection_type: open
  name: GoldRush x402 API
  slug: open-covalent-x402-api
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.covalenthq.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.covalenthq.com/privacy-policy
- group: design
  href: https://artifacts.apis.io/covalent/rules/covalent-rules.yml
  title: ''
  type: Spectral
  url: rules/covalent-rules.yml
- group: design
  href: https://artifacts.apis.io/covalent/rules/covalent-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/covalent-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/covalent/rules/covalent-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/covalent-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/covalent/vocabulary/covalent-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/covalent-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/covalent/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/covalent/data-model/covalent-data-model.yml
  title: ''
  type: DataModel
  url: data-model/covalent-data-model.yml
- group: build
  href: https://artifacts.apis.io/covalent/cli/covalent-cli.yml
  title: ''
  type: CLI
  url: cli/covalent-cli.yml
- group: operate
  href: https://artifacts.apis.io/covalent/changelog/covalent-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/covalent-changelog.yml
- group: design
  href: https://artifacts.apis.io/covalent/errors/covalent-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/covalent-problem-types.yml
- group: design
  href: https://artifacts.apis.io/covalent/conformance/covalent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/covalent-conformance.yml
- group: other
  href: https://artifacts.apis.io/covalent/overlays/covalent-abi-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/covalent-abi-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/covalent/llms/covalent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/covalent-llms.txt
- group: other
  href: https://artifacts.apis.io/covalent/a2a/covalent-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/covalent-a2a.yml
- group: agent
  href: https://artifacts.apis.io/covalent/mcp/covalent-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/covalent-mcp.yml
- group: agent
  href: https://artifacts.apis.io/covalent/well-known/covalent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/covalent-well-known.yml
- group: other
  href: https://artifacts.apis.io/covalent/hosts/covalent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/covalent-hosts.yml
- group: other
  href: https://artifacts.apis.io/covalent/vendors/covalent-vendors.yml
  title: ''
  type: Vendors
  url: vendors/covalent-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://goldrush.dev/docs/goldrush-foundational-api/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://goldrush.dev/chains/
- group: other
  href: https://artifacts.apis.io/covalent/capabilities/covalent-capability-edges.yml
  title: Covalent Business Capability Map
  type: CapabilityMap
  url: capabilities/covalent-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/covalent/overview
- group: agent
  href: https://artifacts.apis.io/covalent/agentic-access/covalent-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/covalent-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/covalent/security/covalent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/covalent-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/covalent/authentication/covalent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/covalent-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/covalent-hq
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Covalent_HQ
- group: build
  title: ''
  type: GitHub
  url: https://github.com/covalenthq
- group: company
  title: Covalent Homepage
  type: Website
  url: https://www.covalenthq.com
- group: company
  title: GoldRush Homepage
  type: Website
  url: https://goldrush.dev
- group: start
  title: GoldRush Documentation
  type: Portal
  url: https://goldrush.dev/docs/
- group: docs
  title: Foundational API Reference
  type: Documentation
  url: https://goldrush.dev/docs/api-reference/foundational-api/
- group: docs
  title: Streaming API Reference
  type: Documentation
  url: https://goldrush.dev/docs/api-reference/streaming-api/
- group: docs
  title: Pipeline API Reference
  type: Documentation
  url: https://goldrush.dev/docs/api-reference/pipeline-api/
- group: docs
  title: Hyperliquid API Reference
  type: Documentation
  url: https://goldrush.dev/docs/api-reference/hyperliquid/
- group: operate
  title: GoldRush Changelog
  type: ChangeLog
  url: https://goldrush.dev/docs/changelog
- group: company
  title: GoldRush Blog
  type: Blog
  url: https://goldrush.dev/blog/
- group: operate
  title: GoldRush Status
  type: StatusPage
  url: https://status.goldrush.dev
- group: commercial
  title: GoldRush Pricing
  type: Pricing
  url: https://goldrush.dev/pricing/
- group: start
  title: GoldRush Platform Dashboard
  type: Login
  url: https://goldrush.dev/platform/
- group: operate
  title: GoldRush Support
  type: Support
  url: https://goldrush.dev/support/
- group: docs
  title: Supported Chains
  type: Documentation
  url: https://goldrush.dev/chains/
- group: docs
  title: GoldRush Guides
  type: Documentation
  url: https://goldrush.dev/guides/
- group: other
  title: GoldRush Case Studies
  type: CaseStudies
  url: https://goldrush.dev/case-studies/
- group: docs
  title: GoldRush for AI Agents
  type: Documentation
  url: https://goldrush.dev/agents/
- group: build
  title: GoldRush JavaScript/TypeScript Client SDK
  type: SDKs
  url: https://www.npmjs.com/package/@covalenthq/client-sdk
- group: build
  title: GoldRush Go SDK
  type: SDKs
  url: https://github.com/covalenthq/covalent-api-sdk-go
- group: build
  title: GoldRush MCP Server (archived; superseded by CLI native MCP)
  type: SDKs
  url: https://github.com/covalenthq/goldrush-mcp-server
- group: build
  title: GoldRush Agent Skills
  type: SDKs
  url: https://github.com/covalenthq/goldrush-agent-skills
- group: build
  title: GoldRush CLI
  type: CLI
  url: https://www.npmjs.com/package/@covalenthq/goldrush-cli
- group: build
  title: GoldRush Kit (React components, archived)
  type: SDKs
  url: https://github.com/covalenthq/goldrush-kit
- group: build
  title: Covalent AI Agent SDK (Zero-Employee Enterprise, archived)
  type: SDKs
  url: https://github.com/covalenthq/ai-agent-sdk
- group: build
  title: GoldRush Enhanced Spam Lists (ERC20 and NFT)
  type: Tools
  url: https://github.com/covalenthq/goldrush-enhanced-spam-lists
- group: build
  title: Refiner — block specimen processing framework
  type: Tools
  url: https://github.com/covalenthq/refiner
- group: build
  title: bsp-agent — block specimen producer
  type: Tools
  url: https://github.com/covalenthq/bsp-agent
- group: build
  title: bsp-geth — go-ethereum modified for block specimens
  type: Tools
  url: https://github.com/covalenthq/bsp-geth
- group: auth
  title: Authentication — Bearer Token
  type: Authentication
  url: https://goldrush.dev/docs/api-reference/foundational-api/authentication
- group: operate
  title: Rate Limits
  type: RateLimits
  url: https://goldrush.dev/docs/api-reference/foundational-api/rate-limits
- group: commercial
  href: https://artifacts.apis.io/covalent/plans/covalent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/covalent-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/covalent/rate-limits/covalent-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/covalent-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/covalent/finops/covalent-finops.yml
  title: ''
  type: FinOps
  url: finops/covalent-finops.yml
- group: commercial
  title: Plans
  type: Plans
  url: https://goldrush.dev/pricing/
- group: auth
  title: Authentication
  type: Authentication
  url: ''
- group: docs
  title: Supported Chains
  type: Documentation
  url: ''
- group: design
  href: https://artifacts.apis.io/covalent/vocabulary/covalent-vocabulary.json
  title: GoldRush API Vocabulary
  type: Vocabulary
  url: vocabulary/covalent-vocabulary.json
- group: auth
  title: Compliance
  type: Compliance
  url: ''
description: Covalent provides multi-chain blockchain data infrastructure, published as the GoldRush APIs. Its API covers token balances, transactions, transfers, ABIs, NFTs, DeFi positions and cross-chain queries across supported networks, including Bitcoin and Hyperliquid.
examples:
- key_count: 2
  name: Covalent Balances Example
  slug: covalent-balances-example
- key_count: 2
  name: Covalent Cross Chain Activity Example
  slug: covalent-cross-chain-activity-example
- key_count: 2
  name: Covalent Hyperliquid Info Example
  slug: covalent-hyperliquid-info-example
finops:
- has_sources: true
  method: derived
  name: Covalent Finops
  primary_unit: subscription
  service_category: ''
  slug: covalent-finops
  template: false
graphqls:
- description: Real-time blockchain events via GraphQL over WebSockets with sub-second latency. Includes one-shot queries (OHLCV pairs and tokens, token search, top trader wallets, wallet PnL by token) and live subs
  name: Covalent GraphQL API
  slug: covalent-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/covalent.png
json_schemas:
- name: GoldRush Balance
  property_count: 0
  slug: covalent-balance
- name: GraphQLRequest
  property_count: 3
  slug: covalent-graph-qlrequest
- name: GraphQLResponse
  property_count: 2
  slug: covalent-graph-qlresponse
- name: GoldRush Transaction
  property_count: 0
  slug: covalent-transaction
jsonld:
- class_count: 0
  name: Covalent Context
  property_count: 9
  slug: covalent-context
layout: provider
mcp_servers:
- description: Remote MCP server at goldrush.dev.
  name: Covalent MCP Server
  slug: covalent-mcp-yml
modified: '2026-09-15'
name: Covalent
nav: Providers
network: true
overview: 'Covalent publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 49 APIs, including ABI API, Data API, Destinations API, and 46 more. Tagged areas include Blockchain, Web3, Multi-Chain, Data Infrastructure, and Cryptocurrency.


  The Covalent catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Covalent''s developer surface includes CLI, changelog, getting-started guide, API reference, authentication, GitHub presence, developer portal, and 57 more developer resources.'
plans:
- name: Covalent Plans Pricing
  plan_count: 5
  slug: covalent-plans-pricing
- name: Covalent Price Estimates
  plan_count: 0
  slug: covalent-price-estimates
random_paper: 20
rate_limits:
- limit_count: 4
  name: Covalent Rate Limits
  slug: covalent-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Covalent — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: covalent-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Covalent — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: covalent-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Covalent API Rules
  rule_count: 55
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 8
  slug: covalent-rules
score:
  band: exemplar
  composite: 68.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.0
  coverage:
    artifact_dirs: 44
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 71.0
    developer_ergonomics: 88.8
    discoverability: 90.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 89.6
      derived: 0
      marker_coverage: 79.2
      total: 48
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/covalent/covalent-2026-06-20T175115.png
security:
- kind: authentication
  name: Covalent Authentication
  slug: covalent-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Covalent Domain Security
  slug: covalent-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: covalent-abi-management
  slug: covalent-abi-management
  url: https://artifacts.apis.io/covalent/skills/covalent-abi-management.md
- name: covalent-create-and-get-destination
  slug: covalent-create-and-get-destination
  url: https://artifacts.apis.io/covalent/skills/covalent-create-and-get-destination.md
- name: covalent-create-and-start-pipeline
  slug: covalent-create-and-start-pipeline
  url: https://artifacts.apis.io/covalent/skills/covalent-create-and-start-pipeline.md
slug: covalent
tags:
- Blockchain
- Web3
- Multi-Chain
- Data Infrastructure
- Cryptocurrency
- DeFi
- NFT
- Hyperliquid
- Gold Rush
- AI Agents
- Real-Time
- Ethereum
website: https://www.covalenthq.com
---
