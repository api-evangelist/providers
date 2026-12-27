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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 824
  human_in_the_loop: 31
  name: DataRobot Agentic Access
  operation_count: 1761
  slug: datarobot-agentic-access
  summary_line: 1761 operations · 824 acting · 31 human-in-the-loop
api_count: 1
apis:
- description: DataRobot's public REST API (v2) for projects, modeling, predictions, deployments, MLOps monitoring, governance, and agentic workflows. Personal API keys are sent as bearer tokens against regional bas
  name: DataRobot REST API v2
  slug: datarobot-rest-api-v2
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The DataRobot API API from DataRobot — 2 operation(s) for datarobot api.
  name: DataRobot DataRobot API
  phrasing_intents:
  - id: get
    intent: Get the root of the DataRobot API
    question: What does the root of the DataRobot API return?
  - id: get_api_v2
    intent: Get the API v2 root
    question: What does the v2 API root return?
  phrasing_ops: 2
  slug: datarobot-datarobot-api-api
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The Datarobot Oss API from DataRobot — 2 operation(s) for datarobot oss.
  name: DataRobot Datarobot Oss API
  phrasing_intents:
  - id: get_datarobot_oss_cli_main_install_sh
    intent: Download the OSS CLI install script
    question: Where do I get the main install script for the Datarobot OSS CLI?
  - id: get_datarobot_oss_cli_releases_latest_download_downloadid
    intent: Download the latest OSS CLI release
    question: How do I download the latest OSS CLI release for my platform?
  phrasing_ops: 2
  slug: datarobot-datarobot-oss-api
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The Homebrew API from DataRobot — 1 operation(s) for homebrew.
  name: DataRobot Homebrew API
  phrasing_intents:
  - id: get_Homebrew_install_HEAD_install_sh
    intent: Download the Homebrew install script
    question: Where do I get the Homebrew install script?
  phrasing_ops: 1
  slug: datarobot-homebrew-api
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The Info API from DataRobot — 1 operation(s) for info.
  name: DataRobot Info API
  phrasing_intents:
  - id: get_api_info
    intent: Get the API info endpoint
    question: What does the API info endpoint return?
  phrasing_ops: 1
  slug: datarobot-info-api
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The Install API from DataRobot — 2 operation(s) for install.
  name: DataRobot Install API
  phrasing_intents:
  - id: get_install
    intent: Get the install status
    question: Is the DataRobot install in progress?
  - id: get_install_sh
    intent: Download the install script
    question: Where do I get the install script?
  phrasing_ops: 2
  slug: datarobot-install-api
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The Mcp API from DataRobot — 1 operation(s) for mcp.
  name: DataRobot MCP API
  phrasing_intents:
  - id: get_mcp
    intent: Check the MCP server
    question: Is the MCP server up and responding?
  phrasing_ops: 1
  slug: datarobot-mcp-api
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The Memory API from DataRobot — 1 operation(s) for memory.
  name: DataRobot Memory API
  phrasing_intents:
  - id: patch_api_v2_memory_memoryspaceid_sessions_sessionid
    intent: Update a memory session's lifecycle strategies
    question: How do I change when a memory session is deleted or archived?
  phrasing_ops: 1
  slug: datarobot-memory-api
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The Oauth2 API from DataRobot — 2 operation(s) for oauth2.
  name: DataRobot Oauth2 API
  phrasing_intents:
  - id: post_oauth2_token
    intent: Exchange an IdP token for a DataRobot access token
    question: How do I get a short-lived DataRobot access token from my identity provider's token?
  - id: post_oauth2_token_organizationid
    intent: Obtain an OAuth2 token for an organization
    question: How do I get an access token for an organization with OAuth2?
  phrasing_ops: 2
  slug: datarobot-oauth2-api
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The Projects API from DataRobot — 1 operation(s) for projects.
  name: DataRobot Projects API
  phrasing_intents:
  - id: get_api_v2_projects
    intent: List projects
    question: Which AI projects do I have?
  - id: post_api_v2_projects
    intent: Create a project from a file
    question: How do I create a project from a file I upload?
  - id: deletedProjects_list
    intent: List soft-deleted projects
    question: Which projects were deleted but not yet permanently removed?
  - id: deletedProjects_patch
    intent: Recover a soft-deleted project
    question: How do I undelete a project I soft-deleted?
  - id: deletedProjectsCount_list
    intent: Count soft-deleted projects
    question: How many projects have been soft-deleted?
  - id: hdfsProjects_create
    intent: Create a project from an HDFS file
    question: How do I create a project from a file on HDFS?
  - id: projectCleanupJobs_list
    intent: Check scheduled project permadelete jobs
    question: Which projects are scheduled for permanent deletion?
  - id: projectCleanupJobs_create
    intent: Schedule projects for permanent deletion
    question: How do I permanently delete projects that were soft-deleted?
  phrasing_ops: 46
  slug: datarobot-projects-api
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The Registereddeployments API from DataRobot — 2 operation(s) for registereddeployments.
  name: DataRobot Registereddeployments API
  phrasing_intents:
  - id: get_registeredDeployments
    intent: List registered deployments
    question: Which DataRobot deployments are registered for MCP tool discovery?
  - id: delete_registeredDeployments_deploymentId
    intent: Unregister a deployment
    question: How do I unregister a deployment so MCP stops discovering it?
  - id: put_registeredDeployments_deploymentId
    intent: Register a deployment for MCP discovery
    question: How do I register a DataRobot deployment so MCP can discover it?
  phrasing_ops: 3
  slug: datarobot-registereddeployments-api
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The Uv API from DataRobot — 1 operation(s) for uv.
  name: DataRobot Uv API
  phrasing_intents:
  - id: get_uv_install_sh
    intent: Download the uv install script
    question: Where do I get the install script for uv?
  phrasing_ops: 1
  slug: datarobot-uv-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to discover agents registered within the platform and manage agent cards.
  name: DataRobot Agent Cards API
  phrasing_intents:
  - id: agentCards_list
    intent: List agent cards in the tenant
    question: Which agent cards have I registered?
  - id: deploymentsAgentCard_deleteMany
    intent: Delete an agent card from an external deployment
    question: Can I remove the agent card from an external deployment?
  - id: deploymentsAgentCard_list
    intent: Get the agent card for an agent deployment
    question: What agent card did my agent deployment register?
  - id: deploymentsAgentCard_putMany
    intent: Upload an agent card for an external deployment
    question: How do I upload an agent card for an external agent deployment?
  phrasing_ops: 4
  slug: datarobot-agent-cards-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Endpoints for managing agentic memory spaces, sessions, and events.
  name: DataRobot Agentic Memory API
  phrasing_intents:
  - id: list_memory_spaces__get
    intent: List my memory spaces
    question: Which memory spaces have I created or been shared with?
  - id: create_memory_space_new__post
    intent: Create a memory space
    question: How do I create a new memory space for my agents?
  - id: delete_memory_space__memory_space_id___delete
    intent: Delete a memory space
    question: How do I delete a memory space I no longer need?
  - id: get_memory_space__memory_space_id___get
    intent: Get a memory space
    question: What are the details of one memory space?
  - id: update_memory_space__memory_space_id___patch
    intent: Update a memory space
    question: Can I change the description or LLM model on an existing memory space?
  - id: list_sessions__memory_space_id__sessions__get
    intent: List sessions in a memory space
    question: What sessions are recorded in a memory space?
  - id: create_session__memory_space_id__sessions__post
    intent: Create a session in a memory space
    question: How do I start a new session in a memory space?
  - id: delete_session__memory_space_id__sessions__session_id___delete
    intent: Delete a session in a memory space
    question: How do I delete a session from a memory space?
  phrasing_ops: 31
  slug: datarobot-agentic-memory-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The following endpoints outline how to manage agents.
  name: DataRobot Agents API
  phrasing_intents:
  - id: from_custom_model_chat_agents_fromCustomModel__customModelId__chat__post
    intent: Chat with an agent built on a custom model
    question: How do I send messages to an agent trained on my own custom model?
  - id: get_chat_response_agents_fromCustomModel__customModelId__chat__chatCompletionId___get
    intent: Get a chat response from a custom-model agent
    question: Did the agent reply to my chat request?
  - id: list_search_study_syftrSearch__get
    intent: List agentic search studies
    question: What agentic search studies have I run?
  - id: run_agentic_search_syftrSearch__post
    intent: Run an agentic search
    question: How do I run an agentic search over my data?
  - id: delete_search_study_syftrSearch__searchStudyId___delete
    intent: Delete an SYFT search study
    question: How do I remove an SYFT search study I no longer need?
  - id: get_search_study_syftrSearch__searchStudyId___get
    intent: Get an agentic search study
    question: What objectives and results did one agentic search study have?
  - id: edit_search_study_syftrSearch__searchStudyId___patch
    intent: Rename an agentic search study
    question: Can I rename an agentic search study?
  phrasing_ops: 7
  slug: datarobot-agents-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The following endpoints outline how to manage AI robustness tests.
  name: DataRobot AI Robustness Tests API
  phrasing_intents:
  - id: create_cost_metric_configuration_costMetricConfigurations__post
    intent: Create a cost metric configuration for a playground
    question: How do I set up cost metrics for a playground?
  - id: delete_cost_metric_configuration_costMetricConfigurations__costMetricConfigurationId___delete
    intent: Delete a cost metric configuration
    question: How do I remove a cost metric configuration?
  - id: get_cost_metric_configuration_costMetricConfigurations__costMetricConfigurationId___get
    intent: Get a cost metric configuration
    question: What cost metrics are configured for a playground?
  - id: update_cost_metric_configuration_costMetricConfigurations__costMetricConfigurationId___patch
    intent: Edit a LLM cost metric configuration
    question: How do I change the LLM cost settings for a test run?
  - id: list_evaluation_dataset_configuration_evaluationDatasetConfigurations__get
    intent: List evaluation dataset configurations
    question: Which evaluation datasets are set up for a playground and use case?
  - id: create_evaluation_dataset_configuration_evaluationDatasetConfigurations__post
    intent: Create an evaluation dataset configuration
    question: How do I set up an evaluation dataset for a playground?
  - id: delete_evaluation_dataset_configuration_evaluationDatasetConfigurations__evaluationDatasetConfigurationId___delete
    intent: Delete an evaluation dataset configuration
    question: How do I remove an evaluation dataset configuration?
  - id: get_evaluation_dataset_configuration_evaluationDatasetConfigurations__evaluationDatasetConfigurationId___get
    intent: Get an evaluation dataset configuration
    question: What prompt and response columns does an evaluation dataset use?
  phrasing_ops: 40
  slug: datarobot-ai-robustness-tests-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use analytics endpoints to retrieve and audit and event logs.
  name: DataRobot Analytics API
  phrasing_intents:
  - id: activityEventDescriptions_list
    intent: List user activity event descriptions
    question: What do the different user activity event codes mean?
  - id: eventLogs_list
    intent: List audit log records
    question: Who created a project or uploaded a dataset in my organization?
  - id: eventLogsEvents_list
    intent: List deprecated audit event types
    question: Which audit event types are deprecated?
  - id: eventLogsPredictionUsage_list
    intent: List prediction usage data
    question: How many predictions has a user made over a time range?
  - id: eventLogs_retrieve
    intent: Get an audit log record
    question: What exactly happened in a specific audit log record?
  - id: usageDataExports_create
    intent: Request a customer usage data artifact
    question: Can I export customer usage data for a time range?
  - id: usageDataExportsSupportedEvents_list
    intent: List supported audit events for exports
    question: Which audit events can I filter a usage data export on?
  - id: usageDataExports_retrieve
    intent: Download a prepared usage data artifact
    question: Where do I download the usage data artifact after it's ready?
  phrasing_ops: 11
  slug: datarobot-analytics-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage application templates.
  name: DataRobot Application Templates API
  phrasing_intents:
  - id: applicationTemplates_list
    intent: List my application templates
    question: Which application templates do I have access to?
  - id: applicationTemplates_create
    intent: Create an application template
    question: How do I create a new application template from a repository?
  - id: applicationTemplates_delete
    intent: Delete an application template
    question: How do I delete an application template I no longer use?
  - id: applicationTemplates_patch
    intent: Update an application template
    question: Can I rename an existing application template?
  - id: applicationTemplatesClone_create
    intent: Clone an application template into a codespace
    question: How do I open an application template in a codespace?
  - id: applicationTemplatesMedia_deleteMany
    intent: Delete an application template's image
    question: How do I remove the image from an application template?
  - id: applicationTemplatesMedia_list
    intent: Get an application template's image
    question: What image is shown for an application template?
  - id: applicationTemplatesMedia_create
    intent: Upload an image for an application template
    question: How do I upload a logo image for an application template?
  phrasing_ops: 9
  slug: datarobot-application-templates-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: This page describes the endpoints for enacting workflow requirements to ensure quality and comply with regulatory obligations. When you create a new or change an existing deployment, if the approval w
  name: DataRobot Approval Workflows API
  phrasing_intents:
  - id: approvalPolicies_list
    intent: List approval policies
    question: Which approval policies exist for a given entity type?
  - id: approvalPolicies_create
    intent: Create an approval policy
    question: How do I require approval for changes to a deployment?
  - id: approvalPolicies_delete
    intent: Delete an approval policy
    question: How do I remove an approval policy?
  - id: approvalPolicies_retrieve
    intent: Get an approval policy
    question: What trigger and review requirements does a given approval policy have?
  - id: approvalPolicies_put
    intent: Update an approval policy
    question: Can I change the trigger on an existing approval policy?
  - id: approvalPoliciesShareableChangeRequests_list
    intent: List change requests eligible for a policy
    question: Which change requests can be submitted under a given approval policy?
  - id: approvalPolicyMatch_list
    intent: Find the policy that matches an entity change
    question: Which approval policy applies to a change on a deployment?
  - id: approvalPolicyTriggers_list
    intent: List available approval policy triggers
    question: What triggers can I use when creating an approval policy?
  phrasing_ops: 21
  slug: datarobot-approval-workflows-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Manage artifact definitions and container specifications.
  name: DataRobot Artifacts API
  phrasing_intents:
  - id: listArtifactRepositories
    intent: List artifact repositories
    question: Which artifact repositories hold my deployed models?
  - id: deleteArtifactRepository
    intent: Delete an artifact repository
    question: Can I delete an artifact repository and everything in it?
  - id: getArtifactRepository
    intent: Get an artifact repository
    question: What type and tags does one artifact repository have?
  - id: listArtifactRepositorySharedRoles
    intent: List roles shared on a repository
    question: Who has access to an artifact repository?
  - id: updateArtifactRepositorySharedRoles
    intent: Replace roles shared on a repository
    question: Can I replace the roles shared on an artifact repository?
  - id: listArtifacts
    intent: List artifacts across repositories
    question: Which artifacts can I see across all repositories?
  - id: createArtifact
    intent: Create a draft artifact
    question: How do I create a new artifact from a container spec?
  - id: deleteArtifact
    intent: Delete an artifact
    question: Can I delete an artifact that's locked or has protons?
  phrasing_ops: 16
  slug: datarobot-artifacts-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to generate predictions for a project.
  name: DataRobot Batch Predictions API
  phrasing_intents:
  - id: batchJobs_list
    intent: List batch prediction jobs
    question: Which batch prediction jobs have failed?
  - id: batchJobsFromJobDefinition_create
    intent: Launch a batch job from a job definition
    question: How do I run a batch prediction from a saved job definition?
  - id: batchJobs_delete
    intent: Cancel a batch job
    question: How do I cancel a batch job that is still running?
  - id: batchJobs_retrieve
    intent: Get a batch job by ID
    question: What is the status of a batch job I already submitted?
  - id: batchJobsCsvUpload_putMany
    intent: Stream CSV data to a batch job
    question: How do I upload a large CSV file to a batch job in parts?
  - id: batchJobsDownload_list
    intent: Download a batch job's scored output
    question: Where do I download the scored predictions from a batch job?
  - id: batchPredictionJobDefinitions_list
    intent: List batch prediction job definitions
    question: What batch prediction job definitions are available?
  - id: batchPredictionJobDefinitions_create
    intent: Create a batch prediction job definition
    question: How do I create a reusable batch prediction job definition?
  phrasing_ops: 50
  slug: datarobot-batch-predictions-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: This page outlines DataRobot's endpoints for blueprints, a graphical representation of the many steps involved in transforming input predictors and targets into a model.
  name: DataRobot Blueprints API
  phrasing_intents:
  - id: customTasks_list
    intent: List custom tasks
    question: Which custom tasks have I created?
  - id: customTasks_create
    intent: Create a custom task
    question: How do I create a custom task that runs in a specific language?
  - id: customTasksFromCustomTask_create
    intent: Clone a custom task
    question: Can I copy a custom task and its files to a new task?
  - id: customTasks_delete
    intent: Delete a custom task
    question: Can I delete a custom task that is still deployed?
  - id: customTasks_retrieve
    intent: Get a custom task
    question: What metadata is stored for one of my custom tasks?
  - id: customTasks_patch
    intent: Update a custom task's metadata
    question: Can I rename an existing custom task?
  - id: customTasksAccessControl_list
    intent: List users with access to a custom task
    question: Who has access to my custom task?
  - id: customTasksAccessControl_patchMany
    intent: Grant or change access on a custom task
    question: Can I share a custom task with other users?
  phrasing_ops: 59
  slug: datarobot-blueprints-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: DataRobot automates many critical compliance tasks associated with developing a model and, by doing so, decreases the time-to-deployment in highly regulated industries. You can generate, for each mode
  name: DataRobot Compliance Documentation API
  phrasing_intents:
  - id: automatedDocumentOptions_list
    intent: List available automated document types
    question: Which automated document types and locales can I generate with my account?
  - id: automatedDocuments_list
    intent: List generated automated documents
    question: Which automated documents have I generated before?
  - id: automatedDocuments_create
    intent: Request generation of an automated document
    question: How do I generate a Model Compliance report for a custom model?
  - id: automatedDocuments_delete
    intent: Delete an automated document
    question: How do I delete an automated document I no longer need?
  - id: automatedDocuments_retrieve
    intent: Download a generated automated document
    question: How do I download a Model Compliance report I already generated?
  - id: complianceDocTemplates_list
    intent: List custom compliance documentation templates
    question: Which custom compliance documentation templates have I saved?
  - id: complianceDocTemplates_create
    intent: Create a custom compliance documentation template
    question: How do I build a custom compliance template with my own sections?
  - id: complianceDocTemplatesDefault_list
    intent: Get the default compliance template
    question: What does the default compliance template look like for my project type?
  phrasing_ops: 15
  slug: datarobot-compliance-documentation-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The following endpoints outline how to manage user credentials.
  name: DataRobot Credentials API
  phrasing_intents:
  - id: credentials_list
    intent: List stored credentials
    question: Which sets of credentials have I stored?
  - id: credentials_create
    intent: Store a new set of credentials
    question: How do I store a new API key or password for a data connection?
  - id: credentialsAssociations_listForObject
    intent: List credentials used by an object
    question: Which credentials are associated with a given data connection?
  - id: credentials_delete
    intent: Delete a stored credential set
    question: How do I delete a credential set I no longer use?
  - id: credentials_retrieve
    intent: Get a stored credential set
    question: How do I look up the stored credentials by ID?
  - id: credentials_patch
    intent: Update stored credentials
    question: How do I rotate the API token on a credential set?
  - id: credentialsAssociations_listForCredential
    intent: List objects using a credential
    question: Which data connections use a given credential set?
  - id: credentialsAssociations_patchMany
    intent: Add or remove objects from a credential
    question: How do I attach a credential to several new data connections at once?
  phrasing_ops: 9
  slug: datarobot-credentials-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage custom applications.
  name: DataRobot Custom Applications API
  phrasing_intents:
  - id: customApplicationSources_list
    intent: List custom application sources
    question: Which custom application sources have I created?
  - id: customApplicationSources_create
    intent: Create a custom application source
    question: How do I create a custom application source from scratch?
  - id: customApplicationSourcesFromCustomTemplate_create
    intent: Create a custom application source from a template
    question: Can I build a custom application source from an existing template?
  - id: customApplicationSources_delete
    intent: Delete a custom application source
    question: How do I delete a custom application source I no longer use?
  - id: customApplicationSources_retrieve
    intent: Get a custom application source
    question: How do I look up one custom application source by its ID?
  - id: customApplicationSources_patch
    intent: Rename a custom application source
    question: Can I rename an existing custom application source?
  - id: customApplicationSourcesSharedRoles_list
    intent: List who has access to a custom app source
    question: Who has access to a particular custom application source?
  - id: customApplicationSourcesSharedRoles_patchMany
    intent: Share a custom application source
    question: How do I share a custom application source with a user or group?
  phrasing_ops: 36
  slug: datarobot-custom-applications-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: 'Use the endpoints described below to manage custom jobs. Use custom jobs to implement automation (for example, custom tests) for your models and deployments. Each job serves as an automated workload, '
  name: DataRobot Custom Jobs API
  phrasing_intents:
  - id: customJobLimits_list
    intent: List custom job limits
    question: What custom job limits apply to my account?
  - id: customJobs_list
    intent: List custom jobs
    question: Which custom jobs have I created?
  - id: customJobs_create
    intent: Create a custom job
    question: How do I create a custom job from my own code?
  - id: customJobsFromGalleryTemplate_create
    intent: Create a custom job from a template
    question: Can I create a custom job from a template in the gallery?
  - id: customJobs_delete
    intent: Delete a custom job
    question: How do I delete a custom job I no longer need?
  - id: customJobs_retrieve
    intent: Get a custom job
    question: How do I view the details of one custom job?
  - id: customJobs_patch
    intent: Update a custom job
    question: Can I change the entry point file of an existing custom job?
  - id: customJobsItems_retrieve
    intent: Get a file inside a custom job
    question: How do I read the content of one file inside a custom job?
  phrasing_ops: 20
  slug: datarobot-custom-jobs-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Assemble, test and deploy your own custom model with a custom environment.
  name: DataRobot Custom Models API
  phrasing_intents:
  - id: customInferenceImagesFeatureImpact_list
    intent: Get feature impact for a custom inference model image
    question: How do I see which features drive predictions in a custom inference model image?
  - id: customInferenceImagesFeatureImpact_create
    intent: Queue feature impact for a custom inference model image
    question: How do I calculate feature impact for a custom inference model image?
  - id: customModelLimits_list
    intent: Get custom model resource limits
    question: What are my custom model memory and CPU limits?
  - id: customModelTests_list
    intent: List custom model tests
    question: Which tests have I run against a custom inference model?
  - id: customModelTests_create
    intent: Test a custom inference model
    question: How do I test that my custom inference model can make predictions?
  - id: customModelTests_delete
    intent: Cancel a custom model test
    question: How do I cancel a custom model test that is still running?
  - id: customModelTests_retrieve
    intent: Get a custom model test result
    question: Did my custom model test pass?
  - id: customModelTestsLog_list
    intent: Get the logs of a custom model test
    question: Where can I read the logs from a custom model test?
  phrasing_ops: 59
  slug: datarobot-custom-models-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage custom scoring metrics.
  name: DataRobot Custom Scoring Metrics API
  phrasing_intents:
  - id: customScoringMetrics_list
    intent: List custom scoring metrics
    question: Which custom scoring metrics have I defined for my target type?
  - id: customScoringMetrics_create
    intent: Create a custom scoring metric
    question: How do I define a custom scoring metric for my own target type?
  - id: customScoringMetrics_delete
    intent: Archive a custom scoring metric
    question: How do I archive a custom scoring metric I no longer use?
  - id: customScoringMetrics_retrieve
    intent: Get a custom scoring metric
    question: What is the description of one custom scoring metric?
  - id: customScoringMetrics_patch
    intent: Update a custom scoring metric
    question: Can I rename or retag an existing custom scoring metric?
  - id: customScoringMetricsVersions_list
    intent: List versions of a custom scoring metric
    question: What versions exist for a custom scoring metric?
  - id: customScoringMetricsVersions_create
    intent: Upload a new version of a custom metric
    question: How do I add a new version of a custom scoring metric?
  - id: customScoringMetricsVersions_delete
    intent: Delete a custom scoring metric version
    question: How do I remove an old version of a custom scoring metric?
  phrasing_ops: 10
  slug: datarobot-custom-scoring-metrics-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: This page outlines how to integrate with a variety of enterprise databases, using a 'self-service' JDBC platform.
  name: DataRobot Data Connectivity API
  phrasing_intents:
  - id: aclConnections_list
    intent: List ACL management connections
    question: Which data stores have ACL management connections defined?
  - id: aclConnections_putMany
    intent: Set a data store as ACL management
    question: How do I make a data store the ACL management connection?
  - id: aclConnections_delete
    intent: Deactivate an ACL management connection
    question: How do I stop using a data store as the ACL management connection?
  - id: dataStages_create
    intent: Create a data stage for file upload
    question: How do I start uploading a large file in parts?
  - id: dataStagesFinalize_create
    intent: Finalize a data stage
    question: How do I finish uploading a file and finalize its data stage?
  - id: dataStagesParts_put
    intent: Upload a part of a data stage
    question: How do I upload one part of a large file to a data stage?
  - id: externalDataDriverFile_create
    intent: Upload a JDBC driver JAR
    question: How do I upload a JDBC driver for a database?
  - id: externalDataDrivers_list
    intent: List external data drivers
    question: Which JDBC and database drivers do I have access to?
  phrasing_ops: 46
  slug: datarobot-data-connectivity-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage data exports and tracing.
  name: DataRobot Data Exports And Tracing API
  phrasing_intents:
  - id: otelStats_list
    intent: Get OpenTelemetry statistics
    question: How do I see OpenTelemetry stats for a service?
  - id: otelTraces_create
    intent: Search OpenTelemetry traces
    question: How do I find OpenTelemetry traces that took longer than a certain time?
  - id: otelLogs_deleteMany
    intent: Delete OpenTelemetry logs for an entity
    question: How do I clear OpenTelemetry logs for a model or deployment?
  - id: otelLogs_list
    intent: Get OpenTelemetry logs for an entity
    question: How do I read the OpenTelemetry logs for a model or deployment?
  - id: otelLogsPodInfo_list
    intent: List pods and containers from OpenTelemetry logs
    question: Which pods and containers did OpenTelemetry logs report for a model?
  - id: otelMetrics_deleteMany
    intent: Delete OpenTelemetry metrics for an entity
    question: How do I clear OpenTelemetry metrics for a model or deployment?
  - id: otelMetricsAutocollectedValues_list
    intent: Get aggregated auto-collected OTel metrics
    question: What aggregated values do the metrics DataRobot auto-collect for a model?
  - id: otelMetricsConfigs_list
    intent: List OpenTelemetry metric configs for an entity
    question: Which OpenTelemetry metrics are collected for a model or deployment?
  phrasing_ops: 28
  slug: datarobot-data-exports-and-tracing-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: 'Read below to learn about DataRobot''s endpoints for managing data, including topics such as the Data Registry, datasets, feature lists, and blueprints. Reference the Glossary and UI documentation for '
  name: DataRobot Data Registry API
  slug: datarobot-data-registry-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: This page outlines the operations and endpoints for data wrangling (preparation).
  name: DataRobot Data Wrangling API
  phrasing_intents:
  - id: recipes_list
    intent: List wrangling recipes
    question: Which wrangling recipes are available to me?
  - id: recipesFromDataStore_create
    intent: Create a recipe from a data store
    question: How do I create a wrangling recipe from a data store?
  - id: recipesFromDataset_create
    intent: Create a recipe from a dataset
    question: Can I create a wrangling recipe from an existing dataset?
  - id: recipesFromRecipe_create
    intent: Clone a wrangling recipe
    question: How do I duplicate a wrangling recipe?
  - id: recipes_delete
    intent: Delete a wrangling recipe
    question: How do I delete a wrangling recipe?
  - id: recipes_retrieve
    intent: Get a wrangling recipe
    question: What are the details of a wrangling recipe?
  - id: recipes_patch
    intent: Rename or redescribe a wrangling recipe
    question: Can I rename a wrangling recipe?
  - id: recipesDownsampling_putMany
    intent: Set downsampling on a recipe
    question: How do I downsample the data a wrangling recipe uses?
  phrasing_ops: 21
  slug: datarobot-data-wrangling-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage DataRobot models.
  name: DataRobot Datarobot Models API
  phrasing_intents:
  - id: projectsBiasMitigatedModels_list
    intent: List bias-mitigated models in a project
    question: Which models in my project have bias mitigation applied?
  - id: projectsBiasMitigatedModels_create
    intent: Request a bias-mitigated model
    question: How do I train a model with bias mitigation applied?
  - id: projectsBiasMitigationFeatureInfo_list
    intent: Get bias mitigation data quality for a feature
    question: How good is the data for a feature I want to use for bias mitigation?
  - id: projectsBiasMitigationFeatureInfo_createOne
    intent: Submit a bias mitigation data quality job
    question: How do I kick off a bias mitigation data quality job for a feature?
  - id: projectsBlenderModels_list
    intent: List blender models in a project
    question: What blender models exist in my project?
  - id: projectsBlenderModels_create
    intent: Create a blender from models
    question: How do I combine several models into one blender?
  - id: projectsBlenderModelsBlendCheck_create
    intent: Check whether models can be blended
    question: Can a set of models be combined into a blender?
  - id: projectsBlenderModels_retrieve
    intent: Get a blender model
    question: What are the details of a blender model?
  phrasing_ops: 69
  slug: datarobot-datarobot-models-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The endpoints below outline how to create and manage data source definitions.
  name: DataRobot Dataset Definition API
  phrasing_intents:
  - id: datasetDefinitions_list
    intent: List dataset definitions
    question: What dataset definitions are available to reference in a dataset definition?
  - id: datasetDefinitions_create
    intent: Create a dataset definition
    question: How do I create a dataset definition from an AI Catalog dataset?
  - id: datasetDefinitions_delete
    intent: Soft delete a dataset definition
    question: How do I remove a dataset definition I no longer need?
  - id: datasetDefinitions_retrieve
    intent: Get a dataset definition
    question: What are the details of a dataset definition?
  - id: datasetDefinitionsAnalyze_create
    intent: Analyze a dataset definition
    question: Can I analyze a dataset definition to understand its structure?
  - id: datasetDefinitionsChunkDefinitions_list
    intent: List chunk definitions of a dataset definition
    question: Which chunks are defined for a dataset definition?
  - id: datasetDefinitionsChunkDefinitions_create
    intent: Create a chunk definition
    question: How do I define a new chunk for a dataset definition?
  - id: datasetDefinitionsChunkDefinitions_delete
    intent: Soft delete a chunk definition
    question: How do I remove a chunk definition from a dataset definition?
  phrasing_ops: 12
  slug: datarobot-dataset-definition-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage deployment configuration. Configure capabilities of your current deployment based on the data provided, for example, training data, prediction data, or actu
  name: DataRobot Deployment Configuration API
  phrasing_intents:
  - id: deploymentsHealthSettings_list
    intent: Get a deployment's health settings
    question: What health checks are turned on for my deployed model?
  - id: deploymentsHealthSettings_patchMany
    intent: Update a deployment's health settings
    question: How do I turn on fairness health checks for a deployment?
  - id: deploymentsHealthSettingsDefaults_list
    intent: Get a deployment's default health settings
    question: What are the factory default health thresholds for a deployment before anyone customizes them?
  - id: deploymentsModelSecondaryDatasetConfiguration_list
    intent: Get secondary datasets config for a Feature Discovery model
    question: Which secondary datasets does my Feature Discovery model use?
  - id: deploymentsModelSecondaryDatasetConfiguration_patchMany
    intent: Set secondary datasets config for a Feature Discovery model
    question: How do I point a Feature Discovery model at a new secondary dataset?
  - id: deploymentsModelSecondaryDatasetConfigurationHistory_list
    intent: List secondary datasets config history
    question: Which secondary datasets has my Feature Discovery model used over time?
  - id: deploymentsSettings_list
    intent: Get a deployment's settings
    question: What settings are configured on my deployment?
  - id: deploymentsSettings_patchMany
    intent: Update a deployment's settings
    question: How do I turn on challenger models for a deployment?
  phrasing_ops: 8
  slug: datarobot-deployment-configuration-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage deployments.
  name: DataRobot Deployment Management API
  phrasing_intents:
  - id: customModelDeployments_list
    intent: List custom model deployments
    question: Which custom model deployments have been created by a particular user?
  - id: customModelDeploymentsLimitState_list
    intent: Check custom model deployment limits
    question: How many custom model deployments am I allowed to have?
  - id: customModelDeploymentsLogs_list
    intent: Get logs for a custom model deployment
    question: Where can I see the logs generated while a custom model was deployed?
  - id: customModelDeploymentsLogs_create
    intent: Request logs from a custom deployed model
    question: How do I request logs from a custom model that is already deployed?
  - id: customModelDeploymentsLogs_retrieve
    intent: Get prediction logs for a custom model
    question: Where are the prediction logs for a custom model deployment stored?
  - id: deletedDeployments_list
    intent: List deleted deployments
    question: Which deployments were deleted recently?
  - id: deletedDeployments_patchMany
    intent: Permanently erase deleted deployments
    question: How do I permanently wipe the data of deployments that were deleted?
  - id: deployments_list
    intent: List model deployments
    question: Which model deployments are currently deployed?
  phrasing_ops: 35
  slug: datarobot-deployment-management-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage deployment model replacement.
  name: DataRobot Deployment Model Replacement API
  phrasing_intents:
  - id: deploymentsModel_patchMany
    intent: Replace a deployment's model
    question: How do I swap in a new model for a deployed model?
  - id: deploymentsModelValidation_create
    intent: Validate a model replacement
    question: Is a given model eligible to replace the current model on a deployment?
  phrasing_ops: 2
  slug: datarobot-deployment-model-replacement-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage deployment runtime parameters for deployed custom models.
  name: DataRobot Deployment Runtime Parameters API
  phrasing_intents:
  - id: deploymentsRuntimeParameters_list
    intent: List runtime parameters of a deployment
    question: What runtime parameters are set on a deployed model?
  - id: deploymentsRuntimeParameters_putMany
    intent: Set runtime parameters of a deployment
    question: How do I change the runtime parameters of a deployed model?
  phrasing_ops: 2
  slug: datarobot-deployment-runtime-parameters-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage entitlements.
  name: DataRobot Entitlements API
  phrasing_intents:
  - id: entitlementsApplyEntitlementSets_create
    intent: Lease temporary entitlements for a tenant
    question: How do I give users a trial of a product by leasing its entitlement set?
  - id: entitlementsEntitlementSetLeases_list
    intent: List entitlement set leases
    question: Which entitlement leases are still active for a tenant?
  - id: entitlementsEvaluate_create
    intent: Evaluate the client's entitlements
    question: What entitlements does the user calling the API currently have?
  phrasing_ops: 3
  slug: datarobot-entitlements-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to configure tags for your entities (e.g., use cases).
  name: DataRobot Entity Tags API
  phrasing_intents:
  - id: entityTags_list
    intent: List entity tags
    question: What entity tags are defined in DataRobot?
  - id: entityTags_create
    intent: Create an entity tag
    question: How do I create a tag for a dataset or column?
  - id: entityTags_delete
    intent: Delete an entity tag
    question: How do I remove an entity tag?
  - id: entityTags_patch
    intent: Update an entity tag
    question: Can I rename an existing entity tag?
  phrasing_ops: 4
  slug: datarobot-entity-tags-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage features.
  name: DataRobot Features API
  slug: datarobot-features-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage guardrails. Model guardrails are a set of rules or machine learning models that ensure the output of a language model is safe, accurate, and ethical.
  name: DataRobot Guardrails API
  phrasing_intents:
  - id: guardConfigurations_list
    intent: List guard configurations for an entity
    question: Which guard configurations are set up for a custom model?
  - id: guardConfigurations_create
    intent: Create a guard configuration
    question: How do I create a guard configuration for a custom model?
  - id: guardConfigurationsPredictionEnvironmentsInUse_list
    intent: Show prediction environments guards use
    question: Which prediction environments are guards running on for a custom model version?
  - id: guardConfigurationsToNewCustomModelVersion_create
    intent: Apply guards to a new custom model version
    question: How do I push existing guard configurations onto a new custom model version?
  - id: guardConfigurations_delete
    intent: Delete a guard configuration
    question: How do I remove a guard configuration?
  - id: guardConfigurations_retrieve
    intent: Get a guard configuration
    question: What template and stages does a specific guard configuration use?
  - id: guardConfigurations_patch
    intent: Update an LLM guard configuration
    question: How do I change the allowed actions or intervention of an existing guard?
  - id: guardTemplates_list
    intent: List guard templates
    question: Which guard templates are available for a custom model?
  phrasing_ops: 12
  slug: datarobot-guardrails-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The Health API from DataRobot, for health.
  name: DataRobot Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check the service liveness
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: datarobot-health-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage cluster licenses.
  name: DataRobot Infrastructure API
  phrasing_intents:
  - id: clusterLicense_list
    intent: Get the cluster license
    question: What license is deployed on my cluster?
  - id: clusterLicense_putMany
    intent: Deploy a cluster license
    question: How do I install a new license on my cluster?
  - id: clusterLicenseValidation_create
    intent: Check a cluster license
    question: Is this license key valid for my cluster?
  - id: version_list
    intent: Get the API version
    question: Which version of the API am I using?
  phrasing_ops: 4
  slug: datarobot-infrastructure-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to generate and interpret insights for specific models.
  name: DataRobot Insights API
  slug: datarobot-insights-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: This page outlines the endpoints that create and manage DataRobot model evaluation jobs.
  name: DataRobot Jobs API
  phrasing_intents:
  - id: status_list
    intent: List running async tasks
    question: Which long-running tasks are still in progress on my account?
  - id: status_delete
    intent: Delete an async task status
    question: Can I remove an old async task status object?
  - id: status_retrieve
    intent: Check an async task's status
    question: Has my project creation finished yet?
  phrasing_ops: 3
  slug: datarobot-jobs-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The following endpoints outline how to manage LLM generation.
  name: DataRobot LLM Generation API
  phrasing_intents:
  - id: list_custom_model_llm_validations_customModelLLMValidations__get
    intent: List custom model LLM validations
    question: Which custom model LLM validations have I run for a use case?
  - id: create_custom_model_llm_validation_customModelLLMValidations__post
    intent: Validate a custom model LLM for the playground
    question: How do I test a custom model deployment so I can use it in a playground?
  - id: delete_custom_model_llm_validation_customModelLLMValidations__validationId___delete
    intent: Delete a custom model LLM validation
    question: Can I delete a custom model LLM validation I no longer need?
  - id: get_custom_model_llm_validation_customModelLLMValidations__validationId___get
    intent: Check a custom model LLM validation
    question: Has my custom model LLM validation finished yet?
  - id: update_custom_model_llm_validation_customModelLLMValidations__validationId___patch
    intent: Edit a custom model LLM validation
    question: Can I change the prompt column on an existing custom model LLM validation?
  - id: revalidate_custom_model_llm_validation_customModelLLMValidations__validationId__revalidate__post
    intent: Re-run a custom model LLM validation
    question: Can I re-run a custom model LLM validation after fixing its prompt column?
  - id: create_custom_model_version_customModelVersions__post
    intent: Export an LLM blueprint as a custom model version
    question: How do I export an LLM blueprint into Model Registry as a custom model version?
  - id: list_llm_blueprints_llmBlueprints__get
    intent: List LLM blueprints
    question: Which LLM blueprints have I saved in a playground?
  phrasing_ops: 35
  slug: datarobot-llm-generation-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage meta memory spaces, which represent Memory Spaces for role-based access control (RBAC) purposes.
  name: DataRobot Meta Memory Space API
  phrasing_intents:
  - id: metaMemorySpacesSharedRoles_list
    intent: List who has access to a meta memory space
    question: Who has access to a particular meta memory space?
  - id: metaMemorySpacesSharedRoles_patchMany
    intent: Share a meta memory space with users or groups
    question: How do I share a meta memory space with a user or group?
  phrasing_ops: 2
  slug: datarobot-meta-memory-space-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage challenger models.
  name: DataRobot Mitigation Challenger Models API
  phrasing_intents:
  - id: deploymentsChallengerPredictions_create
    intent: Score challenger models against a deployment
    question: How do I score challenger models against my production deployment's predictions?
  - id: deploymentsChallengerReplaySettings_list
    intent: Get challenger replay settings
    question: Are challenger models scheduled to replay predictions?
  - id: deploymentsChallengerReplaySettings_patchMany
    intent: Enable or change challenger replay
    question: How do I turn on scheduled replay for challenger models?
  - id: deploymentsChallengers_list
    intent: List challenger models on a deployment
    question: Which challenger models are on my deployment?
  - id: deploymentsChallengers_create
    intent: Add a challenger model to a deployment
    question: How do I add a new challenger model to a deployment?
  - id: deploymentsChallengers_delete
    intent: Remove a challenger model
    question: How do I remove a challenger model from a deployment?
  - id: deploymentsChallengers_retrieve
    intent: Get a challenger model
    question: What model package and name does a challenger model have?
  - id: deploymentsChallengers_patch
    intent: Rename or move a challenger model
    question: Can I rename a challenger model?
  phrasing_ops: 9
  slug: datarobot-mitigation-challenger-models-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage humility.
  name: DataRobot Mitigation Humility API
  phrasing_intents:
  - id: deploymentsHumilityStats_list
    intent: Get a deployment's humility rule triggers
    question: How often are humility rules triggering on my deployment?
  - id: deploymentsHumilityStatsOverTime_list
    intent: Get humility rule triggers over time
    question: How have humility rule triggers on my deployment changed over time?
  phrasing_ops: 2
  slug: datarobot-mitigation-humility-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage retraining. To maintain model performance after deployment without extensive manual work, DataRobot provides an automatic retraining capability for deployme
  name: DataRobot Mitigation Retraining API
  phrasing_intents:
  - id: deploymentsRetrainingPolicies_list
    intent: List a deployment's retraining policies
    question: Which retraining policies are set up for a deployed model?
  - id: deploymentsRetrainingPolicies_create
    intent: Create a retraining policy
    question: How do I set up automatic retraining for a deployed model?
  - id: deploymentsRetrainingPolicies_delete
    intent: Delete a retraining policy
    question: How do I remove a retraining policy from a deployment?
  - id: deploymentsRetrainingPolicies_retrieve
    intent: Get a retraining policy
    question: What trigger and action does a specific retraining policy use?
  - id: deploymentsRetrainingPolicies_patch
    intent: Update a retraining policy
    question: Can I change the trigger on an existing retraining policy?
  - id: deploymentsRetrainingPoliciesRuns_list
    intent: List runs of a retraining policy
    question: What retraining runs have happened for a policy?
  - id: deploymentsRetrainingPoliciesRuns_create
    intent: Run a retraining policy now
    question: How do I kick off a retraining run on demand?
  - id: deploymentsRetrainingPoliciesRuns_retrieve
    intent: Get a retraining run
    question: Did a particular retraining run succeed?
  phrasing_ops: 11
  slug: datarobot-mitigation-retraining-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to for model management.
  name: DataRobot Model Management API
  phrasing_intents:
  - id: modelPackages_list
    intent: List model packages
    question: Which model packages have I built?
  - id: modelPackagesFromLeaderboard_create
    intent: Create a model package from a leaderboard model
    question: How do I package a model I found on the leaderboard?
  - id: modelPackagesFromLearningModel_create
    intent: Create a model package from a learning model (deprecated)
    question: Can I still create a model package from a learning model?
  - id: modelPackages_retrieve
    intent: Get a model package
    question: What is in a particular model package?
  - id: modelPackagesArchive_create
    intent: Archive a model package (deprecated)
    question: How do I archive a model package so it can't be deployed?
  - id: modelPackagesCapabilities_list
    intent: Get a model package's capabilities
    question: What can a model package do?
  - id: modelPackagesFeatures_list
    intent: List a model package's features
    question: Which features does a model package use?
  - id: modelPackagesModelLogs_list
    intent: List a model package's model logs
    question: Where are the logs for a model package?
  phrasing_ops: 19
  slug: datarobot-model-management-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to create and manage DataRobot models.
  name: DataRobot Models API
  phrasing_intents:
  - id: modelPackagesFromJSON_create
    intent: Create a model package from JSON
    question: How do I package a trained model for deployment from JSON?
  - id: projectsModelsLogs_list
    intent: Download a model's persisted logs
    question: Where are the logs a model wrote during training?
  - id: projectsModelsTrainingArtifact_list
    intent: Download a model's persisted training artifacts
    question: Where are the training artifacts a model produced?
  phrasing_ops: 3
  slug: datarobot-models-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage monitoring jobs. To integrate more closely with external data sources, monitoring job definitions allow DataRobot to monitor deployments running and storing
  name: DataRobot Monitoring Jobs API
  phrasing_intents:
  - id: batchMonitoring_create
    intent: Submit a batch monitoring job
    question: How do I submit a batch monitoring job that runs once?
  - id: batchMonitoringJobDefinitions_list
    intent: List batch monitoring job definitions
    question: Which batch monitoring job definitions are available?
  - id: batchMonitoringJobDefinitions_create
    intent: Create a batch monitoring job definition
    question: How do I create a batch monitoring job definition that runs on a schedule?
  - id: batchMonitoringJobDefinitions_delete
    intent: Delete a batch monitoring job definition
    question: How do I delete a batch monitoring job definition?
  - id: batchMonitoringJobDefinitions_retrieve
    intent: Get a batch monitoring job definition
    question: What settings does a particular batch monitoring job definition use?
  - id: batchMonitoringJobDefinitions_patch
    intent: Update a batch monitoring job definition
    question: How do I change the schedule of an existing batch monitoring definition?
  phrasing_ops: 6
  slug: datarobot-monitoring-jobs-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Read below to learn about DataRobot's endpoints for no-code applications. Reference the AI App Builder documentation for more information.
  name: DataRobot No Code Applications API
  phrasing_intents:
  - id: applications_list
    intent: List my App Builder applications
    question: Which App Builder applications have I created?
  - id: applications_create
    intent: Create an App Builder application
    question: How do I create a new App Builder application?
  - id: applicationsVerify_create
    intent: Check I can create an app
    question: Can I verify I have the rights to create an app?
  - id: applications_delete
    intent: Delete an App Builder application
    question: How do I delete an application I no longer need?
  - id: applications_retrieve
    intent: Get an App Builder application
    question: What are the details of one of my applications?
  - id: applications_patch
    intent: Rename or redescribe an app
    question: Can I rename an existing application?
  - id: applicationsAccessControl_list
    intent: List who has access to an app
    question: Who has access to one of my applications?
  - id: applicationsAccessControl_patchMany
    intent: Share an app with users or groups
    question: How do I share an application with a colleague?
  phrasing_ops: 17
  slug: datarobot-no-code-applications-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Endpoints for notebooks which offer an in-browser editor to create and execute code for data science analysis and modeling.
  name: DataRobot Notebooks API
  slug: datarobot-notebooks-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: This page outlines how to manage notifications received by users.
  name: DataRobot Notifications API
  phrasing_intents:
  - id: entityNotificationChannels_create
    intent: Create a notification channel for an entity
    question: How do I get an entity's notifications sent to a webhook URL?
  - id: entityNotificationChannels_list
    intent: List an entity's notification channels
    question: Which notification channels are set up for a project?
  - id: entityNotificationChannels_delete
    intent: Delete an entity notification channel
    question: How do I stop an entity from getting notifications on a channel?
  - id: entityNotificationChannels_retrieve
    intent: Get one entity notification channel
    question: What URL and type does a specific notification channel use?
  - id: entityNotificationChannels_put
    intent: Update an entity notification channel
    question: How do I change the URL of an existing notification channel?
  - id: entityNotificationPolicies_create
    intent: Create a notification policy for an entity
    question: How do I get an entity notified when a model is deployed?
  - id: entityNotificationPolicies_list
    intent: List an entity's notification policies
    question: Which notification policies exist for a project?
  - id: entityNotificationPolicies_delete
    intent: Delete an entity notification policy
    question: How do I stop an entity from being notified by a policy?
  phrasing_ops: 54
  slug: datarobot-notifications-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: OAuth Providers Service API enables management of external OAuth providers allowing DataRobot users to connect their workflows with external provider resources.
  name: DataRobot OAuth Providers API
  phrasing_intents:
  - id: getApiV2ExternalOAuthAuthorizedProviders
    intent: List my authorized OAuth providers
    question: Which OAuth providers have I authorized access to?
  - id: deleteApiV2ExternalOAuthAuthorizedProvidersByAuthorizedProviderId
    intent: Revoke an OAuth authorization
    question: How do I revoke access to an OAuth provider I authorized?
  - id: postApiV2ExternalOAuthAuthorizedProvidersByAuthorizedProviderIdToken
    intent: Get an access token for an OAuth authorization
    question: Can I exchange my OAuth authorization for an access token?
  - id: getApiV2ExternalOAuthAuthorizedProvidersByAuthorizedProviderIdUserinfo
    intent: Get the user's profile from an OAuth provider
    question: How do I fetch the user's profile from an OAuth provider I'm authorized with?
  - id: getApiV2ExternalOAuthJobsByJobId
    intent: Check an OAuth provider job
    question: Has the OAuth provider installation job I started finished?
  - id: getApiV2ExternalOAuthProviders
    intent: List OAuth providers
    question: Which OAuth providers can I connect to?
  - id: postApiV2ExternalOAuthProviders
    intent: Create an OAuth provider
    question: How do I register a new OAuth provider with my client ID and secret?
  - id: postApiV2ExternalOAuthProvidersCallback
    intent: Complete the OAuth callback and create an authorization
    question: How do I finish the OAuth flow with the authorization code from the provider?
  phrasing_ops: 12
  slug: datarobot-oauth-providers-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage accuracy. Accuracy allows you to analyze the performance of model deployments over time using standard statistical measures and exportable visualizations. U
  name: DataRobot Observability Accuracy API
  phrasing_intents:
  - id: deploymentsAccuracy_list
    intent: Get accuracy for a deployment over time
    question: How has a deployed model's accuracy changed over a period?
  - id: deploymentsAccuracyMetrics_list
    intent: List accuracy metrics shown for a deployment
    question: Which accuracy metrics does a deployment display?
  - id: deploymentsAccuracyMetrics_putMany
    intent: Set accuracy metrics returned for a deployment
    question: How do I choose which accuracy metrics a deployment returns?
  - id: deploymentsAccuracyOverBatch_list
    intent: Get accuracy per batch
    question: How accurate is a model on each batch?
  - id: deploymentsAccuracyOverSpace_list
    intent: Get accuracy over geospatial hexagons
    question: How does a model's accuracy vary across a map?
  - id: deploymentsAccuracyOverTime_list
    intent: Get accuracy over time buckets
    question: How has accuracy trended over time?
  - id: deploymentsPredictionsVsActualsOverBatch_list
    intent: Compare predictions vs actuals over batches
    question: How do predicted values compare to actuals across batches?
  - id: deploymentsPredictionsVsActualsOverSpace_list
    intent: Compare predictions vs actuals over space
    question: How do predictions compare to actuals across a map?
  phrasing_ops: 9
  slug: datarobot-observability-accuracy-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage batch monitoring. You can view monitoring statistics organized by batch, instead of by time, with batch-enabled deployments. To do this, you can create batc
  name: DataRobot Observability Batch Monitoring API
  phrasing_intents:
  - id: deploymentsMonitoringBatchLimits_list
    intent: Get a deployment's monitoring batch limits
    question: What is the maximum number of monitoring batches a deployment can have?
  - id: deploymentsMonitoringBatches_list
    intent: List monitoring batches for a deployment
    question: Which monitoring batches have been run on a deployment?
  - id: deploymentsMonitoringBatches_create
    intent: Create a monitoring batch for a deployment
    question: How do I start a new monitoring batch for a deployment?
  - id: deploymentsMonitoringBatches_delete
    intent: Delete a monitoring batch
    question: How do I delete a monitoring batch?
  - id: deploymentsMonitoringBatches_retrieve
    intent: Get a monitoring batch
    question: What are the details of one monitoring batch?
  - id: deploymentsMonitoringBatches_patch
    intent: Update a monitoring batch
    question: Can I rename or relabel a monitoring batch?
  - id: deploymentsMonitoringBatchesModels_list
    intent: List models with data in a monitoring batch
    question: Which models have data in a monitoring batch?
  - id: deploymentsMonitoringBatchesModels_retrieve
    intent: Get model data in a monitoring batch
    question: What is the earliest and latest prediction time for a model in a batch?
  phrasing_ops: 9
  slug: datarobot-observability-batch-monitoring-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: 'Use the endpoints described below to manage Bias and Fairness. Bias and Fairness testing provides methods to calculate fairness for a binary classification model and attempt to identify any biases in '
  name: DataRobot Observability Bias Fairness API
  phrasing_intents:
  - id: deploymentsFairnessScoresOverTime_list
    intent: Get fairness scores over time for a deployment
    question: How has fairness changed over time for a deployed model?
  phrasing_ops: 1
  slug: datarobot-observability-bias-fairness-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage deployment configuration. Configure capabilities of your current deployment based on the data provided, for example, training data, prediction data, or actu
  name: DataRobot Observability Configuration API
  phrasing_intents:
  - id: deploymentsActualsFromDataset_create
    intent: Submit actuals from a dataset
    question: How do I submit actuals for a deployment using a dataset?
  - id: deploymentsActualsFromJSON_create
    intent: Submit actuals from JSON
    question: Can I submit actuals as JSON instead of a dataset?
  - id: deploymentsMonitoringDataDeletions_create
    intent: Delete deployment monitoring data
    question: How do I delete monitoring data for a model on a deployment?
  - id: deploymentsSegmentAttributes_list
    intent: List segment attributes of a deployment
    question: What segment attributes does a deployment have?
  - id: deploymentsSegmentValues_list
    intent: List segment values of a deployment
    question: What values exist for a segment attribute on a deployment?
  phrasing_ops: 5
  slug: datarobot-observability-configuration-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage custom metrics. Use the data you collect from data exploration (or data calculated through other custom metrics) to compute and monitor custom business or p
  name: DataRobot Observability Custom Metrics API
  phrasing_intents:
  - id: customJobsFromHostedCustomMetricGalleryTemplate_create
    intent: Create a custom job from a hosted template
    question: How do I create a custom job from a hosted custom metric template?
  - id: customJobsCustomMetrics_list
    intent: List custom metrics on a custom job
    question: What custom metrics are attached to a custom job?
  - id: customJobsCustomMetrics_delete
    intent: Delete a custom metric from a custom job
    question: How do I remove a custom metric from a custom job?
  - id: customJobsCustomMetrics_patch
    intent: Update a custom metric on a custom job
    question: Can I rename a custom metric on a custom job?
  - id: customJobsHostedCustomMetricTemplate_list
    intent: Get a custom job's hosted metric template
    question: What template is a custom job using for hosted metrics?
  - id: customJobsHostedCustomMetricTemplate_patchMany
    intent: Update a custom job's hosted metric template
    question: Can I change the time step of a custom job's hosted metric template?
  - id: customJobsHostedCustomMetricTemplate_create
    intent: Create a hosted metric template on a custom job
    question: How do I create a hosted custom metric template on a custom job?
  - id: deploymentsCustomMetrics_list
    intent: List custom metrics on a deployment
    question: What custom metrics are attached to a deployment?
  phrasing_ops: 23
  slug: datarobot-observability-custom-metrics-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage data exploration. Use the data you collect from data exploration tab (or data calculated through other custom metrics) to compute and monitor custom busines
  name: DataRobot Observability Data Exploration API
  phrasing_intents:
  - id: deploymentsActualsDataExports_list
    intent: List a deployment's actuals data exports
    question: Which actuals data exports have been run for a deployment?
  - id: deploymentsActualsDataExports_create
    intent: Export actuals data for a deployment
    question: How do I export the actuals data for a deployment?
  - id: deploymentsActualsDataExports_delete
    intent: Delete an actuals data export
    question: How do I delete an actuals data export?
  - id: deploymentsActualsDataExports_retrieve
    intent: Get one actuals data export
    question: What's the status of a specific actuals export?
  - id: deploymentsActualsDataExports_patch
    intent: Update an actuals data export
    question: Can I change the status of an actuals export?
  - id: deploymentsDataQualityView_list
    intent: List a deployment's data quality metadata
    question: What data quality metadata is stored for a deployment?
  - id: deploymentsPredictionDataExports_list
    intent: List a deployment's prediction data exports
    question: Which prediction data exports have been run for a deployment?
  - id: deploymentsPredictionDataExports_create
    intent: Export prediction data for a deployment
    question: How do I export prediction data for a deployment?
  phrasing_ops: 14
  slug: datarobot-observability-data-exploration-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage drift. When deploying a model, there is a chance that the dataset used for training and validation differs from the prediction data. DataRobot monitors both
  name: DataRobot Observability Drift API
  phrasing_intents:
  - id: deploymentsFeatureDrift_list
    intent: Get per-feature drift scores for a deployment
    question: How much has each feature drifted in my deployed model recently?
  - id: deploymentsFeatureDriftOverBatch_list
    intent: Get feature drift across batches
    question: How has a feature drifted from one batch to the next?
  - id: deploymentsFeatureDriftOverSpace_list
    intent: Get feature drift over geospatial data
    question: How does a feature drift across a map in my deployment?
  - id: deploymentsFeatureDriftOverTime_list
    intent: Get feature drift over time
    question: How has a feature drifted over time in my deployment?
  - id: deploymentsPredictionsOverBatch_list
    intent: Get prediction stats across batches
    question: How many predictions did my deployment make per batch?
  - id: deploymentsPredictionsOverSpace_list
    intent: Get prediction stats over geospatial data
    question: How do predictions vary across a map in my deployment?
  - id: deploymentsPredictionsOverTime_list
    intent: Get prediction stats over time
    question: How have predictions changed over time in my deployment?
  - id: deploymentsTargetDrift_list
    intent: Get target drift data
    question: Has the target distribution drifted in my deployment?
  phrasing_ops: 8
  slug: datarobot-observability-drift-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage service health. Service health tracks metrics about a deployment's ability to respond to prediction requests quickly and reliably. This helps identify bottl
  name: DataRobot Observability Service Health API
  phrasing_intents:
  - id: deploymentsBatchServiceStats_list
    intent: Get service health metrics over batches
    question: How has my deployment's execution time trended across its batches?
  - id: deploymentsServiceStats_list
    intent: Get service health metrics over a period
    question: What's the average response time for my deployment over the last day?
  - id: deploymentsServiceStatsOverBatch_list
    intent: Get one metric over batches
    question: How did a single metric trend across a deployment's batches?
  - id: deploymentsServiceStatsOverTime_list
    intent: Get one metric over time
    question: How has a metric trended over time for my deployment?
  phrasing_ops: 4
  slug: datarobot-observability-service-health-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Administrative control plane for permanent deletion jobs.
  name: DataRobot Permadelete API
  phrasing_intents:
  - id: getPermadeleteJob
    intent: Check a perma-delete job
    question: Has my perma-delete job finished?
  phrasing_ops: 1
  slug: datarobot-permadelete-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The pipeline-dispatches API from DataRobot, for pipeline-dispatches.
  name: DataRobot Pipeline Dispatches API
  phrasing_intents:
  - id: list_draft_dispatches_api_v2_pipelines__pipeline_id__dispatches_get
    intent: List draft dispatches for a pipeline
    question: Which draft dispatches exist for my draft pipeline?
  - id: create_draft_dispatch_api_v2_pipelines__pipeline_id__dispatches_post
    intent: Create a draft dispatch
    question: How do I dispatch a draft pipeline to a given image and input?
  - id: cancel_draft_dispatch_api_v2_pipelines__pipeline_id__dispatches__dispatch_id__delete
    intent: Cancel a draft dispatch
    question: How do I cancel a draft dispatch?
  - id: get_draft_dispatch_api_v2_pipelines__pipeline_id__dispatches__dispatch_id__get
    intent: Get a draft dispatch
    question: What are the details of a draft dispatch?
  - id: get_draft_dispatch_status_api_v2_pipelines__pipeline_id__dispatches__dispatch_id__status_get
    intent: Poll a draft dispatch's status
    question: Is my draft dispatch finished yet?
  - id: list_task_executions_api_v2_pipelines__pipeline_id__dispatches__dispatch_id__tasks_get
    intent: List task executions of a draft dispatch
    question: Which tasks ran in a draft dispatch, and what was their status?
  - id: get_task_execution_api_v2_pipelines__pipeline_id__dispatches__dispatch_id__tasks__task_id__get
    intent: Get one task execution of a draft dispatch
    question: What happened when a particular task ran in my draft dispatch?
  - id: get_task_logs_api_v2_pipelines__pipeline_id__dispatches__dispatch_id__tasks__task_id__logs_get
    intent: Read live logs of a draft dispatch task
    question: Can I read the live stdout and stderr of a task in my draft dispatch?
  phrasing_ops: 15
  slug: datarobot-pipeline-dispatches-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The pipeline-execution-images API from DataRobot, for pipeline-execution-images.
  name: DataRobot Pipeline Execution Images API
  phrasing_intents:
  - id: list_images_api_v2_pipelines_images_get
    intent: List execution images
    question: Which execution images have I built?
  - id: create_image_api_v2_pipelines_images_post
    intent: Create an execution image
    question: How do I build a custom execution image with extra packages?
  - id: delete_image_api_v2_pipelines_images__image_id__delete
    intent: Delete an execution image
    question: How do I remove an execution image I no longer need?
  - id: get_image_api_v2_pipelines_images__image_id__get
    intent: Get an execution image
    question: What packages and Python version does one of my images use?
  - id: update_image_api_v2_pipelines_images__image_id__patch
    intent: Add packages to an image
    question: Can I add more packages to an existing image without rebuilding it?
  - id: delete_image_version_api_v2_pipelines_images__image_id__versions__version_id__delete
    intent: Delete one image version
    question: How do I remove an old version of an image?
  - id: get_image_build_logs_api_v2_pipelines_images__image_id__versions__version_id__logs_get
    intent: Get an image build log
    question: Where can I see the build log for an image version?
  phrasing_ops: 7
  slug: datarobot-pipeline-execution-images-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The pipeline-inputs API from DataRobot, for pipeline-inputs.
  name: DataRobot Pipeline Inputs API
  phrasing_intents:
  - id: list_draft_inputs_api_v2_pipelines__pipeline_id__inputs_get
    intent: List draft inputs of a draft pipeline
    question: Which features are set as draft inputs on my draft pipeline?
  - id: create_draft_input_api_v2_pipelines__pipeline_id__inputs_post
    intent: Add a draft input to a draft pipeline
    question: How do I add a new feature as a draft input to a draft pipeline?
  - id: delete_draft_input_api_v2_pipelines__pipeline_id__inputs__input_id__delete
    intent: Delete a draft input from a draft pipeline
    question: Can I remove a draft input from a draft pipeline?
  - id: get_draft_input_api_v2_pipelines__pipeline_id__inputs__input_id__get
    intent: Get one draft input of a draft pipeline
    question: What does a specific draft input on my draft pipeline contain?
  - id: update_draft_input_api_v2_pipelines__pipeline_id__inputs__input_id__patch
    intent: Update a draft input of a draft pipeline
    question: How do I change an existing draft input on a draft pipeline?
  - id: list_locked_inputs_api_v2_pipelines__pipeline_id__versions__version_id__inputs_get
    intent: List inputs of a locked pipeline version
    question: Which features are locked on a published pipeline version?
  - id: create_locked_input_api_v2_pipelines__pipeline_id__versions__version_id__inputs_post
    intent: Add an input to a locked pipeline version
    question: How do I add a feature to a pipeline version that is already locked?
  - id: delete_locked_input_api_v2_pipelines__pipeline_id__versions__version_id__inputs__input_id__delete
    intent: Delete an input from a locked pipeline version
    question: Can I remove an input from a locked pipeline version?
  phrasing_ops: 9
  slug: datarobot-pipeline-inputs-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The pipeline-schedules API from DataRobot, for pipeline-schedules.
  name: DataRobot Pipeline Schedules API
  phrasing_intents:
  - id: list_schedules_api_v2_pipelines__pipeline_id__schedules_get
    intent: List a pipeline's recurring dispatch schedules
    question: Which recurring dispatch schedules run for a locked pipeline?
  - id: create_schedule_api_v2_pipelines__pipeline_id__schedules_post
    intent: Schedule a locked pipeline to dispatch at a cron time
    question: How do I run a locked pipeline on a recurring cron schedule?
  - id: delete_schedule_api_v2_pipelines__pipeline_id__schedules__schedule_id__delete
    intent: Delete a pipeline schedule
    question: How do I stop a pipeline from dispatching on a cron schedule?
  - id: get_schedule_api_v2_pipelines__pipeline_id__schedules__schedule_id__get
    intent: Get a pipeline schedule
    question: What cron expression and timezone does a pipeline schedule use?
  - id: update_schedule_api_v2_pipelines__pipeline_id__schedules__schedule_id__patch
    intent: Change a pipeline schedule's cron or timezone
    question: Can I change the cron schedule of a pipeline dispatch?
  phrasing_ops: 5
  slug: datarobot-pipeline-schedules-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The pipeline-schedules-internal API from DataRobot, for pipeline-schedules-internal.
  name: DataRobot Pipeline Schedules Internal API
  phrasing_intents:
  - id: fire_schedule_api_v2_internal_pipelines_schedules__schedule_id__fire_post
    intent: Trigger one dispatch of a pipeline schedule
    question: How do I fire a pipeline schedule manually from the internal API?
  phrasing_ops: 1
  slug: datarobot-pipeline-schedules-internal-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The pipeline-task-execution-internal API from DataRobot, for pipeline-task-execution-internal.
  name: DataRobot Pipeline Task Execution Internal API
  phrasing_intents:
  - id: graph_ready_callback_api_v2_internal_pipelines_dispatches__dispatch_id__graph_ready_put
    intent: Report a pipeline dispatch graph prep completion
    question: How does the dispatch prep pod report that graph preparation is done?
  - id: task_callback_api_v2_internal_pipelines_dispatches__dispatch_id__tasks__node_id__put
    intent: Report a standalone task pod completion
    question: How does a standalone task pod report it finished?
  phrasing_ops: 2
  slug: datarobot-pipeline-task-execution-internal-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The Pipelines API from DataRobot, for pipelines.
  name: DataRobot Pipelines API
  phrasing_intents:
  - id: list_all_pipelines_api_v2_pipelines_get
    intent: List my custom pipelines
    question: Which custom pipelines have I uploaded?
  - id: create_pipeline_api_v2_pipelines_post
    intent: Upload a custom pipeline from a file
    question: How do I upload my own Python pipeline file?
  - id: delete_pipeline_endpoint_api_v2_pipelines__pipeline_id__delete
    intent: Delete a pipeline
    question: How do I delete a pipeline I no longer need?
  - id: get_pipeline_detail_api_v2_pipelines__pipeline_id__get
    intent: Get a pipeline's full details
    question: What does a particular pipeline contain, including its versions?
  - id: update_pipeline_api_v2_pipelines__pipeline_id__patch
    intent: Update a draft pipeline
    question: Can I change the file or description of a draft pipeline?
  - id: clone_pipeline_api_v2_pipelines__pipeline_id__clone_post
    intent: Clone a pipeline into a new draft
    question: How do I make an editable copy of an existing pipeline?
  - id: get_draft_graph_api_v2_pipelines__pipeline_id__graph_get
    intent: Get a draft pipeline's DAG
    question: What does the workflow graph of my draft pipeline look like?
  - id: promote_pipeline_mode_api_v2_pipelines__pipeline_id__mode_patch
    intent: Promote a draft pipeline to locked
    question: How do I lock a draft pipeline so it can't be changed?
  phrasing_ops: 15
  slug: datarobot-pipelines-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage predictions information.
  name: DataRobot Predictions Info API
  phrasing_intents:
  - id: predictionServers_list
    intent: List prediction servers
    question: Which prediction servers can I deploy models to?
  phrasing_ops: 1
  slug: datarobot-predictions-info-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The following endpoints outline how to manage prompts.
  name: DataRobot Prompting API
  phrasing_intents:
  - id: list_chat_prompts_chatPrompts__get
    intent: List chat prompts
    question: What prompts have been saved in a chat?
  - id: create_chat_prompt_chatPrompts__post
    intent: Send a prompt in a chat
    question: How do I send a prompt to an existing chat?
  - id: delete_chat_prompt_chatPrompts__chatPromptId___delete
    intent: Delete a chat prompt
    question: How do I delete a prompt from a chat?
  - id: get_chat_prompt_chatPrompts__chatPromptId___get
    intent: Get a chat prompt
    question: What does a specific chat prompt say?
  - id: update_chat_prompt_data_chatPrompts__chatPromptId___patch
    intent: Add feedback or metrics to a chat prompt
    question: Can I record feedback on a prompt a user sent to a chat?
  - id: list_chats_chats__get
    intent: List chats
    question: What chats have I saved?
  - id: create_chat_chats__post
    intent: Create a chat
    question: How do I start a new chat with an LLM blueprint?
  - id: delete_chat_chats__chatId___delete
    intent: Delete a chat
    question: How do I delete a chat I no longer need?
  phrasing_ops: 27
  slug: datarobot-prompting-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage resource quotas. Quotas provide limits on resource consumption for deployments, models, and other DataRobot resources to ensure fair usage and prevent resou
  name: DataRobot Quotas API
  phrasing_intents:
  - id: quotaTemplates_list
    intent: List quota templates
    question: Which quota templates are available for setting up quotas?
  - id: quotaTemplates_retrieve
    intent: Get a quota template
    question: What rules does a particular quota template define?
  - id: quotas_list
    intent: List quotas
    question: Which quotas are configured for a given resource?
  - id: quotas_create
    intent: Create a quota
    question: How do I cap how much a resource can use by setting a quota?
  - id: quotas_delete
    intent: Delete a quota
    question: How do I remove a quota I no longer need?
  - id: quotas_retrieve
    intent: Get a quota by its ID
    question: How do I look up the details of one specific quota in DataRobot?
  - id: quotas_patch
    intent: Modify a quota
    question: Can I raise the capacity of an existing quota?
  phrasing_ops: 7
  slug: datarobot-quotas-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Manage seat licenses using the endpoints described below.
  name: DataRobot Seat Licenses API
  phrasing_intents:
  - id: seatLicenseAllocations_list
    intent: List seat license allocations
    question: Which seat licenses has my organization been allocated?
  - id: seatLicenseAllocations_create
    intent: Allocate a seat license to an organization
    question: How do I give an organization a new seat license?
  - id: seatLicenseAllocationsEvaluate_create
    intent: Check whether a subject can use a seat license
    question: Is a particular user authorized to use a seat license?
  - id: seatLicenseAllocationsUnassignedUsers_list
    intent: List users without a seat license
    question: Which active users in my organization have no seat license?
  - id: seatLicenseAllocations_delete
    intent: Delete a seat license allocation
    question: How do I revoke a seat license allocation?
  - id: seatLicenseAllocations_retrieve
    intent: Get a seat license allocation
    question: How do I look up one seat license allocation by its ID?
  - id: seatLicenseAllocations_patch
    intent: Update a seat license allocation
    question: How do I add more users to an existing seat license allocation?
  - id: seatLicenses_list
    intent: List seat licenses
    question: Which seat licenses are available in the cluster?
  phrasing_ops: 8
  slug: datarobot-seat-licenses-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: 'Use the endpoints described below to configure and manage Secure Configuration objects. This abstraction allows system and organization administrations to securely store and manage credentials. Users '
  name: DataRobot Secure Config API
  phrasing_intents:
  - id: secureConfigSchemas_list
    intent: List secure configuration schemas
    question: What secure configuration schemas are available for storing secrets?
  - id: secureConfigSchemas_retrieve
    intent: Get a secure configuration schema
    question: What fields does a particular secure config schema expect?
  - id: secureConfigs_list
    intent: List secure configurations
    question: Which secure configurations exist in my account?
  - id: secureConfigs_create
    intent: Create a secure configuration
    question: How do I store a secret in a secure configuration?
  - id: secureConfigs_delete
    intent: Delete a secure configuration
    question: How do I delete a secure configuration and its values?
  - id: secureConfigs_retrieve
    intent: Get a secure configuration
    question: What values are stored in a secure configuration?
  - id: secureConfigs_patch
    intent: Update a secure configuration
    question: How do I change the values in an existing secure configuration?
  - id: secureConfigsSharedRoles_list
    intent: List who has access to a secure config
    question: Who has access to a particular secure configuration?
  phrasing_ops: 10
  slug: datarobot-secure-config-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to configure single sign-on for your organization.
  name: DataRobot SSO Configuration API
  phrasing_intents:
  - id: externalApplicationConfigurations_list
    intent: Get the global inbound OAuth config
    question: What inbound OAuth settings are configured for my whole organization?
  - id: externalApplicationConfigurations_patchMany
    intent: Update the global inbound OAuth config
    question: Can I change the inbound OAuth issuer for my whole organization?
  - id: externalApplicationConfigurations_create
    intent: Create the global inbound OAuth config
    question: How do I turn on inbound OAuth for my whole organization?
  - id: externalApplicationConfigurations_retrieve
    intent: Get inbound OAuth for one organization
    question: What inbound OAuth settings does one organization have?
  - id: externalApplicationConfigurations_patch
    intent: Update inbound OAuth for one organization
    question: Can I change the inbound OAuth issuer for one organization?
  - id: externalApplicationConfigurations_createOne
    intent: Create inbound OAuth for one organization
    question: How do I set up inbound OAuth for a single organization?
  - id: ssoConfigurations_list
    intent: List SSO configurations
    question: Which SSO configurations exist for my organization?
  - id: ssoConfigurations_create
    intent: Create an SSO configuration
    question: How do I set up SSO for my organization with a certificate?
  phrasing_ops: 10
  slug: datarobot-sso-configuration-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage tracking agent. When you enable the monitoring agent feature, you have access to the agent installation and MLOps components, all packaged within a single t
  name: DataRobot Tracking Agent API
  phrasing_intents:
  - id: deploymentsPredictionInputsFromDataset_create
    intent: Assign prediction data to an external deployment
    question: How do I upload historical predictions to an external deployment?
  phrasing_ops: 1
  slug: datarobot-tracking-agent-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The endpoints below outline how to create and manage Workbench Use Cases. They are not associated with the Value Tracker, which was formerly called Use Cases.
  name: DataRobot Use Cases API
  phrasing_intents:
  - id: pinnedUsecases_list
    intent: List pinned use cases
    question: Which use cases are pinned in my account?
  - id: pinnedUsecases_patchMany
    intent: Pin or unpin several use cases
    question: How do I pin a batch of use cases at once?
  - id: useCases_list
    intent: List use cases
    question: What use cases exist in my account?
  - id: useCases_create
    intent: Create a use case
    question: How do I create a new use case with a description?
  - id: useCasesAllResources_list
    intent: List all assets used across use cases
    question: Which recipes and datasets are used across all my use cases?
  - id: use_cases_all_notebooks
    intent: List notebooks from all use cases
    question: What notebooks exist across all my use cases?
  - id: useCases_delete
    intent: Delete a use case
    question: How do I delete a use case I no longer need?
  - id: useCases_retrieve
    intent: Get a use case
    question: How do I look up one use case by its ID?
  phrasing_ops: 35
  slug: datarobot-use-cases-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: This page describes the endpoints for handling users, groups, and organizations.
  name: DataRobot User Management API
  phrasing_intents:
  - id: accessRoles_list
    intent: List access roles
    question: Which access roles exist in my organization?
  - id: accessRoles_create
    intent: Create a custom access role
    question: How do I create a custom role with my own permissions?
  - id: accessRoles_delete
    intent: Delete a custom access role
    question: How do I remove a custom role I no longer use?
  - id: accessRoles_retrieve
    intent: Get an access role
    question: What permissions does a particular access role grant?
  - id: accessRoles_patch
    intent: Update an access role
    question: Can I rename an existing custom role?
  - id: accessRolesUsers_list
    intent: List users with an access role
    question: Which users have a given access role assigned?
  - id: accountRateLimitUsage_list
    intent: Check my rate limit usage
    question: How much of my rate limit have I used?
  - id: bulkUserOperations_create
    intent: Create users in bulk
    question: Can I create many users at once instead of one by one?
  phrasing_ops: 79
  slug: datarobot-user-management-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to configure and manage encrypted credentials.
  name: DataRobot Utilities API
  phrasing_intents:
  - id: stringEncryptions_create
    intent: Encrypt a string of sensitive data
    question: How do I encrypt a password or API key before storing it?
  phrasing_ops: 1
  slug: datarobot-utilities-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage Value Trackers, as well as add comments and host discussions.
  name: DataRobot Value Tracker API
  phrasing_intents:
  - id: comments_create
    intent: Post a comment on a use case
    question: How do I add a comment to a use case?
  - id: comments_delete
    intent: Delete a comment
    question: How do I delete a comment from a use case?
  - id: comments_retrieve
    intent: Get a comment
    question: What does a specific comment on a use case say?
  - id: comments_patch
    intent: Edit a comment
    question: Can I change the text of a comment?
  - id: comments_list
    intent: List comments on a use case
    question: What comments have been posted on a use case?
  - id: valueTrackerValueTemplates_list
    intent: List value tracker templates
    question: What value tracker templates are available?
  - id: valueTrackerValueTemplates_retrieve
    intent: Get a value tracker template
    question: What does a specific value tracker template contain?
  - id: valueTrackerValueTemplatesCalculation_list
    intent: Calculate a value tracker template's value
    question: How much value would a use case generate using a given template?
  phrasing_ops: 21
  slug: datarobot-value-tracker-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The following endpoints outline how to manage vector databases.
  name: DataRobot Vector Databases API
  phrasing_intents:
  - id: list_custom_model_embeddings_customModelEmbeddingValidations__get
    intent: List custom model embedding validations
    question: Which custom model embedding validations have I run for a use case?
  - id: create_custom_model_embedding_validation_customModelEmbeddingValidations__post
    intent: Validate a custom model embedding
    question: How do I test a custom model's embedding in the playground?
  - id: delete_custom_model_embedding_validation_customModelEmbeddingValidations__validationId___delete
    intent: Delete a custom model embedding validation
    question: How do I remove a custom model embedding validation?
  - id: get_custom_model_embedding_validation_customModelEmbeddingValidations__validationId___get
    intent: Check a custom model embedding validation
    question: Has my custom model embedding validation finished?
  - id: update_custom_model_validation_customModelEmbeddingValidations__validationId___patch
    intent: Edit a custom model embedding validation
    question: Can I change the timeout on an existing custom model embedding validation?
  - id: revalidate_custom_model_embedding_validation_customModelEmbeddingValidations__validationId__revalidate__post
    intent: Revalidate a custom model embedding
    question: How do I re-run validation on a custom model embedding?
  - id: list_custom_model_vector_database_validations_customModelVectorDatabaseValidations__get
    intent: List custom model vector database validations
    question: Which custom model vector database validations have I run?
  - id: create_custom_model_vector_database_validation_customModelVectorDatabaseValidations__post
    intent: Validate a custom model vector database
    question: How do I make a custom model vector database usable in the playground?
  phrasing_ops: 28
  slug: datarobot-vector-databases-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Manage AI workload deployments and their lifecycle.
  name: DataRobot Workloads API
  phrasing_intents:
  - id: listWorkloadResourceBundles
    intent: List compute resource bundles
    question: Which compute bundles are available to my user?
  - id: listWorkloads
    intent: List workloads
    question: Which workloads do I have access to?
  - id: createWorkload
    intent: Create a workload from an artifact
    question: How do I deploy an existing artifact as a new workload?
  - id: listWorkloadsStats
    intent: Get aggregated workload statistics
    question: What are the total counts of workloads by status?
  - id: deleteWorkload
    intent: Delete a workload permanently
    question: How do I delete a workload I no longer need?
  - id: getWorkload
    intent: Get a workload by ID
    question: How do I look up one workload by its ID?
  - id: updateWorkload
    intent: Rename, redescribe or reimportance a workload
    question: Can I change a workload's name or description?
  - id: listWorkloadEvents
    intent: List events for a workload
    question: What status changes and errors has a workload had?
  phrasing_ops: 26
  slug: datarobot-workloads-api
