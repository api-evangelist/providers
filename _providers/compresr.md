---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 1
  name: Compresr Agentic Access
  operation_count: 138
  slug: compresr-agentic-access
  summary_line: 138 operations · 62 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Admin API from Compresr — 18 operation(s) for admin.
  name: Compresr Admin API
  phrasing_intents:
  - id: list_key_requests_api_admin_key_requests_get
    intent: List API key requests
    question: Which users have submitted API key requests?
  - id: approve_key_request_api_admin_key_requests__user_id__approve_post
    intent: Approve a user's API key request
    question: How do I approve a key request for a user?
  - id: get_users_api_admin_users_get
    intent: List users
    question: Which users are on a particular plan or tier?
  - id: sync_users_api_admin_users_sync_post
    intent: Force sync user data
    question: How do I force a full sync of user data?
  - id: get_user_by_email_api_admin_users_by_email__email__get
    intent: Look up a user by email
    question: What details are stored for a user when I know their email?
  - id: get_user_details_api_admin_users__user_id__get
    intent: Get a user's profile
    question: What profile information is stored for a user?
  - id: delete_user_api_admin_users__user_id__delete
    intent: Delete a user account
    question: How do I permanently delete a user account?
  - id: update_user_api_admin_users__user_id__patch
    intent: Update a user's profile
    question: How do I change a user's company name or country?
  phrasing_ops: 34
  slug: compresr-admin-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Admin - Whitelist API from Compresr — 4 operation(s) for admin - whitelist.
  name: Compresr Admin - Whitelist API
  phrasing_intents:
  - id: list_whitelist_api_admin_whitelist_get
    intent: List email whitelist rules
    question: Which email patterns are on the whitelist?
  - id: add_whitelist_api_admin_whitelist_post
    intent: Add an email whitelist rule
    question: How do I let a whole company's emails through the whitelist?
  - id: whitelist_matches_api_admin_whitelist__rule_id__matches_get
    intent: List users matched by a rule
    question: Which users currently match a given whitelist rule?
  - id: delete_whitelist_api_admin_whitelist__rule_id__delete
    intent: Remove a whitelist rule
    question: How do I remove an email whitelist rule?
  - id: preview_match_api_admin_whitelist_preview_post
    intent: Preview an email against the whitelist
    question: Will a specific email pass the whitelist rules?
  phrasing_ops: 5
  slug: compresr-admin-whitelist-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The API Keys API from Compresr — 4 operation(s) for api keys.
  name: Compresr API Keys API
  phrasing_intents:
  - id: get_access_request_api_api_keys_access_request_get
    intent: Check my API access request
    question: Is my API access request still pending?
  - id: submit_access_request_api_api_keys_access_request_post
    intent: Request API access
    question: How do I get an API key for my account?
  - id: list_api_keys_api_api_keys_get
    intent: List my API keys
    question: Which API keys do I have access to?
  - id: create_api_key_api_api_keys_post
    intent: Create an API key
    question: How do I create a new API key for my enterprise account?
  - id: get_demo_key_info_api_api_keys_demo_key_info_get
    intent: Check my demo key usage
    question: How many requests are left on my demo key?
  - id: revoke_api_key_api_api_keys__key_id__revoke_put
    intent: Revoke an API key
    question: How do I revoke an API key I no longer need?
  - id: get_api_key_api_api_keys__key_id__get
    intent: Get an API key's details
    question: What are the details of a specific API key?
  phrasing_ops: 7
  slug: compresr-api-keys-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Auth API from Compresr — 1 operation(s) for auth.
  name: Compresr Auth API
  phrasing_intents:
  - id: check_email_exists_api_auth_check_email_post
    intent: Check whether an email has a completed account
    question: Has this email already signed up with a completed account?
  phrasing_ops: 1
  slug: compresr-auth-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Billing API from Compresr — 10 operation(s) for billing.
  name: Compresr Billing API
  phrasing_intents:
  - id: create_checkout_session_api_billing_create_checkout_session_post
    intent: Start a checkout to add funds
    question: How do I let a user upload money into their account?
  - id: upload_money_api_billing_upload_post
    intent: Credit a user account manually
    question: Can an admin top up a user's balance manually?
  - id: get_transactions_api_billing_transactions_get
    intent: List transaction history
    question: What transactions have happened on my account?
  - id: get_receipts_api_billing_receipts_get
    intent: Get invoice receipts
    question: Where do I download the PDF receipts for my invoices?
  - id: get_tiers_api_billing_tiers_get
    intent: List billing tiers and rate limits
    question: What billing tiers are available and what rate limits do they have?
  - id: get_invoices_api_billing_invoices_get
    intent: List enterprise invoices
    question: What enterprise invoices have I received?
  - id: create_invoice_payment_api_billing_invoices_pay_post
    intent: Pay an enterprise invoice
    question: How do I pay an enterprise invoice for a past month?
  - id: pay_manual_invoice_api_billing_invoices_manual__invoice_id__pay_post
    intent: Pay a manual invoice
    question: How do I pay a manual invoice that was sent separately?
  phrasing_ops: 11
  slug: compresr-billing-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Compresr Platform API API from Compresr — 1 operation(s) for compresr platform api.
  name: Compresr Platform API
  phrasing_intents:
  - id: root__get
    intent: Check the platform health
    question: Is the compresr platform up and responding?
  phrasing_ops: 1
  slug: compresr-compresr-platform-api-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Compression-Agentic API from Compresr — 18 operation(s) for compression-agentic.
  name: Compresr Compression-Agentic API
  phrasing_intents:
  - id: compress_history_api_compress_history__post
    intent: Compress a conversation history
    question: How do I compress a long chat history to save tokens?
  - id: compress_history_batch_api_compress_history_batch_post
    intent: Compress many conversation histories in one request
    question: Can I compress a batch of chat histories in a single call?
  - id: compress_history_stream_api_compress_history_stream_post
    intent: Stream-compress a conversation history
    question: Is there a streaming way to compress a chat history as it comes in?
  - id: health_history_api_compress_history_health_get
    intent: Check the history compression service
    question: Is the conversation history compression service up?
  - id: models_history_api_compress_history_models_get
    intent: List history compression models
    question: Which models can I use to compress conversation history?
  - id: model_history_api_compress_history_models__model_id__get
    intent: Get a history compression model
    question: What does one history compression model do?
  - id: compress_tool_output_api_compress_tool_output__post
    intent: Compress a tool's output
    question: How do I compress the output of a tool like a database or code runner?
  - id: compress_tool_output_batch_api_compress_tool_output_batch_post
    intent: Compress many tool outputs in one request
    question: Can I compress a batch of tool outputs in a single call?
  phrasing_ops: 18
  slug: compresr-compression-agentic-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Compression API from Compresr — 6 operation(s) for compression.
  name: Compresr Compression API
  phrasing_intents:
  - id: compress_query_specific_api_compress_question_specific__post
    intent: Compress context for a question
    question: How do I compress a long context down to what answers a specific question?
  - id: compress_query_specific_batch_api_compress_question_specific_batch_post
    intent: Batch compress contexts for questions
    question: Can I compress many context+query pairs in one request?
  - id: compress_query_specific_stream_api_compress_question_specific_stream_post
    intent: Stream question-specific compression
    question: Can I stream the compressed output for a question as it comes back?
  - id: health_query_specific_api_compress_question_specific_health_get
    intent: Check question-specific compression health
    question: Is the question-specific compression endpoint up?
  - id: models_query_specific_api_compress_question_specific_models_get
    intent: List question-specific compression models
    question: Which question-aware compression models are available?
  - id: model_query_specific_api_compress_question_specific_models__model_id__get
    intent: Get a question-specific compression model
    question: What does a specific question-aware compression model return?
  phrasing_ops: 6
  slug: compresr-compression-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Compression-Demo API from Compresr — 5 operation(s) for compression-demo.
  name: Compresr Compression-Demo API
  phrasing_intents:
  - id: demo_stream_api_demo_stream_get
    intent: Stream a compressed demo response over SSE
    question: Can I stream a compressed demo answer back over Server-Sent Events?
  - id: demo_stream_post_api_demo_stream_post
    intent: Stream a compression result over SSE
    question: How do I stream a large compressed output from a compression model?
  - id: demo_test_output_api_demo_test_output_post
    intent: Stream an LLM answer over SSE using a compressed context
    question: Can I send a compressed context and a question and get an LLM answer streamed back?
  - id: demo_samples_api_demo_samples_get
    intent: List sample texts for the demo
    question: What sample texts and demo models can I try out?
  - id: demo_health_api_demo_health_get
    intent: Check the demo compression service health
    question: Is the demo compression service up?
  - id: demo_models_api_demo_models_get
    intent: List demo compression models
    question: Which compression models can I use in the demo?
  phrasing_ops: 6
  slug: compresr-compression-demo-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Compression-Models API from Compresr — 2 operation(s) for compression-models.
  name: Compresr Compression-Models API
  phrasing_intents:
  - id: list_compression_models_api_compress_models_get
    intent: List compression models
    question: Which compression models are available for my account?
  - id: get_compression_model_api_compress_models__model_id__get
    intent: Get a compression model
    question: How do I look up one compression model by ID?
  phrasing_ops: 2
  slug: compresr-compression-models-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Dashboard API from Compresr — 1 operation(s) for dashboard.
  name: Compresr Dashboard API
  phrasing_intents:
  - id: get_dashboard_stats_api_dashboard_stats_get
    intent: Get my dashboard statistics
    question: What is my current balance and usage stats on the dashboard?
  phrasing_ops: 1
  slug: compresr-dashboard-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Feature Requests API from Compresr — 3 operation(s) for feature requests.
  name: Compresr Feature Requests API
  phrasing_intents:
  - id: submit_feature_request_api_feature_request_post
    intent: Submit a feature request
    question: How can a user suggest a new feature without logging in?
  - id: list_feature_requests_api_feature_admin_requests_get
    intent: List feature requests
    question: Which feature requests are still open?
  - id: get_feature_request_api_feature_admin_requests__request_id__get
    intent: Get a feature request
    question: What is the status and priority of a specific feature request?
  - id: update_feature_request_api_feature_admin_requests__request_id__patch
    intent: Update a feature request
    question: How do I change the priority of a feature request?
  - id: delete_feature_request_api_feature_admin_requests__request_id__delete
    intent: Delete a feature request
    question: How do I remove a feature request?
  phrasing_ops: 5
  slug: compresr-feature-requests-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Gateway API from Compresr — 5 operation(s) for gateway.
  name: Compresr Gateway API
  phrasing_intents:
  - id: get_install_script_api_install_get
    intent: Download the Context-Gateway install script
    question: How do I install the Context-Gateway CLI on my server?
  - id: get_public_download_count_api_gateway_downloads_get
    intent: Get the total gateway downloads
    question: How many times has the Context-Gateway been downloaded?
  - id: get_gateway_stats_api_gateway_stats_get
    intent: Get gateway install statistics
    question: How many gateway installs have there been in total?
  - id: get_recent_installs_api_gateway_installs_get
    intent: List recent gateway installs
    question: Who installed the gateway recently?
  - id: get_gateway_status_api_gateway_status_get
    intent: Check my gateway credits and usage
    question: How many credits do I have left on my gateway subscription?
  phrasing_ops: 5
  slug: compresr-gateway-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Health API from Compresr — 3 operation(s) for health.
  name: Compresr Health API
  phrasing_intents:
  - id: health_health_get
    intent: Check the service health
    question: Is the service up and responding?
  - id: deep_health_health_deep_get
    intent: Check health with dependency status
    question: Is every dependency up, including Stripe and compression?
  - id: circuit_status_health_circuits_get
    intent: Check circuit breaker status
    question: Which services are failing because of circuit breakers?
  phrasing_ops: 3
  slug: compresr-health-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Inference API from Compresr — 1 operation(s) for inference.
  name: Compresr Inference API
  phrasing_intents:
  - id: count_tokens_endpoint_api_tokens_count_post
    intent: Count tokens in text for cost estimation
    question: How many tokens would my prompt take up before I send it to the model?
  phrasing_ops: 1
  slug: compresr-inference-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Logs API from Compresr — 1 operation(s) for logs.
  name: Compresr Logs API
  phrasing_intents:
  - id: logs_stats_logs_stats_get
    intent: Check error and warning log sizes
    question: How big are the error.log and warning.log files right now?
  phrasing_ops: 1
  slug: compresr-logs-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Metrics API from Compresr — 2 operation(s) for metrics.
  name: Compresr Metrics API
  phrasing_intents:
  - id: metrics_metrics_get
    intent: Get Prometheus metrics for scraping
    question: Where do I scrape Prometheus metrics from?
  - id: metrics_json_metrics_json_get
    intent: Get metrics as JSON for dashboards
    question: Can I get metrics as JSON for a dashboard?
  phrasing_ops: 2
  slug: compresr-metrics-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Newsletter API from Compresr — 4 operation(s) for newsletter.
  name: Compresr Newsletter API
  phrasing_intents:
  - id: subscribe_to_newsletter_api_newsletter_subscribe_post
    intent: Subscribe an email to the newsletter
    question: How do I start a double-opt-in newsletter subscription?
  - id: confirm_newsletter_subscription_api_newsletter_confirm_post
    intent: Confirm a newsletter subscription
    question: How do I complete the double-opt-in for a newsletter sign-up?
  - id: unsubscribe_from_newsletter_api_newsletter_unsubscribe_post
    intent: Unsubscribe using a token in a POST body
    question: Can I unsubscribe by posting a token in the body instead of the URL?
  - id: unsubscribe_via_link_api_newsletter_unsubscribe_get
    intent: Unsubscribe via a GET email link
    question: Can I unsubscribe from the newsletter by following a link in an email?
  - id: get_subscription_status_api_newsletter_status_get
    intent: Check a newsletter subscription status
    question: Is a given email still subscribed to the newsletter?
  phrasing_ops: 5
  slug: compresr-newsletter-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The OAuth Authorization API from Compresr — 3 operation(s) for oauth authorization.
  name: Compresr OAuth Authorization API
  phrasing_intents:
  - id: get_cli_token_api_authorize_cli_token_post
    intent: Get a CLI key for the gateway
    question: How do I get a CLI key for the Context Gateway CLI?
  - id: logout_api_authorize_logout_post
    intent: Revoke my API key
    question: How do I revoke my own API key?
  - id: ws_callback_api_authorize_ws_callback_post
    intent: Deliver a CLI key over WebSocket
    question: How does the browser send the CLI key to the gateway CLI over WebSocket?
  phrasing_ops: 3
  slug: compresr-oauth-authorization-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The On-Prem API from Compresr — 1 operation(s) for on-prem.
  name: Compresr On-Prem API
  phrasing_intents:
  - id: validate_key_api_v1_onprem_validate_key_get
    intent: Check an on-prem API key
    question: Is my on-prem API key still valid?
  phrasing_ops: 1
  slug: compresr-on-prem-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The On-Prem Telemetry API from Compresr — 3 operation(s) for on-prem telemetry.
  name: Compresr On-Prem Telemetry API
  phrasing_intents:
  - id: register_signing_secret_api_v1_telemetry_register_post
    intent: Register the on-prem signing secret
    question: How do I register the on-prem instance's signing secret for telemetry?
  - id: ingest_telemetry_batch_api_v1_telemetry_batch_post
    intent: Send telemetry events from an on-prem instance
    question: How do I send telemetry events from a Compresr on-prem instance to the cloud?
  - id: telemetry_health_api_v1_telemetry_health_get
    intent: Check the telemetry endpoint health
    question: Is the telemetry ingestion endpoint up?
  phrasing_ops: 3
  slug: compresr-on-prem-telemetry-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Pricing API from Compresr — 2 operation(s) for pricing.
  name: Compresr Pricing API
  phrasing_intents:
  - id: get_compression_models_api_pricing_compression_models_get
    intent: List compression models with pricing
    question: How much does each compression model cost per million input tokens?
  - id: estimate_compression_cost_api_pricing_estimate_cost_post
    intent: Estimate compression service cost
    question: How much would it cost to compress a document with a given number of tokens and compression ratio?
  phrasing_ops: 2
  slug: compresr-pricing-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Profile API from Compresr — 6 operation(s) for profile.
  name: Compresr Profile API
  phrasing_intents:
  - id: create_profile_api_profile_create_post
    intent: Create a user profile after signup
    question: How do I create a user profile after onboarding?
  - id: get_role_api_profile_role_get
    intent: Get my role and account type
    question: What role and account type do I have?
  - id: get_profile_api_profile_me_get
    intent: Get my user profile
    question: What profile details are stored for me?
  - id: update_profile_api_profile_me_patch
    intent: Update my user profile
    question: How do I change my company name or country on my profile?
  - id: get_user_rate_limits_api_profile_rate_limits_get
    intent: Get my rate limits
    question: What rate limits apply to my account tier?
  - id: check_can_delete_api_profile_can_delete_get
    intent: Check if my account can be deleted
    question: Can I delete my account?
  - id: delete_account_api_profile_delete_delete
    intent: Delete my account
    question: How do I permanently delete my account?
  phrasing_ops: 7
  slug: compresr-profile-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Ready API from Compresr — 1 operation(s) for ready.
  name: Compresr Ready API
  phrasing_intents:
  - id: readiness_ready_get
    intent: Check service readiness
    question: Is the service up and ready to handle requests?
  phrasing_ops: 1
  slug: compresr-ready-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The Usage API from Compresr — 1 operation(s) for usage.
  name: Compresr Usage API
  phrasing_intents:
  - id: get_usage_stats_api_usage_stats_get
    intent: Get usage statistics over time
    question: How many requests did my API keys make last month?
  phrasing_ops: 1
  slug: compresr-usage-api
