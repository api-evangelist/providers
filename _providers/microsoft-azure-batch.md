---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 11
  name: Microsoft Azure Batch Agentic Access
  operation_count: 114
  slug: microsoft-azure-batch-agentic-access
  summary_line: 114 operations · 63 acting · 11 human-in-the-loop
api_count: 4
apis:
- baseURL: https://{account}.{region}.batch.azure.com
  baseurl_source: declared
  description: The Jobs API from microsoft-azure-batch — 1 operation(s) for jobs. Partial, API Evangelist-authored view; the complete provider contract is the Azure Batch Service API entry below.
  name: microsoft-azure-batch Jobs API
  phrasing_intents:
  - id: Jobs_ListJobs
    intent: List all jobs in an account
    question: Which jobs are running in my Azure Batch account?
  - id: Jobs_CreateJob
    intent: Create a job in an account
    question: How do I submit a new job to run on my Batch account?
  - id: Jobs_GetJob
    intent: Get a job's details
    question: What state is a particular job in?
  - id: Jobs_ReplaceJob
    intent: Replace a job's properties
    question: How do I fully overwrite a job's properties, including its constraints?
  - id: Jobs_UpdateJob
    intent: Update a Batch job's properties
    question: How do I change the priority of a Batch job?
  - id: Jobs_DeleteJob
    intent: Delete a job and its tasks
    question: How do I delete a job and all of its tasks?
  - id: Jobs_DisableJob
    intent: Disable a job so no new tasks run
    question: How do I stop a job from starting new tasks?
  - id: Jobs_EnableJob
    intent: Re-enable a disabled job
    question: How do I turn a disabled job back on?
  phrasing_ops: 12
  slug: microsoft-azure-batch-jobs-api
- baseURL: https://{account}.{region}.batch.azure.com
  baseurl_source: declared
  description: The Pools API from microsoft-azure-batch — 2 operation(s) for pools. Partial, API Evangelist-authored view; the complete provider contract is the Azure Batch Service API entry below.
  name: microsoft-azure-batch Pools API
  phrasing_intents:
  - id: Pools_ListPoolNodeCounts
    intent: Count nodes per pool
    question: How many nodes are in each of my Batch pools?
  - id: Pools_ListPools
    intent: List pools in an account
    question: What pools exist in my Batch account?
  - id: Pools_CreatePool
    intent: Create a Batch pool
    question: How do I create a pool of VMs for my jobs?
  - id: Pools_GetPool
    intent: Get a pool's details
    question: What are the settings of one pool?
  - id: Pools_UpdatePool
    intent: Update a pool's properties
    question: Can I change a pool's VM size or start task?
  - id: Pools_DeletePool
    intent: Delete a pool
    question: How do I delete a pool and its nodes?
  - id: Pools_PoolExists
    intent: Check if a pool exists
    question: Does a pool with a given ID exist?
  - id: Pools_DisablePoolAutoScale
    intent: Disable auto scaling on a pool
    question: How do I turn off automatic scaling for a pool?
  phrasing_ops: 15
  slug: microsoft-azure-batch-pools-api
- baseURL: https://{account}.{region}.batch.azure.com
  baseurl_source: declared
  description: The Tasks API from microsoft-azure-batch — 1 operation(s) for tasks. Partial, API Evangelist-authored view; the complete provider contract is the Azure Batch Service API entry below.
  name: microsoft-azure-batch Tasks API
  phrasing_intents:
  - id: Tasks_CreateTaskCollection
    intent: Add a batch of tasks to a job
    question: How do I submit a whole batch of tasks to a Batch job at once?
  - id: Tasks_ListTasks
    intent: List the tasks in a Batch job
    question: Which tasks are in my Batch job?
  - id: Tasks_CreateTask
    intent: Add a single task to a Batch job
    question: How do I add one task to a Batch job?
  - id: Tasks_GetTask
    intent: Get a Batch task's status and state
    question: Has my Batch task finished yet?
  - id: Tasks_ReplaceTask
    intent: Update a Batch task's properties
    question: Can I change the command line or environment of an existing task?
  - id: Tasks_DeleteTask
    intent: Delete a task from a Batch job
    question: How do I remove a task from a job?
  - id: Tasks_ListTaskFiles
    intent: List a task's files on the compute node
    question: What files did my Batch task produce on the compute node?
  - id: Tasks_GetTaskFile
    intent: Download a task's file from the compute node
    question: How do I download a file a Batch task wrote on the compute node?
  phrasing_ops: 13
  slug: microsoft-azure-batch-tasks-api
