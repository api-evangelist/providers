---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 3
  name: PydanticAI Agentic Access
  operation_count: 83
  slug: pydantic-ai-agentic-access
  summary_line: 83 operations · 42 acting · 3 human-in-the-loop
api_count: 4
apis:
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The Alerts API from PydanticAI — 2 operation(s) for alerts.
  name: PydanticAI Alerts API
  phrasing_intents:
  - id: list_alerts_v1_projects__project_id__alerts__get
    intent: List a project's alerts
    question: Which alerts are configured for my project?
  - id: create_alert_v1_projects__project_id__alerts__post
    intent: Create an alert
    question: How do I get notified when my logs cross a threshold?
  - id: get_alert_v1_projects__project_id__alerts__alert_id___get
    intent: Get an alert
    question: What query and frequency does a specific alert use?
  - id: update_alert_v1_projects__project_id__alerts__alert_id___put
    intent: Update an alert
    question: Can I change the query or frequency of an existing alert?
  - id: delete_alert_v1_projects__project_id__alerts__alert_id___delete
    intent: Delete an alert
    question: How do I remove an alert I no longer need?
  phrasing_ops: 5
  slug: pydantic-ai-alerts-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The API Keys API from PydanticAI — 2 operation(s) for api keys.
  name: PydanticAI API Keys API
  phrasing_intents:
  - id: list_organization_api_keys_v1_api_keys__get
    intent: List organization API keys
    question: Which API keys does my organization have?
  - id: create_organization_api_key_v1_api_keys__post
    intent: Create an organization API key
    question: How do I create an API key scoped to a single project?
  - id: update_organization_api_key_v1_api_keys__api_key_id___patch
    intent: Update an organization API key
    question: Can I change the description of an existing API key?
  - id: revoke_organization_api_key_v1_api_keys__api_key_id___delete
    intent: Revoke an organization API key
    question: How do I stop an API key from authenticating?
  phrasing_ops: 4
  slug: pydantic-ai-api-keys-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The Audit Logs API from PydanticAI — 2 operation(s) for audit logs.
  name: PydanticAI Audit Logs API
  phrasing_intents:
  - id: list_audit_logs_v1_audit_logs__get
    intent: List organization audit logs
    question: Who changed what in my organization's account recently?
  - id: get_audit_log_v1_audit_logs__audit_log_id___get
    intent: Get one audit log
    question: What exactly happened in a particular audit log entry?
  phrasing_ops: 2
  slug: pydantic-ai-audit-logs-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The Billing API from PydanticAI — 1 operation(s) for billing.
  name: PydanticAI Billing API
  phrasing_intents:
  - id: get_billing_usage_v1_billing_usage__get
    intent: Get billing usage for a period
    question: How much did I use Logfire this billing period?
  phrasing_ops: 1
  slug: pydantic-ai-billing-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The Channels API from PydanticAI — 2 operation(s) for channels.
  name: PydanticAI Channels API
  phrasing_intents:
  - id: list_channels_v1_channels__get
    intent: List notification channels
    question: Which notification channels are set up for my project?
  - id: create_channel_v1_channels__post
    intent: Create a notification channel
    question: How do I add a new channel to send alerts to?
  - id: get_channel_v1_channels__channel_id___get
    intent: Get a notification channel
    question: What config does one notification channel have?
  - id: update_channel_v1_channels__channel_id___put
    intent: Update a notification channel
    question: How do I change the configuration of an existing channel?
  - id: delete_channel_v1_channels__channel_id___delete
    intent: Delete a notification channel
    question: How do I remove a notification channel?
  phrasing_ops: 5
  slug: pydantic-ai-channels-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The Dashboards API from PydanticAI — 2 operation(s) for dashboards.
  name: PydanticAI Dashboards API
  phrasing_intents:
  - id: list_dashboards_v1_projects__project_id__dashboards__get
    intent: List a project's dashboards
    question: What dashboards exist in my project?
  - id: create_dashboard_v1_projects__project_id__dashboards__post
    intent: Create a dashboard
    question: How do I add a new dashboard to a project?
  - id: get_dashboard_v1_projects__project_id__dashboards__dashboard_id___get
    intent: Get a dashboard
    question: What does a specific dashboard in my project contain?
  - id: update_dashboard_v1_projects__project_id__dashboards__dashboard_id___put
    intent: Update a dashboard
    question: How do I change an existing dashboard's name or definition?
  - id: delete_dashboard_v1_projects__project_id__dashboards__dashboard_id___delete
    intent: Delete a dashboard
    question: How do I remove a dashboard from a project?
  phrasing_ops: 5
  slug: pydantic-ai-dashboards-api