artifact_total: 281
common:
- group: agent
  href: https://artifacts.apis.io/datarobot/agentic-access/datarobot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datarobot-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/datarobot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/datarobot/conventions/datarobot-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/datarobot-conventions.yml
- group: design
  href: https://artifacts.apis.io/datarobot/errors/datarobot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datarobot-problem-types.yml
- group: build
  href: https://artifacts.apis.io/datarobot/integrations/datarobot-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/datarobot-integration-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.datarobot.com/blog/feed/
- group: design
  href: https://artifacts.apis.io/datarobot/rules/datarobot-rules.yml
  title: ''
  type: Spectral
  url: rules/datarobot-rules.yml
- group: design
  href: https://artifacts.apis.io/datarobot/json-ld/datarobot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datarobot-context.jsonld
- group: design
  href: https://artifacts.apis.io/datarobot/vocabulary/datarobot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datarobot-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/datarobot/data-model/datarobot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datarobot-data-model.yml
- group: auth
  href: https://artifacts.apis.io/datarobot/security/datarobot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/datarobot-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/datarobot/mcp/datarobot-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/datarobot-mcp.yml
- group: other
  href: https://artifacts.apis.io/datarobot/hosts/datarobot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datarobot-hosts.yml
- group: other
  href: https://artifacts.apis.io/datarobot/vendors/datarobot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datarobot-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.datarobot.com/newsroom/
