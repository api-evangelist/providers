---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 92
  human_in_the_loop: 2
  name: Talend Agentic Access
  operation_count: 168
  slug: talend-agentic-access
  summary_line: 168 operations · 92 acting · 2 human-in-the-loop
api_count: 16
apis:
- description: Manages user, group, and role identity information for Talend Cloud accounts. Supports SCIM v2 for automated provisioning from enterprise identity providers.
  name: Talend Cloud Identities Management API
  slug: talend-identities-api
- description: Load account audit logs for monitoring activities on Talend Cloud applications, ensuring data security and regulatory compliance.
  name: Talend Cloud Audit Logs API
  slug: talend-audit-logs-api
- description: Administers connections used by datasets and crawlers to retrieve data at scale.
  name: Talend Cloud Connections API
  slug: talend-cloud-connections-api
- description: Retrieve logs about task runs for debugging and monitoring data integration pipeline executions.
  name: Talend Cloud Execution Logs API
  slug: talend-execution-logs-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Artifacts API from Talend — 1 operation(s) for artifacts.
  name: Talend Artifacts API
  phrasing_intents:
  - id: listArtifacts
    intent: List deployment artifacts
    question: Which deployment artifacts are available to promote?
  phrasing_ops: 1
  slug: talend-artifacts-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Connections API from Talend — 1 operation(s) for connections.
  name: Talend Connections API
  phrasing_intents:
  - id: listConnections
    intent: List data source connections
    question: Which data source connections are configured in my Talend Cloud account?
  - id: createConnection
    intent: Create a data source connection
    question: How do I add a new database connection to a workspace?
  phrasing_ops: 2
  slug: talend-connections-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Environments API from Talend — 1 operation(s) for environments.
  name: Talend Environments API
  phrasing_intents:
  - id: listEnvironments
    intent: List orchestration environments
    question: Which environments exist in my Talend Cloud account?
  - id: createEnvironment
    intent: Create an orchestration environment
    question: How do I create a new environment for my orchestration?
  phrasing_ops: 2
  slug: talend-environments-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Plan Executions API from Talend — 4 operation(s) for plan executions.
  name: Talend Plan Executions API
  phrasing_intents:
  - id: executePlan
    intent: Run a data integration plan
    question: How do I trigger a Talend Cloud data integration plan?
  - id: getPlanExecutionStatus
    intent: Get a plan execution's status
    question: Has my data integration plan run finished?
  - id: getPlanExecutionSteps
    intent: List steps in a plan execution
    question: Which steps ran in a data integration plan run?
  - id: listPlanExecutions
    intent: List plan executions
    question: What plan runs have happened on my data integration plans?
  phrasing_ops: 4
  slug: talend-plan-executions-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Plans API from Talend — 2 operation(s) for plans.
  name: Talend Plans API
  phrasing_intents:
  - id: listPlans
    intent: List execution plans
    question: What execution plans exist in my account?
  - id: createPlan
    intent: Create an execution plan
    question: How do I create a new execution plan from tasks?
  - id: getPlan
    intent: Get an execution plan
    question: What steps and settings does a specific plan have?
  - id: updatePlan
    intent: Update an execution plan
    question: How do I rename an existing plan or change its steps?
  - id: deletePlan
    intent: Delete an execution plan
    question: How do I remove a plan I no longer need?
  phrasing_ops: 5
  slug: talend-plans-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Promotion Executions API from Talend — 1 operation(s) for promotion executions.
  name: Talend Promotion Executions API
  phrasing_intents:
  - id: executePromotion
    intent: Promote a job from source to target
    question: How do I promote a Talend job from source to target environment?
  phrasing_ops: 1
  slug: talend-promotion-executions-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Promotions API from Talend — 1 operation(s) for promotions.
  name: Talend Promotions API
  phrasing_intents:
  - id: listPromotions
    intent: List environment promotions
    question: Which promotions have been run across my environments?
  - id: createPromotion
    intent: Promote an executable to another environment
    question: How do I promote a job or flow from one environment to another?
  phrasing_ops: 2
  slug: talend-promotions-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Remote Engine Clusters API from Talend — 1 operation(s) for remote engine clusters.
  name: Talend Remote Engine Clusters API
  phrasing_intents:
  - id: listRemoteEngineClusters
    intent: List remote engine clusters
    question: Which remote engine clusters are available in my account?
  - id: createRemoteEngineCluster
    intent: Create a remote engine cluster
    question: How do I create a remote engine cluster for load balancing?
  phrasing_ops: 2
  slug: talend-remote-engine-clusters-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Remote Engines API from Talend — 2 operation(s) for remote engines.
  name: Talend Remote Engines API
  phrasing_intents:
  - id: listRemoteEngines
    intent: List remote engines
    question: Which remote engines are registered in my account?
  - id: createRemoteEngine
    intent: Register a remote engine
    question: How do I register a new remote engine to run jobs?
  - id: getRemoteEngine
    intent: Get a remote engine
    question: What are the details of one remote engine?
  - id: deleteRemoteEngine
    intent: Remove a remote engine
    question: How do I unregister a remote engine?
  phrasing_ops: 4
  slug: talend-remote-engines-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Run Profiles API from Talend — 2 operation(s) for run profiles.
  name: Talend Run Profiles API
  phrasing_intents:
  - id: createRunProfile
    intent: Create a run profile for a remote engine
    question: How do I define execution parameters for a remote engine?
  - id: searchRunProfiles
    intent: Search run profiles
    question: Which run profiles are defined for a given engine?
  phrasing_ops: 2
  slug: talend-run-profiles-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Schedules API from Talend — 1 operation(s) for schedules.
  name: Talend Schedules API
  phrasing_intents:
  - id: listSchedules
    intent: List execution schedules
    question: Which execution schedules are set up in my Talend Cloud account?
  - id: createSchedule
    intent: Create an execution schedule
    question: How do I schedule an orchestration to run at a set time?
  phrasing_ops: 2
  slug: talend-schedules-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Task Executions API from Talend — 3 operation(s) for task executions.
  name: Talend Task Executions API
  phrasing_intents:
  - id: executeTask
    intent: Run a data integration task
    question: How do I trigger a Talend data integration task?
  - id: getTaskExecutionStatus
    intent: Check a task execution's status
    question: Has my task finished running?
  - id: terminateTaskExecution
    intent: Stop a running task execution
    question: How do I stop a task that is still running?
  - id: listTaskExecutions
    intent: List task execution history
    question: What task executions have run on a given task?
  - id: searchTaskExecutions
    intent: Search task executions with filters
    question: Can I find task executions that ran between two dates?
  phrasing_ops: 5
  slug: talend-task-executions-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Tasks API from Talend — 3 operation(s) for tasks.
  name: Talend Tasks API
  phrasing_intents:
  - id: listTasks
    intent: List data integration tasks
    question: Which data integration tasks exist in my account?
  - id: createTask
    intent: Create a data integration task
    question: How do I create a new data integration task?
  - id: getTask
    intent: Get a data integration task
    question: What are the details of one data integration task?
  - id: updateTask
    intent: Update a data integration task
    question: How do I rename an existing data integration task?
  - id: deleteTask
    intent: Delete a data integration task
    question: How do I remove a data integration task?
  - id: searchTasks
    intent: Search data integration tasks
    question: Can I find a data integration task by name?
  phrasing_ops: 6
  slug: talend-tasks-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Workspaces API from Talend — 2 operation(s) for workspaces.
  name: Talend Workspaces API
  phrasing_intents:
  - id: listWorkspaces
    intent: List orchestration workspaces
    question: Which workspaces exist in my Talend Cloud account?
  - id: createWorkspace
    intent: Create an orchestration workspace
    question: How do I create a new workspace for my data pipelines?
  - id: getWorkspace
    intent: Get an orchestration workspace
    question: What are the details of one workspace?
  - id: updateWorkspace
    intent: Update an orchestration workspace
    question: Can I rename an existing workspace?
  - id: deleteWorkspace
    intent: Delete an orchestration workspace
    question: How do I remove a workspace I no longer use?
  phrasing_ops: 5
  slug: talend-workspaces-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Account API from Talend — 4 operation(s) for account.
  name: Talend Account API
  phrasing_intents:
  - id: getAccountServiceAccountsById
    intent: Get a service account
    question: What permissions and name does a particular service account have?
  - id: putAccountServiceAccountsById
    intent: Update a service account
    question: Can I rename a service account or change its permissions?
  - id: deleteAccountServiceAccountsById
    intent: Delete a service account
    question: How do I delete a service account?
  - id: getAccountServiceAccounts
    intent: List service accounts
    question: Which service accounts exist in my tenant?
  - id: postAccountServiceAccounts
    intent: Create a service account
    question: How do I create a service account for automated access?
  - id: getAccountServiceAccountsPermissions
    intent: List service account permissions
    question: Which permissions can be assigned to a service account?
  - id: getAccountServiceAccountsCount
    intent: Count service accounts
    question: How many service accounts are in my tenant?
  phrasing_ops: 7
  slug: talend-account-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: 'The account :: subscription API from Talend — 1 operation(s) for account :: subscription.'
  name: 'Talend account :: subscription API'
  phrasing_intents:
  - id: getAccountSubscription
    intent: Get my license and token usage
    question: How many tokens did I buy and how are they allocated?
  phrasing_ops: 1
  slug: talend-account-subscription-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The attributes API from Talend — 2 operation(s) for attributes.
  name: Talend Attributes API
  phrasing_intents:
  - id: list
    intent: List custom attribute definitions
    question: What custom attributes have I defined for tagging datasets?
  - id: create
    intent: Create a custom attribute definition
    question: How do I tag datasets with a free-text attribute?
  - id: get
    intent: Get a custom attribute definition
    question: What values and defaults does a custom attribute have?
  - id: delete
    intent: Delete a custom attribute definition
    question: How do I remove a custom attribute I no longer use?
  - id: update
    intent: Update a custom attribute definition
    question: Can I change the values allowed on an existing enum attribute?
  phrasing_ops: 5
  slug: talend-attributes-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The ConnectionScan API from Talend — 1 operation(s) for connectionscan.
  name: Talend Connection Scan API
  phrasing_intents:
  - id: getApiV1ScanConnectionid
    intent: Get the tables and views found in a JDBC connection
    question: What tables and views does a JDBC connection hold after a scan?
  - id: postApiV1ScanConnectionid
    intent: Scan a JDBC connection for tables and views
    question: How do I discover all the tables and views in a JDBC connection?
  phrasing_ops: 2
  slug: talend-connectionscan-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Crawler API from Talend — 6 operation(s) for crawler.
  name: Talend Crawler API
  phrasing_intents:
  - id: getApiV1Crawlers
    intent: List crawlers on a connection
    question: Which crawlers are configured on a JDBC connection?
  - id: postApiV1Crawlers
    intent: Create a crawler on a JDBC connection
    question: How do I create a crawler that discovers tables and views in a JDBC connection?
  - id: getApiV1CrawlersCrawlerid
    intent: Get a crawler by ID
    question: What tables and views does a specific crawler select?
  - id: putApiV1CrawlersCrawlerid
    intent: Replace a crawler's selected tables and views
    question: Can I overwrite the tables and views a crawler picks up?
  - id: deleteApiV1CrawlersCrawlerid
    intent: Delete a JDBC crawler
    question: How do I remove a crawler from a JDBC connection so I can create a new one?
  - id: patchApiV1CrawlersCrawlerid
    intent: Rename or redescribe a crawler
    question: Can I rename a crawler without touching its table selection?
  - id: postApiV1CrawlersCrawleridRun
    intent: Run a crawler
    question: How do I start a crawler so it turns tables into datasets?
  - id: postApiV1CrawlersCrawleridEnd
    intent: Stop a running crawler
    question: Can I stop a crawler that is taking too long?
  phrasing_ops: 10
  slug: talend-crawler-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The dataset API from Talend — 5 operation(s) for dataset.
  name: Talend Dataset API
  phrasing_intents:
  - id: listDatasets
    intent: List datasets
    question: Which datasets have I created in Talend Cloud?
  - id: get
    intent: Get a dataset
    question: How do I see the details of one dataset?
  - id: delete
    intent: Delete a dataset
    question: How do I delete a dataset I no longer use?
  - id: updateCertification
    intent: Certify a dataset
    question: How do I certify a dataset as trusted?
  - id: listValuesByDataset
    intent: List a dataset's custom attribute values
    question: Which custom attribute values are set on a dataset?
  - id: createOrUpdate
    intent: Set or update a dataset attribute value
    question: How do I set a custom attribute value on a dataset?
  - id: deleteDatasetsByDatasetIdAttributesById
    intent: Remove a dataset attribute value
    question: How do I clear a custom attribute value from a dataset?
  phrasing_ops: 7
  slug: talend-dataset-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Datasets API from Talend — 2 operation(s) for datasets.
  name: Talend Datasets API
  phrasing_intents:
  - id: getDatasetsByDatasetIdColumns
    intent: List a dataset's field metadata
    question: What data types and descriptions are set on each field of a dataset?
  - id: postDatasetsByDatasetIdColumns
    intent: Set metadata for many fields of a dataset
    question: How do I update the descriptions of several fields in a dataset at once?
  - id: putDatasetsByDatasetIdColumnsByPath
    intent: Set a dataset field's description
    question: How do I add a description to one column of a dataset?
  phrasing_ops: 3
  slug: talend-datasets-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The dynamic-engine-controller API from Talend — 5 operation(s) for dynamic-engine-controller.
  name: Talend Dynamic Engine Controller API
  phrasing_intents:
  - id: findById
    intent: Get a Dynamic Engine instance
    question: How do I look up one Dynamic Engine by its ID?
  - id: update
    intent: Rename a Dynamic Engine instance
    question: Can I rename an existing Dynamic Engine?
  - id: deleteById
    intent: Delete a Dynamic Engine instance
    question: How do I delete a Dynamic Engine I no longer use?
  - id: findAll
    intent: List all Dynamic Engines
    question: Which Dynamic Engines do I have access to?
  - id: create
    intent: Create a Dynamic Engine instance
    question: How do I create a new Dynamic Engine for my cluster?
  - id: generateInstallManifest
    intent: Generate an install manifest for a Dynamic Engine
    question: Can I get the infrastructure manifest for a Dynamic Engine?
  - id: generateHelm
    intent: Generate Helm values for a Dynamic Engine
    question: Can I get the Helm values for a Dynamic Engine's infrastructure?
  - id: status
    intent: Check a Dynamic Engine's infrastructure status
    question: Are the services of my Dynamic Engine running?
  phrasing_ops: 8
  slug: talend-dynamic-engine-controller-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The dynamic-engine-version-controller API from Talend — 1 operation(s) for dynamic-engine-version-controller.
  name: Talend Dynamic Engine Version Controller API
  phrasing_intents:
  - id: findAll
    intent: List supported Dynamic Engine versions
    question: Which Dynamic Engine versions can I use for processing?
  phrasing_ops: 1
  slug: talend-dynamic-engine-version-controller-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Eligibles API from Talend — 1 operation(s) for eligibles.
  name: Talend Eligibles API
  phrasing_intents:
  - id: getApiV1SharingsEligiblesEntitytype
    intent: List users and groups eligible to share an entity type
    question: Which users and groups can I share a given entity type with?
  phrasing_ops: 1
  slug: talend-eligibles-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The environment-controller API from Talend — 2 operation(s) for environment-controller.
  name: Talend Environment Controller API
  phrasing_intents:
  - id: getStatus
    intent: Get a dynamic engine environment's status
    question: Is the processing services environment on my dynamic engine up?
  - id: delete
    intent: Remove an environment from a dynamic engine
    question: How do I detach an environment from a dynamic engine?
  phrasing_ops: 2
  slug: talend-environment-controller-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The IP Allowlist Management API from Talend — 3 operation(s) for ip allowlist management.
  name: Talend IP Allowlist Management API
  phrasing_intents:
  - id: retrieveIpAllowlistCfg
    intent: Get the IP allowlist configuration
    question: Is IP allowlisting enabled on my Talend Cloud account?
  - id: updateIpAllowlistConfig
    intent: Replace the IP allowlist configuration
    question: How do I replace the whole IP allowlist with a new list of IPs?
  - id: createANewIpAllowlistCfg
    intent: Create an IP allowlist configuration
    question: How do I turn on IP allowlisting for my account?
  - id: deleteIpAllowlistCfg
    intent: Delete the IP allowlist configuration
    question: How do I remove the IP allowlist entirely?
  - id: enableDisableIpAllowlistConfig
    intent: Enable or disable IP allowlisting
    question: How do I turn IP allowlisting on or off without changing the IPs?
  - id: retrieveIpEntries
    intent: List all IPs on the allowlist
    question: Which IP addresses are currently on my allowlist?
  - id: updateIpEntriesSet
    intent: Replace the IP allowlist entries
    question: How do I replace the entire set of IPs on the allowlist?
  - id: createANewIpEntries
    intent: Add new IPs to the allowlist
    question: How do I add a new IP address to the allowlist?
  phrasing_ops: 11
  slug: talend-ip-allowlist-management-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Levels API from Talend — 1 operation(s) for levels.
  name: Talend Levels API
  phrasing_intents:
  - id: getApiV1SharingsLevelsEntitytype
    intent: List access levels for an entity type
    question: What access levels are available for a given entity type?
  phrasing_ops: 1
  slug: talend-levels-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Monitoring API from Talend — 4 operation(s) for monitoring.
  name: Talend Monitoring API
  phrasing_intents:
  - id: postMonitoringObservabilityExecutionsSearch
    intent: Search historical execution records
    question: How do I find ETL or ESB plan executions that failed in a given environment?
  - id: postMonitoringObservabilityExecutionsDownload
    intent: Download historical execution records
    question: How do I download the full history of ETL or ESB executions for reporting?
  - id: getMonitoringObservabilityExecutionsByExecutionIdComponent
    intent: Get component metrics for a task run
    question: How do I see the component-level metrics for one task run?
  - id: postMonitoringObservabilityMetricsComponent
    intent: Query raw component metrics
    question: How do I get raw component metrics for a job between two timestamps?
  phrasing_ops: 4
  slug: talend-monitoring-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Orchestration API from Talend — 4 operation(s) for orchestration.
  name: Talend Orchestration API
  phrasing_intents:
  - id: postOrchestrationDynamicEngineEnvironments
    intent: Create a Dynamic Engine Environment
    question: How do I create an environment that runs on a Dynamic Engine?
  - id: getOrchestrationDynamicEngineEnvironmentsByEnvironmentId
    intent: Get a Dynamic Engine Environment
    question: Which Dynamic Engine is a given environment assigned to?
  - id: putOrchestrationDynamicEngineEnvironmentsByEnvironmentId
    intent: Update a Dynamic Engine Environment
    question: Can I change the log or metrics strategy of an existing Dynamic Engine Environment?
  - id: deleteOrchestrationDynamicEngineEnvironmentsByEnvironmentId
    intent: Remove a Dynamic Engine Environment
    question: Can I delete a Dynamic Engine Environment that is still connected?
  - id: postOrchestrationDynamicEngineEnvironmentsByEnvironmentIdConnection
    intent: Assign an environment to a Dynamic Engine
    question: How do I connect an environment to a Dynamic Engine cluster?
  - id: deleteOrchestrationDynamicEngineEnvironmentsByEnvironmentIdConnection
    intent: Unassign an environment from a Dynamic Engine
    question: Can I disconnect an environment from its Dynamic Engine?
  - id: postOrchestrationDynamicEngineEnvironmentsSearch
    intent: Search Dynamic Engine Environments
    question: Which Dynamic Engine Environments are connected to a particular Dynamic Engine?
  phrasing_ops: 7
  slug: talend-orchestration-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The SCIM 2.0 Group Management API from Talend — 3 operation(s) for scim 2.0 group management.
  name: Talend SCIM 2.0 Group Management API
  phrasing_intents:
  - id: getAll_2
    intent: List all groups
    question: Which user groups exist in my directory?
  - id: create_2
    intent: Create a group
    question: How do I create a new group for a set of users?
  - id: get_2
    intent: Get a group
    question: What members are in a particular group?
  - id: update_2
    intent: Replace a group's members
    question: How do I overwrite a group's members entirely?
  - id: delete_2
    intent: Delete a group
    question: How do I remove a group from the directory?
  - id: patch_2
    intent: Add or remove members from a group
    question: How do I add a single user to a group without replacing the others?
  - id: search_2
    intent: Search groups
    question: Which groups match a filter like displayName eq "Marketing"?
  phrasing_ops: 7
  slug: talend-scim-2-0-group-management-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  conformant_ops: 0
  description: The SCIM 2.0 Resource Type API from Talend — 2 operation(s) for scim 2.0 resource type.
  name: Talend SCIM 2.0 Resource Type API
  phrasing_intents:
  - id: search_4
    intent: List SCIM resource types
    question: Which SCIM resource types does Talend support?
  - id: get_5
    intent: Get a SCIM resource type
    question: What does a specific SCIM resource type define?
  phrasing_ops: 2
  slug: talend-scim-2-0-resource-type-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The SCIM 2.0 Role Management API from Talend — 3 operation(s) for scim 2.0 role management.
  name: Talend SCIM 2.0 Role Management API
  phrasing_intents:
  - id: getAll_1
    intent: List roles
    question: What roles are defined in my SCIM directory?
  - id: create_1
    intent: Create a role
    question: How do I add a new role to the directory?
  - id: get_1
    intent: Get a role
    question: What entitlements does a particular role have?
  - id: update_1
    intent: Replace a role
    question: How do I overwrite a role's entitlements entirely?
  - id: delete_1
    intent: Delete a role
    question: How do I remove a role from the directory?
  - id: patch_1
    intent: Partially update a role
    question: Can I add one entitlement to a role without resending the rest?
  - id: search_1
    intent: Search roles
    question: Which roles match a given filter?
  phrasing_ops: 7
  slug: talend-scim-2-0-role-management-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  conformant_ops: 0
  description: The SCIM 2.0 Schema API from Talend — 2 operation(s) for scim 2.0 schema.
  name: Talend SCIM 2.0 Schema API
  phrasing_intents:
  - id: search_3
    intent: List Talend SCIM schemas
    question: Which Talend SCIM schemas define how users and groups are formatted?
  - id: get_4
    intent: Get a Talend SCIM schema
    question: How do I read the Talend SCIM schema for a specific resource?
  phrasing_ops: 2
  slug: talend-scim-2-0-schema-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  conformant_ops: 0
  description: The SCIM 2.0 Service Provider Config API from Talend — 1 operation(s) for scim 2.0 service provider config.
  name: Talend SCIM 2.0 Service Provider Config API
  phrasing_intents:
  - id: get_3
    intent: Get Talend SCIM service provider config
    question: Which SCIM operations does Talend support?
  phrasing_ops: 1
  slug: talend-scim-2-0-service-provider-config-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The SCIM 2.0 User Management API from Talend — 3 operation(s) for scim 2.0 user management.
  name: Talend SCIM 2.0 User Management API
  phrasing_intents:
  - id: getAll
    intent: List users
    question: How do I list all users in my Talend SCIM directory?
  - id: create
    intent: Create a user
    question: How do I provision a new user in Talend through SCIM?
  - id: get
    intent: Get a user
    question: How do I look up one user by ID?
  - id: update
    intent: Replace a user's profile
    question: How do I overwrite a user's profile with a full set of attributes?
  - id: delete
    intent: Delete a user
    question: How do I remove a user from the directory?
  - id: patch
    intent: Patch a user's attributes
    question: How do I change just a user's email address without resending the whole profile?
  - id: search
    intent: Search users with a POST body
    question: How do I search users with a POST body filter?
  phrasing_ops: 7
  slug: talend-scim-2-0-user-management-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Security API from Talend — 3 operation(s) for security.
  name: Talend Security API
  phrasing_intents:
  - id: postSecurityOauthToken
    intent: Get an OAuth2 access token
    question: How do I get a JWT access token for the Talend Cloud API?
  - id: getSecurityRoleMappings
    intent: List role mappings
    question: Which role mappings are configured for my tenant?
  - id: postSecurityRoleMappings
    intent: Create or replace all role mappings
    question: How do I upload a complete set of role mappings for my tenant?
  - id: deleteSecurityRoleMappings
    intent: Delete all role mappings
    question: How do I disable role mapping for my tenant?
  - id: getSecurityRoleMappingsByCustomerRoleName
    intent: Get one role mapping
    question: What customer role name maps to which Talend role?
  - id: deleteSecurityRoleMappingsByCustomerRoleName
    intent: Delete one role mapping
    question: How do I remove a single customer role mapping?
  phrasing_ops: 6
  slug: talend-security-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: 'The service accounts :: workspaces :: permissions API from Talend — 3 operation(s) for service accounts :: workspaces :: permissions.'
  name: 'Talend service accounts :: workspaces :: permissions API'
  phrasing_intents:
  - id: getWorkspacePermissionSA
    intent: Get a service account's workspace permission
    question: What permissions does a service account have on a workspace?
  - id: updateWorkspacePermissionsSA
    intent: Update a service account's workspace permission
    question: How do I change a service account's permission on a workspace?
  - id: createWorkspacePermissionsSA
    intent: Create a service account's workspace permission
    question: How do I grant a service account permission on a workspace?
  - id: deleteWorkspacePermissionsSA
    intent: Delete a service account's workspace permission
    question: How do I revoke a service account's permission on a workspace?
  - id: updatePermissionsSA
    intent: Update service account workspace permissions
    question: How do I change a service account's permissions on workspaces?
  - id: createPermissionsSA
    intent: Create workspace permissions for a service account
    question: How do I grant a service account access to specific workspaces?
  - id: deletePermissionsSA
    intent: Delete workspace permissions for several service accounts
    question: How do I remove a service account's permissions on specific workspaces?
  - id: getPermissionsSA
    intent: List a service account's workspace permissions
    question: Which workspaces does a service account have permissions on?
  phrasing_ops: 8
  slug: talend-service-accounts-workspaces-permissions-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The Sharings API from Talend — 3 operation(s) for sharings.
  name: Talend Sharings API
  phrasing_intents:
  - id: getApiV1SharingsEntitytype
    intent: List entities a user can access
    question: Which data objects can the current user access?
  - id: getApiV1SharingsEntitytypeEntityid
    intent: Get users and groups' access to an entity
    question: Who has access to a given data object and with what level?
  - id: getApiV1SharingsEntitytypeEntityidEntitlements
    intent: List permissions available on an entity
    question: What permissions can be granted on a data object?
  phrasing_ops: 3
  slug: talend-sharings-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: The SharingSet API from Talend — 2 operation(s) for sharingset.
  name: Talend Sharing Set API
  phrasing_intents:
  - id: getApiV1SharingsetEntitytypeEntityid
    intent: Get who has access to an entity
    question: Who has access to a given job or folder in Talend Cloud?
  - id: putApiV1SharingsetEntitytypeEntityid
    intent: Replace an entity's sharing set
    question: How do I fully replace the users and groups with access to an entity?
  - id: patchApiV1SharingsetEntitytypeEntityid
    intent: Change access on an entity
    question: How do I give one user editor access to a folder?
  - id: patchApiV1Sharingset
    intent: Bulk patch sharing sets
    question: Can I update many sharing sets in one request?
  phrasing_ops: 4
  slug: talend-sharingset-api
