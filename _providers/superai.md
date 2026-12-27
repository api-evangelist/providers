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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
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
    openapi_examples: verified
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
  score: 32.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Authentication operations for user authentication, authorization, and session management. Authentication endpoints handle user identity verification, token generation, and access control throughout th
  name: Super.ai Auth API
  phrasing_intents:
  - id: reset_password_api_auth_reset_password_post
    intent: Request a password reset email
    question: How do I send a password reset link to a user's email?
  - id: resend_invite_api_auth_resend_invite_post
    intent: Resend a user invitation email
    question: How do I re-send an invitation to a user who hasn't accepted it yet?
  - id: login_method_api_auth_login_method_get
    intent: Check how an email logs in
    question: Is a given email address configured for strict single sign-on?
  - id: get_anon_key_api_auth_anon_key_get
    intent: Get the client authentication key
    question: Where do I get the anonymous key needed to authenticate with the auth API?
  - id: signup_email_policy_api_auth_signup_email_policy_get
    intent: Check magic link signup for an email
    question: Can I check whether a domain allows magic link signups before sending one?
  - id: complete_self_service_signup_api_auth_self_service_complete_post
    intent: Provision a free org for a new user
    question: How do I finish a magic-link signup by creating an org and admin user?
  - id: create_access_request_api_auth_access_request_post
    intent: Submit a self-service access request
    question: How do I request access to the product from a domain that isn't allowed to sign up?
  phrasing_ops: 7
  slug: superai-auth-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: File download operations for retrieving files from gs:// storage URIs. When Super.AI Flows processes documents, task outputs often include file references as `gs://` URIs pointing to Google Cloud Stor
  name: Super.ai Files API
  phrasing_intents:
  - id: resolve_uri_api_files_resolve_post
    intent: Get a download URL for a storage URI
    question: How do I download a file from a gs:// storage URI returned by a task output?
  - id: download_file_api_files_download_get
    intent: Download a file by storage URI
    question: Can I download a file directly from its gs:// URI with curl?
  phrasing_ops: 2
  slug: superai-files-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Flow execution operations for running and monitoring workflows. Flow executions represent runtime instances of flows. When you execute a flow, a new flow execution is created with its own unique ID, s
  name: Super.ai Flow Executions API
  phrasing_intents:
  - id: create_flow_execution_api_flow_executions_post
    intent: Start a flow execution
    question: How do I kick off a flow run with input data?
  - id: list_flow_executions_api_flow_executions_get
    intent: List flow executions
    question: Which runs of a flow have failed or are still running?
  - id: delete_flow_execution_api_flow_executions__flow_execution_id__delete
    intent: Soft delete a flow execution
    question: How do I remove a flow execution from my list without stopping it?
  - id: get_flow_execution_api_flow_executions__flow_execution_id__get
    intent: Get a flow execution
    question: What status is a particular flow run in?
  - id: cancel_flow_execution_api_flow_executions__flow_execution_id__cancel_post
    intent: Cancel a running flow execution
    question: How do I stop a flow execution that is still running?
  - id: execute_flow_api_flow_executions__flow_execution_id__execute_post
    intent: Re-execute a flow execution
    question: How do I retry a flow run that failed?
  - id: add_flow_task_statuses_api_flow_executions__flow_execution_id__task_status_post
    intent: Report task statuses (internal)
    question: How do system workers send task status updates to a flow run?
  - id: patch_flow_execution_status_api_flow_executions__flow_execution_id__status_patch
    intent: Change a flow execution's status
    question: How do I manually set the status of a flow execution?
  phrasing_ops: 8
  slug: superai-flow-executions-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Flow management operations for defining and organizing workflows. Flows represent workflow definitions with tasks, dependencies, and execution logic. They serve as reusable templates that can be execu
  name: Super.ai Flows API
  phrasing_intents:
  - id: list_flows_api_flows_get
    intent: List my organization's flows
    question: Which flows exist in my organization?
  - id: create_flow_api_flows_post
    intent: Create a new flow
    question: How do I create a flow in draft status?
  - id: get_flow_available_tags_api_flows_available_tags_get
    intent: Suggest flow tags for autocomplete
    question: What tags can I use on a flow?
  - id: get_flow_api_flows__flow_id__get
    intent: Get a flow's latest version
    question: What does a flow's latest version look like?
  - id: delete_flow_api_flows__flow_id__delete
    intent: Soft delete a flow
    question: How do I delete a flow?
  - id: patch_flow_api_flows__flow_id__patch
    intent: Partially update a flow
    question: Can I rename a flow without replacing it?
  - id: get_flow_clone_info_api_flows__flow_id__clone_info_get
    intent: Get info to clone a flow
    question: What do I need to know before cloning a flow?
  - id: list_flow_versions_api_flows__flow_id__versions_get
    intent: List a flow's version history
    question: What versions has a flow had?
  phrasing_ops: 28
  slug: superai-flows-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Human review task operations for creating and managing human-in-the-loop review workflows.
  name: Super.ai Human Review Tasks API
  phrasing_intents:
  - id: create_human_review_task_api_human_review_tasks_post
    intent: Create a human review task
    question: How do I create a review task for a flow execution?
  - id: list_human_review_tasks_api_human_review_tasks_get
    intent: List human review tasks assigned to me
    question: Which human review tasks have been assigned to the user I'm signed in as?
  - id: start_human_review_task_api_human_review_tasks__task_id__start_post
    intent: Start a human review task
    question: How do I begin reviewing a human review task?
  - id: complete_human_review_task_api_human_review_tasks__task_id__complete_post
    intent: Complete a human review task
    question: How do I record the result of a human review task?
  - id: unstart_human_review_task_assignment_api_human_review_tasks__task_id__unstart_post
    intent: Unstart a human review task assignment
    question: How do I pause a review task and come back to it later?
  - id: list_human_review_tasks_by_execution_api_human_review_tasks_by_execution_get
    intent: List review tasks for a flow execution
    question: Which human review tasks were created for a completed flow execution?
  - id: get_human_review_task_api_human_review_tasks__task_id__get
    intent: Get a human review task by ID
    question: What is the status and review result of a specific human review task?
  - id: list_human_review_task_assignments_api_human_review_tasks__task_id__assignments_get
    intent: List assignments for a human review task
    question: Who has been assigned to review a human review task?
  phrasing_ops: 8
  slug: superai-human-review-tasks-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: 'Integration operations for connecting flows to external services and platforms. Integrations enable your workflows to interact with third-party services, databases, storage systems, and communication '
  name: Super.ai Integrations API
  phrasing_intents:
  - id: list_databases_api_integrations_database_get
    intent: List databases accessible to me
    question: Which databases have I uploaded or been given access to?
  - id: create_database_api_integrations_database_post
    intent: Create a CSV database
    question: How do I upload a CSV file as a new database?
  - id: create_managed_database_api_integrations_database_managed_post
    intent: Create a managed PostgreSQL database
    question: How do I get a dedicated PostgreSQL database for my organization?
  - id: list_managed_database_tables_api_integrations_database_managed_tables_get
    intent: List tables in my managed database
    question: What tables exist in my managed database?
  - id: create_managed_database_table_api_integrations_database_managed_tables_post
    intent: Create a table in my managed database
    question: How do I add a new table to my managed database?
  - id: get_managed_database_table_columns_api_integrations_database_managed_tables__table_name__columns_get
    intent: Get a table's column definitions
    question: What column names and types does a table in my managed database have?
  - id: get_managed_database_table_data_api_integrations_database_managed_tables__table_name__data_get
    intent: Get all rows from a managed-table
    question: How do I view every row in a table of my managed database?
  - id: insert_managed_database_row_api_integrations_database_managed_tables__table_name__rows_post
    intent: Insert one row into a managed-table
    question: How do I insert a single row into a table of my managed database?
  phrasing_ops: 50
  slug: superai-integrations-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: 'Model operations for querying available AI models and their configurations. Model endpoints provide information about the AI models available through the platform. These endpoints enable discovery of '
  name: Super.ai Models API
  phrasing_intents:
  - id: get_models_api_models_get
    intent: List available AI models
    question: Which AI models are available to call through SuperAI?
  phrasing_ops: 1
  slug: superai-models-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Organization operations for viewing credit balance and organization-scoped information.
  name: Super.ai Organizations API
  phrasing_intents:
  - id: list_worker_groups_api_organizations_worker_groups_get
    intent: List worker groups
    question: Which worker groups exist in my organization?
  - id: create_worker_group_api_organizations_worker_groups_post
    intent: Create a worker group
    question: How do I create a group of workers for a flow?
  - id: get_worker_group_api_organizations_worker_groups__group_id__get
    intent: Get a worker group
    question: Who are the members of a particular worker group?
  - id: update_worker_group_api_organizations_worker_groups__group_id__put
    intent: Rename or redescribe a worker group
    question: Can I rename an existing worker group?
  - id: delete_worker_group_api_organizations_worker_groups__group_id__delete
    intent: Delete a worker group
    question: How do I delete a worker group?
  - id: update_worker_group_members_api_organizations_worker_groups__group_id__members_post
    intent: Add or remove members from a worker group
    question: How do I add a worker to an existing group?
  - id: get_organization_credits_api_organizations_credits_get
    intent: Check the organization's credit balance
    question: How many credits does my organization have left?
  - id: update_organization_settings_api_organizations_settings_put
    intent: Update organization settings
    question: How do I change the worker landing page for my organization?
  phrasing_ops: 9
  slug: superai-organizations-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Plugin operations for managing integration plugin instances, OAuth flows, and webhooks.
  name: Super.ai Plugins API
  phrasing_intents:
  - id: list_plugins_api_integrations_plugins__get
    intent: List new plugin system plugins
    question: Which plugins are available in the new plugin system?
  - id: get_plugin_capabilities_api_integrations_plugins__plugin_name__capabilities_get
    intent: Get a plugin's capabilities
    question: What operations and authentication does a plugin support?
  - id: oauth_authorize_legacy
    intent: Start OAuth for a plugin (legacy)
    question: How do I connect a plugin with the older OAuth flow?
  - id: oauth_callback_legacy
    intent: Complete OAuth for a plugin (legacy)
    question: How do I finish connecting a plugin after the legacy OAuth redirect?
  - id: create_integration_legacy_api_integrations_plugins__plugin_name__instances_post
    intent: Create a legacy plugin instance
    question: How do I create a new instance of a legacy plugin?
  - id: list_integration_instances_api_integrations_plugins__plugin_name__instances_get
    intent: List instances of a legacy plugin
    question: Which instances exist for a legacy plugin?
  - id: delete_integration_legacy_api_integrations_plugins__plugin_name__instances__integration_id__delete
    intent: Delete a legacy plugin instance
    question: How do I remove an instance of a legacy plugin?
  - id: handle_webhook_legacy_api_integrations_plugins__plugin_name__instances__integration_id__webhook_callback_post
    intent: Handle a legacy plugin webhook callback
    question: How does a legacy plugin instance receive webhook events?
  phrasing_ops: 24
  slug: superai-plugins-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: User profile operations for viewing and updating account information. Profile endpoints allow authenticated users to view and update their own account information and preferences. These endpoints oper
  name: Super.ai Profile API
  phrasing_intents:
  - id: get_current_user_api_profile_me_get
    intent: Get my user profile
    question: What personal information is stored in my user profile?
  - id: update_current_user_api_profile_me_patch
    intent: Update my name
    question: How do I change my first or last name?
  phrasing_ops: 2
  slug: superai-profile-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Service account operations for managing programmatic API access credentials.
  name: Super.ai Service Accounts API
  phrasing_intents:
  - id: create_service_account_api_service_accounts_post
    intent: Create a service account
    question: How do I create a service account for my API integrations?
  - id: list_service_accounts_api_service_accounts_get
    intent: List service accounts
    question: Which service accounts exist in my organization?
  - id: get_service_account_api_service_accounts__service_account_id__get
    intent: Get a service account
    question: What is the status of a particular service account?
  - id: update_service_account_api_service_accounts__service_account_id__patch
    intent: Update a service account
    question: Can I rename or redescribe an existing service account?
  - id: delete_service_account_api_service_accounts__service_account_id__delete
    intent: Delete a service account
    question: How do I permanently delete a service account?
  - id: list_service_account_api_keys_api_service_accounts__service_account_id__api_keys_get
    intent: List API keys for a service account
    question: Which API keys belong to a service account?
  - id: create_service_account_api_key_api_service_accounts__service_account_id__api_keys_post
    intent: Create an API key for a service account
    question: How do I generate a new API key for a service account?
  - id: update_api_key_api_service_accounts__service_account_id__api_keys__api_key_id__patch
    intent: Update an API key
    question: Can I rename or redescribe an API key?
  phrasing_ops: 9
  slug: superai-service-accounts-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Single Sign-On operations for configuring SAML-based SSO authentication.
  name: Super.ai SSO API
  phrasing_intents:
  - id: get_sso_config_api_sso_get
    intent: Get the organization's SSO configuration
    question: Which email domains and attribute mappings use SSO for my organization?
  - id: create_sso_config_api_sso_post
    intent: Set up SSO for the organization
    question: How do I enable single sign-on for my organization?
  - id: delete_sso_config_api_sso_delete
    intent: Disable SSO for the organization
    question: How do I turn off SSO so users fall back to passwords?
  - id: update_sso_config_api_sso_patch
    intent: Update SSO metadata settings
    question: Can I change the SAML metadata URL used by our SSO?
  - id: get_sso_service_provider_details_api_sso_service_provider_details_get
    intent: Get SAML service-provider URLs
    question: What entity ID, ACS and SLO URLs does my SSO service provider use?
  - id: proxy_saml_metadata_api_sso_metadata_get
    intent: Fetch SAML metadata from a URL
    question: How do I fetch SAML metadata from an external URL without CORS?
  phrasing_ops: 6
  slug: superai-sso-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Task data operations for flow validation, schema discovery, and dynamic configuration. The task-data endpoint analyzes flow definitions to extract task output schemas, dynamic configuration options, a
  name: Super.ai Task Data API
  phrasing_intents:
  - id: get_task_dynamic_data_api_task_data_post
    intent: Extract task schemas and dynamic data from a flow
    question: How do I get the output schemas and dynamic data for every task in a flow?
  phrasing_ops: 1
  slug: superai-task-data-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Task execution operations for tracking individual task runs within flow executions. Task executions represent individual task runs within a flow execution. Each task in a flow execution has its own ta
  name: Super.ai Task Executions API
  phrasing_intents:
  - id: create_task_execution_api_task_executions_post
    intent: Record a new task execution
    question: How do I report that a task started or completed?
  - id: update_task_execution_api_task_executions_put
    intent: Update a task execution and re-run the flow
    question: How do I correct a task's output and have downstream tasks re-run?
  - id: list_task_executions_api_task_executions_get
    intent: List task executions across flows
    question: Which tasks ran in a particular flow execution?
  - id: get_task_execution_api_task_executions__task_execution_id__get
    intent: Get a task execution by ID
    question: What input, output and error did a specific task execution have?
  phrasing_ops: 4
  slug: superai-task-executions-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Task executor operations for discovering available task types and their capabilities. Task executors define the available task types that can be used in flow definitions. Each executor specifies its i
  name: Super.ai Task Executors API
  phrasing_intents:
  - id: get_task_executors_api_task_executors_get
    intent: List available task executors
    question: Which task executors can I use to build workflows?
  phrasing_ops: 1
  slug: superai-task-executors-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: 'Task output operations for storing and retrieving task execution results. Task outputs store the results produced by task executions in a structured, queryable format. While task executions track the '
  name: Super.ai Task Outputs API
  phrasing_intents:
  - id: list_task_outputs_api_task_outputs_get
    intent: List all task outputs
    question: How do I see every task output created across my organization?
  - id: create_task_output_api_task_outputs_post
    intent: Record a task's output
    question: How do I store the processed output of a completed task for downstream use?
  - id: get_task_output_api_task_outputs__task_output_id__get
    intent: Get one task output
    question: How do I fetch a single task output by its ID?
  phrasing_ops: 3
  slug: superai-task-outputs-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Task tag operations for categorizing and organizing tasks with metadata. Task tags provide metadata and categorization for tasks within flow executions. Tags enable flexible organization, filtering, a
  name: Super.ai Task Tags API
  phrasing_intents:
  - id: patch_flow_task_tags_api_task_tags_patch
    intent: Add or remove task tags in bulk
    question: Can I approve several tasks in one request?
  - id: list_task_tags_api_task_tags_get
    intent: List active task tags in a flow execution
    question: Which tasks in a flow execution have been approved or rejected?
  phrasing_ops: 2
  slug: superai-task-tags-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Push data from external systems to a flow execution's waiting 'Wait for Webhook' task. A 2xx acknowledgment means the data is durably stored; identical redeliveries are idempotent.
  name: Super.ai Webhook Data API
  phrasing_intents:
  - id: receive_webhook_data_api_flow_executions__flow_execution_id__webhook_data_post
    intent: Submit data to a waiting webhook task
    question: How do I resume a flow that's waiting on a webhook receiver task?
  phrasing_ops: 1
  slug: superai-webhook-data-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: The worker-groups API from Super.ai — 3 operation(s) for worker-groups.
  name: Super.ai Worker Groups API
  phrasing_intents:
  - id: list_worker_groups_api_organizations_worker_groups_get
    intent: List worker groups
    question: Which worker groups exist in my organization?
  - id: create_worker_group_api_organizations_worker_groups_post
    intent: Create a worker group
    question: How do I create a group of workers for HITL tasks?
  - id: get_worker_group_api_organizations_worker_groups__group_id__get
    intent: Get a worker group
    question: Who are the members of a worker group?
  - id: update_worker_group_api_organizations_worker_groups__group_id__put
    intent: Rename or redescribe a worker group
    question: How do I rename an existing worker group?
  - id: delete_worker_group_api_organizations_worker_groups__group_id__delete
    intent: Delete a worker group
    question: How do I delete a worker group?
  - id: update_worker_group_members_api_organizations_worker_groups__group_id__members_post
    intent: Add or remove members from a worker group
    question: How do I add users to an existing worker group?
  phrasing_ops: 6
  slug: superai-worker-groups-api
