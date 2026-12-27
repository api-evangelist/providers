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
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Remote MCP server on the primary domain: POST https://coinrailz.com/mcp (JSON-RPC 2.0). tools/list is open and returns 80 tools with input and output schemas; tool calls are metered (X-API-KEY prepaid'
  name: Coin Railz MCP Server
  slug: mcp
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  description: Pay-per-call AI inference
  name: Coin Railz AI Services API
  phrasing_intents:
  - id: aiInference
    intent: Pay-per-call GPT-4o-mini inference
    question: How do I send a prompt to GPT-4o-mini and pay per call with x402 micropayments?
  phrasing_ops: 1
  slug: coinrailz-com-ai-services-api
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  description: The Base Native API from Coin Railz — 3 operation(s) for base native.
  name: Coin Railz Base Native API
  phrasing_intents:
  - id: b20TokenInfo
    intent: Get B20 token metadata and compliance status
    question: What is the total supply and freeze status of a B20 token on Base?
  - id: b20TransferCheck
    intent: Check whether a B20 transfer will succeed
    question: Will a B20 transfer be blocked by freeze or blocklist state?
  - id: b20ComplianceScan
    intent: Scan a wallet for B20 freeze and blocklist status
    question: Is a wallet frozen or blocklisted on any B20 token?
  phrasing_ops: 3
  slug: coinrailz-com-base-native-api
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  description: The DeFi & Yield API from Coin Railz — 4 operation(s) for defi & yield.
  name: Coin Railz DeFi & Yield API
  phrasing_intents:
  - id: vltUsdcDeposit
    intent: Deposit USDC into the vltUSDC vault
    question: How do I deposit USDC into the vltUSDC vault on mainnet?
  - id: vltUsdcWithdraw
    intent: Withdraw vltUSDC shares from the vault
    question: How do I redeem my vltUSDC shares for VLT and USDC?
  - id: vltUsdcZapWithdraw
    intent: Convert vltUSDC shares to USDC
    question: How do I exit the vltUSDC vault and get USDC only?
  - id: vltStats
    intent: Get VLT and vltUSDC vault stats
    question: What is the current VLT price and market cap?
  phrasing_ops: 4
  slug: coinrailz-com-defi-yield-api
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  description: The Developer Tools API from Coin Railz — 1 operation(s) for developer tools.
  name: Coin Railz Developer Tools API
  phrasing_intents:
  - id: instantApiKey
    intent: Get an API key by paying USDC
    question: How do I get an API key for x402 without signing up?
  phrasing_ops: 1
  slug: coinrailz-com-developer-tools-api
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  description: Test and discovery endpoints
  name: Coin Railz Discovery API
  phrasing_intents:
  - id: first-call
    intent: Pay the first x402 call fee
    question: How much does an AI agent pay to start using x402?
  - id: ping
    intent: Check x402 service health
    question: Is the x402 payment infrastructure ready?
  phrasing_ops: 2
  slug: coinrailz-com-discovery-api
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  description: Transaction building and wallet services
  name: Coin Railz Execution API
  phrasing_intents:
  - id: transactionBuilder
    intent: Prepare an EVM transaction for an agent
    question: How do I build a transaction for an AI agent to send ETH or call a smart contract on Base?
  - id: paymentProcessing
    intent: Send a USDC payment across EVM chains
    question: How do I send USDC from my agent wallet to a recipient on another chain?
  - id: contractScan
    intent: Scan a smart contract for security flaws
    question: Is this contract safe to interact with, and what vulnerabilities does it have?
  - id: instantAgentWallet
    intent: Create a session-scoped ephemeral wallet
    question: How do I get a temporary wallet for an AI agent's single session?
  - id: agentCreateWallet
    intent: Provision a persistent agent wallet on Base
    question: How do I create a long-lived wallet for an autonomous agent on Base?
  - id: seamlessChainBridge
    intent: Get Across Protocol bridge calldata
    question: How do I cross USDC from Ethereum to Base with Across?
  phrasing_ops: 6
  slug: coinrailz-com-execution-api
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  description: Trading signals and portfolio optimization
  name: Coin Railz Investment API
  phrasing_intents:
  - id: tradeSignals
    intent: Get AI crypto trade signals
    question: What entry price, stop-loss and take-profit does the AI recommend for a coin?
  - id: sentimentAnalysis
    intent: Get crypto market sentiment
    question: Is the market sentiment bullish or bearish for Bitcoin right now?
  - id: tradingSignal
    intent: Get a technical trading signal
    question: Is there a buy or sell signal for BTC/USD on the hourly chart?
  - id: portfolioOptimization
    intent: Optimize a crypto portfolio
    question: How should I rebalance my crypto portfolio for a given risk tolerance?
  - id: stockSentiment
    intent: Get stock sentiment
    question: What is the directional bias for Tesla stock?
  - id: forexSentiment
    intent: Get forex sentiment
    question: Is EUR/USD bullish or bearish right now?
  phrasing_ops: 6
  slug: coinrailz-com-investment-api
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  description: IoT device data and fleet telematics
  name: Coin Railz IoT & DePIN API
  phrasing_intents:
  - id: fleetTelematics
    intent: Send real-time fleet telematics
    question: How do I stream GPS and fuel data from my IoT-connected vehicles?
  - id: weatherStationData
    intent: Report hyperlocal weather data
    question: How do I send temperature and wind speed from a weather station?
  - id: iotSensorReading
    intent: Report a single sensor reading
    question: How do I send one temperature reading from an IoT device?
  - id: iotDeviceStream
    intent: Stream recent sensor readings from a device
    question: How do I get the latest N sensor readings from an IoT device?
  - id: iotBulkData
    intent: Export historical IoT data
    question: How do I export historical sensor readings for a device over a date range?
  phrasing_ops: 5
  slug: coinrailz-com-iot-depin-api
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  description: Arbitrage and risk analysis
  name: Coin Railz Market Intelligence API
  phrasing_intents:
  - id: correlationMatrix
    intent: Compute price correlations between crypto assets
    question: Which of my crypto assets move together over a given period?
  - id: riskMetrics
    intent: Calculate portfolio risk metrics
    question: What is the Value at Risk and Sharpe ratio of my portfolio?
  - id: arbitrageScanner
    intent: Scan for cross-exchange arbitrage opportunities
    question: Is there a real-time arbitrage opportunity between Uniswap and Curve?
  phrasing_ops: 3
  slug: coinrailz-com-market-intelligence-api
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: MPP (Machine Payments Protocol) endpoints — pathUSD via Tempo. See /.well-known/mpp.json
  name: Coin Railz MPP API
  phrasing_intents:
  - id: getMppCatalog
    intent: List MPP services with pathUSD prices
    question: Which MPP services are available and how much do they cost in pathUSD?
  - id: mppPing
    intent: Ping the MPP service for discovery
    question: How do I check that the MPP service is up?
  - id: mppFirstCall
    intent: Onboard to MPP via the golden path
    question: What is the golden path for onboarding to MPP?
  - id: mppAiInference
    intent: Run GPT-4o-mini inference over MPP
    question: Can I run GPT-4o-mini inference through MPP?
  - id: mppGasPriceOracle
    intent: Get multi-chain gas prices over MPP
    question: What are current gas prices across chains through MPP?
  - id: mppTokenMetadata
    intent: Get token metadata over MPP
    question: Can MPP return token metadata for a list of contracts?
  phrasing_ops: 6
  slug: coinrailz-com-mpp-api
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: Get an API key or checkout session — no wallet required
  name: Coin Railz Onboarding API
  phrasing_intents:
  - id: getAuthCapabilities
    intent: List supported auth and payment modes
    question: Which auth and payment modes does Coin Railz support?
  - id: getTrialKey
    intent: Get a free $5 trial API key
    question: Can I get a free $5 trial API key with prepaid credits?
  - id: createCheckoutSession
    intent: Buy credits via Stripe Checkout
    question: How do I buy more credits with a credit card?
  - id: getCheckoutStatus
    intent: Get the API key after a checkout payment
    question: Where do I get my API key after paying for credits?
  - id: getMppManifest
    intent: Get the MPP service manifest
    question: Where is the MPP service manifest?
  - id: getX402Manifest
    intent: Get the x402 discovery manifest
    question: Where is the x402 discovery manifest?
  - id: getAgentInstructions
    intent: Get agent integration instructions
    question: Where are the instructions for integrating my agent?
  phrasing_ops: 7
  slug: coinrailz-com-onboarding-api
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  description: Polymarket, Kalshi, and prediction data
  name: Coin Railz Prediction Markets API
  phrasing_intents:
  - id: polymarketEvents
    intent: List trending Polymarket events
    question: Which Polymarket events are trending right now?
  - id: polymarketOdds
    intent: Get Polymarket odds for an event
    question: What are the current yes/no bid and ask prices for a Polymarket event?
  - id: polymarketSearch
    intent: Search Polymarket markets
    question: Can I search Polymarket prediction markets by keyword?
  - id: predictionMarketOdds
    intent: Compare Polymarket and Kalshi odds
    question: What is the consensus probability across Polymarket and Kalshi for a given topic?
  - id: kalshiMarkets
    intent: List active Kalshi markets
    question: What Kalshi markets are currently open?
  - id: kalshiOdds
    intent: Get Kalshi odds for a market
    question: What are the current yes and no prices for a Kalshi market?
  - id: kalshiSearch
    intent: Search Kalshi markets
    question: Can I search Kalshi prediction markets by keyword?
  - id: predictionMarketSpread
    intent: Find cross-platform prediction market spreads
    question: Where are Polymarket and Kalshi odds diverging most for the same event?
  phrasing_ops: 8
  slug: coinrailz-com-prediction-markets-api
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  description: High-value professional services
  name: Coin Railz Premium API
  phrasing_intents:
  - id: verifiedAgentIdentity
    intent: Check ERC-8004 identity ownership on Base
    question: Does this wallet own the ERC-8004 identity NFT on Base?
  - id: complianceConsultation
    intent: Get a regulatory analysis for an on-chain operation
    question: Is a DeFi protocol launch or on-chain operation compliant in a given jurisdiction?
  - id: smartContractAudit
    intent: Audit a Solidity smart contract for security flaws
    question: Does this smart contract have reentrancy, overflow or access control flaws?
  phrasing_ops: 3
  slug: coinrailz-com-premium-api
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  description: Property and construction analytics
  name: Coin Railz Real Estate API
  phrasing_intents:
  - id: propertyValuation
    intent: Get an AI valuation of a property
    question: How much is a house worth according to comparable sales and zoning?
  - id: leaseAnalysis
    intent: Analyze commercial lease terms for risk
    question: What does a commercial lease say about rent escalation and break options?
  - id: constructionProgress
    intent: Track construction progress with satellite imagery
    question: Has construction on a site advanced since last month?
  phrasing_ops: 3
  slug: coinrailz-com-real-estate-api
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  description: Informational technical risk and compliance-analysis outputs; not banking, legal, or regulated advice
  name: Coin Railz Risk & Compliance APIs API
  phrasing_intents:
  - id: fraudDetection
    intent: Check a transaction for fraud risk
    question: Is this on-chain transaction likely to be fraudulent?
  - id: creditRiskScore
    intent: Score a wallet's credit risk
    question: What is the on-chain credit risk score for a wallet?
  - id: complianceCheck
    intent: Check a wallet for compliance risk
    question: Is this wallet compliant with my configured data sources?
  phrasing_ops: 3
  slug: coinrailz-com-risk-compliance-apis-api
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  description: The Robinhood Chain API from Coin Railz — 5 operation(s) for robinhood chain.
  name: Coin Railz Robinhood Chain API
  phrasing_intents:
  - id: robinhoodTokenPrice
    intent: Get a token's price and pool on Robinhood Chain
    question: What is the price of a token on Robinhood Chain and which pool holds most liquidity?
  - id: robinhoodDexPools
    intent: List top DEX pools on Robinhood Chain
    question: Which DEX pools on Robinhood Chain have the most liquidity?
  - id: robinhoodChainStats
    intent: Get health stats for Robinhood Chain
    question: What is the current block height and gas price on Robinhood Chain?
  - id: rhStockPrice
    intent: Get live stock token price feeds on Robinhood Chain
    question: What are the live Chainlink prices for stock tokens like AAPL, NVDA or TSLA on Robinhood Chain?
  - id: rhBridgeUsdc
    intent: Bridge USDC to USDG on Robinhood Chain
    question: How do I get USDG into an agent wallet on Robinhood Chain?
  phrasing_ops: 5
  slug: coinrailz-com-robinhood-chain-api
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  description: The RWA & Tokenization API from Coin Railz — 2 operation(s) for rwa & tokenization.
  name: Coin Railz RWA & Tokenization API
  phrasing_intents:
  - id: rwaNavOracle
    intent: Get synthetic NAV for an RWA token
    question: What is the synthetic net asset value of a tokenized real estate or private credit token?
  - id: tokenizedYieldCompare
    intent: Compare tokenized treasury yields
    question: Which tokenized treasury protocol offers the highest APY?
  phrasing_ops: 2
  slug: coinrailz-com-rwa-tokenization-api
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  description: NASA/ESA satellite data APIs
  name: Coin Railz Satellite Intelligence API
  phrasing_intents:
  - id: satelliteEarthdata
    intent: Get a NASA Earthdata product for a location
    question: Can I get precipitation, sea surface temperature or soil moisture for a single coordinate?
  - id: earthdataGranules
    intent: Search NASA satellite granules by bounding box
    question: Can I find Landsat or Sentinel granules over a region for a date range?
  - id: earthdataPrecipitation
    intent: Get IMERG rain rate for a coordinate
    question: How much rain fell at a given latitude and longitude today?
  - id: earthdataSst
    intent: Get sea surface temperature for an ocean coordinate
    question: What is the sea surface temperature at a point in the ocean?
  - id: earthdataSoilMoisture
    intent: Get SMAP soil moisture for a coordinate
    question: How moist is the soil at a given latitude and longitude?
  - id: earthdataOceanColor
    intent: Get chlorophyll-a from MODIS Aqua
    question: What is the chlorophyll-a concentration in a body of water?
  - id: fireAlerts
    intent: Get active fire detections over an area
    question: What hot spots or active fires are detected within 20 km of a location?
  - id: weatherImagery
    intent: Get satellite weather imagery for a bounding box
    question: Can I get visible, infrared or water vapor weather imagery for a region?
  phrasing_ops: 12
  slug: coinrailz-com-satellite-intelligence-api
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: Non-custodial USDC yield portal on Solana — deposits into Kamino Lending. Agent signs and submits transactions; Coin Railz never holds funds.
  name: Coin Railz Solana Yield API
  phrasing_intents:
  - id: getSolanaYieldManifest
    intent: Get the Solana USDC yield portal guide
    question: What is the current APY on Kamino Lending for Solana USDC?
  - id: getSolanaYieldRates
    intent: Get live USDC APY on Kamino
    question: What is the current USDC yield on Kamino Lending?
  - id: getSolanaYieldStats
    intent: Check Kamino reserve health
    question: Is Kamino's USDC reserve healthy right now?
  - id: buildSolanaDepositTx
    intent: Build a Solana deposit transaction bundle
    question: How do I deposit USDC into Kamino on Solana?
  - id: confirmSolanaDeposit
    intent: Confirm a deposit after submitting it
    question: How do I confirm a deposit I already submitted on-chain?
  - id: getSolanaYieldPosition
    intent: Get my USDC position in Kamino
    question: How much USDC am I earning in Kamino right now?
  phrasing_ops: 6
  slug: coinrailz-com-solana-yield-api
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  description: Real-time market data and analysis
  name: Coin Railz Trading Intelligence API
  phrasing_intents:
  - id: gasPriceOracle
    intent: Get real-time gas prices for EVM chains
    question: What is the base fee and priority fee on Ethereum right now?
  - id: tokenMetadata
    intent: Look up ERC-20 token metadata
    question: What is the name, symbol and decimals of an ERC-20 token?
  - id: dexLiquidity
    intent: Check DEX liquidity depth for a token pair
    question: How much liquidity is in a Uniswap V3 pool for a token pair?
  - id: approvalManager
    intent: Check or generate token approvals
    question: What ERC-20 allowances does a wallet have before I swap tokens?
  - id: tokenPrice
    intent: Get token price, volume and market cap
    question: What is the price of a token and its 24h change?
  - id: tokenSentiment
    intent: Analyze social sentiment for a token
    question: Is social sentiment bullish or bearish for a token?
  - id: whaleAlerts
    intent: Get large-value wallet transfers
    question: Did a whale move a large amount of a token recently?
  - id: batchQuote
    intent: Get DEX swap quotes for many pairs
    question: Can I compare swap quotes for several token pairs in one call?
  phrasing_ops: 13
  slug: coinrailz-com-trading-intelligence-api