- baseURL: https://{account}.{region}.batch.azure.com
  baseurl_source: declared
  description: The Application API from Microsoft Azure Batch — 2 operation(s) for application.
  name: Microsoft Azure Batch Application API
  phrasing_intents:
  - id: Application_List
    intent: List applications in a Batch account
    question: Which applications are registered in my Azure Batch account?
  - id: Application_Get
    intent: Get an application in a Batch account
    question: What are the details of one application in my Batch account?
  - id: Application_Create
    intent: Add an application to a Batch account
    question: How do I register a new application in my Batch account?
  - id: Application_Update
    intent: Update an application in a Batch account
    question: Can I change the settings of an application already in my Batch account?
  - id: Application_Delete
    intent: Delete an application from a Batch account
    question: Can I remove an application I no longer use from my Batch account?
  phrasing_ops: 5
  slug: microsoft-azure-batch-application-api
- baseURL: https://{account}.{region}.batch.azure.com
  baseurl_source: declared
  description: The ApplicationPackage API from Microsoft Azure Batch — 3 operation(s) for applicationpackage.
  name: Microsoft Azure Batch Application Package API
  phrasing_intents:
  - id: ApplicationPackage_List
    intent: List an application's package versions
    question: Which versions of an application package are available in my Batch account?
  - id: ApplicationPackage_Get
    intent: Get an application package version
    question: What storage URL did Batch return for an application package version?
  - id: ApplicationPackage_Create
    intent: Request a storage URL for an application package
    question: How do I upload a zip of my application code to Azure Batch before it can be used?
  - id: ApplicationPackage_Delete
    intent: Delete an application package version
    question: Can I remove an old application package version and its binary file?
  - id: ApplicationPackage_Activate
    intent: Activate an application package version
    question: How do I make an uploaded application package usable on pools and tasks?
  phrasing_ops: 5
  slug: microsoft-azure-batch-applicationpackage-api
- baseURL: https://{account}.{region}.batch.azure.com
  baseurl_source: declared
  description: The Applications API from Microsoft Azure Batch — 2 operation(s) for applications.
  name: Microsoft Azure Batch Applications API
  phrasing_intents:
  - id: Applications_ListApplications
    intent: List applications in a Batch account
    question: Which applications can I run on my Batch compute nodes?
  - id: Applications_GetApplication
    intent: Get an application in a Batch account
    question: What versions of an application are available for compute nodes?
  phrasing_ops: 2
  slug: microsoft-azure-batch-applications-api
- baseURL: https://{account}.{region}.batch.azure.com
  baseurl_source: declared
  description: The BatchAccount API from Microsoft Azure Batch — 7 operation(s) for batchaccount.
  name: Microsoft Azure Batch Batch Account API
  phrasing_intents:
  - id: BatchAccount_List
    intent: List Batch accounts in a subscription
    question: Which Azure Batch accounts exist across my subscription?
  - id: BatchAccount_ListByResourceGroup
    intent: List Batch accounts in a resource group
    question: What Batch accounts are in one resource group?
  - id: BatchAccount_Get
    intent: Get a Batch account
    question: How do I look up one Batch account's details?
  - id: BatchAccount_Create
    intent: Create a Batch account
    question: How do I create a new Batch account?
  - id: BatchAccount_Update
    intent: Update an existing Batch account
    question: Can I change the tags or properties of an existing Batch account?
  - id: BatchAccount_Delete
    intent: Delete a Batch account
    question: How do I delete a Batch account?
  - id: BatchAccount_GetKeys
    intent: Get the shared keys of a Batch account
    question: How do I retrieve the shared access keys for a Batch account?
  - id: BatchAccount_ListOutboundNetworkDependenciesEndpoints
    intent: List outbound network endpoints for a Batch account
    question: Which outbound endpoints must a Batch account's compute nodes reach?
  phrasing_ops: 10
  slug: microsoft-azure-batch-batchaccount-api