- baseURL: https://pydantic.dev/api/v1
  baseurl_source: spec
  conformant_ops: 1
  description: The discovery API from PydanticAI — 1 operation(s) for discovery.
  name: PydanticAI Discovery API
  phrasing_intents:
  - id: listApiSpecs
    intent: List region-specific Logfire API specs
    question: Which OpenAPI specs exist for the Logfire API in each region?
  phrasing_ops: 1
  slug: pydantic-ai-discovery-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The Group Mappings API from PydanticAI — 2 operation(s) for group mappings.
  name: PydanticAI Group Mappings API
  phrasing_intents:
  - id: get_group_mappings_v1_group_mappings__get
    intent: Get the group-organization mapping
    question: Which organizations are mapped to which groups in the platform config?
  - id: update_group_mappings_v1_group_mappings__put
    intent: Update the group-organization mapping
    question: How do I map organizations to groups in the platform config?
  - id: get_group_mappings_v1_instance_group_mappings__get
    intent: Get the instance group-organization mapping
    question: What group mapping does the instance config use?
  - id: update_group_mappings_v1_instance_group_mappings__put
    intent: Replace the admin group-to-organization mapping
    question: How does a self-hosted instance administrator change which groups map to which organizations?
  phrasing_ops: 4
  slug: pydantic-ai-group-mappings-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The Instance API from PydanticAI — 3 operation(s) for instance.
  name: PydanticAI Instance API
  phrasing_intents:
  - id: list_instance_organizations_v1_instance_organizations__get
    intent: List organizations on the instance
    question: Which organizations exist across my self-hosted instance?
  - id: create_instance_organization_v1_instance_organizations__post
    intent: Create an organization on the instance
    question: How do I create a new organization for my self-hosted instance?
  - id: list_instance_usage_report_v1_instance_usage_report__get
    intent: List monthly usage across the instance
    question: How much has each organization used this month on my instance?
  - id: get_group_mappings_v1_instance_group_mappings__get
    intent: Get the group-to-organization mapping
    question: Which groups map to which organizations in the instance config?
  - id: update_group_mappings_v1_instance_group_mappings__put
    intent: Update the group-to-organization mapping
    question: How do I change which groups map to which organizations?
  phrasing_ops: 5
  slug: pydantic-ai-instance-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The Invitations API from PydanticAI — 1 operation(s) for invitations.
  name: PydanticAI Invitations API
  phrasing_intents:
  - id: list_organization_invitations_v1_invitations__get
    intent: List organization invitations
    question: Who has been invited to my organization?
  - id: create_organization_invitation_v1_invitations__post
    intent: Invite someone to the organization
    question: How do I invite a teammate to my organization?
  phrasing_ops: 2
  slug: pydantic-ai-invitations-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The Members API from PydanticAI — 2 operation(s) for members.
  name: PydanticAI Members API
  phrasing_intents:
  - id: list_members_v1_members__get
    intent: List members of my organization
    question: Who are the members of my organization?
  - id: update_member_v1_members__user_id___patch
    intent: Change a member's role
    question: How do I promote or demote a member in my organization?
  - id: delete_member_v1_members__user_id___delete
    intent: Remove a member from my organization
    question: How do I remove someone from my organization?
  phrasing_ops: 3
  slug: pydantic-ai-members-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The Organizations API from PydanticAI — 3 operation(s) for organizations.
  name: PydanticAI Organizations API
  phrasing_intents:
  - id: list_organizations_v1_organizations__get
    intent: List self-hosted organizations
    question: Which self-hosted organizations exist in my instance?
  - id: create_organization_v1_organizations__post
    intent: Create a self-hosted organization
    question: How do I create an organization on a self-hosted instance?
  - id: get_organization_v1_organizations__organization_id___get
    intent: Get a self-hosted organization
    question: What are the details of one self-hosted organization?
  - id: update_organization_v1_organizations__organization_id___put
    intent: Update a self-hosted organization
    question: How do I change the billing email of a self-hosted organization?
  - id: delete_organization_v1_organizations__organization_id___delete
    intent: Delete a self-hosted organization
    question: How do I delete an organization from a self-hosted instance?
  - id: create_self_hosted_organization_invitation_v1_organizations__organization_id__invitations__post
    intent: Invite someone to a self-hosted org
    question: How do I invite a user to a self-hosted organization?
  phrasing_ops: 6
  slug: pydantic-ai-organizations-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The Projects API from PydanticAI — 16 operation(s) for projects.
  name: PydanticAI Projects API
  phrasing_intents:
  - id: list_projects_v1_projects__get
    intent: List projects
    question: Which projects do I have access to?
  - id: create_project_v1_projects__post
    intent: Create a project
    question: How do I create a new project?
  - id: get_project_info_v1_projects__project_id___get
    intent: Get a project's details
    question: What are the details of one project?
  - id: update_project_v1_projects__project_id___put
    intent: Update a project
    question: Can I rename a project?
  - id: delete_project_v1_projects__project_id___delete
    intent: Delete a project
    question: How do I delete a project?
  - id: list_dashboards_v1_projects__project_id__dashboards__get
    intent: List a project's dashboards
    question: Which dashboards exist in a project?
  - id: create_dashboard_v1_projects__project_id__dashboards__post
    intent: Create a dashboard
    question: How do I add a new dashboard to a project?
  - id: get_dashboard_v1_projects__project_id__dashboards__dashboard_id___get
    intent: Get a dashboard
    question: What is the definition of one dashboard?
  phrasing_ops: 29
  slug: pydantic-ai-projects-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The SCIM API from PydanticAI — 8 operation(s) for scim.
  name: PydanticAI SCIM API
  phrasing_intents:
  - id: get_users_on_prem_scim_Users_get
    intent: List users in the on-prem SCIM directory
    question: How do I list all users in my on-premises SCIM directory?
  - id: get_user_on_prem_scim_Users__user_email__get
    intent: Get an on-prem user
    question: How do I look up one user in the on-prem SCIM directory?
  - id: get_groups_on_prem_scim_Groups_get
    intent: List groups in the on-prem SCIM directory
    question: How do I list groups in my on-premises SCIM directory?
  - id: get_group_on_prem_scim_Groups__group_id__get
    intent: Get an on-premises SCIM group
    question: How do I look up an on-premises AD group by its SCIM ID?
  - id: update_group_on_prem_scim_Groups__group_id__patch
    intent: Update an on-prem group
    question: How do I change a group in the on-prem SCIM directory?
  - id: get_users_cloud_scim__provider_name__Users_get
    intent: List users in a cloud identity provider
    question: How do I list users in a cloud identity provider like Okta or Azure AD?
  - id: get_user_cloud_scim__provider_name__Users__user_email__get
    intent: Get a user in a cloud identity provider
    question: How do I look up one user in a cloud identity provider?
  - id: get_groups_cloud_scim__provider_name__Groups_get
    intent: List groups in a cloud identity provider
    question: How do I list groups in a cloud identity provider?
  phrasing_ops: 10
  slug: pydantic-ai-scim-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The Usage API from PydanticAI — 6 operation(s) for usage.
  name: PydanticAI Usage API
  phrasing_intents:
  - id: get_organization_daily_usage_v1_usage_daily__get
    intent: Get organization daily token usage
    question: How much token usage has my whole organization racked up each day over a date range?
  - id: get_organization_monthly_usage_v1_usage_monthly__get
    intent: Get organization monthly token usage
    question: What is my organization's total monthly token usage since account opening?
  - id: get_all_projects_daily_usage_v1_usage_projects_daily__get
    intent: Get daily usage per project
    question: How much did each of my projects use every day over a period?
  - id: get_all_projects_monthly_usage_v1_usage_projects_monthly__get
    intent: Get monthly usage per project
    question: What is each project's monthly token usage?
  - id: get_project_daily_usage_v1_usage_projects__project_id__daily__get
    intent: Get one project's daily usage
    question: How much did a single project use each day?
  - id: get_project_monthly_usage_v1_usage_projects__project_id__monthly__get
    intent: Get one project's monthly usage
    question: What is a single project's monthly token usage?
  phrasing_ops: 6
  slug: pydantic-ai-usage-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The Variables API from PydanticAI — 2 operation(s) for variables.
  name: PydanticAI Variables API
  phrasing_intents:
  - id: get_variables_config_v1_projects__project_id__variables__get
    intent: Get a project's variables configuration
    question: What does my project's variables configuration look like for remote variable providers?
  - id: create_variable_v1_projects__project_id__variables__post
    intent: Create a variable definition
    question: How do I define a new variable with a JSON schema and rollout?
  - id: get_variable_by_name_v1_projects__project_id__variables__name___get
    intent: Get a variable definition by name
    question: What is the current definition of a variable by its name?
  - id: update_variable_v1_projects__project_id__variables__name___put
    intent: Update a variable definition
    question: How do I change an existing variable's schema or rollout?
  phrasing_ops: 4
  slug: pydantic-ai-variables-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The OAuth API from PydanticAI — 6 operation(s) for oauth.
  name: PydanticAI O Auth API
  phrasing_intents:
  - id: oauth_authorize_get_oauth_authorize_get
    intent: Start an OAuth authorization redirect
    question: How do I send a user to the Logfire consent page to authorize an app?
  - id: oauth_authorize_post_oauth_authorize_post
    intent: Submit user consent for OAuth authorization
    question: How do I exchange the user's consent for an authorization code?
  - id: oauth_grantable_scopes_oauth_grantable_scopes_get
    intent: Check which scopes a user can grant
    question: Which scopes can the current user actually grant for an organization?
  - id: oauth_token_oauth_token_post
    intent: Exchange an authorization code for a token
    question: How do I turn an authorization code into an access token?
  - id: device_authorization_oauth_device_code_post
    intent: Request a device authorization code
    question: How do I get a device code so a user can authorize a device app?
  - id: oauth_register_oauth_register_post
    intent: Register an OAuth client dynamically
    question: How do I register an OAuth client without manual setup?
  - id: oauth_deregister_oauth_register__client_id__delete
    intent: Deregister an OAuth client
    question: How do I unregister an OAuth client I registered earlier?
  phrasing_ops: 7
  slug: pydantic-ai-oauth-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The Gateway API from PydanticAI, for gateway.
  name: PydanticAI Gateway API
  slug: pydantic-ai-gateway-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The Integrations API from PydanticAI, for integrations.
  name: PydanticAI Integrations API
  slug: pydantic-ai-integrations-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The Notification windows API from PydanticAI, for notification windows.
  name: PydanticAI Notification windows API
  slug: pydantic-ai-notification-windows-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The Signup API from PydanticAI, for signup.
  name: PydanticAI Signup API
  slug: pydantic-ai-signup-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The SLOs API from PydanticAI, for slos.
  name: PydanticAI SLOs API
  slug: pydantic-ai-slos-api
