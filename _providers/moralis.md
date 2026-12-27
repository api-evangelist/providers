---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Moralis Agentic Access
  operation_count: 154
  slug: moralis-agentic-access
  summary_line: 154 operations · 9 acting
api_count: 1
apis:
- description: REST API for EVM blockchain data (accounts, NFTs, tokens, transactions, etc.).
  name: Moralis EVM Data API
  slug: data-api
- description: REST API for Solana on-chain data (accounts, NFTs, tokens, transactions).
  name: Moralis Solana API
  slug: solana-api
- description: REST API for managing real-time blockchain event streams delivered via webhooks.
  name: Moralis Streams API
  slug: streams
- description: REST API for Sign-In with Ethereum / Solana challenge generation and verification.
  name: Moralis Auth API
  slug: auth-api
- description: Bulk historical and ongoing blockchain dataset exports (Parquet/CSV via S3 / Snowflake share).
  name: Moralis Datashare
  slug: datashare
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Balance API from Moralis — 2 operation(s) for balance.
  name: Moralis Balance API
  phrasing_intents:
  - id: getNativeBalance
    intent: Get a wallet's native token balance
    question: How much ETH does a wallet hold?
  - id: getNativeBalancesForAddresses
    intent: Get native token balances for wallets
    question: What ETH or other native balances do these wallet addresses hold?
  phrasing_ops: 2
  slug: moralis-balance-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Block API from Moralis — 3 operation(s) for block.
  name: Moralis Block API
  phrasing_intents:
  - id: getBlock
    intent: Get a block by hash
    question: What does a specific block contain on Ethereum?
  - id: getLatestBlockNumber
    intent: Get the latest block number
    question: What is the most recent block on a blockchain?
  - id: getDateToBlock
    intent: Find the block closest to a date
    question: Which block was mined closest to a given date?
  phrasing_ops: 3
  slug: moralis-block-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Categories API from Moralis — 1 operation(s) for categories.
  name: Moralis Categories API
  phrasing_intents:
  - id: getTokenCategories
    intent: List ERC20 token categories
    question: Which categories exist for ERC20 tokens?
  phrasing_ops: 1
  slug: moralis-categories-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The DeFi API from Moralis — 3 operation(s) for defi.
  name: Moralis DeFi API
  phrasing_intents:
  - id: getPairPrice
    intent: Get the price of a DEX token pair
    question: What is the current price of a Uniswap V2 token pair?
  - id: getPairReserves
    intent: Get the reserves of a DEX token pair
    question: How much liquidity does a Uniswap V2 pair hold?
  - id: getPairAddress
    intent: Find the pair address for two tokens
    question: What is the LP pair address for two tokens on Uniswap V2?
  phrasing_ops: 3
  slug: moralis-defi-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Discovery API from Moralis — 11 operation(s) for discovery.
  name: Moralis Discovery API
  phrasing_intents:
  - id: getFilteredTokens
    intent: Find tokens matching filters across chains
    question: Which tokens on Ethereum and BSC have high volume and low whale ownership?
  - id: getRisingLiquidityTokens
    intent: Find tokens with rising liquidity
    question: Which tokens are seeing growing liquidity on a chain?
  - id: getBuyingPressureTokens
    intent: List tokens with strong buying activity
    question: Which tokens are showing strong buying pressure?
  - id: getSolidPerformersTokens
    intent: Find consistently performing tokens
    question: Which tokens have solid price and volume performance?
  - id: getExperiencedBuyersTokens
    intent: Find tokens bought by experienced traders
    question: Which tokens are being bought by experienced or high-volume traders?
  - id: getRiskyBetsTokens
    intent: List tokens with high-risk trading activity
    question: Which tokens show high-risk trading activity?
  - id: getBlueChipTokens
    intent: Find established, high-value tokens
    question: Which tokens are established, high-value investments?
  - id: getTopGainersTokens
    intent: Find tokens with the highest price gains
    question: Which tokens have the biggest price increases?
  phrasing_ops: 11
  slug: moralis-discovery-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Entities API from Moralis — 4 operation(s) for entities.
  name: Moralis Entities API
  phrasing_intents:
  - id: searchEntities
    intent: Search blockchain entities, organizations or wallets
    question: Which blockchain entities, organizations or wallets match a search term?
  - id: getEntity
    intent: Get details for a blockchain entity
    question: What is the name, logo and description of a blockchain entity?
  - id: getEntityCategories
    intent: List blockchain entity categories
    question: What categories are entities grouped into on the blockchain?
  - id: getEntitiesByCategory
    intent: List entities in a category
    question: Which entities belong to a particular category?
  phrasing_ops: 4
  slug: moralis-entities-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Get Balance API from Moralis — 1 operation(s) for get balance.
  name: Moralis Get Balance API
  phrasing_intents:
  - id: getWalletTokenBalances
    intent: Get ERC20 token balances for a wallet
    question: What ERC20 balances does a wallet hold?
  phrasing_ops: 1
  slug: moralis-get-balance-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Get Collections API from Moralis — 4 operation(s) for get collections.
  name: Moralis Get Collections API
  phrasing_intents:
  - id: getWalletNFTCollections
    intent: List NFT collections held by a wallet
    question: Which NFT collections does a given wallet own?
  - id: getNFTContractMetadata
    intent: Get metadata for one NFT contract
    question: What is the name, symbol and base URI of an NFT contract?
  - id: getNFTBulkContractMetadata
    intent: Get metadata for many NFT contracts
    question: Can I fetch name and symbol for up to 25 NFT contracts in one call?
  - id: syncNFTContract
    intent: Resync an NFT contract
    question: How do I make an NFT contract's data available after it wasn't synced?
  phrasing_ops: 4
  slug: moralis-get-collections-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Get Floor Price API from Moralis — 3 operation(s) for get floor price.
  name: Moralis Get Floor Price API
  phrasing_intents:
  - id: getNFTFloorPriceByContract
    intent: Get the floor price of an NFT collection
    question: What is the cheapest NFT in a given collection right now?
  - id: getNFTFloorPriceByToken
    intent: Get the floor price of one NFT
    question: What is the floor price of a specific NFT?
  - id: getNFTHistoricalFloorPriceByContract
    intent: Get historical NFT floor prices
    question: How has an NFT collection's floor price changed over time?
  phrasing_ops: 3
  slug: moralis-get-floor-price-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Get Market Data API from Moralis — 11 operation(s) for get market data.
  name: Moralis Get Market Data API
  phrasing_intents:
  - id: getNFTByContractTraits
    intent: Find NFTs in a contract by trait
    question: How do I find NFTs in a contract that match certain traits?
  - id: getNFTTraitsByCollection
    intent: List distinct traits of an NFT collection
    question: What traits do the NFTs in a collection have?
  - id: getNFTTraitsByCollectionPaginate
    intent: List NFT traits with pagination
    question: Can I page through an NFT collection's traits?
  - id: resyncNFTRarity
    intent: Refresh trait and rarity data for an NFT contract
    question: How do I fix outdated trait and rarity data for an NFT collection?
  - id: getNFTTrades
    intent: Get NFT trades for a contract
    question: What NFTs in a contract sold recently?
  - id: getNFTTradesByToken
    intent: Get trades for one NFT token
    question: What is the sale history of a specific NFT?
  - id: getNFTTradesByWallet
    intent: Get NFT trades for a wallet
    question: Which NFTs has a wallet bought or sold?
  - id: getNFTContractSalePrices
    intent: Get NFT sale prices for a contract
    question: What is the highest, lowest and average sale price for an NFT contract?
  phrasing_ops: 11
  slug: moralis-get-market-data-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Get Metadata API from Moralis — 4 operation(s) for get metadata.
  name: Moralis Get Metadata API
  phrasing_intents:
  - id: getNFTMetadata
    intent: Get metadata for an NFT
    question: What is the name, image and attributes of a specific NFT?
  - id: reSyncMetadata
    intent: Resync an NFT's metadata
    question: How do I refresh an NFT's metadata from its token URI?
  - id: getTokenMetadata
    intent: Get ERC20 token metadata
    question: What is the name, symbol and decimals of an ERC20 token?
  - id: getTokenMetadataBySymbol
    intent: Get ERC20 metadata by symbol
    question: What is the contract address and decimals of a token by its symbol?
  phrasing_ops: 4
  slug: moralis-get-metadata-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Get Mutiple NFTs API from Moralis — 1 operation(s) for get mutiple nfts.
  name: Moralis Get Mutiple NFTs API
  phrasing_intents:
  - id: getMultipleNFTs
    intent: Get metadata for several NFTs
    question: How do I fetch metadata for a batch of NFTs in one call?
  phrasing_ops: 1
  slug: moralis-get-mutiple-nfts-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Get NFTs API from Moralis — 2 operation(s) for get nfts.
  name: Moralis Get NFTs API
  phrasing_intents:
  - id: getWalletNFTs
    intent: List NFTs held by a wallet
    question: Which NFTs does a particular wallet hold?
  - id: getContractNFTs
    intent: List NFTs in a collection
    question: What NFTs are in a given collection?
  phrasing_ops: 2
  slug: moralis-get-nfts-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Get Owners API from Moralis — 3 operation(s) for get owners.
  name: Moralis Get Owners API
  phrasing_intents:
  - id: getNFTOwners
    intent: List wallets that own NFTs in a collection
    question: Which wallets hold NFTs from a given contract?
  - id: getNFTTokenIdOwners
    intent: List wallets that own a specific NFT
    question: Who owns a particular token ID in an NFT collection?
  - id: getNFTCollectionStats
    intent: Get summary stats for an NFT collection
    question: How many NFTs, transfers and owners does an NFT collection have?
  phrasing_ops: 3
  slug: moralis-get-owners-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Get Ownership API from Moralis — 1 operation(s) for get ownership.
  name: Moralis Get Ownership API
  phrasing_intents:
  - id: getTokenOwners
    intent: Get major holders of an ERC20 token
    question: Who owns the largest shares of an ERC20 token?
  phrasing_ops: 1
  slug: moralis-get-ownership-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Get Transactions API from Moralis — 2 operation(s) for get transactions.
  name: Moralis Get Transactions API
  phrasing_intents:
  - id: getWalletTokenTransfers
    intent: List ERC20 token transfers for a wallet
    question: What ERC20 tokens has a wallet address received?
  - id: getTokenTransfers
    intent: List ERC20 transfers for a token contract
    question: Which wallets have received a particular ERC20 token?
  phrasing_ops: 2
  slug: moralis-get-transactions-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Get Transfers API from Moralis — 3 operation(s) for get transfers.
  name: Moralis Get Transfers API
  phrasing_intents:
  - id: getWalletNFTTransfers
    intent: List NFT transfers for a wallet
    question: Which NFTs has a wallet received or sent?
  - id: getNFTContractTransfers
    intent: List NFT transfers for a contract
    question: Who owns a particular NFT contract?
  - id: getNFTTransfers
    intent: List transfers of one NFT token
    question: Who has owned a specific NFT over time?
  phrasing_ops: 3
  slug: moralis-get-transfers-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Get Unique Owners API from Moralis — 1 operation(s) for get unique owners.
  name: Moralis Get Unique Owners API
  phrasing_intents:
  - id: getUniqueOwnersByCollection
    intent: List unique owners of an NFT contract
    question: Which wallet addresses own NFTs from a contract?
  phrasing_ops: 1
  slug: moralis-get-unique-owners-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Market Data API from Moralis — 6 operation(s) for market data.
  name: Moralis Market Data API
  phrasing_intents:
  - id: getTopERC20TokensByMarketCap
    intent: List top ERC20 tokens by market cap
    question: Which ERC20 tokens have the highest market cap on Ethereum?
  - id: getTopERC20TokensByPriceMovers
    intent: List top ERC20 tokens by price movers
    question: Which ERC20 tokens are the biggest price gainers and losers?
  - id: getTopNFTCollectionsByMarketCap
    intent: List top NFT collections by market cap
    question: Which NFT collections have the highest market cap?
  - id: getHottestNFTCollectionsByTradingVolume
    intent: List NFT collections by 24-hour volume
    question: Which NFT collections traded the most volume in 24 hours?
  - id: getTopCryptoCurrenciesByMarketCap
    intent: List top cryptocurrencies by market cap
    question: Which cryptocurrencies have the highest market cap?
  - id: getTopCryptoCurrenciesByTradingVolume
    intent: List top cryptocurrencies by 24-hour volume
    question: Which cryptocurrencies traded the most volume in 24 hours?
  phrasing_ops: 6
  slug: moralis-market-data-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The NFT API from Moralis — 28 operation(s) for nft.
  name: Moralis NFT API
  phrasing_intents:
  - id: getWalletNFTs
    intent: List NFTs held by a wallet
    question: Which NFTs does a particular wallet hold?
  - id: getMultipleNFTs
    intent: Get metadata for several NFTs at once
    question: Can I fetch metadata for many NFTs in one request?
  - id: getWalletNFTTransfers
    intent: List NFT transfers for a wallet
    question: Who has sent or received NFTs to/from a wallet?
  - id: getWalletNFTCollections
    intent: List NFT collections held by a wallet
    question: Which NFT collections does a wallet own?
  - id: getContractNFTs
    intent: List all NFTs in a collection
    question: What NFTs make up a given collection?
  - id: getUniqueOwnersByCollection
    intent: Count unique owners of a collection
    question: How many different wallets own NFTs in a collection?
  - id: getNFTOwners
    intent: List wallets that own NFTs in a collection
    question: Which wallets hold a specific NFT in a collection?
  - id: getNFTContractTransfers
    intent: List NFT transfers for a collection
    question: What NFT transfers have happened for a collection?
  phrasing_ops: 28
  slug: moralis-nft-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Resolve Web3 Domain API from Moralis — 4 operation(s) for resolve web3 domain.
  name: Moralis Resolve Web3 Domain API
  phrasing_intents:
  - id: resolveAddress
    intent: Reverse-resolve an ENS name from an address
    question: Which ENS name is registered to an Ethereum address?
  - id: resolveDomain
    intent: Resolve an Unstoppable domain to an address
    question: How do I get the blockchain address behind an Unstoppable domain?
  - id: resolveAddressToDomain
    intent: Find the Unstoppable domain for an address
    question: Which Unstoppable domain is linked to a given address?
  - id: resolveENSDomain
    intent: Resolve an ENS domain to an address
    question: What Ethereum address does an ENS domain point to?
  phrasing_ops: 4
  slug: moralis-resolve-web3-domain-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Token API from Moralis — 35 operation(s) for token.
  name: Moralis Token API
  phrasing_intents:
  - id: getTokenPrice
    intent: Get the price of an ERC20 token
    question: What is the current price of an ERC20 token in USD and the native currency?
  - id: getSwapsByTokenAddress
    intent: List buy and sell swaps for a token
    question: Who is buying and selling a particular ERC20 token?
  - id: getTokenHolders
    intent: Get a summary of a token's holders
    question: How many holders does a token have, and what are the holder trends?
  - id: getHistoricalTokenHolders
    intent: Track a token's holder base over time
    question: How has a token's holder base changed over time?
  - id: getMultipleTokenPrices
    intent: Get prices for many ERC20 tokens at once
    question: Can I fetch the current price of up to 100 tokens in one request?
  - id: getTokenOwners
    intent: Identify major holders of a token
    question: Which wallets hold the most of a given ERC20 token?
  - id: getWalletTokenBalances
    intent: Get a wallet's ERC20 token balances
    question: What ERC20 tokens does a wallet hold, and how many of each?
  - id: getWalletTokenTransfers
    intent: List a wallet's ERC20 token transfers
    question: Which ERC20 tokens has a wallet bought or sold recently?
  phrasing_ops: 35
  slug: moralis-token-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Transaction API from Moralis — 4 operation(s) for transaction.
  name: Moralis Transaction API
  phrasing_intents:
  - id: getWalletTransactions
    intent: List raw native transactions for a wallet
    question: What native transactions has a wallet made, in block number order?
  - id: getWalletTransactionsVerbose
    intent: List decoded native transactions for a wallet
    question: Can I see decoded native transactions for a wallet with function names?
  - id: getTransaction
    intent: Get a transaction by hash
    question: What are the details of a transaction with a given hash?
  - id: getTransactionVerbose
    intent: Get a decoded transaction by hash
    question: Can I see the ABI-decoded details of a transaction?
  phrasing_ops: 4
  slug: moralis-transaction-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Utils API from Moralis — 4 operation(s) for utils.
  name: Moralis Utils API
  phrasing_intents:
  - id: runContractFunction
    intent: Read a contract function
    question: How do I call a read-only function on a smart contract?
  - id: web3ApiVersion
    intent: Check the Web3 API version
    question: Which version of the Moralis Web3 API is currently live?
  - id: endpointWeights
    intent: View endpoint cost and rate limits
    question: What do the rate limits and costs look like for each Moralis API endpoint?
  - id: reviewContracts
    intent: Classify contracts as spam or legitimate
    question: How do I report a suspicious contract as spam?
  phrasing_ops: 4
  slug: moralis-utils-api
