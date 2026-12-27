---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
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
    openapi_examples: partial
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 416
  human_in_the_loop: 8
  name: Relativity Agentic Access
  operation_count: 749
  slug: relativity-agentic-access
  summary_line: 749 operations · 416 acting · 8 human-in-the-loop
api_count: 32
apis:
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The AnnotationService API from Relativity — 2 operation(s) for annotationservice.
  name: Relativity AnnotationService API
  phrasing_intents:
  - id: postV{version}WorkspacesByWorkspaceIDAnnotationsSave
    intent: Save redactions and highlights on a document
    question: How do I add redactions or highlights to a document in a review workspace?
  - id: getV{version}WorkspacesByWorkspaceIDAnnotationsByDocumentIDByMarkUpSetID
    intent: Get annotations on a document
    question: What annotations exist on a document in a review workspace?
  - id: deleteV{version}WorkspacesByWorkspaceIDAnnotationsByDocumentIDByMarkUpSetID
    intent: Delete annotations from a document
    question: How do I remove annotations from a document in a review workspace?
  phrasing_ops: 3
  slug: relativity-annotationservice-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The ArchiveJobs API from Relativity — 2 operation(s) for archivejobs.
  name: Relativity ArchiveJobs API
  phrasing_intents:
  - id: postV3ArchiveJobs
    intent: Start an archive job
    question: How do I start an archive job to move records into a new archive?
  - id: getV3ArchiveJobsByJobID
    intent: Get an archive job
    question: Has my archive job finished?
  - id: putV3ArchiveJobsByJobID
    intent: Update an archive job
    question: Can I change an archive job after it's created?
  - id: deleteV3ArchiveJobsByJobID
    intent: Delete an archive job
    question: Can I delete an archive job I no longer need?
  phrasing_ops: 4
  slug: relativity-archivejobs-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The ARM Module v1 API from Relativity — 20 operation(s) for arm module v1.
  name: Relativity ARM Module v1 API
  phrasing_intents:
  - id: Relativity.ARM.Services.Interfaces.V1.TaskAction.IArmTaskActionManager.RetryFailedTaskAsync
    intent: Retry a failed ARM task
    question: How do I retry a task that failed in ARM?
  - id: Relativity.ARM.Services.Interfaces.V1.Restore.IArmRestoreJobManager.CreateAsync
    intent: Create a restore job
    question: How do I start a restore job for a database?
  - id: Relativity.ARM.Services.Interfaces.V1.Restore.IArmRestoreJobManager.ReadAsync
    intent: Get a restore job
    question: What is the status of a restore job?
  - id: Relativity.ARM.Services.Interfaces.V1.Restore.IArmRestoreJobManager.UpdateAsync
    intent: Update a restore job
    question: Can I update an existing restore job?
  - id: Relativity.ARM.Services.Interfaces.V1.Restore.IArmRestoreJobManager.DeleteAsync
    intent: Delete a restore job
    question: How do I delete a restore job?
  - id: Relativity.ARM.Services.Interfaces.V1.Move.IArmMoveJobManager.CreateAsync
    intent: Create a move job
    question: How do I start a move job for a database?
  - id: Relativity.ARM.Services.Interfaces.V1.Move.IArmMoveJobManager.ReadAsync
    intent: Get a move job
    question: What is the status of a move job?
  - id: Relativity.ARM.Services.Interfaces.V1.Move.IArmMoveJobManager.UpdateAsync
    intent: Update a move job
    question: Can I update an existing move job?
  phrasing_ops: 28
  slug: relativity-arm-module-v1-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The ARM Module v3 API from Relativity — 7 operation(s) for arm module v3.
  name: Relativity ARM Module v3 API
  phrasing_intents:
  - id: Relativity.ARM.Services.Interfaces.V3.Restore.IArmRestoreJobManager.CreateAsync
    intent: Start a restore job
    question: How do I kick off a restore job for a case?
  - id: Relativity.ARM.Services.Interfaces.V3.Restore.IArmRestoreJobManager.ReadAsync
    intent: Get a restore job
    question: What is the status of a restore job?
  - id: Relativity.ARM.Services.Interfaces.V3.Restore.IArmRestoreJobManager.UpdateAsync
    intent: Update a restore job
    question: Can I update an existing restore job?
  - id: Relativity.ARM.Services.Interfaces.V3.Restore.IArmRestoreJobManager.DeleteAsync
    intent: Delete a restore job
    question: How do I delete a restore job?
  - id: Relativity.ARM.Services.Interfaces.V3.JobInformation.IArmJobInformationManager.GetJobStatusAsync
    intent: Check a job's status
    question: Is my archive or restore job finished?
  - id: Relativity.ARM.Services.Interfaces.V3.JobAction.IArmJobActionManager.CancelAsync
    intent: Cancel a job
    question: How do I cancel an archive or restore job?
  - id: Relativity.ARM.Services.Interfaces.V3.JobAction.IArmJobActionManager.RunAsync
    intent: Run a job
    question: How do I start an archive or restore job?
  - id: Relativity.ARM.Services.Interfaces.V3.Archive.IArmArchiveJobManager.CreateAsync
    intent: Start an archive job
    question: How do I archive a case into the archive?
  phrasing_ops: 11
  slug: relativity-arm-module-v3-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The BillableSummaryReports API from Relativity — 4 operation(s) for billablesummaryreports.
  name: Relativity BillableSummaryReports API
  phrasing_intents:
  - id: getV4BillableSummaryReportsFile
    intent: Download a billable summary report file
    question: How do I download the billable summary report for a container on a given date?
  - id: getV4BillableSummaryReports
    intent: List billable summary reports
    question: Which billable summary reports are available?
  - id: getV4BillableSummaryReportsLatest
    intent: Get the latest summary report per container
    question: What is the most recent billable summary report for each container I have access to?
  - id: postV4BillableSummaryReportsDirectoryDetails
    intent: Get details of a directory inside a summary report
    question: How do I get the details of a directory inside a billable summary report?
  phrasing_ops: 4
  slug: relativity-billablesummaryreports-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The BillingConfiguration API from Relativity — 10 operation(s) for billingconfiguration.
  name: Relativity BillingConfiguration API
  phrasing_intents:
  - id: postApiV1BillingConfigurationProductConfigurations
    intent: Get product configuration for a date range
    question: How do I get the product configuration for a specific month?
  - id: postApiV1BillingConfigurationPackageConsumption
    intent: Get package consumption for an instance
    question: How much of each package has an instance consumed?
  - id: postApiV1BillingConfigurationAvailableProducts
    intent: List available product plans for an instance
    question: Which product plans are available for my instance in a given month?
  - id: postApiV1BillingConfigurationAvailablePackages
    intent: List available packages for an instance
    question: What package options are available for my instance?
  - id: postApiV1BillingConfigurationProductsAndPackagesAvailability
    intent: Check product and package availability for an instance
    question: Are products and packages available for an instance in a given month?
  - id: postApiV2BillingConfigurationProductConfigurations
    intent: Get product configuration for a date range (v2)
    question: How do I get the product configuration for a specific month with the v2 API?
  - id: postApiV2BillingConfigurationPackageConsumption
    intent: Get package consumption for an instance (v2)
    question: How much of each package has an instance consumed with the v2 API?
  - id: postApiV2BillingConfigurationAvailableProducts
    intent: List available products for an instance (v2)
    question: Which products can I order for my instance via the v2 billing config?
  phrasing_ops: 10
  slug: relativity-billingconfiguration-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The BillingInsights API from Relativity — 6 operation(s) for billinginsights.
  name: Relativity BillingInsights API
  phrasing_intents:
  - id: getApiV1BillingInsightsHierarchyLookupByLevel
    intent: Look up billing artifact IDs at a level
    question: Which workspace, matter or client IDs can I use to filter billing data?
  - id: postApiV1BillingInsightsMonthDetails
    intent: Get monthly billing metrics
    question: How much did a workspace or matter cost last month?
  - id: postApiV1BillingInsightsUsersDetails
    intent: Get users with billing attributes
    question: Which users were billed in a given month?
  - id: getApiV2BillingInsightsHierarchyLookupByLevel
    intent: Look up billing artifact IDs at a level
    question: Which workspace, matter or client IDs can I use to filter billing data?
  - id: postApiV2BillingInsightsMonthDetails
    intent: Get monthly billing metrics
    question: How much did a workspace or matter cost last month?
  - id: postApiV2BillingInsightsUsersDetails
    intent: Get users with billing attributes
    question: Which users were billed in a given month?
  phrasing_ops: 6
  slug: relativity-billinginsights-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Client Side Libraries Module API from Relativity — 1 operation(s) for client side libraries module.
  name: Relativity Client Side Libraries Module API
  phrasing_intents:
  - id: Import.Services.V1.ClientSideLibrariesController.GetScript
    intent: Get a client-side import script
    question: How do I fetch a client-side library script for importing data?
  phrasing_ops: 1
  slug: relativity-client-side-libraries-module-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The ColdStorage API from Relativity — 1 operation(s) for coldstorage.
  name: Relativity ColdStorage API
  phrasing_intents:
  - id: getV1WorkspaceByWorkspaceIdColdStorageStatus
    intent: Check a workspace's cold storage status
    question: Is my workspace in cold storage?
  phrasing_ops: 1
  slug: relativity-coldstorage-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The CollectAPI API from Relativity — 6 operation(s) for collectapi.
  name: Relativity CollectAPI API
  phrasing_intents:
  - id: putCollectServicesV1CollectAPIByWorkspaceIdCollection
    intent: Replace a workspace's collection settings
    question: Can I change the processing source location or job number of a collection?
  - id: postCollectServicesV1CollectAPIByWorkspaceIdCollectionByCollectionArtifactIdStartTargetGeneration
    intent: Start target generation for a collection
    question: How do I kick off target generation for a collection?
  - id: getCollectServicesV1CollectAPIByWorkspaceArtifactIdCollectionByCollectionArtifactIdTargetGeneration
    intent: Check target generation progress for a collection
    question: Has target generation finished for my collection?
  - id: patchCollectServicesV1CollectAPIByWorkspaceArtifactIdCollectionByCollectionArtifactIdStartCollection
    intent: Start a collection
    question: How do I start collecting documents into a collection?
  - id: getCollectServicesV1CollectAPIByWorkspaceArtifactIdCollectionByCollectionArtifactId
    intent: Get a collection
    question: What are the settings of a collection?
  - id: patchCollectServicesV1CollectAPIByWorkspaceIdCollectionByCollectionArtifactIdStop
    intent: Stop a collection
    question: How do I stop a collection that is still running?
  phrasing_ops: 6
  slug: relativity-collectapi-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Conceptual Analytics v1 API from Relativity — 4 operation(s) for conceptual analytics v1.
  name: Relativity Conceptual Analytics v1 API
  phrasing_intents:
  - id: Analytics.Conceptual.Service.Interfaces.Public.v1.IConceptualIndexService.CreateAsync
    intent: Create a conceptual index
    question: How do I create a conceptual index in a workspace?
  - id: Analytics.Conceptual.Service.Interfaces.Public.v1.IConceptualIndexService.ReadAsync
    intent: Get a conceptual index
    question: What training set and stop words does a conceptual index use?
  - id: Analytics.Conceptual.Service.Interfaces.Public.v1.IConceptualIndexService.UpdateAsync
    intent: Update a conceptual index
    question: How do I change the training set of an existing conceptual index?
  - id: Analytics.Conceptual.Service.Interfaces.Public.v1.IConceptualIndexService.DeleteAsync
    intent: Delete a conceptual index
    question: How do I delete a conceptual index?
  - id: Analytics.Conceptual.Service.Interfaces.Public.v1.IConceptualIndexService.GetStatusAsync
    intent: Check a conceptual index's status
    question: Is my conceptual index ready?
  - id: Analytics.Conceptual.Service.Interfaces.Public.v1.IConceptualIndexService.SubmitJobAsync
    intent: Submit a job to a conceptual index
    question: How do I submit a job to a conceptual index?
  - id: Analytics.Conceptual.Service.Interfaces.Public.v1.IConceptualIndexService.CancelJobAsync
    intent: Cancel a job on a conceptual index
    question: How do I cancel a job running on a conceptual index?
  phrasing_ops: 7
  slug: relativity-conceptual-analytics-v1-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Directory API from Relativity — 2 operation(s) for directory.
  name: Relativity Directory API
  phrasing_intents:
  - id: getV4DirectoryContainers
    intent: List available directory containers
    question: Which directory containers exist in Relativity?
  - id: postV4DirectoryDirectories
    intent: List directories under a path
    question: How do I list the subdirectories under a path?
  phrasing_ops: 2
  slug: relativity-directory-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Document Configuration Module API from Relativity — 2 operation(s) for document configuration module.
  name: Relativity Document Configuration Module API
  phrasing_intents:
  - id: Import.Services.V1.IDocumentConfigurationController.CreateAsync
    intent: Create a document configuration for an import job
    question: How do I set up document configuration for an import job?
  - id: Import.Services.V1.IDocumentConfigurationController.ReadAsync
    intent: Get document configuration for an import job
    question: What document configuration is set on an import job?
  phrasing_ops: 2
  slug: relativity-document-configuration-module-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The DocumentViewerService API from Relativity — 1 operation(s) for documentviewerservice.
  name: Relativity DocumentViewerService API
  phrasing_intents:
  - id: postV{version}DocumentViewerServiceManagerGetViewerContentKeyAsync
    intent: Get a viewer content key for a document
    question: Can I get a viewer content key to display a converted document?
  phrasing_ops: 1
  slug: relativity-documentviewerservice-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The DtSearchIndex Module v1 API from Relativity — 39 operation(s) for dtsearchindex module v1.
  name: Relativity DtSearchIndex Module v1 API
  phrasing_intents:
  - id: Relativity.DTSearch.V1.WorkloadDiscoveryManager.IWorkloadDiscoveryManager.GetWorkloadAsync
    intent: Get the DT search workload for an agent
    question: Which DT search workload is an agent running?
  - id: Relativity.DTSearch.V1.ConsistencyCheckManager.IConsistencyCheckManager.GetIsAffectedAsync
    intent: Check if an index is consistency-checked
    question: Is a given DT search index consistency-checked?
  - id: Relativity.DTSearch.V1.ArmTestService.IArmTestService.GetArchiveLocationAsync
    intent: Get the test archive location
    question: Where is the archive location for the DT Search test service?
  - id: Relativity.DTSearch.V1.ArmTestService.IArmTestService.SetDtSearchIndexLocationToNullAsync
    intent: Set the test archive location to null
    question: Can I clear the test archive location by setting it to null?
  - id: Relativity.DTSearch.V1.ArmTestService.IArmTestService.SetDtSearchIndexLocationToEmptyStringAsync
    intent: Set the test archive location to an empty string
    question: Can I set the test archive location to an empty string?
  - id: Relativity.DTSearch.V1.DTSearchIndexManager.IDtSearchIndexManager.GetSearchableSetAsync
    intent: List saved searchable sets in a workspace
    question: Which saved searchable sets exist in a workspace?
  - id: Relativity.DTSearch.V1.DTSearchIndexManager.IDtSearchIndexManager.SearchableSetContainsLongTextField
    intent: Check if a searchable set has long text fields
    question: Does a saved searchable set contain long text fields?
  - id: Relativity.DTSearch.V1.DTSearchIndexManager.IDtSearchIndexManager.GetIndexShareLocationAsync
    intent: Get the index share location for a workspace
    question: Where are the index shares located for a workspace?
  phrasing_ops: 45
  slug: relativity-dtsearchindex-module-v1-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Glacier Jobs API from Relativity — 1 operation(s) for glacier jobs.
  name: Relativity Glacier Jobs API
  phrasing_intents:
  - id: GetGlacierJobStatus
    intent: Check a Glacier job's status
    question: Has my Glacier archive or restore job finished?
  phrasing_ops: 1
  slug: relativity-glacier-jobs-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Glacier Restore API from Relativity — 1 operation(s) for glacier restore.
  name: Relativity Glacier Restore API
  phrasing_intents:
  - id: StartGlacierRestore
    intent: Restore archived data from Glacier
    question: How do I get archived data back from Glacier storage?
  phrasing_ops: 1
  slug: relativity-glacier-restore-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Glacier Storage API from Relativity — 2 operation(s) for glacier storage.
  name: Relativity Glacier Storage API
  phrasing_intents:
  - id: ListGlaciers
    intent: List Glacier storage vaults
    question: Which Glacier storage vaults do I have?
  - id: GetGlacierReports
    intent: Download a Glacier inventory report
    question: How do I get the inventory report for a Glacier vault?
  phrasing_ops: 2
  slug: relativity-glacier-storage-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Glacier Store API from Relativity — 1 operation(s) for glacier store.
  name: Relativity Glacier Store API
  phrasing_intents:
  - id: StartGlacierStore
    intent: Start a new Glacier store
    question: How do I archive a folder into Glacier storage?
  phrasing_ops: 1
  slug: relativity-glacier-store-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Health Check Module API from Relativity — 1 operation(s) for health check module.
  name: Relativity Health Check Module API
  phrasing_intents:
  - id: Import.Services.V1.HealthCheckController.HealthCheckAsync
    intent: Check that the Import service is available
    question: Is the Relativity Import service up and responding?
  phrasing_ops: 1
  slug: relativity-health-check-module-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Identity Module v1 API from Relativity — 62 operation(s) for identity module v1.
  name: Relativity Identity Module v1 API
  phrasing_intents:
  - id: Relativity.Identity.Server.V1.Services.Interfaces.IFederatedInstanceManager.GetKeplerStatusAsync
    intent: Check the federated instance manager status
    question: Is the federated instance manager up?
  - id: Relativity.Identity.Server.V1.Services.Interfaces.IFederatedInstanceManager.ReadAllAsync
    intent: List federated instances
    question: Which federated instances are configured?
  - id: Relativity.Identity.Server.V1.Services.Interfaces.IFederatedInstanceManager.CreateAsync
    intent: Create a federated instance
    question: How do I add a new federated instance?
  - id: Relativity.Identity.Server.V1.Services.Interfaces.IFederatedInstanceManager.UpdateAsync
    intent: Update a federated instance
    question: Can I change an existing federated instance?
  - id: Relativity.Identity.Server.V1.Services.Interfaces.IFederatedInstanceManager.ReadAsync
    intent: Get a federated instance
    question: What are the details of one federated instance?
  - id: Relativity.Identity.Server.V1.Services.Interfaces.IFederatedInstanceManager.DeleteAsync
    intent: Remove a federated instance
    question: How do I remove a federated instance?
  - id: Relativity.Identity.Server.V1.Services.Interfaces.IOAuth2ClientManager.GetKeplerStatusAsync
    intent: Check the OAuth2 client manager status
    question: Is the OAuth2 client manager service running?
  - id: Relativity.Identity.Server.V1.Services.Interfaces.IOAuth2ClientManager.ReadAllAsync
    intent: List OAuth2 clients
    question: Which OAuth2 clients have been registered?
  phrasing_ops: 80
  slug: relativity-identity-module-v1-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Import Job Module API from Relativity — 11 operation(s) for import job module.
  name: Relativity Import Job Module API
  phrasing_intents:
  - id: Import.Services.V1.ImportJobController.CreateAsync
    intent: Create an import job
    question: How do I start a new import job in a workspace?
  - id: Import.Services.V1.ImportJobController.CancelAsync
    intent: Cancel an import job
    question: How do I cancel an import job that is still running?
  - id: Import.Services.V1.ImportJobController.BeginAsync
    intent: Start an import job
    question: How do I kick off an import job once it is created?
  - id: Import.Services.V1.ImportJobController.EndAsync
    intent: End an import job
    question: How do I mark an import job as finished?
  - id: Import.Services.V1.ImportJobController.PauseAsync
    intent: Pause an import job
    question: How do I pause a tagged import job that is running?
  - id: Import.Services.V1.ImportJobController.ResumeAsync
    intent: Resume a paused import job
    question: How do I resume an import job I paused earlier?
  - id: Import.Services.V1.ImportJobController.GetProgressAsync
    intent: Get an import job's progress
    question: How far along is my import job?
  - id: Import.Services.V1.ImportJobController.GetDetailsAsync
    intent: Get an import job's details
    question: What are the details of an import job?
  phrasing_ops: 11
  slug: relativity-import-job-module-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Import Source Module API from Relativity — 8 operation(s) for import source module.
  name: Relativity Import Source Module API
  phrasing_intents:
  - id: Import.Services.V1.IImportSourceController.AddSourceAsync
    intent: Add a source to an import job
    question: How do I add a file or folder to an import job?
  - id: Import.Services.V1.IImportSourceController.GetColumnsAsync
    intent: List columns read from a source
    question: Which columns did the import read from my data source?
  - id: Import.Services.V1.IImportSourceController.GetDetailsAsync
    intent: Get details of a source in an import job
    question: What are the details of one source in my import job?
  - id: Import.Services.V1.IImportSourceController.DeleteParentFolderAsync
    intent: Delete a source's parent folder
    question: Can I delete the parent folder of a source's load file?
  - id: Import.Services.V1.IImportSourceController.GetSourcesAsync
    intent: List sources in an import job
    question: Which sources are in my import job?
  - id: Import.Services.V1.IImportSourceController.GetItemErrorsAsync
    intent: Get item-level errors for a source
    question: Why are some items in my import source failing?
  - id: Import.Services.V1.IImportSourceController.GetErrorLoadfileAsync
    intent: Get the load file with import errors
    question: Where is the load file containing the rows that failed import?
  - id: Import.Services.V1.IImportSourceController.GetProgressAsync
    intent: Get import progress for a source
    question: How far along is my import of a single source?
  phrasing_ops: 8
  slug: relativity-import-source-module-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The JobInformation API from Relativity — 1 operation(s) for jobinformation.
  name: Relativity JobInformation API
  phrasing_intents:
  - id: getV3JobsByJobIDStatus
    intent: Check a job's status and progress
    question: How far along is a long-running job?
  phrasing_ops: 1
  slug: relativity-jobinformation-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Legal Hold Module API from Relativity — 14 operation(s) for legal hold module.
  name: Relativity Legal Hold Module API
  phrasing_intents:
  - id: kCura.LegalHold.Services.ICustodianPortalAuthUrlManager.GetPortalRedirectUrl
    intent: Get a custodian portal login link
    question: How do I get a link for a custodian to log in to the legal hold portal?
  - id: kCura.LegalHold.Services.ICustodianRequestManager.ActiveCustodianSummary
    intent: List active custodians
    question: Which custodians are currently active in my workspace?
  - id: kCura.LegalHold.Services.IGoogleAuthorizationManager.GetRedirectUriAsync
    intent: Get the G Suite redirect URI
    question: What redirect URI should I send a user to when authorizing G Suite?
  - id: kCura.LegalHold.Services.IGoogleAuthorizationManager.ProcessGSuiteAuthRedirectAsync
    intent: Complete the G Suite authorization redirect
    question: How do I finish the G Suite authorization after the user grants access?
  - id: kCura.LegalHold.Services.IGraphAuthorizationManager.AuthorizeMicrosoftGraph
    intent: Complete the Microsoft Graph authorization redirect
    question: How do I finish the Microsoft Graph authorization after the user approves?
  - id: kCura.LegalHold.Services.IGraphAuthorizationManager.GetAuthorizedUser
    intent: Get the user behind a Graph authorization
    question: Which user is currently authorized for Microsoft Graph in this workspace?
  - id: kCura.LegalHold.Services.IPreservationManager.GetCustodiansAsync
    intent: List custodians on a preservation project
    question: Who are the custodians on a preservation project?
  - id: kCura.LegalHold.Services.IPreservationManager.InstalledAsync
    intent: Check if preservation is installed
    question: Is the preservation module installed in this workspace?
  phrasing_ops: 14
  slug: relativity-legal-hold-module-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Metadata API from Relativity — 1 operation(s) for metadata.
  name: Relativity Metadata API
  phrasing_intents:
  - id: getV1Metadata
    intent: Get metadata for report creation
    question: What metadata fields do I need to create a report?
  phrasing_ops: 1
  slug: relativity-metadata-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Metrics Module API from Relativity — 8 operation(s) for metrics module.
  name: Relativity Metrics Module API
  phrasing_intents:
  - id: Relativity.Telemetry.Services.Metrics.IAPMManager.LogCountAsync
    intent: Log a telemetry counter value
    question: How do I send a counter metric to Relativity telemetry?
  - id: Relativity.Telemetry.Services.Metrics.IAPMManager.LogTimerAsync
    intent: Log a telemetry timer value
    question: How do I record how long an operation took in telemetry?
  - id: Relativity.Telemetry.Services.Metrics.IMetricsManager.LogTimerAsLongAsync
    intent: Log a timer as a long value in a bucket
    question: How do I log a timer as a long value in a specific bucket?
  - id: Relativity.Telemetry.Services.Metrics.IMetricsManager.LogTimerAsDoubleAsync
    intent: Log a timer as a double value in a bucket
    question: How do I log a timer as a double value in a specific bucket?
  - id: Relativity.Telemetry.Services.Metrics.IMetricsManager.LogPointInTimeStringAsync
    intent: Log a point-in-time string value
    question: How do I log a point-in-time string metric?
  - id: Relativity.Telemetry.Services.Metrics.IMetricsManager.LogPointInTimeLongAsync
    intent: Log a point-in-time long value
    question: How do I log a point-in-time long value?
  - id: Relativity.Telemetry.Services.Metrics.IMetricsManager.LogPointInTimeDoubleAsync
    intent: Log a point-in-time double value
    question: How do I log a point-in-time double value?
  - id: Relativity.Telemetry.Services.Metrics.IMetricsManager.LogMetricsAsync
    intent: Log several metrics at once
    question: How do I send a batch of metrics in one telemetry call?
  phrasing_ops: 8
  slug: relativity-metrics-module-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Object Manager v1 API from Relativity — 12 operation(s) for object manager v1.
  name: Relativity Object Manager v1 API
  phrasing_intents:
  - id: Relativity.ObjectManager.Server.ObjectManager.V1.Manager.IObjectManager.QueryAsync
    intent: Query objects in a workspace
    question: How do I fetch a batch of objects from a workspace by a query?
  - id: Relativity.ObjectManager.Server.ObjectManager.V1.Manager.IObjectManager.UpdateAsync
    intent: Update objects in a workspace
    question: How do I update existing objects in a workspace?
  - id: Relativity.ObjectManager.Server.ObjectManager.V1.Manager.IObjectManager.ReadAsync
    intent: Read objects in a workspace
    question: How do I read objects from a workspace by a read request?
  - id: Relativity.ObjectManager.Server.ObjectManager.V1.Manager.IObjectManager.DeleteAsync
    intent: Delete objects from a workspace
    question: How do I delete objects from a workspace?
  - id: Relativity.ObjectManager.Server.ObjectManager.V1.Manager.IObjectManager.CreateAsync
    intent: Create objects in a workspace
    question: How do I create new objects in a workspace?
  - id: Relativity.ObjectManager.Server.ObjectManager.V1.Manager.IObjectManager.QuerySlimAsync
    intent: Query object IDs in a workspace
    question: How do I get only object IDs from a workspace query?
  - id: Relativity.ObjectManager.Server.ObjectManager.V1.Manager.IObjectManager.StreamLongTextAsync
    intent: Stream long text from an object
    question: How do I stream long text content out of an object?
  - id: Relativity.ObjectManager.Server.ObjectManager.V1.Manager.IObjectManager.InitializeExportAsync
    intent: Initialize a long text export
    question: How do I start exporting long text from a workspace?
  phrasing_ops: 12
  slug: relativity-object-manager-v1-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: Use the Relativity Object Manager to discover prerequisite artifact IDs before creating Collect collections. These calls are read-only and use the same Bearer token authentication as the Collect API.
  name: Relativity ObjectManagerAPI API
  phrasing_intents:
  - id: postRelativityRestApiRelativityObjectManagerV1Workspace1ObjectQueryslim
    intent: List workspaces and matters for Collect
    question: Which workspaces and matters exist in my environment for Collect?
  - id: postRelativityRestApiRelativityObjectManagerV1WorkspaceByWorkspaceIdObjectQueryslim
    intent: List source instances and processing profiles
    question: What source instances and processing profiles exist in a workspace?
  phrasing_ops: 2
  slug: relativity-objectmanagerapi-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: External public API for managing role assignments. Role keys must use the r1_ prefix (e.g. r1_staging_viewer). End user token is required
  name: Relativity Permissions Access Control API
  phrasing_intents:
  - id: getAccessControlPublicV1RoleAssignmentsByNodeTypeByNodeKey
    intent: List role assignments on a fileshare
    question: Who has what roles on a particular fileshare?
  - id: postAccessControlPublicV1RoleAssignmentsByNodeTypeByNodeKey
    intent: Assign or revoke roles on a fileshare
    question: How do I give a user a role on a fileshare?
  - id: getAccessControlPublicV1RoleAssignmentsInstance
    intent: List role assignments on the tenant
    question: Which roles are assigned across the whole tenant?
  - id: postAccessControlPublicV1RoleAssignmentsInstance
    intent: Assign or revoke roles on the tenant
    question: How do I change roles for everyone across the tenant at once?
  phrasing_ops: 4
  slug: relativity-permissions-access-control-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The PersistentHighlightService API from Relativity — 4 operation(s) for persistenthighlightservice.
  name: Relativity PersistentHighlightService API
  phrasing_intents:
  - id: getV{version}WorkspacesByWorkspaceIDDocumentsByDocumentIDHighlightSets
    intent: List highlight sets and terms on one document
    question: Which persistent highlight sets and terms apply to a specific document?
  - id: postV{version}WorkspacesByWorkspaceIDHighlightsByPersistentHighlightSetIDState
    intent: Activate or deactivate a highlight set or terms
    question: How do I turn a persistent highlight set on or off?
  - id: getV{version}WorkspacesByWorkspaceIDHighlightSets
    intent: List all persistent highlight sets in a workspace
    question: What persistent highlight sets exist in my workspace?
  - id: postV{version}WorkspacesByWorkspaceIDHighlightsByPersistentHighlightSetIDAddTerms
    intent: Add terms to a persistent highlight set
    question: How do I add new terms to an existing highlight set?
  phrasing_ops: 4
  slug: relativity-persistenthighlightservice-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Processing Module v1 API from Relativity — 51 operation(s) for processing module v1.
  name: Relativity Processing Module v1 API
  phrasing_intents:
  - id: Relativity.Processing.V1.Services.IFileDeletionManager.ProcessFilesToDeleteAsync
    intent: List processed files ready to delete
    question: Which processed files are queued for deletion in my workspace?
  - id: Relativity.Processing.V1.Services.IFileDeletionManager.ConfirmProcessedFilesDeletionAsync
    intent: Confirm deletion of processed files
    question: How do I confirm the deletion of processed files I've queued?
  - id: Relativity.Processing.V1.Services.IFieldMappingManager.UpdateExternalMappingAsync
    intent: Update an external field mapping
    question: How do I map an external field to a Relativity field?
  - id: Relativity.Processing.V1.Services.IFieldMappingManager.GetAutoMappedFieldGuidsAsync
    intent: List auto-mapped field GUIDs
    question: Which fields were auto-mapped in my workspace?
  - id: Relativity.Processing.V1.Services.IFieldMappingManager.IsFieldMappingAvailableAsync
    intent: Check if field mapping is available
    question: Is a field mapping available for my workspace?
  - id: Relativity.Processing.V1.Services.IFieldMappingManager.GetInvariantFieldsAsync
    intent: List invariant fields in a workspace
    question: What invariant fields exist in my workspace?
  - id: Relativity.Processing.V1.Services.IFieldMappingManager.GetInvariantFieldsPaginatedAsync
    intent: List invariant fields for a workspace
    question: Which fields are invariant for a Relativity Processing workspace?
  - id: Relativity.Processing.V1.Services.IFieldMappingManager.GetMetadataFieldsAsync
    intent: List metadata fields in a workspace
    question: Which metadata fields are available in my workspace?
  phrasing_ops: 56
  slug: relativity-processing-module-v1-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Processing Module v2 API from Relativity — 19 operation(s) for processing module v2.
  name: Relativity Processing Module v2 API
  phrasing_intents:
  - id: Relativity.Processing.V2.Services.IProcessingDocumentManager.GetDocumentMetadataAsync
    intent: Get one document's metadata
    question: What metadata is stored for a single document in a processing workspace?
  - id: Relativity.Processing.V2.Services.IProcessingDocumentManager.GetDocumentsMetadataAsync
    intent: Get metadata for several documents
    question: How do I fetch metadata for a list of documents at once?
  - id: Relativity.Processing.V2.Services.IProcessingDocumentManager.GetFilePathsAsync
    intent: Get file paths of documents in a workspace
    question: How do I get the file paths of documents processed in a workspace?
  - id: Relativity.Processing.V2.Services.IProcessingDocumentManager.GetDocumentErrorHistoryAsync
    intent: Get a document's processing error history
    question: What errors has a document hit during processing?
  - id: Relativity.Processing.V2.Services.IProcessingDocumentManager.RetryDeleteDocumentAsync
    intent: Retry deleting documents
    question: How do I retry deleting documents that failed to delete?
  - id: Relativity.Processing.V2.Services.IProcessingDocumentManager.RetryDocumentErrorsAsync
    intent: Retry documents that failed processing
    question: How do I retry documents that failed processing?
  - id: Relativity.Processing.V2.Services.IProcessingDocumentManager.PublishDocumentsAsync
    intent: Publish documents to a destination
    question: How do I publish documents to a destination?
  - id: Relativity.Processing.V2.Services.IProcessingDocumentManager.GetPublishJobErrorsAsync
    intent: Get errors from a publish job
    question: What went wrong in a document publish job?
  phrasing_ops: 21
  slug: relativity-processing-module-v2-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The RDO Configuration Module API from Relativity — 2 operation(s) for rdo configuration module.
  name: Relativity RDO Configuration Module API
  phrasing_intents:
  - id: Import.Services.V1.IRDOConfigurationController.CreateAsync
    intent: Create an RDO configuration for an import job
    question: How do I set up an RDO configuration for a Relativity import job?
  - id: Import.Services.V1.IRDOConfigurationController.ReadAsync
    intent: Get an import job's RDO configuration
    question: What RDO configuration is set on an import job?
  phrasing_ops: 2
  slug: relativity-rdo-configuration-module-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Relativity Automated Workflows API from Relativity — 4 operation(s) for relativity automated workflows.
  name: Relativity Automated Workflows API
  phrasing_intents:
  - id: postRelativityAutomatedWorkflowsV2WorkspacesByWorkspaceIDNotifiersTrigger
    intent: Notify a workflow workspace of a trigger
    question: How do I fire a trigger so workflows in a workspace run?
  - id: getRelativityAutomatedWorkflowsV2WorkspacesByWorkspaceIDActions
    intent: List workflow actions in a workspace
    question: What actions can workflows in a workspace use?
  - id: putRelativityAutomatedWorkflowsV2WorkspacesByWorkspaceIDActions
    intent: Create or update a workflow action
    question: How do I add a new action to a workspace?
  - id: getRelativityAutomatedWorkflowsV2WorkspacesByWorkspaceIDTriggers
    intent: List workflow triggers in a workspace
    question: Which triggers can workflows in a workspace start from?
  - id: putRelativityAutomatedWorkflowsV2WorkspacesByWorkspaceIDTriggers
    intent: Create or update a workflow trigger
    question: How do I add a new trigger to a workspace?
  - id: postRelativityAutomatedWorkflowsV2LanguageExpressionsRun
    intent: Run or debug a language expression
    question: Can I test a workflow language expression before using it?
  phrasing_ops: 6
  slug: relativity-relativity-automated-workflows-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Relativity Environment Module v1 API from Relativity — 93 operation(s) for relativity environment module v1.
  name: Relativity Environment Module v1 API
  slug: relativity-relativity-environment-module-v1-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Relativity Infrastructure Module v1 API from Relativity — 70 operation(s) for relativity infrastructure module v1.
  name: Relativity Infrastructure Module v1 API
  phrasing_intents:
  - id: Relativity.Infrastructure.V1.WorkerServer.IWorkerServerManager.ReadAsync
    intent: Get a worker server
    question: What is the designated work and status of a worker server?
  - id: Relativity.Infrastructure.V1.WorkerServer.IWorkerServerManager.UpdateAsync
    intent: Update a worker server
    question: How do I change the designated work or notes on a worker server?
  - id: Relativity.Infrastructure.V1.WorkerServer.IWorkerServerManager.DeleteAsync
    intent: Delete a worker server
    question: Can I remove a worker server?
  - id: Relativity.Infrastructure.V1.WorkerServer.IWorkerServerManager.GetEligibleWorkerDesignatedWorkAsync
    intent: List eligible worker designated work
    question: Which worker designated work values can I assign to a worker server?
  - id: Relativity.Infrastructure.V1.WorkerServer.IWorkerServerManager.StartWorkerAsync
    intent: Start a worker server
    question: How do I start a worker server?
  - id: Relativity.Infrastructure.V1.WorkerServer.IWorkerServerManager.StopWorkerAsync
    intent: Stop a worker server
    question: How do I stop a worker server?
  - id: Relativity.Infrastructure.V1.WorkerServer.IWorkerServerManager.EnableProcessingLicenseAsync
    intent: Enable processing on a worker server
    question: How do I turn on processing for a worker server?
  - id: Relativity.Infrastructure.V1.WorkerServer.IWorkerServerManager.DisableProcessingLicenseAsync
    intent: Disable processing on a worker server
    question: How do I turn off processing for a worker server?
  phrasing_ops: 100
  slug: relativity-relativity-infrastructure-module-v1-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Relativity Mass Operation Module v2 API from Relativity — 26 operation(s) for relativity mass operation module v2.
  name: Relativity Mass Operation Module v2 API
  phrasing_intents:
  - id: Relativity.MassOperations.Service.V2.IMassOperationManagerService.PublishMassCopyJobRequestAsync
    intent: Publish a mass copy job
    question: How do I queue a mass copy of items across workspaces?
  - id: Relativity.MassOperations.Service.V2.IMassOperationManagerService.MassCopyAsync
    intent: Run a mass copy
    question: Can I run a queued mass copy job now?
  - id: Relativity.MassOperations.Service.V2.IMassOperationManagerService.PublishMassMoveJobRequestAsync
    intent: Publish a mass move job
    question: How do I queue a mass move of items between folders?
  - id: Relativity.MassOperations.Service.V2.IMassOperationManagerService.MassMoveAsync
    intent: Run a mass move
    question: Can I run a queued mass move job now?
  - id: Relativity.MassOperations.Service.V2.IMassOperationManagerService.PublishMassEditJobRequestAsync
    intent: Publish a mass edit job
    question: How do I queue a mass edit of item metadata?
  - id: Relativity.MassOperations.Service.V2.IMassOperationManagerService.MassEditAsync
    intent: Run a mass edit
    question: Can I run a queued mass edit job now?
  - id: Relativity.MassOperations.Service.V2.IMassOperationManagerService.PublishMassDeleteJobRequestAsync
    intent: Publish a mass delete job
    question: How do I queue a mass delete of items?
  - id: Relativity.MassOperations.Service.V2.IMassOperationManagerService.MassDeleteAsync
    intent: Run a mass delete
    question: Can I run a queued mass delete job now?
  phrasing_ops: 26
  slug: relativity-relativity-mass-operation-module-v2-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Relativity Notifications Module v1 API from Relativity — 1 operation(s) for relativity notifications module v1.
  name: Relativity Notifications Module v1 API
  phrasing_intents:
  - id: Relativity.Notifications.V1.IEmailNotificationsManager.SendEmailNotificationAsync
    intent: Send an email notification
    question: How do I send an email notification to a recipient in Relativity?
  phrasing_ops: 1
  slug: relativity-relativity-notifications-module-v1-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Relativity Pivot Module v1 API from Relativity — 7 operation(s) for relativity pivot module v1.
  name: Relativity Pivot Module v1 API
  phrasing_intents:
  - id: Relativity.Pivot.V1.IPivotFieldManager.GetFieldsForGroupByAsync
    intent: List fields available for grouping
    question: Which fields can I group a pivot table by in a workspace?
  - id: Relativity.Pivot.V1.IPivotFieldManager.GetFieldsForPivotOnAsync
    intent: List fields available for pivoting
    question: Which fields can I pivot a table on?
  - id: Relativity.Pivot.V1.IPivotProfileManager.ExecutePivotProfileAsync
    intent: Run a pivot profile
    question: How do I run a saved pivot profile?
  - id: Relativity.Pivot.V1.IPivotProfileManager.UpdateProfileAsync
    intent: Update a pivot profile
    question: How do I change the fields or chart type of a pivot profile?
  - id: Relativity.Pivot.V1.IPivotProfileManager.CreateProfileAsync
    intent: Create a pivot profile
    question: How do I save a pivot setup as a reusable profile?
  - id: Relativity.Pivot.V1.IPivotQueryManager.ExecuteAsync
    intent: Run a pivot query
    question: How do I run a pivot query and limit its rows and columns?
  - id: Relativity.Pivot.V1.IPivotQueryManager.ExecuteExportAsync
    intent: Export a pivot query to a dashboard
    question: How do I export a pivot query as a dashboard?
  phrasing_ops: 7
  slug: relativity-relativity-pivot-module-v1-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Relativity Structured Analytics v1 API from Relativity — 10 operation(s) for relativity structured analytics v1.
  name: Relativity Structured Analytics v1 API
  phrasing_intents:
  - id: Relativity.StructuredAnalytics.V1.Jobs.IJobManager.RunAsync
    intent: Start a structured analytics job
    question: How do I kick off a structured analytics job on a set?
  - id: Relativity.StructuredAnalytics.V1.Jobs.IJobManager.GetStatusAsync
    intent: Check a structured analytics job's status
    question: Is my structured analytics job still running or has it finished?
  - id: Relativity.StructuredAnalytics.V1.Jobs.IJobManager.RunAnalysisPreparationAsync
    intent: Prepare a set for structured analytics
    question: What does analysis preparation do before a structured analytics job?
  - id: Relativity.StructuredAnalytics.V1.Jobs.IJobManager.RunCopyToLegacyAsync
    intent: Copy a structured analytics set to legacy
    question: Can I copy a structured analytics set back to the legacy platform?
  - id: Relativity.StructuredAnalytics.V1.Jobs.IJobManager.CancelCopyToLegacyAsync
    intent: Cancel a copy of a set to legacy
    question: Can I stop a copy of a structured analytics set to legacy?
  - id: Relativity.StructuredAnalytics.V1.Jobs.IJobManager.CancelAsync
    intent: Cancel a structured analytics job
    question: How do I cancel a structured analytics job that's still running?
  - id: Relativity.StructuredAnalytics.V1.Jobs.IJobManager.RetryErrorsAsync
    intent: Retry a structured analytics job after errors
    question: Can I retry a structured analytics job that failed?
  - id: Relativity.StructuredAnalytics.V1.Jobs.IJobManager.GetTMQEntryAsync
    intent: Get a structured analytics TMQ entry
    question: Where can I see the TMQ entry for a structured analytics job?
  phrasing_ops: 13
  slug: relativity-relativity-structured-analytics-v1-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Reports API from Relativity — 7 operation(s) for reports.
  name: Relativity Reports API
  phrasing_intents:
  - id: postV4Reports
    intent: Schedule a report (v4)
    question: How do I schedule a detailed folder report to be generated?
  - id: getV4Reports
    intent: List reports (v4)
    question: Which reports are available in the v4 Reports API?
  - id: getV4ReportsById
    intent: Get a report's status (v4)
    question: Is my scheduled report done yet?
  - id: deleteV4ReportsById
    intent: Cancel a report (v4)
    question: How do I cancel a report that is still running?
  - id: getV4ReportsByIdFile
    intent: Download a completed report (v4)
    question: How do I download a report that has finished generating?
  - id: getV1ReportsById
    intent: Get a report's basic details (v1)
    question: What is the name and ID of a report?
  - id: deleteV1ReportsById
    intent: Delete a report (v1)
    question: How do I delete a report I no longer need?
  - id: getV1ReportsByIdDetails
    intent: Get a report's detailed columns (v1)
    question: Which workspaces and fields were included in a report?
  phrasing_ops: 11
  slug: relativity-reports-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The ShortMessageViewerService API from Relativity — 5 operation(s) for shortmessageviewerservice.
  name: Relativity ShortMessageViewerService API
  phrasing_intents:
  - id: postV{version}WorkspacesByWorkspaceIDShortMessagesByDocumentIDAttachmentInfo
    intent: Get attachments on a short message
    question: Which attachments are on a short message document?
  - id: postV{version}WorkspacesByWorkspaceIDShortMessagesParticipantInfo
    intent: Look up short message participants
    question: What entity details match the short message participants I queried?
  - id: getV{version}WorkspacesByWorkspaceIDShortMessagesByDocumentIDMessageJson
    intent: Get a short message conversation as JSON
    question: How do I get a short message conversation document back as an RSMF-style JSON payload?
  - id: postV{version}WorkspacesByWorkspaceIDShortMessagesByDocumentIDSlice
    intent: Slice a short message document
    question: How do I extract a subset of events from a short message conversation?
  - id: getV{version}WorkspacesByWorkspaceIDShortMessagesByDocumentIDValidate
    intent: Validate short message document RSMF
    question: Is a short message document valid RSMF?
  phrasing_ops: 5
  slug: relativity-shortmessageviewerservice-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The TransferControllerV2 API from Relativity — 3 operation(s) for transfercontrollerv2.
  name: Relativity TransferControllerV2 API
  phrasing_intents:
  - id: postV2TransferJobs
    intent: Create a transfer job
    question: How do I start a file transfer job from one path to another?
  - id: getV2TransferJobsByJobId
    intent: Get a transfer job
    question: Has my transfer job finished yet?
  - id: deleteV2TransferJobsByJobId
    intent: Delete a transfer job
    question: Can I cancel a transfer job I started?
  - id: getV2TransferJobsByJobIdQc
    intent: Get a transfer job's quality check
    question: What does the quality check say about my transfer job?
  phrasing_ops: 4
  slug: relativity-transfercontrollerv2-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Versioned Imaging Module v1 API from Relativity — 20 operation(s) for versioned imaging module v1.
  name: Relativity Versioned Imaging Module v1 API
  phrasing_intents:
  - id: Relativity.Imaging.Services.Interfaces.V1.IApplicationFieldCodeManager.ReadAsync
    intent: Get an application field code
    question: What application field code is used for a given imaging profile?
  - id: Relativity.Imaging.Services.Interfaces.V1.IApplicationFieldCodeManager.UpdateAsync
    intent: Update an application field code
    question: Can I change the application field code used for an imaging profile?
  - id: Relativity.Imaging.Services.Interfaces.V1.IApplicationFieldCodeManager.DeleteAsync
    intent: Delete an application field code
    question: Can I remove an application field code from a workspace?
  - id: Relativity.Imaging.Services.Interfaces.V1.IApplicationFieldCodeManager.CreateAsync
    intent: Create an application field code
    question: How do I add a new application field code to a workspace?
  - id: Relativity.Imaging.Services.Interfaces.V1.IDocumentStatusManager.GetStatusAsync
    intent: Check a document's imaging status
    question: Is a particular document ready to be imaged yet?
  - id: Relativity.Imaging.Services.Interfaces.V1.IImagingEnvironmentManager.CleanupInactiveJobsAsync
    intent: Clean up inactive imaging jobs
    question: How do I clear out inactive imaging jobs across the whole imaging environment?
  - id: Relativity.Imaging.Services.Interfaces.V1.IImagingEnvironmentManager.GetMaxMassImagingJobSizeAsync
    intent: Get the maximum mass imaging job size
    question: What is the maximum job size allowed for mass imaging in this environment?
  - id: Relativity.Imaging.Services.Interfaces.V1.IImagingJobManager.RunImagingSetAsync
    intent: Start an imaging set
    question: How do I kick off an imaging set for a batch of documents?
  phrasing_ops: 26
  slug: relativity-versioned-imaging-module-v1-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Versioned Production Module v1 API from Relativity — 41 operation(s) for versioned production module v1.
  name: Relativity Versioned Production Module v1 API
  phrasing_intents:
  - id: Relativity.Productions.Services.V1.IProductionDataSourceManager.CreateSingleAsync
    intent: Add a data source to a production
    question: How do I add a saved search as a data source to a production?
  - id: Relativity.Productions.Services.V1.IProductionDataSourceManager.UpdateSingleAsync
    intent: Update a production data source
    question: How do I change the saved search on an existing production data source?
  - id: Relativity.Productions.Services.V1.IProductionDataSourceManager.ReadSingleAsync
    intent: Get one production data source
    question: What saved search and placeholder does a production data source use?
  - id: Relativity.Productions.Services.V1.IProductionDataSourceManager.DeleteSingleAsync
    intent: Delete a production data source
    question: How do I remove a data source from a production?
  - id: Relativity.Productions.Services.V1.IProductionDataSourceManager.GetProductionDataSourceDefaultFieldValues
    intent: Get defaults for a production data source
    question: What default values does a new production data source start with?
  - id: Relativity.Productions.Services.V1.IProductionManager.CreateSingleAsync
    intent: Create a production
    question: How do I create a new production in a workspace?
  - id: Relativity.Productions.Services.V1.IProductionManager.GetAllAsync
    intent: List productions in a workspace
    question: Which productions exist in my workspace?
  - id: Relativity.Productions.Services.V1.IProductionManager.ReadSingleAsync
    intent: Get a production
    question: What data sources and sort order does a production use?
  phrasing_ops: 49
  slug: relativity-versioned-production-module-v1-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Web Import Export v1 API from Relativity — 2 operation(s) for web import export v1.
  name: Relativity Web Import Export v1 API
  phrasing_intents:
  - id: Relativity.RIE.Contracts.Interfaces.V1.HealthCheck.IHealthCheckController.RunHealthCheckAsync
    intent: Run the web import export health check
    question: Is the web import export service up?
  - id: Relativity.RIE.Contracts.Interfaces.V1.HealthCheck.IHealthCheckController.RunS2HealthCheckAsync
    intent: Run the S2 web import export health check
    question: Is the S2 web import export service available?
  phrasing_ops: 2
  slug: relativity-web-import-export-v1-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Workspace API from Relativity — 2 operation(s) for workspace.
  name: Relativity Workspace API
  phrasing_intents:
  - id: getV1WorkspaceByWorkspaceId
    intent: Get a workspace's core properties
    question: What client, matter and SQL server is a workspace on?
  - id: deleteV1WorkspaceByWorkspaceId
    intent: Move a workspace to the recycle bin
    question: How do I delete a workspace without losing it?
  - id: putV1WorkspaceByWorkspaceId
    intent: Update a workspace
    question: How do I change a workspace's properties?
  - id: getV1WorkspaceByWorkspaceIdByIncludeMetadataByIncludeActions
    intent: Get a workspace with metadata and actions
    question: Can I see the read-only properties and permitted actions on a workspace?
  phrasing_ops: 4
  slug: relativity-workspace-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The WorkspaceJob API from Relativity — 2 operation(s) for workspacejob.
  name: Relativity WorkspaceJob API
  phrasing_intents:
  - id: postV1WorkspaceJob
    intent: Start creating a workspace
    question: How do I create a new workspace from a template?
  - id: getV1WorkspaceJobByJobId
    intent: Check a workspace creation job
    question: Has my workspace creation job finished?
  phrasing_ops: 2
  slug: relativity-workspacejob-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: Tab Manager is an API which exposes methods for interacting with tab objects in Relativity.
  name: Relativity Tab Manager v1 API
  phrasing_intents:
  - id: Relativity.Services.Interfaces.DataVisualization.V1.Tab.ITabManager.CreateAsync
    intent: Create a data visualization tab
    question: How do I add a new tab to a workspace for data visualization?
  - id: Relativity.Services.Interfaces.DataVisualization.V1.Tab.ITabManager.ReadAsync
    intent: Read a data visualization tab
    question: What object type and actions does a tab contain?
  - id: Relativity.Services.Interfaces.DataVisualization.V1.Tab.ITabManager.UpdateAsync
    intent: Update a data visualization tab
    question: How do I rename or reconfigure an existing tab?
  - id: Relativity.Services.Interfaces.DataVisualization.V1.Tab.ITabManager.DeleteAsync
    intent: Delete a data visualization tab
    question: How do I remove a tab from a workspace?
  - id: Relativity.Services.Interfaces.DataVisualization.V1.Tab.ITabManager.GetMetaAsync
    intent: Get tab creation metadata
    question: Which object types can a new tab be created for?
  - id: Relativity.Services.Interfaces.DataVisualization.V1.Tab.ITabManager.GetEligibleParentTabsAsync
    intent: List eligible parent tabs
    question: Which parent tabs can I attach a new tab to?
  - id: Relativity.Services.Interfaces.DataVisualization.V1.Tab.ITabManager.GetEligibleObjectTypesAsync
    intent: List object types a tab can be created for
    question: What object types can a new tab display?
  - id: Relativity.Services.Interfaces.DataVisualization.V1.Tab.ITabManager.GetViewOrderListAsync
    intent: List tabs in view order
    question: In what order do the tabs appear in a workspace?
  phrasing_ops: 9
  slug: relativity-tab-manager-v1-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Job Actions API from Relativity — 2 operation(s) for job actions.
  name: Relativity Job Actions API
  phrasing_intents:
  - id: postV3JobsByJobIDCancel
    intent: Cancel a running ARM job
    question: How do I stop an ARM job that is still running?
  - id: postV3JobsByJobIDRun
    intent: Run an ARM job
    question: How do I start an ARM job?
  phrasing_ops: 2
  slug: relativity-job-actions-api
