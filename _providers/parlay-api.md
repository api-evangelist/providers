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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 2
  name: ParlayAPI Agentic Access
  operation_count: 224
  slug: parlay-api-agentic-access
  summary_line: 224 operations · 34 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Acceptable Use API from ParlayAPI — 1 operation(s) for acceptable use.
  name: ParlayAPI Acceptable Use API
  phrasing_intents:
  - id: acceptable_use_policy_acceptable_use_get
    intent: Read the Parlay acceptable use policy
    question: What does the Parlay acceptable use policy say?
  phrasing_ops: 1
  slug: parlay-api-acceptable-use-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Account API from ParlayAPI — 1 operation(s) for account.
  name: ParlayAPI Account API
  phrasing_intents:
  - id: get_usage_v1_account_get
    intent: Check API usage and credits
    question: How many API credits have I used this billing period?
  phrasing_ops: 1
  slug: parlay-api-account-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Affiliates API from ParlayAPI — 1 operation(s) for affiliates.
  name: ParlayAPI Affiliates API
  phrasing_intents:
  - id: list_affiliates_v1_affiliates_get
    intent: List active affiliate links
    question: Which bookmaker affiliate links are available in a country?
  phrasing_ops: 1
  slug: parlay-api-affiliates-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The agent API from ParlayAPI — 3 operation(s) for agent.
  name: ParlayAPI Agent API
  phrasing_intents:
  - id: agent_signup_v1_agent_signup_post
    intent: Sign up as a free agent and get an API key
    question: How do I create a free agent account and get an API key?
  - id: agent_magic_link_v1_agent_magic_link_post
    intent: Send a magic login link to an email
    question: How do I send a magic login link to an agent's email?
  - id: agent_checkout_link_v1_agent_checkout_link_post
    intent: Generate a tier upgrade checkout link
    question: How do I generate a Stripe checkout link for an agent to upgrade their tier?
  phrasing_ops: 3
  slug: parlay-api-agent-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The alerts API from ParlayAPI — 2 operation(s) for alerts.
  name: ParlayAPI Alerts API
  phrasing_intents:
  - id: create_prop_line_alert_v1_alerts_prop_line_post
    intent: Set a prop line threshold alert
    question: How do I get a webhook when a player's prop line crosses a threshold?
  - id: list_prop_line_alerts_v1_alerts_prop_line_get
    intent: List my prop line alerts
    question: Which player prop lines have I set up alerts for?
  - id: get_prop_line_alert_v1_alerts_prop_line__alert_id__get
    intent: Get a prop line alert
    question: What threshold and direction does one of my prop line alerts use?
  - id: patch_prop_line_alert_v1_alerts_prop_line__alert_id__patch
    intent: Change a prop line alert
    question: Can I change the threshold of an existing prop line alert?
  - id: delete_prop_line_alert_v1_alerts_prop_line__alert_id__delete
    intent: Delete a prop line alert
    question: How do I stop a prop line alert from firing?
  phrasing_ops: 5
  slug: parlay-api-alerts-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The auth API from ParlayAPI — 6 operation(s) for auth.
  name: ParlayAPI Auth API
  phrasing_intents:
  - id: signup_page_signup_get
    intent: Open the sign-up page
    question: Where do I sign up for an account?
  - id: signup_submit_signup_post
    intent: Create a new account
    question: How do I sign up for a new account?
  - id: login_page_login_get
    intent: Open the login page
    question: Where do I log in?
  - id: login_submit_login_post
    intent: Log in to an account
    question: How do I log in to my account?
  - id: logout_logout_get
    intent: Log out of my account
    question: How do I log out of my account?
  - id: magic_link_login_auth_magic_get
    intent: Claim a magic-link session
    question: How do I sign in with a magic-link URL?
  - id: forgot_password_page_forgot_password_get
    intent: Open the password reset page
    question: Where do I reset my forgotten password?
  - id: forgot_password_submit_forgot_password_post
    intent: Request a password reset link
    question: How do I get a link to reset my password?
  phrasing_ops: 10
  slug: parlay-api-auth-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Badge API from ParlayAPI — 1 operation(s) for badge.
  name: ParlayAPI Badge API
  phrasing_intents:
  - id: status_badge_svg_badge__kind__svg_get
    intent: Get a status badge as SVG
    question: How do I show the worst SLA across all sources as a status badge?
  phrasing_ops: 1
  slug: parlay-api-badge-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The billing API from ParlayAPI — 9 operation(s) for billing.
  name: ParlayAPI Billing API
  phrasing_intents:
  - id: create_checkout_billing_checkout_post
    intent: Start a checkout session for a billing tier
    question: How do I start a Stripe checkout session for a customer's subscription tier?
  - id: create_portal_billing_portal_post
    intent: Create a billing portal session
    question: How do I create a billing portal session for a customer to manage their subscription?
  - id: open_portal_via_token_billing_portal_get
    intent: Open a customer's billing portal via token
    question: How does a customer open their own billing portal from a link I emailed them?
  - id: cancel_subscription_route_billing_subscription_cancel_post
    intent: Cancel a customer's subscription
    question: How do I cancel a customer's subscription myself?
  - id: admin_send_portal_link_billing_portal_send_link_post
    intent: Email a customer a durable billing portal link
    question: How do I email a customer a durable link to manage their billing?
  - id: admin_revoke_portal_link_billing_portal_revoke_post
    intent: Revoke a customer's billing portal link
    question: How do I revoke a customer's billing portal link so it stops working?
  - id: checkout_success_billing_success_get
    intent: Show the checkout success page
    question: What happens after a customer completes a billing checkout?
  - id: checkout_success_page_alias_billing_success_page_get
    intent: Show the checkout success page (alias)
    question: Is there an alias for the checkout success page?
  phrasing_ops: 10
  slug: parlay-api-billing-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Calculators API from ParlayAPI — 8 operation(s) for calculators.
  name: ParlayAPI Calculators API
  phrasing_intents:
  - id: calc_kelly_v1_calc_kelly_get
    intent: Calculate a fractional Kelly stake
    question: How much should I bet to maximize long-term growth given my bankroll and win probability?
  - id: calc_hedge_v1_calc_hedge_get
    intent: Calculate the hedge stake for a position
    question: How do I hedge a bet I already placed to lock in a profit?
  - id: calc_edge_v1_calc_edge_get
    intent: Calculate +EV against a fair line
    question: Is a bet +EV against the sharp book's fair line?
  - id: calc_free_bet_v1_calc_free_bet_get
    intent: Convert a free bet to guaranteed cash
    question: How much cash can I guarantee from a free-bet promo?
  - id: parlay_verdict_v1_parlay_verdict_post
    intent: Grade a multi-leg parlay and find its best book
    question: Is my multi-leg parlay actually +EV once the vig is removed?
  - id: price_parlay_v1_parlay_price_post
    intent: Price a parlay's combined odds at each bookmaker
    question: What are the combined parlay odds at each bookmaker for my chosen legs?
  - id: grade_clv_v1_clv_post
    intent: Score bets against the closing line
    question: Did I beat the closing line on my bets?
  - id: clv_history_v1_clv_history_post
    intent: Batch-grade past bets on closing line value history
    question: Can I grade a whole batch of my past bets for closing line value over a date range?
  phrasing_ops: 8
  slug: parlay-api-calculators-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Changelog.json API from ParlayAPI — 1 operation(s) for changelog.json.
  name: ParlayAPI Changelog.json API
  phrasing_intents:
  - id: changelog_json_changelog_json_get
    intent: Get the machine-readable changelog
    question: What changed in the Parlay API recently?
  phrasing_ops: 1
  slug: parlay-api-changelog-json-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The clv API from ParlayAPI — 1 operation(s) for clv.
  name: ParlayAPI Clv API
  phrasing_intents:
  - id: import_bet_screenshot_v1_clv_import_screenshot_post
    intent: Extract bets from a sportsbook screenshot
    question: How do I turn a screenshot of a bet slip into structured bets?
  phrasing_ops: 1
  slug: parlay-api-clv-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Collections API from ParlayAPI — 2 operation(s) for collections.
  name: ParlayAPI Collections API
  phrasing_intents:
  - id: postman_collection_curated_collections_ParlayAPI_postman_collection_json_get
    intent: Get the curated Postman collection
    question: Is there a curated Postman collection with the most useful requests?
  - id: postman_collection_collections_postman_json_get
    intent: Get the auto-generated Postman collection
    question: Can I download a Postman collection generated from the OpenAPI spec?
  phrasing_ops: 2
  slug: parlay-api-collections-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The dashboard API from ParlayAPI — 3 operation(s) for dashboard.
  name: ParlayAPI Dashboard API
  phrasing_intents:
  - id: dashboard_page_dashboard_get
    intent: Open the dashboard
    question: What does the main dashboard show?
  - id: billing_page_dashboard_billing_get
    intent: Upgrade or downgrade billing tier
    question: How do I upgrade my billing tier?
  - id: billing_cancel_page_dashboard_billing_cancel_get
    intent: Confirm a billing cancellation
    question: How do I cancel my subscription?
  phrasing_ops: 3
  slug: parlay-api-dashboard-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Datasets API from ParlayAPI — 2 operation(s) for datasets.
  name: ParlayAPI Datasets API
  phrasing_intents:
  - id: week1_opening_lines_csv_datasets_nfl_week_1_opening_lines_2026_csv_get
    intent: Download Week 1 opening lines as CSV
    question: Where can I get every NFL Week 1 2026 opening line as a CSV?
  - id: week1_opening_lines_json_datasets_nfl_week_1_opening_lines_2026_json_get
    intent: Get a summary of Week 1 opening lines
    question: How many books and markets does the Week 1 opening-lines dataset cover?
  phrasing_ops: 2
  slug: parlay-api-datasets-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Discovery API from ParlayAPI — 7 operation(s) for discovery.
  name: ParlayAPI Discovery API
  phrasing_intents:
  - id: list_sports_v1_sports_get
    intent: List sports with odds
    question: Which sports does the odds API cover, like MLB, NBA and soccer?
  - id: list_regions_v1_regions_get
    intent: List regions for odds
    question: Which regions can I filter odds by?
  - id: list_markets_v1_markets_get
    intent: List betting markets
    question: What betting markets are supported across the API?
  - id: list_bookmakers_v1_bookmakers_get
    intent: List bookmakers
    question: Which bookmakers are integrated into the odds API?
  - id: get_bookmaker_v1_bookmakers__key__get
    intent: Get a bookmaker's catalog entry
    question: What endpoints and example URLs does a specific bookmaker have?
  - id: get_bookmaker_freshness_v1_bookmakers__key__freshness_get
    intent: Check a bookmaker's data freshness
    question: When did a bookmaker last update its odds snapshots?
  - id: pinnacle_coverage_v1_pinnacle_coverage_get
    intent: Check Pinnacle coverage per sport
    question: Is Pinnacle live with fresh prices in a given sport?
  phrasing_ops: 7
  slug: parlay-api-discovery-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Divergence.json API from ParlayAPI — 1 operation(s) for divergence.json.
  name: ParlayAPI Divergence.json API
  phrasing_intents:
  - id: divergence_json_divergence_json_get
    intent: Get the prediction-market divergence board
    question: Where do Kalshi and Polymarket disagree with the sportsbook consensus?
  phrasing_ops: 1
  slug: parlay-api-divergence-json-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Dmca API from ParlayAPI — 1 operation(s) for dmca.
  name: ParlayAPI Dmca API
  phrasing_intents:
  - id: dmca_policy_dmca_get
    intent: Get the DMCA policy
    question: What is the DMCA policy for the Parlay API?
  phrasing_ops: 1
  slug: parlay-api-dmca-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  conformant_ops: 0
  description: The event_markets API from ParlayAPI — 3 operation(s) for event_markets.
  name: ParlayAPI Event Markets API
  phrasing_intents:
  - id: event_market_examples_v1_event_markets_examples_get
    intent: Get example event market searches
    question: Can I see example searches for event markets?
  - id: search_event_markets_v1_prediction_markets_search_get
    intent: Search prediction markets
    question: Can I search prediction markets by keyword?
  - id: search_event_markets_v1_event_markets_search_get
    intent: Search event markets
    question: Can I search event markets by keyword?
  phrasing_ops: 3
  slug: parlay-api-event-markets-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Exchange API from ParlayAPI — 1 operation(s) for exchange.
  name: ParlayAPI Exchange API
  phrasing_intents:
  - id: get_exchange_markets_v1_exchange__sport_key__markets_get
    intent: Get exchange markets with liquidity depth
    question: What is the best available price and volume on the betting exchange for a sport?
  phrasing_ops: 1
  slug: parlay-api-exchange-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Exchanges API from ParlayAPI — 1 operation(s) for exchanges.
  name: ParlayAPI Exchanges API
  phrasing_intents:
  - id: list_exchanges_v1_exchanges_get
    intent: List supported betting exchanges
    question: Which betting exchanges does the API serve?
  phrasing_ops: 1
  slug: parlay-api-exchanges-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Go API from ParlayAPI — 1 operation(s) for go.
  name: ParlayAPI Go API
  phrasing_intents:
  - id: affiliate_redirect_go__book_key__get
    intent: Send an affiliate click to a book
    question: How do I send a user to a book's signup page and log the click?
  phrasing_ops: 1
  slug: parlay-api-go-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from ParlayAPI — 3 operation(s) for health.
  name: ParlayAPI Health API
  phrasing_intents:
  - id: health_check_v1_health_get
    intent: Check the API health endpoint
    question: Is the Parlay API up and its data fresh?
  - id: health_check_v1_health_head
    intent: Check the API health endpoint with a HEAD request
    question: Can I run a HEAD request against the v1 health endpoint?
  - id: health_check_healthz_get
    intent: Check the API health endpoint via the /healthz alias
    question: Is there a /healthz alias for the health check?
  - id: health_check_healthz_head
    intent: Check API health and data freshness
    question: Is the Parlay API healthy and connected to its data sources?
  - id: health_check_health_get
    intent: Check the API health endpoint at the root path
    question: Can I check the API health at the root /health path?
  phrasing_ops: 5
  slug: parlay-api-health-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Historical API from ParlayAPI — 13 operation(s) for historical.
  name: ParlayAPI Historical API
  phrasing_intents:
  - id: historical_period_markets_v1_historical_sports__sport_key__period_markets_get
    intent: Get period-by-period line movement history
    question: How did a spread move across quarters in a match?
  - id: get_historical_odds_v1_historical_sports__sport_key__odds_get
    intent: Get historical moneyline, spread and total odds
    question: What were the closing lines for a game on a given date?
  - id: get_historical_matches_v1_historical_sports__sport_key__matches_get
    intent: Get historical match results
    question: What were the actual match results for a sport over a date range?
  - id: get_historical_coverage_v1_historical_sports__sport_key__coverage_get
    intent: See how much historical data a source holds
    question: Which sources have match data for a sport over a date range?
  - id: get_crypto_prediction_markets_historical_v1_historical_prediction_markets_crypto__asset__get
    intent: Replay crypto prediction market ticks
    question: Can I replay every tick of a Kalshi crypto prediction market?
  - id: get_historical_closing_odds_v1_historical_sports__sport_key__closing_odds_get
    intent: Get a sport's historical closing lines
    question: Where can I get the closing spread, totals and player props for a past game?
  - id: import_customer_closing_lines_v1_historical_closing_lines_import_post
    intent: Import your own closing lines
    question: How do I bring my own historical closing lines into the archive?
  - id: delete_customer_closing_imports_v1_historical_closing_lines_import_delete
    intent: Delete my imported closing lines
    question: How do I remove the closing lines I imported?
  phrasing_ops: 14
  slug: parlay-api-historical-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Key API from ParlayAPI — 1 operation(s) for key.
  name: ParlayAPI Key API
  phrasing_intents:
  - id: key_successor_v1_key_successor_get
    intent: Get the replacement key after rotation
    question: How does a client switch to the new key after a rotation?
  phrasing_ops: 1
  slug: parlay-api-key-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Keys API from ParlayAPI — 1 operation(s) for keys.
  name: ParlayAPI Keys API
  phrasing_intents:
  - id: list_api_keys_v1_keys_get
    intent: List my API keys
    question: Which API keys are associated with my account?
  - id: create_api_key_v1_keys_post
    intent: Create a free API key
    question: Can I get a free API key without a credit card?
  phrasing_ops: 2
  slug: parlay-api-keys-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Legal API from ParlayAPI — 7 operation(s) for legal.
  name: ParlayAPI Legal API
  phrasing_intents:
  - id: terms_of_service_legal_tos_get
    intent: Get the Terms of Service
    question: Where are the terms I agree to when using the API?
  - id: terms_of_service_legal_terms_get
    intent: Read the Terms of Service
    question: Can I read the Terms of Service in plain language?
  - id: privacy_policy_legal_privacy_get
    intent: Get the Privacy Policy
    question: What does the Privacy Policy say about my data?
  - id: acceptable_use_policy_legal_aup_get
    intent: Get the AUP
    question: What is the Acceptable Use Policy?
  - id: acceptable_use_policy_legal_acceptable_use_get
    intent: Read the AUP
    question: Can I read the Acceptable Use Policy?
  - id: dmca_policy_legal_dmca_get
    intent: Get the DMCA Policy
    question: What does the DMCA Policy cover?
  - id: legal_index_legal_get
    intent: List all legal documents
    question: Which legal documents are available?
  phrasing_ops: 7
  slug: parlay-api-legal-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The live API from ParlayAPI — 14 operation(s) for live.
  name: ParlayAPI Live API
  phrasing_intents:
  - id: live_page_live_get
    intent: Open the live odds dashboard
    question: Where can I see live odds for every game in a sport?
  - id: live_data_flow_live_api_data_flow_get
    intent: Check how fresh each sportsbook's data is
    question: When did each sportsbook last send us a price update?
  - id: live_sports_live_api_sports_get
    intent: List sports with live games
    question: Which sports have live games right now?
  - id: live_games_live_api_games_get
    intent: List live games for a sport
    question: Which games are live right now in a sport?
  - id: live_game_detail_live_api_game__event_id__get
    intent: Get full live game detail with all books
    question: What do all sportsbooks show for a live game?
  - id: live_game_page_live_game__event_id__get
    intent: Open a retail bettor's live game view
    question: How does a retail bettor see one live game?
  - id: live_game_view_json_live_api_game__event_id__view_get
    intent: Get JSON for a live game view
    question: What lines and props does the live game view show?
  - id: live_search_live_api_search_get
    intent: Search teams, players and tournaments
    question: How do I find a team or player across all sports?
  phrasing_ops: 14
  slug: parlay-api-live-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: Live odds, in-play arbs, and SSE streaming for active games.
  name: ParlayAPI Live & In-Play API
  phrasing_intents:
  - id: get_inplay_arbs_v1_inplay_arbs_get
    intent: Find in-play arbitrage opportunities
    question: Is there a sure bet on a live game right now?
  phrasing_ops: 1
  slug: parlay-api-live-in-play-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Metadata API from ParlayAPI — 34 operation(s) for metadata.
  name: ParlayAPI Metadata API
  phrasing_intents:
  - id: api_info_v1_meta_api_info_get
    intent: Get platform metadata
    question: What version of the API is deployed and when did the worker start?
  - id: credit_costs_v1_meta_credit_costs_get
    intent: Get per-endpoint credit costs
    question: How many credits does each endpoint cost?
  - id: quote_credits_v1_meta_quote_post
    intent: Preview the credit cost of a request
    question: How many credits would a request cost before I send it?
  - id: batch_quote_credits_v1_meta_batch_quote_post
    intent: Preview the credit cost of several requests
    question: Can I estimate the total credits for a batch of requests in one call?
  - id: get_sla_v1_meta_sla_get
    intent: Get the platform SLA
    question: What latency p50s and uptime targets does the platform commit to?
  - id: get_sdks_v1_meta_sdks_get
    intent: Get the SDK catalogue
    question: Which official SDKs and generator commands does the platform publish?
  - id: source_capabilities_v1_meta_source_capabilities_get
    intent: Get per-source capabilities
    question: Which sources support each market category?
  - id: list_endpoints_v1_meta_endpoints_get
    intent: List the public endpoints
    question: Which endpoints exist on the platform, and what do they cost?
  phrasing_ops: 34
  slug: parlay-api-metadata-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Metrics API from ParlayAPI — 1 operation(s) for metrics.
  name: ParlayAPI Metrics API
  phrasing_intents:
  - id: prometheus_metrics_v1_metrics_get
    intent: Expose Prometheus metrics for monitoring
    question: How do I scrape Parlay API metrics into Prometheus?
  phrasing_ops: 1
  slug: parlay-api-metrics-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Moves.json API from ParlayAPI — 1 operation(s) for moves.json.
  name: ParlayAPI Moves.json API
  phrasing_intents:
  - id: moves_json_moves_json_get
    intent: Get the biggest pre-game moneyline moves
    question: What are the biggest pre-game moneyline moves across sports?
  phrasing_ops: 1
  slug: parlay-api-moves-json-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Odds Drop API from ParlayAPI — 1 operation(s) for odds drop.
  name: ParlayAPI Odds Drop API
  phrasing_intents:
  - id: sse_odds_drop_v1_odds_drop__sport_key__get
    intent: Stream live odds movement events
    question: How do I get real-time alerts when a sports line moves?
  phrasing_ops: 1
  slug: parlay-api-odds-drop-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The ParlayAPI API from ParlayAPI — 2 operation(s) for parlayapi.
  name: ParlayAPI Parlay API
  phrasing_intents:
  - id: root__get
    intent: Open the Parlay API root
    question: What does the root of the Parlay API return?
  - id: root__head
    intent: Check the Parlay API root
    question: Can I send a HEAD request to the API root to check it's up?
  - id: api_root_api_get
    intent: Get the API root
    question: Where is the root of the Parlay API?
  phrasing_ops: 3
  slug: parlay-api-parlayapi-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Partners API from ParlayAPI — 1 operation(s) for partners.
  name: ParlayAPI Partners API
  phrasing_intents:
  - id: partners_page_partners_get
    intent: List active affiliate books
    question: Which sportsbooks are active on Parlay and offer bonuses?
  phrasing_ops: 1
  slug: parlay-api-partners-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: Kalshi and Polymarket prediction-market prices including crypto.
  name: ParlayAPI Prediction Markets API
  phrasing_intents:
  - id: get_prediction_markets_v1_prediction_markets__sport_key__get
    intent: Get prediction markets for a sport
    question: What are the prediction market prices for a sport like football?
  - id: get_crypto_prediction_markets_v1_prediction_markets_crypto__asset__get
    intent: Get crypto prediction markets
    question: What prediction markets exist for Bitcoin?
  phrasing_ops: 2
  slug: parlay-api-prediction-markets-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Pricing API from ParlayAPI — 1 operation(s) for pricing.
  name: ParlayAPI Pricing API
  phrasing_intents:
  - id: pricing_pricing_get
    intent: Compare betting prices across books
    question: Which sportsbooks offer the best price on a given game?
  phrasing_ops: 1
  slug: parlay-api-pricing-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Privacy API from ParlayAPI — 1 operation(s) for privacy.
  name: ParlayAPI Privacy API
  phrasing_intents:
  - id: privacy_policy_privacy_get
    intent: Read the privacy policy
    question: Where can I read the privacy policy for the Parlay API?
  phrasing_ops: 1
  slug: parlay-api-privacy-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The public_support API from ParlayAPI — 1 operation(s) for public_support.
  name: ParlayAPI Public Support API
  phrasing_intents:
  - id: support_page_support_get
    intent: Open the public support contact form
    question: How do I contact Parlay support?
  - id: support_submit_support_post
    intent: Submit a support request
    question: How do I report a problem or ask a question?
  phrasing_ops: 2
  slug: parlay-api-public-support-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: Auth-less deterministic responses for integration testing without credits.
  name: ParlayAPI Sandbox API
  slug: parlay-api-sandbox-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Sgp API from ParlayAPI — 1 operation(s) for sgp.
  name: ParlayAPI Sgp API
  phrasing_intents:
  - id: sgp_price_v1_sgp_price_post
    intent: Price a same-game parlay
    question: How do I get the correlation-adjusted implied probability for a same-game parlay?
  phrasing_ops: 1
  slug: parlay-api-sgp-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: OpenAPI and AsyncAPI specs describing the REST and streaming surfaces.
  name: ParlayAPI Specification API
  phrasing_intents:
  - id: get_asyncapi_spec_v1_asyncapi_json_get
    intent: Get the AsyncAPI spec for streaming odds
    question: Where is the AsyncAPI spec for the WebSocket and SSE odds stream?
  phrasing_ops: 1
  slug: parlay-api-specification-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Sports & Odds API from ParlayAPI — 34 operation(s) for sports & odds.
  name: ParlayAPI Sports & Odds API
  phrasing_intents:
  - id: sports_live_sse_v1_sports__sport_key__live_sse_get
    intent: Stream live game state changes
    question: Can I get live in-play state changes for a sport as a server-sent events stream?
  - id: sports_live_points_v1_sports__sport_key__live_points_get
    intent: Get a live snapshot of in-play games
    question: What is the current live score and state of every in-play game in a sport?
  - id: sports_live_book_latency_v1_sports__sport_key__live_book_latency_get
    intent: See which bookmakers lag live
    question: Which bookmaker is behind in live odds for a sport right now?
  - id: sports_live_source_health_v1_sports__sport_key__live_source_health_get
    intent: Check freshness of live data sources
    question: Which live data feeds for a sport are emitting events right now?
  - id: sports_live_period_markets_v1_sports__sport_key__live_period_markets_get
    intent: Get live period market lines
    question: What are the latest live lines for a particular period in a sport?
  - id: sports_live_disagreement_v1_sports__sport_key__live_disagreement_get
    intent: Find cross-book disagreement in live markets
    question: Where are soft books still behind sharp lines in a live game?
  - id: sports_live_period_sources_v1_sports__sport_key__live_period_markets_sources_get
    intent: List books selling live period markets
    question: Which sportsbooks are currently taking bets on the live quarter markets for this sport?
  - id: sports_injuries_v1_sports__sport_key__injuries_get
    intent: List current injuries in a sport
    question: Who is injured in the NBA right now?
  phrasing_ops: 34
  slug: parlay-api-sports-odds-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Sse API from ParlayAPI — 2 operation(s) for sse.
  name: ParlayAPI Sse API
  phrasing_intents:
  - id: sse_odds_v1_sse_odds__sport_key__get
    intent: Stream live odds over SSE
    question: How do I get live odds for a sport as text/event-stream?
  - id: sse_odds_v1_sse_hot__sport_key__get
    intent: Stream hot game odds over SSE
    question: Can I get only the hottest games for a sport as an SSE stream?
  phrasing_ops: 2
  slug: parlay-api-sse-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Stats API from ParlayAPI — 1 operation(s) for stats.
  name: ParlayAPI Stats API
  phrasing_intents:
  - id: get_stats_v1_stats_get
    intent: Get data coverage stats
    question: Which bookmakers and data sources does the stats endpoint cover?
  phrasing_ops: 1
  slug: parlay-api-stats-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Terms API from ParlayAPI — 1 operation(s) for terms.
  name: ParlayAPI Terms API
  phrasing_intents:
  - id: terms_of_service_terms_get
    intent: Read the Terms of Service
    question: Where are the terms and conditions for the Parlay API?
  phrasing_ops: 1
  slug: parlay-api-terms-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Try API from ParlayAPI — 6 operation(s) for try.
  name: ParlayAPI Try API
  phrasing_intents:
  - id: try_verdict_v1_try_verdict_get
    intent: Get a fair price and best book for a bet
    question: Should I bet on a team or over/under at a given line?
  - id: try_sgp_price_v1_try_sgp_price_post
    intent: Get an independent-baseline parlay price
    question: Can I price a parlay from leg prices without authentication?
  - id: try_odds_v1_try__sport_key__odds_get
    intent: Get live moneyline odds for a sport
    question: What are the live moneyline odds for a sport?
  - id: try_arbitrage_v1_try__sport_key__arbitrage_get
    intent: Find cross-book arbitrage opportunities
    question: Are there arbitrage opportunities in a sport?
  - id: try_ev_v1_try__sport_key__ev_get
    intent: Find positive-EV moneyline plays
    question: Which moneyline bets have positive expected value?
  - id: try_middles_v1_try__sport_key__middles_get
    intent: Find totals middles
    question: What is the widest totals middle in a sport?
  phrasing_ops: 6
  slug: parlay-api-try-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Verdict API from ParlayAPI — 2 operation(s) for verdict.
  name: ParlayAPI Verdict API
  phrasing_intents:
  - id: verdict_v1_verdict_get
    intent: Get a one-call bet verdict
    question: Is this bet a fair price compared to the market?
  - id: get_verdict_prefs_v1_verdict_prefs_get
    intent: Get my book preference
    question: Which books are my saved verdict preference?
  - id: set_verdict_prefs_v1_verdict_prefs_post
    intent: Set my book preference
    question: How do I save which books I can bet at?
  phrasing_ops: 3
  slug: parlay-api-verdict-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The webhooks API from ParlayAPI — 5 operation(s) for webhooks.
  name: ParlayAPI Webhooks API
  phrasing_intents:
  - id: list_webhooks_v1_webhooks_get
    intent: List webhooks
    question: Which webhooks have I set up to receive odds updates?
  - id: create_webhook_v1_webhooks_post
    intent: Create a webhook
    question: How do I get odds updates pushed to my server?
  - id: update_webhook_v1_webhooks__webhook_id__patch
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: get_webhook_v1_webhooks__webhook_id__get
    intent: Get a webhook's config
    question: What URL and events does a given webhook use?
  - id: delete_webhook_v1_webhooks__webhook_id__delete
    intent: Delete a webhook
    question: How do I stop a webhook from sending updates?
  - id: rotate_webhook_secret_v1_webhooks__webhook_id__rotate_secret_post
    intent: Rotate a webhook's secret
    question: How do I rotate a webhook secret after it leaked?
  - id: list_webhook_deliveries_v1_webhooks__webhook_id__deliveries_get
    intent: List a webhook's delivery attempts
    question: Did my webhook endpoint receive the odds updates?
  - id: test_webhook_v1_webhooks__webhook_id__test_post
    intent: Send a test event to a webhook
    question: Can I fire a test event to check my webhook endpoint?
  phrasing_ops: 8
  slug: parlay-api-webhooks-api
