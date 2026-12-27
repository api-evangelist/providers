---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    cli: half
    consent_identity: false
    delegated_identity: documented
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
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 175
  human_in_the_loop: 5
  name: Visier Agentic Access
  operation_count: 366
  slug: visier-agentic-access
  summary_line: 366 operations · 175 acting · 5 human-in-the-loop
api_count: 9
apis:
- description: Visier's hosted Model Context Protocol server, exposing Vee (natural-language workforce question answering) and structured data-query tools to MCP clients such as Claude Desktop and Cursor over HTTPS/
  name: Visier Query MCP Server
  slug: query-mcp
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Create, retrieve, update, and delete analytic objects in your analytic model. You can create, update, and delete one or more analytic objects in an API call. The supported analytic objects are <em>sub
  name: Visier Analytic Objects V2 API
  phrasing_intents:
  - id: AnalyticObjectsV2_GetAllAnalyticObjects
    intent: List analytic objects
    question: What analytic objects exist in my tenant?
  - id: AnalyticObjectsV2_PutAnalyticObjects
    intent: Replace analytic objects
    question: How do I overwrite an analytic object's definition?
  - id: AnalyticObjectsV2_CreateAnalyticObjects
    intent: Create analytic objects
    question: How do I create a new analytic object?
  - id: AnalyticObjectsV2_DeleteAnalyticObjects
    intent: Delete analytic objects
    question: How do I delete analytic objects?
  - id: AnalyticObjectsV2_PatchAnalyticObjects
    intent: Partially update analytic objects
    question: How do I change just one field on an analytic object?
  - id: AnalyticObjectsV2_RevertAnalyticObjects
    intent: Revert analytic objects to Blueprint
    question: How do I undo tenant overrides and go back to Blueprint?
  - id: AnalyticObjectsV2_GetOneAnalyticObject
    intent: Get an analytic object's details
    question: What properties, dimensions and references does an analytic object have?
  phrasing_ops: 7
  slug: visier-analyticobjectsv2-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Get benchmark values.
  name: Visier Benchmarks API
  phrasing_intents:
  - id: GetSalaryBenchmark
    intent: Get a base salary benchmark value
    question: What base salary benchmark does Visier return for a given job and location?
  - id: SubmitSalaryBenchmarkFeedback
    intent: Submit feedback on a base salary benchmark
    question: How do I report a base salary benchmark value as inaccurate?
  - id: GetSalaryBenchmarksInBulk
    intent: Get base salary benchmarks in bulk
    question: Can I fetch several base salary benchmark values in one request?
  - id: GetInfo
    intent: Get benchmark metadata
    question: When was the base salary benchmark dataset released?
  phrasing_ops: 4
  slug: visier-benchmarks-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Create, retrieve, update, and delete concepts in your analytic model. You can create, update, and delete one or more concepts in an API call.
  name: Visier Concepts V2 API
  phrasing_intents:
  - id: ConceptsV2_GetAnalyticObjectConcepts
    intent: List the concepts of an analytic object
    question: Which concepts are defined on a particular analytic object?
  - id: ConceptsV2_GetAllConcepts
    intent: List all concepts in the tenant
    question: What concepts exist across my whole tenant?
  - id: ConceptsV2_PutConcepts
    intent: Replace concepts in full
    question: How do I overwrite existing concepts with a complete new definition?
  - id: ConceptsV2_CreateConcepts
    intent: Create new concepts
    question: How do I add a new concept to my analytic model?
  - id: ConceptsV2_DeleteConcepts
    intent: Delete concepts
    question: How do I remove concepts from the model?
  - id: ConceptsV2_PatchConcepts
    intent: Partially update existing concepts
    question: Can I change just one field on an existing concept without resending the rest?
  - id: ConceptsV2_GetOneConcept
    intent: Get a concept's details
    question: What type and description does a specific concept have?
  phrasing_ops: 7
  slug: visier-conceptsv2-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Manage your consolidated analytics (CA) tenants in Visier, such as retrieving the details of CA tenants, creating CA tenants, adding or deleting source tenants from CA tenants, and excluding sources f
  name: Visier Consolidated Analytics API
  phrasing_intents:
  - id: ConsolidatedAnalytics_ListTenants
    intent: List consolidated analytics tenants
    question: Which consolidated analytics tenants exist in my administrating tenant?
  - id: ConsolidatedAnalytics_CreateTenant
    intent: Create a consolidated analytics tenant
    question: How do I create a new consolidated analytics tenant?
  - id: ConsolidatedAnalytics_ListTenantsWithDetails
    intent: List CA tenants with full details
    question: Can I see every consolidated analytics tenant with its details?
  - id: ConsolidatedAnalytics_ListExcludedSources
    intent: List a CA tenant's excluded sources
    question: Which sources are excluded from a consolidated analytics tenant?
  - id: ConsolidatedAnalytics_SetExcludedSources
    intent: Replace a CA tenant's excluded sources
    question: How do I set the excluded sources for a consolidated analytics tenant?
  - id: ConsolidatedAnalytics_RemoveExcludedSources
    intent: Remove excluded sources from a CA tenant
    question: How do I stop excluding certain sources from a consolidated analytics tenant?
  - id: ConsolidatedAnalytics_AddExcludedSources
    intent: Add excluded sources to a CA tenant
    question: How do I exclude additional sources from a consolidated analytics tenant?
  - id: ConsolidatedAnalytics_ListSourceTenants
    intent: List a CA tenant's source tenants
    question: Which source tenants feed a consolidated analytics tenant?
  phrasing_ops: 11
  slug: visier-consolidatedanalytics-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Initiate and manage jobs, included or excluded data, and data connector credentials. Administrating tenant users can manage jobs and data for their analytic tenants.
  name: Visier Data And Job Handling API
  phrasing_intents:
  - id: DataAndJobHandling_DataConnectorCredentials
    intent: List data connector credentials
    question: Which data connector credentials are configured for my tenant?
  - id: DataAndJobHandling_CreateConnectorCredential
    intent: Create a data connector credential
    question: How do I give Visier access to my source system through a data connector?
  - id: DataAndJobHandling_DataConnectors
    intent: List data connectors
    question: What data connectors are available in my tenant?
  - id: DataAndJobHandling_AssignConnectorCredential
    intent: Assign credentials to data connectors
    question: How do I attach a connector credential to a data connector?
  - id: DataAndJobHandling_ListConnectorSettings
    intent: List data connector settings
    question: What settings are configured for each data connector?
  - id: DataAndJobHandling_SetConnectorSetting
    intent: Update data connector settings
    question: How do I change the settings on a data connector?
  - id: DataAndJobHandling_LatestEnabledDV
    intent: Find the latest enabled data versions
    question: Which data versions are currently enabled across my tenants?
  - id: DataAndJobHandling_DisableDV
    intent: Disable data versions
    question: How do I disable a data version that failed validation?
  phrasing_ops: 29
  slug: visier-dataandjobhandling-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Manage data export connectors and credentials, and run data export connector jobs. Data export connectors send Visier data to external systems, such as Databricks or Snowflake. Use these APIs to manag
  name: Visier Data Export Connectors API
  phrasing_intents:
  - id: DataExportConnectorsAPI_ListConnectors
    intent: List data export connectors
    question: Which data export connectors are configured for my tenant?
  - id: DataExportConnectorsAPI_DispatchJob
    intent: Run a data export connector job
    question: How do I trigger a data export connector to run its exports right now?
  - id: DataExportConnectorsAPI_ListCredentials
    intent: List data export connector credentials
    question: What credentials are available for data export connectors?
  - id: DataExportConnectorsAPI_CreateCredential
    intent: Create a data export connector credential
    question: How do I add a credential to connect a data export connector to Databricks or Snowflake?
  - id: DataExportConnectorsAPI_CreateCredentialValidation
    intent: Validate a data export connector credential
    question: How do I test whether a data export connector credential can reach its destination?
  - id: DataExportConnectorsAPI_GetCredentialValidation
    intent: Check a data export connector credential validation
    question: Has my data export connector credential validation finished?
  - id: DataExportConnectorsAPI_GetCredential
    intent: Get a data export connector credential
    question: How do I view the parameters of one data export connector credential?
  - id: DataExportConnectorsAPI_UpdateCredential
    intent: Update a data export connector credential
    question: How do I rotate the secret on a data export connector credential?
  phrasing_ops: 10
  slug: visier-dataexportconnectorsapi-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Send raw or untransformed data to Visier. After we receive the data, Visier runs business rules to transform your data into the expected format for the existing mappings. <br>**Note:** <em>This API is
  name: Visier Data Intake API
  phrasing_intents:
  - id: DataIntake_GetSources
    intent: List data sources for intake
    question: Which data sources are available for loading data into Visier?
  - id: DataIntake_StartTransfer
    intent: Start a data transfer session
    question: How do I start a new session to send data to Visier?
  - id: DataIntake_PushData
    intent: Send data batches as JSON
    question: How do I push a batch of records to a source as JSON?
  - id: DataIntake_PushDataCancel
    intent: Cancel a data transfer session
    question: How do I cancel a transfer session so its data is not persisted?
  - id: DataIntake_PushDataComplete
    intent: Complete a transfer session
    question: How do I finish a transfer session and trigger a receiving job?
  - id: DataIntake_UploadData
    intent: Upload data files to sources
    question: How do I upload CSV or ZIP files to a source?
  phrasing_ops: 6
  slug: visier-dataintake-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Export Visier data version information, such as tables, columns, and file information, in CSV format. <br>**Note:** <em>This API is in **alpha**. While in alpha, APIs may change in a breaking way with
  name: Visier Data Version Export API
  phrasing_intents:
  - id: DataVersionExport_GetAvailableDataVersions
    intent: List data versions available for export
    question: Which data versions exist in my tenant for data version exports?
  - id: DataVersionExport_GetAvailableExports
    intent: List data version exports
    question: Which data version exports exist for my account?
  - id: DataVersionExport_GetExport
    intent: Get details of one data version export
    question: What is the status of a specific data version export?
  - id: DataVersionExport_ScheduleExportJob
    intent: Schedule a data version export job
    question: How do I schedule a data version export?
  - id: DataVersionExport_GetExportJobStatus
    intent: Check a data version export job's status
    question: Has my data version export job finished?
  - id: DataVersionExportV1Alpha_DownloadFile
    intent: Download a file from a data version export
    question: How do I download a CSV file from a data version export?
  phrasing_ops: 6
  slug: visier-dataversionexport-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Discover dimensions and members. A dimension organizes unique values of an attribute into a list or a hierarchical structure of members. The structure can be navigated to discover the members, and the
  name: Visier Dimensions API
  phrasing_intents:
  - id: GetJobsV1
    intent: List jobs (legacy V1)
    question: Can I get the full list of jobs using the older V1 endpoint?
  - id: GetJobsV2
    intent: List jobs with pagination
    question: How do I page through the job list with the newer V2 endpoint?
  - id: StandardizeJobsInBulk
    intent: Standardize custom job titles in bulk
    question: How do I map a batch of custom job titles to standard job titles?
  - id: GetJobHierarchies
    intent: List job hierarchies
    question: Which job hierarchies exist for organizing occupations?
  - id: SearchJobs
    intent: Look up jobs by ID
    question: How do I fetch the standard job title for a given job ID?
  - id: SubmitJobsFeedback
    intent: Send feedback on job match results
    question: How do I tell Visier whether a job match was good or bad?
  - id: GetIndustries
    intent: List industries
    question: What industries are available for benchmarking?
  - id: GetLocations
    intent: List locations
    question: Which locations are available for benchmarking?
  phrasing_ops: 13
  slug: visier-dimensions-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Create, retrieve, update, and delete dimensions in your analytic model. You can create, update, and delete one or more dimensions in an API call. <br>**Note:** <em>This API is in **alpha**. While in a
  name: Visier Dimensions V2 API
  phrasing_intents:
  - id: DimensionsV2_GetAnalyticObjectDimensions
    intent: List the dimensions of an analytic object
    question: Which dimensions belong to a particular analytic object?
  - id: DimensionsV2_GetAllDimensions
    intent: List all dimensions in the tenant
    question: What dimensions exist across my whole tenant?
  - id: DimensionsV2_PutDimensions
    intent: Replace dimensions in full
    question: How do I overwrite an existing dimension's definition entirely?
  - id: DimensionsV2_CreateDimensions
    intent: Create new dimensions
    question: How do I add a new dimension to my analytic model?
  - id: DimensionsV2_DeleteDimensions
    intent: Delete dimensions
    question: How do I remove dimensions from my analytic model?
  - id: DimensionsV2_PatchDimensions
    intent: Partially update existing dimensions
    question: Can I change just one field of an existing dimension without resending the rest?
  - id: DimensionsV2_GetOneDimension
    intent: Get one dimension's details
    question: What type and description does a specific dimension have?
  phrasing_ops: 7
  slug: visier-dimensionsv2-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Use the Direct Data Intake API to load data directly into Visier objects. These objects can be delivered as part of Visier Blueprint, locally modified objects, or even completely custom objects. Objec
  name: Visier Direct Data Intake API
  phrasing_intents:
  - id: DirectDataIntake_GetConfig
    intent: Get the direct data intake configuration
    question: What direct load job type is configured for my production data intake?
  - id: DirectDataIntake_PutConfig
    intent: Update the direct data intake configuration
    question: How do I change the direct load job type for production data?
  - id: DirectDataIntake_ObjectSchema
    intent: Get an object's direct data load schema
    question: What columns must my data file have to load into a given object?
  - id: DirectDataIntake_ListTransactions
    intent: List open direct data intake transactions
    question: Which direct data intake transactions are still open?
  - id: DirectDataIntake_StartTransaction
    intent: Start a direct data intake transaction
    question: How do I begin uploading data files for a data load?
  - id: DirectDataIntake_JobStatus
    intent: Check a committed transaction's processing job
    question: Has the processing job for my committed transaction finished?
  - id: DirectDataIntake_CommitTransaction
    intent: Commit a direct data intake transaction
    question: How do I process the data files I uploaded to a transaction?
  - id: DirectDataIntake_RollbackTransaction
    intent: Roll back a direct data intake transaction
    question: How do I discard all files uploaded to a transaction?
  phrasing_ops: 10
  slug: visier-directdataintake-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Manage the list of user email address domains that are allowed in your tenant. <br>**Note:** <em>This API is in **alpha**. While in alpha, APIs may change in a breaking way without notice; functionali
  name: Visier Email Domains API
  phrasing_intents:
  - id: EmailDomains_ListAllowedEmailDomains
    intent: List allowed email domains
    question: Which email domains are allowed to sign in to my tenant?
  - id: EmailDomains_AddAllowedEmailDomains
    intent: Add email domains to the allowed list
    question: How do I allow new email domains to sign in to my tenant?
  - id: EmailDomains_DeleteAllowedEmailDomains
    intent: Remove email domains from the allowed list
    question: How do I block an email domain from signing in?
  phrasing_ops: 3
  slug: visier-emaildomains-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Access over 3,300 standard jobs and get complete details in 27 languages, such as alternative titles, descriptions, and skills.
  name: Visier Jobs Library API
  phrasing_intents:
  - id: GetJob
    intent: Get a job's details by ID
    question: What skills and Automation Index does a particular job title have?
  - id: ListJobs
    intent: List all jobs in the Jobs Library
    question: Which job titles are in the Jobs Library?
  - id: SearchJob
    intent: Search jobs by keyword
    question: What jobs match the title I'm thinking of?
  - id: StandardizeJobs
    intent: Standardize custom job titles
    question: How do I turn a custom job title into a standardized one?
  phrasing_ops: 4
  slug: visier-jobs-library-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Create, retrieve, update, and delete simple and derived metrics in your analytic model. A simple metric is a metric based on one or more analytic objects. A derived metric is a metric based on a simpl
  name: Visier Metrics V2 API
  phrasing_intents:
  - id: MetricsV2_GetAnalyticObjectMetrics
    intent: List metrics for an analytic object
    question: Which simple and derived metrics are defined on a given analytic object?
  - id: MetricsV2_GetAllMetrics
    intent: List all metrics in the tenant
    question: What simple and derived metrics exist across my whole tenant?
  - id: MetricsV2_PutMetrics
    intent: Replace metric definitions
    question: How do I overwrite existing metric definitions with a full new definition?
  - id: MetricsV2_CreateMetrics
    intent: Create new metrics
    question: How do I add a new simple or derived metric to the model?
  - id: MetricsV2_DeleteMetrics
    intent: Delete metrics
    question: What happens to derived metrics when I delete their base metric?
  - id: MetricsV2_PatchMetrics
    intent: Partially update metrics
    question: Can I change just one field of an existing metric without resending the rest?
  - id: MetricsV2_GetOneMetric
    intent: Get one metric's details
    question: What type and description does a specific metric have?
  phrasing_ops: 7
  slug: visier-metricsv2-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Manage objects in your analytic model.
  name: Visier Object Configuration API
  phrasing_intents:
  - id: ObjectConfiguration_GetCalculationConcepts
    intent: List calculation concepts
    question: Which calculation concepts are available in my production analytic model?
  - id: ObjectConfiguration_GetCalculationConcept
    intent: Get a calculation concept's configuration
    question: How is a specific calculation concept configured in production?
  - id: ObjectConfiguration_MapCalculationConcept
    intent: Map dimension members to a calculation concept
    question: How do I map dimension members to a calculation concept?
  - id: ObjectConfiguration_GetSelectionConcepts
    intent: List selection concepts
    question: Which selection concepts exist in production?
  - id: ObjectConfiguration_GetSelectionConcept
    intent: Get a selection concept's configuration
    question: How is a selection concept configured in production?
  - id: ObjectConfiguration_MapSelectionConcept
    intent: Map dimension members to a selection concept
    question: How do I map dimension members to a selection concept?
  phrasing_ops: 6
  slug: visier-objectconfiguration-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: 'Manage permissions in Visier, such as retrieving the details of a permission, content package, or data access set, creating new permissions and data access sets, and updating or deleting permissions. '
  name: Visier Permissions API
  phrasing_intents:
  - id: Permissions_GetCapabilities
    intent: List permission capabilities
    question: What permission capabilities exist in my tenant?
  - id: Permissions_GetCapability
    intent: Get a permission capability
    question: What does a specific permission capability allow?
  - id: Permissions_GetContentPackages
    intent: List content packages
    question: Which content packages are available for permissions?
  - id: Permissions_GetContentPackage
    intent: Get a content package
    question: What artifacts does a content package include?
  - id: Permissions_GetDataAccessSets
    intent: List shareable data access sets
    question: Which data access sets can I reuse across permissions?
  - id: Permissions_UpdateDataAccessSets
    intent: Update shareable data access sets
    question: Can I change the shareable data access sets I already created?
  - id: Permissions_CreateDataAccessSets
    intent: Create shareable data access sets
    question: How do I create a reusable data access set?
  - id: Permissions_DeleteDataAccessSets
    intent: Delete shareable data access sets
    question: Can I remove shareable data access sets I no longer need?
  phrasing_ops: 18
  slug: visier-permissions-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Manage your personalized alerts in Visier. Alerts notify you if a metric exceeds your defined threshold. <br>**Note:** <em>This API is in **alpha**. While in alpha, APIs may change in a breaking way w
  name: Visier Personalized Alerts API
  phrasing_intents:
  - id: PersonalizedAlerts_GetAlerts
    intent: List personalized alerts
    question: Which personalized alerts have I set up?
  - id: PersonalizedAlerts_CreateAlert
    intent: Create a personalized alert
    question: How do I get an alert when a metric crosses a threshold?
  - id: PersonalizedAlerts_GetAlert
    intent: Get a personalized alert
    question: What trigger criteria does a specific alert use?
  - id: PersonalizedAlerts_UpdateAlert
    intent: Update a personalized alert
    question: Can I change the metric or filters on an alert I created?
  - id: PersonalizedAlerts_DeleteAlert
    intent: Delete a personalized alert
    question: How do I permanently remove an alert I no longer need?
  - id: PersonalizedAlerts_UpdateRecipientStatus
    intent: Enable or disable a personalized alert
    question: Can I pause an alert without deleting it?
  - id: PersonalizedAlerts_GetNotifications
    intent: List personalized alert notifications
    question: Which personalized alerts triggered in the last 30 days?
  phrasing_ops: 7
  slug: visier-personalizedalerts-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: The Pretty Good Privacy (PGP) Keys API generates key pairs and provides a public key to encrypt data that you send to Visier. PGP encryption adds an additional layer of security against data disclosur
  name: Visier PGP Keys API
  phrasing_intents:
  - id: PGPKeys_GetAllPGPPublicKeys
    intent: List all PGP public keys
    question: Which PGP public keys are available for encrypting data to send to Visier?
  - id: PGPKeys_GeneratePGPKeyPair
    intent: Generate a PGP key pair for data encryption
    question: How do I get a public key to encrypt my data before sending it to Visier?
  - id: PGPKeys_GetPGPPublicKey
    intent: Get one PGP public key by ID
    question: What does the public key look like for a key ID I already have?
  - id: PGPKeys_DeletePGPKeyPair
    intent: Delete a PGP key pair
    question: How do I remove a PGP key pair I no longer need?
  phrasing_ops: 4
  slug: visier-pgpkeys-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Manage collaboration projects in your plans, including actions such as consolidating and reopening subplans.
  name: Visier Plan Administration API
  phrasing_intents:
  - id: PlanAdministration_PlanAction
    intent: Partially update a plan
    question: How do I change a few fields on a plan without resending the whole thing?
  - id: PlanAdministration_PatchPlan
    intent: Partially update a plan scenario
    question: How do I change a single scenario on a plan?
  phrasing_ops: 2
  slug: visier-planadministration-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Send data directly to your plan's scenario and optionally add or remove rows from your plan.
  name: Visier Plan Data Load API
  phrasing_intents:
  - id: PlanDataLoad_PlanDataUpload
    intent: Load plan data into a scenario
    question: How do I upload a CSV of plan data into a scenario?
  - id: PlanDataLoad_PlanRowDataLoad
    intent: Add or remove plan rows
    question: How do I add or remove rows from a plan?
  phrasing_ops: 2
  slug: visier-plandataload-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Retrieve details about planning events such as member promotions and row changes.
  name: Visier Plan Events API
  phrasing_intents:
  - id: PlanEvents_GetEvents
    intent: List planning events
    question: What changes were made to my plans recently?
  - id: PlanEvents_GetEvent
    intent: Get one planning event
    question: How do I see the full member path for a promoted row in a planning event?
  phrasing_ops: 2
  slug: visier-planevents-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Use this API to retrieve information about data versions that were published to production. In Visier, production is the version of Visier available to your end users.
  name: Visier Production Versions API
  phrasing_intents:
  - id: ProductionVersions_GetProductionVersions
    intent: List production versions
    question: Which projects were published to production, most recent first?
  - id: ProductionVersions_PostProductionVersions
    intent: Export production version changes
    question: How do I export committed changes from production versions?
  - id: ProductionVersions_PostProductionVersion
    intent: Roll back a production version
    question: How do I roll back production to an earlier version?
  phrasing_ops: 3
  slug: visier-productionversions-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Manage the profiles assigned to users, such as assigning or removing a profile from a list of users and retrieving profile details. Administrating tenant users can manage profiles at the administratin
  name: Visier Profiles API
  phrasing_intents:
  - id: Profiles_GetAllProfiles
    intent: List all administrating tenant profiles
    question: Which administrating tenant profiles exist in my tenant?
  - id: Profiles_GetAnalyticProfiles
    intent: List analytic tenant profiles
    question: What analytic tenant profiles are available to me?
  - id: Profiles_GetAnalyticProfileDetail
    intent: Get an analytic tenant profile
    question: What are the details of one analytic tenant profile?
  - id: Profiles_AssignAnalyticProfile
    intent: Assign analytic tenant profiles to users
    question: How do I give a user access to an analytic tenant?
  - id: Profiles_RemoveAnalyticProfile
    intent: Remove analytic tenant profiles from users
    question: How do I revoke a user's access to an analytic tenant?
  - id: Profiles_GetProfileDetail
    intent: Get an administrating tenant profile
    question: What are the details of one administrating tenant profile?
  - id: Profiles_AssignProfile
    intent: Assign an administrating tenant profile to users
    question: How do I give a user an administrating tenant profile?
  - id: Profiles_RemoveProfile
    intent: Remove an administrating tenant profile from users
    question: How do I take away an administrating tenant profile from a user?
  phrasing_ops: 10
  slug: visier-profiles-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Create projects, publish projects, and retrieve project details.
  name: Visier Projects API
  phrasing_intents:
  - id: Projects_GetProjects
    intent: List draft projects
    question: Which draft projects can I see in my tenant?
  - id: Projects_CreateProject
    intent: Create a draft project
    question: How do I create a new draft project?
  - id: Projects_GetProject
    intent: Get a draft project
    question: What are the details of a draft project I have access to?
  - id: Projects_RunProjectOperation
    intent: Commit and publish a draft project
    question: How do I commit my changes to a draft project and publish it?
  - id: Projects_DeleteProject
    intent: Delete a draft project
    question: How do I delete a draft project?
  - id: Projects_GetProjectCommits
    intent: List committed changes in a project
    question: What changes have been committed to a draft project?
  - id: Projects_PutProjectCommits
    intent: Import committed changes into a draft project
    question: How do I import committed changes from a ZIP file into a draft project?
  phrasing_ops: 7
  slug: visier-projects-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Manage the Visier product release versions for your tenants. <br>**Note:** <em>This API is available for Embedded Partners.</em> <br>**Note:** <em>This API is in **alpha**. While in alpha, APIs may ch
  name: Visier Release Version Configuration API
  phrasing_intents:
  - id: ReleaseVersionConfiguration_GetAvailableReleases
    intent: List product releases available for upgrade
    question: Which product releases are available to upgrade to?
  - id: ReleaseVersionConfiguration_GetReleaseVersions
    intent: List active product release versions
    question: Which product release versions are currently active?
  - id: ReleaseVersionConfiguration_SetReleaseVersions
    intent: Activate a product release version
    question: How do I activate a new product release version?
  phrasing_ops: 3
  slug: visier-releaseversionconfiguration-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: 'Create, retrieve, delete, copy, and download reports. <br>**Note**: This API is available for Embedded Partners. <br>**Note:** <em>This API is in **alpha**. While in alpha, APIs may change in a breaki'
  name: Visier Reporting API
  phrasing_intents:
  - id: Reporting_GetReports
    intent: List reports
    question: Which reports are available in my reporting tenant?
  - id: Reporting_CreateReport
    intent: Create a report
    question: How do I create a new report with a title and description?
  - id: Reporting_GetReport
    intent: Get a report's details
    question: Who owns a particular report and what can I do with it?
  - id: Reporting_DuplicateReport
    intent: Duplicate a report
    question: Can I make a copy of an existing report?
  - id: Reporting_DeleteReport
    intent: Delete a report
    question: How do I delete a report from my tenant?
  - id: Reporting_DownloadReport
    intent: Download a report as CSV
    question: How do I download the data of a report as a CSV file?
  phrasing_ops: 6
  slug: visier-reporting-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Search for documents, such as analyses, in Visier. <br>**Note:** <em>This API is in **alpha**. While in alpha, APIs may change in a breaking way without notice; functionality may be removed, and no de
  name: Visier Search API
  phrasing_intents:
  - id: Search_SimpleSearchDocumentHeaders
    intent: Search document headers by keyword
    question: How do I find analysis titles that match a keyword?
  - id: Search_ContextSearchDocumentHeaders
    intent: Search Visier objects by type
    question: How do I search for metrics or dimensions by name?
  phrasing_ops: 2
  slug: visier-search-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Manage your sidecar solution's configuration. A sidecar solution is a unique solution built using the Visier platform, such as Smart Compensation. Use this API to retrieve the current settings, update
  name: Visier Sidecar Solutions API
  phrasing_intents:
  - id: SidecarSolutions_GetSidecarSolutionSettings
    intent: Get a sidecar solution's settings
    question: What settings are configured for my sidecar solution?
  - id: SidecarSolutions_SetSidecarAppConfigs
    intent: Update a sidecar solution's settings
    question: How do I change the settings of a sidecar solution?
  - id: SidecarSolutions_DeleteSidecarAppConfigs
    intent: Delete a sidecar solution's settings
    question: How do I clear all settings from a sidecar solution?
  phrasing_ops: 3
  slug: visier-sidecarsolutions-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Access over 14,000 skills and get complete skill details in 27 languages, such as alternative titles, descriptions, and hierarchies.
  name: Visier Skills Library API
  phrasing_intents:
  - id: GetSkill
    intent: Get a skill's details by ID
    question: What is the Automation Index of a specific skill?
  - id: ListSkills
    intent: List all skills in the Skills Library
    question: Which skills are in the Skills Library?
  - id: SearchSkill
    intent: Search skills by keyword
    question: Which skills match the term data science?
  - id: ExtractSkills
    intent: Extract skills from text
    question: Can I pull the skills mentioned in a job description?
  - id: MatchSkills
    intent: Match a skill set against target skill sets
    question: Which target skill sets best match my skill set?
  - id: GetSkillGroup
    intent: Get a skill group's details
    question: How do I see the Automation and Remote Work Index for a skill group?
  - id: ListSkillGroups
    intent: List all skill groups
    question: What skill groups exist in the Skills Library?
  - id: GetSkillCategory
    intent: Get a skill category's details
    question: What are the display name and description of a given skill category?
  phrasing_ops: 9
  slug: visier-skills-library-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: 'Download a tenants source files. <br>**Note:** <em>This API is in **alpha**. While in alpha, APIs may change in a breaking way without notice; functionality may be removed, and no deprecation notices '
  name: Visier Source Files Download API
  phrasing_intents:
  - id: SourceFilesDownload_DownloadSourceFiles
    intent: Download source files
    question: How do I download all source files uploaded to a tenant?
  - id: SourceFilesDownload_DownloadSourceFile
    intent: Download a single source file
    question: How do I download one source file by its identifier?
  phrasing_ops: 2
  slug: visier-sourcefilesdownload-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Export and import sources in Visier. <br>**Note:** <em>This API is in **beta**. While in beta, APIs are interface-stable and implementation may change without notice. Rarely, interface changes may occ
  name: Visier Sources API
  phrasing_intents:
  - id: Sources_RunSourcesOperation
    intent: Export or clone files across all sources
    question: How do I export a ZIP file listing every source in my Visier application?
  - id: Sources_PutSources
    intent: Import a list of sources from a ZIP
    question: How do I push a ZIP of sources from development into production?
  phrasing_ops: 2
  slug: visier-sources-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Use row-based management for your source data in Visier. The Table Source API supports direct SQL-based data modifications, eliminating concerns about file management or override behavior. Use the API
  name: Visier Table Source API
  phrasing_intents:
  - id: TableSource_GetTableSources
    intent: List table source configurations
    question: Which SQL-accessible tables are defined as table sources in my tenant?
  - id: TableSource_CreateTableSource
    intent: Create a table source
    question: How do I define a new SQL-accessible table source?
  - id: TableSource_GetTableSource
    intent: Get a table source configuration
    question: What columns and metadata are defined on a specific table source?
  - id: TableSource_UpdateTableSource
    intent: Update a table source
    question: How do I change the columns or metadata of an existing table source?
  - id: TableSource_DeleteTableSource
    intent: Delete a table source
    question: How do I remove a table source definition?
  - id: TableSource_GetTableSourceMetadata
    intent: Get metadata stored on a table source
    question: What metadata was stored on a table source for a commit?
  - id: TableSource_RegenerateMaterializedView
    intent: Refresh a materialized view
    question: How do I manually refresh a materialized view's dataset?
  - id: TableSource_BeginTransaction
    intent: Start a transaction for table sources
    question: How do I start a transaction for SQL operations on table sources?
  phrasing_ops: 16
  slug: visier-tablesource-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Create analytic tenants, retrieve tenant information, and validate metric values.
  name: Visier Tenants V1 API
  phrasing_intents:
  - id: TenantsV1_GetTenants
    intent: List analytic tenants
    question: Which analytic tenants do I have access to?
  - id: TenantsV1_AddTenant
    intent: Create an analytic tenant
    question: How do I provision a new analytic tenant before loading its data?
  - id: TenantsV1_AddTenants
    intent: Create several analytic tenants at once
    question: Can I provision up to 200 analytic tenants in one request?
  - id: TenantsV1_GetTenant
    intent: Get an analytic tenant's details
    question: What state is a particular analytic tenant in?
  - id: TenantsV1_UpdateTenant
    intent: Update an analytic tenant
    question: Can I change an analytic tenant's industry code?
  - id: TenantsV1_DeleteTenant
    intent: Deprovision an analytic tenant
    question: Can I permanently remove an analytic tenant from the system?
  - id: TenantsV1_DisableTenant
    intent: Disable an analytic tenant
    question: How do I stop users of an analytic tenant from accessing Visier visualizations?
  - id: TenantsV1_EnableTenant
    intent: Re-enable a disabled analytic tenant
    question: Can I turn an analytic tenant back on after disabling it?
  phrasing_ops: 10
  slug: visier-tenantsv1-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: 'Create analytic tenants, deprovision tenants, retrieve tenant information, and update tenant information. Tenants V2 improves upon Tenants V1 in the following ways: * Programmatically assign a Home an'
  name: Visier Tenants V2 API
  phrasing_intents:
  - id: TenantsV2_ListTenants
    intent: List analytic tenants
    question: Which analytic tenants do I have provisioned?
  - id: TenantsV2_CreateTenant
    intent: Provision an analytic tenant
    question: How do I create a new analytic tenant for a customer?
  - id: TenantsV2_TenantInfo
    intent: Get an analytic tenant's details
    question: What modules and state is a specific analytic tenant in?
  - id: TenantsV2_UpdateTenant
    intent: Update an analytic tenant
    question: How do I change the industry code on an existing analytic tenant?
  - id: TenantsV2_DeleteTenant
    intent: Deprovision an analytic tenant
    question: Is deprovisioning a tenant permanent?
  phrasing_ops: 5
  slug: visier-tenantsv2-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: 'Manage Vee v2 instructions and safeguards for a tenant. Instructions guide Vee''s behavior when responding to queries. Safeguards prevent Vee from responding to certain types of queries. <br>**Note:** '
  name: Visier Vee Configuration API
  phrasing_intents:
  - id: VeeConfiguration_GetVeeInstructions
    intent: List Vee instructions
    question: What Vee instructions are configured for a tenant?
  - id: VeeConfiguration_CreateVeeInstruction
    intent: Create a Vee instruction
    question: How do I add a new Vee instruction?
  - id: VeeConfiguration_GetVeeInstruction
    intent: Get a Vee instruction
    question: What content does a specific Vee instruction hold?
  - id: VeeConfiguration_UpdateVeeInstruction
    intent: Update a Vee instruction
    question: How do I change the content of an existing Vee instruction?
  - id: VeeConfiguration_DeleteVeeInstruction
    intent: Delete a Vee instruction
    question: How do I remove a Vee instruction?
  - id: VeeConfiguration_GetVeeSafeguards
    intent: List Vee safeguards
    question: What Vee safeguards are configured for a tenant?
  - id: VeeConfiguration_CreateVeeSafeguard
    intent: Create a Vee safeguard
    question: How do I add a Vee safeguard?
  - id: VeeConfiguration_GetVeeSafeguard
    intent: Get a Vee safeguard
    question: What content does a specific Vee safeguard hold?
  phrasing_ops: 10
  slug: visier-veeconfiguration-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Use Vee through Visier APIs, such as asking questions, submitting feedback, and getting sample questions.
  name: Visier Vee V1 API
  phrasing_intents:
  - id: VeeV1_VeeFeedback
    intent: Submit feedback on a Vee answer
    question: Did Vee answer my question correctly?
  - id: VeeV1_VeeQuestionRequest
    intent: Ask Vee a people question
    question: Can I ask Vee a people question in plain language?
  - id: VeeV1_VeeSampleQuestionCategories
    intent: List Vee sample question categories
    question: What categories of sample questions does Vee offer?
  - id: VeeV1_VeeSampleQuestionCategory
    intent: Get a Vee sample question category
    question: What sample questions are in a particular Vee category?
  - id: VeeV1_VeeSampleQuestions
    intent: List sample questions for Vee
    question: What sample questions can I ask Vee?
  - id: VeeV1_VeeStatus
    intent: Check Vee's overall status
    question: Is Vee up and operational?
  phrasing_ops: 6
  slug: visier-veev1-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Use Vee through Visier APIs, such as getting sample questions. Vee V2 improves upon Vee V1 by aligning response field names with the Vee UI.
  name: Visier Vee V2 API
  phrasing_intents:
  - id: VeeV2_VeeSampleQuestions
    intent: Get sample questions for Vee
    question: What sample questions can I ask Vee?
  phrasing_ops: 1
  slug: visier-veev2-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: 'Create, manage, and retrieve webhook definitions. Use webhooks to register your own HTTPS endpoints with Visier and listen for specific events. When these events occur, Visier sends an API request to '
  name: Visier Webhooks API
  phrasing_intents:
  - id: Webhooks_GetAllWebhooks
    intent: List all webhooks
    question: Which webhooks are set up to receive job result events?
  - id: Webhooks_CreateWebhook
    intent: Create a webhook
    question: How do I send job result notifications to my own endpoint?
  - id: Webhooks_GetWebhooksStatus
    intent: Check webhook statuses
    question: Are my webhooks active and listening for events?
  - id: Webhooks_GetWebhook
    intent: Get a webhook's details
    question: What endpoint and events does a specific webhook use?
  - id: Webhooks_UpdateWebhook
    intent: Update a webhook's details
    question: How do I change the endpoint of an existing webhook?
  - id: Webhooks_DeleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  - id: Webhooks_UpdateWebhookCredentials
    intent: Update a webhook's credentials
    question: How do I rotate the username and password on a webhook?
  - id: Webhooks_DeleteWebhookCredentials
    intent: Remove a webhook's credentials
    question: How do I clear the credentials from a webhook?
  phrasing_ops: 9
  slug: visier-webhooks-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Request an authentication token through OAuth 2.0 with Open ID Connect (OIDC). With OAuth 2.0 with OIDC, use an OAuth 2.0 grant to request an authentication token. The response returns a JSON Web Toke
  name: Visier O Auth2 API
  phrasing_intents:
  - id: OAuth2_UserInfo
    intent: Get the signed-in user's profile
    question: Which user am I authenticated as?
  - id: OAuth2_OAuth2Authorize
    intent: Start the OAuth 2.0 authorization flow
    question: How do I get an authorization code for a client app?
  - id: OAuth2_OAuth2Token
    intent: Exchange an OAuth 2.0 grant for a JWT
    question: How do I exchange an authorization code for a JWT?
  phrasing_ops: 3
  slug: visier-oauth2-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Request an authentication token through basic authentication. With basic authentication, use your username and password to request a secure token. The response returns an ASID token that you can use i
  name: Visier Basic Authentication API
  phrasing_intents:
  - id: BasicAuthentication_ASIDTokenAuthentication
    intent: Request a Visier authentication token
    question: How do I get a secure token to call the Visier API?
  - id: BasicAuthentication_GenerateImpersonationToken
    intent: Request an impersonation token
    question: How do I call the API as another user?
  phrasing_ops: 2
  slug: visier-basic-authentication-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Discover the objects that make up your Visier solution and provide detailed information on the object's schema. You can retrieve detailed information about objects in Visier by retrieving a list of al
  name: Visier Data Model API
  phrasing_intents:
  - id: DataModel_AnalyticObjects
    intent: List analytic objects
    question: What analytic objects exist in my Visier solution?
  - id: DataModel_AnalyticObject
    intent: Get an analytic object
    question: How do I look up one analytic object by its ID?
  - id: DataModel_AnalyticMetrics
    intent: List metrics on an analytic object
    question: Which metrics are defined on a given analytic object?
  - id: DataModel_Dimensions
    intent: List dimensions of an analytic object
    question: What dimensions belong to a specific analytic object?
  - id: DataModel_DimensionMemberMapValidation
    intent: Validate a dimension member map
    question: How do I check that a dimension member map is complete?
  - id: DataModel_Members
    intent: List members of a dimension
    question: What members exist in a dimension of an analytic object?
  - id: DataModel_Member
    intent: Get a dimension member
    question: How do I look up one member of a dimension?
  - id: DataModel_Dimension
    intent: Get a dimension
    question: How do I look up one dimension of an analytic object?
  phrasing_ops: 46
  slug: visier-data-model-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Query against your data in Visier to get aggregate and list data.
  name: Visier Data Query API
  phrasing_intents:
  - id: DataQuery_Aggregate
    intent: Query aggregated data for a time interval
    question: How do I get aggregated headcount by month for a fiscal period?
  - id: DataQuery_ConnectorVersion
    intent: Get the latest data out connector version
    question: What is the latest released version of the Power BI data out connector?
  - id: DataQuery_List
    intent: List values for specific objects
    question: How do I get a list of values for specific data points?
  - id: Query_Snapshot
    intent: Query detailed snapshots over time
    question: How do I get a series of detailed snapshots at defined intervals?
  - id: DataQuery_SqlLike
    intent: Query data with SQL-like syntax
    question: Can I write a SQL-like query to get aggregated or list data?
  phrasing_ops: 5
  slug: visier-data-query-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Send data files to Visier. After we receive the data, Visier starts a receiving job and a processing job to process the data.
  name: Visier Data Upload API
  phrasing_intents:
  - id: DataUpload_FileUpload
    intent: Upload a data file for data loading
    question: How do I upload a CSV or ZIP file for a data load job?
  phrasing_ops: 1
  slug: visier-data-upload-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: 'Manage the encryption keys in your Visier tenant. Administrating tenants can specify the tenant in which to manage keys using the `TargetTenantID` header. For PGP keys, see `/v1/api/pgp-keys`. **Note:'
  name: Visier Encryption Keys API
  phrasing_intents:
  - id: EncryptionKeys_ListAllEncryptionKeysMetadata
    intent: List encryption keys
    question: Which encryption keys exist in my tenant?
  - id: EncryptionKeys_GenerateEncryptionKeys
    intent: Generate an encryption key
    question: How do I create a new encryption key for my tenant?
  - id: EncryptionKeys_DeleteEncryptionKeys
    intent: Delete an encryption key
    question: How do I delete an encryption key?
  phrasing_ops: 3
  slug: visier-encryption-keys-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Manage the IP addresses that can call Visier APIs. **Note:** This API is in **alpha**. While in alpha, APIs may change in a breaking way without notice; functionality may be removed, and no deprecatio
  name: Visier Network Subnets API
  phrasing_intents:
  - id: NetworkSubnets_GetApiSubnets
    intent: List API network subnets
    question: Which IP ranges are allowed to call the Visier APIs?
  - id: NetworkSubnets_SetApiSubnets
    intent: Replace API network subnets
    question: How do I overwrite the entire API network subnet list?
  - id: NetworkSubnets_AddApiSubnets
    intent: Add IP ranges to API network subnets
    question: How do I add new IP ranges to the API network subnet list?
  - id: NetworkSubnets_DeleteApiSubnets
    intent: Remove IP ranges from API network subnets
    question: How do I remove IP ranges from the API network subnet list?
  phrasing_ops: 4
  slug: visier-network-subnets-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Check the health and status of Visier's platform and services.
  name: Visier System Status API
  phrasing_intents:
  - id: SystemStatus_SystemStatus
    intent: Check overall system status
    question: Is Visier's system up or down right now?
  - id: SystemStatus_PostSystemStatus
    intent: Check overall system status (POST)
    question: Can I check the overall system status with a POST request?
  phrasing_ops: 2
  slug: visier-system-status-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Manage user groups in Visier, such as creating, updating, and deleting user groups in bulk.
  name: Visier User Groups V2 API
  phrasing_intents:
  - id: UserGroupsV2_GetUserGroups
    intent: List user groups
    question: Which user groups exist in my tenant?
  - id: UserGroupsV2_PutUserGroups
    intent: Replace user groups
    question: How do I overwrite several user groups with a new definition?
  - id: UserGroupsV2_CreateUserGroups
    intent: Create user groups
    question: How do I add new user groups?
  - id: UserGroupsV2_DeleteUserGroups
    intent: Delete user groups
    question: How do I delete several user groups at once?
  - id: UserGroupsV2_PatchUserGroups
    intent: Change fields of user groups
    question: Can I change just the users in a user group without resending the rest?
  - id: UserGroupsV2_RevertUserGroupsToParent
    intent: Revert user groups to their parent
    question: How do I undo tenant overrides and go back to the blueprint?
  - id: UserGroupsV2_GetUserGroup
    intent: Get a user group
    question: What permissions and users does a user group have?
  - id: UserGroupsV2_DeleteUserGroup
    intent: Delete a user group
    question: How do I delete one user group?
  phrasing_ops: 8
  slug: visier-user-groups-v2-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Manage users within an organization, such as assigning permissions to users and retrieving user permission assignments and application logs. **Tip:** Visier recommends that administrating tenant users
  name: Visier Users V1 API
  phrasing_intents:
  - id: UsersV1_AssignPermissions
    intent: Assign a permission to users
    question: How do I give a specific permission to a set of users?
  - id: UsersV1_RemovePermissions
    intent: Remove a permission from users
    question: How do I take a permission away from certain users?
  - id: UsersV1_GetPermissionAssignedUsers
    intent: List users assigned a permission
    question: Which users have a given permission assigned?
  - id: UsersV1_GetAllUserGroups
    intent: List all user groups
    question: What user groups exist in my tenant?
  - id: UsersV1_AssignPermissionsToUserGroups
    intent: Assign a permission to user groups
    question: How do I give a permission to every user in a user group?
  - id: UsersV1_RevokePermissionsFromUserGroups
    intent: Remove a permission from user groups
    question: How do I take a permission away from a user group?
  - id: UsersV1_AddUsersToUserGroup
    intent: Add users to user groups
    question: How do I put specific users into a user group?
  - id: UsersV1_RemoveUsersFromUserGroup
    intent: Remove users from user groups
    question: How do I take users out of a user group?
  phrasing_ops: 19
  slug: visier-users-v1-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Manage users in bulk, such as creating, updating, and deleting many users. **Tip:** Visier recommends that administrating tenant users focus primarily on managing users at the administrating tenant le
  name: Visier Users V2 API
  phrasing_intents:
  - id: UsersV2_UpdateUsers
    intent: Update existing users
    question: How do I rename an existing user or disable them?
  - id: UsersV2_AddUsers
    intent: Create new users
    question: How do I add new users to a tenant?
  - id: UsersV2_DeleteUsers
    intent: Delete existing users
    question: How do I remove a user from a tenant?
  phrasing_ops: 3
  slug: visier-users-v2-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Manage users within an organization. Users V3 offers the ability to update or insert (upsert) a user.
  name: Visier Users V3 API
  phrasing_intents:
  - id: UsersV3_UpdateUsers
    intent: Create or update a user
    question: How do I add a new user to Visier?
  phrasing_ops: 1
  slug: visier-users-v3-api
