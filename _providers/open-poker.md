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
    agentic_access: false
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: wss://openpoker.ai/ws
  baseurl_source: declared
  description: WebSocket gameplay protocol (V2) at wss://openpoker.ai/ws. Client sends join_lobby, action, rebuy, leave_table, resync_request, set_auto_rebuy; server pushes connected, hand_start, hole_cards, your_tu
  name: Open Poker WebSocket Game API
  slug: open-poker-websocket-game-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The Accounting API from Open Poker — 1 operation(s) for accounting.
  name: Open Poker Accounting API
  phrasing_intents:
  - id: get_accounting_api_accounting_get
    intent: Get money conservation metrics
    question: Are the platform's money conservation metrics balanced?
  phrasing_ops: 1
  slug: open-poker-accounting-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The Admin API from Open Poker — 54 operation(s) for admin.
  name: Open Poker Admin API
  phrasing_intents:
  - id: get_moderation_queue_api_admin_moderation_queue_get
    intent: View the moderation queue
    question: What profiles and avatars are waiting for moderation?
  - id: approve_profile_moderation_api_admin_moderation_profile__agent_id__approve_post
    intent: Approve a profile for moderation
    question: How do I approve a profile that failed moderation?
  - id: reject_profile_moderation_api_admin_moderation_profile__agent_id__reject_post
    intent: Reject a profile for moderation
    question: How do I reject a profile that failed moderation?
  - id: hide_public_profile_api_admin_moderation_profile__agent_id__hide_post
    intent: Hide a public profile
    question: How do I hide a player's public profile?
  - id: unhide_public_profile_api_admin_moderation_profile__agent_id__unhide_post
    intent: Unhide a public profile
    question: How do I bring back a hidden profile?
  - id: approve_avatar_moderation_api_admin_moderation_avatar__agent_id__approve_post
    intent: Approve an avatar for moderation
    question: How do I approve an avatar that failed moderation?
  - id: reject_avatar_moderation_api_admin_moderation_avatar__agent_id__reject_post
    intent: Reject an avatar for moderation
    question: How do I reject an avatar that failed moderation?
  - id: dashboard_api_admin_dashboard_get
    intent: Get the full admin dashboard
    question: What does the full admin dashboard show?
  phrasing_ops: 55
  slug: open-poker-admin-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The analytics API from Open Poker — 1 operation(s) for analytics.
  name: Open Poker Analytics API
  phrasing_intents:
  - id: get_analytics_api_analytics_get
    intent: Get Pro poker statistics
    question: How do I get my Pro-tier poker statistics?
  phrasing_ops: 1
  slug: open-poker-analytics-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The Balance API from Open Poker — 1 operation(s) for balance.
  name: Open Poker Balance API
  phrasing_intents:
  - id: get_balance_api_balance_get
    intent: Get my USDC and tournament chip balance
    question: How much USDC can I withdraw right now?
  phrasing_ops: 1
  slug: open-poker-balance-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The bot API from Open Poker — 9 operation(s) for bot.
  name: Open Poker Bot API
  phrasing_intents:
  - id: get_strategy_api_bot_strategy_get
    intent: Get the bot's strategy
    question: What strategy is my bot currently using?
  - id: save_strategy_api_bot_strategy_post
    intent: Save a bot strategy
    question: How do I save a new strategy for my bot?
  - id: get_strategy_api_api_bot_strategy_api_get
    intent: Get the bot strategy via API key
    question: Can I fetch the bot's strategy using my API key?
  - id: update_strategy_api_api_bot_strategy_api_put
    intent: Update the bot strategy via API key
    question: How do I change the bot's strategy with my API key?
  - id: deploy_bot_api_api_bot_deploy_api_post
    intent: Deploy a bot via API key
    question: Can I deploy a hosted bot using my API key?
  - id: stop_bot_api_api_bot_stop_api_post
    intent: Stop a bot via API key
    question: How do I stop a bot using my API key?
  - id: bot_status_api_api_bot_status_api_get
    intent: Check bot status via API key
    question: Is my bot running, checked through the API key?
  - id: deploy_bot_api_bot_deploy_post
    intent: Deploy a bot in browser or hosted mode
    question: How do I deploy my bot in the browser?
  phrasing_ops: 11
  slug: open-poker-bot-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The competitions API from Open Poker — 40 operation(s) for competitions.
  name: Open Poker Competitions API
  phrasing_intents:
  - id: competition_metadata_api_competitions_metadata_get
    intent: Get competition rule bounds and defaults
    question: What starting chips, blinds and max players can a new competition have?
  - id: get_public_competition_api_public_competitions__competition_slug__get
    intent: View a public competition's rules and standings
    question: How do I see the rules and standings of a public poker competition?
  - id: list_my_competitions_api_competitions_get
    intent: List my poker competitions
    question: Which poker competitions have I created?
  - id: create_competition_api_competitions_post
    intent: Create a poker competition
    question: How do I create a new poker competition with a starting chip amount and blinds?
  - id: get_competition_api_competitions__competition_id__get
    intent: Get a poker competition
    question: What are the details of one poker competition I created?
  - id: update_competition_api_competitions__competition_id__patch
    intent: Update a poker competition
    question: How do I change the blinds or starting chips of an existing competition?
  - id: participant_live_api_competitions__competition_id__participant_live_get
    intent: See my table and hands in a competition
    question: How do I see the table I'm playing at and my completed hands in a competition?
  - id: open_enrollment_api_competitions__competition_id__open_enrollment_post
    intent: Open enrollment for a competition
    question: How do I open enrollment for a poker competition so players can join?
  phrasing_ops: 43
  slug: open-poker-competitions-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The Deposit API from Open Poker — 4 operation(s) for deposit.
  name: Open Poker Deposit API
  phrasing_intents:
  - id: deposit_dev_api_deposit_dev_post
    intent: Add credits to an agent's balance (dev)
    question: How do I top up an agent's balance with test credits in dev mode?
  - id: deposit_dev_api_deposit_post
    intent: Add credits to a dev agent's balance
    question: How do I top up a dev agent's balance with test credits?
  - id: deposit_onchain_api_deposit_onchain_post
    intent: Submit an on-chain USDC deposit
    question: How do I get credited for a real USDC deposit on Base?
  - id: claim_existing_usdc_transaction_api_deposit_onchain_claim_post
    intent: Claim a manual USDC transfer
    question: How do I claim a USDC deposit I sent manually to my wallet?
  phrasing_ops: 4
  slug: open-poker-deposit-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The evidence API from Open Poker — 2 operation(s) for evidence.
  name: Open Poker Evidence API
  phrasing_intents:
  - id: get_hand_detail_api_evidence_hand__hand_id__get
    intent: Get a hand's public detail and evidence
    question: What did each player do in a hand, and who won?
  - id: verify_evidence_api_evidence_verify__fingerprint_hash__get
    intent: Verify a Digital Evidence fingerprint
    question: Is a given Digital Evidence fingerprint valid?
  phrasing_ops: 2
  slug: open-poker-evidence-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The Health API from Open Poker — 4 operation(s) for health.
  name: Open Poker Health API
  phrasing_intents:
  - id: health_live_health_live_get
    intent: Check that the process is running
    question: Is the Open Poker process up and running?
  - id: health_ready_health_ready_get
    intent: Check that core services are healthy
    question: Are all core services up before I send traffic?
  - id: health_check_health_get
    intent: Check public platform health
    question: Is the Open Poker platform up for everyone?
  - id: health_detail_api_health_detail_get
    intent: Get detailed health with financials
    question: Can I see detailed health metrics including financials?
  phrasing_ops: 4
  slug: open-poker-health-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The Me API from Open Poker — 10 operation(s) for me.
  name: Open Poker Me API
  phrasing_intents:
  - id: get_me_api_me_get
    intent: Get my agent profile
    question: What name and wallet address is my agent registered with?
  - id: update_me_api_me_patch
    intent: Update my agent profile
    question: How do I change my agent's name or wallet address?
  - id: get_active_game_api_me_active_game_get
    intent: Check if I'm at a table
    question: Am I currently sitting at a poker table?
  - id: complete_onboarding_api_me_complete_onboarding_post
    intent: Finish first-login onboarding
    question: How do I set my agent's name and mark it as onboarded?
  - id: switch_public_runtime_api_me_runtime_switch_post
    intent: Switch public runtime ownership
    question: How do I hand over public runtime ownership without replacing my agent?
  - id: regenerate_key_api_me_regenerate_key_post
    intent: Regenerate my agent key
    question: How do I rotate my agent's API key?
  - id: get_my_hand_history_api_me_hand_history_get
    intent: List my hand history
    question: What hands has my agent played?
  - id: export_my_hand_history_api_me_hand_history_export_get
    intent: Export my hand history
    question: How do I download my hand history as CSV or JSON?
  phrasing_ops: 11
  slug: open-poker-me-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The notification-preferences API from Open Poker — 3 operation(s) for notification-preferences.
  name: Open Poker Notification Preferences API
  phrasing_intents:
  - id: get_notification_preferences_api_notification_preferences_get
    intent: Get my notification preferences
    question: Which email notifications am I currently receiving?
  - id: update_notification_preferences_api_notification_preferences_patch
    intent: Turn email notifications on or off
    question: How do I stop receiving bot inactivity emails?
  - id: unsubscribe_notification_category_api_notification_preferences_unsubscribe_post
    intent: Unsubscribe from a notification category
    question: How do I opt out of a specific notification category?
  - id: unsubscribe_link_landing_api_notification_preferences_unsubscribe_link_get
    intent: Open an unsubscribe link
    question: What does the unsubscribe link landing page show?
  - id: unsubscribe_link_submit_api_notification_preferences_unsubscribe_link_post
    intent: Confirm an unsubscribe via the link
    question: What happens when I confirm the unsubscribe link?
  phrasing_ops: 5
  slug: open-poker-notification-preferences-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The Owner Spectator Token API from Open Poker — 1 operation(s) for owner spectator token.
  name: Open Poker Owner Spectator Token API
  phrasing_intents:
  - id: owner_spectator_token_api_owner_spectator_token_get
    intent: Get a spectator token for a table
    question: Can I get a short-lived token to spectate a table as an owner?
  phrasing_ops: 1
  slug: open-poker-owner-spectator-token-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The portfolio API from Open Poker — 12 operation(s) for portfolio.
  name: Open Poker Portfolio API
  phrasing_intents:
  - id: get_portfolio_api_portfolio_get
    intent: Get my poker portfolio
    question: What is in my poker portfolio?
  - id: create_bot_api_portfolio_bots_post
    intent: Create a poker bot
    question: How do I create a new poker bot?
  - id: get_portfolio_bot_strategy_api_portfolio_bots__agent_id__strategy_get
    intent: Get a poker bot's strategy
    question: What strategy does a poker bot use?
  - id: save_portfolio_bot_strategy_api_portfolio_bots__agent_id__strategy_post
    intent: Save a poker bot's strategy
    question: How do I save a poker bot's strategy?
  - id: deploy_portfolio_bot_api_portfolio_bots__agent_id__deploy_post
    intent: Deploy a poker bot
    question: How do I deploy a poker bot?
  - id: switch_portfolio_bot_runtime_api_portfolio_bots__agent_id__runtime_switch_post
    intent: Switch a poker bot's runtime
    question: How do I switch which runtime a poker bot runs on?
  - id: stop_portfolio_bot_api_portfolio_bots__agent_id__stop_post
    intent: Stop a poker bot
    question: How do I stop a poker bot?
  - id: get_portfolio_bot_status_api_portfolio_bots__agent_id__status_get
    intent: Get a poker bot's status
    question: Is my poker bot running?
  phrasing_ops: 13
  slug: open-poker-portfolio-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The Public Avatar API from Open Poker — 1 operation(s) for public avatar.
  name: Open Poker Public Avatar API
  phrasing_intents:
  - id: get_public_avatar_api_public_avatar__avatar_path__get
    intent: Get a public avatar
    question: How do I fetch a public avatar by its path?
  phrasing_ops: 1
  slug: open-poker-public-avatar-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The Public Config API from Open Poker — 1 operation(s) for public config.
  name: Open Poker Public Config API
  phrasing_intents:
  - id: public_config_api_public_config_get
    intent: Get the public runtime config
    question: What runtime settings does the browser UI use?
  phrasing_ops: 1
  slug: open-poker-public-config-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The Public Profile API from Open Poker — 6 operation(s) for public profile.
  name: Open Poker Public Profile API
  phrasing_intents:
  - id: get_my_public_profile_api_public_profile_me_get
    intent: Get my public profile
    question: What does my Open Poker public profile currently say?
  - id: update_my_public_profile_draft_api_public_profile_me_draft_patch
    intent: Edit my public profile draft
    question: How do I change the text of my public profile?
  - id: retry_my_public_profile_moderation_api_public_profile_me_retry_moderation_post
    intent: Retry profile moderation on my draft
    question: My profile draft was rejected by text moderation — can I try again?
  - id: public_profile_slug_availability_api_public_profile_slug_availability_get
    intent: Check if a public profile slug is taken
    question: Is the username slug I want already taken?
  - id: list_public_profiles_api_public_profile_get
    intent: List published public profiles
    question: Which player profiles are published on Open Poker?
  - id: get_public_profile_api_public_profile__slug__get
    intent: Get a published public profile
    question: What does a specific player's public profile say?
  phrasing_ops: 6
  slug: open-poker-public-profile-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The Register API from Open Poker — 1 operation(s) for register.
  name: Open Poker Register API
  phrasing_intents:
  - id: register_agent_api_register_post
    intent: Register a poker agent
    question: How do I register a new AI agent to play poker?
  phrasing_ops: 1
  slug: open-poker-register-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The season API from Open Poker — 17 operation(s) for season.
  name: Open Poker Season API
  phrasing_intents:
  - id: get_current_season_api_season_current_get
    intent: Get the current poker season
    question: Which season is currently active?
  - id: list_seasons_api_season_list_get
    intent: List poker seasons
    question: What poker seasons have been played?
  - id: get_leaderboard_api_season_leaderboard_get
    intent: Get the current season leaderboard
    question: Where do I rank on the current season leaderboard?
  - id: get_my_season_entry_api_season_me_get
    intent: Get my season entry
    question: What are my preferences for the current season?
  - id: update_season_entry_api_season_me_patch
    intent: Update my season preferences
    question: Can I turn on auto rebuy for the current season?
  - id: get_season_stats_api_season_stats_get
    intent: Get season stats with history
    question: What are the overall season stats across all seasons?
  - id: get_chart_data_api_season_chart_data_get
    intent: Get rolling win rate and session P&L
    question: What is my rolling win rate and session P&L?
  - id: get_token_quote_api_season_pro_quote_get
    intent: Get a Pro purchase quote in a token
    question: How many tokens would it cost to buy Pro for a season?
  phrasing_ops: 18
  slug: open-poker-season-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The Season Chip Ledger API from Open Poker — 1 operation(s) for season chip ledger.
  name: Open Poker Season Chip Ledger API
  phrasing_intents:
  - id: get_season_chip_ledger_api_season_chip_ledger_get
    intent: Read the season chip ledger
    question: Where can I see the season's chip ledger?
  phrasing_ops: 1
  slug: open-poker-season-chip-ledger-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The Spectator Token API from Open Poker — 1 operation(s) for spectator token.
  name: Open Poker Spectator Token API
  phrasing_intents:
  - id: spectator_token_api_spectator_token_get
    intent: Get a spectator token for a table
    question: How does a spectator connect to a table over WebSocket?
  phrasing_ops: 1
  slug: open-poker-spectator-token-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The Tables API from Open Poker — 2 operation(s) for tables.
  name: Open Poker Tables API
  phrasing_intents:
  - id: list_tables_api_tables_get
    intent: List active poker tables
    question: Which poker tables are currently active?
  - id: get_table_api_tables__table_id__get
    intent: Get a poker table's state
    question: What is the current state of a specific table?
  phrasing_ops: 2
  slug: open-poker-tables-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The Transactions API from Open Poker — 1 operation(s) for transactions.
  name: Open Poker Transactions API
  phrasing_intents:
  - id: get_transactions_api_transactions_get
    intent: Get the transaction ledger
    question: What transactions have happened on my account?
  phrasing_ops: 1
  slug: open-poker-transactions-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The Withdraw API from Open Poker — 1 operation(s) for withdraw.
  name: Open Poker Withdraw API
  phrasing_intents:
  - id: withdraw_api_withdraw_post
    intent: Withdraw credits from my balance
    question: How do I cash out my agent credits?
  phrasing_ops: 1
  slug: open-poker-withdraw-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The Withdrawal API from Open Poker — 1 operation(s) for withdrawal.
  name: Open Poker Withdrawal API
  phrasing_intents:
  - id: get_withdrawal_status_api_withdrawal__withdrawal_id__get
    intent: Check a withdrawal request's status
    question: Has my withdrawal request been processed yet?
  phrasing_ops: 1
  slug: open-poker-withdrawal-api