- baseURL: https://api.{region}.cloud.talend.com
  baseurl_source: declared
  description: 'The workspaces :: permissions API from Talend — 3 operation(s) for workspaces :: permissions.'
  name: 'Talend workspaces :: permissions API'
  phrasing_intents:
  - id: getWorkspacePermission
    intent: Read one user's workspace permission
    question: What permission does a specific user have on a workspace?
  - id: updateWorkspacePermissions
    intent: Update one user's workspace permission
    question: How do I change a user's permission on a workspace?
  - id: createWorkspacePermissions
    intent: Create a user's workspace permission
    question: How do I grant a user a permission on a workspace?
  - id: deleteWorkspacePermissions
    intent: Delete a user's workspace permission
    question: How do I revoke a user's permission on a workspace?
  - id: updatePermissions
    intent: Update many workspace permissions in one request
    question: Can I update several workspace permissions in a single request?
  - id: createPermissions
    intent: Create many workspace permissions in one request
    question: How do I grant permissions to many users on several workspaces at once?
  - id: deletePermissions
    intent: Delete workspace permissions in bulk
    question: How do I revoke permissions for a list of users on certain workspaces?
  - id: getPermissions
    intent: List workspace permissions
    question: Which users have what permissions on a given workspace?
  phrasing_ops: 8
  slug: talend-workspaces-permissions-api