artifact_total: 46
asyncapis:
- description: ''
  name: Superai Flows Webhooks
  slug: superai-flows-webhooks
collections:
- collection_type: open
  name: SuperAI Flow Platform auth API
  slug: open-superai-auth-api
- collection_type: open
  name: SuperAI Flow Platform auth files API
  slug: open-superai-files-api
- collection_type: open
  name: SuperAI Flow Platform auth flow-executions API
  slug: open-superai-flow-executions-api
- collection_type: open
  name: SuperAI Flow Platform auth flows API
  slug: open-superai-flows-api
- collection_type: open
  name: SuperAI Flow Platform auth integrations API
  slug: open-superai-integrations-api
- collection_type: open
  name: SuperAI Flow Platform auth models API
  slug: open-superai-models-api
- collection_type: open
  name: SuperAI Flow Platform auth organizations API
  slug: open-superai-organizations-api
- collection_type: open
  name: SuperAI Flow Platform auth plugins API
  slug: open-superai-plugins-api
- collection_type: open
  name: SuperAI Flow Platform auth profile API
  slug: open-superai-profile-api
- collection_type: open
  name: SuperAI Flow Platform auth service-accounts API
  slug: open-superai-service-accounts-api
- collection_type: open
  name: SuperAI Flow Platform auth sso API
  slug: open-superai-sso-api
