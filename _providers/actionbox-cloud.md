---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 95
  human_in_the_loop: 6
  name: actionbox-cloud Agentic Access
  operation_count: 145
  slug: actionbox-cloud-agentic-access
  summary_line: 145 operations · 95 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.actionbox.cloud
  baseurl_source: declared
  description: The account API from actionbox-cloud — 2 operation(s) for account.
  name: actionbox-cloud Account API
  phrasing_intents:
  - id: account_export_v1_account_export_get
    intent: Export my account data
    question: Can I download a copy of my account data?
  - id: account_delete_v1_account_delete
    intent: Delete my account
    question: How do I permanently delete my account?
  phrasing_ops: 2
  slug: actionbox-cloud-account-api
- baseURL: https://api.actionbox.cloud
  baseurl_source: declared
  description: The actions API from actionbox-cloud — 21 operation(s) for actions.
  name: actionbox-cloud Actions API
  phrasing_intents:
  - id: list_my_actions_v1_me_actions_get
    intent: List my pending actions
    question: Which actions are waiting on me right now?
  - id: get_action_diagram_v1_actions__action_id__context__block_index__diagram_get
    intent: Get an action's diagram
    question: How do I see the diagram of an action's block?
  - id: get_action_v1_actions__action_id__get
    intent: Get an action
    question: What is the status and context of a specific action?
  - id: patch_action_endpoint_v1_actions__action_id__patch
    intent: Update an action's title or description
    question: Can I rename an action or change its description?
  - id: action_comments_endpoint_v1_actions__action_id__comments_get
    intent: List comments on an action
    question: What comments have been left on an action?
  - id: create_action_comment_endpoint_v1_actions__action_id__comments_post
    intent: Comment on an action
    question: How do I leave a comment on an action?
  - id: request_action_context_endpoint_v1_actions__action_id__context_request_post
    intent: Request context for an action
    question: How do I ask for the context an action needs before I decide?
  - id: decline_action_context_endpoint_v1_source_actions__action_id__context_request_unavailable_post
    intent: Decline an action context request
    question: How do I decline a context request for an action?
  phrasing_ops: 23
  slug: actionbox-cloud-actions-api
- baseURL: https://api.actionbox.cloud
  baseurl_source: declared
  description: The analytics API from actionbox-cloud — 2 operation(s) for analytics.
  name: actionbox-cloud Analytics API
  phrasing_intents:
  - id: analytics_summary_endpoint_v1_analytics_summary_get
    intent: Get a usage analytics summary
    question: How much has my account used of the analytics service this month?
  - id: analytics_event_endpoint_v1_analytics_events_post
    intent: Send an analytics event
    question: How do I record a custom event for an action in my product?
  phrasing_ops: 2
  slug: actionbox-cloud-analytics-api
- baseURL: https://api.actionbox.cloud
  baseurl_source: declared
  conformant_ops: 0
  description: The auth API from actionbox-cloud — 22 operation(s) for auth.
  name: actionbox-cloud Auth API
  phrasing_intents:
  - id: auth_providers_v1_auth_providers_get
    intent: List supported auth providers
    question: Which login providers does Actionbox support?
  - id: native_google_login_v1_auth_google_native_post
    intent: Sign in with Google native ID token
    question: How do I turn a Google native ID token into a session?
  - id: native_google_challenge_v1_auth_google_native_challenge_post
    intent: Issue a Google native sign-in challenge
    question: How do I get a nonce for native Google Sign-In?
  - id: native_apple_challenge_v1_auth_apple_native_challenge_post
    intent: Issue an Apple native sign-in challenge
    question: How do I get a nonce for native Apple Sign-In?
  - id: native_apple_login_v1_auth_apple_native_post
    intent: Sign in with Apple native ID token
    question: How do I exchange an Apple native identity token for a session?
  - id: apple_android_login_v1_auth_apple_android_post
    intent: Complete Apple Sign-In from the Android web flow
    question: How do I finish Apple Sign-In on Android with the web-flow code?
  - id: auth_session_v1_auth_session_get
    intent: Get the current auth session
    question: Is there a session cookie on my browser right now?
  - id: logout_v1_auth_logout_post
    intent: Log out the current session
    question: How do I sign out of my current session?
  phrasing_ops: 22
  slug: actionbox-cloud-auth-api
