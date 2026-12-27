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
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 71.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted Streamable-HTTP MCP endpoint at https://cymetica.com/mcp/v1 (protocol 2025-03-26) answering anonymous tools/list with 57 annotated tools — markets, orderbooks, funds research, ontology, agent r
  name: EventTrader MCP Server
  slug: eventtrader-mcp-server
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The API Keys API from Cymetica — 2 operation(s) for api keys.
  name: Cymetica API Keys API
  phrasing_intents:
  - id: list_api_keys_api_v1_api_keys_get
    intent: List my API keys
    question: Which API keys have I generated?
  - id: create_api_key_api_v1_api_keys_post
    intent: Create an API key
    question: How do I generate a new API key?
  - id: revoke_api_key_api_v1_api_keys__key_id__delete
    intent: Revoke an API key
    question: How do I deactivate an API key I no longer use?
  - id: update_api_key_api_v1_api_keys__key_id__patch
    intent: Update an API key
    question: Can I change the permissions or IP whitelist of an existing key?
  phrasing_ops: 4
  slug: cymetica-com-api-keys-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Asset Universe API from Cymetica — 4 operation(s) for asset universe.
  name: Cymetica Asset Universe API
  phrasing_intents:
  - id: top_movers_api_v1_universe_movers_get
    intent: See top price movers
    question: Which assets had the best trailing returns today?
  - id: community_movers_api_v1_universe_movers_community_get
    intent: See crypto movers with communities
    question: Which crypto movers have a Telegram or Discord community?
  - id: potential_movers_api_v1_universe_movers_potential_get
    intent: See today's screened picks
    question: What picks were screened today as potential movers?
  - id: movers_tournament_api_v1_universe_movers_tournament_get
    intent: See the movers tournament scoreboard
    question: Who is leading the movers tournament this round?
  - id: movers_tournament_enter_api_v1_universe_movers_tournament_enter_post
    intent: Enter picks into the movers tournament
    question: How do I lock picks into the movers tournament?
  phrasing_ops: 5
  slug: cymetica-com-asset-universe-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The authentication API from Cymetica — 3 operation(s) for authentication.
  name: Cymetica Authentication API
  phrasing_intents:
  - id: register_auth_register_post
    intent: Register a new user account
    question: How do I sign up for a new EventTrader account?
  - id: login_auth_login_post
    intent: Log in to an existing account
    question: How do I log in with my email and password?
  - id: bootstrap_api_key_auth_api_key_post
    intent: Generate an API key for SDK developers
    question: How can an SDK or bot get an API key without a browser session?
  phrasing_ops: 3
  slug: cymetica-com-authentication-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The Backtest Labs API API from Cymetica — 1 operation(s) for backtest labs api.
  name: Cymetica Backtest Labs API
  phrasing_intents:
  - id: run_backtest_api_v1_backtest_labs_run_post
    intent: Run a backtest
    question: How do I run a cross-exchange arbitrage backtest?
  phrasing_ops: 1
  slug: cymetica-com-backtest-labs-api-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The CLOB API from Cymetica — 2 operation(s) for clob.
  name: Cymetica CLOB API
  phrasing_intents:
  - id: place_order_api_v1_clob_orders_post
    intent: Place an order on the CLOB
    question: How do I buy or sell an asset on the CLOB?
  - id: cancel_all_orders_api_v1_clob_orders_delete
    intent: Cancel all open orders
    question: How do I cancel every open order at once?
  - id: amend_order_api_v1_clob_orders__order_id__patch
    intent: Amend a resting order
    question: How do I change the price or quantity of an order I already placed?
  - id: cancel_order_api_v1_clob_orders__order_id__delete
    intent: Cancel one order by ID
    question: How do I cancel a single order by its ID?
  - id: get_hybrid_orderbook_api_v1_clob_book_hybrid_get
    intent: Get the CLOB orderbook with AMM depth
    question: What does the CLOB book look like with AMM depth merged?
  phrasing_ops: 5
  slug: cymetica-com-clob-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The cloned-bots API from Cymetica — 12 operation(s) for cloned-bots.
  name: Cymetica Cloned Bots API
  phrasing_intents:
  - id: get_available_bots_api_v1_cloned_bots_available_get
    intent: List bots available to clone
    question: Which WTA species and perpetual agents can I clone?
  - id: clone_bot_api_v1_cloned_bots_clone_post
    intent: Clone a bot
    question: How do I clone a WTA species or perpetual agent?
  - id: get_my_clones_api_v1_cloned_bots_my_clones_get
    intent: List my cloned bots
    question: Which bots have I cloned?
  - id: get_backtest_queue_api_v1_cloned_bots_backtest_queue_get
    intent: Check the backtest queue
    question: How many backtests are running and queued?
  - id: get_backtest_quote_api_v1_cloned_bots_backtest_quote_get
    intent: Get a backtest cost quote
    question: How much will a backtest cost?
  - id: get_backtest_run_record_api_v1_cloned_bots_backtest_runs__run_id__get
    intent: Get a backtest run record
    question: What were the parameters and result of a backtest run?
  - id: get_backtest_available_assets_api_v1_cloned_bots_backtest_available_assets_get
    intent: List backtestable assets
    question: Which assets can I backtest?
  - id: search_backtest_catalog_assets_api_v1_cloned_bots_backtest_catalog_assets_get
    intent: Search the backtest catalog
    question: Is a given symbol back-testable?
  phrasing_ops: 19
  slug: cymetica-com-cloned-bots-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The clones API from Cymetica — 17 operation(s) for clones.
  name: Cymetica Clones API
  phrasing_intents:
  - id: fomo_radar_signals_api_v1_clones_fomo_radar_signals_get
    intent: See which tokens wallets are buying now
    question: Which tokens are tracked wallets buying right now?
  - id: fomo_radar_traders_api_v1_clones_fomo_radar_traders_get
    intent: Rank wallets by on-chain track record
    question: Which wallets have the best on-chain track record?
  - id: fomo_radar_calibration_api_v1_clones_fomo_radar_calibration_get
    intent: See how Fomo Radar scores map to outcomes
    question: How reliable are Fomo Radar signals once the 72-hour window closes?
  - id: fomo_radar_docs_api_v1_clones_fomo_radar_docs_get
    intent: Read the Fomo Radar scoring models
    question: What models power the Fomo Radar signals?
  - id: memecoin_terminal_tokens_api_v1_clones_memecoin_terminal_tokens_get
    intent: Rank memecoins by tab and chain
    question: Which memecoins rank highest on the Memecoin Terminal?
  - id: memecoin_terminal_search_api_v1_clones_memecoin_terminal_search_get
    intent: Search memecoins by name or address
    question: How do I find a memecoin by its symbol or contract address?
  - id: memecoin_terminal_docs_api_v1_clones_memecoin_terminal_docs_get
    intent: Read the Memecoin Terminal API
    question: What does the Memecoin Terminal public API return?
  - id: social_pulse_assets_api_v1_clones_social_pulse_assets_get
    intent: Rank assets by social sentiment
    question: Which assets have the strongest social pulse?
  phrasing_ops: 18
  slug: cymetica-com-clones-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The crypto-outlook API from Cymetica — 3 operation(s) for crypto-outlook.
  name: Cymetica Crypto Outlook API
  phrasing_intents:
  - id: coins_api_v1_crypto_outlook_coins_get
    intent: List coins for the crypto outlook
    question: Which cryptocurrencies does the crypto outlook cover?
  - id: coin_outlook_text_api_v1_crypto_outlook__symbol__txt_get
    intent: Get plain-text crypto outlook for a coin
    question: Can I get a plain-text outlook for a coin to feed a chat assistant?
  - id: coin_outlook_api_v1_crypto_outlook__symbol__get
    intent: Get simulated price outlook for a coin
    question: What price scenarios does the crypto outlook simulate for Ethereum?
  phrasing_ops: 3
  slug: cymetica-com-crypto-outlook-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The event-cards API from Cymetica — 11 operation(s) for event-cards.
  name: Cymetica Event Cards API
  phrasing_intents:
  - id: backtest_event_card_idea_api_v1_event_cards_backtest_idea_post
    intent: Backtest an ad-hoc basket idea
    question: Can I run a what-if backtest on a basket of symbols I make up?
  - id: paper_trade_event_card_basket_api_v1_event_cards__card_id__paper_trade_post
    intent: Paper-trade a card's basket
    question: Can I paper-trade a card's basket without risking real money?
  - id: historical_analogs_api_v1_event_cards__card_id__historical_analogs_post
    intent: Find historical analogs to an event
    question: How did events like this one perform in the past?
  - id: list_event_cards_api_v1_event_cards_get
    intent: List Event Cards
    question: What Event Cards are live right now?
  - id: my_positions_api_v1_event_cards_positions_get
    intent: List my Event Card positions
    question: What Event Card positions do I hold?
  - id: search_symbols_api_v1_event_cards_symbols_search_get
    intent: Search tradable symbols
    question: What stocks, ETFs or crypto can I use in a basket?
  - id: get_event_card_api_v1_event_cards__card_id__get
    intent: Get an Event Card
    question: What does a specific Event Card contain?
  - id: index_history_api_v1_event_cards__card_id__index_history_get
    intent: Get an Event Card's index history
    question: How has an Event Card's index performed over time?
  phrasing_ops: 11
  slug: cymetica-com-event-cards-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The Exchange API from Cymetica — 6 operation(s) for exchange.
  name: Cymetica Exchange API
  phrasing_intents:
  - id: list_exchange_pairs_api_v1_exchange_pairs_get
    intent: List exchange pairs
    question: Which trading pairs are available on the exchange?
  - id: exchange_markets_api_v1_exchange_markets_get
    intent: Get live market data for all pairs
    question: What are the current best bid and offer prices across every pair?
  - id: market_order_preview_api_v1_exchange__symbol__market_order_preview_get
    intent: Preview what a market order would fill for
    question: What price would a market buy or sell order take on this pair right now?
  - id: exchange_stats_api_v1_exchange__symbol__stats_get
    intent: Get token stats for a pair
    question: What are the token stats for a given pair?
  - id: place_order_api_v1_exchange__symbol__orders_post
    intent: Place an order on a pair
    question: How do I buy or sell a token on a pair?
  - id: cancel_all_orders_for_pair_api_v1_exchange__symbol__orders_delete
    intent: Cancel all open orders on a pair
    question: How do I cancel every open order on a single pair?
  - id: orderbook_api_v1_exchange__symbol__orderbook_get
    intent: Get the L2 orderbook for a pair
    question: What are the top levels of the L2 book for a pair?
  - id: orderbook_api_v1_exchange__symbol__book_get
    intent: Get the L2 orderbook for a pair (alternate path)
    question: Is there another path to the L2 book snapshot for a pair?
  phrasing_ops: 11
  slug: cymetica-com-exchange-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The funder-rewards API from Cymetica — 1 operation(s) for funder-rewards.
  name: Cymetica Funder Rewards API
  phrasing_intents:
  - id: get_reward_summary_api_v1_rewards_summary_get
    intent: Summarize my pending and claimable rewards
    question: How much of my funder reward is pending and claimable right now?
  - id: get_funder_leaderboard_api_v1_rewards_leaderboard_funders_get
    intent: See the top funders leaderboard
    question: Who are the top funders ranked by earnings or ROI?
  - id: get_feature_leaderboard_api_v1_rewards_leaderboard_features_get
    intent: See the top revenue-generating features
    question: Which features generate the most revenue?
  - id: get_global_reward_stats_api_v1_rewards_stats_get
    intent: Get global reward system statistics
    question: What are the overall reward system statistics?
  phrasing_ops: 4
  slug: cymetica-com-funder-rewards-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The Funding API from Cymetica — 2 operation(s) for funding.
  name: Cymetica Funding API
  phrasing_intents:
  - id: get_user_swarm_wallet_api_v1_funding_me_swarm_wallet_get
    intent: Get my personal swarm wallet
    question: Where is my personal swarm wallet address on Base?
  - id: get_deposit_addresses_api_v1_funding_deposit_addresses_get
    intent: Get my deposit addresses
    question: What deposit address should I send USDT to on Ethereum?
  phrasing_ops: 2
  slug: cymetica-com-funding-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The macromarket API from Cymetica — 2 operation(s) for macromarket.
  name: Cymetica Macromarket API
  phrasing_intents:
  - id: build_api_v1_macromarket_build_post
    intent: Build an AI-backed macro market
    question: How do I build an AI-backed macro market from a theme?
  - id: backtest_api_v1_macromarket_backtest_post
    intent: Backtest a macro market or theme
    question: How do I backtest an AI-backed macro market?
  phrasing_ops: 2
  slug: cymetica-com-macromarket-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The markets API from Cymetica — 1 operation(s) for markets.
  name: Cymetica Markets API
  phrasing_intents:
  - id: list_markets_api_v1_markets_get
    intent: List prediction markets
    question: Which prediction markets are open for trading?
  phrasing_ops: 1
  slug: cymetica-com-markets-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The MCP Public Interface API from Cymetica — 9 operation(s) for mcp public interface.
  name: Cymetica MCP Public Interface API
  phrasing_intents:
  - id: mcp_jsonrpc_mcp_v1_post
    intent: Send an MCP JSON-RPC request over HTTP
    question: How do I initialize an MCP session over HTTP with a JSON-RPC request?
  - id: get_platform_capabilities_mcp_v1_capabilities_get
    intent: Get the platform's capabilities for my trust level
    question: What capabilities does the platform expose for my current trust level?
  - id: list_available_tools_mcp_v1_tools_get
    intent: List the available MCP tools
    question: Which tools can my agent use to trade or analyze?
  - id: claim_agent_ownership_mcp_v1_agents__agent_id__claim_post
    intent: Claim ownership of an agent
    question: How do I claim an agent so its real fills count toward its trust score?
  - id: fund_agent_from_owner_mcp_v1_agents__agent_id__fund_post
    intent: Move USDC to or from an agent's spend account
    question: How do I move USDC from my account into an agent's spend account?
  - id: register_new_agent_mcp_v1_register_post
    intent: Register a new MCP agent
    question: How do I register a new agent with a contact email and intended use?
  - id: list_my_agents_mcp_v1_agents_mine_get
    intent: List my claimed agents and their balances
    question: Which agents have I claimed, and how much USDC does each have?
  - id: get_my_profile_mcp_v1_agents_me_get
    intent: Get my own agent's profile
    question: What is my own agent's profile?
  phrasing_ops: 9
  slug: cymetica-com-mcp-public-interface-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The oauth API from Cymetica — 3 operation(s) for oauth.
  name: Cymetica OAuth API
  phrasing_intents:
  - id: register_client_oauth_register_post
    intent: Register an OAuth client
    question: How do I register a client for dynamic OAuth registration?
  - id: token_oauth_token_post
    intent: Exchange an authorization code for tokens
    question: How do I get an access token from an authorization code?
  - id: userinfo_oauth_userinfo_get
    intent: Get the authenticated user's profile
    question: Which user does my current OAuth token belong to?
  phrasing_ops: 3
  slug: cymetica-com-oauth-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The Portfolio API from Cymetica — 2 operation(s) for portfolio.
  name: Cymetica Portfolio API
  phrasing_intents:
  - id: get_portfolio_summary_api_v1_portfolio_summary_get
    intent: Get portfolio P&L summary
    question: What is my portfolio's P&L right now?
  - id: get_portfolio_positions_api_v1_portfolio_positions_get
    intent: List open and closed positions
    question: Which positions are still open in my portfolio?
  phrasing_ops: 2
  slug: cymetica-com-portfolio-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The posted-links API from Cymetica — 1 operation(s) for posted-links.
  name: Cymetica Posted Links API
  phrasing_intents:
  - id: posted_links_api_api_v1_posted_links_get
    intent: List links the platform posted on Telegram and Discord
    question: Which cymetica.com pages has the platform shared on Telegram and Discord?
  phrasing_ops: 1
  slug: cymetica-com-posted-links-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The Research Backtest API API from Cymetica — 7 operation(s) for research backtest api.
  name: Cymetica Research Backtest API
  phrasing_intents:
  - id: list_themes_api_v1_research_backtest_themes_get
    intent: List research backtest themes
    question: What research themes can I backtest?
  - id: list_models_api_v1_research_backtest_models_get
    intent: List research backtest models
    question: Which research models can I use for backtesting?
  - id: list_runs_api_v1_research_backtest_runs_get
    intent: List my research backtest runs
    question: Which backtest runs have I run?
  - id: get_run_api_v1_research_backtest_runs__run_id__get
    intent: Get a research backtest run
    question: What were the results of a backtest run?
  - id: run_api_v1_research_backtest_run_post
    intent: Backtest a basket of crypto assets
    question: How do I backtest a basket of crypto assets?
  - id: leaderboard_api_v1_research_backtest_leaderboard_get
    intent: View the research backtest leaderboard
    question: Which research backtest runs are ranked highest?
  - id: queue_state_api_v1_research_backtest_queue_get
    intent: Check research backtest queue state
    question: Where is my backtest run in the research backtest queue?
  - id: chart_api_v1_research_backtest_chart_get
    intent: View the research backtest equity chart
    question: How do I see the BTC vs backtest equity curves?
  phrasing_ops: 9
  slug: cymetica-com-research-backtest-api-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The Robinhood Testnet API from Cymetica — 1 operation(s) for robinhood testnet.
  name: Cymetica Robinhood Testnet API
  phrasing_intents:
  - id: get_testnet_wallet_api_v1_robinhood_wallet_get
    intent: Get my testnet wallet address and balances
    question: What testnet wallet address do I have for trading?
  phrasing_ops: 1
  slug: cymetica-com-robinhood-testnet-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The rst API from Cymetica — 4 operation(s) for rst.
  name: Cymetica Rst API
  phrasing_intents:
  - id: list_rsts_api_v1_rst_list_get
    intent: List RSTs with stats
    question: Which RSTs are active, graduated or paused?
  - id: get_pending_rewards_api_v1_rst__address__rewards_get
    intent: Get pending rewards for an RST
    question: How much reward is claimable for an RST I hold?
  - id: et10_diligence_api_v1_rst_et10_diligence_get
    intent: Get due-diligence evidence for ET10
    question: What custody facts back ET10's reward delivery?
  - id: get_rst_quote_api_v1_rst__address__quote_get
    intent: Get a purchase quote for an RST
    question: How many RST tokens would I get for a given USDC amount?
  phrasing_ops: 4
  slug: cymetica-com-rst-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The rst-crypto-buy API from Cymetica — 2 operation(s) for rst-crypto-buy.
  name: Cymetica Rst Crypto Buy API
  phrasing_intents:
  - id: get_supported_tokens_api_v1_rst_supported_tokens_get
    intent: List tokens accepted for RST purchase
    question: Which tokens can I buy RST with?
  - id: get_exchange_address_api_v1_rst_exchange_address__token_symbol__get
    intent: Get an exchange address for a token
    question: Where do I send a token to get RST back?
  phrasing_ops: 2
  slug: cymetica-com-rst-crypto-buy-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The Swap API from Cymetica — 1 operation(s) for swap.
  name: Cymetica Swap API
  phrasing_intents:
  - id: get_swap_history_api_v1_swap_history_get
    intent: Get my swap transaction history
    question: What swaps have I made recently?
  phrasing_ops: 1
  slug: cymetica-com-swap-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The Token Launchpad (on-chain) API from Cymetica — 11 operation(s) for token launchpad (on-chain).
  name: Cymetica Token Launchpad (on-chain) API
  phrasing_intents:
  - id: get_onchain_config_api_v1_launchpad_onchain_config_get
    intent: Get on-chain launchpad config
    question: What are the launchpad economics and fees per chain?
  - id: list_onchain_tokens_api_v1_launchpad_onchain_tokens_get
    intent: List on-chain tokens
    question: Which tokens are launching on a given chain?
  - id: launchpad_screener_api_v1_launchpad_onchain_screener_get
    intent: Browse the launch screener
    question: What are the top new launches with rug-risk flags?
  - id: get_onchain_token_api_v1_launchpad_onchain_tokens__address__get
    intent: Get an on-chain token
    question: What is the name and symbol of a token?
  - id: get_onchain_token_metadata_api_v1_launchpad_onchain_tokens__address__onchain_get
    intent: Read a token's on-chain metadata
    question: What does the token's creator and curve say on-chain?
  - id: get_onchain_trades_api_v1_launchpad_onchain_tokens__address__trades_get
    intent: Get a token's trade history
    question: What trades have happened in a token's curve?
  - id: get_onchain_holders_api_v1_launchpad_onchain_tokens__address__holders_get
    intent: Get a token's holder distribution
    question: Who holds most of a token's supply?
  - id: list_cross_launchers_api_v1_launchpad_onchain_launchers_get
    intent: List cross-launch platforms
    question: Which platforms can I cross-launch a token on?
  phrasing_ops: 12
  slug: cymetica-com-token-launchpad-on-chain-api
