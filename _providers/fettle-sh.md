---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public REST API for Fettle uptime monitoring service
  name: fettle API
  slug: fettle-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The API Keys API from fettle-sh, for api keys.
  name: fettle-sh API Keys API
  phrasing_intents:
  - id: create_api_key_v1_api_keys_post
    intent: Create an API key
    question: How do I create a new API key for my organization?
  - id: list_api_keys_v1_api_keys_get
    intent: List API keys
    question: Which API keys does my organization have?
  - id: get_api_key_v1_api_keys__api_key_id__get
    intent: Get an API key's metadata
    question: What scopes and expiry does a specific API key have?
  - id: update_api_key_v1_api_keys__api_key_id__patch
    intent: Update an API key
    question: Can I change the scopes or expiry of an existing API key?
  - id: rotate_api_key_v1_api_keys__api_key_id__rotate_post
    intent: Rotate an API key's secret
    question: How do I rotate an API key's secret?
  - id: revoke_api_key_v1_api_keys__api_key_id__revoke_post
    intent: Revoke an API key
    question: How do I revoke an API key immediately?
  phrasing_ops: 6
  slug: fettle-sh-api-keys-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The Badges (public) API from fettle-sh, for badges (public).
  name: fettle-sh Badges (public) API
  phrasing_intents:
  - id: uptime_badge_public_badges__monitor_id__uptime_svg_get
    intent: Get a monitor's uptime badge
    question: Can I embed a monitor's uptime percentage as an SVG badge?
  - id: status_badge_public_badges__monitor_id__status_svg_get
    intent: Get a monitor's status badge
    question: Can I show a monitor's current status as an SVG badge?
  phrasing_ops: 2
  slug: fettle-sh-badges-public-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The Billing API from fettle-sh, for billing.
  name: fettle-sh Billing API
  phrasing_intents:
  - id: create_checkout_session_v1_checkout_session_post
    intent: Start a checkout to upgrade to a paid plan
    question: How do I upgrade my organization to a paid plan?
  - id: create_customer_portal_session_v1_customer_portal_post
    intent: Open the billing portal to manage a subscription
    question: How do I change my payment method or cancel my subscription?
  phrasing_ops: 2
  slug: fettle-sh-billing-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The Channels API from fettle-sh, for channels.
  name: fettle-sh Channels API
  phrasing_intents:
  - id: list_channels_v1_channels_get
    intent: List notification channels
    question: Which notification channels are set up for my organization?
  - id: create_channel_v1_channels_post
    intent: Create a notification channel
    question: How do I add a new webhook to receive alerts?
  - id: list_channel_directory_v1_channels_directory_get
    intent: List channels for binding
    question: What channel IDs can I bind monitors and heartbeats to?
  - id: update_channel_v1_channels__channel_id__patch
    intent: Update a notification channel
    question: Can I rename an existing notification channel?
  - id: delete_channel_v1_channels__channel_id__delete
    intent: Delete a notification channel
    question: How do I remove a webhook channel we no longer use?
  - id: test_channel_v1_channels__channel_id__test_post
    intent: Send a test event to a channel
    question: How do I check that a webhook channel is receiving alerts?
  phrasing_ops: 6
  slug: fettle-sh-channels-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The Heartbeat Ingest API from fettle-sh, for heartbeat ingest.
  name: fettle-sh Heartbeat Ingest API
  phrasing_intents:
  - id: ingest_success_v1_heartbeat__token__post
    intent: Record a heartbeat success
    question: How do I tell fettle that a job succeeded?
  - id: ingest_start_v1_heartbeat__token__start_post
    intent: Record a heartbeat start
    question: How do I record that a job has started?
  - id: ingest_fail_v1_heartbeat__token__fail_post
    intent: Record a heartbeat failure
    question: How do I report a job failure and trigger an alert?
  phrasing_ops: 3
  slug: fettle-sh-heartbeat-ingest-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The Heartbeats API from fettle-sh, for heartbeats.
  name: fettle-sh Heartbeats API
  phrasing_intents:
  - id: create_heartbeat_v1_heartbeats_post
    intent: Create a liveness heartbeat
    question: How do I set up a new liveness heartbeat?
  - id: list_heartbeats_v1_heartbeats_get
    intent: List liveness heartbeats
    question: Which liveness heartbeats are set up for my organization?
  - id: list_minimal_heartbeats_v1_heartbeats_minimal_get
    intent: List compact heartbeat rows
    question: What compact heartbeat rows can I use in a selector?
  - id: get_heartbeat_v1_heartbeats__heartbeat_id__get
    intent: Get a heartbeat
    question: What period and grace does one heartbeat have?
  - id: update_heartbeat_v1_heartbeats__heartbeat_id__patch
    intent: Update a heartbeat
    question: Can I change the period of an existing heartbeat?
  - id: delete_heartbeat_v1_heartbeats__heartbeat_id__delete
    intent: Delete a heartbeat
    question: How do I remove a heartbeat I no longer need?
  - id: pause_heartbeat_v1_heartbeats__heartbeat_id__pause_post
    intent: Pause a heartbeat
    question: How do I temporarily stop a heartbeat from failing?
  - id: resume_heartbeat_v1_heartbeats__heartbeat_id__resume_post
    intent: Resume a heartbeat
    question: How do I turn a paused heartbeat back on?
  phrasing_ops: 8
  slug: fettle-sh-heartbeats-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The Incidents API from fettle-sh, for incidents.
  name: fettle-sh Incidents API
  phrasing_intents:
  - id: list_incidents_v1_incidents_get
    intent: List incidents across monitors
    question: Which monitors are currently in an incident?
  - id: get_incident_summary_v1_incidents_summary_get
    intent: Summarize incident counts
    question: How many incidents are open versus resolved across the organization?
  - id: get_incident_v1_incidents__incident_id__get
    intent: Get one incident
    question: What happened in a specific incident?
  - id: acknowledge_incident_v1_incidents__incident_id__acknowledge_post
    intent: Acknowledge an incident
    question: How do I mark an incident as acknowledged?
  phrasing_ops: 4
  slug: fettle-sh-incidents-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The Integrations API from fettle-sh, for integrations.
  name: fettle-sh Integrations API
  phrasing_intents:
  - id: create_telegram_link_v1_integrations_telegram_link_post
    intent: Create a Telegram chat binding
    question: How do I bind a Telegram chat to my organization?
  - id: handle_polar_webhook_v1_integrations_polar_webhook_post
    intent: Handle Polar subscription events
    question: How does Polar subscription events update my account plan?
  phrasing_ops: 2
  slug: fettle-sh-integrations-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The Invitations API from fettle-sh, for invitations.
  name: fettle-sh Invitations API
  phrasing_intents:
  - id: list_incoming_invitations_v1_invites_get
    intent: List pending invitations
    question: Which organization invitations have I received but not accepted?
  - id: accept_invitation_v1_invites_accept_post
    intent: Accept an invitation by token
    question: How do I accept an organization invitation I received by email?
  - id: preview_invitation_v1_invites__token__get
    intent: Preview an invitation before accepting
    question: What organization and role does an invitation offer before I accept it?
  - id: accept_invitation_by_id_v1_invites__invitation_id__accept_post
    intent: Accept an invitation by ID
    question: How do I accept an invitation using its ID?
  - id: decline_invitation_v1_invites__invitation_id__decline_post
    intent: Decline an invitation
    question: How do I turn down an organization invitation?
  phrasing_ops: 5
  slug: fettle-sh-invitations-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The Maintenance Windows API from fettle-sh, for maintenance windows.
  name: fettle-sh Maintenance Windows API
  phrasing_intents:
  - id: create_maintenance_window_v1_maintenance_windows_post
    intent: Create a maintenance window
    question: How do I schedule a maintenance window for my monitors?
  - id: list_maintenance_windows_v1_maintenance_windows_get
    intent: List maintenance windows
    question: Which maintenance windows are scheduled for my organization?
  - id: list_active_maintenance_windows_v1_maintenance_windows_active_get
    intent: List currently active maintenance windows
    question: Which maintenance windows are active right now?
  - id: preview_maintenance_window_v1_maintenance_windows_preview_post
    intent: Preview a maintenance schedule
    question: What would a maintenance window look like before I create it?
  - id: get_maintenance_window_v1_maintenance_windows__window_id__get
    intent: Get a maintenance window
    question: What are the details and next occurrences of one maintenance window?
  - id: update_maintenance_window_v1_maintenance_windows__window_id__patch
    intent: Update a maintenance window
    question: Can I change the start time or duration of an existing maintenance window?
  - id: delete_maintenance_window_v1_maintenance_windows__window_id__delete
    intent: Delete a maintenance window
    question: How do I remove a maintenance window?
  - id: get_effective_maintenance_window_v1_maintenance_windows__window_id__effective_get
    intent: Get a maintenance window's effective schedule at a time
    question: What did a maintenance window cover at a past moment?
  phrasing_ops: 8
  slug: fettle-sh-maintenance-windows-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The Monitors API from fettle-sh, for monitors.
  name: fettle-sh Monitors API
  phrasing_intents:
  - id: create_monitor_v1_monitors_post
    intent: Create a monitor
    question: How do I create a new uptime monitor for a target?
  - id: list_monitors_v1_monitors_get
    intent: List monitors
    question: Which monitors are down in my organization?
  - id: precheck_monitor_target_v1_monitors_precheck_post
    intent: Probe a target before creating a monitor
    question: Is a host already down before I create a monitor for it?
  - id: list_minimal_monitors_v1_monitors_minimal_get
    intent: List monitor IDs for a selector
    question: How do I get a compact list of monitor IDs for a dropdown selector?
  - id: get_exposed_ports_preset_v1_monitors_presets_exposed_ports_get
    intent: Get the exposed ports preset
    question: Which ports should I watch for being open on my server?
  - id: get_monitors_summary_v1_monitors_summary_get
    intent: Summarize monitors by status and uptime
    question: How many of my monitors are down right now?
  - id: get_monitors_uptime_batch_v1_monitors_uptime_batch_post
    intent: Get uptime windows for selected monitors
    question: How do I get uptime windows for a batch of owned monitors?
  - id: bulk_update_monitor_tags_v1_monitors_tags_post
    intent: Add or remove tags across monitors
    question: How do I tag several monitors with the same tag at once?
  phrasing_ops: 22
  slug: fettle-sh-monitors-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The OAuth API from fettle-sh, for oauth.
  name: fettle-sh OAuth API
  phrasing_intents:
  - id: get_authorization_request_v1_oauth_authorization_requests__request_id__get
    intent: View an OAuth connection request
    question: Which app wants to connect to my account and what access does it ask for?
  - id: decide_authorization_v1_oauth_authorization_requests__request_id__decision_post
    intent: Approve or deny an OAuth connection request
    question: How do I allow an app to connect to my account?
  - id: list_grants_v1_oauth_grants_get
    intent: List connected AI apps
    question: Which AI apps are connected to my organization?
  - id: revoke_grant_v1_oauth_grants__grant_id__delete
    intent: Revoke an app's access
    question: How do I disconnect an AI app from my account?
  phrasing_ops: 4
  slug: fettle-sh-oauth-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The Organizations API from fettle-sh, for organizations.
  name: fettle-sh Organizations API
  phrasing_intents:
  - id: create_organization_v1_orgs_post
    intent: Create an organization
    question: How do I create a new organization?
  - id: list_my_organizations_v1_orgs_get
    intent: List the organizations I belong to
    question: Which organizations do I belong to, and what role do I have in each?
  - id: update_organization_v1_orgs_patch
    intent: Rename or change the active organization's timezone
    question: Can I rename the organization I'm active in?
  - id: delete_organization_v1_orgs_delete
    intent: Delete the active organization
    question: How do I delete the organization my account is currently active in?
  - id: get_current_organization_v1_orgs_current_get
    intent: Get the active organization
    question: Which organization is my account currently active in?
  - id: list_members_v1_orgs_members_get
    intent: List members of the active organization
    question: Who are the members of the organization I'm active in?
  - id: change_member_role_v1_orgs_members__user_id__patch
    intent: Change a member's role in the active organization
    question: How do I promote or demote a member in my current organization?
  - id: remove_member_v1_orgs_members__user_id__delete
    intent: Remove a member from the active organization
    question: How do I remove someone from the organization I'm active in?
  phrasing_ops: 13
  slug: fettle-sh-organizations-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The Plans API from fettle-sh, for plans.
  name: fettle-sh Plans API
  phrasing_intents:
  - id: get_plans_limits_v1_plans_limits_get
    intent: List subscription tiers and their limits
    question: What feature limits does each subscription tier have?
  - id: get_plan_usage_v1_plans_usage_get
    intent: Check my organization's plan usage
    question: How much of my plan's limits have I used?
  phrasing_ops: 2
  slug: fettle-sh-plans-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The Promo codes API from fettle-sh, for promo codes.
  name: fettle-sh Promo codes API
  phrasing_intents:
  - id: redeem_promo_code_v1_promo_codes_redeem_post
    intent: Redeem a promo code for my organization
    question: How do I redeem a promo code to upgrade my organization's plan?
  phrasing_ops: 1
  slug: fettle-sh-promo-codes-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The Pulse (public) API from fettle-sh, for pulse (public).
  name: fettle-sh Pulse (public) API
  phrasing_intents:
  - id: get_pulse_public_pulse_get
    intent: Get the Pulse landing-hero payload
    question: What does the Pulse landing-hero show to anonymous visitors?
  phrasing_ops: 1
  slug: fettle-sh-pulse-public-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The Regions API from fettle-sh, for regions.
  name: fettle-sh Regions API
  phrasing_intents:
  - id: list_regions_v1_regions_get
    intent: List available check regions
    question: Which regions can I run checks against?
  phrasing_ops: 1
  slug: fettle-sh-regions-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The Status pages API from fettle-sh, for status pages.
  name: fettle-sh Status pages API
  phrasing_intents:
  - id: create_status_page_v1_status_pages_post
    intent: Create a status page
    question: How do I create a status page for my organization?
  - id: list_status_pages_v1_status_pages_get
    intent: List status pages
    question: Which status pages does my organization have?
  - id: check_slug_availability_v1_status_pages_slug_available_get
    intent: Check a status page slug is free
    question: Is a public slug still available for a status page?
  - id: get_status_page_v1_status_pages__page_id__get
    intent: Get a status page and its layout
    question: What does a status page's layout look like?
  - id: update_status_page_v1_status_pages__page_id__patch
    intent: Update a status page's public settings
    question: Can I rename a status page or change its description?
  - id: delete_status_page_v1_status_pages__page_id__delete
    intent: Delete a status page
    question: How do I delete a status page and free its slug?
  - id: preview_status_page_v1_status_pages__page_id__preview_get
    intent: Preview a status page
    question: Can I preview a status page including unpublished drafts?
  - id: replace_status_page_layout_v1_status_pages__page_id__layout_put
    intent: Replace a status page's layout
    question: How do I change the groups and components on a status page?
  phrasing_ops: 15
  slug: fettle-sh-status-pages-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The Status pages (public) API from fettle-sh, for status pages (public).
  name: fettle-sh Status pages (public) API
  phrasing_intents:
  - id: confirm_subscription_public_status_pages_subscriptions_confirm_post
    intent: Confirm a status page subscription
    question: How do I confirm a status page email subscription with the token?
  - id: unsubscribe_public_status_pages_subscriptions_unsubscribe_post
    intent: Unsubscribe from status page emails
    question: How do I unsubscribe from status page incident emails?
  - id: subscribe_to_status_page_public_status_pages__slug__subscribe_post
    intent: Subscribe an email to a status page
    question: How do I subscribe an email to incident notifications for a status page?
  - id: get_public_status_page_public_status_pages__slug__get
    intent: Get a public status page
    question: What is the status of a public status page?
  phrasing_ops: 4
  slug: fettle-sh-status-pages-public-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The System API from fettle-sh, for system.
  name: fettle-sh System API
  phrasing_intents:
  - id: check_liveness_live__get
    intent: Check liveness
    question: Is the process running and serving requests?
  - id: check_readiness_ready__get
    intent: Check readiness
    question: Is the service ready to take traffic?
  - id: check_health_health__get
    intent: Check health of services
    question: Are PostgreSQL, Redis and NATS healthy?
  - id: get_utc_time_time__get
    intent: Get the current UTC time
    question: What is the current UTC time?
  phrasing_ops: 4
  slug: fettle-sh-system-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The Tags API from fettle-sh, for tags.
  name: fettle-sh Tags API
  phrasing_intents:
  - id: list_tags_v1_tags_get
    intent: List tags and their usage
    question: Which tags are used across my monitors and heartbeats, and how many each carries?
  - id: rename_tag_v1_tags_patch
    intent: Rename a tag
    question: Can I rename a tag so monitors keep using it?
  - id: delete_tag_v1_tags_delete
    intent: Delete a tag
    question: How do I remove a tag that is no longer used?
  phrasing_ops: 3
  slug: fettle-sh-tags-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The Tools (public) API from fettle-sh, for tools (public).
  name: fettle-sh Tools (public) API
  phrasing_intents:
  - id: public_ssl_check
    intent: Check a host's TLS certificate
    question: How long is a host's TLS certificate valid?
  - id: public_multi_region_check
    intent: Check a URL from every region
    question: How fast is my site from each of your monitoring regions?
  phrasing_ops: 2
  slug: fettle-sh-tools-public-api
