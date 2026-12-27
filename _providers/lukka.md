---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Lukka Agentic Access
  operation_count: 91
  slug: lukka-agentic-access
  summary_line: 91 operations · 3 acting
api_count: 5
apis:
- baseURL: wss://market-data-ws.lukka.tech
  baseurl_source: declared
  description: WebSocket streaming for executed trades, Level-1 order-book quotes, Lukka Prime pricing, Lukka Index valuations, Standard and Median Reference Rates, real-time MVWAP, derivative Greeks and prediction-
  name: Lukka Market Data Streaming API
  slug: lukka-market-data-streaming-api
- description: Seven first-party hosted Model Context Protocol servers exposing 69 read-only tools over Lukka pricing, reference data, AML risk scoring, on-chain data, analytics, news intelligence and prediction mar
  name: Lukka MCP Servers
  slug: lukka-mcp-servers
- baseURL: https://data-analytics-api-v2.lukka.tech
  baseurl_source: contract
  description: The Analytics - Analytics API API from Lukka — 3 operation(s) for analytics - analytics api.
  name: Lukka Analytics - Analytics API
  phrasing_intents:
  - id: impliedInterestRates
    intent: Get implied interest rates from futures data
    question: What implied interest rates are derived from major exchange futures?
  - id: otcFXRates
    intent: Get OTC FX benchmark rates
    question: What OTC FX benchmark rates does Lukka publish?
  - id: impliedVolatility
    intent: Get implied volatility surfaces for options
    question: What implied volatility surfaces are available for options?
  phrasing_ops: 3
  slug: lukka-analytics-analytics-api-api
- baseURL: https://data-refdata-api.lukka.tech
  baseurl_source: contract
  description: The Analytics - Derived Data API from Lukka — 3 operation(s) for analytics - derived data.
  name: Lukka Analytics - Derived Data API
  phrasing_intents:
  - id: lcas
    intent: Get a core asset score
    question: What is the core asset score for a given crypto asset?
  - id: esgScores
    intent: Get ESG scores for crypto assets
    question: What ESG scores are available for crypto assets?
  - id: marketScores
    intent: Get market scores for crypto assets
    question: What market scores are assigned to cryptocurrencies on Lukka?
  phrasing_ops: 3
  slug: lukka-analytics-derived-data-api
- baseURL: https://data-calculation-api.lukka.tech
  baseurl_source: contract
  description: The Analytics - Valuations API from Lukka — 2 operation(s) for analytics - valuations.
  name: Lukka Analytics - Valuations API
  phrasing_intents:
  - id: runCalculation
    intent: Run a data calculation
    question: How do I kick off a new valuation calculation?
  - id: getResults
    intent: Get the results of a data calculation
    question: Where do I get the valuation results after a calculation run?
  - id: getStatus
    intent: Check a data calculation's status
    question: Has my data calculation finished yet?
  phrasing_ops: 3
  slug: lukka-analytics-valuations-api
- baseURL: https://data-pricing-api.lukka.tech
  baseurl_source: declared
  description: The Market Data - Derivatives API from Lukka — 8 operation(s) for market data - derivatives.
  name: Lukka Market Data - Derivatives API
  phrasing_intents:
  - id: getCandlesByExchangeSourceDerivative
    intent: Get derivative price candles for a pair
    question: Can I get OHLCV candles for a single derivative pair?
  - id: getLatestMarketsDERIVATIVE
    intent: List derivative markets
    question: Which derivative markets traded on an exchange in the last 24 hours?
  - id: getLatestMarketsGREEKS
    intent: List options markets with Greeks
    question: Which options markets include delta, gamma, theta, vega and rho?
  - id: getLatestDerivativeTrades
    intent: Get the latest derivative trades
    question: What were the most recent trades in a derivatives market?
  - id: getHistoricalDerivativeTrades
    intent: Get derivative trade history
    question: Can I pull the full trade history for a derivative instrument?
  - id: getLatestMarkPrices
    intent: Get latest derivative mark prices
    question: What is the latest mark price for a derivatives exchange?
  - id: getHistoricalMarkPrices
    intent: Get derivative mark price history
    question: Can I get a mark price history for a derivative instrument?
  - id: getCompositeFundingRatesByPairCodes
    intent: Get composite funding rates across exchanges
    question: What is the composite funding rate across exchanges for a derivative pair?
  phrasing_ops: 8
  slug: lukka-market-data-derivatives-api