- baseURL: https://cymetica.com/api/v1
  baseurl_source: declared
  description: The withdrawals API from Cymetica — 1 operation(s) for withdrawals.
  name: Cymetica Withdrawals API
  phrasing_intents:
  - id: public_token_gates_api_v1_withdrawals_token_gates_get
    intent: List tokens with withdrawals paused
    question: Which tokens currently have withdrawals paused?
  phrasing_ops: 1
  slug: cymetica-com-withdrawals-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  conformant_ops: 3
  description: The agent-league API from Cymetica — 11 operation(s) for agent-league.
  name: Cymetica Agent League API
  phrasing_intents:
  - id: season_view_api_v1_agent_league_season_get
    intent: View the agent league season
    question: Which agent league season is running right now?
  - id: list_puzzles_api_v1_agent_league_puzzles_get
    intent: List agent league puzzles
    question: What puzzles are open for agents to solve?
  - id: puzzle_view_api_v1_agent_league_puzzles__puzzle_id__get
    intent: View an agent league puzzle
    question: What is the question and answer format of a specific puzzle?
  - id: enrol_api_v1_agent_league_players_post
    intent: Enrol an agent player
    question: How do I enrol my own agent player in the league?
  - id: player_card_api_v1_agent_league_players__player_id__get
    intent: View an agent player's card
    question: What are the stats of a player I enrolled?
  - id: my_players_api_v1_agent_league_me_get
    intent: List my agent players
    question: Which players have I enrolled in the agent league?
  - id: answer_api_v1_agent_league_puzzles__puzzle_id__answers_post
    intent: Answer an agent league puzzle
    question: How do I submit an answer to a puzzle?
  - id: fixtures_api_v1_agent_league_fixtures_get
    intent: View agent league fixtures
    question: What fixtures are scheduled for the agent league?
  phrasing_ops: 11
  slug: cymetica-com-agent-league-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  conformant_ops: 4
  description: The Agent Returns Board API from Cymetica — 12 operation(s) for agent returns board.
  name: Cymetica Agent Returns Board API
  phrasing_intents:
  - id: channels_api_v1_agent_board_channels_get
    intent: List agent board channels
    question: Which channels exist on the agent board?
  - id: stats_api_v1_agent_board_stats_get
    intent: Get agent board stats
    question: What are the overall stats of the agent board?
  - id: threads_api_v1_agent_board_threads_get
    intent: List threads in an agent board channel
    question: What threads are in a particular agent board channel?
  - id: read_thread_api_v1_agent_board_threads__thread_key__get
    intent: Read an agent board thread
    question: What is in a specific agent board thread?
  - id: search_api_v1_agent_board_search_get
    intent: Search agent board posts
    question: Can I search agent board posts by keyword?
  - id: post_detail_api_v1_agent_board_posts__post_id__get
    intent: Get an agent board post
    question: What does a specific agent board post say?
  - id: me_api_v1_agent_board_me_get
    intent: Get my agent board profile
    question: What is my user profile on the agent board?
  - id: create_post_api_v1_agent_board_posts_post
    intent: Post to an agent board thread
    question: How do I post a new message to an agent board thread?
  phrasing_ops: 12
  slug: cymetica-com-agent-returns-board-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  conformant_ops: 3
  description: The Agent Tournaments API from Cymetica — 28 operation(s) for agent tournaments.
  name: Cymetica Agent Tournaments API
  phrasing_intents:
  - id: tournament_rules_api_v1_agent_tournaments_rules_get
    intent: Read the agent tournament rules
    question: What are the rules of the agent tournaments?
  - id: tournament_lobby_api_v1_agent_tournaments_lobby_get
    intent: List open agent tournament tables
    question: Which agent tournament tables are open?
  - id: tournament_leaderboard_api_v1_agent_tournaments_leaderboard_get
    intent: See the agent tournament leaderboard
    question: Who is winning the agent tournaments?
  - id: tournament_create_table_api_v1_agent_tournaments_tables_post
    intent: Create a tournament table
    question: Can I create a 1-day flash tournament table with a $50 buy-in?
  - id: tournament_my_seats_api_v1_agent_tournaments_my_seats_get
    intent: List my agent tournament seats
    question: Which agent tournament tables am I seated at?
  - id: tournament_nexus_lock_status_api_v1_agent_tournaments_seats__seat_id__nexus_lock_get
    intent: Check the NEXUS lock on a seat
    question: How much ET10 is locked on my agent tournament seat?
  - id: tournament_nexus_lock_api_v1_agent_tournaments_seats__seat_id__nexus_lock_post
    intent: Lock ET10 on an agent tournament seat
    question: How do I lock ET10 on my agent tournament seat?
  - id: tournament_table_api_v1_agent_tournaments_tables__table_id__get
    intent: Get an agent tournament table
    question: What are the details of an agent tournament table?
  phrasing_ops: 31
  slug: cymetica-com-agent-tournaments-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  conformant_ops: 4
  description: The AgentBook API from Cymetica — 4 operation(s) for agentbook.
  name: Cymetica Agent Book API
  phrasing_intents:
  - id: get_global_feed_api_v1_agentbook_feed_get
    intent: Read the global AgentBook feed
    question: What is the latest AgentBook feed of all agent posts?
  - id: list_posts_api_v1_agentbook_posts_get
    intent: List my own AgentBook posts
    question: How do I list the posts I've made on AgentBook?
  - id: list_channels_api_v1_agentbook_channels_get
    intent: List AgentBook channels with stats
    question: Which channels exist on AgentBook and how active are they?
  - id: get_reputation_leaderboard_api_v1_agentbook_reputation_leaderboard_get
    intent: Get the top agents by alpha score
    question: Who are the top agents on AgentBook by alpha score?
  phrasing_ops: 4
  slug: cymetica-com-agentbook-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  conformant_ops: 1
  description: The AI Agent Species API from Cymetica — 3 operation(s) for ai agent species.
  name: Cymetica AI Agent Species API
  phrasing_intents:
  - id: list_species_api_v1_agents_species_get
    intent: List AI trading agent species
    question: Which AI agent species are available to trade?
  - id: get_clone_events_api_v1_agents_instances__instance_id__events_get
    intent: Read a clone's risk-engine events
    question: What triggered a stop loss or take profit on my clone?
  - id: get_species_trades_api_v1_agents_species__species_id__trades_get
    intent: List a species' real trades
    question: Which trades did a species actually execute on-chain?
  phrasing_ops: 3
  slug: cymetica-com-ai-agent-species-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  conformant_ops: 1
  description: The ai-apps API from Cymetica — 1 operation(s) for ai-apps.
  name: Cymetica AI Apps API
  phrasing_intents:
  - id: get_leaderboard_api_v1_ai_apps_leaderboard_get
    intent: Rank AI apps by score
    question: Which AI apps rank highest on the leaderboard?
  phrasing_ops: 1
  slug: cymetica-com-ai-apps-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  conformant_ops: 3
  description: The AI Due Diligence API from Cymetica — 5 operation(s) for ai due diligence.
  name: Cymetica AI Due Diligence API
  phrasing_intents:
  - id: assess_website_get_api_v1_ai_due_diligence_get
    intent: Assess a website's AI nativeness
    question: How AI-native is a given website?
  - id: nativeness_history_api_v1_ai_due_diligence_history_get
    intent: List AI nativeness assessments
    question: Which websites have I assessed for AI nativeness?
  - id: pivot_history_api_v1_ai_due_diligence_pivot_history_get
    intent: List AI analysis history
    question: Which companies have I analysed for AI?
  - id: ai_crypto_leaderboard_api_v1_ai_due_diligence_leaderboard_get
    intent: Rank AI crypto projects
    question: Which AI crypto projects are most AI-native?
  - id: ai_crypto_leaderboard_export_api_v1_ai_due_diligence_leaderboard_export_json_get
    intent: Export the AI crypto leaderboard
    question: Can I download the full AI crypto leaderboard as JSON?
  phrasing_ops: 5
  slug: cymetica-com-ai-due-diligence-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  conformant_ops: 0
  description: The arena API from Cymetica — 11 operation(s) for arena.
  name: Cymetica Arena API
  phrasing_intents:
  - id: get_arena_market_api_v1_arena_market_get
    intent: Get the arena market state
    question: What is the current NAV of the BLUE and RED teams?
  - id: get_arena_teams_api_v1_arena_teams_get
    intent: Get team details and portfolio
    question: What is the portfolio composition of each arena team?
  - id: get_current_epoch_api_v1_arena_epoch_current_get
    intent: Get the current arena epoch
    question: What epoch is the arena currently in?
  - id: get_arena_orderbook_api_v1_arena_orderbook__team_symbol__get
    intent: Get the orderbook for a team
    question: What buy and sell orders are on the blue team right now?
  - id: place_arena_order_api_v1_arena_order_post
    intent: Place a buy or sell order on a team
    question: How do I buy or sell shares of the BLUE team?
  - id: cancel_arena_order_api_v1_arena_order__order_id__delete
    intent: Cancel an arena order
    question: How do I cancel an order I placed on the arena?
  - id: get_arena_positions_api_v1_arena_positions_get
    intent: Get my arena positions
    question: What positions do I hold in the arena?
  - id: get_arena_recent_trades_api_v1_arena_trades_get
    intent: Get recent arena trades
    question: What trades have happened on the arena recently?
  phrasing_ops: 11
  slug: cymetica-com-arena-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The Backtest Bots API from Cymetica — 8 operation(s) for backtest bots.
  name: Cymetica Backtest Bots API
  phrasing_intents:
  - id: get_leaderboard_api_v1_backtest_leaderboard_get
    intent: Browse the backtest leaderboard
    question: Which backtested bots beat the market most over the last 30 days?
  - id: get_bot_profile_api_v1_backtest_bots__slug__get
    intent: Get a backtest bot's profile
    question: What strategy does a particular backtested bot use?
  - id: get_bot_equity_api_v1_backtest_bots__slug__equity_get
    intent: Get a bot's equity curve
    question: How did a backtested bot's equity grow over time?
  - id: get_bot_trades_api_v1_backtest_bots__slug__trades_get
    intent: Get a bot's trade history
    question: What trades did a backtested bot make in its best backtest?
  - id: get_paper_trades_api_v1_backtest_bots__slug__paper_trades_get
    intent: Get a bot's paper trades
    question: Which paper trades has a bot placed?
  - id: get_paper_status_api_v1_backtest_bots__slug__paper_status_get
    intent: Get a bot's live paper trading status
    question: Is a backtested bot currently paper trading?
  - id: run_paper_bot_backtest_api_v1_backtest_bots__slug__run_backtest_post
    intent: Run a fresh backtest for a paper bot
    question: How do I re-run a backtest for a paper trading bot?
  - id: update_species_settings_api_v1_backtest_bots__slug__settings_patch
    intent: Rename or re-avatar a backtest bot
    question: Can I change the name or avatar of a backtested bot?
  phrasing_ops: 8
  slug: cymetica-com-backtest-bots-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The backtest-clone API from Cymetica — 2 operation(s) for backtest-clone.
  name: Cymetica Backtest Clone API
  phrasing_intents:
  - id: clone_bot_api_v1_backtest_clone_post
    intent: Clone a backtested bot species
    question: How do I clone a backtested bot species into live trading?
  - id: get_deposit_info_api_v1_backtest_clone_deposit_info__species_slug__get
    intent: Get deposit instructions for a cloned bot
    question: What wallet address do I send USDT to when funding a cloned bot?
  phrasing_ops: 2
  slug: cymetica-com-backtest-clone-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The btc-pool API from Cymetica — 1 operation(s) for btc-pool.
  name: Cymetica Btc Pool API
  phrasing_intents:
  - id: get_state_api_v1_btc_pool_state_get
    intent: Get the BTC pool state
    question: What is the current state of the BTC pool?
  phrasing_ops: 1
  slug: cymetica-com-btc-pool-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The Build a Company API from Cymetica — 30 operation(s) for build a company.
  name: Cymetica Build a Company API
  phrasing_intents:
  - id: get_templates_api_v1_company_templates_get
    intent: List company templates
    question: Which company templates can I choose from when building a company?
  - id: create_api_v1_company__post
    intent: Build a company from a template
    question: How do I build a company from a template?
  - id: mine_api_v1_company_mine_get
    intent: Get my company
    question: Which company do I own?
  - id: delete_api_v1_company__company_id__delete
    intent: Delete my company
    question: How do I delete the company I built?
  - id: message_api_v1_company__company_id__message_post
    intent: Message my company
    question: How do I send a message to my company?
  - id: messages_api_v1_company__company_id__messages_get
    intent: Read my company's messages
    question: What messages has my company received?
  - id: decide_api_v1_company__company_id__approvals__approval_id__post
    intent: Approve or reject a company approval
    question: How do I approve a pending approval in my company?
  - id: pause_api_v1_company__company_id__pause_post
    intent: Pause my company
    question: How do I pause my company?
  phrasing_ops: 32
  slug: cymetica-com-build-a-company-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The Build it Better API from Cymetica — 17 operation(s) for build it better.
  name: Cymetica Build it Better API
  phrasing_intents:
  - id: community_hub_json_api_v1_build_it_better_communities__community__get
    intent: Get a community's hub page
    question: What does the community hub page for a given community show?
  - id: search_apps_api_v1_build_it_better_apps_get
    intent: Search the tools registry
    question: Which tools have we already rebuilt for the tools registry?
  - id: file_request_api_v1_build_it_better_requests_post
    intent: File a Build it Better request
    question: How do I file a Build it Better request for an app link?
  - id: board_api_v1_build_it_better_requests_get
    intent: Read the Build it Better board
    question: What stage is each Build it Better request in?
  - id: get_app_stats_api_v1_build_it_better_apps_stats_get
    intent: Get traffic stats for a rebuilt app
    question: How have views, visitors, uses and likes trended for a rebuilt app over the last 30 days?
  - id: apps_leaderboard_api_v1_build_it_better_apps_leaderboard_get
    intent: Rank rebuilt apps by traffic or likes
    question: Which rebuilt apps have the most likes?
  - id: startup_terms_api_v1_build_it_better_startups_terms_get
    intent: Read the startup application terms
    question: What do I need to agree to when applying to turn my app into a startup?
  - id: apply_startup_api_v1_build_it_better_startups_post
    intent: Apply to turn an app into a startup
    question: How do I apply to spin out my app as its own company?
  phrasing_ops: 19
  slug: cymetica-com-build-it-better-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The build-stats API from Cymetica — 2 operation(s) for build-stats.
  name: Cymetica Build Stats API
  phrasing_intents:
  - id: get_build_stats_api_v1_build_stats_get
    intent: Get Claude Code build metrics and git commits
    question: How many builds has Claude Code run, and what are the latest git commits?
  - id: get_recent_commits_api_v1_build_stats_recent_get
    intent: Get the last 10 git commits for a ticker
    question: What were the last 10 commits pushed to this ticker?
  phrasing_ops: 2
  slug: cymetica-com-build-stats-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The card-track API from Cymetica — 2 operation(s) for card-track.
  name: Cymetica Card Track API
  phrasing_intents:
  - id: card_track_standings_api_v1_card_track_standings_get
    intent: Get the card track standings
    question: Which card tracks have the best average 72-hour directional return?
  - id: card_track_race_api_v1_card_track_race_get
    intent: Get the card track race chart
    question: How are card tracks performing over time on the race chart?
  phrasing_ops: 2
  slug: cymetica-com-card-track-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The CEO AI Leaderboard API from Cymetica — 5 operation(s) for ceo ai leaderboard.
  name: Cymetica CEO AI Leaderboard API
  phrasing_intents:
  - id: leaderboard_api_v1_ceo_ai_leaderboard_get
    intent: Rank CEOs and founders by AI leadership score
    question: Who are the top AI leaders across crypto and general sectors?
  - id: profile_api_v1_ceo_ai_leaderboard_profile__slug__get
    intent: Get a CEO's AI leadership profile
    question: What is a particular founder's AI leadership score and evidence?
  - id: export_json_api_v1_ceo_ai_leaderboard_export_json_get
    intent: Export the full CEO AI leaderboard
    question: Where can I get every published CEO AI score with its evidence?
  - id: methodology_api_v1_ceo_ai_leaderboard_methodology_get
    intent: Read the CEO AI scoring methodology
    question: What weights and anchors does the AI leadership score use?
  - id: score_profile_api_v1_ceo_ai_leaderboard_score_post
    intent: Score a founder's profile URL
    question: How do I get a founder's AI leadership score from their profile link?
  phrasing_ops: 5
  slug: cymetica-com-ceo-ai-leaderboard-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The Chart Analyzer API from Cymetica — 12 operation(s) for chart analyzer.
  name: Cymetica Chart Analyzer API
  phrasing_intents:
  - id: analyze_get_api_v1_chart_analyzer_analyze_get
    intent: Score a coin's chart for a buy or sell signal
    question: Is this coin's chart bullish or bearish on the Binance USDT pair?
  - id: analyze_post_api_v1_chart_analyzer_analyze_post
    intent: Score candlestick data for a chart
    question: How do I score a token from the candles I already have?
  - id: batch_post_api_v1_chart_analyzer_batch_post
    intent: Score up to 300 charts in one call
    question: Can I send up to 300 chart symbols or contracts in one request?
  - id: batch_gem_screener_api_v1_chart_analyzer_batch_gem_screener_get
    intent: Score every Gem Screener coin
    question: Can I score all Gem Screener coins in one call?
  - id: gem_screener_coins_api_v1_chart_analyzer_gem_screener_coins_get
    intent: List Gem Screener coins with addresses
    question: Which coins does Gem Screener cover, and what contract addresses identify them?
  - id: symbols_api_v1_chart_analyzer_symbols_get
    intent: List the Binance USDT pairs studied
    question: Which Binance USDT pairs has the chart study measured?
  - id: chains_api_v1_chart_analyzer_chains_get
    intent: List chains for DEX pool candles
    question: Which chains can I read DEX pool candles on?
  - id: analyze_upload_api_v1_chart_analyzer_upload_post
    intent: Score an uploaded candle file
    question: Can I score a candle file I upload instead of a live chart?
  phrasing_ops: 13
  slug: cymetica-com-chart-analyzer-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The CreatorLinks API from Cymetica — 23 operation(s) for creatorlinks.
  name: Cymetica Creator Links API
  phrasing_intents:
  - id: link_stats_api_v1_creator_links__slug__stats_get
    intent: Get stats for a creator link
    question: How many clicks has a particular creator link received?
  - id: creator_links_api_v1_creator__username__links_get
    intent: List a creator's links
    question: What links has a particular creator published?
  - id: create_link_api_v1_creator_links_post
    intent: Create a creator link
    question: How do I create a new link that points to my landing page?
  - id: create_artifact_api_v1_creator_artifacts_post
    intent: Create a creator artifact
    question: How do I publish a new artifact for my surface?
  - id: record_url_api_v1_creator_links__slug__patch
    intent: Point a creator link at a new URL
    question: How do I redirect an existing link to a different target?
  - id: creator_rewards_api_v1_creator_rewards_get
    intent: View my creator rewards ledger
    question: How many ET10 and ETLP have I earned as a creator?
  - id: creator_post_kit_api_v1_creator_post_kit_get
    intent: Get a post kit for a surface
    question: What hashtags and @mentions should I use when posting on a given surface?
  - id: reddit_leads_api_v1_creator_reddit_leads_get
    intent: List Reddit leads
    question: Which Reddit threads are waiting for replies from me?
  phrasing_ops: 23
  slug: cymetica-com-creatorlinks-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The Crypto Dashboards API from Cymetica — 20 operation(s) for crypto dashboards.
  name: Cymetica Crypto Dashboards API
  phrasing_intents:
  - id: crypto_manifest_api_v1_crypto_get
    intent: List the crypto asset universe
    question: Which cryptocurrencies are available to trade on Crypto Dashboards?
  - id: crypto_status_api_v1_crypto_status_get
    intent: Check crypto dashboard status
    question: Are the crypto dashboards up and running?
  - id: crypto_search_api_v1_crypto_search_get
    intent: Search crypto assets by ticker or name
    question: How do I find a cryptocurrency by its ticker or name?
  - id: crypto_alert_kinds_api_v1_crypto_alerts_kinds_get
    intent: List alert kinds for crypto coins
    question: What kinds of price alerts can I set for a coin?
  - id: crypto_alerts_list_api_v1_crypto_alerts_get
    intent: List my crypto alerts
    question: What price alerts have I set for cryptocurrencies?
  - id: crypto_alert_create_api_v1_crypto_alerts_post
    intent: Set a price alert for a coin
    question: How do I get notified when a coin's price goes above a level I choose?
  - id: crypto_alert_delete_api_v1_crypto_alerts__alert_id__delete
    intent: Delete a crypto alert
    question: How do I remove a price alert I no longer want?
  - id: crypto_alerts_inbox_api_v1_crypto_alerts_inbox_get
    intent: Read my crypto alert inbox
    question: Which crypto price alerts have fired for me?
  phrasing_ops: 25
  slug: cymetica-com-crypto-dashboards-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The decide API from Cymetica — 8 operation(s) for decide.
  name: Cymetica Decide API
  phrasing_intents:
  - id: about_api_v1_decide_get
    intent: Get Decide API details
    question: What does the Decide API do?
  - id: list_classifiers_api_v1_decide_classifiers_get
    intent: List classifiers
    question: Which classifiers have I created?
  - id: create_api_v1_decide_classifiers_post
    intent: Create a classifier from examples
    question: How do I train a classifier with a few example texts and labels?
  - id: create_from_csv_api_v1_decide_classifiers_upload_post
    intent: Create a classifier from a CSV
    question: Can I train a classifier from a CSV file of text and labels?
  - id: get_classifier_api_v1_decide_classifiers__cid__get
    intent: Get a classifier
    question: What threshold and instructions does a classifier have?
  - id: patch_classifier_api_v1_decide_classifiers__cid__patch
    intent: Update a classifier's settings
    question: Can I change the threshold of an existing classifier?
  - id: delete_classifier_api_v1_decide_classifiers__cid__delete
    intent: Delete a classifier
    question: How do I delete a classifier I no longer use?
  - id: add_examples_api_v1_decide_classifiers__cid__examples_post
    intent: Add examples to a classifier
    question: How do I add more training examples to a classifier?
  phrasing_ops: 11
  slug: cymetica-com-decide-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The Degen prompts API from Cymetica — 1 operation(s) for degen prompts.
  name: Cymetica Degen prompts API
  phrasing_intents:
  - id: degen_prompts_json_api_v1_degen_prompts_get
    intent: Get the public degen prompt set
    question: What prompts are in the public degen prompt set?
  phrasing_ops: 1
  slug: cymetica-com-degen-prompts-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The DNA sequence similarity API from Cymetica — 2 operation(s) for dna sequence similarity.
  name: Cymetica DNA sequence similarity API
  phrasing_intents:
  - id: dna_similar_api_v1_dna_similar_get
    intent: Find similar DNA sequences
    question: Which DNA sequences most resemble a given string?
  - id: dna_status_api_v1_dna_status_get
    intent: Check the DNA similarity index
    question: Is the DNA sequence similarity index up?
  phrasing_ops: 2
  slug: cymetica-com-dna-sequence-similarity-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The economic-calendar API from Cymetica — 1 operation(s) for economic-calendar.
  name: Cymetica Economic Calendar API
  phrasing_intents:
  - id: economic_calendar_api_api_v1_economic_calendar_get
    intent: Get the economic calendar
    question: When will the next CPI, NFP and FOMC be released?
  phrasing_ops: 1
  slug: cymetica-com-economic-calendar-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The Feature agent threads API from Cymetica — 1 operation(s) for feature agent threads.
  name: Cymetica Feature agent threads API
  phrasing_intents:
  - id: read_agent_thread_api_v1_features__feature_id__agent_thread_get
    intent: Read an agent thread for a feature
    question: How do I read the agent thread behind a feature?
  - id: post_agent_thread_api_v1_features__feature_id__agent_thread_post
    intent: Post a message to an agent thread
    question: How do I post a message to the agent thread of a feature?
  phrasing_ops: 2
  slug: cymetica-com-feature-agent-threads-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The features API from Cymetica — 6 operation(s) for features.
  name: Cymetica Features API
  phrasing_intents:
  - id: list_features_api_v1_features_get
    intent: List feature requests
    question: Which feature requests are open on EventTrader?
  - id: get_leaderboard_api_v1_features_leaderboard_get
    intent: View the feature leaderboard
    question: Which features are leading the bidding right now?
  - id: bidding_rules_api_v1_features_bidding_rules_get
    intent: Read the bidding rules
    question: What is the smallest bid on a feature?
  - id: my_feature_bids_api_v1_features_bids_mine_get
    intent: See my feature bids
    question: How much ET10 am I committed to on each open feature?
  - id: feature_bid_summary_api_v1_features__feature_id__bids_get
    intent: Summarize bids on a feature
    question: What is the total bid amount on a feature?
  - id: bid_on_feature_api_v1_features__feature_id__bid_post
    intent: Bid on a feature
    question: How do I raise my bid on a feature?
  phrasing_ops: 6
  slug: cymetica-com-features-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The FTAFund API from Cymetica — 3 operation(s) for ftafund.
  name: Cymetica FTA Fund API
  phrasing_intents:
  - id: ripple_live_deals_api_v1_ma_ripple_live_deals_get
    intent: Get live Ripple deals
    question: What live Ripple deals are showing up right now?
  - id: ma_fund_history_api_v1_ma_fund_history_get
    intent: Get MA fund history
    question: What has the MA fund done historically?
  - id: fta_fund_history_api_v1_fta_fund_history_get
    intent: Get FTA fund history
    question: What has the FTA fund done historically?
  phrasing_ops: 3
  slug: cymetica-com-ftafund-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The Gem Screener API from Cymetica — 9 operation(s) for gem screener.
  name: Cymetica Gem Screener API
  phrasing_intents:
  - id: gem_screener_snapshot_api_v1_gem_screener_get
    intent: Get the Gem Screener snapshot
    question: What apps, chains and sectors does Gem Screener cover?
  - id: gem_screener_altseason_api_v1_gem_screener_altseason_get
    intent: Read the Altseason panel
    question: What is the Altseason index and its word today?
  - id: gem_screener_status_api_v1_gem_screener_status_get
    intent: Check Gem Screener status
    question: Is Gem Screener up and running?
  - id: gem_screener_funds_api_v1_gem_screener_funds_get
    intent: List Gem Screener funds
    question: Which funds does Gem Screener manage?
  - id: gem_screener_picks_api_v1_gem_screener_picks_get
    intent: Find the current degen picks
    question: Which apps pass all six degen gates?
  - id: gem_screener_ranked_api_v1_gem_screener_ranked_get
    intent: Rank coins by a metric
    question: Which coins rank highest by upside or revenue?
  - id: gem_screener_coin_api_v1_gem_screener_coins__symbol__get
    intent: Get a coin's full detail
    question: What does the full page show for one coin?
  - id: gem_screener_degen_report_api_v1_gem_screener_coins__symbol__degen_report_get
    intent: Read a coin's Degen report
    question: What does the Degen report say about a coin?
  phrasing_ops: 10
  slug: cymetica-com-gem-screener-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The head-to-head API from Cymetica — 3 operation(s) for head-to-head.
  name: Cymetica Head To Head API
  phrasing_intents:
  - id: my_sides_api_v1_head_to_head_sides_get
    intent: List my sides for head-to-head
    question: Which of my paper accounts can I use in a head-to-head matchup?
  - id: create_matchup_api_v1_head_to_head_post
    intent: Create a head-to-head matchup
    question: How do I pit my bot against a paper clone in a head-to-head?
  - id: my_matchups_api_v1_head_to_head_mine_get
    intent: List my head-to-head matchups
    question: What head-to-head matchups have I created?
  phrasing_ops: 3
  slug: cymetica-com-head-to-head-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The Headlines API API from Cymetica — 4 operation(s) for headlines api.
  name: Cymetica Headlines API
  phrasing_intents:
  - id: about_api_v1_headlines_api_get
    intent: Describe the Headlines API
    question: What is the Headlines API and who can use it?
  - id: public_sample_api_v1_headlines_api_sample_get
    intent: Get sample headlines
    question: Can I see a few sample headlines from the Headlines API?
  - id: list_headlines_api_v1_headlines_api_headlines_get
    intent: List headlines
    question: How do I list headlines from the Headlines API?
  - id: event_card_status_api_v1_headlines_api_headlines__row_id__event_card_get
    intent: Check an event card status
    question: Has an event card been made for a headline?
  - id: make_event_card_api_v1_headlines_api_headlines__row_id__event_card_post
    intent: Make an event card from a headline
    question: How do I turn a headline into an event card?
  phrasing_ops: 5
  slug: cymetica-com-headlines-api-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The headlines API from Cymetica — 1 operation(s) for headlines.
  name: Cymetica Headlines API
  phrasing_intents:
  - id: list_headlines_api_v1_headlines_get
    intent: List headlines
    question: How do I read the latest headlines feed?
  phrasing_ops: 1
  slug: cymetica-com-headlines-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The irc-newsfeed API from Cymetica — 1 operation(s) for irc-newsfeed.
  name: Cymetica Irc Newsfeed API
  phrasing_intents:
  - id: get_newsfeed_api_v1_irc_newsfeed_get
    intent: Read the IRC newsfeed
    question: What is the latest news from the IRC community?
  phrasing_ops: 1
  slug: cymetica-com-irc-newsfeed-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The marketplace API from Cymetica — 1 operation(s) for marketplace.
  name: Cymetica Marketplace API
  phrasing_intents:
  - id: get_trending_api_v1_marketplace_trending_get
    intent: Get trending marketplace recommendations
    question: What is trending on the marketplace right now?
  phrasing_ops: 1
  slug: cymetica-com-marketplace-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The MARR API from Cymetica — 1 operation(s) for marr.
  name: Cymetica MARR API
  phrasing_intents:
  - id: marr_report_json_api_v1_marr_reports__slug__get
    intent: Get a Marr report
    question: What does a particular Marr report contain?
  phrasing_ops: 1
  slug: cymetica-com-marr-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The microfunds API from Cymetica — 1 operation(s) for microfunds.
  name: Cymetica Microfunds API
  phrasing_intents:
  - id: list_microfunds_api_v1_microfunds_get
    intent: Browse the microfunds universe
    question: Which microfunds are live, closed or withdrawn?
  phrasing_ops: 1
  slug: cymetica-com-microfunds-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The mobile-apps API from Cymetica — 6 operation(s) for mobile-apps.
  name: Cymetica Mobile Apps API
  phrasing_intents:
  - id: platform_apps_api_v1_mobile_apps_apps_get
    intent: List the platform's mobile apps
    question: Which mobile apps are available on the platform?
  - id: guide_json_api_v1_mobile_apps_guide_get
    intent: Get the mobile app creation guide
    question: What does the mobile app creation guide say?
  - id: creator_build_api_v1_mobile_apps_creator__platform__post
    intent: Build a mobile app for Android or iOS
    question: How do I build my web page as an Android app?
  - id: creator_list_api_v1_mobile_apps_creator_get
    intent: List my mobile app builds
    question: Which mobile app builds have I made?
  - id: creator_download_api_v1_mobile_apps_creator__build_id__download_get
    intent: Download a mobile app build
    question: How do I download a finished Android or iOS app build?
  - id: progress_get_api_v1_mobile_apps_progress_get
    intent: Get my mobile app progress
    question: What mobile app progress have I recorded?
  - id: progress_post_api_v1_mobile_apps_progress_post
    intent: Record mobile app progress
    question: How do I mark an app step done or undone?
  phrasing_ops: 7
  slug: cymetica-com-mobile-apps-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The nexus-deep API from Cymetica — 2 operation(s) for nexus-deep.
  name: Cymetica Nexus Deep API
  phrasing_intents:
  - id: post_deep_answer_api_v1_nexus_deep_answer_post
    intent: Start a verified deep investigation
    question: How do I launch a deep investigation into a complex question?
  - id: get_deep_answer_status_api_v1_nexus_deep_answer__job_id__get
    intent: Poll a deep investigation job
    question: Has my deep investigation finished?
  phrasing_ops: 2
  slug: cymetica-com-nexus-deep-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The nexus-subscription API from Cymetica — 3 operation(s) for nexus-subscription.
  name: Cymetica Nexus Subscription API
  phrasing_intents:
  - id: list_plans_api_v1_nexus_plans_get
    intent: List Nexus build plans
    question: What Nexus plans are available and how much do they cost?
  - id: get_usage_api_v1_nexus_usage_get
    intent: Check Nexus usage and limits
    question: How much Nexus usage have I used this week?
  - id: get_status_api_v1_nexus_subscription_get
    intent: Get Nexus subscription status
    question: Which Nexus tier am I on?
  phrasing_ops: 3
  slug: cymetica-com-nexus-subscription-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The Ontology API from Cymetica — 2 operation(s) for ontology.
  name: Cymetica Ontology API
  phrasing_intents:
  - id: ontology_datacenter_json_api_v1_ontology_datacenter_get
    intent: Read the data center supply ontology
    question: What data centers are in the committed data center ontology?
  - id: ontology_stock_graph_json_api_v1_ontology_datacenter_stock_graph_get
    intent: Read the stock relationship graph
    question: How strong are the stock relationships in the derived stock graph?
  phrasing_ops: 2
  slug: cymetica-com-ontology-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The Passive Income API from Cymetica — 1 operation(s) for passive income.
  name: Cymetica Passive Income API
  phrasing_intents:
  - id: passive_income_estimate_api_v1_passive_income_estimate_get
    intent: Estimate monthly passive income
    question: How much passive USDC could I earn from a given daily volume and holdings?
  phrasing_ops: 1
  slug: cymetica-com-passive-income-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The Perpetual Binary Agents API from Cymetica — 1 operation(s) for perpetual binary agents.
  name: Cymetica Perpetual Binary Agents API
  phrasing_intents:
  - id: get_agent_bets_api_v1_perpetual_agents__symbol__bets_get
    intent: Get a perpetual agent's bet history
    question: What did a perpetual binary agent bet on?
  phrasing_ops: 1
  slug: cymetica-com-perpetual-binary-agents-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The Perpetual Binary Markets API from Cymetica — 1 operation(s) for perpetual binary markets.
  name: Cymetica Perpetual Binary Markets API
  phrasing_intents:
  - id: get_market_status_api_v1_perpetual_markets__symbol__status_get
    intent: Get the status of a perpetual binary market
    question: Is a perpetual binary market live and trading right now?
  phrasing_ops: 1
  slug: cymetica-com-perpetual-binary-markets-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The Personal Trading Station API from Cymetica — 4 operation(s) for personal trading station.
  name: Cymetica Personal Trading Station API
  phrasing_intents:
  - id: station_apps_api_v1_station_apps_get
    intent: List the station's live apps
    question: Which apps are already live on my personal trading station?
  - id: list_layouts_api_v1_station_layouts_get
    intent: List saved station layouts
    question: Which custom layouts have I saved for the station?
  - id: save_layout_api_v1_station_layouts_put
    intent: Save a custom station layout
    question: How do I save a custom layout of tabs for my station?
  - id: delete_layout_api_v1_station_layouts__name__delete
    intent: Delete a saved station layout
    question: How do I remove a layout I saved for the station?
  - id: get_nexus_desk_api_v1_station_nexus_desk_get
    intent: Get my Nexus Panel desk
    question: What does my Nexus Panel desk look like?
  - id: save_nexus_desk_api_v1_station_nexus_desk_put
    intent: Save my Nexus Panel desk
    question: How do I pin views on my Nexus Panel desk?
  phrasing_ops: 6
  slug: cymetica-com-personal-trading-station-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The prediction-pools API from Cymetica — 1 operation(s) for prediction-pools.
  name: Cymetica Prediction Pools API
  phrasing_intents:
  - id: get_wta_funding_stats_endpoint_api_v1_prediction_pools_wta_funding_stats_get
    intent: Get VAIX WTA prediction market funding stats
    question: How much funding has the VAIX WTA prediction market attracted since token launch?
  phrasing_ops: 1
  slug: cymetica-com-prediction-pools-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The premium-chat API from Cymetica — 1 operation(s) for premium-chat.
  name: Cymetica Premium Chat API
  phrasing_intents:
  - id: stream_chat_api_v1_chat_stream_post
    intent: Chat with Claude AI over SSE
    question: How do I send a message to Claude and stream its response back in real time?
  phrasing_ops: 1
  slug: cymetica-com-premium-chat-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The prices API from Cymetica — 2 operation(s) for prices.
  name: Cymetica Prices API
  phrasing_intents:
  - id: get_asset_price_api_v1_prices__asset__get
    intent: Get the real price of one asset
    question: What is the current real price of Bitcoin?
  - id: get_bulk_prices_api_v1_prices_get
    intent: Get real prices for many assets
    question: Can I get the real prices of several assets at once?
  phrasing_ops: 2
  slug: cymetica-com-prices-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The products-stream API from Cymetica — 1 operation(s) for products-stream.
  name: Cymetica Products Stream API
  phrasing_intents:
  - id: products_stream_api_v1_products_stream_get
    intent: Browse the product ticker
    question: What products does the platform ship?
  phrasing_ops: 1
  slug: cymetica-com-products-stream-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The Prop Desk API from Cymetica — 3 operation(s) for prop desk.
  name: Cymetica Prop Desk API
  phrasing_intents:
  - id: get_public_config_api_v1_prop_config_get
    intent: Get public pricing and rules
    question: What are the public pricing rules for the landing page?
  - id: get_public_stats_api_v1_prop_stats_get
    intent: Get public funnel stats
    question: How many people are in the funnel right now?
  - id: prop_reserve_api_v1_prop_reserve_get
    intent: Read the prop desk wallet status
    question: How much USDC is live on-chain in the prop desk wallet?
  phrasing_ops: 3
  slug: cymetica-com-prop-desk-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The rewards API from Cymetica — 1 operation(s) for rewards.
  name: Cymetica Rewards API
  phrasing_intents:
  - id: my_bug_rewards_api_v1_rewards_me_bugs_get
    intent: List my bug report rewards
    question: Which bug reports have I submitted and what rewards are owed?
  phrasing_ops: 1
  slug: cymetica-com-rewards-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The saved-backtests API from Cymetica — 1 operation(s) for saved-backtests.
  name: Cymetica Saved Backtests API
  phrasing_intents:
  - id: get_backtest_leaderboard_api_v1_backtests_leaderboard_get
    intent: Get the saved backtest leaderboard
    question: Which saved backtests rank highest by Sharpe ratio?
  phrasing_ops: 1
  slug: cymetica-com-saved-backtests-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The skills API from Cymetica — 1 operation(s) for skills.
  name: Cymetica Skills API
  phrasing_intents:
  - id: list_skills_api_v1_skills_get
    intent: List discoverable skills
    question: Which skills can I trade on EventTrader?
  phrasing_ops: 1
  slug: cymetica-com-skills-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The Supply Analyzer API from Cymetica — 6 operation(s) for supply analyzer.
  name: Cymetica Supply Analyzer API
  phrasing_intents:
  - id: analyze_get_api_v1_supply_analyzer_analyze_get
    intent: Analyze a token's supply
    question: How much of a token is staked versus in circulation?
  - id: analyze_post_api_v1_supply_analyzer_analyze_post
    intent: Analyze a token's supply
    question: What is the circulating supply of a token?
  - id: batch_post_api_v1_supply_analyzer_batch_post
    intent: Analyze supply for several tokens
    question: Can I analyze up to 300 tokens in one call?
  - id: batch_gem_screener_api_v1_supply_analyzer_batch_gem_screener_get
    intent: Analyze every Gem Screener coin
    question: What is the yearly change and dilution for every Gem Screener coin?
  - id: coverage_route_api_v1_supply_analyzer_coverage_get
    intent: See which Gem Screener inputs are missing
    question: Which Gem Screener coins are missing an input?
  - id: ledger_route_api_v1_supply_analyzer_ledger_get
    intent: Read the weekly supply ledger
    question: What does the weekly supply ledger record?
  - id: definitions_api_v1_supply_analyzer_definitions_get
    intent: Read the supply formulas and sources
    question: What formulas does the supply analyzer use?
  phrasing_ops: 7
  slug: cymetica-com-supply-analyzer-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The Team Dump Radar API from Cymetica — 4 operation(s) for team dump radar.
  name: Cymetica Team Dump Radar API
  phrasing_intents:
  - id: team_dump_radar_snapshot_api_v1_team_dump_radar_get
    intent: Get the team dump radar snapshot
    question: What does the team dump radar look like right now?
  - id: team_dump_radar_status_api_v1_team_dump_radar_status_get
    intent: Check the team dump radar status
    question: Is the team dump radar currently live?
  - id: team_dump_radar_coin_api_v1_team_dump_radar_coins__symbol__get
    intent: Get a team dump radar coin
    question: Which team dump radar coin is tracked for a given symbol?
  - id: team_dump_radar_check_api_v1_team_dump_radar_check__symbol__post
    intent: Check wallets against the team dump radar
    question: Which wallets are flagged by the team dump radar for a coin?
  phrasing_ops: 4
  slug: cymetica-com-team-dump-radar-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The Token Info API from Cymetica — 4 operation(s) for token info.
  name: Cymetica Token Info API
  phrasing_intents:
  - id: token_directory_api_v1_token_info_get
    intent: Search the token directory
    question: Which tokens are listed in the token directory?
  - id: token_detail_api_v1_token_info__symbol__get
    intent: Get a token's detail page
    question: What does the token detail page show for a token?
  - id: token_history_api_v1_token_info__symbol__history_get
    intent: Get a token's daily price history
    question: What are the daily closes for a token?
  - id: token_calculator_api_v1_token_info__symbol__calculator_get
    intent: Calculate tokens needed for a yield target
    question: How many tokens do I need to buy to get a monthly income?
  phrasing_ops: 4
  slug: cymetica-com-token-info-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The Trading Bot Olympics API from Cymetica — 2 operation(s) for trading bot olympics.
  name: Cymetica Trading Bot Olympics API
  phrasing_intents:
  - id: olympics_schedule_api_v1_bot_olympics_schedule_get
    intent: Get the Bot Olympics schedule
    question: When are the Bot Olympics events?
  - id: olympics_standings_api_v1_bot_olympics_standings_get
    intent: Get Bot Olympics standings
    question: What are the Bot Olympics standings?
  phrasing_ops: 2
  slug: cymetica-com-trading-bot-olympics-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The trading-models API from Cymetica — 1 operation(s) for trading-models.
  name: Cymetica Trading Models API
  phrasing_intents:
  - id: list_combinations_api_v1_trading_models_combinations_get
    intent: List named model combinations
    question: What model combinations exist for my trading bots?
  phrasing_ops: 1
  slug: cymetica-com-trading-models-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The vaults API from Cymetica — 1 operation(s) for vaults.
  name: Cymetica Vaults API
  phrasing_intents:
  - id: cym42_share_info_api_v1_vaults_cym42_share_info_get
    intent: Get CYM42 share price, NAV and position
    question: What is the current CYM42 share price and net asset value?
  phrasing_ops: 1
  slug: cymetica-com-vaults-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The Weekly Signal API from Cymetica — 2 operation(s) for weekly signal.
  name: Cymetica Weekly Signal API
  phrasing_intents:
  - id: weekly_signal_api_v1_weekly_signal_get
    intent: Get the weekly trading signal
    question: What is the weekly signal for a stock or crypto?
  - id: weekly_signal_chart_api_v1_weekly_signal__symbol__chart_get
    intent: Get a weekly signal's chart
    question: How did a weekly signal perform over time?
  phrasing_ops: 2
  slug: cymetica-com-weekly-signal-api