- baseURL: https://api.compresr.ai
  baseurl_source: declared
  description: The OAuth API from Compresr — 6 operation(s) for oauth.
  name: Compresr O Auth API
  phrasing_intents:
  - id: authorize_oauth_authorize_get
    intent: Start the authorization-code flow
    question: How do I begin the authorization-code flow for a client?
  - id: get_authorize_request_oauth_authorize_request__request_id__get
    intent: Get consent screen data for an authorize request
    question: What consent screen data is rendered for a pending authorization request?
  - id: authorize_decision_oauth_authorize_decision_post
    intent: Approve or deny an authorization request
    question: How do I approve or deny a user's authorization request?
  - id: token_oauth_token_post
    intent: Exchange a code for tokens
    question: How do I exchange an authorization code for access and refresh tokens?
  - id: device_authorization_oauth_device_authorization_post
    intent: Start a device authorization
    question: How do I start a device authorization flow?
  - id: device_decision_oauth_device_decision_post
    intent: Approve or deny a device authorization
    question: How do I approve a device authorization?
  phrasing_ops: 6
  slug: compresr-oauth-api
artifact_total: 63
collections:
- collection_type: open
  name: Compresr Platform Admin API
  slug: open-compresr-admin-api
- collection_type: open
  name: Compresr Platform Admin Admin - Whitelist API
  slug: open-compresr-admin-whitelist-api
