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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 79.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 3
  name: 0xArchive Agentic Access
  operation_count: 711
  slug: 0xarchive-agentic-access
  summary_line: 711 operations · 56 acting · 3 human-in-the-loop
api_count: 4
apis:
- description: Real-time subscriptions for supported Hyperliquid and Lighter channels and historical replay for Hyperliquid and Lighter. Clients authenticate during the handshake with a bearer API key.
  name: 0xArchive WebSocket API
  slug: 0xarchive-websocket-api
- description: Read-only market-data discovery and retrieval for MCP clients. Hosted MCP uses client-managed OAuth and requires no 0xArchive API key.
  name: 0xArchive Hosted MCP
  slug: 0xarchive-hosted-mcp
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  conformant_ops: 1
  description: 'Data quality monitoring: system status, coverage, incidents, latency, and SLA metrics.'
  name: 0xArchive Data Quality API
  phrasing_intents:
  - id: getDataQualityStatus
    intent: Check overall data system health
    question: Is any exchange or data type currently degraded?
  - id: getDataQualityCoverage
    intent: Summarize data coverage across venues
    question: How far back does archived data go for each venue family?
  - id: getExchangeCoverage
    intent: Get data coverage for one exchange
    question: What data coverage exists for a single exchange like Lighter?
  - id: getSymbolCoverage
    intent: Find data gaps for one symbol
    question: Are there missing periods in the archived data for a specific coin?
  - id: listIncidents
    intent: List data quality incidents
    question: Which data quality incidents have been reported recently?
  - id: getIncident
    intent: Get one data quality incident
    question: What happened in a specific data quality incident?
  - id: getLatencyMetrics
    intent: Get current latency metrics
    question: How much latency is there on WebSocket and REST data right now?
  - id: getSlaMetrics
    intent: Get monthly SLA compliance metrics
    question: Did uptime and completeness meet the SLA targets last month?
  phrasing_ops: 8
  slug: 0xarchive-data-quality-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'HIP-3 market breadth snapshots: percentage of eligible instruments trading above their current UTC-session VWAP.'
  name: 0xArchive HIP-3 Builder Perps - Breadth API
  phrasing_intents:
  - id: getHip3BreadthAboveVwapCurrent
    intent: Get current HIP-3 breadth above session VWAP
    question: What share of HIP-3 markets is trading above session VWAP right now?
  - id: getHip3BreadthAboveVwap
    intent: Get HIP-3 breadth above VWAP history
    question: How has HIP-3 market breadth above VWAP changed over the past week?
  phrasing_ops: 2
  slug: 0xarchive-hip-3-builder-perps-breadth-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'HIP-3 Builder Perps OHLCV candle data. Intervals: 1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w. Coverage is symbol-specific; verify the selected market before choosing a time range.'
  name: 0xArchive HIP-3 Builder Perps - Candles API
  phrasing_intents:
  - id: getHip3Candles
    intent: Get OHLCV candles for a HIP-3 builder perp
    question: Can I get hourly candles for a HIP-3 market like km:US500?
  phrasing_ops: 1
  slug: 0xarchive-hip-3-builder-perps-candles-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'HIP-3 convenience endpoints: freshness, summary, and price history.'
  name: 0xArchive HIP-3 Builder Perps - Convenience API
  phrasing_intents:
  - id: getHip3Freshness
    intent: Check how fresh a HIP-3 coin's data is
    question: When was each data type last updated for a HIP-3 coin?
  - id: getHip3Summary
    intent: Get a one-call HIP-3 market summary
    question: Can I get a HIP-3 market's price, funding and open interest in one call?
  - id: getHip3PriceHistory
    intent: Get HIP-3 mark, oracle and mid price history
    question: Can I get only price fields over time for a HIP-3 coin?
  - id: getHip3Cvd
    intent: Get cumulative volume delta for a HIP-3 perp
    question: Is buying or selling pressure winning on a builder perp each hour?
  phrasing_ops: 4
  slug: 0xarchive-hip-3-builder-perps-convenience-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Full-depth aggregated L2 order book snapshots, checkpoint history, and diffs for HIP-3 builder perps derived from L4 data. Full-depth checkpoints and diffs where available.
  name: 0xArchive HIP-3 Builder Perps - Full-Depth L2 Order Book API
  phrasing_intents:
  - id: getHip3FullDepthL2Orderbook
    intent: Get a full-depth HIP-3 L2 book snapshot
    question: Can I see a HIP-3 book beyond the native 20 levels?
  - id: getHip3FullDepthL2History
    intent: Get full-depth HIP-3 L2 checkpoint history
    question: Can I page past full-depth L2 checkpoints for a builder perp?
  - id: getHip3FullDepthL2Diffs
    intent: Get tick-level full-depth HIP-3 L2 diffs
    question: How do I replay every tick change to a HIP-3 aggregated book?
  phrasing_ops: 3
  slug: 0xarchive-hip-3-builder-perps-full-depth-l2-order-book-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: HIP-3 Builder Perps funding rate history. Coverage is symbol-specific; inspect `/v1/symbols` `coverage_by_type.funding` before choosing a time range.
  name: 0xArchive HIP-3 Builder Perps - Funding API
  phrasing_intents:
  - id: getHip3FundingHistory
    intent: Get HIP-3 funding rate history
    question: What were a builder perp's historical funding rates?
  - id: getCurrentHip3Funding
    intent: Get the latest HIP-3 funding rate
    question: What is the funding rate on a HIP-3 market right now?
  phrasing_ops: 2
  slug: 0xarchive-hip-3-builder-perps-funding-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: HIP-3 Builder Perps instrument discovery. Use this route with `/v1/symbols` `coverage_by_type` to resolve the current inventory and schema-specific dates.
  name: 0xArchive HIP-3 Builder Perps - Instruments API
  phrasing_intents:
  - id: listHip3Instruments
    intent: List available HIP-3 builder perps
    question: Which builder-deployed perpetuals are live on Hyperliquid?
  - id: getHip3Instrument
    intent: Get one HIP-3 instrument
    question: What are the latest details of a single HIP-3 market?
  phrasing_ops: 2
  slug: 0xarchive-hip-3-builder-perps-instruments-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Individual order-level (L4) orderbook data for HIP-3 builder perps.
  name: 0xArchive HIP-3 Builder Perps - L4 Order Book API
  phrasing_intents:
  - id: getHip3L4Orderbook
    intent: Get an order-level L4 book for a HIP-3 perp
    question: Can I see individual resting orders with IDs on a HIP-3 book?
  - id: getHip3L4Diffs
    intent: Get per-order HIP-3 L4 diff events
    question: How do I see each order placement, fill and cancel on a builder perp book?
  - id: getHip3L4History
    intent: List HIP-3 L4 checkpoints for replay
    question: Which full L4 snapshots can I replay from on a HIP-3 market?
  phrasing_ops: 3
  slug: 0xarchive-hip-3-builder-perps-l4-order-book-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: HIP-3 Builder Perps liquidation-related fills. Coverage is symbol-specific; verify the selected market before choosing a time range.
  name: 0xArchive HIP-3 Builder Perps - Liquidations API
  phrasing_intents:
  - id: getHip3Liquidations
    intent: Get liquidation fills for a HIP-3 perp
    question: Which liquidations hit a builder perp since a given time?
  - id: getHip3LiquidationVolume
    intent: Get bucketed HIP-3 liquidation volume
    question: How much liquidation volume hit a builder perp per hour?
  phrasing_ops: 2
  slug: 0xarchive-hip-3-builder-perps-liquidations-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: HIP-3 Builder Perps historical open interest data. Coverage is symbol-specific; inspect `/v1/symbols` `coverage_by_type.oi` before choosing a time range.
  name: 0xArchive HIP-3 Builder Perps - Open Interest API
  phrasing_intents:
  - id: getHip3OpenInterest
    intent: Get HIP-3 open interest history
    question: How has open interest in a builder perp changed over time?
  - id: getCurrentHip3OpenInterest
    intent: Get current HIP-3 open interest
    question: What is the open interest on a HIP-3 market right now?
  phrasing_ops: 2
  slug: 0xarchive-hip-3-builder-perps-open-interest-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'HIP-3 oracle data: the latest deployer-pushed external reference price and mark price, and the instantaneous discovery bounds for a market.'
  name: 0xArchive HIP-3 Builder Perps - Oracle API
  phrasing_intents:
  - id: getHip3OracleExternalPrice
    intent: Get a HIP-3 deployer's external reference price
    question: What external reference price has the deployer pushed for a HIP-3 market?
  - id: getHip3OracleDiscoveryBounds
    intent: Get HIP-3 price discovery bounds
    question: What price range can a HIP-3 market trade within right now?
  phrasing_ops: 2
  slug: 0xarchive-hip-3-builder-perps-oracle-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: HIP-3 Builder Perps venue-native L2 order book snapshots. Native Hyperliquid source snapshots are capped at 20 levels per side; use the full-depth L2 routes for full-depth aggregated L2.
  name: 0xArchive HIP-3 Builder Perps - Order Book API
  phrasing_intents:
  - id: getHip3Orderbook
    intent: Get the native 20-level HIP-3 L2 book
    question: Can I get the top 20 price levels of a HIP-3 book at a past moment?
  - id: getHip3OrderbookHistory
    intent: Get native 20-level HIP-3 L2 book history
    question: Can I pull a series of native HIP-3 book snapshots over a range?
  phrasing_ops: 2
  slug: 0xarchive-hip-3-builder-perps-order-book-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Order lifecycle events for HIP-3 builder perps.
  name: 0xArchive HIP-3 Builder Perps - Orders API
  phrasing_intents:
  - id: getHip3OrderHistory
    intent: Get order lifecycle events for a HIP-3 perp
    question: Can I see every placement, fill and cancel on a builder perp?
  - id: getHip3OrderFlow
    intent: Get per-minute order flow for a HIP-3 perp
    question: How fast are orders being placed and cancelled on a builder perp?
  - id: getHip3Tpsl
    intent: Get HIP-3 take-profit and stop-loss events
    question: When were TP/SL orders placed or triggered on a builder perp?
  phrasing_ops: 3
  slug: 0xarchive-hip-3-builder-perps-orders-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: HIP-3 Builder Perps historical trade/fill data. Coverage is symbol-specific; inspect `/v1/symbols` `coverage_by_type.trades` before choosing a time range.
  name: 0xArchive HIP-3 Builder Perps - Trades API
  phrasing_intents:
  - id: getHip3Trades
    intent: Get historical HIP-3 trades
    question: Can I get every fill for a builder perp over a time range?
  - id: getHip3RecentTrades
    intent: Get the latest HIP-3 trades
    question: What were the last trades on a HIP-3 market?
  phrasing_ops: 2
  slug: 0xarchive-hip-3-builder-perps-trades-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Behavioral metrics for wallets trading HIP-3 markets: daily wallet classification with filtering and sorting, and a profile for one wallet covering order mix, sizes, cancel speed, maker share, fees an'
  name: 0xArchive HIP-3 Builder Perps - Wallets API
  phrasing_intents:
  - id: classifyHip3Wallets
    intent: Classify active HIP-3 wallets by behavior
    question: Which wallets trade the most volume on HIP-3 builder perps each day?
  phrasing_ops: 1
  slug: 0xarchive-hip-3-builder-perps-wallets-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Projected HIP-3 forced-liquidation levels computed from clearinghouse positions and margin state, bucketed by price around the mark, with snapshot history.
  name: 0xArchive HIP-3 - Liquidations API
  phrasing_intents:
  - id: getHip3LiquidationLevels
    intent: See projected HIP-3 liquidation levels
    question: At what prices would HIP-3 positions get force-liquidated?
  - id: getHip3LiquidationLevelsHistory
    intent: Get past HIP-3 liquidation level snapshots
    question: How have projected HIP-3 liquidation clusters shifted over time?
  phrasing_ops: 2
  slug: 0xarchive-hip-3-liquidations-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'HIP-3 trigger levels: pending stop-loss and take-profit orders grouped into price buckets near the current price, with snapshot history.'
  name: 0xArchive HIP-3 - Orders API
  phrasing_intents:
  - id: getHip3TriggerLevels
    intent: See pending HIP-3 stop and take-profit levels
    question: Where are pending stop-losses clustered on a HIP-3 market?
  - id: getHip3TriggerLevelsHistory
    intent: Get past HIP-3 trigger level snapshots
    question: How have pending HIP-3 stop and take-profit clusters moved over time?
  phrasing_ops: 2
  slug: 0xarchive-hip-3-orders-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: OHLCV candles for HIP-4 outcome sides. Prices are implied probabilities (0..1); quote_volume in USDH.
  name: 0xArchive HIP-4 Outcomes - Candles API
  phrasing_intents:
  - id: getHip4Candles
    intent: Get OHLCV candles for a HIP-4 outcome side
    question: Can I chart implied probability candles for a HIP-4 outcome?
  phrasing_ops: 1
  slug: 0xarchive-hip-4-outcomes-candles-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'HIP-4 convenience endpoints: freshness, summary, and price history. `mark_price` for HIP-4 is an implied probability in [0,1], not a USD price.'
  name: 0xArchive HIP-4 Outcomes - Convenience API
  phrasing_intents:
  - id: getHip4Freshness
    intent: Check how fresh a HIP-4 outcome side's data is
    question: When was order book and trade data last updated for a HIP-4 side?
  - id: getHip4Summary
    intent: Get a one-call HIP-4 outcome side summary
    question: What is the implied probability and 24h volume for a HIP-4 outcome?
  - id: getHip4PriceHistory
    intent: Get HIP-4 outcome side price history
    question: How has an outcome's implied probability moved over time?
  phrasing_ops: 3
  slug: 0xarchive-hip-4-outcomes-convenience-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'HIP-4 per-side instrument discovery (one row per `#N` coin). Each outcome has two sides: side 0 (Yes) and side 1 (No). Coins are `#`-prefixed. Data from May 2026.'
  name: 0xArchive HIP-4 Outcomes - Instruments API
  phrasing_intents:
  - id: listHip4Instruments
    intent: List HIP-4 outcome side instruments
    question: Which HIP-4 outcome sides are listed?
  - id: getHip4Instrument
    intent: Get one HIP-4 outcome side instrument
    question: What are the details of a single HIP-4 side coin?
  phrasing_ops: 2
  slug: 0xarchive-hip-4-outcomes-instruments-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: HIP-4 outcome markets per-side open interest history. Display/paired/parity aggregates live on the `/outcomes/{outcome_id}` detail endpoint, not here. Data from May 2026.
  name: 0xArchive HIP-4 Outcomes - Open Interest API
  phrasing_intents:
  - id: getHip4OpenInterest
    intent: Get HIP-4 outcome side open interest history
    question: How has open interest on one side of a HIP-4 outcome changed?
  - id: getCurrentHip4OpenInterest
    intent: Get current HIP-4 outcome side open interest
    question: What is the open interest on a HIP-4 outcome side right now?
  phrasing_ops: 2
  slug: 0xarchive-hip-4-outcomes-open-interest-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: HIP-4 outcome markets L2 and L4 order book snapshots and diffs. Coins are referenced by numeric id (0, 1, 10, 11, ...); the `#`-prefixed form is also accepted. Data from May 2026.
  name: 0xArchive HIP-4 Outcomes - Order Book API
  phrasing_intents:
  - id: getHip4Orderbook
    intent: Get a HIP-4 outcome side L2 book snapshot
    question: What does the order book for a HIP-4 outcome side look like now?
  - id: getHip4OrderbookHistory
    intent: Get HIP-4 L2 book history
    question: Can I pull historical L2 book snapshots for a HIP-4 side?
  - id: getHip4L4Orderbook
    intent: Get an order-level L4 book for a HIP-4 side
    question: Can I see individual resting orders on a HIP-4 outcome book?
  - id: getHip4L4Diffs
    intent: Get per-order HIP-4 L4 diff events
    question: How do I replay each order placement and cancel on a HIP-4 book?
  - id: getHip4L4History
    intent: List HIP-4 L4 checkpoints for replay
    question: Which full L4 checkpoints can I replay from on a HIP-4 side?
  phrasing_ops: 5
  slug: 0xarchive-hip-4-outcomes-order-book-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Order lifecycle events for HIP-4 outcome markets: placements, cancellations, fills, and TP/SL triggers.'
  name: 0xArchive HIP-4 Outcomes - Orders API
  phrasing_intents:
  - id: getHip4OrderHistory
    intent: Get order lifecycle events for a HIP-4 side
    question: Can I see every placement, fill and cancel on a HIP-4 outcome side?
  - id: getHip4OrderFlow
    intent: Get per-minute order flow for a HIP-4 side
    question: How quickly are orders placed and cancelled on a HIP-4 outcome?
  - id: getHip4Tpsl
    intent: Get HIP-4 take-profit and stop-loss events
    question: Are traders placing stop-losses on HIP-4 outcome sides?
  phrasing_ops: 3
  slug: 0xarchive-hip-4-outcomes-orders-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: HIP-4 outcome market discovery (one row per outcome, both sides combined). Use these to enumerate live and settled binary outcome markets. Data from May 2026.
  name: 0xArchive HIP-4 Outcomes - Outcomes API
  phrasing_intents:
  - id: listHip4Outcomes
    intent: List HIP-4 outcome markets
    question: Which HIP-4 prediction outcomes are live or settled?
  - id: getHip4Outcome
    intent: Get one HIP-4 outcome with aggregated open interest
    question: What is the combined open interest across both sides of an outcome?
  - id: getHip4OutcomeBySlug
    intent: Look up a HIP-4 outcome by slug
    question: Can I find a HIP-4 outcome from a readable slug like btc-above-78213-may-04-0600?
  phrasing_ops: 3
  slug: 0xarchive-hip-4-outcomes-outcomes-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: HIP-4 question groupings, each collecting one or more binary outcome markets, listed with cursor pagination or read by question ID.
  name: 0xArchive HIP-4 Outcomes - Questions API
  phrasing_intents:
  - id: listHip4Questions
    intent: List HIP-4 question groupings
    question: Which HIP-4 questions group multiple outcome markets together?
  - id: getHip4Question
    intent: Get one HIP-4 question grouping
    question: Which outcome markets belong to a specific HIP-4 question?
  phrasing_ops: 2
  slug: 0xarchive-hip-4-outcomes-questions-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: HIP-4 outcome markets historical trade/fill data. Data from May 2026.
  name: 0xArchive HIP-4 Outcomes - Trades API
  phrasing_intents:
  - id: getHip4Trades
    intent: Get historical HIP-4 outcome trades
    question: Can I get every fill on a HIP-4 outcome side over a time range?
  - id: getHip4RecentTrades
    intent: Get the latest HIP-4 outcome trades
    question: What were the most recent trades on a HIP-4 outcome?
  phrasing_ops: 2
  slug: 0xarchive-hip-4-outcomes-trades-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Hyperliquid OHLCV candle data. Intervals: 1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w.'
  name: 0xArchive Hyperliquid - Candles API
  phrasing_intents:
  - id: getHyperliquidCandles
    intent: Get OHLCV candles for a Hyperliquid perp
    question: Can I get hourly OHLCV candles for BTC on Hyperliquid?
  phrasing_ops: 1
  slug: 0xarchive-hyperliquid-candles-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Hyperliquid convenience endpoints: freshness, summary, and price history.'
  name: 0xArchive Hyperliquid - Convenience API
  phrasing_intents:
  - id: getHyperliquidLiquidationVolume
    intent: Get bucketed liquidation volume for a coin
    question: How much long versus short liquidation volume hit a coin each hour?
  - id: getHyperliquidFreshness
    intent: Check how fresh a coin's data is
    question: When was each data type last updated for a Hyperliquid coin?
  - id: getHyperliquidSummary
    intent: Get a one-call market summary for a coin
    question: Can I get price, funding, open interest, volume and liquidations in one call?
  - id: getHyperliquidPriceHistory
    intent: Get mark and oracle price history
    question: Is there a lightweight way to get only mark and oracle prices over time?
  - id: getHyperliquidCvd
    intent: Get cumulative volume delta for a core perp
    question: Is buying or selling pressure dominating a Hyperliquid coin by hour?
  phrasing_ops: 5
  slug: 0xarchive-hyperliquid-convenience-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Full-depth aggregated L2 order book snapshots, checkpoint history, and diffs for Hyperliquid perpetuals derived from L4 data. Full-depth checkpoints and diffs where available.
  name: 0xArchive Hyperliquid - Full-Depth L2 Order Book API
  phrasing_intents:
  - id: getHyperliquidFullDepthL2Orderbook
    intent: Get a full-depth L2 order book snapshot
    question: Can I see the whole Hyperliquid book beyond the 20-level native snapshot?
  - id: getHyperliquidFullDepthL2History
    intent: Get full-depth L2 checkpoint history
    question: Can I page through historical full-depth L2 checkpoints for a coin?
  - id: getHyperliquidFullDepthL2Diffs
    intent: Get tick-level full-depth L2 diffs
    question: How do I replay every change to the aggregated full-depth book tick by tick?
  phrasing_ops: 3
  slug: 0xarchive-hyperliquid-full-depth-l2-order-book-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Hyperliquid funding rate history. Data from May 2023.
  name: 0xArchive Hyperliquid - Funding API
  phrasing_intents:
  - id: getHyperliquidFundingHistory
    intent: Get Hyperliquid funding rate history
    question: What were a coin's historical funding rates on Hyperliquid?
  - id: getCurrentHyperliquidFunding
    intent: Get the latest Hyperliquid funding rate
    question: What is the funding rate on a Hyperliquid perp right now?
  phrasing_ops: 2
  slug: 0xarchive-hyperliquid-funding-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Hyperliquid available trading instruments and their specifications. Authenticated inventory contains 232 core perpetual rows.
  name: 0xArchive Hyperliquid - Instruments API
  phrasing_intents:
  - id: listHyperliquidInstruments
    intent: List all Hyperliquid trading instruments
    question: Which perp instruments can I trade on Hyperliquid?
  - id: getHyperliquidInstrument
    intent: Get specs for one Hyperliquid instrument
    question: What are the specifications of a single Hyperliquid instrument?
  phrasing_ops: 2
  slug: 0xarchive-hyperliquid-instruments-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Individual resting-order (L4) book state for Hyperliquid perpetuals, including price, size, order ID, wallet attribution, queue priority, diffs, and checkpoints.
  name: 0xArchive Hyperliquid - L4 Order Book API
  phrasing_intents:
  - id: getHyperliquidL4Orderbook
    intent: Get an order-level L4 book snapshot
    question: Can I see individual resting orders with order IDs on the book?
  - id: getHyperliquidL4Diffs
    intent: Get per-order L4 book diff events
    question: How do I see each order placement, modification, fill and cancel on the book?
  - id: getHyperliquidL4History
    intent: List L4 book checkpoints for replay
    question: Which full L4 snapshots can I use as a starting point for replay?
  phrasing_ops: 3
  slug: 0xarchive-hyperliquid-l4-order-book-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Hyperliquid liquidation events with user attribution. The observed global floor is July 27, 2025; exact starts vary by symbol.
  name: 0xArchive Hyperliquid - Liquidations API
  phrasing_intents:
  - id: getHyperliquidLiquidations
    intent: Get liquidation events for a coin
    question: Which liquidations happened on a Hyperliquid coin last week?
  - id: getHyperliquidLiquidationsByUser
    intent: Get liquidations for a wallet address
    question: Was a particular wallet ever liquidated on Hyperliquid?
  - id: getHyperliquidLiquidationLevels
    intent: See projected forced-liquidation levels
    question: At what prices would open positions get force-liquidated?
  - id: getHyperliquidLiquidationLevelsHistory
    intent: Get past projected liquidation level snapshots
    question: How have projected liquidation clusters shifted over time?
  phrasing_ops: 4
  slug: 0xarchive-hyperliquid-liquidations-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Hyperliquid historical open interest and market context data. Data from May 2023.
  name: 0xArchive Hyperliquid - Open Interest API
  phrasing_intents:
  - id: getHyperliquidOpenInterest
    intent: Get Hyperliquid open interest history
    question: How has open interest in a Hyperliquid coin changed over time?
  - id: getCurrentHyperliquidOpenInterest
    intent: Get current Hyperliquid open interest
    question: What is the open interest on a Hyperliquid perp right now?
  phrasing_ops: 2
  slug: 0xarchive-hyperliquid-open-interest-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Hyperliquid venue-native L2 order book snapshots. Native Hyperliquid source snapshots are capped at 20 levels per side; use the full-depth L2 routes for full-depth aggregated L2.
  name: 0xArchive Hyperliquid - Order Book API
  phrasing_intents:
  - id: getHyperliquidOrderbook
    intent: Get the native 20-level L2 book snapshot
    question: Can I get the top 20 price levels of a Hyperliquid book at a past moment?
  - id: getHyperliquidOrderbookHistory
    intent: Get native 20-level L2 book history
    question: Can I pull a series of native 20-level book snapshots over a time range?
  phrasing_ops: 2
  slug: 0xarchive-hyperliquid-order-book-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Order lifecycle events for Hyperliquid perpetuals: placements, cancellations, fills, and TP/SL triggers.'
  name: 0xArchive Hyperliquid - Orders API
  phrasing_intents:
  - id: getHyperliquidOrderHistory
    intent: Get order lifecycle events for a coin
    question: Can I see every placement, fill and cancel for a coin's orders?
  - id: getHyperliquidOrderFlow
    intent: Get per-minute order flow for a coin
    question: How fast are orders being placed and cancelled on a coin?
  - id: getHyperliquidTpsl
    intent: Get take-profit and stop-loss order events
    question: When were TP/SL orders placed, triggered or cancelled on a coin?
  - id: getHyperliquidTriggerLevels
    intent: See pending stop and take-profit trigger levels
    question: Where are pending stop-losses and take-profits clustered near the price?
  - id: getHyperliquidTriggerLevelsHistory
    intent: Get past trigger level snapshots
    question: How have pending stop and take-profit clusters moved over time?
  phrasing_ops: 5
  slug: 0xarchive-hyperliquid-orders-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Hyperliquid Spot pair, order book, trade, reconstruction, TWAP, and freshness routes.
  name: 0xArchive Hyperliquid Spot API
  phrasing_intents:
  - id: getHyperliquidSpotPairs
    intent: List Hyperliquid Spot pairs
    question: Which Hyperliquid Spot pairs have archived data?
  - id: getHyperliquidSpotPair
    intent: Get metadata for one Spot pair
    question: What metadata is available for a single spot pair?
  - id: getHyperliquidSpotOrderbook
    intent: Get a Spot pair's L2 order book snapshot
    question: What does the spot order book for a pair look like right now?
  - id: getHyperliquidSpotTrades
    intent: Get historical trades for a Spot pair
    question: Can I pull spot fills for a pair over a bounded time range?
  - id: getSpotTradesRecent
    intent: Get the latest trades for a Spot pair
    question: What were the last few trades on a spot pair?
  - id: getHyperliquidSpotL4Orderbook
    intent: Get an order-level L4 book for a Spot pair
    question: Can I see individual resting orders on a spot pair's book?
  - id: getHyperliquidSpotL4Diffs
    intent: Get per-order L4 diffs for a Spot pair
    question: How do I replay every order change on a spot pair's L4 book?
  - id: getHyperliquidSpotL4History
    intent: Get Spot L4 book reconstruction history
    question: Which historical L4 reconstruction windows exist for a spot pair?
  phrasing_ops: 12
  slug: 0xarchive-hyperliquid-spot-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: OHLCV candles for spot pairs (1m base, rolled up on demand).
  name: 0xArchive Hyperliquid Spot - Candles API
  phrasing_intents:
  - id: getSpotCandles
    intent: Get OHLCV candles for a Spot pair
    question: Can I get hourly candles for HYPE-USDC on Hyperliquid Spot?
  phrasing_ops: 1
  slug: 0xarchive-hyperliquid-spot-candles-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Historical L2 order book snapshots for Hyperliquid Spot pairs such as HYPE-USDC.
  name: 0xArchive Hyperliquid Spot - Order Book API
  phrasing_intents:
  - id: getHyperliquidSpotOrderbookHistory
    intent: Get Spot L2 order book history
    question: Can I pull historical L2 book snapshots for a spot pair?
  phrasing_ops: 1
  slug: 0xarchive-hyperliquid-spot-order-book-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Hyperliquid historical trade/fill data with full execution details. Data from April 2023.
  name: 0xArchive Hyperliquid - Trades API
  phrasing_intents:
  - id: getHyperliquidTrades
    intent: Get historical Hyperliquid trades
    question: Can I get every fill for a Hyperliquid coin with fees and PnL?
  phrasing_ops: 1
  slug: 0xarchive-hyperliquid-trades-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Behavioral metrics for wallets trading Hyperliquid perpetuals: daily wallet classification with filtering and sorting, and a profile for one wallet covering order mix, sizes, cancel speed, maker share'
  name: 0xArchive Hyperliquid - Wallets API
  phrasing_intents:
  - id: classifyHyperliquidWallets
    intent: Classify active Hyperliquid wallets by behavior
    question: Which Hyperliquid wallets trade the most volume each day?
  phrasing_ops: 1
  slug: 0xarchive-hyperliquid-wallets-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Deprecated endpoints that default to Hyperliquid. Use the exchange-specific endpoints (`/v1/hyperliquid/*`, `/v1/lighter/*`, `/v1/hyperliquid/hip3/*`) instead.
  name: 0xArchive Legacy API
  phrasing_intents:
  - id: getOrderbook
    intent: Get an order book via the deprecated route
    question: Does the old unprefixed order book endpoint still work?
  - id: getOrderbookHistory
    intent: Get order book history via the deprecated route
    question: Can I still pull order book history from the old /v1/orderbook route?
  - id: getTrades
    intent: Get trades via the deprecated route
    question: Is the old /v1/trades endpoint still available for fills?
  - id: getTradesCursor
    intent: Page trades via the deprecated cursor route
    question: Is there a legacy trades route that uses cursor pagination?
  - id: listInstruments
    intent: List instruments via the deprecated route
    question: Can I still list all instruments from the unprefixed /v1/instruments route?
  - id: getInstrument
    intent: Get one instrument via the deprecated route
    question: Does the legacy single-instrument lookup still return specs?
  - id: getOpenInterest
    intent: Get open interest history via the deprecated route
    question: Can I still pull open interest history from the old unprefixed route?
  - id: getCurrentOpenInterest
    intent: Get current open interest via the deprecated route
    question: Does the legacy current open interest endpoint still respond?
  phrasing_ops: 10
  slug: 0xarchive-legacy-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Lighter OHLCV candle data. Intervals: 1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w. Data from August 2025.'
  name: 0xArchive Lighter - Candles API
  phrasing_intents:
  - id: getLighterCandles
    intent: Get OHLCV candles for a Lighter market
    question: Can I get hourly candles for ETH on Lighter?
  phrasing_ops: 1
  slug: 0xarchive-lighter-candles-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Lighter convenience endpoints: freshness, summary, and price history.'
  name: 0xArchive Lighter - Convenience API
  phrasing_intents:
  - id: getLighterFreshness
    intent: Check how fresh a Lighter coin's data is
    question: When was each data type last updated for a Lighter coin?
  - id: getLighterSummary
    intent: Get a one-call Lighter market summary
    question: Can I get a Lighter coin's price, funding and OI in one call?
  - id: getLighterPriceHistory
    intent: Get Lighter mark and oracle price history
    question: Can I get only mark and oracle prices over time on Lighter?
  phrasing_ops: 3
  slug: 0xarchive-lighter-convenience-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Lighter funding rate history. Data from August 2025.
  name: 0xArchive Lighter - Funding API
  phrasing_intents:
  - id: getLighterFundingHistory
    intent: Get Lighter funding rate history
    question: What were a coin's historical funding rates on Lighter?
  - id: getCurrentLighterFunding
    intent: Get the latest Lighter funding rate
    question: What is the funding rate on a Lighter market right now?
  phrasing_ops: 2
  slug: 0xarchive-lighter-funding-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Lighter available trading instruments and their specifications.
  name: 0xArchive Lighter - Instruments API
  phrasing_intents:
  - id: listLighterInstruments
    intent: List all Lighter trading instruments
    question: Which markets can I trade on Lighter?
  - id: getLighterInstrument
    intent: Get specs for one Lighter instrument
    question: What are the fees and minimum order amount for one Lighter market?
  phrasing_ops: 2
  slug: 0xarchive-lighter-instruments-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Individual order-level (L3) orderbook data for Lighter. Data from March 2026.
  name: 0xArchive Lighter - L3 Order Book API
  phrasing_intents:
  - id: getLighterL3Orderbook
    intent: Get a Lighter order-level L3 book snapshot
    question: Can I see individual resting orders and their owner accounts on Lighter?
  - id: getLighterL3OrderbookHistory
    intent: Get Lighter L3 order-level book history
    question: Can I pull historical order-level snapshots for a Lighter market?
  phrasing_ops: 2
  slug: 0xarchive-lighter-l3-order-book-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Lighter liquidation events over a bounded time range with cursor pagination, and aggregated liquidation volume by interval. Available from the start of live capture.
  name: 0xArchive Lighter - Liquidations API
  phrasing_intents:
  - id: getLighterLiquidations
    intent: Get Lighter liquidation events
    question: Which liquidations happened on a Lighter market recently?
  - id: getLighterLiquidationVolume
    intent: Get bucketed Lighter liquidation volume
    question: How much long and short liquidation volume hit a Lighter market per hour?
  phrasing_ops: 2
  slug: 0xarchive-lighter-liquidations-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Lighter historical open interest data. Data from August 2025.
  name: 0xArchive Lighter - Open Interest API
  phrasing_intents:
  - id: getLighterOpenInterest
    intent: Get Lighter open interest history
    question: How has open interest in a Lighter market changed over time?
  - id: getCurrentLighterOpenInterest
    intent: Get current Lighter open interest
    question: What is the open interest on a Lighter market right now?
  phrasing_ops: 2
  slug: 0xarchive-lighter-open-interest-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Lighter L2 order book snapshots with configurable granularity. Checkpoint history starts January 29, 2026; 30s/10s/1s start January 30, 2026; tick reconstruction available.
  name: 0xArchive Lighter - Order Book API
  phrasing_intents:
  - id: getLighterOrderbook
    intent: Get a Lighter L2 order book snapshot
    question: What does a Lighter market's order book look like now?
  - id: getLighterOrderbookHistory
    intent: Get Lighter L2 order book history
    question: Can I pull Lighter book snapshots at one-second resolution?
  phrasing_ops: 2
  slug: 0xarchive-lighter-order-book-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Lighter historical fill data across more than 200 markets. Served history begins August 27, 2025, with exact starts varying by market.
  name: 0xArchive Lighter - Trades API
  phrasing_intents:
  - id: getLighterTrades
    intent: Get historical Lighter trades
    question: Can I get every fill on a Lighter market over a time range?
  - id: getLighterRecentTrades
    intent: Get the latest Lighter trades
    question: What were the last trades on a Lighter market?
  phrasing_ops: 2
  slug: 0xarchive-lighter-trades-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  conformant_ops: 3
  description: Health checks and system status
  name: 0xArchive System API
  phrasing_intents:
  - id: healthCheck
    intent: Check whether the API is up
    question: Is the 0xArchive API up right now?
  - id: listSymbols
    intent: List every public market symbol
    question: Which market symbols can I get data for across all venues?
  - id: getPublicStats
    intent: Get public API usage statistics
    question: What headline statistics does the public stats endpoint report?
  - id: getPublicCoverageStatus
    intent: Get the public data coverage status
    question: Is there a public, no-auth view of data coverage across venues?
  phrasing_ops: 4
  slug: 0xarchive-system-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: SIWE authentication for existing wallet accounts and autonomous paid wallet access via x402. Standard Free accounts are created through the browser signup flow.
  name: 0xArchive Web3 Authentication API
  phrasing_intents:
  - id: web3Challenge
    intent: Request a Sign-In with Ethereum challenge
    question: How do I get a SIWE message for my wallet to sign?
  - id: web3Signup
    intent: Call the retired wallet-only free signup
    question: Can I still create a free account with just a wallet?
  - id: web3ListKeys
    intent: List the API keys owned by my wallet
    question: Which API keys belong to my wallet?
  - id: web3RevokeKey
    intent: Revoke a wallet API key
    question: How do I revoke an API key tied to my wallet?
  - id: web3Subscribe
    intent: Buy Build or Pro access with USDC
    question: Can I pay for Build or Pro access with USDC on Base?
  - id: web3Verify
    intent: Verify a signed wallet sign-in message
    question: How do I finish wallet sign-in after signing the SIWE message?
  phrasing_ops: 6
  slug: 0xarchive-web3-authentication-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'HIP-3 builder perpetual positions by wallet address, optionally scoped to one dex: current and as-of positions, account summaries per dex, hourly history, the position change log, and market-wide list'
  name: 0xArchive HIP-3 Builder Perps - Positions API
  phrasing_intents:
  - id: getHip3WalletPositions
    intent: Get a wallet's HIP-3 positions
    question: What are the open positions of a wallet on HIP-3?
  - id: getHip3WalletPositionsHistory
    intent: Get a wallet's hourly HIP-3 positions
    question: How did a wallet's HIP-3 positions change over time?
  - id: getHip3WalletPositionChanges
    intent: Get a wallet's HIP-3 position changes
    question: What trades, liquidations or settlements changed a wallet's HIP-3 positions?
  - id: getHip3WalletAccount
    intent: Get a wallet's HIP-3 account summary
    question: What is a wallet's account value, margin used and position totals on HIP-3?
  - id: getHip3WalletAccountHistory
    intent: Get a wallet's hourly HIP-3 account history
    question: How has a wallet's account value changed over time?
  - id: getHip3MarketPositions
    intent: Get positions in a HIP-3 market
    question: Who holds the largest open positions in a HIP-3 market?
  - id: getHip3MarketPositionsSummary
    intent: Summarize a HIP-3 market's positions
    question: What are the long and short counts, sizes and values in a HIP-3 market?
  - id: getHip3AllPositions
    intent: Get all HIP-3 positions at a snapshot
    question: What are all open positions across every HIP-3 market at a given hour?
  phrasing_ops: 8
  slug: 0xarchive-hip-3-builder-perps-positions-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Hyperliquid core perpetual breadth snapshots: percentage of eligible instruments trading above their current UTC-session VWAP. Core perpetual namespace maps are always empty.'
  name: 0xArchive Hyperliquid - Breadth API
  phrasing_intents:
  - id: getBreadthAboveVwapCurrent
    intent: Get current breadth above session VWAP
    question: What percentage of Hyperliquid perps are trading above their session VWAP right now?
  - id: getBreadthAboveVwap
    intent: Get Hyperliquid breadth above session VWAP history
    question: Can I see how perp breadth above VWAP changed over the last day?
  phrasing_ops: 2
  slug: 0xarchive-hyperliquid-breadth-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Hyperliquid core perpetual positions by wallet address: current and as-of positions, account summaries, hourly history, the position change log, and market-wide listings. Change log from May 25, 2025 '
  name: 0xArchive Hyperliquid - Positions API
  phrasing_intents:
  - id: getHyperliquidWalletPositions
    intent: Get a wallet's open positions
    question: What is the current open position of a Hyperliquid wallet?
  - id: getHyperliquidWalletPositionsHistory
    intent: Get a wallet's hourly position history
    question: How has a wallet's position changed hour by hour?
  - id: getHyperliquidWalletPositionChanges
    intent: Get a wallet's position change log
    question: What trades, liquidations and settlements moved a wallet's positions?
  - id: getHyperliquidWalletAccount
    intent: Get a wallet's account summary
    question: What is a wallet's account value, margin used and position totals?
  - id: getHyperliquidWalletAccountHistory
    intent: Get a wallet's hourly account history
    question: How has a wallet's account summary changed over time?
  - id: getHyperliquidMarketPositions
    intent: Get open positions in a market
    question: Who holds the largest open positions in a Hyperliquid market?
  - id: getHyperliquidMarketPositionsSummary
    intent: Summarize a market's positions
    question: What are the long and short counts and average entries for a market?
  - id: getHyperliquidAllPositions
    intent: Get all open positions across Hyperliquid
    question: What are every open position across all Hyperliquid markets at a committed hour?
  phrasing_ops: 8
  slug: 0xarchive-hyperliquid-positions-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Lighter on Robinhood Chain OHLCV candles derived from canonical trades from June 26, 2026. Intervals: 1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w. The route answers with an error until candles are enabled for th'
  name: 0xArchive Lighter on Robinhood Chain - Candles API
  phrasing_intents:
  - id: getRhLighterCandles
    intent: Get OHLCV candles for Lighter on Robinhood Chain
    question: Can I get hourly candles for a Lighter on Robinhood Chain market?
  phrasing_ops: 1
  slug: 0xarchive-lighter-on-robinhood-chain-candles-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Lighter on Robinhood Chain convenience endpoints: freshness, summary, and price history.'
  name: 0xArchive Lighter on Robinhood Chain - Convenience API
  phrasing_intents:
  - id: getRhLighterFreshness
    intent: Check how fresh Lighter on Robinhood Chain data is
    question: When was the data for a Lighter on Robinhood Chain market last updated?
  - id: getRhLighterSummary
    intent: Get a Lighter on Robinhood Chain market summary
    question: What is the price, funding and open interest for a Lighter on Robinhood Chain market?
  - id: getRhLighterPriceHistory
    intent: Get Lighter on Robinhood Chain price history
    question: What has the mark price of a Lighter on Robinhood Chain market done over time?
  phrasing_ops: 3
  slug: 0xarchive-lighter-on-robinhood-chain-convenience-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Lighter on Robinhood Chain funding rate history for perpetual markets from August 22, 2026 18:43 UTC.
  name: 0xArchive Lighter on Robinhood Chain - Funding API
  phrasing_intents:
  - id: getRhLighterFundingHistory
    intent: Get Lighter on Robinhood Chain funding rate history
    question: What were the historical funding rates on Lighter on Robinhood Chain?
  - id: getCurrentRhLighterFunding
    intent: Get the current Lighter on Robinhood Chain funding rate
    question: What is the funding rate on Lighter on Robinhood Chain right now?
  phrasing_ops: 2
  slug: 0xarchive-lighter-on-robinhood-chain-funding-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Lighter on Robinhood Chain is the second Lighter deployment: 84 USDG-quoted markets, 57 perpetuals and 27 spot. Perpetual symbols are uppercase (BTC); spot pairs are dashed (AAPL-USDG). Symbols can ma'
  name: 0xArchive Lighter on Robinhood Chain - Instruments API
  phrasing_intents:
  - id: listRhLighterInstruments
    intent: List Lighter on Robinhood Chain markets
    question: What markets are available on Lighter on Robinhood Chain?
  - id: getRhLighterInstrument
    intent: Get a Lighter on Robinhood Chain market
    question: What are the fees and minimum order size for a Lighter on Robinhood Chain market?
  phrasing_ops: 2
  slug: 0xarchive-lighter-on-robinhood-chain-instruments-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Lighter on Robinhood Chain liquidation events and aggregated liquidation volume from June 26, 2026 20:10:26 UTC. Rows from before live capture began on August 22, 2026 carry `source: "bucket"` and an '
  name: 0xArchive Lighter on Robinhood Chain - Liquidations API
  phrasing_intents:
  - id: getRhLighterLiquidations
    intent: List liquidation events on Lighter on Robinhood Chain
    question: Which positions were liquidated on Lighter on Robinhood Chain?
  - id: getRhLighterLiquidationVolume
    intent: Get Lighter on Robinhood Chain liquidation volume
    question: How much notional was liquidated on Lighter on Robinhood Chain?
  phrasing_ops: 2
  slug: 0xarchive-lighter-on-robinhood-chain-liquidations-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Lighter on Robinhood Chain open interest for perpetual markets from August 22, 2026 18:43 UTC.
  name: 0xArchive Lighter on Robinhood Chain - Open Interest API
  phrasing_intents:
  - id: getRhLighterOpenInterest
    intent: Get Lighter on Robinhood Chain open interest history
    question: What has Lighter on Robinhood Chain open interest been over time for a market?
  - id: getCurrentRhLighterOpenInterest
    intent: Get current Lighter on Robinhood Chain open interest
    question: What is the open interest on Lighter on Robinhood Chain right now?
  phrasing_ops: 2
  slug: 0xarchive-lighter-on-robinhood-chain-open-interest-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Lighter on Robinhood Chain L2 order book snapshots and history from August 22, 2026 18:43 UTC. L3 order-level data is not captured on this deployment.
  name: 0xArchive Lighter on Robinhood Chain - Order Book API
  phrasing_intents:
  - id: getRhLighterOrderbook
    intent: Get the Lighter on Robinhood Chain order book
    question: What are the best bid and ask prices on Lighter on Robinhood Chain right now?
  - id: getRhLighterOrderbookHistory
    intent: Get Lighter on Robinhood Chain order book history
    question: How has the Lighter on Robinhood Chain book changed over time?
  phrasing_ops: 2
  slug: 0xarchive-lighter-on-robinhood-chain-order-book-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Lighter on Robinhood Chain account positions by account index: current and as-of positions, hourly history, the position change log, and market-wide listings. Change log and hourly history from June 2'
  name: 0xArchive Lighter on Robinhood Chain - Positions API
  phrasing_intents:
  - id: getRhLighterAccountPositions
    intent: Get one account's positions on Lighter on Robinhood Chain
    question: What is the latest position of a Lighter on Robinhood Chain account?
  - id: getRhLighterAccountPositionsHistory
    intent: Get an account's hourly position history
    question: How did one Lighter on Robinhood Chain account's positions change hour by hour?
  - id: getRhLighterAccountPositionChanges
    intent: Get an account's position change log
    question: What trades, liquidations and settlements moved an account's positions?
  - id: getRhLighterAccountSummary
    intent: Get an account's position aggregates
    question: What are the long and short values and open position count for an account?
  - id: getRhLighterAccountSummaryHistory
    intent: Get an account's hourly position aggregates
    question: How has one account's long and short value changed over time?
  - id: getRhLighterMarketPositions
    intent: Get positions in one market on Lighter on Robinhood Chain
    question: Who holds the largest positions in a market on Lighter on Robinhood Chain?
  - id: getRhLighterMarketPositionsSummary
    intent: Get Lighter on RH Chain market positions
    question: How many long and short positions are open on Lighter on RH Chain?
  - id: getRhLighterAllPositions
    intent: Get all positions across Lighter on Robinhood Chain
    question: What is the full open position book across all markets?
  phrasing_ops: 8
  slug: 0xarchive-lighter-on-robinhood-chain-positions-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Lighter on Robinhood Chain trade history from the venue launch on June 26, 2026 20:10:26 UTC. History is canonical up to `meta.finalized_through`, about a day behind; `/recent` serves the preliminary '
  name: 0xArchive Lighter on Robinhood Chain - Trades API
  phrasing_intents:
  - id: getRhLighterTrades
    intent: Get canonical trades on Lighter on Robinhood Chain
    question: How do I get finalized trades on Lighter on Robinhood Chain for a symbol?
  - id: getRhLighterRecentTrades
    intent: Get recent Lighter on Robinhood Chain trades
    question: What are the most recent Lighter on Robinhood Chain trades?
  phrasing_ops: 2
  slug: 0xarchive-lighter-on-robinhood-chain-trades-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Lighter mainnet account positions by account index: current and as-of positions, hourly history, the position change log, market-wide listings, and an L1 address resolver. Change log and hourly histor'
  name: 0xArchive Lighter - Positions API
  phrasing_intents:
  - id: getLighterAccountPositions
    intent: Get one Lighter account's positions
    question: What are the open positions of a Lighter account right now?
  - id: getLighterAccountPositionsHistory
    intent: Get hourly positions for a Lighter account
    question: How did one Lighter account's positions change hour by hour?
  - id: getLighterAccountPositionChanges
    intent: Get a Lighter account's position change log
    question: What trades, liquidations and settlements changed a Lighter account's positions?
  - id: getLighterAccountSummary
    intent: Get one Lighter account's position totals
    question: What are the total long and short values of a Lighter account?
  - id: getLighterAccountSummaryHistory
    intent: Get hourly Lighter position history
    question: How has my Lighter account's position changed hour by hour?
  - id: getLighterMarketPositions
    intent: Get positions in one Lighter market
    question: Who holds the largest positions in a Lighter market?
  - id: getLighterMarketPositionsSummary
    intent: Summarize positions in a Lighter market
    question: What are the long and short counts and values for a Lighter market?
  - id: getLighterAllPositions
    intent: Get all Lighter positions at a snapshot
    question: What are all open positions across every Lighter market at once?
  phrasing_ops: 9
  slug: 0xarchive-lighter-positions-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'The served webhook event catalog and what a plan allows. Read these before creating anything: the catalog is what a subscription is validated against, and the limits report is read from the same place'
  name: 0xArchive Webhooks - Catalog and Limits API
  phrasing_intents:
  - id: listWebhookEventTypes
    intent: List webhook event types
    question: Which webhook event types can I subscribe to?
  - id: getWebhookLimits
    intent: Get webhook plan limits and usage
    question: How many webhook deliveries does my plan allow?
  phrasing_ops: 2
  slug: 0xarchive-webhooks-catalog-and-limits-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: The delivery log for an endpoint, and repeating a delivery that has already been attempted.
  name: 0xArchive Webhooks - Deliveries API
  phrasing_intents:
  - id: listWebhookDeliveries
    intent: List a webhook endpoint's deliveries
    question: Which events has a webhook endpoint already delivered?
  - id: redeliverWebhookDelivery
    intent: Retry a failed webhook delivery
    question: How do I resend a webhook event that failed?
  phrasing_ops: 2
  slug: 0xarchive-webhooks-deliveries-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Delivery destinations, their signing secrets and their health. A secret is returned when an endpoint is created and when it is rotated, and never on a list.
  name: 0xArchive Webhooks - Endpoints API
  phrasing_intents:
  - id: listWebhookEndpoints
    intent: List my webhook endpoints
    question: Which HTTPS destinations have I registered for webhook deliveries?
  - id: createWebhookEndpoint
    intent: Register a webhook endpoint
    question: How do I get a signing secret for a new webhook destination?
  - id: deleteWebhookEndpoint
    intent: Delete a webhook endpoint
    question: How do I remove a webhook destination and all subscriptions pointing at it?
  - id: rotateWebhookEndpointSecret
    intent: Rotate a webhook endpoint's signing secret
    question: How do I rotate the signing secret on a webhook endpoint?
  - id: enableWebhookEndpoint
    intent: Re-enable a webhook endpoint
    question: How do I turn a webhook endpoint back on after it was disabled?
  - id: testWebhookEndpoint
    intent: Send a test delivery to a webhook endpoint
    question: How can I confirm my receiver and signature verification work end to end?
  phrasing_ops: 6
  slug: 0xarchive-webhooks-endpoints-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Evaluate a would-be subscription against history before creating it. Nothing is stored and no delivery is sent. Available on every plan, including Free.
  name: 0xArchive Webhooks - Previews API
  phrasing_intents:
  - id: dryRunWebhookSubscription
    intent: Preview which events a webhook would have caught
    question: Which fill or transfer events would a webhook subscription have caught in the last hour?
  - id: estimateWebhookSubscription
    intent: Estimate how often a webhook would fire
    question: How often would a fill or liquidation webhook have fired over the last month?
  phrasing_ops: 2
  slug: 0xarchive-webhooks-previews-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Rules: one event type and one configuration delivered to one endpoint, including the pause state a rule carries and the routes that clear it.'
  name: 0xArchive Webhooks - Subscriptions API
  phrasing_intents:
  - id: listWebhookSubscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions exist on my account?
  - id: createWebhookSubscription
    intent: Subscribe an endpoint to an event type
    question: How do I get my endpoint notified when a new order is placed?
  - id: resumeAllWebhookSubscriptions
    intent: Resume every paused webhook subscription
    question: Can I bring all my paused webhook rules back in one call?
  - id: updateWebhookSubscription
    intent: Edit a webhook subscription
    question: Can I change the filters on an existing webhook rule?
  - id: deleteWebhookSubscription
    intent: Delete a webhook subscription
    question: How do I stop a webhook rule without touching its endpoint?
  - id: resumeWebhookSubscription
    intent: Resume one paused webhook subscription
    question: Can I resume a single webhook rule that was paused?
  phrasing_ops: 6
  slug: 0xarchive-webhooks-subscriptions-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Wallets that address scoped event types report on. Only a wallet on this list may be named in a subscription configuration.
  name: 0xArchive Webhooks - Watched Addresses API
  phrasing_intents:
  - id: listWebhookWatchedAddresses
    intent: List watched wallet addresses
    question: Which wallet addresses am I watching for events?
  - id: addWebhookWatchedAddress
    intent: Watch a wallet address for events
    question: How do I start getting webhook events for a wallet?
  - id: deleteWebhookWatchedAddress
    intent: Stop watching a wallet address
    question: How do I stop watching a wallet?
  phrasing_ops: 3
  slug: 0xarchive-webhooks-watched-addresses-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Anonymous and signed-in product feedback submissions.
  name: 0xArchive Feedback API
  slug: 0xarchive-feedback-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Every active HIP-3 perp over a trailing window in one response: open interest change, taker flow, liquidations and typical moves. Build, Pro, Scale and Enterprise plans.'
  name: 0xArchive HIP-3 Builder Perps - Positioning API
  slug: 0xarchive-hip-3-builder-perps-positioning-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Why a HIP-3 market traded, per interval: volume by intent (opens, profit taken, stops, flips), market-maker volume, and the aggregate position and flow of the market''s winners and losers. Build, Pro, '
  name: 0xArchive HIP-3 Builder Perps - Trade Intent API
  slug: 0xarchive-hip-3-builder-perps-trade-intent-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Hyperliquid core perpetual factors: every perp''s momentum score at an hour, and the hourly returns of the long-short momentum factor. Build, Pro, Scale and Enterprise plans.'
  name: 0xArchive Hyperliquid - Factors API
  slug: 0xarchive-hyperliquid-factors-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Every listed Hyperliquid core perp over a trailing window in one response: open interest change, taker flow, liquidations and typical moves. Build, Pro, Scale and Enterprise plans.'
  name: 0xArchive Hyperliquid - Positioning API
  slug: 0xarchive-hyperliquid-positioning-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'Why a Hyperliquid core market traded, per interval: volume by intent (opens, profit taken, stops, flips), market-maker volume, and the aggregate position and flow of the market''s winners and losers. B'
  name: 0xArchive Hyperliquid - Trade Intent API
  slug: 0xarchive-hyperliquid-trade-intent-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: 'USDC entering and leaving HyperCore: Arbitrum bridge deposits and withdrawals, and transfers to and from HyperEVM, as events and as totals per interval. Build, Pro, Scale and Enterprise plans.'
  name: 0xArchive Hyperliquid - USDC Flows API
  slug: 0xarchive-hyperliquid-usdc-flows-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: Main-line sports odds (moneyline, spread and total) for canonical events matched across venues such as Kalshi, Polymarket and HIP-4, with each venue's own price, implied probability, decimal and Ameri
  name: 0xArchive Sports Odds API
  slug: 0xarchive-sports-odds-api