artifact_total: 118
asyncapis:
- description: ''
  name: Visier Webhooks
  slug: visier-webhooks
collections:
- collection_type: open
  name: Visier Analytic Model Analytic Objects V2 API
  slug: open-visier-analyticobjectsv2-api
- collection_type: open
  name: Visier Authentication Basic Authentication API
  slug: open-visier-basicauthentication-api
- collection_type: open
  name: Compensation Benchmarks API
  slug: open-visier-benchmarks-api
- collection_type: open
  name: Visier Analytic Model Concepts V2 API
  slug: open-visier-conceptsv2-api
- collection_type: open
  name: Visier Administration Consolidated Analytics API
  slug: open-visier-consolidatedanalytics-api
- collection_type: open
  name: Visier Data In Data And Job Handling API
  slug: open-visier-dataandjobhandling-api
- collection_type: open
  name: Visier Data Out Data Export Connectors API API
  slug: open-visier-dataexportconnectorsapi-api
- collection_type: open
  name: Visier Data In Data Intake API
  slug: open-visier-dataintake-api
- collection_type: open
  name: Visier Analytic Model Data Model API
  slug: open-visier-datamodel-api
- collection_type: open
  name: Visier Data Out Data Query API
  slug: open-visier-dataquery-api
- collection_type: open
  name: Visier Data In Data Upload API
  slug: open-visier-dataupload-api
