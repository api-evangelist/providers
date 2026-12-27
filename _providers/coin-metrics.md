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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    pagination_ratio: partial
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
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Coin Metrics Agentic Access
  operation_count: 203
  slug: coin-metrics-agentic-access
  summary_line: 203 operations · 3 acting
api_count: 2
apis:
- description: Unified Coin Metrics API v4 providing market data, blockchain metrics, and indexes.
  name: Coin Metrics API
  slug: coin-metrics-api
- baseURL: https://api.coinmetrics.io/v4
  baseurl_source: declared
  description: Endpoints for creating async jobs for blockchain entities.
  name: Coin Metrics Blockchain Explorer Job API
  phrasing_intents:
  - id: putBlockchainJobAccountBalances
    intent: Get account balances at a point in time
    question: How do I get the balances of specific accounts on a blockchain at a given height or time?
  - id: putBlockchainJobBalanceUpdates
    intent: Get balance updates over a time or block range
    question: How do I get balance changes for accounts between two block heights?
  - id: putBlockchainJobTransactions
    intent: Get transaction details for transaction IDs
    question: How do I fetch the details of specific transactions by their IDs?
  phrasing_ops: 3
  slug: coin-metrics-blockchain-explorer-job-api
- baseURL: https://api.coinmetrics.io/v4
  baseurl_source: declared
  description: Blockchain metadata endpoints
  name: Coin Metrics Blockchain Metadata API
  phrasing_intents:
  - id: getBlockchainMetadataLocations
    intent: List blockchain metadata locations
    question: Which locations can I tag blockchain entities in?
  - id: getBlockchainMetadataOwners
    intent: List blockchain metadata owners
    question: Who owns the blockchain metadata entries?
  - id: getBlockchainMetadataTags
    intent: List blockchain metadata tags
    question: What tags are available for blockchain metadata?
  - id: getBlockchainMetadataEntities
    intent: Find entities tagged with a tag
    question: Which blockchain entities carry a given tag?
  phrasing_ops: 4
  slug: coin-metrics-blockchain-metadata-api
- baseURL: https://api.coinmetrics.io/v4
  baseurl_source: declared
  description: 'Catalog of available for your `api_key` data.<br/> Use the [Full catalog](#tag/Full-catalog) endpoints for the full list of supported by Coin Metrics data. <br/>DEPRECATED: See https://coinmetrics.io/'
  name: Coin Metrics Catalog API
  phrasing_intents:
  - id: getCatalogAssets
    intent: List assets and their metrics
    question: Which assets and metrics does Coin Metrics cover?
  - id: getCatalogMetrics
    intent: List deprecated asset metrics
    question: Is the old /catalog/metrics endpoint still supported?
  - id: getCatalogAssetMetrics
    intent: List metrics available for assets
    question: Which metrics are available for Bitcoin and Ethereum?
  - id: getCatalogExchangeMetrics
    intent: List metrics available for exchanges
    question: Which metrics are available for a given exchange?
  - id: getCatalogExchangeAssetMetrics
    intent: List metrics available for exchange-asset pairs
    question: Which metrics are available for BTC/USD on Binance?
  - id: getCatalogPairMetrics
    intent: List metrics available for asset pairs
    question: Which metrics are available for BTC/USD and ETH/USDT?
  - id: getCatalogInstitutionMetrics
    intent: List metrics available for institutions
    question: Which metrics are available for institutions?
  - id: getCatalogExchanges
    intent: List exchanges and their markets
    question: Which exchanges are available and what markets do they list?
  phrasing_ops: 31
  slug: coin-metrics-catalog-api
