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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 169
  human_in_the_loop: 19
  name: sealgate-ai Agentic Access
  operation_count: 318
  slug: sealgate-ai-agentic-access
  summary_line: 318 operations · 169 acting · 19 human-in-the-loop
api_count: 2
apis:
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: Roles, role assignments, and enablement scoping.
  name: sealgate-ai Access Control API
  phrasing_intents:
  - id: listRoles
    intent: List roles and user assignments
    question: Which roles exist in my domain and who holds each?
  - id: createRole
    intent: Create a role
    question: How do I create a new role like data analyst?
  - id: update_role_api_v1_access_control_roles_definitions_put
    intent: Update a role definition
    question: How do I change the description of an existing role?
  - id: accessControlSummary
    intent: Get role and override counts
    question: How many roles and enablement overrides exist in my domain?
  - id: delete_role_api_v1_access_control_roles_definitions__role__delete
    intent: Delete a role
    question: How do I delete a role I no longer use?
  - id: reorder_roles_api_v1_access_control_roles_definitions_reorder_put
    intent: Renumber role priorities
    question: How do I change which role has the highest priority?
  - id: assign_role_api_v1_access_control_roles_assignments_post
    intent: Assign a role to a user
    question: How do I give a user a role?
  - id: remove_role_assignment_api_v1_access_control_roles_assignments__user_id__delete
    intent: Remove a role assignment
    question: How do I take a role away from a user?
  phrasing_ops: 14
  slug: sealgate-ai-access-control-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Add Mcp API from sealgate-ai — 1 operation(s) for add mcp.
  name: sealgate-ai Add Mcp API
  phrasing_intents:
  - id: _serve_entry_add_mcp_get
    intent: Open the MCP add entry page
    question: Where do I go to add an MCP server?
  phrasing_ops: 1
  slug: sealgate-ai-add-mcp-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Add To Edison API from sealgate-ai — 1 operation(s) for add to edison.
  name: sealgate-ai Add To Edison API
  phrasing_intents:
  - id: _serve_entry_add_to_edison_get
    intent: Serve the Add to Edison button
    question: Where is the Add to Edison button hosted?
  phrasing_ops: 1
  slug: sealgate-ai-add-to-edison-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Admin API from sealgate-ai — 5 operation(s) for admin.
  name: sealgate-ai Admin API
  phrasing_intents:
  - id: list_all_requests_api_v1_admin_mcp_requests_get
    intent: List MCP server requests
    question: Which MCP server requests are waiting for approval?
  - id: approve_request_api_v1_admin_mcp_requests__request_id__approve_post
    intent: Approve one MCP server request
    question: How do I approve a single MCP server request?
  - id: approve_all_requests_api_v1_admin_mcp_requests_approve_all_post
    intent: Bulk-approve pending MCP requests
    question: How do I approve all pending MCP server requests in one go?
  - id: reject_request_api_v1_admin_mcp_requests__request_id__reject_post
    intent: Reject one MCP server request
    question: How do I reject an MCP server request?
  - id: validate_request_api_v1_admin_mcp_requests__request_id__validate_post
    intent: Validate an MCP server request before approving
    question: How can I test an MCP server request before approving it?
  phrasing_ops: 5
  slug: sealgate-ai-admin-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Admin Chat API from sealgate-ai — 6 operation(s) for admin chat.
  name: sealgate-ai Admin Chat API
  phrasing_intents:
  - id: admin_chat_api_v1_admin_chat_post
    intent: Chat with the admin assistant
    question: How do I send a message to the admin assistant?
  - id: admin_chat_preview_api_v1_admin_chat_preview_post
    intent: Preview a proposed admin change
    question: What would happen if I applied a proposed role update?
  - id: admin_chat_skills_api_v1_admin_chat_skills_get
    intent: List admin assistant skills
    question: Which skills are saved for the admin assistant?
  - id: admin_chat_status_api_v1_admin_chat_status_get
    intent: Get admin assistant status
    question: Is the admin assistant available?
  - id: list_conversations_api_v1_admin_chat_conversations_get
    intent: List admin assistant conversations
    question: What conversations has the admin assistant had?
  - id: get_conversation_api_v1_admin_chat_conversations__conversation_id__get
    intent: Get an admin assistant conversation
    question: How do I read one admin assistant conversation?
  - id: save_conversation_api_v1_admin_chat_conversations__conversation_id__put
    intent: Save or rename an admin assistant conversation
    question: How do I save a transcript from the admin assistant?
  - id: delete_conversation_api_v1_admin_chat_conversations__conversation_id__delete
    intent: Delete an admin assistant conversation
    question: How do I delete an admin assistant conversation?
  phrasing_ops: 8
  slug: sealgate-ai-admin-chat-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: Register and manage AI agents.
  name: sealgate-ai Agents API
  phrasing_intents:
  - id: listAgents
    intent: List registered agents
    question: Which agents are registered in my domain?
  - id: createAgent
    intent: Register a new agent
    question: How do I register a new agent?
  - id: update_agent_api_v1_agents__agent_name__patch
    intent: Archive or restore an agent
    question: How do I archive an agent?
  - id: delete_agent_api_v1_agents__agent_name__delete
    intent: Delete an agent
    question: How do I delete an agent by name?
  phrasing_ops: 4
  slug: sealgate-ai-agents-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: Enable, disable, and re-role API keys.
  name: sealgate-ai API Keys API
  phrasing_intents:
  - id: updateApiKeyStatus
    intent: Enable or disable an API key
    question: How do I deactivate a leaked API key?
  - id: updateApiKeyRole
    intent: Change an API key's role
    question: How do I promote a user key to admin?
  phrasing_ops: 2
  slug: sealgate-ai-api-keys-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The app API from sealgate-ai — 2 operation(s) for app.
  name: sealgate-ai App API
  phrasing_intents:
  - id: release_channel_api_v1_app_release_channel_get
    intent: Report the desktop release channel
    question: Which release channel is the desktop app on?
  - id: deploy_info_api_v1_app_deploy_info_get
    intent: Report the non-production environment label
    question: What non-production environment label is the app deployed to?
  phrasing_ops: 2
  slug: sealgate-ai-app-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: Review and resolve gated (lethal-trifecta and policy) approval requests.
  name: sealgate-ai Approvals API
  phrasing_intents:
  - id: listApprovals
    intent: List gated approval requests
    question: Which blocked actions are waiting on my approval?
  - id: approveRequest
    intent: Approve a gated action
    question: How do I approve a blocked action that needs a gate?
  - id: denyRequest
    intent: Deny a gated action
    question: Can I deny a blocked action and explain why?
  - id: approve_or_deny_action_api_v1_approvals_action_post
    intent: Approve or deny a session action
    question: Can I approve a tool or prompt for the rest of my session?
  phrasing_ops: 4
  slug: sealgate-ai-approvals-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The auth-functions API from sealgate-ai — 9 operation(s) for auth-functions.
  name: sealgate-ai Auth Functions API
  phrasing_intents:
  - id: get_api_key_functions_v1_get_api_key_get
    intent: Get a gateway API key
    question: How do I get a gateway API key that lets my app talk to SealGate services?
  - id: invite_user_functions_v1_invite_user_post
    intent: Invite a user to an org
    question: How do I invite a new user to my org?
  - id: list_memberships_functions_v1_memberships_get
    intent: List my org memberships
    question: Which organizations does my account belong to?
  - id: accept_invite_functions_v1_memberships__org_id__accept_post
    intent: Accept an org invite
    question: How do I accept an invitation to join an organization?
  - id: make_main_org_functions_v1_memberships__org_id__main_put
    intent: Make an org my main org
    question: How do I make a particular org my main org?
  - id: decline_invite_functions_v1_memberships__org_id__decline_post
    intent: Decline an org invite
    question: How do I turn down an invitation to join an organization?
  - id: leave_org_functions_v1_memberships__org_id__delete
    intent: Leave an organization
    question: How do I leave an organization I no longer work with?
  - id: join_org_functions_v1_memberships_join_post
    intent: Ask to join an organization
    question: How do I request to join another organization?
  phrasing_ops: 9
  slug: sealgate-ai-auth-functions-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The auth-public API from sealgate-ai — 1 operation(s) for auth-public.
  name: sealgate-ai Auth Public API
  phrasing_intents:
  - id: check_user_exists_api_v1_auth_user_exists_get
    intent: Check whether a user exists
    question: Does a user with this email already exist?
  phrasing_ops: 1
  slug: sealgate-ai-auth-public-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Billing API from sealgate-ai — 19 operation(s) for billing.
  name: sealgate-ai Billing API
  phrasing_intents:
  - id: get_balance_api_v1_billing_balance_get
    intent: Get the organisation's balance and usage
    question: How much does my organisation owe right now?
  - id: get_rates_api_v1_billing_rates_get
    intent: Get the current metered action rates
    question: What does each metered action cost right now?
  - id: set_retention_api_v1_billing_retention_put
    intent: Set how long usage detail is kept
    question: How long does per-call usage detail stay in the database?
  - id: set_cap_api_v1_billing_caps_put
    intent: Set a member's spend ceiling
    question: How do I cap how much one member can spend?
  - id: clear_cap_api_v1_billing_caps__user_id__delete
    intent: Remove one member's spend ceiling
    question: How do I take a ceiling away from one member?
  - id: get_purchases_api_v1_billing_purchases_get
    intent: List what the organisation has bought
    question: What has my organisation paid for in the past?
  - id: create_checkout_api_v1_billing_checkout_post
    intent: Buy a credit pack
    question: How do I buy a pack of credits for my organisation?
  - id: redeem_code_api_v1_billing_codes_redeem_post
    intent: Redeem a referral or promo code
    question: How do I redeem a referral code to get credits?
  phrasing_ops: 19
  slug: sealgate-ai-billing-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Cache API from sealgate-ai — 1 operation(s) for cache.
  name: sealgate-ai Cache API
  phrasing_intents:
  - id: refresh_users_cache_api_v1_cache_users_refresh_post
    intent: Refresh the users and keys TTL cache
    question: How do I clear the users and keys TTL cache?
  phrasing_ops: 1
  slug: sealgate-ai-cache-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The client-installations API from sealgate-ai — 2 operation(s) for client-installations.
  name: sealgate-ai Client Installations API
  phrasing_intents:
  - id: list_client_installations_api_v1_user_client_installations_get
    intent: List my client installations
    question: Which client installations have I installed?
  - id: delete_client_installation_api_v1_user_client_installations__installation_id__delete
    intent: Revoke a client installation
    question: How do I revoke a client installation I no longer use?
  phrasing_ops: 2
  slug: sealgate-ai-client-installations-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The client-stdio API from sealgate-ai — 3 operation(s) for client-stdio.
  name: sealgate-ai Client Stdio API
  phrasing_intents:
  - id: list_mcp_requests_api_v1_client_mcp_requests_get
    intent: List my pending stdio requests
    question: Which stdio requests have I submitted that are still pending?
  - id: create_mcp_request_api_v1_client_mcp_requests_post
    intent: Submit a stdio request for human approval
    question: How do I send a command to an stdio server that needs human approval?
  - id: withdraw_mcp_request_api_v1_client_mcp_requests__name__delete
    intent: Withdraw a pending stdio request
    question: Can I cancel a stdio request I submitted but it hasn't reached the server yet?
  - id: list_servers_api_v1_client_servers_get
    intent: List stdio servers bound to my device
    question: Which stdio servers can my exact device row reach?
  phrasing_ops: 4
  slug: sealgate-ai-client-stdio-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Config API from sealgate-ai — 3 operation(s) for config.
  name: sealgate-ai Config API
  phrasing_intents:
  - id: get_full_config_api_v1_config_get
    intent: Dump the full configuration
    question: How do I export every setting in my org's config?
  - id: update_app_settings_api_v1_config_settings_put
    intent: Update app-level settings
    question: How do I change the server or logging settings for the whole app?
  - id: get_siem_config_api_v1_config_siem_get
    intent: Get the SIEM configuration
    question: What SIEM settings does my org use?
  - id: update_siem_config_api_v1_config_siem_put
    intent: Update the SIEM configuration
    question: How do I change the SIEM settings for my org?
  phrasing_ops: 4
  slug: sealgate-ai-config-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The config-backup API from sealgate-ai — 4 operation(s) for config-backup.
  name: sealgate-ai Config Backup API
  phrasing_intents:
  - id: export_config_db_api_config_export_db_get
    intent: Export the full config database
    question: How do I back up all configuration tables to a SQLite file?
  - id: import_config_db_api_config_import_db_post
    intent: Import a config database backup
    question: How do I restore configuration tables from a SQLite backup?
  - id: export_sessions_db_api_config_export_sessions_db_get
    intent: Export the session history database
    question: Can I back up only the session history table?
  - id: import_sessions_db_api_config_import_sessions_db_post
    intent: Import a session history backup
    question: How do I restore session history from a SQLite file?
  phrasing_ops: 4
  slug: sealgate-ai-config-backup-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Config Perms API from sealgate-ai — 6 operation(s) for config perms.
  name: sealgate-ai Config Perms API
  phrasing_intents:
  - id: run_autoconfig_api_v1_config_perms_run_post
    intent: Generate AI permission flags for MCP tools
    question: How do I generate AI permission flags for my MCP server with the Jev model?
  - id: refine_autoconfig_api_v1_config_perms_refine_post
    intent: Re-classify MCP elements with user feedback
    question: How do I fix a tool or prompt that got the wrong permission flag?
  - id: get_autoconfig_cache_api_v1_config_perms_cache_get
    intent: Get autoconfig permission flags
    question: What permission flags did autoconfig generate for my server?
  - id: clear_autoconfig_cache_api_v1_config_perms_cache_delete
    intent: Clear the autoconfig permission cache
    question: How do I clear the cached autoconfig flags for a server?
  - id: list_pending_reviews_api_v1_config_perms_review_get
    intent: List auto-applied labels waiting for review
    question: Which auto-applied labels on my server still need a human review?
  - id: accept_auto_labels_api_v1_config_perms_review_accept_post
    intent: Mark auto-applied labels as reviewed
    question: How do I accept the auto-applied labels on my server?
  - id: dismiss_setup_card_api_v1_config_perms_review_dismiss_post
    intent: Dismiss the autoconfig setup card
    question: How do I dismiss the autoconfig setup card so it stops showing?
  phrasing_ops: 7
  slug: sealgate-ai-config-perms-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Dashboard API from sealgate-ai — 3 operation(s) for dashboard.
  name: sealgate-ai Dashboard API
  phrasing_intents:
  - id: _serve_entry_dashboard__path__get
    intent: Open the dashboard
    question: How do I open the SealGate dashboard?
  - id: get_filtered_sessions_db_api_dashboard_sessions_db_get
    intent: Download my sessions database
    question: How do I download a sessions.db file with only my sessions?
  - id: get_filtered_flows_db_api_dashboard_flows_db_get
    intent: Download my flows database
    question: How do I download a flows.db file with only my flows?
  phrasing_ops: 3
  slug: sealgate-ai-dashboard-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Demo API from sealgate-ai — 4 operation(s) for demo.
  name: sealgate-ai Demo API
  phrasing_intents:
  - id: seed_quarantine_request_api_v1_demo_seed_quarantine_post
    intent: Seed a demo quarantine request
    question: How do I kick off the onboarding walkthrough with a quarantined request?
  - id: finalize_quarantine_api_v1_demo_finalize_quarantine_post
    intent: Finalize the demo quarantine
    question: How do I mark the demo quarantine as finalized?
  - id: delete_shadow_connector_api_v1_demo_shadow_connector_delete
    intent: Delete demo shadow connector data
    question: How do I clear all demo shadow connector data?
  - id: demo_chat_api_v1_demo_chat_post
    intent: Send a message in the demo chat
    question: Can I send a chat message to the demo server?
  phrasing_ops: 4
  slug: sealgate-ai-demo-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Developers API from sealgate-ai — 2 operation(s) for developers.
  name: sealgate-ai Developers API
  phrasing_intents:
  - id: _serve_entry_developers_get
    intent: Open the developer portal
    question: Where is the developer portal hosted?
  - id: _serve_entry_developers__path__get
    intent: Open a developer portal page
    question: Can I open a specific developer portal page by path?
  phrasing_ops: 2
  slug: sealgate-ai-developers-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Device API from sealgate-ai — 1 operation(s) for device.
  name: sealgate-ai Device API
  phrasing_intents:
  - id: _serve_entry_device_get
    intent: Serve the device entry point
    question: What does the device endpoint return when I call it?
  phrasing_ops: 1
  slug: sealgate-ai-device-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The device-auth API from sealgate-ai — 6 operation(s) for device-auth.
  name: sealgate-ai Device Auth API
  phrasing_intents:
  - id: issue_device_code_api_v1_auth_device_code_post
    intent: Request a device code for human approval
    question: How does a new device get an approval code to log in?
  - id: redeem_device_code_api_v1_auth_device_token_post
    intent: Exchange an approved device code for a token
    question: How does a device turn an approved code into a bearer token?
  - id: get_device_request_api_v1_auth_device_requests__user_code__get
    intent: Look up a pending device grant
    question: Has the human approved my device grant yet?
  - id: approve_device_request_api_v1_auth_device_requests__user_code__approve_post
    intent: Approve a pending device grant
    question: How does a human approve a device login request?
  - id: deny_device_request_api_v1_auth_device_requests__user_code__deny_post
    intent: Deny a pending device grant
    question: Can I reject a device login request without creating a credential?
  - id: revoke_client_credential_api_v1_auth_device_revoke_post
    intent: Revoke a device client's credential
    question: How do I revoke a device client's bearer credential?
  phrasing_ops: 6
  slug: sealgate-ai-device-auth-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Devices API from sealgate-ai — 1 operation(s) for devices.
  name: sealgate-ai Devices API
  phrasing_intents:
  - id: set_device_scope_api_v1_devices__device_ref_id__scope_patch
    intent: Set a device's scope
    question: How do I make a device shared instead of personal?
  phrasing_ops: 1
  slug: sealgate-ai-devices-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The events API from sealgate-ai — 3 operation(s) for events.
  name: sealgate-ai Events API
  phrasing_intents:
  - id: sse_events_api_v1_events_get
    intent: Listen to real-time client events
    question: How do I get real-time tool call and approval events in my app?
  - id: dev_emit_server_log_api_v1_events_dev_server_log_post
    intent: Send a test server log event
    question: How do I test the dashboard's toast and bell without breaking my MCP server?
  - id: admin_logs_stream_api_v1_admin_logs_stream_get
    intent: Stream real-time server logs
    question: How do I see real-time server logs as an OWNER?
  phrasing_ops: 3
  slug: sealgate-ai-events-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Favicon.ico API from sealgate-ai — 1 operation(s) for favicon.ico.
  name: sealgate-ai Favicon.ico API
  phrasing_intents:
  - id: _serve_favicon_ico_get
    intent: Serve the site favicon
    question: Where do I get the favicon for my site?
  phrasing_ops: 1
  slug: sealgate-ai-favicon-ico-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The For API from sealgate-ai — 1 operation(s) for for.
  name: sealgate-ai For API
  phrasing_intents:
  - id: _serve_entry_for__path__get
    intent: Serve an entry from the API
    question: How do I fetch an entry from the API by path?
  phrasing_ops: 1
  slug: sealgate-ai-for-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Health API from sealgate-ai — 2 operation(s) for health.
  name: sealgate-ai Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check service health (minimal)
    question: Is the service up with only basic checks?
  - id: health_api_v1_health_get
    intent: Check service health (API v1)
    question: Can I check the service health through the v1 API?
  phrasing_ops: 2
  slug: sealgate-ai-health-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Insights API from sealgate-ai — 3 operation(s) for insights.
  name: sealgate-ai Insights API
  phrasing_intents:
  - id: get_latest_insights_api_v1_insights_latest_get
    intent: Get the latest security insights snapshot
    question: What is the most recent AI-generated security insights snapshot?
  - id: refresh_insights_api_v1_insights_refresh_post
    intent: Refresh the security insights
    question: How do I force a new security insights refresh?
  - id: get_session_security_insights_api_v1_insights_session_security_get
    intent: Get sessions flagged for security trifecta
    question: Which sessions were flagged for the security trifecta in the rolling window?
  phrasing_ops: 3
  slug: sealgate-ai-insights-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Instance API from sealgate-ai — 10 operation(s) for instance.
  name: sealgate-ai Instance API
  phrasing_intents:
  - id: list_instance_roles_api_v1_instance_roles_get
    intent: List accounts with instance roles
    question: Which accounts hold the Super-Owner instance role?
  - id: grant_instance_role_api_v1_instance_roles_post
    intent: Grant the Super-Owner instance role
    question: How do I make an existing user a Super-Owner of the instance?
  - id: revoke_instance_role_api_v1_instance_roles__user_id__delete
    intent: Revoke the Super-Owner instance role
    question: How do I remove the Super-Owner role from a user?
  - id: list_accounts_api_v1_instance_accounts_get
    intent: List accounts and their orgs
    question: Which accounts belong to which orgs in the instance?
  - id: delete_account_api_v1_instance_accounts__user_id__delete
    intent: Delete an account and its data
    question: How do I delete a user account and all its data?
  - id: list_orgs_api_v1_instance_orgs_get
    intent: List orgs with member counts
    question: Which orgs exist in the instance and how many members do they have?
  - id: create_org_api_v1_instance_orgs_post
    intent: Create an org and invite its first owner
    question: How do I create a new organisation and invite its first owner by email?
  - id: suspend_org_api_v1_instance_orgs__org_id__suspend_patch
    intent: Suspend an org
    question: How do I suspend an organisation so it can't call any tools?
  phrasing_ops: 12
  slug: sealgate-ai-instance-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Integrations API from sealgate-ai — 2 operation(s) for integrations.
  name: sealgate-ai Integrations API
  phrasing_intents:
  - id: slack_actions_api_v1_integrations_slack_actions_post
    intent: Handle Slack approval button actions
    question: How does my bot respond to approval buttons in a Slack message?
  - id: telegram_webhook_api_v1_integrations_telegram_webhook_post
    intent: Handle Telegram approval button callbacks
    question: How does my bot reply to approval buttons in a Telegram chat?
  phrasing_ops: 2
  slug: sealgate-ai-integrations-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The local-auth API from sealgate-ai — 2 operation(s) for local-auth.
  name: sealgate-ai Local Auth API
  phrasing_intents:
  - id: proxy_gotrue_auth_v1__path__put
    intent: Proxy GoTrue auth requests
    question: Can SealGate proxy a PUT to GoTrue's auth endpoints?
  - id: optionsAuthV1ByPath
    intent: Proxy GoTrue auth requests
    question: Can SealGate proxy an OPTIONS to GoTrue's auth endpoints?
  - id: getAuthV1ByPath
    intent: Proxy GoTrue auth requests
    question: How do I forward a GoTrue auth request through SealGate?
  - id: patchAuthV1ByPath
    intent: Proxy GoTrue auth requests
    question: Can SealGate proxy a PATCH to GoTrue's auth endpoints?
  - id: deleteAuthV1ByPath
    intent: Proxy GoTrue auth requests
    question: Can SealGate proxy a DELETE to GoTrue's auth endpoints?
  - id: postAuthV1ByPath
    intent: Proxy GoTrue auth requests
    question: Can SealGate proxy a POST to GoTrue's auth endpoints?
  - id: get_email_template_auth_email_templates__name__get
    intent: Get a bundled email template
    question: Can I read one of the bundled GoTrue email templates?
  phrasing_ops: 7
  slug: sealgate-ai-local-auth-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Login API from sealgate-ai — 1 operation(s) for login.
  name: sealgate-ai Login API
  phrasing_intents:
  - id: _serve_entry_login_get
    intent: Serve the login entry
    question: Where is the login entry served?
  phrasing_ops: 1
  slug: sealgate-ai-login-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Login Pwd API from sealgate-ai — 1 operation(s) for login pwd.
  name: sealgate-ai Login Pwd API
  phrasing_intents:
  - id: _serve_entry_login_pwd_get
    intent: Serve the login password page
    question: Where is the login password form served?
  phrasing_ops: 1
  slug: sealgate-ai-login-pwd-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Mcp API from sealgate-ai — 17 operation(s) for mcp.
  name: sealgate-ai MCP API
  phrasing_intents:
  - id: mcp_status_api_v1_mcp_status_get
    intent: Check MCP server status
    question: Are my configured MCP servers up and responding?
  - id: get_mounted_servers_api_v1_mcp_mounted_get
    intent: List mounted MCP servers
    question: Which MCP servers have I mounted?
  - id: reinitialize_all_api_v1_mcp_reinitialize_post
    intent: Reinitialize all MCP servers
    question: How do I reset every MCP server for all users at once?
  - id: reinitialize_user_api_v1_mcp_reinitialize_user_post
    intent: Reinitialize my MCP servers
    question: Can I reset the MCP servers for just my own user?
  - id: reset_mcp_api_v1_mcp_reset_post
    intent: Reset MCP state for an org
    question: How do I clear all MCP state for my organization?
  - id: get_tool_schemas_api_v1_mcp_tool_schemas_get
    intent: Get cached MCP tool schemas
    question: Where can I see the cached tool schemas for my MCP servers?
  - id: mount_server_api_v1_mcp_mount__server_name__post
    intent: Mount an MCP server
    question: How do I mount a new MCP server by name?
  - id: unmount_server_api_v1_mcp_mount__server_name__delete
    intent: Unmount an MCP server
    question: How do I unmount an MCP server I no longer use?
  phrasing_ops: 18
  slug: sealgate-ai-mcp-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Mcp Requests API from sealgate-ai — 2 operation(s) for mcp requests.
  name: sealgate-ai Mcp Requests API
  phrasing_intents:
  - id: list_my_requests_api_v1_mcp_requests_get
    intent: List my MCP server requests
    question: Which MCP server permission requests have I submitted?
  - id: create_request_api_v1_mcp_requests_post
    intent: Request permission for an MCP server
    question: How do I ask for permission to connect an MCP server?
  - id: withdraw_request_api_v1_mcp_requests__request_id__delete
    intent: Withdraw an MCP server request
    question: How do I cancel a pending MCP server request?
  phrasing_ops: 3
  slug: sealgate-ai-mcp-requests-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Oauth API from sealgate-ai — 1 operation(s) for oauth.
  name: sealgate-ai OAuth API
  phrasing_intents:
  - id: _serve_entry_oauth_consent_get
    intent: Serve the OAuth consent screen
    question: How does a user approve an OAuth consent request?
  phrasing_ops: 1
  slug: sealgate-ai-oauth-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The oauth-consent API from sealgate-ai — 4 operation(s) for oauth-consent.
  name: sealgate-ai OAUTH Consent API
  phrasing_intents:
  - id: get_authorization_api_v1_oauth_authorizations__authorization_id__get
    intent: Describe a pending OAuth authorization
    question: What does a pending OAuth authorization ask for?
  - id: decide_authorization_api_v1_oauth_authorizations__authorization_id__consent_post
    intent: Approve or deny an OAuth authorization
    question: How do I approve a pending OAuth request?
  - id: list_grants_api_v1_oauth_grants_get
    intent: List live OAuth grants
    question: Which agents am I connected to?
  - id: revoke_grant_api_v1_oauth_grants__grant_id__delete
    intent: Revoke an OAuth grant
    question: How do I disconnect an agent?
  phrasing_ops: 4
  slug: sealgate-ai-oauth-consent-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The OAuth encryption API from sealgate-ai — 1 operation(s) for oauth encryption.
  name: sealgate-ai OAuth encryption API
  phrasing_intents:
  - id: get_oauth_encryption_status_api_v1_admin_oauth_encryption_status_get
    intent: Get OAuth encryption status
    question: Is OAuth encryption enabled for my organization?
  phrasing_ops: 1
  slug: sealgate-ai-oauth-encryption-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The oauth-server API from sealgate-ai — 7 operation(s) for oauth-server.
  name: sealgate-ai OAUTH Server API
  phrasing_intents:
  - id: oauth_metadata__well_known_oauth_authorization_server_mcp_get
    intent: Get the MCP OAuth discovery document
    question: Where is the discovery document for my MCP OAuth server?
  - id: oauth_metadata__well_known_oauth_authorization_server_get
    intent: Get the standard OAuth discovery document
    question: What are the authorization server endpoints for my OAuth server?
  - id: oauth_metadata__well_known_oauth_protected_resource_mcp_get
    intent: Get the MCP protected resource discovery document
    question: Where is the discovery document for my protected resource?
  - id: authorize_oauth_authorize_get
    intent: Authorize an OAuth request
    question: How do I hand the browser over to consent?
  - id: token_oauth_token_post
    intent: Exchange a code for tokens
    question: How do I exchange an authorization code for tokens?
  - id: register_oauth_register_post
    intent: Register an OAuth client dynamically
    question: How do I register an OAuth client dynamically?
  - id: revoke_oauth_revoke_post
    intent: Revoke an OAuth token
    question: How do I revoke an access token?
  phrasing_ops: 7
  slug: sealgate-ai-oauth-server-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: Trifecta event summaries and the audit log.
  name: sealgate-ai Observability API
  phrasing_intents:
  - id: getTrifectaSummary
    intent: Summarize lethal trifecta events
    question: How many lethal trifecta events happened in the last 24 hours?
  - id: listTrifectaEvents
    intent: List lethal trifecta events
    question: Which lethal trifecta events happened across my account?
  - id: listAuditLog
    intent: List audit log entries
    question: Who changed the billing settings in my account?
  phrasing_ops: 3
  slug: sealgate-ai-observability-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Org API from sealgate-ai — 5 operation(s) for org.
  name: sealgate-ai Org API
  phrasing_intents:
  - id: transfer_ownership_api_v1_org_transfer_ownership_post
    intent: Make another member the owner
    question: How do I hand over ownership of my org to a teammate?
  - id: delete_own_org_api_v1_org_delete
    intent: Delete my own org
    question: Can an owner delete their own org and keep their account?
  - id: get_org_provisioning_api_v1_org_provisioning_get
    intent: Get the org's provisioner and tokens
    question: Who provisioned this org and what live tokens does it have?
  - id: delete_org_provisioner_api_v1_org_provisioner_delete
    intent: Remove the org's provisioner
    question: Can I revoke the provisioner's org tokens?
  - id: put_billing_contact_api_v1_org_billing_contact_put
    intent: Name the org's billing contact
    question: How do I set who gets billed for the org?
  phrasing_ops: 5
  slug: sealgate-ai-org-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Permissions API from sealgate-ai — 4 operation(s) for permissions.
  name: sealgate-ai Permissions API
  phrasing_intents:
  - id: get_tool_permissions_api_v1_permissions_tool_get
    intent: List tool permissions
    question: Which tools can my users access in this domain?
  - id: update_tool_permissions_api_v1_permissions_tool_post
    intent: Update tool permissions
    question: How do I grant a user access to a specific tool?
  - id: get_resource_permissions_api_v1_permissions_resource_get
    intent: List resource permissions
    question: Which resources can my users access?
  - id: update_resource_permissions_api_v1_permissions_resource_post
    intent: Update resource permissions
    question: How do I control access to specific resources?
  - id: get_prompt_permissions_api_v1_permissions_prompt_get
    intent: List prompt permissions
    question: Which prompts can my users access?
  - id: update_prompt_permissions_api_v1_permissions_prompt_post
    intent: Update prompt permissions
    question: How do I control who can use certain prompts?
  - id: delete_permission_api_v1_permissions_delete
    intent: Revoke a permission
    question: How do I revoke a user's access to a tool or prompt?
  phrasing_ops: 7
  slug: sealgate-ai-permissions-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: CEL-based deterministic policy rules for agent tool calls.
  name: sealgate-ai Policies API
  phrasing_intents:
  - id: listPolicies
    intent: List CEL-based policy rules
    question: Which CEL policy rules are defined in my organization?
  - id: createPolicy
    intent: Create a CEL-based policy rule
    question: How do I create a policy rule that blocks requests that don't match a CEL expression?
  - id: policyOverview
    intent: Get policy rule statistics
    question: How many policy rules are in each phase or action type?
  - id: deletePolicy
    intent: Delete a policy rule
    question: How do I remove a policy rule I no longer need?
  - id: update_policy_api_v1_policies__rule_id__put
    intent: Update a policy rule
    question: Can I change the CEL expression of an existing policy rule?
  - id: test_policy_api_v1_policies__rule_id__test_post
    intent: Test a policy rule against sample data
    question: How do I test a policy rule against sample evaluation data before deploying it?
  - id: evaluate_rule_api_v1_policies_evaluate_post
    intent: Dry-run a full policy rule against a context
    question: How do I dry-run a complete rule object I haven't saved yet against a principal, resource and tool?
  phrasing_ops: 7
  slug: sealgate-ai-policies-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The public API from sealgate-ai — 12 operation(s) for public.
  name: sealgate-ai Public API
  phrasing_intents:
  - id: create_org
    intent: Create an organization
    question: How do I create a new organization?
  - id: list_orgs
    intent: List the organizations I manage
    question: Which organizations has my account provisioned or admined?
  - id: get_org
    intent: Get an organization's details
    question: What is the suspension state and billing contact of one org?
  - id: create_org_token
    intent: Create an org token
    question: How do I mint a token for an organization I manage?
  - id: revoke_org_token
    intent: Revoke an org token
    question: How do I revoke a token I created for an organization?
  - id: get_credit_pool
    intent: Check the credit pool
    question: How many credits does my account hold to distribute?
  - id: get_org_credits
    intent: Get an org's credit balance
    question: How many credits does a particular organization have?
  - id: send_org_credits
    intent: Send credits to an organization
    question: How do I hand credits from my pool to an organization I provisioned?
  phrasing_ops: 15
  slug: sealgate-ai-public-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The R API from sealgate-ai — 1 operation(s) for r.
  name: sealgate-ai R API
  phrasing_intents:
  - id: _serve_entry_r__path__get
    intent: Serve an R entry
    question: How do I fetch an entry from the R server?
  phrasing_ops: 1
  slug: sealgate-ai-r-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Reset Password API from sealgate-ai — 1 operation(s) for reset password.
  name: sealgate-ai Reset Password API
  phrasing_intents:
  - id: _serve_entry_reset_password_get
    intent: Serve the password reset page
    question: Where is the password reset form hosted?
  phrasing_ops: 1
  slug: sealgate-ai-reset-password-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The SealGate API from sealgate-ai — 1 operation(s) for sealgate.
  name: sealgate-ai Seal Gate API
  phrasing_intents:
  - id: _root_redirect__get
    intent: Redirect to the API root
    question: Where is the root of the Seal Gate API?
  phrasing_ops: 1
  slug: sealgate-ai-sealgate-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Server API from sealgate-ai — 1 operation(s) for server.
  name: sealgate-ai Server API
  phrasing_intents:
  - id: get_interface_locking_status_api_v1_server__name__interface_locking_get
    intent: Check interface locking on a server
    question: Is interface locking turned on for a server?
  - id: set_interface_locking_status_api_v1_server__name__interface_locking_put
    intent: Turn interface locking on or off
    question: How do I lock or unlock a server's interfaces?
  phrasing_ops: 2
  slug: sealgate-ai-server-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Server Metrics API from sealgate-ai — 1 operation(s) for server metrics.
  name: sealgate-ai Server Metrics API
  phrasing_intents:
  - id: get_server_metrics_api_v1_server_metrics_get
    intent: Get server metrics
    question: How many MCP requests has my server handled in the last 30 days?
  phrasing_ops: 1
  slug: sealgate-ai-server-metrics-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: Manage connected MCP servers and their configuration.
  name: sealgate-ai Servers API
  phrasing_intents:
  - id: listServers
    intent: List MCP servers
    question: Which MCP servers are registered for my account?
  - id: createServer
    intent: Register a new MCP server
    question: How do I register a new MCP server to run my tools?
  - id: getServer
    intent: Get an MCP server
    question: What command and environment does a given MCP server use?
  - id: updateServer
    intent: Update an MCP server
    question: How do I change the command or environment of an existing MCP server?
  - id: deleteServer
    intent: Delete an MCP server
    question: How do I remove an MCP server I no longer use?
  - id: list_server_fingerprints_api_v1_servers_fingerprints_get
    intent: List server fingerprints
    question: Which servers have registered fingerprints in my org?
  - id: search_server_elements_api_v1_servers_elements_search_get
    intent: Search a server's tools, resources and prompts
    question: Which server tools, resources or prompts match a keyword?
  - id: get_server_element_api_v1_servers__name__elements__element__get
    intent: Get one server element
    question: What does a specific tool or resource on a server look like?
  phrasing_ops: 12
  slug: sealgate-ai-servers-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Service Tokens API from sealgate-ai — 4 operation(s) for service tokens.
  name: sealgate-ai Service Tokens API
  phrasing_intents:
  - id: create_account_token_api_v1_service_tokens_account_post
    intent: Mint a token for the calling account
    question: How do I mint a service token for my own account?
  - id: create_org_token_api_v1_service_tokens_org_post
    intent: Mint a token for the calling org
    question: How do I mint an org token for my organization?
  - id: list_tokens_api_v1_service_tokens_get
    intent: List account and org tokens
    question: Which service tokens does my account have?
  - id: patch_token_api_v1_service_tokens__token_id__patch
    intent: Rename or change a token's scopes
    question: Can I rename a live service token?
  - id: delete_token_api_v1_service_tokens__token_id__delete
    intent: Revoke a service token
    question: How do I revoke a stolen service token?
  phrasing_ops: 5
  slug: sealgate-ai-service-tokens-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: Inspect agent sessions, tool-call history, and risk analysis.
  name: sealgate-ai Sessions API
  phrasing_intents:
  - id: listSessions
    intent: List agent sessions
    question: Which agent sessions has a user had?
  - id: getSession
    intent: Get an agent session
    question: What did an agent do in a session?
  - id: endSession
    intent: End an agent session
    question: How do I end an agent session that's still active?
  - id: get_session_daily_stats_api_v1_sessions_daily_stats_get
    intent: Get daily session counts
    question: How many agent sessions did each user have each day?
  phrasing_ops: 4
  slug: sealgate-ai-sessions-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Signup Templates API from sealgate-ai — 2 operation(s) for signup templates.
  name: sealgate-ai Signup Templates API
  phrasing_intents:
  - id: get_template_api_v1_signup_templates__slug__get
    intent: Get a signup template
    question: How do I resolve a signup template by slug?
  - id: preflight_local_install_api_v1_signup_templates__slug__preflight_get
    intent: Check a template's local install path
    question: Is the local install path for a template available?
  phrasing_ops: 2
  slug: sealgate-ai-signup-templates-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Slack Invite API from sealgate-ai — 2 operation(s) for slack invite.
  name: sealgate-ai Slack Invite API
  phrasing_intents:
  - id: get_slack_invite_api_v1_slack_invite_get
    intent: Get the suggested Slack channel name
    question: What Slack channel name does SealGate suggest for my org?
  - id: request_slack_invite_api_v1_slack_invite_request_post
    intent: Request a Slack Connect invite
    question: How do I get a Slack Connect invite for my org?
  phrasing_ops: 2
  slug: sealgate-ai-slack-invite-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Start API from sealgate-ai — 1 operation(s) for start.
  name: sealgate-ai Start API
  phrasing_intents:
  - id: _serve_entry_start__path__get
    intent: Serve the start page
    question: How do I open the SealGate start page?
  phrasing_ops: 1
  slug: sealgate-ai-start-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Stdio Tunnel API from sealgate-ai — 5 operation(s) for stdio tunnel.
  name: sealgate-ai Stdio Tunnel API
  phrasing_intents:
  - id: list_leases_api_v1_stdio_tunnel_leases_get
    intent: List exclusive-server leases
    question: Which exclusive-server leases are still active in my org?
  - id: release_lease_api_v1_stdio_tunnel_leases_release_post
    intent: Release a stdio tunnel lease
    question: How do I free up a stdio tunnel server I no longer need?
  - id: list_devices_api_v1_devices_get
    intent: List devices in the org
    question: What devices are registered in my org?
  - id: delete_device_api_v1_devices__device_ref_id__delete
    intent: Delete a device and its servers
    question: How do I remove a device and its bound stdio tunnel servers?
  - id: migrate_device_servers_api_v1_devices__device_ref_id__migrate_post
    intent: Migrate a retired device's servers
    question: How do I move a retired device's stdio servers to its replacement?
  phrasing_ops: 5
  slug: sealgate-ai-stdio-tunnel-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Service health.
  name: sealgate-ai System API
  phrasing_intents:
  - id: getHealth
    intent: Check service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: sealgate-ai-system-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Templates API from sealgate-ai — 6 operation(s) for templates.
  name: sealgate-ai Templates API
  phrasing_intents:
  - id: list_all_template_configs_api_v1_templates_servers_get
    intent: List all server template configs
    question: What admin template configurations are defined for my servers?
  - id: get_template_config_api_v1_templates_servers__name__get
    intent: Get a server template config
    question: How do I read one server template config by name?
  - id: set_template_config_api_v1_templates_servers__name__put
    intent: Set or update a server template config
    question: How do I set the values of a server template config?
  - id: delete_template_config_api_v1_templates_servers__name__delete
    intent: Delete a server template config
    question: How do I delete a server template config?
  - id: update_set_by_user_api_v1_templates_servers__name__set_by_user_put
    intent: Toggle whether a server template is user-set
    question: How do I make a server template field editable by users?
  - id: update_field_required_api_v1_templates_servers__name__fields__field_key__required_put
    intent: Make a server template field required or optional
    question: How do I make a field in a server template required?
  - id: update_field_set_by_user_api_v1_templates_servers__name__fields__field_key__set_by_user_put
    intent: Make one server template field user-set
    question: How do I make a single field in a server template editable by users?
  - id: verify_credentials_api_v1_templates_servers__name__verify_credentials_post
    intent: Save and test server template credentials
    question: How do I save credentials for a server template and test them?
  phrasing_ops: 8
  slug: sealgate-ai-templates-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Tenant API from sealgate-ai — 10 operation(s) for tenant.
  name: sealgate-ai Tenant API
  phrasing_intents:
  - id: get_tenant_backend_urls_api_v1_tenant_backend_urls_get
    intent: Get the org's backend URLs
    question: What public addresses and org flags does my tenant have?
  - id: set_auto_quarantine_mcp_api_v1_tenant_auto_quarantine_mcp_patch
    intent: Auto-quarantine non-SealGate MCP servers
    question: Can I make my org auto-quarantine any MCP server that isn't SealGate?
  - id: set_stdio_tunnel_enabled_tenant_api_v1_tenant_stdio_tunnel_enabled_patch
    intent: Turn stdio tunnel access on or off
    question: How do I let my team tunnel local processes through the backend?
  - id: set_store_call_data_tenant_api_v1_tenant_store_call_data_patch
    intent: Control whether full tool-call data is stored
    question: Should the agent keep full tool-call parameters and results for my org's sessions?
  - id: set_lethal_trifecta_blocking_tenant_api_v1_tenant_lethal_trifecta_blocking_patch
    intent: Block writes that complete the lethal trifecta
    question: Can I prevent a tool call that would complete the lethal trifecta from going through?
  - id: purge_stored_call_data_tenant_api_v1_tenant_store_call_data_purge_post
    intent: Purge stored tool-call parameters and results
    question: Can I permanently erase all stored tool-call parameters and results?
  - id: get_step_up_reuse_settings_api_v1_tenant_step_up_reuse_get
    intent: Get how long admins can reuse a step-up
    question: How long does a successful email-OTP step-up stay reusable?
  - id: update_step_up_reuse_settings_api_v1_tenant_step_up_reuse_patch
    intent: Set how long admins reuse a step-up
    question: Can I change the length of time a successful step-up stays reusable?
  phrasing_ops: 14
  slug: sealgate-ai-tenant-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The User API from sealgate-ai — 22 operation(s) for user.
  name: sealgate-ai User API
  phrasing_intents:
  - id: get_profile_api_v1_user_profile_get
    intent: Get my user profile
    question: Who is the user behind the current API token?
  - id: get_settings_api_v1_user_settings_get
    intent: Get my user settings
    question: What are my personal settings, like PII obfuscation?
  - id: update_settings_api_v1_user_settings_put
    intent: Update my personal UI settings
    question: How do I turn PII obfuscation on or off in my user settings?
  - id: register_desktop_login_api_v1_user_register_desktop_login_post
    intent: Record a desktop login
    question: How does the desktop client tell the server I logged in?
  - id: get_client_status_api_v1_user_client_status_get
    intent: Check my desktop client status
    question: Is my desktop client connected over SSE?
  - id: get_activation_status_api_v1_user_activation_status_get
    intent: Check my activation status
    question: Has my user been activated yet?
  - id: set_onboarding_track_api_v1_user_track_put
    intent: Set my onboarding track
    question: How do I record which onboarding track I chose?
  - id: get_user_domain_config_api_v1_user_domain_config_get
    intent: Get my org's runtime config
    question: What runtime config applies to my organization and email domain?
  phrasing_ops: 26
  slug: sealgate-ai-user-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Users API from sealgate-ai — 11 operation(s) for users.
  name: sealgate-ai Users API
  phrasing_intents:
  - id: list_users_api_v1_users_get
    intent: List users in an organization
    question: Which users are in my organization?
  - id: list_pending_users_api_v1_users_pending_get
    intent: List users awaiting admin approval
    question: Who is waiting for admin approval?
  - id: audit_stale_users_api_v1_users_stale_get
    intent: Audit orphaned user data
    question: Which user data is orphaned and should be cleaned up?
  - id: clear_stale_users_api_v1_users_stale_delete
    intent: Clear orphaned user data
    question: How do I remove orphaned user data?
  - id: get_user_session_stats_api_v1_users_session_stats_get
    intent: Get user session statistics
    question: How many tool calls have each user made?
  - id: get_user_api_v1_users__user_id__get
    intent: Get a user
    question: What are the details of a specific user?
  - id: delete_user_api_v1_users__user_id__delete
    intent: Delete a user from an organization
    question: How do I remove a member from my organization?
  - id: get_user_api_keys_api_v1_users__user_id__api_keys_get
    intent: List a user's API keys
    question: Which API keys does a user have?
  phrasing_ops: 13
  slug: sealgate-ai-users-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Web Agent Sessions API from sealgate-ai — 2 operation(s) for web agent sessions.
  name: sealgate-ai Web Agent Sessions API
  phrasing_intents:
  - id: list_web_agent_sessions_api_v1_web_agent_sessions_get
    intent: List web agent sessions
    question: Which web agent sessions has a user had recently?
  - id: get_web_agent_session_api_v1_web_agent_sessions__session_id__get
    intent: Get a web agent session
    question: How do I see every call made in a web agent session?
  phrasing_ops: 2
  slug: sealgate-ai-web-agent-sessions-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The Welcome API from sealgate-ai — 2 operation(s) for welcome.
  name: sealgate-ai Welcome API
  phrasing_intents:
  - id: _serve_entry_welcome_get
    intent: Open the welcome setup page
    question: How do I get the setup page for a new SealGate installation?
  - id: _serve_entry_welcome_set_password_get
    intent: Set the admin password
    question: How do I set the admin password during initial setup?
  phrasing_ops: 2
  slug: sealgate-ai-welcome-api