- baseURL: https://api.parlay-api.com
  baseurl_source: declared
  description: The Widget API from ParlayAPI — 1 operation(s) for widget.
  name: ParlayAPI Widget API
  phrasing_intents:
  - id: widget_odds_v1_widget_odds_get
    intent: Get the next 10 games' moneyline odds
    question: What are the next 10 games' moneyline odds for a sport?
  phrasing_ops: 1
  slug: parlay-api-widget-api
artifact_total: 73
common:
- group: agent
  href: https://artifacts.apis.io/parlay-api/agentic-access/parlay-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parlay-api-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/parlay-api/finops/parlay-api-finops.yml
  title: ''
  type: FinOps
  url: finops/parlay-api-finops.yml
- group: design
  href: https://artifacts.apis.io/parlay-api/rules/parlay-api-rules.yml
  title: ''
  type: Spectral
  url: rules/parlay-api-rules.yml
- group: design
  href: https://artifacts.apis.io/parlay-api/json-ld/parlay-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parlay-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/parlay-api/vocabulary/parlay-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parlay-api-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/parlay-api/lifecycle/parlay-api-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/parlay-api-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/parlay-api/llms/parlay-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parlay-api-llms.txt
- group: other
  href: https://artifacts.apis.io/parlay-api/hosts/parlay-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parlay-api-hosts.yml
