---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 109
  human_in_the_loop: 1
  name: creator-api-com Agentic Access
  operation_count: 212
  slug: creator-api-com-agentic-access
  summary_line: 212 operations · 109 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The 4based API from creator-api-com — 1 operation(s) for 4based.
  name: creator-api-com 4based API
  phrasing_intents:
  - id: get_4based_welcome_message_v1__account__4based_welcome_message_get
    intent: Get the 4Based welcome message
    question: What welcome message does 4Based show to new subscribers?
  - id: set_4based_welcome_message_v1__account__4based_welcome_message_put
    intent: Set the 4Based welcome message
    question: How do I change the welcome message 4Based sends to new subscribers?
  - id: delete_4based_welcome_message_v1__account__4based_welcome_message_delete
    intent: Delete the 4Based welcome message
    question: Can I remove the 4Based welcome message so it falls back to the default?
  phrasing_ops: 3
  slug: creator-api-com-4based-api
- description: The Accounts API from creator-api-com — 2 operation(s) for accounts.
  name: creator-api-com Accounts API
  phrasing_intents:
  - id: accounts_list_v1_accounts_get
    intent: List creator accounts
    question: Which creator accounts exist on the platform?
  - id: accounts_delete_v1_accounts__creator_id__delete
    intent: Delete a creator account
    question: How do I delete a creator account?
  phrasing_ops: 2
  slug: creator-api-com-accounts-api
- description: The Ad tracking API from creator-api-com — 5 operation(s) for ad tracking.
  name: creator-api-com Ad tracking API
  phrasing_intents:
  - id: native_tracking_transactions_v1__account__tracking_links__campaign_id__transactions_get
    intent: List transactions for a tracking link
    question: How many transactions did a tracking link campaign generate?
  - id: native_tracking_spenders_v1__account__tracking_links__campaign_id__spenders_get
    intent: List spenders for a tracking link
    question: Who spent money on a tracking link campaign?
  - id: links_api_smart_links_get
    intent: List smart links
    question: What smart links do I have?
  - id: clicks_api_smart_links__smart_link_id__clicks_get
    intent: List clicks on a smart link
    question: How many people clicked a smart link?
  - id: conversion_rows_api_smart_links__smart_link_id__conversions_get
    intent: List conversions for a smart link
    question: Which clicks on a smart link turned into conversions?
  phrasing_ops: 5
  slug: creator-api-com-ad-tracking-api
- description: The Affiliates API from creator-api-com — 7 operation(s) for affiliates.
  name: creator-api-com Affiliates API
  phrasing_intents:
  - id: affiliate_terms_v1_affiliates_terms_get
    intent: Read the partner program terms
    question: What are the commercial terms of the partner program?
  - id: affiliate_status_v1_affiliates_status_get
    intent: Check my affiliate program status
    question: Which partner page face should my affiliate link show?
  - id: affiliate_signup_v1_affiliates_signup_post
    intent: Sign up as a partner
    question: How do I register as a partner?
  - id: affiliate_me_v1_affiliates_me_get
    intent: View my affiliate portal
    question: What does my partner portal show?
  - id: affiliate_update_v1_affiliates_me_patch
    intent: Update my affiliate profile
    question: How do I change my payout details?
  - id: affiliate_referrals_v1_affiliates_me_referrals_get
    intent: List my referrals
    question: Who has signed up through my affiliate link?
  - id: affiliate_commissions_v1_affiliates_me_commissions_get
    intent: List my commissions
    question: How much have I earned in commissions?
  - id: affiliate_payouts_v1_affiliates_me_payouts_get
    intent: List my payouts
    question: When were my payouts sent?
  phrasing_ops: 8
  slug: creator-api-com-affiliates-api
- description: The Analytics API from creator-api-com — 10 operation(s) for analytics.
  name: creator-api-com Analytics API
  phrasing_intents:
  - id: analytics_transactions_by_type_v1__account__analytics_transactions_by_type_get
    intent: Break down a creator's transactions by type
    question: How much of my creator revenue came from tips versus sales?
  - id: analytics_transaction_summary_v1__account__analytics_transactions_summary_get
    intent: Summarize a creator's transaction totals
    question: What are my total transaction counts and amounts for a period?
  - id: analytics_earnings_overview_v1__account__analytics_earnings_get
    intent: Get a creator's earnings overview
    question: What are my total earnings and payout status for a period?
  - id: analytics_historical_performance_v1__account__analytics_historical_get
    intent: Chart a creator's historical performance
    question: How has my creator revenue trended over time?
  - id: analytics_period_comparison_v1__account__analytics_comparison_get
    intent: Compare two periods of a creator's performance
    question: How do my earnings compare between two different periods?
  - id: analytics_revenue_forecast_v1__account__analytics_forecast_get
    intent: Forecast a creator's future revenue
    question: What does my revenue look like over the next few weeks?
  - id: analytics_transaction_count_v1__account__analytics_transactions_count_get
    intent: Count a creator's transactions
    question: How many transactions has my creator account had?
  - id: analytics_fan_revenue_v1__account__analytics_fans_get
    intent: List a creator's fans and their revenue
    question: Which of my fans spend the most on my content?
  phrasing_ops: 10
  slug: creator-api-com-analytics-api
