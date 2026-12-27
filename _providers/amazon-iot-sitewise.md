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
  - rate-limits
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 76
  human_in_the_loop: 0
  name: Amazon IoT SiteWise Agentic Access
  operation_count: 149
  slug: amazon-iot-sitewise-agentic-access
  summary_line: 149 operations · 76 acting
api_count: 30
apis:
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Access Policies API from Amazon IoT SiteWise — 2 operation(s) for access policies.
  name: Amazon IoT SiteWise Access Policies API
  phrasing_intents:
  - id: CreateAccessPolicy
    intent: Grant an identity access to a portal or project
    question: How do I give a user access to my IoT SiteWise portal?
  - id: ListAccessPolicies
    intent: List access policies for an identity or resource
    question: Which users or groups have access to my IoT SiteWise portal?
  - id: DeleteAccessPolicy
    intent: Revoke an identity's access to a resource
    question: How do I revoke a user's access to my IoT SiteWise portal?
  - id: DescribeAccessPolicy
    intent: Get one access policy
    question: What identity and resource does a given access policy cover?
  - id: UpdateAccessPolicy
    intent: Change an existing access policy
    question: How do I change a user's permission on a project I already granted them?
  phrasing_ops: 5
  slug: amazon-iot-sitewise-access-policies-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Asset Models API from Amazon IoT SiteWise — 3 operation(s) for asset models.
  name: Amazon IoT SiteWise Asset Models API
  phrasing_intents:
  - id: CreateAssetModel
    intent: Create an asset model
    question: How do I define a new asset model from property and hierarchy definitions?
  - id: ListAssetModels
    intent: List asset models
    question: Which asset models have been defined in my IoT SiteWise project?
  - id: DeleteAssetModel
    intent: Delete an asset model
    question: How do I delete an asset model I no longer need?
  - id: DescribeAssetModel
    intent: Describe an asset model
    question: What properties and hierarchies does a given asset model have?
  - id: UpdateAssetModel
    intent: Update an asset model
    question: How do I change the properties of an asset model after creating it?
  - id: ListInterfaceRelationships
    intent: List asset models using an interface
    question: Which asset models apply a given interface asset model?
  - id: ListAssetModelProperties
    intent: List properties of an asset model
    question: What properties are defined on an asset model?
  phrasing_ops: 7
  slug: amazon-iot-sitewise-asset-models-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Assets API from Amazon IoT SiteWise — 8 operation(s) for assets.
  name: Amazon IoT SiteWise Assets API
  phrasing_intents:
  - id: BatchAssociateProjectAssets
    intent: Add several assets to a Monitor project
    question: How do I add a batch of assets to an IoT SiteWise Monitor project?
  - id: BatchDisassociateProjectAssets
    intent: Remove several assets from a Monitor project
    question: How do I remove a group of assets from a Monitor project?
  - id: CreateAsset
    intent: Create an asset from an asset model
    question: How do I create an asset from an existing asset model?
  - id: ListAssets
    intent: List assets
    question: Which assets exist in my SiteWise project?
  - id: DeleteAsset
    intent: Delete an asset
    question: How do I delete an asset I no longer need?
  - id: DescribeAsset
    intent: Get information about an asset
    question: What is the name and description of a given asset?
  - id: UpdateAsset
    intent: Rename an asset
    question: How do I rename an existing asset?
  - id: ListProjectAssets
    intent: List assets in a Monitor project
    question: Which assets are in a particular IoT SiteWise Monitor project?
  phrasing_ops: 15
  slug: amazon-iot-sitewise-assets-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Configuration API from Amazon IoT SiteWise — 2 operation(s) for configuration.
  name: Amazon IoT SiteWise Configuration API
  phrasing_intents:
  - id: DescribeDefaultEncryptionConfiguration
    intent: Get the account's default encryption
    question: Which encryption type is my IoT SiteWise account using by default?
  - id: PutDefaultEncryptionConfiguration
    intent: Set the account's default encryption
    question: How do I change the default encryption type for my IoT SiteWise account?
  - id: DescribeStorageConfiguration
    intent: Get the account's storage configuration
    question: What storage tier is my IoT SiteWise account using?
  - id: PutStorageConfiguration
    intent: Set the account's storage configuration
    question: How do I change the storage tier for my IoT SiteWise account?
  phrasing_ops: 4
  slug: amazon-iot-sitewise-configuration-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Dashboards API from Amazon IoT SiteWise — 2 operation(s) for dashboards.
  name: Amazon IoT SiteWise Dashboards API
  phrasing_intents:
  - id: CreateDashboard
    intent: Create a dashboard in a project
    question: How do I create a new dashboard in a SiteWise Monitor project?
  - id: ListDashboards
    intent: List dashboards in a project
    question: Which dashboards exist in my IoT SiteWise Monitor project?
  - id: DeleteDashboard
    intent: Delete a dashboard
    question: How do I delete a dashboard from a project?
  - id: DescribeDashboard
    intent: Get a dashboard's definition
    question: What does a particular dashboard contain?
  - id: UpdateDashboard
    intent: Update a dashboard's definition
    question: How do I change the definition of an existing dashboard?
  phrasing_ops: 5
  slug: amazon-iot-sitewise-dashboards-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Gateways API from Amazon IoT SiteWise — 4 operation(s) for gateways.
  name: Amazon IoT SiteWise Gateways API
  phrasing_intents:
  - id: CreateGateway
    intent: Create a gateway
    question: How do I connect a new edge device to IoT SiteWise?
  - id: ListGateways
    intent: List IoT SiteWise gateways
    question: Which gateways are connected to my IoT SiteWise project?
  - id: DeleteGateway
    intent: Delete a gateway
    question: How do I remove a gateway from IoT SiteWise?
  - id: DescribeGateway
    intent: Describe a gateway
    question: What is the status of a specific gateway?
  - id: UpdateGateway
    intent: Rename a gateway
    question: Can I rename an existing gateway?
  - id: DescribeGatewayCapabilityConfiguration
    intent: Get a gateway capability config
    question: What data sources does a gateway's capability configuration define?
  - id: UpdateGatewayCapabilityConfiguration
    intent: Update a gateway capability config
    question: How do I configure OPC UA data sources on a gateway?
  phrasing_ops: 7
  slug: amazon-iot-sitewise-gateways-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Jobs API from Amazon IoT SiteWise — 2 operation(s) for jobs.
  name: Amazon IoT SiteWise Jobs API
  phrasing_intents:
  - id: CreateBulkImportJob
    intent: Import data from S3 into SiteWise
    question: How do I load data from an S3 bucket into SiteWise?
  - id: ListBulkImportJobs
    intent: List bulk import jobs
    question: Which bulk import jobs have I run to load data from S3?
  - id: DescribeBulkImportJob
    intent: Describe a bulk import job
    question: What status is a bulk import job in?
  phrasing_ops: 3
  slug: amazon-iot-sitewise-jobs-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Logging API from Amazon IoT SiteWise — 1 operation(s) for logging.
  name: Amazon IoT SiteWise Logging API
  phrasing_intents:
  - id: DescribeLoggingOptions
    intent: Get IoT SiteWise logging options
    question: What log destinations and levels are configured for my SiteWise workspace?
  - id: PutLoggingOptions
    intent: Set IoT SiteWise logging options
    question: How do I change where SiteWise logs are sent?
  phrasing_ops: 2
  slug: amazon-iot-sitewise-logging-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Portals API from Amazon IoT SiteWise — 2 operation(s) for portals.
  name: Amazon IoT SiteWise Portals API
  phrasing_intents:
  - id: CreatePortal
    intent: Create an IoT SiteWise Monitor portal
    question: How do I create a new IoT SiteWise Monitor portal?
  - id: ListPortals
    intent: List IoT SiteWise Monitor portals
    question: Which IoT SiteWise Monitor portals exist in my account?
  - id: DeletePortal
    intent: Delete an IoT SiteWise Monitor portal
    question: How do I delete an IoT SiteWise Monitor portal?
  - id: DescribePortal
    intent: Get an IoT SiteWise Monitor portal
    question: What are the details of one IoT SiteWise Monitor portal?
  - id: UpdatePortal
    intent: Update an IoT SiteWise Monitor portal
    question: Can I rename an existing IoT SiteWise Monitor portal?
  phrasing_ops: 5
  slug: amazon-iot-sitewise-portals-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Projects API from Amazon IoT SiteWise — 5 operation(s) for projects.
  name: Amazon IoT SiteWise Projects API
  phrasing_intents:
  - id: CreateProject
    intent: Create a SiteWise Monitor project
    question: How do I create a new project in IoT SiteWise Monitor?
  - id: ListProjects
    intent: List projects in a SiteWise portal
    question: Which IoT SiteWise Monitor projects exist in my portal?
  - id: DeleteProject
    intent: Delete a SiteWise Monitor project
    question: How do I delete a SiteWise Monitor project?
  - id: DescribeProject
    intent: Get details of a SiteWise Monitor project
    question: What are the details of a specific SiteWise Monitor project?
  - id: UpdateProject
    intent: Rename or redescribe a SiteWise Monitor project
    question: How do I rename an existing SiteWise Monitor project?
  - id: BatchAssociateProjectAssets
    intent: Add several assets to a SiteWise Monitor project
    question: How do I add a batch of assets to a SiteWise Monitor project?
  - id: BatchDisassociateProjectAssets
    intent: Remove several assets from a SiteWise Monitor project
    question: How do I remove a batch of assets from a SiteWise Monitor project?
  - id: ListProjectAssets
    intent: List assets in a SiteWise Monitor project
    question: Which assets are in a particular SiteWise Monitor project?
  phrasing_ops: 8
  slug: amazon-iot-sitewise-projects-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Properties API from Amazon IoT SiteWise — 8 operation(s) for properties.
  name: Amazon IoT SiteWise Properties API
  phrasing_intents:
  - id: BatchGetAssetPropertyAggregates
    intent: Get aggregated values for asset properties
    question: What was the average temperature of a sensor over the last hour?
  - id: BatchGetAssetPropertyValue
    intent: Get current values for several asset properties
    question: How do I read the latest value of many asset properties in one request?
  - id: BatchGetAssetPropertyValueHistory
    intent: Get historical values for several asset properties
    question: Can I pull historical values for multiple asset properties in a single request?
  - id: BatchPutAssetPropertyValue
    intent: Send asset property values to IoT SiteWise
    question: How do I send timestamp-quality-value data points for asset properties?
  - id: DescribeAssetProperty
    intent: Get information about an asset property
    question: What alias and notification state does an asset property have?
  - id: UpdateAssetProperty
    intent: Update an asset property's alias or notification state
    question: How do I change an asset property's alias or turn its notifications on or off?
  - id: GetAssetPropertyAggregates
    intent: Get aggregated values for one asset property
    question: How do I get the average or maximum value of a single asset property over a time range?
  - id: GetAssetPropertyValue
    intent: Get the current value of an asset property
    question: What is the latest value of a single asset property?
  phrasing_ops: 12
  slug: amazon-iot-sitewise-properties-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon IoT SiteWise — 2 operation(s) for tags.
  name: Amazon IoT SiteWise Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on an IoT SiteWise resource
    question: What tags are attached to an IoT SiteWise asset model or project?
  - id: TagResource
    intent: Tag an IoT SiteWise resource
    question: How do I add a tag to an IoT SiteWise asset model?
  - id: UntagResource
    intent: Remove tags from an IoT SiteWise resource
    question: How do I remove a tag from an IoT SiteWise asset model?
  phrasing_ops: 3
  slug: amazon-iot-sitewise-tags-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Time Series API from Amazon IoT SiteWise — 5 operation(s) for time series.
  name: Amazon IoT SiteWise Time Series API
  phrasing_intents:
  - id: AssociateTimeSeriesToAssetProperty
    intent: Associate a time series with an asset property
    question: How do I connect a data stream to an asset property?
  - id: DeleteTimeSeries
    intent: Delete a time series
    question: How do I delete a data stream I no longer need?
  - id: DescribeTimeSeries
    intent: Describe a time series
    question: What are the details of a time series?
  - id: DisassociateTimeSeriesFromAssetProperty
    intent: Remove a time series from an asset property
    question: How do I detach a data stream from an asset property?
  - id: ListTimeSeries
    intent: List time series in a workspace
    question: Which data streams exist in my SiteWise workspace?
  phrasing_ops: 5
  slug: amazon-iot-sitewise-time-series-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Iot Sitewise Actions API from Amazon IoT SiteWise — 2 operation(s) for iot sitewise actions.
  name: Amazon IoT SiteWise Iot Sitewise Actions API
  phrasing_intents:
  - id: DescribeAction
    intent: Get an action definition
    question: What does a particular action definition do?
  - id: ExecuteAction
    intent: Execute an action on a resource
    question: How do I trigger an action on a resource?
  - id: ListActions
    intent: List actions on a resource
    question: Which actions are defined on a given resource?
  phrasing_ops: 3
  slug: amazon-iot-sitewise-actions-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Iot Sitewise Applications API from Amazon IoT SiteWise — 2 operation(s) for iot sitewise applications.
  name: Amazon IoT SiteWise Iot Sitewise Applications API
  phrasing_intents:
  - id: CreateApplication
    intent: Create an application in a workspace
    question: How do I create a new application in a SiteWise workspace?
  - id: ListApplications
    intent: List applications in a workspace
    question: Which applications exist in my IoT SiteWise workspace?
  - id: DeleteApplication
    intent: Delete an application
    question: How do I delete an application from a workspace?
  - id: DescribeApplication
    intent: Get an application's details
    question: What are the details of a specific application in my workspace?
  phrasing_ops: 4
  slug: amazon-iot-sitewise-applications-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Iot Sitewise Asset Model Interface Relationship API from Amazon IoT SiteWise — 1 operation(s) for iot sitewise asset model interface relationship.
  name: Amazon IoT SiteWise Iot Sitewise Asset Model Interface Relationship API
  phrasing_intents:
  - id: DeleteAssetModelInterfaceRelationship
    intent: Remove an interface relationship from an asset model
    question: How do I stop an asset model from inheriting an interface?
  - id: DescribeAssetModelInterfaceRelationship
    intent: Get an interface relationship between asset models
    question: How do I see which interface an asset model inherits from?
  - id: PutAssetModelInterfaceRelationship
    intent: Apply an interface to an asset model
    question: How do I attach an interface model to an asset model?
  phrasing_ops: 3
  slug: amazon-iot-sitewise-asset-model-interface-relationship-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Iot Sitewise Cancel API from Amazon IoT SiteWise — 3 operation(s) for iot sitewise cancel.
  name: Amazon IoT SiteWise Iot Sitewise Cancel API
  phrasing_intents:
  - id: CancelEnrichmentJob
    intent: Cancel an enrichment job
    question: How do I stop a running or pending enrichment job?
  - id: CancelPipelineExecution
    intent: Cancel a pipeline execution
    question: How do I cancel a pipeline execution that is still running?
  - id: CancelQuery
    intent: Cancel a running query
    question: How do I cancel a query that is still running?
  phrasing_ops: 3
  slug: amazon-iot-sitewise-cancel-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Iot Sitewise Composite Models API from Amazon IoT SiteWise — 3 operation(s) for iot sitewise composite models.
  name: Amazon IoT SiteWise Iot Sitewise Composite Models API
  phrasing_intents:
  - id: CreateAssetModelCompositeModel
    intent: Create a composite model in an asset model
    question: How do I define a reusable component inside an asset model?
  - id: ListAssetModelCompositeModels
    intent: List composite models in an asset model
    question: Which composite models are defined in my asset model?
  - id: DeleteAssetModelCompositeModel
    intent: Delete a composite model from an asset model
    question: How do I remove a component from an asset model?
  - id: DescribeAssetModelCompositeModel
    intent: Get a composite model in an asset model
    question: What properties does a composite model in my asset model have?
  - id: UpdateAssetModelCompositeModel
    intent: Update a composite model in an asset model
    question: How do I change the properties of a composite model?
  - id: DescribeAssetCompositeModel
    intent: Get a composite model on an asset
    question: What attributes does a composite model on my asset define?
  phrasing_ops: 6
  slug: amazon-iot-sitewise-composite-models-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Iot Sitewise Computation Models API from Amazon IoT SiteWise — 3 operation(s) for iot sitewise computation models.
  name: Amazon IoT SiteWise Iot Sitewise Computation Models API
  phrasing_intents:
  - id: CreateComputationModel
    intent: Create a computation model
    question: How do I create a computation model from a configuration and data binding?
  - id: ListComputationModels
    intent: List computation models
    question: Which computation models exist in my SiteWise project?
  - id: DeleteComputationModel
    intent: Delete a computation model
    question: How do I delete a computation model I no longer use?
  - id: DescribeComputationModel
    intent: Describe a computation model
    question: What configuration and data binding does a computation model have?
  - id: UpdateComputationModel
    intent: Update a computation model
    question: How do I change the configuration of an existing computation model?
  - id: ListComputationModelDataBindingUsages
    intent: Find where data bindings are used
    question: Which computation models use a particular data binding?
  phrasing_ops: 6
  slug: amazon-iot-sitewise-computation-models-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Iot Sitewise Data Segments API from Amazon IoT SiteWise — 4 operation(s) for iot sitewise data segments.
  name: Amazon IoT SiteWise Iot Sitewise Data Segments API
  phrasing_intents:
  - id: BatchAssociateDataSegmentsToDataset
    intent: Add data segments to a curated dataset
    question: How do I add time-bounded data segments to a curated dataset?
  - id: BatchDeleteDatasetDataSegments
    intent: Delete data segments from a session dataset
    question: How do I delete time series data segments from a session dataset?
  - id: BatchDisassociateDataSegmentsFromDataset
    intent: Remove data segments from a curated dataset
    question: How do I remove data segments from a curated dataset without deleting the data?
  - id: ListDatasetDataSegments
    intent: List data segments in a dataset
    question: Which data segments are in a curated dataset?
  phrasing_ops: 4
  slug: amazon-iot-sitewise-data-segments-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Iot Sitewise Dataset Export Jobs API from Amazon IoT SiteWise — 2 operation(s) for iot sitewise dataset export jobs.
  name: Amazon IoT SiteWise Iot Sitewise Dataset Export Jobs API
  phrasing_intents:
  - id: CreateDatasetExportJob
    intent: Export dataset and time-series data to S3
    question: How do I export all my time-series data to S3 for backup?
  - id: ListDatasetExportJobs
    intent: List dataset export jobs
    question: Which dataset export jobs have run in my SiteWise workspace?
  - id: DescribeDatasetExportJob
    intent: Describe a dataset export job
    question: Has my dataset export job finished, and where are the files?
  phrasing_ops: 3
  slug: amazon-iot-sitewise-dataset-export-jobs-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Iot Sitewise Datasets API from Amazon IoT SiteWise — 2 operation(s) for iot sitewise datasets.
  name: Amazon IoT SiteWise Iot Sitewise Datasets API
  phrasing_intents:
  - id: CreateDataset
    intent: Create a dataset
    question: How do I create a curated dataset from session data?
  - id: ListDatasets
    intent: List datasets in a workspace
    question: Which datasets exist in my SiteWise workspace?
  - id: DeleteDataset
    intent: Delete a dataset
    question: Does deleting a session dataset also delete its time series data?
  - id: DescribeDataset
    intent: Describe a dataset
    question: What is the source and status of a dataset?
  - id: UpdateDataset
    intent: Update a dataset
    question: Can I change a dataset's source or configuration?
  phrasing_ops: 5
  slug: amazon-iot-sitewise-datasets-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Iot Sitewise Enrichment Jobs API from Amazon IoT SiteWise — 2 operation(s) for iot sitewise enrichment jobs.
  name: Amazon IoT SiteWise Iot Sitewise Enrichment Jobs API
  phrasing_intents:
  - id: CreateEnrichmentJob
    intent: Start an enrichment job
    question: How do I detect events in my time-series sensor data?
  - id: ListEnrichmentJobs
    intent: List enrichment jobs in a workspace
    question: Which event detection jobs are running in my SiteWise workspace?
  - id: DescribeEnrichmentJob
    intent: Get an enrichment job's status
    question: Has my enrichment job finished, and what did it detect?
  phrasing_ops: 3
  slug: amazon-iot-sitewise-enrichment-jobs-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Iot Sitewise Executions API from Amazon IoT SiteWise — 4 operation(s) for iot sitewise executions.
  name: Amazon IoT SiteWise Iot Sitewise Executions API
  phrasing_intents:
  - id: DescribeExecution
    intent: Get an execution's status
    question: Has my execution finished, and what was its status?
  - id: DescribePipelineExecution
    intent: Get a pipeline execution's per-node status
    question: How do I see the status of each compute node in a pipeline execution?
  - id: ListExecutions
    intent: List executions on a resource
    question: Which executions ran on a particular target resource?
  - id: ListPipelineExecutions
    intent: List pipeline executions in a workspace
    question: Which pipeline executions ran in my workspace?
  - id: StartPipelineExecution
    intent: Start a pipeline execution
    question: How do I kick off a pipeline run in my workspace?
  phrasing_ops: 5
  slug: amazon-iot-sitewise-executions-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Iot Sitewise Operations API from Amazon IoT SiteWise — 12 operation(s) for iot sitewise operations.
  name: Amazon IoT SiteWise Iot Sitewise Operations API
  phrasing_intents:
  - id: ListAssetRelationships
    intent: List an asset's parent and child relationships
    question: How do I find the root asset of a given asset?
  - id: DescribeComputationModelExecutionSummary
    intent: Get the execution summary of a computation model
    question: How do I see the execution summary of a computation model?
  - id: GetCaptureData
    intent: Get video capture data for a time range
    question: How do I retrieve video capture data for a specific time range?
  - id: GetQueryResults
    intent: Get the results of a completed query
    question: How do I fetch the results of a query I already ran?
  - id: GetSearchResults
    intent: Get the ranked results of a search
    question: How do I get the ranked results of a search after it succeeds?
  - id: InvokeAssistant
    intent: Ask SiteWise Assistant a question
    question: How do I ask SiteWise Assistant a question about my assets?
  - id: ListCompositionRelationships
    intent: List composition relationships of an asset model
    question: How do I see how the components of an asset model are composed?
  - id: ListComputationModelResolveToResources
    intent: List resources resolved by a computation model
    question: Which resources does a computation model resolve to?
  phrasing_ops: 9
  slug: amazon-iot-sitewise-operations-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Iot Sitewise Pipelines API from Amazon IoT SiteWise — 2 operation(s) for iot sitewise pipelines.
  name: Amazon IoT SiteWise Iot Sitewise Pipelines API
  phrasing_intents:
  - id: CreatePipeline
    intent: Create a pipeline
    question: How do I define a data processing pipeline in a SiteWise workspace?
  - id: ListPipelines
    intent: List pipelines in a workspace
    question: Which pipelines are defined in my SiteWise workspace?
  - id: DeletePipeline
    intent: Delete a pipeline
    question: How do I remove a pipeline from a workspace?
  - id: DescribePipeline
    intent: Describe a pipeline
    question: What are the details of one pipeline in my workspace?
  - id: UpdatePipeline
    intent: Update a pipeline
    question: Can I change the description or environment variables of an existing pipeline?
  phrasing_ops: 5
  slug: amazon-iot-sitewise-pipelines-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Iot Sitewise Queries API from Amazon IoT SiteWise — 3 operation(s) for iot sitewise queries.
  name: Amazon IoT SiteWise Iot Sitewise Queries API
  phrasing_intents:
  - id: DescribeQuery
    intent: Get a query's status
    question: Has my query finished running yet?
  - id: ExecuteQuery
    intent: Run a SQL query against a workspace
    question: How do I run a SQL query against my SiteWise workspace?
  - id: ListQueries
    intent: List queries in a workspace
    question: Which queries have I run in this workspace?
  - id: StartQuery
    intent: Start an asynchronous query
    question: How do I start a long-running SQL query against my telemetry?
  phrasing_ops: 4
  slug: amazon-iot-sitewise-queries-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Iot Sitewise Searches API from Amazon IoT SiteWise — 3 operation(s) for iot sitewise searches.
  name: Amazon IoT SiteWise Iot Sitewise Searches API
  phrasing_intents:
  - id: DescribeSearch
    intent: Check the status of a search
    question: Has my search finished and what did it return?
  - id: ListSearches
    intent: List searches in a workspace
    question: Which searches have I run in a workspace?
  - id: StartSearch
    intent: Start a search over workspace data
    question: How do I search my IoT SiteWise workspace for a phrase?
  phrasing_ops: 3
  slug: amazon-iot-sitewise-searches-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Iot Sitewise Tasks API from Amazon IoT SiteWise — 2 operation(s) for iot sitewise tasks.
  name: Amazon IoT SiteWise Iot Sitewise Tasks API
  phrasing_intents:
  - id: CreateTask
    intent: Create a container task
    question: How do I define a reusable container workload that pipeline nodes can reference?
  - id: ListTasks
    intent: List container tasks in a workspace
    question: Which reusable compute tasks are defined in my SiteWise workspace?
  - id: DeleteTask
    intent: Delete a container task
    question: How do I remove a task from a workspace?
  - id: DescribeTask
    intent: Get details of a container task
    question: What configuration does a specific task use?
  - id: UpdateTask
    intent: Update a container task
    question: Can I change the configuration of a task that pipelines already reference?
  phrasing_ops: 5
  slug: amazon-iot-sitewise-tasks-api
