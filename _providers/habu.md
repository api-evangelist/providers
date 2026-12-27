---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - '{''url'': ''https://habu.com'', ''status'': 301, ''note'': ''declared website redirects to https://liveramp.com/ — a different registrable domain (habu.com -> liveramp.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Billable Configs API from Habu — 2 operation(s) for billable configs.
  name: Habu Billable Configs API
  phrasing_intents:
  - id: getBillableConfig
    intent: Get a source's billable config
    question: Is a given clean room or question run billed?
  - id: upsertBillableConfig
    intent: Set a source's billable config
    question: How do I stop billing for a question run?
  - id: deleteBillableConfig
    intent: Delete a billable config
    question: How do I remove a custom billable config?
  phrasing_ops: 3
  slug: habu-billable-configs-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Cleanroom API from Habu — 2 operation(s) for cleanroom.
  name: Habu Cleanroom API
  phrasing_intents:
  - id: createCleanRoomExecutionTemplateInstance
    intent: Create a clean room execution instance
    question: How do I start a clean room execution from a template?
  - id: getCleanRoomMeasurementExecutionInstance
    intent: Get a clean room execution instance
    question: Has my clean room execution finished?
  - id: cancelCleanRoomMeasurementExecutionInstance
    intent: Cancel a clean room execution instance
    question: How do I stop a running clean room measurement execution?
  phrasing_ops: 3
  slug: habu-cleanroom-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Cleanroom Datasets API from Habu — 5 operation(s) for cleanroom datasets.
  name: Habu Cleanroom Datasets API
  phrasing_intents:
  - id: getCleanroomDatasets
    intent: List datasets available in a cleanroom
    question: Which datasets can I assign to a cleanroom?
  - id: getCleanroomDatasetById
    intent: Get one cleanroom dataset
    question: How do I look up a single dataset in a cleanroom?
  - id: updateCleanroomDatasetById
    intent: Update a cleanroom dataset's mappings and filters
    question: Can I change the field mappings on a cleanroom dataset?
  - id: configureCleanroomDataset
    intent: Configure a cleanroom dataset from a data connection
    question: How do I create a cleanroom dataset from a data connection?
  - id: updateCleanroomDatasetPartnerAssignment
    intent: Control partner assignment of cleanroom datasets
    question: Can I stop partners from assigning cleanroom datasets?
  - id: getAllIdentifierTypes
    intent: List identifier types for field mapping
    question: What identifier types can I map fields to?
  phrasing_ops: 6
  slug: habu-cleanroom-datasets-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Cleanroom Destinations API from Habu — 3 operation(s) for cleanroom destinations.
  name: Habu Cleanroom Destinations API
  phrasing_intents:
  - id: listCleanroomDestinations
    intent: List destinations provisioned to a cleanroom
    question: Which partners have destinations provisioned to my cleanroom?
  - id: provisionCleanroomDestinations
    intent: Provision destinations to a cleanroom
    question: How do I connect partner accounts to a cleanroom?
  - id: deprovisionCleanroomDestination
    intent: Deprovision a destination from a cleanroom
    question: How do I disconnect a partner account from a cleanroom?
  - id: reviewDestinationProvisioningRequest
    intent: Approve or reject a destination provisioning request
    question: How do I approve a pending destination connection request?
  phrasing_ops: 4
  slug: habu-cleanroom-destinations-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Cleanroom Exports API from Habu — 4 operation(s) for cleanroom exports.
  name: Habu Cleanroom Exports API
  phrasing_intents:
  - id: getAllDataExportJobs
    intent: List cleanroom export jobs
    question: Which cleanroom export jobs exist in my organization?
  - id: createDataExportJobs
    intent: Create a cleanroom export job
    question: How do I export data from a cleanroom to a partner?
  - id: getDataExportJobRuns
    intent: List runs of a cleanroom export job
    question: Has my cleanroom export job finished?
  - id: changeJobStatus
    intent: Pause or resume a cleanroom export job
    question: Can I pause a cleanroom export job temporarily?
  - id: deleteDataExportJob
    intent: Delete a cleanroom export job
    question: How do I delete a cleanroom export job?
  phrasing_ops: 5
  slug: habu-cleanroom-exports-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Cleanroom Flow Runs API from Habu — 10 operation(s) for cleanroom flow runs.
  name: Habu Cleanroom Flow Runs API
  phrasing_intents:
  - id: resumeCleanroomFlowRun
    intent: Resume a paused cleanroom flow run
    question: How do I resume a cleanroom flow run that was paused?
  - id: replayCleanroomFlowRun
    intent: Replay a cleanroom flow run
    question: How do I replay a cleanroom flow run from a specific start level?
  - id: getCleanroomFlowRunStatus
    intent: Get the status of a cleanroom flow run
    question: Has my cleanroom flow run finished?
  - id: listCleanroomFlowRuns
    intent: List cleanroom flow runs
    question: Which flow runs have I run in a cleanroom flow?
  - id: createOrUpdateCleanroomFlowRun
    intent: Start a cleanroom flow run
    question: How do I start a cleanroom flow run?
  - id: getCleanroomFlowRunparameters
    intent: Get run parameters for a cleanroom flow
    question: What parameters does a cleanroom flow expect when run?
  - id: previewFlowRunParameters
    intent: Preview a cleanroom flow run without creating it
    question: Can I preview what a cleanroom flow run would include before creating it?
  - id: getCleanroomFlowRunByID
    intent: Fetch a cleanroom flow run
    question: How do I look up a cleanroom flow run by its ID?
  phrasing_ops: 11
  slug: habu-cleanroom-flow-runs-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Cleanroom Flows API from Habu — 10 operation(s) for cleanroom flows.
  name: Habu Cleanroom Flows API
  phrasing_intents:
  - id: getCleanroomFlow
    intent: Get a cleanroom flow's structure and version
    question: What does a cleanroom flow's structure and nodes look like?
  - id: createOrUpdateCleanroomFlow
    intent: Create or update a cleanroom flow
    question: How do I build a cleanroom flow from nodes and edges?
  - id: setCleanroomFlowVersion
    intent: Switch a flow to an existing version
    question: Can I roll back a cleanroom flow to an earlier version?
  - id: listCleanroomFlows
    intent: List cleanroom flows in a cleanroom
    question: Which cleanroom flows exist in my cleanroom?
  - id: assignCleanroomFlowDatasets
    intent: Assign datasets to nodes in a flow
    question: How do I attach datasets and field mappings to each node of a flow?
  - id: getDatasetOrganizations
    intent: Look up dataset organizations by UUID or name
    question: Which organization owns a given dataset UUID or name?
  - id: createFlowNodeExportJobs
    intent: Export cleanroom flow nodes to partner accounts
    question: How do I export the results of several question nodes in one cleanroom flow to partner accounts?
  - id: listFlowNodeExportJobs
    intent: List export jobs for flow nodes
    question: Which export jobs have been run for nodes in my flow?
  phrasing_ops: 12
  slug: habu-cleanroom-flows-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Cleanroom Partners API from Habu — 8 operation(s) for cleanroom partners.
  name: Habu Cleanroom Partners API
  phrasing_intents:
  - id: listPartnerInvitationsForInviter
    intent: List partner invitations in a cleanroom
    question: Which partner invitations have been sent out in a cleanroom?
  - id: cancelPartnerInvitationByEmail
    intent: Cancel a partner invitation by email
    question: How do I withdraw an invitation sent to a partner email address?
  - id: cancelPartnerInvitationById
    intent: Cancel a partner invitation by ID
    question: Can I revoke a partner invitation using its invitation ID?
  - id: addCleanroomPartner
    intent: Invite a partner to a cleanroom
    question: How do I invite a new partner to a cleanroom?
  - id: getAllCleanroomPartners
    intent: List all partners in a cleanroom
    question: Who are the partners in a cleanroom?
  - id: getCleanroomPartnerById
    intent: Get a cleanroom partner
    question: What are the details of one partner in a cleanroom?
  - id: deleteCleanroomPartner
    intent: Remove a partner from a cleanroom
    question: How do I remove a partner from a cleanroom?
  - id: getCleanroomPartnerRoles
    intent: List a partner's roles in a cleanroom
    question: What roles does a partner have in a cleanroom?
  phrasing_ops: 11
  slug: habu-cleanroom-partners-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Cleanroom Question Datasets API from Habu — 4 operation(s) for cleanroom question datasets.
  name: Habu Cleanroom Question Datasets API
  phrasing_intents:
  - id: getCleanroomStakeholders
    intent: List stakeholders of a cleanroom
    question: Who are the stakeholders assigned to a cleanroom?
  - id: getCleanroomQuestionDataTypeOptions
    intent: List data type options for a cleanroom question
    question: What data types can I choose for a cleanroom question?
  - id: assignCleanroomQuestionDatasetsOwnership
    intent: Assign dataset ownership for a cleanroom question
    question: How do I assign dataset ownership for a cleanroom question?
  - id: configureCleanroomQuestionDatasets
    intent: Configure and assign datasets to a cleanroom question
    question: How do I assign datasets to a cleanroom question?
  - id: getAllCleanroomQuestionDatasets
    intent: List datasets assigned to a cleanroom question
    question: Which datasets are assigned to a cleanroom question?
  phrasing_ops: 5
  slug: habu-cleanroom-question-datasets-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Cleanroom Question Permissions API from Habu — 1 operation(s) for cleanroom question permissions.
  name: Habu Cleanroom Question Permissions API
  phrasing_intents:
  - id: configureCleanRoomQuestionPermissions
    intent: Set a cleanroom question's permissions
    question: How do I change who can access a cleanroom question?
  - id: getCleanroomQuestionPermissions
    intent: Get a cleanroom question's permissions
    question: Who has access to a cleanroom question?
  phrasing_ops: 2
  slug: habu-cleanroom-question-permissions-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Cleanroom Question Result Shares API from Habu — 1 operation(s) for cleanroom question result shares.
  name: Habu Cleanroom Question Result Shares API
  phrasing_intents:
  - id: getCleanroomQuestionResultShares
    intent: List result sharing options for a cleanroom question
    question: Which parties can I share the results of a cleanroom question with?
  - id: upsertCleanRoomQuestionResultShares
    intent: Share a cleanroom question's results
    question: How do I share the results of a cleanroom question with a partner?
  phrasing_ops: 2
  slug: habu-cleanroom-question-result-shares-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Cleanroom Question Run Schedule API from Habu — 2 operation(s) for cleanroom question run schedule.
  name: Habu Cleanroom Question Run Schedule API
  phrasing_intents:
  - id: getCleanroomQuestionRunScheduleById
    intent: Get one cleanroom question run schedule
    question: When does a particular cleanroom question run schedule run?
  - id: deleteCleanroomQuestionRunScheduleById
    intent: Delete a cleanroom question run schedule
    question: How do I stop a cleanroom question from running on a schedule?
  - id: patchCleanroomQuestionRunScheduleById
    intent: Update a cleanroom question run schedule
    question: Can I change when a cleanroom question runs?
  - id: getCleanroomQuestionRunSchedules
    intent: List run schedules for a cleanroom question
    question: Which schedules are set up for a cleanroom question?
  - id: createCleanroomQuestionRunSchedule
    intent: Schedule a cleanroom question run
    question: How do I schedule a cleanroom question to run on a recurring basis?
  phrasing_ops: 5
  slug: habu-cleanroom-question-run-schedule-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Cleanroom Question Runs API from Habu — 10 operation(s) for cleanroom question runs.
  name: Habu Cleanroom Question Runs API
  phrasing_intents:
  - id: getAllCleanroomQuestionRuns
    intent: List runs of a Cleanroom Question
    question: Which Cleanroom Question Runs have been submitted for a given question?
  - id: createCleanroomQuestionRun
    intent: Run a Cleanroom Question
    question: How do I submit a new run of a Cleanroom Question?
  - id: getCleanroomQuestionRunById
    intent: Get a Cleanroom Question Run
    question: What status and metadata does a Cleanroom Question Run have?
  - id: updateCleanroomQuestionRunStatus
    intent: Update a question run's status
    question: How do I tell Habu the status of an in-progress question run?
  - id: deleteCleanroomQuestionRun
    intent: Delete a question run
    question: Can I delete a Cleanroom Question Run I no longer need?
  - id: getCleanroomQuestionRunData
    intent: Get a question run's result data
    question: How do I download the results of a Cleanroom Question Run?
  - id: getCleanroomQuestionRunOutputFile
    intent: Download a question run's output file
    question: Where do I download the output file for a Cleanroom Question Run?
  - id: getCleanroomQuestionRunDataCount
    intent: Count a question run's result rows
    question: How many result rows does a Cleanroom Question Run have?
  phrasing_ops: 12
  slug: habu-cleanroom-question-runs-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Cleanroom Question Tags API from Habu — 2 operation(s) for cleanroom question tags.
  name: Habu Cleanroom Question Tags API
  phrasing_intents:
  - id: getCleanroomQuestionTags
    intent: Get tags on a cleanroom question
    question: What tags are attached to a cleanroom question?
  - id: getCleanroomQuestionParameters
    intent: Get parameters of a cleanroom question
    question: Which parameters does a cleanroom question accept?
  phrasing_ops: 2
  slug: habu-cleanroom-question-tags-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Cleanroom Questions API from Habu — 5 operation(s) for cleanroom questions.
  name: Habu Cleanroom Questions API
  phrasing_intents:
  - id: addCleanroomQuestion
    intent: Add a question to a cleanroom
    question: How do I add a new question to an existing cleanroom?
  - id: getAllCleanroomQuestions
    intent: List questions in a cleanroom
    question: What questions have been added to a cleanroom?
  - id: getCleanroomQuestionById
    intent: Get a cleanroom question by ID
    question: How do I fetch one cleanroom question's details?
  - id: deleteCleanroomQuestion
    intent: Delete a cleanroom question
    question: How do I remove a question from a cleanroom?
  - id: updateCleanroomQuestionComputeCapacity
    intent: Change compute capacity of a cleanroom question
    question: How do I increase the compute capacity of a cleanroom question?
  - id: getCleanroomQuestion
    intent: Get a cleanroom question by cleanroom and question ID
    question: How do I fetch a cleanroom question using both IDs?
  - id: enableCleanroomQuestionSegmentation
    intent: Enable segmentation on a cleanroom question
    question: How do I turn on segmentation for a cleanroom question?
  - id: updateCleanroomQuestionSegmentation
    intent: Replace segmentation on a cleanroom question
    question: How do I replace the segmentation on a cleanroom question?
  phrasing_ops: 8
  slug: habu-cleanroom-questions-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Cleanroom Roles API from Habu — 2 operation(s) for cleanroom roles.
  name: Habu Cleanroom Roles API
  phrasing_intents:
  - id: getCleanroomRoles
    intent: List roles in a cleanroom
    question: Which roles are available in a cleanroom?
  - id: getCleanroomRoleById
    intent: Get a cleanroom role
    question: How do I look up one cleanroom role by ID?
  phrasing_ops: 2
  slug: habu-cleanroom-roles-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Cleanroom Users API from Habu — 3 operation(s) for cleanroom users.
  name: Habu Cleanroom Users API
  phrasing_intents:
  - id: addCleanroomUser
    intent: Add a user to a cleanroom
    question: How do I add a new user to a cleanroom?
  - id: getCleanroomUsers
    intent: List users in a cleanroom
    question: Who are the users in a given cleanroom?
  - id: getCleanroomUserById
    intent: Get a cleanroom user
    question: What role does a specific cleanroom user hold?
  - id: deleteCleanroomUser
    intent: Remove a user from a cleanroom
    question: How do I remove someone from a cleanroom?
  - id: updateCleanroomUserRole
    intent: Change a cleanroom user's role
    question: How do I change a cleanroom user's role?
  phrasing_ops: 5
  slug: habu-cleanroom-users-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Cleanrooms API from Habu — 4 operation(s) for cleanrooms.
  name: Habu Cleanrooms API
  phrasing_intents:
  - id: createCleanroom
    intent: Create a cleanroom
    question: How do I create a cleanroom for a customer integration?
  - id: getAllCleanrooms
    intent: List cleanrooms
    question: Which cleanrooms have been created for my customer integration?
  - id: getCleanroomById
    intent: Get a cleanroom
    question: What are the details of one cleanroom?
  - id: updateCleanroom
    intent: Update a cleanroom
    question: How do I change the end date of an existing cleanroom?
  - id: deleteCleanroom
    intent: Delete a cleanroom
    question: How do I delete a cleanroom?
  - id: getCleanroomTypes
    intent: List cleanroom types
    question: What types of cleanrooms can I create?
  - id: getCleanroomAssetDetails
    intent: Get a cleanroom's asset details
    question: What questions, datasets and stakeholders does a cleanroom have?
  phrasing_ops: 7
  slug: habu-cleanrooms-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Credential Sources API from Habu — 3 operation(s) for credential sources.
  name: Habu Credential Sources API
  phrasing_intents:
  - id: getAllCredentialSources
    intent: List credential sources
    question: Which credential sources have I created for my customer integration?
  - id: getCredentialSourceById
    intent: Get a credential source by ID
    question: How do I look up one credential source when I have its ID?
  - id: getCredentialSourceByName
    intent: Get a credential source by name
    question: Can I find a credential source by its name instead of its ID?
  phrasing_ops: 3
  slug: habu-credential-sources-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Data Connections API from Habu — 5 operation(s) for data connections.
  name: Habu Data Connections API
  phrasing_intents:
  - id: createDataConnection
    intent: Create a data connection
    question: How do I create a new data connection for a data source?
  - id: getAllDataConnections
    intent: List data connections
    question: Which data connections exist for my customer integration?
  - id: getDataConnectionById
    intent: Get a data connection
    question: What data type and credential does a particular data connection use?
  - id: updateDataConnection
    intent: Update a data connection
    question: Can I change the credential on an existing data connection?
  - id: deleteDataConnection
    intent: Delete a data connection
    question: How do I delete a data connection?
  - id: retryDataConnectionJob
    intent: Retry a data connection job
    question: Can I retry a failed job on a data connection?
  - id: getAllFieldConfigurations
    intent: List field configurations for a connection
    question: Which field mappings are configured for a data connection?
  - id: mapFieldConfigurations
    intent: Map fields on a data connection
    question: How do I map fields on a data connection?
  phrasing_ops: 9
  slug: habu-data-connections-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Data Source Parameters API from Habu — 1 operation(s) for data source parameters.
  name: Habu Data Source Parameters API
  phrasing_intents:
  - id: getAllDataSourceParameters
    intent: List data source parameters for a data type
    question: What parameters are configured for a data type on a data source?
  phrasing_ops: 1
  slug: habu-data-source-parameters-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Data Sources API from Habu — 2 operation(s) for data sources.
  name: Habu Data Sources API
  phrasing_intents:
  - id: getAllDataSources
    intent: List data sources for customer integration
    question: Which data sources can I create a customer integration connection from?
  - id: getDataSourceById
    intent: Get a data source by ID
    question: How do I look up one data source by its ID?
  phrasing_ops: 2
  slug: habu-data-sources-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Data Types API from Habu — 2 operation(s) for data types.
  name: Habu Data Types API
  phrasing_intents:
  - id: getAllDataTypes
    intent: List data types for a data source
    question: Which data types are available for a given data source?
  - id: getDataTypeById
    intent: Get one data type by ID
    question: What are the details of a single data type?
  phrasing_ops: 2
  slug: habu-data-types-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The DataConnectionViews API from Habu — 2 operation(s) for dataconnectionviews.
  name: Habu Data Connection Views API
  phrasing_intents:
  - id: createDataConnectionView
    intent: Create a data connection view
    question: How do I create a data connection view from a SQL query?
  - id: getAllDataConnectionViews
    intent: List data connection views
    question: Which data connection views exist in my organization?
  - id: getDataConnectionViewById
    intent: Get a data connection view
    question: How do I fetch one data connection view by ID?
  - id: updateDataConnectionView
    intent: Update a data connection view
    question: Can I change the SQL of an existing data connection view?
  - id: deleteDataConnectionView
    intent: Delete a data connection view
    question: How do I delete a data connection view?
  phrasing_ops: 5
  slug: habu-dataconnectionviews-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Destinations API from Habu — 3 operation(s) for destinations.
  name: Habu Destinations API
  phrasing_intents:
  - id: listDestinationPartners
    intent: List destination partners
    question: Which destination partners can I connect to?
  - id: listDestinations
    intent: List destination connections
    question: Which partner accounts have I connected?
  - id: createDestination
    intent: Create a destination connection
    question: How do I connect a partner account?
  - id: updateDestinationConnection
    intent: Update a destination connection
    question: Can I rename a partner account?
  - id: deleteDestinationConnection
    intent: Delete a destination connection
    question: How do I disconnect a partner account?
  phrasing_ops: 5
  slug: habu-destinations-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Flow Decision Configurations API from Habu — 1 operation(s) for flow decision configurations.
  name: Habu Flow Decision Configurations API
  phrasing_intents:
  - id: getFlowDecisionConfiguration
    intent: Get decision configurations for a cleanroom flow
    question: What conditions and retry settings are configured on the nodes of a cleanroom flow?
  - id: createOrUpdateFlowDecisionConfiguration
    intent: Create or update decision configurations for a flow
    question: How do I set conditions and retry settings on nodes in a cleanroom flow?
  - id: deleteFlowDecisionConfiguration
    intent: Delete decision configurations for a flow
    question: How do I remove decision configurations from a cleanroom flow?
  phrasing_ops: 3
  slug: habu-flow-decision-configurations-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Habu — 1 operation(s) for health.
  name: Habu Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the API is available
    question: Is the API up and reachable before I start sending authenticated requests?
  phrasing_ops: 1
  slug: habu-health-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Import Data Types API from Habu — 1 operation(s) for import data types.
  name: Habu Import Data Types API
  phrasing_intents:
  - id: getAllImportDataTypes
    intent: List import data types
    question: Which import data types can my organization use for data connections?
  phrasing_ops: 1
  slug: habu-import-data-types-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Intelligence API from Habu — 4 operation(s) for intelligence.
  name: Habu Intelligence API
  phrasing_intents:
  - id: getCleanroomIntelligence
    intent: Get intelligence bindings for a cleanroom
    question: Which Snowflake database and Metabase collection does a cleanroom use?
  - id: listLoadedIntelligenceQuestions
    intent: List questions with intelligence data loaded
    question: Which questions in a cleanroom have intelligence results loaded?
  - id: getCleanroomQuestionIntelligence
    intent: Get intelligence bindings for a cleanroom question
    question: What Snowflake and Metabase tables back a cleanroom question?
  - id: getFlowIntelligence
    intent: Resolve flow outputs to intelligence tables
    question: Which intelligence tables hold the outputs of a cleanroom flow?
  phrasing_ops: 4
  slug: habu-intelligence-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: For internal LiveRamp consumption. These operations are not part of the supported external customer contract and may change without notice.
  name: Habu Internal API
  phrasing_intents:
  - id: getCleanroomIntelligence
    intent: Get intelligence bindings for a cleanroom
    question: Which Snowflake database and Metabase collection does a cleanroom use?
  - id: listLoadedIntelligenceQuestions
    intent: List questions with intelligence data loaded
    question: Which questions have intelligence results loaded into a cleanroom?
  - id: getCleanroomQuestionIntelligence
    intent: Get intelligence bindings for a cleanroom question
    question: What Snowflake and Metabase tables back a cleanroom question?
  - id: getFlowIntelligence
    intent: Resolve a flow's outputs to intelligence tables
    question: Which Snowflake tables hold the outputs of a cleanroom flow?
  phrasing_ops: 4
  slug: habu-internal-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Invitations API from Habu — 3 operation(s) for invitations.
  name: Habu Invitations API
  phrasing_intents:
  - id: listPartnerInvitationsForInviter
    intent: List partner invitations for a cleanroom
    question: Which partners have been invited to my cleanroom?
  - id: cancelPartnerInvitationByEmail
    intent: Cancel a partner invitation by email
    question: How do I withdraw an invitation sent to a partner email?
  - id: cancelPartnerInvitationById
    intent: Cancel a partner invitation by ID
    question: Can I revoke a specific partner invitation using its ID?
  - id: addCleanroomPartner
    intent: Invite a partner to a cleanroom
    question: How do I add a new partner to an existing cleanroom?
  phrasing_ops: 4
  slug: habu-invitations-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Organization Credentials API from Habu — 2 operation(s) for organization credentials.
  name: Habu Organization Credentials API
  phrasing_intents:
  - id: getAllOrganizationCredentials
    intent: List organization credentials
    question: Which organization credentials have been created for my customer integration?
  - id: createOrganizationCredential
    intent: Create an organization credential
    question: How do I add a new credential for my customer integration?
  - id: getOrganizationCredentialById
    intent: Get an organization credential
    question: How do I look up one organization credential by ID?
  - id: updateOrganizationCredential
    intent: Update an organization credential
    question: How do I change the credentials on an existing organization credential?
  - id: deleteOrganizationCredential
    intent: Delete an organization credential
    question: How do I remove an organization credential?
  phrasing_ops: 5
  slug: habu-organization-credentials-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Organization Users API from Habu — 1 operation(s) for organization users.
  name: Habu Organization Users API
  phrasing_intents:
  - id: getAllOrganizationUsers
    intent: List organization users
    question: Who are the users created for my organization?
  phrasing_ops: 1
  slug: habu-organization-users-api