- group: company
  title: ''
  type: Website
  url: https://datarobot.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.datarobot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.datarobot.com/en/docs/api/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.datarobot.com/en/docs/api/reference/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.datarobot.com/en/docs/api/dev-learning/api-quickstart.html
- group: operate
  title: ''
  type: Support
  url: https://community.datarobot.com
- group: company
  title: ''
  type: Blog
  url: https://www.datarobot.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/datarobot
- group: commercial
  title: ''
  type: Pricing
  url: https://www.datarobot.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datarobot.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datarobot.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.datarobot.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.datarobot.com
- group: operate
  href: https://artifacts.apis.io/datarobot/changelog/datarobot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/datarobot-changelog.yml
- group: build
  href: https://artifacts.apis.io/datarobot/packages/datarobot-packages.yml
  title: ''
  type: Packages
  url: packages/datarobot-packages.yml
- group: build
  href: https://artifacts.apis.io/datarobot/packages/datarobot-packages.yml
  title: ''
  type: SDKs
  url: packages/datarobot-packages.yml
- group: build
  href: https://artifacts.apis.io/datarobot/cli/datarobot-cli.yml
  title: ''
  type: CLI
  url: cli/datarobot-cli.yml
- group: agent
  href: https://artifacts.apis.io/datarobot/mcp/datarobot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/datarobot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/datarobot/llms/datarobot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datarobot-llms.txt
