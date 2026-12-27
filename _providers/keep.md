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
  band: agent-aware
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 100
  human_in_the_loop: 0
  name: Keep Agentic Access
  operation_count: 173
  slug: keep-agentic-access
  summary_line: 173 operations · 100 acting
api_count: 1
apis:
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The actions API from Keep — 2 operation(s) for actions.
  name: Keep Actions API
  phrasing_intents:
  - id: get_actions_actions_get
    intent: List my actions
    question: What actions have I uploaded to Keep?
  - id: create_actions_actions_post
    intent: Upload a new action
    question: How do I upload a new action file?
  - id: put_action_actions__action_id__put
    intent: Update an action
    question: How do I replace an action's file?
  - id: delete_action_actions__action_id__delete
    intent: Delete an action
    question: How do I delete an action?
  phrasing_ops: 4
  slug: keep-actions-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The alerts API from Keep — 24 operation(s) for alerts.
  name: Keep Alerts API
  phrasing_intents:
  - id: get_all_alerts_alerts_get
    intent: List recent alert occurrences
    question: What has been happening in my alert stream recently?
  - id: delete_alert_alerts_delete
    intent: Delete an alert by fingerprint and time
    question: How do I clear an alert from my stream using its fingerprint and last received time?
  - id: get_alert_history_alerts__fingerprint__history_get
    intent: Get an alert's occurrence history
    question: How has a particular alert fingerprint been coming in over time?
  - id: assign_alert_alerts__fingerprint__assign__last_received__post
    intent: Assign a silenced alert back to a user
    question: How do I reassign an alert back to its owner after silencing it?
  - id: receive_generic_event_alerts_event_post
    intent: Receive a generic alert event
    question: How do I send a generic alert event to keep?
  - id: webhook_challenge_alerts_event_netdata_get
    intent: Complete a Netdata webhook challenge
    question: What do I need to send back to complete a Netdata webhook challenge?
  - id: receive_event_alerts_event__provider_type__post
    intent: Receive an alert event from a provider
    question: How do I send an alert event from a specific provider type?
  - id: get_alert_alerts__fingerprint__get
    intent: Get one alert by fingerprint
    question: How do I look up a single alert by its fingerprint?
  phrasing_ops: 28
  slug: keep-alerts-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The auth API from Keep — 8 operation(s) for auth.
  name: Keep Auth API
  phrasing_intents:
  - id: get_groups_auth_groups_get
    intent: List auth groups
    question: Which user groups exist in the auth system?
  - id: create_group_auth_groups_post
    intent: Create an auth group
    question: How do I create a new group of users with shared roles?
  - id: update_group_auth_groups__group_name__put
    intent: Update an auth group
    question: Can I change the roles or members of an existing group?
  - id: delete_group_auth_groups__group_name__delete
    intent: Delete an auth group
    question: How do I remove a user group?
  - id: get_permissions_auth_permissions_get
    intent: List resource permissions
    question: What permissions are defined for resources?
  - id: create_permissions_auth_permissions_post
    intent: Create resource permissions
    question: How do I define a new permission for a resource?
  - id: get_scopes_auth_permissions_scopes_get
    intent: List resource types
    question: Which resource types are available for scopes?
  - id: get_roles_auth_roles_get
    intent: List roles
    question: Which roles are defined in the auth system?
  phrasing_ops: 15
  slug: keep-auth-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The dashboard API from Keep — 3 operation(s) for dashboard.
  name: Keep Dashboard API
  phrasing_intents:
  - id: read_dashboards_dashboard_get
    intent: List my dashboards
    question: What dashboards have I created in Keep?
  - id: create_dashboard_dashboard_post
    intent: Create a dashboard
    question: How do I create a new dashboard with a name and config?
  - id: update_dashboard_dashboard__dashboard_id__put
    intent: Update a dashboard
    question: How do I rename an existing dashboard?
  - id: delete_dashboard_dashboard__dashboard_id__delete
    intent: Delete a dashboard
    question: How do I delete a dashboard I no longer need?
  - id: get_metric_widgets_dashboard_metric_widgets_get
    intent: Get metric widgets for a time range
    question: What MTTR, APD, IPD and WPD metric widgets were recorded at a given time?
  phrasing_ops: 5
  slug: keep-dashboard-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The deduplications API from Keep — 3 operation(s) for deduplications.
  name: Keep Deduplications API
  phrasing_intents:
  - id: get_deduplications_deduplications_get
    intent: List deduplication rules
    question: Which deduplication rules are configured for my data?
  - id: create_deduplication_rule_deduplications_post
    intent: Create a deduplication rule
    question: How do I stop duplicate records from being created?
  - id: get_deduplication_fields_deduplications_fields_get
    intent: List fields available for deduplication
    question: Which fields can I use to deduplicate records?
  - id: update_deduplication_rule_deduplications__rule_id__put
    intent: Update a deduplication rule
    question: Can I change the fields a deduplication rule uses?
  - id: delete_deduplication_rule_deduplications__rule_id__delete
    intent: Delete a deduplication rule
    question: How do I remove a deduplication rule?
  phrasing_ops: 5
  slug: keep-deduplications-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The enrichment API from Keep — 4 operation(s) for enrichment.
  name: Keep Enrichment API
  phrasing_intents:
  - id: get_rules_mapping_get
    intent: List mapping rules
    question: What mapping rules are configured for my Keep account?
  - id: create_rule_mapping_post
    intent: Create a mapping rule
    question: How do I map a file name to a field using a regex matcher?
  - id: update_rule_mapping__rule_id__put
    intent: Update a mapping rule
    question: Can I change the matchers on an existing mapping rule?
  - id: delete_rule_mapping__rule_id__delete
    intent: Delete a mapping rule
    question: How do I remove a file name mapping rule?
  - id: get_extraction_rules_extraction_get
    intent: List extraction rules
    question: What extraction rules are set up for my account?
  - id: create_extraction_rule_extraction_post
    intent: Create an extraction rule
    question: How do I extract a field with a regex pattern?
  - id: update_extraction_rule_extraction__rule_id__put
    intent: Update an extraction rule
    question: Can I change the regex pattern on an existing extraction rule?
  - id: delete_extraction_rule_extraction__rule_id__delete
    intent: Delete an extraction rule
    question: How do I remove a field extraction rule?
  phrasing_ops: 8
  slug: keep-enrichment-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The extraction API from Keep — 2 operation(s) for extraction.
  name: Keep Extraction API
  phrasing_intents:
  - id: get_extraction_rules_extraction_get
    intent: List extraction rules
    question: What extraction rules are configured in Keep?
  - id: create_extraction_rule_extraction_post
    intent: Create an extraction rule
    question: How do I extract a field from text with a regular expression?
  - id: update_extraction_rule_extraction__rule_id__put
    intent: Update an extraction rule
    question: Can I change the regex on an existing extraction rule?
  - id: delete_extraction_rule_extraction__rule_id__delete
    intent: Delete an extraction rule
    question: How do I remove an extraction rule?
  phrasing_ops: 4
  slug: keep-extraction-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The groups API from Keep — 2 operation(s) for groups.
  name: Keep Groups API
  phrasing_intents:
  - id: get_groups_auth_groups_get
    intent: List auth groups
    question: Which user groups exist in my auth system?
  - id: create_group_auth_groups_post
    intent: Create an auth group
    question: How do I create a new user group with roles and members?
  - id: update_group_auth_groups__group_name__put
    intent: Update an auth group
    question: Can I change the roles or members of an existing group?
  - id: delete_group_auth_groups__group_name__delete
    intent: Delete an auth group
    question: How do I remove a user group?
  phrasing_ops: 4
  slug: keep-groups-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The incidents API from Keep — 13 operation(s) for incidents.
  name: Keep Incidents API
  phrasing_intents:
  - id: get_all_incidents_incidents_get
    intent: List recent incidents
    question: What incidents have happened recently?
  - id: create_incident_incidents_post
    intent: Create an incident
    question: How do I create an incident from a monitoring alert?
  - id: get_incidents_meta_incidents_meta_get
    intent: Get incident filtering metadata
    question: What statuses and severities can incidents have?
  - id: get_incident_incidents__incident_id__get
    intent: Get an incident
    question: What is the status and summary of a specific incident?
  - id: update_incident_incidents__incident_id__put
    intent: Update an incident
    question: Can I reassign an existing incident?
  - id: delete_incident_incidents__incident_id__delete
    intent: Delete an incident
    question: How do I delete an incident I created by mistake?
  - id: merge_incidents_incidents_merge_post
    intent: Merge incidents
    question: How do I merge several incidents into one?
  - id: get_incident_alerts_incidents__incident_id__alerts_get
    intent: List alerts linked to an incident
    question: Which alerts triggered this incident?
  phrasing_ops: 18
  slug: keep-incidents-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The Keep API API from Keep — 1 operation(s) for keep api.
  name: Keep API
  phrasing_intents:
  - id: root__get
    intent: Get the Keep app description and version
    question: What does the Keep app do and which version is it on?
  phrasing_ops: 1
  slug: keep-keep-api-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The maintenance API from Keep — 2 operation(s) for maintenance.
  name: Keep Maintenance API
  phrasing_intents:
  - id: get_maintenance_rules_maintenance_get
    intent: List maintenance rules
    question: Which maintenance rules are configured?
  - id: create_maintenance_rule_maintenance_post
    intent: Create a maintenance rule
    question: How do I schedule a maintenance window?
  - id: update_maintenance_rule_maintenance__rule_id__put
    intent: Update a maintenance rule
    question: How do I change the query of an existing maintenance rule?
  - id: delete_maintenance_rule_maintenance__rule_id__delete
    intent: Delete a maintenance rule
    question: How do I remove a maintenance rule?
  phrasing_ops: 4
  slug: keep-maintenance-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The mapping API from Keep — 2 operation(s) for mapping.
  name: Keep Mapping API
  phrasing_intents:
  - id: get_rules_mapping_get
    intent: List all mapping rules
    question: What mapping rules are configured in Keep?
  - id: create_rule_mapping_post
    intent: Create a mapping rule
    question: How do I map a file type to a field with a rule?
  - id: update_rule_mapping__rule_id__put
    intent: Update a mapping rule
    question: Can I change the matchers on an existing mapping rule?
  - id: delete_rule_mapping__rule_id__delete
    intent: Delete a mapping rule
    question: How do I remove a mapping rule?
  phrasing_ops: 4
  slug: keep-mapping-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The metrics API from Keep — 1 operation(s) for metrics.
  name: Keep Metrics API
  phrasing_intents:
  - id: get_metrics_metrics_get
    intent: Scrape Prometheus metrics
    question: How does Prometheus scrape metrics from Keep?
  phrasing_ops: 1
  slug: keep-metrics-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The permissions API from Keep — 2 operation(s) for permissions.
  name: Keep Permissions API
  phrasing_intents:
  - id: get_permissions_auth_permissions_get
    intent: List my resource permissions
    question: Which resources can I access in Keep?
  - id: create_permissions_auth_permissions_post
    intent: Create a permission for a resource
    question: How do I grant someone access to a resource?
  - id: get_scopes_auth_permissions_scopes_get
    intent: List resource types
    question: What resource types exist in Keep?
  phrasing_ops: 3
  slug: keep-permissions-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The preset API from Keep — 5 operation(s) for preset.
  name: Keep Preset API
  phrasing_intents:
  - id: get_presets_preset_get
    intent: List my Keep presets
    question: Which presets are available to me?
  - id: create_preset_preset_post
    intent: Create a preset
    question: How do I save a new preset with options?
  - id: update_preset_preset__uuid__put
    intent: Update a preset
    question: How do I change the options of an existing preset?
  - id: delete_preset_preset__uuid__delete
    intent: Delete a preset
    question: How do I delete a preset?
  - id: get_preset_alerts_preset__preset_name__alerts_get
    intent: List a preset's alerts
    question: What alerts are set on a preset?
  - id: create_preset_tab_preset__preset_id__tab_post
    intent: Add a tab to a preset
    question: How do I add a new tab to a preset?
  - id: delete_tab_preset__preset_id__tab__tab_id__delete
    intent: Remove a tab from a preset
    question: How do I delete a tab from a preset?
  phrasing_ops: 7
  slug: keep-preset-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The providers API from Keep — 16 operation(s) for providers.
  name: Keep Providers API
  phrasing_intents:
  - id: get_providers_providers_get
    intent: List installed providers
    question: Which alert providers are installed?
  - id: get_installed_providers_providers_export_get
    intent: Export all installed providers
    question: Can I export a list of all my connected providers?
  - id: get_alerts_configuration_providers__provider_type___provider_id__configured_alerts_get
    intent: Get a provider's alert configuration
    question: What alert configuration does a specific provider use?
  - id: get_logs_providers__provider_type___provider_id__logs_get
    intent: Get a provider's logs
    question: What has a specific provider logged recently?
  - id: get_alerts_schema_providers__provider_type__schema_get
    intent: Get a provider's alert schema
    question: What alert schema does a provider expect?
  - id: get_alert_count_providers__provider_type___provider_id__alerts_count_get
    intent: Count a provider's alerts
    question: How many alerts has a provider received?
  - id: add_alert_providers__provider_type___provider_id__alerts_post
    intent: Push an alert to a provider
    question: Can I push a new alert into a provider?
  - id: test_provider_providers_test_post
    intent: Test a provider's alert retrieval
    question: Can I test that a provider can still retrieve alerts?
  phrasing_ops: 16
  slug: keep-providers-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The pusher API from Keep — 1 operation(s) for pusher.
  name: Keep Pusher API
  phrasing_intents:
  - id: pusher_authentication_pusher_auth_post
    intent: Authenticate a user to a private Pusher channel
    question: How do I authenticate a user to a private Pusher channel?
  phrasing_ops: 1
  slug: keep-pusher-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The roles API from Keep — 2 operation(s) for roles.
  name: Keep Roles API
  phrasing_intents:
  - id: get_roles_auth_roles_get
    intent: List roles
    question: What roles are defined in the auth system?
  - id: create_role_auth_roles_post
    intent: Create a role
    question: How do I create a new role with certain scopes?
  - id: update_role_auth_roles__role_id__put
    intent: Update a role
    question: How do I change the scopes of an existing role?
  - id: delete_role_auth_roles__role_id__delete
    intent: Delete a role
    question: How do I delete a role?
  phrasing_ops: 4
  slug: keep-roles-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The rules API from Keep — 2 operation(s) for rules.
  name: Keep Rules API
  phrasing_intents:
  - id: get_rules_rules_get
    intent: List data retention rules
    question: Which data retention rules are configured for my Keep account?
  - id: create_rule_rules_post
    intent: Create a data retention rule
    question: How do I keep only the latest N records per group and delete the rest?
  - id: update_rule_rules__rule_id__put
    intent: Update a data retention rule
    question: Can I change the SQL query of an existing retention rule?
  - id: delete_rule_rules__rule_id__delete
    intent: Delete a data retention rule
    question: How do I remove a data retention rule?
  phrasing_ops: 4
  slug: keep-rules-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The settings API from Keep — 7 operation(s) for settings.
  name: Keep Settings API
  phrasing_intents:
  - id: webhook_settings_settings_webhook_get
    intent: Get the webhook endpoint settings
    question: What URL and API key does the webhook endpoint use?
  - id: get_smtp_settings_settings_smtp_get
    intent: Get SMTP settings
    question: What SMTP host, port and from address are configured?
  - id: update_smtp_settings_settings_smtp_post
    intent: Install or update SMTP settings
    question: How do I set up email sending with my own SMTP server?
  - id: delete_smtp_settings_settings_smtp_delete
    intent: Delete SMTP settings
    question: How do I remove the email sending settings?
  - id: test_smtp_settings_settings_smtp_test_post
    intent: Test SMTP settings
    question: Can I send a test email with my SMTP settings?
  - id: update_api_key_settings_apikey_put
    intent: Update an API key secret
    question: How do I rotate the secret of an existing API key?
  - id: create_key_settings_apikey_post
    intent: Create an API key
    question: How do I generate a new API key?
  - id: get_keys_settings_apikeys_get
    intent: List API keys
    question: Which API keys exist on my account?
  phrasing_ops: 10
  slug: keep-settings-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The status API from Keep — 1 operation(s) for status.
  name: Keep Status API
  phrasing_intents:
  - id: status_status_get
    intent: Check the service status
    question: Is the Keep service up and running right now?
  phrasing_ops: 1
  slug: keep-status-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The tags API from Keep — 1 operation(s) for tags.
  name: Keep Tags API
  phrasing_intents:
  - id: get_tags_tags_get
    intent: List tags
    question: What tags are defined in Keep?
  phrasing_ops: 1
  slug: keep-tags-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The topology API from Keep — 3 operation(s) for topology.
  name: Keep Topology API
  phrasing_intents:
  - id: get_topology_data_topology_get
    intent: Get topology data for services
    question: Which services depend on each other in my topology?
  - id: get_applications_topology_applications_get
    intent: List applications
    question: Which applications are registered in Platform?
  - id: create_application_topology_applications_post
    intent: Create an application
    question: How do I add a new application to my topology?
  - id: update_application_topology_applications__application_id__put
    intent: Update an application
    question: Can I rename an existing application?
  - id: delete_application_topology_applications__application_id__delete
    intent: Delete an application
    question: How do I remove an application from my topology?
  phrasing_ops: 5
  slug: keep-topology-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The users API from Keep — 2 operation(s) for users.
  name: Keep Users API
  phrasing_intents:
  - id: get_users_auth_users_get
    intent: List users
    question: Who are the users in my Keep account?
  - id: create_user_auth_users_post
    intent: Create a user
    question: How do I add a new user to my account?
  - id: update_user_auth_users__user_email__put
    intent: Update a user
    question: How do I change a user's role or groups?
  - id: delete_user_auth_users__user_email__delete
    intent: Delete a user
    question: How do I remove a user from my account?
  phrasing_ops: 4
  slug: keep-users-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The whoami API from Keep — 1 operation(s) for whoami.
  name: Keep Whoami API
  phrasing_intents:
  - id: get_tenant_id_whoami_get
    intent: Get my tenant id
    question: Which tenant id does my API key belong to?
  phrasing_ops: 1
  slug: keep-whoami-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The workflows API from Keep — 11 operation(s) for workflows.
  name: Keep Workflows API
  phrasing_intents:
  - id: get_workflows_workflows_get
    intent: List workflows
    question: Which workflows are defined in my Keep account?
  - id: create_workflow_workflows_post
    intent: Create or update a workflow
    question: How do I create a new workflow from a YAML file?
  - id: export_workflows_workflows_export_get
    intent: Export all workflows as YAML
    question: Can I download every workflow as a YAML file?
  - id: run_workflow_workflows__workflow_id__run_post
    intent: Run a workflow
    question: How do I trigger a workflow to run?
  - id: run_workflow_from_definition_workflows_test_post
    intent: Test a workflow definition
    question: Can I test a workflow without saving it?
  - id: create_workflow_from_body_workflows_json_post
    intent: Create a workflow from JSON
    question: Is there a JSON endpoint for creating workflows?
  - id: get_random_workflow_templates_workflows_random_templates_get
    intent: Get random workflow templates
    question: Can I get a random workflow template to start from?
  - id: get_workflow_by_id_workflows__workflow_id__get
    intent: Get a workflow
    question: What does a particular workflow contain?
  phrasing_ops: 14
  slug: keep-workflows-api