- collection_type: open
  name: Compresr Platform Admin API Keys API
  slug: open-compresr-api-keys-api
- collection_type: open
  name: Compresr Platform Admin Auth API
  slug: open-compresr-auth-api
- collection_type: open
  name: Compresr Platform Admin Billing API
  slug: open-compresr-billing-api
- collection_type: open
  name: Compresr Platform Admin Careers API
  slug: open-compresr-careers-api
- collection_type: open
  name: Compresr Platform Admin Compresr Platform API API
  slug: open-compresr-compresr-platform-api-api
- collection_type: open
  name: Compresr Platform Admin Compression-Agentic API
  slug: open-compresr-compression-agentic-api
- collection_type: open
  name: Compresr Platform Admin Compression API
  slug: open-compresr-compression-api
- collection_type: open
  name: Compresr Platform Admin Compression-Demo API
  slug: open-compresr-compression-demo-api
- collection_type: open
  name: Compresr Platform Admin Compression-Models API
  slug: open-compresr-compression-models-api
- collection_type: open
  name: Compresr Platform Admin Dashboard API
  slug: open-compresr-dashboard-api
- collection_type: open
  name: Compresr Platform Admin Feature Requests API
  slug: open-compresr-feature-requests-api
- collection_type: open
  name: Compresr Platform Admin Gateway API
  slug: open-compresr-gateway-api