- baseURL: https://data-pricing-api.lukka.tech
  baseurl_source: declared
  description: The Market Data - Downloadable Data (CSV) API from Lukka — 4 operation(s) for market data - downloadable data (csv).
  name: Lukka Market Data - Downloadable Data (CSV) API
  phrasing_intents:
  - id: createHistoricalTradesRequest
    intent: Request historical trades data
    question: How do I get historical trades data for a pair?
  - id: listHistoricalTradesRequests
    intent: List past trades data requests
    question: Which historical trades data requests have I submitted in the last three days?
  - id: getHistoricalTradesRequestStatus
    intent: Get a trades data request's status
    question: Has my trades data request finished processing?
  - id: createHistoricalQuotesRequest
    intent: Request historical quotes data
    question: How do I get historical quotes data for a pair?
  - id: listHistoricalQuotesRequests
    intent: List past quotes data requests
    question: Which historical quotes data requests have I submitted recently?
  - id: getHistoricalQuotesRequestStatus
    intent: Get a quotes data request's status
    question: Has my quotes data request finished processing?
  phrasing_ops: 6
  slug: lukka-market-data-downloadable-data-csv-api
- baseURL: https://data-pricing-api.lukka.tech
  baseurl_source: declared
  description: The Market Data - Prediction Markets API from Lukka — 5 operation(s) for market data - prediction markets.
  name: Lukka Market Data - Prediction Markets API
  phrasing_intents:
  - id: getLatestMarketsPREDICTION
    intent: List prediction markets from the last 24 hours
    question: Which prediction markets were active on a prediction exchange over the past day?
  - id: getPredictionHistoryByEventTicker
    intent: Get OHLC history for all outcomes of an event
    question: Can I get OHLC candles for every outcome of a prediction event?
  - id: getPredictionHistoryByLukkaSymbol
    intent: Get OHLC history for one outcome
    question: Can I get OHLC candles for a single prediction outcome?
  - id: getPredictionTradeHistoryByEventTicker
    intent: Get tick-level trades for all outcomes of an event
    question: Can I get every tick-level trade for all outcomes of a prediction event?
  - id: getPredictionTradeHistoryByLukkaSymbol
    intent: Get tick-level trades for one outcome
    question: Can I get every tick-level trade for a single prediction outcome?
  phrasing_ops: 5
  slug: lukka-market-data-prediction-markets-api
- baseURL: https://data-pricing-api.lukka.tech
  baseurl_source: declared
  description: The Market Data - Spot API from Lukka — 9 operation(s) for market data - spot.
  name: Lukka Market Data - Spot API
  phrasing_intents:
  - id: getLatestMarketsSPOT
    intent: List spot markets for the last 24 hours
    question: Which spot markets traded on an exchange over the past day?
  - id: getMarketCapsByPair
    intent: Get market cap for a spot pair
    question: What is the market cap of BTC/USD right now?
  - id: getLatestMarketCaps
    intent: List latest market caps for pairs
    question: What are the largest coins by market cap today?
  - id: getHistoricalSpotTrades
    intent: Get spot trade history for a pair
    question: What trades happened on a spot pair in a date range?
  - id: getLatestStakingRates
    intent: Get latest staking yields for assets
    question: What are the current staking yields for BTC and ETH?
  - id: getHistoricalStakingRatesByAsset
    intent: Get staking rate history for an asset
    question: How have staking yields for an asset changed over time?
  - id: getOrderBookLiquiditySPOT
    intent: Get average order book depth for spot pairs
    question: How deep is the order book for BTC/USD right now?
  - id: getOrderBookSnapshotSPOT
    intent: Get reconstructed spot order book snapshots
    question: What did the order book look like for BTC/USD at a past moment?
  phrasing_ops: 9
  slug: lukka-market-data-spot-api
- baseURL: https://data-pricing-api.lukka.tech
  baseurl_source: declared
  description: The Pricing API from Lukka — 13 operation(s) for pricing.
  name: Lukka Pricing API
  phrasing_intents:
  - id: availableSourcesByProduct
    intent: List pricing sources for a product type
    question: Which pricing sources are configured for a product type like prices or candles?
  - id: getSourceDetailsByProduct
    intent: Get details of one pricing source
    question: What instruments and metadata does a specific pricing source support?
  - id: getDerivativeSourceDetailsPaginated
    intent: List derivative instruments of a source
    question: Which derivative instruments does a pricing source cover?
  - id: getLatestPrices
    intent: Get latest prices from a source
    question: What is the latest price for a pair from a pricing source?
  - id: getHistoricalPrices
    intent: Get price history for a pair
    question: How has a pair's price moved over time?
  - id: getPriceVariancesByPair
    intent: Get price variances for a pair
    question: Which exchanges contribute most to a pair's price variance?
  - id: getLatestMVWAPs
    intent: Get latest MVWAPs from a source
    question: What is the latest Moving Volume Weighted Average Price for a pair?
  - id: getHistoricalMVWAPByPair
    intent: Get MVWAP history for a pair
    question: How has a pair's MVWAP changed over time?
  phrasing_ops: 13
  slug: lukka-pricing-api