- baseURL: https://api.0xarchive.io
  baseurl_source: declared
  description: SEC EDGAR filings with acceptance times, the text of each filing's documents, companies' point-in-time XBRL financial facts, and, for companies with a HIP-3 market, what the perp's order book did afte
  name: 0xArchive SEC Filings API
  slug: 0xarchive-sec-filings-api
artifact_total: 211
asyncapis:
- description: Live subscriptions and historical replay for Hyperliquid (core perps, HIP-3, HIP-4, spot), Lighter and Lighter on Robinhood Chain over one WebSocket connection, plus signed webhook deliveries. **Endpo
  name: 0xArchive WebSocket API
  slug: 0xarchive-asyncapi
- description: ''
  name: 0Xarchive Webhooks
  slug: 0xarchive-webhooks
- description: Live subscriptions and historical replay for Hyperliquid (core perps, HIP-3, HIP-4, spot), Lighter and Lighter on Robinhood Chain over one WebSocket connection, plus signed webhook deliveries. **Endpo
  name: 0xArchive WebSocket API
  slug: 0xarchive-websocket-channels
common:
- group: docs
  href: https://artifacts.apis.io/0xarchive/asyncapi/0xarchive-asyncapi.yaml
  title: ''
  type: AsyncAPI
  url: asyncapi/0xarchive-asyncapi.yaml