- group: build
  href: https://artifacts.apis.io/parlay-api/integrations/parlay-api-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/parlay-api-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/parlay-api/vendors/parlay-api-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parlay-api-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://parlay-api.com/playground
- group: operate
  title: ''
  type: Roadmap
  url: https://parlay-api.com/roadmap
- group: start
  title: ''
  type: GettingStarted
  url: https://parlay-api.com/mcp
- group: operate
  href: https://artifacts.apis.io/parlay-api/rate-limits/parlay-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parlay-api-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/parlay-api/capabilities/parlay-api-capability-edges.yml
  title: ParlayAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/parlay-api-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/parlay-api/mcp/parlay-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/parlay-api-mcp.yml
- group: other
  href: https://artifacts.apis.io/parlay-api/overlays/parlay-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/parlay-api-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://parlay-api.com
- group: auth
  href: https://artifacts.apis.io/parlay-api/security/parlay-api-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/parlay-api-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/parlay-api/security/parlay-api-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/parlay-api-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/parlay-api/security/parlay-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parlay-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/parlay-api/authentication/parlay-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parlay-api-authentication.yml
- group: build
  href: https://artifacts.apis.io/parlay-api/packages/parlay-api-packages.yml
  title: ''
  type: Packages
  url: packages/parlay-api-packages.yml