- baseURL: https://dashboard.sealgate.ai
  baseurl_source: declared
  description: The .well Known API from sealgate-ai — 2 operation(s) for .well known.
  name: sealgate-ai .well Known API
  phrasing_intents:
  - id: mcp_jwks__well_known_jwks_json_get
    intent: Get the JWKS for MCP JWTs
    question: Where can my MCP server get the public keys to verify SealGate-minted JWTs?
  - id: challenge_response__well_known_openai_apps_challenge_get
    intent: Get the OpenAI apps challenge token
    question: How does an OpenAI app verify the challenge token?
  phrasing_ops: 2
  slug: sealgate-ai-well-known-api
artifact_total: 146
common:
- group: other
  href: https://artifacts.apis.io/sealgate-ai/capabilities/sealgate-ai-capability-edges.yml
  title: sealgate-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/sealgate-ai-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/sealgate-ai/well-known/sealgate-ai-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sealgate-ai-www-security.txt
- group: agent
  href: https://artifacts.apis.io/sealgate-ai/agentic-access/sealgate-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sealgate-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sealgate-ai/plans/sealgate-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sealgate-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sealgate-ai/rules/sealgate-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/sealgate-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/sealgate-ai/json-ld/sealgate-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sealgate-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/sealgate-ai/vocabulary/sealgate-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sealgate-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sealgate-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sealgate-ai/data-model/sealgate-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sealgate-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/sealgate-ai/conventions/sealgate-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sealgate-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/sealgate-ai/conventions/sealgate-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sealgate-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sealgate-ai/authentication/sealgate-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sealgate-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/sealgate-ai/errors/sealgate-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sealgate-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sealgate-ai/conformance/sealgate-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sealgate-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sealgate-ai/llms/sealgate-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sealgate-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/sealgate-ai/mcp/sealgate-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sealgate-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sealgate-ai/mcp/sealgate-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sealgate-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sealgate-ai/well-known/sealgate-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sealgate-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/sealgate-ai/well-known/sealgate-ai-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sealgate-ai-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/sealgate-ai/well-known/sealgate-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sealgate-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sealgate-ai/hosts/sealgate-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sealgate-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sealgate-ai/vendors/sealgate-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sealgate-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/sealgate-ai/packages/sealgate-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/sealgate-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/sealgate-ai/packages/sealgate-ai-packages.yml
  title: ''
  type: Packages
  url: packages/sealgate-ai-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.vanta.com/resources/top-ai-security-trends-for-2026
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sealgate.ai/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://sealgate.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sealgate.ai/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://sealgate.ai/press
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sealgate.ai;
- group: auth
  href: https://artifacts.apis.io/sealgate-ai/security/sealgate-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sealgate-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sealgate-ai/security/sealgate-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sealgate-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sealgate.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://sealgate.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://sealgate.ai/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://sealgate.ai/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://sealgate.ai/support
