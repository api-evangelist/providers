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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 0
  name: Devtron Agentic Access
  operation_count: 110
  slug: devtron-agentic-access
  summary_line: 110 operations · 49 acting
api_count: 1
apis:
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: Application management operations including creation, listing, and updates
  name: Devtron Applications API
  phrasing_intents:
  - id: createApplication
    intent: Create an application
    question: How do I create a new application from a template?
  - id: updateApplicationProjectsAndLabels
    intent: Move an application to a project and relabel it
    question: How do I move an existing application to another project?
  - id: listApplications
    intent: List applications
    question: What applications are deployed or partially configured in Devtron?
  - id: updateProjectForApp
    intent: Move an application to a project
    question: How do I move an application to a different project?
  phrasing_ops: 4
  slug: devtron-applications-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: Core authentication endpoints including login, token refresh, and auth verification.
  name: Devtron Authentication API
  phrasing_intents:
  - id: LoginHandler
    intent: Log in and get a session token
    question: How do I authenticate a user and get a session token?
  - id: RefreshTokenHandler
    intent: Refresh a session token
    question: How do I renew my session token before it expires?
  - id: AuthVerification
    intent: Check if I am authenticated
    question: Is my current session token still valid?
  - id: AuthVerificationV2
    intent: Check authentication status (v2)
    question: Is there a v2 endpoint for verifying authentication?
  - id: CheckUserRoles
    intent: Check the logged-in user's roles
    question: What roles does the logged-in user have?
  - id: HandleOIDCLogin
    intent: Start the OIDC login flow
    question: How do I begin the OIDC login flow?
  - id: HandleOIDCAuthLogin
    intent: Start OIDC login on the auth path
    question: Is there an alternate path for OIDC login?
  - id: HandleOIDCCallback
    intent: Handle the OIDC callback
    question: What happens after the OIDC provider redirects back?
  phrasing_ops: 9
  slug: devtron-authentication-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: The bulk_other API from Devtron — 2 operation(s) for bulk_other.
  name: Devtron Bulk Other API
  phrasing_intents:
  - id: FindBulkUpdateReadme
    intent: Get the bulk update readme for a resource
    question: What does the bulk update process require for a given resource kind?
  - id: GetBulkAppName
    intent: Dry-run a bulk application update
    question: Which applications would be affected by a bulk update of my apps?
  phrasing_ops: 2
  slug: devtron-bulk-other-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: Endpoints for managing authentication and authorization caches.
  name: Devtron Cache Management API
  phrasing_intents:
  - id: GetRoleCacheDump
    intent: Dump the role cache
    question: What roles are currently cached in Devtron?
  - id: InvalidateRoleCache
    intent: Clear the role cache
    question: How do I clear the role cache so users get fresh role data?
  phrasing_ops: 2
  slug: devtron-cache-management-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: The Change Chart API from Devtron — 1 operation(s) for change chart.
  name: Devtron Change Chart API
  phrasing_intents:
  - id: PatchAppEnv
    intent: Change an app's deployment template
    question: How do I change which Helm chart an application deploys in an environment?
  phrasing_ops: 1
  slug: devtron-change-chart-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: The Clone Workflow API from Devtron — 1 operation(s) for clone workflow.
  name: Devtron Clone Workflow API
  phrasing_intents:
  - id: CloneApplicationWorkflow
    intent: Clone an application workflow to another environment
    question: How do I copy an application workflow from one environment to another?
  phrasing_ops: 1
  slug: devtron-clone-workflow-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: Operations related to clusters and environments
  name: Devtron Cluster Environment API
  phrasing_intents:
  - id: getClustersWithEnvironments
    intent: List clusters with their environments
    question: Which clusters exist and what environments do they have?
  - id: getEnvironmentsForCluster
    intent: List environments on a cluster
    question: What environments are deployed on a specific cluster?
  phrasing_ops: 2
  slug: devtron-cluster-environment-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: Operations related to cluster creation, update, and validation
  name: Devtron Cluster Management API
  phrasing_intents:
  - id: DeleteCluster
    intent: Delete a cluster
    question: How do I remove a cluster from Devtron?
  - id: UpdateCluster
    intent: Update an existing cluster's config
    question: How do I change the configuration of a cluster I already have?
  - id: GetCluster
    intent: Get a cluster's details
    question: What are the details of one cluster?
  - id: GetAuthClusterList
    intent: List clusters I can access
    question: Which clusters can I access?
  - id: ValidateCluster
    intent: Validate a cluster's kubeconfig
    question: How do I check that a kubeconfig is valid for a cluster?
  - id: SaveClusters
    intent: Save configurations for several clusters
    question: How do I save configurations for multiple clusters at once?
  phrasing_ops: 6
  slug: devtron-cluster-management-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: Retrieves the deployment history for a specific CD pipeline based on various filter criteria.
  name: Devtron Deployment History API
  phrasing_intents:
  - id: getDeploymentHistory
    intent: Get deployment history for a CD pipeline
    question: What deployments has a CD pipeline made over time?
  - id: FetchHistoryByDeployedConfigurationDetail
    intent: Get one deployed configuration's history
    question: What happened to a specific config map or secret in a deployment?
  - id: FetchHistoryListByDeployedConfigurationDetail
    intent: List history of a deployed configuration
    question: Which versions of a config map or secret were deployed?
  - id: FetchHistoryListForAllDeployedConfigurations
    intent: Get all deployed configuration history
    question: What deployment templates, strategies and secrets were used in a workflow run?
  phrasing_ops: 4
  slug: devtron-deployment-history-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: The Devtron Server version API from Devtron — 1 operation(s) for devtron server version.
  name: Devtron Server version API
  phrasing_intents:
  - id: getVersion
    intent: Get the Devtron server version
    question: Which version of the Devtron server is running?
  phrasing_ops: 1
  slug: devtron-devtron-server-version-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: Operations for creating, updating, and deleting environments
  name: Devtron Environment Management API
  phrasing_intents:
  - id: CreateEnvironment
    intent: Create an environment in a cluster
    question: How do I create a new environment in a cluster?
  - id: UpdateEnvironment
    intent: Update an existing environment
    question: How do I change the namespace or Prometheus endpoint of an existing environment?
  - id: GetEnvironmentById
    intent: Get an environment by ID
    question: How do I look up an environment's details from its ID?
  - id: DeleteEnvironmentViaPost
    intent: Delete an environment via POST
    question: How do I delete an environment using the POST delete endpoint?
  phrasing_ops: 4
  slug: devtron-environment-management-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: The GitOps Validation API from Devtron — 2 operation(s) for gitops validation.
  name: Devtron GitOps Validation API
  phrasing_intents:
  - id: GitOpsValidateDryRun
    intent: Dry-run a GitOps configuration
    question: Can I test a GitOps configuration without saving it?
  - id: CreateGitOpsConfig
    intent: Create a GitOps configuration
    question: How do I save a new GitOps configuration?
  - id: UpdateGitOpsConfig
    intent: Update a GitOps configuration
    question: How do I change an existing GitOps configuration?
  phrasing_ops: 3
  slug: devtron-gitops-validation-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: Helm chart deployment management and operations
  name: Devtron Helm Charts API
  phrasing_intents:
  - id: listDeployedCharts
    intent: List Helm charts deployed to an environment
    question: Which Helm charts are deployed to a given environment?
  - id: fetchNotesTxt
    intent: Get notes.txt for a deployed Helm chart
    question: Where can I read the notes.txt of a Helm chart deployed via GitOps?
  phrasing_ops: 2
  slug: devtron-helm-charts-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: Job management operations for creating, cloning, and retrieving jobs
  name: Devtron Jobs API
  phrasing_intents:
  - id: createOrCloneJob
    intent: Create or clone a job
    question: How do I create a new job in Devtron?
  - id: listJobs
    intent: List jobs
    question: Which jobs exist in my Devtron teams?
  - id: getJobCiPipelineList
    intent: List a job's CI pipelines
    question: What CI pipelines belong to a job?
  phrasing_ops: 3
  slug: devtron-jobs-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: The K8s API from Devtron — 1 operation(s) for k8s.
  name: Devtron K8s API
  phrasing_intents:
  - id: GetResourceRecommendation
    intent: Get CPU and memory recommendations for a Kubernetes resource
    question: How much CPU and memory should a Kubernetes resource be recommended?
  phrasing_ops: 1
  slug: devtron-k8s-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: APIs for managing Kubernetes resources (get, create, update, delete, list).
  name: Devtron K8s Resource API
  phrasing_intents:
  - id: getResourceManifest
    intent: Fetch a Kubernetes resource manifest
    question: What does the manifest of a Kubernetes resource look like?
  - id: updateResourceManifest
    intent: Edit a Kubernetes resource manifest
    question: How do I change the manifest of a Kubernetes resource I already deployed?
  - id: createResource
    intent: Apply a Kubernetes resource manifest
    question: How do I create a Kubernetes resource from a manifest?
  - id: deleteResource
    intent: Delete a Kubernetes resource
    question: How do I remove a Kubernetes resource from a cluster?
  - id: getResourceEvents
    intent: Get events for Kubernetes resources
    question: What events have happened on my Kubernetes resources?
  - id: getPodLogs
    intent: Get logs for a container in a pod
    question: How do I read the logs of a container inside a pod?
  - id: getPodExecSession
    intent: Get a session to exec into a container
    question: How do I open a terminal to run commands inside a container in a pod?
  - id: getApiResources
    intent: List API resources available on a cluster
    question: What API resources does a cluster support?
  phrasing_ops: 11
  slug: devtron-k8s-resource-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: The Labels API from Devtron — 1 operation(s) for labels.
  name: Devtron Labels API
  phrasing_intents:
  - id: getAppLabels
    intent: List application labels
    question: What labels are set on my applications?
  phrasing_ops: 1
  slug: devtron-labels-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: Application listing
  name: Devtron List Applications API
  phrasing_intents:
  - id: listAppAutocomplete
    intent: Autocomplete an application name
    question: How do I suggest app names for an autocomplete field?
  phrasing_ops: 1
  slug: devtron-list-applications-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: Application metadata and information retrieval
  name: Devtron Metadata API
  phrasing_intents:
  - id: listAppLabels
    intent: List all application labels
    question: Which labels are available for tagging applications?
  - id: getAppMetaInfo
    intent: Get basic info for a Helm or non-Helm app
    question: What projects and labels are attached to my application?
  - id: getHelmAppMetaInfo
    intent: Get Helm app meta info
    question: What Helm app info is available for an application?
  phrasing_ops: 3
  slug: devtron-metadata-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: The Notifications API from Devtron — 3 operation(s) for notifications.
  name: Devtron Notifications API
  phrasing_intents:
  - id: findNotificationSetting
    intent: List notification settings
    question: Which notification settings are configured for my apps and environments?
  - id: addNotificationSetting
    intent: Create a notification setting
    question: How do I create a new notification setting for my CI or CD pipelines?
  - id: updateNotificationSetting
    intent: Update a notification setting
    question: How do I change which recipients get notified when a pipeline fails?
  - id: DeleteNotificationSetting
    intent: Delete a notification setting
    question: How do I remove a notification setting I no longer use?
  - id: deleteGroupPolicy
    intent: Find notification recipients
    question: Which email addresses and Slack recipients are configured for notifications?
  - id: findNotificationSettingConfig
    intent: List notification channel configurations
    question: What notification channels like Slack or SES are configured?
  - id: addNotificationSettingConfig
    intent: Create a notification channel configuration
    question: How do I add a new Slack or SES channel for notifications?
  phrasing_ops: 7
  slug: devtron-notifications-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: Endpoints for managing policies.
  name: Devtron Policy Management API
  phrasing_intents:
  - id: AddDefaultPolicyAndRoles
    intent: Create default policies and roles for an app
    question: How do I set up default policies and roles for a Devtron app?
  - id: SyncOrchestratorToCasbin
    intent: Synchronize orchestrator policies to Casbin
    question: How do I push orchestrator policies into Casbin?
  - id: UpdateTriggerPolicyForTerminalAccess
    intent: Update terminal access trigger policies
    question: How do I change the trigger policy for terminal access?
  phrasing_ops: 3
  slug: devtron-policy-management-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: Operations related to Role-Based Access Control, like fetching default roles.
  name: Devtron RBAC API
  phrasing_intents:
  - id: GetAllDefaultRoles
    intent: List default roles
    question: What default roles does Devtron ship with?
  phrasing_ops: 1
  slug: devtron-rbac-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: Operations related to resource recommendations for Kubernetes workloads.
  name: Devtron Resource Recommendation API
  phrasing_intents:
  - id: SyncClusterResourceRecommendations
    intent: Sync resource recommendations for a cluster
    question: How do I push updated CPU and memory recommendations to a cluster?
  - id: GetClusterResourceRecommendationDetails
    intent: Get resource recommendation metadata for a cluster
    question: What CPU and memory recommendations exist for a cluster?
  - id: GetClusterResourceRecommendationList
    intent: List workloads with resource recommendations
    question: Which workloads in an application have resource recommendations?
  phrasing_ops: 3
  slug: devtron-resource-recommendation-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: Operations related to user role groups (CRUD, listing, bulk actions).
  name: Devtron Role Group Management API
  phrasing_intents:
  - id: FetchRoleGroupsV2
    intent: List role groups (v2)
    question: Can I search and sort role groups with the v2 endpoint?
  - id: CreateRoleGroupV2
    intent: Create a role group (v2)
    question: Can I create a role group with the v2 endpoint?
  - id: UpdateRoleGroupV2
    intent: Update a role group (v2)
    question: Can I change a role group's filters with the v2 update?
  - id: FetchRoleGroups
    intent: List all role groups (v1)
    question: What does the v1 endpoint return for every role group?
  - id: CreateRoleGroup
    intent: Create a role group (v1)
    question: Can I create a role group with the v1 endpoint?
  - id: UpdateRoleGroup
    intent: Update a role group (v1)
    question: Can I edit a role group's filters with the v1 update?
  - id: FetchRoleGroupById
    intent: Get a role group by ID (v1)
    question: Can I fetch one role group by ID with the v1 endpoint?
  - id: DeleteRoleGroup
    intent: Delete a role group by ID (v1)
    question: Can I delete a role group by ID with the v1 endpoint?
  phrasing_ops: 12
  slug: devtron-role-group-management-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: Manage Single Sign-On (SSO) provider configurations.
  name: Devtron SSO Configuration API
  phrasing_intents:
  - id: CreateSSOLoginConfig
    intent: Create an SSO login configuration
    question: How do I add Google or GitHub as an SSO login option?
  - id: UpdateSSOLoginConfig
    intent: Update an SSO login configuration
    question: Can I change the URL or config of an existing SSO login?
  - id: GetAllSSOLoginConfig
    intent: List all SSO login configurations
    question: Which SSO login configurations are set up?
  - id: GetSSOLoginConfig
    intent: Get an SSO login configuration by ID
    question: How do I look up one SSO login configuration by its ID?
  - id: GetSSOLoginConfigByName
    intent: Get an SSO login configuration by name
    question: How do I find an SSO login configuration by its name?
  phrasing_ops: 5
  slug: devtron-sso-configuration-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: Operations related to user accounts (CRUD, listing, bulk actions).
  name: Devtron User Management API
  phrasing_intents:
  - id: GetAllUsersV2
    intent: List users with V2 pagination and filtering
    question: How do I list users with the V2 endpoint and sort them by email?
  - id: CreateUserV2
    intent: Create a user with V2 fields
    question: Can I create a new user with the V2 endpoint and assign role filters?
  - id: UpdateUserV2
    intent: Update a user with V2 fields
    question: Can I change a user's roles through the V2 update endpoint?
  - id: GetAllUsers
    intent: List all users (V1)
    question: How do I get every user in the system with the V1 endpoint?
  - id: CreateUser
    intent: Create a user (V1)
    question: Can I create a new user with the V1 endpoint and assign role filters?
  - id: UpdateUser
    intent: Update a user (V1)
    question: Can I change a user's roles with the V1 update endpoint?
  - id: GetUserById
    intent: Get a user by ID (V1)
    question: How do I fetch one user by ID with the V1 endpoint?
  - id: DeleteUser
    intent: Delete a user by ID (V1)
    question: How do I delete a user by ID with the V1 endpoint?
  phrasing_ops: 11
  slug: devtron-user-management-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: The Workflow Management API from Devtron — 2 operation(s) for workflow management.
  name: Devtron Workflow Management API
  phrasing_intents:
  - id: CreateAppWorkflow
    intent: Create a workflow for an application
    question: How do I create a new workflow for an application?
  - id: DeleteAppWorkflow
    intent: Delete an application workflow
    question: How do I delete a workflow from an application?
  phrasing_ops: 2
  slug: devtron-workflow-management-api