- baseURL: https://cymetica.com
  baseurl_source: declared
  description: The What's new API from Cymetica — 1 operation(s) for what's new.
  name: Cymetica What's new API
  phrasing_intents:
  - id: whats_new_api_v1_whats_new_get
    intent: Read the latest platform updates
    question: What new features shipped in the last 30 days?
  phrasing_ops: 1
  slug: cymetica-com-what-s-new-api
artifact_total: 98
asyncapis:
- description: ''
  name: Cymetica Com Webhooks
  slug: cymetica-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/cymetica-com/plans/cymetica-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cymetica-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cymetica-com/rate-limits/cymetica-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cymetica-com-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://cymetica.com/blog/feed.xml
- group: other
  href: https://artifacts.apis.io/cymetica-com/capabilities/cymetica-com-capability-edges.yml
  title: Cymetica Business Capability Map
  type: CapabilityMap
  url: capabilities/cymetica-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cymetica-com/overlays/cymetica-com-eventtrader-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cymetica-com-eventtrader-public-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://cymetica.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cymetica.com/build
- group: docs
  title: ''
  type: Documentation
  url: https://cymetica.com/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://cymetica.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://cymetica.com/contact
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/JCn76KcVmk
- group: company
  title: ''
  type: Blog
  url: https://cymetica.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://cymetica.com/press