- collection_type: open
  name: SuperAI Flow Platform auth task-data API
  slug: open-superai-task-data-api
- collection_type: open
  name: SuperAI Flow Platform auth task-executions API
  slug: open-superai-task-executions-api
- collection_type: open
  name: SuperAI Flow Platform auth task-executors API
  slug: open-superai-task-executors-api
- collection_type: open
  name: SuperAI Flow Platform auth task-outputs API
  slug: open-superai-task-outputs-api
- collection_type: open
  name: SuperAI Flow Platform auth task-tags API
  slug: open-superai-task-tags-api
- collection_type: open
  name: SuperAI Flow Platform auth webhook-data API
  slug: open-superai-webhook-data-api
- collection_type: open
  name: SuperAI Flow Platform auth worker-groups API
  slug: open-superai-worker-groups-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://super.ai/feed.xml
- group: other
  href: https://artifacts.apis.io/superai/capabilities/superai-capability-edges.yml
  title: Super.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/superai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.super.ai/
- group: auth
  href: https://artifacts.apis.io/superai/security/superai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/superai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/superai/security/superai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superai-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.flows.super.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flows.super.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.flows.super.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.flows.super.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://super.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://super.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://flows.super.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://super.ai/terms_of_service.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://super.ai/trust/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mysuperai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.super.ai
