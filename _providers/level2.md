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
  - sandbox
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 116
  human_in_the_loop: 6
  name: Level2 Agentic Access
  operation_count: 316
  slug: level2-agentic-access
  summary_line: 316 operations · 116 acting · 6 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.trylevel2.com/v1
  baseurl_source: declared
  description: Endpoints for running backtests on strategies against historical market data to validate performance before live deployment.
  name: level2 Backtesting API
  phrasing_intents:
  - id: backtestUserStrategy
    intent: Backtest a user's strategy
    question: How do I test a strategy against past market data?
  phrasing_ops: 1
  slug: level2-backtesting-api
- baseURL: https://app.bytemine.io/api
  baseurl_source: declared
  description: Endpoints for discovering similar stocks and retrieving company fundamental summaries.
  name: level2 Discovery API
  phrasing_intents:
  - id: getSimilarStocks
    intent: Find stocks similar to a ticker
    question: Which stocks move like Tesla or have similar trading patterns?
  - id: getCompanySummary
    intent: Get a fundamental summary for a stock
    question: What is the market cap and sector of a company?
  phrasing_ops: 2
  slug: level2-discovery-api
- baseURL: https://app.bytemine.io/api
  baseurl_source: declared
  description: Endpoints for retrieving historical OHLC price data for financial instruments across global exchanges.
  name: level2 Market Data API
  phrasing_intents:
  - id: getOHLCData
    intent: Get historical OHLC price data
    question: How do I pull daily historical price bars for a stock?
  phrasing_ops: 1
  slug: level2-market-data-api
- baseURL: https://api.trylevel2.com/v1
  baseurl_source: declared
  description: Endpoints for managing user trading strategies, including creation, retrieval, updating, deployment, and deletion of automated trading strategies built with the Level2 visual strategy builder.
  name: level2 Strategies API
  phrasing_intents:
  - id: listUserStrategies
    intent: List a user's trading strategies
    question: Which trading strategies has a broker user built?
  - id: createUserStrategy
    intent: Create a user trading strategy
    question: How do I build a new strategy for a broker user?
  - id: getUserStrategy
    intent: Get a user strategy
    question: What does a particular strategy contain?
  - id: updateUserStrategy
    intent: Update a user strategy
    question: How do I change a strategy's instrument or timeframe?
  - id: deleteUserStrategy
    intent: Delete a user strategy
    question: How do I permanently remove a strategy?
  - id: deployUserStrategy
    intent: Deploy a strategy live
    question: How do I start a strategy trading live?
  - id: stopUserStrategy
    intent: Stop a deployed strategy
    question: How do I halt a strategy that is already deployed?
  phrasing_ops: 7
  slug: level2-strategies-api
- baseURL: https://app.bytemine.io/api
  baseurl_source: declared
  description: Endpoints for detecting candlestick patterns and analyzing ticker trends using technical indicators.
  name: level2 Technical Analysis API
  phrasing_intents:
  - id: checkForCandlestick
    intent: Detect candlestick patterns on a ticker
    question: Is there a hammer or engulfing pattern forming on a stock chart?
  - id: getTickerTrend
    intent: Get the trend direction for a ticker
    question: Is a stock trending up, down or sideways, and how strong is it?
  phrasing_ops: 2
  slug: level2-technical-analysis-api