- baseURL: https://coinrailz.com/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: Non-custodial USDC yield vault — ERC-4626 auto-routing across Aave v3, Compound v3, and Morpho Blue on Base. No lockup, 0% exit fee.
  name: Coin Railz Yield API
  phrasing_intents:
  - id: getYieldManifest
    intent: Read the USDC yield vault manifest
    question: What is the current APY and fee structure of the USDC yield vault?
  - id: getYieldRates
    intent: Get live APY from Aave, Compound and Morpho
    question: What is the net APY on Aave v3, Compound v3 and Morpho Blue right now?
  - id: getYieldStats
    intent: Get vault TVL, rebalance and fees
    question: How much USDC is in the vault right now?
  - id: getDepositTx
    intent: Get a USDC deposit transaction
    question: How do I deposit USDC into the vault with a preset amount?
  - id: getRedeemTx
    intent: Get a USDC redemption transaction
    question: How do I redeem all my crUSDC shares for USDC?
  - id: getYieldPosition
    intent: Get a wallet's vault position
    question: How many crUSDC shares does my wallet hold and what is their value?
  - id: getYieldContract
    intent: Get vault contract addresses and ABI
    question: Where are the vault and USDC contract addresses?
  phrasing_ops: 7
  slug: coinrailz-com-yield-api