- baseURL: https://iotsitewise.amazonaws.com
  baseurl_source: declared
  description: The Iot Sitewise Workspaces API from Amazon IoT SiteWise — 2 operation(s) for iot sitewise workspaces.
  name: Amazon IoT SiteWise Iot Sitewise Workspaces API
  phrasing_intents:
  - id: CreateWorkspace
    intent: Create an IoT SiteWise workspace
    question: How do I create a new workspace to isolate my data?
  - id: ListWorkspaces
    intent: List IoT SiteWise workspaces
    question: Which IoT SiteWise workspaces do I have?
  - id: DeleteWorkspace
    intent: Delete an IoT SiteWise workspace
    question: How do I delete a workspace I no longer use?
  - id: DescribeWorkspace
    intent: Describe an IoT SiteWise workspace
    question: What state is my workspace in?
  - id: UpdateWorkspace
    intent: Update an IoT SiteWise workspace
    question: Can I change the description of an existing workspace?
  phrasing_ops: 5
  slug: amazon-iot-sitewise-workspaces-api
artifact_total: 839
collections:
- collection_type: postman
  name: AWS IoT SiteWise Access Policies API
  slug: postman-amazon-iot-sitewise-access-policies-api
- collection_type: postman
  name: AWS IoT SiteWise Access Policies Asset Models API
  slug: postman-amazon-iot-sitewise-asset-models-api
- collection_type: postman
  name: AWS IoT SiteWise Access Policies Assets API
  slug: postman-amazon-iot-sitewise-assets-api
- collection_type: postman
  name: AWS IoT SiteWise Access Policies Configuration API
  slug: postman-amazon-iot-sitewise-configuration-api
- collection_type: postman
  name: AWS IoT SiteWise Access Policies Dashboards API
  slug: postman-amazon-iot-sitewise-dashboards-api
- collection_type: postman
  name: AWS IoT SiteWise Access Policies Dashboards#projectId API
  slug: postman-amazon-iot-sitewise-dashboards-projectid-api
- collection_type: postman
  name: AWS IoT SiteWise Access Policies Gateways API
  slug: postman-amazon-iot-sitewise-gateways-api
- collection_type: postman
  name: AWS IoT SiteWise Access Policies Jobs API
  slug: postman-amazon-iot-sitewise-jobs-api
- collection_type: postman
  name: AWS IoT SiteWise Access Policies Logging API
  slug: postman-amazon-iot-sitewise-logging-api
- collection_type: postman
  name: AWS IoT SiteWise Access Policies Portals API
  slug: postman-amazon-iot-sitewise-portals-api
- collection_type: postman
  name: AWS IoT SiteWise Access Policies Projects API
  slug: postman-amazon-iot-sitewise-projects-api
- collection_type: postman
  name: AWS IoT SiteWise Access Policies Projects#portalId API
  slug: postman-amazon-iot-sitewise-projects-portalid-api
- collection_type: postman
  name: AWS IoT SiteWise Access Policies Properties API
  slug: postman-amazon-iot-sitewise-properties-api
- collection_type: postman
  name: AWS IoT SiteWise Access Policies Tags#resourceArn API
  slug: postman-amazon-iot-sitewise-tags-resourcearn-api
- collection_type: postman
  name: AWS IoT SiteWise Access Policies Tags#resourceArn&tagKeys API
  slug: postman-amazon-iot-sitewise-tags-resourcearn-tagkeys-api
- collection_type: postman
  name: AWS IoT SiteWise Access Policies Timeseries API
  slug: postman-amazon-iot-sitewise-timeseries-api
- collection_type: open
  name: AWS IoT SiteWise Access Policies API
  slug: open-amazon-iot-sitewise-access-policies-api
- collection_type: open
  name: AWS IoT SiteWise Access Policies Asset Models API
  slug: open-amazon-iot-sitewise-asset-models-api
- collection_type: open
  name: AWS IoT SiteWise Access Policies Assets API
  slug: open-amazon-iot-sitewise-assets-api
- collection_type: open
  name: AWS IoT SiteWise Access Policies Configuration API
  slug: open-amazon-iot-sitewise-configuration-api
- collection_type: open
  name: AWS IoT SiteWise Access Policies Dashboards API
  slug: open-amazon-iot-sitewise-dashboards-api
- collection_type: open
  name: AWS IoT SiteWise Access Policies Dashboards#projectId API
  slug: open-amazon-iot-sitewise-dashboards-projectid-api
- collection_type: open
  name: AWS IoT SiteWise Access Policies Gateways API
  slug: open-amazon-iot-sitewise-gateways-api
- collection_type: open
  name: AWS IoT SiteWise Access Policies Jobs API
  slug: open-amazon-iot-sitewise-jobs-api
- collection_type: open
  name: AWS IoT SiteWise Access Policies Logging API
  slug: open-amazon-iot-sitewise-logging-api
- collection_type: open
  name: AWS IoT SiteWise Access Policies Portals API
  slug: open-amazon-iot-sitewise-portals-api
- collection_type: open
  name: AWS IoT SiteWise Access Policies Projects API
  slug: open-amazon-iot-sitewise-projects-api
- collection_type: open
  name: AWS IoT SiteWise Access Policies Projects#portalId API
  slug: open-amazon-iot-sitewise-projects-portalid-api
- collection_type: open
  name: AWS IoT SiteWise Access Policies Properties API
  slug: open-amazon-iot-sitewise-properties-api
- collection_type: open
  name: AWS IoT SiteWise Access Policies Tags#resourceArn API
  slug: open-amazon-iot-sitewise-tags-resourcearn-api
- collection_type: open
  name: AWS IoT SiteWise Access Policies Tags#resourceArn&tagKeys API
  slug: open-amazon-iot-sitewise-tags-resourcearn-tagkeys-api
- collection_type: open
  name: AWS IoT SiteWise Access Policies Timeseries API
  slug: open-amazon-iot-sitewise-timeseries-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-iot-sitewise/rules/amazon-iot-sitewise-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-iot-sitewise-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-sitewise/rules/amazon-iot-sitewise-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-iot-sitewise-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-sitewise/rules/amazon-iot-sitewise-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-iot-sitewise-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-sitewise/vocabulary/amazon-iot-sitewise-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-iot-sitewise-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-sitewise/data-model/amazon-iot-sitewise-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-iot-sitewise-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-iot-sitewise/cli/amazon-iot-sitewise-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-iot-sitewise-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-iot-sitewise/changelog/amazon-iot-sitewise-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-iot-sitewise-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-sitewise/conventions/amazon-iot-sitewise-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-iot-sitewise-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-sitewise/conventions/amazon-iot-sitewise-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-iot-sitewise-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/iot-sitewise/latest/appguide/iotsitewise-monitor-availability-change.html
- group: design
  href: https://artifacts.apis.io/amazon-iot-sitewise/lifecycle/amazon-iot-sitewise-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-iot-sitewise-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-sitewise/errors/amazon-iot-sitewise-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-iot-sitewise-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-sitewise/conformance/amazon-iot-sitewise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-iot-sitewise-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-iot-sitewise/llms/amazon-iot-sitewise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-iot-sitewise-llms.txt
- group: build
  href: https://artifacts.apis.io/amazon-iot-sitewise/mcp/amazon-iot-sitewise-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-iot-sitewise-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-iot-sitewise/mcp/amazon-iot-sitewise-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-iot-sitewise-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iot-sitewise/well-known/amazon-iot-sitewise-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-iot-sitewise-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-iot-sitewise/well-known/amazon-iot-sitewise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-iot-sitewise-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-iot-sitewise/hosts/amazon-iot-sitewise-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-iot-sitewise-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-iot-sitewise/vendors/amazon-iot-sitewise-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-iot-sitewise-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-iot-sitewise/packages/amazon-iot-sitewise-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-iot-sitewise-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-iot-sitewise/packages/amazon-iot-sitewise-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-iot-sitewise-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: commercial
  href: https://artifacts.apis.io/amazon-iot-sitewise/plans/amazon-iot-sitewise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-iot-sitewise-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-iot-sitewise/rate-limits/amazon-iot-sitewise-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-iot-sitewise-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-iot-sitewise/finops/amazon-iot-sitewise-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-iot-sitewise-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-iot-sitewise/capabilities/amazon-iot-sitewise-capability-edges.yml
  title: Amazon IoT SiteWise Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-iot-sitewise-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-iot-sitewise/overview
