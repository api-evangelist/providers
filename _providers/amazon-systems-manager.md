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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 109
  human_in_the_loop: 3
  name: Amazon Systems Manager Agentic Access
  operation_count: 152
  slug: amazon-systems-manager-agentic-access
  summary_line: 152 operations · 109 acting · 3 human-in-the-loop
api_count: 34
apis:
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: Operations for managing automation executions.
  name: Amazon Systems Manager Automation API
  phrasing_intents:
  - id: StartAutomationExecution
    intent: Run an Automation runbook
    question: How do I kick off a Systems Manager Automation runbook?
  phrasing_ops: 1
  slug: amazon-systems-manager-automation-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: Operations for managing SSM documents.
  name: Amazon Systems Manager Documents API
  phrasing_intents:
  - id: CreateDocument
    intent: Create an SSM document
    question: How do I define a new Systems Manager document for running commands on managed nodes?
  - id: DeleteDocument
    intent: Delete an SSM document
    question: How do I remove an SSM document and its associations from my account?
  - id: DescribeDocument
    intent: Describe an SSM document
    question: What is the type and version of an SSM document?
  - id: GetDocument
    intent: Get an SSM document's content
    question: How do I fetch the actual content of an SSM document?
  - id: ListDocuments
    intent: List SSM documents
    question: Which SSM documents exist in my account and region?
  - id: UpdateDocument
    intent: Update an SSM document
    question: How do I change the content of an existing SSM document?
  phrasing_ops: 6
  slug: amazon-systems-manager-documents-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: Operations for managing instance information.
  name: Amazon Systems Manager Managed Instances API
  phrasing_intents:
  - id: DeregisterManagedInstance
    intent: Deregister a managed instance
    question: How do I remove an on-premises server from SSM managed instances?
  - id: DescribeInstanceInformation
    intent: Get information about managed instances
    question: What is the SSM Agent version and association status of my managed nodes?
  phrasing_ops: 2
  slug: amazon-systems-manager-managed-instances-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: Operations for managing parameters.
  name: Amazon Systems Manager Parameter Store API
  phrasing_intents:
  - id: GetParameter
    intent: Get a parameter value
    question: How do I read the value of a parameter stored in SSM Parameter Store?
  - id: PutParameter
    intent: Create or update a parameter
    question: How do I store a configuration value in Parameter Store?
  phrasing_ops: 2
  slug: amazon-systems-manager-parameter-store-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: Operations for running commands on managed instances.
  name: Amazon Systems Manager Run Command API
  phrasing_intents:
  - id: ListCommands
    intent: List Run Command requests
    question: Which Run Command requests have been issued against my managed nodes?
  - id: SendCommand
    intent: Run a command on managed nodes
    question: How do I run a shell command on a managed node?
  phrasing_ops: 2
  slug: amazon-systems-manager-run-command-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Activation API from Amazon Systems Manager — 3 operation(s) for systems manager activation.
  name: Amazon Systems Manager Systems Manager Activation API
  phrasing_intents:
  - id: CreateActivation
    intent: Create an activation for on-premises nodes
    question: How do I register on-premises servers with Systems Manager using an activation code?
  - id: DeleteActivation
    intent: Delete an activation
    question: Can I delete an activation I no longer need?
  - id: DescribeActivations
    intent: Describe activations
    question: Which activations exist and when do they expire?
  phrasing_ops: 3
  slug: amazon-systems-manager-activation-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Association API from Amazon Systems Manager — 5 operation(s) for systems manager association.
  name: Amazon Systems Manager Systems Manager Association API
  phrasing_intents:
  - id: CreateAssociation
    intent: Create a State Manager association
    question: How do I make sure anti-virus software runs on my managed nodes?
  - id: DeleteAssociation
    intent: Delete a State Manager association
    question: How do I stop a configuration document from running on a managed node?
  - id: DescribeAssociation
    intent: Describe a State Manager association
    question: What document and schedule does a given association use?
  - id: ListAssociations
    intent: List State Manager associations
    question: Which associations exist in my account?
  - id: UpdateAssociation
    intent: Update a State Manager association
    question: How do I change the schedule of an existing association?
  phrasing_ops: 5
  slug: amazon-systems-manager-association-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Automation Execution API from Amazon Systems Manager — 3 operation(s) for systems manager automation execution.
  name: Amazon Systems Manager Systems Manager Automation Execution API
  phrasing_intents:
  - id: DescribeAutomationExecutions
    intent: List Automation executions
    question: Which Systems Manager Automation runs have finished or are still running?
  - id: GetAutomationExecution
    intent: Get an Automation execution
    question: What status is a particular Automation runbook execution in?
  - id: StartAutomationExecution
    intent: Run an Automation runbook
    question: How do I kick off a Systems Manager Automation runbook?
  - id: StopAutomationExecution
    intent: Stop a running Automation
    question: How do I stop an Automation run that is still in progress?
  phrasing_ops: 4
  slug: amazon-systems-manager-automation-execution-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Cloud Connector API from Amazon Systems Manager — 6 operation(s) for systems manager cloud connector.
  name: Amazon Systems Manager Systems Manager Cloud Connector API
  phrasing_intents:
  - id: CreateCloudConnector
    intent: Create a cloud connector
    question: How do I connect Systems Manager to a third-party cloud environment?
  - id: DeleteCloudConnector
    intent: Delete a cloud connector
    question: How do I remove a cloud connector I no longer use?
  - id: GetCloudConnector
    intent: Get a cloud connector's details
    question: What configuration and status does a specific cloud connector have?
  - id: ListCloudConnectors
    intent: List cloud connectors
    question: Which cloud connectors exist in my account and region?
  - id: UpdateCloudConnector
    intent: Update a cloud connector
    question: How do I change the configuration of an existing cloud connector?
  - id: ValidateCloudConnector
    intent: Validate a cloud connector
    question: Is my cloud connector's configuration and connectivity working?
  phrasing_ops: 6
  slug: amazon-systems-manager-cloud-connector-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Inventory API from Amazon Systems Manager — 3 operation(s) for systems manager inventory.
  name: Amazon Systems Manager Systems Manager Inventory API
  phrasing_intents:
  - id: DeleteInventory
    intent: Delete custom inventory data or schema
    question: How do I remove all collected data for a custom inventory type?
  - id: GetInventory
    intent: Query inventory data for managed nodes
    question: How do I see the inventory data for my managed instances?
  - id: PutInventory
    intent: Bulk update custom inventory items
    question: How do I add or update custom inventory items on managed nodes?
  phrasing_ops: 3
  slug: amazon-systems-manager-inventory-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Maintenance Window API from Amazon Systems Manager — 6 operation(s) for systems manager maintenance window.
  name: Amazon Systems Manager Systems Manager Maintenance Window API
  phrasing_intents:
  - id: CreateMaintenanceWindow
    intent: Create a maintenance window
    question: How do I schedule recurring maintenance tasks on my managed nodes?
  - id: DeleteMaintenanceWindow
    intent: Delete a maintenance window
    question: How do I remove a maintenance window I no longer need?
  - id: DescribeMaintenanceWindows
    intent: List maintenance windows
    question: Which maintenance windows exist in my account?
  - id: DescribeMaintenanceWindowsForTarget
    intent: Find maintenance windows a target belongs to
    question: Which maintenance windows is a given managed node associated with?
  - id: GetMaintenanceWindow
    intent: Get a maintenance window
    question: What schedule and cutoff does a specific maintenance window have?
  - id: UpdateMaintenanceWindow
    intent: Update a maintenance window
    question: How do I change the schedule of an existing maintenance window?
  phrasing_ops: 6
  slug: amazon-systems-manager-maintenance-window-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Maintenance Window Execution API from Amazon Systems Manager — 3 operation(s) for systems manager maintenance window execution.
  name: Amazon Systems Manager Systems Manager Maintenance Window Execution API
  phrasing_intents:
  - id: CancelMaintenanceWindowExecution
    intent: Cancel a running maintenance window execution
    question: How do I stop a maintenance window that is already in progress?
  - id: DescribeMaintenanceWindowExecutions
    intent: List executions of a maintenance window
    question: Which executions have run for a maintenance window?
  - id: GetMaintenanceWindowExecution
    intent: Get a maintenance window execution
    question: What happened during one specific maintenance window execution?
  phrasing_ops: 3
  slug: amazon-systems-manager-maintenance-window-execution-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Maintenance Window Task API from Amazon Systems Manager — 3 operation(s) for systems manager maintenance window task.
  name: Amazon Systems Manager Systems Manager Maintenance Window Task API
  phrasing_intents:
  - id: DescribeMaintenanceWindowTasks
    intent: List tasks in a maintenance window
    question: Which tasks are scheduled in a given maintenance window?
  - id: GetMaintenanceWindowTask
    intent: Get one maintenance window task
    question: What are the details of a single task in a maintenance window?
  - id: UpdateMaintenanceWindowTask
    intent: Update a maintenance window task
    question: How do I change the targets or priority of a maintenance window task?
  phrasing_ops: 3
  slug: amazon-systems-manager-maintenance-window-task-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Operations API from Amazon Systems Manager — 68 operation(s) for systems manager operations.
  name: Amazon Systems Manager Systems Manager Operations API
  slug: amazon-systems-manager-operations-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Ops Item API from Amazon Systems Manager — 5 operation(s) for systems manager ops item.
  name: Amazon Systems Manager Systems Manager Ops Item API
  phrasing_intents:
  - id: CreateOpsItem
    intent: Create an OpsItem for an incident
    question: How do I open an OpsItem for a system outage in OpsCenter?
  - id: DeleteOpsItem
    intent: Delete an OpsItem
    question: Can I delete an OpsItem I opened by mistake?
  - id: DescribeOpsItems
    intent: List OpsItems
    question: Which OpsItems are open across my accounts?
  - id: GetOpsItem
    intent: Get an OpsItem
    question: What is the status and description of a specific OpsItem?
  - id: UpdateOpsItem
    intent: Update an OpsItem
    question: How do I change the status of an OpsItem?
  phrasing_ops: 5
  slug: amazon-systems-manager-ops-item-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Ops Item Related Item API from Amazon Systems Manager — 3 operation(s) for systems manager ops item related item.
  name: Amazon Systems Manager Systems Manager Ops Item Related Item API
  phrasing_intents:
  - id: AssociateOpsItemRelatedItem
    intent: Associate an incident or analysis with an OpsItem
    question: How do I link an Incident Manager incident to an OpsItem?
  - id: DisassociateOpsItemRelatedItem
    intent: Remove a related item from an OpsItem
    question: Can I unlink an incident from a Systems Manager OpsItem?
  - id: ListOpsItemRelatedItems
    intent: List related items on an OpsItem
    question: What incidents or analyses are linked to an OpsItem?
  phrasing_ops: 3
  slug: amazon-systems-manager-ops-item-related-item-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Ops Metadata API from Amazon Systems Manager — 5 operation(s) for systems manager ops metadata.
  name: Amazon Systems Manager Systems Manager Ops Metadata API
  phrasing_intents:
  - id: CreateOpsMetadata
    intent: Create operational metadata for an application
    question: How do I register a new application in Application Manager with its metadata?
  - id: DeleteOpsMetadata
    intent: Delete operational metadata for an application
    question: How do I remove the operational metadata from an application?
  - id: GetOpsMetadata
    intent: Get operational metadata for an application
    question: What operational metadata is stored for an application?
  - id: ListOpsMetadata
    intent: List operational metadata for applications
    question: Which applications have operational metadata in Application Manager?
  - id: UpdateOpsMetadata
    intent: Update operational metadata for an application
    question: How do I edit the operational metadata of an application?
  phrasing_ops: 5
  slug: amazon-systems-manager-ops-metadata-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Parameter API from Amazon Systems Manager — 5 operation(s) for systems manager parameter.
  name: Amazon Systems Manager Systems Manager Parameter API
  phrasing_intents:
  - id: DeleteParameter
    intent: Delete a single parameter
    question: How do I delete one parameter from Parameter Store?
  - id: DeleteParameters
    intent: Delete several parameters at once
    question: Can I delete a batch of parameters in one call?
  - id: DescribeParameters
    intent: List parameters in the account
    question: Which parameters exist in my account?
  - id: GetParameter
    intent: Get one parameter's value
    question: How do I read the value of a single parameter?
  - id: GetParameters
    intent: Get several parameters' values
    question: Can I fetch the values of multiple parameters in one request?
  - id: GetParametersByPath
    intent: Get parameters under a path
    question: How do I read all parameters under a hierarchy path?
  - id: PutParameter
    intent: Create or update a parameter
    question: How do I store a configuration value in Parameter Store?
  phrasing_ops: 7
  slug: amazon-systems-manager-parameter-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Patch Baseline API from Amazon Systems Manager — 8 operation(s) for systems manager patch baseline.
  name: Amazon Systems Manager Systems Manager Patch Baseline API
  phrasing_intents:
  - id: CreatePatchBaseline
    intent: Create a patch baseline
    question: How do I create a new patch baseline for Windows or Linux nodes?
  - id: DeletePatchBaseline
    intent: Delete a patch baseline
    question: How do I delete a patch baseline I no longer use?
  - id: DeregisterPatchBaselineForPatchGroup
    intent: Remove a patch group from a baseline
    question: How do I stop a patch group from using a particular baseline?
  - id: DescribePatchBaselines
    intent: List patch baselines
    question: Which patch baselines exist in my account?
  - id: GetPatchBaseline
    intent: Get a patch baseline
    question: What patches and approval rules does a specific baseline contain?
  - id: GetPatchBaselineForPatchGroup
    intent: Find the baseline a patch group uses
    question: Which baseline is assigned to a given patch group?
  - id: RegisterPatchBaselineForPatchGroup
    intent: Assign a baseline to a patch group
    question: How do I apply a baseline to a new patch group?
  - id: UpdatePatchBaseline
    intent: Update an existing patch baseline
    question: How do I change the approved patches on a baseline I already created?
  phrasing_ops: 8
  slug: amazon-systems-manager-patch-baseline-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Resource Data Sync API from Amazon Systems Manager — 4 operation(s) for systems manager resource data sync.
  name: Amazon Systems Manager Systems Manager Resource Data Sync API
  phrasing_intents:
  - id: CreateResourceDataSync
    intent: Create a resource data sync
    question: How do I sync Systems Manager Inventory data from many Regions into one S3 bucket?
  - id: DeleteResourceDataSync
    intent: Delete a resource data sync
    question: How do I stop syncing data to an S3 bucket by deleting the sync configuration?
  - id: ListResourceDataSync
    intent: List resource data syncs
    question: Which resource data syncs have I configured, and what was the last sync status?
  - id: UpdateResourceDataSync
    intent: Update a resource data sync
    question: Can I change the source of a SyncFromSource resource data sync after it's created?
  phrasing_ops: 4
  slug: amazon-systems-manager-resource-data-sync-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Resource Policy API from Amazon Systems Manager — 3 operation(s) for systems manager resource policy.
  name: Amazon Systems Manager Systems Manager Resource Policy API
  phrasing_intents:
  - id: DeleteResourcePolicy
    intent: Delete a Systems Manager resource policy
    question: How do I revoke a cross-account policy on an SSM parameter?
  - id: GetResourcePolicies
    intent: List Systems Manager resource policies
    question: Which IAM accounts are allowed to manage my SSM parameter?
  - id: PutResourcePolicy
    intent: Create or update a Systems Manager resource policy
    question: How do I share an SSM parameter with another AWS account?
  phrasing_ops: 3
  slug: amazon-systems-manager-resource-policy-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Service Setting API from Amazon Systems Manager — 3 operation(s) for systems manager service setting.
  name: Amazon Systems Manager Systems Manager Service Setting API
  phrasing_intents:
  - id: GetServiceSetting
    intent: Get an SSM service setting
    question: Is a particular SSM service setting enabled in my account?
  - id: ResetServiceSetting
    intent: Reset an SSM service setting to default
    question: How do I reset a service setting back to its default value?
  - id: UpdateServiceSetting
    intent: Update an SSM service setting
    question: How do I turn on a paid SSM feature by changing its setting?
  - id: GetServiceSettings
    intent: List Quick Setup service settings
    question: Which Quick Setup settings are configured in my account?
  - id: UpdateServiceSettings
    intent: Update Quick Setup settings
    question: How do I change the Explorer enabling role for Quick Setup?
  phrasing_ops: 5
  slug: amazon-systems-manager-service-setting-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Tag API from Amazon Systems Manager — 3 operation(s) for systems manager tag.
  name: Amazon Systems Manager Systems Manager Tag API
  phrasing_intents:
  - id: AddTagsToResource
    intent: Add tags to a Systems Manager resource
    question: How do I tag a maintenance window or parameter store parameter with owner and environment tags?
  - id: ListTagsForResource
    intent: List tags on a resource by type and ID
    question: What tags are assigned to a specific maintenance window by its ID?
  - id: RemoveTagsFromResource
    intent: Remove tag keys from a resource
    question: How do I remove the environment tag from a maintenance window?
  - id: ListTagsForResource
    intent: List tags on a resource by ARN
    question: Which tags are assigned to an SAP HANA application registered in Systems Manager for SAP?
  - id: TagResource
    intent: Tag an AppConfig resource with key-value metadata
    question: How do I tag an AppConfig application so I can group it by owner?
  - id: UntagResource
    intent: Remove tags from an AppConfig resource
    question: How do I remove the owner tag from an AppConfig application?
  - id: TagResource
    intent: Tag a Systems Manager for SAP resource
    question: How do I tag an SAP HANA application registered in Systems Manager for SAP?
  - id: ListTagsForResource
    intent: List tags on a Systems Manager for SAP resource
    question: What tags are on an SAP HANA application registered in Systems Manager for SAP?
  phrasing_ops: 10
  slug: amazon-systems-manager-tag-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Applications API from Amazon Systems Manager — 2 operation(s) for systems manager applications.
  name: Amazon Systems Manager Systems Manager Applications API
  phrasing_intents:
  - id: CreateApplication
    intent: Create an AppConfig application
    question: How do I create a folder-like application in AppConfig?
  - id: ListApplications
    intent: List AppConfig applications
    question: Which applications exist in my AppConfig account?
  - id: DeleteApplication
    intent: Delete an AppConfig application
    question: Can I delete an application I no longer use in AppConfig?
  - id: GetApplication
    intent: Get an AppConfig application
    question: What is the name and description of a particular AppConfig application?
  - id: UpdateApplication
    intent: Update an AppConfig application
    question: Can I rename an existing AppConfig application?
  phrasing_ops: 5
  slug: amazon-systems-manager-applications-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Configurationmanager API from Amazon Systems Manager — 2 operation(s) for systems manager configurationmanager.
  name: Amazon Systems Manager Systems Manager Configurationmanager API
  phrasing_intents:
  - id: CreateConfigurationManager
    intent: Create a Quick Setup configuration manager
    question: How do I create a Quick Setup configuration manager for my desired state configurations?
  - id: DeleteConfigurationManager
    intent: Delete a Quick Setup configuration manager
    question: How do I remove a Quick Setup configuration manager?
  - id: GetConfigurationManager
    intent: Get a Quick Setup configuration manager
    question: What configuration definitions does a Quick Setup configuration manager deploy?
  - id: UpdateConfigurationManager
    intent: Update a Quick Setup configuration manager
    question: How do I rename or redescribe an existing Quick Setup configuration manager?
  phrasing_ops: 4
  slug: amazon-systems-manager-configurationmanager-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Configurationprofiles API from Amazon Systems Manager — 2 operation(s) for systems manager configurationprofiles.
  name: Amazon Systems Manager Systems Manager Configurationprofiles API
  phrasing_intents:
  - id: CreateConfigurationProfile
    intent: Create a configuration profile
    question: How do I tell AppConfig where to read my application's configuration from?
  - id: ListConfigurationProfiles
    intent: List an application's configuration profiles
    question: Which configuration profiles exist for my AppConfig application?
  - id: DeleteConfigurationProfile
    intent: Delete a configuration profile
    question: How do I delete a configuration profile from an application?
  - id: GetConfigurationProfile
    intent: Get a configuration profile
    question: What location and retrieval role does a specific configuration profile use?
  - id: UpdateConfigurationProfile
    intent: Update a configuration profile
    question: Can I change the validators on an existing configuration profile?
  phrasing_ops: 5
  slug: amazon-systems-manager-configurationprofiles-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Deployments API from Amazon Systems Manager — 2 operation(s) for systems manager deployments.
  name: Amazon Systems Manager Systems Manager Deployments API
  phrasing_intents:
  - id: GetDeployment
    intent: Get an AppConfig deployment
    question: What configuration version was deployed in a particular AppConfig deployment?
  - id: StopDeployment
    intent: Stop or revert an AppConfig deployment
    question: How do I stop a deployment that is still deploying?
  - id: ListDeployments
    intent: List deployments in an AppConfig environment
    question: Which deployments have been made to an AppConfig environment?
  - id: StartDeployment
    intent: Start a new AppConfig deployment
    question: How do I deploy a new configuration version to an AppConfig environment?
  phrasing_ops: 4
  slug: amazon-systems-manager-deployments-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Deploymentstrategies API from Amazon Systems Manager — 2 operation(s) for systems manager deploymentstrategies.
  name: Amazon Systems Manager Systems Manager Deploymentstrategies API
  phrasing_intents:
  - id: CreateDeploymentStrategy
    intent: Create a deployment strategy
    question: How do I define a rolling deployment strategy that grows by a fixed percentage each interval?
  - id: ListDeploymentStrategies
    intent: List deployment strategies
    question: Which deployment strategies are defined for rolling out configurations?
  - id: GetDeploymentStrategy
    intent: Get a deployment strategy
    question: What growth factor and bake time does a specific deployment strategy use?
  - id: UpdateDeploymentStrategy
    intent: Update a deployment strategy
    question: Can I change the growth factor of an existing deployment strategy?
  phrasing_ops: 4
  slug: amazon-systems-manager-deploymentstrategies-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Environments API from Amazon Systems Manager — 2 operation(s) for systems manager environments.
  name: Amazon Systems Manager Systems Manager Environments API
  phrasing_intents:
  - id: CreateEnvironment
    intent: Create an environment
    question: How do I add a Production or Beta environment to an application?
  - id: ListEnvironments
    intent: List an application's environments
    question: Which environments exist for my AppConfig application?
  - id: DeleteEnvironment
    intent: Delete an environment
    question: How do I remove an environment I no longer use?
  - id: GetEnvironment
    intent: Get an environment
    question: What monitors and description does an environment have?
  - id: UpdateEnvironment
    intent: Update an environment
    question: Can I rename an environment or change its monitors?
  phrasing_ops: 5
  slug: amazon-systems-manager-environments-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Experimentdefinitions API from Amazon Systems Manager — 3 operation(s) for systems manager experimentdefinitions.
  name: Amazon Systems Manager Systems Manager Experimentdefinitions API
  phrasing_intents:
  - id: CreateExperimentDefinition
    intent: Create an experiment definition
    question: How do I define a feature flag experiment in AppConfig?
  - id: DeleteExperimentDefinition
    intent: Delete or archive an experiment definition
    question: How do I permanently delete an experiment definition?
  - id: GetExperimentDefinition
    intent: Get an experiment definition
    question: What treatments and control does an experiment definition use?
  - id: UpdateExperimentDefinition
    intent: Update an experiment definition
    question: Can I change the treatments on an experiment definition?
  - id: ListExperimentDefinitions
    intent: List experiment definitions
    question: Which feature flag experiments exist in my account?
  phrasing_ops: 5
  slug: amazon-systems-manager-experimentdefinitions-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Experimentruns API from Amazon Systems Manager — 2 operation(s) for systems manager experimentruns.
  name: Amazon Systems Manager Systems Manager Experimentruns API
  phrasing_intents:
  - id: GetExperimentRun
    intent: Get an experiment run
    question: What status is a particular experiment run in?
  - id: ListExperimentRuns
    intent: List experiment runs for a definition
    question: Which experiment runs have been run for a given experiment definition?
  - id: StartExperimentRun
    intent: Start an experiment run
    question: How do I start an experiment run that delivers treatments to my production users?
  phrasing_ops: 3
  slug: amazon-systems-manager-experimentruns-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Extensionassociations API from Amazon Systems Manager — 2 operation(s) for systems manager extensionassociations.
  name: Amazon Systems Manager Systems Manager Extensionassociations API
  phrasing_intents:
  - id: CreateExtensionAssociation
    intent: Associate an extension with an AppConfig resource
    question: How do I get deployment events sent to an SNS topic when a configuration is deployed?
  - id: ListExtensionAssociations
    intent: List AppConfig extension associations
    question: Which extensions are associated with my AppConfig application or environment?
  - id: DeleteExtensionAssociation
    intent: Delete an AppConfig extension association
    question: How do I stop an extension from running on a resource without deleting the extension?
  - id: GetExtensionAssociation
    intent: Get an AppConfig extension association
    question: What parameters are set on a specific extension association?
  - id: UpdateExtensionAssociation
    intent: Update an association between an extension and an instance
    question: How do I change the parameters of an extension association on an instance?
  phrasing_ops: 5
  slug: amazon-systems-manager-extensionassociations-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Extensions API from Amazon Systems Manager — 2 operation(s) for systems manager extensions.
  name: Amazon Systems Manager Systems Manager Extensions API
  phrasing_intents:
  - id: CreateExtension
    intent: Create an AppConfig extension
    question: How do I create a custom extension that runs logic during an AppConfig deployment?
  - id: ListExtensions
    intent: List AppConfig extensions
    question: Which custom and AWS-authored AppConfig extensions exist in my account?
  - id: DeleteExtension
    intent: Delete an AppConfig extension
    question: How do I delete an AppConfig extension I no longer use?
  - id: GetExtension
    intent: Get an AppConfig extension
    question: What actions and parameters does a particular AppConfig extension define?
  - id: UpdateExtension
    intent: Update an AppConfig extension
    question: Can I change the actions or parameters of an existing AppConfig extension?
  phrasing_ops: 5
  slug: amazon-systems-manager-extensions-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Hostedconfigurationversions API from Amazon Systems Manager — 2 operation(s) for systems manager hostedconfigurationversions.
  name: Amazon Systems Manager Systems Manager Hostedconfigurationversions API
  phrasing_intents:
  - id: CreateHostedConfigurationVersion
    intent: Create a hosted configuration version
    question: How do I upload a new configuration to AppConfig?
  - id: ListHostedConfigurationVersions
    intent: List hosted configuration versions
    question: What versions of a configuration are stored in an AppConfig hosted store?
  - id: DeleteHostedConfigurationVersion
    intent: Delete a hosted configuration version
    question: How do I remove an old version from an AppConfig hosted store?
  - id: GetHostedConfigurationVersion
    intent: Get a hosted configuration version
    question: What content does a specific hosted configuration version contain?
  phrasing_ops: 4
  slug: amazon-systems-manager-hostedconfigurationversions-api
