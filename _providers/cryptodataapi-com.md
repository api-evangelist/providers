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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 1
  name: cryptodataapi-com Agentic Access
  operation_count: 234
  slug: cryptodataapi-com-agentic-access
  summary_line: 234 operations · 31 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: The AlgoBrain API from cryptodataapi-com — 3 operation(s) for algobrain.
  name: cryptodataapi-com Algo Brain API
  phrasing_intents:
  - id: search_algobrain_api_v1_algobrain_search_get
    intent: Search the AlgoBrain strategy wiki
    question: Which AlgoBrain strategies use a trailing stop?
  - id: read_algobrain_page_api_v1_algobrain_page_get
    intent: Read an AlgoBrain page
    question: What does the ATR trailing stop strategy page say?
  - id: algobrain_stats_api_v1_algobrain_stats_get
    intent: Get AlgoBrain index stats
    question: How many strategy pages are in AlgoBrain?
  phrasing_ops: 3
  slug: cryptodataapi-com-algobrain-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: API key management — create, inspect, rotate, and revoke `cdk_live_` keys.
  name: cryptodataapi-com Authentication API
  phrasing_intents:
  - id: create_api_key_api_v1_auth_keys_post
    intent: Create a free API key
    question: How do I get a free API key to start using the data?
  - id: revoke_api_key_api_v1_auth_keys_delete
    intent: Revoke the current API key
    question: How do I revoke my own API key?
  - id: get_current_key_info_api_v1_auth_keys_me_get
    intent: Get the current API key's limits
    question: What are my current API key's limits?
  - id: resend_verify_email_api_v1_auth_resend_verify_post
    intent: Resend the API key verification email
    question: How do I get the confirmation email for my API key sent again?
  - id: rotate_api_key_api_v1_auth_keys_rotate_post
    intent: Rotate the current API key
    question: How do I rotate my API key and invalidate the old one?
  phrasing_ops: 5
  slug: cryptodataapi-com-authentication-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Historical archives — daily snapshots, klines, funding, liquidations, and bulk Parquet downloads.
  name: cryptodataapi-com Backtesting API
  phrasing_intents:
  - id: list_daily_snapshots_api_v1_backtesting_daily_snapshots_get
    intent: List archived backtesting snapshot dates
    question: Which dates have an archived daily backtesting snapshot?
  - id: get_daily_snapshot_by_date_api_v1_backtesting_daily_snapshots__date__get
    intent: Get a backtesting snapshot for a date
    question: How do I load the full backtesting snapshot for a given day?
  - id: get_signum_rgg_archive_api_v1_backtesting_signum_rgg_get
    intent: Get the Signum RGG archive for a date
    question: Can I get the Signum RGG colour state for a backtesting day?
  - id: get_klines_api_v1_backtesting_klines_get
    intent: Get backtesting klines for a symbol
    question: How do I pull historical OHLCV bars for backtesting?
  - id: get_funding_api_v1_backtesting_funding_get
    intent: Get backtesting funding rates
    question: How do I get backtesting funding rates for a symbol?
  - id: get_liquidations_api_v1_backtesting_liquidations_get
    intent: Get backtesting rolling 24-hour liquidation totals
    question: How do I get backtesting liquidation totals for a symbol?
  - id: get_hl_liquidations_api_v1_backtesting_hl_liquidations_get
    intent: Get backtesting Hyperliquid liquidation fills
    question: How do I get the exact Hyperliquid liquidation fills for backtesting?
  - id: get_hl_liquidation_bars_api_v1_backtesting_hl_liquidation_bars_get
    intent: Get backtesting Hyperliquid liquidation flow bars
    question: How do I get backtesting liquidation flow per closed bucket?
  phrasing_ops: 21
  slug: cryptodataapi-com-backtesting-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Coin profiles, search, top lists, and curated category groups.
  name: cryptodataapi-com Coins API
  phrasing_intents:
  - id: list_coins_api_v1_coins_get
    intent: List coins ranked by market cap
    question: Which coins rank highest by market cap?
  - id: search_coins_api_v1_coins_search_get
    intent: Search coins by name or symbol
    question: How do I find a coin by its symbol?
  - id: top_coins_api_v1_coins_top_get
    intent: Get the top coins by market cap
    question: What are the top 20 coins by market cap?
  - id: coin_categories_api_v1_coins_categories_get
    intent: List coin categories
    question: What categories are coins grouped into?
  - id: coin_category_groups_api_v1_coins_category_groups_get
    intent: Get curated coin category groups
    question: Which coins belong to the DeFi category group?
  - id: get_coin_api_v1_coins__symbol__get
    intent: Get a single coin profile
    question: What is the price and market cap of BTC?
  phrasing_ops: 6
  slug: cryptodataapi-com-coins-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: One-call daily market overview — health scores, derivatives, sentiment, macro, cycle indicators, and coin profiles. Rebuilt 20:00 UTC.
  name: cryptodataapi-com Daily Snapshot API
  phrasing_intents:
  - id: get_daily_snapshot_api_v1_daily_get
    intent: Get the full daily market snapshot
    question: What is the overall market health score right now?
  - id: get_daily_prices_api_v1_daily_prices_get
    intent: Get Binance spot prices
    question: What are all Binance spot prices right now?
  - id: get_daily_hyperliquid_api_v1_daily_hyperliquid_get
    intent: Get Hyperliquid perps prices and funding
    question: What are Hyperliquid perpetuals' funding rates and open interest?
  - id: get_daily_hl_traders_api_v1_daily_hl_traders_get
    intent: Get the top Hyperliquid traders
    question: Who are the top Hyperliquid traders and what are their positions?
  phrasing_ops: 4
  slug: cryptodataapi-com-daily-snapshot-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Futures funding rates, open interest, and long/short ratios — Binance plus cross-exchange aggregates.
  name: cryptodataapi-com Derivatives API
  phrasing_intents:
  - id: binance_funding_rates_api_v1_derivatives_binance_funding_rates_get
    intent: Get Binance perp funding rates
    question: What is the perpetual funding rate on Binance for BTCUSDT?
  - id: binance_open_interest_api_v1_derivatives_binance_open_interest_get
    intent: Get Binance perp open interest
    question: How much open interest is on Binance for BTCUSDT?
  - id: binance_long_short_ratio_api_v1_derivatives_binance_long_short_ratio_get
    intent: Get Binance long/short ratio
    question: What is the long/short account ratio on Binance for BTCUSDT?
  - id: binance_derivatives_summary_api_v1_derivatives_binance_summary_get
    intent: Get a Binance derivatives summary
    question: Can I get funding, OI and long/short ratio for a perp in one Binance call?
  - id: derivatives_history_api_v1_derivatives_binance_history_get
    intent: Get Binance derivatives history
    question: Can I pull daily Binance funding and OI history for the last 30 days?
  - id: hyperliquid_derivatives_history_api_v1_derivatives_hyperliquid_history_get
    intent: Get Hyperliquid derivatives history
    question: Can I get Hyperliquid funding and OI history for BTC?
  - id: cross_exchange_funding_api_v1_derivatives_funding_rates_get
    intent: Compare funding rates across Binance and Hyperliquid
    question: What is the funding rate on Binance versus Hyperliquid for BTC?
  - id: cross_exchange_oi_api_v1_derivatives_open_interest_get
    intent: Compare open interest across Binance and Hyperliquid
    question: How does open interest compare between Binance and Hyperliquid for BTC?
  phrasing_ops: 9
  slug: cryptodataapi-com-derivatives-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Trending DEX pairs, new pools, and token security checks.
  name: cryptodataapi-com DEX & Meme Coins API
  phrasing_intents:
  - id: get_trending_pools_api_v1_dex_trending_get
    intent: Find trending DEX pools
    question: Which DEX pools are trending right now?
  - id: get_new_pools_api_v1_dex_new_pools_get
    intent: Find newly launched DEX pools
    question: What new token pools have launched recently?
  - id: get_token_info_api_v1_dex_token__chain___address__get
    intent: Get info for a token and its pools
    question: What pools does a specific token have on a chain?
  - id: get_promoted_tokens_api_v1_dex_promoted_get
    intent: List recently promoted tokens
    question: Which tokens have been recently promoted?
  - id: get_top_promoted_tokens_api_v1_dex_promoted_top_get
    intent: Rank promoted tokens by promotion spend
    question: Which tokens are promoted the most?
  - id: get_token_security_api_v1_dex_security__chain___address__get
    intent: Check a token for rug and honeypot risk
    question: Is this token a honeypot or rug pull?
  phrasing_ops: 6
  slug: cryptodataapi-com-dex-meme-coins-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Forward catalyst calendar — token unlocks, macro prints, depegs — with event-risk scoring.
  name: cryptodataapi-com Event / Catalyst Regime API
  phrasing_intents:
  - id: get_event_regime_api_v1_event_regime_get
    intent: Get the forward catalyst calendar
    question: What catalysts are coming up in the next week?
  - id: get_event_regime_score_api_v1_event_regime_score_get
    intent: Get the market-wide event risk score
    question: What is the current market-wide event risk score?
  - id: get_event_calendar_api_v1_event_calendar_get
    intent: Filter the catalyst calendar
    question: When are the next token unlocks for Bitcoin?
  - id: refresh_event_regime_api_v1_event_regime_refresh_post
    intent: Force a catalyst regime cache refresh
    question: How do I force a fresh recompute of the catalyst regime cache?
  - id: get_event_regime_symbol_api_v1_event_regime__symbol__get
    intent: Get catalysts for one symbol
    question: What catalysts are pending for Ethereum?
  phrasing_ops: 5
  slug: cryptodataapi-com-event-catalyst-regime-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Live market events — liquidations, $1M+ whale transfers, funding prints, OI jumps — over Server-Sent Events (Pro), as recent JSON (any key), or as a keyless 30-minute-delayed preview.
  name: cryptodataapi-com Event Stream API
  phrasing_intents:
  - id: stream_events_api_v1_stream_get
    intent: Subscribe to live market events
    question: How do I get liquidations and whale transfers in real time?
  - id: stream_recent_api_v1_stream_recent_get
    intent: Get the newest events as JSON
    question: What were the most recent liquidations and whale transfers?
  - id: stream_delayed_api_v1_stream_delayed_get
    intent: Preview delayed market events
    question: Can I see a preview of delayed crypto events without an API key?
  phrasing_ops: 3
  slug: cryptodataapi-com-event-stream-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: The Exchanges API from cryptodataapi-com — 2 operation(s) for exchanges.
  name: cryptodataapi-com Exchanges API
  phrasing_intents:
  - id: list_exchanges_api_v1_exchanges_get
    intent: List crypto exchanges we profile
    question: Which crypto exchanges does CryptoDataAPI profile?
  - id: get_exchange_detail_api_v1_exchanges__slug__get
    intent: Get one exchange profile
    question: What does CryptoDataAPI say about Hyperliquid?
  phrasing_ops: 2
  slug: cryptodataapi-com-exchanges-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Policy and geopolitical shock regime with driving headlines.
  name: cryptodataapi-com Geopolitical / Policy Shock Regime API
  phrasing_intents:
  - id: get_policy_regime_api_v1_policy_regime_get
    intent: Get the policy risk regime and catalysts
    question: What is the current policy risk score and signed tilt?
  - id: get_policy_regime_score_api_v1_policy_regime_score_get
    intent: Get the policy risk composite and sub-scores
    question: What is the market-wide policy risk composite?
  - id: get_policy_headlines_api_v1_policy_headlines_get
    intent: Get live regulatory headlines
    question: What are the latest pro-crypto and restrictive regulatory headlines?
  - id: refresh_policy_regime_api_v1_policy_regime_refresh_post
    intent: Force a policy regime cache refresh
    question: How do I force the policy regime cache to recompute?
  phrasing_ops: 4
  slug: cryptodataapi-com-geopolitical-policy-shock-regime-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Service liveness probe (no API key required).
  name: cryptodataapi-com Health API
  phrasing_intents:
  - id: health_check_api_v1_health_head
    intent: Check the API is up
    question: Is the Crypto Data Health API up right now?
  - id: headApiV1Health
    intent: Check the API is up with a HEAD request
    question: Can I check the API is live with a HEAD request?
  phrasing_ops: 2
  slug: cryptodataapi-com-health-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Hyperliquid perp market data — prices, funding, open interest, candles, L2 books.
  name: cryptodataapi-com Hyperliquid API
  phrasing_intents:
  - id: get_meta_api_v1_hyperliquid_meta_get
    intent: Get Hyperliquid exchange metadata
    question: What is Hyperliquid's fee schedule and max leverage for each asset?
  - id: get_prices_api_v1_hyperliquid_prices_get
    intent: Get all mid prices across assets
    question: What are the current mid prices across every Hyperliquid asset?
  - id: get_funding_rates_api_v1_hyperliquid_funding_rates_get
    intent: Get current and historical funding rates
    question: What is the current funding rate for BTC?
  - id: get_open_interest_api_v1_hyperliquid_open_interest_get
    intent: Get open interest across assets
    question: What is the open interest in USD for each Hyperliquid asset?
  - id: get_candles_batch_api_v1_hyperliquid_candles_batch_get
    intent: Get trailing candles for many coins in one call
    question: Can I pull trailing OHLCV candles for up to 25 coins in a single request?
  - id: get_candles_api_v1_hyperliquid_candles_get
    intent: Get OHLCV candles for one coin
    question: How do I get Hyperliquid's own price bars for a single coin like SOL?
  - id: get_l2_book_api_v1_hyperliquid_l2_book_get
    intent: Get an L2 book snapshot
    question: What does the L2 book for ETH look like right now?
  - id: get_summary_api_v1_hyperliquid_summary_get
    intent: Get all-in-one perp data for a coin
    question: What is the volume multiplier for BTC right now?
  phrasing_ops: 10
  slug: cryptodataapi-com-hyperliquid-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Top-trader leaderboard, wallet positions/signals/trades, watchlists, and copy signals.
  name: cryptodataapi-com Hyperliquid Traders API
  phrasing_intents:
  - id: get_top_traders_api_v1_hyperliquid_top_traders_get
    intent: Get the top liquidators
    question: Who are the top liquidators right now?
  - id: get_wallet_positions_api_v1_hyperliquid_wallet_positions_get
    intent: Get positions for tracked wallets
    question: What positions do my tracked wallets hold?
  - id: get_wallet_signals_api_v1_hyperliquid_wallet_signals_get
    intent: Get position change signals for wallets
    question: When did my tracked wallets enter or exit positions?
  - id: get_trader_profiles_api_v1_hyperliquid_trader_profiles_get
    intent: Get trade profiles for wallets
    question: What are the win rate and PnL of a wallet I'm watching?
  - id: refresh_trader_profiles_api_v1_hyperliquid_trader_profiles_refresh_post
    intent: Refresh trade profiles for all wallets
    question: My trade profiles look stale; can I force them to refresh?
  - id: refresh_leaderboard_api_v1_hyperliquid_leaderboard_refresh_post
    intent: Refresh the top-trader leaderboard cache
    question: The top-trader leaderboard is empty; can I force it to reload?
  - id: search_wallets_api_v1_hyperliquid_wallets_search_get
    intent: Search the top-trader pool
    question: Which top traders have a profit factor above 2?
  - id: get_watchlist_api_v1_hyperliquid_watchlist_get
    intent: List the watchlist
    question: Which wallets are on my watchlist?
  phrasing_ops: 16
  slug: cryptodataapi-com-hyperliquid-traders-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: SIGNUM RGG trend radar and the technical/structural regime screener.
  name: cryptodataapi-com Indicators API
  phrasing_intents:
  - id: list_indicator_groups_api_v1_indicators_catalog_groups_get
    intent: List indicator groups
    question: What indicator groups exist and which CDA endpoints serve each?
  - id: list_indicators_api_v1_indicators_catalog_get
    intent: List catalogue indicators
    question: Which indicators measure volatility, and what are their aliases?
  - id: get_indicator_api_v1_indicators_catalog__slug__get
    intent: Get one indicator
    question: What does a specific indicator measure and which endpoints back it?
  - id: get_signum_rgg_api_v1_indicators_signum_rgg_get
    intent: Get the SIGNUM_RGG trend radar
    question: Which perps and USDT pairs are trending red, grey or green on SIGNUM_RGG?
  - id: get_signum_rgg_symbol_api_v1_indicators_signum_rgg__symbol__get
    intent: Get one asset's SIGNUM_RGG history
    question: What was the colour history of a single asset on SIGNUM_RGG?
  - id: refresh_signum_rgg_api_v1_indicators_signum_rgg_refresh_post
    intent: Force a SIGNUM_RGG recompute
    question: How do I force the SIGNUM_RGG cache to recompute?
  - id: get_adx_api_v1_indicators_adx_get
    intent: Get ADX and DMI readings
    question: What is the daily ADX(14) and DMI for BTC and ETH?
  - id: get_technical_regime_api_v1_indicators_technical_get
    intent: Get the technical and structural regime
    question: What is the technical regime for BTC and ETH right now?
  phrasing_ops: 11
  slug: cryptodataapi-com-indicators-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: L2 depth snapshots, OI/price divergence, and the liquidity regime classifier.
  name: cryptodataapi-com Liquidity / Market Depth API
  phrasing_intents:
  - id: get_depth_api_v1_liquidity_depth_get
    intent: Get per-coin depth and spread snapshot
    question: What is the bid/ask depth and spread for each tracked coin right now?
  - id: get_oi_divergence_api_v1_liquidity_oi_divergence_get
    intent: Rank coins by OI vs price divergence
    question: Which coins have OI rising faster than price over 4 hours?
  - id: get_regime_api_v1_liquidity_regime_get
    intent: Classify each coin's liquidity regime
    question: Is a given coin in a deep book, OI-price divergence or post-cascade regime?
  - id: get_regime_score_api_v1_liquidity_regime_score_get
    intent: Get the composite liquidity fragility score
    question: What is the single composite score for market liquidity fragility?
  - id: get_depth_for_coin_api_v1_liquidity_depth__coin__get
    intent: Get per-coin depth history
    question: How has the depth of one coin changed over the last 24 hours?
  phrasing_ops: 5
  slug: cryptodataapi-com-liquidity-market-depth-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Spot klines, tickers, prices, and exchange info.
  name: cryptodataapi-com Market Data API
  phrasing_intents:
  - id: get_klines_api_v1_market_data_klines_get
    intent: Get Binance spot candlesticks
    question: Can I get OHLCV candles for BTC/USDT on Binance?
  - id: get_ticker_24hr_api_v1_market_data_ticker_24hr_get
    intent: Get 24-hour Binance spot ticker stats
    question: What was the 24-hour volume and price change for BTC/USDT?
  - id: get_ticker_price_api_v1_market_data_ticker_price_get
    intent: Get the current Binance spot price
    question: What is the current price of BTC/USDT on Binance?
  - id: btc_price_history_api_v1_market_data_btc_price_history_get
    intent: Get BTC price history with 200-day MA
    question: Can I get BTC price history with its 200-day moving average?
  - id: volume_history_api_v1_market_data_volume_history_get
    intent: Get daily BTC volume and buy ratio
    question: What was BTC's daily volume and buy ratio over the last 30 days?
  - id: short_term_price_api_v1_market_data_short_term_price_get
    intent: Get short-term BTC price momentum
    question: Is BTC showing short-term momentum right now?
  - id: get_exchange_info_api_v1_market_data_exchange_info_get
    intent: Get Binance spot exchange info
    question: What is the minimum order size and price precision for BTC/USDT?
  phrasing_ops: 7
  slug: cryptodataapi-com-market-data-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Dual-score (long-term + short-term) market health system with component breakdowns and history.
  name: cryptodataapi-com Market Health API
  phrasing_intents:
  - id: get_market_health_api_v1_market_health_get
    intent: Get the full market health score
    question: What is the overall market health score right now?
  - id: get_health_summary_api_v1_market_health_summary_get
    intent: Get scores and sentiment only
    question: Can I get just the market health scores and sentiment in plain text?
  - id: get_health_components_api_v1_market_health_components_get
    intent: Get all health component details
    question: Where can I see the full details of each health component?
  - id: get_health_component_api_v1_market_health_component__name__get
    intent: Get one health component
    question: What is the value of a single health component?
  - id: get_health_history_api_v1_market_health_history_get
    intent: Get health score history
    question: How has the market health score changed over the past few days?
  - id: altcoin_breadth_api_v1_market_health_altcoin_breadth_get
    intent: Get altcoin breadth
    question: What percentage of altcoins are above their moving average?
  - id: force_refresh_api_v1_market_health_refresh_post
    intent: Force a health score recalculation
    question: Can I force a fresh health score calculation?
  phrasing_ops: 7
  slug: cryptodataapi-com-market-health-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: ETF flows, liquidations, options, exchange balances, Coinbase premium, BTC cycle indicators, and more.
  name: cryptodataapi-com Market Intelligence API
  phrasing_intents:
  - id: btc_cycle_indicators_api_v1_market_intelligence_btc_cycle_indicators_get
    intent: Get all BTC cycle indicators
    question: What is the Puell Multiple and MVRV Z-Score for Bitcoin over its cycle?
  - id: btc_cycle_indicator_by_name_api_v1_market_intelligence_btc_cycle_indicators__indicator__get
    intent: Get one BTC cycle indicator
    question: What is the 200-week moving average for Bitcoin?
  - id: etf_btc_aum_api_v1_market_intelligence_etf_btc_aum_get
    intent: Get BTC spot-ETF assets under management
    question: How much BTC is held in US spot-ETFs?
  - id: etf_flows_api_v1_market_intelligence_etf__asset__flows_get
    intent: Get US spot-ETF daily net flows
    question: How much BTC flowed into US spot-ETFs yesterday?
  - id: liquidations_api_v1_market_intelligence_liquidations_get
    intent: Get realized liquidations across exchanges
    question: How much BTC was liquidated on Binance and OKX in the last 24 hours?
  - id: squeeze_alerts_api_v1_market_intelligence_squeeze_alerts_get
    intent: Get forced-liquidation squeeze alerts
    question: Is there a one-sided liquidation squeeze on Bitcoin right now?
  - id: options_data_api_v1_market_intelligence_options_get
    intent: Get BTC options OI and volume
    question: What is the open interest and volume on BTC options?
  - id: exchange_balance_api_v1_market_intelligence_exchange_balance_get
    intent: Get exchange BTC balance and flow
    question: How much BTC is sitting on exchanges?
  phrasing_ops: 16
  slug: cryptodataapi-com-market-intelligence-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: The Market-Moving News API from cryptodataapi-com — 4 operation(s) for market-moving news.
  name: cryptodataapi-com Market-Moving News API
  phrasing_intents:
  - id: get_market_moving_news_api_v1_news_market_moving_get
    intent: Get news events that moved the market
    question: Which crypto events had the biggest market impact in the last 24 hours?
  - id: get_news_pulse_api_v1_news_pulse_get
    intent: Get per-coin news pressure and tilt
    question: What is the current news pressure and tilt for each perp?
  - id: get_coin_news_api_v1_news_coin__symbol__get
    intent: Get news events for one perp
    question: What news events have been qualified for a specific perp?
  - id: get_news_sources_api_v1_news_sources_get
    intent: Check news feed health and coverage gap
    question: Are any of the news feeds broken or silent?
  phrasing_ops: 4
  slug: cryptodataapi-com-market-moving-news-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Meme/speculative lifecycle regimes and the market-wide hype score.
  name: cryptodataapi-com Meme Regime API
  phrasing_intents:
  - id: get_meme_regime_api_v1_meme_regime_get
    intent: Get the meme regime for each asset
    question: Is this meme coin in euphoric, distribution or bleeding regime?
  - id: get_meme_regime_score_api_v1_meme_regime_score_get
    intent: Get the market-wide meme hype score
    question: How frothy is the meme market right now?
  - id: get_meme_regime_symbol_api_v1_meme_regime__symbol__get
    intent: Get the meme regime for one asset
    question: What regime is this meme coin in?
  - id: refresh_meme_regime_api_v1_meme_regime_refresh_post
    intent: Force a meme regime cache refresh
    question: Can I force the meme regime cache to recompute?
  phrasing_ops: 4
  slug: cryptodataapi-com-meme-regime-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: The meta API from cryptodataapi-com — 1 operation(s) for meta.
  name: cryptodataapi-com Meta API
  phrasing_intents:
  - id: get_changelog_api_v1_changelog_get
    intent: Read the public API changelog
    question: What changed in the latest public API version?
  phrasing_ops: 1
  slug: cryptodataapi-com-meta-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: NFT market overview, volume, collections, and correlations.
  name: cryptodataapi-com NFTs API
  phrasing_intents:
  - id: get_nft_overview_api_v1_nfts_overview_get
    intent: Get headline NFT trade volume
    question: How much NFT volume has there been in total and per chain over the last 30 days?
  - id: list_nft_collections_api_v1_nfts_collections_get
    intent: List NFT collections
    question: Which NFT collections are seeded in the taxonomy?
  - id: get_nft_collection_api_v1_nfts_collections__slug__get
    intent: Get daily volume for one NFT collection
    question: How has a single NFT collection traded each day?
  - id: list_nft_chains_api_v1_nfts_chains_get
    intent: List chains with NFT collections
    question: Which blockchains host NFT collections?
  - id: list_nft_categories_api_v1_nfts_categories_get
    intent: List NFT categories
    question: What are the fixed NFT category buckets?
  - id: get_nft_volume_api_v1_nfts_volume_get
    intent: Get daily NFT trading volume
    question: Which NFT collections traded the most volume today?
  - id: get_nft_correlations_api_v1_nfts_correlations_get
    intent: Correlate NFT volume with crypto assets
    question: How correlated is NFT volume with Bitcoin or Ethereum returns?
  phrasing_ops: 7
  slug: cryptodataapi-com-nfts-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Stablecoin reserves, exchange flows, miner reserves, dormancy/MVRV, and whale accumulation.
  name: cryptodataapi-com On-Chain Intelligence API
  phrasing_intents:
  - id: get_stablecoin_reserves_api_v1_on_chain_stablecoin_reserves_get
    intent: Get CEX stablecoin reserves
    question: How much USDT and USDC are sitting on exchanges?
  - id: get_dry_powder_score_api_v1_on_chain_stablecoin_reserves_dry_powder_get
    intent: Get the dry-powder signal
    question: Is institutional capital accumulating on exchanges?
  - id: get_spike_alerts_api_v1_on_chain_exchange_flows_spike_alerts_get
    intent: Get large exchange flow spikes
    question: Are whales moving large amounts into exchanges?
  - id: get_miner_reserves_api_v1_on_chain_miners_reserves_get
    intent: Get BTC miner pool reserves
    question: How much BTC do miners hold?
  - id: get_hash_ribbon_api_v1_on_chain_miners_hash_ribbon_get
    intent: Get the BTC hash ribbon
    question: Is BTC hashrate showing capitulation or recovery?
  - id: get_btc_dormancy_api_v1_on_chain_dormancy_btc_get
    intent: Get BTC dormancy signals
    question: Is BTC supply-shock or dormancy signaling a top or bottom?
  - id: get_onchain_health_score_api_v1_on_chain_score_get
    intent: Get the on-chain health score
    question: Is on-chain health bullish or bearish?
  - id: get_exchange_flow_history_api_v1_on_chain_exchange_flows__symbol__history_get
    intent: Get exchange flow history for a token
    question: Where have CEX inflows and outflows been for a token over time?
  phrasing_ops: 9
  slug: cryptodataapi-com-on-chain-intelligence-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Subscription plans, x402 agent subscribe, and invoices.
  name: cryptodataapi-com Payments API
  phrasing_intents:
  - id: get_plans_api_v1_payments_plans_get
    intent: List plan pricing and networks
    question: What plans and networks are available for the crypto data API?
  - id: subscribe_api_v1_payments_subscribe_post
    intent: Subscribe to a pro plan with x402
    question: Can I upgrade to the pro plan without being charged if a subscription is still active?
  - id: get_subscription_api_v1_payments_subscription_get
    intent: Get my current subscription
    question: Which plan am I subscribed to right now?
  - id: list_invoices_api_v1_payments_invoices_get
    intent: List my invoices
    question: What invoices have been issued for my API key?
  - id: get_invoice_api_v1_payments_invoices__number__get
    intent: Get a single invoice
    question: Can I view one invoice as HTML or PDF?
  - id: validate_code_api_v1_payments_validate_code_post
    intent: Validate a discount code
    question: How do I check whether a discount code is valid before paying?
  - id: agent_subscribe_api_v1_payments_agent_subscribe_post
    intent: Onboard an AI agent with a gasless USDC payment
    question: How do I onboard an AI agent with a gasless USDC payment?
  - id: create_checkout_api_v1_payments_stripe_checkout_post
    intent: Start a card subscription via Stripe Checkout
    question: How do I start a recurring card subscription?
  phrasing_ops: 9
  slug: cryptodataapi-com-payments-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: The Pricing API from cryptodataapi-com — 1 operation(s) for pricing.
  name: cryptodataapi-com Pricing API
  phrasing_intents:
  - id: get_pricing_api_v1_pricing_get
    intent: Get agent pricing for x402 payments
    question: How much does it cost to pay for an agent pass over x402?
  phrasing_ops: 1
  slug: cryptodataapi-com-pricing-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: HMM regime engine — market and per-coin probabilities, trader positioning, gamma exposure, whale activity, and history.
  name: cryptodataapi-com Quant API
  phrasing_intents:
  - id: get_quant_market_api_v1_quant_market_get
    intent: Get the whole-market regime and probabilities
    question: What is the current market regime and its probability buckets?
  - id: get_quant_positioning_api_v1_quant_positioning_get
    intent: Get per-coin trader positioning by type
    question: Which coins are whales and market makers long or short right now?
  - id: get_quant_positioning_ladder_api_v1_quant_positioning_ladder_get
    intent: Get the liquidation ladder for a coin
    question: Where are the biggest liquidation clusters on a coin?
  - id: get_quant_gex_api_v1_quant_gex_get
    intent: Get dealer gamma exposure per coin
    question: Where are perp dealers most gamma-short?
  - id: get_quant_gex_history_api_v1_quant_gex_history_get
    intent: Get hourly dealer gamma history for a coin
    question: How has gamma exposure changed for a coin over the past 30 days?
  - id: get_quant_whales_api_v1_quant_whales_get
    intent: Get whale activity across the full book
    question: What are whales doing across the whole book right now?
  - id: get_quant_whales_history_api_v1_quant_whales_history_get
    intent: Get daily whale positioning history
    question: How has whale positioning changed over the past 30 days?
  - id: get_quant_coins_api_v1_quant_coins_get
    intent: Get the heatmap of all perp coins
    question: Which perp coins are most likely to trend up?
  phrasing_ops: 16
  slug: cryptodataapi-com-quant-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Long-horizon 10-state market-cycle taxonomy and the current detected regime.
  name: cryptodataapi-com Regimes API
  phrasing_intents:
  - id: get_regimes_api_v1_regimes_get
    intent: Get the long-horizon regime model
    question: What are the 10 long-horizon crypto market regimes and their directional biases?
  - id: get_regime_history_api_v1_regimes_history_get
    intent: Get committed regime transitions
    question: Which regime held for the longest time in the last month?
  - id: get_current_api_v1_regimes_current_get
    intent: Get the current long-horizon regime
    question: What regime is the long-horizon model in right now?
  phrasing_ops: 3
  slug: cryptodataapi-com-regimes-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Hack/exploit event feed and the security regime score.
  name: cryptodataapi-com Security / Black Swan Regime API
  phrasing_intents:
  - id: get_security_regime_api_v1_security_regime_get
    intent: Get the Security Stress regime
    question: What is the market-wide security stress right now?
  - id: get_security_regime_score_api_v1_security_regime_score_get
    intent: Get the Security Stress composite score
    question: What is the current Security Stress score?
  - id: get_security_events_api_v1_security_events_get
    intent: List recent security events
    question: Which recent hacks or exploits affected a specific token?
  - id: refresh_security_regime_api_v1_security_regime_refresh_post
    intent: Force a Security Stress cache refresh
    question: Can I force the Security Stress regime to recompute?
  - id: get_security_regime_symbol_api_v1_security_regime__symbol__get
    intent: Get security events for one token
    question: What security events affect a particular token?
  phrasing_ops: 5
  slug: cryptodataapi-com-security-black-swan-regime-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Fear & Greed index, macro indicators, and stablecoin supply flows.
  name: cryptodataapi-com Sentiment & Macro API
  phrasing_intents:
  - id: get_fear_greed_api_v1_sentiment_fear_greed_get
    intent: Get the crypto Fear & Greed index
    question: What is the current crypto Fear & Greed index?
  - id: get_macro_api_v1_sentiment_macro_get
    intent: Get macro indicators for crypto sentiment
    question: What are EUR/USD, gold and US Treasury yields doing?
  - id: get_stablecoins_api_v1_sentiment_stablecoins_get
    intent: Get stablecoin market cap and flows
    question: What is the total market cap of stablecoins and where are their flows?
  - id: get_remote_stablecoin_history_api_v1_sentiment_stablecoins_remote_history_get
    intent: Get stablecoin mcap and inflows from DefiLlama history
    question: Can I get daily stablecoin market cap and inflows from DefiLlama?
  - id: get_stablecoin_history_api_v1_sentiment_stablecoins_history_get
    intent: Get raw stablecoin market cap history
    question: Can I get the raw daily stablecoin market cap timeseries?
  phrasing_ops: 5
  slug: cryptodataapi-com-sentiment-macro-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: The Strategies API from cryptodataapi-com — 3 operation(s) for strategies.
  name: cryptodataapi-com Strategies API
  phrasing_intents:
  - id: list_strategy_groups_api_v1_strategies_groups_get
    intent: List strategy groups
    question: What strategy groups exist and how many strategies does each hold?
  - id: list_strategies_api_v1_strategies_get
    intent: List catalogue strategies
    question: Which strategies use a given indicator or timeframe?
  - id: get_strategy_api_v1_strategies__slug__get
    intent: Get a strategy's full playbook
    question: What does a strategy's edge mechanism and data inputs look like?
  phrasing_ops: 3
  slug: cryptodataapi-com-strategies-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: The trading-strategy meta-basket catalogue.
  name: cryptodataapi-com Strategy Baskets API
  phrasing_intents:
  - id: get_trading_strategy_baskets_api_v1_trading_strategy_baskets_get
    intent: Browse the strategy basket catalogue
    question: Which strategies are in the basket catalogue?
  phrasing_ops: 1
  slug: cryptodataapi-com-strategy-baskets-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: The Token Supply API from cryptodataapi-com — 2 operation(s) for token supply.
  name: cryptodataapi-com Token Supply API
  phrasing_intents:
  - id: get_supply_float_api_v1_supply_float_get
    intent: Get circulating float and dilution overhang
    question: What is the circulating float and dilution overhang for a coin?
  - id: get_supply_unlocks_api_v1_supply_unlocks_get
    intent: Get the forward unlock calendar
    question: When are the next token unlocks for a coin?
  phrasing_ops: 2
  slug: cryptodataapi-com-token-supply-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Per-asset realized-vol regime classifier, market-wide stress score, and per-symbol detail.
  name: cryptodataapi-com Volatility Regime API
  phrasing_intents:
  - id: get_volatility_regime_api_v1_volatility_regime_get
    intent: Get the volatility regime for each asset
    question: Which crypto assets are in a volatility shock, compressed or mean-reverting regime?
  - id: get_volatility_regime_score_api_v1_volatility_regime_score_get
    intent: Get the market-wide volatility stress score
    question: How stressed is the crypto market right now?
  - id: get_volatility_index_api_v1_volatility_index_get
    intent: Get the Crypto Volatility Index
    question: What is the headline Crypto Volatility Index today?
  - id: get_implied_vol_api_v1_volatility_implied_get
    intent: Get BTC and ETH implied volatility
    question: What is the current implied volatility for BTC and ETH?
  - id: get_volatility_index_history_api_v1_volatility_index_history_get
    intent: Get Crypto Volatility Index history
    question: What has the Crypto Volatility Index looked like over the last 30 days?
  - id: get_volatility_regime_symbol_api_v1_volatility_regime__symbol__get
    intent: Get the volatility regime for one asset
    question: What volatility regime is Bitcoin in?
  - id: refresh_volatility_regime_api_v1_volatility_regime_refresh_post
    intent: Refresh the volatility regime cache
    question: How do I force a recompute of the volatility regime cache?
  phrasing_ops: 7
  slug: cryptodataapi-com-volatility-regime-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: The Volume Scanner API from cryptodataapi-com — 2 operation(s) for volume scanner.
  name: cryptodataapi-com Volume Scanner API
  phrasing_intents:
  - id: get_volume_scanner_api_v1_volume_scanner_get
    intent: Get perp volume multipliers
    question: Which perps are trading at three times their normal volume?
  - id: get_volume_scanner_symbol_api_v1_volume_scanner__symbol__get
    intent: Get one perp's volume multiplier
    question: What is the volume multiplier for a specific perp?
  phrasing_ops: 2
  slug: cryptodataapi-com-volume-scanner-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Wallet-signature login — challenge, verify, session.
  name: cryptodataapi-com Wallet Auth API
  phrasing_intents:
  - id: create_challenge_api_v1_wallet_challenge_post
    intent: Get a sign-in challenge for a wallet
    question: How do I get a wallet to sign in with EIP-4361?
  - id: verify_signature_api_v1_wallet_verify_post
    intent: Verify a wallet signature and issue an API key
    question: How do I turn a wallet signature into an API key?
  - id: get_session_api_v1_wallet_session_get
    intent: Get my wallet session info
    question: Which wallet is my current API key signed with?
  phrasing_ops: 3
  slug: cryptodataapi-com-wallet-auth-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: On-chain USDC plan upgrades and invoices.
  name: cryptodataapi-com Wallet Payments API
  phrasing_intents:
  - id: upgrade_plan_api_v1_wallet_upgrade_post
    intent: Upgrade a wallet to Pro
    question: How do I upgrade my wallet to Pro after paying USDC?
  - id: list_invoices_api_v1_wallet_invoices_get
    intent: List wallet invoices
    question: What invoices have I been charged for?
  - id: download_invoice_api_v1_wallet_invoices__number__get
    intent: Download a wallet invoice as PDF
    question: Can I download a past invoice as a PDF?
  - id: wallet_config_api_v1_wallet_config_get
    intent: Get wallet public configuration
    question: Which networks does my wallet support?
  - id: create_tron_intent_api_v1_wallet_create_tron_intent_post
    intent: Bind a Tron sender to my API key
    question: How do I bind a Tron sender to my API key before they send USDC?
  - id: create_solana_tx_api_v1_wallet_create_solana_tx_post
    intent: Build a Solana USDC payment intent
    question: How do I build a Solana SPL USDC transaction for a Pro upgrade?
  phrasing_ops: 6
  slug: cryptodataapi-com-wallet-payments-api