- baseURL: https://api.keephq.dev
  baseurl_source: declared
  description: The Health Check API from Keep — 1 operation(s) for health check.
  name: Keep Health Check API
  phrasing_intents:
  - id: healthcheck_healthcheck_get
    intent: Check the service health
    question: Is the Keep service up and responding?
  phrasing_ops: 1
  slug: keep-health-check-api
artifact_total: 60
collections:
- collection_type: open
  name: Keep actions API
  slug: open-keep-actions-api
- collection_type: open
  name: Keep actions alerts API
  slug: open-keep-alerts-api
- collection_type: open
  name: Keep actions auth API
  slug: open-keep-auth-api
- collection_type: open
  name: Keep actions dashboard API
  slug: open-keep-dashboard-api
- collection_type: open
  name: Keep actions deduplications API
  slug: open-keep-deduplications-api
- collection_type: open
  name: Keep actions enrichment API
  slug: open-keep-enrichment-api
- collection_type: open
  name: Keep actions extraction API
  slug: open-keep-extraction-api
- collection_type: open
  name: Keep actions groups API
  slug: open-keep-groups-api
- collection_type: open
  name: Keep actions healthcheck API
  slug: open-keep-healthcheck-api
- collection_type: open
  name: Keep actions incidents API
  slug: open-keep-incidents-api
