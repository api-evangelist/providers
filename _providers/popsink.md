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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 2
  name: Popsink Agentic Access
  operation_count: 90
  slug: popsink-agentic-access
  summary_line: 90 operations · 49 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The admin API from Popsink — 2 operation(s) for admin.
  name: Popsink Admin API
  phrasing_intents:
  - id: export_all_data_users_export_all_get
    intent: Export all users, environments and teams
    question: How do I back up every user, environment and team in one export?
  - id: import_all_data_users_import_all_post
    intent: Import all users, environments and teams
    question: How do I bulk import users, environments and teams from a data object?
  phrasing_ops: 2
  slug: popsink-admin-api
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The auth API from Popsink — 8 operation(s) for auth.
  name: Popsink Auth API
  phrasing_intents:
  - id: auth_jwt_login_auth_jwt_login_post
    intent: Log in with username and password
    question: How do I log in to Popsink with a username and password?
  - id: auth_jwt_logout_auth_jwt_logout_post
    intent: Log out the current user
    question: How do I log out the user whose token I have?
  - id: register_register_auth_register_post
    intent: Register a new user
    question: How do I sign up a new user with an email and password?
  - id: reset_forgot_password_auth_forgot_password_post
    intent: Request a password reset email
    question: How do I request a password reset link for a user?
  - id: reset_reset_password_auth_reset_password_post
    intent: Reset a password with a token
    question: How do I set a new password using the token from a reset email?
  - id: verify_request_token_auth_request_verify_token_post
    intent: Request a verification email
    question: How do I get a verification token sent to an email?
  - id: verify_verify_auth_verify_post
    intent: Verify a verification token
    question: How do I confirm the verification code I received?
  - id: auth_auth__post
    intent: Authenticate with Auth0 credentials
    question: How do I authenticate a user against Auth0?
  phrasing_ops: 8
  slug: popsink-auth-api
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The brokers API from Popsink — 1 operation(s) for brokers.
  name: Popsink Brokers API
  phrasing_intents:
  - id: brokers_test_brokers__post
    intent: Test broker credentials
    question: How do I check that my broker credentials work?
  phrasing_ops: 1
  slug: popsink-brokers-api
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The connector types API from Popsink — 3 operation(s) for connector types.
  name: Popsink connector types API
  phrasing_intents:
  - id: kafka_source_check_credentials_kafka_source_check_credentials_post
    intent: Check Kafka source credentials
    question: Can I verify my Kafka source credentials before connecting?
  - id: kafka_source_fetch_messages_kafka_source_fetch_messages_post
    intent: Fetch messages from a Kafka source
    question: How do I pull a few messages from my Kafka source?
  - id: oracle_target_check_credentials_oracle_target_check_credentials_post
    intent: Check Oracle target credentials
    question: Can I verify my Oracle target credentials before writing to the database?
  phrasing_ops: 3
  slug: popsink-connector-types-api
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The connectors API from Popsink — 2 operation(s) for connectors.
  name: Popsink Connectors API
  phrasing_intents:
  - id: list_source_config_connectors_source_config_get
    intent: List source configurations
    question: Which sources are configured for connectors?
  - id: list_target_config_connectors_target_config_get
    intent: List target configurations
    question: Which targets are configured for connectors?
  phrasing_ops: 2
  slug: popsink-connectors-api
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The env_member API from Popsink — 2 operation(s) for env_member.
  name: Popsink Env Member API
  phrasing_intents:
  - id: env_member_list_envs_members_get
    intent: List members of an environment
    question: Who are the members of a given environment?
  - id: env_member_get_me_envs_members_me_get
    intent: Get my environment membership
    question: Which environment am I a member of?
  phrasing_ops: 2
  slug: popsink-env-member-api
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The env_request API from Popsink — 3 operation(s) for env_request.
  name: Popsink Env Request API
  phrasing_intents:
  - id: env_request_list_user_requests_envs_requests_me_get
    intent: List environment requests sent to me
    question: Which environment access requests have been sent to me?
  - id: env_request_list_envs__env_id__requests_get
    intent: List requests for an environment
    question: Who has asked for access to a given environment?
  - id: env_request_register_envs__env_id__requests_post
    intent: Request access to an environment
    question: How do I invite a teammate to an environment?
  - id: env_request_get_envs_requests__request_id__get
    intent: Get an environment request
    question: What are the details of one environment request?
  - id: env_request_update_envs_requests__request_id__patch
    intent: Accept or decline an environment request
    question: How do I accept or decline an environment access request?
  - id: env_request_delete_envs_requests__request_id__delete
    intent: Delete an environment request
    question: How do I withdraw an environment access request?
  phrasing_ops: 6
  slug: popsink-env-request-api
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The envs API from Popsink — 2 operation(s) for envs.
  name: Popsink Envs API
  phrasing_intents:
  - id: envs_create_envs__post
    intent: Create an environment
    question: How do I create a new environment?
  - id: envs_list_envs__get
    intent: List environments
    question: Which environments exist in my account?
  - id: envs_get_envs__env_id__get
    intent: Get an environment
    question: What are the settings of one environment?
  - id: envs_update_envs__env_id__patch
    intent: Update an environment
    question: Can I rename an existing environment?
  phrasing_ops: 4
  slug: popsink-envs-api
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The jobs-smt API from Popsink — 13 operation(s) for jobs-smt.
  name: Popsink Jobs Smt API
  phrasing_intents:
  - id: job_smt_process_mapper_smt_process_mapper_post
    intent: Process a message through a mapper
    question: How do I map a message through a configuration with the SMT mapper?
  - id: job_smt_process_flattener_smt_process_flattener_post
    intent: Flatten a message
    question: How do I flatten a nested message into a flat structure?
  - id: job_smt_process_splitter_smt_process_splitter_post
    intent: Split a message into parts
    question: How do I split a message into several parts based on a config?
  - id: job_smt_process_stringify_list_smt_process_stringify_list_post
    intent: Stringify a list
    question: How do I convert a list into a string?
  - id: job_smt_process_stringify_key_smt_process_stringify_key_post
    intent: Stringify a message key
    question: How do I stringify a key in a message?
  - id: job_smt_process_unenvelope_smt_process_unenvelope_post
    intent: Unenvelope a message
    question: How do I unwrap a message from its envelope?
  - id: job_smt_process_key_filter_smt_process_key_filter_post
    intent: Filter a message by key
    question: How do I keep only certain keys in a message?
  - id: job_smt_process_key_mover_smt_process_key_mover_post
    intent: Move keys in a message
    question: How do I move keys from one place to another in a message?
  phrasing_ops: 13
  slug: popsink-jobs-smt-api
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The organizations API from Popsink — 2 operation(s) for organizations.
  name: Popsink Organizations API
  phrasing_intents:
  - id: get_organizations_organizations__get
    intent: List my organizations
    question: Which organizations does the current user belong to?
  - id: create_organization_organizations__post
    intent: Create an organization
    question: How do I create a new organization?
  - id: get_organization_organizations__organization_uuid___get
    intent: Get an organization
    question: How do I see the details of one organization?
  - id: delete_organization_organizations__organization_uuid___delete
    intent: Delete an organization
    question: How do I delete an organization?
  phrasing_ops: 4
  slug: popsink-organizations-api
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The pipelines API from Popsink — 9 operation(s) for pipelines.
  name: Popsink Pipelines API
  phrasing_intents:
  - id: pipelines_list_pipelines__get
    intent: List pipelines
    question: Which pipelines are live, paused or building?
  - id: pipelines_register_pipelines__post
    intent: Create a pipeline
    question: How do I register a new pipeline with a source and target?
  - id: pipelines_count_status_pipelines_count_status_get
    intent: Count pipelines by state
    question: How many pipelines are live versus paused?
  - id: pipelines_update_pipelines__pipeline_id__patch
    intent: Update a pipeline
    question: Can I rename a pipeline or change its team?
  - id: pipelines_delete_pipelines__pipeline_id__delete
    intent: Delete a pipeline
    question: How do I delete a pipeline I no longer need?
  - id: pipelines_get_pipelines__pipeline_id__get
    intent: Get a pipeline's details
    question: What state and configuration does a specific pipeline have?
  - id: pipelines_start_pipelines__pipeline_id__start_post
    intent: Start a pipeline
    question: How do I kick off a pipeline's worker process?
  - id: pipelines_pause_pipelines__pipeline_id__pause_post
    intent: Pause a pipeline
    question: Can I pause a pipeline that is running?
  phrasing_ops: 13
  slug: popsink-pipelines-api
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The Popsink Public API API from Popsink — 1 operation(s) for popsink public api.
  name: Popsink Public API
  phrasing_intents:
  - id: root__get
    intent: Get the root message
    question: What does the root of the Popsink API return?
  phrasing_ops: 1
  slug: popsink-popsink-public-api-api
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The probes API from Popsink — 2 operation(s) for probes.
  name: Popsink Probes API
  phrasing_intents:
  - id: probes_livez_livez_get
    intent: Check liveness
    question: Is the service up and running?
  - id: probes_livez_readyz_get
    intent: Check readiness
    question: Is the service ready to accept traffic?
  phrasing_ops: 2
  slug: popsink-probes-api
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The saml API from Popsink — 4 operation(s) for saml.
  name: Popsink Saml API
  phrasing_intents:
  - id: is_activated_saml_is_activated_get
    intent: Check whether SAML is activated
    question: Is SAML single sign-on turned on for my tenant?
  - id: saml_login_saml_login_get
    intent: Start a SAML login
    question: How do I send a user to the SAML identity provider to log in?
  - id: metadata_saml_metadata_get
    intent: Get the SAML metadata document
    question: Where do I get the SAML metadata XML for my tenant?
  - id: saml_login_callback_saml_callback_post
    intent: Complete the SAML login callback
    question: What happens after the user logs in with SAML?
  phrasing_ops: 4
  slug: popsink-saml-api
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The schemas API from Popsink — 1 operation(s) for schemas.
  name: Popsink Schemas API
  phrasing_intents:
  - id: schemas_register_schemas__subject__post
    intent: Register a schema
    question: How do I register a new Avro or JSON Schema for a subject?
  phrasing_ops: 1
  slug: popsink-schemas-api
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The team_member API from Popsink — 3 operation(s) for team_member.
  name: Popsink Team Member API
  phrasing_intents:
  - id: team_member_bulk_create_teams__team_id__members_bulk_post
    intent: Add several users to a team
    question: How do I add a batch of users to a team?
  - id: team_member_list_teams__team_id__members_get
    intent: List a team's members
    question: Who are the members of a team?
  - id: team_member_get_teams__team_id__members_me_get
    intent: Get my own team membership
    question: What role do I hold on a team?
  phrasing_ops: 3
  slug: popsink-team-member-api
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The team_request API from Popsink — 3 operation(s) for team_request.
  name: Popsink Team Request API
  phrasing_intents:
  - id: team_request_list_user_requests_teams_requests_me_get
    intent: List team requests addressed to me
    question: Which team requests have been sent to me?
  - id: team_request_list_teams__team_id__requests_get
    intent: List requests for a team
    question: What requests have been made to join a particular team?
  - id: team_request_register_teams__team_id__requests_post
    intent: Register a team invitation request
    question: How do I invite a user to join my team?
  - id: team_request_get_teams__team_id__requests__request_id__get
    intent: Get a team request
    question: What are the details of one team request?
  - id: team_request_update_teams__team_id__requests__request_id__patch
    intent: Update a team request
    question: Can I accept a team request I received?
  phrasing_ops: 5
  slug: popsink-team-request-api
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The teams API from Popsink — 2 operation(s) for teams.
  name: Popsink Teams API
  phrasing_intents:
  - id: teams_create_teams__post
    intent: Create a new team
    question: How do I create a team?
  - id: teams_list_teams__get
    intent: List the teams I belong to
    question: Which teams am I a member of?
  - id: teams_get_teams__team_id__get
    intent: Read a team
    question: What is the name and description of a team?
  phrasing_ops: 3
  slug: popsink-teams-api
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The user-logs API from Popsink — 1 operation(s) for user-logs.
  name: Popsink User Logs API
  phrasing_intents:
  - id: user_logs_list_user_logs_get
    intent: List user login and action logs
    question: Which users logged in or out on a given day?
  phrasing_ops: 1
  slug: popsink-user-logs-api
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The users API from Popsink — 7 operation(s) for users.
  name: Popsink Users API
  phrasing_intents:
  - id: users_list_users_users_get
    intent: List all users
    question: How do I get every user in the system?
  - id: users_change_password_users_me_change_password_post
    intent: Change my own password
    question: How do I change the password of the user I'm signed in as?
  - id: export_all_data_users_export_all_get
    intent: Export all users, envs and teams
    question: How do I export every user, environment and team with their relationships?
  - id: import_all_data_users_import_all_post
    intent: Import all users, envs and teams
    question: How do I overwrite every user, environment and team with a data import?
  - id: users_current_user_users_me_get
    intent: Get the current user
    question: Who am I signed in as?
  - id: users_patch_current_user_users_me_patch
    intent: Update my own user profile
    question: How do I deactivate my own user account?
  - id: users_user_users__id__get
    intent: Get a user
    question: How do I look up one user by id?
  - id: users_patch_user_users__id__patch
    intent: Update a user's profile
    question: How do I deactivate another user?
  phrasing_ops: 10
  slug: popsink-users-api