- baseURL: https://api.habu.com/v1/
  baseurl_source: declared
  description: The Questions API from Habu — 3 operation(s) for questions.
  name: Habu Questions API
  phrasing_intents:
  - id: getQuestionDetails
    intent: Get a Clean Room question
    question: How do I see the details of a Clean Room question?
  - id: deleteQuestion
    intent: Delete a Clean Room question
    question: How do I delete a Clean Room question?
  - id: updateQuestion
    intent: Update a Clean Room question
    question: How do I edit an existing Clean Room question?
  - id: createQuestion
    intent: Create a Clean Room question
    question: How do I create a new question in a Clean Room?
  - id: getQuestionDataTypes
    intent: List data types a question can return
    question: What data types does a Clean Room question return?
  phrasing_ops: 5
  slug: habu-questions-api
artifact_total: 49
collections:
- collection_type: open
  name: External APIs for Customer Integration
  slug: open-habu-clean-room-api
common:
- group: other
  title: LiveRamp
  type: ParentCompany
  url: https://apis.io/providers/liveramp/
- group: other
  href: https://artifacts.apis.io/habu/capabilities/habu-capability-edges.yml
  title: Habu Business Capability Map
  type: CapabilityMap
  url: capabilities/habu-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.liveramp.com/clean-room-api