- baseURL: https://api.trylevel2.com/v1
  baseurl_source: declared
  description: Endpoints for managing broker user accounts and their association with the Level2 platform.
  name: level2 Users API
  phrasing_intents:
  - id: createBrokerUser
    intent: Create a user account for a broker customer
    question: How do I link a broker customer to the Level2 strategy builder?
  - id: getBrokerUser
    intent: Get a broker user's account details
    question: What is the status of a broker user account?
  phrasing_ops: 2
  slug: level2-users-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Accept Collaboration Invitation API from Level2 — 1 operation(s) for accept collaboration invitation.
  name: Level2 Accept Collaboration Invitation API
  phrasing_intents:
  - id: accept_collaboration_invitation_accept_collaboration_invitation_post
    intent: Accept a collaboration invitation
    question: How do I accept a collaboration invitation with a keygen?
  phrasing_ops: 1
  slug: level2-accept-collaboration-invitation-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Accounts API from Level2 — 2 operation(s) for accounts.
  name: Level2 Accounts API
  phrasing_intents:
  - id: get_sterling_accounts_accounts_sterling_get
    intent: List Sterling accounts
    question: Which Sterling accounts are linked to my user?
  - id: get_connecttrade_accounts_accounts_connecttrade_get
    intent: List ConnectTrade accounts
    question: What ConnectTrade accounts does a broker have?
  phrasing_ops: 2
  slug: level2-accounts-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Add Showcase Videos API from Level2 — 1 operation(s) for add showcase videos.
  name: Level2 Add Showcase Videos API
  phrasing_intents:
  - id: add_showcase_videos_add_showcase_videos_post
    intent: Add a showcase video
    question: How do I add a video to the showcase?
  phrasing_ops: 1
  slug: level2-add-showcase-videos-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Admin API from Level2 — 13 operation(s) for admin.
  name: Level2 Admin API
  phrasing_intents:
  - id: get_active_deployment_servers_admin_get_active_deployment_servers_get
    intent: List active deployment servers
    question: Which deployment servers are currently live for my account?
  - id: get_admin_stats_admin_get_admin_stats_get
    intent: Get admin statistics
    question: What admin statistics are available for a user?
  - id: admin_get_live_deployments_admin_get_all_live_deployments_get
    intent: List live deployments
    question: Which live deployments does a user have?
  - id: admin_get_all_strategies_admin_get_all_strategies_get
    intent: List all strategies
    question: What strategies exist across the platform?
  - id: admin_undeploy_strategy_admin_undeploy_live_strategy_post
    intent: Undeploy a live strategy
    question: How do I stop a live strategy deployment?
  - id: admin_publish_strategy_admin_publish_strategy_post
    intent: Publish a strategy
    question: How do I publish a strategy so it starts trading?
  - id: admin_get_all_users_admin_get_all_users_get
    intent: List all users
    question: Who are all the users on the platform?
  - id: admin_get_strategies_by_user_api_admin_get_strategies_by_user_get
    intent: List strategies for a user
    question: Which strategies does a user have?
  phrasing_ops: 13
  slug: level2-admin-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Auth API from Level2 — 1 operation(s) for auth.
  name: Level2 Auth API
  phrasing_intents:
  - id: google_auth_auth_google_post
    intent: Sign in with Google
    question: How do I sign in to Level2 Hub with my Google account?
  phrasing_ops: 1
  slug: level2-auth-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Backtest On Different Timeframe API from Level2 — 1 operation(s) for backtest on different timeframe.
  name: Level2 Backtest On Different Timeframe API
  phrasing_intents:
  - id: backtest_on_different_timeframe_backtest_on_different_timeframe_get
    intent: Backtest a strategy on a different timeframe
    question: Can I run a backtest of my strategy on a shorter timeframe?
  phrasing_ops: 1
  slug: level2-backtest-on-different-timeframe-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Backtest Strategy API from Level2 — 1 operation(s) for backtest strategy.
  name: Level2 Backtest Strategy API
  phrasing_intents:
  - id: backtest_strategy_backtest_strategy_post
    intent: Backtest a strategy
    question: How do I run a backtest on a strategy I've uploaded?
  phrasing_ops: 1
  slug: level2-backtest-strategy-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Blloo API from Level2 — 1 operation(s) for blloo.
  name: Level2 Blloo API
  phrasing_intents:
  - id: test_blloo_get
    intent: Test the Blloo endpoint
    question: Is the Blloo endpoint up?
  phrasing_ops: 1
  slug: level2-blloo-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Broker API from Level2 — 18 operation(s) for broker.
  name: Level2 Broker API
  phrasing_intents:
  - id: broker_generate_broker_token_broker_generate_broker_token_get
    intent: Generate a broker token
    question: How do I get a broker token for my own account?
  - id: get_broker_user_strategy_performance_broker_get_user_strategy_performance_get
    intent: Get a user's strategy performance
    question: How is a particular strategy doing across a deployment?
  - id: get_broker_user_slippage_by_email_broker_get_broker_user_slippage_by_email_get
    intent: Get a user's slippage
    question: What slippage has a user experienced?
  - id: get_broker_user_latency_by_email_broker_get_broker_user_latency_by_email_get
    intent: Get a user's latency
    question: How much latency has a user experienced?
  - id: broker_reset_user_password_broker_reset_user_password_put
    intent: Reset a user's password
    question: How do I reset a user's password?
  - id: broker_update_user_email_broker_update_user_email_put
    intent: Change a user's email
    question: How do I change a user's email address?
  - id: get_user_strategies_broker_get_user_strategies_get
    intent: List a user's strategies
    question: Which strategies does a user have?
  - id: broker_get_registered_users_broker_get_registered_users_get
    intent: List registered users
    question: Who are the registered users?
  phrasing_ops: 18
  slug: level2-broker-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Broker Get User Strategy Performance API from Level2 — 1 operation(s) for broker get user strategy performance.
  name: Level2 Broker Get User Strategy Performance API
  phrasing_intents:
  - id: broker_get_user_strategy_performance_broker_get_user_strategy_performance_get
    intent: Get a strategy's performance
    question: How has a strategy performed on a deployment?
  phrasing_ops: 1
  slug: level2-broker-get-user-strategy-performance-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Broker Oauth API from Level2 — 3 operation(s) for broker oauth.
  name: Level2 Broker Oauth API
  phrasing_intents:
  - id: public_broker_oauth_callback_broker_oauth_public_callback_get
    intent: Complete the public broker OAuth flow
    question: How does a public broker finish the OAuth authorization code flow?
  - id: connecttrade_callback_broker_oauth_connecttrade_callback_get
    intent: Complete the ConnectTrade broker OAuth flow
    question: How does ConnectTrade finish the OAuth flow for a user?
  - id: sterling_connect_broker_oauth_sterling_get
    intent: Connect a Sterling brokerage account
    question: How do I connect a Sterling brokerage account with a username and password?
  phrasing_ops: 3
  slug: level2-broker-oauth-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Build New Strategy API from Level2 — 1 operation(s) for build new strategy.
  name: Level2 Build New Strategy API
  phrasing_intents:
  - id: build_new_strategy_build_new_strategy_post
    intent: Build a new trading strategy
    question: How do I build a new strategy for a stock symbol over a timeframe?
  phrasing_ops: 1
  slug: level2-build-new-strategy-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Calculate Broker Stats V2 API from Level2 — 1 operation(s) for calculate broker stats v2.
  name: Level2 Calculate Broker Stats V2 API
  phrasing_intents:
  - id: calculate_broker_stats_v2_calculate_broker_stats_v2_get
    intent: Calculate broker stats for a date range
    question: How do I calculate a broker's stats for a period?
  phrasing_ops: 1
  slug: level2-calculate-broker-stats-v2-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Canvas Add Comment API from Level2 — 1 operation(s) for canvas add comment.
  name: Level2 Canvas Add Comment API
  phrasing_intents:
  - id: canvas_add_comment_canvas_add_comment_post
    intent: Add a comment to a canvas
    question: How do I post a comment on a canvas?
  phrasing_ops: 1
  slug: level2-canvas-add-comment-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Canvas Get Actions API from Level2 — 1 operation(s) for canvas get actions.
  name: Level2 Canvas Get Actions API
  phrasing_intents:
  - id: canvas_get_actions_canvas_get_actions_get
    intent: Get actions for a canvas
    question: What actions are available on a canvas?
  phrasing_ops: 1
  slug: level2-canvas-get-actions-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Canvas Get Categories API from Level2 — 1 operation(s) for canvas get categories.
  name: Level2 Canvas Get Categories API
  phrasing_intents:
  - id: canvas_get_categories_canvas_get_categories_get
    intent: Get the canvas categories
    question: What categories are available for the canvas?
  phrasing_ops: 1
  slug: level2-canvas-get-categories-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Canvas Get Chart Patterns API from Level2 — 1 operation(s) for canvas get chart patterns.
  name: Level2 Canvas Get Chart Patterns API
  phrasing_intents:
  - id: canvas_get_chart_patterns_canvas_get_chart_patterns_get
    intent: Get chart patterns for a canvas
    question: What chart patterns are available for a canvas?
  phrasing_ops: 1
  slug: level2-canvas-get-chart-patterns-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Canvas Get Comments API from Level2 — 1 operation(s) for canvas get comments.
  name: Level2 Canvas Get Comments API
  phrasing_intents:
  - id: canvas_get_comments_canvas_get_comments_get
    intent: Get comments for a strategy
    question: How do I read the comments on a strategy's canvas?
  phrasing_ops: 1
  slug: level2-canvas-get-comments-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Canvas Get Datas API from Level2 — 1 operation(s) for canvas get datas.
  name: Level2 Canvas Get Datas API
  phrasing_intents:
  - id: canvas_get_datas_canvas_get_datas_get
    intent: Get data for a canvas
    question: How do I pull the data behind a canvas?
  phrasing_ops: 1
  slug: level2-canvas-get-datas-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Canvas Get Indicators API from Level2 — 1 operation(s) for canvas get indicators.
  name: Level2 Canvas Get Indicators API
  phrasing_intents:
  - id: canvas_get_indicators_canvas_get_indicators_get
    intent: Get indicators for a broker
    question: How do I pull the indicators for a broker?
  phrasing_ops: 1
  slug: level2-canvas-get-indicators-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Canvas Get Logics API from Level2 — 1 operation(s) for canvas get logics.
  name: Level2 Canvas Get Logics API
  phrasing_intents:
  - id: canvas_get_logics_canvas_get_logics_get
    intent: Get the logic for a canvas
    question: How do I fetch the logic behind a canvas?
  phrasing_ops: 1
  slug: level2-canvas-get-logics-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Canvas Get Logics V2 API from Level2 — 1 operation(s) for canvas get logics v2.
  name: Level2 Canvas Get Logics V2 API
  phrasing_intents:
  - id: canvas_get_logics_v2_canvas_get_logics_v2_get
    intent: Get the logic definitions for a canvas
    question: What logic rules are defined for a canvas?
  phrasing_ops: 1
  slug: level2-canvas-get-logics-v2-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Canvas Get Notifications API from Level2 — 1 operation(s) for canvas get notifications.
  name: Level2 Canvas Get Notifications API
  phrasing_intents:
  - id: canvas_get_notifications_canvas_get_notifications_get
    intent: Get notifications for the Canvas workspace
    question: What notifications are waiting in my Canvas workspace?
  phrasing_ops: 1
  slug: level2-canvas-get-notifications-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Canvas Get Pair Trading API from Level2 — 1 operation(s) for canvas get pair trading.
  name: Level2 Canvas Get Pair Trading API
  phrasing_intents:
  - id: canvas_get_pair_trading_canvas_get_pair_trading_get
    intent: Get the pair trading canvas
    question: What does the pair trading canvas show?
  phrasing_ops: 1
  slug: level2-canvas-get-pair-trading-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Canvas Get Patterns API from Level2 — 1 operation(s) for canvas get patterns.
  name: Level2 Canvas Get Patterns API
  phrasing_intents:
  - id: canvas_get_patterns_canvas_get_patterns_get
    intent: Get patterns for the canvas
    question: What patterns can I use in the canvas?
  phrasing_ops: 1
  slug: level2-canvas-get-patterns-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Canvas Query Indicator API from Level2 — 1 operation(s) for canvas query indicator.
  name: Level2 Canvas Query Indicator API
  phrasing_intents:
  - id: canvas_query_indicator_canvas_query_indicator_get
    intent: Get a canvas query indicator
    question: How do I look up a canvas query indicator by its key?
  phrasing_ops: 1
  slug: level2-canvas-query-indicator-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Challenge Leaderboard API from Level2 — 1 operation(s) for challenge leaderboard.
  name: Level2 Challenge Leaderboard API
  phrasing_intents:
  - id: challenge_leaderboard_challenge_leaderboard_get
    intent: Get a challenge leaderboard
    question: What are the top players in a challenge?
  phrasing_ops: 1
  slug: level2-challenge-leaderboard-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Challenge Stats API from Level2 — 1 operation(s) for challenge stats.
  name: Level2 Challenge Stats API
  phrasing_intents:
  - id: challenge_stats_challenge_stats_get
    intent: Get stats for a challenge
    question: How many people have completed a challenge?
  phrasing_ops: 1
  slug: level2-challenge-stats-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Change Backtest Mode API from Level2 — 1 operation(s) for change backtest mode.
  name: Level2 Change Backtest Mode API
  phrasing_intents:
  - id: change_backtest_mode_change_backtest_mode_post
    intent: Turn backtesting on or off for a strategy
    question: How do I switch a strategy into backtest mode?
  phrasing_ops: 1
  slug: level2-change-backtest-mode-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Change Strategy Category API from Level2 — 1 operation(s) for change strategy category.
  name: Level2 Change Strategy Category API
  phrasing_intents:
  - id: change_strategy_category_change_strategy_category_post
    intent: Change a strategy's category
    question: How do I move a strategy to a different category?
  phrasing_ops: 1
  slug: level2-change-strategy-category-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Change Strategy Name API from Level2 — 1 operation(s) for change strategy name.
  name: Level2 Change Strategy Name API
  phrasing_intents:
  - id: change_strategy_name_change_strategy_name_post
    intent: Change a strategy's name
    question: How do I rename a strategy in Level2?
  phrasing_ops: 1
  slug: level2-change-strategy-name-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Change Strategy Timeframe API from Level2 — 1 operation(s) for change strategy timeframe.
  name: Level2 Change Strategy Timeframe API
  phrasing_intents:
  - id: change_strategy_timeframe_change_strategy_timeframe_post
    intent: Change a strategy's timeframe
    question: How do I shorten a strategy's timeframe for a user?
  phrasing_ops: 1
  slug: level2-change-strategy-timeframe-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Change Strategy Via Trainer API from Level2 — 1 operation(s) for change strategy via trainer.
  name: Level2 Change Strategy Via Trainer API
  phrasing_intents:
  - id: change_strategy_via_trainer_change_strategy_via_trainer_post
    intent: Change a user's strategy via the Trainer
    question: How do I change a user's strategy through the Trainer?
  phrasing_ops: 1
  slug: level2-change-strategy-via-trainer-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Change Tp Sl Percent API from Level2 — 1 operation(s) for change tp sl percent.
  name: Level2 Change Tp Sl Percent API
  phrasing_intents:
  - id: change_tp_sl_percent_change_tp_sl_percent_post
    intent: Change take-profit and stop-loss percent
    question: How do I set a take-profit and stop-loss as percentages for a strategy?
  phrasing_ops: 1
  slug: level2-change-tp-sl-percent-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Check For Token API from Level2 — 1 operation(s) for check for token.
  name: Level2 Check For Token API
  phrasing_intents:
  - id: check_for_token_check_for_token_get
    intent: Check whether a user has a token
    question: Has a token been issued for a user?
  phrasing_ops: 1
  slug: level2-check-for-token-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Check Latest Order Status API from Level2 — 1 operation(s) for check latest order status.
  name: Level2 Check Latest Order Status API
  phrasing_intents:
  - id: check_latest_order_status_check_latest_order_status_get
    intent: Check the latest order status for a strategy
    question: What is the latest order status for a strategy?
  phrasing_ops: 1
  slug: level2-check-latest-order-status-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Check Strategy Author API from Level2 — 1 operation(s) for check strategy author.
  name: Level2 Check Strategy Author API
  phrasing_intents:
  - id: check_strategy_author_check_strategy_author_get
    intent: Check who authored a strategy
    question: Who is the author of a given strategy?
  phrasing_ops: 1
  slug: level2-check-strategy-author-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Check Subscription Status API from Level2 — 1 operation(s) for check subscription status.
  name: Level2 Check Subscription Status API
  phrasing_intents:
  - id: check_subscription_status_check_subscription_status_get
    intent: Check a subscription's status
    question: Is my subscription still active?
  phrasing_ops: 1
  slug: level2-check-subscription-status-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Check Symbol Forex API from Level2 — 1 operation(s) for check symbol forex.
  name: Level2 Check Symbol Forex API
  phrasing_intents:
  - id: check_symbol_forex_check_symbol_forex_get
    intent: Check a forex symbol
    question: Is a given forex symbol valid for Level2?
  phrasing_ops: 1
  slug: level2-check-symbol-forex-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Check Symbol Type API from Level2 — 1 operation(s) for check symbol type.
  name: Level2 Check Symbol Type API
  phrasing_intents:
  - id: check_symbol_type_check_symbol_type_get
    intent: Check whether a symbol is a stock or index
    question: Is this symbol a stock or an index?
  phrasing_ops: 1
  slug: level2-check-symbol-type-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Check Trades Position API from Level2 — 1 operation(s) for check trades position.
  name: Level2 Check Trades Position API
  phrasing_intents:
  - id: check_trades_position_check_trades_position_get
    intent: Check a user's trades position
    question: What is the current trades position for a user?
  phrasing_ops: 1
  slug: level2-check-trades-position-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Choose Account API from Level2 — 2 operation(s) for choose account.
  name: Level2 Choose Account API
  phrasing_intents:
  - id: connecttrade_select_account_choose_account_connecttrade_post
    intent: Choose a brokerage account for ConnectTrade
    question: How do I pick a brokerage account for a ConnectTrade user?
  - id: sterling_select_account_choose_account_sterling_post
    intent: Choose a brokerage account for Sterling
    question: How do I set a Sterling brokerage account for a user?
  phrasing_ops: 2
  slug: level2-choose-account-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Ci API from Level2 — 1 operation(s) for ci.
  name: Level2 Ci API
  phrasing_intents:
  - id: ci_ci_get
    intent: Get the CI status
    question: Is the continuous integration pipeline currently running?
  phrasing_ops: 1
  slug: level2-ci-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Composer Generate Strategy API from Level2 — 1 operation(s) for composer generate strategy.
  name: Level2 Composer Generate Strategy API
  phrasing_intents:
  - id: composer_generate_strategy_composer_generate_strategy_post
    intent: Generate a portfolio strategy
    question: How do I generate a portfolio strategy for a user?
  phrasing_ops: 1
  slug: level2-composer-generate-strategy-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Contact Us Form Main Web API from Level2 — 1 operation(s) for contact us form main web.
  name: Level2 Contact Us Form Main Web API
  phrasing_intents:
  - id: contact_us_form_main_web_contact_us_form_main_web_post
    intent: Submit a contact form from the main web page
    question: How do I send a contact form message from the main web page?
  phrasing_ops: 1
  slug: level2-contact-us-form-main-web-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Copy Marketplace Strategy API from Level2 — 1 operation(s) for copy marketplace strategy.
  name: Level2 Copy Marketplace Strategy API
  phrasing_intents:
  - id: copy_marketplace_strategy_copy_marketplace_strategy_get
    intent: Copy a marketplace strategy
    question: How do I copy a marketplace strategy to my own user?
  phrasing_ops: 1
  slug: level2-copy-marketplace-strategy-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Copy Strategy API from Level2 — 1 operation(s) for copy strategy.
  name: Level2 Copy Strategy API
  phrasing_intents:
  - id: copy_strategy_copy_strategy_post
    intent: Copy a trading strategy
    question: How do I copy a strategy to another user?
  phrasing_ops: 1
  slug: level2-copy-strategy-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Copy User Strategy API from Level2 — 1 operation(s) for copy user strategy.
  name: Level2 Copy User Strategy API
  phrasing_intents:
  - id: copy_user_strategy_copy_user_strategy_get
    intent: Copy a user's strategy
    question: How do I copy a user's strategy to a new keygen?
  phrasing_ops: 1
  slug: level2-copy-user-strategy-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Create Live Order API from Level2 — 1 operation(s) for create live order.
  name: Level2 Create Live Order API
  phrasing_intents:
  - id: create_live_order_create_live_order_post
    intent: Create a live order
    question: How do I create a live order for a customer?
  phrasing_ops: 1
  slug: level2-create-live-order-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Create Market Scanner Strategy API from Level2 — 1 operation(s) for create market scanner strategy.
  name: Level2 Create Market Scanner Strategy API
  phrasing_intents:
  - id: create_market_scanner_strategy_create_market_scanner_strategy_post
    intent: Create a market scanner strategy
    question: How do I save a new market scanner strategy for a user?
  phrasing_ops: 1
  slug: level2-create-market-scanner-strategy-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Create Market Scanner Universe API from Level2 — 1 operation(s) for create market scanner universe.
  name: Level2 Create Market Scanner Universe API
  phrasing_intents:
  - id: create_market_scanner_universe_create_market_scanner_universe_post
    intent: Create a market scanner universe
    question: How do I create a scanner universe for a user?
  phrasing_ops: 1
  slug: level2-create-market-scanner-universe-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Create Stripe Checkout Session API from Level2 — 1 operation(s) for create stripe checkout session.
  name: Level2 Create Stripe Checkout Session API
  phrasing_intents:
  - id: create_stripe_checkout_session_create_stripe_checkout_session_get
    intent: Start a Stripe Checkout session
    question: How do I send a customer to Stripe Checkout to pay?
  phrasing_ops: 1
  slug: level2-create-stripe-checkout-session-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Critical Alerts API from Level2 — 1 operation(s) for critical alerts.
  name: Level2 Critical Alerts API
  phrasing_intents:
  - id: critical_alerts_critical_alerts_get
    intent: Get a critical alert by subject and message
    question: What does a critical alert with a given subject and message say?
  phrasing_ops: 1
  slug: level2-critical-alerts-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Ctrader Access API from Level2 — 1 operation(s) for ctrader access.
  name: Level2 Ctrader Access API
  phrasing_intents:
  - id: ctrader_access_ctrader_access_get
    intent: Get cTrader access settings
    question: What cTrader access settings does my account have?
  phrasing_ops: 1
  slug: level2-ctrader-access-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Ctrader Auth Callback API from Level2 — 1 operation(s) for ctrader auth callback.
  name: Level2 Ctrader Auth Callback API
  phrasing_intents:
  - id: ctrader_auth_callback_ctrader_auth_callback_get
    intent: Complete cTrader OAuth2 login
    question: How do I finish the cTrader login after authorizing in the browser?
  phrasing_ops: 1
  slug: level2-ctrader-auth-callback-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Deactivate Email API from Level2 — 1 operation(s) for deactivate email.
  name: Level2 Deactivate Email API
  phrasing_intents:
  - id: deactivate_email_deactivate_email_get
    intent: Deactivate an email address
    question: How do I deactivate an email address in Level2?
  phrasing_ops: 1
  slug: level2-deactivate-email-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Delete Account API from Level2 — 1 operation(s) for delete account.
  name: Level2 Delete Account API
  phrasing_intents:
  - id: delete_account_delete_account_post
    intent: Delete a user's account
    question: How do I permanently delete a user's account?
  phrasing_ops: 1
  slug: level2-delete-account-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Delete Market Scanner Strategy API from Level2 — 1 operation(s) for delete market scanner strategy.
  name: Level2 Delete Market Scanner Strategy API
  phrasing_intents:
  - id: delete_market_scanner_strategy_delete_market_scanner_strategy_post
    intent: Delete a market scanner strategy
    question: How do I remove a market scanner strategy I no longer use?
  phrasing_ops: 1
  slug: level2-delete-market-scanner-strategy-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Delete Multiple Strategies API from Level2 — 1 operation(s) for delete multiple strategies.
  name: Level2 Delete Multiple Strategies API
  phrasing_intents:
  - id: delete_multiple_strategies_delete_multiple_strategies_post
    intent: Delete several strategies at once
    question: How do I delete multiple strategies in one call?
  phrasing_ops: 1
  slug: level2-delete-multiple-strategies-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Delete Strategy API from Level2 — 1 operation(s) for delete strategy.
  name: Level2 Delete Strategy API
  phrasing_intents:
  - id: delete_strategy_delete_strategy_post
    intent: Delete a strategy
    question: How do I delete a strategy I no longer use?
  phrasing_ops: 1
  slug: level2-delete-strategy-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Deploy Live Multi Asset Strategy API from Level2 — 1 operation(s) for deploy live multi asset strategy.
  name: Level2 Deploy Live Multi Asset Strategy API
  phrasing_intents:
  - id: deploy_live_multi_asset_strategy_deploy_live_multi_asset_strategy_post
    intent: Deploy a live multi-asset strategy
    question: How do I deploy a live strategy across several assets on a broker?
  phrasing_ops: 1
  slug: level2-deploy-live-multi-asset-strategy-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Deploy Live Strategy API from Level2 — 1 operation(s) for deploy live strategy.
  name: Level2 Deploy Live Strategy API
  phrasing_intents:
  - id: deploy_live_strategy_deploy_live_strategy_post
    intent: Deploy a live trading strategy
    question: How do I deploy a live strategy to a broker?
  phrasing_ops: 1
  slug: level2-deploy-live-strategy-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Deploy Notification Strategy API from Level2 — 1 operation(s) for deploy notification strategy.
  name: Level2 Deploy Notification Strategy API
  phrasing_intents:
  - id: deploy_notification_strategy_deploy_notification_strategy_post
    intent: Deploy a notification strategy
    question: How do I deploy a notification strategy for my Hub Controller?
  phrasing_ops: 1
  slug: level2-deploy-notification-strategy-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Deploy Scanner API from Level2 — 1 operation(s) for deploy scanner.
  name: Level2 Deploy Scanner API
  phrasing_intents:
  - id: deploy_scanner_deploy_scanner_post
    intent: Deploy a scanner
    question: How do I deploy a scanner to a universe?
  phrasing_ops: 1
  slug: level2-deploy-scanner-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Expert Trader API from Level2 — 1 operation(s) for expert trader.
  name: Level2 Expert Trader API
  phrasing_intents:
  - id: expert_trader_expert_trader_get
    intent: Get the expert trader profile
    question: What is the expert trader's profile for a given user?
  phrasing_ops: 1
  slug: level2-expert-trader-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The External Analysis API from Level2 — 1 operation(s) for external analysis.
  name: Level2 External Analysis API
  phrasing_intents:
  - id: track_event_api_external_analysis_post
    intent: Forward an analytics event to GA4
    question: How do I send a GA4 event from my external analysis system?
  phrasing_ops: 1
  slug: level2-external-analysis-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Fetch Active Live Deployments API from Level2 — 1 operation(s) for fetch active live deployments.
  name: Level2 Fetch Active Live Deployments API
  phrasing_intents:
  - id: fetch_active_live_deployments_fetch_active_live_deployments_get
    intent: List active live deployments
    question: Which deployments are live right now?
  phrasing_ops: 1
  slug: level2-fetch-active-live-deployments-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Fetch Pricing Plan Details API from Level2 — 1 operation(s) for fetch pricing plan details.
  name: Level2 Fetch Pricing Plan Details API
  phrasing_intents:
  - id: fetch_pricing_plan_details_fetch_pricing_plan_details_post
    intent: Get details of a pricing plan for a coupon
    question: What does a given pricing plan include for a particular coupon?
  phrasing_ops: 1
  slug: level2-fetch-pricing-plan-details-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Filter Broker Stats Get Meta API from Level2 — 1 operation(s) for filter broker stats get meta.
  name: Level2 Filter Broker Stats Get Meta API
  phrasing_intents:
  - id: filter_broker_stats_get_meta_filter_broker_stats_get_meta_get
    intent: Get metadata for filter broker stats
    question: Can I get metadata for the filter broker stats endpoint?
  phrasing_ops: 1
  slug: level2-filter-broker-stats-get-meta-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Filter Broker User Stats Via Date All API from Level2 — 1 operation(s) for filter broker user stats via date all.
  name: Level2 Filter Broker User Stats Via Date All API
  phrasing_intents:
  - id: filter_broker_user_stats_via_date_all_filter_broker_user_stats_via_date_all_get
    intent: Get broker user stats for a date range
    question: How do I pull user activity stats for a broker over a date range?
  phrasing_ops: 1
  slug: level2-filter-broker-user-stats-via-date-all-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Filter Broker User Stats Via Date API from Level2 — 1 operation(s) for filter broker user stats via date.
  name: Level2 Filter Broker User Stats Via Date API
  phrasing_intents:
  - id: filter_broker_user_stats_via_date_filter_broker_user_stats_via_date_get
    intent: Get broker user stats for a date range
    question: How do I pull user activity stats for a broker over a date range?
  phrasing_ops: 1
  slug: level2-filter-broker-user-stats-via-date-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Forex Rates API from Level2 — 1 operation(s) for forex rates.
  name: Level2 Forex Rates API
  phrasing_intents:
  - id: forex_rates_forex_rates_get
    intent: Get current forex rates
    question: What are the latest exchange rates for major currencies?
  phrasing_ops: 1
  slug: level2-forex-rates-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Forward Test Metrics API from Level2 — 1 operation(s) for forward test metrics.
  name: Level2 Forward Test Metrics API
  phrasing_intents:
  - id: forward_test_metrics_forward_test_metrics_get
    intent: Get forward test metrics
    question: How do I see forward test metrics for a user on a deployment?
  phrasing_ops: 1
  slug: level2-forward-test-metrics-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Generate Email Otp API from Level2 — 1 operation(s) for generate email otp.
  name: Level2 Generate Email Otp API
  phrasing_intents:
  - id: generate_email_otp_generate_email_otp_post
    intent: Generate an email one-time passcode
    question: How do I send a one-time passcode to a user's email for login?
  phrasing_ops: 1
  slug: level2-generate-email-otp-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Generate Token API from Level2 — 1 operation(s) for generate token.
  name: Level2 Generate Token API
  phrasing_intents:
  - id: generate_token_generate_token_post
    intent: Generate a token for a user
    question: How do I generate a token for a user?
  phrasing_ops: 1
  slug: level2-generate-token-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Generate Trending Strategies API from Level2 — 1 operation(s) for generate trending strategies.
  name: Level2 Generate Trending Strategies API
  phrasing_intents:
  - id: generate_trending_strategies_generate_trending_strategies_post
    intent: Generate trending strategies for a user
    question: How do I get the trending strategies for a given user?
  phrasing_ops: 1
  slug: level2-generate-trending-strategies-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Generate Trending Symbols API from Level2 — 1 operation(s) for generate trending symbols.
  name: Level2 Generate Trending Symbols API
  phrasing_intents:
  - id: generate_trending_symbols_generate_trending_symbols_post
    intent: Generate trending symbols for a user
    question: Can I get the trending symbols for a specific user?
  phrasing_ops: 1
  slug: level2-generate-trending-symbols-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Generate Trending Traders API from Level2 — 1 operation(s) for generate trending traders.
  name: Level2 Generate Trending Traders API
  phrasing_intents:
  - id: generate_trending_traders_generate_trending_traders_post
    intent: Generate a list of trending traders
    question: Which traders are trending right now?
  phrasing_ops: 1
  slug: level2-generate-trending-traders-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Generate View Strategy Get Canvas Data API from Level2 — 1 operation(s) for generate view strategy get canvas data.
  name: Level2 Generate View Strategy Get Canvas Data API
  phrasing_intents:
  - id: generate_view_strategy_get_canvas_data_generate_view_strategy_get_canvas_data_post
    intent: Get canvas data for a view strategy
    question: How do I fetch the canvas data a view strategy needs?
  phrasing_ops: 1
  slug: level2-generate-view-strategy-get-canvas-data-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Account Balances API from Level2 — 1 operation(s) for get account balances.
  name: Level2 Get Account Balances API
  phrasing_intents:
  - id: get_account_balances_get_account_balances_get
    intent: Get a user's account balances
    question: What are the balances across a user's accounts?
  phrasing_ops: 1
  slug: level2-get-account-balances-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get All Broker User Stats API from Level2 — 1 operation(s) for get all broker user stats.
  name: Level2 Get All Broker User Stats API
  phrasing_intents:
  - id: get_broker_user_stats_get_all_broker_user_stats_get
    intent: Get stats for all broker users
    question: How do I pull usage statistics for every broker user?
  phrasing_ops: 1
  slug: level2-get-all-broker-user-stats-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get All Live Deployments V2 API from Level2 — 1 operation(s) for get all live deployments v2.
  name: Level2 Get All Live Deployments V2 API
  phrasing_intents:
  - id: get_all_live_deployments_v2_get_all_live_deployments_v2_get
    intent: List live deployments
    question: Which deployments are live for a user?
  phrasing_ops: 1
  slug: level2-get-all-live-deployments-v2-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get All Notification Deployments API from Level2 — 1 operation(s) for get all notification deployments.
  name: Level2 Get All Notification Deployments API
  phrasing_intents:
  - id: get_all_notification_deployments_get_all_notification_deployments_get
    intent: List notification deployments
    question: Which notification deployments has a user deployed?
  phrasing_ops: 1
  slug: level2-get-all-notification-deployments-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get All Report Versions API from Level2 — 1 operation(s) for get all report versions.
  name: Level2 Get All Report Versions API
  phrasing_intents:
  - id: get_all_report_versions_get_all_report_versions_get
    intent: List versions of a strategy's reports
    question: Which report versions exist for a strategy I own?
  phrasing_ops: 1
  slug: level2-get-all-report-versions-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get All User Brokers API from Level2 — 1 operation(s) for get all user brokers.
  name: Level2 Get All User Brokers API
  phrasing_intents:
  - id: get_all_user_brokers_get_all_user_brokers_get
    intent: List all brokers for a user
    question: Which brokers are linked to a particular user?
  phrasing_ops: 1
  slug: level2-get-all-user-brokers-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Alltime Live Pnl API from Level2 — 1 operation(s) for get alltime live pnl.
  name: Level2 Get Alltime Live Pnl API
  phrasing_intents:
  - id: get_alltime_live_pnl_get_alltime_live_pnl_get
    intent: Get a user's all-time live P&L
    question: What is my all-time live P&L across all instruments?
  phrasing_ops: 1
  slug: level2-get-alltime-live-pnl-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get B2c Brokers API from Level2 — 1 operation(s) for get b2c brokers.
  name: Level2 Get B2c Brokers API
  phrasing_intents:
  - id: get_b2c_brokers_get_b2c_brokers_get
    intent: List B2C brokers for a user
    question: Which B2C brokers are set up for a given user?
  phrasing_ops: 1
  slug: level2-get-b2c-brokers-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Benchmark Performance API from Level2 — 1 operation(s) for get benchmark performance.
  name: Level2 Get Benchmark Performance API
  phrasing_intents:
  - id: get_benchmark_performance_get_benchmark_performance_get
    intent: Get benchmark performance for a strategy
    question: How is a strategy performing against its benchmarks?
  phrasing_ops: 1
  slug: level2-get-benchmark-performance-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Broker Api Keys API from Level2 — 1 operation(s) for get broker api keys.
  name: Level2 Get Broker Api Keys API
  phrasing_intents:
  - id: get_broker_api_keys_get_broker_api_keys_get
    intent: Get a broker's API keys
    question: How do I get the API keys for a broker?
  phrasing_ops: 1
  slug: level2-get-broker-api-keys-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Broker Specific Tickers API from Level2 — 1 operation(s) for get broker specific tickers.
  name: Level2 Get Broker Specific Tickers API
  phrasing_intents:
  - id: get_broker_specific_tickers_get_broker_specific_tickers_get
    intent: Get a broker's ticker symbols
    question: What ticker symbols does a specific brokerage account have?
  phrasing_ops: 1
  slug: level2-get-broker-specific-tickers-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Broker User Latency Slippage API from Level2 — 1 operation(s) for get broker user latency slippage.
  name: Level2 Get Broker User Latency Slippage API
  phrasing_intents:
  - id: get_broker_user_latency_slippage_get_broker_user_latency_slippage_get
    intent: Get a user's latency slippage
    question: How much slippage is a user seeing on their trades?
  phrasing_ops: 1
  slug: level2-get-broker-user-latency-slippage-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Broker User Stats API from Level2 — 1 operation(s) for get broker user stats.
  name: Level2 Get Broker User Stats API
  phrasing_intents:
  - id: get_broker_user_stats_get_broker_user_stats_get
    intent: Get a broker's user statistics
    question: How many users does a broker have?
  phrasing_ops: 1
  slug: level2-get-broker-user-stats-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Cohort Stats API from Level2 — 1 operation(s) for get cohort stats.
  name: Level2 Get Cohort Stats API
  phrasing_intents:
  - id: get_cohort_stats_get_cohort_stats_get
    intent: Get cohort statistics
    question: What are the statistics for a specific cohort?
  phrasing_ops: 1
  slug: level2-get-cohort-stats-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Connected Broker Details V2 API from Level2 — 1 operation(s) for get connected broker details v2.
  name: Level2 Get Connected Broker Details V2 API
  phrasing_intents:
  - id: get_connected_broker_details_v2_get_connected_broker_details_v2_get
    intent: Get a connected broker's details
    question: Which broker IDs are connected to a user?
  phrasing_ops: 1
  slug: level2-get-connected-broker-details-v2-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Copiers Data Broker Stats API from Level2 — 1 operation(s) for get copiers data broker stats.
  name: Level2 Get Copiers Data Broker Stats API
  phrasing_intents:
  - id: get_copiers_data_broker_stats_get_copiers_data_broker_stats_get
    intent: Get copiers data broker stats
    question: How do I get the copiers data broker stats for a user?
  phrasing_ops: 1
  slug: level2-get-copiers-data-broker-stats-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Ctrader Accounts API from Level2 — 1 operation(s) for get ctrader accounts.
  name: Level2 Get Ctrader Accounts API
  phrasing_intents:
  - id: get_ctrader_accounts_get_ctrader_accounts_get
    intent: List cTrader accounts available to an access token
    question: Which cTrader accounts does my access token have permission to use?
  phrasing_ops: 1
  slug: level2-get-ctrader-accounts-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Ctrader Instruments API from Level2 — 1 operation(s) for get ctrader instruments.
  name: Level2 Get Ctrader Instruments API
  phrasing_intents:
  - id: get_ctrader_instruments_get_ctrader_instruments_get
    intent: List cTrader instruments
    question: Which cTrader instruments are available to a user?
  phrasing_ops: 1
  slug: level2-get-ctrader-instruments-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Current Registered Count API from Level2 — 1 operation(s) for get current registered count.
  name: Level2 Get Current Registered Count API
  phrasing_intents:
  - id: get_current_registered_count_get_current_registered_count_get
    intent: Get the current registered count
    question: How many devices are currently registered?
  phrasing_ops: 1
  slug: level2-get-current-registered-count-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Deploy Live Stats API from Level2 — 1 operation(s) for get deploy live stats.
  name: Level2 Get Deploy Live Stats API
  phrasing_intents:
  - id: get_deploy_live_stats_get_deploy_live_stats_get
    intent: Get live stats for a deployment
    question: How do I see live stats for a deployment?
  phrasing_ops: 1
  slug: level2-get-deploy-live-stats-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Deployment Hint V2 API from Level2 — 1 operation(s) for get deployment hint v2.
  name: Level2 Get Deployment Hint V2 API
  phrasing_intents:
  - id: get_deployment_hint_v2_get_deployment_hint_v2_get
    intent: Get a deployment hint
    question: What deployment hint is set for a user's deployment?
  phrasing_ops: 1
  slug: level2-get-deployment-hint-v2-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Deployment Notifications API from Level2 — 1 operation(s) for get deployment notifications.
  name: Level2 Get Deployment Notifications API
  phrasing_intents:
  - id: get_deployment_notifications_get_deployment_notifications_get
    intent: List deployment notifications
    question: What deployment notifications has a user received?
  phrasing_ops: 1
  slug: level2-get-deployment-notifications-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Earnings Calendar API from Level2 — 1 operation(s) for get earnings calendar.
  name: Level2 Get Earnings Calendar API
  phrasing_intents:
  - id: get_earnings_calendar_get_earnings_calendar_get
    intent: Get the earnings calendar
    question: When are my earnings scheduled?
  phrasing_ops: 1
  slug: level2-get-earnings-calendar-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Explore Strategies API from Level2 — 1 operation(s) for get explore strategies.
  name: Level2 Get Explore Strategies API
  phrasing_intents:
  - id: get_explore_strategies_get_explore_strategies_get
    intent: List a user's explore strategies
    question: Which explore strategies are available to a user?
  phrasing_ops: 1
  slug: level2-get-explore-strategies-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Explore Strategy Favourites API from Level2 — 1 operation(s) for get explore strategy favourites.
  name: Level2 Get Explore Strategy Favourites API
  phrasing_intents:
  - id: get_explore_strategy_favourites_get_explore_strategy_favourites_get
    intent: List a user's explore strategy favourites
    question: Which explore strategies have I marked as favourites?
  phrasing_ops: 1
  slug: level2-get-explore-strategy-favourites-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Fcm Token Web API from Level2 — 1 operation(s) for get fcm token web.
  name: Level2 Get Fcm Token Web API
  phrasing_intents:
  - id: get_fcm_token_web_get_fcm_token_web_get
    intent: Get a web app FCM token
    question: How do I get the FCM token for a web app user?
  phrasing_ops: 1
  slug: level2-get-fcm-token-web-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Fennel Accounts API from Level2 — 1 operation(s) for get fennel accounts.
  name: Level2 Get Fennel Accounts API
  phrasing_intents:
  - id: get_fennel_accounts_get_fennel_accounts_get
    intent: List Fennel accounts
    question: Which Fennel accounts exist for my access token?
  phrasing_ops: 1
  slug: level2-get-fennel-accounts-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Global Order Book API from Level2 — 1 operation(s) for get global order book.
  name: Level2 Get Global Order Book API
  phrasing_intents:
  - id: get_global_order_book_get_global_order_book_get
    intent: Get the global order book
    question: What is the global order book for a user?
  phrasing_ops: 1
  slug: level2-get-global-order-book-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Indicator Data From Ai API from Level2 — 1 operation(s) for get indicator data from ai.
  name: Level2 Get Indicator Data From Ai API
  phrasing_intents:
  - id: get_indicator_data_from_ai_get_indicator_data_from_ai_get
    intent: Get an AI indicator value for a user
    question: What does a specific AI indicator show for a user?
  phrasing_ops: 1
  slug: level2-get-indicator-data-from-ai-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Instrument Suggestions V2 API from Level2 — 1 operation(s) for get instrument suggestions v2.
  name: Level2 Get Instrument Suggestions V2 API
  phrasing_intents:
  - id: get_instrument_suggestions_v2_get_instrument_suggestions_v2_get
    intent: Get suggested instruments for a user
    question: What instruments does the broker suggest for a user?
  phrasing_ops: 1
  slug: level2-get-instrument-suggestions-v2-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Leaderboard Stats API from Level2 — 1 operation(s) for get leaderboard stats.
  name: Level2 Get Leaderboard Stats API
  phrasing_intents:
  - id: get_leaderboard_stats_get_leaderboard_stats_get
    intent: Get leaderboard stats for a challenge
    question: How many players are on a challenge's leaderboard?
  phrasing_ops: 1
  slug: level2-get-leaderboard-stats-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Leverate Brokers API from Level2 — 1 operation(s) for get leverate brokers.
  name: Level2 Get Leverate Brokers API
  phrasing_intents:
  - id: get_leverate_brokers_get_leverate_brokers_get
    intent: Get Leverate brokers for a subdomain
    question: Which Leverate brokers are set up for my subdomain?
  phrasing_ops: 1
  slug: level2-get-leverate-brokers-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Leverate Instruments API from Level2 — 1 operation(s) for get leverate instruments.
  name: Level2 Get Leverate Instruments API
  phrasing_intents:
  - id: get_leverate_instruments_get_leverate_instruments_get
    intent: Get Leverate instruments for a user
    question: Which Leverate instruments are available to a user?
  phrasing_ops: 1
  slug: level2-get-leverate-instruments-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Live Deployment Strategies Volume API from Level2 — 1 operation(s) for get live deployment strategies volume.
  name: Level2 Get Live Deployment Strategies Volume API
  phrasing_intents:
  - id: get_live_deployment_strategies_volume_get_live_deployment_strategies_volume_get
    intent: Get volume for live deployment strategies
    question: How much volume is each of my live deployment strategies running?
  phrasing_ops: 1
  slug: level2-get-live-deployment-strategies-volume-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Live Deployments Aggregated Stats API from Level2 — 1 operation(s) for get live deployments aggregated stats.
  name: Level2 Get Live Deployments Aggregated Stats API
  phrasing_intents:
  - id: get_live_deployments_aggregated_stats_get_live_deployments_aggregated_stats_get
    intent: Get aggregated stats for a user's live deployments
    question: What are the aggregated stats for the live deployments of a given user?
  phrasing_ops: 1
  slug: level2-get-live-deployments-aggregated-stats-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Live Deployments Order Status API from Level2 — 1 operation(s) for get live deployments order status.
  name: Level2 Get Live Deployments Order Status API
  phrasing_intents:
  - id: get_live_deployments_order_status_get_live_deployments_order_status_get
    intent: Get live deployment order status
    question: What is the status of the live deployment orders for a user?
  phrasing_ops: 1
  slug: level2-get-live-deployments-order-status-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Live Deps Pnl API from Level2 — 1 operation(s) for get live deps pnl.
  name: Level2 Get Live Deps Pnl API
  phrasing_intents:
  - id: get_live_deps_pnl_get_live_deps_pnl_get
    intent: Get live P&L for deployments
    question: What is the live profit and loss for my deployments?
  phrasing_ops: 1
  slug: level2-get-live-deps-pnl-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Live Expired Strategies V2 API from Level2 — 1 operation(s) for get live expired strategies v2.
  name: Level2 Get Live Expired Strategies V2 API
  phrasing_intents:
  - id: get_live_expired_strategies_v2_get_live_expired_strategies_v2_get
    intent: List a user's live and expired strategies
    question: Which of my strategies are still live and which have expired?
  phrasing_ops: 1
  slug: level2-get-live-expired-strategies-v2-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Live Strategy Full Order Book API from Level2 — 1 operation(s) for get live strategy full order book.
  name: Level2 Get Live Strategy Full Order Book API
  phrasing_intents:
  - id: get_live_strategy_full_order_book_get_live_strategy_full_order_book_get
    intent: Get a strategy's full order book
    question: What is the full order book for one of my strategies?
  phrasing_ops: 1
  slug: level2-get-live-strategy-full-order-book-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Live Strategy Order Book API from Level2 — 1 operation(s) for get live strategy order book.
  name: Level2 Get Live Strategy Order Book API
  phrasing_intents:
  - id: get_live_strategy_order_book_get_live_strategy_order_book_get
    intent: Get a strategy's live order book
    question: What is the current live order book for a strategy?
  phrasing_ops: 1
  slug: level2-get-live-strategy-order-book-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Logos API from Level2 — 1 operation(s) for get logos.
  name: Level2 Get Logos API
  phrasing_intents:
  - id: get_logos_get_logos_get
    intent: Get logos for symbols
    question: Can I fetch the logos for a list of stock symbols?
  phrasing_ops: 1
  slug: level2-get-logos-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Main Pricing Plan Details API from Level2 — 1 operation(s) for get main pricing plan details.
  name: Level2 Get Main Pricing Plan Details API
  phrasing_intents:
  - id: get_main_pricing_plan_details_get_main_pricing_plan_details_get
    intent: Get details of a pricing plan
    question: What does the main pricing plan include?
  phrasing_ops: 1
  slug: level2-get-main-pricing-plan-details-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Market Scanner Pre Built Strategies API from Level2 — 1 operation(s) for get market scanner pre built strategies.
  name: Level2 Get Market Scanner Pre Built Strategies API
  phrasing_intents:
  - id: get_market_scanner_pre_built_strategies_get_market_scanner_pre_built_strategies_post
    intent: Get pre-built market scanner strategies
    question: What pre-built strategies does the market scanner offer?
  phrasing_ops: 1
  slug: level2-get-market-scanner-pre-built-strategies-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Market Scanner Strategies V2 API from Level2 — 1 operation(s) for get market scanner strategies v2.
  name: Level2 Get Market Scanner Strategies V2 API
  phrasing_intents:
  - id: get_market_scanner_strategies_v2_get_market_scanner_strategies_v2_get
    intent: List market scanner strategies
    question: Which market scanner strategies are set up for a user?
  phrasing_ops: 1
  slug: level2-get-market-scanner-strategies-v2-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Market Scanner Universes API from Level2 — 1 operation(s) for get market scanner universes.
  name: Level2 Get Market Scanner Universes API
  phrasing_intents:
  - id: get_market_scanner_universes_get_market_scanner_universes_get
    intent: List market scanner universes
    question: Which market scanner universes are available to me?
  phrasing_ops: 1
  slug: level2-get-market-scanner-universes-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Matchtrader Symbols API from Level2 — 1 operation(s) for get matchtrader symbols.
  name: Level2 Get Matchtrader Symbols API
  phrasing_intents:
  - id: get_matchtrader_symbols_get_matchtrader_symbols_get
    intent: List Matchtrader symbols
    question: Which Matchtrader symbols are available for trading?
  phrasing_ops: 1
  slug: level2-get-matchtrader-symbols-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Monitor Deployments Stats API from Level2 — 1 operation(s) for get monitor deployments stats.
  name: Level2 Get Monitor Deployments Stats API
  phrasing_intents:
  - id: get_monitor_deployments_stats_get_monitor_deployments_stats_get
    intent: Get monitor deployment statistics
    question: How many monitor deployments has a user deployed?
  phrasing_ops: 1
  slug: level2-get-monitor-deployments-stats-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Monthly Live Pnl API from Level2 — 1 operation(s) for get monthly live pnl.
  name: Level2 Get Monthly Live Pnl API
  phrasing_intents:
  - id: get_monthly_live_pnl_get_monthly_live_pnl_get
    intent: Get a user's monthly live P&L
    question: What is my live P&L for the current month?
  phrasing_ops: 1
  slug: level2-get-monthly-live-pnl-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Multi Asset Strategies API from Level2 — 1 operation(s) for get multi asset strategies.
  name: Level2 Get Multi Asset Strategies API
  phrasing_intents:
  - id: get_multi_asset_strategies_get_multi_asset_strategies_post
    intent: Get multi-asset strategies
    question: What multi-asset strategies are available to a user?
  phrasing_ops: 1
  slug: level2-get-multi-asset-strategies-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Notification Preference API from Level2 — 1 operation(s) for get notification preference.
  name: Level2 Get Notification Preference API
  phrasing_intents:
  - id: get_notification_preference_get_notification_preference_get
    intent: Get a user's notification preference
    question: Which notification preferences does a user have?
  phrasing_ops: 1
  slug: level2-get-notification-preference-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Open Live Order API from Level2 — 1 operation(s) for get open live order.
  name: Level2 Get Open Live Order API
  phrasing_intents:
  - id: get_open_live_order_get_open_live_order_get
    intent: Get the open live order for a deployment
    question: Which live order is open for a deployment right now?
  phrasing_ops: 1
  slug: level2-get-open-live-order-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get P L Live Deployed Strategies API from Level2 — 1 operation(s) for get p l live deployed strategies.
  name: Level2 Get P L Live Deployed Strategies API
  phrasing_intents:
  - id: get_p_l_live_deployed_strategies_get_p_l_live_deployed_strategies_get
    intent: List live P&L deployed strategies
    question: Which profit-and-loss strategies are deployed live for a user?
  phrasing_ops: 1
  slug: level2-get-p-l-live-deployed-strategies-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Post Trade Analysis API from Level2 — 1 operation(s) for get post trade analysis.
  name: Level2 Get Post Trade Analysis API
  phrasing_intents:
  - id: get_post_trade_analysis_get_post_trade_analysis_get
    intent: Get post-trade analysis for a deployment
    question: What did my post-trade analysis find for a deployment?
  phrasing_ops: 1
  slug: level2-get-post-trade-analysis-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Prediction Market Trending Events API from Level2 — 1 operation(s) for get prediction market trending events.
  name: Level2 Get Prediction Market Trending Events API
  phrasing_intents:
  - id: get_prediction_market_trending_events_get_prediction_market_trending_events_get
    intent: List trending prediction market events
    question: What prediction market events are trending right now?
  phrasing_ops: 1
  slug: level2-get-prediction-market-trending-events-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Profitability By Entry Probability API from Level2 — 1 operation(s) for get profitability by entry probability.
  name: Level2 Get Profitability By Entry Probability API
  phrasing_intents:
  - id: get_profitability_by_entry_probability_get_profitability_by_entry_probability_get
    intent: Get profitability by entry probability
    question: How likely is a given entry probability to be profitable?
  phrasing_ops: 1
  slug: level2-get-profitability-by-entry-probability-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Published Strategies API from Level2 — 1 operation(s) for get published strategies.
  name: Level2 Get Published Strategies API
  phrasing_intents:
  - id: get_published_strategies_get_published_strategies_get
    intent: List published strategies
    question: Which strategies have been published to the Level2 Hub?
  phrasing_ops: 1
  slug: level2-get-published-strategies-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Recent Fcm Token API from Level2 — 1 operation(s) for get recent fcm token.
  name: Level2 Get Recent Fcm Token API
  phrasing_intents:
  - id: get_recent_fcm_token_get_recent_fcm_token_get
    intent: Get a user's most recent FCM token
    question: What is the most recent Firebase Cloud Messaging token for a user?
  phrasing_ops: 1
  slug: level2-get-recent-fcm-token-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Recent Strategies API from Level2 — 1 operation(s) for get recent strategies.
  name: Level2 Get Recent Strategies API
  phrasing_intents:
  - id: get_recent_strategies_get_recent_strategies_get
    intent: List a user's recent strategies
    question: What strategies has a user worked on recently?
  phrasing_ops: 1
  slug: level2-get-recent-strategies-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Referred User Count API from Level2 — 1 operation(s) for get referred user count.
  name: Level2 Get Referred User Count API
  phrasing_intents:
  - id: get_referred_user_count_get_referred_user_count_get
    intent: Count users a user has referred
    question: How many users has a given user referred?
  phrasing_ops: 1
  slug: level2-get-referred-user-count-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Report Data API from Level2 — 1 operation(s) for get report data.
  name: Level2 Get Report Data API
  phrasing_intents:
  - id: get_report_data_get_report_data_get
    intent: Get a strategy's report data
    question: How do I pull the latest report data for one of my strategies?
  phrasing_ops: 1
  slug: level2-get-report-data-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Scanner Deployments API from Level2 — 1 operation(s) for get scanner deployments.
  name: Level2 Get Scanner Deployments API
  phrasing_intents:
  - id: get_scanner_deployments_get_scanner_deployments_post
    intent: List scanner deployments
    question: Which scanner deployments are running for a user?
  phrasing_ops: 1
  slug: level2-get-scanner-deployments-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Search Items Suggestions V2 API from Level2 — 1 operation(s) for get search items suggestions v2.
  name: Level2 Get Search Items Suggestions V2 API
  phrasing_intents:
  - id: get_search_items_suggestions_get_search_items_suggestions_v2_get
    intent: Suggest search items
    question: What items are suggested for my search?
  phrasing_ops: 1
  slug: level2-get-search-items-suggestions-v2-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Showcase Strategies API from Level2 — 1 operation(s) for get showcase strategies.
  name: Level2 Get Showcase Strategies API
  phrasing_intents:
  - id: get_showcase_strategies_get_showcase_strategies_get
    intent: Get a user's showcase strategies
    question: Which showcase strategies are available to a user?
  phrasing_ops: 1
  slug: level2-get-showcase-strategies-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Showcase Videos API from Level2 — 1 operation(s) for get showcase videos.
  name: Level2 Get Showcase Videos API
  phrasing_intents:
  - id: get_showcase_videos_get_showcase_videos_get
    intent: List showcase videos
    question: What showcase videos are available for my account?
  phrasing_ops: 1
  slug: level2-get-showcase-videos-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Strategies By User API from Level2 — 1 operation(s) for get strategies by user.
  name: Level2 Get Strategies By User API
  phrasing_intents:
  - id: get_strategies_get_strategies_by_user_get
    intent: List a user's strategies
    question: Which strategies does a particular user have?
  phrasing_ops: 1
  slug: level2-get-strategies-by-user-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Strategies Performance Metrics API from Level2 — 1 operation(s) for get strategies performance metrics.
  name: Level2 Get Strategies Performance Metrics API
  phrasing_intents:
  - id: get_strategies_performance_metrics_get_strategies_performance_metrics_get
    intent: Get performance metrics for strategies
    question: How do I pull performance metrics for my strategies?
  phrasing_ops: 1
  slug: level2-get-strategies-performance-metrics-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Strategy Add Ons API from Level2 — 1 operation(s) for get strategy add ons.
  name: Level2 Get Strategy Add Ons API
  phrasing_intents:
  - id: get_strategy_add_ons_get_strategy_add_ons_get
    intent: List add-ons for a strategy
    question: Which add-ons are attached to a strategy?
  phrasing_ops: 1
  slug: level2-get-strategy-add-ons-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Strategy Categories API from Level2 — 1 operation(s) for get strategy categories.
  name: Level2 Get Strategy Categories API
  phrasing_intents:
  - id: get_strategy_categories_get_strategy_categories_get
    intent: List strategy categories
    question: What strategy categories are available?
  phrasing_ops: 1
  slug: level2-get-strategy-categories-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Strategy Details API from Level2 — 1 operation(s) for get strategy details.
  name: Level2 Get Strategy Details API
  phrasing_intents:
  - id: get_strategy_details_get_strategy_details_get
    intent: Get a strategy's details
    question: What does a specific strategy do and how is it deployed?
  phrasing_ops: 1
  slug: level2-get-strategy-details-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Strategy Details Collab API from Level2 — 1 operation(s) for get strategy details collab.
  name: Level2 Get Strategy Details Collab API
  phrasing_intents:
  - id: get_strategy_details_collab_get_strategy_details_collab_get
    intent: Get a strategy's details for a user
    question: How do I see the details of a strategy a user is collaborating on?
  phrasing_ops: 1
  slug: level2-get-strategy-details-collab-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Strategy Details For Multiasset API from Level2 — 1 operation(s) for get strategy details for multiasset.
  name: Level2 Get Strategy Details For Multiasset API
  phrasing_intents:
  - id: get_strategy_details_for_multiasset_get_strategy_details_for_multiasset_get
    intent: Get a multiasset strategy's details
    question: What are the details of a multiasset strategy for a user?
  phrasing_ops: 1
  slug: level2-get-strategy-details-for-multiasset-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Strategy From Key API from Level2 — 1 operation(s) for get strategy from key.
  name: Level2 Get Strategy From Key API
  phrasing_intents:
  - id: get_strategy_from_key_get_strategy_from_key_get
    intent: Get a strategy by its key
    question: How do I look up a strategy when I only have its key?
  phrasing_ops: 1
  slug: level2-get-strategy-from-key-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Strategy Library API from Level2 — 1 operation(s) for get strategy library.
  name: Level2 Get Strategy Library API
  phrasing_intents:
  - id: get_strategy_library_get_strategy_library_get
    intent: List the strategy library
    question: What strategies are available in the strategy library?
  phrasing_ops: 1
  slug: level2-get-strategy-library-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Strategy Performance Stats API from Level2 — 1 operation(s) for get strategy performance stats.
  name: Level2 Get Strategy Performance Stats API
  phrasing_intents:
  - id: get_strategy_performance_stats_get_strategy_performance_stats_get
    intent: Get a user's strategy performance stats
    question: How is a user's strategy performing overall?
  phrasing_ops: 1
  slug: level2-get-strategy-performance-stats-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Swap Values API from Level2 — 1 operation(s) for get swap values.
  name: Level2 Get Swap Values API
  phrasing_intents:
  - id: get_swap_values_get_swap_values_get
    intent: Get swap values for a strategy
    question: What swap values are available for a strategy on a deployment?
  phrasing_ops: 1
  slug: level2-get-swap-values-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Symbol Data Tickers V3 API from Level2 — 1 operation(s) for get symbol data tickers v3.
  name: Level2 Get Symbol Data Tickers V3 API
  phrasing_intents:
  - id: get_symbol_data_tickers_v3_get_symbol_data_tickers_v3_get
    intent: Get Level2 ticker data for a symbol
    question: Can I pull Level2 depth data for a stock by its ticker?
  phrasing_ops: 1
  slug: level2-get-symbol-data-tickers-v3-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Symbol Data V2 API from Level2 — 1 operation(s) for get symbol data v2.
  name: Level2 Get Symbol Data V2 API
  phrasing_intents:
  - id: get_symbol_data_v2_get_symbol_data_v2_get
    intent: Get Level 2 market data for a ticker
    question: How do I get the Level 2 book for a stock?
  phrasing_ops: 1
  slug: level2-get-symbol-data-v2-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Symbols Details API from Level2 — 1 operation(s) for get symbols details.
  name: Level2 Get Symbols Details API
  phrasing_intents:
  - id: get_symbols_details_get_symbols_details_get
    intent: Get details for a list of symbols
    question: Can I fetch the details of several symbols in one request?
  phrasing_ops: 1
  slug: level2-get-symbols-details-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Ticker Data V2 API from Level2 — 1 operation(s) for get ticker data v2.
  name: Level2 Get Ticker Data V2 API
  phrasing_intents:
  - id: get_ticker_data_v2_get_ticker_data_v2_get
    intent: Get Level2 ticker data
    question: Can I pull Level2 ticker data for a strategy over a date range?
  phrasing_ops: 1
  slug: level2-get-ticker-data-v2-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Tickers Snapshot API from Level2 — 1 operation(s) for get tickers snapshot.
  name: Level2 Get Tickers Snapshot API
  phrasing_intents:
  - id: get_tickers_snapshot_get_tickers_snapshot_get
    intent: Get a snapshot of tickers
    question: Can I get the latest bid and ask for a list of tickers?
  phrasing_ops: 1
  slug: level2-get-tickers-snapshot-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Trader Stats API from Level2 — 1 operation(s) for get trader stats.
  name: Level2 Get Trader Stats API
  phrasing_intents:
  - id: get_trader_stats_get_trader_stats_get
    intent: Get a trader's stats
    question: How do I pull a trader's stats from Level2?
  phrasing_ops: 1
  slug: level2-get-trader-stats-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Trending Events API from Level2 — 1 operation(s) for get trending events.
  name: Level2 Get Trending Events API
  phrasing_intents:
  - id: get_trending_events_get_trending_events_get
    intent: Get trending events for a user
    question: What events are trending for a particular user?
  phrasing_ops: 1
  slug: level2-get-trending-events-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Trending Indicators API from Level2 — 1 operation(s) for get trending indicators.
  name: Level2 Get Trending Indicators API
  phrasing_intents:
  - id: get_trending_indicators_get_trending_indicators_get
    intent: Get trending indicators
    question: What indicators are trending right now?
  phrasing_ops: 1
  slug: level2-get-trending-indicators-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Trending Strategies API from Level2 — 1 operation(s) for get trending strategies.
  name: Level2 Get Trending Strategies API
  phrasing_intents:
  - id: get_trending_strategies_get_trending_strategies_get
    intent: Get trending strategies
    question: Which strategies are trending right now?
  phrasing_ops: 1
  slug: level2-get-trending-strategies-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Trending Traders API from Level2 — 1 operation(s) for get trending traders.
  name: Level2 Get Trending Traders API
  phrasing_intents:
  - id: get_trending_traders_get_trending_traders_get
    intent: Get trending traders
    question: Who are the most active traders on Level2 right now?
  phrasing_ops: 1
  slug: level2-get-trending-traders-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Tv Symbol API from Level2 — 1 operation(s) for get tv symbol.
  name: Level2 Get Tv Symbol API
  phrasing_intents:
  - id: get_tv_symbol_get_tv_symbol_get
    intent: Get a TV symbol
    question: What does a given TV symbol look like?
  phrasing_ops: 1
  slug: level2-get-tv-symbol-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get User Preferences API from Level2 — 1 operation(s) for get user preferences.
  name: Level2 Get User Preferences API
  phrasing_intents:
  - id: get_user_preferences_get_user_preferences_get
    intent: Get a user's preferences
    question: What preferences are set for a particular user?
  phrasing_ops: 1
  slug: level2-get-user-preferences-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get User Strategy Names API from Level2 — 1 operation(s) for get user strategy names.
  name: Level2 Get User Strategy Names API
  phrasing_intents:
  - id: get_user_strategy_names_get_user_strategy_names_get
    intent: List a user's strategy names
    question: Which strategy names belong to a given user?
  phrasing_ops: 1
  slug: level2-get-user-strategy-names-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get User Walkthrough Status API from Level2 — 1 operation(s) for get user walkthrough status.
  name: Level2 Get User Walkthrough Status API
  phrasing_intents:
  - id: get_user_walkthrough_status_get_user_walkthrough_status_get
    intent: Get a user's onboarding walkthrough status
    question: Has a specific user completed the onboarding walkthrough?
  phrasing_ops: 1
  slug: level2-get-user-walkthrough-status-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Get Yesterday Today Live Pnl API from Level2 — 1 operation(s) for get yesterday today live pnl.
  name: Level2 Get Yesterday Today Live Pnl API
  phrasing_intents:
  - id: get_yesterday_today_live_pnl_get_yesterday_today_live_pnl_get
    intent: Get yesterday, today and live P&L
    question: What was my P&L yesterday, today and live?
  phrasing_ops: 1
  slug: level2-get-yesterday-today-live-pnl-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Health API from Level2 — 1 operation(s) for health.
  name: Level2 Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check the API is running
    question: Is the Level2 API up and responding right now?
  phrasing_ops: 1
  slug: level2-health-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Ibkr Data Section API from Level2 — 1 operation(s) for ibkr data section.
  name: Level2 Ibkr Data Section API
  phrasing_intents:
  - id: ibkr_data_section_ibkr_data_section_get
    intent: Get the user's IBKR data section
    question: What does my Interactive Brokers data section contain?
  phrasing_ops: 1
  slug: level2-ibkr-data-section-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Join Us Form Main Web API from Level2 — 1 operation(s) for join us form main web.
  name: Level2 Join Us Form Main Web API
  phrasing_intents:
  - id: join_us_form_main_web_join_us_form_main_web_post
    intent: Submit a join-us form from the main web
    question: How do I submit a join-us form from the main web page?
  phrasing_ops: 1
  slug: level2-join-us-form-main-web-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Leverate Auth API from Level2 — 1 operation(s) for leverate auth.
  name: Level2 Leverate Auth API
  phrasing_intents:
  - id: leverate_auth_leverate_auth_post
    intent: Authenticate a broker with Leverate
    question: How do I authenticate a broker with Leverate?
  phrasing_ops: 1
  slug: level2-leverate-auth-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Leverate Util APIs API from Level2 — 3 operation(s) for leverate util apis.
  name: Level2 Leverate Util APIs API
  phrasing_intents:
  - id: validate_b_token_validate_b_token_get
    intent: Validate a B token
    question: How do I check that a B token is valid?
  - id: create_leverate_subdomain_secret_create_leverate_subdomain_secret_post
    intent: Create a Leverate subdomain secret
    question: How do I generate a Leverate subdomain secret for a broker?
  - id: generate_leverate_token_generate_leverate_token_post
    intent: Generate a Leverate token
    question: How do I generate a Leverate token for an account?
  phrasing_ops: 3
  slug: level2-leverate-util-apis-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Lightspeed API from Level2 — 1 operation(s) for lightspeed.
  name: Level2 Lightspeed API
  phrasing_intents:
  - id: lightspeed_update_account_balance_lightspeed_update_account_balance_post
    intent: Update an account's Lightspeed balance
    question: How do I adjust a customer's Lightspeed account balance?
  phrasing_ops: 1
  slug: level2-lightspeed-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Like Strategy API from Level2 — 1 operation(s) for like strategy.
  name: Level2 Like Strategy API
  phrasing_intents:
  - id: like_strategy_like_strategy_post
    intent: Like a strategy
    question: How do I like a strategy as a user?
  phrasing_ops: 1
  slug: level2-like-strategy-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Live Strategy Metrics API from Level2 — 1 operation(s) for live strategy metrics.
  name: Level2 Live Strategy Metrics API
  phrasing_intents:
  - id: live_strategy_metrics_live_strategy_metrics_get
    intent: Get live strategy metrics
    question: How do I see the live metrics for a strategy?
  phrasing_ops: 1
  slug: level2-live-strategy-metrics-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Login API from Level2 — 1 operation(s) for login.
  name: Level2 Login API
  phrasing_intents:
  - id: login_login_post
    intent: Log in to Level2 Hub Controller
    question: How do I log in to the Level2 Hub Controller web interface?
  phrasing_ops: 1
  slug: level2-login-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Login User Broker API from Level2 — 1 operation(s) for login user broker.
  name: Level2 Login User Broker API
  phrasing_intents:
  - id: login_user_broker_login_user_broker_post
    intent: Log in to a broker domain
    question: How do I log in to a broker's domain with my email and password?
  phrasing_ops: 1
  slug: level2-login-user-broker-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Marketplace Child Categories API from Level2 — 1 operation(s) for marketplace child categories.
  name: Level2 Marketplace Child Categories API
  phrasing_intents:
  - id: marketplace_child_categories_marketplace_child_categories_get
    intent: List child categories
    question: What child categories exist under a marketplace category?
  phrasing_ops: 1
  slug: level2-marketplace-child-categories-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Marketplace Entry Exit Dominance API from Level2 — 1 operation(s) for marketplace entry exit dominance.
  name: Level2 Marketplace Entry Exit Dominance API
  phrasing_intents:
  - id: marketplace_entry_exit_dominance_marketplace_entry_exit_dominance_get
    intent: Get marketplace entry and exit dominance
    question: Which assets dominate entry and exit in the marketplace?
  phrasing_ops: 1
  slug: level2-marketplace-entry-exit-dominance-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Marketplace Filter Authors API from Level2 — 1 operation(s) for marketplace filter authors.
  name: Level2 Marketplace Filter Authors API
  phrasing_intents:
  - id: marketplace_filter_authors_marketplace_filter_authors_post
    intent: Find authors on the marketplace
    question: Which authors on the marketplace have a win rate above 70%?
  phrasing_ops: 1
  slug: level2-marketplace-filter-authors-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Marketplace Filter Strategies API from Level2 — 1 operation(s) for marketplace filter strategies.
  name: Level2 Marketplace Filter Strategies API
  phrasing_intents:
  - id: marketplace_filter_strategies_marketplace_filter_strategies_post
    intent: Find strategies matching filter criteria
    question: Which strategies beat a 20% win rate over a given timeframe?
  phrasing_ops: 1
  slug: level2-marketplace-filter-strategies-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Marketplace List API from Level2 — 1 operation(s) for marketplace list.
  name: Level2 Marketplace List API
  phrasing_intents:
  - id: marketplace_list_marketplace_list_get
    intent: List the marketplace list
    question: What does the marketplace list contain?
  phrasing_ops: 1
  slug: level2-marketplace-list-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Marketplace Long Short Dominance API from Level2 — 1 operation(s) for marketplace long short dominance.
  name: Level2 Marketplace Long Short Dominance API
  phrasing_intents:
  - id: marketplace_long_short_dominance_marketplace_long_short_dominance_get
    intent: Get long-short dominance for the marketplace
    question: Which side is dominating the marketplace right now, long or short?
  phrasing_ops: 1
  slug: level2-marketplace-long-short-dominance-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Marketplace Parent Categories API from Level2 — 1 operation(s) for marketplace parent categories.
  name: Level2 Marketplace Parent Categories API
  phrasing_intents:
  - id: marketplace_parent_categories_marketplace_parent_categories_get
    intent: List marketplace parent categories
    question: What are the top-level parent categories in the marketplace?
  phrasing_ops: 1
  slug: level2-marketplace-parent-categories-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Marketplace Recent Trades API from Level2 — 1 operation(s) for marketplace recent trades.
  name: Level2 Marketplace Recent Trades API
  phrasing_intents:
  - id: marketplace_recent_trades_marketplace_recent_trades_get
    intent: List recent marketplace trades
    question: What trades have happened on the marketplace recently?
  phrasing_ops: 1
  slug: level2-marketplace-recent-trades-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Migrate Users API from Level2 — 1 operation(s) for migrate users.
  name: Level2 Migrate Users API
  phrasing_intents:
  - id: migrate_users_migrate_users_get
    intent: Start a user migration
    question: How do I kick off a user migration?
  phrasing_ops: 1
  slug: level2-migrate-users-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Migration API from Level2 — 1 operation(s) for migration.
  name: Level2 Migration API
  phrasing_intents:
  - id: migratio_migration_get
    intent: Check the migration status
    question: Is the migration to Level2 Hub Controller finished?
  phrasing_ops: 1
  slug: level2-migration-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Pre Built Strategies View Data API from Level2 — 1 operation(s) for pre built strategies view data.
  name: Level2 Pre Built Strategies View Data API
  phrasing_intents:
  - id: pre_built_strategies_view_data_pre_built_strategies_view_data_post
    intent: View pre-built strategy data
    question: Can I fetch the data behind a pre-built strategy?
  phrasing_ops: 1
  slug: level2-pre-built-strategies-view-data-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Prediction Market Candlesticks API from Level2 — 1 operation(s) for prediction market candlesticks.
  name: Level2 Prediction Market Candlesticks API
  phrasing_intents:
  - id: prediction_market_candlesticks_prediction_market_candlesticks_get
    intent: Get prediction market candlesticks
    question: Can I get candlestick data for a prediction market ticker?
  phrasing_ops: 1
  slug: level2-prediction-market-candlesticks-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Prediction Market Event Details API from Level2 — 1 operation(s) for prediction market event details.
  name: Level2 Prediction Market Event Details API
  phrasing_intents:
  - id: prediction_market_event_details_prediction_market_event_details_get
    intent: Get prediction market event details
    question: What are the details of a prediction market event for a user?
  phrasing_ops: 1
  slug: level2-prediction-market-event-details-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Prediction Market Event Readable Names API from Level2 — 1 operation(s) for prediction market event readable names.
  name: Level2 Prediction Market Event Readable Names API
  phrasing_intents:
  - id: prediction_market_event_readable_names_prediction_market_event_readable_names_get
    intent: Get readable names for a prediction event
    question: What readable name does a prediction market event have for a given ticker?
  phrasing_ops: 1
  slug: level2-prediction-market-event-readable-names-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Prediction Market Events API from Level2 — 1 operation(s) for prediction market events.
  name: Level2 Prediction Market Events API
  phrasing_intents:
  - id: prediction_market_events_prediction_market_events_get
    intent: List prediction market events
    question: What prediction market events has a user participated in?
  phrasing_ops: 1
  slug: level2-prediction-market-events-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Prediction Market Strict Sl API from Level2 — 1 operation(s) for prediction market strict sl.
  name: Level2 Prediction Market Strict Sl API
  phrasing_intents:
  - id: prediction_market_strict_sl_prediction_market_strict_sl_get
    intent: Get a user's prediction market strategy
    question: How do I see the prediction market for a user and strategy?
  phrasing_ops: 1
  slug: level2-prediction-market-strict-sl-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Profile Publish Strategy API from Level2 — 1 operation(s) for profile publish strategy.
  name: Level2 Profile Publish Strategy API
  phrasing_intents:
  - id: profile_publish_strategy_profile_publish_strategy_post
    intent: Set a profile's publish strategy
    question: How do I change which strategy a user's profile uses for publishing?
  phrasing_ops: 1
  slug: level2-profile-publish-strategy-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Public Connection Url API from Level2 — 1 operation(s) for public connection url.
  name: Level2 Public Connection Url API
  phrasing_intents:
  - id: public_connection_url_public_connection_url_get
    intent: Get the public connection URL
    question: How do I get the public connection URL for a user?
  phrasing_ops: 1
  slug: level2-public-connection-url-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Publish Explore Strategy API from Level2 — 1 operation(s) for publish explore strategy.
  name: Level2 Publish Explore Strategy API
  phrasing_intents:
  - id: publish_explore_strategy_publish_explore_strategy_post
    intent: Publish an Explore strategy
    question: How do I publish an Explore strategy for a user?
  phrasing_ops: 1
  slug: level2-publish-explore-strategy-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Publish To Marketplace API from Level2 — 1 operation(s) for publish to marketplace.
  name: Level2 Publish To Marketplace API
  phrasing_intents:
  - id: publish_to_marketplace_publish_to_marketplace_get
    intent: Publish a strategy to the marketplace
    question: How do I publish a strategy to the marketplace?
  phrasing_ops: 1
  slug: level2-publish-to-marketplace-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Read Deployment Notifications API from Level2 — 1 operation(s) for read deployment notifications.
  name: Level2 Read Deployment Notifications API
  phrasing_intents:
  - id: read_deployment_notifications_read_deployment_notifications_post
    intent: Read deployment notifications
    question: How do I read deployment notifications for a user?
  phrasing_ops: 1
  slug: level2-read-deployment-notifications-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Register Fcm Token API from Level2 — 1 operation(s) for register fcm token.
  name: Level2 Register Fcm Token API
  phrasing_intents:
  - id: register_fcm_token_register_fcm_token_post
    intent: Register an FCM token for a user
    question: How do I register a Firebase Cloud Messaging token for a user?
  phrasing_ops: 1
  slug: level2-register-fcm-token-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Register Login API from Level2 — 1 operation(s) for register login.
  name: Level2 Register Login API
  phrasing_intents:
  - id: register_login_register_login_post
    intent: Register a login
    question: How do I register a login for a user?
  phrasing_ops: 1
  slug: level2-register-login-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Register User API from Level2 — 1 operation(s) for register user.
  name: Level2 Register User API
  phrasing_intents:
  - id: register_user_register_user_post
    intent: Register a new user
    question: How do I register a new user with Level2?
  phrasing_ops: 1
  slug: level2-register-user-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Register User Broker API from Level2 — 1 operation(s) for register user broker.
  name: Level2 Register User Broker API
  phrasing_intents:
  - id: register_user_broker_register_user_broker_post
    intent: Register a user broker
    question: How do I register a broker for a user?
  phrasing_ops: 1
  slug: level2-register-user-broker-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Remove Subscription API from Level2 — 1 operation(s) for remove subscription.
  name: Level2 Remove Subscription API
  phrasing_intents:
  - id: remove_subscription_remove_subscription_get
    intent: Remove a subscription
    question: How do I remove a subscription for a customer?
  phrasing_ops: 1
  slug: level2-remove-subscription-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Reset Broker Configuration API from Level2 — 1 operation(s) for reset broker configuration.
  name: Level2 Reset Broker Configuration API
  phrasing_intents:
  - id: reset_broker_configuration_reset_broker_configuration_post
    intent: Reset a broker's configuration
    question: How do I reset the configuration of a broker?
  phrasing_ops: 1
  slug: level2-reset-broker-configuration-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Reset Password API from Level2 — 1 operation(s) for reset password.
  name: Level2 Reset Password API
  phrasing_intents:
  - id: reset_password_reset_password_post
    intent: Reset a user's password with an OTP
    question: How do I reset a user's password using a one-time code?
  phrasing_ops: 1
  slug: level2-reset-password-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Reset User Broker Configuration API from Level2 — 1 operation(s) for reset user broker configuration.
  name: Level2 Reset User Broker Configuration API
  phrasing_intents:
  - id: reset_user_broker_configuration_reset_user_broker_configuration_post
    intent: Reset a user's broker configuration
    question: How do I reset a user's broker configuration back to defaults?
  phrasing_ops: 1
  slug: level2-reset-user-broker-configuration-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Save Addons API from Level2 — 1 operation(s) for save addons.
  name: Level2 Save Addons API
  phrasing_intents:
  - id: save_addons_save_addons_post
    intent: Save a user's add-ons
    question: How do I save a user's add-ons for a strategy?
  phrasing_ops: 1
  slug: level2-save-addons-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Save Broker Api Keys API from Level2 — 1 operation(s) for save broker api keys.
  name: Level2 Save Broker Api Keys API
  phrasing_intents:
  - id: save_broker_api_keys_save_broker_api_keys_post
    intent: Save a broker's API keys
    question: How do I store a broker's API key and secret for trading?
  phrasing_ops: 1
  slug: level2-save-broker-api-keys-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Save Broker Api Keys V2 API from Level2 — 1 operation(s) for save broker api keys v2.
  name: Level2 Save Broker Api Keys V2 API
  phrasing_intents:
  - id: save_broker_api_keys_v2_save_broker_api_keys_v2_post
    intent: Save a broker API key
    question: How do I store a broker's API key and secret for a user?
  phrasing_ops: 1
  slug: level2-save-broker-api-keys-v2-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Save Strategy API from Level2 — 1 operation(s) for save strategy.
  name: Level2 Save Strategy API
  phrasing_intents:
  - id: save_strategy_save_strategy_post
    intent: Save a strategy
    question: How do I save a strategy to the Level2 Hub?
  phrasing_ops: 1
  slug: level2-save-strategy-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Search Category Name API from Level2 — 1 operation(s) for search category name.
  name: Level2 Search Category Name API
  phrasing_intents:
  - id: search_category_name_search_category_name_get
    intent: Search a category by name
    question: How do I find a category whose name contains a word?
  phrasing_ops: 1
  slug: level2-search-category-name-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Search Explore Strategies API from Level2 — 1 operation(s) for search explore strategies.
  name: Level2 Search Explore Strategies API
  phrasing_intents:
  - id: search_explore_strategies_search_explore_strategies_post
    intent: Search explore strategies
    question: How do I find explore strategies that match a term?
  phrasing_ops: 1
  slug: level2-search-explore-strategies-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Search Marketplace API from Level2 — 1 operation(s) for search marketplace.
  name: Level2 Search Marketplace API
  phrasing_intents:
  - id: search_marketplace_search_marketplace_get
    intent: Search the marketplace
    question: How do I find products in the Level2 marketplace?
  phrasing_ops: 1
  slug: level2-search-marketplace-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Search Trending Traders API from Level2 — 1 operation(s) for search trending traders.
  name: Level2 Search Trending Traders API
  phrasing_intents:
  - id: search_trending_traders_search_trending_traders_get
    intent: Find trending traders by name
    question: Which traders are trending on Level2 right now?
  phrasing_ops: 1
  slug: level2-search-trending-traders-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Send Canvas Attendance API from Level2 — 1 operation(s) for send canvas attendance.
  name: Level2 Send Canvas Attendance API
  phrasing_intents:
  - id: send_canvas_attendance_send_canvas_attendance_post
    intent: Send attendance to Canvas
    question: How do I push a student's attendance from Level2 to Canvas?
  phrasing_ops: 1
  slug: level2-send-canvas-attendance-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Send Engine Email API from Level2 — 1 operation(s) for send engine email.
  name: Level2 Send Engine Email API
  phrasing_intents:
  - id: send_engine_email_send_engine_email_get
    intent: Send an email through the send engine
    question: How do I send an email to a user through the send engine?
  phrasing_ops: 1
  slug: level2-send-engine-email-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Send Otp Password Reset API from Level2 — 1 operation(s) for send otp password reset.
  name: Level2 Send Otp Password Reset API
  phrasing_intents:
  - id: send_otp_password_reset_send_otp_password_reset_post
    intent: Send a password reset OTP to an email
    question: How do I send a one-time password to reset a user's password?
  phrasing_ops: 1
  slug: level2-send-otp-password-reset-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Send Sms Otp API from Level2 — 1 operation(s) for send sms otp.
  name: Level2 Send Sms Otp API
  phrasing_intents:
  - id: send_sms_otp_send_sms_otp_post
    intent: Send a one-time passcode by SMS
    question: How do I send a text message OTP to a user's phone?
  phrasing_ops: 1
  slug: level2-send-sms-otp-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Session API from Level2 — 1 operation(s) for session.
  name: Level2 Session API
  phrasing_intents:
  - id: relogin_session_relogin_post
    intent: Relogin the current session
    question: How do I force a relogin to refresh my current session?
  phrasing_ops: 1
  slug: level2-session-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Set Language Preference API from Level2 — 1 operation(s) for set language preference.
  name: Level2 Set Language Preference API
  phrasing_intents:
  - id: set_language_preference_set_language_preference_post
    intent: Set a user's language preference
    question: How do I change the language a user sees in the Level2 Hub?
  phrasing_ops: 1
  slug: level2-set-language-preference-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Set Notification Config API from Level2 — 1 operation(s) for set notification config.
  name: Level2 Set Notification Config API
  phrasing_intents:
  - id: set_notification_config_set_notification_config_post
    intent: Set a user's notification config
    question: How do I set a user's webhook and email notification config?
  phrasing_ops: 1
  slug: level2-set-notification-config-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Set Notification Preference API from Level2 — 1 operation(s) for set notification preference.
  name: Level2 Set Notification Preference API
  phrasing_intents:
  - id: set_notification_preference_set_notification_preference_post
    intent: Set a user's notification preference
    question: How do I get a user's webhook or email notifications turned on?
  phrasing_ops: 1
  slug: level2-set-notification-preference-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Set Nudges Tracker API from Level2 — 1 operation(s) for set nudges tracker.
  name: Level2 Set Nudges Tracker API
  phrasing_intents:
  - id: set_nudges_tracker_set_nudges_tracker_post
    intent: Set a user's nudges tracker value
    question: How do I set the nudges tracker value for a user?
  phrasing_ops: 1
  slug: level2-set-nudges-tracker-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Set Strategy Size API from Level2 — 1 operation(s) for set strategy size.
  name: Level2 Set Strategy Size API
  phrasing_intents:
  - id: set_strategy_size_set_strategy_size_post
    intent: Set a strategy's size
    question: How do I change the size of a strategy?
  phrasing_ops: 1
  slug: level2-set-strategy-size-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Set User Walkthrough Status API from Level2 — 1 operation(s) for set user walkthrough status.
  name: Level2 Set User Walkthrough Status API
  phrasing_intents:
  - id: set_user_walkthrough_status_set_user_walkthrough_status_post
    intent: Set a user's walkthrough stage
    question: How do I mark a user's onboarding walkthrough as complete?
  phrasing_ops: 1
  slug: level2-set-user-walkthrough-status-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Share Invitation API from Level2 — 1 operation(s) for share invitation.
  name: Level2 Share Invitation API
  phrasing_intents:
  - id: share_invitation_share_invitation_post
    intent: Invite users to a share link
    question: How do I invite several people to a share link?
  phrasing_ops: 1
  slug: level2-share-invitation-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Strategy Trainer Try Action V2 API from Level2 — 1 operation(s) for strategy trainer try action v2.
  name: Level2 Strategy Trainer Try Action V2 API
  phrasing_intents:
  - id: strategy_trainer_try_action_v2_strategy_trainer_try_action_v2_get
    intent: Try a strategy action in the trainer
    question: Can I test a single action from a strategy in the strategy trainer?
  phrasing_ops: 1
  slug: level2-strategy-trainer-try-action-v2-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Strategy Trainer Try Tpsl V2 API from Level2 — 1 operation(s) for strategy trainer try tpsl v2.
  name: Level2 Strategy Trainer Try Tpsl V2 API
  phrasing_intents:
  - id: strategy_trainer_try_tpsl_v2_strategy_trainer_try_tpsl_v2_get
    intent: Try a take-profit and stop-loss on a strategy
    question: Can I test a take-profit and stop-loss on a strategy without placing live trades?
  phrasing_ops: 1
  slug: level2-strategy-trainer-try-tpsl-v2-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Stripe API from Level2 — 1 operation(s) for stripe.
  name: Level2 Stripe API
  phrasing_intents:
  - id: stripe_webhook_stripe_webhook_post
    intent: Receive Stripe webhook events
    question: How does Stripe send payment events to my server?
  phrasing_ops: 1
  slug: level2-stripe-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Submit Email For Video API from Level2 — 1 operation(s) for submit email for video.
  name: Level2 Submit Email For Video API
  phrasing_intents:
  - id: submit_email_for_video_submit_email_for_video_get
    intent: Submit an email to start a video
    question: How do I start a video by submitting an email address?
  phrasing_ops: 1
  slug: level2-submit-email-for-video-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Support Request API from Level2 — 1 operation(s) for support request.
  name: Level2 Support Request API
  phrasing_intents:
  - id: support_request_support_request_post
    intent: Submit a support request
    question: How do I open a support ticket from my app?
  phrasing_ops: 1
  slug: level2-support-request-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Tess API from Level2 — 1 operation(s) for tess.
  name: Level2 Tess API
  phrasing_intents:
  - id: tess_tess_get
    intent: Get the Tess service status
    question: Is the Tess service up and responding?
  phrasing_ops: 1
  slug: level2-tess-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Test Twitter API from Level2 — 1 operation(s) for test twitter.
  name: Level2 Test Twitter API
  phrasing_intents:
  - id: test_twitter_test_twitter_get
    intent: Test the Twitter integration
    question: Is the Twitter integration working?
  phrasing_ops: 1
  slug: level2-test-twitter-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Trading Challenge Cambridge API from Level2 — 1 operation(s) for trading challenge cambridge.
  name: Level2 Trading Challenge Cambridge API
  phrasing_intents:
  - id: tccam_trading_challenge_cambridge_get
    intent: Get the Cambridge trading challenge
    question: What is the Cambridge trading challenge?
  phrasing_ops: 1
  slug: level2-trading-challenge-cambridge-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Trading Challenge Email API from Level2 — 1 operation(s) for trading challenge email.
  name: Level2 Trading Challenge Email API
  phrasing_intents:
  - id: tcemail_trading_challenge_email_get
    intent: Get the trading challenge email
    question: Where can I read the email sent to traders in the trading challenge?
  phrasing_ops: 1
  slug: level2-trading-challenge-email-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Trading Challenge Oxford API from Level2 — 1 operation(s) for trading challenge oxford.
  name: Level2 Trading Challenge Oxford API
  phrasing_intents:
  - id: tccam_trading_challenge_oxford_get
    intent: Get the Oxford trading challenge
    question: What does the Oxford trading challenge ask?
  phrasing_ops: 1
  slug: level2-trading-challenge-oxford-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Trading Challenge Tracker API from Level2 — 1 operation(s) for trading challenge tracker.
  name: Level2 Trading Challenge Tracker API
  phrasing_intents:
  - id: trading_challenge_tracker_trading_challenge_tracker_get
    intent: Track a trading challenge
    question: How do I see the tracker for a challenge type?
  phrasing_ops: 1
  slug: level2-trading-challenge-tracker-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Trading Challenge Ww API from Level2 — 1 operation(s) for trading challenge ww.
  name: Level2 Trading Challenge Ww API
  phrasing_intents:
  - id: tcww_trading_challenge_ww_get
    intent: Get the worldwide trading challenge
    question: What is the worldwide trading challenge?
  phrasing_ops: 1
  slug: level2-trading-challenge-ww-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Undeploy Live Deployment API from Level2 — 1 operation(s) for undeploy live deployment.
  name: Level2 Undeploy Live Deployment API
  phrasing_intents:
  - id: undeploy_live_deployment_undeploy_live_deployment_get
    intent: Undeploy a live deployment
    question: How do I undeploy a live deployment?
  phrasing_ops: 1
  slug: level2-undeploy-live-deployment-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Undeploy Live Multi Asset Strategy API from Level2 — 1 operation(s) for undeploy live multi asset strategy.
  name: Level2 Undeploy Live Multi Asset Strategy API
  phrasing_intents:
  - id: undeploy_live_multi_asset_strategy_undeploy_live_multi_asset_strategy_post
    intent: Undeploy a live multi-asset strategy
    question: How do I take a live multi-asset strategy off the market?
  phrasing_ops: 1
  slug: level2-undeploy-live-multi-asset-strategy-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Undeploy Live Strategy API from Level2 — 1 operation(s) for undeploy live strategy.
  name: Level2 Undeploy Live Strategy API
  phrasing_intents:
  - id: undeploy_live_strategy_undeploy_live_strategy_post
    intent: Undeploy a live strategy
    question: How do I take a live strategy out of production?
  phrasing_ops: 1
  slug: level2-undeploy-live-strategy-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Undeploy Notification Strategy API from Level2 — 1 operation(s) for undeploy notification strategy.
  name: Level2 Undeploy Notification Strategy API
  phrasing_intents:
  - id: undeploy_notification_strategy_undeploy_notification_strategy_post
    intent: Undeploy a notification strategy
    question: How do I undeploy a notification strategy from a deployment?
  phrasing_ops: 1
  slug: level2-undeploy-notification-strategy-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Undeploy Scanner API from Level2 — 1 operation(s) for undeploy scanner.
  name: Level2 Undeploy Scanner API
  phrasing_intents:
  - id: undeploy_scanner_undeploy_scanner_post
    intent: Undeploy a scanner deployment
    question: How do I undeploy a scanner that's running in a deployment?
  phrasing_ops: 1
  slug: level2-undeploy-scanner-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Unlike Strategy API from Level2 — 1 operation(s) for unlike strategy.
  name: Level2 Unlike Strategy API
  phrasing_intents:
  - id: unlike_strategy_unlike_strategy_post
    intent: Unlike a strategy
    question: How do I unlike a strategy a user no longer wants?
  phrasing_ops: 1
  slug: level2-unlike-strategy-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Unlok Util APIs API from Level2 — 2 operation(s) for unlok util apis.
  name: Level2 Unlok Util APIs API
  phrasing_intents:
  - id: generate_unlok_token_unlok_generate_token_post
    intent: Generate an Unlok token for a server
    question: How do I get an Unlok token for a broker server?
  - id: unlok_auth_unlok_auth_post
    intent: Get an auth token for the Unlok API
    question: How do I get a token to call the Unlok API?
  phrasing_ops: 2
  slug: level2-unlok-util-apis-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Update Live Deployment Flag API from Level2 — 1 operation(s) for update live deployment flag.
  name: Level2 Update Live Deployment Flag API
  phrasing_intents:
  - id: update_live_deployment_flag_update_live_deployment_flag_post
    intent: Set the live deployment flag
    question: How do I mark a deployment as live?
  phrasing_ops: 1
  slug: level2-update-live-deployment-flag-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Update Live Deployment Order Flag API from Level2 — 1 operation(s) for update live deployment order flag.
  name: Level2 Update Live Deployment Order Flag API
  phrasing_intents:
  - id: update_live_deployment_order_flag_update_live_deployment_order_flag_post
    intent: Set the live deployment order flag
    question: How do I turn on the live deployment order flag for a deployment?
  phrasing_ops: 1
  slug: level2-update-live-deployment-order-flag-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Update Live Order API from Level2 — 1 operation(s) for update live order.
  name: Level2 Update Live Order API
  phrasing_intents:
  - id: update_live_order_update_live_order_post
    intent: Update a live order
    question: Can I update a live order that is already in progress?
  phrasing_ops: 1
  slug: level2-update-live-order-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Update Live Trade API from Level2 — 1 operation(s) for update live trade.
  name: Level2 Update Live Trade API
  phrasing_intents:
  - id: update_live_trade_update_live_trade_post
    intent: Update a live trade
    question: How do I update the close value of a live trade?
  phrasing_ops: 1
  slug: level2-update-live-trade-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Update Live Trade In Order Book API from Level2 — 1 operation(s) for update live trade in order book.
  name: Level2 Update Live Trade In Order Book API
  phrasing_intents:
  - id: update_live_trade_in_order_book_update_live_trade_in_order_book_post
    intent: Update the live trade in an order book
    question: How do I push a live trade into an order book?
  phrasing_ops: 1
  slug: level2-update-live-trade-in-order-book-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Update Market Scanner Universe API from Level2 — 1 operation(s) for update market scanner universe.
  name: Level2 Update Market Scanner Universe API
  phrasing_intents:
  - id: update_market_scanner_universe_update_market_scanner_universe_post
    intent: Update a market scanner universe
    question: How do I add new stocks to a market scanner universe?
  phrasing_ops: 1
  slug: level2-update-market-scanner-universe-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Update User Description API from Level2 — 1 operation(s) for update user description.
  name: Level2 Update User Description API
  phrasing_intents:
  - id: update_user_description_update_user_description_post
    intent: Update a user's description
    question: How do I change a user's description?
  phrasing_ops: 1
  slug: level2-update-user-description-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Update User Preferences API from Level2 — 1 operation(s) for update user preferences.
  name: Level2 Update User Preferences API
  phrasing_intents:
  - id: update_user_preferences_update_user_preferences_post
    intent: Update a user's trading preferences
    question: How do I set a user's risk tolerance and asset class for trading?
  phrasing_ops: 1
  slug: level2-update-user-preferences-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Update User Socials API from Level2 — 1 operation(s) for update user socials.
  name: Level2 Update User Socials API
  phrasing_intents:
  - id: update_user_socials_update_user_socials_post
    intent: Update a user's social media links
    question: How do I set a user's Twitter and LinkedIn profile links?
  phrasing_ops: 1
  slug: level2-update-user-socials-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Upgrade Plan API from Level2 — 1 operation(s) for upgrade plan.
  name: Level2 Upgrade Plan API
  phrasing_intents:
  - id: upgrade_plan_upgrade_plan_post
    intent: Upgrade a user's plan
    question: How do I upgrade a user's plan?
  phrasing_ops: 1
  slug: level2-upgrade-plan-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Upload Backtest Report V2 API from Level2 — 1 operation(s) for upload backtest report v2.
  name: Level2 Upload Backtest Report V2 API
  phrasing_intents:
  - id: upload_backtest_report_v2_upload_backtest_report_v2_post
    intent: Upload a backtest report
    question: How do I upload a backtest report to the hub?
  phrasing_ops: 1
  slug: level2-upload-backtest-report-v2-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Upload Profile Image API from Level2 — 1 operation(s) for upload profile image.
  name: Level2 Upload Profile Image API
  phrasing_intents:
  - id: upload_profile_image_upload_profile_image_post
    intent: Upload a user's profile image
    question: How do I upload a profile photo for a user?
  phrasing_ops: 1
  slug: level2-upload-profile-image-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Upload Strategy Image API from Level2 — 1 operation(s) for upload strategy image.
  name: Level2 Upload Strategy Image API
  phrasing_intents:
  - id: upload_strategy_image_upload_strategy_image_post
    intent: Upload an image for a strategy
    question: How do I upload a strategy image for a keygen?
  phrasing_ops: 1
  slug: level2-upload-strategy-image-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Validate Sms Otp API from Level2 — 1 operation(s) for validate sms otp.
  name: Level2 Validate Sms Otp API
  phrasing_intents:
  - id: validate_sms_otp_validate_sms_otp_post
    intent: Validate an SMS one-time password
    question: How do I confirm a customer's phone number with an SMS code?
  phrasing_ops: 1
  slug: level2-validate-sms-otp-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Verify Otp Token API from Level2 — 1 operation(s) for verify otp token.
  name: Level2 Verify Otp Token API
  phrasing_intents:
  - id: verify_otp_token_verify_otp_token_post
    intent: Verify an OTP token
    question: How do I confirm a one-time password a user typed in?
  phrasing_ops: 1
  slug: level2-verify-otp-token-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Verify Session API from Level2 — 1 operation(s) for verify session.
  name: Level2 Verify Session API
  phrasing_intents:
  - id: verify_session_verify_session_post
    intent: Verify a session
    question: How do I verify a session in Level2?
  phrasing_ops: 1
  slug: level2-verify-session-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Verify User Account API from Level2 — 1 operation(s) for verify user account.
  name: Level2 Verify User Account API
  phrasing_intents:
  - id: verify_user_account_verify_user_account_post
    intent: Verify a user's account with a token
    question: How do I confirm a user's account using the verification token?
  phrasing_ops: 1
  slug: level2-verify-user-account-api