- baseURL: https://api.fettle.sh
  baseurl_source: declared
  description: The Users API from fettle-sh, for users.
  name: fettle-sh Users API
  phrasing_intents:
  - id: start_oauth_v1_users_auth_oauth__provider__start_get
    intent: Start signing in with Google or GitHub
    question: How do I let a user sign in with their Google or GitHub account?
  - id: signup_user_v1_users_auth_register_post
    intent: Create a user account
    question: How do I create a new user account with a password?
  - id: send_verification_email_v1_users_auth_verification_email_post
    intent: Send a verification email
    question: How do I resend the email verification link to a user?
  - id: verify_email_v1_users_auth_verify_get
    intent: Verify a user's email
    question: How do I confirm a user's email address with the token?
  - id: login_user_v1_users_auth_login_post
    intent: Log in a user
    question: How do I authenticate a user and get an access token?
  - id: get_access_by_refresh_v1_users_auth_login_refresh_post
    intent: Refresh the access token
    question: How do I get a new access token when the old one expires?
  - id: logout_user_v1_users_auth_logout_post
    intent: Log out the current user
    question: How do I sign out the user on this device?
  - id: send_reset_password_request_v1_users_auth_password_reset_post
    intent: Email a password reset link
    question: How do I send a user a link to reset their password?
  phrasing_ops: 18
  slug: fettle-sh-users-api