- baseURL: https://logfire-us.pydantic.dev/api
  baseurl_source: declared
  description: The Trust Policies API from PydanticAI, for trust policies.
  name: PydanticAI Trust Policies API
  slug: pydantic-ai-trust-policies-api
artifact_total: 83
collections:
- collection_type: postman
  name: Pydantic API Discovery Alerts API
  slug: postman-pydantic-ai-alerts-api
- collection_type: postman
  name: Pydantic API Discovery Alerts API Keys API
  slug: postman-pydantic-ai-api-keys-api
- collection_type: postman
  name: Pydantic API Discovery Alerts Audit Logs API
  slug: postman-pydantic-ai-audit-logs-api
- collection_type: postman
  name: Pydantic API Discovery Alerts Billing API
  slug: postman-pydantic-ai-billing-api
- collection_type: postman
  name: Pydantic API Discovery Alerts Channels API
  slug: postman-pydantic-ai-channels-api
- collection_type: postman
  name: Pydantic API Discovery Alerts Dashboards API
  slug: postman-pydantic-ai-dashboards-api
- collection_type: postman
  name: Pydantic API Alerts discovery API
  slug: postman-pydantic-ai-discovery-api
- collection_type: postman
  name: Pydantic API Discovery Alerts Group Mappings API
  slug: postman-pydantic-ai-group-mappings-api