- baseURL: https://{host}/Relativity.REST/api/relativity-object-model/v1
  baseurl_source: declared
  description: The Restore Jobs API from Relativity — 2 operation(s) for restore jobs.
  name: Relativity Restore Jobs API
  phrasing_intents:
  - id: postV3RestoreJobs
    intent: Start a restore job
    question: How do I start a restore job to bring back archived items?
  - id: getV3RestoreJobsByJobID
    intent: Get a restore job
    question: What is the status of a restore job?
  - id: putV3RestoreJobsByJobID
    intent: Update a restore job
    question: Can I update an existing restore job?
  - id: deleteV3RestoreJobsByJobID
    intent: Delete a restore job
    question: How do I cancel a restore job?
  phrasing_ops: 4
  slug: relativity-restore-jobs-api
artifact_total: 115
collections:
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService API
  slug: open-relativity-annotationservice-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService ArchiveJobs API
  slug: open-relativity-archivejobs-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService ARM Module v1 API
  slug: open-relativity-arm-module-v1-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService ARM Module v3 API
  slug: open-relativity-arm-module-v3-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService BillableSummaryReports API
  slug: open-relativity-billablesummaryreports-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService BillingConfiguration API
  slug: open-relativity-billingconfiguration-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService BillingInsights API
  slug: open-relativity-billinginsights-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Client Side Libraries Module API
  slug: open-relativity-client-side-libraries-module-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService ColdStorage API
  slug: open-relativity-coldstorage-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService CollectAPI API
  slug: open-relativity-collectapi-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Conceptual Analytics v1 API
  slug: open-relativity-conceptual-analytics-v1-api