- baseURL: https://cryptodataapi.com
  baseurl_source: declared
  description: Register and manage webhook subscriptions.
  name: cryptodataapi-com Webhooks API
  phrasing_intents:
  - id: list_webhooks_api_v1_webhooks_get
    intent: List my webhook endpoints
    question: Which webhook endpoints have I registered?
  - id: create_webhook_api_v1_webhooks_post
    intent: Register a webhook endpoint
    question: How do I start receiving price or funding updates at my own URL?
  - id: update_webhook_api_v1_webhooks__label__patch
    intent: Update a webhook endpoint
    question: How do I change the URL or secret on an existing webhook?
  - id: delete_webhook_api_v1_webhooks__label__delete
    intent: Delete a webhook endpoint
    question: How do I stop a webhook from firing by its label?
  phrasing_ops: 4
  slug: cryptodataapi-com-webhooks-api
artifact_total: 115
common:
- group: agent
  href: https://artifacts.apis.io/cryptodataapi-com/agentic-access/cryptodataapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cryptodataapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cryptodataapi-com/rate-limits/cryptodataapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cryptodataapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cryptodataapi-com/plans/cryptodataapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cryptodataapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cryptodataapi-com/rules/cryptodataapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cryptodataapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cryptodataapi-com/json-ld/cryptodataapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cryptodataapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cryptodataapi-com/vocabulary/cryptodataapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cryptodataapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cryptodataapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cryptodataapi-com/data-model/cryptodataapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cryptodataapi-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cryptodataapi-com/changelog/cryptodataapi-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cryptodataapi-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/cryptodataapi-com/authentication/cryptodataapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cryptodataapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/cryptodataapi-com/errors/cryptodataapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cryptodataapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cryptodataapi-com/conformance/cryptodataapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cryptodataapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cryptodataapi-com/llms/cryptodataapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cryptodataapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cryptodataapi-com/mcp/cryptodataapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cryptodataapi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cryptodataapi-com/well-known/cryptodataapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cryptodataapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cryptodataapi-com/hosts/cryptodataapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cryptodataapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cryptodataapi-com/vendors/cryptodataapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cryptodataapi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cryptodataapi.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://cryptodataapi.com/status