- baseURL: https://deep-index.moralis.io/api/v2.2
  baseurl_source: declared
  description: The Wallets API from Moralis — 13 operation(s) for wallets.
  name: Moralis Wallets API
  phrasing_intents:
  - id: getWalletApprovals
    intent: List a wallet's ERC20 token approvals
    question: Which ERC20 contracts has a wallet approved to spend?
  - id: getWalletHistory
    intent: Get a wallet's decoded transaction history
    question: What transactions has a wallet made, decoded and categorized?
  - id: getWalletTokenBalancesPrice
    intent: Get a wallet's token balances with prices
    question: What are a wallet's ERC20 and native token balances worth in USD?
  - id: getWalletNetWorth
    intent: Calculate a wallet's net worth in USD
    question: What is a wallet's total net worth in dollars?
  - id: getDefiSummary
    intent: Summarize a wallet's DeFi activity
    question: What is the total USD value of a wallet's DeFi positions?
  - id: getDefiPositionsByProtocol
    intent: Get a wallet's DeFi positions in one protocol
    question: What positions does a wallet hold in a specific DeFi protocol?
  - id: getDefiPositionsSummary
    intent: Get a wallet's DeFi position summary
    question: What DeFi positions does a wallet hold across all protocols?
  - id: getWalletActiveChains
    intent: List the chains a wallet is active on
    question: On which blockchains has a wallet been active?
  phrasing_ops: 13
  slug: moralis-wallets-api