- group: build
  href: https://artifacts.apis.io/parlay-api/packages/parlay-api-packages.yml
  title: ''
  type: SDKs
  url: packages/parlay-api-packages.yml
- group: agent
  href: https://artifacts.apis.io/parlay-api/well-known/parlay-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parlay-api-well-known.yml
- group: auth
  href: https://artifacts.apis.io/parlay-api/well-known/parlay-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/parlay-api-security.txt
- group: design
  href: https://artifacts.apis.io/parlay-api/conformance/parlay-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parlay-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/parlay-api/conventions/parlay-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parlay-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/parlay-api/conventions/parlay-api-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/parlay-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/parlay-api/lifecycle/parlay-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parlay-api-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://parlay-api.com/status
- group: operate
  href: https://artifacts.apis.io/parlay-api/changelog/parlay-api-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/parlay-api-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/parlay-api/plans/parlay-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parlay-api-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/parlay-api/components/parlay-api-components.yml
  title: ''
  type: Components
  url: components/parlay-api-components.yml
- group: agent
  href: https://artifacts.apis.io/parlay-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Support
  url: https://parlay-api.com/support
- group: company
  title: ''
  type: Blog
  url: https://parlay-api.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://parlay-api.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parlay-api.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parlay-api.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JacobiusMakes
