---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 76
  human_in_the_loop: 4
  name: Ardent Agentic Access
  operation_count: 134
  slug: ardent-agentic-access
  summary_line: 134 operations · 76 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The v1-api-keys API from Ardent — 2 operation(s) for v1-api-keys.
  name: Ardent v1-api-keys API
  phrasing_intents:
  - id: list_api_keys_v1_orgs__org_id__api_keys_get
    intent: List an organization's API keys
    question: Which API keys exist for my organization?
  - id: create_new_api_key_v1_orgs__org_id__api_keys_post
    intent: Create an API key for an organization
    question: How do I generate a new API key for my organization?
  - id: revoke_api_key_endpoint_v1_orgs__org_id__api_keys__api_key_id__delete
    intent: Revoke an API key
    question: How do I delete an API key I no longer need?
  phrasing_ops: 3
  slug: ardent-v1-api-keys-api
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The v1-branching API from Ardent — 2 operation(s) for v1-branching.
  name: Ardent v1-branching API
  phrasing_intents:
  - id: create_service_branch_v1_branch_create_post
    intent: Create a branch for a connector
    question: How do I create a new branch for a connector?
  - id: route_proxy_connection_v1_branch_route_post
    intent: Route a proxy connection to its branch
    question: How does the proxy route a connection to the right branch?
  - id: get_branches_v1_branches__connector_id__get
    intent: List a connector's branches
    question: Which branches exist for a connector?
  phrasing_ops: 3
  slug: ardent-v1-branching-api
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The v1-connectors API from Ardent — 10 operation(s) for v1-connectors.
  name: Ardent v1-connectors API
  phrasing_intents:
  - id: create_connector_endpoint_v1_connectors_post
    intent: Create a connector to a source database
    question: How do I connect a new PostgreSQL source to my organization?
  - id: list_connectors_endpoint_v1_connectors_get
    intent: List connectors in an organization
    question: Which connectors are set up in my organization?
  - id: get_connector_endpoint_v1_connectors__connector_id__get
    intent: Get a connector with its schema and status
    question: What tables and schemas does a connector index, and what status does it report?
  - id: update_connector_endpoint_v1_connectors__connector_id__put
    intent: Update a connector's connection details
    question: How do I reconnect an existing connector to a different source database?
  - id: delete_connector_endpoint_v1_connectors__connector_id__delete
    intent: Delete a connector and its resources
    question: How do I permanently remove a connector and its replication pipeline?
  - id: get_connector_connection_details_endpoint_v1_connectors__connector_id__connection_details_get
    intent: Get decrypted connection details for a connector
    question: Where can I see the decrypted credentials stored for a connector?
  - id: lock_connector_deletion_endpoint_v1_connectors__connector_id__deletion_lock_post
    intent: Lock a connector against deletion
    question: How do I protect a connector from being deleted by mistake?
  - id: unlock_connector_deletion_endpoint_v1_connectors__connector_id__deletion_lock_delete
    intent: Remove a connector deletion lock
    question: How do I clear the deletion lock on a connector?
  phrasing_ops: 20
  slug: ardent-v1-connectors-api
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The v1-operations API from Ardent — 1 operation(s) for v1-operations.
  name: Ardent v1-operations API
  phrasing_intents:
  - id: get_operation_endpoint_v1_operations__operation_id__get
    intent: Check the status of an async operation
    question: Has my long-running operation finished yet?
  phrasing_ops: 1
  slug: ardent-v1-operations-api
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The v1-orgs API from Ardent — 7 operation(s) for v1-orgs.
  name: Ardent v1-orgs API
  phrasing_intents:
  - id: list_orgs_v1_orgs_get
    intent: List organizations I belong to
    question: Which organizations am I a member of?
  - id: create_org_v1_orgs_post
    intent: Create an organization
    question: How do I create a new organization?
  - id: get_org_details_v1_orgs__org_id__get
    intent: Get full details of an organization
    question: What role do I have in a particular organization?
  - id: update_org_v1_orgs__org_id__patch
    intent: Rename an organization
    question: Can I rename an existing organization?
  - id: delete_org_v1_orgs__org_id__delete
    intent: Delete an organization
    question: How do I delete an organization I no longer need?
  - id: list_org_members_v1_orgs__org_id__members_get
    intent: List members of an organization
    question: Who are the members of a given organization?
  - id: update_member_role_v1_orgs__org_id__members__target_user_id__patch
    intent: Change a member's role in an organization
    question: Can I promote a member to admin?
  - id: remove_org_member_v1_orgs__org_id__members__target_user_id__delete
    intent: Remove a member from an organization
    question: How do I remove someone from my organization?
  phrasing_ops: 14
  slug: ardent-v1-orgs-api
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The v1-projects API from Ardent — 2 operation(s) for v1-projects.
  name: Ardent v1-projects API
  phrasing_intents:
  - id: create_project_endpoint_v1_projects_post
    intent: Create a new project
    question: How do I create a new project?
  - id: list_projects_endpoint_v1_projects_get
    intent: List my organization's projects
    question: Which projects exist in my organization?
  - id: get_project_endpoint_v1_projects__project_id__get
    intent: Get a project
    question: What are the details of one project?
  - id: update_project_endpoint_v1_projects__project_id__patch
    intent: Rename a project
    question: Can I rename an existing project?
  - id: delete_project_endpoint_v1_projects__project_id__delete
    intent: Delete a project
    question: How do I delete a project?
  phrasing_ops: 5
  slug: ardent-v1-projects-api
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The FastAPI API from Ardent — 1 operation(s) for fastapi.
  name: Ardent Fast API
  phrasing_intents:
  - id: read_root__get
    intent: Read the root of the Fast API
    question: What does the Fast API's root endpoint return?
  phrasing_ops: 1
  slug: ardent-fastapi-api
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The Health API from Ardent — 1 operation(s) for health.
  name: Ardent Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check the service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: ardent-health-api
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The Healthz API from Ardent — 1 operation(s) for healthz.
  name: Ardent Healthz API
  phrasing_intents:
  - id: healthz_healthz_get
    intent: Check the process liveness probe
    question: Is the process alive, according to the liveness probe?
  phrasing_ops: 1
  slug: ardent-healthz-api
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The Readyz API from Ardent — 1 operation(s) for readyz.
  name: Ardent Readyz API
  phrasing_intents:
  - id: readyz_readyz_get
    intent: Check whether the service is ready to serve
    question: Is the service up and ready to serve requests right now?
  phrasing_ops: 1
  slug: ardent-readyz-api
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The v1-auth API from Ardent — 3 operation(s) for v1-auth.
  name: Ardent V1 Auth API
  phrasing_intents:
  - id: bootstrap_v1_bootstrap_get
    intent: Initialize the app with full user and org context
    question: How do I load the user profile, org list and active org permissions in one call?
  - id: get_my_orgs_v1_my_orgs_get
    intent: List the organizations I belong to
    question: Which organizations does my user account belong to?
  - id: get_me_v1_me_get
    intent: Get my user profile and org check
    question: What does the user profile look like after login?
  - id: delete_my_account_v1_me_delete
    intent: Delete my user account
    question: How do I delete my own account?
  - id: update_my_profile_v1_me_patch
    intent: Update my user profile
    question: How do I change my display name?
  phrasing_ops: 5
  slug: ardent-v1-auth-api
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The v1-billing API from Ardent — 3 operation(s) for v1-billing.
  name: Ardent V1 Billing API
  phrasing_intents:
  - id: create_subscription_endpoint_v1_orgs__org_id__billing_subscriptions_post
    intent: Start a self-serve subscription
    question: How do I start a self-serve subscription for my organization?
  - id: get_subscription_endpoint_v1_orgs__org_id__billing_subscription_get
    intent: Get an organization's subscription status
    question: Is my organization currently subscribed?
  - id: delete_subscription_endpoint_v1_orgs__org_id__billing_subscription_delete
    intent: Cancel an organization's subscription
    question: How do I cancel my organization's subscription?
  - id: update_subscription_endpoint_v1_orgs__org_id__billing_subscriptions_update_post
    intent: Upgrade, downgrade or cancel a subscription
    question: How do I upgrade my organization's plan?
  phrasing_ops: 4
  slug: ardent-v1-billing-api
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The v1-cli API from Ardent — 12 operation(s) for v1-cli.
  name: Ardent V1 Cli API
  phrasing_intents:
  - id: cli_auth_init_v1_cli_auth_init_post
    intent: Start a CLI auth session
    question: How does the CLI begin an OAuth login session?
  - id: cli_auth_poll_v1_cli_auth_poll_get
    intent: Poll a CLI auth session
    question: Has the user finished logging in through the browser?
  - id: cli_auth_complete_v1_cli_auth_complete_post
    intent: Complete CLI auth after OAuth
    question: How does the frontend finish the CLI login after OAuth?
  - id: cli_auth_select_org_v1_cli_auth_select_org_post
    intent: Select an org during CLI auth
    question: What does the CLI do when a user has more than one organization?
  - id: cli_get_me_v1_cli_me_get
    intent: Get the CLI user's profile
    question: Which user and organization is my CLI API key signed in as?
  - id: cli_list_connectors_v1_cli_connectors_get
    intent: List connectors for the CLI
    question: Which connectors are available to the CLI user?
  - id: cli_list_branches_v1_cli_branches_get
    intent: List branches for a connector
    question: What branches exist for a connector?
  - id: cli_delete_branch_v1_cli_branches__branch_id__delete
    intent: Delete a connector branch
    question: How do I delete a branch from a connector?
  phrasing_ops: 14
  slug: ardent-v1-cli-api
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The v1-environments API from Ardent — 10 operation(s) for v1-environments.
  name: Ardent V1 Environments API
  phrasing_intents:
  - id: create_aws_setup_link_endpoint_v1_environments_aws_setup_link_post
    intent: Create an AWS setup link
    question: How do I generate a link for a new AWS account connection?
  - id: confirm_aws_account_connection_endpoint_v1_environments_aws_account_connections__aws_account_connection_id__patch
    intent: Confirm an AWS account connection
    question: How do I confirm an AWS account connection with a role ARN?
  - id: list_environments_endpoint_v1_environments_get
    intent: List environments
    question: Which environments exist in my organization?
  - id: create_environment_endpoint_v1_environments_post
    intent: Create an environment
    question: How do I create a new environment with Neon credentials?
  - id: rotate_environment_neon_api_key_endpoint_v1_environments__environment_id__neon_api_key_post
    intent: Rotate an environment's Neon API key
    question: How do I rotate the Neon API key for an environment?
  - id: list_aws_account_connections_endpoint_v1_environments_aws_account_connections_get
    intent: List AWS account connections
    question: Which AWS account connections are set up?
  - id: redeploy_environment_endpoint_v1_environments__environment_id__redeploy_post
    intent: Redeploy an environment
    question: How do I redeploy an environment?
  - id: get_environment_endpoint_v1_environments__environment_id__get
    intent: Get an environment
    question: What provider, region and status is an environment on?
  phrasing_ops: 13
  slug: ardent-v1-environments-api
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The v1-github API from Ardent — 5 operation(s) for v1-github.
  name: Ardent V1 Github API
  phrasing_intents:
  - id: get_github_status_v1_user_github_status_get
    intent: Check if my GitHub is connected
    question: Is my GitHub account connected to my profile?
  - id: connect_github_v1_user_github_connect_post
    intent: Connect my GitHub account
    question: How do I link my GitHub account to my profile?
  - id: unlink_github_v1_user_github_unlink_post
    intent: Disconnect my GitHub account
    question: How do I disconnect GitHub from my account?
  - id: search_repos_v1_github_repos_search_get
    intent: Search GitHub repositories
    question: How do I search public GitHub repos without a connection?
  - id: get_my_repos_v1_github_repos_mine_get
    intent: List my GitHub repositories
    question: Which of my repos can I see through the API?
  phrasing_ops: 5
  slug: ardent-v1-github-api
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The v1-github-app API from Ardent — 4 operation(s) for v1-github-app.
  name: Ardent V1 Github App API
  phrasing_intents:
  - id: get_github_app_status_v1_github_app_status_get
    intent: Check if the GitHub App is installed
    question: Is the GitHub App installed for my account?
  - id: list_installations_v1_github_app_installations_get
    intent: List active GitHub App installations
    question: Which GitHub App installations does the current user have?
  - id: register_installation_v1_github_app_installations_post
    intent: Register a GitHub App installation
    question: How do I register a new GitHub App installation after installing it on GitHub?
  - id: list_repos_v1_github_app_repos_get
    intent: List repositories accessible to the GitHub App
    question: Which repositories can the GitHub App access?
  - id: handle_webhook_v1_github_app_webhook_post
    intent: Handle GitHub App webhook events
    question: How does the server receive and verify GitHub App webhook events?
  phrasing_ops: 5
  slug: ardent-v1-github-app-api
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The v1-internal API from Ardent — 19 operation(s) for v1-internal.
  name: Ardent V1 Internal API
  phrasing_intents:
  - id: list_orphan_neon_projects_route_v1_internal_neon_orphan_projects_get
    intent: List orphaned Neon projects
    question: Which Neon projects are orphaned and classified as such?
  - id: reclaim_orphan_neon_projects_route_v1_internal_neon_orphan_projects_reclaim_post
    intent: Reclaim orphaned Neon projects
    question: How do I reclaim orphaned Neon projects?
  - id: recover_engine_setup_route_v1_internal_connectors__connector_id__recover_engine_setup_post
    intent: Replace a stale connector engine setup
    question: How do I replace the stale active engine setup on a connector?
  - id: reset_connector_route_v1_internal_connectors__connector_id__reset_post
    intent: Reset a connector
    question: How do I reset a connector without it timing out?
  - id: reconcile_pgstream_deployments_route_v1_internal_connectors__connector_id__reconcile_pgstream_deployments_post
    intent: Reconcile pgstream deployments
    question: How do I reconcile a connector's pgstream state with live Kubernetes?
  - id: reconcile_pgstream_relax_fk_env_route_v1_internal_connectors__connector_id__reconcile_pgstream_relax_fk_env_post
    intent: Reconcile pgstream FK-relaxation env
    question: How do I reconcile pgstream writer FK-relaxation with config?
  - id: mark_branch_masked_ready_route_v1_internal_branches__branch_id__mark_masked_ready_post
    intent: Release a branch hook-readiness gate
    question: How do I release a branch's hook-readiness gate?
  - id: deep_reset_connector_route_v1_internal_connectors__connector_id__deep_reset_post
    intent: Deep reset one source DB of a connector
    question: How do I rebuild just one source DB's pgstream pipeline?
  phrasing_ops: 19
  slug: ardent-v1-internal-api
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The v1-internal-health API from Ardent — 7 operation(s) for v1-internal-health.
  name: Ardent V1 Internal Health API
  phrasing_intents:
  - id: list_connectors_health_endpoint_v1_internal_connectors_health_get
    intent: List streaming connector health states
    question: Which streaming connectors are crashing or have stale WAL senders?
  - id: list_connector_health_coverage_endpoint_v1_internal_connectors_health_coverage_get
    intent: Find connectors missing fresh health rows
    question: Which live connectors have no current health row?
  - id: list_unreconciled_pgstream_deployments_endpoint_v1_internal_connectors_health_unreconciled_pgstream_get
    intent: Find connectors with deployed pgstream but no record
    question: There's a pgstream deployment on Kubernetes but no persisted entry for it — what is it?
  - id: get_connector_health_endpoint_v1_internal_connectors_health__connector_id__get
    intent: Get health and events for one connector
    question: What does one connector's health look like across all its deployments?
  - id: release_connector_quarantine_endpoint_v1_internal_connectors_quarantine__quarantine_id__release_post
    intent: Release a quarantined pgstream deployment
    question: How do I release a quarantined pgstream deployment?
  - id: list_internal_readiness_checks_endpoint_v1_internal_connectors__connector_id__readiness_checks_get
    intent: List a connector's readiness check evidence
    question: Why did a connector fail validation, and which checks failed?
  - id: list_internal_readiness_attempts_endpoint_v1_internal_connectors__connector_id__readiness_attempts_get
    intent: See a connector's readiness check history
    question: How many times has a connector run engine-setup, and did it pass?
  phrasing_ops: 7
  slug: ardent-v1-internal-health-api
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The v1-policies API from Ardent — 5 operation(s) for v1-policies.
  name: Ardent V1 Policies API
  phrasing_intents:
  - id: create_policy_endpoint_v1_policies_post
    intent: Create an org policy
    question: How do I create a policy for my organization?
  - id: list_policies_endpoint_v1_policies_get
    intent: List an organization's policies
    question: Which policies are assigned to a connector in my organization?
  - id: get_policy_endpoint_v1_policies__policy_id__get
    intent: Get a policy
    question: What is the name and configuration of a specific policy?
  - id: update_policy_endpoint_v1_policies__policy_id__patch
    intent: Update a policy's name or config
    question: Can I rename a policy or change its configuration?
  - id: delete_policy_endpoint_v1_policies__policy_id__delete
    intent: Delete a policy and its assignments
    question: How do I delete a policy and everything assigned to it?
  - id: create_assignment_endpoint_v1_policies__policy_id__assignments_post
    intent: Assign a policy to a scope
    question: How do I assign a policy to a connector or branch?
  - id: list_assignments_endpoint_v1_policies__policy_id__assignments_get
    intent: List where a policy is assigned
    question: Which scopes is a given policy assigned to?
  - id: update_assignment_endpoint_v1_policies__policy_id__assignments_patch
    intent: Change an existing assignment's run order
    question: Can I change the run order priority of an assignment that already exists?
  phrasing_ops: 10
  slug: ardent-v1-policies-api
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The v1-posthog API from Ardent — 1 operation(s) for v1-posthog.
  name: Ardent V1 Posthog API
  phrasing_intents:
  - id: add_user_action_v1_posthog_event_post
    intent: Send telemetry events to PostHog
    question: How do I send user actions as telemetry events to PostHog?
  phrasing_ops: 1
  slug: ardent-v1-posthog-api
