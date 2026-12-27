---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 135
  human_in_the_loop: 4
  name: Arcee AI Agentic Access
  operation_count: 253
  slug: arcee-ai-agentic-access
  summary_line: 253 operations · 135 acting · 4 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Access Profiles API from Arcee AI — 3 operation(s) for access profiles.
  name: Arcee AI Access Profiles API
  phrasing_intents:
  - id: get_all_access_profiles_app_v1_access_profiles_get
    intent: List access profiles
    question: Which access profiles are defined for my account?
  - id: create_access_profile_app_v1_access_profiles_post
    intent: Create an access profile
    question: How do I create a new access profile for my models?
  - id: get_access_profile_app_v1_access_profiles__profile_id__get
    intent: Get an access profile
    question: What models are in a particular access profile?
  - id: update_access_profile_app_v1_access_profiles__profile_id__patch
    intent: Update an access profile
    question: Can I rename an existing access profile?
  - id: delete_access_profile_app_v1_access_profiles__profile_id__delete
    intent: Delete an access profile
    question: How do I delete an access profile?
  - id: add_model_to_access_profile_app_v1_access_profiles__profile_id__models__model_id__post
    intent: Add a model to an access profile
    question: How do I let an access profile use a new model?
  - id: remove_model_from_access_profile_app_v1_access_profiles__profile_id__models__model_id__delete
    intent: Remove a model from an access profile
    question: How do I stop an access profile from using a model?
  phrasing_ops: 7
  slug: arcee-ai-access-profiles-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Analytics API from Arcee AI — 29 operation(s) for analytics.
  name: Arcee AI Analytics API
  phrasing_intents:
  - id: get_openrouter_vendor_spend_app_v1_arcee_admin_analytics_platform_openrouter_vendor_spend_get
    intent: Break down OpenRouter vendor spend by provider
    question: How much did each OpenRouter serving provider cost me?
  - id: get_platform_overview_app_v1_arcee_admin_analytics_platform_overview_get
    intent: Get the platform usage overview
    question: What are the platform's summary metrics and top users?
  - id: get_usage_timeline_app_v1_arcee_admin_analytics_platform_usage_timeline_get
    intent: Get combined app and API usage over time
    question: How has combined app and API usage trended over time?
  - id: get_app_timeline_app_v1_arcee_admin_analytics_platform_app_timeline_get
    intent: Get app-specific usage over time
    question: How has my app's usage trended over time?
  - id: get_api_timeline_app_v1_arcee_admin_analytics_platform_api_timeline_get
    intent: Get API-specific usage over time
    question: How has my API's usage trended over time?
  - id: get_revenue_timeline_app_v1_arcee_admin_analytics_platform_revenue_timeline_get
    intent: Get the platform's revenue timeline
    question: How much revenue has the platform made by date?
  - id: get_revenue_summary_app_v1_arcee_admin_analytics_platform_revenue_summary_get
    intent: Get aggregated revenue summary statistics
    question: What are the aggregated revenue summary statistics?
  - id: get_top_users_app_v1_arcee_admin_analytics_platform_top_users_get
    intent: Get the top app users by usage
    question: Who are my top app users by usage?
  phrasing_ops: 30
  slug: arcee-ai-analytics-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Arcee-Admin API from Arcee AI — 12 operation(s) for arcee-admin.
  name: Arcee AI Arcee-Admin API
  phrasing_intents:
  - id: get_waitlist_status_app_v1_waitlist_status_get
    intent: Check the waitlist status
    question: Is the waitlist currently open or closed?
  - id: set_waitlist_status_app_v1_waitlist_status__status__post
    intent: Set the waitlist status
    question: How do I close the waitlist?
  - id: join_waitlist_app_v1_join_waitlist_post
    intent: Add an email to the waitlist
    question: How do I add a new email to the waitlist?
  - id: get_waitlist_entries_app_v1_waitlist_get
    intent: List waitlist entries
    question: Who is on the waitlist?
  - id: update_waitlist_entry_status_app_v1_waitlist_patch
    intent: Update a waitlist entry's status
    question: How do I move a waitlist entry to a new status?
  - id: get_responses_connections_app_v1_responses_connections_get
    intent: List Live Responses WebSocket connections
    question: How many Live Responses WebSocket connections are open?
  - id: get_app_settings_app_v1_app_settings_get
    intent: Get the app settings
    question: What are the current app settings?
  - id: toggle_app_setting_app_v1_app_settings_post
    intent: Toggle an app setting
    question: How do I flip a boolean app setting on or off?
  phrasing_ops: 28
  slug: arcee-ai-arcee-admin-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Auth API from Arcee AI — 21 operation(s) for auth.
  name: Arcee AI Auth API
  phrasing_intents:
  - id: signup_app_v1_signup_post
    intent: Sign up a new user
    question: How do I sign up a new user with an email and password?
  - id: login_app_v1_login_post
    intent: Log in a user
    question: How do I log a user into the app with their email and password?
  - id: refresh_token_app_v1_refresh_post
    intent: Refresh an expired access token
    question: How do I get a new access token when the old one expired?
  - id: logout_app_v1_logout_post
    intent: Log out the current user
    question: How do I log out the signed-in user and clear their cookies?
  - id: verify_email_app_v1_verify_email__token__get
    intent: Verify a user's email address
    question: How do I confirm a user's email address with the verification token?
  - id: request_email_change_app_v1_request_email_change_post
    intent: Request an email change
    question: How do I ask to change a user's email address?
  - id: verify_email_change_app_v1_verify_email_change__token__get
    intent: Confirm an email change
    question: How do I confirm a user's new email address after they request it?
  - id: resend_verification_app_v1_resend_verification_post
    intent: Resend a user's email verification email
    question: How do I send a user a new verification email if they lost the first one?
  phrasing_ops: 26
  slug: arcee-ai-auth-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Automated Reports API from Arcee AI — 7 operation(s) for automated reports.
  name: Arcee AI Automated Reports API
  phrasing_intents:
  - id: get_config_app_v1_arcee_admin_automated_reports_config_get
    intent: Get the automated reports config
    question: Is automated reporting turned on for my org?
  - id: update_config_app_v1_arcee_admin_automated_reports_config_put
    intent: Turn automated reporting on or off
    question: How do I disable automated reports for my org?
  - id: list_schedules_app_v1_arcee_admin_automated_reports_schedules_get
    intent: List automated report schedules
    question: Which automated report schedules are set up?
  - id: create_schedule_app_v1_arcee_admin_automated_reports_schedules_post
    intent: Schedule an automated report
    question: How do I schedule a weekly automated report?
  - id: update_schedule_app_v1_arcee_admin_automated_reports_schedules__schedule_id__put
    intent: Update an automated report schedule
    question: How do I change the cron schedule of an existing automated report?
  - id: delete_schedule_app_v1_arcee_admin_automated_reports_schedules__schedule_id__delete
    intent: Delete an automated report schedule
    question: How do I stop an automated report from running by deleting its schedule?
  - id: list_runs_app_v1_arcee_admin_automated_reports_runs_get
    intent: List automated report runs
    question: Which automated report runs have happened?
  - id: get_run_app_v1_arcee_admin_automated_reports_runs__run_id__get
    intent: Get an automated report run
    question: Did a specific automated report run succeed?
  phrasing_ops: 10
  slug: arcee-ai-automated-reports-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Billing API from Arcee AI — 4 operation(s) for billing.
  name: Arcee AI Billing API
  phrasing_intents:
  - id: get_customer_billing_data_app_v1_billing_get
    intent: Get my billing profile
    question: How do I see the payment methods on my billing profile?
  - id: list_billing_invoices_app_v1_billing_invoices_get
    intent: List my billing invoices
    question: What invoices have been finalized for my organization?
  - id: grant_nac_launch_promotion_app_v1_billing_promotions_nac_launch_post
    intent: Grant the Nac Launch promotion
    question: How do I give a customer the Nac Launch promotion?
  - id: get_billing_link_app_v1_billing_link_get
    intent: Get the billing portal link
    question: Where can a customer access their billing portal?
  - id: top_up_wallet_app_v1_billing_topup_post
    intent: Top up the billing wallet
    question: How do I add money to my billing wallet?
  - id: update_topup_app_v1_billing_auto_topup_put
    intent: Manage auto top-up settings
    question: Can I turn on automatic top-up of my wallet?
  - id: list_payment_methods_app_v1_billing_payment_methods_get
    intent: List payment methods
    question: Which payment methods are on file for my organization?
  - id: create_setup_intent_app_v1_billing_payment_methods_setup_post
    intent: Create a payment method setup intent
    question: How do I add a new card to my organization's account?
  phrasing_ops: 13
  slug: arcee-ai-billing-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Chat API from Arcee AI — 12 operation(s) for chat.
  name: Arcee AI Chat API
  phrasing_intents:
  - id: create_chat_app_v1_chat_post
    intent: Start a new chat session
    question: How do I start a new chat session?
  - id: get_chat_app_v1_chat__id__get
    intent: Get a chat session
    question: What title and messages are in a chat session?
  - id: update_chat_app_v1_chat__id__put
    intent: Rename or update a chat session
    question: Can I rename a chat session?
  - id: delete_chat_app_v1_chat__id__delete
    intent: Delete a chat session
    question: How do I delete a chat session?
  - id: get_user_chats_app_v1_chats_get
    intent: List my chat sessions
    question: Which chat sessions do I have?
  - id: get_chat_history_app_v1_chat__session_id__history_get
    intent: Get a chat's conversation history
    question: What did we say in a chat session?
  - id: get_session_messages_app_v1_chat__session_id__messages_get
    intent: Get the messages in a chat
    question: What messages are in a chat session?
  - id: update_message_meta_app_v1_chat__session_id__message__message_id__meta_patch
    intent: Update a message's metadata
    question: Can I add metadata to a message in a chat?
  phrasing_ops: 18
  slug: arcee-ai-chat-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Completions API from Arcee AI — 7 operation(s) for completions.
  name: Arcee AI Completions API
  phrasing_intents:
  - id: stream_message_completion_app_v1_completions__session_id__stream_post
    intent: Stream a completion for a chat session
    question: How do I send a message and get a streaming response in a chat session?
  - id: create_chat_with_first_message_app_v1_completions_create_chat_post
    intent: Start a chat and stream its first response
    question: Can I create a new chat and get its first message streamed in one request?
  - id: regenerate_last_response_app_v1_completions__session_id__regenerate_post
    intent: Regenerate the last assistant response
    question: How do I get the assistant to re-generate its last response in a chat session?
  - id: stop_message_stream_app_v1_completions_messages__message_id__stop_post
    intent: Stop an in-progress assistant message stream
    question: How do I stop a streaming assistant message that's still in progress?
  - id: generate_chat_title_app_v1_completions_generate_title_post
    intent: Generate a title for a chat session
    question: Can I generate a title for a chat from its initial message?
  - id: create_chat_completion_api_v1_chat_completions_post
    intent: Send a chat completion request to the LiteLLM service
    question: How do I send a chat completion request through the LiteLLM-backed external service?
  - id: create_chat_completion_v1_chat_completions_post
    intent: Send a chat completion request to the LiteLLM service
    question: How do I send a chat completion request through the LiteLLM-backed external service?
  phrasing_ops: 7
  slug: arcee-ai-completions-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Demo Mode API from Arcee AI — 5 operation(s) for demo mode.
  name: Arcee AI Demo Mode API
  phrasing_intents:
  - id: demo_create_chat_app_v1_demo_chat_create_post
    intent: Start a demo chat session
    question: How do I start a new demo chat session and get the first response streamed?
  - id: demo_stream_message_app_v1_demo_chat__session_id__stream_post
    intent: Send a message to a demo chat
    question: How do I send a follow-up message to an existing demo chat session?
  - id: demo_stop_stream_app_v1_demo_chat_messages__message_id__stop_post
    intent: Stop a demo chat stream
    question: How do I stop a demo chat stream that is still generating?
  - id: demo_get_session_app_v1_demo_chat_session_get
    intent: Get the current demo chat session
    question: What messages are in my current demo chat session?
  - id: demo_get_chat_models_app_v1_demo_chat_models_get
    intent: List demo chat models
    question: Which models can I use in demo mode?
  phrasing_ops: 5
  slug: arcee-ai-demo-mode-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Dev Mode API from Arcee AI — 4 operation(s) for dev mode.
  name: Arcee AI Dev Mode API
  phrasing_intents:
  - id: dev_chat_completion_app_v1_dev_mode_chat_completions_post
    intent: Chat with the dev model without an API key
    question: How do I send a chat message to the dev model without an API key?
  - id: dev_list_sessions_app_v1_dev_mode_sessions_get
    intent: List my dev sessions
    question: Which development sessions have I started?
  - id: dev_get_session_app_v1_dev_mode_sessions__session_id__get
    intent: Get a dev session with its messages
    question: What messages were in a dev session?
  - id: dev_update_session_title_app_v1_dev_mode_sessions__session_id__patch
    intent: Rename a dev session
    question: Can I rename a development session?
  - id: dev_delete_session_app_v1_dev_mode_sessions__session_id__delete
    intent: Delete a dev session and its messages
    question: How do I clear a dev session I no longer need?
  - id: dev_list_messages_app_v1_dev_mode_sessions__session_id__messages_get
    intent: List messages in a dev session
    question: What messages are in a dev session?
  phrasing_ops: 6
  slug: arcee-ai-dev-mode-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Device Auth API from Arcee AI — 5 operation(s) for device auth.
  name: Arcee AI Device Auth API
  phrasing_intents:
  - id: create_device_code_app_v1_device_code_post
    intent: Start a device authorization
    question: How do I start a device authorization flow for a new device?
  - id: poll_device_token_app_v1_device_token_post
    intent: Poll for a device authorization result
    question: Has the user approved my device authorization yet?
  - id: refresh_device_token_app_v1_device_refresh_post
    intent: Refresh a device access token
    question: How do I get a new short-lived access token from a refresh token?
  - id: device_info_app_v1_device_info_get
    intent: Check a device authorization status
    question: Has the user entered their user code yet?
  - id: approve_device_app_v1_device_approve_post
    intent: Approve a device authorization
    question: How do I approve a device authorization for a workspace?
  - id: deny_device_app_v1_device_deny_post
    intent: Deny a device authorization
    question: How do I reject a device authorization so the polling client gives up?
  - id: list_connected_apps_app_v1_device_grants_get
    intent: List device-auth grants
    question: Which apps have been granted device access?
  - id: revoke_connected_app_app_v1_device_grants__grant_id__revoke_post
    intent: Revoke a device-auth grant
    question: How do I revoke a device-auth grant so the token stops working?
  phrasing_ops: 8
  slug: arcee-ai-device-auth-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Feedback API from Arcee AI — 3 operation(s) for feedback.
  name: Arcee AI Feedback API
  phrasing_intents:
  - id: submit_feedback_app_v1_feedback_submit_post
    intent: Submit a bug report or feedback
    question: How do I report a bug or send feedback about the application?
  - id: submit_feature_request_app_v1_feature_request_submit_post
    intent: Submit a feature request
    question: How do I suggest a new feature for the application?
  - id: submit_contact_support_app_v1_contact_support_submit_post
    intent: Contact customer support
    question: How do I contact Arcee support for help?
  phrasing_ops: 3
  slug: arcee-ai-feedback-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Health API from Arcee AI — 1 operation(s) for health.
  name: Arcee AI Health API
  phrasing_intents:
  - id: health_api_health_get
    intent: Check the service health
    question: Is the Arcee AI service up and responding?
  phrasing_ops: 1
  slug: arcee-ai-health-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Keys API from Arcee AI — 7 operation(s) for keys.
  name: Arcee AI Keys API
  phrasing_intents:
  - id: create_api_key_app_v1_keys_post
    intent: Create an API key
    question: How do I generate a new API key for my organization?
  - id: get_api_keys_app_v1_keys_get
    intent: List my organization's API keys
    question: Which API keys does my organization have?
  - id: get_keys_settings_app_v1_keys_settings_get
    intent: Get API key settings
    question: What is the maximum number of API keys allowed per organization?
  - id: get_api_key_app_v1_keys__key_id__get
    intent: Get one API key
    question: What are the settings of a specific API key?
  - id: update_api_key_app_v1_keys__key_id__put
    intent: Update an API key
    question: How do I change the name or expiry of an existing API key?
  - id: delete_api_key_app_v1_keys__key_id__delete
    intent: Delete an API key
    question: How do I permanently delete an API key?
  - id: get_assigned_keys_app_v1_assigned_keys_get
    intent: List keys assigned to me
    question: Which API keys have been assigned to my user?
  - id: deactivate_api_key_app_v1_keys__key_id__deactivate_post
    intent: Deactivate an API key
    question: How do I disable an API key without deleting it?
  phrasing_ops: 13
  slug: arcee-ai-keys-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Metrics API from Arcee AI — 1 operation(s) for metrics.
  name: Arcee AI Metrics API
  phrasing_intents:
  - id: metrics_metrics_get
    intent: Get Prometheus metrics
    question: Where can I scrape Prometheus metrics from?
  phrasing_ops: 1
  slug: arcee-ai-metrics-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Models API from Arcee AI — 2 operation(s) for models.
  name: Arcee AI Models API
  phrasing_intents:
  - id: get_models_api_v1_models_get
    intent: List models via the v1 API path
    question: Which models does my OpenRouter profile have access to through the /api/v1 models path?
  - id: get_models_v1_models_get
    intent: List models via the v1 root path
    question: What models are available on the v1 root models path?
  phrasing_ops: 2
  slug: arcee-ai-models-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Organizations API from Arcee AI — 20 operation(s) for organizations.
  name: Arcee AI Organizations API
  phrasing_intents:
  - id: get_user_organizations_app_v1_orgs_get
    intent: List organizations I belong to
    question: Which organizations is the current user a member of?
  - id: update_organization_app_v1_orgs_put
    intent: Update my active organization
    question: Can I rename or change the logo of my active organization?
  - id: create_organization_app_v1_orgs_post
    intent: Create a new organization
    question: How do I create a new organization with its own workspace?
  - id: get_organizations_with_profiles_app_v1_orgs_profiles_get
    intent: List organizations with rate limit profiles
    question: Which organizations have rate limit and access profiles set?
  - id: get_organization_users_app_v1_orgs__org_id__users_get
    intent: List users in an organization
    question: Who are the members of a specific organization?
  - id: change_users_organization_app_v1_orgs__org_id__users_post
    intent: Move users to another organization
    question: Can I move several users to a different organization?
  - id: get_related_users_app_v1_related_users_get
    intent: List users in my organization's organizations
    question: Which users belong to organizations where I am an owner?
  - id: get_organization_by_id_app_v1_orgs__org_id__get
    intent: Get an organization by ID
    question: What are the details of a specific organization?
  phrasing_ops: 34
  slug: arcee-ai-organizations-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Partners API from Arcee AI — 2 operation(s) for partners.
  name: Arcee AI Partners API
  phrasing_intents:
  - id: get_partners_app_v1_partners_get
    intent: List partners
    question: Which partners are in the partner network?
  - id: get_partner_detail_app_v1_partners__partner_id__get
    intent: Get a partner's details
    question: What details are available for one partner?
  phrasing_ops: 2
  slug: arcee-ai-partners-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The RAG API from Arcee AI — 9 operation(s) for rag.
  name: Arcee AI RAG API
  phrasing_intents:
  - id: rag_app_v1_rag_post
    intent: Ask a question using RAG
    question: How do I ask a question and get a retrieval-augmented generation answer?
  - id: get_data_group_app_v1_data_groups_get
    intent: List data groups
    question: Which data groups exist in my account?
  - id: create_data_group_app_v1_data_groups_post
    intent: Create a data group
    question: How do I create a new data group for RAG?
  - id: delete_data_group_app_v1_data_groups__group_id__delete
    intent: Delete a data group
    question: How do I delete a data group?
  - id: get_data_group_users_app_v1_data_groups__data_group_id__users_get
    intent: List users in a data group
    question: Who has access to a given data group?
  - id: add_users_to_data_group_app_v1_data_groups_add_users_post
    intent: Add users to a data group
    question: How do I give users access to a data group?
  - id: remove_user_from_data_group_app_v1_data_groups__data_group_id__users__user_org_profile_id__delete
    intent: Remove a user from a data group
    question: How do I revoke a user's access to a data group?
  - id: upload_files_app_v1_files__data_group_id__post
    intent: Upload files to a data group
    question: How do I add documents to a data group for RAG?
  phrasing_ops: 11
  slug: arcee-ai-rag-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Rate Limit Profiles API from Arcee AI — 2 operation(s) for rate limit profiles.
  name: Arcee AI Rate Limit Profiles API
  phrasing_intents:
  - id: get_all_rate_limit_profiles_app_v1_rate_limit_profiles_get
    intent: List rate limit profiles
    question: Which rate limit profiles are defined for my account?
  - id: create_rate_limit_profile_app_v1_rate_limit_profiles_post
    intent: Create a rate limit profile
    question: How do I cap requests per minute for a new profile?
  - id: get_rate_limit_profile_app_v1_rate_limit_profiles__profile_id__get
    intent: Get a rate limit profile
    question: What limits does one rate limit profile enforce?
  - id: update_rate_limit_profile_app_v1_rate_limit_profiles__profile_id__patch
    intent: Update a rate limit profile
    question: Can I raise the requests per minute on an existing profile?
  - id: delete_rate_limit_profile_app_v1_rate_limit_profiles__profile_id__delete
    intent: Delete a rate limit profile
    question: How do I remove a rate limit profile I no longer use?
  phrasing_ops: 5
  slug: arcee-ai-rate-limit-profiles-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Registry API from Arcee AI — 6 operation(s) for registry.
  name: Arcee AI Registry API
  phrasing_intents:
  - id: list_tokenizer_artifacts_app_v1_tokenizer_artifacts_get
    intent: List tokenizer artifacts
    question: Which Hugging Face tokenizers have been mirrored into the registry?
  - id: create_tokenizer_artifact_app_v1_tokenizer_artifacts_post
    intent: Mirror and validate a Hugging Face tokenizer
    question: How do I mirror a Hugging Face tokenizer before enabling a model?
  - id: list_model_tokenizer_assignments_app_v1_model_tokenizer_assignments_get
    intent: List model-to-tokenizer assignments
    question: Which models use which tokenizers?
  - id: assign_model_tokenizer_app_v1_model_tokenizer_assignments_put
    intent: Assign a tokenizer to a model
    question: How do I assign a tokenizer artifact to a base model?
  - id: discover_models_from_providers_app_v1_models_discover_post
    intent: Discover active provider models
    question: What models are active on the provider inventories?
  - id: sync_model_pricing_all_app_v1_models_sync_pricing_post
    intent: Sync all model pricing to the billing provider
    question: How do I push every model's pricing to the billing provider?
  - id: sync_provider_model_fields_app_v1_models_sync_provider_fields_post
    intent: Refresh provider model fields for deployments
    question: How do I refresh normalized model fields for existing deployments?
  - id: get_all_models_app_v1_models_get
    intent: List all Arcee AI models
    question: What models are in the Arcee AI registry?
  phrasing_ops: 14
  slug: arcee-ai-registry-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The S3 API from Arcee AI — 8 operation(s) for s3.
  name: Arcee AI S3 API
  phrasing_intents:
  - id: reserve_chat_file_id_app_v1_chat_files_reserve_id_post
    intent: Reserve a chat session ID for file upload
    question: How do I get a chat session ID before uploading files to avoid race conditions?
  - id: upload_chat_files_app_v1_chat_files__chat_id__post
    intent: Upload files to a chat session
    question: How do I upload files to a chat session?
  - id: get_chat_files_app_v1_chat_files__chat_id__get
    intent: List files in a chat session
    question: Which files have been uploaded to a particular chat session?
  - id: parse_file_content_app_v1_parse_file_content_get
    intent: Parse content from an S3 file URL
    question: Can I read the content of a file stored in S3 by its URL?
  - id: upload_avatar_app_v1_s3_avatar_upload_post
    intent: Upload a user avatar
    question: How do I set or change my user profile avatar?
  - id: delete_avatar_app_v1_s3_avatar_delete
    intent: Delete a user avatar
    question: How do I remove my profile picture?
  - id: upload_org_logo_app_v1_s3_organization__org_id__logo_upload_post
    intent: Upload an organization logo
    question: How do I upload an organization logo?
  - id: upload_model_logo_app_v1_s3_model__base_model_name__logo_upload_post
    intent: Upload a model logo
    question: How do I upload a logo for a base model?
  phrasing_ops: 10
  slug: arcee-ai-s3-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Search API from Arcee AI — 1 operation(s) for search.
  name: Arcee AI Search API
  phrasing_intents:
  - id: perform_exa_ai_search_app_v1_search_exa_ai_post
    intent: Search the web with Exa and summarize results
    question: Can I search the web with Exa and get an AI summary of the results?
  phrasing_ops: 1
  slug: arcee-ai-search-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The System Prompts API from Arcee AI — 3 operation(s) for system prompts.
  name: Arcee AI System Prompts API
  phrasing_intents:
  - id: create_system_prompt_app_v1_system_prompts_post
    intent: Create a system prompt
    question: How do I save a reusable system prompt?
  - id: get_system_prompts_app_v1_system_prompts_get
    intent: List my system prompts
    question: Which system prompts have I saved?
  - id: get_system_prompt_app_v1_system_prompts__prompt_id__get
    intent: Get a system prompt
    question: What content does one of my system prompts hold?
  - id: update_system_prompt_app_v1_system_prompts__prompt_id__put
    intent: Update a system prompt
    question: Can I change the content of an existing system prompt?
  - id: delete_system_prompt_app_v1_system_prompts__prompt_id__delete
    intent: Delete a system prompt
    question: How do I delete a system prompt I no longer use?
  - id: search_system_prompts_app_v1_system_prompts_search_get
    intent: Search system prompts
    question: Can I find system prompts by keyword in their content?
  - id: get_default_system_prompt_app_v1_system_prompts_default_get
    intent: Get the default system prompt
    question: What default system prompt does the playground use?
  phrasing_ops: 7
  slug: arcee-ai-system-prompts-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Transaction API from Arcee AI — 6 operation(s) for transaction.
  name: Arcee AI Transaction API
  phrasing_intents:
  - id: get_chat_transactions_app_v1_chat_transactions_get
    intent: List chat transactions with user details
    question: Which chat transactions has my organization made, with the user who sent each?
  - id: export_chat_transactions_app_v1_chat_transactions_export_get
    intent: Export chat transactions
    question: How do I download all chat transactions for my organization?
  - id: get_usage_stats_app_v1_usage_stats_get
    intent: List daily usage statistics
    question: How many tokens and credits did my organization use each day?
  - id: get_usage_summary_app_v1_usage_stats_summary_get
    intent: Summarize usage statistics
    question: What is my organization's total token and credit usage for a period?
  - id: export_usage_stats_app_v1_usage_stats_export_get
    intent: Export daily usage statistics
    question: How do I download daily usage stats as a file?
  - id: get_api_calls_volume_app_v1_api_calls_volume_get
    intent: List API call volume for the organization
    question: How many API calls has my organization made, and who made them?
  - id: get_api_calls_volume_stats_app_v1_api_calls_volume_stats_get
    intent: Summarize API call volume
    question: What is my organization's total API call volume, credits and tokens for a period?
  - id: query_api_calls_volume_app_v1_api_calls_volume_query_post
    intent: Query API call volume with filters
    question: How do I filter API call volume by request ID or include request bodies?
  phrasing_ops: 10
  slug: arcee-ai-transaction-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Usage API from Arcee AI — 6 operation(s) for usage.
  name: Arcee AI Usage API
  phrasing_intents:
  - id: get_usage_stats_api_v1_usage_stats_get
    intent: Get daily usage stats (v1 API)
    question: How many tokens and requests did my organization use each day last month?
  - id: get_usage_summary_api_v1_usage_summary_get
    intent: Get a usage summary (v1 API)
    question: What are my total tokens and requests for the v1 API?
  - id: get_user_credits_api_v1_usage_credits_get
    intent: Get my credit balance (v1 API)
    question: How many credits do I have left on the v1 API?
  - id: get_usage_stats_v1_usage_stats_get
    intent: Get daily usage stats (v1 path)
    question: Can I see daily token usage for the v1 path?
  - id: get_usage_summary_v1_usage_summary_get
    intent: Get a usage summary (v1 path)
    question: What does the v1 path usage summary show?
  - id: get_user_credits_v1_usage_credits_get
    intent: Get my credit balance (v1 path)
    question: How many credits remain on the v1 path?
  phrasing_ops: 6
  slug: arcee-ai-usage-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The User API from Arcee AI — 12 operation(s) for user.
  name: Arcee AI User API
  phrasing_intents:
  - id: update_user_password_app_v1_users__user_id__put
    intent: Change a user's password
    question: How do I change a user's password through the API?
  - id: get_all_users_app_v1_users_get
    intent: List all users
    question: How do I get every user in the system?
  - id: get_users_app_roles_entries_app_v1_users_app_roles_get
    intent: List users with their app roles
    question: How do I see which users have which app roles?
  - id: get_admin_user_details_app_v1_users__user_id__admin_details_get
    intent: Get a user's admin details
    question: How do I see the admin details of a user?
  - id: update_user_app_role_app_v1_users_app_role_put
    intent: Update a user's app role
    question: How do I change a user's app role?
  - id: update_user_role_app_v1_users_role_post
    intent: Update a user's role
    question: How do I change a user's role as an admin?
  - id: update_user_profile_app_v1_users_profile_put
    intent: Update my own user profile
    question: How do I update my own profile information?
  - id: get_current_user_info_app_v1_me_get
    intent: Get my own user information
    question: How do I see my own user profile?
  phrasing_ops: 14
  slug: arcee-ai-user-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Webhooks API from Arcee AI — 1 operation(s) for webhooks.
  name: Arcee AI Webhooks API
  phrasing_intents:
  - id: metronome_webhook_webhooks_metronome_post
    intent: Send a webhook to Metronome
    question: How do I send a webhook payload to Metronome?
  - id: signup_campaign_webhook_webhooks_signup_campaigns__slug__post
    intent: Send a webhook to a signup campaign
    question: How do I send a webhook to a specific signup campaign?
  - id: clerk_webhook_webhooks_clerk_post
    intent: Send a webhook to Clerk
    question: How do I send a webhook to Clerk?
  - id: stripe_webhook_webhooks_stripe_post
    intent: Send a webhook to Stripe
    question: How do I send a webhook to Stripe?
  phrasing_ops: 4
  slug: arcee-ai-webhooks-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The AWS Marketplace API from Arcee AI — 3 operation(s) for aws marketplace.
  name: Arcee AI AWS Marketplace API
  phrasing_intents:
  - id: link_aws_marketplace_subscription_app_v1_aws_marketplace_link_post
    intent: Link an AWS Marketplace subscription
    question: How do I link my AWS Marketplace subscription to Arcee?
  - id: preview_aws_marketplace_subscription_link_app_v1_aws_marketplace_link_preview_post
    intent: Preview an AWS Marketplace subscription link
    question: What will my AWS Marketplace subscription link look like before I create it?
  - id: get_aws_marketplace_status_app_v1_aws_marketplace_status_get
    intent: Check AWS Marketplace subscription status
    question: Is my AWS Marketplace subscription active?
  phrasing_ops: 3
  slug: arcee-ai-aws-marketplace-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Decisions API from Arcee AI — 2 operation(s) for decisions.
  name: Arcee AI Decisions API
  phrasing_intents:
  - id: create_decisions_api_alpha_decisions_post
    intent: Submit a structured Decisions request
    question: How do I send a structured Decisions request to OpenRouter?
  - id: create_decisions_alpha_decisions_post
    intent: Submit a Decisions request to the /alpha path
    question: Can I send a Decisions request to the /alpha/decisions endpoint?
  phrasing_ops: 2
  slug: arcee-ai-decisions-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Responses API from Arcee AI — 4 operation(s) for responses.
  name: Arcee AI Responses API
  phrasing_intents:
  - id: create_response_api_v1_responses_post
    intent: Generate a chat response over the v1 API
    question: How do I get a model to answer a prompt through the v1 API?
  - id: compact_response_api_v1_responses_compact_post
    intent: Summarize a prompt with the v1 API
    question: Can I get a short summary of a long prompt through the v1 API?
  - id: create_response_v1_responses_post
    intent: Generate a chat response over the v1 endpoint
    question: How do I send a prompt to a model through the v1 endpoint?
  - id: compact_response_v1_responses_compact_post
    intent: Summarize a prompt with the v1 endpoint
    question: Can I get a short summary of a long prompt through the v1 endpoint?
  phrasing_ops: 4
  slug: arcee-ai-responses-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Signup Campaigns API from Arcee AI — 4 operation(s) for signup campaigns.
  name: Arcee AI Signup Campaigns API
  phrasing_intents:
  - id: get_signup_campaign_font_app_v1_signup_campaigns__font_get
    intent: Serve a signup campaign font
    question: How do I load the custom font used on a signup campaign?
  - id: get_public_signup_campaign_app_v1_signup_campaigns__slug__get
    intent: Get a public signup campaign
    question: What does a public signup campaign look like?
  - id: list_admin_signup_campaigns_app_v1_arcee_admin_signup_campaigns_get
    intent: List admin signup campaigns
    question: Which signup campaigns have I created?
  - id: create_admin_signup_campaign_app_v1_arcee_admin_signup_campaigns_post
    intent: Create a signup campaign
    question: How do I create a signup campaign with a discount?
  - id: get_admin_signup_campaign_app_v1_arcee_admin_signup_campaigns__campaign_id__get
    intent: Get an admin signup campaign
    question: What are the settings of one of my signup campaigns?
  - id: update_admin_signup_campaign_app_v1_arcee_admin_signup_campaigns__campaign_id__put
    intent: Update a signup campaign
    question: How do I change the discount on an existing campaign?
  - id: delete_admin_signup_campaign_app_v1_arcee_admin_signup_campaigns__campaign_id__delete
    intent: Delete a signup campaign
    question: How do I delete a signup campaign?
  phrasing_ops: 7
  slug: arcee-ai-signup-campaigns-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The AFM API API from Arcee AI, for afm api.
  name: Arcee AI AFM API
  phrasing_intents:
  - id: root__get
    intent: Get the root of the AFM API
    question: What does the root of the AFM API return?
  phrasing_ops: 1
  slug: arcee-ai-afm-api-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Maintenance API from Arcee AI, for maintenance.
  name: Arcee AI Maintenance API
  phrasing_intents:
  - id: maintenance_status_app_v1_maintenance_status_get
    intent: Check the app maintenance status
    question: Is the Arcee AI app currently in maintenance?
  phrasing_ops: 1
  slug: arcee-ai-maintenance-api