- collection_type: open
  name: Keep actions Keep API API
  slug: open-keep-keep-api-api
- collection_type: open
  name: Keep actions maintenance API
  slug: open-keep-maintenance-api
- collection_type: open
  name: Keep actions mapping API
  slug: open-keep-mapping-api
- collection_type: open
  name: Keep actions metrics API
  slug: open-keep-metrics-api
- collection_type: open
  name: Keep actions permissions API
  slug: open-keep-permissions-api
- collection_type: open
  name: Keep actions preset API
  slug: open-keep-preset-api
- collection_type: open
  name: Keep actions providers API
  slug: open-keep-providers-api
- collection_type: open
  name: Keep actions pusher API
  slug: open-keep-pusher-api
- collection_type: open
  name: Keep actions roles API
  slug: open-keep-roles-api
- collection_type: open
  name: Keep actions rules API
  slug: open-keep-rules-api
- collection_type: open
  name: Keep actions settings API
  slug: open-keep-settings-api
- collection_type: open
  name: Keep actions status API
  slug: open-keep-status-api
- collection_type: open
  name: Keep actions tags API
  slug: open-keep-tags-api
- collection_type: open
  name: Keep actions topology API
  slug: open-keep-topology-api
- collection_type: open
  name: Keep actions users API
  slug: open-keep-users-api