- group: agent
  href: https://artifacts.apis.io/0xarchive/agentic-access/0xarchive-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/0xarchive-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/0xarchive/finops/0xarchive-finops.yml
  title: ''
  type: FinOps
  url: finops/0xarchive-finops.yml
- group: design
  href: https://artifacts.apis.io/0xarchive/json-ld/0xarchive-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/0xarchive-context.jsonld
- group: design
  href: https://artifacts.apis.io/0xarchive/vocabulary/0xarchive-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/0xarchive-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/0xarchive/asyncapi/0xarchive-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/0xarchive-webhooks.yml
- group: design
  href: https://artifacts.apis.io/0xarchive/conventions/0xarchive-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/0xarchive-conventions.yml
- group: operate
  href: https://artifacts.apis.io/0xarchive/lifecycle/0xarchive-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/0xarchive-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/0xarchive/llms/0xarchive-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/0xarchive-docs-llms.txt
- group: other
  href: https://artifacts.apis.io/0xarchive/hosts/0xarchive-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/0xarchive-hosts.yml
- group: build
  href: https://artifacts.apis.io/0xarchive/integrations/0xarchive-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/0xarchive-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/0xarchive/vendors/0xarchive-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/0xarchive-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://0xarchive.io/webhooks
- group: other
  href: https://artifacts.apis.io/0xarchive/capabilities/0xarchive-capability-edges.yml
  title: 0xArchive Business Capability Map
  type: X-CapabilityMap
  url: capabilities/0xarchive-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.0xarchive.io/mcp