- group: agent
  href: https://artifacts.apis.io/datarobot/well-known/datarobot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datarobot-well-known.yml
- group: auth
  href: https://artifacts.apis.io/datarobot/authentication/datarobot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datarobot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/datarobot/scopes/datarobot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/datarobot-scopes.yml
- group: design
  href: https://artifacts.apis.io/datarobot/conventions/datarobot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/datarobot-conventions.yml
- group: design
  href: https://artifacts.apis.io/datarobot/lifecycle/datarobot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/datarobot-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.datarobot.com/en/docs/api/reference/changelogs/index.html
- group: design
  href: https://artifacts.apis.io/datarobot/conformance/datarobot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datarobot-conformance.yml
- group: auth
  href: https://artifacts.apis.io/datarobot/security/datarobot-trust-center.yml
  title: ''
  type: TrustCenterArtifact
  url: security/datarobot-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/datarobot/security/datarobot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datarobot-domain-security.yml
- group: other
  href: https://artifacts.apis.io/datarobot/ai-catalog/datarobot-ai-catalog.yml
  title: ''
  type: AICatalog
  url: ai-catalog/datarobot-ai-catalog.yml
- group: commercial
  href: https://artifacts.apis.io/datarobot/terms/datarobot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/datarobot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/datarobot/privacy/datarobot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datarobot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datarobot/compliance/datarobot-compliance.yml
  title: ''
  type: Attestations
  url: compliance/datarobot-compliance.yml