- baseURL: https://data-pricing-api.lukka.tech
  baseurl_source: declared
  description: The Pricing - Legacy Versions API from Lukka — 2 operation(s) for pricing - legacy versions.
  name: Lukka Pricing - Legacy Versions API
  phrasing_intents:
  - id: availableSources
    intent: List pricing sources available to me
    question: Which pricing sources are configured for my API key?
  - id: sourceDetails
    intent: Get details of one pricing source
    question: What pairs does a specific pricing source support?
  phrasing_ops: 2
  slug: lukka-pricing-legacy-versions-api
- baseURL: https://data-refdata-api.lukka.tech
  baseurl_source: contract
  description: The Reference Data API from Lukka — 3 operation(s) for reference data.
  name: Lukka Reference Data API
  phrasing_intents:
  - id: ldacs
    intent: List LDACS sectors
    question: Which LDACS sectors cover a given asset?
  - id: anEnum
    intent: List crypto action codes
    question: What crypto action codes exist for derivatives?
  - id: assetCoverage
    intent: Check asset coverage
    question: How many of my assets have coverage?
  phrasing_ops: 3
  slug: lukka-reference-data-api
- baseURL: https://data-refdata-api.lukka.tech
  baseurl_source: contract
  description: The Reference Data - Asset Terms and Conditions API from Lukka — 3 operation(s) for reference data - asset terms and conditions.
  name: Lukka Reference Data - Asset Terms and Conditions API
  phrasing_intents:
  - id: allLukkaAssets
    intent: List all Lukka assets
    question: Which digital assets are in the Lukka Reference Data master?
  - id: aLukkaAssetAndItsDetails
    intent: Get one digital asset and its details
    question: What is the standard description of a digital asset like LA3YA6GC8Y5?
  - id: assetExposure
    intent: Get exposure across all digital assets
    question: How exposed am I to digital assets overall in Lukka?
  phrasing_ops: 3
  slug: lukka-reference-data-asset-terms-and-conditions-api
- baseURL: https://data-refdata-api.lukka.tech
  baseurl_source: contract
  description: The Reference Data - Crypto Actions API from Lukka — 2 operation(s) for reference data - crypto actions.
  name: Lukka Reference Data - Crypto Actions API
  phrasing_intents:
  - id: allCryptoActions
    intent: List crypto actions across all assets
    question: What changes have happened to digital assets across the whole market?
  - id: assetCryptoActions
    intent: List crypto actions for one asset
    question: What changes has a specific asset undergone?
  phrasing_ops: 2
  slug: lukka-reference-data-crypto-actions-api
- baseURL: https://data-refdata-api.lukka.tech
  baseurl_source: contract
  description: The Reference Data - Custodian Terms and Conditions API from Lukka — 2 operation(s) for reference data - custodian terms and conditions.
  name: Lukka Reference Data - Custodian Terms and Conditions API
  phrasing_intents:
  - id: allCustodians
    intent: List digital asset custodians
    question: Which digital asset custodians are in the Lukka Custodian Reference Data?
  - id: aCustodianAndItsDetails
    intent: Get one digital asset custodian
    question: What licenses and security provisions does a specific custodian hold?
  phrasing_ops: 2
  slug: lukka-reference-data-custodian-terms-and-conditions-api
- baseURL: https://data-refdata-api.lukka.tech
  baseurl_source: contract
  description: The Reference Data (Deprecated) API from Lukka — 8 operation(s) for reference data (deprecated).
  name: Lukka Reference Data (Deprecated) API
  phrasing_intents:
  - id: allLukkaAssets2
    intent: List all Lukka normalized assets
    question: What does Lukka know about every crypto asset?
  - id: aLukkaAsset
    intent: Get one Lukka asset by ID
    question: How do I look up a single crypto asset by its Lukka ID?
  - id: allLukkaEntities
    intent: List all Lukka entities
    question: Which crypto entities does Lukka track?
  - id: anEntity
    intent: Get one entity by code
    question: How do I look up a crypto entity by its entity code?
  - id: lukkaAssetMappings
    intent: Map an entity's assets to Lukka assets
    question: How do I map the assets a crypto exchange supports to Lukka's normalized assets?
  - id: lukkaPairMappings
    intent: Map an entity's pairs to Lukka pairs
    question: How do I map the trading pairs a crypto exchange supports to Lukka's normalized pairs?
  - id: lukkaDerivativeMappings
    intent: List an entity's derivative contracts
    question: Which futures and options contracts does a crypto exchange support?
  - id: lukkaCryptoActions
    intent: List crypto actions on an asset
    question: What crypto actions have happened on an asset, like a fork or a split?
  phrasing_ops: 8
  slug: lukka-reference-data-deprecated-api