- group: auth
  title: ''
  type: Security
  url: https://cryptodataapi.com/security
- group: start
  title: ''
  type: Login
  url: https://cryptodataapi.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Crypto-Data-API
- group: operate
  title: ''
  type: ChangeLog
  url: https://cryptodataapi.com/changelog
- group: auth
  href: https://artifacts.apis.io/cryptodataapi-com/security/cryptodataapi-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cryptodataapi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cryptodataapi-com/security/cryptodataapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cryptodataapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cryptodataapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cryptodataapi.com/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cryptodataapi.com/api/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://cryptodataapi.com/ai-agents
- group: commercial
  title: ''
  type: Pricing
  url: https://cryptodataapi.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cryptodataapi.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://cryptodataapi.com/blog
- group: commercial
  href: https://artifacts.apis.io/cryptodataapi-com/terms/cryptodataapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cryptodataapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cryptodataapi-com/privacy/cryptodataapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cryptodataapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cryptodataapi-com/eligibility/cryptodataapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cryptodataapi-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cryptodataapi-com/data-license/cryptodataapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cryptodataapi-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/crypto-data-api/cryptodataapi-skills
created: '2026-10-30'
description: Crypto Data API provides real-time cryptocurrency market data for AI agents and quant traders. It offers live prices, derivatives, funding rates, liquidations, order books, sentiment, on-chain health metrics, and quant regimes across over 190 REST endpoints. The service includes gasless USDC payments via the x402 protocol, one‑call onboarding, and a free tier with optional paid plans in USDC. Designed for AI integration, it supports high‑frequency streaming and comprehensive data coverage.
finops:
- has_sources: true
  method: derived
  name: cryptodataapi-com Finops
  primary_unit: subscription
  service_category: ''
  slug: cryptodataapi-com-finops
  template: false
