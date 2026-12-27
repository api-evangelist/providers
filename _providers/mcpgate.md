---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 203
  human_in_the_loop: 9
  name: mcpgate Agentic Access
  operation_count: 471
  slug: mcpgate-agentic-access
  summary_line: 471 operations · 203 acting · 9 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Admin API from mcpgate — 164 operation(s) for admin.
  name: mcpgate Admin API
  slug: mcpgate-admin-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The AI Gateway MCP Server API from mcpgate — 1 operation(s) for ai gateway mcp server.
  name: mcpgate AI Gateway MCP Server API
  phrasing_intents:
  - id: root__get
    intent: Get the MCP server root
    question: Where does the MCP server redirect browsers to?
  - id: mcp_modern_endpoint__post
    intent: Send an MCP request to the modern endpoint
    question: How do I send an MCP request to the modern endpoint?
  - id: mcp_modern_endpoint__options
    intent: Get modern MCP endpoint options
    question: Which methods does the modern MCP endpoint support?
  - id: mcp_modern_endpoint__head
    intent: Check the modern MCP endpoint
    question: Can I check the modern MCP endpoint with a HEAD request?
  phrasing_ops: 4
  slug: mcpgate-ai-gateway-mcp-server-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Auth API from mcpgate — 114 operation(s) for auth.
  name: mcpgate Auth API
  slug: mcpgate-auth-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The auth-public API from mcpgate — 1 operation(s) for auth-public.
  name: mcpgate Auth Public API
  phrasing_intents:
  - id: lockout_help_auth_lockout_help_get
    intent: Help a locked-out admin recover
    question: What does the public lockout help page say for admins who can't sign in?
  phrasing_ops: 1
  slug: mcpgate-auth-public-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Automations API from mcpgate — 1 operation(s) for automations.
  name: mcpgate Automations API
  phrasing_intents:
  - id: list_my_automations_api_automations_get
    intent: List my automations
    question: Which automations have I created?
  - id: post_my_automation_api_automations_post
    intent: Create or update an automation's visibility
    question: How do I make my automation visible to certain emails?
  - id: delete_my_automation_api_automations_delete
    intent: Delete an automation I own
    question: How do I delete an automation I no longer need?
  phrasing_ops: 3
  slug: mcpgate-automations-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Broker API from mcpgate — 3 operation(s) for broker.
  name: mcpgate Broker API
  phrasing_intents:
  - id: broker_auth_broker_auth_get
    intent: Start the broker login flow
    question: How do I begin the broker login flow?
  - id: broker_claim_broker_claim_post
    intent: Exchange a nonce for user info
    question: How does the broker turn a nonce into a user?
  - id: broker_health_broker_health_get
    intent: Check the broker service health
    question: Is the broker service up?
  phrasing_ops: 3
  slug: mcpgate-broker-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Changelog API from mcpgate — 2 operation(s) for changelog.
  name: mcpgate Changelog API
  phrasing_intents:
  - id: changelog_page_changelog_get
    intent: Open the public changelog page
    question: What's new in the latest release?
  - id: changelog_api_api_changelog_get
    intent: Get the product changelog
    question: What's new in the product in the last 30 days?
  phrasing_ops: 2
  slug: mcpgate-changelog-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Client Vault API from mcpgate — 3 operation(s) for client vault.
  name: mcpgate Client Vault API
  phrasing_intents:
  - id: my_client_vaults_api_client_vault_devices_get
    intent: List my client vault devices
    question: Which devices have my client vaults?
  - id: activate_my_client_vault_api_client_vault_devices__device_id__activate_post
    intent: Activate a client vault device
    question: How do I activate a client vault on a device?
  - id: revoke_my_client_vault_api_client_vault_devices__device_id__delete
    intent: Revoke a client vault device
    question: How do I revoke a client vault from a device?
  phrasing_ops: 3
  slug: mcpgate-client-vault-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Connections API from mcpgate — 3 operation(s) for connections.
  name: mcpgate Connections API
  phrasing_intents:
  - id: oauth_dashboard_endpoint_connections_get
    intent: Open the connections dashboard
    question: Where do I see which MCP connections are active?
  - id: connections_status_endpoint_api_connections_status_get
    intent: Check the status of my connections
    question: Are my MCP connections active right now?
  - id: connections_ai_providers_endpoint_api_connections_ai_providers_get
    intent: List connected AI providers
    question: Which AI providers am I connected to?
  phrasing_ops: 3
  slug: mcpgate-connections-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Connectors API from mcpgate — 1 operation(s) for connectors.
  name: mcpgate Connectors API
  phrasing_intents:
  - id: agent_connectors_list_v1_connectors_get
    intent: List agent connectors
    question: Which connectors are available for my agent?
  phrasing_ops: 1
  slug: mcpgate-connectors-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Context Map API from mcpgate — 2 operation(s) for context map.
  name: mcpgate Context Map API
  phrasing_intents:
  - id: context_map_webhook_webhooks_context_map_post
    intent: Re-pull and reindex the context map on git push
    question: How does the context map get updated when I push to the git repo?
  - id: context_map_push_api_context_map_push_post
    intent: Push content updates to the context map
    question: Can I push a single page into the context map without replacing the whole thing?
  phrasing_ops: 2
  slug: mcpgate-context-map-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The customer API from mcpgate — 2 operation(s) for customer.
  name: mcpgate Customer API
  phrasing_intents:
  - id: create_customer_admin_customer_post
    intent: Create a customer
    question: How do I add a new customer with a VAT ID?
  - id: list_customers_admin_customer_get
    intent: List customers
    question: Which customers have a Stripe account?
  - id: get_customer_admin_customer__customer_id__get
    intent: Get a customer
    question: What are the details of one customer?
  - id: update_customer_admin_customer__customer_id__patch
    intent: Update a customer
    question: How do I change a customer's VAT ID?
  phrasing_ops: 4
  slug: mcpgate-customer-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Deploy API from mcpgate — 1 operation(s) for deploy.
  name: mcpgate Deploy API
  phrasing_intents:
  - id: deploy_page_deploy_get
    intent: Open the self-hosting install guide
    question: Where are the self-hosted install instructions for the MCP server?
  phrasing_ops: 1
  slug: mcpgate-deploy-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Document Review API from mcpgate — 3 operation(s) for document review.
  name: mcpgate Document Review API
  phrasing_intents:
  - id: document_review_page_endpoint_api_v1_document_review__review_id__get
    intent: Open a document review in the browser
    question: How does a reviewer open a document review in the browser shell?
  - id: document_review_data_endpoint_api_v1_document_review__review_id__data_get
    intent: Get the full payload for a document review
    question: What does the browser need to load the full document review payload?
  - id: document_review_decide_endpoint_api_v1_document_review__review_id__decide_post
    intent: Record a human decision on a document review
    question: How does a reviewer approve or reject a document review?
  phrasing_ops: 3
  slug: mcpgate-document-review-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The feedback API from mcpgate — 9 operation(s) for feedback.
  name: mcpgate Feedback API
  phrasing_intents:
  - id: register_feedback_register_post
    intent: Register a gateway instance for feedback
    question: How do I register my instance so it can send feedback?
  - id: update_delivery_feedback_instance_patch
    intent: Switch an instance's feedback delivery mode
    question: Can I switch an already-registered instance from email to pull-mode delivery?
  - id: report_feedback_report_post
    intent: Report a bug or issue
    question: How do I report a bug from my instance?
  - id: comment_feedback_comment_post
    intent: Comment on a report I filed
    question: Can I comment on a bug report I already filed?
  - id: release_feedback_release_post
    intent: Report a release with closed issues
    question: How do I tell the feedback system which issues were closed in a release?
  - id: webhook_feedback_webhook_post
    intent: Forward a GitLab event as feedback
    question: Can my GitLab webhook be turned into a feedback report?
  - id: list_pongs_feedback_pongs_get
    intent: List feedback pongs received
    question: What feedback pongs have I received?
  - id: ack_pong_feedback_pongs__pong_id__delivered_post
    intent: Acknowledge a pong was delivered
    question: How do I confirm a feedback pong was delivered?
  phrasing_ops: 9
  slug: mcpgate-feedback-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Health API from mcpgate — 1 operation(s) for health.
  name: mcpgate Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check the gateway's health
    question: Is the MCP gateway up and healthy?
  phrasing_ops: 1
  slug: mcpgate-health-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Logout API from mcpgate — 1 operation(s) for logout.
  name: mcpgate Logout API
  phrasing_intents:
  - id: logout_endpoint_logout_get
    intent: Log out of the MCP server
    question: How do I log out of the MCP server?
  phrasing_ops: 1
  slug: mcpgate-logout-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Mcp API from mcpgate — 5 operation(s) for mcp.
  name: mcpgate MCP API
  phrasing_intents:
  - id: get_mcp_config_mcp_config_get
    intent: Get the MCP configuration
    question: What does the MCP configuration look like for my MCP server?
  - id: mcp_modern_endpoint_mcp_get
    intent: Connect to the modern MCP endpoint
    question: How do I connect to the modern MCP endpoint with a bearer token?
  - id: mcp_modern_endpoint_mcp_post
    intent: Send a request to the modern MCP endpoint
    question: Can I send a request to the modern MCP endpoint over POST?
  - id: mcp_modern_endpoint_mcp_options
    intent: Get allowed methods for the modern MCP endpoint
    question: Which HTTP methods does the modern MCP endpoint allow?
  - id: mcp_modern_endpoint_mcp_head
    intent: Check the modern MCP endpoint
    question: Can I check the modern MCP endpoint with a HEAD request?
  - id: mcp_modern_endpoint_mcp__get
    intent: Connect to the modern MCP endpoint at the trailing slash
    question: Can I reach the modern MCP endpoint with a trailing slash in the path?
  - id: mcp_modern_endpoint_mcp__post
    intent: Call the MCP modern endpoint
    question: How do I send a request to the modern MCP endpoint?
  - id: mcp_modern_endpoint_mcp__options
    intent: Open the MCP modern endpoint
    question: What methods does the MCP modern endpoint accept?
  phrasing_ops: 11
  slug: mcpgate-mcp-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Messages API from mcpgate — 1 operation(s) for messages.
  name: mcpgate Messages API
  phrasing_intents:
  - id: teams_bot_messages_api_messages_post
    intent: Send a message to the Teams bot
    question: How does a bot send a message back to a Teams user?
  phrasing_ops: 1
  slug: mcpgate-messages-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Metrics API from mcpgate — 1 operation(s) for metrics.
  name: mcpgate Metrics API
  phrasing_intents:
  - id: get_prometheus_metrics_metrics_get
    intent: Read Prometheus metrics
    question: How do I scrape the Prometheus metrics from the MCP server?
  phrasing_ops: 1
  slug: mcpgate-metrics-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The My Confirmation Preference API from mcpgate — 1 operation(s) for my confirmation preference.
  name: mcpgate My Confirmation Preference API
  phrasing_intents:
  - id: my_confirmation_preference_api_my_confirmation_preference_get
    intent: Get my confirmation preference
    question: What confirmation preference do I have set?
  - id: set_my_confirmation_preference_api_my_confirmation_preference_post
    intent: Set my payment confirmation preference
    question: How do I choose whether my payments need to be confirmed?
  phrasing_ops: 2
  slug: mcpgate-my-confirmation-preference-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The My Rules API from mcpgate — 4 operation(s) for my rules.
  name: mcpgate My Rules API
  phrasing_intents:
  - id: user_rules_list_api_my_rules_get
    intent: List my user rules
    question: Which user rules have I saved?
  - id: user_rules_create_api_my_rules_post
    intent: Create a user rule
    question: How do I add a new rule to my user rules?
  - id: user_rules_delete_api_my_rules__filename__delete
    intent: Delete a user rule
    question: How do I remove a rule from my user rules?
  - id: user_rules_toggle_api_my_rules__filename__toggle_post
    intent: Enable or disable a user rule
    question: How do I turn a user rule on or off?
  - id: user_rules_presets_api_my_rules_presets_get
    intent: List user rule presets
    question: What rule presets are available for my services?
  phrasing_ops: 5
  slug: mcpgate-my-rules-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Oauth API from mcpgate — 1 operation(s) for oauth.
  name: mcpgate OAuth API
  phrasing_intents:
  - id: oauth_health_check_oauth_health_get
    intent: Check OAuth discovery endpoint health
    question: Are the OAuth discovery endpoints up and responding?
  phrasing_ops: 1
  slug: mcpgate-oauth-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Per User Services API from mcpgate — 1 operation(s) for per user services.
  name: mcpgate Per User Services API
  phrasing_intents:
  - id: per_user_service_list_api_per_user_services_get
    intent: List per-user services
    question: Which services support per-user credentials?
  phrasing_ops: 1
  slug: mcpgate-per-user-services-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Register API from mcpgate — 1 operation(s) for register.
  name: mcpgate Register API
  phrasing_intents:
  - id: dynamic_client_registration_register_post
    intent: Register a client dynamically
    question: How do I register a new client with the MCP server?
  phrasing_ops: 1
  slug: mcpgate-register-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Robots.txt API from mcpgate — 1 operation(s) for robots.txt.
  name: mcpgate Robots.txt API
  phrasing_intents:
  - id: robots_txt_robots_txt_get
    intent: Get the site's robots.txt
    question: What does the robots.txt file say about crawling?
  phrasing_ops: 1
  slug: mcpgate-robots-txt-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Services API from mcpgate — 2 operation(s) for services.
  name: mcpgate Services API
  phrasing_intents:
  - id: services_status_endpoint_api_services_status_get
    intent: Check service status tiles
    question: Are the service status tiles on the admin page loading?
  - id: act_as_services_act_as_post
    intent: Run a tool call as a human
    question: Can I run a tool call as the human a reference resolves to?
  phrasing_ops: 2
  slug: mcpgate-services-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Setup API from mcpgate — 26 operation(s) for setup.
  name: mcpgate Setup API
  phrasing_intents:
  - id: setup_redirect_setup_get
    intent: Follow the setup wizard step
    question: Where should I go to continue the setup wizard?
  - id: setup_status_setup_status_get
    intent: Check setup status and readiness
    question: Is the setup wizard still on the branding step?
  - id: setup_welcome_setup_welcome_get
    intent: Welcome to a fresh install
    question: What do I see on a fresh install before logging in?
  - id: setup_branding_setup_branding_get
    intent: Set company branding
    question: How do I set the company logo and name in the wizard?
  - id: setup_branding_save_setup_branding_post
    intent: Save company branding
    question: How do I save the branding I entered?
  - id: setup_branding_place_setup_branding_place_get
    intent: Look up a place name for coordinates
    question: Can the setup wizard look up a place name from latitude and longitude?
  - id: setup_team_setup_team_get
    intent: Configure the team
    question: How do I set up the team in the wizard?
  - id: setup_team_save_setup_team_post
    intent: Save team configuration
    question: How do I save the team details I entered?
  phrasing_ops: 30
  slug: mcpgate-setup-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Slack API from mcpgate — 2 operation(s) for slack.
  name: mcpgate Slack API
  phrasing_intents:
  - id: slack_events_slack_events_post
    intent: Handle Slack events and DMs
    question: How do I verify my Slack Events URL during setup?
  - id: slack_interactive_slack_interactive_post
    intent: Handle interactive button clicks
    question: How do I confirm a write operation with an action button?
  phrasing_ops: 2
  slug: mcpgate-slack-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Status API from mcpgate — 1 operation(s) for status.
  name: mcpgate Status API
  phrasing_intents:
  - id: get_detailed_status_status_get
    intent: Get detailed system status
    question: Is the MCP server up and responding?
  phrasing_ops: 1
  slug: mcpgate-status-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The subscription API from mcpgate — 5 operation(s) for subscription.
  name: mcpgate Subscription API
  phrasing_intents:
  - id: get_public_key_admin_subscription_public_key_get
    intent: Get the active subscription public key
    question: What PEM public key should gateways use to verify subscription tokens?
  - id: issue_subscription_admin_subscription_issue_post
    intent: Issue a subscription to a customer
    question: How do I issue a subscription to a new customer?
  - id: list_subscriptions_admin_subscription_list_get
    intent: List subscriptions
    question: Which subscriptions are currently active?
  - id: get_subscription_admin_subscription__jti__get
    intent: Get a subscription
    question: How do I look up one subscription by its jti?
  - id: revoke_subscription_admin_subscription__jti__revoke_post
    intent: Revoke a subscription
    question: How do I revoke a customer's subscription?
  phrasing_ops: 5
  slug: mcpgate-subscription-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The subscription-gateway API from mcpgate — 2 operation(s) for subscription-gateway.
  name: mcpgate Subscription Gateway API
  phrasing_intents:
  - id: bind_subscription_subscription__jti__bind_post
    intent: Claim a subscription with an instance token
    question: How does a gateway claim a subscription it just registered?
  - id: refresh_subscription_subscription_refresh_get
    intent: Get a fresh JWT for a subscription
    question: How do I get a new JWT for my subscription?
  phrasing_ops: 2
  slug: mcpgate-subscription-gateway-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The support-admin API from mcpgate — 3 operation(s) for support-admin.
  name: mcpgate Support Admin API
  phrasing_intents:
  - id: list_active_admin_support_active_get
    intent: List live support sessions
    question: Which support sessions are still open right now?
  - id: list_sessions_admin_support_sessions_get
    intent: List all support sessions
    question: Can I see every support session ever recorded?
  - id: get_session_detail_admin_support_sessions__session_id__get
    intent: Get a support session's detail
    question: What did the agent and customer say in a specific support session?
  phrasing_ops: 3
  slug: mcpgate-support-admin-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Support API from mcpgate — 1 operation(s) for support.
  name: mcpgate Support API
  phrasing_intents:
  - id: signed_dispatch_api_support__action__post
    intent: Send a signed dispatch to the support API
    question: How do I dispatch a signed action to the support API?
  phrasing_ops: 1
  slug: mcpgate-support-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The support-gateway API from mcpgate — 10 operation(s) for support-gateway.
  name: mcpgate Support Gateway API
  phrasing_intents:
  - id: enroll_support_enroll_post
    intent: Enroll a new support gateway
    question: How does a new gateway sign up for support?
  - id: start_session_support_sessions_post
    intent: Start a support session
    question: How do I start a support session for a customer?
  - id: end_session_support_sessions__session_id__delete
    intent: End a support session
    question: How does a customer end a support session?
  - id: extend_session_support_sessions__session_id__extend_post
    intent: Extend a support session
    question: Can I extend a support session by a set number of minutes?
  - id: close_session_from_gateway_support_sessions__session_id__close_post
    intent: Close a support session from the gateway
    question: How does the gateway end a support session after idle time?
  - id: send_message_from_customer_support_messages_post
    intent: Send a message from the customer to support
    question: How does a customer send a message to support?
  - id: list_messages_for_customer_support_messages_get
    intent: List staff messages for a customer
    question: What staff messages has my customer not seen yet?
  - id: mark_staff_messages_read_by_customer_support_messages_read_post
    intent: Mark staff messages as read
    question: How does a customer mark staff replies as read?
  phrasing_ops: 11
  slug: mcpgate-support-gateway-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Tokens API from mcpgate — 1 operation(s) for tokens.
  name: mcpgate Tokens API
  phrasing_intents:
  - id: revoke_token_api_tokens__token_id__delete
    intent: Revoke an MCP or ChatGPT token
    question: How do I revoke a leaked MCP token?
  phrasing_ops: 1
  slug: mcpgate-tokens-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Tools API from mcpgate — 9 operation(s) for tools.
  name: mcpgate Tools API
  phrasing_intents:
  - id: call_tool_tools_call_post
    intent: Call a tool directly
    question: How do I run a tool by name and arguments in one call?
  - id: list_tools_tools_list_get
    intent: List tools available to me
    question: Which tools can I invoke with my current role?
  - id: execute_tool_async_v1_tools_execute_async_post
    intent: Start a tool run in the background
    question: How do I kick off a tool in the background and get a task ID back instead of waiting?
  - id: get_task_status_v1_tools_status__task_id__get
    intent: Check an async tool task's status
    question: Has my async tool task finished yet?
  - id: get_storage_stats_endpoint_v1_tools_stats_get
    intent: Get storage stats for tool tasks
    question: How many tool tasks are in storage right now?
  - id: agent_tools_list_v1_tools_get
    intent: List tools via the Agent API
    question: Which tools does the Agent API list for my OAuth token?
  - id: agent_tools_execute_v1_tools_execute_get
    intent: Execute a tool via the Agent API (GET)
    question: Can I execute a tool with the Agent API using query parameters?
  - id: agent_tools_execute_v1_tools_execute_post
    intent: Execute a tool via the Agent API (POST)
    question: Can I send tool arguments in a JSON body to the Agent API?
  phrasing_ops: 10
  slug: mcpgate-tools-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Transfers API from mcpgate — 2 operation(s) for transfers.
  name: mcpgate Transfers API
  phrasing_intents:
  - id: transfer_download_endpoint_api_v1_transfers__transfer_id__download_get
    intent: Download a file transfer
    question: How do I download a file that was sent in a transfer?
  - id: transfer_upload_endpoint_api_v1_transfers__transfer_id__upload_put
    intent: Upload a file to a transfer
    question: How do I upload a file into a transfer?
  phrasing_ops: 2
  slug: mcpgate-transfers-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Webhooks API from mcpgate — 7 operation(s) for webhooks.
  name: mcpgate Webhooks API
  slug: mcpgate-webhooks-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Webmcp API from mcpgate — 2 operation(s) for webmcp.
  name: mcpgate Webmcp API
  phrasing_intents:
  - id: webmcp_manifest_endpoint_api_v1_webmcp_manifest_get
    intent: List curated tools
    question: Which curated tools can I call through Webmcp?
  - id: webmcp_call_endpoint_api_v1_webmcp_call__tool_name__post
    intent: Execute a curated Webmcp tool by name
    question: How do I run one of the curated tools through Webmcp by its name?
  phrasing_ops: 2
  slug: mcpgate-webmcp-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The .well Known API from mcpgate — 11 operation(s) for .well known.
  name: mcpgate .well Known API
  phrasing_intents:
  - id: oauth_authorization_server__well_known_oauth_authorization_server_get
    intent: Get OAuth authorization server metadata
    question: Where does a relying party find the OAuth authorization server metadata for my MCP server?
  - id: openid_configuration__well_known_openid_configuration_get
    intent: Get OpenID Connect discovery metadata
    question: Where can a relying party discover the OpenID UserInfo endpoint?
  - id: openid_jwks__well_known_jwks_json_get
    intent: Get the server's JWKS
    question: Where can a relying party fetch the public keys for verifying ID tokens?
  - id: oauth_authorization_server_sse__well_known_oauth_authorization_server_sse_get
    intent: Get OAuth metadata for the SSE endpoint
    question: Where is the authorization server metadata for the server-sent events endpoint?
  - id: oauth_authorization_server_mcp__well_known_oauth_authorization_server_mcp_get
    intent: Get OAuth metadata for the MCP endpoint
    question: Where is the authorization server metadata for the MCP endpoint?
  - id: oauth_protected_resource__well_known_oauth_protected_resource_get
    intent: Get OAuth protected resource metadata
    question: Where is the protected resource metadata for the default resource path?
  - id: oauth_protected_resource_sse__well_known_oauth_protected_resource_sse_get
    intent: Get OAuth protected resource metadata for SSE
    question: Where is the protected resource metadata for the SSE endpoint?
  - id: client_vault_resolve__well_known_client_vault_mcp_post
    intent: Resolve a vault reference
    question: How does a client fetch a value from its own vault?
  phrasing_ops: 11
  slug: mcpgate-well-known-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The Whoami API from mcpgate — 1 operation(s) for whoami.
  name: mcpgate Whoami API
  phrasing_intents:
  - id: agent_whoami_whoami_get
    intent: Discover the server identity and capabilities
    question: What does the server identify itself as and what capabilities does it advertise?
  phrasing_ops: 1
  slug: mcpgate-whoami-api