- baseURL: https://api.arcee.ai
  baseurl_source: declared
  description: The Managed NAC API from Arcee AI, for managed nac.
  name: Arcee AI Managed NAC API
  phrasing_intents:
  - id: get_managed_nac_app_v1_managed_nac_get
    intent: Get the managed network access control
    question: What is the status of my managed NAC?
  - id: provision_managed_nac_app_v1_managed_nac_post
    intent: Provision a managed NAC host
    question: How do I provision a new managed NAC host for my organization?
  - id: mutate_managed_nac_app_v1_managed_nac__host_id__actions__action__post
    intent: Send an action to a managed NAC host
    question: Can I reboot or restart a managed NAC host?
  - id: delete_managed_nac_app_v1_managed_nac__host_id__delete
    intent: Delete a managed NAC host
    question: How do I remove a managed NAC host?
  - id: launch_managed_nac_app_v1_managed_nac__host_id__launch_post
    intent: Launch a managed NAC host
    question: How do I launch a managed NAC host?
  phrasing_ops: 5
  slug: arcee-ai-managed-nac-api
artifact_total: 191
collections:
- collection_type: open
  name: AFM Access Profiles API
  slug: open-arcee-ai-access-profiles-api
- collection_type: open
  name: AFM Access Profiles AFM API API
  slug: open-arcee-ai-afm-api-api