image: https://cryptodataapi.com/static/crypto-data-api-logo-new.png
json_schemas:
- name: AlgoBrainPageResponse
  property_count: 12
  slug: cryptodataapi-com-algo-brain-page-response
- name: AlgoBrainSearchResponse
  property_count: 5
  slug: cryptodataapi-com-algo-brain-search-response
- name: AlgoBrainStatsResponse
  property_count: 9
  slug: cryptodataapi-com-algo-brain-stats-response
- name: AltcoinBreadthResponse
  property_count: 3
  slug: cryptodataapi-com-altcoin-breadth-response
- name: APIKeyCreate
  property_count: 1
  slug: cryptodataapi-com-apikey-create
- name: APIKeyInfo
  property_count: 14
  slug: cryptodataapi-com-apikey-info
- name: APIKeyResponse
  property_count: 14
  slug: cryptodataapi-com-apikey-response
- name: APIKeyRotateResponse
  property_count: 3
  slug: cryptodataapi-com-apikey-rotate-response
- name: AutoWatchlistRequest
  property_count: 5
  slug: cryptodataapi-com-auto-watchlist-request
- name: BacktestFundingResponse
  property_count: 8
  slug: cryptodataapi-com-backtest-funding-response
- name: BacktestHLFundingBarsResponse
  property_count: 9
  slug: cryptodataapi-com-backtest-hlfunding-bars-response