- baseURL: https://api.mcpgate.de
  baseurl_source: declared
  description: The User Info API from mcpgate — 1 operation(s) for user info.
  name: mcpgate User Info API
  phrasing_intents:
  - id: _userinfo_userinfo_get
    intent: Get the user behind an MCP bearer token
    question: Who does this MCP bearer token belong to?
  - id: _userinfo_userinfo_post
    intent: Post a request for MCP userinfo
    question: Is there a POST form of MCP userinfo?
  phrasing_ops: 2
  slug: mcpgate-user-info-api
artifact_total: 60
common:
- group: other
  href: https://artifacts.apis.io/mcpgate/capabilities/mcpgate-capability-edges.yml
  title: mcpgate Business Capability Map
  type: CapabilityMap
  url: capabilities/mcpgate-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mcpgate/agentic-access/mcpgate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mcpgate-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mcpgate/plans/mcpgate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcpgate-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mcpgate/rules/mcpgate-rules.yml
  title: ''
  type: Spectral
  url: rules/mcpgate-rules.yml
- group: design
  href: https://artifacts.apis.io/mcpgate/json-ld/mcpgate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mcpgate-context.jsonld
- group: design
  href: https://artifacts.apis.io/mcpgate/vocabulary/mcpgate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcpgate-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mcpgate/data-model/mcpgate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mcpgate-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mcpgate/changelog/mcpgate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mcpgate-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://mcpgate.de/security/