- group: other
  href: https://artifacts.apis.io/datarobot/eligibility/datarobot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/datarobot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/datarobot/ai-preferences/datarobot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/datarobot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/datarobot/data-license/datarobot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/datarobot-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: Docs page lists an OpenAPI specification link but the file returns 404, providing no machine‑readable contract.
  evidence:
  - status: 404
    url: https://docs.datarobot.com/en/docs/api/public-api/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: DataRobot is an enterprise AI platform for building, deploying, governing, and monitoring predictive and generative AI models and agentic workflows. It exposes a public REST API (v2), first-party Python and R clients, a `dr` command-line tool, and an MCP surface (Global MCP plus deployable standalone servers) that lets agentic coding environments call DataRobot tools and resources. Developers authenticate with personal API keys (bearer tokens) against regional endpoints (US/EU/JP), while OAuth 2.0 / OIDC via app.datarobot.com backs agent and integration auth. The platform covers AutoML, MLOps deployment and monitoring, model governance and compliance documentation, and code-first GenAI/agent development. Surfaced as a portfolio company of Norwest Venture Partners, Sapphire Ventures, and Techstars, and enriched by the API Evangelist pipeline.
image: https://www.datarobot.com/wp-content/uploads/2021/09/DataRobot-Logo.png
json_schemas:
- name: ActivityEventDescriptionsListResponse
  property_count: 5
  slug: datarobot-activity-event-descriptions-list-response