- collection_type: postman
  name: Pydantic API Discovery Alerts Instance API
  slug: postman-pydantic-ai-instance-api
- collection_type: postman
  name: Pydantic API Discovery Alerts Invitations API
  slug: postman-pydantic-ai-invitations-api
- collection_type: postman
  name: Pydantic API Discovery Alerts Members API
  slug: postman-pydantic-ai-members-api
- collection_type: postman
  name: Pydantic API Discovery Alerts OAuth API
  slug: postman-pydantic-ai-oauth-api
- collection_type: postman
  name: Pydantic API Discovery Alerts Organizations API
  slug: postman-pydantic-ai-organizations-api
- collection_type: postman
  name: Pydantic API Discovery Alerts Projects API
  slug: postman-pydantic-ai-projects-api
- collection_type: postman
  name: Pydantic API Discovery Alerts SCIM API
  slug: postman-pydantic-ai-scim-api
- collection_type: postman
  name: Pydantic API Discovery Alerts Usage API
  slug: postman-pydantic-ai-usage-api
- collection_type: postman
  name: Pydantic API Discovery Alerts Variables API
  slug: postman-pydantic-ai-variables-api
- collection_type: open
  name: Pydantic API Discovery Alerts API
  slug: open-pydantic-ai-alerts-api
- collection_type: open
  name: Pydantic API Discovery Alerts API Keys API
  slug: open-pydantic-ai-api-keys-api