artifact_total: 130
collections:
- collection_type: open
  name: EVM Balance API
  slug: open-moralis-balance-api
- collection_type: open
  name: EVM Balance Block API
  slug: open-moralis-block-api
- collection_type: open
  name: EVM Balance Categories API
  slug: open-moralis-categories-api
- collection_type: open
  name: EVM Balance DeFi API
  slug: open-moralis-defi-api
- collection_type: open
  name: EVM Balance Discovery API
  slug: open-moralis-discovery-api
- collection_type: open
  name: EVM Balance Entities API
  slug: open-moralis-entities-api
- collection_type: open
  name: EVM API
  slug: open-moralis-evm-api
- collection_type: open
  name: EVM Balance Get Balance API
  slug: open-moralis-get-balance-api
- collection_type: open
  name: EVM Balance Get Collections API
  slug: open-moralis-get-collections-api
- collection_type: open
  name: EVM Balance Get Floor Price API
  slug: open-moralis-get-floor-price-api
- collection_type: open
  name: EVM Balance Get Market Data API
  slug: open-moralis-get-market-data-api
- collection_type: open
  name: EVM Balance Get Metadata API
  slug: open-moralis-get-metadata-api
- collection_type: open
  name: EVM Balance Get Mutiple NFTs API
  slug: open-moralis-get-mutiple-nfts-api