- name: AgentCardListResponse
  property_count: 5
  slug: datarobot-agent-card-list-response
- name: AgentChatCompletionRequest
  property_count: 4
  slug: datarobot-agent-chat-completion-request
- name: AgentChatCompletionResponse
  property_count: 3
  slug: datarobot-agent-chat-completion-response
- name: ApplicationTemplateCloneResponse
  property_count: 2
  slug: datarobot-application-template-clone-response
- name: ApplicationTemplateCreate
  property_count: 7
  slug: datarobot-application-template-create
- name: ApplicationTemplateListResponse
  property_count: 5
  slug: datarobot-application-template-list-response
- name: ApplicationTemplateMediaUpload
  property_count: 1
  slug: datarobot-application-template-media-upload
- name: ApplicationTemplateRepositoryUrlResponse
  property_count: 1
  slug: datarobot-application-template-repository-url-response
- name: ApplicationTemplateUpdate
  property_count: 6
  slug: datarobot-application-template-update
- name: ApplyEntitlementSetLeaseRequest
  property_count: 4
  slug: datarobot-apply-entitlement-set-lease-request
- name: ApprovalPolicyMatchResponse
  property_count: 5
  slug: datarobot-approval-policy-match-response
- name: ArtifactFormatted
  property_count: 13
  slug: datarobot-artifact-formatted