- baseURL: https://{account}.{region}.batch.azure.com
  baseurl_source: declared
  description: The DetectorResponses API from Microsoft Azure Batch — 2 operation(s) for detectorresponses.
  name: Microsoft Azure Batch Detector Responses API
  phrasing_intents:
  - id: BatchAccount_ListDetectors
    intent: List available Batch account detectors
    question: Which detectors can I run against my Batch account?
  - id: BatchAccount_GetDetector
    intent: Get a Batch account detector
    question: How do I see the details of one detector on my Batch account?
  phrasing_ops: 2
  slug: microsoft-azure-batch-detectorresponses-api
- baseURL: https://{account}.{region}.batch.azure.com
  baseurl_source: declared
  description: The Job Schedules API from Microsoft Azure Batch — 5 operation(s) for job schedules.
  name: Microsoft Azure Batch Job Schedules API
  phrasing_intents:
  - id: JobSchedules_ListJobSchedules
    intent: List job schedules in an account
    question: Which job schedules are set up in my Azure Batch account?
  - id: JobSchedules_CreateJobSchedule
    intent: Create a job schedule
    question: How do I schedule recurring jobs in Batch?
  - id: JobSchedules_GetJobSchedule
    intent: Get a job schedule
    question: What schedule and job spec does a job schedule use?
  - id: JobSchedules_ReplaceJobSchedule
    intent: Replace a job schedule's properties
    question: How do I fully replace a job schedule's schedule and job spec?
  - id: JobSchedules_UpdateJobSchedule
    intent: Patch a job schedule's properties
    question: Can I change just the schedule of a job schedule without touching the job spec?
  - id: JobSchedules_DeleteJobSchedule
    intent: Delete a job schedule and its jobs
    question: Does deleting a job schedule also delete all the jobs and tasks under it?
  - id: JobSchedules_JobScheduleExists
    intent: Check whether a job schedule exists
    question: Is a particular job schedule in my account?
  - id: JobSchedules_DisableJobSchedule
    intent: Disable a job schedule
    question: How do I stop a job schedule from creating new jobs?
  phrasing_ops: 10
  slug: microsoft-azure-batch-job-schedules-api
- baseURL: https://{account}.{region}.batch.azure.com
  baseurl_source: declared
  description: The Location API from Microsoft Azure Batch — 3 operation(s) for location.
  name: Microsoft Azure Batch Location API
  phrasing_intents:
  - id: Location_CheckNameAvailability
    intent: Check if a Batch account name is available
    question: Is my desired Batch account name still available in a region?
  - id: Location_GetQuotas
    intent: Get Batch service quotas for a region
    question: What are the Batch service quotas for my subscription in a given region?
  - id: Location_ListSupportedVirtualMachineSkus
    intent: List Batch-supported VM sizes for a region
    question: Which virtual machine sizes does Batch support in a region?
  phrasing_ops: 3
  slug: microsoft-azure-batch-location-api