artifact_total: 248
collections:
- collection_type: postman
  name: Amazon Systems Manager Automation API
  slug: postman-amazon-systems-manager-automation-api
- collection_type: postman
  name: Amazon Systems Manager Automation Documents API
  slug: postman-amazon-systems-manager-documents-api
- collection_type: postman
  name: Amazon Systems Manager Automation Managed Instances API
  slug: postman-amazon-systems-manager-managed-instances-api
- collection_type: postman
  name: Amazon Systems Manager Automation Parameter Store API
  slug: postman-amazon-systems-manager-parameter-store-api
- collection_type: postman
  name: Amazon Systems Manager Automation Run Command API
  slug: postman-amazon-systems-manager-run-command-api
- collection_type: open
  name: Amazon Systems Manager Automation API
  slug: open-amazon-systems-manager-automation-api
- collection_type: open
  name: Amazon Systems Manager Automation Documents API
  slug: open-amazon-systems-manager-documents-api
- collection_type: open
  name: Amazon Systems Manager Automation Managed Instances API
  slug: open-amazon-systems-manager-managed-instances-api
- collection_type: open
  name: Amazon Systems Manager Automation Parameter Store API
  slug: open-amazon-systems-manager-parameter-store-api
- collection_type: open
  name: Amazon Systems Manager Automation Run Command API
  slug: open-amazon-systems-manager-run-command-api