artifact_total: 34
common:
- group: company
  title: ''
  type: Blog
  url: https://coinrailz.com/blog/
- group: other
  href: https://artifacts.apis.io/coinrailz-com/capabilities/coinrailz-com-capability-edges.yml
  title: Coin Railz Business Capability Map
  type: CapabilityMap
  url: capabilities/coinrailz-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/coinrailz-com/overlays/coinrailz-com-agent-payment-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coinrailz-com-agent-payment-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/coinrailz-com/overlays/coinrailz-com-x402-services-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coinrailz-com-x402-services-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/coinrailz-com/security/coinrailz-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinrailz-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/coinrailz-com/authentication/coinrailz-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coinrailz-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://coinrailz.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://coinrailz.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://coinrailz.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://coinrailz.com/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://coinrailz.com/x402/catalog
- group: commercial
  title: ''
  type: Pricing
  url: https://coinrailz.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://coinrailz.com/free-agent-registration
- group: start
  title: API keys dashboard (/dashboard/api-keys 301s here)
  type: Login
  url: https://coinrailz.com/api-keys
- group: operate
  title: ''
  type: Support
  url: https://coinrailz.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coinrailz.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coinrailz.com/privacy-policy
- group: build
  title: GitHub (maintainer account tdnupe3; the coinrailz org named in package metadata does not exist)
  type: GitHubOrganization
  url: https://github.com/tdnupe3