artifact_total: 170
collections:
- collection_type: open
  name: Talend Cloud Orchestration Artifacts API
  slug: open-talend-artifacts-api
- collection_type: open
  name: Talend Cloud Orchestration Artifacts Connections API
  slug: open-talend-connections-api
- collection_type: open
  name: Talend Cloud Orchestration Artifacts Environments API
  slug: open-talend-environments-api
- collection_type: open
  name: Talend Cloud Orchestration API
  slug: open-talend-orchestration
- collection_type: open
  name: Talend Cloud Orchestration Artifacts Plan Executions API
  slug: open-talend-plan-executions-api
- collection_type: open
  name: Talend Cloud Orchestration Artifacts Plans API
  slug: open-talend-plans-api
- collection_type: open
  name: Talend Cloud Processing API
  slug: open-talend-processing
- collection_type: open
  name: Talend Cloud Orchestration Artifacts Promotion Executions API
  slug: open-talend-promotion-executions-api
- collection_type: open
  name: Talend Cloud Orchestration Artifacts Promotions API
  slug: open-talend-promotions-api
- collection_type: open
  name: Talend Cloud Orchestration Artifacts Remote Engine Clusters API
  slug: open-talend-remote-engine-clusters-api
- collection_type: open
  name: Talend Cloud Orchestration Artifacts Remote Engines API
  slug: open-talend-remote-engines-api