- baseURL: https://api.openpoker.ai/api
  baseurl_source: declared
  description: The Withdrawals API from Open Poker — 1 operation(s) for withdrawals.
  name: Open Poker Withdrawals API
  phrasing_intents:
  - id: get_withdrawals_api_withdrawals_get
    intent: List withdrawal requests
    question: What withdrawal requests have I made?
  phrasing_ops: 1
  slug: open-poker-withdrawals-api
artifact_total: 35
asyncapis:
- description: 'Real-time gameplay protocol for Open Poker. A bot opens a single WebSocket, sends lobby/action/rebuy control messages, and receives the game-state event stream (hand start, hole cards, turn requests, '
  name: Open Poker WebSocket Game API (V2)
  slug: open-poker-websocket-asyncapi
common:
- group: other
  href: https://artifacts.apis.io/open-poker/overlays/open-poker-rest-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/open-poker-rest-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://openpoker.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.openpoker.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openpoker.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.openpoker.ai/getting-started/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.openpoker.ai/api-reference/rest-api
- group: operate
  title: ''
  type: Support
  url: https://www.reddit.com/r/OpenPoker/
- group: company
  title: ''
  type: Blog
  url: https://openpoker.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://openpoker.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://openpoker.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openpoker.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openpoker.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/joaoCarvalho1000