- collection_type: open
  name: AFM Access Profiles Analytics API
  slug: open-arcee-ai-analytics-api
- collection_type: open
  name: AFM Access Profiles Arcee-Admin API
  slug: open-arcee-ai-arcee-admin-api
- collection_type: open
  name: AFM Access Profiles Auth API
  slug: open-arcee-ai-auth-api
- collection_type: open
  name: AFM Access Profiles Automated Reports API
  slug: open-arcee-ai-automated-reports-api
- collection_type: open
  name: AFM Access Profiles Billing API
  slug: open-arcee-ai-billing-api
- collection_type: open
  name: AFM Access Profiles Chat API
  slug: open-arcee-ai-chat-api
- collection_type: open
  name: AFM Access Profiles Completions API
  slug: open-arcee-ai-completions-api
- collection_type: open
  name: AFM Access Profiles Demo Mode API
  slug: open-arcee-ai-demo-mode-api
- collection_type: open
  name: AFM Access Profiles Dev Mode API
  slug: open-arcee-ai-dev-mode-api
- collection_type: open
  name: AFM Access Profiles Device Auth API
  slug: open-arcee-ai-device-auth-api
- collection_type: open
  name: AFM Access Profiles Feedback API
  slug: open-arcee-ai-feedback-api
- collection_type: open
  name: AFM Access Profiles Health API
  slug: open-arcee-ai-health-api