- collection_type: open
  name: Amazon Systems Manager
  slug: open-amazon-systems-manager
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/rules/amazon-systems-manager-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-systems-manager-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/rules/amazon-systems-manager-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-systems-manager-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/rules/amazon-systems-manager-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-systems-manager-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/json-ld/amazon-systems-manager-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-systems-manager-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/vocabulary/amazon-systems-manager-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-systems-manager-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/data-model/amazon-systems-manager-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-systems-manager-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-systems-manager/cli/amazon-systems-manager-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-systems-manager-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-systems-manager/changelog/amazon-systems-manager-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-systems-manager-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/conventions/amazon-systems-manager-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-systems-manager-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/conventions/amazon-systems-manager-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-systems-manager-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/lifecycle/amazon-systems-manager-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-systems-manager-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/errors/amazon-systems-manager-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-systems-manager-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/conformance/amazon-systems-manager-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-systems-manager-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-systems-manager/llms/amazon-systems-manager-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-systems-manager-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-systems-manager/mcp/amazon-systems-manager-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-systems-manager-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-systems-manager/well-known/amazon-systems-manager-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-systems-manager-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-systems-manager/well-known/amazon-systems-manager-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-systems-manager-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-systems-manager/hosts/amazon-systems-manager-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-systems-manager-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-systems-manager/vendors/amazon-systems-manager-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-systems-manager-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-systems-manager/packages/amazon-systems-manager-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-systems-manager-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-systems-manager/packages/amazon-systems-manager-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-systems-manager-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: auth
  href: https://artifacts.apis.io/amazon-systems-manager/authentication/amazon-systems-manager-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-systems-manager-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-systems-manager/plans/amazon-systems-manager-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-systems-manager-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-systems-manager/rate-limits/amazon-systems-manager-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-systems-manager-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-systems-manager/finops/amazon-systems-manager-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-systems-manager-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-systems-manager/capabilities/amazon-systems-manager-capability-edges.yml
  title: Amazon Systems Manager Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-systems-manager-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-systems-manager/overview