- collection_type: open
  name: EVM Balance Get NFTs API
  slug: open-moralis-get-nfts-api
- collection_type: open
  name: EVM Balance Get Owners API
  slug: open-moralis-get-owners-api
- collection_type: open
  name: EVM Balance Get Ownership API
  slug: open-moralis-get-ownership-api
- collection_type: open
  name: EVM Balance Get Transactions API
  slug: open-moralis-get-transactions-api
- collection_type: open
  name: EVM Balance Get Transfers API
  slug: open-moralis-get-transfers-api
- collection_type: open
  name: EVM Balance Get Unique Owners API
  slug: open-moralis-get-unique-owners-api
- collection_type: open
  name: EVM Balance Market Data API
  slug: open-moralis-market-data-api
- collection_type: open
  name: EVM Balance NFT API
  slug: open-moralis-nft-api
- collection_type: open
  name: EVM Balance Resolve Web3 Domain API
  slug: open-moralis-resolve-web3-domain-api
- collection_type: open
  name: EVM Balance Token API
  slug: open-moralis-token-api
- collection_type: open
  name: EVM Balance Transaction API
  slug: open-moralis-transaction-api
- collection_type: open
  name: EVM Balance Utils API
  slug: open-moralis-utils-api
- collection_type: open
  name: EVM Balance Wallets API
  slug: open-moralis-wallets-api