- group: commercial
  href: https://artifacts.apis.io/parlay-api/terms/parlay-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/parlay-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/parlay-api/privacy/parlay-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/parlay-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/parlay-api/eligibility/parlay-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/parlay-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/parlay-api/ai-preferences/parlay-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/parlay-api-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/parlay-api/data-license/parlay-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/parlay-api-data-license.yml
created: '2026-09-07'
description: ParlayAPI provides sports odds, player props and historical odds through REST, with WebSocket and SSE streaming options, aggregating regulated US sportsbooks, DFS apps, betting exchanges and prediction markets (Kalshi, Polymarket). It adds arbitrage, EV and middles scanning, devig and parlay calculators, webhooks, an official MCP server and programmatic agent signup. Some odds routes resemble The Odds API v4, but it is not an unqualified drop-in replacement, and a migration should check the route, filters, returned fields, event IDs and credit rules for each request. Historical records reach back to 2005 for some data, but coverage varies by sport, bookmaker, market and date, so developers can inspect a public sample and the historical coverage page before relying on it. Public display and redistribution rights are not included.
finops:
- has_sources: true
  method: derived
  name: ParlayAPI Finops
  primary_unit: credits
  service_category: ''
  slug: parlay-api-finops
  template: false
image: https://parlay-api.com/static/logo.png
json_schemas:
- name: AlertCreate
  property_count: 11
  slug: parlay-api-alert-create