- collection_type: open
  name: AFM Access Profiles Keys API
  slug: open-arcee-ai-keys-api
- collection_type: open
  name: AFM Access Profiles Metrics API
  slug: open-arcee-ai-metrics-api
- collection_type: open
  name: AFM Access Profiles Models API
  slug: open-arcee-ai-models-api
- collection_type: open
  name: AFM Access Profiles Organizations API
  slug: open-arcee-ai-organizations-api
- collection_type: open
  name: AFM Access Profiles Partners API
  slug: open-arcee-ai-partners-api
- collection_type: open
  name: AFM Access Profiles RAG API
  slug: open-arcee-ai-rag-api
- collection_type: open
  name: AFM Access Profiles Rate Limit Profiles API
  slug: open-arcee-ai-rate-limit-profiles-api
- collection_type: open
  name: AFM Access Profiles Registry API
  slug: open-arcee-ai-registry-api
- collection_type: open
  name: AFM Access Profiles S3 API
  slug: open-arcee-ai-s3-api
- collection_type: open
  name: AFM Access Profiles Search API
  slug: open-arcee-ai-search-api
- collection_type: open
  name: AFM Access Profiles System Prompts API
  slug: open-arcee-ai-system-prompts-api
- collection_type: open
  name: AFM Access Profiles Transaction API
  slug: open-arcee-ai-transaction-api