- collection_type: open
  name: Compresr Platform Admin Health API
  slug: open-compresr-health-api
- collection_type: open
  name: Compresr Platform Admin Inference API
  slug: open-compresr-inference-api
- collection_type: open
  name: Compresr Platform Admin Logs API
  slug: open-compresr-logs-api
- collection_type: open
  name: Compresr Platform Admin Metrics API
  slug: open-compresr-metrics-api
- collection_type: open
  name: Compresr Platform Admin Newsletter API
  slug: open-compresr-newsletter-api
- collection_type: open
  name: Compresr Platform Admin OAuth API
  slug: open-compresr-oauth-api
- collection_type: open
  name: Compresr Platform Admin OAuth Authorization API
  slug: open-compresr-oauth-authorization-api
- collection_type: open
  name: Compresr Platform Admin On-Prem API
  slug: open-compresr-on-prem-api
- collection_type: open
  name: Compresr Platform Admin On-Prem Telemetry API
  slug: open-compresr-on-prem-telemetry-api
- collection_type: open
  name: Compresr Platform Admin Pricing API
  slug: open-compresr-pricing-api
- collection_type: open
  name: Compresr Platform Admin Profile API
  slug: open-compresr-profile-api
- collection_type: open
  name: Compresr Platform Admin Ready API
  slug: open-compresr-ready-api
