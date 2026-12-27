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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 126
  human_in_the_loop: 6
  name: licensy-ai Agentic Access
  operation_count: 238
  slug: licensy-ai-agentic-access
  summary_line: 238 operations · 126 acting · 6 human-in-the-loop
api_count: 1
apis:
- description: Licensy MCP — Physician & PA licensing data for AI clients.
  name: Licensy MCP
  slug: licensy-mcp
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The admin API from licensy-ai — 71 operation(s) for admin.
  name: licensy-ai Admin API
  phrasing_intents:
  - id: get_all_users_api_v2_admin_users_get
    intent: List all users
    question: How do I get the full list of users in the system?
  - id: recent_signups_api_v2_admin_users_recent_signups_get
    intent: See recent signups and their MCP calls
    question: Which new users have never made an MCP call yet?
  - id: user_lookup_api_v2_admin_users_lookup_get
    intent: Look up a user by email with full usage history
    question: What is a particular user's plan and MCP usage history?
  - id: delete_user_api_v2_admin_users__user_id__delete
    intent: Delete a user
    question: How do I delete a user and their usage limits?
  - id: get_user_api_v2_admin_users__user_id__get
    intent: Get a user's details
    question: How do I see the details of one user?
  - id: update_user_api_v2_admin_users__user_id__patch
    intent: Update a user's role or status
    question: How do I deactivate a user or change their role?
  - id: add_temp_report_credits_api_v2_admin_users__user_id__temp_credits_post
    intent: Add temporary report credits
    question: How do I give a user extra temporary report credits?
  - id: reduce_temp_report_credits_api_v2_admin_users__user_id__temp_credits_reduce_post
    intent: Reduce temporary report credits
    question: How do I take temporary report credits away from a user?
  phrasing_ops: 78
  slug: licensy-ai-admin-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The admin-license-submissions API from licensy-ai — 5 operation(s) for admin-license-submissions.
  name: licensy-ai Admin License Submissions API
  phrasing_intents:
  - id: list_license_submissions_api_v2_admin_license_submissions__get
    intent: List license submissions
    question: Which license submissions have been submitted?
  - id: get_license_submission_api_v2_admin_license_submissions__submission_id__get
    intent: Get a license submission
    question: What details are on a submitted license application?
  - id: get_pdf_url_api_v2_admin_license_submissions__submission_id__pdf_url_get
    intent: Get a license submission's PDF URL
    question: How do I download the PDF of a license submission?
  - id: approve_license_submission_api_v2_admin_license_submissions__submission_id__approve_post
    intent: Approve a license submission
    question: How do I approve a submitted license application?
  - id: reject_license_submission_api_v2_admin_license_submissions__submission_id__reject_post
    intent: Reject a license submission
    question: How do I reject a license application?
  phrasing_ops: 5
  slug: licensy-ai-admin-license-submissions-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The admin-npi API from licensy-ai — 4 operation(s) for admin-npi.
  name: licensy-ai Admin Npi API
  phrasing_intents:
  - id: trigger_seed_api_v2_admin_npi_seed_post
    intent: Start a full NPI import
    question: How do I load every individual provider from NPPES into the database?
  - id: trigger_weekly_update_api_v2_admin_npi_weekly_update_post
    intent: Apply the latest NPI weekly update
    question: How do I apply the latest NPPES weekly delta to the provider database?
  - id: get_npi_status_api_v2_admin_npi_status_get
    intent: Check the latest NPI update status
    question: When did the most recent NPI weekly update run?
  - id: get_npi_stats_api_v2_admin_npi_stats_get
    intent: Get NPI table statistics
    question: How many NPI providers are in the database?
  phrasing_ops: 4
  slug: licensy-ai-admin-npi-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The admin-nursys API from licensy-ai — 4 operation(s) for admin-nursys.
  name: licensy-ai Admin Nursys API
  phrasing_intents:
  - id: nursys_connectivity_api_v2_admin_nursys_connectivity_get
    intent: Test Nursys API connectivity
    question: Can I check that the Nursys API is reachable before sending real transactions?
  - id: rotate_nursys_password_api_v2_admin_nursys_rotate_password_post
    intent: Rotate the Nursys API password
    question: How do I rotate the Nursys API password?
  - id: nursys_queue_stats_api_v2_admin_nursys_queue_get
    intent: Check the Nursys transaction queue
    question: How many Nursys transactions are waiting, pending or failed right now?
  - id: nursys_poll_once_api_v2_admin_nursys_poll_once_post
    intent: Poll the Nursys queue now
    question: Can I drain the Nursys queue immediately instead of waiting for the scheduler?
  phrasing_ops: 4
  slug: licensy-ai-admin-nursys-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The auth API from licensy-ai — 4 operation(s) for auth.
  name: licensy-ai Auth API
  phrasing_intents:
  - id: get_current_user_info_api_v2_auth_me_get
    intent: Get my own user info
    question: Which user am I signed in as?
  - id: check_trial_status_api_v2_auth_check_trial_get
    intent: Check trial eligibility for a plan
    question: Am I eligible for a trial of a specific plan?
  - id: verify_reset_token_api_v2_auth_verify_reset_token_post
    intent: Verify a password reset code
    question: Is this password reset code still valid?
  - id: reset_password_api_v2_auth_reset_password_post
    intent: Reset a user's password using a reset code
    question: Can I set a new password for a user after they request a password reset?
  phrasing_ops: 4
  slug: licensy-ai-auth-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The authentication API from licensy-ai — 9 operation(s) for authentication.
  name: licensy-ai Authentication API
  phrasing_intents:
  - id: create_setup_intent_api_v1_auth_create_setup_intent_post
    intent: Create a Stripe SetupIntent for signup
    question: How do I collect a payment method during a user's signup?
  - id: login_api_v1_auth_login_post
    intent: Log in a user and get an access token
    question: How do I log in a user and get an access token?
  - id: check_user_api_v1_auth_check_user_post
    intent: Check a user's credentials against the auth table
    question: Can I verify a user's email and password against the auth.users table?
  - id: check_email_api_v1_auth_check_email_post
    intent: Check if an email is already registered
    question: Is this email address already taken in the system?
  - id: signup_api_v1_auth_signup_post
    intent: Register a new user account
    question: How do I register a new user with a full name and organization?
  - id: get_user_profile_api_v1_auth_me_get
    intent: Get the current user's profile
    question: What profile information is stored for the signed-in user?
  - id: update_user_profile_api_v1_auth_me_patch
    intent: Update the current user's profile
    question: How do I change my own profile name or phone number?
  - id: logout_api_v1_auth_logout_post
    intent: Log out the current user
    question: How do I log out the user and invalidate their session?
  phrasing_ops: 10
  slug: licensy-ai-authentication-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The blog API from licensy-ai — 7 operation(s) for blog.
  name: licensy-ai Blog API
  phrasing_intents:
  - id: get_blog_posts_api_v2_blog_posts_get
    intent: List blog posts
    question: What blog posts are published on the Notion blog?
  - id: get_blog_post_by_slug_api_v2_blog_posts__slug__get
    intent: Get a blog post by slug
    question: How do I fetch the full content of a blog post from its slug?
  - id: sync_blog_posts_api_v2_blog_sync_post
    intent: Refresh the blog from Notion
    question: How do I force a fresh sync of blog posts from Notion?
  - id: update_post_status_api_v2_blog_posts__page_id__status_patch
    intent: Change a blog post's status
    question: How do I publish or archive a blog post in Notion?
  - id: get_database_url_api_v2_blog_database_url_get
    intent: Get the Notion blog database URL
    question: Where do I create new blog posts in Notion?
  - id: test_notion_connection_api_v2_blog_test_connection_get
    intent: Test the Notion blog connection
    question: Is the Notion API connection to the blog working?
  - id: get_blog_image_api_v2_blog_images__filename__get
    intent: Proxy a blog post's featured image
    question: How do I get a stable URL for a blog post's featured image?
  phrasing_ops: 7
  slug: licensy-ai-blog-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The credentials API from licensy-ai — 1 operation(s) for credentials.
  name: licensy-ai Credentials API
  phrasing_intents:
  - id: get_credentials_api_v1_credentials__get
    intent: Get my API credentials and usage limits
    question: What API key and usage limits do I have?
  - id: regenerate_credential_key_api_v1_credentials__patch
    intent: Regenerate my API credential key
    question: How do I rotate my API key?
  phrasing_ops: 2
  slug: licensy-ai-credentials-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The customer API from licensy-ai — 1 operation(s) for customer.
  name: licensy-ai Customer API
  phrasing_intents:
  - id: process_message_api_v2_customer_message_post
    intent: Extract customer info and license data from a message
    question: How do I pull a customer's name, degree and state out of a free-form message?
  phrasing_ops: 1
  slug: licensy-ai-customer-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The dashboards API from licensy-ai — 3 operation(s) for dashboards.
  name: licensy-ai Dashboards API
  phrasing_intents:
  - id: get_my_dashboard_api_v1_dashboards_my_get
    intent: Get my dashboard
    question: How do I open my own dashboard?
  - id: terminate_task_api_v1_dashboards_tasks__task_id__delete
    intent: Cancel a queued task
    question: Can an admin cancel a task that is still in the queue?
  - id: get_dashboard_reports_api_v1_dashboards__dashboard_id__reports_get
    intent: List reports on a dashboard
    question: What reports are published on a dashboard?
  phrasing_ops: 3
  slug: licensy-ai-dashboards-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The data cleanup API from licensy-ai — 1 operation(s) for data cleanup.
  name: licensy-ai data cleanup API
  phrasing_intents:
  - id: remove_duplicate_licenses_api_v2_cleanup_licenses_duplicates_post
    intent: Remove duplicate licenses (disabled)
    question: Why is the duplicate license cleanup endpoint disabled?
  phrasing_ops: 1
  slug: licensy-ai-data-cleanup-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The data update API from licensy-ai — 3 operation(s) for data update.
  name: licensy-ai data update API
  phrasing_intents:
  - id: update_states_api_v2_update_states_post
    intent: Update states data in bulk
    question: How do I push updated states data for all states at once?
  - id: update_states_single_api_v2_update_states_single_post
    intent: Update states data for one state
    question: How do I update states data for a single state?
  - id: get_task_status_api_v2_update_task__task_id__get
    intent: Check a states update task
    question: Has my states update task finished?
  phrasing_ops: 3
  slug: licensy-ai-data-update-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The email-poll API from licensy-ai — 1 operation(s) for email-poll.
  name: licensy-ai Email Poll API
  phrasing_intents:
  - id: check_emails_api_v2_email_poll_check_post
    intent: Check for new emails and process PDFs
    question: How do I manually trigger an email poll to process new emails?
  phrasing_ops: 1
  slug: licensy-ai-email-poll-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The FastAPI API from licensy-ai — 1 operation(s) for fastapi.
  name: licensy-ai Fast API
  phrasing_intents:
  - id: index__get
    intent: Open the Licensor AI API
    question: What does the Licensor AI Fast API return at its root?
  phrasing_ops: 1
  slug: licensy-ai-fastapi-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The health API from licensy-ai — 3 operation(s) for health.
  name: licensy-ai Health API
  phrasing_intents:
  - id: healthz_healthz_get
    intent: Check whether the API is up
    question: Is the API up right now?
  - id: status_uptime_status_uptime_get
    intent: Get uptime percentage over a time window
    question: What has been the API's uptime over the last 30 days?
  - id: health_check_health_get
    intent: Check API and database connectivity
    question: Can I verify the API and its database are reachable?
  phrasing_ops: 3
  slug: licensy-ai-health-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The inbound-email API from licensy-ai — 1 operation(s) for inbound-email.
  name: licensy-ai Inbound Email API
  phrasing_intents:
  - id: receive_license_email_api_v2_inbound_sendgrid_licenses__token__post
    intent: Receive a license PDF from an inbound email
    question: How do I get a license PDF that came in as an inbound email?
  phrasing_ops: 1
  slug: licensy-ai-inbound-email-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The licenses API from licensy-ai — 1 operation(s) for licenses.
  name: licensy-ai Licenses API
  phrasing_intents:
  - id: get_licenses_api_v2_licenses__get
    intent: Look up a license by NPI or license number and state
    question: How do I find a doctor's license using their NPI?
  phrasing_ops: 1
  slug: licensy-ai-licenses-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The mcp API from licensy-ai — 3 operation(s) for mcp.
  name: licensy-ai MCP API
  phrasing_intents:
  - id: mcp_endpoint_api_v2_mcp_post
    intent: Send JSON-RPC requests to MCP
    question: How do I send a JSON-RPC request to the MCP server?
  - id: mcp_health_api_v2_mcp_health_get
    intent: Check the MCP server health
    question: Is the MCP server up and responding?
  - id: mcp_chat_api_v2_mcp_chat_post
    intent: Ask natural language questions to MCP
    question: How do I ask a natural language question to the MCP server?
  phrasing_ops: 3
  slug: licensy-ai-mcp-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The me API from licensy-ai — 17 operation(s) for me.
  name: licensy-ai Me API
  phrasing_intents:
  - id: my_mcp_usage_api_v2_me_mcp_usage_get
    intent: See my MCP usage
    question: How many MCP tokens have I used so far?
  - id: my_mcp_usage_csv_api_v2_me_mcp_usage_csv_get
    intent: Download my MCP call history as CSV
    question: Can I export my MCP call history as a CSV file?
  - id: my_webhook_subscriptions_api_v2_me_webhook_subscriptions_get
    intent: List my webhook subscriptions
    question: Which webhook subscriptions do I have set up?
  - id: patch_my_webhook_subscription_api_v2_me_webhook_subscriptions__subscription_id__patch
    intent: Change the NPIs or events on a webhook
    question: Can I change which NPIs a webhook watches?
  - id: cancel_my_webhook_subscription_api_v2_me_webhook_subscriptions__subscription_id__delete
    intent: Cancel one of my webhook subscriptions
    question: How do I stop a webhook from sending me license-change events?
  - id: my_webhook_deliveries_api_v2_me_webhook_subscriptions__subscription_id__deliveries_get
    intent: List recent deliveries to a webhook
    question: Did my webhook receive the license-change events I sent?
  - id: my_allowed_ips_api_v2_me_allowed_ips_get
    intent: Get my IP allowlist
    question: Which IP addresses are allowed to call my API key?
  - id: my_set_allowed_ips_api_v2_me_allowed_ips_put
    intent: Set my IP allowlist
    question: Can I restrict my API key to calls from specific IP ranges?
  phrasing_ops: 20
  slug: licensy-ai-me-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The notifications v2 API from licensy-ai — 9 operation(s) for notifications v2.
  name: licensy-ai notifications v2 API
  phrasing_intents:
  - id: send_license_status_api_v2_notifications_send_license_status_post
    intent: Send consolidated license status emails
    question: How do I email all users about licenses that are about to expire or have already expired?
  - id: send_license_report_api_api_v2_notifications_send_license_report_post
    intent: Send a comprehensive license report
    question: Can I send a detailed report of every license across all reports?
  - id: send_all_premium_reports_api_v2_notifications_send_all_premium_reports_post
    intent: Email license reports to all premium users
    question: How do I send license reports to every user on a premium plan?
  - id: check_sendgrid_config_api_v2_notifications_sendgrid_config_get
    intent: Check the email sending configuration
    question: Is the SendGrid API key configured correctly?
  - id: test_sendgrid_email_api_v2_notifications_test_sendgrid_post
    intent: Send a test email to verify email setup
    question: How do I test that email sending works before sending real notifications?
  - id: send_premium_expiration_notifications_api_v2_notifications_send_premium_expiration_notifications_post
    intent: Notify all users about license expirations
    question: How do I notify every user with reports about licenses that have expired or are expiring?
  - id: send_notification_api_v2_notifications_slack_notification_post
    intent: Send a Slack notification with reCAPTCHA
    question: How do I post a notification to Slack with reCAPTCHA verification?
  - id: send_license_report_api_api_v2_notifications__report_id__send_expired_license_report_post
    intent: Email a user's expired license report
    question: How do I send the report of licenses that have already expired to a user?
  phrasing_ops: 9
  slug: licensy-ai-notifications-v2-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The organizations API from licensy-ai — 5 operation(s) for organizations.
  name: licensy-ai Organizations API
  phrasing_intents:
  - id: get_org_physicians_api_v2_orgs__slug__physicians_get
    intent: List an organization's physicians
    question: Which physicians are rostered at an organization?
  - id: update_org_membership_api_v2_orgs__slug__members__user_id__patch
    intent: Add or remove a physician from an organization
    question: How do I add a physician to an organization roster?
  - id: invite_or_add_physician_to_org_api_v2_orgs__slug__invite_post
    intent: Invite or add a physician to an organization
    question: How do I invite a doctor to my organization roster by email?
  - id: list_organizations_api_v2_orgs__get
    intent: List all organizations
    question: Which organizations exist in the system?
  - id: get_my_organizations_api_v2_orgs_me_get
    intent: List my organization memberships
    question: Which organizations am I a member of?
  phrasing_ops: 5
  slug: licensy-ai-organizations-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The playground API from licensy-ai — 5 operation(s) for playground.
  name: licensy-ai Playground API
  phrasing_intents:
  - id: public_tools_catalog_api_v2_playground_tools_catalog_get
    intent: List the MCP tools catalog
    question: Which MCP tools are available for agent discovery and SDK code generation?
  - id: play_verify_license_api_v2_playground_verify_license_post
    intent: Verify a physician's license
    question: How do I check whether a doctor's license is valid in a state?
  - id: play_list_licenses_api_v2_playground_list_physician_licenses_post
    intent: List a physician's licenses
    question: What licenses does a doctor hold, including expired ones?
  - id: play_get_status_api_v2_playground_get_license_status_post
    intent: Check a license's status
    question: Is a physician's license currently active?
  - id: postman_collection_api_v2_playground_postman_collection_json_get
    intent: Download the Postman collection
    question: Can I import every public Licensy API endpoint into Postman in one go?
  phrasing_ops: 5
  slug: licensy-ai-playground-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The preferences API from licensy-ai — 1 operation(s) for preferences.
  name: licensy-ai Preferences API
  phrasing_intents:
  - id: get_preferences_api_v2_preferences__get
    intent: Get my license preferences
    question: What license preferences are saved for my account?
  - id: update_preferences_api_v2_preferences__patch
    intent: Update my license preferences
    question: How do I change my license alert settings?
  phrasing_ops: 2
  slug: licensy-ai-preferences-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The public API from licensy-ai — 4 operation(s) for public.
  name: licensy-ai Public API
  phrasing_intents:
  - id: public_badge_api_v2_public_badge__npi__get
    intent: Get an NPI's license status badge
    question: Is a doctor's license still active, and when was it last checked?
  - id: public_stats_api_v2_public_stats_get
    intent: Get public transparency stats
    question: How many licenses does Licensy track overall?
  - id: try_it_search_license_api_v2_public_try_it_search_license__post
    intent: Search a doctor's license by name
    question: Can I look up a doctor's license by name and state?
  - id: try_it_npi_search_license_api_v2_public_try_it_npi_search_license__post
    intent: Search a doctor's license by NPI
    question: Can I resolve an NPI to a provider name and then look up their license?
  phrasing_ops: 4
  slug: licensy-ai-public-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The reports API from licensy-ai — 7 operation(s) for reports.
  name: licensy-ai Reports API
  phrasing_intents:
  - id: get_reports_api_v1_reports__get
    intent: List all license reports
    question: Which license reports have I created?
  - id: create_report_api_v1_reports__post
    intent: Create a license report
    question: How do I create a new license report for a person?
  - id: get_report_api_v1_reports__report_id__get
    intent: Get a license report
    question: What license statistics does one report show?
  - id: update_report_api_v1_reports__report_id__put
    intent: Update a license report
    question: Can I change the name or Google Sheet link on an existing report?
  - id: delete_report_api_v1_reports__report_id__delete
    intent: Delete a license report
    question: How do I delete a license report and its data?
  - id: get_report_licenses_api_v1_reports__report_id__licenses_get
    intent: List licenses on a report
    question: Which licenses are on a report?
  - id: get_my_reports_api_v1_reports_my_get
    intent: List my license reports
    question: What reports belong to me?
  - id: get_license_status_api_v1_reports__report_id__status_get
    intent: Check license status of a report
    question: Is the license status for a report up to date?
  phrasing_ops: 10
  slug: licensy-ai-reports-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The reports v2 API from licensy-ai — 29 operation(s) for reports v2.
  name: licensy-ai reports v2 API
  phrasing_intents:
  - id: create_report_api_v2_reports__post
    intent: Create a license report with Google Sheet integration
    question: How do I create a license report that exports to a Google Sheet?
  - id: create_report_api_api_v2_reports_api_create_post
    intent: Create a report with API key authentication
    question: Can I create a license report using only an API key?
  - id: npi_lookup_api_v2_reports_npi_lookup_post
    intent: Look up a provider by NPI number
    question: How do I find a physician's name and credentials from their NPI number?
  - id: npi_search_licenses_api_v2_reports_npi_search_post
    intent: Search licenses for an NPI in one state
    question: How do I find a physician's licenses in a single state from their NPI?
  - id: npi_all_licenses_api_v2_reports_npi_all_licenses_post
    intent: List a physician's licenses across all states
    question: How do I see every license a physician holds across all states?
  - id: link_report_to_npi_api_v2_reports__report_id__link_npi_post
    intent: Anchor a report to an NPI
    question: How do I fix a report that conflated two physicians with the same name?
  - id: create_report_by_npi_api_v2_reports_npi_create_report_post
    intent: Create a report from an NPI number
    question: How do I create a license report from a physician's NPI?
  - id: bulk_create_reports_by_npi_api_v2_reports_npi_bulk_create_reports_post
    intent: Onboard a credentialing roster from NPIs
    question: How do I onboard an entire credentialing roster in one call?
  phrasing_ops: 32
  slug: licensy-ai-reports-v2-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The sheets API from licensy-ai — 4 operation(s) for sheets.
  name: licensy-ai Sheets API
  phrasing_intents:
  - id: create_sheet_api_v1_sheets_create_sheet_post
    intent: Create a Google Sheet for license records
    question: How do I create a new Google Sheet to hold license records?
  - id: get_sample_data_api_v1_sheets_sample_data_get
    intent: Get sample license records for testing
    question: Can I get sample license records to test my integration?
  - id: write_records_api_v1_sheets_write_to_sheet_post
    intent: Append license records to a sheet
    question: How do I add new license records to an existing sheet?
  - id: update_records_api_v1_sheets_update_sheet_post
    intent: Update existing license records in a sheet
    question: How do I edit license records that already exist in a sheet?
  phrasing_ops: 4
  slug: licensy-ai-sheets-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The states API from licensy-ai — 4 operation(s) for states.
  name: licensy-ai States API
  phrasing_intents:
  - id: get_available_states_api_v2_states_available_get
    intent: List states available for license search
    question: Which states can I run a driver's license search in?
  - id: check_update_status_api_v2_states_update_status__report_id__get
    intent: Check a license update's progress
    question: How far along is my license update report?
  - id: get_states_status_api_v2_states_status_get
    intent: Check license search status for all states
    question: Are all states' license searches working right now?
  - id: check_all_crawlers_api_v2_states_check_all_crawlers_get
    intent: Test health of all state license crawlers
    question: Are the state license crawlers up and running?
  phrasing_ops: 4
  slug: licensy-ai-states-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The stripe API from licensy-ai — 9 operation(s) for stripe.
  name: licensy-ai Stripe API
  phrasing_intents:
  - id: stripe_webhook_api_v1_stripe_webhook_post
    intent: Receive Stripe webhook events
    question: How does Stripe notify me of payment events?
  - id: create_checkout_session_api_v1_stripe_create_checkout_session_post
    intent: Create a Stripe Checkout session
    question: How do I start a Stripe Checkout session for a customer?
  - id: get_current_plan_api_v1_stripe_current_plan_get
    intent: Get the current Stripe plan
    question: Which Stripe plan is the user on?
  - id: setup_free_plan_api_v1_stripe_setup_free_plan_post
    intent: Set up a free plan
    question: How do I activate a free plan for a user?
  - id: get_current_plan_api_v2_stripe_current_plan_post
    intent: Get the current plan via the v2 endpoint
    question: Which plan does the v2 current-plan endpoint return?
  - id: update_trial_plan_api_v2_stripe_update_trial_plan_post
    intent: Update a trial plan
    question: How do I change a user's trial plan?
  - id: get_payment_method_api_v2_stripe_payment_method_get
    intent: Get the user's payment method
    question: What card is on file for the user?
  - id: create_setup_intent_api_v2_stripe_setup_intent_post
    intent: Create a SetupIntent for adding a card
    question: How do I collect a card for a customer?
  phrasing_ops: 9
  slug: licensy-ai-stripe-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The sync v2 API from licensy-ai — 1 operation(s) for sync v2.
  name: licensy-ai sync v2 API
  phrasing_intents:
  - id: sync_usage_limits_api_v2_sync_usage_limits_post
    intent: Sync usage limits end dates with subscriptions
    question: How do I align user usage limits with subscription end dates?
  phrasing_ops: 1
  slug: licensy-ai-sync-v2-api