- baseURL: https://devtron.example.com/orchestrator
  baseurl_source: declared
  description: The Bulk Update API from Devtron — 5 operation(s) for bulk update.
  name: Devtron Bulk Update API
  phrasing_intents:
  - id: BulkHibernate
    intent: Hibernating applications in bulk
    question: How do I hibernate several applications at once?
  - id: BulkUnHibernate
    intent: Unhibernating applications in bulk
    question: Can I wake up hibernated applications in bulk?
  - id: BulkDeploy
    intent: Deploy applications in bulk
    question: How do I deploy many applications to an environment at once?
  - id: BulkBuildTrigger
    intent: Trigger builds for applications in bulk
    question: Can I trigger builds for many applications at once?
  - id: BulkUpdate
    intent: Bulk edit application configurations
    question: How do I bulk edit deployment templates across several applications?
  phrasing_ops: 5
  slug: devtron-bulk-update-api
artifact_total: 67
asyncapis:
- description: ''
  name: Devtron Notifications Webhooks
  slug: devtron-notifications-webhooks
collections:
- collection_type: open
  name: Devtron APIs Specs Applications API
  slug: open-devtron-applications-api
- collection_type: open
  name: Devtron APIs Specs Applications Authentication API
  slug: open-devtron-authentication-api
- collection_type: open
  name: Devtron APIs Specs Applications bulk_other API
  slug: open-devtron-bulk-other-api