- collection_type: open
  name: Talend Cloud Orchestration Artifacts Run Profiles API
  slug: open-talend-run-profiles-api
- collection_type: open
  name: Talend Cloud Orchestration Artifacts Schedules API
  slug: open-talend-schedules-api
- collection_type: open
  name: Talend Cloud Orchestration Artifacts Task Executions API
  slug: open-talend-task-executions-api
- collection_type: open
  name: Talend Cloud Orchestration Artifacts Tasks API
  slug: open-talend-tasks-api
- collection_type: open
  name: Talend Cloud Orchestration Artifacts Workspaces API
  slug: open-talend-workspaces-api
common:
- group: build
  href: https://artifacts.apis.io/talend/integrations/talend-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/talend-integration-edges.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://www.qlik.com/us/roadmap
- group: other
  href: https://artifacts.apis.io/talend/capabilities/talend-capability-edges.yml
  title: Talend Business Capability Map
  type: CapabilityMap
  url: capabilities/talend-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/talend/finops/talend-finops.yml
  title: ''
  type: FinOps
  url: finops/talend-finops.yml
- group: operate
  href: https://artifacts.apis.io/talend/rate-limits/talend-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/talend-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/talend/plans/talend-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/talend-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/talend/rules/talend-rules.yml
  title: ''
  type: Spectral
  url: rules/talend-rules.yml