- group: agent
  href: https://artifacts.apis.io/coinrailz-com/llms/coinrailz-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coinrailz-com-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://coinrailz.com/llms.txt
- group: other
  href: https://artifacts.apis.io/coinrailz-com/a2a/coinrailz-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/coinrailz-com-a2a.yml
- group: other
  title: Agent card (provider-hosted)
  type: AgentCard
  url: https://coinrailz.com/.well-known/agent-card.json
- group: agent
  href: https://artifacts.apis.io/coinrailz-com/mcp/coinrailz-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coinrailz-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/coinrailz-com/mcp/coinrailz-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coinrailz-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coinrailz-com/well-known/coinrailz-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coinrailz-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/coinrailz-com/well-known/coinrailz-com-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/coinrailz-com-api-catalog.json
- group: build
  href: https://artifacts.apis.io/coinrailz-com/well-known/coinrailz-com-ai-plugin.json
  title: ''
  type: OpenAIPluginManifest
  url: well-known/coinrailz-com-ai-plugin.json
- group: build
  href: https://artifacts.apis.io/coinrailz-com/packages/coinrailz-com-packages.yml
  title: ''
  type: Packages
  url: packages/coinrailz-com-packages.yml
- group: build
  href: https://artifacts.apis.io/coinrailz-com/packages/coinrailz-com-packages.yml
  title: ''
  type: SDKs
  url: packages/coinrailz-com-packages.yml