- group: company
  title: ''
  type: Website
  url: https://0xarchive.io/
- group: start
  title: ''
  type: Portal
  url: https://docs.0xarchive.io/
- group: other
  title: ''
  type: APICatalog
  url: https://0xarchive.io/.well-known/api-catalog
- group: start
  title: ''
  type: APIOnboarding
  url: https://0xarchive.io/.well-known/api-onboarding
- group: design
  title: ''
  type: SpectralRules
  url: https://0xarchive.io/.well-known/spectral-ruleset.yaml
- group: other
  title: ''
  type: AICatalog
  url: https://0xarchive.io/.well-known/ai-catalog.json
- group: agent
  title: ''
  type: LLMSTxt
  url: https://0xarchive.io/llms.txt
- group: other
  title: ''
  type: x402Facilitator
  url: https://0xarchive.io/facilitator
- group: commercial
  title: ''
  type: Pricing
  url: https://0xarchive.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://0xarchive.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://0xarchive.io/privacy
- group: commercial
  title: ''
  type: DataLicense
  url: https://docs.0xarchive.io/data-rights
- group: auth
  title: ''
  type: Security
  url: https://0xarchive.io/.well-known/security.txt
- group: operate
  title: ''
  type: Status
  url: https://0xarchive.io/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://0xarchive.io/changelog
