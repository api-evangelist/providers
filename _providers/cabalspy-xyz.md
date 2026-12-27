---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 2
  name: cabalspy-xyz Agentic Access
  operation_count: 97
  slug: cabalspy-xyz-agentic-access
  summary_line: 97 operations · 41 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Admin API from cabalspy-xyz — 7 operation(s) for admin.
  name: cabalspy-xyz Admin API
  phrasing_intents:
  - id: admin_run_monitor_admin_run_monitor_post
    intent: Trigger the subscription monitor
    question: How do I manually run the subscription monitor?
  - id: admin_protect_user_admin_protect_user_post
    intent: Protect a user from being neutralized
    question: How do I mark a user as protected so the burst sweep leaves them alone?
  - id: admin_unprotect_user_admin_unprotect_user_post
    intent: Unprotect a user
    question: How do I remove the protected flag from a user?
  - id: admin_set_plan_admin_set_plan_post
    intent: Change a user's plan manually
    question: How do I change a user's plan for an enterprise contract?
  - id: admin_test_mails_admin_test_mails_post
    intent: Send test emails to a recipient
    question: How do I send all email templates to a test address?
  - id: admin_list_quarantined_admin_quarantined_get
    intent: List quarantined accounts
    question: Which accounts were neutralized by the burst sweep?
  - id: admin_restore_user_admin_restore_user_post
    intent: Restore a quarantined user
    question: How do I undo a quarantine after a false positive?
  phrasing_ops: 7
  slug: cabalspy-xyz-admin-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: Aggregate analytics over tracked wallets.
  name: cabalspy-xyz Analytics API
  phrasing_intents:
  - id: getAnalytics
    intent: Get aggregate analytics over tracked wallets
    question: What is the win rate for tracked wallets on Solana over the last 30 days?
  phrasing_ops: 1
  slug: cabalspy-xyz-analytics-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Api Uptime API from cabalspy-xyz — 1 operation(s) for api uptime.
  name: cabalspy-xyz Api Uptime API
  phrasing_intents:
  - id: get_uptime_api_uptime_get
    intent: Check uptime of the API
    question: Is the API up right now?
  phrasing_ops: 1
  slug: cabalspy-xyz-api-uptime-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Auth API from cabalspy-xyz — 2 operation(s) for auth.
  name: cabalspy-xyz Auth API
  phrasing_intents:
  - id: google_login_auth_google_get
    intent: Start a Google login
    question: How do I sign a user in with Google?
  - id: google_callback_auth_google_callback_get
    intent: Complete a Google login
    question: What happens after a user signs in with Google?
  phrasing_ops: 2
  slug: cabalspy-xyz-auth-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Billing API from cabalspy-xyz — 5 operation(s) for billing.
  name: cabalspy-xyz Billing API
  phrasing_intents:
  - id: billing_portal_billing_portal_post
    intent: Open the billing portal for a customer
    question: How do I send a customer to the Stripe billing portal?
  - id: billing_resume_billing_resume_post
    intent: Resume a canceled subscription
    question: Can I undo a customer's subscription cancellation?
  - id: billing_page_billing__category__get
    intent: Open a billing page
    question: How do I open the billing page for a customer?
  - id: billing_checkout_billing_checkout_post
    intent: Start a billing checkout
    question: How do I start a billing checkout for a customer?
  - id: billing_portal_billing_portal__sub_id__post
    intent: Open the billing portal for a subscription
    question: How do I open the billing portal for one subscription?
  phrasing_ops: 5
  slug: cabalspy-xyz-billing-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Bounty API from cabalspy-xyz — 3 operation(s) for bounty.
  name: cabalspy-xyz Bounty API
  phrasing_intents:
  - id: bounty_page_bounty_get
    intent: Open the bounty page
    question: Where are the bounties listed?
  - id: bounty_submit_bounty_submit_post
    intent: Submit a bounty
    question: How do I submit a new bounty?
  - id: bounty_telegram_link_bounty_telegram_link_post
    intent: Generate a Telegram bounty link
    question: How do I get a Telegram deep link to submit bounties?
  phrasing_ops: 3
  slug: cabalspy-xyz-bounty-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: KOL bundle detection on Solana tokens.
  name: cabalspy-xyz Bundle API
  phrasing_intents:
  - id: getBundleSnapshot
    intent: Detect KOL bundles on a Solana token
    question: Which wallets bought the same token as a KOL in the same block?
  phrasing_ops: 1
  slug: cabalspy-xyz-bundle-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Change Password API from cabalspy-xyz — 1 operation(s) for change password.
  name: cabalspy-xyz Change Password API
  phrasing_intents:
  - id: change_password_change_password_post
    intent: Change my password
    question: How do I change my password on CabalSpy?
  phrasing_ops: 1
  slug: cabalspy-xyz-change-password-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Change Username API from cabalspy-xyz — 1 operation(s) for change username.
  name: cabalspy-xyz Change Username API
  phrasing_intents:
  - id: change_username_change_username_post
    intent: Change my username
    question: How do I change my username on CabalSpy?
  phrasing_ops: 1
  slug: cabalspy-xyz-change-username-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Changelog.json API from cabalspy-xyz — 1 operation(s) for changelog.json.
  name: cabalspy-xyz Changelog.json API
  phrasing_intents:
  - id: changelog_public_changelog_json_get
    intent: Read the public changelog
    question: What's the latest release changelog for the public API?
  phrasing_ops: 1
  slug: cabalspy-xyz-changelog-json-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Checkout Started API from cabalspy-xyz — 1 operation(s) for checkout started.
  name: cabalspy-xyz Checkout Started API
  phrasing_intents:
  - id: checkout_started_checkout_started_post
    intent: Record that a checkout was opened
    question: How does the frontend signal that a checkout was opened?
  phrasing_ops: 1
  slug: cabalspy-xyz-checkout-started-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Csid API from cabalspy-xyz — 9 operation(s) for csid.
  name: cabalspy-xyz Csid API
  phrasing_intents:
  - id: csid_overview_csid_get
    intent: Open the CSID overview page
    question: Where is the CSID overview page?
  - id: csid_home_csid_instances_get
    intent: List CSID instances
    question: Which CSID instances exist?
  - id: csid_create_csid_apps_post
    intent: Create a CSID app
    question: How do I create a new CSID app?
  - id: csid_app_csid_apps__app_id___tab__get
    intent: Open a CSID app tab
    question: How do I open a specific tab of a CSID app?
  - id: csid_app_csid_apps__app_id__get
    intent: Get a CSID app
    question: How do I look up a CSID app by its ID?
  - id: csid_action_csid_apps__app_id__do__action__post
    intent: Run an action on a CSID app
    question: How do I run an action on a CSID app?
  - id: csid_logo_csid_apps__app_id__logo_post
    intent: Upload a logo to a CSID app
    question: How do I upload a logo to a CSID app?
  - id: csid_billing_csid_billing_get
    intent: View CSID billing
    question: Where can I see CSID billing?
  phrasing_ops: 9
  slug: cabalspy-xyz-csid-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Dashboard API from cabalspy-xyz — 1 operation(s) for dashboard.
  name: cabalspy-xyz Dashboard API
  phrasing_intents:
  - id: dashboard_dashboard_get
    intent: Open the dashboard
    question: What does the dashboard show?
  phrasing_ops: 1
  slug: cabalspy-xyz-dashboard-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The FastAPI API from cabalspy-xyz — 1 operation(s) for fastapi.
  name: cabalspy-xyz Fast API
  phrasing_intents:
  - id: login_page__get
    intent: Open the login page
    question: Where do I log in to the cabalspy-xyz service?
  phrasing_ops: 1
  slug: cabalspy-xyz-fastapi-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Forgot Password API from cabalspy-xyz — 1 operation(s) for forgot password.
  name: cabalspy-xyz Forgot Password API
  phrasing_intents:
  - id: forgot_password_page_forgot_password_get
    intent: Open the forgot password page
    question: Where do I reset my password if I forgot it?
  - id: forgot_password_submit_forgot_password_post
    intent: Request a password reset email
    question: How do I get a password reset link sent to my email?
  phrasing_ops: 2
  slug: cabalspy-xyz-forgot-password-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Generate Api Key API from cabalspy-xyz — 1 operation(s) for generate api key.
  name: cabalspy-xyz Generate Api Key API
  phrasing_intents:
  - id: generate_api_key_generate_api_key_post
    intent: Generate an API key
    question: How do I get a new API key for my account?
  phrasing_ops: 1
  slug: cabalspy-xyz-generate-api-key-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Internal API from cabalspy-xyz — 4 operation(s) for internal.
  name: cabalspy-xyz Internal API
  phrasing_intents:
  - id: changelog_add_internal_changelog_post
    intent: Add an entry to the internal changelog
    question: How do I add a new change to the internal changelog?
  - id: changelog_list_internal_changelog_get
    intent: List the internal changelog
    question: What changes are in the internal changelog?
  - id: changelog_edit_internal_changelog__eid__post
    intent: Edit a pending changelog entry
    question: How do I edit a pending changelog entry?
  - id: changelog_republish_internal_changelog_publish_post
    intent: Rebuild and republish the changelog docs
    question: How do I rebuild the changelog docs after a failed push?
  - id: marketing_admin_internal_marketing_post
    intent: Admin actions on the changelog token
    question: How do I sync or run the changelog token?
  phrasing_ops: 5
  slug: cabalspy-xyz-internal-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Invoice API from cabalspy-xyz — 1 operation(s) for invoice.
  name: cabalspy-xyz Invoice API
  phrasing_intents:
  - id: download_invoice_invoice__invoice_number__download_get
    intent: Download an invoice
    question: Can I download an invoice as a PDF?
  phrasing_ops: 1
  slug: cabalspy-xyz-invoice-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Keys API from cabalspy-xyz — 5 operation(s) for keys.
  name: cabalspy-xyz Keys API
  phrasing_intents:
  - id: api_keys_create_api_keys_create_post
    intent: Create a new API key
    question: How do I generate a new API key for my account?
  - id: api_keys_revoke_api_keys__key_id__revoke_post
    intent: Revoke an API key
    question: How do I deactivate an API key I no longer use?
  - id: api_keys_rename_api_keys__key_id__rename_post
    intent: Rename an API key's display name
    question: Can I change the display name of an API key?
  - id: key_products_list_api_keys_products_get
    intent: List API key products
    question: Which products can I get API keys for?
  - id: key_products_api_keys__key_id__products_post
    intent: Grant an API key access to products
    question: How do I give an API key access to a product?
  phrasing_ops: 5
  slug: cabalspy-xyz-keys-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Kol Endpoints API from cabalspy-xyz — 1 operation(s) for kol endpoints.
  name: cabalspy-xyz Kol Endpoints API
  phrasing_intents:
  - id: kol_endpoints_kol_endpoints_get
    intent: List endpoints for KOLs
    question: What endpoints does KOLs have for the Fast Kol service?
  phrasing_ops: 1
  slug: cabalspy-xyz-kol-endpoints-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Logout API from cabalspy-xyz — 1 operation(s) for logout.
  name: cabalspy-xyz Logout API
  phrasing_intents:
  - id: logout_logout_get
    intent: Log out the current user
    question: How do I log out of my account?
  phrasing_ops: 1
  slug: cabalspy-xyz-logout-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Newsletter API from cabalspy-xyz — 1 operation(s) for newsletter.
  name: cabalspy-xyz Newsletter API
  phrasing_intents:
  - id: newsletter_preview_newsletter__nid__preview_get
    intent: Preview a newsletter
    question: Can I see how a newsletter will render before sending it?
  phrasing_ops: 1
  slug: cabalspy-xyz-newsletter-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Offer API from cabalspy-xyz — 2 operation(s) for offer.
  name: cabalspy-xyz Offer API
  phrasing_intents:
  - id: offer_page_offer__token__get
    intent: Open an offer page
    question: How do I show a customer the offer they were sent?
  - id: offer_checkout_offer__token__checkout_post
    intent: Check out an offer
    question: How does a customer buy an offer?
  phrasing_ops: 2
  slug: cabalspy-xyz-offer-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Plan Billing API from cabalspy-xyz — 1 operation(s) for plan billing.
  name: cabalspy-xyz Plan Billing API
  phrasing_intents:
  - id: plan_billing_plan_billing_get
    intent: Get the plan billing endpoint
    question: What does the plan billing endpoint return?
  phrasing_ops: 1
  slug: cabalspy-xyz-plan-billing-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Register API from cabalspy-xyz — 1 operation(s) for register.
  name: cabalspy-xyz Register API
  phrasing_intents:
  - id: register_page_register_get
    intent: Get the user registration page
    question: What does the sign-up form look like?
  - id: register_register_post
    intent: Register a new user
    question: How do I sign up a new user?
  phrasing_ops: 2
  slug: cabalspy-xyz-register-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Resend Verification API from cabalspy-xyz — 1 operation(s) for resend verification.
  name: cabalspy-xyz Resend Verification API
  phrasing_intents:
  - id: resend_verification_resend_verification_post
    intent: Resend a verification email
    question: How do I send a user a fresh verification email?
  phrasing_ops: 1
  slug: cabalspy-xyz-resend-verification-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Reset Password API from cabalspy-xyz — 1 operation(s) for reset password.
  name: cabalspy-xyz Reset Password API
  phrasing_intents:
  - id: reset_password_page_reset_password_get
    intent: Show the reset password page
    question: How do I open the password reset form with a token?
  - id: reset_password_submit_reset_password_post
    intent: Reset a password with a token
    question: How do I set a new password after receiving a reset token?
  phrasing_ops: 2
  slug: cabalspy-xyz-reset-password-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Sandbox API from cabalspy-xyz — 1 operation(s) for sandbox.
  name: cabalspy-xyz Sandbox API
  slug: cabalspy-xyz-sandbox-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Settings API from cabalspy-xyz — 2 operation(s) for settings.
  name: cabalspy-xyz Settings API
  phrasing_intents:
  - id: settings_page_settings_get
    intent: Open the settings page
    question: Where do I change my account settings?
  - id: api_keys_page_settings_api_keys_get
    intent: Manage API keys
    question: How do I rotate or revoke my API keys?
  phrasing_ops: 2
  slug: cabalspy-xyz-settings-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: Live and historical cluster, entry and exit signals.
  name: cabalspy-xyz Signals API
  phrasing_intents:
  - id: getSignals
    intent: Get live trade signals for tracked wallets
    question: Which tokens are several tracked wallets buying at once right now?
  - id: getSignalsHistory
    intent: Backtest cluster signals on past days
    question: What would a cluster strategy have signaled on past days?
  phrasing_ops: 2
  slug: cabalspy-xyz-signals-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Smart Endpoints API from cabalspy-xyz — 1 operation(s) for smart endpoints.
  name: cabalspy-xyz Smart Endpoints API
  phrasing_intents:
  - id: smart_endpoints_page_smart_endpoints_get
    intent: List smart endpoints
    question: Which smart endpoints are available for my account?
  phrasing_ops: 1
  slug: cabalspy-xyz-smart-endpoints-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Test Endpoint API from cabalspy-xyz — 1 operation(s) for test endpoint.
  name: cabalspy-xyz Test Endpoint API
  phrasing_intents:
  - id: test_endpoint_test_endpoint_post
    intent: Test an endpoint
    question: How do I send a test request to the test endpoint?
  phrasing_ops: 1
  slug: cabalspy-xyz-test-endpoint-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Token API from cabalspy-xyz — 1 operation(s) for token.
  name: cabalspy-xyz Token API
  phrasing_intents:
  - id: login_token_post
    intent: Get an access token for a username and password
    question: How do I get an OAuth access token with a username and password?
  phrasing_ops: 1
  slug: cabalspy-xyz-token-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: Per token stats, holders and transactions of tracked wallets.
  name: cabalspy-xyz Tokens API
  phrasing_intents:
  - id: getTokenStats
    intent: Get aggregate stats for a token
    question: What is the total market cap and holder count for a token?
  - id: getTokenHolders
    intent: List tracked holders of a token
    question: Which tracked wallets hold a token, ranked by amount?
  - id: getTokenTransactions
    intent: List tracked wallet trades in a token
    question: What buys and sells have tracked wallets made in a token?
  phrasing_ops: 3
  slug: cabalspy-xyz-tokens-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: Live trade feed, time windows, counts and volume.
  name: cabalspy-xyz Transactions API
  phrasing_intents:
  - id: getLatestTransactions
    intent: Get the latest tracked transactions
    question: What is the most recent trade made by tracked wallets on a chain?
  - id: getTransactionsTimerange
    intent: Get tracked transactions in a time window
    question: How many tracked wallets traded in the last hour?
  - id: getTransactionCount
    intent: Count tracked transactions in a time window
    question: How many tracked trades happened in a given time window?
  - id: getTransactionVolume
    intent: Get tracked transaction volume in a time window
    question: What is the total trading volume of tracked wallets in a time window?
  phrasing_ops: 4
  slug: cabalspy-xyz-transactions-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Unsubscribe API from cabalspy-xyz — 1 operation(s) for unsubscribe.
  name: cabalspy-xyz Unsubscribe API
  phrasing_intents:
  - id: unsubscribe_unsubscribe_get
    intent: Unsubscribe without logging in
    question: How do I unsubscribe from a mailing list without logging in?
  - id: unsubscribe_oneclick_unsubscribe_post
    intent: Unsubscribe with a one-click POST
    question: How do I unsubscribe with a one-click POST request?
  phrasing_ops: 2
  slug: cabalspy-xyz-unsubscribe-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Update Data API from cabalspy-xyz — 1 operation(s) for update data.
  name: cabalspy-xyz Update Data API
  phrasing_intents:
  - id: update_data_update_data_get
    intent: Get the update data endpoint
    question: What does the update-data endpoint return?
  phrasing_ops: 1
  slug: cabalspy-xyz-update-data-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Usage API from cabalspy-xyz — 1 operation(s) for usage.
  name: cabalspy-xyz Usage API
  phrasing_intents:
  - id: usage_usage_get
    intent: Get usage data
    question: How much have I used so far?
  phrasing_ops: 1
  slug: cabalspy-xyz-usage-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Verify Email API from cabalspy-xyz — 1 operation(s) for verify email.
  name: cabalspy-xyz Verify Email API
  phrasing_intents:
  - id: verify_email_verify_email_get
    intent: Verify an email address
    question: How do I confirm an email address is valid?
  phrasing_ops: 1
  slug: cabalspy-xyz-verify-email-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: Tracked wallet lists, lookup, leaderboard, tracker, holdings, PnL calendar, history and connections.
  name: cabalspy-xyz Wallets API
  phrasing_intents:
  - id: listWallets
    intent: List tracked wallets on a chain
    question: Which tracked wallets are on a given Solana or BNB Chain address?
  - id: lookupWallet
    intent: Look up a wallet address
    question: Is a given wallet address tracked across any chain?
  - id: getWalletLeaderboard
    intent: Rank tracked wallets by volume
    question: Which tracked wallets have the highest trading volume over a period?
  - id: getWalletTracker
    intent: Get a wallet's trading profile
    question: What are the period stats and win rate distribution for a wallet?
  - id: getWalletHoldings
    intent: Get a wallet's on-chain token balances
    question: What token balances does a tracked wallet hold right now?
  - id: getWalletPnlCalendar
    intent: Get a wallet's daily PnL calendar
    question: How has a wallet's PnL changed day by day?
  - id: getWalletHistory
    intent: Get a wallet's lifetime trade history
    question: What trades has a wallet made over its lifetime?
  - id: getWalletConnections
    intent: Find wallets connected by shared token activity
    question: Which tracked wallets share token activity with a given wallet?
  phrasing_ops: 8
  slug: cabalspy-xyz-wallets-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Webhook API from cabalspy-xyz — 4 operation(s) for webhook.
  name: cabalspy-xyz Webhook API
  phrasing_intents:
  - id: helio_webhook_webhook_helio_post
    intent: Send a webhook to Helio
    question: How do I post a webhook to the Helio endpoint?
  - id: stripe_webhook_webhook_stripe_post
    intent: Send a webhook to Stripe
    question: How do I post a webhook to Stripe's endpoint?
  - id: telegram_verify_webhook_webhook_telegram_verify_post
    intent: Handle the Telegram verification bot
    question: What happens when the Telegram verification bot sends a /start?
  - id: telegram_webhook_webhook_telegram_post
    intent: Respond to Telegram bounty release buttons
    question: How does the Telegram webhook react to the release buttons?
  phrasing_ops: 4
  slug: cabalspy-xyz-webhook-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Whale Endpoints API from cabalspy-xyz — 1 operation(s) for whale endpoints.
  name: cabalspy-xyz Whale Endpoints API
  phrasing_intents:
  - id: whale_endpoints_page_whale_endpoints_get
    intent: List whale endpoints
    question: Which endpoints are registered for whale tracking?
  phrasing_ops: 1
  slug: cabalspy-xyz-whale-endpoints-api