- collection_type: open
  name: Devtron APIs Specs Applications BulkUpdate API
  slug: open-devtron-bulkupdate-api
- collection_type: open
  name: Devtron APIs Specs Applications Cache Management API
  slug: open-devtron-cache-management-api
- collection_type: open
  name: Devtron APIs Specs Applications Change Chart API
  slug: open-devtron-change-chart-api
- collection_type: open
  name: Devtron APIs Specs Applications Clone Workflow API
  slug: open-devtron-clone-workflow-api
- collection_type: open
  name: Devtron APIs Specs Applications Cluster Environment API
  slug: open-devtron-cluster-environment-api
- collection_type: open
  name: Devtron APIs Specs Applications Cluster Management API
  slug: open-devtron-cluster-management-api
- collection_type: open
  name: Devtron APIs Specs Applications Deployment History API
  slug: open-devtron-deployment-history-api
- collection_type: open
  name: Devtron APIs Specs Applications Devtron Server version API
  slug: open-devtron-devtron-server-version-api
- collection_type: open
  name: Devtron APIs Specs Applications Environment Management API
  slug: open-devtron-environment-management-api
- collection_type: open
  name: Devtron APIs Specs Applications GitOps Validation API
  slug: open-devtron-gitops-validation-api
- collection_type: open
  name: Devtron APIs Specs Applications Helm Charts API
  slug: open-devtron-helm-charts-api