- group: agent
  href: https://artifacts.apis.io/amazon-iot-sitewise/agentic-access/amazon-iot-sitewise-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-iot-sitewise-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iot-sitewise/security/amazon-iot-sitewise-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-iot-sitewise-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iot-sitewise/security/amazon-iot-sitewise-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-iot-sitewise-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iot-sitewise/security/amazon-iot-sitewise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-iot-sitewise-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iot-sitewise/authentication/amazon-iot-sitewise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-iot-sitewise-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/iot-sitewise/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/iot-sitewise/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/iot-sitewise/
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
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/iot/tag/aws-iot-sitewise/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/iotsitewise/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-iot-sitewise/rules/amazon-iot-sitewise-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-iot-sitewise-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iot-sitewise/vocabulary/amazon-iot-sitewise-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-iot-sitewise-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-iot-sitewise/json-ld/amazon-iot-sitewise-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-iot-sitewise-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/amazon-iot-sitewise/terms/amazon-iot-sitewise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-iot-sitewise-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-iot-sitewise/privacy/amazon-iot-sitewise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-iot-sitewise-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-iot-sitewise/compliance/amazon-iot-sitewise-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-iot-sitewise-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-iot-sitewise/eligibility/amazon-iot-sitewise-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-iot-sitewise-eligibility.yml
created: '2026-03-16'
description: AWS IoT SiteWise is a managed service that makes it easy to collect, store, organize, and monitor industrial data at scale. It provides tools to create asset models representing your industrial operations and analyze equipment performance across your facilities.
examples:
- key_count: 0
  name: Iot Sitewise Access Policy Summaries Example
  slug: iot-sitewise-access-policy-summaries-example
- key_count: 6
  name: Iot Sitewise Access Policy Summary Example
  slug: iot-sitewise-access-policy-summary-example
- key_count: 0
  name: Iot Sitewise Aggregate Types Example
  slug: iot-sitewise-aggregate-types-example
- key_count: 3
  name: Iot Sitewise Aggregated Value Example
  slug: iot-sitewise-aggregated-value-example
- key_count: 0
  name: Iot Sitewise Aggregated Values Example
  slug: iot-sitewise-aggregated-values-example
- key_count: 6
  name: Iot Sitewise Aggregates Example
  slug: iot-sitewise-aggregates-example
- key_count: 2
  name: Iot Sitewise Alarms Example
  slug: iot-sitewise-alarms-example
- key_count: 5
  name: Iot Sitewise Asset Composite Model Example
  slug: iot-sitewise-asset-composite-model-example
- key_count: 0
  name: Iot Sitewise Asset Composite Models Example
  slug: iot-sitewise-asset-composite-models-example
- key_count: 3
  name: Iot Sitewise Asset Error Details Example
  slug: iot-sitewise-asset-error-details-example
- key_count: 0
  name: Iot Sitewise Asset Hierarchies Example
  slug: iot-sitewise-asset-hierarchies-example
- key_count: 2
  name: Iot Sitewise Asset Hierarchy Example
  slug: iot-sitewise-asset-hierarchy-example
- key_count: 2
  name: Iot Sitewise Asset Hierarchy Info Example
  slug: iot-sitewise-asset-hierarchy-info-example
- key_count: 0
  name: Iot Sitewise Asset I Ds Example
  slug: iot-sitewise-asset-i-ds-example
- key_count: 4
  name: Iot Sitewise Asset Model Composite Model Definition Example
  slug: iot-sitewise-asset-model-composite-model-definition-example
- key_count: 0
  name: Iot Sitewise Asset Model Composite Model Definitions Example
  slug: iot-sitewise-asset-model-composite-model-definitions-example
- key_count: 5
  name: Iot Sitewise Asset Model Composite Model Example
  slug: iot-sitewise-asset-model-composite-model-example
- key_count: 0
  name: Iot Sitewise Asset Model Composite Models Example
  slug: iot-sitewise-asset-model-composite-models-example
- key_count: 0
  name: Iot Sitewise Asset Model Hierarchies Example
  slug: iot-sitewise-asset-model-hierarchies-example
- key_count: 2
  name: Iot Sitewise Asset Model Hierarchy Definition Example
  slug: iot-sitewise-asset-model-hierarchy-definition-example
- key_count: 0
  name: Iot Sitewise Asset Model Hierarchy Definitions Example
  slug: iot-sitewise-asset-model-hierarchy-definitions-example
- key_count: 3
  name: Iot Sitewise Asset Model Hierarchy Example
  slug: iot-sitewise-asset-model-hierarchy-example
- key_count: 0
  name: Iot Sitewise Asset Model Properties Example
  slug: iot-sitewise-asset-model-properties-example
- key_count: 5
  name: Iot Sitewise Asset Model Property Definition Example
  slug: iot-sitewise-asset-model-property-definition-example
- key_count: 0
  name: Iot Sitewise Asset Model Property Definitions Example
  slug: iot-sitewise-asset-model-property-definitions-example
- key_count: 6
  name: Iot Sitewise Asset Model Property Example
  slug: iot-sitewise-asset-model-property-example
- key_count: 0
  name: Iot Sitewise Asset Model Property Summaries Example
  slug: iot-sitewise-asset-model-property-summaries-example
- key_count: 7
  name: Iot Sitewise Asset Model Property Summary Example
  slug: iot-sitewise-asset-model-property-summary-example
- key_count: 2
  name: Iot Sitewise Asset Model Status Example
  slug: iot-sitewise-asset-model-status-example
- key_count: 0
  name: Iot Sitewise Asset Model Summaries Example
  slug: iot-sitewise-asset-model-summaries-example
- key_count: 7
  name: Iot Sitewise Asset Model Summary Example
  slug: iot-sitewise-asset-model-summary-example
- key_count: 0
  name: Iot Sitewise Asset Properties Example
  slug: iot-sitewise-asset-properties-example
- key_count: 7
  name: Iot Sitewise Asset Property Example
  slug: iot-sitewise-asset-property-example
- key_count: 0
  name: Iot Sitewise Asset Property Summaries Example
  slug: iot-sitewise-asset-property-summaries-example
- key_count: 5
  name: Iot Sitewise Asset Property Summary Example
  slug: iot-sitewise-asset-property-summary-example
- key_count: 3
  name: Iot Sitewise Asset Property Value Example
  slug: iot-sitewise-asset-property-value-example
- key_count: 0
  name: Iot Sitewise Asset Property Value History Example
  slug: iot-sitewise-asset-property-value-history-example
- key_count: 0
  name: Iot Sitewise Asset Property Values Example
  slug: iot-sitewise-asset-property-values-example
- key_count: 0
  name: Iot Sitewise Asset Relationship Summaries Example
  slug: iot-sitewise-asset-relationship-summaries-example
- key_count: 2
  name: Iot Sitewise Asset Relationship Summary Example
  slug: iot-sitewise-asset-relationship-summary-example
- key_count: 2
  name: Iot Sitewise Asset Status Example
  slug: iot-sitewise-asset-status-example
- key_count: 0
  name: Iot Sitewise Asset Summaries Example
  slug: iot-sitewise-asset-summaries-example
- key_count: 9
  name: Iot Sitewise Asset Summary Example
  slug: iot-sitewise-asset-summary-example
- key_count: 3
  name: Iot Sitewise Associate Assets Request Example
  slug: iot-sitewise-associate-assets-request-example
- key_count: 1
  name: Iot Sitewise Associate Time Series To Asset Property Request Example
  slug: iot-sitewise-associate-time-series-to-asset-property-request-example
- key_count: 0
  name: Iot Sitewise Associated Assets Summaries Example
  slug: iot-sitewise-associated-assets-summaries-example
- key_count: 9
  name: Iot Sitewise Associated Assets Summary Example
  slug: iot-sitewise-associated-assets-summary-example
- key_count: 1
  name: Iot Sitewise Attribute Example
  slug: iot-sitewise-attribute-example
- key_count: 0
  name: Iot Sitewise Batch Associate Project Assets Errors Example
  slug: iot-sitewise-batch-associate-project-assets-errors-example
- key_count: 2
  name: Iot Sitewise Batch Associate Project Assets Request Example
  slug: iot-sitewise-batch-associate-project-assets-request-example
- key_count: 1
  name: Iot Sitewise Batch Associate Project Assets Response Example
  slug: iot-sitewise-batch-associate-project-assets-response-example
- key_count: 0
  name: Iot Sitewise Batch Disassociate Project Assets Errors Example
  slug: iot-sitewise-batch-disassociate-project-assets-errors-example
- key_count: 2
  name: Iot Sitewise Batch Disassociate Project Assets Request Example
  slug: iot-sitewise-batch-disassociate-project-assets-request-example
- key_count: 1
  name: Iot Sitewise Batch Disassociate Project Assets Response Example
  slug: iot-sitewise-batch-disassociate-project-assets-response-example
- key_count: 0
  name: Iot Sitewise Batch Get Asset Property Aggregates Entries Example
  slug: iot-sitewise-batch-get-asset-property-aggregates-entries-example
- key_count: 10
  name: Iot Sitewise Batch Get Asset Property Aggregates Entry Example
  slug: iot-sitewise-batch-get-asset-property-aggregates-entry-example
- key_count: 0
  name: Iot Sitewise Batch Get Asset Property Aggregates Error Entries Example
  slug: iot-sitewise-batch-get-asset-property-aggregates-error-entries-example
- key_count: 3
  name: Iot Sitewise Batch Get Asset Property Aggregates Error Entry Example
  slug: iot-sitewise-batch-get-asset-property-aggregates-error-entry-example
- key_count: 2
  name: Iot Sitewise Batch Get Asset Property Aggregates Error Info Example
  slug: iot-sitewise-batch-get-asset-property-aggregates-error-info-example
- key_count: 3
  name: Iot Sitewise Batch Get Asset Property Aggregates Request Example
  slug: iot-sitewise-batch-get-asset-property-aggregates-request-example
- key_count: 4
  name: Iot Sitewise Batch Get Asset Property Aggregates Response Example
  slug: iot-sitewise-batch-get-asset-property-aggregates-response-example
- key_count: 0
  name: Iot Sitewise Batch Get Asset Property Aggregates Skipped Entries Example
  slug: iot-sitewise-batch-get-asset-property-aggregates-skipped-entries-example
- key_count: 3
  name: Iot Sitewise Batch Get Asset Property Aggregates Skipped Entry Example
  slug: iot-sitewise-batch-get-asset-property-aggregates-skipped-entry-example
- key_count: 0
  name: Iot Sitewise Batch Get Asset Property Aggregates Success Entries Example
  slug: iot-sitewise-batch-get-asset-property-aggregates-success-entries-example
- key_count: 2
  name: Iot Sitewise Batch Get Asset Property Aggregates Success Entry Example
  slug: iot-sitewise-batch-get-asset-property-aggregates-success-entry-example
- key_count: 0
  name: Iot Sitewise Batch Get Asset Property Value Entries Example
  slug: iot-sitewise-batch-get-asset-property-value-entries-example
- key_count: 4
  name: Iot Sitewise Batch Get Asset Property Value Entry Example
  slug: iot-sitewise-batch-get-asset-property-value-entry-example
- key_count: 0
  name: Iot Sitewise Batch Get Asset Property Value Error Entries Example
  slug: iot-sitewise-batch-get-asset-property-value-error-entries-example
- key_count: 3
  name: Iot Sitewise Batch Get Asset Property Value Error Entry Example
  slug: iot-sitewise-batch-get-asset-property-value-error-entry-example
- key_count: 2
  name: Iot Sitewise Batch Get Asset Property Value Error Info Example
  slug: iot-sitewise-batch-get-asset-property-value-error-info-example
- key_count: 0
  name: Iot Sitewise Batch Get Asset Property Value History Entries Example
  slug: iot-sitewise-batch-get-asset-property-value-history-entries-example
- key_count: 8
  name: Iot Sitewise Batch Get Asset Property Value History Entry Example
  slug: iot-sitewise-batch-get-asset-property-value-history-entry-example
- key_count: 0
  name: Iot Sitewise Batch Get Asset Property Value History Error Entries Example
  slug: iot-sitewise-batch-get-asset-property-value-history-error-entries-example
- key_count: 3
  name: Iot Sitewise Batch Get Asset Property Value History Error Entry Example
  slug: iot-sitewise-batch-get-asset-property-value-history-error-entry-example
- key_count: 2
  name: Iot Sitewise Batch Get Asset Property Value History Error Info Example
  slug: iot-sitewise-batch-get-asset-property-value-history-error-info-example
- key_count: 3
  name: Iot Sitewise Batch Get Asset Property Value History Request Example
  slug: iot-sitewise-batch-get-asset-property-value-history-request-example
- key_count: 4
  name: Iot Sitewise Batch Get Asset Property Value History Response Example
  slug: iot-sitewise-batch-get-asset-property-value-history-response-example
- key_count: 0
  name: Iot Sitewise Batch Get Asset Property Value History Skipped Entries Example
  slug: iot-sitewise-batch-get-asset-property-value-history-skipped-entries-example
- key_count: 3
  name: Iot Sitewise Batch Get Asset Property Value History Skipped Entry Example
  slug: iot-sitewise-batch-get-asset-property-value-history-skipped-entry-example
- key_count: 0
  name: Iot Sitewise Batch Get Asset Property Value History Success Entries Example
  slug: iot-sitewise-batch-get-asset-property-value-history-success-entries-example
- key_count: 2
  name: Iot Sitewise Batch Get Asset Property Value History Success Entry Example
  slug: iot-sitewise-batch-get-asset-property-value-history-success-entry-example
- key_count: 2
  name: Iot Sitewise Batch Get Asset Property Value Request Example
  slug: iot-sitewise-batch-get-asset-property-value-request-example
- key_count: 4
  name: Iot Sitewise Batch Get Asset Property Value Response Example
  slug: iot-sitewise-batch-get-asset-property-value-response-example
- key_count: 0
  name: Iot Sitewise Batch Get Asset Property Value Skipped Entries Example
  slug: iot-sitewise-batch-get-asset-property-value-skipped-entries-example
- key_count: 3
  name: Iot Sitewise Batch Get Asset Property Value Skipped Entry Example
  slug: iot-sitewise-batch-get-asset-property-value-skipped-entry-example
- key_count: 0
  name: Iot Sitewise Batch Get Asset Property Value Success Entries Example
  slug: iot-sitewise-batch-get-asset-property-value-success-entries-example
- key_count: 2
  name: Iot Sitewise Batch Get Asset Property Value Success Entry Example
  slug: iot-sitewise-batch-get-asset-property-value-success-entry-example
- key_count: 0
  name: Iot Sitewise Batch Put Asset Property Error Entries Example
  slug: iot-sitewise-batch-put-asset-property-error-entries-example
- key_count: 2
  name: Iot Sitewise Batch Put Asset Property Error Entry Example
  slug: iot-sitewise-batch-put-asset-property-error-entry-example
- key_count: 3
  name: Iot Sitewise Batch Put Asset Property Error Example
  slug: iot-sitewise-batch-put-asset-property-error-example
- key_count: 0
  name: Iot Sitewise Batch Put Asset Property Errors Example
  slug: iot-sitewise-batch-put-asset-property-errors-example
- key_count: 1
  name: Iot Sitewise Batch Put Asset Property Value Request Example
  slug: iot-sitewise-batch-put-asset-property-value-request-example
- key_count: 1
  name: Iot Sitewise Batch Put Asset Property Value Response Example
  slug: iot-sitewise-batch-put-asset-property-value-response-example
- key_count: 0
  name: Iot Sitewise Column Names Example
  slug: iot-sitewise-column-names-example
- key_count: 4
  name: Iot Sitewise Composite Model Property Example
  slug: iot-sitewise-composite-model-property-example
- key_count: 2
  name: Iot Sitewise Create Access Policy Response Example
  slug: iot-sitewise-create-access-policy-response-example
- key_count: 3
  name: Iot Sitewise Create Asset Model Response Example
  slug: iot-sitewise-create-asset-model-response-example
- key_count: 3
  name: Iot Sitewise Create Asset Response Example
  slug: iot-sitewise-create-asset-response-example
- key_count: 3
  name: Iot Sitewise Create Bulk Import Job Response Example
  slug: iot-sitewise-create-bulk-import-job-response-example
- key_count: 2
  name: Iot Sitewise Create Dashboard Response Example
  slug: iot-sitewise-create-dashboard-response-example
- key_count: 2
  name: Iot Sitewise Create Gateway Response Example
  slug: iot-sitewise-create-gateway-response-example
- key_count: 5
  name: Iot Sitewise Create Portal Response Example
  slug: iot-sitewise-create-portal-response-example
- key_count: 2
  name: Iot Sitewise Create Project Response Example
  slug: iot-sitewise-create-project-response-example
- key_count: 2
  name: Iot Sitewise Customer Managed S3 Storage Example
  slug: iot-sitewise-customer-managed-s3-storage-example