- baseURL: https://api.cabalspy.xyz/v1
  baseurl_source: declared
  description: The Widget API from cabalspy-xyz — 4 operation(s) for widget.
  name: cabalspy-xyz Widget API
  phrasing_intents:
  - id: widget_overview_widget_get
    intent: Get the widget overview
    question: What does the widget overview show?
  - id: widget_integration_widget_integration_get
    intent: Get widget integration details
    question: How do I integrate the widget with my site?
  - id: whitelist_request_widget_whitelist_request_post
    intent: Request to whitelist the widget
    question: How do I get the widget whitelisted?
  - id: whitelist_remove_widget_whitelist__req_id__remove_post
    intent: Remove a widget whitelist request
    question: How do I withdraw a widget whitelist request?
  phrasing_ops: 4
  slug: cabalspy-xyz-widget-api
artifact_total: 68
asyncapis:
- description: ''
  name: Cabalspy Xyz Webhooks
  slug: cabalspy-xyz-webhooks
common:
- group: other
  href: https://artifacts.apis.io/cabalspy-xyz/capabilities/cabalspy-xyz-capability-edges.yml
  title: cabalspy-xyz Business Capability Map
  type: CapabilityMap
  url: capabilities/cabalspy-xyz-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/cabalspy-xyz/well-known/cabalspy-xyz-cabalspy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cabalspy-xyz-cabalspy-security.txt