- collection_type: open
  name: AFM Access Profiles Usage API
  slug: open-arcee-ai-usage-api
- collection_type: open
  name: AFM Access Profiles User API
  slug: open-arcee-ai-user-api
- collection_type: open
  name: AFM Access Profiles Webhooks API
  slug: open-arcee-ai-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/arcee-ai/finops/arcee-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/arcee-ai-finops.yml
- group: design
  href: https://artifacts.apis.io/arcee-ai/rules/arcee-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/arcee-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/arcee-ai/json-ld/arcee-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arcee-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/arcee-ai/vocabulary/arcee-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arcee-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/arcee-ai/conventions/arcee-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/arcee-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/arcee-ai/security/arcee-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/arcee-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arcee-ai/well-known/arcee-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arcee-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/arcee-ai/well-known/arcee-ai-arcee-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arcee-ai-arcee-security.txt
- group: agent
  href: https://artifacts.apis.io/arcee-ai/well-known/arcee-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arcee-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/arcee-ai/hosts/arcee-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arcee-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/arcee-ai/integrations/arcee-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/arcee-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/arcee-ai/vendors/arcee-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arcee-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.arcee.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arcee.ai/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.arcee.ai/press
- group: auth
  href: https://artifacts.apis.io/arcee-ai/security/arcee-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arcee-ai-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/arcee-ai/plans/arcee-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arcee-ai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/arcee-ai/capabilities/arcee-ai-capability-edges.yml
  title: Arcee AI Business Capability Map
  type: CapabilityMap
  url: capabilities/arcee-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/arcee-ai/overlays/arcee-ai-afm-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arcee-ai-afm-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.arcee.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.arcee.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcee.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.arcee.ai/api-reference/your-first-api-call
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.arcee.ai/get-started/quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.arcee.ai/get-started/pricing
- group: start
  title: ''
  type: SignUp
  url: https://chat.arcee.ai