- group: design
  href: https://artifacts.apis.io/talend/rules/talend-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/talend-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/talend/rules/talend-api-rules.yml
  title: ''
  type: Spectral
  url: rules/talend-api-rules.yml
- group: design
  href: https://artifacts.apis.io/talend/json-ld/talend-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/talend-context.jsonld
- group: design
  href: https://artifacts.apis.io/talend/vocabulary/talend-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/talend-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/talend/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/talend/data-model/talend-data-model.yml
  title: ''
  type: DataModel
  url: data-model/talend-data-model.yml
- group: design
  href: https://artifacts.apis.io/talend/errors/talend-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/talend-problem-types.yml
- group: design
  href: https://artifacts.apis.io/talend/conformance/talend-conformance.yml
  title: ''
  type: Conformance
  url: conformance/talend-conformance.yml
- group: agent
  href: https://artifacts.apis.io/talend/llms/talend-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/talend-llms.txt
- group: agent
  href: https://artifacts.apis.io/talend/well-known/talend-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/talend-well-known.yml
- group: other
  href: https://artifacts.apis.io/talend/hosts/talend-hosts.yml
  title: ''
  type: Hosts
  url: hosts/talend-hosts.yml
- group: other
  href: https://artifacts.apis.io/talend/vendors/talend-vendors.yml
  title: ''
  type: Vendors
  url: vendors/talend-vendors.yml