- baseURL: https://{account}.{region}.batch.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeter API from Microsoft Azure Batch — 3 operation(s) for networksecurityperimeter.
  name: Microsoft Azure Batch Network Security Perimeter API
  phrasing_intents:
  - id: NetworkSecurityPerimeter_ListConfigurations
    intent: List network security perimeter configurations
    question: Which network security perimeter configurations exist on my Batch account?
  - id: NetworkSecurityPerimeter_GetConfiguration
    intent: Get a network security perimeter configuration
    question: What are the details of one network security perimeter configuration?
  - id: NetworkSecurityPerimeter_ReconcileConfiguration
    intent: Reconcile a network security perimeter configuration
    question: How do I reconcile a network security perimeter configuration?
  phrasing_ops: 3
  slug: microsoft-azure-batch-networksecurityperimeter-api
- baseURL: https://{account}.{region}.batch.azure.com
  baseurl_source: declared
  description: The Nodes API from Microsoft Azure Batch — 16 operation(s) for nodes.
  name: Microsoft Azure Batch Nodes API
  phrasing_intents:
  - id: Nodes_ListNodes
    intent: List the compute nodes in a pool
    question: Which compute nodes are running in my Batch pool?
  - id: Nodes_GetNode
    intent: Get a compute node's details
    question: What state is a particular compute node in?
  - id: Nodes_DeallocateNode
    intent: Deallocate a compute node
    question: How do I stop a compute node and deallocate it?
  - id: Nodes_DisableNodeScheduling
    intent: Disable task scheduling on a node
    question: Can I stop new tasks from running on a compute node?
  - id: Nodes_EnableNodeScheduling
    intent: Enable task scheduling on a node
    question: How do I start accepting new tasks on a compute node?
  - id: Nodes_ListNodeExtensions
    intent: List extensions on a compute node
    question: What extensions are installed on a compute node?
  - id: Nodes_GetNodeExtension
    intent: Get a compute node extension
    question: What is the status of a specific extension on a compute node?
  - id: Nodes_ListNodeFiles
    intent: List files in a compute node's task directories
    question: Where can I find the output files from tasks on a compute node?
  phrasing_ops: 19
  slug: microsoft-azure-batch-nodes-api
- baseURL: https://{account}.{region}.batch.azure.com
  baseurl_source: declared
  description: The Operations API from Microsoft Azure Batch — 1 operation(s) for operations.
  name: Microsoft Azure Batch Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List Batch resource provider operations
    question: Which operations does the Microsoft.Batch resource provider support?
  phrasing_ops: 1
  slug: microsoft-azure-batch-operations-api
- baseURL: https://{account}.{region}.batch.azure.com
  baseurl_source: declared
  description: The Pool API from Microsoft Azure Batch — 4 operation(s) for pool.
  name: Microsoft Azure Batch Pool API
  phrasing_intents:
  - id: Pool_ListByBatchAccount
    intent: List pools in a Batch account
    question: Which compute pools exist in my Azure Batch account?
  - id: Pool_Get
    intent: Get a Batch pool
    question: What are the current settings of one Batch pool?
  - id: Pool_Create
    intent: Create a Batch pool
    question: How do I create a new compute pool in my Batch account?
  - id: Pool_Update
    intent: Update a Batch pool
    question: Can I change the VM size or auto-scale settings of an existing pool?
  - id: Pool_Delete
    intent: Delete a Batch pool
    question: How do I delete a Batch pool I no longer need?
  - id: Pool_DisableAutoScale
    intent: Disable auto scale on a pool
    question: How do I turn off automatic scaling for a pool?
  - id: Pool_StopResize
    intent: Stop a pool resize operation
    question: How do I halt a pool that is currently resizing?
  phrasing_ops: 7
  slug: microsoft-azure-batch-pool-api