- group: company
  title: ''
  type: Blog
  url: https://sealgate.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Edison-Watch
- group: commercial
  title: ''
  type: Pricing
  url: https://sealgate.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://sealgate.ai/signup
- group: commercial
  href: https://artifacts.apis.io/sealgate-ai/terms/sealgate-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sealgate-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sealgate-ai/privacy/sealgate-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sealgate-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sealgate-ai/eligibility/sealgate-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sealgate-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sealgate-ai/data-license/sealgate-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sealgate-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://sealgate.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.sealgate.ai/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://sealgate.ai/openapi.json
  - status: null
    url: https://sealgate.ai/api/mcp
  - status: null
    url: https://dashboard.sealgate.ai/openapi.json
  - status: null
    url: https://docs.sealgate.ai/openapi.json
  - status: 401
    url: https://dashboard.sealgate.ai/mcp
  - status: 200
    url: https://sealgate.ai/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: SealGate provides AI data leak prevention, enabling organizations to adopt and connect AI agents securely to real data while preventing data leaks. The platform offers policy enforcement at tool-call level, agent inventory, runtime security, and governance across AI workflows, delivering visibility, control, and audit trails for AI-driven operations.
finops:
- has_sources: true
  method: derived
  name: sealgate-ai Finops
  primary_unit: ''
  service_category: ''
  slug: sealgate-ai-finops
  template: true