- group: agent
  href: https://artifacts.apis.io/cabalspy-xyz/agentic-access/cabalspy-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cabalspy-xyz-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cabalspy-xyz/plans/cabalspy-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cabalspy-xyz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cabalspy-xyz/rules/cabalspy-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/cabalspy-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/cabalspy-xyz/json-ld/cabalspy-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cabalspy-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/cabalspy-xyz/vocabulary/cabalspy-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cabalspy-xyz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cabalspy-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cabalspy-xyz/asyncapi/cabalspy-xyz-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cabalspy-xyz-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cabalspy-xyz/data-model/cabalspy-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cabalspy-xyz-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cabalspy-xyz/changelog/cabalspy-xyz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cabalspy-xyz-changelog.yml
- group: design
  href: https://artifacts.apis.io/cabalspy-xyz/conventions/cabalspy-xyz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cabalspy-xyz-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.cabalspy.xyz/privacy.html
- group: auth
  href: https://artifacts.apis.io/cabalspy-xyz/authentication/cabalspy-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cabalspy-xyz-authentication.yml
- group: design
  href: https://artifacts.apis.io/cabalspy-xyz/errors/cabalspy-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cabalspy-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cabalspy-xyz/conformance/cabalspy-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cabalspy-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cabalspy-xyz/llms/cabalspy-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cabalspy-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/cabalspy-xyz/a2a/cabalspy-xyz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cabalspy-xyz-a2a.yml