- description: The Auth API from creator-api-com — 15 operation(s) for auth.
  name: creator-api-com Auth API
  phrasing_intents:
  - id: auth_register_v1_auth_register_post
    intent: Register an account and start the free trial
    question: How do I sign up for a new account and get trial credits?
  - id: auth_login_v1_auth_login_post
    intent: Log in to my account
    question: How do I sign in to my account?
  - id: auth_logout_v1_auth_logout_post
    intent: Log out of my account
    question: How do I sign out of my account?
  - id: auth_me_v1_auth_me_get
    intent: Get my account details
    question: Who am I logged in as?
  - id: auth_update_me_v1_auth_me_patch
    intent: Update my account details
    question: How do I change my own account settings?
  - id: auth_change_password_v1_auth_password_post
    intent: Change my password and sign out everywhere
    question: How do I change my password and sign out all other devices?
  - id: auth_rotate_key_v1_auth_keys_rotate_post
    intent: Rotate my account's API key
    question: How do I get a new secret for my account key?
  - id: auth_verify_check_v1_auth_email_verify_get
    intent: Check an email verification link
    question: Is this email verification link still valid?
  phrasing_ops: 18
  slug: creator-api-com-auth-api
- description: The Billing API from creator-api-com — 18 operation(s) for billing.
  name: creator-api-com Billing API
  phrasing_intents:
  - id: billing_view_v1_billing_get
    intent: View credit balance and spend
    question: How much credit do I have left and how much have I spent?
  - id: billing_usage_daily_v1_billing_usage_daily_get
    intent: Get daily usage buckets
    question: How many calls and credits did I use each day over the last week?
  - id: usage_recent_v1_billing_usage_recent_get
    intent: List recent requests
    question: What did my API key do in the dashboard Request Explorer?
  - id: billing_plans_v1_billing_plans_get
    intent: List purchasable credit packs
    question: Which credit packs can I buy?
  - id: billing_checkout_v1_billing_checkout_post
    intent: Start a credit pack checkout
    question: How do I buy a credit pack through Stripe Checkout?
  - id: billing_orders_v1_billing_orders_get
    intent: List credit pack orders
    question: What credit pack orders have I placed?
  - id: billing_card_v1_billing_card_get
    intent: View saved card and auto top-up
    question: What card is saved and is auto top-up on?
  - id: billing_remove_card_v1_billing_card_delete
    intent: Remove the saved card
    question: How do I detach my saved card and turn off auto top-up?
  phrasing_ops: 20
  slug: creator-api-com-billing-api
- description: The Connect API from creator-api-com — 5 operation(s) for connect.
  name: creator-api-com Connect API
  phrasing_intents:
  - id: connect_import_v1_connect_import_post
    intent: Connect a native account by importing credentials
    question: How do I connect a OnlyFans or Fansly account by importing a session cookie?
  - id: connect_login_v1_connect_login_post
    intent: Connect an account by direct login
    question: How do I connect an account whose login is a plain request with no hosted browser?
  - id: connect_session_start_v1_connect_session_post
    intent: Start a hosted-browser login for OnlyFans or Fansly
    question: How do I start a hosted-browser login for OnlyFans or Fansly?
  - id: connect_session_complete_v1_connect_session__session_id__complete_post
    intent: Poll a hosted-browser login
    question: How do I check whether a hosted-browser login has finished?
  - id: connect_session_cancel_v1_connect_session__session_id__delete
    intent: Cancel a hosted-browser login
    question: How do I abort a hosted-browser login and release the browser?
  phrasing_ops: 5
  slug: creator-api-com-connect-api
- description: The Exports API from creator-api-com — 6 operation(s) for exports.
  name: creator-api-com Exports API
  phrasing_intents:
  - id: exports_datasets_v1_exports_datasets_get
    intent: List export datasets
    question: Which export datasets are available to download?
  - id: exports_create_v1__account__exports_post
    intent: Start an export
    question: How do I kick off a new export for an account?
  - id: exports_list_v1__account__exports_get
    intent: List an account's exports
    question: What exports has a particular account run?
  - id: exports_status_v1_exports__job_id__get
    intent: Check an export job's status
    question: Is my export job finished yet?
  - id: exports_delete_v1_exports__job_id__delete
    intent: Delete an export job
    question: Can I delete an export job I no longer need?
  - id: exports_download_v1_exports__job_id__download_get
    intent: Download an export job
    question: How do I download the file from a finished export?
  - id: exports_cancel_v1_exports__job_id__cancel_post
    intent: Cancel an export job
    question: Can I cancel an export job that's still running?
  - id: exports_retry_v1_exports__job_id__retry_post
    intent: Retry a failed export job
    question: How do I retry an export job that failed?
  phrasing_ops: 8
  slug: creator-api-com-exports-api