- name: BacktestHLLiquidationBarsResponse
  property_count: 9
  slug: cryptodataapi-com-backtest-hlliquidation-bars-response
- name: BacktestKlinesResponse
  property_count: 9
  slug: cryptodataapi-com-backtest-klines-response
- name: BacktestLiqDensityResponse
  property_count: 9
  slug: cryptodataapi-com-backtest-liq-density-response
- name: BacktestStatusResponse
  property_count: 11
  slug: cryptodataapi-com-backtest-status-response
- name: BtcPriceHistoryResponse
  property_count: 1
  slug: cryptodataapi-com-btc-price-history-response
- name: CoinDepthHistoryResponse
  property_count: 4
  slug: cryptodataapi-com-coin-depth-history-response
- name: CoinProfile
  property_count: 24
  slug: cryptodataapi-com-coin-profile
- name: ComponentScoreSchema
  property_count: 5
  slug: cryptodataapi-com-component-score-schema
- name: CrossExchangeSummary
  property_count: 4
  slug: cryptodataapi-com-cross-exchange-summary
- name: CurrentRegime
  property_count: 15
  slug: cryptodataapi-com-current-regime
- name: DailySnapshotResponse
  property_count: 2
  slug: cryptodataapi-com-daily-snapshot-response
- name: DepthResponse
  property_count: 3
  slug: cryptodataapi-com-depth-response