- collection_type: open
  name: Visier Data Out Data Version Export API
  slug: open-visier-dataversionexport-api
- collection_type: open
  name: Compensation Benchmarks Dimensions API
  slug: open-visier-dimensions-api
- collection_type: open
  name: Visier Analytic Model Dimensions V2 API
  slug: open-visier-dimensionsv2-api
- collection_type: open
  name: Visier Data In Direct Data Intake API
  slug: open-visier-directdataintake-api
- collection_type: open
  name: Visier Administration Email Domains API
  slug: open-visier-emaildomains-api
- collection_type: open
  name: Visier Administration Encryption Keys API
  slug: open-visier-encryptionkeys-api
- collection_type: open
  name: Skills Intelligence Engine Jobs Library API
  slug: open-visier-jobs-library-api
- collection_type: open
  name: Visier Analytic Model Metrics V2 API
  slug: open-visier-metricsv2-api
- collection_type: open
  name: Visier Administration Network Subnets API
  slug: open-visier-networksubnets-api
- collection_type: open
  name: Visier Authentication O Auth2 API
  slug: open-visier-oauth2-api
- collection_type: open
  name: Visier Analytic Model Object Configuration API
  slug: open-visier-objectconfiguration-api
- collection_type: open
  name: Visier Administration Permissions API
  slug: open-visier-permissions-api