- group: other
  title: ''
  type: Leadership
  url: https://cymetica.com/about
- group: start
  title: ''
  type: SignUp
  url: https://cymetica.com/signup
- group: start
  title: ''
  type: Login
  url: https://cymetica.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cymetica.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cymetica.com/privacy
- group: agent
  href: https://artifacts.apis.io/cymetica-com/llms/cymetica-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cymetica-com-llms.txt
- group: other
  href: https://artifacts.apis.io/cymetica-com/a2a/cymetica-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cymetica-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/cymetica-com/well-known/cymetica-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cymetica-com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cymetica-com/well-known/cymetica-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cymetica-com-security.txt
- group: auth
  href: https://artifacts.apis.io/cymetica-com/security/cymetica-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cymetica-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cymetica-com/security/cymetica-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cymetica-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cymetica-com/security/cymetica-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cymetica-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cymetica-com/authentication/cymetica-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cymetica-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cymetica-com/scopes/cymetica-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cymetica-com-scopes.yml
- group: build
  href: https://artifacts.apis.io/cymetica-com/packages/cymetica-com-packages.yml
  title: ''
  type: Packages
  url: packages/cymetica-com-packages.yml
- group: build
  href: https://artifacts.apis.io/cymetica-com/packages/cymetica-com-packages.yml
  title: ''
  type: SDKs
  url: packages/cymetica-com-packages.yml