image: https://sealgate.ai/sealgate-logo.png
json_schemas:
- name: AcceptAutoLabelsRequest
  property_count: 2
  slug: sealgate-ai-accept-auto-labels-request
- name: AdminChatRequest
  property_count: 1
  slug: sealgate-ai-admin-chat-request
- name: AdminChatStatus
  property_count: 3
  slug: sealgate-ai-admin-chat-status
- name: AgentDetail
  property_count: 9
  slug: sealgate-ai-agent-detail-2
- name: AgentDetail
  property_count: 9
  slug: sealgate-ai-agent-detail
- name: AgentSummaryPage
  property_count: 5
  slug: sealgate-ai-agent-summary-page
- name: ApprovalRequest
  property_count: 13
  slug: sealgate-ai-approval-request
- name: ApproveAllMcpRequestsBody
  property_count: 1
  slug: sealgate-ai-approve-all-mcp-requests-body
- name: ApproveAllMcpRequestsResponse
  property_count: 4
  slug: sealgate-ai-approve-all-mcp-requests-response
- name: ApproveMcpRequestBody
  property_count: 2
  slug: sealgate-ai-approve-mcp-request-body
- name: ApproveMcpRequestResponse
  property_count: 5
  slug: sealgate-ai-approve-mcp-request-response