- baseURL: https://hub2.trylevel2.com
  baseurl_source: declared
  description: The Verify User API from Level2 — 1 operation(s) for verify user.
  name: Level2 Verify User API
  phrasing_intents:
  - id: verify_user_verify_user_post
    intent: Verify a user's identity
    question: How do I verify a user's identity with Level2?
  phrasing_ops: 1
  slug: level2-verify-user-api
artifact_total: 293
collections:
- collection_type: open
  name: Level2 Strategy Builder Backtesting API
  slug: open-level2-backtesting-api
- collection_type: open
  name: Level2 Strategy Builder Backtesting Discovery API
  slug: open-level2-discovery-api
- collection_type: open
  name: Level2 Strategy Builder Backtesting Market Data API
  slug: open-level2-market-data-api
- collection_type: open
  name: Level2 Strategy Builder Backtesting Strategies API
  slug: open-level2-strategies-api
- collection_type: open
  name: Level2 Strategy Builder API
  slug: open-level2-strategy-builder
- collection_type: open
  name: Level2 Strategy Builder Backtesting Technical Analysis API
  slug: open-level2-technical-analysis-api
- collection_type: open
  name: Level2 TradeStation Integration API
  slug: open-level2-tradestation-integration
- collection_type: open
  name: Level2 Strategy Builder Backtesting Users API
  slug: open-level2-users-api