- group: build
  href: https://artifacts.apis.io/talend/packages/talend-packages.yml
  title: ''
  type: SDKs
  url: packages/talend-packages.yml
- group: build
  href: https://artifacts.apis.io/talend/packages/talend-packages.yml
  title: ''
  type: Packages
  url: packages/talend-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.qlik.com/us/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qlik.com/us/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://help.qlik.com/
- group: auth
  title: ''
  type: Security
  url: https://www.talend.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.talend.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.talend.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.talend.com/about-us/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.qlik.com/us/company/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.qlik.com/us/blog
- group: other
  title: Qlik
  type: ParentCompany
  url: https://apis.io/providers/qlik/
- group: agent
  href: https://artifacts.apis.io/talend/agentic-access/talend-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/talend-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/talend/security/talend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talend-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/talend/authentication/talend-authentication.yml
  title: ''
  type: Authentication
  url: authentication/talend-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/talend
- group: start
  title: ''
  type: Portal
  url: https://talend.qlik.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://talend.qlik.dev/
- group: other
  title: ''
  type: APIs
  url: https://talend.qlik.dev/apis/
- group: start
  title: ''
  type: GettingStarted
  url: https://talend.qlik.dev/getting-started/
- group: company
  title: ''
  type: Website
  url: https://www.talend.com/