- baseURL: https://api.tryardent.com
  baseurl_source: declared
  description: The v1-system API from Ardent — 1 operation(s) for v1-system.
  name: Ardent V1 System API
  phrasing_intents:
  - id: get_git_branch_v1_system_git_info_get
    intent: Get the current git branch
    question: Which git branch is the repository currently on?
  phrasing_ops: 1
  slug: ardent-v1-system-api
artifact_total: 36
collections:
- collection_type: open
  name: Ardent v1-api-keys API
  slug: open-ardent-v1-api-keys-api
- collection_type: open
  name: Ardent v1-api-keys v1-branching API
  slug: open-ardent-v1-branching-api
- collection_type: open
  name: Ardent v1-api-keys v1-connectors API
  slug: open-ardent-v1-connectors-api
- collection_type: open
  name: Ardent v1-api-keys v1-operations API
  slug: open-ardent-v1-operations-api
- collection_type: open
  name: Ardent v1-api-keys v1-orgs API
  slug: open-ardent-v1-orgs-api
- collection_type: open
  name: Ardent v1-api-keys v1-projects API
  slug: open-ardent-v1-projects-api
common:
- group: other
  href: https://artifacts.apis.io/ardent/capabilities/ardent-capability-edges.yml
  title: Ardent Business Capability Map
  type: CapabilityMap
  url: capabilities/ardent-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/ardent/plans/ardent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ardent-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.tryardent.com/