- collection_type: open
  name: Compresr Platform Admin Usage API
  slug: open-compresr-usage-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/compresr/overview
- group: company
  title: ''
  type: BlogRSS
  url: https://compresr.ai/changelog/feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.compresr.ai/
- group: other
  href: https://artifacts.apis.io/compresr/capabilities/compresr-capability-edges.yml
  title: Compresr Business Capability Map
  type: CapabilityMap
  url: capabilities/compresr-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://compresr.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://compresr.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://compresr.ai/docs/api-reference/conventions
- group: start
  title: ''
  type: GettingStarted
  url: https://compresr.ai/docs/quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://compresr.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://compresr.ai/dashboard
- group: commercial
  title: ''
  type: TermsOfService
  url: https://compresr.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://compresr.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://compresr.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Compresr-ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://compresr.ai/changelog
- group: agent
  href: https://artifacts.apis.io/compresr/llms/compresr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/compresr-llms.txt
- group: auth
  href: https://artifacts.apis.io/compresr/authentication/compresr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/compresr-authentication.yml
- group: build
  href: https://artifacts.apis.io/compresr/packages/compresr-packages.yml
  title: ''
  type: Packages
  url: packages/compresr-packages.yml
- group: build
  href: https://artifacts.apis.io/compresr/packages/compresr-packages.yml
  title: ''
  type: SDKs
  url: packages/compresr-packages.yml