- group: docs
  title: ''
  type: APIReference
  url: https://developers.liveramp.com/clean-room-api/reference/clean-room-api-endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.liveramp.com/clean-room-api/reference/python-tutorial-for-creating-and-running-questions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/liveramp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liveramp.com/liveramp-terms-of-service/
- group: start
  title: ''
  type: Login
  url: https://console.habu.com/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.liveramp.com/
- group: design
  href: https://artifacts.apis.io/habu/lifecycle/habu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/habu-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/habu/changelog/habu-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/habu-changelog.yml
- group: build
  href: https://artifacts.apis.io/habu/packages/habu-packages.yml
  title: ''
  type: Packages
  url: packages/habu-packages.yml
- group: build
  href: https://artifacts.apis.io/habu/packages/habu-packages.yml
  title: ''
  type: SDKs
  url: packages/habu-packages.yml
- group: design
  href: https://artifacts.apis.io/habu/conventions/habu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/habu-conventions.yml
- group: design
  href: https://artifacts.apis.io/habu/errors/habu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/habu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/habu/conformance/habu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/habu-conformance.yml
- group: design
  href: https://artifacts.apis.io/habu/data-model/habu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/habu-data-model.yml
- group: operate
  href: https://artifacts.apis.io/habu/rate-limits/habu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/habu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/habu/plans/habu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/habu-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/habu/llms/habu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/habu-llms.txt