- name: AutoLabelReviewResponse
  property_count: 3
  slug: sealgate-ai-auto-label-review-response
- name: AutoconfigCacheResponse
  property_count: 3
  slug: sealgate-ai-autoconfig-cache-response
- name: AutoconfigRefineRequest
  property_count: 6
  slug: sealgate-ai-autoconfig-refine-request
- name: AutoconfigResponse
  property_count: 5
  slug: sealgate-ai-autoconfig-response
- name: AutoconfigRunRequest
  property_count: 4
  slug: sealgate-ai-autoconfig-run-request
- name: BalanceResponse
  property_count: 34
  slug: sealgate-ai-balance-response
- name: Body_import_config_db_api_config_import_db_post
  property_count: 1
  slug: sealgate-ai-body-import-config-db-api-config-import-db-post
- name: Body_import_sessions_db_api_config_import_sessions_db_post
  property_count: 1
  slug: sealgate-ai-body-import-sessions-db-api-config-import-sessions-db-post
- name: ChatSkill
  property_count: 4
  slug: sealgate-ai-chat-skill
- name: CliTokenResponse
  property_count: 7
  slug: sealgate-ai-cli-token-response
- name: ClientCreateMcpRequestBody
  property_count: 4
  slug: sealgate-ai-client-create-mcp-request-body