- group: auth
  title: ''
  type: Security
  url: https://super.ai/trust/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://super.ai/trust
- group: auth
  title: ''
  type: Compliance
  url: https://super.ai/trust/compliance
- group: build
  href: https://artifacts.apis.io/superai/packages/superai-packages.yml
  title: ''
  type: Packages
  url: packages/superai-packages.yml
- group: build
  href: https://artifacts.apis.io/superai/packages/superai-packages.yml
  title: ''
  type: SDKs
  url: packages/superai-packages.yml
- group: build
  href: https://artifacts.apis.io/superai/cli/superai-cli.yml
  title: ''
  type: CLI
  url: cli/superai-cli.yml
- group: agent
  href: https://artifacts.apis.io/superai/well-known/superai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/superai/well-known/superai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/superai-security.txt
- group: agent
  href: https://artifacts.apis.io/superai/llms/superai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superai-llms.txt
- group: agent
  href: https://artifacts.apis.io/superai/mcp/superai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/superai-mcp.yml
- group: other
  href: https://artifacts.apis.io/superai/overlays/superai-flows-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/superai-flows-overlay.yaml
- group: design
  href: https://artifacts.apis.io/superai/conformance/superai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/superai-conformance.yml
- group: design
  href: https://artifacts.apis.io/superai/errors/superai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/superai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/superai/lifecycle/superai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/superai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/superai/conventions/superai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/superai-conventions.yml
