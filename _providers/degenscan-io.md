---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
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
    idempotency: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Degenscan Intel Agentic Access
  operation_count: 152
  slug: degenscan-io-agentic-access
  summary_line: 152 operations · 8 acting
api_count: 1
apis:
- description: Remote MCP server over streamable HTTP exposing the Degenscan Intel tools (event feed, impacts, funding and carry, liquidations, options, token risk, Polymarket, AI model prices and the forecast oracl
  name: Degenscan Intel MCP Server
  slug: degenscan-intel-mcp
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Agent API from Degenscan Intel, for agent.
  name: Degenscan Intel Agent API
  slug: degenscan-io-agent-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Agent Readiness API from Degenscan Intel, for agent readiness.
  name: Degenscan Intel Agent Readiness API
  slug: degenscan-io-agent-readiness-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Ai Adoption API from Degenscan Intel, for ai adoption.
  name: Degenscan Intel Ai Adoption API
  slug: degenscan-io-ai-adoption-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Ai API from Degenscan Intel, for ai.
  name: Degenscan Intel AI API
  slug: degenscan-io-ai-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Ai Regulation API from Degenscan Intel, for ai regulation.
  name: Degenscan Intel Ai Regulation API
  slug: degenscan-io-ai-regulation-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Ai Research API from Degenscan Intel, for ai research.
  name: Degenscan Intel Ai Research API
  slug: degenscan-io-ai-research-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Airfare API from Degenscan Intel, for airfare.
  name: Degenscan Intel Airfare API
  slug: degenscan-io-airfare-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Base API from Degenscan Intel, for base.
  name: Degenscan Intel Base API
  slug: degenscan-io-base-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Batch API from Degenscan Intel, for batch.
  name: Degenscan Intel Batch API
  slug: degenscan-io-batch-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Best Model For Task API from Degenscan Intel, for best model for task.
  name: Degenscan Intel Best Model For Task API
  slug: degenscan-io-best-model-for-task-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Br API from Degenscan Intel, for br.
  name: Degenscan Intel Br API
  slug: degenscan-io-br-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Brief API from Degenscan Intel, for brief.
  name: Degenscan Intel Brief API
  slug: degenscan-io-brief-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Calendar API from Degenscan Intel, for calendar.
  name: Degenscan Intel Calendar API
  slug: degenscan-io-calendar-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Candles API from Degenscan Intel, for candles.
  name: Degenscan Intel Candles API
  slug: degenscan-io-candles-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Carry API from Degenscan Intel, for carry.
  name: Degenscan Intel Carry API
  slug: degenscan-io-carry-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Cheapest Llm API from Degenscan Intel, for cheapest llm.
  name: Degenscan Intel Cheapest Llm API
  slug: degenscan-io-cheapest-llm-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Coin API from Degenscan Intel, for coin.
  name: Degenscan Intel Coin API
  slug: degenscan-io-coin-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Coin Snapshot API from Degenscan Intel, for coin snapshot.
  name: Degenscan Intel Coin Snapshot API
  slug: degenscan-io-coin-snapshot-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Coinbase Perps Funding API from Degenscan Intel, for coinbase perps funding.
  name: Degenscan Intel Coinbase Perps Funding API
  slug: degenscan-io-coinbase-perps-funding-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Company API from Degenscan Intel, for company.
  name: Degenscan Intel Company API
  slug: degenscan-io-company-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Company Growth API from Degenscan Intel, for company growth.
  name: Degenscan Intel Company Growth API
  slug: degenscan-io-company-growth-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Crypto News API from Degenscan Intel, for crypto news.
  name: Degenscan Intel Crypto News API
  slug: degenscan-io-crypto-news-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Crypto Price API from Degenscan Intel, for crypto price.
  name: Degenscan Intel Crypto Price API
  slug: degenscan-io-crypto-price-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Defi API from Degenscan Intel, for defi.
  name: Degenscan Intel Defi API
  slug: degenscan-io-defi-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Defi Yields API from Degenscan Intel, for defi yields.
  name: Degenscan Intel Defi Yields API
  slug: degenscan-io-defi-yields-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Deribit API from Degenscan Intel, for deribit.
  name: Degenscan Intel Deribit API
  slug: degenscan-io-deribit-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Deribit Perps API from Degenscan Intel, for deribit perps.
  name: Degenscan Intel Deribit Perps API
  slug: degenscan-io-deribit-perps-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Derivs API from Degenscan Intel, for derivs.
  name: Degenscan Intel Derivs API
  slug: degenscan-io-derivs-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Economic Calendar API from Degenscan Intel, for economic calendar.
  name: Degenscan Intel Economic Calendar API
  slug: degenscan-io-economic-calendar-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Events API from Degenscan Intel, for events.
  name: Degenscan Intel Events API
  slug: degenscan-io-events-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Explain API from Degenscan Intel, for explain.
  name: Degenscan Intel Explain API
  slug: degenscan-io-explain-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Filings API from Degenscan Intel, for filings.
  name: Degenscan Intel Filings API
  slug: degenscan-io-filings-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Flight Prices API from Degenscan Intel, for flight prices.
  name: Degenscan Intel Flight Prices API
  slug: degenscan-io-flight-prices-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Free Images API from Degenscan Intel, for free images.
  name: Degenscan Intel Free Images API
  slug: degenscan-io-free-images-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Funding API from Degenscan Intel, for funding.
  name: Degenscan Intel Funding API
  slug: degenscan-io-funding-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Funding Arbitrage API from Degenscan Intel, for funding arbitrage.
  name: Degenscan Intel Funding Arbitrage API
  slug: degenscan-io-funding-arbitrage-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Funding Rate API from Degenscan Intel, for funding rate.
  name: Degenscan Intel Funding Rate API
  slug: degenscan-io-funding-rate-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Funding Rates API from Degenscan Intel, for funding rates.
  name: Degenscan Intel Funding Rates API
  slug: degenscan-io-funding-rates-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Gas API from Degenscan Intel, for gas.
  name: Degenscan Intel Gas API
  slug: degenscan-io-gas-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Gas Price API from Degenscan Intel, for gas price.
  name: Degenscan Intel Gas Price API
  slug: degenscan-io-gas-price-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Graph API from Degenscan Intel, for graph.
  name: Degenscan Intel Graph API
  slug: degenscan-io-graph-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Growth Teardown API from Degenscan Intel, for growth teardown.
  name: Degenscan Intel Growth Teardown API
  slug: degenscan-io-growth-teardown-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Hl API from Degenscan Intel, for hl.
  name: Degenscan Intel Hl API
  slug: degenscan-io-hl-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Honeypot Check API from Degenscan Intel, for honeypot check.
  name: Degenscan Intel Honeypot Check API
  slug: degenscan-io-honeypot-check-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Impact API from Degenscan Intel, for impact.
  name: Degenscan Intel Impact API
  slug: degenscan-io-impact-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Import Data API from Degenscan Intel, for import data.
  name: Degenscan Intel Import Data API
  slug: degenscan-io-import-data-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Keys API from Degenscan Intel, for keys.
  name: Degenscan Intel Keys API
  slug: degenscan-io-keys-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Licensed Images API from Degenscan Intel, for licensed images.
  name: Degenscan Intel Licensed Images API
  slug: degenscan-io-licensed-images-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Liquidations API from Degenscan Intel, for liquidations.
  name: Degenscan Intel Liquidations API
  slug: degenscan-io-liquidations-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Llm Cost API from Degenscan Intel, for llm cost.
  name: Degenscan Intel Llm Cost API
  slug: degenscan-io-llm-cost-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Llm Prices API from Degenscan Intel, for llm prices.
  name: Degenscan Intel Llm Prices API
  slug: degenscan-io-llm-prices-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Market Pulse API from Degenscan Intel, for market pulse.
  name: Degenscan Intel Market Pulse API
  slug: degenscan-io-market-pulse-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Max Pain API from Degenscan Intel, for max pain.
  name: Degenscan Intel Max Pain API
  slug: degenscan-io-max-pain-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Mcp API from Degenscan Intel, for mcp.
  name: Degenscan Intel MCP API
  slug: degenscan-io-mcp-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Media API from Degenscan Intel, for media.
  name: Degenscan Intel Media API
  slug: degenscan-io-media-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Metrics API from Degenscan Intel, for metrics.
  name: Degenscan Intel Metrics API
  slug: degenscan-io-metrics-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The News API from Degenscan Intel, for news.
  name: Degenscan Intel News API
  slug: degenscan-io-news-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Ohlcv API from Degenscan Intel, for ohlcv.
  name: Degenscan Intel Ohlcv API
  slug: degenscan-io-ohlcv-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Options API from Degenscan Intel, for options.
  name: Degenscan Intel Options API
  slug: degenscan-io-options-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Options Volatility API from Degenscan Intel, for options volatility.
  name: Degenscan Intel Options Volatility API
  slug: degenscan-io-options-volatility-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Oracle API from Degenscan Intel, for oracle.
  name: Degenscan Intel Oracle API
  slug: degenscan-io-oracle-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Perp Basis API from Degenscan Intel, for perp basis.
  name: Degenscan Intel Perp Basis API
  slug: degenscan-io-perp-basis-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Plans API from Degenscan Intel, for plans.
  name: Degenscan Intel Plans API
  slug: degenscan-io-plans-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Polymarket API from Degenscan Intel, for polymarket.
  name: Degenscan Intel Polymarket API
  slug: degenscan-io-polymarket-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Polymarket Events API from Degenscan Intel, for polymarket events.
  name: Degenscan Intel Polymarket Events API
  slug: degenscan-io-polymarket-events-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Polymarket Leaderboard API from Degenscan Intel, for polymarket leaderboard.
  name: Degenscan Intel Polymarket Leaderboard API
  slug: degenscan-io-polymarket-leaderboard-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Polymarket Markets API from Degenscan Intel, for polymarket markets.
  name: Degenscan Intel Polymarket Markets API
  slug: degenscan-io-polymarket-markets-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Prediction Markets API from Degenscan Intel, for prediction markets.
  name: Degenscan Intel Prediction Markets API
  slug: degenscan-io-prediction-markets-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Price API from Degenscan Intel, for price.
  name: Degenscan Intel Price API
  slug: degenscan-io-price-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Product Recalls API from Degenscan Intel, for product recalls.
  name: Degenscan Intel Product Recalls API
  slug: degenscan-io-product-recalls-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Product Research API from Degenscan Intel, for product research.
  name: Degenscan Intel Product Research API
  slug: degenscan-io-product-research-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Products API from Degenscan Intel, for products.
  name: Degenscan Intel Products API
  slug: degenscan-io-products-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Pulse API from Degenscan Intel, for pulse.
  name: Degenscan Intel Pulse API
  slug: degenscan-io-pulse-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Regime API from Degenscan Intel, for regime.
  name: Degenscan Intel Regime API
  slug: degenscan-io-regime-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Sec Filings API from Degenscan Intel, for sec filings.
  name: Degenscan Intel Sec Filings API
  slug: degenscan-io-sec-filings-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Smart Money API from Degenscan Intel, for smart money.
  name: Degenscan Intel Smart Money API
  slug: degenscan-io-smart-money-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Sources API from Degenscan Intel, for sources.
  name: Degenscan Intel Sources API
  slug: degenscan-io-sources-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Speech To Text Models API from Degenscan Intel, for speech to text models.
  name: Degenscan Intel Speech To Text Models API
  slug: degenscan-io-speech-to-text-models-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Stablecoin Supply API from Degenscan Intel, for stablecoin supply.
  name: Degenscan Intel Stablecoin Supply API
  slug: degenscan-io-stablecoin-supply-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Stablecoin Yield API from Degenscan Intel, for stablecoin yield.
  name: Degenscan Intel Stablecoin Yield API
  slug: degenscan-io-stablecoin-yield-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Stablecoins API from Degenscan Intel, for stablecoins.
  name: Degenscan Intel Stablecoins API
  slug: degenscan-io-stablecoins-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Token API from Degenscan Intel, for token.
  name: Degenscan Intel Token API
  slug: degenscan-io-token-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Token Risk API from Degenscan Intel, for token risk.
  name: Degenscan Intel Token Risk API
  slug: degenscan-io-token-risk-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Topic Demand API from Degenscan Intel, for topic demand.
  name: Degenscan Intel Topic Demand API
  slug: degenscan-io-topic-demand-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Topic Timeline API from Degenscan Intel, for topic timeline.
  name: Degenscan Intel Topic Timeline API
  slug: degenscan-io-topic-timeline-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Topics API from Degenscan Intel, for topics.
  name: Degenscan Intel Topics API
  slug: degenscan-io-topics-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Travel API from Degenscan Intel, for travel.
  name: Degenscan Intel Travel API
  slug: degenscan-io-travel-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Treasury API from Degenscan Intel, for treasury.
  name: Degenscan Intel Treasury API
  slug: degenscan-io-treasury-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Treasury Auctions API from Degenscan Intel, for treasury auctions.
  name: Degenscan Intel Treasury Auctions API
  slug: degenscan-io-treasury-auctions-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Universe API from Degenscan Intel, for universe.
  name: Degenscan Intel Universe API
  slug: degenscan-io-universe-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Usd Brl API from Degenscan Intel, for usd brl.
  name: Degenscan Intel Usd Brl API
  slug: degenscan-io-usd-brl-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Usdc Yield API from Degenscan Intel, for usdc yield.
  name: Degenscan Intel Usdc Yield API
  slug: degenscan-io-usdc-yield-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Viral Videos API from Degenscan Intel, for viral videos.
  name: Degenscan Intel Viral Videos API
  slug: degenscan-io-viral-videos-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Wallet Balance API from Degenscan Intel, for wallet balance.
  name: Degenscan Intel Wallet Balance API
  slug: degenscan-io-wallet-balance-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Whale Transfers API from Degenscan Intel, for whale transfers.
  name: Degenscan Intel Whale Transfers API
  slug: degenscan-io-whale-transfers-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Whales API from Degenscan Intel, for whales.
  name: Degenscan Intel Whales API
  slug: degenscan-io-whales-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Wikipedia Pageviews API from Degenscan Intel, for wikipedia pageviews.
  name: Degenscan Intel Wikipedia Pageviews API
  slug: degenscan-io-wikipedia-pageviews-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Youtube API from Degenscan Intel, for youtube.
  name: Degenscan Intel YouTube API
  slug: degenscan-io-youtube-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Youtube Channel Growth API from Degenscan Intel, for youtube channel growth.
  name: Degenscan Intel Youtube Channel Growth API
  slug: degenscan-io-youtube-channel-growth-api
- baseURL: https://intel.degenscan.io
  baseurl_source: declared
  description: The Youtube Outliers API from Degenscan Intel, for youtube outliers.
  name: Degenscan Intel Youtube Outliers API
  slug: degenscan-io-youtube-outliers-api
artifact_total: 112
common:
- group: other
  href: https://artifacts.apis.io/degenscan-io/capabilities/degenscan-io-capability-edges.yml
  title: Degenscan Intel Business Capability Map
  type: CapabilityMap
  url: capabilities/degenscan-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/degenscan-io/agentic-access/degenscan-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/degenscan-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/degenscan-io/rate-limits/degenscan-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/degenscan-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/degenscan-io/plans/degenscan-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/degenscan-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/degenscan-io/rules/degenscan-io-rules.yml
  title: ''
  type: Spectral
  url: rules/degenscan-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/degenscan-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/degenscan-io/conventions/degenscan-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/degenscan-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/degenscan-io/conventions/degenscan-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/degenscan-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/degenscan-io/errors/degenscan-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/degenscan-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/degenscan-io/conformance/degenscan-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/degenscan-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/degenscan-io/overlays/degenscan-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/degenscan-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/degenscan-io/llms/degenscan-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/degenscan-io-llms.txt
- group: other
  href: https://artifacts.apis.io/degenscan-io/a2a/degenscan-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/degenscan-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/degenscan-io/mcp/degenscan-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/degenscan-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/degenscan-io/mcp/degenscan-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/degenscan-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/degenscan-io/hosts/degenscan-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/degenscan-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/degenscan-io/integrations/degenscan-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/degenscan-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/degenscan-io/vendors/degenscan-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/degenscan-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/degenscan-io/packages/degenscan-io-packages.yml
  title: ''
  type: SDKs
  url: packages/degenscan-io-packages.yml
- group: build
  href: https://artifacts.apis.io/degenscan-io/packages/degenscan-io-packages.yml
  title: ''
  type: Packages
  url: packages/degenscan-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/degenscan-io/authentication/degenscan-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/degenscan-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/degenscan-io/security/degenscan-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/degenscan-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://degenscan.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://intel.degenscan.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://intel.degenscan.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://intel.degenscan.io/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://intel.degenscan.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://degenscan.io/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://degenscan.io/privacy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tradewr333-lgtm
- group: operate
  title: ''
  type: Support
  url: https://intel.degenscan.io/ajuda
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://degenscan.io/privacy.html
created: '2026-12-23'
description: Degenscan Intel is the market-event intelligence API of Degenscan (Degen Scanner), operated by Marbella Collins LLC (Florida, USA). It normalizes primary sources such as SEC EDGAR, the Federal Reserve, the Federal Register, USGS, NOAA/NHC, Nasdaq halts, DefiLlama, Polymarket and Hyperliquid into one event schema, scores each event into per-asset impacts, and adds token contract risk verdicts, perp funding and carry data, options analytics and calibrated probability forecasts with a public Brier track record. It is served as a REST API with an OpenAPI contract and as a remote MCP server, paid per call in USDC over x402 or with an API key. The same company sells the Scavenger automated trading bots at degenscan.io.
layout: provider
mcp_servers:
- description: Remote MCP server at intel.degenscan.io; 77 tools listed.
  name: Degenscan Intel MCP Server
  slug: degenscan-intel
modified: '2026-12-23'
name: Degenscan Intel
nav: Providers
network: true
overview: 'Degenscan Intel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 101 APIs, including Agent API, Agent Readiness API, Ai Adoption API, and 98 more. Tagged areas include Company, Market Data, Cryptocurrency, Trading, and Prediction Markets.


  The Degenscan Intel catalog on APIs.io includes 1 Spectral governance ruleset.


  Degenscan Intel''s developer surface includes authentication, documentation, API reference, pricing, support, and 27 more developer resources.'
plans:
- name: Degenscan Intel Plans Pricing
  plan_count: 5
  slug: degenscan-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: Degenscan Intel Rate Limits
  slug: degenscan-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Degenscan Intel API Rules
  rule_count: 43
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 5
  slug: degenscan-io-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 20.6
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.58
  coverage:
    artifact_dirs: 23
    catalog_earned: 59.5
    catalog_earned_first_party: 20.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 55.1
    developer_ergonomics: 50.6
    discoverability: 71.7
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 100
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Degenscan Intel Authentication
  slug: degenscan-io-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Degenscan Intel Domain Security
  slug: degenscan-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: catalyst-scan-for-ticker
  slug: degenscan-io-catalyst-scan-for-ticker
  url: https://artifacts.apis.io/degenscan-io/skills/degenscan-io-catalyst-scan-for-ticker.md
- name: pre-trade-perp-check
  slug: degenscan-io-pre-trade-perp-check
  url: https://artifacts.apis.io/degenscan-io/skills/degenscan-io-pre-trade-perp-check.md
- name: prediction-market-research
  slug: degenscan-io-prediction-market-research
  url: https://artifacts.apis.io/degenscan-io/skills/degenscan-io-prediction-market-research.md
- name: token-safety-check
  slug: degenscan-io-token-safety-check
  url: https://artifacts.apis.io/degenscan-io/skills/degenscan-io-token-safety-check.md
slug: degenscan-io
tags:
- Company
- Market Data
- Cryptocurrency
- Trading
- Prediction Markets
- x402
- MCP
- AI Agents
- Financial Data
- Forecasting
website: https://degenscan.io/
---