- collection_type: open
  name: Pydantic API Discovery Alerts Audit Logs API
  slug: open-pydantic-ai-audit-logs-api
- collection_type: open
  name: Pydantic API Discovery Alerts Billing API
  slug: open-pydantic-ai-billing-api
- collection_type: open
  name: Pydantic API Discovery Alerts Channels API
  slug: open-pydantic-ai-channels-api
- collection_type: open
  name: Pydantic API Discovery Alerts Dashboards API
  slug: open-pydantic-ai-dashboards-api
- collection_type: open
  name: Pydantic API Alerts discovery API
  slug: open-pydantic-ai-discovery-api
- collection_type: open
  name: Pydantic API Discovery Alerts Group Mappings API
  slug: open-pydantic-ai-group-mappings-api
- collection_type: open
  name: Pydantic API Discovery Alerts Instance API
  slug: open-pydantic-ai-instance-api
- collection_type: open
  name: Pydantic API Discovery Alerts Invitations API
  slug: open-pydantic-ai-invitations-api
- collection_type: open
  name: Pydantic API Discovery Alerts Members API
  slug: open-pydantic-ai-members-api
- collection_type: open
  name: Pydantic API Discovery Alerts OAuth API
  slug: open-pydantic-ai-oauth-api
- collection_type: open
  name: Pydantic API Discovery Alerts Organizations API
  slug: open-pydantic-ai-organizations-api
- collection_type: open
  name: Pydantic API Discovery Alerts Projects API
  slug: open-pydantic-ai-projects-api
- collection_type: open
  name: Pydantic API Discovery Alerts SCIM API
  slug: open-pydantic-ai-scim-api
- collection_type: open
  name: Pydantic API Discovery Alerts Usage API
  slug: open-pydantic-ai-usage-api
- collection_type: open
  name: Pydantic API Discovery Alerts Variables API
  slug: open-pydantic-ai-variables-api
common:
- group: commercial
  href: https://artifacts.apis.io/pydantic-ai/finops/pydantic-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/pydantic-ai-finops.yml
- group: operate
  href: https://artifacts.apis.io/pydantic-ai/rate-limits/pydantic-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pydantic-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pydantic-ai/plans/pydantic-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pydantic-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pydantic-ai/rules/pydantic-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/pydantic-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/pydantic-ai/rules/pydantic-ai-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/pydantic-ai-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/pydantic-ai/json-ld/pydantic-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pydantic-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/pydantic-ai/vocabulary/pydantic-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pydantic-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pydantic-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pydantic-ai/data-model/pydantic-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pydantic-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/pydantic-ai/cli/pydantic-ai-cli.yml
  title: ''
  type: CLI
  url: cli/pydantic-ai-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://pydantic.dev/security
- group: design
  href: https://artifacts.apis.io/pydantic-ai/errors/pydantic-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pydantic-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pydantic-ai/conformance/pydantic-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pydantic-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/pydantic-ai/overlays/pydantic-ai-alerts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pydantic-ai-alerts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pydantic-ai/llms/pydantic-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pydantic-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/pydantic-ai/well-known/pydantic-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pydantic-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/pydantic-ai/well-known/pydantic-ai-security-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pydantic-ai-security-security.txt