artifact_total: 41
asyncapis:
- description: ''
  name: Fettle Sh Webhooks
  slug: fettle-sh-webhooks
common:
- group: other
  href: https://artifacts.apis.io/fettle-sh/capabilities/fettle-sh-capability-edges.yml
  title: fettle-sh Business Capability Map
  type: CapabilityMap
  url: capabilities/fettle-sh-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/fettle-sh/rules/fettle-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/fettle-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/fettle-sh/json-ld/fettle-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fettle-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/fettle-sh/vocabulary/fettle-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fettle-sh-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fettle-sh/conformance/fettle-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fettle-sh-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/fettle-sh/plans/fettle-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fettle-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fettle-sh/asyncapi/fettle-sh-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fettle-sh-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fettle-sh/data-model/fettle-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fettle-sh-data-model.yml
- group: auth
  href: https://artifacts.apis.io/fettle-sh/security/fettle-sh-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fettle-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fettle-sh/authentication/fettle-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fettle-sh-authentication.yml
- group: design
  href: https://artifacts.apis.io/fettle-sh/errors/fettle-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fettle-sh-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/fettle-sh/llms/fettle-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fettle-sh-llms.txt
- group: auth
  href: https://artifacts.apis.io/fettle-sh/well-known/fettle-sh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fettle-sh-security.txt