- group: auth
  href: https://artifacts.apis.io/mcpgate/authentication/mcpgate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mcpgate-authentication.yml
- group: design
  href: https://artifacts.apis.io/mcpgate/errors/mcpgate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mcpgate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mcpgate/conformance/mcpgate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcpgate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcpgate/llms/mcpgate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcpgate-llms.txt
- group: auth
  href: https://artifacts.apis.io/mcpgate/well-known/mcpgate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mcpgate-security.txt
- group: agent
  href: https://artifacts.apis.io/mcpgate/well-known/mcpgate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcpgate-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcpgate/hosts/mcpgate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcpgate-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://mcpgate.de/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://mcpgate.de/changelog/
- group: auth
  href: https://artifacts.apis.io/mcpgate/security/mcpgate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mcpgate-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mcpgate/security/mcpgate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mcpgate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mcpgate/security/mcpgate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpgate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcpgate.de/
- group: docs
  title: ''
  type: Documentation
  url: https://mcpgate.de/docs/
- group: company
  title: ''
  type: Blog
  url: https://mcpgate.de/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://mcpgate.de/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://mcpgate.de/docs/quickstart/
- group: docs
  title: ''
  type: APIReference
  url: https://mcpgate.de/docs/api/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcpgate.de/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcpgate.de/privacy/