- group: operate
  title: ''
  type: Support
  url: mailto:support@0xarchive.io
- group: auth
  href: https://artifacts.apis.io/0xarchive/security/0xarchive-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/0xarchive-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/0xarchive/security/0xarchive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/0xarchive-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/0xarchive/authentication/0xarchive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/0xarchive-authentication.yml
- group: docs
  href: https://artifacts.apis.io/0xarchive/openapi/_original/0xarchive-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/0xarchive-openapi.json
- group: other
  href: https://artifacts.apis.io/0xarchive/overlays/0xarchive-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/0xarchive-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/0xarchive/llms/0xarchive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/0xarchive-llms.txt
- group: agent
  href: https://artifacts.apis.io/0xarchive/well-known/0xarchive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/0xarchive-well-known.yml
- group: auth
  href: https://artifacts.apis.io/0xarchive/well-known/0xarchive-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/0xarchive-security.txt
- group: other
  href: https://artifacts.apis.io/0xarchive/a2a/0xarchive-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/0xarchive-a2a.yml
- group: agent
  href: https://artifacts.apis.io/0xarchive/mcp/0xarchive-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/0xarchive-mcp.yml
- group: build
  href: https://artifacts.apis.io/0xarchive/mcp/0xarchive-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/0xarchive-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/0xarchive/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/0xarchive/packages/0xarchive-packages.yml
  title: ''
  type: Packages
  url: packages/0xarchive-packages.yml