- baseURL: https://api.actionbox.cloud
  baseurl_source: declared
  description: The billing API from actionbox-cloud — 4 operation(s) for billing.
  name: actionbox-cloud Billing API
  phrasing_intents:
  - id: billing_endpoint_v1_billing_get
    intent: Get plan, usage and limits
    question: What plan is my account on and what are my usage limits?
  - id: billing_purchase_eligibility_endpoint_v1_billing_purchase_eligibility_get
    intent: Check purchase eligibility
    question: Am I eligible to buy a plan upgrade?
  - id: billing_portal_endpoint_v1_billing_portal_post
    intent: Open the billing portal
    question: How do I send the billing owner to the customer portal?
  - id: billing_checkout_endpoint_v1_billing_checkout_post
    intent: Buy a plan upgrade
    question: How do I buy a plan upgrade for my account?
  phrasing_ops: 4
  slug: actionbox-cloud-billing-api
- baseURL: https://api.actionbox.cloud
  baseurl_source: declared
  description: The dashboard API from actionbox-cloud — 1 operation(s) for dashboard.
  name: actionbox-cloud Dashboard API
  phrasing_intents:
  - id: bootstrap_v1_bootstrap_get
    intent: Start a new session
    question: How do I begin a new session with the dashboard?
  phrasing_ops: 1
  slug: actionbox-cloud-dashboard-api
- baseURL: https://api.actionbox.cloud
  baseurl_source: declared
  description: The devices API from actionbox-cloud — 3 operation(s) for devices.
  name: actionbox-cloud Devices API
  phrasing_intents:
  - id: devices_endpoint_v1_devices_get
    intent: List registered devices
    question: Which devices has my user registered?
  - id: register_device_endpoint_v1_devices_post
    intent: Register a new device
    question: How do I register a new phone or tablet so push notifications work?
  - id: heartbeat_endpoint_v1_devices__device_id__heartbeat_post
    intent: Send a device heartbeat
    question: How do I tell the server my device is still online?
  - id: revoke_device_endpoint_v1_devices__device_id__delete
    intent: Revoke a registered device
    question: How do I revoke a device my user no longer uses?
  phrasing_ops: 4
  slug: actionbox-cloud-devices-api
- baseURL: https://api.actionbox.cloud
  baseurl_source: declared
  conformant_ops: 0
  description: The documentation API from actionbox-cloud — 1 operation(s) for documentation.
  name: actionbox-cloud Documentation API
  phrasing_intents:
  - id: user_documentation_v1_docs_get
    intent: Read the public user guide
    question: Where is the public Actionbox user guide?
  phrasing_ops: 1
  slug: actionbox-cloud-documentation-api
- baseURL: https://api.actionbox.cloud
  baseurl_source: declared
  description: The feedback API from actionbox-cloud — 1 operation(s) for feedback.
  name: actionbox-cloud Feedback API
  phrasing_intents:
  - id: product_feedback_endpoint_v1_feedback_post
    intent: Submit product feedback
    question: How do I report a bug or suggestion from the product?
  phrasing_ops: 1
  slug: actionbox-cloud-feedback-api