- baseURL: https://app.popsink.com
  baseurl_source: declared
  description: The Health Checks API from Popsink — 4 operation(s) for health checks.
  name: Popsink Health Checks API
  phrasing_intents:
  - id: healthchecks_api_healthchecks_get
    intent: Check the API health
    question: Is the Popsink API up right now?
  - id: healthchecks_k8s_healthchecks_k8s_get
    intent: Check Kubernetes health
    question: Is the Kubernetes cluster healthy?
  - id: healthchecks_db_healthchecks_db_get
    intent: Check the database health
    question: Is the database up and responding?
  - id: healthchecks_debug_healthchecks_debug_get
    intent: Show debug info
    question: What debug information is available?
  phrasing_ops: 4
  slug: popsink-health-checks-api
artifact_total: 50
collections:
- collection_type: open
  name: Fast admin API
  slug: open-popsink-admin-api
- collection_type: open
  name: Fast admin auth API
  slug: open-popsink-auth-api
- collection_type: open
  name: Fast admin brokers API
  slug: open-popsink-brokers-api
- collection_type: open
  name: Fast admin connector types API
  slug: open-popsink-connector-types-api
- collection_type: open
  name: Fast admin connectors API
  slug: open-popsink-connectors-api
- collection_type: open
  name: Fast admin env_member API
  slug: open-popsink-env-member-api