common:
- group: other
  href: https://artifacts.apis.io/level2/capabilities/level2-capability-edges.yml
  title: Level2 Business Capability Map
  type: CapabilityMap
  url: capabilities/level2-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/level2/agentic-access/level2-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/level2-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/level2/security/level2-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/level2-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/level2/security/level2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/level2-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/level2/authentication/level2-authentication.yml
  title: ''
  type: Authentication
  url: authentication/level2-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mylevel2
- group: company
  title: ''
  type: Website
  url: https://www.trylevel2.com
- group: design
  href: https://artifacts.apis.io/level2/json-ld/level2-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/level2-context.jsonld
- group: docs
  href: https://artifacts.apis.io/level2/json-schema/level2-strategy-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/level2-strategy-schema.json
- group: agent
  href: https://artifacts.apis.io/level2/llms/level2-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/level2-llms.txt
- group: agent
  href: https://artifacts.apis.io/level2/well-known/level2-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/level2-well-known.yml
- group: auth
  href: https://artifacts.apis.io/level2/well-known/level2-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/level2-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.trylevel2.com/security
- group: agent
  href: https://artifacts.apis.io/level2/mcp/level2-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/level2-mcp.yml
- group: other
  href: https://artifacts.apis.io/level2/overlays/level2-hub-controller-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/level2-hub-controller-overlay.yaml