- baseURL: https://{account}.{region}.batch.azure.com
  baseurl_source: declared
  description: The PrivateLinkResource API from Microsoft Azure Batch — 2 operation(s) for privatelinkresource.
  name: Microsoft Azure Batch Private Link Resource API
  phrasing_intents:
  - id: PrivateLinkResource_ListByBatchAccount
    intent: List private link resources for a Batch account
    question: Which private link resources are available in my Batch account?
  - id: PrivateLinkResource_Get
    intent: Get a private link resource in a Batch account
    question: What does a specific private link resource in my Batch account look like?
  phrasing_ops: 2
  slug: microsoft-azure-batch-privatelinkresource-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoint Connection API from Microsoft Azure Batch, for private endpoint connection.
  name: Microsoft Azure Batch Private Endpoint Connection API
  phrasing_intents:
  - id: PrivateEndpointConnection_ListByBatchAccount
    intent: List private endpoint connections on a Batch account
    question: Which private endpoint connections are attached to my Batch account?
  - id: PrivateEndpointConnection_Get
    intent: Get a private endpoint connection on a Batch account
    question: What state is a particular private endpoint connection on my Batch account in?
  - id: PrivateEndpointConnection_Update
    intent: Update a private endpoint connection on a Batch account
    question: Can I change the tags on a private endpoint connection?
  - id: PrivateEndpointConnection_Delete
    intent: Delete a private endpoint connection from a Batch account
    question: How do I detach a private endpoint connection from my Batch account?
  phrasing_ops: 4
  slug: microsoft-azure-batch-private-endpoint-connection-api
artifact_total: 88
collections:
- collection_type: open
  name: Azure Batch Service REST Jobs API
  slug: open-microsoft-azure-batch-jobs-api
- collection_type: open
  name: Azure Batch Service REST Jobs Pools API
  slug: open-microsoft-azure-batch-pools-api
- collection_type: open
  name: Azure Batch Service REST Jobs Tasks API
  slug: open-microsoft-azure-batch-tasks-api
- collection_type: open
  name: Azure Batch Service REST API
  slug: open-microsoft-azure-batch
common:
- group: design
  href: https://artifacts.apis.io/microsoft-azure-batch/rules/microsoft-azure-batch-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-batch-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-batch/json-ld/microsoft-azure-batch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-batch-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-batch/vocabulary/microsoft-azure-batch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-batch-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-batch/errors/microsoft-azure-batch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-batch-problem-types.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-batch/hosts/microsoft-azure-batch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-batch-hosts.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-batch/integrations/microsoft-azure-batch-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/microsoft-azure-batch-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-batch/vendors/microsoft-azure-batch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-batch-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: other
  href: https://artifacts.apis.io/microsoft-azure-batch/capabilities/microsoft-azure-batch-capability-edges.yml
  title: Microsoft Azure Batch Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-batch-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-batch/overlays/microsoft-azure-batch-batch-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-azure-batch-batch-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-batch/overlays/microsoft-azure-batch-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-azure-batch-management-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-batch/security/microsoft-azure-batch-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-azure-batch-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-batch/security/microsoft-azure-batch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-azure-batch-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-batch/agentic-access/microsoft-azure-batch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-batch-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-batch/security/microsoft-azure-batch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-batch-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-batch/authentication/microsoft-azure-batch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-batch-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-batch/scopes/microsoft-azure-batch-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-batch-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/feed/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/batch/
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/rest/api/batchservice/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/batch/quick-create-portal
- group: start
  title: ''
  type: DeveloperPortal
  url: https://azure.microsoft.com/en-us/products/batch
- group: start
  title: ''
  type: SignUp
  url: https://azure.microsoft.com/en-us/free/