- name: ClientInstallationResponse
  property_count: 9
  slug: sealgate-ai-client-installation-response
- name: ClientServerListResponse
  property_count: 1
  slug: sealgate-ai-client-server-list-response
- name: ConversationDetail
  property_count: 6
  slug: sealgate-ai-conversation-detail
- name: ConversationSummary
  property_count: 5
  slug: sealgate-ai-conversation-summary
- name: CreateAgentRequest
  property_count: 3
  slug: sealgate-ai-create-agent-request
- name: CreateMcpRequestBody
  property_count: 16
  slug: sealgate-ai-create-mcp-request-body
- name: CreateMcpRequestResponse
  property_count: 4
  slug: sealgate-ai-create-mcp-request-response
- name: CreatePolicyRequest
  property_count: 10
  slug: sealgate-ai-create-policy-request
- name: CreateServerRequest
  property_count: 13
  slug: sealgate-ai-create-server-request
- name: DemoChatRequest
  property_count: 2
  slug: sealgate-ai-demo-chat-request
- name: DeployInfoResponse
  property_count: 3
  slug: sealgate-ai-deploy-info-response
- name: DevEmitServerLogRequest
  property_count: 5
  slug: sealgate-ai-dev-emit-server-log-request
- name: DeviceAuthorizationStatusResponse
  property_count: 8
  slug: sealgate-ai-device-authorization-status-response