- collection_type: open
  name: Visier Analytic Model Personalized Alerts API
  slug: open-visier-personalizedalerts-api
- collection_type: open
  name: Visier Data In PGP Keys API
  slug: open-visier-pgpkeys-api
- collection_type: open
  name: Visier Planning Public Plan Administration API
  slug: open-visier-planadministration-api
- collection_type: open
  name: Visier Planning Public Plan Data Load API
  slug: open-visier-plandataload-api
- collection_type: open
  name: Visier Planning Public Plan Events API
  slug: open-visier-planevents-api
- collection_type: open
  name: Visier Administration Production Versions API
  slug: open-visier-productionversions-api
- collection_type: open
  name: Visier Administration Profiles API
  slug: open-visier-profiles-api
- collection_type: open
  name: Visier Administration Projects API
  slug: open-visier-projects-api
- collection_type: open
  name: Visier Administration Release Version Configuration API
  slug: open-visier-releaseversionconfiguration-api
- collection_type: open
  name: Visier Data Out Reporting API
  slug: open-visier-reporting-api
- collection_type: open
  name: Visier Data Out Search API
  slug: open-visier-search-api
- collection_type: open
  name: Visier Administration Sidecar Solutions API
  slug: open-visier-sidecarsolutions-api
- collection_type: open
  name: Skills Intelligence Engine Skills Library API
  slug: open-visier-skills-library-api