- collection_type: open
  name: Fast admin env_request API
  slug: open-popsink-env-request-api
- collection_type: open
  name: Fast admin envs API
  slug: open-popsink-envs-api
- collection_type: open
  name: Fast admin healthchecks API
  slug: open-popsink-healthchecks-api
- collection_type: open
  name: Fast admin jobs-smt API
  slug: open-popsink-jobs-smt-api
- collection_type: open
  name: Fast admin organizations API
  slug: open-popsink-organizations-api
- collection_type: open
  name: Fast admin pipelines API
  slug: open-popsink-pipelines-api
- collection_type: open
  name: Fast admin Popsink Public API API
  slug: open-popsink-popsink-public-api-api
- collection_type: open
  name: Fast admin probes API
  slug: open-popsink-probes-api
- collection_type: open
  name: Fast admin saml API
  slug: open-popsink-saml-api
- collection_type: open
  name: Fast admin schemas API
  slug: open-popsink-schemas-api
- collection_type: open
  name: Fast admin team_member API
  slug: open-popsink-team-member-api
- collection_type: open
  name: Fast admin team_request API
  slug: open-popsink-team-request-api
- collection_type: open
  name: Fast admin teams API
  slug: open-popsink-teams-api
- collection_type: open
  name: Fast admin user-logs API
  slug: open-popsink-user-logs-api