- collection_type: open
  name: Devtron APIs Specs Applications Jobs API
  slug: open-devtron-jobs-api
- collection_type: open
  name: Devtron APIs Specs Applications K8s API
  slug: open-devtron-k8s-api
- collection_type: open
  name: Devtron APIs Specs Applications K8s Resource API
  slug: open-devtron-k8s-resource-api
- collection_type: open
  name: Devtron APIs Specs Applications Labels API
  slug: open-devtron-labels-api
- collection_type: open
  name: Devtron APIs Specs Applications List Applications API
  slug: open-devtron-list-applications-api
- collection_type: open
  name: Devtron APIs Specs Applications Metadata API
  slug: open-devtron-metadata-api
- collection_type: open
  name: Devtron APIs Specs Applications Notifications API
  slug: open-devtron-notifications-api
- collection_type: open
  name: Devtron APIs Specs Applications Policy Management API
  slug: open-devtron-policy-management-api
- collection_type: open
  name: Devtron APIs Specs Applications RBAC API
  slug: open-devtron-rbac-api
- collection_type: open
  name: Devtron APIs Specs Applications Resource Recommendation API
  slug: open-devtron-resource-recommendation-api
- collection_type: open
  name: Devtron APIs Specs Applications Role Group Management API
  slug: open-devtron-role-group-management-api