- baseURL: https://data-refdata-api.lukka.tech
  baseurl_source: contract
  description: The Reference Data - Derivative Terms and Conditions API from Lukka — 2 operation(s) for reference data - derivative terms and conditions.
  name: Lukka Reference Data - Derivative Terms and Conditions API
  phrasing_intents:
  - id: allDerivatives
    intent: List derivatives contracts
    question: What derivatives contracts are covered in Lukka Derivatives Data?
  - id: aDerivativeAndItsDetails
    intent: Get details of one derivative
    question: What terms and conditions apply to a specific derivatives contract?
  phrasing_ops: 2
  slug: lukka-reference-data-derivative-terms-and-conditions-api
- baseURL: https://data-refdata-api.lukka.tech
  baseurl_source: contract
  description: The Reference Data - Mapping and Normalization API from Lukka — 5 operation(s) for reference data - mapping and normalization.
  name: Lukka Reference Data - Mapping and Normalization API
  phrasing_intents:
  - id: allEntities
    intent: List all reference data entities
    question: What entities are covered in the Lukka reference data?
  - id: assetMappings
    intent: Get asset cross-reference mappings
    question: How do I see how an entity's asset identifiers map to normalized Lukka assets?
  - id: pairMappings
    intent: Get trading pair cross-reference mappings
    question: How do I find how trading pairs are mapped across entities?
  - id: derivativeMappings
    intent: Get derivative cross-reference mappings
    question: How do I look up derivative instrument mappings?
  - id: allLegalEntityMappings
    intent: List all legal entity mappings
    question: How do I see the legal entity mappings in the reference data?
  phrasing_ops: 5
  slug: lukka-reference-data-mapping-and-normalization-api
- baseURL: https://data-refdata-api.lukka.tech
  baseurl_source: contract
  description: The Reference Data - Marketplace Terms and Conditions API from Lukka — 2 operation(s) for reference data - marketplace terms and conditions.
  name: Lukka Reference Data - Marketplace Terms and Conditions API
  phrasing_intents:
  - id: allMarketplaces
    intent: List cryptocurrency marketplaces
    question: Which crypto exchanges and OTC desks are tracked in Lukka Marketplace Reference Data?
  - id: aMarketplaceAndItsDetails
    intent: Get a marketplace's details
    question: What legal entities, licenses and operating status does a specific exchange have?
  phrasing_ops: 2
  slug: lukka-reference-data-marketplace-terms-and-conditions-api
- baseURL: https://data-refdata-api.lukka.tech
  baseurl_source: contract
  description: The Reference Data - Prediction Markets API from Lukka — 2 operation(s) for reference data - prediction markets.
  name: Lukka Reference Data - Prediction Markets API
  phrasing_intents:
  - id: allPredictionMarkets
    intent: List prediction markets
    question: Which prediction markets are currently open?
  - id: aPredictionMarketAndItsDetails
    intent: Get a prediction market
    question: What are the details of a specific prediction market?
  phrasing_ops: 2
  slug: lukka-reference-data-prediction-markets-api
- baseURL: https://api.lukka.tech/refdata
  baseurl_source: contract
  description: The Reference Data v1 API from Lukka — 9 operation(s) for reference data v1.
  name: Lukka Reference Data v1 API
  phrasing_intents:
  - id: assetMaster
    intent: List all Lukka normalized assets
    question: What is the full list of crypto assets in the Lukka normalized master?
  - id: activeAssetMappings
    intent: Map an entity's current assets to Lukka assets
    question: Which assets does an exchange currently support, mapped to Lukka IDs?
  - id: historicalAssetMappings
    intent: Map an entity's historical assets to Lukka assets
    question: Which assets has an exchange supported in the past, mapped to Lukka IDs?
  - id: newlyAddedAssetMappings
    intent: Map an entity's assets added yesterday to Lukka assets
    question: Which assets did an exchange list yesterday, mapped to Lukka IDs?
  - id: newlyDeletedAssetMappings
    intent: Map an entity's assets delisted yesterday to Lukka assets
    question: Which assets did an exchange delist yesterday, mapped to Lukka IDs?
  - id: activePairMappings
    intent: List the pairs an entity currently supports
    question: What base and quote pairs does an exchange currently support?
  - id: historicalPairMappings
    intent: Map an entity's historical pairs to Lukka pairs
    question: Which pairs has an exchange supported in the past, mapped to Lukka pairs?
  - id: newlyAddedPairMappings
    intent: List pairs added by an entity yesterday
    question: Which pairs did an exchange add yesterday?
  phrasing_ops: 9
  slug: lukka-reference-data-v1-api