- group: build
  href: https://artifacts.apis.io/0xarchive/packages/0xarchive-packages.yml
  title: ''
  type: SDKs
  url: packages/0xarchive-packages.yml
- group: build
  href: https://artifacts.apis.io/0xarchive/cli/0xarchive-cli.yml
  title: ''
  type: CLI
  url: cli/0xarchive-cli.yml
- group: design
  href: https://artifacts.apis.io/0xarchive/conformance/0xarchive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/0xarchive-conformance.yml
- group: design
  href: https://artifacts.apis.io/0xarchive/errors/0xarchive-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/0xarchive-problem-types.yml
- group: design
  href: https://artifacts.apis.io/0xarchive/lifecycle/0xarchive-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/0xarchive-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://0xarchive.io/status
- group: auth
  href: https://artifacts.apis.io/0xarchive/scopes/0xarchive-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/0xarchive-scopes.yml
- group: auth
  href: https://artifacts.apis.io/0xarchive/security/0xarchive-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/0xarchive-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/0xarchive/conventions/0xarchive-conventions.yml
  title: ''
  type: Conventions
  url: conventions/0xarchive-conventions.yml
- group: start
  href: https://artifacts.apis.io/0xarchive/sandbox/0xarchive-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/0xarchive-sandbox.yml
- group: design
  href: https://artifacts.apis.io/0xarchive/data-model/0xarchive-data-model.yml
  title: ''
  type: DataModel
  url: data-model/0xarchive-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/0xarchive/plans/0xarchive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/0xarchive-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/0xarchive/rate-limits/0xarchive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/0xarchive-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/0xarchive/changelog/0xarchive-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/0xarchive-changelog.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.0xarchive.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.0xarchive.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.0xarchive.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.0xarchive.io/quickstart