- group: other
  title: ''
  type: Qlik Data Fabric
  url: https://www.qlik.com/us/products/talend-data-fabric
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Talend
- group: operate
  title: ''
  type: Help
  url: https://help.qlik.com/en-US/cloud-services/Content/Sense_Helpsites/Home-talend-cloud.htm
- group: build
  title: ''
  type: Integrations
  url: https://www.talend.com/partners
- group: other
  href: https://artifacts.apis.io/talend/privacy/talend-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/talend-privacy-policy.yml
created: '2026-03-16'
description: Talend (now part of Qlik) provides data integration, quality, and API management capabilities through cloud-native APIs for ETL, data pipelines, and application integration. The Qlik Talend Cloud platform exposes REST APIs for orchestrating tasks and plans, executing data integration jobs, managing remote engines, configuring connections, monitoring execution history, and administering identities, workspaces, and environments.
examples:
- key_count: 2
  name: Talend Execute Task Example
  slug: talend-execute-task-example
finops:
- has_sources: true
  method: derived
  name: Talend Finops
  primary_unit: ''
  service_category: ''
  slug: talend-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/talend.png
json_schemas:
- name: Artifact
  property_count: 5
  slug: talend-artifact
- name: AttributeValuePutRequest
  property_count: 1
  slug: talend-attribute-value-put-request
- name: BulkSharingSetRequest
  property_count: 1
  slug: talend-bulk-sharing-set-request
- name: CertificationRequest
  property_count: 1
  slug: talend-certification-request
- name: ColumnDescription
  property_count: 2
  slug: talend-column-description
- name: ColumnDescriptionUpdateRequest
  property_count: 1
  slug: talend-column-description-update-request
- name: CommandSuccess
  property_count: 2
  slug: talend-command-success
- name: ComponentQueryRequest
  property_count: 8
  slug: talend-component-query-request
- name: ConnectionCreate
  property_count: 4
  slug: talend-connection-create
- name: ConnectionScan
  property_count: 3
  slug: talend-connection-scan
- name: Connection
  property_count: 5
  slug: talend-connection
- name: ConnectionCreate
  property_count: 4
  slug: talend-connectioncreate
- name: CreateCrawlerRequest
  property_count: 5
  slug: talend-create-crawler-request
- name: CreateCrawlerResponse
  property_count: 1
  slug: talend-create-crawler-response
- name: CreateDynamicEngineEnvironmentRequest
  property_count: 6
  slug: talend-create-dynamic-engine-environment-request
- name: CreateDynamicEngineRequest
  property_count: 2
  slug: talend-create-dynamic-engine-request
- name: CustomAttributeCreateRequest
  property_count: 6
  slug: talend-custom-attribute-create-request
- name: CustomAttributeCreateResponse
  property_count: 1
  slug: talend-custom-attribute-create-response
- name: CustomAttributeDefinition
  property_count: 10
  slug: talend-custom-attribute-definition
- name: CustomAttributeUpdateRequest
  property_count: 5
  slug: talend-custom-attribute-update-request
- name: CustomAttributeValueDatasetResponse
  property_count: 2
  slug: talend-custom-attribute-value-dataset-response
- name: DatasetResponse
  property_count: 23
  slug: talend-dataset-response
- name: DEEnvironmentPage
  property_count: 4
  slug: talend-deenvironment-page
- name: DEEnvironment
  property_count: 14
  slug: talend-deenvironment
- name: DownloadRequest
  property_count: 6
  slug: talend-download-request
- name: DynamicEngineDetailsResponse
  property_count: 9
  slug: talend-dynamic-engine-details-response
- name: DynamicEngineVersion
  property_count: 6
  slug: talend-dynamic-engine-version
- name: Eligibles
  property_count: 2
  slug: talend-eligibles
- name: EntitlementsResponse
  property_count: 2
  slug: talend-entitlements-response
- name: EnvironmentCreate
  property_count: 2
  slug: talend-environment-create
- name: Environment
  property_count: 5
  slug: talend-environment
- name: EnvironmentCreate
  property_count: 2
  slug: talend-environmentcreate
- name: ExecutionComponentMetrics
  property_count: 14
  slug: talend-execution-component-metrics
- name: ExecutionPage
  property_count: 4
  slug: talend-execution-page
- name: Task Execution
  property_count: 12
  slug: talend-execution
- name: GenerateDeploymentOptions
  property_count: 2
  slug: talend-generate-deployment-options
- name: GenericScimResource
  property_count: 5
  slug: talend-generic-scim-resource
- name: GroupResource
  property_count: 6
  slug: talend-group-resource
- name: IpAllowlist
  property_count: 3
  slug: talend-ip-allowlist
- name: IpAllowlistSettings
  property_count: 1
  slug: talend-ip-allowlist-settings
- name: IpEntry
  property_count: 2
  slug: talend-ip-entry
- name: LevelResponse
  property_count: 3
  slug: talend-level-response
- name: ListResponseGenericScimResource
  property_count: 8
  slug: talend-list-response-generic-scim-resource
- name: PaginatedResources_CrawledDataset
  property_count: 4
  slug: talend-paginated-resources-crawled-dataset
- name: PaginatedResources_CrawlerModel
  property_count: 4
  slug: talend-paginated-resources-crawler-model
- name: PatchCrawlerRequest
  property_count: 2
  slug: talend-patch-crawler-request
- name: PatchRequest
  property_count: 5
  slug: talend-patch-request
- name: PermissionDeleteResult
  property_count: 3
  slug: talend-permission-delete-result
- name: PermissionResult
  property_count: 3
  slug: talend-permission-result
- name: Permission
  property_count: 3
  slug: talend-permission