- group: agent
  href: https://artifacts.apis.io/fettle-sh/well-known/fettle-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fettle-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/fettle-sh/hosts/fettle-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fettle-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/fettle-sh/vendors/fettle-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fettle-sh-vendors.yml
- group: build
  href: https://artifacts.apis.io/fettle-sh/packages/fettle-sh-packages.yml
  title: ''
  type: SDKs
  url: packages/fettle-sh-packages.yml
- group: build
  href: https://artifacts.apis.io/fettle-sh/packages/fettle-sh-packages.yml
  title: ''
  type: Packages
  url: packages/fettle-sh-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fettle.sh/fettle-platform
- group: start
  title: ''
  type: Login
  url: https://fettle.sh/login
- group: start
  title: ''
  type: GettingStarted
  url: https://fettle.sh/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/fettle-sh/security/fettle-sh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fettle-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fettle-sh/security/fettle-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fettle-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fettle.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://fettle.sh/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://fettle.sh/pricing
- group: company
  title: ''
  type: Blog
  url: https://fettle.sh/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fettle.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fettle.sh/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://api.fettle.sh/public-api/docs
- group: commercial
  href: https://artifacts.apis.io/fettle-sh/terms/fettle-sh-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fettle-sh-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fettle-sh/privacy/fettle-sh-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fettle-sh-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fettle-sh/eligibility/fettle-sh-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fettle-sh-eligibility.yml