- group: commercial
  href: https://artifacts.apis.io/mcpgate/terms/mcpgate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mcpgate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mcpgate/privacy/mcpgate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mcpgate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mcpgate/eligibility/mcpgate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mcpgate-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mcpgate/data-license/mcpgate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mcpgate-data-license.yml
created: '2026-10-18'
description: mcpgate provides a self‑hosted MCP (Machine‑Control‑Protocol) gateway that connects AI models to enterprise tools. It enables secure, audited interactions between large language models like Claude, ChatGPT, Gemini and internal systems such as Jira, Grafana, Slack, and custom APIs. The platform offers pseudonymized data handling, AES‑256 encryption, optional Cloud KMS, and a unified endpoint for multiple AI providers, aiming to boost productivity while maintaining strict security and compliance.
finops:
- has_sources: true
  method: derived
  name: mcpgate Finops
  primary_unit: subscription
  service_category: ''
  slug: mcpgate-finops
  template: false
image: https://mcpgate.de/og/mcpgate-50.jpg
json_schemas:
- name: ActiveCustomersResponse
  property_count: 1
  slug: mcpgate-active-customers-response
- name: CustomerUpdate
  property_count: 6
  slug: mcpgate-customer-update
- name: IssueRequest
  property_count: 6
  slug: mcpgate-issue-request