- group: agent
  href: https://artifacts.apis.io/amazon-systems-manager/agentic-access/amazon-systems-manager-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-systems-manager-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-systems-manager/security/amazon-systems-manager-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-systems-manager-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-systems-manager/security/amazon-systems-manager-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-systems-manager-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-systems-manager/security/amazon-systems-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-systems-manager-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/systems-manager/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/systems-manager/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/systems-manager/
- group: start
  title: ''
  type: Signup
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: commercial
  href: https://artifacts.apis.io/amazon-systems-manager/terms/amazon-systems-manager-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-systems-manager-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-systems-manager/privacy/amazon-systems-manager-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-systems-manager-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-systems-manager/compliance/amazon-systems-manager-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-systems-manager-compliance.yml
- group: docs
  href: https://artifacts.apis.io/amazon-systems-manager/ai-preferences/amazon-systems-manager-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-systems-manager-ai-preferences.yml
created: '2024-01-15'
description: AWS Systems Manager is an operational management service that provides a unified interface for managing AWS resources and on-premises infrastructure. It enables automation of operational tasks, configuration management, patch management, parameter storage, and run command execution across your hybrid cloud environment at scale.
examples:
- key_count: 2
  name: Amazon Systems Manager Example
  slug: amazon-systems-manager-example
features:
- description: Automate operational tasks with Amazon Systems Manager.
  name: Automation