- group: build
  href: https://artifacts.apis.io/compresr/cli/compresr-cli.yml
  title: ''
  type: CLI
  url: cli/compresr-cli.yml
- group: agent
  href: https://artifacts.apis.io/compresr/mcp/compresr-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/compresr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/compresr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/compresr/conventions/compresr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/compresr-conventions.yml
- group: design
  href: https://artifacts.apis.io/compresr/conventions/compresr-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/compresr-conventions.yml
- group: design
  href: https://artifacts.apis.io/compresr/errors/compresr-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/compresr-error-codes.yml
- group: design
  href: https://artifacts.apis.io/compresr/lifecycle/compresr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/compresr-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/compresr/lifecycle/compresr-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/compresr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/compresr/conformance/compresr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/compresr-conformance.yml
- group: design
  href: https://artifacts.apis.io/compresr/data-model/compresr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/compresr-data-model.yml
- group: start
  href: https://artifacts.apis.io/compresr/sandbox/compresr-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/compresr-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/compresr/security/compresr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compresr-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/compresr/agentic-access/compresr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/compresr-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/compresr/overlays/compresr-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/compresr-openapi-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/compresr/rate-limits/compresr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/compresr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/compresr/plans/compresr-plans.yml
  title: ''
  type: Plans
  url: plans/compresr-plans.yml