- key_count: 0
  name: Iot Sitewise Delete Access Policy Response Example
  slug: iot-sitewise-delete-access-policy-response-example
- key_count: 1
  name: Iot Sitewise Delete Asset Model Response Example
  slug: iot-sitewise-delete-asset-model-response-example
- key_count: 1
  name: Iot Sitewise Delete Asset Response Example
  slug: iot-sitewise-delete-asset-response-example
- key_count: 0
  name: Iot Sitewise Delete Dashboard Response Example
  slug: iot-sitewise-delete-dashboard-response-example
- key_count: 1
  name: Iot Sitewise Delete Portal Response Example
  slug: iot-sitewise-delete-portal-response-example
- key_count: 0
  name: Iot Sitewise Delete Project Response Example
  slug: iot-sitewise-delete-project-response-example
- key_count: 7
  name: Iot Sitewise Describe Access Policy Response Example
  slug: iot-sitewise-describe-access-policy-response-example
- key_count: 10
  name: Iot Sitewise Describe Asset Model Response Example
  slug: iot-sitewise-describe-asset-model-response-example
- key_count: 5
  name: Iot Sitewise Describe Asset Property Response Example
  slug: iot-sitewise-describe-asset-property-response-example
- key_count: 11
  name: Iot Sitewise Describe Asset Response Example
  slug: iot-sitewise-describe-asset-response-example
- key_count: 9
  name: Iot Sitewise Describe Bulk Import Job Response Example
  slug: iot-sitewise-describe-bulk-import-job-response-example
- key_count: 8
  name: Iot Sitewise Describe Dashboard Response Example
  slug: iot-sitewise-describe-dashboard-response-example
- key_count: 3
  name: Iot Sitewise Describe Default Encryption Configuration Response Example
  slug: iot-sitewise-describe-default-encryption-configuration-response-example
- key_count: 4
  name: Iot Sitewise Describe Gateway Capability Configuration Response Example
  slug: iot-sitewise-describe-gateway-capability-configuration-response-example
- key_count: 7
  name: Iot Sitewise Describe Gateway Response Example
  slug: iot-sitewise-describe-gateway-response-example
- key_count: 1
  name: Iot Sitewise Describe Logging Options Response Example
  slug: iot-sitewise-describe-logging-options-response-example
- key_count: 15
  name: Iot Sitewise Describe Portal Response Example
  slug: iot-sitewise-describe-portal-response-example
- key_count: 7
  name: Iot Sitewise Describe Project Response Example
  slug: iot-sitewise-describe-project-response-example
- key_count: 6
  name: Iot Sitewise Describe Storage Configuration Response Example
  slug: iot-sitewise-describe-storage-configuration-response-example
- key_count: 9
  name: Iot Sitewise Describe Time Series Response Example
  slug: iot-sitewise-describe-time-series-response-example
- key_count: 3
  name: Iot Sitewise Error Details Example
  slug: iot-sitewise-error-details-example
- key_count: 3
  name: Iot Sitewise File Example
  slug: iot-sitewise-file-example
- key_count: 1
  name: Iot Sitewise File Format Example
  slug: iot-sitewise-file-format-example
- key_count: 2
  name: Iot Sitewise Get Asset Property Aggregates Response Example
  slug: iot-sitewise-get-asset-property-aggregates-response-example
- key_count: 2
  name: Iot Sitewise Get Asset Property Value History Response Example
  slug: iot-sitewise-get-asset-property-value-history-response-example
- key_count: 1
  name: Iot Sitewise Get Asset Property Value Response Example
  slug: iot-sitewise-get-asset-property-value-response-example
- key_count: 2
  name: Iot Sitewise Get Interpolated Asset Property Values Response Example
  slug: iot-sitewise-get-interpolated-asset-property-values-response-example
- key_count: 1
  name: Iot Sitewise Greengrass Example
  slug: iot-sitewise-greengrass-example
- key_count: 1
  name: Iot Sitewise Greengrass V2 Example
  slug: iot-sitewise-greengrass-v2-example
- key_count: 1
  name: Iot Sitewise Group Identity Example
  slug: iot-sitewise-group-identity-example
- key_count: 1
  name: Iot Sitewise I A M Role Identity Example
  slug: iot-sitewise-i-a-m-role-identity-example
- key_count: 1
  name: Iot Sitewise I A M User Identity Example
  slug: iot-sitewise-i-a-m-user-identity-example
- key_count: 0
  name: Iot Sitewise I Ds Example
  slug: iot-sitewise-i-ds-example
- key_count: 4
  name: Iot Sitewise Identity Example
  slug: iot-sitewise-identity-example
- key_count: 2
  name: Iot Sitewise Image File Example
  slug: iot-sitewise-image-file-example
- key_count: 2
  name: Iot Sitewise List Access Policies Response Example
  slug: iot-sitewise-list-access-policies-response-example
- key_count: 2
  name: Iot Sitewise List Asset Model Properties Response Example
  slug: iot-sitewise-list-asset-model-properties-response-example
- key_count: 2
  name: Iot Sitewise List Asset Models Response Example
  slug: iot-sitewise-list-asset-models-response-example
- key_count: 2
  name: Iot Sitewise List Asset Properties Response Example
  slug: iot-sitewise-list-asset-properties-response-example
- key_count: 2
  name: Iot Sitewise List Asset Relationships Response Example
  slug: iot-sitewise-list-asset-relationships-response-example
- key_count: 2
  name: Iot Sitewise List Assets Response Example
  slug: iot-sitewise-list-assets-response-example
- key_count: 2
  name: Iot Sitewise List Associated Assets Response Example
  slug: iot-sitewise-list-associated-assets-response-example
- key_count: 2
  name: Iot Sitewise List Bulk Import Jobs Response Example
  slug: iot-sitewise-list-bulk-import-jobs-response-example
- key_count: 2
  name: Iot Sitewise List Dashboards Response Example
  slug: iot-sitewise-list-dashboards-response-example
- key_count: 2
  name: Iot Sitewise List Gateways Response Example
  slug: iot-sitewise-list-gateways-response-example
- key_count: 2
  name: Iot Sitewise List Portals Response Example
  slug: iot-sitewise-list-portals-response-example
- key_count: 2
  name: Iot Sitewise List Project Assets Response Example
  slug: iot-sitewise-list-project-assets-response-example
- key_count: 2
  name: Iot Sitewise List Projects Response Example
  slug: iot-sitewise-list-projects-response-example
- key_count: 1
  name: Iot Sitewise List Tags For Resource Response Example
  slug: iot-sitewise-list-tags-for-resource-response-example
- key_count: 2
  name: Iot Sitewise List Time Series Response Example
  slug: iot-sitewise-list-time-series-response-example
- key_count: 1
  name: Iot Sitewise Portal Resource Example
  slug: iot-sitewise-portal-resource-example
- key_count: 1
  name: Iot Sitewise Project Resource Example
  slug: iot-sitewise-project-resource-example
- key_count: 7
  name: Iot Sitewise Property Example
  slug: iot-sitewise-property-example
- key_count: 2
  name: Iot Sitewise Property Notification Example
  slug: iot-sitewise-property-notification-example
- key_count: 4
  name: Iot Sitewise Property Type Example
  slug: iot-sitewise-property-type-example
- key_count: 0
  name: Iot Sitewise Put Asset Property Value Entries Example
  slug: iot-sitewise-put-asset-property-value-entries-example
- key_count: 5
  name: Iot Sitewise Put Asset Property Value Entry Example
  slug: iot-sitewise-put-asset-property-value-entry-example
- key_count: 3
  name: Iot Sitewise Put Default Encryption Configuration Response Example
  slug: iot-sitewise-put-default-encryption-configuration-response-example
- key_count: 0
  name: Iot Sitewise Put Logging Options Response Example
  slug: iot-sitewise-put-logging-options-response-example
- key_count: 5
  name: Iot Sitewise Put Storage Configuration Response Example
  slug: iot-sitewise-put-storage-configuration-response-example
- key_count: 0
  name: Iot Sitewise Qualities Example
  slug: iot-sitewise-qualities-example
- key_count: 2
  name: Iot Sitewise Resource Example
  slug: iot-sitewise-resource-example
- key_count: 0
  name: Iot Sitewise Tag Resource Response Example
  slug: iot-sitewise-tag-resource-response-example
- key_count: 2
  name: Iot Sitewise Time In Nanos Example
  slug: iot-sitewise-time-in-nanos-example
- key_count: 0
  name: Iot Sitewise Timestamps Example
  slug: iot-sitewise-timestamps-example
- key_count: 0
  name: Iot Sitewise Untag Resource Response Example
  slug: iot-sitewise-untag-resource-response-example
- key_count: 0
  name: Iot Sitewise Update Access Policy Response Example
  slug: iot-sitewise-update-access-policy-response-example
- key_count: 1
  name: Iot Sitewise Update Asset Model Response Example
  slug: iot-sitewise-update-asset-model-response-example
- key_count: 1
  name: Iot Sitewise Update Asset Response Example
  slug: iot-sitewise-update-asset-response-example
- key_count: 0
  name: Iot Sitewise Update Dashboard Response Example
  slug: iot-sitewise-update-dashboard-response-example
- key_count: 2
  name: Iot Sitewise Update Gateway Capability Configuration Response Example
  slug: iot-sitewise-update-gateway-capability-configuration-response-example
- key_count: 1
  name: Iot Sitewise Update Portal Response Example
  slug: iot-sitewise-update-portal-response-example
- key_count: 0
  name: Iot Sitewise Update Project Response Example
  slug: iot-sitewise-update-project-response-example
- key_count: 1
  name: Iot Sitewise User Identity Example
  slug: iot-sitewise-user-identity-example
- key_count: 4
  name: Iot Sitewise Variant Example
  slug: iot-sitewise-variant-example
features:
- description: Create hierarchical asset models that represent your industrial equipment and processes.
  name: Asset Modeling
- description: Ingest and store industrial sensor data with automatic data quality classification.
  name: Time-Series Data Storage
- description: Build no-code dashboards for industrial operations visualization.
  name: SiteWise Monitor
- description: Process data locally at industrial sites using SiteWise Edge.
  name: Edge Processing
- description: Define metrics and transforms on asset data using built-in formula engine.
  name: Computed Properties
finops:
- has_sources: true
  method: derived
  name: Amazon IoT SiteWise Finops
  primary_unit: gb-month
  service_category: ''
  slug: amazon-iot-sitewise-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-iot-sitewise.png
integrations:
- description: Collects industrial data from OPC-UA, Modbus, and Ethernet/IP sources at the edge.
  name: AWS IoT Greengrass
- description: Streams asset property data for real-time analytics.
  name: Amazon Kinesis
- description: Visualizes SiteWise industrial data in business dashboards.
  name: Amazon QuickSight
json_schemas:
- name: AssociateTimeSeriesToAssetPropertyRequest
  property_count: 4
  slug: amazon-iot-sitewise-associate-time-series-to-asset-property-request
- name: BatchAssociateDataSegmentsToDatasetRequest
  property_count: 4
  slug: amazon-iot-sitewise-batch-associate-data-segments-to-dataset-request
- name: BatchAssociateDataSegmentsToDatasetResponse
  property_count: 3
  slug: amazon-iot-sitewise-batch-associate-data-segments-to-dataset-response
- name: BatchDeleteDatasetDataSegmentsRequest
  property_count: 4
  slug: amazon-iot-sitewise-batch-delete-dataset-data-segments-request
- name: BatchDisassociateDataSegmentsFromDatasetRequest
  property_count: 4
  slug: amazon-iot-sitewise-batch-disassociate-data-segments-from-dataset-request
- name: BatchDisassociateDataSegmentsFromDatasetResponse
  property_count: 3
  slug: amazon-iot-sitewise-batch-disassociate-data-segments-from-dataset-response
- name: BatchDisassociateProjectAssetsRequest
  property_count: 3
  slug: amazon-iot-sitewise-batch-disassociate-project-assets-request
- name: CancelEnrichmentJobRequest
  property_count: 2
  slug: amazon-iot-sitewise-cancel-enrichment-job-request
- name: CancelEnrichmentJobResponse
  property_count: 2
  slug: amazon-iot-sitewise-cancel-enrichment-job-response
- name: CancelPipelineExecutionRequest
  property_count: 4
  slug: amazon-iot-sitewise-cancel-pipeline-execution-request
- name: CancelPipelineExecutionResponse
  property_count: 1
  slug: amazon-iot-sitewise-cancel-pipeline-execution-response
- name: CancelQueryRequest
  property_count: 2
  slug: amazon-iot-sitewise-cancel-query-request
- name: CancelQueryResponse
  property_count: 2
  slug: amazon-iot-sitewise-cancel-query-response
- name: CreateAccessPolicyRequest
  property_count: 5
  slug: amazon-iot-sitewise-create-access-policy-request
- name: CreateApplicationRequest
  property_count: 6
  slug: amazon-iot-sitewise-create-application-request
- name: CreateApplicationResponse
  property_count: 5
  slug: amazon-iot-sitewise-create-application-response
- name: CreateAssetModelCompositeModelRequest
  property_count: 13
  slug: amazon-iot-sitewise-create-asset-model-composite-model-request
- name: CreateAssetModelRequest
  property_count: 10
  slug: amazon-iot-sitewise-create-asset-model-request
- name: CreateAssetRequest
  property_count: 7
  slug: amazon-iot-sitewise-create-asset-request
- name: CreateBulkImportJobRequest
  property_count: 9
  slug: amazon-iot-sitewise-create-bulk-import-job-request
- name: CreateBulkImportJobResponse
  property_count: 3
  slug: amazon-iot-sitewise-create-bulk-import-job-response
- name: CreateComputationModelRequest
  property_count: 6
  slug: amazon-iot-sitewise-create-computation-model-request
- name: CreateComputationModelResponse
  property_count: 3
  slug: amazon-iot-sitewise-create-computation-model-response
- name: CreateDashboardRequest
  property_count: 6
  slug: amazon-iot-sitewise-create-dashboard-request
- name: CreateDatasetExportJobRequest
  property_count: 6
  slug: amazon-iot-sitewise-create-dataset-export-job-request
- name: CreateDatasetExportJobResponse
  property_count: 2
  slug: amazon-iot-sitewise-create-dataset-export-job-response
- name: CreateDatasetRequest
  property_count: 10
  slug: amazon-iot-sitewise-create-dataset-request
- name: CreateEnrichmentJobRequest
  property_count: 3
  slug: amazon-iot-sitewise-create-enrichment-job-request
- name: CreateEnrichmentJobResponse
  property_count: 3
  slug: amazon-iot-sitewise-create-enrichment-job-response
- name: CreateGatewayRequest
  property_count: 4
  slug: amazon-iot-sitewise-create-gateway-request
- name: CreatePipelineRequest
  property_count: 7
  slug: amazon-iot-sitewise-create-pipeline-request
- name: CreatePipelineResponse
  property_count: 4
  slug: amazon-iot-sitewise-create-pipeline-response
- name: CreatePortalRequest
  property_count: 12
  slug: amazon-iot-sitewise-create-portal-request
- name: CreatePortalResponse
  property_count: 5
  slug: amazon-iot-sitewise-create-portal-response
- name: CreateProjectRequest
  property_count: 5
  slug: amazon-iot-sitewise-create-project-request
- name: CreateTaskRequest
  property_count: 6
  slug: amazon-iot-sitewise-create-task-request
- name: CreateTaskResponse
  property_count: 4
  slug: amazon-iot-sitewise-create-task-response
- name: CreateWorkspaceRequest
  property_count: 5
  slug: amazon-iot-sitewise-create-workspace-request
- name: CreateWorkspaceResponse
  property_count: 3
  slug: amazon-iot-sitewise-create-workspace-response
- name: DeleteAccessPolicyRequest
  property_count: 2
  slug: amazon-iot-sitewise-delete-access-policy-request
- name: DeleteApplicationRequest
  property_count: 2
  slug: amazon-iot-sitewise-delete-application-request
- name: DeleteAssetModelCompositeModelRequest
  property_count: 6
  slug: amazon-iot-sitewise-delete-asset-model-composite-model-request
- name: DeleteAssetModelInterfaceRelationshipRequest
  property_count: 3
  slug: amazon-iot-sitewise-delete-asset-model-interface-relationship-request
- name: DeleteAssetModelInterfaceRelationshipResponse
  property_count: 4
  slug: amazon-iot-sitewise-delete-asset-model-interface-relationship-response
- name: DeleteAssetModelRequest
  property_count: 5
  slug: amazon-iot-sitewise-delete-asset-model-request
- name: DeleteAssetRequest
  property_count: 2
  slug: amazon-iot-sitewise-delete-asset-request
- name: DeleteDashboardRequest
  property_count: 2
  slug: amazon-iot-sitewise-delete-dashboard-request
- name: DeleteDatasetRequest
  property_count: 3
  slug: amazon-iot-sitewise-delete-dataset-request