- name: DerivativesSummary
  property_count: 4
  slug: cryptodataapi-com-derivatives-summary
- name: EventRegimeRefreshResponse
  property_count: 4
  slug: cryptodataapi-com-event-regime-refresh-response
- name: EventRegimeResponse
  property_count: 6
  slug: cryptodataapi-com-event-regime-response
- name: EventRegimeScoreResponse
  property_count: 12
  slug: cryptodataapi-com-event-regime-score-response
- name: EventSymbolOverlayResponse
  property_count: 7
  slug: cryptodataapi-com-event-symbol-overlay-response
- name: ExchangeDetailResponse
  property_count: 2
  slug: cryptodataapi-com-exchange-detail-response
- name: ExchangeInfoResponse
  property_count: 6
  slug: cryptodataapi-com-exchange-info-response
- name: ExchangeListResponse
  property_count: 4
  slug: cryptodataapi-com-exchange-list-response
- name: FundingRateResponse
  property_count: 5
  slug: cryptodataapi-com-funding-rate-response
- name: HealthCheckResponse
  property_count: 2
  slug: cryptodataapi-com-health-check-response
- name: HealthHistoryResponse
  property_count: 2
  slug: cryptodataapi-com-health-history-response
- name: HealthRefreshResponse
  property_count: 7
  slug: cryptodataapi-com-health-refresh-response