- description: Programmatic access to Amazon Systems Manager resources.
  name: API Access
finops:
- has_sources: true
  method: derived
  name: Amazon Systems Manager Finops
  primary_unit: node per hour
  service_category: ''
  slug: amazon-systems-manager-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
json_schemas:
- name: AddTagsToResourceRequest
  property_count: 3
  slug: amazon-systems-manager-add-tags-to-resource-request
- name: AppconfigApplication
  property_count: 3
  slug: amazon-systems-manager-appconfig-application
- name: AppconfigTagResourceRequest
  property_count: 2
  slug: amazon-systems-manager-appconfig-tag-resource-request
- name: Applications
  property_count: 2
  slug: amazon-systems-manager-applications
- name: AssociateOpsItemRelatedItemRequest
  property_count: 4
  slug: amazon-systems-manager-associate-ops-item-related-item-request
- name: AssociateOpsItemRelatedItemResponse
  property_count: 1
  slug: amazon-systems-manager-associate-ops-item-related-item-response
- name: CancelMaintenanceWindowExecutionRequest
  property_count: 1
  slug: amazon-systems-manager-cancel-maintenance-window-execution-request
- name: CancelMaintenanceWindowExecutionResult
  property_count: 1
  slug: amazon-systems-manager-cancel-maintenance-window-execution-result
- name: ConfigurationProfile
  property_count: 10
  slug: amazon-systems-manager-configuration-profile
- name: CreateActivationRequest
  property_count: 7
  slug: amazon-systems-manager-create-activation-request
- name: CreateActivationResult
  property_count: 2
  slug: amazon-systems-manager-create-activation-result
- name: CreateApplicationRequest
  property_count: 3
  slug: amazon-systems-manager-create-application-request
- name: CreateAssociationRequest
  property_count: 22
  slug: amazon-systems-manager-create-association-request
- name: CreateCloudConnectorRequest
  property_count: 6
  slug: amazon-systems-manager-create-cloud-connector-request
- name: CreateConfigurationManagerInput
  property_count: 4
  slug: amazon-systems-manager-create-configuration-manager-input
- name: CreateConfigurationManagerOutput
  property_count: 1
  slug: amazon-systems-manager-create-configuration-manager-output
- name: CreateConfigurationProfileRequest
  property_count: 9
  slug: amazon-systems-manager-create-configuration-profile-request
- name: CreateDeploymentStrategyRequest
  property_count: 8
  slug: amazon-systems-manager-create-deployment-strategy-request
- name: CreateDocumentRequest
  property_count: 10
  slug: amazon-systems-manager-create-document-request
- name: CreateEnvironmentRequest
  property_count: 5
  slug: amazon-systems-manager-create-environment-request
- name: CreateExperimentDefinitionRequest
  property_count: 12
  slug: amazon-systems-manager-create-experiment-definition-request
- name: CreateExtensionAssociationRequest
  property_count: 5
  slug: amazon-systems-manager-create-extension-association-request
- name: CreateExtensionRequest
  property_count: 6
  slug: amazon-systems-manager-create-extension-request
- name: CreateHostedConfigurationVersionRequest
  property_count: 7
  slug: amazon-systems-manager-create-hosted-configuration-version-request
- name: CreateMaintenanceWindowRequest
  property_count: 12
  slug: amazon-systems-manager-create-maintenance-window-request
- name: CreateOpsItemRequest
  property_count: 16
  slug: amazon-systems-manager-create-ops-item-request