- collection_type: open
  name: Visier Data Out Source Files Download API
  slug: open-visier-sourcefilesdownload-api
- collection_type: open
  name: Visier Administration Sources API
  slug: open-visier-sources-api
- collection_type: open
  name: Visier Administration System Status API
  slug: open-visier-systemstatus-api
- collection_type: open
  name: Visier Data In Table Source API
  slug: open-visier-tablesource-api
- collection_type: open
  name: Visier Administration Tenants V1 API
  slug: open-visier-tenantsv1-api
- collection_type: open
  name: Visier Administration Tenants V2 API
  slug: open-visier-tenantsv2-api
- collection_type: open
  name: Visier Administration User Groups V2 API
  slug: open-visier-usergroupsv2-api
- collection_type: open
  name: Visier Administration Users V1 API
  slug: open-visier-usersv1-api
- collection_type: open
  name: Visier Administration Users V2 API
  slug: open-visier-usersv2-api
- collection_type: open
  name: Visier Administration Users V3 API
  slug: open-visier-usersv3-api
- collection_type: open
  name: Visier Administration Vee Configuration API
  slug: open-visier-veeconfiguration-api
- collection_type: open
  name: Visier Data Out Vee V1 API
  slug: open-visier-veev1-api
- collection_type: open
  name: Visier Data Out Vee V2 API
  slug: open-visier-veev2-api