- group: auth
  href: https://artifacts.apis.io/cabalspy-xyz/well-known/cabalspy-xyz-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cabalspy-xyz-www-security.txt
- group: auth
  href: https://artifacts.apis.io/cabalspy-xyz/well-known/cabalspy-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cabalspy-xyz-security.txt
- group: agent
  href: https://artifacts.apis.io/cabalspy-xyz/well-known/cabalspy-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cabalspy-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/cabalspy-xyz/hosts/cabalspy-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cabalspy-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/cabalspy-xyz/vendors/cabalspy-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cabalspy-xyz-vendors.yml
- group: build
  href: https://artifacts.apis.io/cabalspy-xyz/packages/cabalspy-xyz-packages.yml
  title: ''
  type: Packages
  url: packages/cabalspy-xyz-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.cabalspy.xyz/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cabalspy.xyz/
- group: start
  title: ''
  type: SignUp
  url: https://apidashboard.cabalspy.xyz/register
- group: build
  title: ''
  type: SDKs
  url: https://www.cabalspy.xyz/sdks/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cabalspy.xyz/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cabalspy.xyz/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CabalSpy
- group: auth
  href: https://artifacts.apis.io/cabalspy-xyz/security/cabalspy-xyz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cabalspy-xyz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cabalspy-xyz/security/cabalspy-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cabalspy-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cabalspy.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cabalspy.xyz/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.cabalspy.xyz/