common:
- group: start
  title: ''
  type: SignUp
  url: https://admin.moralis.com/register
- group: design
  href: https://artifacts.apis.io/moralis/rules/moralis-rules.yml
  title: ''
  type: Spectral
  url: rules/moralis-rules.yml
- group: design
  href: https://artifacts.apis.io/moralis/json-ld/moralis-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/moralis-context.jsonld
- group: design
  href: https://artifacts.apis.io/moralis/vocabulary/moralis-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/moralis-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/moralis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/moralis/data-model/moralis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moralis-data-model.yml
- group: design
  href: https://artifacts.apis.io/moralis/conventions/moralis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moralis-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://moralis.com/security/
- group: design
  href: https://artifacts.apis.io/moralis/errors/moralis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/moralis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/moralis/conformance/moralis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moralis-conformance.yml
- group: other
  href: https://artifacts.apis.io/moralis/overlays/moralis-balance-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/moralis-balance-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/moralis/llms/moralis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moralis-llms.txt
- group: other
  href: https://artifacts.apis.io/moralis/a2a/moralis-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/moralis-a2a.yml
- group: agent
  href: https://artifacts.apis.io/moralis/well-known/moralis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moralis-well-known.yml
- group: other
  href: https://artifacts.apis.io/moralis/hosts/moralis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moralis-hosts.yml