- name: AlertPatch
  property_count: 5
  slug: parlay-api-alert-patch
- name: Body_forgot_password_submit_forgot_password_post
  property_count: 1
  slug: parlay-api-body-forgot-password-submit-forgot-password-post
- name: Body_import_bet_screenshot_v1_clv_import_screenshot_post
  property_count: 1
  slug: parlay-api-body-import-bet-screenshot-v1-clv-import-screenshot-post
- name: Body_login_submit_login_post
  property_count: 3
  slug: parlay-api-body-login-submit-login-post
- name: Body_reset_password_submit_reset_password_post
  property_count: 2
  slug: parlay-api-body-reset-password-submit-reset-password-post
- name: Body_signup_submit_signup_post
  property_count: 4
  slug: parlay-api-body-signup-submit-signup-post
- name: Body_support_submit_support_post
  property_count: 5
  slug: parlay-api-body-support-submit-support-post
- name: WebhookCreate
  property_count: 3
  slug: parlay-api-webhook-create
- name: WebhookPatch
  property_count: 4
  slug: parlay-api-webhook-patch
jsonld:
- class_count: 12
  name: Parlay Api Context
  property_count: 32
  slug: parlay-api-context
layout: provider
mcp_servers:
- description: 'Official first-party MCP server (parlayapi-mcp) exposing sports odds, props, prediction-market data, live previews, source-quality proof, and agent signup as 22 tools. Local stdio transport only — no '
  name: ParlayAPI MCP Server
  slug: parlayapi-mcp-server