- name: DeletePortalRequest
  property_count: 2
  slug: amazon-iot-sitewise-delete-portal-request
- name: DeleteProjectRequest
  property_count: 2
  slug: amazon-iot-sitewise-delete-project-request
- name: DeleteTimeSeriesRequest
  property_count: 5
  slug: amazon-iot-sitewise-delete-time-series-request
- name: DeleteWorkspaceRequest
  property_count: 2
  slug: amazon-iot-sitewise-delete-workspace-request
- name: DescribeAccessPolicyResponse
  property_count: 7
  slug: amazon-iot-sitewise-describe-access-policy-response
- name: DescribeActionRequest
  property_count: 1
  slug: amazon-iot-sitewise-describe-action-request
- name: DescribeActionResponse
  property_count: 6
  slug: amazon-iot-sitewise-describe-action-response
- name: DescribeApplicationRequest
  property_count: 2
  slug: amazon-iot-sitewise-describe-application-request
- name: DescribeApplicationResponse
  property_count: 10
  slug: amazon-iot-sitewise-describe-application-response
- name: DescribeAssetCompositeModelResponse
  property_count: 10
  slug: amazon-iot-sitewise-describe-asset-composite-model-response
- name: DescribeAssetModelCompositeModelRequest
  property_count: 3
  slug: amazon-iot-sitewise-describe-asset-model-composite-model-request
- name: DescribeAssetModelCompositeModelResponse
  property_count: 11
  slug: amazon-iot-sitewise-describe-asset-model-composite-model-response
- name: DescribeAssetModelInterfaceRelationshipRequest
  property_count: 2
  slug: amazon-iot-sitewise-describe-asset-model-interface-relationship-request
- name: DescribeAssetModelInterfaceRelationshipResponse
  property_count: 4
  slug: amazon-iot-sitewise-describe-asset-model-interface-relationship-response
- name: DescribeAssetModelRequest
  property_count: 3
  slug: amazon-iot-sitewise-describe-asset-model-request
- name: DescribeAssetModelResponse
  property_count: 16
  slug: amazon-iot-sitewise-describe-asset-model-response
- name: DescribeAssetResponse
  property_count: 13
  slug: amazon-iot-sitewise-describe-asset-response
- name: DescribeBulkImportJobRequest
  property_count: 2
  slug: amazon-iot-sitewise-describe-bulk-import-job-request
- name: DescribeBulkImportJobResponse
  property_count: 13
  slug: amazon-iot-sitewise-describe-bulk-import-job-response
- name: DescribeComputationModelResponse
  property_count: 11
  slug: amazon-iot-sitewise-describe-computation-model-response
- name: DescribeDashboardResponse
  property_count: 8
  slug: amazon-iot-sitewise-describe-dashboard-response
- name: DescribeDatasetExportJobRequest
  property_count: 2
  slug: amazon-iot-sitewise-describe-dataset-export-job-request
- name: DescribeDatasetExportJobResponse
  property_count: 9
  slug: amazon-iot-sitewise-describe-dataset-export-job-response
- name: DescribeDatasetResponse
  property_count: 14
  slug: amazon-iot-sitewise-describe-dataset-response
- name: DescribeDefaultEncryptionConfigurationResponse
  property_count: 3
  slug: amazon-iot-sitewise-describe-default-encryption-configuration-response
- name: DescribeEnrichmentJobRequest
  property_count: 2
  slug: amazon-iot-sitewise-describe-enrichment-job-request
- name: DescribeEnrichmentJobResponse
  property_count: 10
  slug: amazon-iot-sitewise-describe-enrichment-job-response
- name: DescribeExecutionResponse
  property_count: 11
  slug: amazon-iot-sitewise-describe-execution-response
- name: DescribeGatewayCapabilityConfigurationRequest
  property_count: 2
  slug: amazon-iot-sitewise-describe-gateway-capability-configuration-request
- name: DescribeGatewayCapabilityConfigurationResponse
  property_count: 4
  slug: amazon-iot-sitewise-describe-gateway-capability-configuration-response
- name: DescribeGatewayResponse
  property_count: 8
  slug: amazon-iot-sitewise-describe-gateway-response
- name: DescribeLoggingOptionsRequest
  property_count: 1
  slug: amazon-iot-sitewise-describe-logging-options-request
- name: DescribeLoggingOptionsResponse
  property_count: 1
  slug: amazon-iot-sitewise-describe-logging-options-response
- name: DescribePipelineExecutionRequest
  property_count: 5
  slug: amazon-iot-sitewise-describe-pipeline-execution-request
- name: DescribePipelineExecutionResponse
  property_count: 12
  slug: amazon-iot-sitewise-describe-pipeline-execution-response
- name: DescribePipelineRequest
  property_count: 3
  slug: amazon-iot-sitewise-describe-pipeline-request
- name: DescribePipelineResponse
  property_count: 10
  slug: amazon-iot-sitewise-describe-pipeline-response
- name: DescribePortalResponse
  property_count: 17
  slug: amazon-iot-sitewise-describe-portal-response
- name: DescribeProjectResponse
  property_count: 7
  slug: amazon-iot-sitewise-describe-project-response
- name: DescribeQueryResponse
  property_count: 6
  slug: amazon-iot-sitewise-describe-query-response
- name: DescribeSearchRequest
  property_count: 2
  slug: amazon-iot-sitewise-describe-search-request
- name: DescribeSearchResponse
  property_count: 8
  slug: amazon-iot-sitewise-describe-search-response
- name: DescribeStorageConfigurationResponse
  property_count: 9
  slug: amazon-iot-sitewise-describe-storage-configuration-response
- name: DescribeTaskRequest
  property_count: 3
  slug: amazon-iot-sitewise-describe-task-request
- name: DescribeTaskResponse
  property_count: 9
  slug: amazon-iot-sitewise-describe-task-response
- name: DescribeTimeSeriesRequest
  property_count: 4
  slug: amazon-iot-sitewise-describe-time-series-request
- name: DescribeTimeSeriesResponse
  property_count: 10
  slug: amazon-iot-sitewise-describe-time-series-response
- name: DescribeWorkspaceResponse
  property_count: 7
  slug: amazon-iot-sitewise-describe-workspace-response
- name: DisassociateTimeSeriesFromAssetPropertyRequest
  property_count: 4
  slug: amazon-iot-sitewise-disassociate-time-series-from-asset-property-request
- name: ExecuteActionRequest
  property_count: 5
  slug: amazon-iot-sitewise-execute-action-request
- name: ExecuteActionResponse
  property_count: 1
  slug: amazon-iot-sitewise-execute-action-response
- name: ExecuteQueryRequest
  property_count: 4
  slug: amazon-iot-sitewise-execute-query-request
- name: ExecuteQueryResponse
  property_count: 3
  slug: amazon-iot-sitewise-execute-query-response
- name: GetAssetPropertyAggregatesRequest
  property_count: 11
  slug: amazon-iot-sitewise-get-asset-property-aggregates-request
- name: GetCaptureDataRequest
  property_count: 7
  slug: amazon-iot-sitewise-get-capture-data-request
- name: GetInterpolatedAssetPropertyValuesRequest
  property_count: 13
  slug: amazon-iot-sitewise-get-interpolated-asset-property-values-request
- name: GetQueryResultsResponse
  property_count: 3
  slug: amazon-iot-sitewise-get-query-results-response
- name: GetSearchResultsRequest
  property_count: 4
  slug: amazon-iot-sitewise-get-search-results-request
- name: InvokeAssistantRequest
  property_count: 3
  slug: amazon-iot-sitewise-invoke-assistant-request
- name: ListAccessPoliciesRequest
  property_count: 7
  slug: amazon-iot-sitewise-list-access-policies-request
- name: ListAccessPoliciesResponse
  property_count: 2
  slug: amazon-iot-sitewise-list-access-policies-response
- name: ListActionsRequest
  property_count: 6
  slug: amazon-iot-sitewise-list-actions-request
- name: ListActionsResponse
  property_count: 2
  slug: amazon-iot-sitewise-list-actions-response
- name: ListApplicationsResponse
  property_count: 2
  slug: amazon-iot-sitewise-list-applications-response
- name: ListAssetModelsRequest
  property_count: 4
  slug: amazon-iot-sitewise-list-asset-models-request
- name: ListAssetRelationshipsRequest
  property_count: 4
  slug: amazon-iot-sitewise-list-asset-relationships-request
- name: ListAssetsRequest
  property_count: 4
  slug: amazon-iot-sitewise-list-assets-request
- name: ListBulkImportJobsRequest
  property_count: 4
  slug: amazon-iot-sitewise-list-bulk-import-jobs-request
- name: ListBulkImportJobsResponse
  property_count: 2
  slug: amazon-iot-sitewise-list-bulk-import-jobs-response
- name: ListCompositionRelationshipsRequest
  property_count: 3
  slug: amazon-iot-sitewise-list-composition-relationships-request
- name: ListComputationModelDataBindingUsagesResponse
  property_count: 2
  slug: amazon-iot-sitewise-list-computation-model-data-binding-usages-response
- name: ListComputationModelsRequest
  property_count: 3
  slug: amazon-iot-sitewise-list-computation-models-request
- name: ListDashboardsRequest
  property_count: 3
  slug: amazon-iot-sitewise-list-dashboards-request
- name: ListDashboardsResponse
  property_count: 2
  slug: amazon-iot-sitewise-list-dashboards-response
- name: ListDatasetDataSegmentsRequest
  property_count: 5
  slug: amazon-iot-sitewise-list-dataset-data-segments-request
- name: ListDatasetExportJobsRequest
  property_count: 4
  slug: amazon-iot-sitewise-list-dataset-export-jobs-request
- name: ListDatasetExportJobsResponse
  property_count: 2
  slug: amazon-iot-sitewise-list-dataset-export-jobs-response
- name: ListDatasetsRequest
  property_count: 5
  slug: amazon-iot-sitewise-list-datasets-request
- name: ListDatasetsResponse
  property_count: 3
  slug: amazon-iot-sitewise-list-datasets-response
- name: ListEnrichmentJobsRequest
  property_count: 10
  slug: amazon-iot-sitewise-list-enrichment-jobs-request
- name: ListEnrichmentJobsResponse
  property_count: 2
  slug: amazon-iot-sitewise-list-enrichment-jobs-response
- name: ListExecutionsRequest
  property_count: 7
  slug: amazon-iot-sitewise-list-executions-request
- name: ListPipelineExecutionsRequest
  property_count: 9
  slug: amazon-iot-sitewise-list-pipeline-executions-request
- name: ListPipelinesRequest
  property_count: 3
  slug: amazon-iot-sitewise-list-pipelines-request
- name: ListPortalsResponse
  property_count: 2
  slug: amazon-iot-sitewise-list-portals-response
- name: ListProjectsRequest
  property_count: 3
  slug: amazon-iot-sitewise-list-projects-request
- name: ListProjectsResponse
  property_count: 2
  slug: amazon-iot-sitewise-list-projects-response
- name: ListQueriesRequest
  property_count: 4
  slug: amazon-iot-sitewise-list-queries-request
- name: ListSearchesRequest
  property_count: 4
  slug: amazon-iot-sitewise-list-searches-request
- name: ListSearchesResponse
  property_count: 2
  slug: amazon-iot-sitewise-list-searches-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-iot-sitewise-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-iot-sitewise-list-tags-for-resource-response
- name: ListTasksRequest
  property_count: 3
  slug: amazon-iot-sitewise-list-tasks-request
- name: ListTimeSeriesRequest
  property_count: 6
  slug: amazon-iot-sitewise-list-time-series-request
- name: ListWorkspacesResponse
  property_count: 2
  slug: amazon-iot-sitewise-list-workspaces-response
- name: PutAssetModelInterfaceRelationshipRequest
  property_count: 4
  slug: amazon-iot-sitewise-put-asset-model-interface-relationship-request
- name: PutAssetModelInterfaceRelationshipResponse
  property_count: 4
  slug: amazon-iot-sitewise-put-asset-model-interface-relationship-response
- name: PutDefaultEncryptionConfigurationRequest
  property_count: 2
  slug: amazon-iot-sitewise-put-default-encryption-configuration-request
- name: PutDefaultEncryptionConfigurationResponse
  property_count: 3
  slug: amazon-iot-sitewise-put-default-encryption-configuration-response
- name: PutLoggingOptionsRequest
  property_count: 2
  slug: amazon-iot-sitewise-put-logging-options-request
- name: PutLoggingOptionsResponse
  property_count: 0
  slug: amazon-iot-sitewise-put-logging-options-response
- name: PutStorageConfigurationRequest
  property_count: 7
  slug: amazon-iot-sitewise-put-storage-configuration-request
- name: PutStorageConfigurationResponse
  property_count: 8
  slug: amazon-iot-sitewise-put-storage-configuration-response
- name: StartPipelineExecutionRequest
  property_count: 6
  slug: amazon-iot-sitewise-start-pipeline-execution-request
- name: StartQueryRequest
  property_count: 3
  slug: amazon-iot-sitewise-start-query-request
- name: StartQueryResponse
  property_count: 2
  slug: amazon-iot-sitewise-start-query-response
- name: StartSearchRequest
  property_count: 6
  slug: amazon-iot-sitewise-start-search-request
- name: StartSearchResponse
  property_count: 4
  slug: amazon-iot-sitewise-start-search-response
- name: TagResourceRequest
  property_count: 2
  slug: amazon-iot-sitewise-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-iot-sitewise-tag-resource-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-iot-sitewise-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-iot-sitewise-untag-resource-response
- name: UpdateAccessPolicyRequest
  property_count: 5
  slug: amazon-iot-sitewise-update-access-policy-request
- name: UpdateAssetModelCompositeModelRequest
  property_count: 10
  slug: amazon-iot-sitewise-update-asset-model-composite-model-request
- name: UpdateAssetModelRequest
  property_count: 11
  slug: amazon-iot-sitewise-update-asset-model-request
- name: UpdateAssetRequest
  property_count: 5
  slug: amazon-iot-sitewise-update-asset-request
- name: UpdateComputationModelRequest
  property_count: 6
  slug: amazon-iot-sitewise-update-computation-model-request
- name: UpdateDashboardRequest
  property_count: 5
  slug: amazon-iot-sitewise-update-dashboard-request
- name: UpdateDatasetRequest
  property_count: 8
  slug: amazon-iot-sitewise-update-dataset-request
- name: UpdateGatewayCapabilityConfigurationRequest
  property_count: 3
  slug: amazon-iot-sitewise-update-gateway-capability-configuration-request
- name: UpdateGatewayCapabilityConfigurationResponse
  property_count: 2
  slug: amazon-iot-sitewise-update-gateway-capability-configuration-response
- name: UpdatePipelineRequest
  property_count: 5
  slug: amazon-iot-sitewise-update-pipeline-request
- name: UpdatePortalRequest
  property_count: 11
  slug: amazon-iot-sitewise-update-portal-request
- name: UpdateProjectRequest
  property_count: 4
  slug: amazon-iot-sitewise-update-project-request
- name: UpdateTaskRequest
  property_count: 4
  slug: amazon-iot-sitewise-update-task-request
- name: UpdateWorkspaceRequest
  property_count: 4
  slug: amazon-iot-sitewise-update-workspace-request
- name: AccessPolicySummaries
  property_count: 0
  slug: iot-sitewise-access-policy-summaries
- name: AccessPolicySummary
  property_count: 6
  slug: iot-sitewise-access-policy-summary
- name: AggregateType
  property_count: 0
  slug: iot-sitewise-aggregate-type
- name: AggregateTypes
  property_count: 0
  slug: iot-sitewise-aggregate-types
- name: AggregatedValue
  property_count: 3
  slug: iot-sitewise-aggregated-value
- name: AggregatedValues
  property_count: 0
  slug: iot-sitewise-aggregated-values
- name: Aggregates
  property_count: 6
  slug: iot-sitewise-aggregates
- name: Alarms
  property_count: 2
  slug: iot-sitewise-alarms
- name: AssetCompositeModel
  property_count: 5
  slug: iot-sitewise-asset-composite-model
- name: AssetCompositeModels
  property_count: 0
  slug: iot-sitewise-asset-composite-models
- name: AssetErrorCode
  property_count: 0
  slug: iot-sitewise-asset-error-code
- name: AssetErrorDetails
  property_count: 3
  slug: iot-sitewise-asset-error-details
- name: AssetHierarchies
  property_count: 0
  slug: iot-sitewise-asset-hierarchies
- name: AssetHierarchyInfo
  property_count: 2
  slug: iot-sitewise-asset-hierarchy-info
- name: AssetHierarchy
  property_count: 2
  slug: iot-sitewise-asset-hierarchy
- name: AssetIDs
  property_count: 0
  slug: iot-sitewise-asset-i-ds
- name: AssetModelCompositeModelDefinition
  property_count: 4
  slug: iot-sitewise-asset-model-composite-model-definition