- name: ArtifactRepositoryFormatted
  property_count: 10
  slug: datarobot-artifact-repository-formatted
- name: ArtifactRepositoryListResponse
  property_count: 5
  slug: datarobot-artifact-repository-list-response
- name: AuditLogsRetrieveOneResponse
  property_count: 9
  slug: datarobot-audit-logs-retrieve-one-response
- name: AuditLogsRetrieveResponse
  property_count: 5
  slug: datarobot-audit-logs-retrieve-response
- name: AutomatedDocCreate
  property_count: 6
  slug: datarobot-automated-doc-create
- name: AutomatedDocListResponse
  property_count: 5
  slug: datarobot-automated-doc-list-response
- name: BatchPredictionJobCreate
  property_count: 31
  slug: datarobot-batch-prediction-job-create
- name: BatchPredictionJobDefinitionsCreate
  property_count: 34
  slug: datarobot-batch-prediction-job-definitions-create
- name: BatchPredictionJobDefinitionsUpdate
  property_count: 34
  slug: datarobot-batch-prediction-job-definitions-update
- name: BlenderRetrieveResponse
  property_count: 49
  slug: datarobot-blender-retrieve-response
- name: BlueprintResponse
  property_count: 12
  slug: datarobot-blueprint-response
- name: CalendarRecord
  property_count: 12
  slug: datarobot-calendar-record
- name: CatalogExtendedDetailsResponse
  property_count: 25
  slug: datarobot-catalog-extended-details-response
- name: ChangeRequestCreate
  property_count: 0
  slug: datarobot-change-request-create
- name: ChangeRequestResponse
  property_count: 19
  slug: datarobot-change-request-response
- name: ChangeRequestUpdate
  property_count: 3
  slug: datarobot-change-request-update
- name: ChunkDefinitionCreate
  property_count: 0
  slug: datarobot-chunk-definition-create
- name: ChunkDefinitionPaginatedResponse
  property_count: 5
  slug: datarobot-chunk-definition-paginated-response
- name: ChunkDefinitionResponse
  property_count: 10
  slug: datarobot-chunk-definition-response
- name: ClusterLicenseRetrieveResponseLicense
  property_count: 13
  slug: datarobot-cluster-license-retrieve-response-license
- name: ClusterLicenseRetrieveResponse
  property_count: 2
  slug: datarobot-cluster-license-retrieve-response
- name: ClusterLicenseUpdate
  property_count: 1
  slug: datarobot-cluster-license-update
- name: ComplianceDocTemplateCreate
  property_count: 4
  slug: datarobot-compliance-doc-template-create
- name: ComplianceDocTemplateUpdate
  property_count: 5
  slug: datarobot-compliance-doc-template-update
- name: ComputeShapInsightsRequest
  property_count: 7
  slug: datarobot-compute-shap-insights-request
- name: CreateCredentialsResponse
  property_count: 7
  slug: datarobot-create-credentials-response
- name: CreateCustomJobFromTemplateGallery
  property_count: 10
  slug: datarobot-create-custom-job-from-template-gallery
- name: CreateCustomJob
  property_count: 10
  slug: datarobot-create-custom-job
- name: CreateDriverRequest
  property_count: 8
  slug: datarobot-create-driver-request
- name: CreateMemorySpaceRequest
  property_count: 5
  slug: datarobot-create-memory-space-request
- name: CreatePredictionFromDataset
  property_count: 12
  slug: datarobot-create-prediction-from-dataset
- name: CreateSessionRequest
  property_count: 5
  slug: datarobot-create-session-request
- name: CreateSidecarModelMetricValidationRequest
  property_count: 12
  slug: datarobot-create-sidecar-model-metric-validation-request
- name: CredentialsBody
  property_count: 0
  slug: datarobot-credentials-body
- name: CredentialsListAssociationsResponse
  property_count: 5
  slug: datarobot-credentials-list-associations-response
- name: CredentialsUpdate
  property_count: 33
  slug: datarobot-credentials-update
- name: CustomApplication
  property_count: 24
  slug: datarobot-custom-application
- name: CustomApplicationSourceVersionCreate
  property_count: 8
  slug: datarobot-custom-application-source-version-create
- name: CustomApplicationSourceVersionUpdate
  property_count: 7
  slug: datarobot-custom-application-source-version-update
- name: CustomJobResponse
  property_count: 13
  slug: datarobot-custom-job-response
- name: CustomJobRunListResponse
  property_count: 5
  slug: datarobot-custom-job-run-list-response
- name: CustomJobRunResponse
  property_count: 12
  slug: datarobot-custom-job-run-response
- name: CustomModelCreate
  property_count: 23
  slug: datarobot-custom-model-create
- name: CustomModelLLMValidationResponse
  property_count: 17
  slug: datarobot-custom-model-llmvalidation-response
- name: CustomModelResponse
  property_count: 37
  slug: datarobot-custom-model-response
- name: CustomModelTestsResponse
  property_count: 20
  slug: datarobot-custom-model-tests-response
- name: CustomModelVersionCreateFromLatest
  property_count: 18
  slug: datarobot-custom-model-version-create-from-latest
- name: CustomModelVersionCreate
  property_count: 17
  slug: datarobot-custom-model-version-create
- name: CustomModelVersionResponse
  property_count: 23
  slug: datarobot-custom-model-version-response
- name: CustomScoringMetricCreate
  property_count: 4
  slug: datarobot-custom-scoring-metric-create
- name: CustomScoringMetricListResponse
  property_count: 5
  slug: datarobot-custom-scoring-metric-list-response
- name: CustomScoringMetricResponse
  property_count: 15
  slug: datarobot-custom-scoring-metric-response
- name: CustomScoringMetricVersionFilesResponse
  property_count: 4
  slug: datarobot-custom-scoring-metric-version-files-response
- name: CustomScoringMetricVersionListResponse
  property_count: 4
  slug: datarobot-custom-scoring-metric-version-list-response
- name: CustomScoringMetricVersionResponse
  property_count: 12
  slug: datarobot-custom-scoring-metric-version-response
- name: CustomTaskVersionCreateFromLatest
  property_count: 9
  slug: datarobot-custom-task-version-create-from-latest
- name: CustomTaskVersionCreate
  property_count: 8
  slug: datarobot-custom-task-version-create
- name: CustomTaskVersionResponse
  property_count: 18
  slug: datarobot-custom-task-version-response
- name: CustomTemplateCreatePayload
  property_count: 10
  slug: datarobot-custom-template-create-payload
- name: CustomTemplateEntity
  property_count: 11
  slug: datarobot-custom-template-entity
- name: CustomTemplateUpdatePayload
  property_count: 10
  slug: datarobot-custom-template-update-payload
- name: DataSliceRetrieveSubsetSizeResponse
  property_count: 7
  slug: datarobot-data-slice-retrieve-subset-size-response
- name: DataSourceRetrieveResponse
  property_count: 8
  slug: datarobot-data-source-retrieve-response
- name: DataStoreCredentialsWithCredentialsTypeSupport
  property_count: 5
  slug: datarobot-data-store-credentials-with-credentials-type-support