- name: DeviceCodeRequest
  property_count: 8
  slug: sealgate-ai-device-code-request
- name: DeviceCodeResponse
  property_count: 6
  slug: sealgate-ai-device-code-response
- name: DeviceTokenRequest
  property_count: 3
  slug: sealgate-ai-device-token-request
- name: DeviceTokenResponse
  property_count: 8
  slug: sealgate-ai-device-token-response
- name: ElementEnablementSchema
  property_count: 10
  slug: sealgate-ai-element-enablement-schema
- name: FullConfigResponse
  property_count: 1
  slug: sealgate-ai-full-config-response
- name: GetSiemConfigResponse
  property_count: 2
  slug: sealgate-ai-get-siem-config-response
- name: InsightsResponse
  property_count: 6
  slug: sealgate-ai-insights-response
- name: InstanceRoleEntry
  property_count: 5
  slug: sealgate-ai-instance-role-entry
- name: McpRequestListResponse
  property_count: 1
  slug: sealgate-ai-mcp-request-list-response
- name: PolicyRule
  property_count: 14
  slug: sealgate-ai-policy-rule
- name: RejectMcpRequestResponse
  property_count: 3
  slug: sealgate-ai-reject-mcp-request-response
- name: ReleaseChannelResponse
  property_count: 1
  slug: sealgate-ai-release-channel-response