- name: AssetModelCompositeModelDefinitions
  property_count: 0
  slug: iot-sitewise-asset-model-composite-model-definitions
- name: AssetModelCompositeModel
  property_count: 5
  slug: iot-sitewise-asset-model-composite-model
- name: AssetModelCompositeModels
  property_count: 0
  slug: iot-sitewise-asset-model-composite-models
- name: AssetModelHierarchies
  property_count: 0
  slug: iot-sitewise-asset-model-hierarchies
- name: AssetModelHierarchyDefinition
  property_count: 2
  slug: iot-sitewise-asset-model-hierarchy-definition
- name: AssetModelHierarchyDefinitions
  property_count: 0
  slug: iot-sitewise-asset-model-hierarchy-definitions
- name: AssetModelHierarchy
  property_count: 3
  slug: iot-sitewise-asset-model-hierarchy
- name: AssetModelProperties
  property_count: 0
  slug: iot-sitewise-asset-model-properties
- name: AssetModelPropertyDefinition
  property_count: 5
  slug: iot-sitewise-asset-model-property-definition
- name: AssetModelPropertyDefinitions
  property_count: 0
  slug: iot-sitewise-asset-model-property-definitions
- name: AssetModelProperty
  property_count: 6
  slug: iot-sitewise-asset-model-property
- name: AssetModelPropertySummaries
  property_count: 0
  slug: iot-sitewise-asset-model-property-summaries
- name: AssetModelPropertySummary
  property_count: 7
  slug: iot-sitewise-asset-model-property-summary
- name: AssetModelState
  property_count: 0
  slug: iot-sitewise-asset-model-state
- name: AssetModelStatus
  property_count: 2
  slug: iot-sitewise-asset-model-status
- name: AssetModelSummaries
  property_count: 0
  slug: iot-sitewise-asset-model-summaries
- name: AssetModelSummary
  property_count: 7
  slug: iot-sitewise-asset-model-summary
- name: AssetProperties
  property_count: 0
  slug: iot-sitewise-asset-properties
- name: AssetProperty
  property_count: 7
  slug: iot-sitewise-asset-property
- name: AssetPropertySummaries
  property_count: 0
  slug: iot-sitewise-asset-property-summaries
- name: AssetPropertySummary
  property_count: 5
  slug: iot-sitewise-asset-property-summary
- name: AssetPropertyValueHistory
  property_count: 0
  slug: iot-sitewise-asset-property-value-history
- name: AssetPropertyValue
  property_count: 3
  slug: iot-sitewise-asset-property-value
- name: AssetPropertyValues
  property_count: 0
  slug: iot-sitewise-asset-property-values
- name: AssetRelationshipSummaries
  property_count: 0
  slug: iot-sitewise-asset-relationship-summaries
- name: AssetRelationshipSummary
  property_count: 2
  slug: iot-sitewise-asset-relationship-summary
- name: AssetRelationshipType
  property_count: 0
  slug: iot-sitewise-asset-relationship-type
- name: AssetState
  property_count: 0
  slug: iot-sitewise-asset-state
- name: AssetStatus
  property_count: 2
  slug: iot-sitewise-asset-status
- name: AssetSummaries
  property_count: 0
  slug: iot-sitewise-asset-summaries
- name: AssetSummary
  property_count: 9
  slug: iot-sitewise-asset-summary
- name: AssociateAssetsRequest
  property_count: 3
  slug: iot-sitewise-associate-assets-request
- name: AssociateTimeSeriesToAssetPropertyRequest
  property_count: 1
  slug: iot-sitewise-associate-time-series-to-asset-property-request
- name: AssociatedAssetsSummaries
  property_count: 0
  slug: iot-sitewise-associated-assets-summaries
- name: AssociatedAssetsSummary
  property_count: 9
  slug: iot-sitewise-associated-assets-summary
- name: Attribute
  property_count: 1
  slug: iot-sitewise-attribute
- name: AuthMode
  property_count: 0
  slug: iot-sitewise-auth-mode
- name: BatchAssociateProjectAssetsErrors
  property_count: 0
  slug: iot-sitewise-batch-associate-project-assets-errors
- name: BatchAssociateProjectAssetsRequest
  property_count: 2
  slug: iot-sitewise-batch-associate-project-assets-request
- name: BatchAssociateProjectAssetsResponse
  property_count: 1
  slug: iot-sitewise-batch-associate-project-assets-response
- name: BatchDisassociateProjectAssetsErrors
  property_count: 0
  slug: iot-sitewise-batch-disassociate-project-assets-errors
- name: BatchDisassociateProjectAssetsRequest
  property_count: 2
  slug: iot-sitewise-batch-disassociate-project-assets-request
- name: BatchDisassociateProjectAssetsResponse
  property_count: 1
  slug: iot-sitewise-batch-disassociate-project-assets-response
- name: BatchEntryCompletionStatus
  property_count: 0
  slug: iot-sitewise-batch-entry-completion-status
- name: BatchGetAssetPropertyAggregatesEntries
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-aggregates-entries
- name: BatchGetAssetPropertyAggregatesEntry
  property_count: 10
  slug: iot-sitewise-batch-get-asset-property-aggregates-entry
- name: BatchGetAssetPropertyAggregatesErrorCode
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-aggregates-error-code
- name: BatchGetAssetPropertyAggregatesErrorEntries
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-aggregates-error-entries
- name: BatchGetAssetPropertyAggregatesErrorEntry
  property_count: 3
  slug: iot-sitewise-batch-get-asset-property-aggregates-error-entry
- name: BatchGetAssetPropertyAggregatesErrorInfo
  property_count: 2
  slug: iot-sitewise-batch-get-asset-property-aggregates-error-info
- name: BatchGetAssetPropertyAggregatesRequest
  property_count: 3
  slug: iot-sitewise-batch-get-asset-property-aggregates-request
- name: BatchGetAssetPropertyAggregatesResponse
  property_count: 4
  slug: iot-sitewise-batch-get-asset-property-aggregates-response
- name: BatchGetAssetPropertyAggregatesSkippedEntries
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-aggregates-skipped-entries
- name: BatchGetAssetPropertyAggregatesSkippedEntry
  property_count: 3
  slug: iot-sitewise-batch-get-asset-property-aggregates-skipped-entry
- name: BatchGetAssetPropertyAggregatesSuccessEntries
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-aggregates-success-entries
- name: BatchGetAssetPropertyAggregatesSuccessEntry
  property_count: 2
  slug: iot-sitewise-batch-get-asset-property-aggregates-success-entry
- name: BatchGetAssetPropertyValueEntries
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-value-entries
- name: BatchGetAssetPropertyValueEntry
  property_count: 4
  slug: iot-sitewise-batch-get-asset-property-value-entry
- name: BatchGetAssetPropertyValueErrorCode
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-value-error-code
- name: BatchGetAssetPropertyValueErrorEntries
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-value-error-entries
- name: BatchGetAssetPropertyValueErrorEntry
  property_count: 3
  slug: iot-sitewise-batch-get-asset-property-value-error-entry
- name: BatchGetAssetPropertyValueErrorInfo
  property_count: 2
  slug: iot-sitewise-batch-get-asset-property-value-error-info
- name: BatchGetAssetPropertyValueHistoryEntries
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-value-history-entries
- name: BatchGetAssetPropertyValueHistoryEntry
  property_count: 8
  slug: iot-sitewise-batch-get-asset-property-value-history-entry
- name: BatchGetAssetPropertyValueHistoryErrorCode
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-value-history-error-code
- name: BatchGetAssetPropertyValueHistoryErrorEntries
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-value-history-error-entries
- name: BatchGetAssetPropertyValueHistoryErrorEntry
  property_count: 3
  slug: iot-sitewise-batch-get-asset-property-value-history-error-entry
- name: BatchGetAssetPropertyValueHistoryErrorInfo
  property_count: 2
  slug: iot-sitewise-batch-get-asset-property-value-history-error-info
- name: BatchGetAssetPropertyValueHistoryRequest
  property_count: 3
  slug: iot-sitewise-batch-get-asset-property-value-history-request
- name: BatchGetAssetPropertyValueHistoryResponse
  property_count: 4
  slug: iot-sitewise-batch-get-asset-property-value-history-response
- name: BatchGetAssetPropertyValueHistorySkippedEntries
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-value-history-skipped-entries
- name: BatchGetAssetPropertyValueHistorySkippedEntry
  property_count: 3
  slug: iot-sitewise-batch-get-asset-property-value-history-skipped-entry
- name: BatchGetAssetPropertyValueHistorySuccessEntries
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-value-history-success-entries
- name: BatchGetAssetPropertyValueHistorySuccessEntry
  property_count: 2
  slug: iot-sitewise-batch-get-asset-property-value-history-success-entry
- name: BatchGetAssetPropertyValueRequest
  property_count: 2
  slug: iot-sitewise-batch-get-asset-property-value-request
- name: BatchGetAssetPropertyValueResponse
  property_count: 4
  slug: iot-sitewise-batch-get-asset-property-value-response
- name: BatchGetAssetPropertyValueSkippedEntries
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-value-skipped-entries
- name: BatchGetAssetPropertyValueSkippedEntry
  property_count: 3
  slug: iot-sitewise-batch-get-asset-property-value-skipped-entry
- name: BatchGetAssetPropertyValueSuccessEntries
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-value-success-entries
- name: BatchGetAssetPropertyValueSuccessEntry
  property_count: 2
  slug: iot-sitewise-batch-get-asset-property-value-success-entry
- name: BatchPutAssetPropertyErrorEntries
  property_count: 0
  slug: iot-sitewise-batch-put-asset-property-error-entries
- name: BatchPutAssetPropertyErrorEntry
  property_count: 2
  slug: iot-sitewise-batch-put-asset-property-error-entry
- name: BatchPutAssetPropertyError
  property_count: 3
  slug: iot-sitewise-batch-put-asset-property-error
- name: BatchPutAssetPropertyErrors
  property_count: 0
  slug: iot-sitewise-batch-put-asset-property-errors
- name: BatchPutAssetPropertyValueErrorCode
  property_count: 0
  slug: iot-sitewise-batch-put-asset-property-value-error-code
- name: BatchPutAssetPropertyValueRequest
  property_count: 1
  slug: iot-sitewise-batch-put-asset-property-value-request
- name: BatchPutAssetPropertyValueResponse
  property_count: 1
  slug: iot-sitewise-batch-put-asset-property-value-response
- name: CapabilitySyncStatus
  property_count: 0
  slug: iot-sitewise-capability-sync-status
- name: ColumnName
  property_count: 0
  slug: iot-sitewise-column-name
- name: ColumnNames
  property_count: 0
  slug: iot-sitewise-column-names
- name: CompositeModelProperty
  property_count: 4
  slug: iot-sitewise-composite-model-property
- name: ComputeLocation
  property_count: 0
  slug: iot-sitewise-compute-location
- name: CreateAccessPolicyResponse
  property_count: 2
  slug: iot-sitewise-create-access-policy-response
- name: CreateAssetModelResponse
  property_count: 3
  slug: iot-sitewise-create-asset-model-response
- name: CreateAssetResponse
  property_count: 3
  slug: iot-sitewise-create-asset-response
- name: CreateBulkImportJobResponse
  property_count: 3
  slug: iot-sitewise-create-bulk-import-job-response
- name: CreateDashboardResponse
  property_count: 2
  slug: iot-sitewise-create-dashboard-response
- name: CreateGatewayResponse
  property_count: 2
  slug: iot-sitewise-create-gateway-response
- name: CreatePortalResponse
  property_count: 5
  slug: iot-sitewise-create-portal-response
- name: CreateProjectResponse
  property_count: 2
  slug: iot-sitewise-create-project-response
- name: CustomerManagedS3Storage
  property_count: 2
  slug: iot-sitewise-customer-managed-s3-storage
- name: DeleteAccessPolicyResponse
  property_count: 0
  slug: iot-sitewise-delete-access-policy-response
- name: DeleteAssetModelResponse
  property_count: 1
  slug: iot-sitewise-delete-asset-model-response
- name: DeleteAssetResponse
  property_count: 1
  slug: iot-sitewise-delete-asset-response
- name: DeleteDashboardResponse
  property_count: 0
  slug: iot-sitewise-delete-dashboard-response
- name: DeletePortalResponse
  property_count: 1
  slug: iot-sitewise-delete-portal-response
- name: DeleteProjectResponse
  property_count: 0
  slug: iot-sitewise-delete-project-response
- name: DescribeAccessPolicyResponse
  property_count: 7
  slug: iot-sitewise-describe-access-policy-response
- name: DescribeAssetModelResponse
  property_count: 10
  slug: iot-sitewise-describe-asset-model-response
- name: DescribeAssetPropertyResponse
  property_count: 5
  slug: iot-sitewise-describe-asset-property-response
- name: DescribeAssetResponse
  property_count: 11
  slug: iot-sitewise-describe-asset-response
- name: DescribeBulkImportJobResponse
  property_count: 9
  slug: iot-sitewise-describe-bulk-import-job-response
- name: DescribeDashboardResponse
  property_count: 8
  slug: iot-sitewise-describe-dashboard-response
- name: DescribeDefaultEncryptionConfigurationResponse
  property_count: 3
  slug: iot-sitewise-describe-default-encryption-configuration-response
- name: DescribeGatewayCapabilityConfigurationResponse
  property_count: 4
  slug: iot-sitewise-describe-gateway-capability-configuration-response
- name: DescribeGatewayResponse
  property_count: 7
  slug: iot-sitewise-describe-gateway-response
- name: DescribeLoggingOptionsResponse
  property_count: 1
  slug: iot-sitewise-describe-logging-options-response
- name: DescribePortalResponse
  property_count: 15
  slug: iot-sitewise-describe-portal-response
- name: DescribeProjectResponse
  property_count: 7
  slug: iot-sitewise-describe-project-response
- name: DescribeStorageConfigurationResponse
  property_count: 6
  slug: iot-sitewise-describe-storage-configuration-response
- name: DescribeTimeSeriesResponse
  property_count: 9
  slug: iot-sitewise-describe-time-series-response
- name: ErrorCode
  property_count: 0
  slug: iot-sitewise-error-code
- name: ErrorDetails
  property_count: 3
  slug: iot-sitewise-error-details
- name: FileFormat
  property_count: 1
  slug: iot-sitewise-file-format
- name: File
  property_count: 3
  slug: iot-sitewise-file
- name: GetAssetPropertyAggregatesResponse
  property_count: 2
  slug: iot-sitewise-get-asset-property-aggregates-response
- name: GetAssetPropertyValueHistoryResponse
  property_count: 2
  slug: iot-sitewise-get-asset-property-value-history-response
- name: GetAssetPropertyValueResponse
  property_count: 1
  slug: iot-sitewise-get-asset-property-value-response
- name: GetInterpolatedAssetPropertyValuesResponse
  property_count: 2
  slug: iot-sitewise-get-interpolated-asset-property-values-response
- name: Greengrass
  property_count: 1
  slug: iot-sitewise-greengrass
- name: GreengrassV2
  property_count: 1
  slug: iot-sitewise-greengrass-v2
- name: GroupIdentity
  property_count: 1
  slug: iot-sitewise-group-identity
- name: IAMRoleIdentity
  property_count: 1
  slug: iot-sitewise-i-a-m-role-identity
- name: IAMUserIdentity
  property_count: 1
  slug: iot-sitewise-i-a-m-user-identity
- name: IDs
  property_count: 0
  slug: iot-sitewise-i-ds
- name: Identity
  property_count: 4
  slug: iot-sitewise-identity
- name: ImageFile
  property_count: 2
  slug: iot-sitewise-image-file
- name: ImageFileType
  property_count: 0
  slug: iot-sitewise-image-file-type
- name: ListAccessPoliciesResponse
  property_count: 2
  slug: iot-sitewise-list-access-policies-response
- name: ListAssetModelPropertiesResponse
  property_count: 2
  slug: iot-sitewise-list-asset-model-properties-response
- name: ListAssetModelsResponse
  property_count: 2
  slug: iot-sitewise-list-asset-models-response
- name: ListAssetPropertiesResponse
  property_count: 2
  slug: iot-sitewise-list-asset-properties-response
- name: ListAssetRelationshipsResponse
  property_count: 2
  slug: iot-sitewise-list-asset-relationships-response
- name: ListAssetsResponse
  property_count: 2
  slug: iot-sitewise-list-assets-response
- name: ListAssociatedAssetsResponse
  property_count: 2
  slug: iot-sitewise-list-associated-assets-response
- name: ListBulkImportJobsResponse
  property_count: 2
  slug: iot-sitewise-list-bulk-import-jobs-response
- name: ListDashboardsResponse
  property_count: 2
  slug: iot-sitewise-list-dashboards-response
- name: ListGatewaysResponse
  property_count: 2
  slug: iot-sitewise-list-gateways-response