- group: commercial
  title: ''
  type: Pricing
  url: https://cabalspy.xyz/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cabalspy.xyz/get-started/
- group: operate
  title: ''
  type: Support
  url: https://docs.cabalspy.xyz#support
- group: commercial
  href: https://artifacts.apis.io/cabalspy-xyz/terms/cabalspy-xyz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cabalspy-xyz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cabalspy-xyz/privacy/cabalspy-xyz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cabalspy-xyz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cabalspy-xyz/eligibility/cabalspy-xyz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cabalspy-xyz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cabalspy-xyz/ai-preferences/cabalspy-xyz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cabalspy-xyz-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.cabalspy.xyz/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.cabalspy.xyz/.well-known/skills/index.json
created: '2026-10-30'
description: CabalSpy XYZ is a technology company specializing in advanced data analytics and espionage tools for cybersecurity professionals. Founded to provide deep network visibility, the firm offers a suite of APIs that enable real-time monitoring, threat intelligence aggregation, and automated reporting. Their platform integrates with existing security stacks, delivering actionable insights through customizable dashboards and programmable endpoints. CabalSpy XYZ emphasizes privacy, compliance, and scalability, serving enterprises across finance, healthcare, and government sectors with robust, secure solutions.
finops:
- has_sources: true
  method: derived
  name: cabalspy-xyz Finops
  primary_unit: subscription
  service_category: ''
  slug: cabalspy-xyz-finops
  template: false