- group: build
  href: https://artifacts.apis.io/moralis/integrations/moralis-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/moralis-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/moralis/vendors/moralis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moralis-vendors.yml
- group: build
  href: https://artifacts.apis.io/moralis/packages/moralis-packages.yml
  title: ''
  type: SDKs
  url: packages/moralis-packages.yml
- group: build
  href: https://artifacts.apis.io/moralis/packages/moralis-packages.yml
  title: ''
  type: Packages
  url: packages/moralis-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moralis.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://moralis.com/contact-support/
- group: auth
  title: ''
  type: Security
  url: https://moralis.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moralis.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://moralis.com/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.moralis.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.moralis.com/get-started/quickstart-guides
- group: docs
  title: ''
  type: Documentation
  url: https://docs.moralis.com/
- group: other
  href: https://artifacts.apis.io/moralis/capabilities/moralis-capability-edges.yml
  title: Moralis Business Capability Map
  type: CapabilityMap
  url: capabilities/moralis-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/moralis/agentic-access/moralis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moralis-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/moralis/security/moralis-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/moralis-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/moralis/security/moralis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moralis-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/moralis/authentication/moralis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moralis-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://moralis.com/blog/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/moralisweb3
- group: company
  title: ''
  type: Website
  url: https://moralis.com/
- group: commercial
  href: https://artifacts.apis.io/moralis/plans/moralis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moralis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/moralis/rate-limits/moralis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moralis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/moralis/finops/moralis-finops.yml
  title: ''
  type: FinOps
  url: finops/moralis-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.moralis.com/llms.txt
- group: other
  href: https://artifacts.apis.io/moralis/compliance/moralis-compliance.yml
  title: ''
  type: Attestations
  url: compliance/moralis-compliance.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.moralis.com/