- group: other
  href: https://artifacts.apis.io/habu/overlays/habu-clean-room-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/habu-clean-room-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/habu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/habu/scopes/habu-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/habu-scopes.yml
- group: auth
  href: https://artifacts.apis.io/habu/authentication/habu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/habu-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://habu.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.liveramp.com/clean-room-api
- group: company
  title: ''
  type: Blog
  url: https://liveramp.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://liveramp.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://liveramp.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liveramp.com/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.liveramp.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.liveramp.com/
- group: auth
  title: ''
  type: Security
  url: https://liveramp.com/security/bug-bounty
- group: auth
  href: https://artifacts.apis.io/habu/security/habu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/habu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/habu/security/habu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/habu-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/habu/security/habu-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/habu-trust-center.yml
created: '2026-07-17'
description: 'Habu was a data clean room and data collaboration company, founded in 2017 and headquartered in San Francisco, that let brands, publishers, and media platforms run privacy-safe joins and analytics on each other''s first-party data without moving or exposing raw records. In January 2024 Habu was acquired by LiveRamp, and the product now ships as LiveRamp Clean Room within the LiveRamp data collaboration network. The habu.com marketing domain 301-redirects to liveramp.com and the old docs.habu.com / developer.habu.com hosts no longer resolve, but the product API itself is still very much alive on Habu''s own infrastructure: api.habu.com/v1 answers today, and LiveRamp publishes its full 151-operation OpenAPI 3.0.0 contract — titled "External APIs for Customer Integration", contact platform_admin@habu.com — under developers.liveramp.com. The console is still Habu-branded at console.habu.com. This profile originated as a portfolio-lead stub (backed by Norwest Venture Partners and
  Wing Venture Capital) and is enriched here from that live, publicly documented surface plus the security and compliance posture inherited by LiveRamp.'
