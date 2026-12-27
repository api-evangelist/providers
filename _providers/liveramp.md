---
access_model:
  confidence: high
  label: Enterprise · Consumption-based, quoted · Service Account provisioned by a representative
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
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
    idempotency: documented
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
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 82
  human_in_the_loop: 0
  name: LiveRamp Agentic Access
  operation_count: 188
  slug: liveramp-agentic-access
  summary_line: 188 operations · 82 acting
api_count: 3
apis:
- description: Privacy-first, PII-based authentication API enabling programmatic addressability without third-party cookies via RampID envelopes. Publishes no OpenAPI. LiveRamp has deprecated the ATS Mobile SDK with
  name: LiveRamp Authenticated Traffic Solution (ATS) API
  slug: ats-api
- description: Identity resolution API that resolves offline PII data into stable AbiliTec links for enterprise customer-database unification, via a Match endpoint (plaintext PII) and a Lookup endpoint (hashed input
  name: LiveRamp AbiliTec API
  slug: abilitec-api
- description: API for matching data to the LiveRamp Identity Graph, including identity envelope creation and decryption, RampID transcoding between pseudonymous identifiers, and batch match/lookup calls returning d
  name: LiveRamp RampID API
  slug: rampid-api
- description: API enabling platforms to host third-party segments from the LiveRamp Data Marketplace and access detailed segment metadata. Currently on v3, from which a segment-details route has been removed and de
  name: LiveRamp Data Marketplace Buyer API
  slug: datamarketplace-buyer-api
- description: General-availability API for data sellers in the LiveRamp Data Marketplace — create and search segments using an Activation API first-party segmentID, update segment metadata, enable segments for comb
  name: LiveRamp Data Seller API
  slug: data-seller-api
- description: Automates Python, PySpark and BigQuery jobs running in LiveRamp's Safe Haven Analytics Environment, so analytics workloads can be scheduled and monitored programmatically instead of through the Job Ma
  name: LiveRamp Safe Haven Job Management API
  slug: job-management-api
- description: Beta API giving customers visibility into the state of their LiveRamp data pipelines. In beta as of this profile; publishes no OpenAPI.
  name: LiveRamp Data Pipeline Visibility API (Beta)
  slug: data-pipeline-visibility-api
- description: Service enabling SSPs to decrypt RampID identity envelopes into DSP-specific identifiers for programmatic activation. Documented on its own ReadMe site rather than the main developer portal.
  name: LiveRamp Sidecar
  slug: sidecar
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Billable Configs API from LiveRamp — 2 operation(s) for billable configs.
  name: LiveRamp Billable Configs API
  phrasing_intents:
  - id: getBillableConfig
    intent: Get a source's billable config
    question: Is a given clean room or question run billed?
  - id: upsertBillableConfig
    intent: Set a source's billable config
    question: How do I stop billing for a question run?
  - id: deleteBillableConfig
    intent: Delete a source's billable config
    question: How do I remove a custom billable config?
  phrasing_ops: 3
  slug: liveramp-billable-configs-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Cleanroom API from LiveRamp — 2 operation(s) for cleanroom.
  name: LiveRamp Cleanroom API
  phrasing_intents:
  - id: createCleanRoomExecutionTemplateInstance
    intent: Create a clean room execution instance
    question: How do I start a clean room measurement run from a template?
  - id: getCleanRoomMeasurementExecutionInstance
    intent: Check a clean room execution instance
    question: Has my clean room measurement run finished?
  - id: cancelCleanRoomMeasurementExecutionInstance
    intent: Cancel a clean room execution instance
    question: How do I stop a clean room measurement run that is still running?
  phrasing_ops: 3
  slug: liveramp-cleanroom-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Cleanroom Datasets API from LiveRamp — 5 operation(s) for cleanroom datasets.
  name: LiveRamp Cleanroom Datasets API
  phrasing_intents:
  - id: getCleanroomDatasets
    intent: List datasets available in a cleanroom
    question: Which datasets can I assign to a cleanroom?
  - id: getCleanroomDatasetById
    intent: Get one cleanroom dataset
    question: How do I see the field mappings of one cleanroom dataset?
  - id: updateCleanroomDatasetById
    intent: Update a cleanroom dataset's mappings and filters
    question: How do I change the field mappings on a cleanroom dataset?
  - id: configureCleanroomDataset
    intent: Configure a cleanroom dataset from a data connection
    question: How do I create a cleanroom dataset from a data connection?
  - id: updateCleanroomDatasetPartnerAssignment
    intent: Control whether partners can assign a dataset
    question: How do I stop partners from assigning a cleanroom dataset?
  - id: getAllIdentifierTypes
    intent: List identifier types for field mapping
    question: What identifier types can I map fields to when configuring a data connection?
  phrasing_ops: 6
  slug: liveramp-cleanroom-datasets-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Cleanroom Destinations API from LiveRamp — 3 operation(s) for cleanroom destinations.
  name: LiveRamp Cleanroom Destinations API
  phrasing_intents:
  - id: listCleanroomDestinations
    intent: List destinations in a cleanroom
    question: Which partner accounts have destinations provisioned in my cleanroom?
  - id: provisionCleanroomDestinations
    intent: Provision destinations to a cleanroom
    question: How do I connect partner accounts to a cleanroom?
  - id: deprovisionCleanroomDestination
    intent: Deprovision a destination from a cleanroom
    question: How do I disconnect a partner account from a cleanroom?
  - id: reviewDestinationProvisioningRequest
    intent: Approve or reject a destination request
    question: How do I approve a pending destination connection request?
  phrasing_ops: 4
  slug: liveramp-cleanroom-destinations-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Cleanroom Exports API from LiveRamp — 4 operation(s) for cleanroom exports.
  name: LiveRamp Cleanroom Exports API
  phrasing_intents:
  - id: getAllDataExportJobs
    intent: List cleanroom export jobs
    question: Which cleanroom export jobs does my organization have?
  - id: createDataExportJobs
    intent: Create a cleanroom export job
    question: How do I export a cleanroom dataset to a partner account?
  - id: getDataExportJobRuns
    intent: List runs of an export job
    question: Did my cleanroom export job finish successfully?
  - id: changeJobStatus
    intent: Activate or pause an export job
    question: Can I pause a cleanroom export job without deleting it?
  - id: deleteDataExportJob
    intent: Delete a cleanroom export job
    question: How do I remove a cleanroom export job I no longer need?
  phrasing_ops: 5
  slug: liveramp-cleanroom-exports-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Cleanroom Flow Runs API from LiveRamp — 10 operation(s) for cleanroom flow runs.
  name: LiveRamp Cleanroom Flow Runs API
  phrasing_intents:
  - id: resumeCleanroomFlowRun
    intent: Resume a paused cleanroom flow run
    question: How do I continue a cleanroom flow run that was paused?
  - id: replayCleanroomFlowRun
    intent: Replay a cleanroom flow run
    question: How do I replay a cleanroom flow run from a specific node?
  - id: getCleanroomFlowRunStatus
    intent: Check a cleanroom flow run's status
    question: Has my cleanroom flow run finished?
  - id: listCleanroomFlowRuns
    intent: List cleanroom flow runs
    question: Which flow runs have been run in a cleanroom flow?
  - id: createOrUpdateCleanroomFlowRun
    intent: Run a Cleanroom Flow
    question: How do I kick off a data flow in a Cleanroom?
  - id: getCleanroomFlowRunparameters
    intent: Get a cleanroom flow's run parameters
    question: What parameters does a cleanroom flow expect for a run?
  - id: previewFlowRunParameters
    intent: Preview a cleanroom flow run's parameters
    question: What would a cleanroom flow run cost and how many partitions would it use?
  - id: getCleanroomFlowRunByID
    intent: Fetch a cleanroom flow run
    question: What metadata is stored on a cleanroom flow run?
  phrasing_ops: 11
  slug: liveramp-cleanroom-flow-runs-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Cleanroom Flows API from LiveRamp — 10 operation(s) for cleanroom flows.
  name: LiveRamp Cleanroom Flows API
  phrasing_intents:
  - id: getCleanroomFlow
    intent: Get a cleanroom flow's structure
    question: What does a cleanroom flow look like, with its nodes and edges?
  - id: createOrUpdateCleanroomFlow
    intent: Create or update a cleanroom flow
    question: How do I build a new cleanroom flow for a cleanroom?
  - id: setCleanroomFlowVersion
    intent: Switch a flow to an existing version
    question: Can I roll back a cleanroom flow to an earlier version?
  - id: listCleanroomFlows
    intent: List cleanroom flows in a cleanroom
    question: Which cleanroom flows exist in my cleanroom?
  - id: assignCleanroomFlowDatasets
    intent: Assign datasets to a cleanroom flow
    question: How do I attach datasets and field mappings to a cleanroom flow?
  - id: getDatasetOrganizations
    intent: Look up dataset organizations by UUID or name
    question: Which organization owns a dataset I have the UUID or name of?
  - id: createFlowNodeExportJobs
    intent: Export flow node results to partner accounts
    question: How do I export the results of several nodes in a cleanroom flow to partner accounts?
  - id: listFlowNodeExportJobs
    intent: List export jobs for flow nodes
    question: Which export jobs have run for certain nodes in a cleanroom flow?
  phrasing_ops: 12
  slug: liveramp-cleanroom-flows-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Cleanroom Partners API from LiveRamp — 8 operation(s) for cleanroom partners.
  name: LiveRamp Cleanroom Partners API
  phrasing_intents:
  - id: listPartnerInvitationsForInviter
    intent: List partner invitations in a cleanroom
    question: Who has been invited to my cleanroom?
  - id: cancelPartnerInvitationByEmail
    intent: Cancel a partner invitation by email
    question: How do I withdraw an invitation sent to the wrong partner email?
  - id: cancelPartnerInvitationById
    intent: Cancel a partner invitation by ID
    question: Can I revoke a partner invitation using its invitation ID?
  - id: addCleanroomPartner
    intent: Invite a partner to a cleanroom
    question: How do I add a new partner to a cleanroom?
  - id: getAllCleanroomPartners
    intent: List all partners in a cleanroom
    question: Which cleanroom partners are in my cleanroom?
  - id: getCleanroomPartnerById
    intent: Get a cleanroom partner
    question: What are the details of one cleanroom partner?
  - id: deleteCleanroomPartner
    intent: Remove a partner from a cleanroom
    question: How do I remove a partner from a cleanroom?
  - id: getCleanroomPartnerRoles
    intent: List a partner's roles in a cleanroom
    question: What roles does a cleanroom partner hold?
  phrasing_ops: 11
  slug: liveramp-cleanroom-partners-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Cleanroom Question Datasets API from LiveRamp — 4 operation(s) for cleanroom question datasets.
  name: LiveRamp Cleanroom Question Datasets API
  phrasing_intents:
  - id: getCleanroomStakeholders
    intent: List stakeholders of a cleanroom
    question: Who are the stakeholders of a cleanroom that need datasets assigned?
  - id: getCleanroomQuestionDataTypeOptions
    intent: List data type options for a cleanroom question
    question: What data type options are available for a cleanroom question?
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
  slug: liveramp-cleanroom-question-datasets-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Cleanroom Question Permissions API from LiveRamp — 1 operation(s) for cleanroom question permissions.
  name: LiveRamp Cleanroom Question Permissions API
  phrasing_intents:
  - id: configureCleanRoomQuestionPermissions
    intent: Set a cleanroom question's permissions
    question: How do I grant or revoke access to a cleanroom question?
  - id: getCleanroomQuestionPermissions
    intent: Get a cleanroom question's permissions
    question: Who currently has access to a cleanroom question?
  phrasing_ops: 2
  slug: liveramp-cleanroom-question-permissions-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Cleanroom Question Result Shares API from LiveRamp — 1 operation(s) for cleanroom question result shares.
  name: LiveRamp Cleanroom Question Result Shares API
  phrasing_intents:
  - id: getCleanroomQuestionResultShares
    intent: List result sharing options for a cleanroom question
    question: Which organizations can I share a cleanroom question's results with?
  - id: upsertCleanRoomQuestionResultShares
    intent: Share a cleanroom question's results
    question: How do I share the results of a cleanroom question with an organization?
  phrasing_ops: 2
  slug: liveramp-cleanroom-question-result-shares-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Cleanroom Question Run Schedule API from LiveRamp — 2 operation(s) for cleanroom question run schedule.
  name: LiveRamp Cleanroom Question Run Schedule API
  phrasing_intents:
  - id: getCleanroomQuestionRunScheduleById
    intent: Get one run schedule for a cleanroom question
    question: When does a particular scheduled run of my cleanroom question run?
  - id: deleteCleanroomQuestionRunScheduleById
    intent: Delete a run schedule for a cleanroom question
    question: How do I stop a cleanroom question from running on a schedule?
  - id: patchCleanroomQuestionRunScheduleById
    intent: Update a run schedule for a cleanroom question
    question: Can I change the days a cleanroom question runs on?
  - id: getCleanroomQuestionRunSchedules
    intent: List run schedules for a cleanroom question
    question: Which schedules are set up for a cleanroom question?
  - id: createCleanroomQuestionRunSchedule
    intent: Create a run schedule for a cleanroom question
    question: How do I schedule a cleanroom question to run weekly?
  phrasing_ops: 5
  slug: liveramp-cleanroom-question-run-schedule-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Cleanroom Question Runs API from LiveRamp — 10 operation(s) for cleanroom question runs.
  name: LiveRamp Cleanroom Question Runs API
  phrasing_intents:
  - id: getAllCleanroomQuestionRuns
    intent: List runs of a Cleanroom Question
    question: Which runs have been submitted for a Cleanroom Question?
  - id: createCleanroomQuestionRun
    intent: Start a run of a Cleanroom Question
    question: How do I kick off a run of a Cleanroom Question?
  - id: getCleanroomQuestionRunById
    intent: Get a Cleanroom Question run
    question: What status and metadata does one Cleanroom Question run have?
  - id: updateCleanroomQuestionRunStatus
    intent: Update a Cleanroom Question run's status
    question: How do I tell Habu the status of an in-progress Cleanroom Question run?
  - id: deleteCleanroomQuestionRun
    intent: Delete a Cleanroom Question run
    question: Can I delete a Cleanroom Question run I no longer need?
  - id: getCleanroomQuestionRunData
    intent: Get the result rows of a run
    question: How do I download the result rows from a Cleanroom Question run?
  - id: getCleanroomQuestionRunOutputFile
    intent: Download a run's output file
    question: Where do I download the output file of a Cleanroom Question run?
  - id: getCleanroomQuestionRunDataCount
    intent: Count the result rows of a run
    question: How many result rows did a Cleanroom Question run produce?
  phrasing_ops: 12
  slug: liveramp-cleanroom-question-runs-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Cleanroom Question Tags API from LiveRamp — 2 operation(s) for cleanroom question tags.
  name: LiveRamp Cleanroom Question Tags API
  phrasing_intents:
  - id: getCleanroomQuestionTags
    intent: Get tags on a Cleanroom question
    question: What tags are attached to a Cleanroom question?
  - id: getCleanroomQuestionParameters
    intent: Get parameters of a Cleanroom question
    question: What parameters does a Cleanroom question use?
  phrasing_ops: 2
  slug: liveramp-cleanroom-question-tags-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Cleanroom Questions API from LiveRamp — 5 operation(s) for cleanroom questions.
  name: LiveRamp Cleanroom Questions API
  phrasing_intents:
  - id: addCleanroomQuestion
    intent: Add a question to a cleanroom
    question: How do I add a new question to an existing cleanroom?
  - id: getAllCleanroomQuestions
    intent: List questions in a cleanroom
    question: What questions have been asked in a cleanroom?
  - id: getCleanroomQuestionById
    intent: Fetch a cleanroom question by ID
    question: How do I look up one cleanroom question by its ID?
  - id: deleteCleanroomQuestion
    intent: Delete a cleanroom question
    question: How do I delete a question from a cleanroom?
  - id: updateCleanroomQuestionComputeCapacity
    intent: Change compute capacity of a cleanroom question
    question: How do I increase the compute capacity for a cleanroom question?
  - id: getCleanroomQuestion
    intent: Fetch a cleanroom question by cleanroom and question ID
    question: How do I fetch a cleanroom question using both the cleanroom and question IDs?
  - id: enableCleanroomQuestionSegmentation
    intent: Enable segmentation on a cleanroom question
    question: How do I turn on segmentation for a cleanroom question?
  - id: updateCleanroomQuestionSegmentation
    intent: Replace a cleanroom question's segmentation
    question: How do I replace the segmentation on a cleanroom question?
  phrasing_ops: 8
  slug: liveramp-cleanroom-questions-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Cleanroom Roles API from LiveRamp — 2 operation(s) for cleanroom roles.
  name: LiveRamp Cleanroom Roles API
  phrasing_intents:
  - id: getCleanroomRoles
    intent: List roles in a cleanroom
    question: Which roles are available in my cleanroom?
  - id: getCleanroomRoleById
    intent: Get one cleanroom role
    question: What does a specific cleanroom role allow?
  phrasing_ops: 2
  slug: liveramp-cleanroom-roles-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Cleanroom Users API from LiveRamp — 3 operation(s) for cleanroom users.
  name: LiveRamp Cleanroom Users API
  phrasing_intents:
  - id: addCleanroomUser
    intent: Add a user to a cleanroom
    question: How do I invite a new user to a cleanroom?
  - id: getCleanroomUsers
    intent: List users in a cleanroom
    question: Who are the users in a particular cleanroom?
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
  slug: liveramp-cleanroom-users-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Cleanrooms API from LiveRamp — 4 operation(s) for cleanrooms.
  name: LiveRamp Cleanrooms API
  phrasing_intents:
  - id: createCleanroom
    intent: Create a cleanroom
    question: How do I create a cleanroom for a customer integration?
  - id: getAllCleanrooms
    intent: List cleanrooms for customer integration
    question: Which cleanrooms have been created for my customer integration?
  - id: getCleanroomById
    intent: Get a cleanroom by ID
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
  slug: liveramp-cleanrooms-api
- baseURL: https://api.liveramp.com/activation
  baseurl_source: declared
  description: The Configure Distributions API from LiveRamp — 4 operation(s) for configure distributions.
  name: LiveRamp Configure Distributions API
  phrasing_intents:
  - id: CreateV2/DistributionManager
    intent: Create a distribution manager
    question: How do I create a distribution manager for an integration connection?
  - id: GetV2/DistributionManagers
    intent: List distribution managers
    question: Which distribution managers exist in my activation account?
  - id: GetV2/DistributionManager
    intent: Get a distribution manager
    question: What status is a particular distribution manager in?
  - id: ModifyV2/DistributionManager
    intent: Update a distribution manager
    question: How do I pause or reactivate a distribution manager?
  - id: DeleteV2/DistributionManager
    intent: Delete a distribution manager
    question: How do I delete a distribution manager?
  - id: CreateV2/IntegrationConnection
    intent: Create an integration connection
    question: How do I connect an integration to a destination?
  - id: GetV2/IntegrationConnections
    intent: List integration connections
    question: Which integrations are connected to my activation account?
  - id: GetV2/IntegrationConnection
    intent: Get an integration connection
    question: What properties are set on a specific integration connection?
  phrasing_ops: 10
  slug: liveramp-configure-distributions-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Credential Sources API from LiveRamp — 3 operation(s) for credential sources.
  name: LiveRamp Credential Sources API
  phrasing_intents:
  - id: getAllCredentialSources
    intent: List credential sources
    question: Which credential sources exist for my customer integration?
  - id: getCredentialSourceById
    intent: Get a credential source by ID
    question: How do I look up one credential source by its ID?
  - id: getCredentialSourceByName
    intent: Get a credential source by name
    question: Can I fetch a credential source using its name?
  phrasing_ops: 3
  slug: liveramp-credential-sources-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Data Connections API from LiveRamp — 5 operation(s) for data connections.
  name: LiveRamp Data Connections API
  phrasing_intents:
  - id: createDataConnection
    intent: Create a data connection
    question: How do I create a new data connection for a customer integration?
  - id: getAllDataConnections
    intent: List data connections for a customer integration
    question: Which data connections have I created for my customer integration?
  - id: getDataConnectionById
    intent: Get a data connection
    question: How do I look up one data connection by ID?
  - id: updateDataConnection
    intent: Update a data connection
    question: Can I change the source or type of an existing data connection?
  - id: deleteDataConnection
    intent: Delete a data connection
    question: How do I delete a data connection I no longer use?
  - id: retryDataConnectionJob
    intent: Retry a data connection job
    question: A data connection job failed; can I retry it?
  - id: getAllFieldConfigurations
    intent: List field mappings for a data connection
    question: Which field mappings are configured for a data connection?
  - id: mapFieldConfigurations
    intent: Map fields on a data connection
    question: How do I map the fields of a data connection?
  phrasing_ops: 9
  slug: liveramp-data-connections-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Data Source Parameters API from LiveRamp — 1 operation(s) for data source parameters.
  name: LiveRamp Data Source Parameters API
  phrasing_intents:
  - id: getAllDataSourceParameters
    intent: List data source parameters for a data type
    question: What parameters are configured for a data type on a data source?
  phrasing_ops: 1
  slug: liveramp-data-source-parameters-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Data Sources API from LiveRamp — 2 operation(s) for data sources.
  name: LiveRamp Data Sources API
  phrasing_intents:
  - id: getAllDataSources
    intent: List data sources for customer integrations
    question: Which data sources can I connect to a customer integration?
  - id: getDataSourceById
    intent: Get a data source by ID
    question: How do I look up one data source by its ID?
  phrasing_ops: 2
  slug: liveramp-data-sources-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Data Types API from LiveRamp — 2 operation(s) for data types.
  name: LiveRamp Data Types API
  phrasing_intents:
  - id: getAllDataTypes
    intent: List data types for a data source
    question: Which data types are available for a given data source?
  - id: getDataTypeById
    intent: Get a data type by ID
    question: How do I look up one data type by its ID?
  phrasing_ops: 2
  slug: liveramp-data-types-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The DataConnectionViews API from LiveRamp — 2 operation(s) for dataconnectionviews.
  name: LiveRamp Data Connection Views API
  phrasing_intents:
  - id: createDataConnectionView
    intent: Create a data connection view
    question: How do I create a new data connection view from a SQL query?
  - id: getAllDataConnectionViews
    intent: List data connection views
    question: Which data connection views exist in my organization?
  - id: getDataConnectionViewById
    intent: Get a data connection view
    question: What SQL and data connections does a specific data connection view use?
  - id: updateDataConnectionView
    intent: Update a data connection view
    question: Can I change the SQL query of an existing data connection view?
  - id: deleteDataConnectionView
    intent: Delete a data connection view
    question: How do I delete a data connection view I no longer need?
  phrasing_ops: 5
  slug: liveramp-dataconnectionviews-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Destinations API from LiveRamp — 3 operation(s) for destinations.
  name: LiveRamp Destinations API
  phrasing_intents:
  - id: listDestinationPartners
    intent: List destination partners
    question: Which destination partners can I connect to?
  - id: listDestinations
    intent: List destination connections
    question: Which partner accounts have I connected?
  - id: createDestination
    intent: Create a destination connection
    question: How do I connect a partner account as a destination?
  - id: updateDestinationConnection
    intent: Update a destination connection
    question: Can I rename a destination connection?
  - id: deleteDestinationConnection
    intent: Delete a destination connection
    question: How do I disconnect a partner account?
  phrasing_ops: 5
  slug: liveramp-destinations-api
- baseURL: https://api.liveramp.com/activation
  baseurl_source: declared
  description: The Distribute Data API from LiveRamp — 2 operation(s) for distribute data.
  name: LiveRamp Distribute Data API
  phrasing_intents:
  - id: CreateV2/DistributionManager::SegmentConfigs
    intent: Add segments to a distribution manager
    question: How do I push segments into a distribution manager?
  - id: DeleteV2/DistributionManager::SegmentConfigs
    intent: Remove segments from a distribution manager
    question: Can I remove segments from a distribution manager?
  - id: GetV2/DistributionManager::SegmentConfigs
    intent: List segments in a distribution manager
    question: Which segments are configured in my distribution manager?
  - id: GetV2/DistributionManager::SegmentConfig
    intent: Get one segment in a distribution manager
    question: What are the settings of a single segment in a distribution manager?
  phrasing_ops: 4
  slug: liveramp-distribute-data-api
- baseURL: https://api.liveramp.com/activation
  baseurl_source: declared
  description: View Destinations and Integrations where you can distribute data
  name: LiveRamp Explore Destinations API
  phrasing_intents:
  - id: GetV2/Destinations
    intent: List activation destinations
    question: Which activation destinations are available for my organization?
  - id: GetV2/Destination
    intent: Get an activation destination
    question: How do I look up one activation destination by ID?
  - id: GetV2/Destination::Integrations
    intent: List integrations within a destination
    question: Which integrations are attached to a given activation destination?
  - id: GetV2/Destination::Integration
    intent: Get one integration in a destination
    question: How do I fetch a single integration inside an activation destination?
  phrasing_ops: 4
  slug: liveramp-explore-destinations-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Flow Decision Configurations API from LiveRamp — 1 operation(s) for flow decision configurations.
  name: LiveRamp Flow Decision Configurations API
  phrasing_intents:
  - id: getFlowDecisionConfiguration
    intent: Get a cleanroom flow's decision configuration
    question: What conditions and retry settings are on a decision node in my cleanroom flow?
  - id: createOrUpdateFlowDecisionConfiguration
    intent: Create or update decision nodes in a flow
    question: How do I set conditions and retry settings on decision nodes in a cleanroom flow?
  - id: deleteFlowDecisionConfiguration
    intent: Delete a cleanroom flow's decision configuration
    question: How do I remove the decision configuration from a cleanroom flow?
  phrasing_ops: 3
  slug: liveramp-flow-decision-configurations-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  conformant_ops: 1
  description: The Health API from LiveRamp — 1 operation(s) for health.
  name: LiveRamp Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the API is up
    question: Is the Customer Integration API up and reachable?
  phrasing_ops: 1
  slug: liveramp-health-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Import Data Types API from LiveRamp — 1 operation(s) for import data types.
  name: LiveRamp Import Data Types API
  phrasing_intents:
  - id: getAllImportDataTypes
    intent: List import data types
    question: Which import data types can I use for customer integration?
  phrasing_ops: 1
  slug: liveramp-import-data-types-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Intelligence API from LiveRamp — 4 operation(s) for intelligence.
  name: LiveRamp Intelligence API
  phrasing_intents:
  - id: getCleanroomIntelligence
    intent: Get Habu Intelligence for a cleanroom
    question: Which Snowflake database and Metabase collection does a cleanroom use?
  - id: listLoadedIntelligenceQuestions
    intent: List questions with intelligence data loaded
    question: Which questions in a cleanroom have intelligence data loaded?
  - id: getCleanroomQuestionIntelligence
    intent: Get intelligence for a cleanroom question
    question: What Snowflake and Metabase tables back a cleanroom question?
  - id: getFlowIntelligence
    intent: Resolve flow outputs to intelligence tables
    question: Which intelligence tables hold the outputs of a cleanroom flow?
  phrasing_ops: 4
  slug: liveramp-intelligence-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: For internal LiveRamp consumption. These operations are not part of the supported external customer contract and may change without notice.
  name: LiveRamp Internal API
  phrasing_intents:
  - id: getCleanroomIntelligence
    intent: Get Habu Intelligence bindings for a cleanroom
    question: Which Snowflake database and Metabase collection does a cleanroom use?
  - id: listLoadedIntelligenceQuestions
    intent: List questions whose results are loaded into intelligence
    question: Which questions have their results already loaded into a cleanroom's intelligence?
  - id: getCleanroomQuestionIntelligence
    intent: Get intelligence bindings for a cleanroom question
    question: What Snowflake and Metabase tables back a specific cleanroom question?
  - id: getFlowIntelligence
    intent: Resolve a flow's outputs to intelligence tables
    question: Which intelligence tables hold the outputs of a cleanroom flow?
  phrasing_ops: 4
  slug: liveramp-internal-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Invitations API from LiveRamp — 3 operation(s) for invitations.
  name: LiveRamp Invitations API
  phrasing_intents:
  - id: listPartnerInvitationsForInviter
    intent: List partner invitations in a clean room
    question: Which partners have been invited to my clean room?
  - id: cancelPartnerInvitationByEmail
    intent: Cancel a partner invitation by email
    question: How do I withdraw an invitation sent to a partner email?
  - id: cancelPartnerInvitationById
    intent: Cancel a partner invitation by ID
    question: Can I revoke a partner invitation using its ID?
  - id: addCleanroomPartner
    intent: Add a partner to a clean room
    question: How do I add a new partner to an existing clean room?
  phrasing_ops: 4
  slug: liveramp-invitations-api
- baseURL: https://api.liveramp.com/activation
  baseurl_source: declared
  description: The OAuth Configuration API from LiveRamp — 4 operation(s) for oauth configuration.
  name: LiveRamp OAuth Configuration API
  phrasing_intents:
  - id: GetV2/OauthConnections
    intent: List OAuth connections
    question: Which OAuth connections have I set up for data activation?
  - id: GetV2/OauthConnection
    intent: Get an OAuth connection
    question: What are the details of one OAuth connection?
  - id: CreateV2/OauthConnectionAttempt
    intent: Start an OAuth authorization flow
    question: How do I begin authorizing an integration over OAuth?
  - id: GetV2/OauthConnectionAttempt
    intent: Check an OAuth authorization attempt
    question: Has the user finished authorizing my integration yet?
  phrasing_ops: 4
  slug: liveramp-oauth-configuration-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Organization Credentials API from LiveRamp — 2 operation(s) for organization credentials.
  name: LiveRamp Organization Credentials API
  phrasing_intents:
  - id: getAllOrganizationCredentials
    intent: List organization credentials
    question: Which organization credentials have been created for my customer integration?
  - id: createOrganizationCredential
    intent: Create an organization credential
    question: How do I add a new organization credential for a clean room?
  - id: getOrganizationCredentialById
    intent: Get an organization credential
    question: What are the details of one organization credential?
  - id: updateOrganizationCredential
    intent: Update an organization credential
    question: How do I change the credentials on an existing organization credential?
  - id: deleteOrganizationCredential
    intent: Delete an organization credential
    question: How do I remove an organization credential?
  phrasing_ops: 5
  slug: liveramp-organization-credentials-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Organization Users API from LiveRamp — 1 operation(s) for organization users.
  name: LiveRamp Organization Users API
  phrasing_intents:
  - id: getAllOrganizationUsers
    intent: List users in the organization
    question: Who are all the users created for my organization?
  phrasing_ops: 1
  slug: liveramp-organization-users-api
- baseURL: https://privacy-api.liveramp.com
  baseurl_source: contract
  description: (resource) Manage privacy requests.
  name: LiveRamp Privacy Requests API
  phrasing_intents:
  - id: CreatePrivacyRequests
    intent: Submit a privacy request
    question: How do I submit a deletion request for a person's data?
  - id: GetPrivacyRequests
    intent: List privacy requests
    question: What privacy requests have been submitted to LiveRamp?
  phrasing_ops: 2
  slug: liveramp-privacyrequests-api
- baseURL: https://api.habu.com/v1
  baseurl_source: contract
  description: The Questions API from LiveRamp — 3 operation(s) for questions.
  name: LiveRamp Questions API
  phrasing_intents:
  - id: getQuestionDetails
    intent: Get a Clean Room question
    question: What does a particular Clean Room question ask?
  - id: deleteQuestion
    intent: Delete a Clean Room question
    question: How do I delete a question from a Clean Room?
  - id: updateQuestion
    intent: Update a Clean Room question
    question: How do I edit a question in a Clean Room?
  - id: createQuestion
    intent: Create a Clean Room question
    question: How do I ask a new question in a Clean Room?
  - id: getQuestionDataTypes
    intent: List a Clean Room question's data types
    question: What data types does a Clean Room question return?
  phrasing_ops: 5
  slug: liveramp-questions-api
- baseURL: https://api.liveramp.com/activation
  baseurl_source: declared
  description: (resource) Represents a segment's status
  name: LiveRamp V2/Segment Status API
  phrasing_intents:
  - id: GetV2/SegmentStatuses
    intent: Check the status of segments
    question: Which of my segments are ready to activate?
  phrasing_ops: 1
  slug: liveramp-v2-segmentstatus-api
- baseURL: https://api.liveramp.com/activation
  baseurl_source: declared
  description: The View Deliveries API from LiveRamp — 1 operation(s) for view deliveries.
  name: LiveRamp View Deliveries API
  phrasing_intents:
  - id: GetV2/Deliveries
    intent: List segment deliveries
    question: Which segments have been delivered to which destinations?
  phrasing_ops: 1
  slug: liveramp-view-deliveries-api
- baseURL: https://api.liveramp.com/activation
  baseurl_source: declared
  description: The View Segments API from LiveRamp — 2 operation(s) for view segments.
  name: LiveRamp View Segments API
  phrasing_intents:
  - id: GetV2/Segments
    intent: List segments
    question: Which segments have I uploaded?
  - id: GetV2/Segment
    intent: Get a segment
    question: How do I look up one segment by ID?
  phrasing_ops: 2
  slug: liveramp-view-segments-api
artifact_total: 78
collections:
- collection_type: open
  name: Activation API
  slug: open-liveramp-activation-api
- collection_type: open
  name: External APIs for Customer Integration
  slug: open-liveramp-clean-room-api
- collection_type: open
  name: LiveRamp Activation Deliveries API
  slug: open-liveramp-deliveries-api
- collection_type: open
  name: LiveRamp Activation Deliveries Destination Integrations API
  slug: open-liveramp-destination-integrations-api
- collection_type: open
  name: LiveRamp Activation Deliveries Destinations API
  slug: open-liveramp-destinations-api
- collection_type: open
  name: LiveRamp Activation Deliveries Distribution Managers API
  slug: open-liveramp-distribution-managers-api
- collection_type: open
  name: LiveRamp Activation Deliveries Integration Connections API
  slug: open-liveramp-integration-connections-api
- collection_type: open
  name: LiveRamp Activation Deliveries OAuth Connections API
  slug: open-liveramp-oauth-connections-api
- collection_type: open
  name: Privacy API
  slug: open-liveramp-privacy-api
- collection_type: open
  name: LiveRamp Activation Deliveries Segment Configurations API
  slug: open-liveramp-segment-configurations-api
- collection_type: open
  name: LiveRamp Activation Deliveries Segments API
  slug: open-liveramp-segments-api
- collection_type: open
  name: LiveRamp Activation API
  slug: open-liveramp
common:
- group: other
  href: https://artifacts.apis.io/liveramp/capabilities/liveramp-capability-edges.yml
  title: LiveRamp Business Capability Map
  type: CapabilityMap
  url: capabilities/liveramp-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/liveramp/overlays/liveramp-activation-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/liveramp-activation-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/liveramp/overlays/liveramp-clean-room-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/liveramp-clean-room-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/liveramp/overlays/liveramp-privacy-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/liveramp-privacy-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://liveramp.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.liveramp.com/
- group: start
  title: ''
  type: Portal
  url: https://developers.liveramp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.liveramp.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.liveramp.com/activation-api/reference/distribution-api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.liveramp.com/activation-api/reference/getting-started-1
- group: operate
  title: ''
  type: Support
  url: https://support.liveramp.com/
- group: start
  title: ''
  type: SupportPortal
  url: https://support.liveramp.com/
- group: company
  title: ''
  type: Blog
  url: https://liveramp.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LiveRamp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/liveramp
- group: commercial
  title: ''
  type: Pricing
  url: https://liveramp.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://liveramp.com/contact/
- group: start
  title: ''
  type: Login
  url: https://app.liveramp.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liveramp.com/liveramp-terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liveramp.com/privacy/service-privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.liveramp.com/
- group: operate
  href: https://artifacts.apis.io/liveramp/lifecycle/liveramp-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/liveramp-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/liveramp/lifecycle/liveramp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/liveramp-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/liveramp/changelog/liveramp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/liveramp-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://liveramp.com/security/bug-bounty
- group: auth
  href: https://artifacts.apis.io/liveramp/security/liveramp-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/liveramp-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.liveramp.com/
- group: auth
  href: https://artifacts.apis.io/liveramp/security/liveramp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/liveramp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/liveramp/security/liveramp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liveramp-domain-security.yml
- group: design
  href: https://artifacts.apis.io/liveramp/conformance/liveramp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liveramp-conformance.yml
- group: auth
  href: https://artifacts.apis.io/liveramp/authentication/liveramp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liveramp-authentication.yml
- group: auth
  href: https://artifacts.apis.io/liveramp/scopes/liveramp-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/liveramp-scopes.yml
- group: agent
  href: https://artifacts.apis.io/liveramp/agentic-access/liveramp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/liveramp-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/liveramp/conventions/liveramp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/liveramp-conventions.yml
- group: design
  href: https://artifacts.apis.io/liveramp/conventions/liveramp-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/liveramp-conventions.yml
- group: design
  href: https://artifacts.apis.io/liveramp/errors/liveramp-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/liveramp-error-codes.yml
- group: design
  href: https://artifacts.apis.io/liveramp/data-model/liveramp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/liveramp-data-model.yml
- group: operate
  href: https://artifacts.apis.io/liveramp/rate-limits/liveramp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/liveramp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/liveramp/plans/liveramp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liveramp-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/liveramp/finops/liveramp-finops.yml
  title: ''
  type: FinOps
  url: finops/liveramp-finops.yml
- group: build
  href: https://artifacts.apis.io/liveramp/packages/liveramp-packages.yml
  title: ''
  type: Packages
  url: packages/liveramp-packages.yml
- group: build
  href: https://artifacts.apis.io/liveramp/packages/liveramp-packages.yml
  title: ''
  type: SDKs
  url: packages/liveramp-packages.yml
- group: design
  href: https://artifacts.apis.io/liveramp/components/liveramp-components.yml
  title: ''
  type: Components
  url: components/liveramp-components.yml
- group: start
  href: https://artifacts.apis.io/liveramp/sandbox/liveramp-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/liveramp-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/liveramp/well-known/liveramp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liveramp-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://developers.liveramp.com/.well-known/api-catalog
- group: agent
  href: https://artifacts.apis.io/liveramp/mcp/liveramp-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/liveramp-mcp.yml
- group: build
  href: https://artifacts.apis.io/liveramp/mcp/liveramp-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/liveramp-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/liveramp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  title: ''
  type: LLMsTxt
  url: https://developers.liveramp.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/liveramp/llms/liveramp-llms.txt
  title: ''
  type: LlmsText
  url: llms/liveramp-llms.txt
- group: build
  href: https://artifacts.apis.io/liveramp/collections/liveramp.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/liveramp.postman_collection.json
- group: build
  href: https://artifacts.apis.io/liveramp/collections/liveramp.opencollection.json
  title: ''
  type: OpenCollection
  url: collections/liveramp.opencollection.json
- group: commercial
  href: https://artifacts.apis.io/liveramp/terms/liveramp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liveramp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liveramp/privacy/liveramp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liveramp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/liveramp/eligibility/liveramp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/liveramp-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/liveramp/data-license/liveramp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/liveramp-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/liveramp/logscale-mcp
created: '2026-03-16'
description: LiveRamp is a data collaboration platform that lets enterprises connect, control, and activate first-party customer data across the digital ecosystem without moving raw PII between parties. Its developer surface spans identity resolution (AbiliTec links and RampID), programmatic activation to more than 500 destination platforms, privacy-safe clean-room collaboration on the former Habu platform, data marketplace buying and selling, Safe Haven analytics job automation, cookieless authenticated addressability through ATS, and a Privacy API for data-subject requests. LiveRamp publishes downloadable OpenAPI specifications for the Activation, Clean Room and Privacy APIs, an RFC 9727 API catalog, and an llms.txt index across ten developer sub-sites; API credentials are issued as Service Accounts by a LiveRamp representative rather than through self-serve signup.
finops:
- has_sources: true
  method: derived
  name: LiveRamp Finops
  primary_unit: annual token commitment
  service_category: ''
  slug: liveramp-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/liveramp.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 27 tools listed.
  name: LiveRamp MCP Server
  slug: logscale
modified: '2026-08-13'
name: LiveRamp
nav: Providers
network: true
overview: 'LiveRamp publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 50 APIs, including Billable Configs API, Cleanroom API, Cleanroom Datasets API, and 47 more. Tagged areas include Data Connectivity, Data Collaboration, Identity Resolution, Activation, and Cleanroom.


  The LiveRamp catalog on APIs.io includes 1 Spectral governance ruleset.


  LiveRamp''s developer surface includes developer portal, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 51 more developer resources.'
plans:
- name: LiveRamp Plans Pricing
  plan_count: 3
  slug: liveramp-plans-pricing
- name: LiveRamp Price Estimates
  plan_count: 0
  slug: liveramp-price-estimates
random_paper: 24
rate_limits:
- limit_count: 3
  name: LiveRamp Rate Limits
  slug: liveramp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: LiveRamp API Rules
  rule_count: 69
  severity_counts:
    error: 41
    hint: 0
    info: 12
    warn: 16
  slug: liveramp-rules
scopes:
- name: LiveRamp Scopes
  scope_count: 1
  slug: liveramp-scopes
  summary_line: 1 scope · clientCredentials/password
score:
  band: exemplar
  composite: 73.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.29
      facet: regulatory
      mean: 15.1
      score: 43.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 67.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.37
  coverage:
    artifact_dirs: 41
    catalog_earned: 66.5
    catalog_earned_first_party: 24.0
    catalog_gap: 48.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 57.2
    developer_ergonomics: 63.4
    discoverability: 78.3
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 73.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 16.7
      total: 42
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/liveramp/liveramp-2026-06-20T184618.png
security:
- kind: authentication
  name: LiveRamp Authentication
  slug: liveramp-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: LiveRamp Domain Security
  slug: liveramp-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: LiveRamp Vulnerability Disclosure
  slug: liveramp-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: LiveRamp Trust Center
  slug: liveramp-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 4
skills:
- name: Authorize a LiveRamp destination over OAuth
  slug: liveramp-authorize-a-destination-oauth
  url: https://artifacts.apis.io/liveramp/skills/liveramp-authorize-a-destination-oauth.md
- name: Distribute a LiveRamp segment to a destination platform
  slug: liveramp-distribute-a-segment
  url: https://artifacts.apis.io/liveramp/skills/liveramp-distribute-a-segment.md
- name: Stand up a LiveRamp clean room and run a question
  slug: liveramp-run-a-clean-room-question
  url: https://artifacts.apis.io/liveramp/skills/liveramp-run-a-clean-room-question.md
- name: Submit and track a LiveRamp privacy request
  slug: liveramp-submit-a-privacy-request
  url: https://artifacts.apis.io/liveramp/skills/liveramp-submit-a-privacy-request.md
slug: liveramp
tags:
- Data Connectivity
- Data Collaboration
- Identity Resolution
- Activation
- Cleanroom
- Privacy
- AdTech
- Marketing
- Consent
- Audience Segments
website: https://liveramp.com
---