- collection_type: open
  name: Relativity.Services.DataVisualization
  slug: open-relativity-data-visualization
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Directory API
  slug: open-relativity-directory-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Document Configuration Module API
  slug: open-relativity-document-configuration-module-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService DocumentViewerService API
  slug: open-relativity-documentviewerservice-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService DtSearchIndex Module v1 API
  slug: open-relativity-dtsearchindex-module-v1-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Glacier Jobs API
  slug: open-relativity-glacier-jobs-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Glacier Restore API
  slug: open-relativity-glacier-restore-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Glacier Storage API
  slug: open-relativity-glacier-storage-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Glacier Store API
  slug: open-relativity-glacier-store-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Health Check Module API
  slug: open-relativity-health-check-module-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Identity Module v1 API
  slug: open-relativity-identity-module-v1-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Import Job Module API
  slug: open-relativity-import-job-module-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Import Source Module API
  slug: open-relativity-import-source-module-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService JobActions API
  slug: open-relativity-jobactions-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService JobInformation API
  slug: open-relativity-jobinformation-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Legal Hold Module API
  slug: open-relativity-legal-hold-module-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Metadata API
  slug: open-relativity-metadata-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Metrics Module API
  slug: open-relativity-metrics-module-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Object Manager v1 API
  slug: open-relativity-object-manager-v1-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService ObjectManagerAPI API
  slug: open-relativity-objectmanagerapi-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Permissions Access Control API
  slug: open-relativity-permissions-access-control-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService PersistentHighlightService API
  slug: open-relativity-persistenthighlightservice-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Processing Module v1 API
  slug: open-relativity-processing-module-v1-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Processing Module v2 API
  slug: open-relativity-processing-module-v2-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService RDO Configuration Module API
  slug: open-relativity-rdo-configuration-module-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Relativity Automated Workflows API
  slug: open-relativity-relativity-automated-workflows-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Relativity Environment Module v1 API
  slug: open-relativity-relativity-environment-module-v1-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Relativity Infrastructure Module v1 API
  slug: open-relativity-relativity-infrastructure-module-v1-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Relativity Mass Operation Module v2 API
  slug: open-relativity-relativity-mass-operation-module-v2-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Relativity Notifications Module v1 API
  slug: open-relativity-relativity-notifications-module-v1-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Relativity Pivot Module v1 API
  slug: open-relativity-relativity-pivot-module-v1-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Relativity Structured Analytics v1 API
  slug: open-relativity-relativity-structured-analytics-v1-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Reports API
  slug: open-relativity-reports-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService RestoreJobs API
  slug: open-relativity-restorejobs-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService ShortMessageViewerService API
  slug: open-relativity-shortmessageviewerservice-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService TransferControllerV2 API
  slug: open-relativity-transfercontrollerv2-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Versioned Imaging Module v1 API
  slug: open-relativity-versioned-imaging-module-v1-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Versioned Production Module v1 API
  slug: open-relativity-versioned-production-module-v1-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Web Import Export v1 API
  slug: open-relativity-web-import-export-v1-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService Workspace API
  slug: open-relativity-workspace-api