- group: design
  href: https://artifacts.apis.io/level2/conformance/level2-conformance.yml
  title: ''
  type: Conformance
  url: conformance/level2-conformance.yml
- group: design
  href: https://artifacts.apis.io/level2/errors/level2-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/level2-problem-types.yml
- group: design
  href: https://artifacts.apis.io/level2/lifecycle/level2-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/level2-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/level2/conventions/level2-conventions.yml
  title: ''
  type: Conventions
  url: conventions/level2-conventions.yml
- group: start
  href: https://artifacts.apis.io/level2/sandbox/level2-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/level2-sandbox.yml
- group: design
  href: https://artifacts.apis.io/level2/components/level2-components.yml
  title: ''
  type: Components
  url: components/level2-components.yml
- group: design
  href: https://artifacts.apis.io/level2/data-model/level2-data-model.yml
  title: ''
  type: DataModel
  url: data-model/level2-data-model.yml
- group: agent
  href: https://artifacts.apis.io/level2/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/level2/packages/level2-packages.yml
  title: ''
  type: Packages
  url: packages/level2-packages.yml
- group: commercial
  href: https://artifacts.apis.io/level2/plans/level2-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/level2-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/level2/rate-limits/level2-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/level2-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/level2/rules/level2-jsonschema-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/level2-jsonschema-spectral-rules.yml