image: https://www.cabalspy.xyz/og/default.png
json_schemas:
- name: Body_change_password_change_password_post
  property_count: 4
  slug: cabalspy-xyz-body-change-password-change-password-post
- name: Body_change_username_change_username_post
  property_count: 3
  slug: cabalspy-xyz-body-change-username-change-username-post
- name: Body_csid_logo_csid_apps__app_id__logo_post
  property_count: 1
  slug: cabalspy-xyz-body-csid-logo-csid-apps-app-id-logo-post
- name: Body_forgot_password_submit_forgot_password_post
  property_count: 1
  slug: cabalspy-xyz-body-forgot-password-submit-forgot-password-post
- name: Body_generate_api_key_generate_api_key_post
  property_count: 2
  slug: cabalspy-xyz-body-generate-api-key-generate-api-key-post
- name: Body_login_token_post
  property_count: 7
  slug: cabalspy-xyz-body-login-token-post
- name: Body_register_register_post
  property_count: 8
  slug: cabalspy-xyz-body-register-register-post
- name: Body_reset_password_submit_reset_password_post
  property_count: 3
  slug: cabalspy-xyz-body-reset-password-submit-reset-password-post
- name: FeedTransaction
  property_count: 15
  slug: cabalspy-xyz-feed-transaction
- name: Pagination
  property_count: 4
  slug: cabalspy-xyz-pagination