- baseURL: https://api.actionbox.cloud
  baseurl_source: declared
  description: The notifications API from actionbox-cloud — 6 operation(s) for notifications.
  name: actionbox-cloud Notifications API
  phrasing_intents:
  - id: notifications_endpoint_v1_notifications_get
    intent: List my notifications
    question: What notifications have I received in Actionbox?
  - id: notification_summary_endpoint_v1_notifications_summary_get
    intent: Summarize my notifications
    question: How many notifications do I have, and how many are unread?
  - id: read_all_notifications_endpoint_v1_notifications_read_all_post
    intent: Mark all notifications as read
    question: How do I mark every notification as read at once?
  - id: read_notification_endpoint_v1_notifications__notification_id__read_post
    intent: Mark one notification as read
    question: How do I mark a single notification as read?
  - id: notification_preferences_endpoint_v1_notification_preferences_get
    intent: Get my notification preferences
    question: What notification preferences have I set for myself?
  - id: update_notification_preferences_endpoint_v1_notification_preferences_patch
    intent: Update a user's notification preferences
    question: Can I turn on push and quiet hours for my own notifications?
  - id: workspace_notification_policy_endpoint_v1_workspaces_notification_policy_get
    intent: Get the workspace notification policy
    question: What notification policy does my workspace follow?
  - id: update_workspace_notification_policy_endpoint_v1_workspaces_notification_policy_patch
    intent: Update a workspace's notification policy
    question: Can reminders and escalations be turned on for every action in a workspace?
  phrasing_ops: 8
  slug: actionbox-cloud-notifications-api
- baseURL: https://api.actionbox.cloud
  baseurl_source: declared
  description: The runs API from actionbox-cloud — 5 operation(s) for runs.
  name: actionbox-cloud Runs API
  phrasing_intents:
  - id: create_run_endpoint_v1_runs_post
    intent: Start an agent run
    question: How do I kick off an agent run for a task?
  - id: list_runs_endpoint_v1_runs_get
    intent: List agent runs
    question: Which agent runs are in progress or failed?
  - id: get_run_endpoint_v1_runs__run_id__get
    intent: Get an agent run
    question: What is the current status of a run?
  - id: get_source_run_endpoint_v1_source_runs__run_id__get
    intent: Get a source run
    question: Can I read a source run by its ID?
  - id: update_run_progress_endpoint_v1_source_runs__run_id__progress_patch
    intent: Update a source run's progress
    question: How do I advance a source run's progress?
  - id: complete_run_endpoint_v1_source_runs__run_id__complete_post
    intent: Complete a source run
    question: How do I mark a source run as complete?
  phrasing_ops: 6
  slug: actionbox-cloud-runs-api
- baseURL: https://api.actionbox.cloud
  baseurl_source: declared
  description: The slack API from actionbox-cloud — 10 operation(s) for slack.
  name: actionbox-cloud Slack API
  phrasing_intents:
  - id: status_v1_integrations_slack_get
    intent: Check the Slack integration status
    question: Is my Slack integration connected and working?
  - id: disconnect_v1_integrations_slack_delete
    intent: Disconnect the Slack integration
    question: How do I disconnect my Slack integration?
  - id: install_v1_integrations_slack_install_post
    intent: Install the Slack integration
    question: How do I connect my Slack workspace to Actionbox?
  - id: link_preview_v1_integrations_slack_link_preview_post
    intent: Generate a Slack link preview
    question: Can I get a preview of a link before posting it to Slack?
  - id: link_v1_integrations_slack_link_post
    intent: Post a link to Slack
    question: How do I post a link to a Slack channel?
  - id: unlink_v1_integrations_slack_identity_delete
    intent: Unlink my Slack identity
    question: How do I unlink my own Slack identity from Actionbox?
  - id: put_route_v1_integrations_slack_routes_put
    intent: Route Slack messages to a channel
    question: How do I send Slack messages to a specific channel?
  - id: channels_v1_integrations_slack_channels_get
    intent: List Slack channels
    question: Which Slack channels can I post to?
  phrasing_ops: 11
  slug: actionbox-cloud-slack-api