- group: commercial
  href: https://artifacts.apis.io/level2/finops/level2-finops.yml
  title: ''
  type: FinOps
  url: finops/level2-finops.yml
- group: build
  title: ''
  type: Postman
  url: https://learn.trylevel2.com/broker_apis.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://learn.trylevel2.com/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.trylevel2.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://learn.trylevel2.com/docs/Broker/API/broker-api
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.trylevel2.com/docs/Broker/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.trylevel2.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trylevel2.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.trylevel2.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trylevel2.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trylevel2.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bytemine-io
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@trylevel2
- group: commercial
  href: https://artifacts.apis.io/level2/terms/level2-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/level2-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/level2/privacy/level2-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/level2-privacy-policy.yml
created: '2026-05-04'
description: 'Level2 is a no-code systematic-trading platform from Bytemine Technologies Ltd that lets active retail traders build, backtest and deploy fully automated strategies from a visual drag-and-drop canvas, with no code and no proprietary scripting language. Strategies can be rehearsed against historical data or paper-traded with virtual funds before being deployed live through a connected brokerage account. Level2 also sells the platform to brokers and prop firms as an embeddable surface: a customised iframe of the strategy builder, four standalone market widgets, and the Level2 Hub Broker API, which lets a broker register and manage its own customers'' Level2 accounts, read their strategies, deployments, trades and backtests, and measure their execution latency and slippage.'
finops:
- has_sources: true
  method: derived
  name: Level2 Finops
  primary_unit: subscription
  service_category: ''
  slug: level2-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/level2.png