- group: design
  href: https://artifacts.apis.io/superai/data-model/superai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/superai-data-model.yml
- group: design
  href: https://artifacts.apis.io/superai/asyncapi/superai-flows-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/superai-flows-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/superai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/superai/terms/superai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/superai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/superai/privacy/superai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/superai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/superai/compliance/superai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/superai-compliance.yml
- group: other
  href: https://artifacts.apis.io/superai/eligibility/superai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/superai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/superai/data-license/superai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/superai-data-license.yml
created: '2026-07-17'
description: 'super.AI is an intelligent document processing (IDP) platform that automates the extraction and processing of complex, multi-page documents such as invoices, contracts, and bills of lading, improving accuracy as users correct its output. Its developer product, SuperAI Flows, is a workflow orchestration platform for building durable, AI-powered automations through a simple REST API: design flows that orchestrate AI models, data processing, human-review tasks, and business logic, then run them synchronously via polling or asynchronously via webhooks. The API covers flows, flow executions, task executions and outputs, human review, integrations (email, storage, databases), files, models, service accounts, SSO, and organization management, with JWT bearer and service-account API-key authentication. super.AI serves financial services, insurance, logistics, shared services, and testing/inspection/certification.'
image: https://super.ai/superai-logo.webp
layout: provider
modified: '2026-10-06'
name: Super.ai
nav: Providers
network: true
overview: 'Super.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Auth API, Files API, Flow Executions API, and 16 more. Tagged areas include Company, Ai Enterprise Software, Intelligent Document Processing, Document Processing, and Workflow Orchestration.


  The Super.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Super.ai''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, CLI, and 32 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Super.ai API Rules
  rule_count: 55
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 13
  slug: superai-rules
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 52.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.26
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 59.7
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 62.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/superai/superai-2026-08-17T082158.png
security:
- kind: authentication
  name: Super.ai Authentication
  slug: superai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Super.ai Domain Security
  slug: superai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Super.ai Vulnerability Disclosure
  slug: superai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Super.ai Trust Center
  slug: superai-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: Handle a human review task
  slug: superai-human-review
  url: https://artifacts.apis.io/superai/skills/superai-human-review.md
- name: Provision a service account and API key
  slug: superai-provision-service-account
  url: https://artifacts.apis.io/superai/skills/superai-provision-service-account.md
- name: Run a document workflow and retrieve results
  slug: superai-run-document-workflow
  url: https://artifacts.apis.io/superai/skills/superai-run-document-workflow.md
slug: superai
tags:
- Company
- Ai Enterprise Software
- Intelligent Document Processing
- Document Processing
- Workflow Orchestration
- Automation
- Human-in-the-loop
- Artificial Intelligence
- REST API
website: https://www.super.ai/
---