- name: MessageOut
  property_count: 8
  slug: mcpgate-message-out
- name: RefreshResponse
  property_count: 7
  slug: mcpgate-refresh-response
- name: ReportRequest
  property_count: 7
  slug: mcpgate-report-request
- name: SubscriptionRow
  property_count: 12
  slug: mcpgate-subscription-row
- name: ToolCallRequest
  property_count: 2
  slug: mcpgate-tool-call-request
jsonld:
- class_count: 44
  name: Mcpgate Context
  property_count: 93
  slug: mcpgate-context
layout: provider
modified: '2026-10-18'
name: mcpgate
nav: Providers
network: true
overview: 'mcpgate publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Admin API, AI Gateway MCP Server API, Auth API, and 40 more. Tagged areas include Company, Artificial Intelligence, Integration, Security, and Automation.


  The mcpgate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  mcpgate''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, getting-started guide, API reference, and 26 more developer resources.'
plans:
- name: mcpgate Plans Pricing
  plan_count: 3
  slug: mcpgate-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: mcpgate API Rules
  rule_count: 43
  severity_counts:
    error: 30
    hint: 0
    info: 5
    warn: 8
  slug: mcpgate-rules
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.13
  coverage:
    artifact_dirs: 37
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 53.3
    developer_ergonomics: 41.9
    discoverability: 83.9
    operational_transparency: 23.8
  previous_composite: 58.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 43
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/mcpgate/mcpgate-2026-11-03T135404.png
security:
- kind: authentication
  name: mcpgate Authentication
  slug: mcpgate-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: mcpgate Domain Security
  slug: mcpgate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: mcpgate Vulnerability Disclosure
  slug: mcpgate-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: mcpgate Trust Center
  slug: mcpgate-trust-center
  summary_line: ISO 27001, GDPR
slug: mcpgate
tags:
- Company
- Artificial Intelligence
- Integration
- Security
- Automation
website: https://mcpgate.de/
---