- collection_type: open
  name: Keep actions whoami API
  slug: open-keep-whoami-api
- collection_type: open
  name: Keep actions workflows API
  slug: open-keep-workflows-api
- collection_type: open
  name: Keep API
  slug: open-keep
common:
- group: other
  href: https://artifacts.apis.io/keep/capabilities/keep-capability-edges.yml
  title: Keep Business Capability Map
  type: CapabilityMap
  url: capabilities/keep-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/keephq/keep/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/keephq/keep/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/keephq/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/keephq/keep/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/keep/agentic-access/keep-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/keep-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/keep/security/keep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keep-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/keep/authentication/keep-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keep-authentication.yml
- group: auth
  href: https://artifacts.apis.io/keep/scopes/keep-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/keep-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/keepalerting
- group: company
  title: ''
  type: Website
  url: https://www.keephq.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.keephq.dev
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/keephq
- group: build
  title: ''
  type: GitHubRepo
  url: https://github.com/keephq/keep
- group: start
  title: ''
  type: Signup
  url: https://platform.keephq.dev
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.keephq.dev/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.keephq.dev/blog
created: '2026-05-11'
description: Keep is an open-source AIOps and alert management platform that unifies alerts from any monitoring tool, providing deduplication, correlation, enrichment, and workflow automation across observability, incident response, ticketing, and CMDB systems. The Keep REST API enables programmatic access to alerts, incidents, workflows, providers, and integrations with FastAPI-generated OpenAPI documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/keep.png
layout: provider
modified: '2026-09-16'
name: Keep
nav: Providers
network: true
overview: 'Keep publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Actions API, Alerts API, Auth API, and 24 more. Tagged areas include AIOps, Alerting, Incident Management, Observability, and Open Source.


  The Keep catalog on APIs.io includes 1 Spectral governance ruleset.


  Keep''s developer surface includes authentication, documentation, signup flow, engineering blog, and 13 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Keep API Rules
  rule_count: 53
  severity_counts:
    error: 38
    hint: 0
    info: 5
    warn: 10
  slug: keep-rules
scopes:
- name: Keep Scopes
  scope_count: 0
  slug: keep-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.69
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 48.9
    developer_ergonomics: 26.7
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 30.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 27
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/keep/keep-2026-06-20T183935.png
security:
- kind: authentication
  name: Keep Authentication
  slug: keep-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Keep Domain Security
  slug: keep-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: keep
tags:
- AIOps
- Alerting
- Incident Management
- Observability
- Open Source
- SRE
- Workflow Automation
website: https://www.keephq.dev
---