- name: CreateOpsItemResponse
  property_count: 2
  slug: amazon-systems-manager-create-ops-item-response
- name: CreateOpsMetadataRequest
  property_count: 3
  slug: amazon-systems-manager-create-ops-metadata-request
- name: CreatePatchBaselineRequest
  property_count: 14
  slug: amazon-systems-manager-create-patch-baseline-request
- name: CreateResourceDataSyncRequest
  property_count: 4
  slug: amazon-systems-manager-create-resource-data-sync-request
- name: CreateResourceDataSyncResult
  property_count: 0
  slug: amazon-systems-manager-create-resource-data-sync-result
- name: DeleteActivationRequest
  property_count: 1
  slug: amazon-systems-manager-delete-activation-request
- name: DeleteActivationResult
  property_count: 0
  slug: amazon-systems-manager-delete-activation-result
- name: DeleteAssociationRequest
  property_count: 3
  slug: amazon-systems-manager-delete-association-request
- name: DeleteConfigurationManagerInput
  property_count: 1
  slug: amazon-systems-manager-delete-configuration-manager-input
- name: DeleteConfigurationProfileRequest
  property_count: 3
  slug: amazon-systems-manager-delete-configuration-profile-request
- name: DeleteDocumentRequest
  property_count: 4
  slug: amazon-systems-manager-delete-document-request
- name: DeleteEnvironmentRequest
  property_count: 3
  slug: amazon-systems-manager-delete-environment-request
- name: DeleteExperimentDefinitionRequest
  property_count: 3
  slug: amazon-systems-manager-delete-experiment-definition-request
- name: DeleteExtensionAssociationRequest
  property_count: 1
  slug: amazon-systems-manager-delete-extension-association-request
- name: DeleteHostedConfigurationVersionRequest
  property_count: 3
  slug: amazon-systems-manager-delete-hosted-configuration-version-request
- name: DeleteInventoryRequest
  property_count: 4
  slug: amazon-systems-manager-delete-inventory-request
- name: DeleteInventoryResult
  property_count: 3
  slug: amazon-systems-manager-delete-inventory-result
- name: DeleteResourceDataSyncRequest
  property_count: 2
  slug: amazon-systems-manager-delete-resource-data-sync-request
- name: DeleteResourcePolicyRequest
  property_count: 4
  slug: amazon-systems-manager-delete-resource-policy-request
- name: DeleteResourcePolicyResponse
  property_count: 0
  slug: amazon-systems-manager-delete-resource-policy-response
- name: Deployment
  property_count: 22
  slug: amazon-systems-manager-deployment
- name: DeploymentStrategies
  property_count: 2
  slug: amazon-systems-manager-deployment-strategies
- name: DeploymentStrategy
  property_count: 8
  slug: amazon-systems-manager-deployment-strategy
- name: Deployments
  property_count: 2
  slug: amazon-systems-manager-deployments
- name: DeregisterManagedInstanceRequest
  property_count: 1
  slug: amazon-systems-manager-deregister-managed-instance-request
- name: DeregisterManagedInstanceResult
  property_count: 0
  slug: amazon-systems-manager-deregister-managed-instance-result
- name: DescribeActivationsRequest
  property_count: 3
  slug: amazon-systems-manager-describe-activations-request
- name: DescribeActivationsResult
  property_count: 2
  slug: amazon-systems-manager-describe-activations-result
- name: DescribeAssociationRequest
  property_count: 4
  slug: amazon-systems-manager-describe-association-request
- name: DescribeAutomationExecutionsRequest
  property_count: 3
  slug: amazon-systems-manager-describe-automation-executions-request
- name: DescribeAutomationExecutionsResult
  property_count: 2
  slug: amazon-systems-manager-describe-automation-executions-result
- name: DescribeInstanceInformationRequest
  property_count: 4
  slug: amazon-systems-manager-describe-instance-information-request
- name: DescribeInstanceInformationResult
  property_count: 2
  slug: amazon-systems-manager-describe-instance-information-result
- name: DescribeMaintenanceWindowExecutionsRequest
  property_count: 4
  slug: amazon-systems-manager-describe-maintenance-window-executions-request
- name: DescribeMaintenanceWindowExecutionsResult
  property_count: 2
  slug: amazon-systems-manager-describe-maintenance-window-executions-result
- name: DescribeMaintenanceWindowTasksRequest
  property_count: 4
  slug: amazon-systems-manager-describe-maintenance-window-tasks-request
- name: DescribeMaintenanceWindowTasksResult
  property_count: 2
  slug: amazon-systems-manager-describe-maintenance-window-tasks-result
- name: DescribeMaintenanceWindowsForTargetRequest
  property_count: 4
  slug: amazon-systems-manager-describe-maintenance-windows-for-target-request
- name: DescribeMaintenanceWindowsRequest
  property_count: 3
  slug: amazon-systems-manager-describe-maintenance-windows-request
- name: DescribeOpsItemsRequest
  property_count: 3
  slug: amazon-systems-manager-describe-ops-items-request
- name: DescribeOpsItemsResponse
  property_count: 2
  slug: amazon-systems-manager-describe-ops-items-response
- name: DescribeParametersRequest
  property_count: 5
  slug: amazon-systems-manager-describe-parameters-request
- name: DescribePatchBaselinesRequest
  property_count: 3
  slug: amazon-systems-manager-describe-patch-baselines-request
- name: DescribePatchGroupStateResult
  property_count: 13
  slug: amazon-systems-manager-describe-patch-group-state-result
- name: DisassociateOpsItemRelatedItemRequest
  property_count: 2
  slug: amazon-systems-manager-disassociate-ops-item-related-item-request
- name: DisassociateOpsItemRelatedItemResponse
  property_count: 0
  slug: amazon-systems-manager-disassociate-ops-item-related-item-response
- name: Environment
  property_count: 6
  slug: amazon-systems-manager-environment
- name: Environments
  property_count: 2
  slug: amazon-systems-manager-environments
- name: ExperimentDefinition
  property_count: 16
  slug: amazon-systems-manager-experiment-definition
- name: ExperimentRun
  property_count: 12
  slug: amazon-systems-manager-experiment-run
- name: ExperimentRuns
  property_count: 2
  slug: amazon-systems-manager-experiment-runs
- name: ExtensionAssociation
  property_count: 6
  slug: amazon-systems-manager-extension-association
- name: ExtensionAssociations
  property_count: 2
  slug: amazon-systems-manager-extension-associations
- name: GetApplicationRequest
  property_count: 1
  slug: amazon-systems-manager-get-application-request
- name: GetAutomationExecutionRequest
  property_count: 1
  slug: amazon-systems-manager-get-automation-execution-request
- name: GetCloudConnectorResult
  property_count: 8
  slug: amazon-systems-manager-get-cloud-connector-result
- name: GetCommandInvocationResult
  property_count: 17
  slug: amazon-systems-manager-get-command-invocation-result
- name: GetConfigurationManagerInput
  property_count: 1
  slug: amazon-systems-manager-get-configuration-manager-input
- name: GetConfigurationManagerOutput
  property_count: 8
  slug: amazon-systems-manager-get-configuration-manager-output