- name: HLAutoWatchlistResponse
  property_count: 6
  slug: cryptodataapi-com-hlauto-watchlist-response
- name: HLCandleBatchResponse
  property_count: 10
  slug: cryptodataapi-com-hlcandle-batch-response
- name: HLCandleResponse
  property_count: 8
  slug: cryptodataapi-com-hlcandle-response
- name: HLCopySignalsResponse
  property_count: 3
  slug: cryptodataapi-com-hlcopy-signals-response
- name: HLOpenInterestResponse
  property_count: 6
  slug: cryptodataapi-com-hlopen-interest-response
- name: HLSummaryResponse
  property_count: 14
  slug: cryptodataapi-com-hlsummary-response
- name: HLTopTradersResponse
  property_count: 4
  slug: cryptodataapi-com-hltop-traders-response
- name: HLTradeFlowResponse
  property_count: 9
  slug: cryptodataapi-com-hltrade-flow-response
- name: HLTradeFlowUniverseResponse
  property_count: 6
  slug: cryptodataapi-com-hltrade-flow-universe-response
- name: HLWalletSearchResponse
  property_count: 5
  slug: cryptodataapi-com-hlwallet-search-response
- name: HLWalletTradesResponse
  property_count: 4
  slug: cryptodataapi-com-hlwallet-trades-response