- description: The Fan Summary Categories API from creator-api-com — 4 operation(s) for fan summary categories.
  name: creator-api-com Fan Summary Categories API
  phrasing_intents:
  - id: list_categories_v1_fan_summary_categories_get
    intent: List fan summary categories (v1)
    question: Which categories are available for fan summary sections?
  - id: create_category_v1_fan_summary_categories_post
    intent: Create a fan summary category (v1)
    question: How do I add a new category to the v1 fan summary section?
  - id: list_categories_api_fan_summary_categories_get
    intent: List fan summary categories (legacy API)
    question: What categories exist in the legacy /api fan summary section?
  - id: create_category_api_fan_summary_categories_post
    intent: Create a fan summary category (legacy API)
    question: How do I create a fan summary category on the legacy /api path?
  - id: update_category_v1_fan_summary_categories__category_id__put
    intent: Update a fan summary category (v1)
    question: How do I rename or edit a category in the v1 fan summary section?
  - id: delete_category_v1_fan_summary_categories__category_id__delete
    intent: Delete a fan summary category (v1)
    question: How do I remove a category from the v1 fan summary section?
  - id: update_category_api_fan_summary_categories__category_id__put
    intent: Update a fan summary category (legacy API)
    question: How do I edit a category in the legacy /api fan summary section?
  - id: delete_category_api_fan_summary_categories__category_id__delete
    intent: Delete a fan summary category (legacy API)
    question: How do I remove a category from the legacy /api fan summary section?
  phrasing_ops: 8
  slug: creator-api-com-fan-summary-categories-api
- description: The Fans API from creator-api-com — 2 operation(s) for fans.
  name: creator-api-com Fans API
  phrasing_intents:
  - id: native_fan_notes_v1__account__fans__fan_id__notes_get
    intent: Get a fan's notes
    question: What notes have I left on a particular fan?
  - id: fan_summary_v1__account__fans__fan_id__summary_get
    intent: Get a fan's summary
    question: What does the platform know about a specific fan?
  phrasing_ops: 2
  slug: creator-api-com-fans-api
- description: The Feed API from creator-api-com — 1 operation(s) for feed.
  name: creator-api-com Feed API
  phrasing_intents:
  - id: feed_schedule_v1__account__feed_post
    intent: Schedule a feed post on a creator account
    question: How do I schedule a photo or video feed post for an OnlyFans or Fansly account?
  phrasing_ops: 1
  slug: creator-api-com-feed-api
- description: The Go API from creator-api-com — 1 operation(s) for go.
  name: creator-api-com Go API
  phrasing_intents:
  - id: smart_link_redirect_go__smart_link_id__get
    intent: Follow a smart link
    question: How do I follow a smart link and get redirected to the tracked link?
  phrasing_ops: 1
  slug: creator-api-com-go-api
- description: The Health API from creator-api-com — 1 operation(s) for health.
  name: creator-api-com Health API
  phrasing_intents:
  - id: health_health_get
    intent: Check the service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: creator-api-com-health-api
- description: The L API from creator-api-com — 1 operation(s) for l.
  name: creator-api-com L API
  phrasing_intents:
  - id: link_redirect_l__slug__get
    intent: Follow a short link
    question: How do I follow a short link like /l/abc?
  phrasing_ops: 1
  slug: creator-api-com-l-api
- description: The Links API from creator-api-com — 3 operation(s) for links.
  name: creator-api-com Links API
  phrasing_intents:
  - id: links_create_v1_links_post
    intent: Create a link
    question: How do I create a new link?
  - id: links_list_v1_links_get
    intent: List my links
    question: Which links have I created?
  - id: links_get_v1_links__link_id__get
    intent: Get a link
    question: What are the details of one link?
  - id: links_update_v1_links__link_id__patch
    intent: Update a link
    question: How do I rename or edit an existing link?
  - id: links_delete_v1_links__link_id__delete
    intent: Delete a link
    question: How do I delete a link?
  - id: links_stats_v1_links__link_id__stats_get
    intent: Get a link's stats
    question: How many clicks has a link received?
  phrasing_ops: 6
  slug: creator-api-com-links-api