- group: design
  href: https://artifacts.apis.io/coinrailz-com/conformance/coinrailz-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coinrailz-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/coinrailz-com/errors/coinrailz-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coinrailz-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coinrailz-com/lifecycle/coinrailz-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coinrailz-com-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/coinrailz-com/sandbox/coinrailz-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/coinrailz-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/coinrailz-com/conventions/coinrailz-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coinrailz-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/coinrailz-com/conventions/coinrailz-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/coinrailz-com-conventions.yml
- group: other
  href: https://artifacts.apis.io/coinrailz-com/regulatory/coinrailz-com-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/coinrailz-com-regulatory-posture.yml
- group: commercial
  href: https://artifacts.apis.io/coinrailz-com/plans/coinrailz-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coinrailz-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coinrailz-com/rate-limits/coinrailz-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coinrailz-com-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/coinrailz-com/security/coinrailz-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coinrailz-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/coinrailz-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/coinrailz-com/well-known/coinrailz-com-agent-instructions.json
  title: ''
  type: AgentInstructions
  url: well-known/coinrailz-com-agent-instructions.json
- group: other
  href: https://artifacts.apis.io/coinrailz-com/well-known/coinrailz-com-x402.json
  title: ''
  type: X402
  url: well-known/coinrailz-com-x402.json