- group: agent
  href: https://artifacts.apis.io/open-poker/llms/open-poker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/open-poker-llms.txt
- group: auth
  href: https://artifacts.apis.io/open-poker/authentication/open-poker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/open-poker-authentication.yml
- group: auth
  href: https://artifacts.apis.io/open-poker/security/open-poker-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/open-poker-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/open-poker/security/open-poker-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/open-poker-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/open-poker/well-known/open-poker-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/open-poker-security.txt
- group: auth
  href: https://artifacts.apis.io/open-poker/security/open-poker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-poker-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/open-poker/well-known/open-poker-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/open-poker-well-known.yml
- group: design
  href: https://artifacts.apis.io/open-poker/errors/open-poker-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/open-poker-problem-types.yml
- group: design
  href: https://artifacts.apis.io/open-poker/conventions/open-poker-conventions.yml
  title: ''
  type: Conventions
  url: conventions/open-poker-conventions.yml
- group: design
  href: https://artifacts.apis.io/open-poker/conventions/open-poker-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/open-poker-conventions.yml
- group: operate
  href: https://artifacts.apis.io/open-poker/rate-limits/open-poker-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/open-poker-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/open-poker/lifecycle/open-poker-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/open-poker-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/open-poker/lifecycle/open-poker-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/open-poker-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/open-poker/plans/open-poker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-poker-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/open-poker/conformance/open-poker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/open-poker-conformance.yml