- description: The Media API from creator-api-com — 7 operation(s) for media.
  name: creator-api-com Media API
  phrasing_intents:
  - id: media_upload_v1__account__media_upload_post
    intent: Upload a Fansly or OnlyFans photo or video for posting
    question: How do I upload media to a Fansly or OnlyFans account so I can attach it to a post?
  - id: fourbased_reel_upload_v1__account__media_reels_post
    intent: Publish a Reels video to 4based
    question: Can I publish a video to 4based that qualifies for Reels?
  - id: media_vault_upload_v1__account__media_vault_post
    intent: Upload a photo or video to the OnlyFans media vault
    question: How do I save media to the OnlyFans media vault and get a persistent ID?
  - id: media_vault_status_v1__account__media_vault_upload_status__job_id__get
    intent: Check a vault upload job
    question: Has my vault upload finished processing?
  - id: media_mirror_create_v1__account__media_mirror_post
    intent: Create a non-expiring mirror link for OnlyFans media
    question: Can I get a link to an OnlyFans file that never expires?
  - id: media_mirror_status_v1__account__media_mirror__job_id__get
    intent: Check a mirror job
    question: Is my media mirror job done?
  - id: media_mirror_download_v1_media_mirror__job_id__download_get
    intent: Download a mirrored file
    question: How do I download the bytes of a completed mirror?
  phrasing_ops: 7
  slug: creator-api-com-media-api
- description: The Migrations API from creator-api-com — 4 operation(s) for migrations.
  name: creator-api-com Migrations API
  phrasing_intents:
  - id: migrations_create_v1__account__migrations_post
    intent: Start a data migration job
    question: How do I extract my agency's data from an old CRM and stage it for review?
  - id: migrations_list_v1__account__migrations_get
    intent: List data migration jobs for an account
    question: Which data migration jobs have been run for my account?
  - id: migrations_status_v1_migrations__job_id__get
    intent: Check a migration job's status
    question: Has my account migration finished?
  - id: migrations_approve_v1_migrations__job_id__approve_post
    intent: Merge a migration's staged items into live data
    question: How do I move staged items into live Monitor data?
  - id: migrations_cancel_v1_migrations__job_id__cancel_post
    intent: Cancel a data migration job
    question: Can I cancel a data migration job that hasn't finished?
  phrasing_ops: 5
  slug: creator-api-com-migrations-api
- description: The Native API from creator-api-com — 1 operation(s) for native.
  name: creator-api-com Native API
  phrasing_intents:
  - id: native_get_v1__account__native__path__get
    intent: Read a native path on an account
    question: How do I read a custom path on a creator's account?
  - id: native_write_v1__account__native__path__put
    intent: Write a value to a native path
    question: How do I set a value on a custom path of an account?
  - id: postV1ByAccountNativeByPath
    intent: Create a value on a native path
    question: How do I create a new value on an account's custom path?
  - id: patchV1ByAccountNativeByPath
    intent: Update a value on a native path
    question: How do I update an existing value on an account's custom path?
  - id: deleteV1ByAccountNativeByPath
    intent: Delete a value from a native path
    question: How do I delete a value from an account's custom path?
  phrasing_ops: 5
  slug: creator-api-com-native-api
- description: The P API from creator-api-com — 2 operation(s) for p.
  name: creator-api-com P API
  phrasing_intents:
  - id: slx_pl_public_p__slug__get
    intent: Get a public page
    question: How do I fetch a public page by its slug?
  - id: slx_pl_cta_p__slug__go__idx__get
    intent: Open a public page link
    question: How do I open a link on a public page by its index?
  phrasing_ops: 2
  slug: creator-api-com-p-api
- description: The Platforms API from creator-api-com — 1 operation(s) for platforms.
  name: creator-api-com Platforms API
  phrasing_intents:
  - id: platforms_v1_platforms_get
    intent: List supported platforms and auth fields
    question: Which platforms can I connect to, and what auth fields do they need?
  phrasing_ops: 1
  slug: creator-api-com-platforms-api
- description: The Profitability API from creator-api-com — 5 operation(s) for profitability.
  name: creator-api-com Profitability API
  phrasing_intents:
  - id: configuration_v1__account__analytics_profitability_config__year___month__get
    intent: Get a profitability config for a month
    question: What profitability configuration is set for a creator's account in a given month?
  - id: configure_v1__account__analytics_profitability_config__year___month__put
    intent: Set a profitability config for a month
    question: How do I set the profit configuration for a month?
  - id: delete_v1__account__analytics_profitability_config__year___month__delete
    intent: Delete a profitability config for a month
    question: Can I remove the profitability configuration for a month?
  - id: batch_api_analytics_financial_profitability_post
    intent: Run a batch profitability calculation
    question: Can I calculate profitability for several accounts in one request?
  - id: history_api_analytics_financial_profitability__account__history_get
    intent: Get profitability history (v2)
    question: What does the v2 profitability history endpoint return for a creator?
  - id: history_v1__account__analytics_profitability_history_get
    intent: Get past monthly profitability
    question: How has my profitability trended over the last months?
  - id: monthly_v1__account__analytics_profitability_get
    intent: Get profitability for a month
    question: What were my profits for a given month?
  phrasing_ops: 7
  slug: creator-api-com-profitability-api