- name: DatasetDefPaginatedResponse
  property_count: 5
  slug: datarobot-dataset-def-paginated-response
- name: DatasetDefResponse
  property_count: 6
  slug: datarobot-dataset-def-response
- name: DatasetDefVersionPaginatedResponse
  property_count: 5
  slug: datarobot-dataset-def-version-paginated-response
- name: DatasetDescribePermissionsResponse
  property_count: 23
  slug: datarobot-dataset-describe-permissions-response
- name: Datasource
  property_count: 10
  slug: datarobot-datasource
- name: DatetimeModelDetailsResponse
  property_count: 56
  slug: datarobot-datetime-model-details-response
- name: DatetimeTrendPlotsCreate
  property_count: 6
  slug: datarobot-datetime-trend-plots-create
- name: DeleteSearchApiResponse
  property_count: 2
  slug: datarobot-delete-search-api-response
- name: DeploymentCreateFromLearningModel
  property_count: 8
  slug: datarobot-deployment-create-from-learning-model
- name: DeploymentCreateFromModelPackage
  property_count: 10
  slug: datarobot-deployment-create-from-model-package
- name: DeploymentRetrieveResponse
  property_count: 26
  slug: datarobot-deployment-retrieve-response
- name: DeploymentSettingsResponse
  property_count: 13
  slug: datarobot-deployment-settings-response
- name: DeploymentSettingsUpdate
  property_count: 13
  slug: datarobot-deployment-settings-update
- name: DriverConfigurationRetrieveResponse
  property_count: 13
  slug: datarobot-driver-configuration-retrieve-response
- name: DriverResponse
  property_count: 10
  slug: datarobot-driver-response
- name: EditSidecarModelMetricValidationRequest
  property_count: 11
  slug: datarobot-edit-sidecar-model-metric-validation-request
- name: EntitlementSetLeaseResponse
  property_count: 0
  slug: datarobot-entitlement-set-lease-response
- name: EntitlementSetLeasesRequest
  property_count: 5
  slug: datarobot-entitlement-set-leases-request
- name: EntitlementSetLeasesResponse
  property_count: 5
  slug: datarobot-entitlement-set-leases-response
- name: EntityTagCreate
  property_count: 2
  slug: datarobot-entity-tag-create
- name: EntityTagListResponse
  property_count: 5
  slug: datarobot-entity-tag-list-response
- name: EntityTagResponse
  property_count: 3
  slug: datarobot-entity-tag-response
- name: EntityTagUpdate
  property_count: 1
  slug: datarobot-entity-tag-update
- name: EvaluateEntitlementsRequest
  property_count: 1
  slug: datarobot-evaluate-entitlements-request
- name: EvaluateEntitlementsResponse
  property_count: 1
  slug: datarobot-evaluate-entitlements-response
- name: EvaluationDatasetConfigurationResponse
  property_count: 19
  slug: datarobot-evaluation-dataset-configuration-response
- name: EventResponse
  property_count: 9
  slug: datarobot-event-response
- name: FeatureTransform
  property_count: 5
  slug: datarobot-feature-transform
- name: FeaturelistResponse
  property_count: 8
  slug: datarobot-featurelist-response
- name: FullDatasetDetailsResponse
  property_count: 33
  slug: datarobot-full-dataset-details-response
- name: GenerateTransformationPlan
  property_count: 12
  slug: datarobot-generate-transformation-plan
- name: GenericRecipeFromDataset
  property_count: 0
  slug: datarobot-generic-recipe-from-dataset
- name: GetRegistereddeploymentsResponse
  property_count: 2
  slug: datarobot-get-registereddeployments-response
- name: GuardConfigurationCreate
  property_count: 27
  slug: datarobot-guard-configuration-create
- name: GuardConfigurationRetrieveResponse
  property_count: 36
  slug: datarobot-guard-configuration-retrieve-response
- name: GuardConfigurationUpdate
  property_count: 23
  slug: datarobot-guard-configuration-update
- name: GuardTemplateRetrieveResponse
  property_count: 33
  slug: datarobot-guard-template-retrieve-response
- name: HealthSettings
  property_count: 7
  slug: datarobot-health-settings
- name: ImageBuildFormattedList
  property_count: 5
  slug: datarobot-image-build-formatted-list
- name: ImageBuildFormatted
  property_count: 12
  slug: datarobot-image-build-formatted
- name: InputArtifact
  property_count: 6
  slug: datarobot-input-artifact
- name: LanguageModelDefinitionResponse
  property_count: 21
  slug: datarobot-language-model-definition-response
- name: ListCredentialsAssociationsResponse
  property_count: 5
  slug: datarobot-list-credentials-associations-response
- name: ListSearchStudyResponse
  property_count: 5
  slug: datarobot-list-search-study-response
- name: LLMBlueprintResponse
  property_count: 28
  slug: datarobot-llmblueprint-response
- name: LLMTestConfigurationResponse
  property_count: 13
  slug: datarobot-llmtest-configuration-response
- name: LLMTestResultResponse
  property_count: 18
  slug: datarobot-llmtest-result-response
- name: MemorySearch
  property_count: 9
  slug: datarobot-memory-search
- name: MemorySpaceResponse
  property_count: 11
  slug: datarobot-memory-space-response
- name: ModelCapabilitiesRetrieveResponse
  property_count: 33
  slug: datarobot-model-capabilities-retrieve-response
- name: ModelDetailsResponse
  property_count: 47
  slug: datarobot-model-details-response
- name: ModelReplacementSubmission
  property_count: 4
  slug: datarobot-model-replacement-submission
- name: ModelReplacementValidationRequest
  property_count: 2
  slug: datarobot-model-replacement-validation-request
- name: ModelReplacementValidationResponse
  property_count: 3
  slug: datarobot-model-replacement-validation-response
- name: ModelRocCurveResponse
  property_count: 6
  slug: datarobot-model-roc-curve-response
- name: ModelingFeatureResponse
  property_count: 25
  slug: datarobot-modeling-feature-response
- name: OtelMetricConfigCreatePayload
  property_count: 6
  slug: datarobot-otel-metric-config-create-payload
- name: OtelMetricConfigObject
  property_count: 7
  slug: datarobot-otel-metric-config-object
- name: OtelMetricConfigUpdatePayload
  property_count: 6
  slug: datarobot-otel-metric-config-update-payload
- name: OtelMetricValuesOverTimeSegmentByMultipleAttrsRequest
  property_count: 8
  slug: datarobot-otel-metric-values-over-time-segment-by-multiple-attrs-request
- name: OverallModerationConfigurationResponse
  property_count: 7
  slug: datarobot-overall-moderation-configuration-response
- name: OverallModerationConfigurationUpdate
  property_count: 5
  slug: datarobot-overall-moderation-configuration-update
- name: PatchApiV2MemoryMemoryspaceidSessionsSessionidRequest
  property_count: 1
  slug: datarobot-patch-api-v2-memory-memoryspaceid-sessions-sessionid-request
- name: PermutationFeatureImpactResponse
  property_count: 8
  slug: datarobot-permutation-feature-impact-response
- name: PostApiV2ProjectsRequest
  property_count: 1
  slug: datarobot-post-api-v2-projects-request
- name: PostApiV2ProjectsResponse
  property_count: 1
  slug: datarobot-post-api-v2-projects-response
- name: PostOauth2TokenRequest
  property_count: 3
  slug: datarobot-post-oauth2-token-request
- name: PostOauth2TokenResponse
  property_count: 4
  slug: datarobot-post-oauth2-token-response
- name: PPSImageMetadataResponse
  property_count: 9
  slug: datarobot-ppsimage-metadata-response
- name: PredictionDatasetRetrieveResponse
  property_count: 20
  slug: datarobot-prediction-dataset-retrieve-response
- name: PredictionFromCatalogDataset
  property_count: 14
  slug: datarobot-prediction-from-catalog-dataset
- name: PredictionUsageRetrieveResponse
  property_count: 5
  slug: datarobot-prediction-usage-retrieve-response
- name: PrimeModelDetailsRetrieveResponse
  property_count: 50
  slug: datarobot-prime-model-details-retrieve-response
- name: ProjectFeatureResponse
  property_count: 30
  slug: datarobot-project-feature-response
- name: ProjectSecondaryDatasetConfigResponse
  property_count: 12
  slug: datarobot-project-secondary-dataset-config-response
- name: RatingTableModelDetailsResponse
  property_count: 48
  slug: datarobot-rating-table-model-details-response
- name: RecipeFromDataSourceCreate
  property_count: 7
  slug: datarobot-recipe-from-data-source-create
- name: RecipePreviewResponse
  property_count: 10
  slug: datarobot-recipe-preview-response
- name: RecipeResponse
  property_count: 18
  slug: datarobot-recipe-response
- name: RecipeSettingsResponse
  property_count: 7
  slug: datarobot-recipe-settings-response
- name: ResourceRequestBundleListResponse
  property_count: 5
  slug: datarobot-resource-request-bundle-list-response
- name: ResourceRequestBundleResponse
  property_count: 15
  slug: datarobot-resource-request-bundle-response
- name: ResourceUsageResponse
  property_count: 4
  slug: datarobot-resource-usage-response
- name: RetrainDatetimeModel
  property_count: 12
  slug: datarobot-retrain-datetime-model
- name: RetrieveCredentialAssociationResponse
  property_count: 10
  slug: datarobot-retrieve-credential-association-response
- name: ReviewResponse
  property_count: 8
  slug: datarobot-review-response
- name: RunAgenticSearchRequest
  property_count: 9
  slug: datarobot-run-agentic-search-request
- name: RuntimeParameterListResponse
  property_count: 5
  slug: datarobot-runtime-parameter-list-response
- name: RuntimeParameterUpdate
  property_count: 1
  slug: datarobot-runtime-parameter-update
- name: SearchStudyResponse
  property_count: 27
  slug: datarobot-search-study-response
- name: SecondaryDatasetConfigResponse
  property_count: 11
  slug: datarobot-secondary-dataset-config-response
- name: SecondaryDatasetConfigUpdate
  property_count: 2
  slug: datarobot-secondary-dataset-config-update
- name: SecondaryDatasetsConfigListResponse
  property_count: 4
  slug: datarobot-secondary-datasets-config-list-response
- name: SessionResponse
  property_count: 8
  slug: datarobot-session-response
- name: SidecarModelMetricValidationResponse
  property_count: 22
  slug: datarobot-sidecar-model-metric-validation-response
- name: StatusListResponse
  property_count: 4
  slug: datarobot-status-list-response
- name: StatusRetrieveResponse
  property_count: 8
  slug: datarobot-status-retrieve-response
- name: SuggestedReviewersResponse
  property_count: 5
  slug: datarobot-suggested-reviewers-response
- name: TemplateResponse
  property_count: 12
  slug: datarobot-template-response
- name: TracingListResponse
  property_count: 6
  slug: datarobot-tracing-list-response
- name: TracingRetrieveResponse
  property_count: 11
  slug: datarobot-tracing-retrieve-response
- name: UpdateCustomJob
  property_count: 11
  slug: datarobot-update-custom-job
- name: UpdateDriverRequest
  property_count: 8
  slug: datarobot-update-driver-request
- name: UsageDataExport
  property_count: 9
  slug: datarobot-usage-data-export
- name: UserBlueprintsDetailedItem
  property_count: 25
  slug: datarobot-user-blueprints-detailed-item
- name: UserBlueprintsRetrieveResponse
  property_count: 25
  slug: datarobot-user-blueprints-retrieve-response
- name: VersionRetrieveResponse
  property_count: 3
  slug: datarobot-version-retrieve-response
jsonld:
- class_count: 7
  name: Datarobot Context
  property_count: 13
  slug: datarobot-context
layout: provider
modified: '2026-10-06'
name: DataRobot
nav: Providers
network: true
overview: 'DataRobot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 87 APIs, including DataRobot API, Datarobot Oss API, Homebrew API, and 84 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, MLOps, and Data Science.


  The DataRobot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DataRobot''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, changelog, and 43 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: DataRobot API Rules
  rule_count: 64
  severity_counts:
    error: 37
    hint: 0
    info: 6
    warn: 21
  slug: datarobot-rules
scopes:
- name: DataRobot Scopes
  scope_count: 3
  slug: datarobot-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 17.9
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 59.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.3
  coverage:
    artifact_dirs: 42
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 76.5
    developer_ergonomics: 69.2
    discoverability: 70.0
    operational_transparency: 40.5
  previous_composite: 62.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 12
      marker_coverage: 100.0
      total: 87
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/datarobot/datarobot-2026-07-25T211352.png
security:
- kind: authentication
  name: DataRobot Authentication
  slug: datarobot-authentication
  summary_line: http/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: DataRobot Domain Security
  slug: datarobot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: DataRobot Trust Center
  slug: datarobot-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: datarobot-create-and-start-autopilot
  slug: datarobot-create-and-start-autopilot
  url: https://artifacts.apis.io/datarobot/skills/datarobot-create-and-start-autopilot.md
- name: datarobot-create-notification-channel-and-policy
  slug: datarobot-create-notification-channel-and-policy
  url: https://artifacts.apis.io/datarobot/skills/datarobot-create-notification-channel-and-policy.md
- name: datarobot-deployment-create-and-retrieve
  slug: datarobot-deployment-create-and-retrieve
  url: https://artifacts.apis.io/datarobot/skills/datarobot-deployment-create-and-retrieve.md
slug: datarobot
tags:
- Company
- Artificial Intelligence
- Machine Learning
- MLOps
- Data Science
- AI Agents
- Predictive Analytics
- Generative AI
website: https://datarobot.com
---