- baseURL: https://data-refdata-api.lukka.tech
  baseurl_source: contract
  description: The Reference Data - Virtual Asset Serivce Providers API from Lukka — 1 operation(s) for reference data - virtual asset serivce providers.
  name: Lukka Reference Data - Virtual Asset Serivce Providers API
  phrasing_intents:
  - id: aVASPAndItsDetails
    intent: Look up a VASP and its details
    question: What details are held for a VASP?
  phrasing_ops: 1
  slug: lukka-reference-data-virtual-asset-serivce-providers-api
artifact_total: 110
asyncapis:
- description: 'Lukka''s WebSocket streaming surface for institutional digital-asset market data: executed trades, Level-1 order-book quotes, Lukka Prime pricing, Lukka Index valuations, Standard and Median Reference '
  name: Lukka Market Data Streaming API
  slug: lukka-market-data-streaming-asyncapi
collections:
- collection_type: open
  name: Lukka Analytics Analytics - Analytics API API
  slug: open-lukka-analytics-analytics-api-api
- collection_type: open
  name: Lukka Reference Data Analytics - Derived Data API
  slug: open-lukka-analytics-derived-data-api
- collection_type: open
  name: Lukka Valuation (Data Calculation) Analytics - Valuations API
  slug: open-lukka-analytics-valuations-api
- collection_type: open
  name: Lukka Pricing & Market Data Market Data - Derivatives API
  slug: open-lukka-market-data-derivatives-api
- collection_type: open
  name: Lukka Pricing & Market Data Market Data - Downloadable Data (CSV) Market Data - Downloadable Data (CSV) API
  slug: open-lukka-market-data-downloadable-data-csv-api
- collection_type: open
  name: Lukka Pricing & Market Data Market Data - Prediction Markets API
  slug: open-lukka-market-data-prediction-markets-api
- collection_type: open
  name: Lukka Pricing & Market Data Market Data - Spot API
  slug: open-lukka-market-data-spot-api
- collection_type: open
  name: Lukka & Market Data Pricing API
  slug: open-lukka-pricing-api
- collection_type: open
  name: Lukka Pricing & Market Data Pricing - Legacy Versions API
  slug: open-lukka-pricing-legacy-versions-api
- collection_type: open
  name: Lukka Reference Data API
  slug: open-lukka-reference-data-api
- collection_type: open
  name: Lukka Reference Data Reference Data - Asset Terms and Conditions API
  slug: open-lukka-reference-data-asset-terms-and-conditions-api
- collection_type: open
  name: Lukka Reference Data Reference Data - Crypto Actions API
  slug: open-lukka-reference-data-crypto-actions-api
- collection_type: open
  name: Lukka Reference Data Reference Data - Custodian Terms and Conditions API
  slug: open-lukka-reference-data-custodian-terms-and-conditions-api
- collection_type: open
  name: Lukka Reference Data Reference Data (Deprecated) Reference Data (Deprecated) API
  slug: open-lukka-reference-data-deprecated-api
- collection_type: open
  name: Lukka Reference Data Reference Data - Derivative Terms and Conditions API
  slug: open-lukka-reference-data-derivative-terms-and-conditions-api
- collection_type: open
  name: Lukka Reference Data Reference Data - Mapping and Normalization API
  slug: open-lukka-reference-data-mapping-and-normalization-api
- collection_type: open
  name: Lukka Reference Data Reference Data - Marketplace Terms and Conditions API
  slug: open-lukka-reference-data-marketplace-terms-and-conditions-api
- collection_type: open
  name: Lukka Reference Data Reference Data - Prediction Markets API
  slug: open-lukka-reference-data-prediction-markets-api
- collection_type: open
  name: Lukka Reference Data API (v1) Reference Data v1 API
  slug: open-lukka-reference-data-v1-api
- collection_type: open
  name: Lukka Reference Data Reference Data - Virtual Asset Serivce Providers API
  slug: open-lukka-reference-data-virtual-asset-serivce-providers-api
common:
- group: other
  href: https://artifacts.apis.io/lukka/capabilities/lukka-capability-edges.yml
  title: Lukka Business Capability Map
  type: CapabilityMap
  url: capabilities/lukka-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/lukka/overlays/lukka-analytics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lukka-analytics-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://lukka.tech/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.lukka.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.lukka.tech/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.lukka.tech/
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/lukkatech/lukka-mcps/blob/main/docs/README.md
- group: build
  title: Lukka Data APIs public Postman collection
  type: Postman
  url: https://apidocs.lukka.tech/
- group: operate
  title: ''
  type: Support
  url: https://lukka.tech/support/
- group: company
  title: ''
  type: Blog
  url: https://lukka.tech/insights/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lukkatech
- group: start
  title: ''
  type: Login
  url: https://app.lukka.tech/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lukka.tech/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lukka.tech/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://lukka.tech/trust-center/