- group: operate
  title: ''
  type: Support
  url: https://0xarchive.io/contact
- group: company
  title: ''
  type: Blog
  url: https://0xarchive.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/0xArchiveIO
- group: start
  title: ''
  type: SignUp
  url: https://0xarchive.io/signup
- group: start
  title: ''
  type: Login
  url: https://0xarchive.io/login
- group: build
  title: ''
  type: Examples
  url: https://github.com/0xArchiveIO/examples
- group: commercial
  href: https://artifacts.apis.io/0xarchive/terms/0xarchive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/0xarchive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/0xarchive/privacy/0xarchive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/0xarchive-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/0xarchive/eligibility/0xarchive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/0xarchive-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/0xarchive/ai-preferences/0xarchive-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/0xarchive-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/0xarchive/data-license/0xarchive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/0xarchive-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/0xarchiveio/0xarchive-quant
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://0xarchive.io/.well-known/agent-skills/index.json
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://0xarchive.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://0xarchive.io/privacy
created: '2026-08-30'
description: 0xArchive provides real-time and historical crypto trading data for Hyperliquid and Lighter through one REST API, a WebSocket API that carries live subscriptions and historical replay, bulk Parquet exports, and a hosted MCP server. Hyperliquid coverage spans core perpetuals, Spot, HIP-3 builder perps and HIP-4 outcome markets, and Lighter coverage spans mainnet and Lighter on Robinhood Chain. Datasets include order books, trades, candles, funding, open interest, liquidations, order lifecycle events and account positions, with order-level depth at L4 for Hyperliquid and L3 for Lighter mainnet. Related datasets cover SEC EDGAR filings and sports odds, and webhook alerts push market and wallet events. A Free plan covers the most recent 30 days, paid plans open the full archive, and an agent can buy 30-day Build or Pro access with an x402 USDC payment on Base.
finops:
- has_sources: true
  method: derived
  name: 0xArchive Finops
  primary_unit: gb
  service_category: ''
  slug: 0xarchive-finops
  template: false
image: https://0xarchive.io/logo-mark.svg
json_schemas:
- name: ApiResponseAccountSummaryArray
  property_count: 3
  slug: 0xarchive-api-response-account-summary-array
- name: ApiResponseBreadthSnapshotArray
  property_count: 3
  slug: 0xarchive-api-response-breadth-snapshot-array
- name: ApiResponseBreadthSnapshot
  property_count: 3
  slug: 0xarchive-api-response-breadth-snapshot
- name: ApiResponseCandleArray
  property_count: 3
  slug: 0xarchive-api-response-candle-array
- name: ApiResponseCoinFreshness
  property_count: 3
  slug: 0xarchive-api-response-coin-freshness
- name: ApiResponseCoinSummary
  property_count: 3
  slug: 0xarchive-api-response-coin-summary
- name: ApiResponseCvdBucketArray
  property_count: 3
  slug: 0xarchive-api-response-cvd-bucket-array
- name: ApiResponseFullDepthL2OrderBookArray
  property_count: 3
  slug: 0xarchive-api-response-full-depth-l2-order-book-array
- name: ApiResponseFullDepthL2OrderBook
  property_count: 3
  slug: 0xarchive-api-response-full-depth-l2-order-book
- name: ApiResponseFundingRateArray
  property_count: 3
  slug: 0xarchive-api-response-funding-rate-array
- name: ApiResponseFundingRate
  property_count: 3
  slug: 0xarchive-api-response-funding-rate
- name: ApiResponseHip3InstrumentArray
  property_count: 3
  slug: 0xarchive-api-response-hip3-instrument-array
- name: ApiResponseHip3Instrument
  property_count: 3
  slug: 0xarchive-api-response-hip3-instrument
- name: ApiResponseHip3OracleDiscoveryBounds
  property_count: 3
  slug: 0xarchive-api-response-hip3-oracle-discovery-bounds
- name: ApiResponseHip3OracleExternalPrice
  property_count: 3
  slug: 0xarchive-api-response-hip3-oracle-external-price
- name: ApiResponseHip4OpenInterestArray
  property_count: 3
  slug: 0xarchive-api-response-hip4-open-interest-array
- name: ApiResponseHip4OpenInterest
  property_count: 3
  slug: 0xarchive-api-response-hip4-open-interest
- name: ApiResponseHip4OutcomeAggregateArray
  property_count: 3
  slug: 0xarchive-api-response-hip4-outcome-aggregate-array
- name: ApiResponseHip4OutcomeAggregate
  property_count: 3
  slug: 0xarchive-api-response-hip4-outcome-aggregate
- name: ApiResponseHip4OutcomeArray
  property_count: 3
  slug: 0xarchive-api-response-hip4-outcome-array
- name: ApiResponseHip4Outcome
  property_count: 3
  slug: 0xarchive-api-response-hip4-outcome
- name: ApiResponseHip4QuestionArray
  property_count: 3
  slug: 0xarchive-api-response-hip4-question-array
- name: ApiResponseHip4Question
  property_count: 3
  slug: 0xarchive-api-response-hip4-question
- name: ApiResponseInstrumentArray
  property_count: 3
  slug: 0xarchive-api-response-instrument-array
- name: ApiResponseInstrument
  property_count: 3
  slug: 0xarchive-api-response-instrument
- name: ApiResponseL2OrderBookDiffArray
  property_count: 3
  slug: 0xarchive-api-response-l2-order-book-diff-array
- name: ApiResponseL3OrderBookArray
  property_count: 3
  slug: 0xarchive-api-response-l3-order-book-array
- name: ApiResponseL3OrderBook
  property_count: 3
  slug: 0xarchive-api-response-l3-order-book
- name: ApiResponseL4OrderBookArray
  property_count: 3
  slug: 0xarchive-api-response-l4-order-book-array
- name: ApiResponseL4OrderBook
  property_count: 3
  slug: 0xarchive-api-response-l4-order-book
- name: ApiResponseLighterInstrumentArray
  property_count: 3
  slug: 0xarchive-api-response-lighter-instrument-array
- name: ApiResponseLighterInstrument
  property_count: 3
  slug: 0xarchive-api-response-lighter-instrument
- name: ApiResponseLighterL1Accounts
  property_count: 3
  slug: 0xarchive-api-response-lighter-l1-accounts
- name: ApiResponseLighterLiquidationArray
  property_count: 3
  slug: 0xarchive-api-response-lighter-liquidation-array
- name: ApiResponseLighterLiquidationVolumeArray
  property_count: 3
  slug: 0xarchive-api-response-lighter-liquidation-volume-array
- name: ApiResponseLighterTradeArray
  property_count: 3
  slug: 0xarchive-api-response-lighter-trade-array
- name: ApiResponseLiquidationArray
  property_count: 3
  slug: 0xarchive-api-response-liquidation-array
- name: ApiResponseLiquidationLevelsHistory
  property_count: 3
  slug: 0xarchive-api-response-liquidation-levels-history
- name: ApiResponseLiquidationLevels
  property_count: 3
  slug: 0xarchive-api-response-liquidation-levels
- name: ApiResponseLiquidationVolumeArray
  property_count: 3
  slug: 0xarchive-api-response-liquidation-volume-array
- name: ApiResponseMarketPositionArray
  property_count: 3
  slug: 0xarchive-api-response-market-position-array
- name: ApiResponseMarketPositionsSummaryArray
  property_count: 3
  slug: 0xarchive-api-response-market-positions-summary-array
- name: ApiResponseMomentumReturnArray
  property_count: 3
  slug: 0xarchive-api-response-momentum-return-array
- name: ApiResponseMomentumScoreArray
  property_count: 3
  slug: 0xarchive-api-response-momentum-score-array
- name: ApiResponseOpenInterestArray
  property_count: 3
  slug: 0xarchive-api-response-open-interest-array
- name: ApiResponseOpenInterest
  property_count: 3
  slug: 0xarchive-api-response-open-interest
- name: ApiResponseOrderBookArray
  property_count: 3
  slug: 0xarchive-api-response-order-book-array
- name: ApiResponseOrderBook
  property_count: 3
  slug: 0xarchive-api-response-order-book
- name: ApiResponsePositionArray
  property_count: 3
  slug: 0xarchive-api-response-position-array
- name: ApiResponsePositionChangeArray
  property_count: 3
  slug: 0xarchive-api-response-position-change-array