- baseURL: https://api.coinmetrics.io/v4
  baseurl_source: declared
  description: Catalog of available for your `api_key` data.<br/> Use the [Full catalog V2](#tag/Full-catalog-v2) endpoints for the full list of supported by Coin Metrics data.
  name: Coin Metrics Catalog v2 API
  phrasing_intents:
  - id: getCatalogV2AssetMetrics
    intent: List metrics available for assets
    question: Which metrics are available for a given cryptocurrency?
  - id: getCatalogV2ExchangeMetrics
    intent: List metrics available for exchanges
    question: What metrics are available for a particular exchange?
  - id: getCatalogV2ExchangeAssetMetrics
    intent: List metrics available for exchange-asset pairs
    question: Which metrics exist for a specific exchange and asset pair?
  - id: getCatalogV2ExchangePairMetrics
    intent: List exchange-pair metrics and their data ranges
    question: Which metrics are available for Bitcoin spot pairs on exchange-pairs?
  - id: getCatalogV2PairMetrics
    intent: List asset pair metrics and their data ranges
    question: Which metrics cover the BTC/USD spot pair?
  - id: getCatalogV2InstitutionMetrics
    intent: List institution metrics and their data ranges
    question: Which metrics exist for institutions such as BlackRock?
  - id: getCatalogV2MarketTrades
    intent: List markets with trade data
    question: Which markets have trade data available?
  - id: getCatalogV2MarketCandles
    intent: List markets with candles and their data ranges
    question: Which markets support candles and for how long?
  phrasing_ops: 31
  slug: coin-metrics-catalog-v2-api
- baseURL: https://api.coinmetrics.io/v4
  baseurl_source: declared
  description: Endpoints for working with chain monitor data.
  name: Coin Metrics Chain Monitor tools API
  phrasing_intents:
  - id: getTxTracker
    intent: Track Bitcoin transaction status
    question: How do I see whether a Bitcoin transaction has been confirmed?
  phrasing_ops: 1
  slug: coin-metrics-chain-monitor-tools-api
- baseURL: https://api.coinmetrics.io/v4
  baseurl_source: declared
  description: Endpoints for getting the snapshots of various constituents
  name: Coin Metrics Constituent Snapshots API
  phrasing_intents:
  - id: getConstituentSnapshotsAssetMetrics
    intent: Get how an asset metric is made up
    question: Which exchanges make up a token's volume metric?
  phrasing_ops: 1
  slug: coin-metrics-constituent-snapshots-api
- baseURL: https://api.coinmetrics.io/v4
  baseurl_source: declared
  description: Endpoints for getting the timeframes of various constituents
  name: Coin Metrics Constituent Timeframes API
  phrasing_intents:
  - id: getConstituentTimeframesAssetMetrics
    intent: List timeframes for an asset metric's constituents
    question: Which exchanges make up a token's volume metric over time?
  phrasing_ops: 1
  slug: coin-metrics-constituent-timeframes-api
- baseURL: https://api.coinmetrics.io/v4
  baseurl_source: declared
  description: Endpoints for fetching full blockchain entities.
  name: Coin Metrics Full blockchain entities v2 API
  phrasing_intents:
  - id: getBlockchainV2FullBlock
    intent: Get a full blockchain block with all txns
    question: How do I see every transaction and balance update in a single block?
  - id: getBlockchainV2FullTransaction
    intent: Get a full transaction with balance updates
    question: How do I see the full balance updates for one transaction?
  - id: getBlockchainV2FullTransactionForBlock
    intent: Get a transaction from a specific block
    question: How do I see a transaction's balance updates within one particular block?
  phrasing_ops: 3
  slug: coin-metrics-full-blockchain-entities-v2-api
- baseURL: https://api.coinmetrics.io/v4
  baseurl_source: declared
  description: The Full catalog returns the full range of data that is supported by Coin Metrics across all our products.<br/> If you are a client looking to understand the data that is available for your API key an
  name: Coin Metrics Full catalog API
  phrasing_intents:
  - id: getCatalogAllAssets
    intent: List all supported assets
    question: Which assets does Coin Metrics support?
  - id: getCatalogAllMetrics
    intent: List deprecated asset metrics catalog
    question: Is the old /catalog-all/metrics endpoint deprecated?
  - id: getCatalogAllAssetMetrics
    intent: List metrics available for each asset
    question: Which metrics can I pull for Bitcoin?
  - id: getCatalogAllExchangeMetrics
    intent: List metrics available per exchange
    question: Which metrics can I pull per exchange?
  - id: getCatalogAllExchangeAssetMetrics
    intent: List metrics available per exchange-asset pair
    question: What metrics exist for each exchange-asset pair?
  - id: getCatalogAllPairMetrics
    intent: List metrics available per trading pair
    question: Which metrics are available for a given trading pair?
  - id: getCatalogAllInstitutionMetrics
    intent: List metrics available per institution
    question: What metrics exist for each institution?
  - id: getCatalogAllExchanges
    intent: List supported exchanges
    question: Which exchanges does Coin Metrics support?
  phrasing_ops: 31
  slug: coin-metrics-full-catalog-api
- baseURL: https://api.coinmetrics.io/v4
  baseurl_source: declared
  description: The Full catalog returns the full range of data that is supported by Coin Metrics across all our products.<br/> If you are a client looking to understand the data that is available for your API key an
  name: Coin Metrics Full catalog v2 API
  phrasing_intents:
  - id: getCatalogAllV2BlockchainAccounts
    intent: List blockchain accounts assets with data ranges
    question: Which blockchain accounts have balance update data available?
  - id: getCatalogAllV2BlockchainBalanceUpdates
    intent: List blockchain balance update assets with data ranges
    question: Which assets support blockchain balance updates?
  - id: getCatalogAllV2BlockchainRebasingChanges
    intent: List blockchain rebasing change assets with data ranges
    question: Which assets have rebasing change data?
  - id: getCatalogAllV2BlockchainBlocks
    intent: List blockchain block assets with data ranges
    question: Which assets have block data available?
  - id: getCatalogAllV2ProtocolMetrics
    intent: List protocol metrics for chains and markets
    question: Which metrics are available for a DeFi protocol on a given chain?
  - id: getCatalogAllV2BlockchainTransactions
    intent: List blockchain transaction assets with data ranges
    question: Which assets have transaction data?
  - id: getCatalogAllV2AssetMetrics
    intent: List asset metrics with data ranges
    question: Which metrics are available for a given asset?
  - id: getCatalogAllV2ExchangeMetrics
    intent: List exchange metrics with data ranges
    question: Which metrics are available for a given exchange?
  phrasing_ops: 31
  slug: coin-metrics-full-catalog-v2-api
- baseURL: https://api.coinmetrics.io/v4
  baseurl_source: declared
  description: Jobs API endpoints
  name: Coin Metrics Jobs API
  phrasing_intents:
  - id: getJobById
    intent: Get a job by ID
    question: How do I check the details of a job I submitted?
  phrasing_ops: 1
  slug: coin-metrics-jobs-api
- baseURL: https://api.coinmetrics.io/v4
  baseurl_source: declared
  description: Endpoints for fetching lists of blockchain entities.
  name: Coin Metrics List of blockchain entities v2 API
  phrasing_intents:
  - id: getBlockchainV2ListOfBlocks
    intent: List blocks of a blockchain asset
    question: What blocks were mined on a blockchain in a time window?
  - id: getBlockchainV2ListOfAccounts
    intent: List accounts and balances on a blockchain
    question: Which accounts hold a particular cryptocurrency and what are their balances?
  - id: getBlockchainV2ListOfSubAccounts
    intent: List sub-accounts and balances on a blockchain
    question: What sub-accounts exist under a main account on a blockchain?
  - id: getBlockchainV2ListOfTransactions
    intent: List transactions on a blockchain
    question: Which transactions moved a cryptocurrency in a time window?
  - id: getBlockchainV2ListOfBalanceUpdates
    intent: List balance updates on a blockchain
    question: When did a blockchain account's balance change and by how much?
  - id: getBlockchainV2ListOfRebasingChanges
    intent: List rebasing changes on a blockchain
    question: What rebasing changes happened on a rebasing cryptocurrency?
  - id: getBlockchainV2ListOfBalanceUpdatesForAccount
    intent: List balance updates for one account
    question: How has a specific account's balance changed over time?
  phrasing_ops: 7
  slug: coin-metrics-list-of-blockchain-entities-v2-api
- baseURL: https://api.coinmetrics.io/v4
  baseurl_source: declared
  description: Profile endpoints
  name: Coin Metrics Profile API
  phrasing_intents:
  - id: getAssetProfiles
    intent: Get profile data for assets
    question: What is the supply cap of a cryptocurrency?
  - id: getNetworkProfiles
    intent: Get profile data for networks
    question: What is the profile data for a blockchain network?
  phrasing_ops: 2
  slug: coin-metrics-profile-api
- baseURL: https://api.coinmetrics.io/v4
  baseurl_source: declared
  description: Metadata information of entities supported by Coin Metrics.
  name: Coin Metrics Reference Data API
  phrasing_intents:
  - id: getReferenceDataAssets
    intent: List cryptocurrency assets
    question: Which cryptocurrencies does Coin Metrics cover?
  - id: getReferenceDataExchanges
    intent: List cryptocurrency exchanges
    question: Which exchanges are tracked for crypto data?
  - id: getReferenceDataMarkets
    intent: List cryptocurrency markets
    question: What trading pairs are available for a given asset?
  - id: getReferenceDataIndexes
    intent: List cryptocurrency indexes
    question: What crypto indexes are available?
  - id: getReferenceDataProtocols
    intent: List DeFi protocols and markets
    question: Which DeFi protocols and their markets are tracked?
  - id: getReferenceDataPairs
    intent: List cryptocurrency pairs
    question: What asset pairs are available for crypto data?
  - id: getReferenceDataAssetMetrics
    intent: List metrics available per asset
    question: Which metrics can I pull for a cryptocurrency?
  - id: getReferenceDataExchangeMetrics
    intent: List exchange metrics metadata
    question: Which metrics can I run on crypto exchanges?
  phrasing_ops: 13
  slug: coin-metrics-reference-data-api
- baseURL: https://api.coinmetrics.io/v4
  baseurl_source: declared
  description: Security Master endpoints
  name: Coin Metrics Security Master API
  phrasing_intents:
  - id: getSecurityMasterAssets
    intent: List all assets in the security master
    question: What metadata is available for every asset in the security master?
  - id: getSecurityMasterMarkets
    intent: List markets offered in the security master
    question: Which spot, options and futures markets are available in the security master?
  phrasing_ops: 2
  slug: coin-metrics-security-master-api
- baseURL: https://api.coinmetrics.io/v4
  baseurl_source: declared
  description: Taxonomy endpoints
  name: Coin Metrics Taxonomy API
  phrasing_intents:
  - id: getTaxonomyAssets
    intent: Look up asset classification taxonomy
    question: Which sector and subsector does a given asset belong to?
  phrasing_ops: 1
  slug: coin-metrics-taxonomy-api
- baseURL: https://api.coinmetrics.io/v4
  baseurl_source: declared
  description: Taxonomy Metadata endpoints
  name: Coin Metrics Taxonomy Metadata API
  phrasing_intents:
  - id: getTaxonomyMetadataAssets
    intent: Get asset taxonomy metadata
    question: What asset taxonomy metadata is available for a given time range?
  phrasing_ops: 1
  slug: coin-metrics-taxonomy-metadata-api
- baseURL: https://api.coinmetrics.io/v4
  baseurl_source: declared
  description: WebSocket endpoints for getting a real-time stream of metrics, market data, indexes and other time series data.
  name: Coin Metrics Timeseries stream API
  phrasing_intents:
  - id: getTimeseriesStreamAssetMetrics
    intent: Stream real-time metrics for assets
    question: How do I get real-time price and volume metrics for Bitcoin and Ethereum?
  - id: getTimeseriesStreamMarketTrades
    intent: Stream real-time trades for markets
    question: How do I get live trades for a futures market?
  - id: getTimeseriesStreamMarketLiquidations
    intent: Stream real-time liquidations for markets
    question: How do I get live liquidation data for a futures market?
  - id: getTimeseriesStreamMarketOpenInterest
    intent: Stream real-time open interest for markets
    question: How do I get live open interest for a futures market?
  - id: getTimeseriesStreamMarketContractPrices
    intent: Stream contract prices for markets
    question: How do I get the index and mark price for a futures market?
  - id: getTimeseriesStreamMarketOrderbooks
    intent: Stream real-time orderbooks for markets
    question: How do I get live orderbook snapshots and updates for a market?
  - id: getTimeseriesStreamMarketQuotes
    intent: Stream real-time quotes for markets
    question: How do I get live bid-ask quotes for a market?
  - id: getTimeseriesStreamAssetQuotes
    intent: Stream real-time quotes for assets
    question: How do I get live quotes for BTC and ETH on a WebSocket?
  phrasing_ops: 11
  slug: coin-metrics-timeseries-stream-api
- baseURL: https://api.coinmetrics.io/v4
  baseurl_source: declared
  description: Endpoints for fetching metrics, market data, indexes and other time series data.
  name: Coin Metrics Time Series API
  phrasing_intents:
  - id: getTimeseriesAssetMetrics
    intent: Get time series metrics for assets
    question: Can I pull daily volume for Bitcoin and Ethereum over a date range?
  - id: getTimeseriesExchangeMetrics
    intent: Get time series metrics for exchanges
    question: Can I get daily exchange volume for Coinbase and Binance?
  - id: getTimeseriesExchangeAssetMetrics
    intent: Get exchange-asset time series metrics
    question: How has BTC volume traded on Coinbase changed over time?
  - id: getTimeseriesExchangePairMetrics
    intent: Get time series metrics for exchange-pairs
    question: What is the hourly volume of BTC/USDT on Binance over time?
  - id: getTimeseriesMarketMetrics
    intent: Get time series metrics for markets
    question: How has spot volume on a single market moved over time?
  - id: getTimeseriesPairMetrics
    intent: Get time series metrics for asset pairs
    question: Can I get hourly metrics for an asset pair like BTC/USD across all exchanges?
  - id: getTimeseriesPairCandles
    intent: Get candlesticks for asset pairs
    question: Can I get hourly candles for BTC/USD?
  - id: getTimeseriesProtocolMetrics
    intent: Get time series metrics for DeFi protocols
    question: Can I get daily metrics for Aave on Ethereum?
  phrasing_ops: 28
  slug: coin-metrics-time-series-api
artifact_total: 52
asyncapis:
- description: WebSocket streaming surface of the Coin Metrics API v4, derived from the published OpenAPI 3.0.2 definition (timeseries-stream tag). Real-time streams of metrics, market trades, quotes, order books, c
  name: Coin Metrics Timeseries Stream API
  slug: coin-metrics-timeseries-stream-asyncapi
collections:
- collection_type: open
  name: Coin Metrics API v4 Blockchain Explorer Job API
  slug: open-coin-metrics-blockchain-explorer-job-api
- collection_type: open
  name: Coin Metrics API v4 Blockchain Explorer Job Blockchain Metadata API
  slug: open-coin-metrics-blockchain-metadata-api
- collection_type: open
  name: Coin Metrics API v4 Blockchain Explorer Job Catalog API
  slug: open-coin-metrics-catalog-api
- collection_type: open
  name: Coin Metrics API v4 Blockchain Explorer Job Catalog v2 API
  slug: open-coin-metrics-catalog-v2-api
- collection_type: open
  name: Coin Metrics API v4 Blockchain Explorer Job Chain Monitor tools API
  slug: open-coin-metrics-chain-monitor-tools-api
- collection_type: open
  name: Coin Metrics API v4 Blockchain Explorer Job Constituent Snapshots API
  slug: open-coin-metrics-constituent-snapshots-api
- collection_type: open
  name: Coin Metrics API v4 Blockchain Explorer Job Constituent Timeframes API
  slug: open-coin-metrics-constituent-timeframes-api
- collection_type: open
  name: Coin Metrics API v4 Blockchain Explorer Job Full blockchain entities v2 API
  slug: open-coin-metrics-full-blockchain-entities-v2-api
- collection_type: open
  name: Coin Metrics API v4 Blockchain Explorer Job Full catalog API
  slug: open-coin-metrics-full-catalog-api
- collection_type: open
  name: Coin Metrics API v4 Blockchain Explorer Job Full catalog v2 API
  slug: open-coin-metrics-full-catalog-v2-api
- collection_type: open
  name: Coin Metrics API v4 Blockchain Explorer Job Jobs API
  slug: open-coin-metrics-jobs-api
- collection_type: open
  name: Coin Metrics API v4 Blockchain Explorer Job List of blockchain entities v2 API
  slug: open-coin-metrics-list-of-blockchain-entities-v2-api
- collection_type: open
  name: Coin Metrics API v4 Blockchain Explorer Job Profile API
  slug: open-coin-metrics-profile-api
- collection_type: open
  name: Coin Metrics API v4 Blockchain Explorer Job Reference Data API
  slug: open-coin-metrics-reference-data-api
- collection_type: open
  name: Coin Metrics API v4 Blockchain Explorer Job Security Master API
  slug: open-coin-metrics-security-master-api
- collection_type: open
  name: Coin Metrics API v4 Blockchain Explorer Job Taxonomy API
  slug: open-coin-metrics-taxonomy-api
- collection_type: open
  name: Coin Metrics API v4 Blockchain Explorer Job Taxonomy Metadata API
  slug: open-coin-metrics-taxonomy-metadata-api
- collection_type: open
  name: Coin Metrics API v4 Blockchain Explorer Job Timeseries API
  slug: open-coin-metrics-timeseries-api
- collection_type: open
  name: Coin Metrics API v4 Blockchain Explorer Job Timeseries stream API
  slug: open-coin-metrics-timeseries-stream-api
common:
- group: design
  href: https://artifacts.apis.io/coin-metrics/rules/coin-metrics-rules.yml
  title: ''
  type: Spectral
  url: rules/coin-metrics-rules.yml
- group: design
  href: https://artifacts.apis.io/coin-metrics/json-ld/coin-metrics-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coin-metrics-context.jsonld
- group: design
  href: https://artifacts.apis.io/coin-metrics/vocabulary/coin-metrics-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coin-metrics-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/coin-metrics/changelog/coin-metrics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coin-metrics-changelog.yml
- group: other
  href: https://artifacts.apis.io/coin-metrics/hosts/coin-metrics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coin-metrics-hosts.yml
- group: build
  href: https://artifacts.apis.io/coin-metrics/integrations/coin-metrics-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coin-metrics-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coin-metrics/vendors/coin-metrics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coin-metrics-vendors.yml
- group: other
  href: https://artifacts.apis.io/coin-metrics/capabilities/coin-metrics-capability-edges.yml
  title: Coin Metrics Business Capability Map
  type: CapabilityMap
  url: capabilities/coin-metrics-capability-edges.yml
- group: other
  title: Talos
  type: ParentCompany
  url: https://apis.io/providers/talos/
- group: other
  href: https://artifacts.apis.io/coin-metrics/overlays/coin-metrics-timeseries-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coin-metrics-timeseries-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/coin-metrics/security/coin-metrics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coin-metrics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/coin-metrics/agentic-access/coin-metrics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coin-metrics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coin-metrics/authentication/coin-metrics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coin-metrics-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://coinmetrics.io/
- group: start
  title: ''
  type: Portal
  url: https://docs.coinmetrics.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coinmetrics.io/access-our-data/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coinmetrics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coinmetrics
- group: company
  title: ''
  type: Blog
  url: https://coinmetrics.io/insights/
- group: commercial
  title: ''
  type: Pricing
  url: https://coinmetrics.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coinmetrics.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coinmetrics.io/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://coinmetrics.io/contact/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coinmetrics.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.coinmetrics.io/api/v4
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.coinmetrics.io/getting-started
- group: docs
  href: https://artifacts.apis.io/coin-metrics/openapi/_original/coin-metrics-api-v4-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/coin-metrics-api-v4-openapi.json
- group: build
  href: https://artifacts.apis.io/coin-metrics/packages/coin-metrics-packages.yml
  title: ''
  type: Packages
  url: packages/coin-metrics-packages.yml
- group: build
  href: https://artifacts.apis.io/coin-metrics/packages/coin-metrics-packages.yml
  title: ''
  type: SDKs
  url: packages/coin-metrics-packages.yml
- group: build
  title: ''
  type: Python SDK
  url: https://pypi.org/project/coinmetrics-api-client/
- group: agent
  href: https://artifacts.apis.io/coin-metrics/llms/coin-metrics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coin-metrics-llms.txt
- group: agent
  href: https://artifacts.apis.io/coin-metrics/mcp/coin-metrics-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/coin-metrics-mcp.yml
- group: design
  href: https://artifacts.apis.io/coin-metrics/conformance/coin-metrics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coin-metrics-conformance.yml
- group: design
  href: https://artifacts.apis.io/coin-metrics/errors/coin-metrics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coin-metrics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coin-metrics/lifecycle/coin-metrics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coin-metrics-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.coinmetrics.io/access-our-data/api#backward-compatibility
- group: operate
  href: https://artifacts.apis.io/coin-metrics/rate-limits/coin-metrics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coin-metrics-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/coin-metrics/sandbox/coin-metrics-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/coin-metrics-sandbox.yml
- group: design
  href: https://artifacts.apis.io/coin-metrics/conventions/coin-metrics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coin-metrics-conventions.yml
- group: design
  href: https://artifacts.apis.io/coin-metrics/data-model/coin-metrics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coin-metrics-data-model.yml
- group: agent
  href: https://artifacts.apis.io/coin-metrics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/coin-metrics/asyncapi/coin-metrics-timeseries-stream-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/coin-metrics-timeseries-stream-asyncapi.yml
coverage:
  checked: '2026-12-08'
  detail: OpenAPI spec at https://kb.talostrading.com/coinmetrics/openapi.json redirects to a login page, blocking unauthenticated access.
  evidence:
  - status: 302
    url: https://kb.talostrading.com/coinmetrics/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-21'
description: 'Coin Metrics is a Boston-based crypto financial intelligence provider founded in 2017, selling institutional-grade cryptoasset network (on-chain) data, exchange market data (trades, quotes, order books, candles, derivatives), CMBI indexes, reference rates, and reference/security-master data. Everything is delivered through a single documented API v4 - REST at api.coinmetrics.io/v4 and WebSocket streaming at wss://api.coinmetrics.io/v4 as paid, API-key products - plus a free, keyless Community API at community-api.coinmetrics.io/v4 under a CC BY-NC 4.0 license, with flat files, Python and R clients, and Google Sheets as additional delivery channels. A complete OpenAPI 3.0.2 definition is published on the docs site. Coin Metrics is now part of Talos: coinmetrics.io 301-redirects to talos.com/our-solutions/data/overview, while docs.coinmetrics.io and the api/community-api hosts remain live under the Coin Metrics brand.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coin-metrics.png
json_schemas:
- name: BlockchainJobAccountBalancesRequest
  property_count: 5
  slug: coin-metrics-blockchain-job-account-balances-request
- name: BlockchainJobBalanceUpdatesRequest
  property_count: 8
  slug: coin-metrics-blockchain-job-balance-updates-request
- name: BlockchainJobTransactionsRequest
  property_count: 2
  slug: coin-metrics-blockchain-job-transactions-request
jsonld:
- class_count: 120
  name: Coin Metrics Context
  property_count: 109
  slug: coin-metrics-context
layout: provider
modified: '2026-07-22'
name: Coin Metrics
nav: Providers
network: true
overview: 'Coin Metrics publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Blockchain Explorer Job API, Blockchain Metadata API, Catalog API, and 17 more. Tagged areas include Finance, Market Data, Cryptocurrency, Blockchain, and On-Chain Data.


  The Coin Metrics catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Coin Metrics'' developer surface includes changelog, authentication, developer portal, documentation, engineering blog, pricing, support, and 35 more developer resources.'
random_paper: 29
rate_limits:
- limit_count: 6
  name: Coin Metrics Rate Limits
  slug: coin-metrics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Coin Metrics API Rules
  rule_count: 61
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 10
  slug: coin-metrics-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.6
      score: 11.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.68
  coverage:
    artifact_dirs: 40
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 79.0
    developer_ergonomics: 48.3
    discoverability: 66.1
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 44.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coin-metrics/coin-metrics-2026-07-22T202257.png
security:
- kind: authentication
  name: Coin Metrics Authentication
  slug: coin-metrics-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Coin Metrics Domain Security
  slug: coin-metrics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: discover-available-coin-metrics-data
  slug: coin-metrics-discover-available-data
  url: https://artifacts.apis.io/coin-metrics/skills/coin-metrics-discover-available-data.md
- name: fetch-asset-metric-timeseries
  slug: coin-metrics-fetch-asset-metrics
  url: https://artifacts.apis.io/coin-metrics/skills/coin-metrics-fetch-asset-metrics.md
- name: stream-real-time-market-data-over-websocket
  slug: coin-metrics-stream-market-data
  url: https://artifacts.apis.io/coin-metrics/skills/coin-metrics-stream-market-data.md
slug: coin-metrics
tags:
- Finance
- Market Data
- Cryptocurrency
- Blockchain
- On-Chain Data
- Index
- Reference Rates
- Order Book
- Real-Time
website: https://coinmetrics.io/
---