created: '2026-05-08'
description: Moralis is a Web3 data platform offering REST-based Data APIs for EVM and Solana chains, real-time Streams (webhooks), Datashare exports, and an enterprise Data Indexer. Supports 30+ chains for wallets, analytics, automation, and data pipelines.
finops:
- has_sources: true
  method: generated
  name: Moralis Finops
  primary_unit: ''
  service_category: Web3
  slug: moralis-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moralis.png
json_schemas:
- name: blockDate
  property_count: 6
  slug: moralis-block-date
- name: block
  property_count: 19
  slug: moralis-block
- name: blockTransaction
  property_count: 25
  slug: moralis-block-transaction
- name: blockTransactionVerbose
  property_count: 26
  slug: moralis-block-transaction-verbose
- name: bondingTokensByExchangeResponse
  property_count: 5
  slug: moralis-bonding-tokens-by-exchange-response
- name: categoryCollection
  property_count: 3
  slug: moralis-category-collection
- name: chainListWithSolana
  property_count: 0
  slug: moralis-chain-list-with-solana
- name: contractFloorPrice
  property_count: 6
  slug: moralis-contract-floor-price
- name: ContractsReviewDto
  property_count: 1
  slug: moralis-contracts-review-dto
- name: discoveryTokenLinks
  property_count: 13
  slug: moralis-discovery-token-links
- name: discoveryToken
  property_count: 25
  slug: moralis-discovery-token
- name: discoveryTokens
  property_count: 0
  slug: moralis-discovery-tokens
- name: endpointWeights
  property_count: 4
  slug: moralis-endpoint-weights
- name: ens
  property_count: 1
  slug: moralis-ens
- name: entitiesWithTotalAddressCollection
  property_count: 3
  slug: moralis-entities-with-total-address-collection
- name: entityModelWithAddress
  property_count: 9
  slug: moralis-entity-model-with-address
- name: erc20Categories
  property_count: 1
  slug: moralis-erc20-categories
- name: erc20Metadata
  property_count: 21
  slug: moralis-erc20-metadata
- name: erc20Price
  property_count: 20
  slug: moralis-erc20-price
- name: erc20TokenBalance
  property_count: 9
  slug: moralis-erc20-token-balance
- name: erc20TokenOwnerCollection
  property_count: 5
  slug: moralis-erc20-token-owner-collection
- name: erc20TransactionCollection
  property_count: 4
  slug: moralis-erc20-transaction-collection
- name: GetMultipleNftsDto
  property_count: 3
  slug: moralis-get-multiple-nfts-dto
- name: GetMultipleTokenPricesDto
  property_count: 1
  slug: moralis-get-multiple-token-prices-dto
- name: graduatedTokensByExchangeResponse
  property_count: 5
  slug: moralis-graduated-tokens-by-exchange-response
- name: historicalContractFloorResponse
  property_count: 4
  slug: moralis-historical-contract-floor-response
- name: marketDataERC20Token
  property_count: 0
  slug: moralis-market-data-erc20-token
- name: marketDataERC20TokensByPriceMovers
  property_count: 2
  slug: moralis-market-data-erc20-tokens-by-price-movers
- name: marketDataHottestNFTCollectionByTradingVolume
  property_count: 0
  slug: moralis-market-data-hottest-nftcollection-by-trading-volume
- name: marketDataTopCryptoCurrenciesByMarketCap
  property_count: 0
  slug: moralis-market-data-top-crypto-currencies-by-market-cap
- name: marketDataTopNFTCollectionByMarketCap
  property_count: 0
  slug: moralis-market-data-top-nftcollection-by-market-cap
- name: metadataResync
  property_count: 1
  slug: moralis-metadata-resync
- name: nativeBalance
  property_count: 1
  slug: moralis-native-balance
- name: nativeBalances
  property_count: 0
  slug: moralis-native-balances
- name: newTokensByExchangeResponse
  property_count: 5
  slug: moralis-new-tokens-by-exchange-response
- name: nftCollection
  property_count: 4
  slug: moralis-nft-collection
- name: nftCollectionStat
  property_count: 3
  slug: moralis-nft-collection-stat