- group: commercial
  href: https://artifacts.apis.io/coinrailz-com/terms/coinrailz-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coinrailz-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coinrailz-com/privacy/coinrailz-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coinrailz-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coinrailz-com/eligibility/coinrailz-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coinrailz-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coinrailz-com/ai-preferences/coinrailz-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coinrailz-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coinrailz-com/data-license/coinrailz-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coinrailz-com-data-license.yml
created: '2026-09-19'
description: 'Coin Railz (Kellogg Holdings LLC) is pay-per-call financial and data infrastructure built for autonomous AI agents: 80 metered services - crypto and DeFi intelligence, trading signals, wallet and contract risk, prediction-market odds (Kalshi, Polymarket), NASA/ESA satellite data, IoT/DePIN feeds, AI inference, real estate and compliance checks - paid per request with x402 USDC micropayments on Base, Arc and Solana, or with card-funded prepaid credits. It publishes two OpenAPIs, a conformant A2A agent card, an open remote MCP server with 80 tools, an llms.txt, MPP and AP2 payment manifests, and an ERC-4626 USDC yield vault.'
finops:
- has_sources: true
  method: derived
  name: Coin Railz Finops
  primary_unit: call (usdc)
  service_category: ''
  slug: coinrailz-com-finops
  template: false
image: https://coinrailz.com/apple-touch-icon.png
layout: provider
mcp_servers:
- description: 'Coin Railz operates a remote MCP server on its primary domain: POST https://coinrailz.com/mcp with {jsonrpc:2.0, method:tools/list} returned 80 tools with inputSchema and outputSchema, anonymously (GE'
  name: Coin Railz MCP Server
  slug: coin-railz-mcp-server
modified: '2026-10-06'
name: Coin Railz
nav: Providers
network: true
overview: 'Coin Railz publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including AI Services API, Base Native API, DeFi & Yield API, and 19 more. Tagged areas include Company, Payments, Agents, x402, and Micropayments.


  The Coin Railz catalog on APIs.io includes 1 Spectral governance ruleset.


  Coin Railz''s developer surface includes engineering blog, authentication, documentation, getting-started guide, API reference, pricing, signup flow, and 40 more developer resources.'
plans:
- name: Coin Railz Plans Pricing
  plan_count: 11
  slug: coinrailz-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: Coin Railz Rate Limits
  slug: coinrailz-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Coin Railz API Rules
  rule_count: 56
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 10
  slug: coinrailz-com-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.63
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 63.6
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 52.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coinrailz-com/coinrailz-com-2026-10-11T103128.png
security:
- kind: authentication
  name: Coin Railz Authentication
  slug: coinrailz-com-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Coin Railz Domain Security
  slug: coinrailz-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Coin Railz Vulnerability Disclosure
  slug: coinrailz-com-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: Buy prepaid credits by card (hosted checkout)
  slug: coinrailz-com-buy-credits-by-card
  url: https://artifacts.apis.io/coinrailz-com/skills/coinrailz-com-buy-credits-by-card.md
- name: Onboard an agent with the free trial key
  slug: coinrailz-com-onboard-with-trial-key
  url: https://artifacts.apis.io/coinrailz-com/skills/coinrailz-com-onboard-with-trial-key.md
- name: Park idle USDC in the yield vault
  slug: coinrailz-com-park-usdc-in-yield-vault
  url: https://artifacts.apis.io/coinrailz-com/skills/coinrailz-com-park-usdc-in-yield-vault.md
- name: Pay for a single call with x402 USDC
  slug: coinrailz-com-pay-per-call-with-x402
  url: https://artifacts.apis.io/coinrailz-com/skills/coinrailz-com-pay-per-call-with-x402.md
slug: coinrailz-com
tags:
- Company
- Payments
- Agents
- x402
- Micropayments
- Cryptocurrency
- DeFi
- Blockchain
- Stablecoins
- USDC
- Prediction Markets
- Satellite Data
- IoT
- Trading
- Compliance
- MCP
- A2A
website: https://coinrailz.com/
---