- description: The Share API from creator-api-com — 1 operation(s) for share.
  name: creator-api-com Share API
  phrasing_intents:
  - id: slx_share_public_share__token__get
    intent: Open a shared link
    question: How do I open a shared link by its token?
  phrasing_ops: 1
  slug: creator-api-com-share-api
- description: The Signup API from creator-api-com — 1 operation(s) for signup.
  name: creator-api-com Signup API
  phrasing_intents:
  - id: signup_v1_signup_post
    intent: Sign up for a retired trial key
    question: Is the old unverified signup still handing out keys and credits?
  phrasing_ops: 1
  slug: creator-api-com-signup-api
- description: The Smart Link Ad Spend API from creator-api-com — 4 operation(s) for smart link ad spend.
  name: creator-api-com Smart Link Ad Spend API
  phrasing_intents:
  - id: slx_meta_list_v1_smart_link_ad_spend_meta_get
    intent: List smart link ad spend connections
    question: Which smart link ad spend connections have I set up?
  - id: slx_meta_connect_v1_smart_link_ad_spend_meta_post
    intent: Connect a smart link ad spend account
    question: How do I link my smart link account to an ad spend account?
  - id: slx_meta_sync_v1_smart_link_ad_spend_meta__connection_id__sync_post
    intent: Sync a smart link ad spend connection
    question: How do I refresh the ad spend data for a smart link connection?
  - id: slx_meta_assign_v1_smart_link_ad_spend_meta__connection_id__campaigns__campaign_id__patch
    intent: Assign a smart link to an ad spend campaign
    question: How do I attach a smart link to an ad spend campaign?
  - id: slx_meta_delete_v1_smart_link_ad_spend_meta__connection_id__delete
    intent: Disconnect a smart link ad spend connection
    question: How do I unlink a smart link ad spend connection?
  phrasing_ops: 5
  slug: creator-api-com-smart-link-ad-spend-api
- description: The Smart Link Dashboard API from creator-api-com — 1 operation(s) for smart link dashboard.
  name: creator-api-com Smart Link Dashboard API
  phrasing_intents:
  - id: slx_dashboard_v1_smart_link_dashboard_get
    intent: Get smart link performance dashboard
    question: How is my smart link performance across all links?
  phrasing_ops: 1
  slug: creator-api-com-smart-link-dashboard-api
- description: The Smart Link Postbacks API from creator-api-com — 3 operation(s) for smart link postbacks.
  name: creator-api-com Smart Link Postbacks API
  phrasing_intents:
  - id: sl_postbacks_list_v1__account__smart_link_postbacks_get
    intent: List smart link postbacks
    question: Which postback URLs are set up for my smart link?
  - id: sl_postbacks_create_v1__account__smart_link_postbacks_post
    intent: Create a smart link postback
    question: How do I send smart link conversion data to my own endpoint?
  - id: sl_postbacks_get_v1__account__smart_link_postbacks__postback_id__get
    intent: Get a smart link postback
    question: What URL and settings does one smart link postback have?
  - id: sl_postbacks_update_v1__account__smart_link_postbacks__postback_id__patch
    intent: Update a smart link postback
    question: Can I change the URL a smart link postback sends to?
  - id: sl_postbacks_delete_v1__account__smart_link_postbacks__postback_id__delete
    intent: Delete a smart link postback
    question: How do I stop sending smart link conversions to a URL?
  - id: sl_postbacks_test_v1__account__smart_link_postbacks__postback_id__test_post
    intent: Test a smart link postback
    question: Can I send a test conversion to a smart link postback URL?
  phrasing_ops: 6
  slug: creator-api-com-smart-link-postbacks-api