- name: ApiResponsePositioningArray
  property_count: 3
  slug: 0xarchive-api-response-positioning-array
- name: ApiResponsePriceSnapshotArray
  property_count: 3
  slug: 0xarchive-api-response-price-snapshot-array
- name: ApiResponseSpotFreshness
  property_count: 3
  slug: 0xarchive-api-response-spot-freshness
- name: ApiResponseSpotPairArray
  property_count: 3
  slug: 0xarchive-api-response-spot-pair-array
- name: ApiResponseSpotTwapArray
  property_count: 3
  slug: 0xarchive-api-response-spot-twap-array
- name: ApiResponseTradeArray
  property_count: 3
  slug: 0xarchive-api-response-trade-array
- name: ApiResponseTradeIntentBucketArray
  property_count: 3
  slug: 0xarchive-api-response-trade-intent-bucket-array
- name: ApiResponseTriggerLevelsHistory
  property_count: 3
  slug: 0xarchive-api-response-trigger-levels-history
- name: ApiResponseTriggerLevels
  property_count: 3
  slug: 0xarchive-api-response-trigger-levels
- name: ApiResponseTwapArray
  property_count: 3
  slug: 0xarchive-api-response-twap-array
- name: ApiResponseUsdcFlowEventArray
  property_count: 3
  slug: 0xarchive-api-response-usdc-flow-event-array
- name: ApiResponseUsdcFlowVolumeArray
  property_count: 3
  slug: 0xarchive-api-response-usdc-flow-volume-array
- name: ApiResponseWalletClassifyData
  property_count: 3
  slug: 0xarchive-api-response-wallet-classify-data
- name: ApiResponseWalletPositions
  property_count: 3
  slug: 0xarchive-api-response-wallet-positions
- name: ApiResponseWebhookAck
  property_count: 1
  slug: 0xarchive-api-response-webhook-ack
- name: ApiResponseWebhookDeliveryArray
  property_count: 3
  slug: 0xarchive-api-response-webhook-delivery-array
- name: ApiResponseWebhookDeliveryQueued
  property_count: 2
  slug: 0xarchive-api-response-webhook-delivery-queued
- name: ApiResponseWebhookDryRun
  property_count: 2
  slug: 0xarchive-api-response-webhook-dry-run
- name: ApiResponseWebhookEndpointArray
  property_count: 3
  slug: 0xarchive-api-response-webhook-endpoint-array
- name: ApiResponseWebhookEndpointCreated
  property_count: 3
  slug: 0xarchive-api-response-webhook-endpoint-created
- name: ApiResponseWebhookEndpointSecret
  property_count: 3
  slug: 0xarchive-api-response-webhook-endpoint-secret
- name: ApiResponseWebhookEstimate
  property_count: 2
  slug: 0xarchive-api-response-webhook-estimate
- name: ApiResponseWebhookEventTypeArray
  property_count: 3
  slug: 0xarchive-api-response-webhook-event-type-array
- name: ApiResponseWebhookLimits
  property_count: 3
  slug: 0xarchive-api-response-webhook-limits
- name: ApiResponseWebhookRedelivery
  property_count: 3
  slug: 0xarchive-api-response-webhook-redelivery
- name: ApiResponseWebhookSubscriptionArray
  property_count: 3
  slug: 0xarchive-api-response-webhook-subscription-array
- name: ApiResponseWebhookSubscriptionResumeAll
  property_count: 5
  slug: 0xarchive-api-response-webhook-subscription-resume-all
- name: ApiResponseWebhookSubscriptionResume
  property_count: 4
  slug: 0xarchive-api-response-webhook-subscription-resume
- name: ApiResponseWebhookSubscription
  property_count: 2
  slug: 0xarchive-api-response-webhook-subscription
- name: ApiResponseWebhookWatchedAddressArray
  property_count: 4
  slug: 0xarchive-api-response-webhook-watched-address-array
- name: ApiResponseWebhookWatchedAddress
  property_count: 3
  slug: 0xarchive-api-response-webhook-watched-address
- name: CoverageResponse
  property_count: 1
  slug: 0xarchive-coverage-response
- name: FeedbackSubmissionRequest
  property_count: 14
  slug: 0xarchive-feedback-submission-request
- name: FeedbackSubmissionResponse
  property_count: 4
  slug: 0xarchive-feedback-submission-response
- name: Hip3FilingsResponse
  property_count: 3
  slug: 0xarchive-hip3-filings-response
- name: Incident
  property_count: 15
  slug: 0xarchive-incident
- name: ResponseMeta
  property_count: 14
  slug: 0xarchive-response-meta
- name: SecCompaniesResponse
  property_count: 3
  slug: 0xarchive-sec-companies-response
- name: SecDocumentTextResponse
  property_count: 3
  slug: 0xarchive-sec-document-text-response
- name: SecDocumentsResponse
  property_count: 3
  slug: 0xarchive-sec-documents-response
- name: SecFactsResponse
  property_count: 3
  slug: 0xarchive-sec-facts-response
- name: SecFilingsResponse
  property_count: 3
  slug: 0xarchive-sec-filings-response
- name: SportsCoverageResponse
  property_count: 3
  slug: 0xarchive-sports-coverage-response
- name: SportsEventResponse
  property_count: 3
  slug: 0xarchive-sports-event-response
- name: SportsEventsResponse
  property_count: 3
  slug: 0xarchive-sports-events-response
- name: SportsLeaguesResponse
  property_count: 3
  slug: 0xarchive-sports-leagues-response
- name: SportsOddsHistoryResponse
  property_count: 3
  slug: 0xarchive-sports-odds-history-response
- name: SportsOddsResponse
  property_count: 3
  slug: 0xarchive-sports-odds-response
- name: StatsResponse
  property_count: 1
  slug: 0xarchive-stats-response
- name: SymbolsResponse
  property_count: 1
  slug: 0xarchive-symbols-response
- name: Web3AuthResponse
  property_count: 3
  slug: 0xarchive-web3-auth-response
- name: Web3SubscribeResponse
  property_count: 5
  slug: 0xarchive-web3-subscribe-response
- name: WebhookDryRunRequest
  property_count: 5
  slug: 0xarchive-webhook-dry-run-request
- name: WebhookEndpointCreateRequest
  property_count: 3
  slug: 0xarchive-webhook-endpoint-create-request
- name: WebhookEstimateRequest
  property_count: 4
  slug: 0xarchive-webhook-estimate-request
- name: WebhookSubscriptionCreateRequest
  property_count: 4
  slug: 0xarchive-webhook-subscription-create-request
- name: WebhookSubscriptionUpdateRequest
  property_count: 3
  slug: 0xarchive-webhook-subscription-update-request
- name: WebhookWatchedAddressCreateRequest
  property_count: 2
  slug: 0xarchive-webhook-watched-address-create-request
jsonld:
- class_count: 120
  name: 0Xarchive Context
  property_count: 303
  slug: 0xarchive-context
layout: provider
mcp_servers:
- description: ''
  name: 0xArchive MCP Server
  slug: mcp
modified: '2026-12-24'
name: 0xArchive
nav: Providers
network: true
overview: '0xArchive publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 83 APIs, including Data Quality API, HIP-3 Builder Perps - Breadth API, HIP-3 Builder Perps - Candles API, and 80 more. Tagged areas include Market Data, Historical Data, Cryptocurrency, DeFi, and Perpetuals.


  The 0xArchive catalog on APIs.io includes 3 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  0xArchive''s developer surface includes developer portal, pricing, status page, changelog, support, authentication, CLI, and 70 more developer resources.'
plans:
- name: 0xArchive Plans Pricing
  plan_count: 13
  slug: 0xarchive-plans-pricing
- name: 0xArchive Price Estimates
  plan_count: 0
  slug: 0xarchive-price-estimates
random_paper: 26
rate_limits:
- limit_count: 7
  name: 0xArchive Rate Limits
  slug: 0xarchive-rate-limits
rules:
- authorship: generated
  effective_rule_count: 119
  extends:
  - spectral:oas
  name: 0xArchive API Rules
  rule_count: 78
  severity_counts:
    error: 60
    hint: 0
    info: 3
    warn: 15
  slug: 0xarchive-rules
scopes:
- name: 0xArchive Scopes
  scope_count: 12
  slug: 0xarchive-scopes
  summary_line: 12 scopes
score:
  band: exemplar
  composite: 83.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.47
      facet: regulatory
      mean: 20.6
      score: 50.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 79.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 83.19
  coverage:
    artifact_dirs: 51
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.7
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 84.6
    developer_ergonomics: 86.0
    discoverability: 96.7
    operational_transparency: 81.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 80.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 81
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 50.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/0xarchive/0xarchive-2026-09-02T144104.png
security:
- kind: authentication
  name: 0xArchive Authentication
  slug: 0xarchive-authentication
  summary_line: apiKey/oauth2/siwe · 4 schemes
- kind: domain-security
  name: 0xArchive Domain Security
  slug: 0xarchive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 0xArchive Vulnerability Disclosure
  slug: 0xarchive-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: get-instruments
  slug: 0xarchive-get-instruments-skill
  url: https://artifacts.apis.io/0xarchive/skills/0xarchive-get-instruments-skill.md
- name: 0xarchive-market-data
  slug: 0xarchive-market-data
  url: https://artifacts.apis.io/0xarchive/skills/0xarchive-market-data.md
- name: 0xarchive-openapi
  slug: 0xarchive-openapi
  url: https://artifacts.apis.io/0xarchive/skills/0xarchive-openapi.md
- name: 0xarchive
  slug: 0xarchive-query
  url: https://artifacts.apis.io/0xarchive/skills/0xarchive-query.md
- name: 0xarchive-websocket
  slug: 0xarchive-websocket
  url: https://artifacts.apis.io/0xarchive/skills/0xarchive-websocket.md
slug: 0xarchive
tags:
- Market Data
- Historical Data
- Cryptocurrency
- DeFi
- Perpetuals
- Derivatives
- Order Book
- Hyperliquid
- Lighter
- HIP-3
- HIP-4
- Prediction Markets
- WebSocket
- Streaming
- Historical Replay
- Parquet
- Bulk Data
- MCP
- Agent-Native
- x402
- OpenAPI
- REST
- A2A
website: https://0xarchive.io/
---