- group: build
  href: https://artifacts.apis.io/ardent/packages/ardent-packages.yml
  title: ''
  type: Packages
  url: packages/ardent-packages.yml
- group: build
  href: https://artifacts.apis.io/ardent/cli/ardent-cli.yml
  title: ''
  type: CLI
  url: cli/ardent-cli.yml
- group: agent
  href: https://artifacts.apis.io/ardent/llms/ardent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ardent-llms.txt
- group: agent
  href: https://artifacts.apis.io/ardent/mcp/ardent-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ardent-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ardent/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/ardent/sandbox/ardent-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ardent-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ardent/conventions/ardent-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ardent-conventions.yml
- group: design
  href: https://artifacts.apis.io/ardent/lifecycle/ardent-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ardent-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ardent/conformance/ardent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ardent-conformance.yml
- group: design
  href: https://artifacts.apis.io/ardent/errors/ardent-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ardent-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ardent/data-model/ardent-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ardent-data-model.yml
- group: other
  href: https://artifacts.apis.io/ardent/overlays/ardent-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ardent-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/ardent/security/ardent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ardent-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ardent/agentic-access/ardent-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ardent-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ardent/authentication/ardent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ardent-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tryardent.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tryardent.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tryardent.com/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tryardent.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.tryardent.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tryardent.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.tryardent.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.tryardent.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tryardent.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tryardent.com/legal/privacy-policy