- name: RoleAssignmentSchema
  property_count: 6
  slug: sealgate-ai-role-assignment-schema
- name: RoleDefinitionSchema
  property_count: 6
  slug: sealgate-ai-role-definition-schema
- name: SaveConversationRequest
  property_count: 2
  slug: sealgate-ai-save-conversation-request
- name: ServerDetail
  property_count: 27
  slug: sealgate-ai-server-detail
- name: ServerEnablementSchema
  property_count: 7
  slug: sealgate-ai-server-enablement-schema
- name: SessionDetail
  property_count: 21
  slug: sealgate-ai-session-detail
- name: SessionSecurityResponse
  property_count: 3
  slug: sealgate-ai-session-security-response
- name: SetDeviceScopeRequest
  property_count: 2
  slug: sealgate-ai-set-device-scope-request
- name: SetDeviceScopeResponse
  property_count: 4
  slug: sealgate-ai-set-device-scope-response
- name: SetEnablementRequest
  property_count: 5
  slug: sealgate-ai-set-enablement-request
- name: SetServerEnablementRequest
  property_count: 4
  slug: sealgate-ai-set-server-enablement-request
- name: UpdateAgentRequest
  property_count: 1
  slug: sealgate-ai-update-agent-request
- name: UpdateApiKeyRoleRequest
  property_count: 1
  slug: sealgate-ai-update-api-key-role-request
- name: UpdateApiKeyRoleResponse
  property_count: 3
  slug: sealgate-ai-update-api-key-role-response
- name: UpdateApiKeyStatusRequest
  property_count: 1
  slug: sealgate-ai-update-api-key-status-request
- name: UpdateApiKeyStatusResponse
  property_count: 3
  slug: sealgate-ai-update-api-key-status-response
- name: UpdateAppSettingsRequest
  property_count: 1
  slug: sealgate-ai-update-app-settings-request
- name: UpdateAppSettingsResponse
  property_count: 2
  slug: sealgate-ai-update-app-settings-response
- name: UpdateServerRequest
  property_count: 9
  slug: sealgate-ai-update-server-request
- name: UpdateSiemConfigRequest
  property_count: 1
  slug: sealgate-ai-update-siem-config-request
- name: UserProfileResponse
  property_count: 13
  slug: sealgate-ai-user-profile-response
- name: ValidateMcpRequestResponse
  property_count: 6
  slug: sealgate-ai-validate-mcp-request-response
jsonld:
- class_count: 120
  name: Sealgate Ai Context
  property_count: 305
  slug: sealgate-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at sealgate.ai; 3 tools listed.
  name: sealgate-ai MCP Server
  slug: sealgate-ai-mcp-yml
modified: '2026-10-30'
name: sealgate-ai
nav: Providers
network: true
overview: 'sealgate-ai publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 65 APIs, including Access Control API, Add Mcp API, Add To Edison API, and 62 more. Tagged areas include Artificial Intelligence, Data Governance, Security, DLP, and Platform.


  The sealgate-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  sealgate-ai''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 40 more developer resources.'
plans:
- name: sealgate-ai Plans Pricing
  plan_count: 4
  slug: sealgate-ai-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: sealgate-ai Rate Limits
  slug: sealgate-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: sealgate-ai API Rules
  rule_count: 70
  severity_counts:
    error: 46
    hint: 0
    info: 8
    warn: 16
  slug: sealgate-ai-rules
score:
  band: strong
  composite: 64.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 59.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.54
  coverage:
    artifact_dirs: 46
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 35.6
    contract_quality: 64.2
    developer_ergonomics: 64.4
    discoverability: 86.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 13.8
      derived: 0
      marker_coverage: 0.0
      total: 65
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/sealgate-ai/sealgate-ai-2026-11-03T142903.png
security:
- kind: authentication
  name: sealgate-ai Authentication
  slug: sealgate-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: sealgate-ai Domain Security
  slug: sealgate-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: sealgate-ai Vulnerability Disclosure
  slug: sealgate-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: sealgate-ai-servers
  slug: sealgate-ai-servers
  url: https://artifacts.apis.io/sealgate-ai/skills/sealgate-ai-servers.md
slug: sealgate-ai
tags:
- Artificial Intelligence
- Data Governance
- Security
- DLP
- Platform
website: https://sealgate.ai/
---