- collection_type: open
  name: Visier Webhooks API
  slug: open-visier-webhooks-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.visier.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/visier/capabilities/visier-capability-edges.yml
  title: Visier Business Capability Map
  type: CapabilityMap
  url: capabilities/visier-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/visier/overlays/visier-administration-apis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/visier-administration-apis-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.visier.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.visier.com/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.visier.com/developer/Default.htm
- group: docs
  title: ''
  type: APIReference
  url: https://docs.visier.com/developer/apis/apis.htm
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.visier.com/developer/apis/apis-get-started-home.htm
- group: operate
  title: ''
  type: Support
  url: https://my.visier.com/csm?id=community_home
- group: company
  title: ''
  type: Blog
  url: https://www.visier.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/visier
- group: start
  title: ''
  type: SignUp
  url: https://www.visier.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.visier.com/terms-of-use-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.visier.com/privacy/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/visier-alpine?tab=collections
- group: operate
  title: ''
  type: StatusPage
  url: https://status.visier.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.visier.com/developer/apis/version-control.htm
- group: operate
  href: https://artifacts.apis.io/visier/changelog/visier-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/visier-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.visier.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/visier/security/visier-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/visier-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.visier.com/trust/compliance/
- group: build
  href: https://artifacts.apis.io/visier/cli/visier-cli.yml
  title: ''
  type: CLI
  url: cli/visier-cli.yml