- group: other
  title: ''
  type: X
  url: https://x.com/ArdentAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ardent-db
- group: commercial
  href: https://artifacts.apis.io/ardent/terms/ardent-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ardent-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ardent/privacy/ardent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ardent-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ardent/eligibility/ardent-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ardent-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ardent/data-license/ardent-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ardent-data-license.yml
created: '2026-07-17'
description: Ardent is a database branching platform for Postgres that lets developers and AI coding agents clone any production or development database in seconds into fully isolated, disposable branches. Each branch is isolated at both the compute and storage layers using copy-on-write, autoscales to zero when idle, and never touches production, so agents and CI/CD pipelines can run migrations, backfills, destructive tests, and risky experiments against production-like data with zero blast radius. Ardent exposes a REST API (api.tryardent.com), a first-party npm CLI (ardent-cli), and connectors for Supabase, AWS RDS, PlanetScale, and self-hosted Postgres 13+.
finops:
- has_sources: true
  method: derived
  name: Ardent Finops
  primary_unit: cu-hr (1 vcpu + 4 gb ram)
  service_category: ''
  slug: ardent-finops
  template: false
image: https://tryardent.com/og-image.png
layout: provider
modified: '2026-07-18'
name: Ardent
nav: Providers
network: true
overview: 'Ardent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including v1-api-keys API, v1-branching API, v1-connectors API, and 18 more. Tagged areas include Company, Database, PostgreSQL, Database Branching, and Developer Tools.


  The Ardent catalog on APIs.io includes 1 Spectral governance ruleset.


  Ardent''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, support, and 27 more developer resources.'
plans:
- name: Ardent Plans Pricing
  plan_count: 5
  slug: ardent-plans-pricing
- name: Ardent Price Estimates
  plan_count: 0
  slug: ardent-price-estimates
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Ardent API Rules
  rule_count: 40
  severity_counts:
    error: 28
    hint: 0
    info: 3
    warn: 9
  slug: ardent-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.88
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 75.5
    contract_governance: 18.2
    contract_quality: 51.9
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ardent/ardent-2026-07-25T201116.png
security:
- kind: authentication
  name: Ardent Authentication
  slug: ardent-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ardent Domain Security
  slug: ardent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Give an AI agent an isolated ephemeral database
  slug: ardent-agent-ephemeral-database
  url: https://artifacts.apis.io/ardent/skills/ardent-agent-ephemeral-database.md
- name: Connect a Postgres source and create a branch
  slug: ardent-connect-and-branch
  url: https://artifacts.apis.io/ardent/skills/ardent-connect-and-branch.md
slug: ardent
tags:
- Company
- Database
- PostgreSQL
- Database Branching
- Developer Tools
- Sandbox
- AI Agents
- CI/CD
- Data Infrastructure
- Testing
website: https://www.tryardent.com/
---