- group: company
  title: ''
  type: Blog
  url: https://www.arcee.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.arcee.ai/work-with-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arcee.ai/terms-and-conditions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arcee-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.arcee.ai
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.arcee.ai/policies/deprecation-policy
- group: design
  href: https://artifacts.apis.io/arcee-ai/lifecycle/arcee-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arcee-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/arcee-ai/llms/arcee-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arcee-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/arcee-ai/packages/arcee-ai-packages.yml
  title: ''
  type: Packages
  url: packages/arcee-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/arcee-ai/packages/arcee-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/arcee-ai-packages.yml
- group: agent
  href: https://artifacts.apis.io/arcee-ai/mcp/arcee-ai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/arcee-ai-mcp.yml
- group: design
  href: https://artifacts.apis.io/arcee-ai/conformance/arcee-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arcee-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/arcee-ai/security/arcee-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcee-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/arcee-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/arcee-ai/terms/arcee-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arcee-ai-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/arcee-ai/deprecation/arcee-ai-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/arcee-ai-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/arcee-ai/eligibility/arcee-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arcee-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arcee-ai/ai-preferences/arcee-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arcee-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arcee-ai/data-license/arcee-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arcee-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/arcee-ai/nac
created: '2026-07-17'
description: Arcee AI is an American open-intelligence research lab that builds and releases small, efficient open-weight language models (the Trinity family, AFM-4.5B, and Virtuoso/Maestro derivatives) along with a developer platform for running them. The Arcee Platform exposes an OpenAI-compatible inference API at api.arcee.ai (chat completions, model listing, and usage/credits endpoints) secured with bearer API keys, plus Arcee Conductor (model routing), Arcee Orchestra (agentic workflows with their own invocation API), and AnyMCP for hosting Model Context Protocol servers. Arcee also maintains widely used open-source model tooling including mergekit, DistillKit, and DALM. Models can be consumed through the hosted API or self-deployed on vLLM, SGLang, llama.cpp, and Ollama.
finops:
- has_sources: true
  method: derived
  name: Arcee AI Finops
  primary_unit: 1m input tokens
  service_category: ''
  slug: arcee-ai-finops
  template: false
image: https://avatars.githubusercontent.com/u/126496414?v=4
json_schemas:
- name: AccessProfileResponse
  property_count: 9
  slug: arcee-ai-access-profile-response
- name: AddUsersToGroupRequest
  property_count: 2
  slug: arcee-ai-add-users-to-group-request
- name: AdminOrganizationCreditGrantRequest
  property_count: 2
  slug: arcee-ai-admin-organization-credit-grant-request
- name: AdminUserDetailsResponse
  property_count: 7
  slug: arcee-ai-admin-user-details-response