- name: ListPortalsResponse
  property_count: 2
  slug: iot-sitewise-list-portals-response
- name: ListProjectAssetsResponse
  property_count: 2
  slug: iot-sitewise-list-project-assets-response
- name: ListProjectsResponse
  property_count: 2
  slug: iot-sitewise-list-projects-response
- name: ListTagsForResourceResponse
  property_count: 1
  slug: iot-sitewise-list-tags-for-resource-response
- name: ListTimeSeriesResponse
  property_count: 2
  slug: iot-sitewise-list-time-series-response
- name: LoggingLevel
  property_count: 0
  slug: iot-sitewise-logging-level
- name: Permission
  property_count: 0
  slug: iot-sitewise-permission
- name: PortalResource
  property_count: 1
  slug: iot-sitewise-portal-resource
- name: ProjectResource
  property_count: 1
  slug: iot-sitewise-project-resource
- name: PropertyDataType
  property_count: 0
  slug: iot-sitewise-property-data-type
- name: PropertyNotification
  property_count: 2
  slug: iot-sitewise-property-notification
- name: Property
  property_count: 7
  slug: iot-sitewise-property
- name: PropertyType
  property_count: 4
  slug: iot-sitewise-property-type
- name: PutAssetPropertyValueEntries
  property_count: 0
  slug: iot-sitewise-put-asset-property-value-entries
- name: PutAssetPropertyValueEntry
  property_count: 5
  slug: iot-sitewise-put-asset-property-value-entry
- name: PutDefaultEncryptionConfigurationResponse
  property_count: 3
  slug: iot-sitewise-put-default-encryption-configuration-response
- name: PutLoggingOptionsResponse
  property_count: 0
  slug: iot-sitewise-put-logging-options-response
- name: PutStorageConfigurationResponse
  property_count: 5
  slug: iot-sitewise-put-storage-configuration-response
- name: Qualities
  property_count: 0
  slug: iot-sitewise-qualities
- name: Quality
  property_count: 0
  slug: iot-sitewise-quality
- name: Resource
  property_count: 2
  slug: iot-sitewise-resource
- name: TagResourceResponse
  property_count: 0
  slug: iot-sitewise-tag-resource-response
- name: TimeInNanos
  property_count: 2
  slug: iot-sitewise-time-in-nanos
- name: TimeOrdering
  property_count: 0
  slug: iot-sitewise-time-ordering
- name: Timestamps
  property_count: 0
  slug: iot-sitewise-timestamps
- name: UntagResourceResponse
  property_count: 0
  slug: iot-sitewise-untag-resource-response
- name: UpdateAccessPolicyResponse
  property_count: 0
  slug: iot-sitewise-update-access-policy-response
- name: UpdateAssetModelResponse
  property_count: 1
  slug: iot-sitewise-update-asset-model-response
- name: UpdateAssetResponse
  property_count: 1
  slug: iot-sitewise-update-asset-response
- name: UpdateDashboardResponse
  property_count: 0
  slug: iot-sitewise-update-dashboard-response
- name: UpdateGatewayCapabilityConfigurationResponse
  property_count: 2
  slug: iot-sitewise-update-gateway-capability-configuration-response
- name: UpdatePortalResponse
  property_count: 1
  slug: iot-sitewise-update-portal-response
- name: UpdateProjectResponse
  property_count: 0
  slug: iot-sitewise-update-project-response
- name: UserIdentity
  property_count: 1
  slug: iot-sitewise-user-identity
- name: Variant
  property_count: 4
  slug: iot-sitewise-variant
json_structures:
- name: Iot Sitewise Access Policy Summaries Structure
  property_count: 0
  slug: iot-sitewise-access-policy-summaries-structure
- name: Iot Sitewise Access Policy Summary Structure
  property_count: 6
  slug: iot-sitewise-access-policy-summary-structure
- name: Iot Sitewise Aggregate Type Structure
  property_count: 0
  slug: iot-sitewise-aggregate-type-structure
- name: Iot Sitewise Aggregate Types Structure
  property_count: 0
  slug: iot-sitewise-aggregate-types-structure
- name: Iot Sitewise Aggregated Value Structure
  property_count: 3
  slug: iot-sitewise-aggregated-value-structure
- name: Iot Sitewise Aggregated Values Structure
  property_count: 0
  slug: iot-sitewise-aggregated-values-structure
- name: Iot Sitewise Aggregates Structure
  property_count: 6
  slug: iot-sitewise-aggregates-structure
- name: Iot Sitewise Alarms Structure
  property_count: 2
  slug: iot-sitewise-alarms-structure
- name: Iot Sitewise Asset Composite Model Structure
  property_count: 5
  slug: iot-sitewise-asset-composite-model-structure
- name: Iot Sitewise Asset Composite Models Structure
  property_count: 0
  slug: iot-sitewise-asset-composite-models-structure
- name: Iot Sitewise Asset Error Code Structure
  property_count: 0
  slug: iot-sitewise-asset-error-code-structure
- name: Iot Sitewise Asset Error Details Structure
  property_count: 3
  slug: iot-sitewise-asset-error-details-structure
- name: Iot Sitewise Asset Hierarchies Structure
  property_count: 0
  slug: iot-sitewise-asset-hierarchies-structure
- name: Iot Sitewise Asset Hierarchy Info Structure
  property_count: 2
  slug: iot-sitewise-asset-hierarchy-info-structure
- name: Iot Sitewise Asset Hierarchy Structure
  property_count: 2
  slug: iot-sitewise-asset-hierarchy-structure
- name: Iot Sitewise Asset I Ds Structure
  property_count: 0
  slug: iot-sitewise-asset-i-ds-structure
- name: Iot Sitewise Asset Model Composite Model Definition Structure
  property_count: 4
  slug: iot-sitewise-asset-model-composite-model-definition-structure
- name: Iot Sitewise Asset Model Composite Model Definitions Structure
  property_count: 0
  slug: iot-sitewise-asset-model-composite-model-definitions-structure
- name: Iot Sitewise Asset Model Composite Model Structure
  property_count: 5
  slug: iot-sitewise-asset-model-composite-model-structure
- name: Iot Sitewise Asset Model Composite Models Structure
  property_count: 0
  slug: iot-sitewise-asset-model-composite-models-structure
- name: Iot Sitewise Asset Model Hierarchies Structure
  property_count: 0
  slug: iot-sitewise-asset-model-hierarchies-structure
- name: Iot Sitewise Asset Model Hierarchy Definition Structure
  property_count: 2
  slug: iot-sitewise-asset-model-hierarchy-definition-structure
- name: Iot Sitewise Asset Model Hierarchy Definitions Structure
  property_count: 0
  slug: iot-sitewise-asset-model-hierarchy-definitions-structure
- name: Iot Sitewise Asset Model Hierarchy Structure
  property_count: 3
  slug: iot-sitewise-asset-model-hierarchy-structure
- name: Iot Sitewise Asset Model Properties Structure
  property_count: 0
  slug: iot-sitewise-asset-model-properties-structure
- name: Iot Sitewise Asset Model Property Definition Structure
  property_count: 5
  slug: iot-sitewise-asset-model-property-definition-structure
- name: Iot Sitewise Asset Model Property Definitions Structure
  property_count: 0
  slug: iot-sitewise-asset-model-property-definitions-structure
- name: Iot Sitewise Asset Model Property Structure
  property_count: 6
  slug: iot-sitewise-asset-model-property-structure
- name: Iot Sitewise Asset Model Property Summaries Structure
  property_count: 0
  slug: iot-sitewise-asset-model-property-summaries-structure
- name: Iot Sitewise Asset Model Property Summary Structure
  property_count: 7
  slug: iot-sitewise-asset-model-property-summary-structure
- name: Iot Sitewise Asset Model State Structure
  property_count: 0
  slug: iot-sitewise-asset-model-state-structure
- name: Iot Sitewise Asset Model Status Structure
  property_count: 2
  slug: iot-sitewise-asset-model-status-structure
- name: Iot Sitewise Asset Model Summaries Structure
  property_count: 0
  slug: iot-sitewise-asset-model-summaries-structure
- name: Iot Sitewise Asset Model Summary Structure
  property_count: 7
  slug: iot-sitewise-asset-model-summary-structure
- name: Iot Sitewise Asset Properties Structure
  property_count: 0
  slug: iot-sitewise-asset-properties-structure
- name: Iot Sitewise Asset Property Structure
  property_count: 7
  slug: iot-sitewise-asset-property-structure
- name: Iot Sitewise Asset Property Summaries Structure
  property_count: 0
  slug: iot-sitewise-asset-property-summaries-structure
- name: Iot Sitewise Asset Property Summary Structure
  property_count: 5
  slug: iot-sitewise-asset-property-summary-structure
- name: Iot Sitewise Asset Property Value History Structure
  property_count: 0
  slug: iot-sitewise-asset-property-value-history-structure
- name: Iot Sitewise Asset Property Value Structure
  property_count: 3
  slug: iot-sitewise-asset-property-value-structure
- name: Iot Sitewise Asset Property Values Structure
  property_count: 0
  slug: iot-sitewise-asset-property-values-structure
- name: Iot Sitewise Asset Relationship Summaries Structure
  property_count: 0
  slug: iot-sitewise-asset-relationship-summaries-structure
- name: Iot Sitewise Asset Relationship Summary Structure
  property_count: 2
  slug: iot-sitewise-asset-relationship-summary-structure
- name: Iot Sitewise Asset Relationship Type Structure
  property_count: 0
  slug: iot-sitewise-asset-relationship-type-structure
- name: Iot Sitewise Asset State Structure
  property_count: 0
  slug: iot-sitewise-asset-state-structure
- name: Iot Sitewise Asset Status Structure
  property_count: 2
  slug: iot-sitewise-asset-status-structure
- name: Iot Sitewise Asset Summaries Structure
  property_count: 0
  slug: iot-sitewise-asset-summaries-structure
- name: Iot Sitewise Asset Summary Structure
  property_count: 9
  slug: iot-sitewise-asset-summary-structure
- name: Iot Sitewise Associate Assets Request Structure
  property_count: 3
  slug: iot-sitewise-associate-assets-request-structure
- name: Iot Sitewise Associate Time Series To Asset Property Request Structure
  property_count: 1
  slug: iot-sitewise-associate-time-series-to-asset-property-request-structure
- name: Iot Sitewise Associated Assets Summaries Structure
  property_count: 0
  slug: iot-sitewise-associated-assets-summaries-structure
- name: Iot Sitewise Associated Assets Summary Structure
  property_count: 9
  slug: iot-sitewise-associated-assets-summary-structure
- name: Iot Sitewise Attribute Structure
  property_count: 1
  slug: iot-sitewise-attribute-structure
- name: Iot Sitewise Auth Mode Structure
  property_count: 0
  slug: iot-sitewise-auth-mode-structure
- name: Iot Sitewise Batch Associate Project Assets Errors Structure
  property_count: 0
  slug: iot-sitewise-batch-associate-project-assets-errors-structure
- name: Iot Sitewise Batch Associate Project Assets Request Structure
  property_count: 2
  slug: iot-sitewise-batch-associate-project-assets-request-structure
- name: Iot Sitewise Batch Associate Project Assets Response Structure
  property_count: 1
  slug: iot-sitewise-batch-associate-project-assets-response-structure
- name: Iot Sitewise Batch Disassociate Project Assets Errors Structure
  property_count: 0
  slug: iot-sitewise-batch-disassociate-project-assets-errors-structure
- name: Iot Sitewise Batch Disassociate Project Assets Request Structure
  property_count: 2
  slug: iot-sitewise-batch-disassociate-project-assets-request-structure
- name: Iot Sitewise Batch Disassociate Project Assets Response Structure
  property_count: 1
  slug: iot-sitewise-batch-disassociate-project-assets-response-structure
- name: Iot Sitewise Batch Entry Completion Status Structure
  property_count: 0
  slug: iot-sitewise-batch-entry-completion-status-structure
- name: Iot Sitewise Batch Get Asset Property Aggregates Entries Structure
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-aggregates-entries-structure
- name: Iot Sitewise Batch Get Asset Property Aggregates Entry Structure
  property_count: 10
  slug: iot-sitewise-batch-get-asset-property-aggregates-entry-structure
- name: Iot Sitewise Batch Get Asset Property Aggregates Error Code Structure
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-aggregates-error-code-structure
- name: Iot Sitewise Batch Get Asset Property Aggregates Error Entries Structure
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-aggregates-error-entries-structure
- name: Iot Sitewise Batch Get Asset Property Aggregates Error Entry Structure
  property_count: 3
  slug: iot-sitewise-batch-get-asset-property-aggregates-error-entry-structure
- name: Iot Sitewise Batch Get Asset Property Aggregates Error Info Structure
  property_count: 2
  slug: iot-sitewise-batch-get-asset-property-aggregates-error-info-structure
- name: Iot Sitewise Batch Get Asset Property Aggregates Request Structure
  property_count: 3
  slug: iot-sitewise-batch-get-asset-property-aggregates-request-structure
- name: Iot Sitewise Batch Get Asset Property Aggregates Response Structure
  property_count: 4
  slug: iot-sitewise-batch-get-asset-property-aggregates-response-structure
- name: Iot Sitewise Batch Get Asset Property Aggregates Skipped Entries Structure
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-aggregates-skipped-entries-structure
- name: Iot Sitewise Batch Get Asset Property Aggregates Skipped Entry Structure
  property_count: 3
  slug: iot-sitewise-batch-get-asset-property-aggregates-skipped-entry-structure
- name: Iot Sitewise Batch Get Asset Property Aggregates Success Entries Structure
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-aggregates-success-entries-structure
- name: Iot Sitewise Batch Get Asset Property Aggregates Success Entry Structure
  property_count: 2
  slug: iot-sitewise-batch-get-asset-property-aggregates-success-entry-structure
- name: Iot Sitewise Batch Get Asset Property Value Entries Structure
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-value-entries-structure
- name: Iot Sitewise Batch Get Asset Property Value Entry Structure
  property_count: 4
  slug: iot-sitewise-batch-get-asset-property-value-entry-structure
- name: Iot Sitewise Batch Get Asset Property Value Error Code Structure
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-value-error-code-structure
- name: Iot Sitewise Batch Get Asset Property Value Error Entries Structure
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-value-error-entries-structure
- name: Iot Sitewise Batch Get Asset Property Value Error Entry Structure
  property_count: 3
  slug: iot-sitewise-batch-get-asset-property-value-error-entry-structure
- name: Iot Sitewise Batch Get Asset Property Value Error Info Structure
  property_count: 2
  slug: iot-sitewise-batch-get-asset-property-value-error-info-structure
- name: Iot Sitewise Batch Get Asset Property Value History Entries Structure
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-value-history-entries-structure
- name: Iot Sitewise Batch Get Asset Property Value History Entry Structure
  property_count: 8
  slug: iot-sitewise-batch-get-asset-property-value-history-entry-structure
- name: Iot Sitewise Batch Get Asset Property Value History Error Code Structure
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-value-history-error-code-structure
- name: Iot Sitewise Batch Get Asset Property Value History Error Entries Structure
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-value-history-error-entries-structure
- name: Iot Sitewise Batch Get Asset Property Value History Error Entry Structure
  property_count: 3
  slug: iot-sitewise-batch-get-asset-property-value-history-error-entry-structure
- name: Iot Sitewise Batch Get Asset Property Value History Error Info Structure
  property_count: 2
  slug: iot-sitewise-batch-get-asset-property-value-history-error-info-structure
- name: Iot Sitewise Batch Get Asset Property Value History Request Structure
  property_count: 3
  slug: iot-sitewise-batch-get-asset-property-value-history-request-structure
- name: Iot Sitewise Batch Get Asset Property Value History Response Structure
  property_count: 4
  slug: iot-sitewise-batch-get-asset-property-value-history-response-structure
- name: Iot Sitewise Batch Get Asset Property Value History Skipped Entries Structure
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-value-history-skipped-entries-structure
- name: Iot Sitewise Batch Get Asset Property Value History Skipped Entry Structure
  property_count: 3
  slug: iot-sitewise-batch-get-asset-property-value-history-skipped-entry-structure
- name: Iot Sitewise Batch Get Asset Property Value History Success Entries Structure
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-value-history-success-entries-structure
- name: Iot Sitewise Batch Get Asset Property Value History Success Entry Structure
  property_count: 2
  slug: iot-sitewise-batch-get-asset-property-value-history-success-entry-structure
- name: Iot Sitewise Batch Get Asset Property Value Request Structure
  property_count: 2
  slug: iot-sitewise-batch-get-asset-property-value-request-structure
- name: Iot Sitewise Batch Get Asset Property Value Response Structure
  property_count: 4
  slug: iot-sitewise-batch-get-asset-property-value-response-structure
- name: Iot Sitewise Batch Get Asset Property Value Skipped Entries Structure
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-value-skipped-entries-structure
- name: Iot Sitewise Batch Get Asset Property Value Skipped Entry Structure
  property_count: 3
  slug: iot-sitewise-batch-get-asset-property-value-skipped-entry-structure