finops:
- has_sources: true
  method: derived
  name: Habu Finops
  primary_unit: annual token commitment
  service_category: ''
  slug: habu-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/habu.png
layout: provider
mcp_servers:
- description: 'Habu itself ships no MCP server: api.habu.com/mcp returns 404 and there is no Habu-branded MCP endpoint. Two MCP endpoints exist on the acquirer''s infrastructure and both cover the Clean Room API docu'
  name: Habu MCP Server
  slug: habu-mcp-yml
modified: '2026-08-12'
name: Habu
nav: Providers
network: true
overview: 'Habu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Billable Configs API, Cleanroom API, Cleanroom Datasets API, and 31 more. Tagged areas include Company, Data Clean Room, Data Collaboration, Advertising, and Privacy.


  The Habu catalog on APIs.io includes 1 Spectral governance ruleset.


  Habu''s developer surface includes API reference, getting-started guide, changelog, authentication, documentation, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: Habu Plans Pricing
  plan_count: 3
  slug: habu-plans-pricing
- name: Habu Price Estimates
  plan_count: 0
  slug: habu-price-estimates
random_paper: 16
rate_limits:
- limit_count: 3
  name: Habu Rate Limits
  slug: habu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Habu API Rules
  rule_count: 68
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 14
  slug: habu-rules