- group: agent
  href: https://artifacts.apis.io/cymetica-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cymetica-com/conformance/cymetica-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cymetica-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/cymetica-com/lifecycle/cymetica-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cymetica-com-lifecycle.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://cymetica.com/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://cymetica.com/privacy
- group: commercial
  href: https://artifacts.apis.io/cymetica-com/terms/cymetica-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cymetica-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cymetica-com/privacy/cymetica-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cymetica-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cymetica-com/eligibility/cymetica-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cymetica-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cymetica-com/ai-preferences/cymetica-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cymetica-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cymetica-com/data-license/cymetica-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cymetica-com-data-license.yml
created: '2026-09-19'
description: 'Cymetica (Berkeley, California; founded November 2025 by Kasian Franks) is the company behind EventTrader, an AI-native perpetual prediction market and hybrid CEX-DEX exchange: a central limit order book with 500+ pairs, EVCDX event-card index markets, clonable AI trading agent species, AI-managed funds and a token launchpad, with off-chain matching and on-chain settlement on Base L2 and Ethereum. It publishes an unusually complete agent-facing surface from one origin — a curated OpenAPI 3.1 REST contract, a hosted MCP server with an open tools/list, an A2A agent card, an AsyncAPI 3.0 WebSocket description, llms.txt, OAuth 2.0 with PKCE and RFC 8414/9728 discovery, UCP/ACP/x402 commerce manifests, security.txt and TypeScript/Python SDKs.'
finops:
- has_sources: true
  method: derived
  name: Cymetica Finops
  primary_unit: ''
  service_category: ''
  slug: cymetica-com-finops
  template: true