- name: AISearchResponse
  property_count: 4
  slug: arcee-ai-aisearch-response
- name: ApiCallVolumeListResponse
  property_count: 4
  slug: arcee-ai-api-call-volume-list-response
- name: ApiCallVolumeStatsResponse
  property_count: 3
  slug: arcee-ai-api-call-volume-stats-response
- name: UsageSummaryResponse
  property_count: 10
  slug: arcee-ai-api-external-usage-models-usage-summary-response
- name: ApiKeyForDateItem
  property_count: 10
  slug: arcee-ai-api-key-for-date-item
- name: ApiKeyModelUsageItem
  property_count: 10
  slug: arcee-ai-api-key-model-usage-item
- name: ApiKeyPickerItem
  property_count: 6
  slug: arcee-ai-api-key-picker-item
- name: APIKeyResponse
  property_count: 18
  slug: arcee-ai-apikey-response
- name: AppUserForDateItem
  property_count: 10
  slug: arcee-ai-app-user-for-date-item
- name: AutomatedReportRunResponse
  property_count: 12
  slug: arcee-ai-automated-report-run-response
- name: AWSMarketplaceLinkPreviewRequest
  property_count: 1
  slug: arcee-ai-awsmarketplace-link-preview-request
- name: AWSMarketplaceLinkPreviewResponse
  property_count: 5
  slug: arcee-ai-awsmarketplace-link-preview-response
- name: AWSMarketplaceLinkRequest
  property_count: 2
  slug: arcee-ai-awsmarketplace-link-request
- name: AWSMarketplaceLinkResponse
  property_count: 11
  slug: arcee-ai-awsmarketplace-link-response
- name: AWSMarketplaceStatusResponse
  property_count: 10
  slug: arcee-ai-awsmarketplace-status-response
- name: Body_create_organization_app_v1_orgs_post
  property_count: 5
  slug: arcee-ai-body-create-organization-app-v1-orgs-post
- name: Body_upload_avatar_app_v1_s3_avatar_upload_post
  property_count: 1
  slug: arcee-ai-body-upload-avatar-app-v1-s3-avatar-upload-post
- name: Body_upload_chat_files_app_v1_chat_files__chat_id__post
  property_count: 1
  slug: arcee-ai-body-upload-chat-files-app-v1-chat-files-chat-id-post
- name: Body_upload_files_app_v1_files__data_group_id__post
  property_count: 1
  slug: arcee-ai-body-upload-files-app-v1-files-data-group-id-post
- name: Body_upload_model_logo_app_v1_s3_model__base_model_name__logo_upload_post
  property_count: 1
  slug: arcee-ai-body-upload-model-logo-app-v1-s3-model-base-model-name-logo-upload-post
- name: Body_upload_org_logo_app_v1_s3_organization__org_id__logo_upload_post
  property_count: 1
  slug: arcee-ai-body-upload-org-logo-app-v1-s3-organization-org-id-logo-upload-post
- name: Body_upload_signup_campaign_asset_app_v1_s3_signup_campaign__kind__upload_post
  property_count: 1
  slug: arcee-ai-body-upload-signup-campaign-asset-app-v1-s3-signup-campaign-kind-upload-post
- name: ChatCompletionRequest
  property_count: 37
  slug: arcee-ai-chat-completion-request
- name: ChatCreate
  property_count: 5
  slug: arcee-ai-chat-create
- name: ChatInput
  property_count: 7
  slug: arcee-ai-chat-input
- name: ChatListResponse
  property_count: 4
  slug: arcee-ai-chat-list-response
- name: ChatMessageResponse
  property_count: 8
  slug: arcee-ai-chat-message-response
- name: ChatModelsResponse
  property_count: 2
  slug: arcee-ai-chat-models-response
- name: ChatResponse
  property_count: 6
  slug: arcee-ai-chat-response
- name: CompactResponseRequest
  property_count: 5
  slug: arcee-ai-compact-response-request
- name: ConnectedAppGrant
  property_count: 11
  slug: arcee-ai-connected-app-grant
- name: ContactSupportSubmissionRequest
  property_count: 2
  slug: arcee-ai-contact-support-submission-request
- name: ContactSupportSubmissionResponse
  property_count: 3
  slug: arcee-ai-contact-support-submission-response
- name: CreateAccessProfileRequest
  property_count: 4
  slug: arcee-ai-create-access-profile-request
- name: CreateAPIKeyRequest
  property_count: 6
  slug: arcee-ai-create-apikey-request
- name: CreateChatWithMessageRequest
  property_count: 14
  slug: arcee-ai-create-chat-with-message-request
- name: CreateDataGroupRequest
  property_count: 3
  slug: arcee-ai-create-data-group-request
- name: CreateRateLimitProfileRequest
  property_count: 12
  slug: arcee-ai-create-rate-limit-profile-request
- name: CreateSignupCampaignRequest
  property_count: 19
  slug: arcee-ai-create-signup-campaign-request
- name: CreditsResponse
  property_count: 1
  slug: arcee-ai-credits-response
- name: DailyUsageStatsResponse
  property_count: 13
  slug: arcee-ai-daily-usage-stats-response
- name: DecisionsRequest
  property_count: 7
  slug: arcee-ai-decisions-request
- name: DemoCreateChatRequest
  property_count: 2
  slug: arcee-ai-demo-create-chat-request
- name: DemoStreamMessageRequest
  property_count: 2
  slug: arcee-ai-demo-stream-message-request
- name: DevModeSummary
  property_count: 9
  slug: arcee-ai-dev-mode-summary
- name: DevModeUserForDateItem
  property_count: 10
  slug: arcee-ai-dev-mode-user-for-date-item
- name: DevSessionUpdateTitle
  property_count: 1
  slug: arcee-ai-dev-session-update-title
- name: DeviceApproveResponse
  property_count: 3
  slug: arcee-ai-device-approve-response
- name: DeviceCodeResponse
  property_count: 6
  slug: arcee-ai-device-code-response
- name: DeviceInfoResponse
  property_count: 4
  slug: arcee-ai-device-info-response
- name: DeviceRefreshResponse
  property_count: 4
  slug: arcee-ai-device-refresh-response
- name: DeviceTokenSuccess
  property_count: 7
  slug: arcee-ai-device-token-success
- name: FeatureRequestSubmissionRequest
  property_count: 4
  slug: arcee-ai-feature-request-submission-request
- name: FeatureRequestSubmissionResponse
  property_count: 3
  slug: arcee-ai-feature-request-submission-response
- name: FeedbackSubmissionRequest
  property_count: 5
  slug: arcee-ai-feedback-submission-request
- name: FeedbackSubmissionResponse
  property_count: 3
  slug: arcee-ai-feedback-submission-response
- name: FlagResponseRequest
  property_count: 5
  slug: arcee-ai-flag-response-request
- name: FlaggedResponseEntry
  property_count: 9
  slug: arcee-ai-flagged-response-entry
- name: GenerateTitleRequest
  property_count: 2
  slug: arcee-ai-generate-title-request
- name: GenerateTitleResponse
  property_count: 2
  slug: arcee-ai-generate-title-response
- name: GitHubEmailMismatchBannerHomeRequest
  property_count: 1
  slug: arcee-ai-git-hub-email-mismatch-banner-home-request
- name: GitHubOAuthRequest
  property_count: 5
  slug: arcee-ai-git-hub-oauth-request