- collection_type: open
  name: Devtron APIs Specs Applications SSO Configuration API
  slug: open-devtron-sso-configuration-api
- collection_type: open
  name: Devtron APIs Specs Applications User Management API
  slug: open-devtron-user-management-api
- collection_type: open
  name: Devtron APIs Specs Applications Workflow Management API
  slug: open-devtron-workflow-management-api
common:
- group: commercial
  href: https://artifacts.apis.io/devtron/plans/devtron-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/devtron-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://devtron.ai/blog/rss/
- group: other
  href: https://artifacts.apis.io/devtron/capabilities/devtron-capability-edges.yml
  title: Devtron Business Capability Map
  type: CapabilityMap
  url: capabilities/devtron-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/devtron/overlays/devtron-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/devtron-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://devtron.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.devtron.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.devtron.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.devtron.ai/specs/swagger/openapi.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.devtron.ai/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://devtron.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/devtron-labs
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/jsRG5qx2gp
- group: commercial
  title: ''
  type: Pricing
  url: https://devtron.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://devtron.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://devtron.ai/privacy-policy
- group: operate
  href: https://artifacts.apis.io/devtron/changelog/devtron-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/devtron-changelog.yml
- group: design
  href: https://artifacts.apis.io/devtron/lifecycle/devtron-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/devtron-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/devtron/authentication/devtron-authentication.yml
  title: ''
  type: Authentication
  url: authentication/devtron-authentication.yml