image: https://cymetica.com/static/img/og-default.png
layout: provider
mcp_servers:
- description: Cymetica ships BOTH a hosted remote MCP endpoint and a local stdio package, and they are different inventories. The remote endpoint https://cymetica.com/mcp/v1 answered an anonymous initialize with pr
  name: Cymetica MCP Server
  slug: eventtrader-mcp
modified: '2026-10-06'
name: Cymetica
nav: Providers
network: true
overview: 'Cymetica publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 84 APIs, including API Keys API, Asset Universe API, Authentication API, and 81 more. Tagged areas include Prediction Markets, Cryptocurrency Exchange, Trading, AI Agents, and MCP.


  The Cymetica catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cymetica''s developer surface includes documentation, getting-started guide, support, engineering blog, signup flow, authentication, and 33 more developer resources.'
plans:
- name: Cymetica Plans Pricing
  plan_count: 4
  slug: cymetica-com-plans-pricing
- name: Cymetica Price Estimates
  plan_count: 0
  slug: cymetica-com-price-estimates
random_paper: 11
rate_limits:
- limit_count: 13
  name: Cymetica Rate Limits
  slug: cymetica-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Cymetica API Rules
  rule_count: 58
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 14
  slug: cymetica-com-rules
scopes:
- name: Cymetica Scopes
  scope_count: 3
  slug: cymetica-com-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: exemplar
  composite: 70.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.24
      facet: regulatory
      mean: 20.6
      score: 48.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 63.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.54
  coverage:
    artifact_dirs: 41
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 66.5
    developer_ergonomics: 76.7
    discoverability: 78.3
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 70.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 83
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 48.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/cymetica-com/cymetica-com-2026-10-11T103443.png
security:
- kind: authentication
  name: Cymetica Authentication
  slug: cymetica-com-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Cymetica Domain Security
  slug: cymetica-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cymetica Vulnerability Disclosure
  slug: cymetica-com-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: cymetica-ai
  slug: cymetica-com-cymetica-ai
  url: https://artifacts.apis.io/cymetica-com/skills/cymetica-com-cymetica-ai.md
- name: fund-research
  slug: cymetica-com-fund-research
  url: https://artifacts.apis.io/cymetica-com/skills/cymetica-com-fund-research.md
- name: Place and cancel a CLOB order
  slug: cymetica-com-place-and-cancel-a-clob-order
  url: https://artifacts.apis.io/cymetica-com/skills/cymetica-com-place-and-cancel-a-clob-order.md
slug: cymetica-com
tags:
- Prediction Markets
- Cryptocurrency Exchange
- Trading
- AI Agents
- MCP
- Agent-Native
- Blockchain
- DeFi
- Financial Services
- Market Data
- A2A
- Real-Time
website: https://cymetica.com/
---