- name: Position
  property_count: 13
  slug: cabalspy-xyz-position
- name: Profile
  property_count: 7
  slug: cabalspy-xyz-profile
- name: Token
  property_count: 12
  slug: cabalspy-xyz-token
- name: WinRateBuckets
  property_count: 4
  slug: cabalspy-xyz-win-rate-buckets
jsonld:
- class_count: 19
  name: Cabalspy Xyz Context
  property_count: 79
  slug: cabalspy-xyz-context
layout: provider
modified: '2026-10-30'
name: cabalspy-xyz
nav: Providers
network: true
overview: 'cabalspy-xyz publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Admin API, Analytics API, Api Uptime API, and 40 more. Tagged areas include Company, Data Analytics, Cybersecurity, and Enterprise.


  The cabalspy-xyz catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  cabalspy-xyz''s developer surface includes changelog, authentication, signup flow, documentation, pricing, getting-started guide, support, and 38 more developer resources.'
plans:
- name: cabalspy-xyz Plans Pricing
  plan_count: 13
  slug: cabalspy-xyz-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: cabalspy-xyz API Rules
  rule_count: 52
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 6
  slug: cabalspy-xyz-rules
scopes:
- name: cabalspy-xyz Scopes
  scope_count: 0
  slug: cabalspy-xyz-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.51
  coverage:
    artifact_dirs: 40
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 60.2
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 14.3
      derived: 0
      marker_coverage: 0.0
      total: 43
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cabalspy-xyz/cabalspy-xyz-2026-11-03T122914.png
security:
- kind: authentication
  name: cabalspy-xyz Authentication
  slug: cabalspy-xyz-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: cabalspy-xyz Domain Security
  slug: cabalspy-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: cabalspy-xyz Vulnerability Disclosure
  slug: cabalspy-xyz-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: cabalspy-xyz-login-flow
  slug: cabalspy-xyz-login-flow
  url: https://artifacts.apis.io/cabalspy-xyz/skills/cabalspy-xyz-login-flow.md
slug: cabalspy-xyz
tags:
- Company
- Data Analytics
- Cybersecurity
- Enterprise
website: https://cabalspy.xyz/
---