- name: GoogleOAuthRequest
  property_count: 5
  slug: arcee-ai-google-oauth-request
- name: LoginRequest
  property_count: 3
  slug: arcee-ai-login-request
- name: ModelCreateRequest
  property_count: 38
  slug: arcee-ai-model-create-request
- name: ModelProviderResponse
  property_count: 10
  slug: arcee-ai-model-provider-response
- name: ModelResponse
  property_count: 42
  slug: arcee-ai-model-response
- name: ModelUpdateRequest
  property_count: 36
  slug: arcee-ai-model-update-request
- name: ModelsListResponse
  property_count: 1
  slug: arcee-ai-models-list-response
- name: PaginatedAppRoleResponse
  property_count: 7
  slug: arcee-ai-paginated-app-role-response
- name: PaginatedAWSMarketplaceBillingReviewsResponse
  property_count: 7
  slug: arcee-ai-paginated-awsmarketplace-billing-reviews-response
- name: PaginatedAWSMarketplaceSubscriptionsResponse
  property_count: 7
  slug: arcee-ai-paginated-awsmarketplace-subscriptions-response
- name: PaginatedFlaggedResponsesResponse
  property_count: 7
  slug: arcee-ai-paginated-flagged-responses-response
- name: PaginatedOrgProfilesResponse
  property_count: 7
  slug: arcee-ai-paginated-org-profiles-response
- name: PaginatedPartnersResponse
  property_count: 7
  slug: arcee-ai-paginated-partners-response
- name: PaginatedWaitlistResponse
  property_count: 7
  slug: arcee-ai-paginated-waitlist-response
- name: PartnerDetailResponse
  property_count: 11
  slug: arcee-ai-partner-detail-response
- name: PasswordResetRequestModel
  property_count: 3
  slug: arcee-ai-password-reset-request-model
- name: PromptResponse
  property_count: 6
  slug: arcee-ai-prompt-response
- name: ProviderModelSyncResponse
  property_count: 5
  slug: arcee-ai-provider-model-sync-response
- name: ProvisionRequest
  property_count: 1
  slug: arcee-ai-provision-request
- name: RateLimitProfileResponse
  property_count: 15
  slug: arcee-ai-rate-limit-profile-response
- name: ResponseCreateRequest
  property_count: 26
  slug: arcee-ai-response-create-request
- name: ScheduleCreate
  property_count: 6
  slug: arcee-ai-schedule-create
- name: ScheduleItem
  property_count: 8
  slug: arcee-ai-schedule-item
- name: ScheduleUpdate
  property_count: 6
  slug: arcee-ai-schedule-update
- name: SearchRequest
  property_count: 2
  slug: arcee-ai-search-request
- name: SetOrgBillingDiscountRequest
  property_count: 3
  slug: arcee-ai-set-org-billing-discount-request
- name: SignupCampaignAdmin
  property_count: 23
  slug: arcee-ai-signup-campaign-admin
- name: SignupCampaignPublic
  property_count: 10
  slug: arcee-ai-signup-campaign-public
- name: SignupRequest
  property_count: 7
  slug: arcee-ai-signup-request
- name: SystemPromptCreate
  property_count: 3
  slug: arcee-ai-system-prompt-create
- name: SystemPromptListResponse
  property_count: 4
  slug: arcee-ai-system-prompt-list-response
- name: SystemPromptResponse
  property_count: 6
  slug: arcee-ai-system-prompt-response
- name: SystemPromptUpdate
  property_count: 3
  slug: arcee-ai-system-prompt-update
- name: TokenizerArtifactResponse
  property_count: 8
  slug: arcee-ai-tokenizer-artifact-response
- name: TopUpRequest
  property_count: 2
  slug: arcee-ai-top-up-request
- name: UsageSummaryResponse
  property_count: 10
  slug: arcee-ai-transactions-models-usage-summary-response
- name: TriggerRunRequest
  property_count: 7
  slug: arcee-ai-trigger-run-request
- name: UIRetentionAcknowledgementResponse
  property_count: 3
  slug: arcee-ai-uiretention-acknowledgement-response
- name: UpdateAccessProfileRequest
  property_count: 3
  slug: arcee-ai-update-access-profile-request
- name: UpdateAPIKeyRequest
  property_count: 7
  slug: arcee-ai-update-apikey-request
- name: UpdateInvitedUserRequest
  property_count: 5
  slug: arcee-ai-update-invited-user-request
- name: UpdateOrgProfilesRequest
  property_count: 3
  slug: arcee-ai-update-org-profiles-request
- name: UpdateOrgRequest
  property_count: 5
  slug: arcee-ai-update-org-request
- name: UpdateRateLimitProfileRequest
  property_count: 12
  slug: arcee-ai-update-rate-limit-profile-request
- name: UpdateSignupCampaignRequest
  property_count: 19
  slug: arcee-ai-update-signup-campaign-request
- name: UpdateTopUpRequest
  property_count: 3
  slug: arcee-ai-update-top-up-request
- name: UsageStatsResponse
  property_count: 12
  slug: arcee-ai-usage-stats-response
- name: UsageTimelineItem
  property_count: 11
  slug: arcee-ai-usage-timeline-item
- name: UserAppRoleUpdateRequest
  property_count: 2
  slug: arcee-ai-user-app-role-update-request
- name: UserUpdateRequest
  property_count: 4
  slug: arcee-ai-user-update-request
- name: WaitlistEntryResponse
  property_count: 6
  slug: arcee-ai-waitlist-entry-response
jsonld:
- class_count: 120
  name: Arcee Ai Context
  property_count: 288
  slug: arcee-ai-context
layout: provider
modified: '2026-09-16'
name: Arcee AI
nav: Providers
network: true
overview: 'Arcee AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Access Profiles API, Analytics API, Arcee-Admin API, and 32 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, LLM, and Small Language Models.


  The Arcee AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Arcee AI''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, support, and 39 more developer resources.'
plans:
- name: Arcee AI Plans Pricing
  plan_count: 8
  slug: arcee-ai-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Arcee AI API Rules
  rule_count: 50
  severity_counts:
    error: 27
    hint: 0
    info: 4
    warn: 19
  slug: arcee-ai-rules
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.6
      facet: regulatory
      mean: 17.9
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.34
  coverage:
    artifact_dirs: 45
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 64.7
    developer_ergonomics: 64.5
    discoverability: 85.7
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 91.4
      total: 35
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/arcee-ai/arcee-ai-2026-07-25T201012.png
security:
- kind: authentication
  name: Arcee AI Authentication
  slug: arcee-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Arcee AI Domain Security
  slug: arcee-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Arcee AI Vulnerability Disclosure
  slug: arcee-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: run-a-chat-completion-with-an-arcee-model
  slug: arcee-ai-chat-completion
  url: https://artifacts.apis.io/arcee-ai/skills/arcee-ai-chat-completion.md
- name: retrieval-augmented-answering-over-an-uploaded-data-group
  slug: arcee-ai-rag-over-data-group
  url: https://artifacts.apis.io/arcee-ai/skills/arcee-ai-rag-over-data-group.md
slug: arcee-ai
tags:
- Company
- Artificial Intelligence
- Machine Learning
- LLM
- Small Language Models
- Inference
- MCP
- Open Source
- Developer Platform
- Foundation Models
website: https://www.arcee.ai
---