- group: agent
  href: https://artifacts.apis.io/pydantic-ai/well-known/pydantic-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pydantic-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pydantic-ai/hosts/pydantic-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pydantic-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/pydantic-ai/integrations/pydantic-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pydantic-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pydantic-ai/vendors/pydantic-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pydantic-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/pydantic-ai/packages/pydantic-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/pydantic-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/pydantic-ai/packages/pydantic-ai-packages.yml
  title: ''
  type: Packages
  url: packages/pydantic-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pydantic.dev/legal/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://pydantic.dev/security
- group: operate
  title: ''
  type: Roadmap
  url: https://pydantic.dev/articles/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pydantic.dev/legal/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://pydantic.dev/signup
- group: docs
  title: ''
  type: APIReference
  url: https://pydantic.dev/llms.txt
- group: agent
  href: https://artifacts.apis.io/pydantic-ai/mcp/pydantic-ai-logfire-us-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pydantic-ai-logfire-us-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pydantic-ai/mcp/pydantic-ai-logfire-eu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pydantic-ai-logfire-eu-mcp.yml
- group: other
  href: https://artifacts.apis.io/pydantic-ai/capabilities/pydantic-ai-capability-edges.yml
  title: PydanticAI Business Capability Map
  type: X-CapabilityMap
  url: capabilities/pydantic-ai-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/pydantic/pydantic-ai/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/pydantic/pydantic-ai/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/pydantic/pydantic-ai/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/pydantic/pydantic-ai/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/pydanticai/overview
- group: other
  href: https://artifacts.apis.io/pydantic-ai/a2a/pydantic-ai-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/pydantic-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/pydantic-ai/agentic-access/pydantic-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pydantic-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pydantic-ai/security/pydantic-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pydantic-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pydantic-ai/security/pydantic-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pydantic-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pydantic-ai/security/pydantic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pydantic-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pydantic-ai/authentication/pydantic-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pydantic-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pydantic-ai/scopes/pydantic-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pydantic-ai-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://pydantic.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://pydantic.dev/docs/ai/overview/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pydantic
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/pydantic/pydantic-ai
- group: company
  title: ''
  type: Blog
  url: https://pydantic.dev/articles
- group: operate
  title: ''
  type: ChangeLog
  url: https://pydantic.dev/docs/ai/changelog/
- group: commercial
  title: ''
  type: Pricing
  url: https://pydantic.dev/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://logfirestatus.pydantic.dev/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pydantic
- group: other
  title: ''
  type: X
  url: https://x.com/pydantic
- group: other
  title: ''
  type: PyPI
  url: https://pypi.org/project/pydantic-ai/
- group: operate
  title: ''
  type: Support
  url: mailto:hello@pydantic.dev
- group: other
  href: https://artifacts.apis.io/pydantic-ai/compliance/pydantic-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pydantic-ai-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/pydantic-ai/data-license/pydantic-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pydantic-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pydantic/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pydantic/logfire
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pydantic/monty
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pydantic/genai-prices
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://pydantic.dev/.well-known/agent-skills/index.json
created: '2026-06-12'
description: PydanticAI is an open-source, model-agnostic Python agent framework built by the Pydantic team, designed to bring the ergonomic, type-safe design philosophy of FastAPI to production-grade generative AI application development. It provides structured outputs, dependency injection, and first-class support for leading model providers including OpenAI, Anthropic, Google Gemini, xAI, AWS Bedrock, Cohere, Mistral, Groq, and many more. The framework integrates seamlessly with Pydantic Logfire for OpenTelemetry-based observability, and includes pydantic-graph for complex agentic workflows, pydantic-evals for systematic agent evaluation, and clai for a CLI chat interface. PydanticAI is maintained by Pydantic, a London-based developer tooling company backed by Sequoia Capital, and forms a core part of their end-to-end AI engineering stack.
finops:
- has_sources: true
  method: derived
  name: PydanticAI Finops
  primary_unit: subscription
  service_category: ''
  slug: pydantic-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: AlertRead
  property_count: 16
  slug: logfire-alert