- baseURL: https://api.actionbox.cloud
  baseurl_source: declared
  description: The sources API from actionbox-cloud — 5 operation(s) for sources.
  name: actionbox-cloud Sources API
  phrasing_intents:
  - id: source_approval_policy_endpoint_v1_sources__source_id__approval_policy_get
    intent: Get a source's approval policy
    question: Which approval policy governs a given source?
  - id: set_source_approval_policy_endpoint_v1_sources__source_id__approval_policy_put
    intent: Set a source's approval policy
    question: How do I change the approval policy on a source?
  - id: sources_endpoint_v1_sources_get
    intent: List sources
    question: Which sources exist in my account?
  - id: create_source_endpoint_v1_sources_post
    intent: Create a source
    question: How do I create a new source?
  - id: source_detail_endpoint_v1_sources__source_id__get
    intent: Get a source
    question: What are the details of one source?
  - id: update_source_endpoint_v1_sources__source_id__patch
    intent: Update a source
    question: Can I rename an existing source?
  - id: delete_source_endpoint_v1_sources__source_id__delete
    intent: Revoke a source
    question: How do I revoke a source but keep its actions?
  - id: rotate_source_key_endpoint_v1_sources__source_id__keys_rotate_post
    intent: Rotate a source's key
    question: How do I rotate a source's API key?
  phrasing_ops: 9
  slug: actionbox-cloud-sources-api
- baseURL: https://api.actionbox.cloud
  baseurl_source: declared
  conformant_ops: 0
  description: The system API from actionbox-cloud — 4 operation(s) for system.
  name: actionbox-cloud System API
  phrasing_intents:
  - id: root__get
    intent: Get the API root
    question: What does the root of the Actionbox API return?
  - id: receipt_keys_v1_receipts_keys_get
    intent: Get public keys for receipt verification
    question: Where do I get the public keys to verify receipts offline?
  - id: health_health_get
    intent: Check liveness
    question: Is the system alive right now?
  - id: readiness_ready_get
    intent: Check readiness
    question: Is the system ready to serve traffic?
  phrasing_ops: 4
  slug: actionbox-cloud-system-api
- baseURL: https://api.actionbox.cloud
  baseurl_source: declared
  description: The watches API from actionbox-cloud — 16 operation(s) for watches.
  name: actionbox-cloud Watches API
  phrasing_intents:
  - id: source_watches_endpoint_v1_source_watches_get
    intent: List active watches owned by my source
    question: Which watches does my source own that are still active?
  - id: source_create_watch_endpoint_v1_source_watches_post
    intent: Create a watch for my source
    question: How do I create a watch for my own source without giving it my credentials?
  - id: source_pause_watch_endpoint_v1_source_watches__watch_id__pause_post
    intent: Pause a watch owned by my source
    question: How do I pause a watch my source owns?
  - id: source_resume_watch_endpoint_v1_source_watches__watch_id__resume_post
    intent: Resume a paused watch my source owns
    question: How do I restart a watch my source paused?
  - id: source_rotate_watch_token_endpoint_v1_source_watches__watch_id__token_rotate_post
    intent: Rotate the token of a source-owned watch
    question: How can my source issue a fresh token for one of the watches it owns?
  - id: source_archive_watch_endpoint_v1_source_watches__watch_id__delete
    intent: Archive a watch my source owns
    question: How do I archive a watch my source owns?
  - id: monitor_schedule_preview_endpoint_v1_monitors_schedule_preview_post
    intent: Preview a monitor's schedule
    question: When would a monitor with a given schedule actually run?
  - id: monitor_setup_endpoint_v1_monitors_setup_post
    intent: Set up a new source watch from a setup key
    question: How do I set up a new watch for my source using a setup key?
  phrasing_ops: 21
  slug: actionbox-cloud-watches-api