- description: The Smart Link Prelanders API from creator-api-com — 6 operation(s) for smart link prelanders.
  name: creator-api-com Smart Link Prelanders API
  phrasing_intents:
  - id: slx_pl_list_v1_smart_link_prelanders_get
    intent: List smart link prelanders
    question: Which smart link prelanders have I created?
  - id: slx_pl_create_v1_smart_link_prelanders_post
    intent: Create a smart link prelander
    question: How do I create a new smart link prelander?
  - id: slx_pl_templates_v1_smart_link_prelanders_templates_get
    intent: List smart link prelander templates
    question: What prelander templates are available for smart links?
  - id: slx_pl_get_v1_smart_link_prelanders__pid__get
    intent: Get a smart link prelander
    question: How do I view one smart link prelander?
  - id: slx_pl_update_v1_smart_link_prelanders__pid__patch
    intent: Update a smart link prelander
    question: How do I edit an existing smart link prelander?
  - id: slx_pl_delete_v1_smart_link_prelanders__pid__delete
    intent: Delete a smart link prelander
    question: How do I delete a smart link prelander?
  - id: slx_pl_publish_v1_smart_link_prelanders__pid__publish_post
    intent: Publish a smart link prelander
    question: How do I publish a smart link prelander so it goes live?
  - id: slx_pl_unpublish_v1_smart_link_prelanders__pid__unpublish_post
    intent: Unpublish a smart link prelander
    question: How do I take a smart link prelander offline again?
  phrasing_ops: 9
  slug: creator-api-com-smart-link-prelanders-api
- description: The Smart Link Shares API from creator-api-com — 2 operation(s) for smart link shares.
  name: creator-api-com Smart Link Shares API
  phrasing_intents:
  - id: slx_shares_v1_smart_link_shares_get
    intent: List smart link shares
    question: Which smart link shares have I created?
  - id: slx_share_delete_v1_smart_link_shares__token__delete
    intent: Delete a smart link share
    question: How do I delete a smart link share?
  phrasing_ops: 2
  slug: creator-api-com-smart-link-shares-api
- description: The Smart Link Traffic Sources API from creator-api-com — 6 operation(s) for smart link traffic sources.
  name: creator-api-com Smart Link Traffic Sources API
  phrasing_intents:
  - id: slx_source_templates_v1_smart_link_traffic_sources_templates_get
    intent: List smart link traffic source templates
    question: What traffic source templates are available for tagging smart links?
  - id: slx_sources_v1_smart_link_traffic_sources_get
    intent: List smart link traffic sources
    question: Which traffic sources have I set up for tagging smart links?
  - id: slx_source_create_v1_smart_link_traffic_sources_post
    intent: Create a smart link traffic source
    question: How do I create a new traffic source for tagging smart links?
  - id: slx_source_update_v1_smart_link_traffic_sources__source_id__patch
    intent: Update a smart link traffic source
    question: Can I rename or edit an existing smart link traffic source?
  - id: slx_source_delete_v1_smart_link_traffic_sources__source_id__delete
    intent: Delete a smart link traffic source
    question: How do I delete a traffic source I no longer use for tagging smart links?
  - id: slx_source_url_v1_smart_link_traffic_sources__source_id__tagged_url_post
    intent: Get a tagged URL for a traffic source
    question: How do I get a smart link URL tagged with a specific traffic source?
  - id: slx_spend_list_v1_smart_link_traffic_sources__source_id__spend_get
    intent: List spend for a traffic source
    question: How much spend has a smart link traffic source generated?
  - id: slx_spend_set_v1_smart_link_traffic_sources__source_id__spend_post
    intent: Set spend for a traffic source
    question: How do I record spend attributed to a smart link traffic source?
  phrasing_ops: 9
  slug: creator-api-com-smart-link-traffic-sources-api
- description: The Smart Links API from creator-api-com — 14 operation(s) for smart links.
  name: creator-api-com Smart Links API
  phrasing_intents:
  - id: sl_create_v1__account__smart_links_post
    intent: Create a smart link
    question: How do I create a smart link for one of my accounts?
  - id: sl_list_v1__account__smart_links_get
    intent: List smart links
    question: Which smart links does a creator have?
  - id: sl_get_v1__account__smart_links__smart_link_id__get
    intent: Get a smart link
    question: What are the details of one smart link?
  - id: sl_update_v1__account__smart_links__smart_link_id__patch
    intent: Update a smart link
    question: Can I rename or edit an existing smart link?
  - id: sl_delete_v1__account__smart_links__smart_link_id__delete
    intent: Delete a smart link
    question: How do I delete a smart link?
  - id: sl_stats_v1__account__smart_links__smart_link_id__stats_get
    intent: Get smart link stats
    question: How many clicks has a smart link had?
  - id: sl_clicks_v1__account__smart_links__smart_link_id__clicks_get
    intent: List smart link clicks
    question: Who clicked a smart link?
  - id: sl_conversions_v1__account__smart_links__smart_link_id__conversions_get
    intent: List smart link conversions
    question: Which clicks on a smart link turned into conversions?
  phrasing_ops: 21
  slug: creator-api-com-smart-links-api