scopes:
- name: Habu Scopes
  scope_count: 0
  slug: habu-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: exemplar
  composite: 68.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.01
  coverage:
    artifact_dirs: 32
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 57.3
    developer_ergonomics: 64.5
    discoverability: 71.7
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 68.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 34
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: sox
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/habu/habu-2026-07-25T220519.png
security:
- kind: authentication
  name: Habu Authentication
  slug: habu-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Habu Domain Security
  slug: habu-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Habu Vulnerability Disclosure
  slug: habu-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: Habu Trust Center
  slug: habu-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, GDPR, CCPA, SOX
skill_count: 3
skills:
- name: habu-provision-a-data-connection
  slug: habu-provision-a-data-connection
  url: https://artifacts.apis.io/habu/skills/habu-provision-a-data-connection.md
- name: habu-run-a-cleanroom-question
  slug: habu-run-a-cleanroom-question
  url: https://artifacts.apis.io/habu/skills/habu-run-a-cleanroom-question.md
- name: habu-set-up-a-cleanroom-collaboration
  slug: habu-set-up-a-cleanroom-collaboration
  url: https://artifacts.apis.io/habu/skills/habu-set-up-a-cleanroom-collaboration.md
slug: habu
tags:
- Company
- Data Clean Room
- Data Collaboration
- Advertising
- Privacy
- Identity
- Marketing
- Analytics
website: https://habu.com
---