- baseURL: https://api.licensy.ai
  baseurl_source: declared
  description: The tracking API from licensy-ai — 1 operation(s) for tracking.
  name: licensy-ai Tracking API
  phrasing_intents:
  - id: get_latest_update_time_endpoint_api_v2_tracking_latest_update_time_get
    intent: Get when a tracking task last ran
    question: When did the daily license update finish most recently?
  phrasing_ops: 1
  slug: licensy-ai-tracking-api
artifact_total: 40
common:
- group: other
  href: https://artifacts.apis.io/licensy-ai/capabilities/licensy-ai-capability-edges.yml
  title: licensy-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/licensy-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/licensy-ai/agentic-access/licensy-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/licensy-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/licensy-ai/plans/licensy-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/licensy-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/licensy-ai/rules/licensy-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/licensy-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/licensy-ai/json-ld/licensy-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/licensy-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/licensy-ai/vocabulary/licensy-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/licensy-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/licensy-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/licensy-ai/data-model/licensy-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/licensy-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/licensy-ai/authentication/licensy-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/licensy-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/licensy-ai/errors/licensy-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/licensy-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/licensy-ai/conformance/licensy-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/licensy-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/licensy-ai/llms/licensy-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/licensy-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/licensy-ai/hosts/licensy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/licensy-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/licensy-ai/packages/licensy-ai-packages.yml
  title: ''
  type: Packages
  url: packages/licensy-ai-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://api.licensy.ai/api/v2/playground/postman-collection.json
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@licensyai/sdk
- group: auth
  href: https://artifacts.apis.io/licensy-ai/security/licensy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/licensy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.licensy.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.licensy.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.licensy.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.licensy.ai/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.licensy.ai/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.licensy.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://www.licensy.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/licensyai