- group: build
  href: https://artifacts.apis.io/microsoft-azure-batch/packages/microsoft-azure-batch-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-batch-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-batch/packages/microsoft-azure-batch-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-azure-batch-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-batch/cli/microsoft-azure-batch-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-batch-cli.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-batch/well-known/microsoft-azure-batch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-batch-well-known.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-batch/well-known/microsoft-azure-batch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-batch-security.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-batch/security/microsoft-azure-batch-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/microsoft-azure-batch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-batch/conformance/microsoft-azure-batch-conformance.yml
  title: ''
  type: Compliance
  url: conformance/microsoft-azure-batch-conformance.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-batch/conformance/microsoft-azure-batch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-batch-conformance.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-batch/errors/microsoft-azure-batch-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-batch-error-codes.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-batch/conventions/microsoft-azure-batch-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-batch-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-batch/conventions/microsoft-azure-batch-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/microsoft-azure-batch-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-batch/lifecycle/microsoft-azure-batch-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-batch-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-batch/lifecycle/microsoft-azure-batch-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/microsoft-azure-batch-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-batch/changelog/microsoft-azure-batch-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-azure-batch-changelog.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-batch/rate-limits/microsoft-azure-batch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-batch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-batch/plans/microsoft-azure-batch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-batch-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-batch/data-model/microsoft-azure-batch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-batch-data-model.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-batch/llms/microsoft-azure-batch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-batch-llms.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-batch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-batch/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-batch/finops/microsoft-azure-batch-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-batch-finops.yml
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Azure/azure-rest-api-specs/tree/main/specification/batch
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-batch/terms/microsoft-azure-batch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-azure-batch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-batch/eligibility/microsoft-azure-batch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-azure-batch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-azure-batch/ai-preferences/microsoft-azure-batch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-azure-batch-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-batch/data-license/microsoft-azure-batch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-azure-batch-data-license.yml
created: '2026-03-13'
description: 'Azure Batch is Microsoft’s managed job-scheduling and cluster-management service for large-scale parallel and high-performance computing workloads. You describe pools of virtual machines, jobs and tasks through a REST API; Batch allocates the compute, schedules the work across it, retries failures, and scales the pool up and down against a formula you supply. Microsoft publishes two machine-readable contracts for it in the open azure-rest-api-specs repository: a 72-operation data plane per Batch account, and a 42-operation Azure Resource Manager control plane for the accounts themselves. There is no charge for Batch; you pay for the virtual machines, storage and networking the pools consume, with Spot VMs as the discount lever. Authentication is Microsoft Entra ID OAuth 2.0 (or a legacy shared key), and effective permission comes from Azure RBAC rather than from OAuth scopes.'
finops:
- has_sources: true
  method: derived
  name: Microsoft Azure Batch Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-azure-batch-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-azure-batch.png
json_schemas:
- name: ActivateApplicationPackageParameters
  property_count: 1
  slug: microsoft-azure-batch-activate-application-package-parameters
- name: ApplicationPackage
  property_count: 3
  slug: microsoft-azure-batch-application-package
- name: Application
  property_count: 3
  slug: microsoft-azure-batch-application
- name: BatchAccountCreateParameters
  property_count: 4
  slug: microsoft-azure-batch-batch-account-create-parameters
- name: BatchAccountKeys
  property_count: 3
  slug: microsoft-azure-batch-batch-account-keys
- name: BatchAccountListResult
  property_count: 2
  slug: microsoft-azure-batch-batch-account-list-result
- name: BatchAccount
  property_count: 2
  slug: microsoft-azure-batch-batch-account
- name: BatchAccountUpdateParameters
  property_count: 3
  slug: microsoft-azure-batch-batch-account-update-parameters
- name: BatchApplicationListResult
  property_count: 2
  slug: microsoft-azure-batch-batch-application-list-result
- name: BatchApplication
  property_count: 3
  slug: microsoft-azure-batch-batch-application
- name: BatchJobCreateOptions
  property_count: 16
  slug: microsoft-azure-batch-batch-job-create-options
- name: BatchJobListResult
  property_count: 2
  slug: microsoft-azure-batch-batch-job-list-result
- name: BatchJobPreparationAndReleaseTaskStatusListResult
  property_count: 2
  slug: microsoft-azure-batch-batch-job-preparation-and-release-task-status-list-result
- name: BatchJobScheduleCreateOptions
  property_count: 5
  slug: microsoft-azure-batch-batch-job-schedule-create-options
- name: BatchJobScheduleListResult
  property_count: 2
  slug: microsoft-azure-batch-batch-job-schedule-list-result