- description: The Stored API from creator-api-com — 4 operation(s) for stored.
  name: creator-api-com Stored API
  phrasing_intents:
  - id: stored_trial_links_v1__account__stored_trial_links_get
    intent: List a connected account's stored trial links
    question: Which trial links have I stored for a connected account?
  - id: stored_tracking_links_route_v1__account__stored_tracking_links_get
    intent: List a connected account's stored tracking links
    question: What tracking links are stored for a connected account?
  - id: stored_shared_trial_links_v1__account__stored_shared_trial_links_get
    intent: List a connected account's shared trial links
    question: Which trial links have I shared with a connected account?
  - id: stored_shared_tracking_links_v1__account__stored_shared_tracking_links_get
    intent: List a connected account's shared tracking links
    question: What tracking links have I shared with a connected account?
  phrasing_ops: 4
  slug: creator-api-com-stored-api
- description: The Support Access API from creator-api-com — 1 operation(s) for support access.
  name: creator-api-com Support Access API
  phrasing_intents:
  - id: get_support_access_v1_support_access_get
    intent: Check my support access
    question: Is my support access still active?
  - id: set_support_access_v1_support_access_post
    intent: Request support access
    question: How do I request support access for my account?
  phrasing_ops: 2
  slug: creator-api-com-support-access-api
- description: The Tags API from creator-api-com — 3 operation(s) for tags.
  name: creator-api-com Tags API
  phrasing_intents:
  - id: tags_add_v1_tags_post
    intent: Add a tag
    question: How do I tag a piece of content?
  - id: tags_list_v1_tags_get
    intent: List tags
    question: What tags exist across my content?
  - id: tags_counts_v1_tags_counts_get
    intent: Count tags
    question: How many tags are used across my content?
  - id: tags_delete_v1_tags__tag_id__delete
    intent: Delete a tag
    question: How do I remove a tag I no longer use?
  phrasing_ops: 4
  slug: creator-api-com-tags-api
- description: The Team API from creator-api-com — 8 operation(s) for team.
  name: creator-api-com Team API
  phrasing_intents:
  - id: permission_catalog_v1_team_permissions_get
    intent: List team permissions
    question: Which roles and permissions can I assign to team members?
  - id: members_v1_team_members_get
    intent: List team members
    question: Who are the members of my team?
  - id: update_member_v1_team_members__user_id__patch
    intent: Update a team member
    question: Can I change a team member's role?
  - id: remove_member_v1_team_members__user_id__delete
    intent: Remove a team member
    question: How do I remove a member from my team?
  - id: invites_v1_team_invites_get
    intent: List team invites
    question: Which team invites have been sent?
  - id: invite_v1_team_invites_post
    intent: Invite someone to the team
    question: How do I invite a new person to my team?
  - id: cancel_invite_v1_team_invites__invite_id__delete
    intent: Cancel a team invite
    question: Can I withdraw a team invite I sent?
  - id: inspect_v1_team_invites_inspect_post
    intent: Inspect a team invite
    question: Can I check whether a team invite was accepted?
  phrasing_ops: 10
  slug: creator-api-com-team-api
- description: The Trial Links API from creator-api-com — 1 operation(s) for trial links.
  name: creator-api-com Trial Links API
  phrasing_intents:
  - id: native_trial_detail_v1__account__trial_links__trial_id__get
    intent: Get a trial link
    question: How do I look up a trial link by its ID?
  phrasing_ops: 1
  slug: creator-api-com-trial-links-api
- description: The Webhooks API from creator-api-com — 6 operation(s) for webhooks.
  name: creator-api-com Webhooks API
  phrasing_intents:
  - id: webhook_events_v1_webhooks_events_get
    intent: List all webhook events
    question: What events has my account received through webhooks?
  - id: webhooks_list_v1__account__webhooks_get
    intent: List a connected account's webhooks
    question: Which webhooks are set up for a connected account?
  - id: webhooks_create_v1__account__webhooks_post
    intent: Create a webhook for a connected account
    question: How do I send fan events to my own endpoint?
  - id: webhooks_get_v1__account__webhooks__hook_id__get
    intent: Get a webhook on a connected account
    question: What URL and events does a specific webhook on my account listen for?
  - id: webhooks_update_v1__account__webhooks__hook_id__patch
    intent: Update a webhook on a connected account
    question: Can I change the URL or events a webhook listens for?
  - id: webhooks_delete_v1__account__webhooks__hook_id__delete
    intent: Delete a webhook on a connected account
    question: How do I stop sending events to an endpoint I no longer use?
  - id: webhooks_test_v1__account__webhooks__hook_id__test_post
    intent: Send a test event to a webhook
    question: How do I check that my endpoint receives signed webhook events?
  - id: webhooks_deliveries_v1__account__webhooks__hook_id__deliveries_get
    intent: List a webhook's delivery attempts
    question: Why isn't my endpoint receiving events?
  phrasing_ops: 9
  slug: creator-api-com-webhooks-api