- group: auth
  title: SOC 1 Type II, SOC 2 Type II, ISO/IEC 27001 (BSI)
  type: Compliance
  url: https://lukka.tech/trust-center/
- group: auth
  title: Vulnerability disclosure policy and security contact
  type: Security
  url: https://github.com/lukkatech/lukka-plugin-claude/blob/main/lukka/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/lukka/security/lukka-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lukka-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lukka/security/lukka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lukka-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lukka/authentication/lukka-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lukka-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lukka/scopes/lukka-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lukka-scopes.yml
- group: agent
  href: https://artifacts.apis.io/lukka/well-known/lukka-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lukka-well-known.yml
- group: design
  href: https://artifacts.apis.io/lukka/conventions/lukka-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lukka-conventions.yml
- group: design
  href: https://artifacts.apis.io/lukka/conformance/lukka-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lukka-conformance.yml
- group: design
  href: https://artifacts.apis.io/lukka/errors/lukka-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lukka-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lukka/lifecycle/lukka-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lukka-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/lukka/changelog/lukka-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lukka-changelog.yml
- group: operate
  href: https://artifacts.apis.io/lukka/rate-limits/lukka-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lukka-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lukka/data-model/lukka-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lukka-data-model.yml
- group: build
  href: https://artifacts.apis.io/lukka/packages/lukka-packages.yml
  title: ''
  type: Packages
  url: packages/lukka-packages.yml
- group: build
  href: https://artifacts.apis.io/lukka/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: agent
  href: https://artifacts.apis.io/lukka/mcp/lukka-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lukka-mcp.yml
- group: build
  href: https://artifacts.apis.io/lukka/mcp/lukka-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/lukka-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/lukka/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lukka/agentic-access/lukka-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lukka-agentic-access.yml
- group: docs
  href: https://artifacts.apis.io/lukka/asyncapi/lukka-market-data-streaming-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/lukka-market-data-streaming-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/lukka/llms/lukka-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lukka-llms.txt
- group: other
  title: ''
  type: X
  url: https://twitter.com/Lukka
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lukkaglobal/
- group: commercial
  href: https://artifacts.apis.io/lukka/terms/lukka-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lukka-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lukka/privacy/lukka-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lukka-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lukka/compliance/lukka-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lukka-compliance.yml
- group: other
  href: https://artifacts.apis.io/lukka/eligibility/lukka-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lukka-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lukka/ai-preferences/lukka-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lukka-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lukka/data-license/lukka-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lukka-data-license.yml
created: '2026-08-04'
description: Lukka is an enterprise crypto data and financial software company that produces institutional-grade digital asset data for financial institutions, auditors, funds and corporates. Its products include Lukka Prime - the first fair-market-value pricing methodology for crypto assets, aligned to GAAP, IFRS and SEC guidance - plus reference rates and indices, Lukka Reference Data (a normalized 'golden copy' security master mapping thousands of crypto assets across hundreds of exchanges, custodians and VASPs), market data, derivatives analytics, AML risk scoring across 108+ blockchains, on-chain data, news intelligence and prediction markets. Data is delivered over REST, WebSocket streaming, FIX and SFTP, and - unusually for this sector - through seven first-party hosted Model Context Protocol (MCP) servers with an official Claude plugin, making Lukka one of the more agent-forward providers in the catalog. All access requires a Lukka account and per-product entitlement; there is no
  free tier or self-service signup.
examples:
- key_count: 5
  name: Lukka Analytics Api Implied Interest Rates
  slug: lukka-analytics-api-implied-interest-rates
- key_count: 7
  name: Lukka Analytics Api Implied Volatility
  slug: lukka-analytics-api-implied-volatility
- key_count: 19
  name: Lukka Asset Terms And Conditions A Lukka Asset And Its Details
  slug: lukka-asset-terms-and-conditions-a-lukka-asset-and-its-details
- key_count: 5
  name: Lukka Asset Terms And Conditions All Lukka Assets
  slug: lukka-asset-terms-and-conditions-all-lukka-assets
- key_count: 5
  name: Lukka Asset Terms And Conditions Asset Exposure
  slug: lukka-asset-terms-and-conditions-asset-exposure
- key_count: 5
  name: Lukka Crypto Actions All Crypto Actions
  slug: lukka-crypto-actions-all-crypto-actions
- key_count: 5
  name: Lukka Crypto Actions Asset Crypto Actions
  slug: lukka-crypto-actions-asset-crypto-actions
- key_count: 16
  name: Lukka Custodian Terms And Conditions A Custodian And Its Details
  slug: lukka-custodian-terms-and-conditions-a-custodian-and-its-details