created: '2026-10-30'
description: Fettle provides hosted uptime monitoring services tailored for developers and their AI agents. It offers HTTP, TCP, ping, DNS, SSL checks across multiple regions, along with cron job heartbeats. The platform includes a public REST API and an MCP server on every plan, enabling integration and automation for monitoring tasks. Paid plans start at $9/month, with a free tier available.
finops:
- has_sources: true
  method: derived
  name: fettle-sh Finops
  primary_unit: subscription
  service_category: ''
  slug: fettle-sh-finops
  template: false
image: https://fettle.sh/og/home?v=sha-0cd041cbeb92
json_schemas:
- name: HeartbeatRead
  property_count: 17
  slug: fettle-sh-heartbeat-read
- name: IncidentRead
  property_count: 14
  slug: fettle-sh-incident-read
- name: MonitorRead
  property_count: 23
  slug: fettle-sh-monitor-read
- name: SslCheckResponse
  property_count: 17
  slug: fettle-sh-ssl-check-response
- name: StatusPagePublicRead
  property_count: 12
  slug: fettle-sh-status-page-public-read
- name: SubscriptionSummary
  property_count: 13
  slug: fettle-sh-subscription-summary
jsonld:
- class_count: 120
  name: Fettle Sh Context
  property_count: 174
  slug: fettle-sh-context