- baseURL: https://api.actionbox.cloud
  baseurl_source: declared
  description: The webhooks API from actionbox-cloud — 4 operation(s) for webhooks.
  name: actionbox-cloud Webhooks API
  phrasing_intents:
  - id: webhooks_endpoint_v1_webhooks_get
    intent: List webhook deliveries
    question: Which webhook deliveries have failed?
  - id: webhook_summary_endpoint_v1_webhooks_summary_get
    intent: Summarize webhook deliveries
    question: How many webhook deliveries have gone out in total?
  - id: webhook_detail_endpoint_v1_webhooks__delivery_id__get
    intent: Get a webhook delivery
    question: What did a specific webhook delivery contain?
  - id: retry_webhook_endpoint_v1_webhooks__delivery_id__retry_post
    intent: Retry a failed webhook
    question: How do I resend a webhook that failed?
  phrasing_ops: 4
  slug: actionbox-cloud-webhooks-api
- baseURL: https://api.actionbox.cloud
  baseurl_source: declared
  description: The workspaces API from actionbox-cloud — 18 operation(s) for workspaces.
  name: actionbox-cloud Workspaces API
  phrasing_intents:
  - id: workspaces_endpoint_v1_workspaces_get
    intent: List workspaces
    question: Which workspaces do I have access to?
  - id: select_workspace_endpoint_v1_workspaces_select_post
    intent: Switch to a workspace
    question: How do I switch my session to a different workspace?
  - id: workspace_members_endpoint_v1_workspaces_members_get
    intent: List workspace members
    question: Who are the members of my current workspace?
  - id: workspace_invitations_endpoint_v1_workspaces_invitations_get
    intent: List pending workspace invitations
    question: Which workspace invitations have I been sent?
  - id: create_workspace_invitation_endpoint_v1_workspaces_invitations_post
    intent: Invite someone to a workspace
    question: How do I invite a teammate to my workspace?
  - id: workspace_groups_endpoint_v1_workspaces_groups_get
    intent: List workspace groups
    question: What groups exist in my workspace?
  - id: create_workspace_group_endpoint_v1_workspaces_groups_post
    intent: Create a workspace group
    question: How do I create a new group of users in my workspace?
  - id: rename_workspace_group_endpoint_v1_workspaces_groups__group_id__patch
    intent: Rename a workspace group
    question: How do I rename an existing user group?
  phrasing_ops: 23
  slug: actionbox-cloud-workspaces-api
artifact_total: 59
common:
- group: other
  href: https://artifacts.apis.io/actionbox-cloud/capabilities/actionbox-cloud-capability-edges.yml
  title: actionbox-cloud Business Capability Map
  type: CapabilityMap
  url: capabilities/actionbox-cloud-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/actionbox-cloud/agentic-access/actionbox-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/actionbox-cloud-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/actionbox-cloud/rules/actionbox-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/actionbox-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/actionbox-cloud/json-ld/actionbox-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/actionbox-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/actionbox-cloud/vocabulary/actionbox-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/actionbox-cloud-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/actionbox-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/actionbox-cloud/data-model/actionbox-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/actionbox-cloud-data-model.yml
- group: build
  href: https://artifacts.apis.io/actionbox-cloud/cli/actionbox-cloud-cli.yml
  title: ''
  type: CLI
  url: cli/actionbox-cloud-cli.yml
- group: design
  href: https://artifacts.apis.io/actionbox-cloud/conventions/actionbox-cloud-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/actionbox-cloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/actionbox-cloud/conventions/actionbox-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/actionbox-cloud-conventions.yml
- group: auth
  href: https://artifacts.apis.io/actionbox-cloud/authentication/actionbox-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/actionbox-cloud-authentication.yml
- group: operate
  href: https://artifacts.apis.io/actionbox-cloud/lifecycle/actionbox-cloud-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/actionbox-cloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/actionbox-cloud/lifecycle/actionbox-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/actionbox-cloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/actionbox-cloud/errors/actionbox-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/actionbox-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/actionbox-cloud/conformance/actionbox-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/actionbox-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/actionbox-cloud/llms/actionbox-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/actionbox-cloud-llms.txt
- group: other
  href: https://artifacts.apis.io/actionbox-cloud/a2a/actionbox-cloud-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/actionbox-cloud-a2a.yml