- name: BatchJobSchedule
  property_count: 15
  slug: microsoft-azure-batch-batch-job-schedule
- name: BatchJobScheduleUpdateOptions
  property_count: 3
  slug: microsoft-azure-batch-batch-job-schedule-update-options
- name: BatchJob
  property_count: 26
  slug: microsoft-azure-batch-batch-job
- name: BatchJobUpdateOptions
  property_count: 8
  slug: microsoft-azure-batch-batch-job-update-options
- name: BatchLocationQuota
  property_count: 1
  slug: microsoft-azure-batch-batch-location-quota
- name: BatchNodeFileListResult
  property_count: 2
  slug: microsoft-azure-batch-batch-node-file-list-result
- name: BatchNodeRemoteLoginSettings
  property_count: 4
  slug: microsoft-azure-batch-batch-node-remote-login-settings
- name: BatchNode
  property_count: 23
  slug: microsoft-azure-batch-batch-node
- name: BatchNodeUserCreateOptions
  property_count: 5
  slug: microsoft-azure-batch-batch-node-user-create-options
- name: BatchNodeUserUpdateOptions
  property_count: 3
  slug: microsoft-azure-batch-batch-node-user-update-options
- name: BatchPoolCreateOptions
  property_count: 20
  slug: microsoft-azure-batch-batch-pool-create-options
- name: BatchPoolEnableAutoScaleOptions
  property_count: 2
  slug: microsoft-azure-batch-batch-pool-enable-auto-scale-options
- name: BatchPoolReplaceOptions
  property_count: 3
  slug: microsoft-azure-batch-batch-pool-replace-options
- name: BatchPoolResizeOptions
  property_count: 4
  slug: microsoft-azure-batch-batch-pool-resize-options
- name: BatchPool
  property_count: 34
  slug: microsoft-azure-batch-batch-pool
- name: BatchPoolUpdateOptions
  property_count: 13
  slug: microsoft-azure-batch-batch-pool-update-options
- name: BatchTaskCountsResult
  property_count: 2
  slug: microsoft-azure-batch-batch-task-counts-result
- name: BatchTaskCreateOptions
  property_count: 15
  slug: microsoft-azure-batch-batch-task-create-options
- name: BatchTaskGroup
  property_count: 1
  slug: microsoft-azure-batch-batch-task-group
- name: BatchTaskListResult
  property_count: 2
  slug: microsoft-azure-batch-batch-task-list-result
- name: BatchTaskListSubtasksResult
  property_count: 2
  slug: microsoft-azure-batch-batch-task-list-subtasks-result
- name: BatchTask
  property_count: 26
  slug: microsoft-azure-batch-batch-task
- name: CheckNameAvailabilityParameters
  property_count: 2
  slug: microsoft-azure-batch-check-name-availability-parameters
- name: CheckNameAvailabilityResult
  property_count: 3
  slug: microsoft-azure-batch-check-name-availability-result
- name: DetectorListResult
  property_count: 2
  slug: microsoft-azure-batch-detector-list-result
- name: DetectorResponse
  property_count: 3
  slug: microsoft-azure-batch-detector-response
- name: ListApplicationPackagesResult
  property_count: 2
  slug: microsoft-azure-batch-list-application-packages-result
- name: ListApplicationsResult
  property_count: 2
  slug: microsoft-azure-batch-list-applications-result
- name: ListPoolsResult
  property_count: 2
  slug: microsoft-azure-batch-list-pools-result
- name: ListPrivateEndpointConnectionsResult
  property_count: 2
  slug: microsoft-azure-batch-list-private-endpoint-connections-result
- name: ListPrivateLinkResourcesResult
  property_count: 2
  slug: microsoft-azure-batch-list-private-link-resources-result
- name: NetworkSecurityPerimeterConfigurationListResult
  property_count: 2
  slug: microsoft-azure-batch-network-security-perimeter-configuration-list-result