- name: nftContractMetadata
  property_count: 20
  slug: moralis-nft-contract-metadata
- name: nftOwnerCollection
  property_count: 5
  slug: moralis-nft-owner-collection
- name: nftOwner
  property_count: 25
  slug: moralis-nft-owner
- name: nft
  property_count: 27
  slug: moralis-nft
- name: nftTransferCollection
  property_count: 6
  slug: moralis-nft-transfer-collection
- name: nftWalletCollections
  property_count: 5
  slug: moralis-nft-wallet-collections
- name: pairStatsResponse
  property_count: 23
  slug: moralis-pair-stats-response
- name: reservesCollection
  property_count: 3
  slug: moralis-reserves-collection
- name: resolve
  property_count: 1
  slug: moralis-resolve
- name: RunContractDto
  property_count: 2
  slug: moralis-run-contract-dto
- name: searchEntitiesResponseCollection
  property_count: 3
  slug: moralis-search-entities-response-collection
- name: soldPrice
  property_count: 6
  slug: moralis-sold-price
- name: tokenExplorerMetrics
  property_count: 0
  slug: moralis-token-explorer-metrics
- name: tokenExplorerTimeFrames
  property_count: 0
  slug: moralis-token-explorer-time-frames
- name: tokenFloorPrice
  property_count: 7
  slug: moralis-token-floor-price
- name: tradeCollection
  property_count: 4
  slug: moralis-trade-collection
- name: traitCollection
  property_count: 4
  slug: moralis-trait-collection
- name: transactionCollection
  property_count: 4
  slug: moralis-transaction-collection
- name: transactionCollectionVerbose
  property_count: 4
  slug: moralis-transaction-collection-verbose
- name: uniqueOwnersByCollection
  property_count: 4
  slug: moralis-unique-owners-by-collection
- name: unstoppableDomain
  property_count: 1
  slug: moralis-unstoppable-domain
- name: WalletInsightResponse
  property_count: 27
  slug: moralis-wallet-insight-response
- name: web3version
  property_count: 1
  slug: moralis-web3version
jsonld:
- class_count: 120
  name: Moralis Context
  property_count: 361
  slug: moralis-context
layout: provider
modified: '2026-05-08'
name: Moralis
nav: Providers
network: true
overview: 'Moralis publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Balance API, Block API, Categories API, and 27 more. Tagged areas include Web3, Blockchain, Data API, Streams, and Indexing.


  The Moralis catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Moralis'' developer surface includes signup flow, support, pricing, changelog, getting-started guide, documentation, authentication, and 34 more developer resources.'
plans:
- name: Moralis Plans Pricing
  plan_count: 5
  slug: moralis-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
  name: Moralis Rate Limits
  slug: moralis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Moralis API Rules
  rule_count: 53
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 12
  slug: moralis-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.74
  coverage:
    artifact_dirs: 35
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 68.0
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 52.4
  previous_composite: 58.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/moralis/moralis-2026-06-20T185806.png
security:
- kind: authentication
  name: Moralis Authentication
  slug: moralis-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Moralis Domain Security
  slug: moralis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Moralis Trust Center
  slug: moralis-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 5
skills:
- name: moralis-discovery-top-gainers-details
  slug: moralis-discovery-top-gainers-details
  url: https://artifacts.apis.io/moralis/skills/moralis-discovery-top-gainers-details.md
- name: moralis-get-collections
  slug: moralis-get-collections
  url: https://artifacts.apis.io/moralis/skills/moralis-get-collections.md
- name: moralis-get-market-data
  slug: moralis-get-market-data
  url: https://artifacts.apis.io/moralis/skills/moralis-get-market-data.md
- name: moralis-nft-wallet-collection
  slug: moralis-nft-wallet-collection
  url: https://artifacts.apis.io/moralis/skills/moralis-nft-wallet-collection.md
- name: moralis-token-price-and-metadata
  slug: moralis-token-price-and-metadata
  url: https://artifacts.apis.io/moralis/skills/moralis-token-price-and-metadata.md
slug: moralis
tags:
- Web3
- Blockchain
- Data API
- Streams
- Indexing
- Ethereum
website: https://moralis.com/
---