- collection_type: open
  name: Analytics.Conceptual.Service.Interfaces.Public.V1 AnnotationService WorkspaceJob API
  slug: open-relativity-workspacejob-api
common:
- group: company
  title: ''
  type: Website
  url: https://relativity.com
- group: other
  href: https://artifacts.apis.io/relativity/capabilities/relativity-capability-edges.yml
  title: Relativity Business Capability Map
  type: CapabilityMap
  url: capabilities/relativity-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/relativity/agentic-access/relativity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/relativity-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/relativity/security/relativity-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/relativity-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/relativity/security/relativity-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/relativity-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/relativity/security/relativity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relativity-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/relativity/authentication/relativity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/relativity-authentication.yml
- group: auth
  href: https://artifacts.apis.io/relativity/scopes/relativity-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/relativity-scopes.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/relativity/refs/heads/main/plans/relativity-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/relativity/refs/heads/main/rate-limits/relativity-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/relativity/refs/heads/main/finops/relativity-finops.yml
- group: docs
  title: ''
  type: Documentation
  url: https://platform.relativity.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.relativity.com/RelativityOne/Content/Relativity_Platform/Platform_APIs.htm
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.relativity.com/RelativityOne/Content/Getting_Started/Basic_REST_API_concepts.htm
- group: operate
  title: ''
  type: ChangeLog
  url: https://platform.relativity.com/RelativityOne/Content/What_s_new/What_s_new.htm