- name: APIKeyRead
  property_count: 18
  slug: logfire-api-key
- name: AuditLogInfoRead
  property_count: 9
  slug: logfire-audit-log
- name: DashboardDefinitionRead
  property_count: 3
  slug: logfire-dashboard
- name: OrganizationMemberReadV1
  property_count: 8
  slug: logfire-member
- name: OrganizationReadV1
  property_count: 19
  slug: logfire-organization
- name: ProjectRead
  property_count: 6
  slug: logfire-project
jsonld:
- class_count: 43
  name: Pydantic Ai Context
  property_count: 0
  slug: pydantic-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at logfire-us.pydantic.dev over HTTP.
  name: Pydantic Logfire MCP (US region)
  slug: pydantic-logfire-mcp-us-region
- description: Remote MCP server at logfire-eu.pydantic.dev over HTTP.
  name: Pydantic Logfire MCP (EU region)
  slug: pydantic-logfire-mcp-eu-region
modified: '2026-06-12'
name: PydanticAI
nav: Providers
network: true
overview: 'PydanticAI publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Alerts API, API Keys API, Audit Logs API, and 20 more. Tagged areas include Artificial Intelligence, Agents, Python, LLM, and Type Safety.


  The PydanticAI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  PydanticAI''s developer surface includes CLI, signup flow, API reference, authentication, documentation, engineering blog, changelog, and 56 more developer resources.'
plans:
- name: PydanticAI Plans Pricing
  plan_count: 4
  slug: pydantic-ai-plans-pricing
- name: PydanticAI Price Estimates
  plan_count: 0
  slug: pydantic-ai-price-estimates
random_paper: 27
rate_limits:
- limit_count: 6
  name: PydanticAI Rate Limits
  slug: pydantic-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: PydanticAI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: pydantic-ai-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: PydanticAI API Rules
  rule_count: 72
  severity_counts:
    error: 46
    hint: 0
    info: 5
    warn: 21
  slug: pydantic-ai-rules
scopes:
- name: PydanticAI Scopes
  scope_count: 38
  slug: pydantic-ai-scopes
  summary_line: 38 scopes · authorizationCode
score:
  band: exemplar
  composite: 72.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.3
      facet: regulatory
      mean: 15.1
      score: 43.8
      weight: 0.15
    - against: base
      contribution: -0.29
      facet: open_source
      score: 65.8
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.04
  coverage:
    artifact_dirs: 44
    catalog_earned: 75.4
    catalog_earned_first_party: 12.0
    catalog_gap: 39.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 14.3
  facets:
    access_clarity: 87.2
    contract_governance: 45.5
    contract_quality: 69.6
    developer_ergonomics: 65.7
    discoverability: 81.7
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  open_source:
    applies: true
    score: 65.8
  previous_composite: 57.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 73.9
      derived: 0
      marker_coverage: 4.3
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pydantic-ai/pydantic-ai-2026-06-20T192356.png
security:
- kind: authentication
  name: PydanticAI Authentication
  slug: pydantic-ai-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: PydanticAI Domain Security
  slug: pydantic-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PydanticAI Vulnerability Disclosure
  slug: pydantic-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: PydanticAI Trust Center
  slug: pydantic-ai-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 4
skills:
- name: pydantic-ai-create-project
  slug: pydantic-ai-create-project
  url: https://artifacts.apis.io/pydantic-ai/skills/pydantic-ai-create-project.md
- name: pydantic-ai-manage-alerts
  slug: pydantic-ai-manage-alerts
  url: https://artifacts.apis.io/pydantic-ai/skills/pydantic-ai-manage-alerts.md
- name: pydantic-ai-manage-channels
  slug: pydantic-ai-manage-channels
  url: https://artifacts.apis.io/pydantic-ai/skills/pydantic-ai-manage-channels.md
- name: pydantic-ai-manage-organizations
  slug: pydantic-ai-manage-organizations
  url: https://artifacts.apis.io/pydantic-ai/skills/pydantic-ai-manage-organizations.md
slug: pydantic-ai
tags:
- Artificial Intelligence
- Agents
- Python
- LLM
- Type Safety
- Structured Outputs
- Dependency Injection
- OpenAI
- Anthropic
- Gemini
- Observability
- Framework
- A2A
website: https://pydantic.dev/
---