- collection_type: open
  name: Fast admin users API
  slug: open-popsink-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/popsink/plans/popsink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/popsink-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/popsink/capabilities/popsink-capability-edges.yml
  title: Popsink Business Capability Map
  type: CapabilityMap
  url: capabilities/popsink-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/popsink/overlays/popsink-onprem-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/popsink-onprem-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://popsink.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.popsink.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.popsink.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.popsink.com/public/public-api.json
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.popsink.com/quickstart
- group: company
  title: ''
  type: Blog
  url: https://popsink.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://popsink.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.popsink.com
- group: start
  title: ''
  type: Login
  url: https://app.popsink.com
- group: operate
  title: ''
  type: Support
  url: https://popsink.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://popsink.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://popsink.com/privacy-policy
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.popsink.com/roadmap
- group: operate
  title: ''
  type: StatusPage
  url: https://status.popsink.com
- group: operate
  href: https://artifacts.apis.io/popsink/changelog/popsink-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/popsink-changelog.yml
- group: build
  title: ''
  type: Integrations
  url: https://popsink.com/integrations
- group: auth
  href: https://artifacts.apis.io/popsink/authentication/popsink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/popsink-authentication.yml
- group: design
  href: https://artifacts.apis.io/popsink/conventions/popsink-conventions.yml
  title: ''
  type: Conventions
  url: conventions/popsink-conventions.yml