- name: Iot Sitewise Batch Get Asset Property Value Success Entries Structure
  property_count: 0
  slug: iot-sitewise-batch-get-asset-property-value-success-entries-structure
- name: Iot Sitewise Batch Get Asset Property Value Success Entry Structure
  property_count: 2
  slug: iot-sitewise-batch-get-asset-property-value-success-entry-structure
- name: Iot Sitewise Batch Put Asset Property Error Entries Structure
  property_count: 0
  slug: iot-sitewise-batch-put-asset-property-error-entries-structure
- name: Iot Sitewise Batch Put Asset Property Error Entry Structure
  property_count: 2
  slug: iot-sitewise-batch-put-asset-property-error-entry-structure
- name: Iot Sitewise Batch Put Asset Property Error Structure
  property_count: 3
  slug: iot-sitewise-batch-put-asset-property-error-structure
- name: Iot Sitewise Batch Put Asset Property Errors Structure
  property_count: 0
  slug: iot-sitewise-batch-put-asset-property-errors-structure
- name: Iot Sitewise Batch Put Asset Property Value Error Code Structure
  property_count: 0
  slug: iot-sitewise-batch-put-asset-property-value-error-code-structure
- name: Iot Sitewise Batch Put Asset Property Value Request Structure
  property_count: 1
  slug: iot-sitewise-batch-put-asset-property-value-request-structure
- name: Iot Sitewise Batch Put Asset Property Value Response Structure
  property_count: 1
  slug: iot-sitewise-batch-put-asset-property-value-response-structure
- name: Iot Sitewise Capability Sync Status Structure
  property_count: 0
  slug: iot-sitewise-capability-sync-status-structure
- name: Iot Sitewise Column Name Structure
  property_count: 0
  slug: iot-sitewise-column-name-structure
- name: Iot Sitewise Column Names Structure
  property_count: 0
  slug: iot-sitewise-column-names-structure
- name: Iot Sitewise Composite Model Property Structure
  property_count: 4
  slug: iot-sitewise-composite-model-property-structure
- name: Iot Sitewise Compute Location Structure
  property_count: 0
  slug: iot-sitewise-compute-location-structure
- name: Iot Sitewise Create Access Policy Response Structure
  property_count: 2
  slug: iot-sitewise-create-access-policy-response-structure
- name: Iot Sitewise Create Asset Model Response Structure
  property_count: 3
  slug: iot-sitewise-create-asset-model-response-structure
- name: Iot Sitewise Create Asset Response Structure
  property_count: 3
  slug: iot-sitewise-create-asset-response-structure
- name: Iot Sitewise Create Bulk Import Job Response Structure
  property_count: 3
  slug: iot-sitewise-create-bulk-import-job-response-structure
- name: Iot Sitewise Create Dashboard Response Structure
  property_count: 2
  slug: iot-sitewise-create-dashboard-response-structure
- name: Iot Sitewise Create Gateway Response Structure
  property_count: 2
  slug: iot-sitewise-create-gateway-response-structure
- name: Iot Sitewise Create Portal Response Structure
  property_count: 5
  slug: iot-sitewise-create-portal-response-structure
- name: Iot Sitewise Create Project Response Structure
  property_count: 2
  slug: iot-sitewise-create-project-response-structure
- name: Iot Sitewise Customer Managed S3 Storage Structure
  property_count: 2
  slug: iot-sitewise-customer-managed-s3-storage-structure
- name: Iot Sitewise Delete Access Policy Response Structure
  property_count: 0
  slug: iot-sitewise-delete-access-policy-response-structure
- name: Iot Sitewise Delete Asset Model Response Structure
  property_count: 1
  slug: iot-sitewise-delete-asset-model-response-structure
- name: Iot Sitewise Delete Asset Response Structure
  property_count: 1
  slug: iot-sitewise-delete-asset-response-structure
- name: Iot Sitewise Delete Dashboard Response Structure
  property_count: 0
  slug: iot-sitewise-delete-dashboard-response-structure
- name: Iot Sitewise Delete Portal Response Structure
  property_count: 1
  slug: iot-sitewise-delete-portal-response-structure
- name: Iot Sitewise Delete Project Response Structure
  property_count: 0
  slug: iot-sitewise-delete-project-response-structure
- name: Iot Sitewise Describe Access Policy Response Structure
  property_count: 7
  slug: iot-sitewise-describe-access-policy-response-structure
- name: Iot Sitewise Describe Asset Model Response Structure
  property_count: 10
  slug: iot-sitewise-describe-asset-model-response-structure
- name: Iot Sitewise Describe Asset Property Response Structure
  property_count: 5
  slug: iot-sitewise-describe-asset-property-response-structure
- name: Iot Sitewise Describe Asset Response Structure
  property_count: 11
  slug: iot-sitewise-describe-asset-response-structure
- name: Iot Sitewise Describe Bulk Import Job Response Structure
  property_count: 9
  slug: iot-sitewise-describe-bulk-import-job-response-structure
- name: Iot Sitewise Describe Dashboard Response Structure
  property_count: 8
  slug: iot-sitewise-describe-dashboard-response-structure
- name: Iot Sitewise Describe Default Encryption Configuration Response Structure
  property_count: 3
  slug: iot-sitewise-describe-default-encryption-configuration-response-structure
- name: Iot Sitewise Describe Gateway Capability Configuration Response Structure
  property_count: 4
  slug: iot-sitewise-describe-gateway-capability-configuration-response-structure
- name: Iot Sitewise Describe Gateway Response Structure
  property_count: 7
  slug: iot-sitewise-describe-gateway-response-structure
- name: Iot Sitewise Describe Logging Options Response Structure
  property_count: 1
  slug: iot-sitewise-describe-logging-options-response-structure
- name: Iot Sitewise Describe Portal Response Structure
  property_count: 15
  slug: iot-sitewise-describe-portal-response-structure
- name: Iot Sitewise Describe Project Response Structure
  property_count: 7
  slug: iot-sitewise-describe-project-response-structure
- name: Iot Sitewise Describe Storage Configuration Response Structure
  property_count: 6
  slug: iot-sitewise-describe-storage-configuration-response-structure
- name: Iot Sitewise Describe Time Series Response Structure
  property_count: 9
  slug: iot-sitewise-describe-time-series-response-structure
- name: Iot Sitewise Error Code Structure
  property_count: 0
  slug: iot-sitewise-error-code-structure
- name: Iot Sitewise Error Details Structure
  property_count: 3
  slug: iot-sitewise-error-details-structure
- name: Iot Sitewise File Format Structure
  property_count: 1
  slug: iot-sitewise-file-format-structure
- name: Iot Sitewise File Structure
  property_count: 3
  slug: iot-sitewise-file-structure
- name: Iot Sitewise Get Asset Property Aggregates Response Structure
  property_count: 2
  slug: iot-sitewise-get-asset-property-aggregates-response-structure
- name: Iot Sitewise Get Asset Property Value History Response Structure
  property_count: 2
  slug: iot-sitewise-get-asset-property-value-history-response-structure
- name: Iot Sitewise Get Asset Property Value Response Structure
  property_count: 1
  slug: iot-sitewise-get-asset-property-value-response-structure
- name: Iot Sitewise Get Interpolated Asset Property Values Response Structure
  property_count: 2
  slug: iot-sitewise-get-interpolated-asset-property-values-response-structure
- name: Iot Sitewise Greengrass Structure
  property_count: 1
  slug: iot-sitewise-greengrass-structure
- name: Iot Sitewise Greengrass V2 Structure
  property_count: 1
  slug: iot-sitewise-greengrass-v2-structure
- name: Iot Sitewise Group Identity Structure
  property_count: 1
  slug: iot-sitewise-group-identity-structure
- name: Iot Sitewise I A M Role Identity Structure
  property_count: 1
  slug: iot-sitewise-i-a-m-role-identity-structure
- name: Iot Sitewise I A M User Identity Structure
  property_count: 1
  slug: iot-sitewise-i-a-m-user-identity-structure
- name: Iot Sitewise I Ds Structure
  property_count: 0
  slug: iot-sitewise-i-ds-structure
- name: Iot Sitewise Identity Structure
  property_count: 4
  slug: iot-sitewise-identity-structure
- name: Iot Sitewise Image File Structure
  property_count: 2
  slug: iot-sitewise-image-file-structure
- name: Iot Sitewise Image File Type Structure
  property_count: 0
  slug: iot-sitewise-image-file-type-structure
- name: Iot Sitewise List Access Policies Response Structure
  property_count: 2
  slug: iot-sitewise-list-access-policies-response-structure
- name: Iot Sitewise List Asset Model Properties Response Structure
  property_count: 2
  slug: iot-sitewise-list-asset-model-properties-response-structure
- name: Iot Sitewise List Asset Models Response Structure
  property_count: 2
  slug: iot-sitewise-list-asset-models-response-structure
- name: Iot Sitewise List Asset Properties Response Structure
  property_count: 2
  slug: iot-sitewise-list-asset-properties-response-structure
- name: Iot Sitewise List Asset Relationships Response Structure
  property_count: 2
  slug: iot-sitewise-list-asset-relationships-response-structure
- name: Iot Sitewise List Assets Response Structure
  property_count: 2
  slug: iot-sitewise-list-assets-response-structure
- name: Iot Sitewise List Associated Assets Response Structure
  property_count: 2
  slug: iot-sitewise-list-associated-assets-response-structure
- name: Iot Sitewise List Bulk Import Jobs Response Structure
  property_count: 2
  slug: iot-sitewise-list-bulk-import-jobs-response-structure
- name: Iot Sitewise List Dashboards Response Structure
  property_count: 2
  slug: iot-sitewise-list-dashboards-response-structure
- name: Iot Sitewise List Gateways Response Structure
  property_count: 2
  slug: iot-sitewise-list-gateways-response-structure
- name: Iot Sitewise List Portals Response Structure
  property_count: 2
  slug: iot-sitewise-list-portals-response-structure
- name: Iot Sitewise List Project Assets Response Structure
  property_count: 2
  slug: iot-sitewise-list-project-assets-response-structure
- name: Iot Sitewise List Projects Response Structure
  property_count: 2
  slug: iot-sitewise-list-projects-response-structure
- name: Iot Sitewise List Tags For Resource Response Structure
  property_count: 1
  slug: iot-sitewise-list-tags-for-resource-response-structure
- name: Iot Sitewise List Time Series Response Structure
  property_count: 2
  slug: iot-sitewise-list-time-series-response-structure
- name: Iot Sitewise Logging Level Structure
  property_count: 0
  slug: iot-sitewise-logging-level-structure
- name: Iot Sitewise Permission Structure
  property_count: 0
  slug: iot-sitewise-permission-structure
- name: Iot Sitewise Portal Resource Structure
  property_count: 1
  slug: iot-sitewise-portal-resource-structure
- name: Iot Sitewise Project Resource Structure
  property_count: 1
  slug: iot-sitewise-project-resource-structure
- name: Iot Sitewise Property Data Type Structure
  property_count: 0
  slug: iot-sitewise-property-data-type-structure
- name: Iot Sitewise Property Notification Structure
  property_count: 2
  slug: iot-sitewise-property-notification-structure
- name: Iot Sitewise Property Structure
  property_count: 7
  slug: iot-sitewise-property-structure
- name: Iot Sitewise Property Type Structure
  property_count: 4
  slug: iot-sitewise-property-type-structure
- name: Iot Sitewise Put Asset Property Value Entries Structure
  property_count: 0
  slug: iot-sitewise-put-asset-property-value-entries-structure
- name: Iot Sitewise Put Asset Property Value Entry Structure
  property_count: 5
  slug: iot-sitewise-put-asset-property-value-entry-structure
- name: Iot Sitewise Put Default Encryption Configuration Response Structure
  property_count: 3
  slug: iot-sitewise-put-default-encryption-configuration-response-structure
- name: Iot Sitewise Put Logging Options Response Structure
  property_count: 0
  slug: iot-sitewise-put-logging-options-response-structure
- name: Iot Sitewise Put Storage Configuration Response Structure
  property_count: 5
  slug: iot-sitewise-put-storage-configuration-response-structure
- name: Iot Sitewise Qualities Structure
  property_count: 0
  slug: iot-sitewise-qualities-structure
- name: Iot Sitewise Quality Structure
  property_count: 0
  slug: iot-sitewise-quality-structure
- name: Iot Sitewise Resource Structure
  property_count: 2
  slug: iot-sitewise-resource-structure
- name: Iot Sitewise Tag Resource Response Structure
  property_count: 0
  slug: iot-sitewise-tag-resource-response-structure
- name: Iot Sitewise Time In Nanos Structure
  property_count: 2
  slug: iot-sitewise-time-in-nanos-structure
- name: Iot Sitewise Time Ordering Structure
  property_count: 0
  slug: iot-sitewise-time-ordering-structure
- name: Iot Sitewise Timestamps Structure
  property_count: 0
  slug: iot-sitewise-timestamps-structure
- name: Iot Sitewise Untag Resource Response Structure
  property_count: 0
  slug: iot-sitewise-untag-resource-response-structure
- name: Iot Sitewise Update Access Policy Response Structure
  property_count: 0
  slug: iot-sitewise-update-access-policy-response-structure
- name: Iot Sitewise Update Asset Model Response Structure
  property_count: 1
  slug: iot-sitewise-update-asset-model-response-structure
- name: Iot Sitewise Update Asset Response Structure
  property_count: 1
  slug: iot-sitewise-update-asset-response-structure
- name: Iot Sitewise Update Dashboard Response Structure
  property_count: 0
  slug: iot-sitewise-update-dashboard-response-structure
- name: Iot Sitewise Update Gateway Capability Configuration Response Structure
  property_count: 2
  slug: iot-sitewise-update-gateway-capability-configuration-response-structure
- name: Iot Sitewise Update Portal Response Structure
  property_count: 1
  slug: iot-sitewise-update-portal-response-structure
- name: Iot Sitewise Update Project Response Structure
  property_count: 0
  slug: iot-sitewise-update-project-response-structure
- name: Iot Sitewise User Identity Structure
  property_count: 1
  slug: iot-sitewise-user-identity-structure
- name: Iot Sitewise Variant Structure
  property_count: 4
  slug: iot-sitewise-variant-structure
jsonld:
- class_count: 102
  name: Amazon Iot Sitewise Context
  property_count: 196
  slug: amazon-iot-sitewise-context
layout: provider
mcp_servers:
- description: MCP server; 73 tools listed.
  name: AWS IoT SiteWise MCP Server
  slug: aws-iot-sitewise-mcp-server
modified: '2026-05-19'
name: Amazon IoT SiteWise
nav: Providers
network: true
overview: 'Amazon IoT SiteWise is listed with 30 APIs on the [APIs.io](https://apis.io/) network, including Access Policies API, Asset Models API, Assets API, and 27 more. Tagged areas include Amazon Web Services, Asset Management, Industrial IoT, IoT, and Time Series Data.


  The Amazon IoT SiteWise catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon IoT SiteWise''s developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, documentation, support, and 49 more developer resources.'
plans:
- name: Amazon IoT SiteWise Plans Pricing
  plan_count: 9
  slug: amazon-iot-sitewise-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 15
  name: Amazon IoT SiteWise Rate Limits
  slug: amazon-iot-sitewise-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon IoT SiteWise — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-iot-sitewise-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon IoT SiteWise API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: amazon-iot-sitewise-rules
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Amazon IoT SiteWise API Rules
  rule_count: 20
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 10
  slug: amazon-iot-sitewise-spectral-rules
score:
  band: exemplar
  composite: 81.6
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
    base: 77.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 81.61
  coverage:
    artifact_dirs: 47
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 85.2
    developer_ergonomics: 73.3
    discoverability: 88.3
    operational_transparency: 78.6
  previous_composite: 81.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 30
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
screenshot: https://apis.io/screenshots/amazon-iot-sitewise/amazon-iot-sitewise-2026-06-20T171713.png
security:
- kind: authentication
  name: Amazon IoT SiteWise Authentication
  slug: amazon-iot-sitewise-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon IoT SiteWise Domain Security
  slug: amazon-iot-sitewise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon IoT SiteWise Vulnerability Disclosure
  slug: amazon-iot-sitewise-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon IoT SiteWise Trust Center
  slug: amazon-iot-sitewise-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-iot-sitewise
tags:
- Amazon Web Services
- Asset Management
- Industrial IoT
- IoT
- Time Series Data
use_cases:
- description: Track OEE and equipment health across multiple manufacturing facilities.
  name: Equipment Performance Monitoring
- description: Monitor and optimize energy consumption across industrial sites.
  name: Energy Management
- description: Analyze production line data to identify bottlenecks and inefficiencies.
  name: Process Optimization
website: https://aws.amazon.com/iot-sitewise/
---