json_schemas:
- name: Level2 Trading Strategy
  property_count: 12
  slug: level2-strategy
jsonld:
- class_count: 0
  name: Level2 Context
  property_count: 7
  slug: level2-context
layout: provider
modified: '2026-09-17'
name: Level2
nav: Providers
network: true
overview: 'Level2 publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 271 APIs, including Backtesting API, Discovery API, Market Data API, and 268 more. Tagged areas include Trading, Fintech, Financial Services, Automation, and No-Code.


  The Level2 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Level2''s developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, support, pricing, and 35 more developer resources.'
plans:
- name: Level2 Plans Pricing
  plan_count: 3
  slug: level2-plans-pricing
- name: Level2 Price Estimates
  plan_count: 0
  slug: level2-price-estimates
random_paper: 26
rate_limits:
- limit_count: 0
  name: Level2 Rate Limits
  slug: level2-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Level2 — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: level2-jsonschema-spectral-rules
score:
  band: developing
  composite: 54.2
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
    base: 52.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.24
  coverage:
    artifact_dirs: 34
    catalog_earned: 63.3
    catalog_earned_first_party: 12.0
    catalog_gap: 51.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 14.4
    contract_quality: 46.5
    developer_ergonomics: 66.9
    discoverability: 89.3
    operational_transparency: 14.3
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 1.1
      derived: 0
      marker_coverage: 97.8
      total: 271
    mcp: derived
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
screenshot: https://apis.io/screenshots/level2/level2-2026-06-20T184439.png
security:
- kind: authentication
  name: Level2 Authentication
  slug: level2-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: Level2 Domain Security
  slug: level2-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Level2 Vulnerability Disclosure
  slug: level2-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: level2-broker-performance-review
  slug: level2-broker-performance-review
  url: https://artifacts.apis.io/level2/skills/level2-broker-performance-review.md
- name: level2-deploy-and-unwind-strategy
  slug: level2-deploy-and-unwind-strategy
  url: https://artifacts.apis.io/level2/skills/level2-deploy-and-unwind-strategy.md
- name: level2-onboard-broker-user
  slug: level2-onboard-broker-user
  url: https://artifacts.apis.io/level2/skills/level2-onboard-broker-user.md
slug: level2
tags:
- Trading
- Fintech
- Financial Services
- Automation
- No-Code
- Backtesting
- Strategies
- Brokerage
- Market Data
- Prediction Markets
website: https://www.trylevel2.com
---