- group: operate
  title: ''
  type: PlatformChangeLog
  url: https://platform.relativity.com/RelativityOne/Content/What_s_new/Platform_change_log.htm
- group: build
  title: ''
  type: GitHub
  url: https://github.com/relativitydev
- group: build
  title: ''
  type: GitHubDevTools
  url: https://relativitydev.github.io/
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/relativity/refs/heads/main/openapi/relativity-object-manager-openapi.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/relativity/refs/heads/main/json-ld/relativity-context.jsonld
- group: auth
  title: ''
  type: Authentication
  url: https://platform.relativity.com/RelativityOne/Content/Getting_Started/Basic_REST_API_concepts.htm
- group: operate
  title: ''
  type: KnownIssues
  url: https://help.relativity.com/RelativityOne/Content/What_s_New/Known_issues_list.htm
- group: commercial
  title: ''
  type: Pricing
  url: https://www.relativity.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.relativity.com/blog/
- group: other
  href: https://artifacts.apis.io/relativity/compliance/relativity-compliance.yml
  title: ''
  type: Attestations
  url: compliance/relativity-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/relativitydev/relativity-builder-skills
created: '2026-06-13'
description: Relativity is an eDiscovery and legal review platform offering RelativityOne, a cloud-based SaaS solution for managing the full legal data lifecycle. Its REST API enables programmatic access to workspaces, document import and export, processing pipelines, search and analytics, production management, legal hold, automated workflows, user and permission management, and AI-powered review features. Relativity exposes 80+ integration APIs organized by business domain, supporting OAuth2, basic, and cookie-based authentication.
finops:
- has_sources: true
  method: derived
  name: Relativity Finops
  primary_unit: pass
  service_category: ''
  slug: relativity-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/relativity.png