- group: commercial
  href: https://artifacts.apis.io/compresr/finops/compresr-finops.yml
  title: ''
  type: FinOps
  url: finops/compresr-finops.yml
- group: commercial
  href: https://artifacts.apis.io/compresr/terms/compresr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/compresr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/compresr/privacy/compresr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/compresr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/compresr/eligibility/compresr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/compresr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/compresr/ai-preferences/compresr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/compresr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/compresr/data-license/compresr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/compresr-data-license.yml
created: '2026-07-17'
description: Compresr is an LLM context-compression API. You send the long context you would otherwise pass to a model plus the query you want answered, and Compresr returns a shorter context that keeps the answer-bearing spans and drops the rest — fewer input tokens, lower cost, a longer effective context window, and faster inference. It sits in front of whatever LLM stack you already use and replaces nothing. The public API exposes query-specific compression models (latte_v1 and the faster latte_v2) plus tool-output, conversation-history, and tool-discovery variants, over a hosted HTTP API with Python and TypeScript SDKs, first-party framework integrations (LangChain, LangGraph, LlamaIndex, LiteLLM), and per-key tiered rate limits. Compresr Inc. is a Y Combinator W26 company built by four EPFL-trained researchers in San Francisco, California and Switzerland.
finops:
- has_sources: true
  method: searched
  name: Compresr Finops
  primary_unit: ''
  service_category: ''
  slug: compresr-finops
  template: false
image: https://compresr.ai/logo.png
layout: provider
modified: '2026-10-06'
name: Compresr
nav: Providers
network: true
overview: 'Compresr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Admin API, Admin - Whitelist API, API Keys API, and 23 more. Tagged areas include LLM, Context Compression, Prompt Engineering, RAG, and AI Infrastructure.


  The Compresr catalog on APIs.io includes 1 Spectral governance ruleset.


  Compresr''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, support, changelog, and 34 more developer resources.'
plans:
- name: Compresr Plans
  plan_count: 1
  slug: compresr-plans
random_paper: 35
rate_limits:
- limit_count: 5
  name: Compresr Rate Limits
  slug: compresr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Compresr API Rules
  rule_count: 44
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 9
  slug: compresr-rules
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.19
  coverage:
    artifact_dirs: 44
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 55.5
    developer_ergonomics: 84.9
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 59.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 26
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/compresr/compresr-2026-07-25T210203.png
security:
- kind: authentication
  name: Compresr Authentication
  slug: compresr-authentication
  summary_line: apiKey/oauth2/http · 3 schemes
- kind: domain-security
  name: Compresr Domain Security
  slug: compresr-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: compresr-compress-for-rag
  slug: compresr-compress-for-rag
  url: https://artifacts.apis.io/compresr/skills/compresr-compress-for-rag.md
- name: compresr-compress-tool-output
  slug: compresr-compress-tool-output
  url: https://artifacts.apis.io/compresr/skills/compresr-compress-tool-output.md
- name: compresr-setup
  slug: compresr-setup
  url: https://artifacts.apis.io/compresr/skills/compresr-setup.md
slug: compresr
tags:
- LLM
- Context Compression
- Prompt Engineering
- RAG
- AI Infrastructure
- Developer Tools
- Agents
- Tokens
- Y Combinator
website: https://www.compresr.ai/
---