- group: design
  href: https://artifacts.apis.io/popsink/errors/popsink-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/popsink-problem-types.yml
- group: design
  href: https://artifacts.apis.io/popsink/lifecycle/popsink-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/popsink-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/popsink/data-model/popsink-data-model.yml
  title: ''
  type: DataModel
  url: data-model/popsink-data-model.yml
- group: design
  href: https://artifacts.apis.io/popsink/conformance/popsink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/popsink-conformance.yml
- group: agent
  href: https://artifacts.apis.io/popsink/mcp/popsink-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/popsink-mcp.yml
- group: agent
  href: https://artifacts.apis.io/popsink/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/popsink/agentic-access/popsink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/popsink-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/popsink/llms/popsink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/popsink-llms.txt
- group: auth
  href: https://artifacts.apis.io/popsink/security/popsink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/popsink-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/popsink/terms/popsink-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/popsink-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/popsink/privacy/popsink-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/popsink-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/popsink/eligibility/popsink-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/popsink-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/popsink/data-license/popsink-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/popsink-data-license.yml
created: '2026-07-17'
description: Popsink is a real-time data replication and change data capture (CDC) platform that continuously moves data out of mission-critical and legacy systems into cloud data platforms with low latency and minimal production impact. It offers a broad catalog of source and target connectors (Postgres, MySQL, Oracle, MSSQL, MongoDB, Kafka, IBM Z / IBMi (AS/400), SAP, Salesforce, HubSpot, Snowflake, BigQuery, Databricks, ClickHouse, Iceberg, and more) and flexible deployment options spanning SaaS, bring-your-own-cloud, self-hosted Kubernetes, single-VM, on-premises, and air-gapped installs. Popsink exposes a public REST API and an on-prem control-plane REST API (OAuth2 password / JWT bearer, with SAML SSO) for managing pipelines, connectors, environments, teams, schemas, and transforms. Backed by Seedcamp.
finops:
- has_sources: true
  method: derived
  name: Popsink Finops
  primary_unit: million monthly transactions
  service_category: ''
  slug: popsink-finops
  template: false
image: https://cdn.prod.website-files.com/68c803b0497f18f5503b81d9/68c84fa4ed5fa62ff869c94f_Fav%20Icon%20256x256.png
layout: provider
modified: '2026-09-16'
name: Popsink
nav: Providers
network: true
overview: 'Popsink publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Admin API, Auth API, Brokers API, and 18 more. Tagged areas include Company, Change Data Capture, Data Replication, Data Integration, and Real-Time Data.


  The Popsink catalog on APIs.io includes 1 Spectral governance ruleset.


  Popsink''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 27 more developer resources.'
plans:
- name: Popsink Plans Pricing
  plan_count: 9
  slug: popsink-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Popsink API Rules
  rule_count: 50
  severity_counts:
    error: 36
    hint: 0
    info: 7
    warn: 7
  slug: popsink-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.99
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 48.1
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 51.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/popsink/popsink-2026-08-17T081318.png
security:
- kind: authentication
  name: Popsink Authentication
  slug: popsink-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Popsink Domain Security
  slug: popsink-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Create a Popsink replication pipeline
  slug: popsink-create-replication-pipeline
  url: https://artifacts.apis.io/popsink/skills/popsink-create-replication-pipeline.md
- name: Operate and monitor a Popsink pipeline
  slug: popsink-operate-pipeline
  url: https://artifacts.apis.io/popsink/skills/popsink-operate-pipeline.md
slug: popsink
tags:
- Company
- Change Data Capture
- Data Replication
- Data Integration
- Real-Time Data
- Streaming
- ETL
- Database
- Data Platform
website: https://popsink.com
---