- name: Result of the request to list REST API operations. It contains a list of operations and a URL nextLink to get the next set of results.
  property_count: 2
  slug: microsoft-azure-batch-operation-list-result
- name: OutboundEnvironmentEndpointCollection
  property_count: 2
  slug: microsoft-azure-batch-outbound-environment-endpoint-collection
- name: Pool
  property_count: 4
  slug: microsoft-azure-batch-pool
- name: PrivateEndpointConnection
  property_count: 3
  slug: microsoft-azure-batch-private-endpoint-connection
- name: PrivateLinkResource
  property_count: 3
  slug: microsoft-azure-batch-private-link-resource
- name: SupportedSkusResult
  property_count: 2
  slug: microsoft-azure-batch-supported-skus-result
- name: UploadBatchServiceLogsOptions
  property_count: 4
  slug: microsoft-azure-batch-upload-batch-service-logs-options
- name: UploadBatchServiceLogsResult
  property_count: 2
  slug: microsoft-azure-batch-upload-batch-service-logs-result
jsonld:
- class_count: 120
  name: Microsoft Azure Batch Context
  property_count: 215
  slug: microsoft-azure-batch-context
layout: provider
modified: '2026-09-17'
name: Microsoft Azure Batch
nav: Providers
network: true
overview: 'Microsoft Azure Batch publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including microsoft-azure-batch Jobs API, microsoft-azure-batch Pools API, microsoft-azure-batch Tasks API, and 13 more. Tagged areas include Batch, Compute, Job Scheduling, High Performance Computing, and Cloud.


  The Microsoft Azure Batch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Microsoft Azure Batch''s developer surface includes authentication, developer portal, pricing, support, engineering blog, documentation, API reference, and 50 more developer resources.'
plans:
- name: Microsoft Azure Batch Plans Pricing
  plan_count: 0
  slug: microsoft-azure-batch-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 11
  name: Microsoft Azure Batch Rate Limits
  slug: microsoft-azure-batch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Microsoft Azure Batch API Rules
  rule_count: 58
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 6
  slug: microsoft-azure-batch-rules
scopes:
- name: Microsoft Azure Batch Scopes
  scope_count: 2
  slug: microsoft-azure-batch-scopes
  summary_line: 2 scopes · implicit
score:
  band: exemplar
  composite: 70.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.92
  coverage:
    artifact_dirs: 44
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 66.9
    developer_ergonomics: 73.8
    discoverability: 91.1
    operational_transparency: 78.6
  previous_composite: 70.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 64.7
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/microsoft-azure-batch/microsoft-azure-batch-2026-06-20T185401.png
security:
- kind: authentication
  name: Microsoft Azure Batch Authentication
  slug: microsoft-azure-batch-authentication
  summary_line: oauth2/shared-key · 3 schemes
- kind: domain-security
  name: Microsoft Azure Batch Domain Security
  slug: microsoft-azure-batch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Azure Batch Vulnerability Disclosure
  slug: microsoft-azure-batch-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Azure Batch Trust Center
  slug: microsoft-azure-batch-trust-center
  summary_line: GDPR
skill_count: 2
skills:
- name: microsoft-azure-batch-run-a-batch-workload
  slug: microsoft-azure-batch-run-a-batch-workload
  url: https://artifacts.apis.io/microsoft-azure-batch/skills/microsoft-azure-batch-run-a-batch-workload.md
- name: microsoft-azure-batch-scale-and-schedule
  slug: microsoft-azure-batch-scale-and-schedule
  url: https://artifacts.apis.io/microsoft-azure-batch/skills/microsoft-azure-batch-scale-and-schedule.md
slug: microsoft-azure-batch
tags:
- Batch
- Compute
- Job Scheduling
- High Performance Computing
- Cloud
- Microsoft
- Microsoft Azure
- Parallel Processing
- Scheduling
- Infrastructure
website: https://www.microsoft.com/
---