- group: start
  href: https://artifacts.apis.io/visier/sandbox/visier-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/visier-sandbox.yml
- group: design
  href: https://artifacts.apis.io/visier/components/visier-components.yml
  title: ''
  type: Components
  url: components/visier-components.yml
- group: build
  href: https://artifacts.apis.io/visier/packages/visier-packages.yml
  title: ''
  type: Packages
  url: packages/visier-packages.yml
- group: build
  href: https://artifacts.apis.io/visier/packages/visier-packages.yml
  title: ''
  type: SDKs
  url: packages/visier-packages.yml
- group: agent
  href: https://artifacts.apis.io/visier/well-known/visier-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/visier-well-known.yml
- group: auth
  href: https://artifacts.apis.io/visier/well-known/visier-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/visier-security.txt
- group: agent
  href: https://artifacts.apis.io/visier/llms/visier-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/visier-llms.txt
- group: auth
  href: https://artifacts.apis.io/visier/authentication/visier-authentication.yml
  title: ''
  type: Authentication
  url: authentication/visier-authentication.yml
- group: auth
  href: https://artifacts.apis.io/visier/scopes/visier-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/visier-scopes.yml
- group: design
  href: https://artifacts.apis.io/visier/conventions/visier-conventions.yml
  title: ''
  type: Conventions
  url: conventions/visier-conventions.yml