- key_count: 5
  name: Lukka Custodian Terms And Conditions All Custodians
  slug: lukka-custodian-terms-and-conditions-all-custodians
- key_count: 13
  name: Lukka Derivative Terms And Conditions A Derivative And Its Details
  slug: lukka-derivative-terms-and-conditions-a-derivative-and-its-details
- key_count: 5
  name: Lukka Derivative Terms And Conditions All Derivatives
  slug: lukka-derivative-terms-and-conditions-all-derivatives
- key_count: 9
  name: Lukka Derivatives Get Candles By Exchange Source Derivative
  slug: lukka-derivatives-get-candles-by-exchange-source-derivative
- key_count: 4
  name: Lukka Derivatives Get Composite Funding Rates By Paircodes
  slug: lukka-derivatives-get-composite-funding-rates-by-paircodes
- key_count: 4
  name: Lukka Derivatives Get Composite Funding Rates By Underlying
  slug: lukka-derivatives-get-composite-funding-rates-by-underlying
- key_count: 7
  name: Lukka Derivatives Get Historical Derivative Trades
  slug: lukka-derivatives-get-historical-derivative-trades
- key_count: 1
  name: Lukka Derivatives Get Historical Mark Prices
  slug: lukka-derivatives-get-historical-mark-prices
- key_count: 5
  name: Lukka Derivatives Get Latest Derivative Trades
  slug: lukka-derivatives-get-latest-derivative-trades
- key_count: 1
  name: Lukka Derivatives Get Latest Mark Prices
  slug: lukka-derivatives-get-latest-mark-prices
- key_count: 4
  name: Lukka Derivatives Get Latest Markets Derivative
  slug: lukka-derivatives-get-latest-markets-derivative
- key_count: 4
  name: Lukka Derivatives Get Latest Markets Greeks
  slug: lukka-derivatives-get-latest-markets-greeks
- key_count: 1
  name: Lukka Downloadable Data Csv Create Historical Quotes Request
  slug: lukka-downloadable-data-csv-create-historical-quotes-request
- key_count: 1
  name: Lukka Downloadable Data Csv Create Historical Trades Request
  slug: lukka-downloadable-data-csv-create-historical-trades-request
- key_count: 1
  name: Lukka Downloadable Data Csv List Historical Quotes Requests
  slug: lukka-downloadable-data-csv-list-historical-quotes-requests
- key_count: 1
  name: Lukka Downloadable Data Csv List Historical Trades Requests
  slug: lukka-downloadable-data-csv-list-historical-trades-requests
- key_count: 3
  name: Lukka Legacy Versions Source Details
  slug: lukka-legacy-versions-source-details
- key_count: 5
  name: Lukka Mapping And Normalization All Entities
  slug: lukka-mapping-and-normalization-all-entities
- key_count: 5
  name: Lukka Mapping And Normalization All Legal Entity Mappings
  slug: lukka-mapping-and-normalization-all-legal-entity-mappings
- key_count: 5
  name: Lukka Mapping And Normalization Asset Mappings
  slug: lukka-mapping-and-normalization-asset-mappings
- key_count: 5
  name: Lukka Mapping And Normalization Derivative Mappings
  slug: lukka-mapping-and-normalization-derivative-mappings
- key_count: 5
  name: Lukka Marketplace Terms And Conditions All Marketplaces
  slug: lukka-marketplace-terms-and-conditions-all-marketplaces
- key_count: 4
  name: Lukka Prediction Markets Get Latest Markets Prediction
  slug: lukka-prediction-markets-get-latest-markets-prediction
- key_count: 8
  name: Lukka Prediction Markets Get Prediction History By Event Ticker
  slug: lukka-prediction-markets-get-prediction-history-by-event-ticker
- key_count: 8
  name: Lukka Prediction Markets Get Prediction History By Lukkasymbol
  slug: lukka-prediction-markets-get-prediction-history-by-lukkasymbol
- key_count: 8
  name: Lukka Prediction Markets Get Prediction Trade History By Event Tic
  slug: lukka-prediction-markets-get-prediction-trade-history-by-event-tic
- key_count: 8
  name: Lukka Prediction Markets Get Prediction Trade History By Lukkasymb
  slug: lukka-prediction-markets-get-prediction-trade-history-by-lukkasymb
- key_count: 5
  name: Lukka Pricing Get Historical Mvwap By Pair
  slug: lukka-pricing-get-historical-mvwap-by-pair
- key_count: 6
  name: Lukka Pricing Get Historical Prices
  slug: lukka-pricing-get-historical-prices
- key_count: 6
  name: Lukka Pricing Get Historical Reference Rate By Pair
  slug: lukka-pricing-get-historical-reference-rate-by-pair
- key_count: 1
  name: Lukka Pricing Get Latest Index Prices
  slug: lukka-pricing-get-latest-index-prices