- name: PlanCreate
  property_count: 4
  slug: talend-plan-create
- name: PlanExecutionRequest
  property_count: 3
  slug: talend-plan-execution-request
- name: PlanExecution
  property_count: 6
  slug: talend-plan-execution
- name: Plan
  property_count: 7
  slug: talend-plan
- name: PlanCreate
  property_count: 4
  slug: talend-plancreate
- name: PlanExecution
  property_count: 6
  slug: talend-planexecution
- name: PlanExecutionRequest
  property_count: 3
  slug: talend-planexecutionrequest
- name: RawComponentMetricPage
  property_count: 4
  slug: talend-raw-component-metric-page
- name: RemoteEngineCreate
  property_count: 3
  slug: talend-remote-engine-create
- name: RemoteEngine
  property_count: 7
  slug: talend-remote-engine
- name: RemoteEngine
  property_count: 7
  slug: talend-remoteengine
- name: RemoteEngineCreate
  property_count: 3
  slug: talend-remoteenginecreate
- name: RoleMapping
  property_count: 2
  slug: talend-role-mapping
- name: RoleResource
  property_count: 6
  slug: talend-role-resource
- name: RunProfileCreate
  property_count: 4
  slug: talend-run-profile-create
- name: RunProfileCreate
  property_count: 4
  slug: talend-runprofilecreate
- name: ScheduleCreate
  property_count: 3
  slug: talend-schedule-create
- name: Schedule
  property_count: 5
  slug: talend-schedule
- name: ScheduleCreate
  property_count: 3
  slug: talend-schedulecreate
- name: ScimResource
  property_count: 4
  slug: talend-scim-resource
- name: SearchDynamicEngineEnvironmentsRequest
  property_count: 7
  slug: talend-search-dynamic-engine-environments-request
- name: SearchRequest
  property_count: 6
  slug: talend-search-request
- name: ServiceAccountCount
  property_count: 2
  slug: talend-service-account-count
- name: ServiceAccount
  property_count: 8
  slug: talend-service-account
- name: SharingResponse
  property_count: 9
  slug: talend-sharing-response
- name: SharingSetKey
  property_count: 2
  slug: talend-sharing-set-key
- name: StatusResponse
  property_count: 6
  slug: talend-status-response
- name: Subscription
  property_count: 8
  slug: talend-subscription
- name: TaskCreate
  property_count: 4
  slug: talend-task-create
- name: TaskExecutionRequest
  property_count: 3
  slug: talend-task-execution-request
- name: TaskExecution
  property_count: 8
  slug: talend-task-execution
- name: Talend Task
  property_count: 12
  slug: talend-task
- name: TaskCreate
  property_count: 4
  slug: talend-taskcreate
- name: TaskExecution
  property_count: 8
  slug: talend-taskexecution
- name: TaskExecutionRequest
  property_count: 3
  slug: talend-taskexecutionrequest
- name: TokenRequest
  property_count: 2
  slug: talend-token-request
- name: TokenResponse
  property_count: 3
  slug: talend-token-response
- name: UpdateCrawlerRequest
  property_count: 3
  slug: talend-update-crawler-request
- name: UpdateDynamicEngineEnvironmentRequest
  property_count: 4
  slug: talend-update-dynamic-engine-environment-request
- name: UpdateDynamicEngineRequest
  property_count: 2
  slug: talend-update-dynamic-engine-request
- name: UserResource
  property_count: 25
  slug: talend-user-resource
- name: WorkspaceCreate
  property_count: 2
  slug: talend-workspace-create
- name: Workspace
  property_count: 6
  slug: talend-workspace
- name: WorkspaceCreate
  property_count: 2
  slug: talend-workspacecreate
json_structures:
- name: Talend Structure
  property_count: 0
  slug: talend-structure
- name: Talend Task Structure
  property_count: 0
  slug: talend-task-structure
jsonld:
- class_count: 10
  name: Talend Context
  property_count: 24
  slug: talend-context
layout: provider
modified: '2026-05-19'
name: Talend
nav: Providers
network: true
overview: 'Talend publishes 16 API contracts, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including Artifacts API, Connections API, Environments API, and 41 more. Tagged areas include API Management, Data Integration, Data Quality, ETL, and Orchestration.


  The Talend catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Talend''s developer surface includes support, pricing, engineering blog, authentication, developer portal, documentation, getting-started guide, and 38 more developer resources.'
plans:
- name: Talend Plans Pricing
  plan_count: 4
  slug: talend-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Talend Rate Limits
  slug: talend-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Talend — api rules
  rule_count: 9
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 5
  slug: talend-api-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Talend — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: talend-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Talend API Rules
  rule_count: 64
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 18
  slug: talend-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 51.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.51
  coverage:
    artifact_dirs: 42
    catalog_earned: 79.8
    catalog_earned_first_party: 12.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 72.6
    developer_ergonomics: 57.6
    discoverability: 82.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 40
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/talend/talend-2026-06-20T194901.png
security:
- kind: authentication
  name: Talend Authentication
  slug: talend-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Talend Domain Security
  slug: talend-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: talend-execute-and-monitor-task
  slug: talend-execute-and-monitor-task
  url: https://artifacts.apis.io/talend/skills/talend-execute-and-monitor-task.md
- name: talend-list-and-get-task
  slug: talend-list-and-get-task
  url: https://artifacts.apis.io/talend/skills/talend-list-and-get-task.md
- name: talend-manage-plan-lifecycle
  slug: talend-manage-plan-lifecycle
  url: https://artifacts.apis.io/talend/skills/talend-manage-plan-lifecycle.md
slug: talend
tags:
- API Management
- Data Integration
- Data Quality
- ETL
- Orchestration
- Pipelines
- Data Catalog
website: https://www.talend.com/
---