layout: provider
modified: '2026-10-30'
name: fettle-sh
nav: Providers
network: true
overview: 'fettle-sh publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including API Keys API, Badges (public) API, Billing API, and 21 more. Tagged areas include Monitoring, Uptime, Developers, and AI Agents.


  The fettle-sh catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  fettle-sh''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, API reference, and 27 more developer resources.'
plans:
- name: fettle-sh Plans Pricing
  plan_count: 5
  slug: fettle-sh-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: fettle-sh Rate Limits
  slug: fettle-sh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: fettle-sh API Rules
  rule_count: 12
  severity_counts:
    error: 6
    hint: 0
    info: 2
    warn: 4
  slug: fettle-sh-rules
scopes:
- name: fettle-sh Scopes
  scope_count: 2
  slug: fettle-sh-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 63.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.95
  coverage:
    artifact_dirs: 42
    catalog_earned: 81.2
    catalog_earned_first_party: 24.0
    catalog_gap: 33.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 66.9
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 64.3
  previous_composite: 63.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fettle-sh/fettle-sh-2026-11-03T131943.png
security:
- kind: authentication
  name: fettle-sh Authentication
  slug: fettle-sh-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: fettle-sh Domain Security
  slug: fettle-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: fettle-sh Vulnerability Disclosure
  slug: fettle-sh-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: monitor-management
  slug: fettle-sh-monitor-management
  url: https://artifacts.apis.io/fettle-sh/skills/fettle-sh-monitor-management.md
slug: fettle-sh
tags:
- Monitoring
- Uptime
- Developers
- AI Agents
website: https://fettle.sh/
---