- key_count: 5
  name: Lukka Pricing Get Multi Source Vwap By Pair
  slug: lukka-pricing-get-multi-source-vwap-by-pair
- key_count: 5
  name: Lukka Pricing Get Price Variances By Pair
  slug: lukka-pricing-get-price-variances-by-pair
- key_count: 3
  name: Lukka Pricing Get Source Details By Product
  slug: lukka-pricing-get-source-details-by-product
- key_count: 12
  name: Lukka Reference Data Deprecated A Lukka Asset
  slug: lukka-reference-data-deprecated-a-lukka-asset
- key_count: 5
  name: Lukka Reference Data Deprecated All Lukka Assets
  slug: lukka-reference-data-deprecated-all-lukka-assets
- key_count: 5
  name: Lukka Reference Data Deprecated All Lukka Entities
  slug: lukka-reference-data-deprecated-all-lukka-entities
- key_count: 10
  name: Lukka Reference Data Deprecated An Entity
  slug: lukka-reference-data-deprecated-an-entity
- key_count: 5
  name: Lukka Reference Data Deprecated Lukka Asset Mappings
  slug: lukka-reference-data-deprecated-lukka-asset-mappings
- key_count: 5
  name: Lukka Reference Data Deprecated Lukka Crypto Actions
  slug: lukka-reference-data-deprecated-lukka-crypto-actions
- key_count: 5
  name: Lukka Reference Data Deprecated Lukka Derivative Mappings
  slug: lukka-reference-data-deprecated-lukka-derivative-mappings
- key_count: 5
  name: Lukka Reference Data Deprecated Lukka Pair Mappings
  slug: lukka-reference-data-deprecated-lukka-pair-mappings
- key_count: 5
  name: Lukka Reference Data Ldacs
  slug: lukka-reference-data-ldacs
- key_count: 8
  name: Lukka Spot Get Candles By Exchange Source Spot
  slug: lukka-spot-get-candles-by-exchange-source-spot
- key_count: 9
  name: Lukka Spot Get Historical Spot Trades
  slug: lukka-spot-get-historical-spot-trades
- key_count: 1
  name: Lukka Spot Get Latest Market Caps
  slug: lukka-spot-get-latest-market-caps
- key_count: 4
  name: Lukka Spot Get Latest Markets Spot
  slug: lukka-spot-get-latest-markets-spot
- key_count: 10
  name: Lukka Spot Get Market Caps By Pair
  slug: lukka-spot-get-market-caps-by-pair
- key_count: 3
  name: Lukka Spot Get Order Book Liquidity Spot
  slug: lukka-spot-get-order-book-liquidity-spot
- key_count: 3
  name: Lukka Spot Get Order Book Snapshot Spot
  slug: lukka-spot-get-order-book-snapshot-spot
image: https://lukka.tech/wp-content/uploads/2023/06/lukka-tech.png
layout: provider
mcp_servers:
- description: Remote MCP server at pricing.mcp.lukka.tech.
  name: Lukka MCP Server
  slug: lukka-mcp-yml
modified: '2026-09-16'
name: Lukka
nav: Providers
network: true
overview: 'Lukka publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Market Data Streaming API, Analytics - Analytics API, Analytics - Derived Data API, and 19 more. Tagged areas include Cryptocurrency, Digital Assets, Market Data, Reference Data, and Pricing.


  The Lukka catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Lukka''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, changelog, and 38 more developer resources.'
random_paper: 16
rate_limits:
- limit_count: 1
  name: Lukka Rate Limits
  slug: lukka-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Lukka API Rules
  rule_count: 58
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 8
  slug: lukka-rules
scopes:
- name: Lukka Scopes
  scope_count: 9
  slug: lukka-scopes
  summary_line: 9 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.07
      facet: regulatory
      mean: 20.6
      score: 47.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.77
  coverage:
    artifact_dirs: 40
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 63.7
    developer_ergonomics: 62.8
    discoverability: 80.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 47.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lukka/lukka-2026-08-07T171825.png
security:
- kind: authentication
  name: Lukka Authentication
  slug: lukka-authentication
  summary_line: oauth2/http · 4 schemes
- kind: domain-security
  name: Lukka Domain Security
  slug: lukka-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lukka Vulnerability Disclosure
  slug: lukka-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Lukka Trust Center
  slug: lukka-trust-center
  summary_line: SOC 1 Type II, SOC 2 Type II, ISO/IEC 27001
slug: lukka
tags:
- Cryptocurrency
- Digital Assets
- Market Data
- Reference Data
- Pricing
- Blockchain
- AML
- Compliance
- Financial Services
- Analytics
- Prediction Markets
- MCP
- Real-Time
website: https://lukka.tech/
---