- group: operate
  href: https://artifacts.apis.io/visier/rate-limits/visier-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/visier-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/visier/errors/visier-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/visier-problem-types.yml
- group: design
  href: https://artifacts.apis.io/visier/lifecycle/visier-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/visier-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/visier/conformance/visier-conformance.yml
  title: ''
  type: Conformance
  url: conformance/visier-conformance.yml
- group: design
  href: https://artifacts.apis.io/visier/data-model/visier-data-model.yml
  title: ''
  type: DataModel
  url: data-model/visier-data-model.yml
- group: auth
  href: https://artifacts.apis.io/visier/security/visier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/visier-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/visier/security/visier-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/visier-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/visier/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/visier/agentic-access/visier-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/visier-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/visier/terms/visier-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/visier-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/visier/privacy/visier-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/visier-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/visier/deprecation/visier-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/visier-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/visier/compliance/visier-compliance.yml
  title: ''
  type: Attestations
  url: compliance/visier-compliance.yml
- group: other
  href: https://artifacts.apis.io/visier/eligibility/visier-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/visier-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/visier/data-license/visier-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/visier-data-license.yml
created: '2026-08-02'
description: Visier is a workforce and people analytics platform that consolidates HR, talent, compensation, and operational data into a purpose-built people data model, then exposes that model for analysis, planning, and AI-assisted question answering. Visier publishes a broad suite of public REST APIs — Data In (Direct Data Intake, Data Upload, job handling), Data Out (Data Query, Vee, exports), Administration (tenants, users, profiles, permissions, projects), Analytic Model (data model, concepts, metrics, dimensions), Planning, Webhooks, and dataset APIs such as Compensation Benchmarks and the Skills Intelligence Engine. OpenAPI v3 definitions for every collection are published on GitHub at visier/openapi-clients, generated Python SDKs ship to PyPI, and a hosted Visier Query MCP server exposes Vee and data-query tools to MCP clients over OAuth 2.0.
image: https://www.visier.com/static/visier-og-image-289b36a6392a307b7342ffcf69bdee4c.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at {vanity_name}.app.visier.com over HTTP; 11 tools listed.
  name: Visier Query MCP Server
  slug: visier-query-mcp-server
modified: '2026-10-06'
name: Visier
nav: Providers
network: true
overview: 'Visier publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 51 APIs, including Analytic Objects V2 API, Benchmarks API, Concepts V2 API, and 48 more. Tagged areas include Company, People Analytics, Workforce Analytics, Human Resources, and HR Technology.


  The Visier catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Visier''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 40 more developer resources.'
random_paper: 18
rate_limits:
- limit_count: 2
  name: Visier Rate Limits
  slug: visier-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Visier API Rules
  rule_count: 56
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 18
  slug: visier-rules
scopes:
- name: Visier Scopes
  scope_count: 2
  slug: visier-scopes
  summary_line: 2 scopes · authorizationCode/password
score:
  band: exemplar
  composite: 68.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.79
      facet: regulatory
      mean: 18.8
      score: 50.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 61.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.91
  coverage:
    artifact_dirs: 42
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 53.8
    developer_ergonomics: 83.1
    discoverability: 78.6
    operational_transparency: 76.2
  previous_composite: 68.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 46.0
      total: 50
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 50.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/visier/visier-2026-08-17T082801.png
security:
- kind: authentication
  name: Visier Authentication
  slug: visier-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: Visier Domain Security
  slug: visier-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Visier Vulnerability Disclosure
  slug: visier-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Visier Trust Center
  slug: visier-trust-center
  summary_line: SOC 2, CSA STAR Level 1
skill_count: 7
skills:
- name: Ask Vee a natural-language workforce question
  slug: visier-ask-vee
  url: https://artifacts.apis.io/visier/skills/visier-ask-vee.md
- name: Authenticate against the Visier API
  slug: visier-authenticate
  url: https://artifacts.apis.io/visier/skills/visier-authenticate.md
- name: Benchmark pay with Visier Compensation Benchmarks
  slug: visier-benchmark-compensation
  url: https://artifacts.apis.io/visier/skills/visier-benchmark-compensation.md
- name: Load data into Visier with Direct Data Intake
  slug: visier-direct-data-intake
  url: https://artifacts.apis.io/visier/skills/visier-direct-data-intake.md
- name: Query workforce metrics from Visier
  slug: visier-query-workforce-metrics
  url: https://artifacts.apis.io/visier/skills/visier-query-workforce-metrics.md
- name: Extract and match skills with the Visier Skills Intelligence Engine
  slug: visier-skills-intelligence
  url: https://artifacts.apis.io/visier/skills/visier-skills-intelligence.md
- name: Subscribe to Visier platform events with webhooks
  slug: visier-subscribe-to-platform-events
  url: https://artifacts.apis.io/visier/skills/visier-subscribe-to-platform-events.md
slug: visier
tags:
- Company
- People Analytics
- Workforce Analytics
- Human Resources
- HR Technology
- Workforce Planning
- Analytics
- Business Intelligence
- Compensation
- Skills
- Artificial Intelligence
- MCP
website: https://www.visier.com/
---