- name: GetConfigurationProfileRequest
  property_count: 2
  slug: amazon-systems-manager-get-configuration-profile-request
- name: GetDeploymentRequest
  property_count: 3
  slug: amazon-systems-manager-get-deployment-request
- name: GetDeploymentStrategyRequest
  property_count: 1
  slug: amazon-systems-manager-get-deployment-strategy-request
- name: GetDocumentRequest
  property_count: 4
  slug: amazon-systems-manager-get-document-request
- name: GetDocumentResult
  property_count: 13
  slug: amazon-systems-manager-get-document-result
- name: GetExperimentDefinitionRequest
  property_count: 2
  slug: amazon-systems-manager-get-experiment-definition-request
- name: GetExperimentRunRequest
  property_count: 3
  slug: amazon-systems-manager-get-experiment-run-request
- name: GetHostedConfigurationVersionRequest
  property_count: 3
  slug: amazon-systems-manager-get-hosted-configuration-version-request
- name: GetInventoryRequest
  property_count: 5
  slug: amazon-systems-manager-get-inventory-request
- name: GetInventoryResult
  property_count: 2
  slug: amazon-systems-manager-get-inventory-result
- name: GetMaintenanceWindowExecutionRequest
  property_count: 1
  slug: amazon-systems-manager-get-maintenance-window-execution-request
- name: GetMaintenanceWindowExecutionResult
  property_count: 6
  slug: amazon-systems-manager-get-maintenance-window-execution-result
- name: GetMaintenanceWindowExecutionTaskResult
  property_count: 15
  slug: amazon-systems-manager-get-maintenance-window-execution-task-result
- name: GetMaintenanceWindowResult
  property_count: 15
  slug: amazon-systems-manager-get-maintenance-window-result
- name: GetMaintenanceWindowTaskRequest
  property_count: 2
  slug: amazon-systems-manager-get-maintenance-window-task-request
- name: GetMaintenanceWindowTaskResult
  property_count: 16
  slug: amazon-systems-manager-get-maintenance-window-task-result
- name: GetOpsItemRequest
  property_count: 2
  slug: amazon-systems-manager-get-ops-item-request
- name: GetOpsMetadataRequest
  property_count: 3
  slug: amazon-systems-manager-get-ops-metadata-request
- name: GetOpsMetadataResult
  property_count: 3
  slug: amazon-systems-manager-get-ops-metadata-result
- name: GetParameterRequest
  property_count: 2
  slug: amazon-systems-manager-get-parameter-request
- name: GetParameterResult
  property_count: 1
  slug: amazon-systems-manager-get-parameter-result
- name: GetParametersByPathRequest
  property_count: 6
  slug: amazon-systems-manager-get-parameters-by-path-request
- name: GetParametersRequest
  property_count: 2
  slug: amazon-systems-manager-get-parameters-request
- name: GetPatchBaselineForPatchGroupResult
  property_count: 3
  slug: amazon-systems-manager-get-patch-baseline-for-patch-group-result
- name: GetPatchBaselineResult
  property_count: 16
  slug: amazon-systems-manager-get-patch-baseline-result
- name: GetResourcePoliciesRequest
  property_count: 3
  slug: amazon-systems-manager-get-resource-policies-request
- name: GetResourcePoliciesResponse
  property_count: 2
  slug: amazon-systems-manager-get-resource-policies-response
- name: GetServiceSettingRequest
  property_count: 1
  slug: amazon-systems-manager-get-service-setting-request
- name: GetServiceSettingResult
  property_count: 1
  slug: amazon-systems-manager-get-service-setting-result
- name: GetServiceSettingsOutput
  property_count: 1
  slug: amazon-systems-manager-get-service-settings-output
- name: HostedConfigurationVersion
  property_count: 8
  slug: amazon-systems-manager-hosted-configuration-version
- name: HostedConfigurationVersions
  property_count: 2
  slug: amazon-systems-manager-hosted-configuration-versions
- name: ListApplicationsRequest
  property_count: 2
  slug: amazon-systems-manager-list-applications-request
- name: ListAssociationsRequest
  property_count: 3
  slug: amazon-systems-manager-list-associations-request
- name: ListAssociationsResult
  property_count: 2
  slug: amazon-systems-manager-list-associations-result
- name: ListCloudConnectorsRequest
  property_count: 3
  slug: amazon-systems-manager-list-cloud-connectors-request
- name: ListCommandsRequest
  property_count: 5
  slug: amazon-systems-manager-list-commands-request
- name: ListCommandsResult
  property_count: 2
  slug: amazon-systems-manager-list-commands-result
- name: ListConfigurationProfilesRequest
  property_count: 4
  slug: amazon-systems-manager-list-configuration-profiles-request
- name: ListDeploymentStrategiesRequest
  property_count: 2
  slug: amazon-systems-manager-list-deployment-strategies-request
- name: ListDeploymentsRequest
  property_count: 4
  slug: amazon-systems-manager-list-deployments-request
- name: ListDocumentsRequest
  property_count: 4
  slug: amazon-systems-manager-list-documents-request
- name: ListEnvironmentsRequest
  property_count: 3
  slug: amazon-systems-manager-list-environments-request
- name: ListExperimentDefinitionsRequest
  property_count: 6
  slug: amazon-systems-manager-list-experiment-definitions-request
- name: ListExperimentRunsRequest
  property_count: 5
  slug: amazon-systems-manager-list-experiment-runs-request
- name: ListExtensionAssociationsRequest
  property_count: 5
  slug: amazon-systems-manager-list-extension-associations-request
- name: ListHostedConfigurationVersionsRequest
  property_count: 5
  slug: amazon-systems-manager-list-hosted-configuration-versions-request
- name: ListOpsItemRelatedItemsRequest
  property_count: 4
  slug: amazon-systems-manager-list-ops-item-related-items-request
- name: ListOpsItemRelatedItemsResponse
  property_count: 2
  slug: amazon-systems-manager-list-ops-item-related-items-response
- name: ListOpsMetadataRequest
  property_count: 3
  slug: amazon-systems-manager-list-ops-metadata-request
- name: ListOpsMetadataResult
  property_count: 2
  slug: amazon-systems-manager-list-ops-metadata-result
- name: ListResourceDataSyncRequest
  property_count: 3
  slug: amazon-systems-manager-list-resource-data-sync-request
- name: ListResourceDataSyncResult
  property_count: 2
  slug: amazon-systems-manager-list-resource-data-sync-result
- name: ListTagsForResourceRequest
  property_count: 2
  slug: amazon-systems-manager-list-tags-for-resource-request
- name: Parameter
  property_count: 9
  slug: amazon-systems-manager-parameter
- name: PutComplianceItemsRequest
  property_count: 7
  slug: amazon-systems-manager-put-compliance-items-request
- name: PutInventoryRequest
  property_count: 2
  slug: amazon-systems-manager-put-inventory-request
- name: PutInventoryResult
  property_count: 1
  slug: amazon-systems-manager-put-inventory-result
- name: PutParameterRequest
  property_count: 11
  slug: amazon-systems-manager-put-parameter-request
- name: PutParameterResult
  property_count: 2
  slug: amazon-systems-manager-put-parameter-result