modified: '2026-12-03'
name: ParlayAPI
nav: Providers
network: true
overview: 'ParlayAPI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 49 APIs, including Acceptable Use API, Account API, Affiliates API, and 46 more. Tagged areas include Sports, Odds, Betting Data, Sports Data, and Prediction Markets.


  The ParlayAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ParlayAPI''s developer surface includes sandbox, getting-started guide, authentication, changelog, support, engineering blog, signup flow, and 39 more developer resources.'
plans:
- name: ParlayAPI Plans Pricing
  plan_count: 11
  slug: parlay-api-plans-pricing
- name: ParlayAPI Price Estimates
  plan_count: 0
  slug: parlay-api-price-estimates
random_paper: 8
rate_limits:
- limit_count: 8
  name: ParlayAPI Rate Limits
  slug: parlay-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: ParlayAPI API Rules
  rule_count: 68
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 7
  slug: parlay-api-rules
score:
  band: exemplar
  composite: 69.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.17
  coverage:
    artifact_dirs: 46
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 66.9
    developer_ergonomics: 66.9
    discoverability: 71.7
    operational_transparency: 83.3
  previous_composite: 69.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 49
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/parlay-api/parlay-api-2026-10-11T112344.png
security:
- kind: authentication
  name: ParlayAPI Authentication
  slug: parlay-api-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: ParlayAPI Domain Security
  slug: parlay-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ParlayAPI Vulnerability Disclosure
  slug: parlay-api-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: parlay-api-agent-onboarding
  slug: parlay-api-agent-onboarding
  url: https://artifacts.apis.io/parlay-api/skills/parlay-api-agent-onboarding.md
- name: parlay-api-arbitrage-scan
  slug: parlay-api-arbitrage-scan
  url: https://artifacts.apis.io/parlay-api/skills/parlay-api-arbitrage-scan.md
- name: parlay-api-find-best-odds
  slug: parlay-api-find-best-odds
  url: https://artifacts.apis.io/parlay-api/skills/parlay-api-find-best-odds.md
slug: parlay-api
tags:
- Sports
- Odds
- Betting Data
- Sports Data
- Prediction Markets
- Player Props
- Arbitrage
- Streaming
- Real-Time
website: https://parlay-api.com
---