- group: build
  href: https://artifacts.apis.io/devtron/packages/devtron-packages.yml
  title: ''
  type: Packages
  url: packages/devtron-packages.yml
- group: agent
  href: https://artifacts.apis.io/devtron/llms/devtron-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/devtron-llms.txt
- group: auth
  href: https://artifacts.apis.io/devtron/security/devtron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devtron-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/devtron/agentic-access/devtron-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/devtron-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/devtron/mcp/devtron-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/devtron-mcp.yml
- group: agent
  href: https://artifacts.apis.io/devtron/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/devtron/asyncapi/devtron-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/devtron-notifications-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/devtron/terms/devtron-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/devtron-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/devtron/privacy/devtron-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/devtron-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/devtron/eligibility/devtron-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/devtron-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/devtron/ai-preferences/devtron-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/devtron-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/devtron/data-license/devtron-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/devtron-data-license.yml
created: '2026-07-17'
description: Devtron is an open-source, AI-native Kubernetes management and software delivery platform that unifies application, infrastructure, and cost management for engineering, DevOps, and SRE teams. It provides Kubernetes-native CI/CD, GitOps (ArgoCD/FluxCD), multi-cluster operations, security and compliance governance, observability, and FinOps in a single interface, with 100+ tool integrations and an agentic SRE assistant. Devtron exposes a programmable orchestrator REST API (OpenAPI 3.0, 110 operations) covering application, job, Helm chart, deployment, bulk-action, RBAC, SSO, cluster/environment and notification management, authenticated with RBAC-scoped API tokens. Backed by Insight Partners. Enriched by the API Evangelist pipeline from Devtron's public developer surface.
finops:
- has_sources: true
  method: derived
  name: Devtron Finops
  primary_unit: subscription
  service_category: ''
  slug: devtron-finops
  template: false
image: https://avatars.githubusercontent.com/u/60952665?v=4
layout: provider
modified: '2026-10-06'
name: Devtron
nav: Providers
network: true
overview: 'Devtron publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Applications API, Authentication API, Bulk Other API, and 25 more. Tagged areas include Company, DevOps, Kubernetes, CI/CD, and GitOps.


  The Devtron catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Devtron''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, changelog, and 23 more developer resources.'
plans:
- name: Devtron Plans Pricing
  plan_count: 8
  slug: devtron-plans-pricing
- name: Devtron Price Estimates
  plan_count: 0
  slug: devtron-price-estimates
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Devtron API Rules
  rule_count: 52
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 17
  slug: devtron-rules
score:
  band: developing
  composite: 49.4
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
    base: 49.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.38
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 46.7
    developer_ergonomics: 51.7
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 49.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 28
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
screenshot: https://apis.io/screenshots/devtron/devtron-2026-07-25T211825.png
security:
- kind: authentication
  name: Devtron Authentication
  slug: devtron-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Devtron Domain Security
  slug: devtron-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Bulk deploy and hibernate Devtron apps
  slug: devtron-bulk-deploy-and-hibernate
  url: https://artifacts.apis.io/devtron/skills/devtron-bulk-deploy-and-hibernate.md
- name: Create and inspect a Devtron application
  slug: devtron-create-and-inspect-application
  url: https://artifacts.apis.io/devtron/skills/devtron-create-and-inspect-application.md
- name: Create and list Devtron jobs
  slug: devtron-manage-jobs
  url: https://artifacts.apis.io/devtron/skills/devtron-manage-jobs.md
slug: devtron
tags:
- Company
- DevOps
- Kubernetes
- CI/CD
- GitOps
- Platform Engineering
- Software Delivery
- FinOps
- Observability
- Developer Tools
website: https://devtron.ai/
---