- name: PutResourcePolicyRequest
  property_count: 4
  slug: amazon-systems-manager-put-resource-policy-request
- name: PutResourcePolicyResponse
  property_count: 2
  slug: amazon-systems-manager-put-resource-policy-response
- name: RegisterTaskWithMaintenanceWindowRequest
  property_count: 16
  slug: amazon-systems-manager-register-task-with-maintenance-window-request
- name: RemoveTagsFromResourceRequest
  property_count: 3
  slug: amazon-systems-manager-remove-tags-from-resource-request
- name: ResetServiceSettingRequest
  property_count: 1
  slug: amazon-systems-manager-reset-service-setting-request
- name: SendCommandRequest
  property_count: 18
  slug: amazon-systems-manager-send-command-request
- name: SendCommandResult
  property_count: 1
  slug: amazon-systems-manager-send-command-result
- name: StartAutomationExecutionRequest
  property_count: 14
  slug: amazon-systems-manager-start-automation-execution-request
- name: StartAutomationExecutionResult
  property_count: 1
  slug: amazon-systems-manager-start-automation-execution-result
- name: StartChangeRequestExecutionRequest
  property_count: 11
  slug: amazon-systems-manager-start-change-request-execution-request
- name: StartDeploymentRequest
  property_count: 10
  slug: amazon-systems-manager-start-deployment-request
- name: StartExperimentRunRequest
  property_count: 7
  slug: amazon-systems-manager-start-experiment-run-request
- name: StopAutomationExecutionRequest
  property_count: 2
  slug: amazon-systems-manager-stop-automation-execution-request
- name: StopDeploymentRequest
  property_count: 4
  slug: amazon-systems-manager-stop-deployment-request
- name: TagResourceInput
  property_count: 2
  slug: amazon-systems-manager-tag-resource-input
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-systems-manager-untag-resource-request
- name: UpdateApplicationRequest
  property_count: 3
  slug: amazon-systems-manager-update-application-request
- name: UpdateAssociationRequest
  property_count: 22
  slug: amazon-systems-manager-update-association-request
- name: UpdateCloudConnectorRequest
  property_count: 4
  slug: amazon-systems-manager-update-cloud-connector-request
- name: UpdateConfigurationManagerInput
  property_count: 3
  slug: amazon-systems-manager-update-configuration-manager-input
- name: UpdateConfigurationProfileRequest
  property_count: 7
  slug: amazon-systems-manager-update-configuration-profile-request
- name: UpdateDeploymentStrategyRequest
  property_count: 6
  slug: amazon-systems-manager-update-deployment-strategy-request
- name: UpdateDocumentRequest
  property_count: 8
  slug: amazon-systems-manager-update-document-request
- name: UpdateEnvironmentRequest
  property_count: 5
  slug: amazon-systems-manager-update-environment-request
- name: UpdateExperimentDefinitionRequest
  property_count: 8
  slug: amazon-systems-manager-update-experiment-definition-request
- name: UpdateExtensionAssociationRequest
  property_count: 2
  slug: amazon-systems-manager-update-extension-association-request
- name: UpdateMaintenanceWindowRequest
  property_count: 13
  slug: amazon-systems-manager-update-maintenance-window-request
- name: UpdateMaintenanceWindowResult
  property_count: 12
  slug: amazon-systems-manager-update-maintenance-window-result
- name: UpdateMaintenanceWindowTaskRequest
  property_count: 16
  slug: amazon-systems-manager-update-maintenance-window-task-request
- name: UpdateMaintenanceWindowTaskResult
  property_count: 15
  slug: amazon-systems-manager-update-maintenance-window-task-result
- name: UpdateOpsItemRequest
  property_count: 16
  slug: amazon-systems-manager-update-ops-item-request
- name: UpdateOpsMetadataRequest
  property_count: 3
  slug: amazon-systems-manager-update-ops-metadata-request
- name: UpdatePatchBaselineRequest
  property_count: 13
  slug: amazon-systems-manager-update-patch-baseline-request
- name: UpdatePatchBaselineResult
  property_count: 15
  slug: amazon-systems-manager-update-patch-baseline-result
- name: UpdateResourceDataSyncRequest
  property_count: 3
  slug: amazon-systems-manager-update-resource-data-sync-request
- name: UpdateServiceSettingRequest
  property_count: 2
  slug: amazon-systems-manager-update-service-setting-request
- name: UpdateServiceSettingsInput
  property_count: 1
  slug: amazon-systems-manager-update-service-settings-input
- name: ValidateCloudConnectorRequest
  property_count: 3
  slug: amazon-systems-manager-validate-cloud-connector-request
- name: ValidateCloudConnectorResult
  property_count: 2
  slug: amazon-systems-manager-validate-cloud-connector-result
json_structures:
- name: Amazon Systems Manager Parameter Structure
  property_count: 0
  slug: amazon-systems-manager-parameter-structure
jsonld:
- class_count: 0
  name: Amazon Systems Manager Context
  property_count: 5
  slug: amazon-systems-manager-context
layout: provider
mcp_servers:
- description: ''
  name: Amazon Systems Manager MCP
  slug: amazon-systems-manager-mcp
modified: '2026-05-19'
name: Amazon Systems Manager
nav: Providers
network: true
overview: 'Amazon Systems Manager is listed with 34 APIs on the [APIs.io](https://apis.io/) network, including Automation API, Documents API, Managed Instances API, and 31 more. Tagged areas include Automation, Amazon Web Services, and Management.


  The Amazon Systems Manager catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Systems Manager''s developer surface includes getting-started guide, CLI, changelog, authentication, developer portal, documentation, support, and 44 more developer resources.'
plans:
- name: Amazon Systems Manager Plans Pricing
  plan_count: 16
  slug: amazon-systems-manager-plans-pricing
- name: Amazon Systems Manager Price Estimates
  plan_count: 0
  slug: amazon-systems-manager-price-estimates
random_paper: 19
rate_limits:
- limit_count: 5
  name: Amazon Systems Manager Rate Limits
  slug: amazon-systems-manager-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Systems Manager — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-systems-manager-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon Systems Manager API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: amazon-systems-manager-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Amazon Systems Manager API Rules
  rule_count: 13
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 8
  slug: amazon-systems-manager-spectral-rules
score:
  band: exemplar
  composite: 74.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 71.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.71
  coverage:
    artifact_dirs: 46
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 77.7
    developer_ergonomics: 70.9
    discoverability: 80.0
    operational_transparency: 50.0
  previous_composite: 74.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 34
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-systems-manager/amazon-systems-manager-2026-06-20T171837.png
security:
- kind: authentication
  name: Amazon Systems Manager Authentication
  slug: amazon-systems-manager-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Systems Manager Domain Security
  slug: amazon-systems-manager-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Systems Manager Vulnerability Disclosure
  slug: amazon-systems-manager-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Systems Manager Trust Center
  slug: amazon-systems-manager-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-systems-manager
tags:
- Automation
- Amazon Web Services
- Management
use_cases:
- description: Use Amazon Systems Manager to manage and automate cloud operations.
  name: Cloud Operations
website: https://aws.amazon.com/systems-manager/
---