- group: agent
  href: https://artifacts.apis.io/actionbox-cloud/mcp/actionbox-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/actionbox-cloud-mcp.yml
- group: auth
  href: https://artifacts.apis.io/actionbox-cloud/well-known/actionbox-cloud-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/actionbox-cloud-security.txt
- group: agent
  href: https://artifacts.apis.io/actionbox-cloud/well-known/actionbox-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/actionbox-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/actionbox-cloud/hosts/actionbox-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/actionbox-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/actionbox-cloud/vendors/actionbox-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/actionbox-cloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/actionbox-cloud/packages/actionbox-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/actionbox-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/actionbox-cloud/packages/actionbox-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/actionbox-cloud-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://actionbox.cloud/blog/tags/security/
- group: start
  title: ''
  type: Sandbox
  url: https://actionbox.cloud/playground
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.actionbox.cloud</span
- group: auth
  href: https://artifacts.apis.io/actionbox-cloud/security/actionbox-cloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/actionbox-cloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/actionbox-cloud/security/actionbox-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/actionbox-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://actionbox.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://actionbox.cloud/docs
- group: docs
  title: ''
  type: APIReference
  url: https://actionbox.cloud/human-approval-api
- group: start
  title: ''
  type: GettingStarted
  url: https://actionbox.cloud/docs
- group: company
  title: ''
  type: Blog
  url: https://actionbox.cloud/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://actionbox.cloud/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://actionbox.cloud/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://actionbox.cloud/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://actionbox.cloud/status
- group: commercial
  href: https://artifacts.apis.io/actionbox-cloud/terms/actionbox-cloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/actionbox-cloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/actionbox-cloud/privacy/actionbox-cloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/actionbox-cloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/actionbox-cloud/eligibility/actionbox-cloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/actionbox-cloud-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/actionbox-cloud/ai-preferences/actionbox-cloud-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/actionbox-cloud-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/actionbox-cloud/data-license/actionbox-cloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/actionbox-cloud-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://actionbox.cloud/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://actionbox.cloud/.well-known/skills/index.json
created: '2026-10-30'
description: ActionBox provides a server‑authoritative human decision layer for automation and AI agents, offering a durable Human Approval API that lets developers add typed approval gates to scripts, CI/CD pipelines, and background jobs. The platform includes an inbox for reviewers, Slack integration, a mobile app, and robust webhook callbacks, enabling secure, auditable human‑in‑the‑loop workflows.
image: https://actionbox.cloud/brand/appbox-mark.png
json_schemas:
- name: AccountDeleteRequest
  property_count: 1
  slug: actionbox-cloud-account-delete-request
- name: ActionCreate
  property_count: 24
  slug: actionbox-cloud-action-create
- name: ActionPatch
  property_count: 12
  slug: actionbox-cloud-action-patch
- name: AnalyticsEventRequest
  property_count: 4
  slug: actionbox-cloud-analytics-event-request
- name: AppleAuthorizationCodeLoginRequest
  property_count: 4
  slug: actionbox-cloud-apple-authorization-code-login-request
- name: Body_workspace_audit_verify_checkpoint_endpoint_v1_workspaces_audit_events_integrity_verify_post
  property_count: 1
  slug: actionbox-cloud-body-workspace-audit-verify-checkpoint-endpoint-v1-workspaces-audit-events-integrity-verify-post
- name: CheckoutRequest
  property_count: 3
  slug: actionbox-cloud-checkout-request
- name: CodeInput
  property_count: 1
  slug: actionbox-cloud-code-input
- name: DecisionRequest
  property_count: 5
  slug: actionbox-cloud-decision-request
- name: DeviceCreate
  property_count: 4
  slug: actionbox-cloud-device-create
- name: DeviceHeartbeat
  property_count: 1
  slug: actionbox-cloud-device-heartbeat