- description: The Whoami API from creator-api-com — 1 operation(s) for whoami.
  name: creator-api-com Whoami API
  phrasing_intents:
  - id: whoami_v1_whoami_get
    intent: Identify the authenticated user
    question: Which user is my API key authenticated as?
  phrasing_ops: 1
  slug: creator-api-com-whoami-api
artifact_total: 48
common:
- group: other
  href: https://artifacts.apis.io/creator-api-com/capabilities/creator-api-com-capability-edges.yml
  title: creator-api-com Business Capability Map
  type: CapabilityMap
  url: capabilities/creator-api-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/creator-api-com/agentic-access/creator-api-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/creator-api-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/creator-api-com/plans/creator-api-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/creator-api-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/creator-api-com/rules/creator-api-com-rules.yml
  title: ''
  type: Spectral
  url: rules/creator-api-com-rules.yml
- group: design
  href: https://artifacts.apis.io/creator-api-com/json-ld/creator-api-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/creator-api-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/creator-api-com/vocabulary/creator-api-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/creator-api-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/creator-api-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/creator-api-com/data-model/creator-api-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/creator-api-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/creator-api-com/security/creator-api-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/creator-api-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/creator-api-com/errors/creator-api-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/creator-api-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/creator-api-com/conformance/creator-api-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/creator-api-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/creator-api-com/llms/creator-api-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/creator-api-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/creator-api-com/well-known/creator-api-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/creator-api-com-security.txt
- group: auth
  href: https://artifacts.apis.io/creator-api-com/well-known/creator-api-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/creator-api-com-app-security.txt
- group: auth
  href: https://artifacts.apis.io/creator-api-com/well-known/creator-api-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/creator-api-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/creator-api-com/well-known/creator-api-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/creator-api-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/creator-api-com/hosts/creator-api-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/creator-api-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/creator-api-com/vendors/creator-api-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/creator-api-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://creator-api.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://creator-api.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://creator-api.com/docs/sdk
- group: company
  title: ''
  type: Blog
  url: https://creator-api.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://creator-api.com/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://creator-api.com/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.creator-api.com</code
- group: docs
  title: ''
  type: APIReference
  url: https://creator-api.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/creator-api-com/security/creator-api-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/creator-api-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/creator-api-com/security/creator-api-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creator-api-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://creator-api.com/
- group: commercial
  href: https://artifacts.apis.io/creator-api-com/terms/creator-api-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/creator-api-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/creator-api-com/privacy/creator-api-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/creator-api-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/creator-api-com/eligibility/creator-api-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/creator-api-com-eligibility.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://creator-api.com/openapi.json
  - status: null
    url: https://api.creator-api.com/openapi.json
  - status: 401
    url: https://creator-api.com/mcp
  - status: 401
    url: https://api.creator-api.com/mcp
  - status: 401
    url: https://app.creator-api.com/api/mcp
  - status: 200
    url: https://creator-api.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: CreatorAPI offers a unified REST API that provides native access to OnlyFans, Fansly, Fanvue, and 4based platforms. It delivers password‑less connection, managed residential proxies, AI‑powered fan tools, smart links, tagging, CRM capabilities, webhooks, and data export functionality. Users can start free with 1,000 credits and no credit‑card required, enabling developers to integrate adult‑content platforms into their applications efficiently.
finops:
- has_sources: true
  method: derived
  name: creator-api-com Finops
  primary_unit: ''
  service_category: ''
  slug: creator-api-com-finops
  template: true
image: https://creator-api.com/og-image.png
jsonld:
- class_count: 2
  name: Creator Api Com Context
  property_count: 4
  slug: creator-api-com-context
layout: provider
modified: '2026-10-30'
name: creator-api-com
nav: Providers
network: true
overview: 'creator-api-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including 4based API, Accounts API, Ad tracking API, and 35 more. Tagged areas include Only Fans, Fansly, Fanvue, 4based, and Automation.


  The creator-api-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  creator-api-com''s developer surface includes documentation, engineering blog, signup flow, getting-started guide, API reference, and 27 more developer resources.'
plans:
- name: creator-api-com Plans Pricing
  plan_count: 5
  slug: creator-api-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: creator-api-com Rate Limits
  slug: creator-api-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: creator-api-com API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: creator-api-com-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.44
  coverage:
    artifact_dirs: 39
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 43.8
    developer_ergonomics: 45.8
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 38
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: creator-api-com Authentication
  slug: creator-api-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: creator-api-com Domain Security
  slug: creator-api-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: creator-api-com Vulnerability Disclosure
  slug: creator-api-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: accounts-list
  slug: creator-api-com-accounts-list
  url: https://artifacts.apis.io/creator-api-com/skills/creator-api-com-accounts-list.md
slug: creator-api-com
tags:
- Only Fans
- Fansly
- Fanvue
- 4based
- Automation
- CRM
- Webhook
- Pricing
- Documentation
website: https://creator-api.com/
---