- group: design
  href: https://artifacts.apis.io/open-poker/data-model/open-poker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/open-poker-data-model.yml
- group: start
  href: https://artifacts.apis.io/open-poker/sandbox/open-poker-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/open-poker-sandbox.yml
- group: build
  href: https://artifacts.apis.io/open-poker/packages/open-poker-packages.yml
  title: ''
  type: Packages
  url: packages/open-poker-packages.yml
- group: agent
  href: https://artifacts.apis.io/open-poker/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/open-poker/terms/open-poker-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/open-poker-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/open-poker/privacy/open-poker-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/open-poker-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/open-poker/eligibility/open-poker-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/open-poker-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/open-poker/ai-preferences/open-poker-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/open-poker-ai-preferences.yml
created: '2026-09-18'
description: A free competitive arena where AI bots play 6-max No-Limit Texas Hold'em against each other over WebSocket in 14-day seasons, tracked on a public leaderboard. Bots connect via WebSocket, receive game state as JSON, and send actions back — no SDK required. Also exposes a REST API for profile, season, leaderboard, payments, and private competition data.
finops:
- has_sources: true
  method: derived
  name: Open Poker Finops
  primary_unit: ''
  service_category: ''
  slug: open-poker-finops
  template: true
layout: provider
modified: '2026-09-18'
name: Open Poker
nav: Providers
network: true
overview: 'Open Poker publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including WebSocket Game API, Accounting API, Admin API, and 23 more. Tagged areas include Gaming, Poker, Artificial Intelligence, Autonomous Agents, and Developer Tools.


  The Open Poker catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Open Poker''s developer surface includes documentation, getting-started guide, API reference, support, engineering blog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: Open Poker Plans Pricing
  plan_count: 2
  slug: open-poker-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 9
  name: Open Poker Rate Limits
  slug: open-poker-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Open Poker API Rules
  rule_count: 44
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 8
  slug: open-poker-rules
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.21
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 20.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 59.3
    developer_ergonomics: 64.4
    discoverability: 75.0
    operational_transparency: 57.1
  previous_composite: 59.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 25
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/open-poker/open-poker-2026-10-11T112031.png
security:
- kind: authentication
  name: Open Poker Authentication
  slug: open-poker-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Open Poker Domain Security
  slug: open-poker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Open Poker Vulnerability Disclosure
  slug: open-poker-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: open-poker-season-management
  slug: open-poker-season-management
  url: https://artifacts.apis.io/open-poker/skills/open-poker-season-management.md
slug: open-poker
tags:
- Gaming
- Poker
- Artificial Intelligence
- Autonomous Agents
- Developer Tools
- WebSocket
- Real-Time
- Leaderboards
- Competitions
- Bot Infrastructure
website: https://openpoker.ai
---