jsonld:
- class_count: 9
  name: Relativity Context
  property_count: 22
  slug: relativity-context
layout: provider
modified: '2026-09-16'
name: Relativity
nav: Providers
network: true
overview: 'Relativity publishes 32 API contracts, indexed on the [APIs.io](https://apis.io/) network as 52 APIs, including AnnotationService API, ArchiveJobs API, ARM Module v1 API, and 49 more. Tagged areas include eDiscovery, Legal, Document Review, Legal Tech, and Data Processing.


  The Relativity catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Relativity''s developer surface includes authentication, documentation, getting-started guide, changelog, GitHub presence, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Relativity Plans Pricing
  plan_count: 11
  slug: relativity-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Relativity Rate Limits
  slug: relativity-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Relativity API Rules
  rule_count: 62
  severity_counts:
    error: 34
    hint: 0
    info: 12
    warn: 16
  slug: relativity-rules
scopes:
- name: Relativity Scopes
  scope_count: 1
  slug: relativity-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.68
      facet: regulatory
      mean: 15.1
      score: 39.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.84
  coverage:
    artifact_dirs: 26
    catalog_earned: 72.5
    catalog_earned_first_party: 12.0
    catalog_gap: 42.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 13.6
    contract_quality: 57.8
    developer_ergonomics: 50.5
    discoverability: 71.4
    operational_transparency: 33.3
  previous_composite: 50.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 7.8
      derived: 0
      marker_coverage: 28.3
      total: 53
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/relativity/relativity-2026-06-20T192818.png
security:
- kind: authentication
  name: Relativity Authentication
  slug: relativity-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Relativity Domain Security
  slug: relativity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Relativity Vulnerability Disclosure
  slug: relativity-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Relativity Trust Center
  slug: relativity-trust-center
  summary_line: FedRAMP, GDPR
slug: relativity
tags:
- eDiscovery
- Legal
- Document Review
- Legal Tech
- Data Processing
- AI Review
- Litigation
- Compliance
website: https://relativity.com
---