- group: operate
  title: ''
  type: Roadmap
  url: https://www.licensy.ai/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://www.licensy.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.licensy.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.licensy.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.licensy.ai/privacy
coverage:
  checked: '2026-10-31'
  detail: OpenAPI spec at https://api.licensy.ai/openapi.json is generic FastAPI template without provider identifiers, so ownership cannot be verified.
  evidence:
  - status: 200
    url: https://api.licensy.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: Licensy AI provides nationwide physician and physician assistant licensing data, standardized from official public sources and delivered through API, MCP, and enterprise integrations, enabling healthcare software to verify provider credentials, monitor networks, and support AI-driven workflows across all 50 states and DC.
finops:
- has_sources: true
  method: derived
  name: licensy-ai Finops
  primary_unit: ''
  service_category: ''
  slug: licensy-ai-finops
  template: true
image: https://www.licensy.ai/logo.png
jsonld:
- class_count: 120
  name: Licensy Ai Context
  property_count: 374
  slug: licensy-ai-context
layout: provider
modified: '2026-10-30'
name: licensy-ai
nav: Providers
network: true
overview: 'licensy-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Admin API, Admin License Submissions API, Admin Npi API, and 29 more. Tagged areas include Company, Healthcare, Licensing, Data, and Artificial Intelligence.


  The licensy-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  licensy-ai''s developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, support, engineering blog, and 23 more developer resources.'
plans:
- name: licensy-ai Plans Pricing
  plan_count: 5
  slug: licensy-ai-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: licensy-ai API Rules
  rule_count: 11
  severity_counts:
    error: 5
    hint: 0
    info: 3
    warn: 3
  slug: licensy-ai-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 12.1
      score: 8.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 36.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.21
  coverage:
    artifact_dirs: 33
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 57.0
    developer_ergonomics: 23.8
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 31
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/licensy-ai/licensy-ai-2026-11-03T134848.png
security:
- kind: authentication
  name: licensy-ai Authentication
  slug: licensy-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: licensy-ai Domain Security
  slug: licensy-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: licensy-ai-authentication-skill
  slug: licensy-ai-authentication-skill
  url: https://artifacts.apis.io/licensy-ai/skills/licensy-ai-authentication-skill.md
slug: licensy-ai
tags:
- Company
- Healthcare
- Licensing
- Data
- Artificial Intelligence
website: https://www.licensy.ai/
---