- name: GroupMembersReplace
  property_count: 2
  slug: actionbox-cloud-group-members-replace
- name: GroupRename
  property_count: 2
  slug: actionbox-cloud-group-rename
- name: InvitationCreate
  property_count: 3
  slug: actionbox-cloud-invitation-create
- name: LinkInput
  property_count: 1
  slug: actionbox-cloud-link-input
- name: ManagedPolicyCreate
  property_count: 6
  slug: actionbox-cloud-managed-policy-create
- name: ManagedPolicyUpdate
  property_count: 6
  slug: actionbox-cloud-managed-policy-update
- name: NativeAppleLoginRequest
  property_count: 4
  slug: actionbox-cloud-native-apple-login-request
- name: NativeGoogleLoginRequest
  property_count: 2
  slug: actionbox-cloud-native-google-login-request
- name: NotificationPreferenceUpdate
  property_count: 11
  slug: actionbox-cloud-notification-preference-update
- name: PasskeyInput
  property_count: 1
  slug: actionbox-cloud-passkey-input
- name: PasskeyRegistrationInput
  property_count: 2
  slug: actionbox-cloud-passkey-registration-input
- name: ProductFeedbackCreate
  property_count: 5
  slug: actionbox-cloud-product-feedback-create
- name: ResolveRequest
  property_count: 6
  slug: actionbox-cloud-resolve-request
- name: RouteInput
  property_count: 4
  slug: actionbox-cloud-route-input
- name: RunComplete
  property_count: 3
  slug: actionbox-cloud-run-complete
- name: RunCreate
  property_count: 9
  slug: actionbox-cloud-run-create
- name: RunProgress
  property_count: 4
  slug: actionbox-cloud-run-progress
- name: SourceCreate
  property_count: 3
  slug: actionbox-cloud-source-create
- name: SourcePolicyBindingSet
  property_count: 2
  slug: actionbox-cloud-source-policy-binding-set
- name: SourceUpdate
  property_count: 3
  slug: actionbox-cloud-source-update
- name: UserWatchCreate
  property_count: 11
  slug: actionbox-cloud-user-watch-create
jsonld:
- class_count: 102
  name: Actionbox Cloud Context
  property_count: 183
  slug: actionbox-cloud-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.actionbox.cloud.
  name: actionbox-cloud MCP Server
  slug: actionbox-cloud-mcp-yml
modified: '2026-10-30'
name: actionbox-cloud
nav: Providers
network: true
overview: 'actionbox-cloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account API, Actions API, Analytics API, and 14 more. Tagged areas include Artificial Intelligence, Human-in-the-loop, Automation, Approval, and Cloud.


  The actionbox-cloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  actionbox-cloud''s developer surface includes CLI, authentication, sandbox, documentation, API reference, getting-started guide, engineering blog, and 38 more developer resources.'
plans:
- name: actionbox-cloud Plans Pricing
  plan_count: 0
  slug: actionbox-cloud-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: actionbox-cloud Rate Limits
  slug: actionbox-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: actionbox-cloud API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 2
  slug: actionbox-cloud-rules
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 56.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.06
  coverage:
    artifact_dirs: 43
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 35.6
    contract_quality: 67.4
    developer_ergonomics: 76.0
    discoverability: 85.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/actionbox-cloud/actionbox-cloud-2026-11-03T120216.png
security:
- kind: authentication
  name: actionbox-cloud Authentication
  slug: actionbox-cloud-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: actionbox-cloud Domain Security
  slug: actionbox-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: actionbox-cloud Vulnerability Disclosure
  slug: actionbox-cloud-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: action-approval
  slug: actionbox-cloud-action-approval
  url: https://artifacts.apis.io/actionbox-cloud/skills/actionbox-cloud-action-approval.md
slug: actionbox-cloud
tags:
- Artificial Intelligence
- Human-in-the-loop
- Automation
- Approval
- Cloud
website: https://actionbox.cloud/
---