- name: HyperliquidDerivativesHistoryResponse
  property_count: 2
  slug: cryptodataapi-com-hyperliquid-derivatives-history-response
- name: KlineResponse
  property_count: 4
  slug: cryptodataapi-com-kline-response
- name: LiquidityRegimeResponse
  property_count: 6
  slug: cryptodataapi-com-liquidity-regime-response
- name: LiquidityRegimeScoreResponse
  property_count: 4
  slug: cryptodataapi-com-liquidity-regime-score-response
- name: LongShortRatioResponse
  property_count: 7
  slug: cryptodataapi-com-long-short-ratio-response
- name: MarketHealthResponse
  property_count: 13
  slug: cryptodataapi-com-market-health-response
- name: MarketHealthSummary
  property_count: 8
  slug: cryptodataapi-com-market-health-summary
- name: OIDivergenceResponse
  property_count: 3
  slug: cryptodataapi-com-oidivergence-response
- name: OpenInterestResponse
  property_count: 4
  slug: cryptodataapi-com-open-interest-response
- name: PolicyHeadlinesResponse
  property_count: 6
  slug: cryptodataapi-com-policy-headlines-response
- name: PolicyRegimeRefreshResponse
  property_count: 5
  slug: cryptodataapi-com-policy-regime-refresh-response
- name: PolicyRegimeResponse
  property_count: 8
  slug: cryptodataapi-com-policy-regime-response
- name: PolicyRegimeScoreResponse
  property_count: 16
  slug: cryptodataapi-com-policy-regime-score-response
- name: QuantProbabilityObject
  property_count: 10
  slug: cryptodataapi-com-quant-probability-object
- name: QuantRegimeHistoryResponse
  property_count: 11
  slug: cryptodataapi-com-quant-regime-history-response
- name: ShortTermPriceResponse
  property_count: 12
  slug: cryptodataapi-com-short-term-price-response
- name: SignumRggDetailResponse
  property_count: 37
  slug: cryptodataapi-com-signum-rgg-detail-response
- name: StrategyDetail
  property_count: 17
  slug: cryptodataapi-com-strategy-detail
- name: TickerResponse
  property_count: 11
  slug: cryptodataapi-com-ticker-response
- name: VolumeHistoryResponse
  property_count: 1
  slug: cryptodataapi-com-volume-history-response
jsonld:
- class_count: 120
  name: Cryptodataapi Com Context
  property_count: 431
  slug: cryptodataapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at cryptodataapi.com.
  name: cryptodataapi-com MCP Server
  slug: cryptodataapi-com-mcp-yml
modified: '2026-10-30'
name: cryptodataapi-com
nav: Providers
network: true
overview: 'cryptodataapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Algo Brain API, Authentication API, Backtesting API, and 35 more. Tagged areas include Company, Cryptocurrency, Finance, Data, and Real-Time.


  The cryptodataapi-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  cryptodataapi-com''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 30 more developer resources.'
plans:
- name: cryptodataapi-com Plans Pricing
  plan_count: 1
  slug: cryptodataapi-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: cryptodataapi-com Rate Limits
  slug: cryptodataapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: cryptodataapi-com API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 1
  slug: cryptodataapi-com-rules
score:
  band: strong
  composite: 60.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 20.6
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.65
  coverage:
    artifact_dirs: 42
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 64.1
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 76.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 2.6
      total: 38
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cryptodataapi-com/cryptodataapi-com-2026-11-03T125711.png
security:
- kind: authentication
  name: cryptodataapi-com Authentication
  slug: cryptodataapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: cryptodataapi-com Domain Security
  slug: cryptodataapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: cryptodataapi-com Vulnerability Disclosure
  slug: cryptodataapi-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: daily-snapshot
  slug: cryptodataapi-com-daily-snapshot
  url: https://artifacts.apis.io/cryptodataapi-com/skills/cryptodataapi-com-daily-snapshot.md
slug: cryptodataapi-com
tags:
- Company
- Cryptocurrency
- Finance
- Data
- Real-Time
- Market Data
website: https://cryptodataapi.com/
---
