---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: quarter
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 132
  human_in_the_loop: 5
  name: Bigeye Agentic Access
  operation_count: 263
  slug: bigeye-agentic-access
  summary_line: 263 operations · 132 acting · 5 human-in-the-loop
api_count: 3
apis:
- description: The Bigeye MCP Gateway is a hosted Model Context Protocol server at https://mcpgateway.bigeye.com/mcp that exposes 56 tools over the Bigeye platform for AI assistants and agents — listing and triaging
  name: Bigeye MCP Gateway
  slug: bigeye-mcp-gateway
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The AgentService API from Bigeye — 5 operation(s) for agentservice.
  name: Bigeye Agent Service API
  phrasing_intents:
  - id: AgentService_GetBigeyePublicKey
    intent: Get the public key for the Bigeye agent
    question: What public key should my company's agent use to send messages to Bigeye?
  - id: AgentService_GetCompanyPublicKey
    intent: Get the public key Bigeye holds for my company
    question: What public key does Bigeye currently have for my company's agent?
  - id: AgentService_SetCompanyPublicKey
    intent: Set the agent public key for encryption
    question: How does Bigeye encrypt messages to my company's agent?
  - id: AgentService_PingAgents
    intent: Ping all agent sources for health
    question: Are all my agent sources up right now?
  - id: AgentService_RetrieveAgentHealth
    intent: Get the latest health status of agent sources
    question: What is the latest health status of my agent sources?
  - id: AgentService_ValidateAgentForSource
    intent: Validate an agent for a source
    question: Is my agent working for a specific data source?
  phrasing_ops: 6
  slug: bigeye-agentservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The CatalogRebuildsService API from Bigeye — 3 operation(s) for catalogrebuildsservice.
  name: Bigeye Catalog Rebuilds Service API
  phrasing_intents:
  - id: CatalogRebuildsService_UpdateSchema
    intent: Queue a catalog rebuild for a schema
    question: How do I trigger a metadata catalog rebuild for a schema?
  - id: CatalogRebuildsService_UpdateSource
    intent: Queue a catalog rebuild for a source
    question: How do I rebuild the metadata catalog for a source?
  - id: CatalogRebuildsService_UpdateTable
    intent: Queue a catalog rebuild for a table
    question: How do I rebuild the metadata catalog for a single table?
  phrasing_ops: 3
  slug: bigeye-catalogrebuildsservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The ClassifierService API from Bigeye — 6 operation(s) for classifierservice.
  name: Bigeye Classifier Service API
  phrasing_intents:
  - id: ClassifierService_CreateClassifier
    intent: Create a data sensitivity classifier
    question: How do I create a new classifier to detect sensitive data?
  - id: ClassifierService_FetchClassifiers
    intent: List classifiers
    question: Which classifiers exist in my workspace?
  - id: ClassifierService_DeleteClassifier
    intent: Delete a sensitivity classifier
    question: How do I delete a sensitivity classifier I created?
  - id: ClassifierService_GetClassifier
    intent: Get a classifier
    question: What detector and sensitivity does one classifier use?
  - id: ClassifierService_UpdateClassifier
    intent: Update a classifier
    question: Can I change the detector on an existing classifier?
  - id: ClassifierService_GetMachineLearningDetectors
    intent: List available machine learning detectors
    question: What machine learning detectors can I use for classifiers?
  - id: ClassifierService_ResetClassifier
    intent: Reset a classifier to default
    question: How do I restore a Bigeye-provided classifier to its default state?
  - id: ClassifierService_TestDetector
    intent: Test a detector against a sample value
    question: How do I test a detector on a sample value before using it?
  phrasing_ops: 8
  slug: bigeye-classifierservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The CollectionService API from Bigeye — 4 operation(s) for collectionservice.
  name: Bigeye Collection Service API
  phrasing_intents:
  - id: CollectionService_DeleteCollection
    intent: Delete an observability collection
    question: How do I delete an expensive observability collection?
  - id: CollectionService_GetCollection
    intent: Get one collection
    question: How do I look up a single collection by ID?
  - id: CollectionService_EditCollection
    intent: Edit a collection
    question: Can I change the notification channels on an existing collection?
  - id: CollectionService_GetCollectionInfo
    intent: Get information about one collection
    question: What is the current state of a single collection?
  - id: CollectionService_GetCollectionInfos
    intent: Get information about many collections
    question: Can I get the info for all collections in a workspace at once?
  - id: CollectionService_GetCollections
    intent: List collections
    question: Which collections exist in a workspace?
  - id: CollectionService_CreateCollection
    intent: Create a collection
    question: How do I create a new collection of metrics?
  phrasing_ops: 7
  slug: bigeye-collectionservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The CollectionV2Service API from Bigeye — 3 operation(s) for collectionv2service.
  name: Bigeye Collection V2 Service API
  phrasing_intents:
  - id: CollectionV2Service_FetchCollectionInfosV2
    intent: List collection info pages
    question: How do I page through all collection information?
  - id: CollectionV2Service_GetCollectionInfoV2
    intent: Get one collection's info
    question: What is the configuration of a single collection?
  - id: CollectionV2Service_GetCollectionInfosV2
    intent: List all collections in a workspace
    question: Which collections exist in my workspace?
  phrasing_ops: 3
  slug: bigeye-collectionv2service-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The ColumnService API from Bigeye — 3 operation(s) for columnservice.
  name: Bigeye Column Service API
  phrasing_intents:
  - id: ColumnService_GetColumnApplicableMetricTypes
    intent: List metric types a column can be used in
    question: Which metric types can a column be used in?
  - id: ColumnService_GetColumns
    intent: Fetch columns by ID or search
    question: How do I fetch several columns by ID?
  - id: ColumnService_GetSpecifiedColumns
    intent: Get columns in a table
    question: Which columns are in a given table?
  phrasing_ops: 3
  slug: bigeye-columnservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The CompanyService API from Bigeye — 1 operation(s) for companyservice.
  name: Bigeye Company Service API
  phrasing_intents:
  - id: CompanyService_UpdateCompany
    intent: Update a company's details
    question: How do I rename a company in BigEye?
  phrasing_ops: 1
  slug: bigeye-companyservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The ComparisonTableService API from Bigeye — 6 operation(s) for comparisontableservice.
  name: Bigeye Comparison Table Service API
  phrasing_intents:
  - id: ComparisonTableService_CreateComparisonTable
    intent: Create a comparison table
    question: How do I set up a comparison table to compare metrics across dimensions?
  - id: ComparisonTableService_DeleteComparisonTable
    intent: Delete a comparison table
    question: How do I delete a comparison table I no longer use?
  - id: ComparisonTableService_GetComparisonTable
    intent: Get a comparison table's configuration
    question: What metrics and dimensions does a comparison table include?
  - id: ComparisonTableService_GetComparisonTableInfos
    intent: List comparison tables
    question: Which comparison tables exist in my workspace?
  - id: ComparisonTableService_GetDeltaApplicableMetricTypes
    intent: List metrics usable in comparison tables
    question: Which metric types can be used in a comparison table?
  - id: ComparisonTableService_GetTableComparisonMetricGroupInfo
    intent: Get groups of a comparison metric
    question: How are the groups of a comparison metric structured?
  - id: ComparisonTableService_RunComparisonTable
    intent: Run a comparison table
    question: How do I compute the values of a comparison table?
  phrasing_ops: 7
  slug: bigeye-comparisontableservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The ConfigService API from Bigeye — 2 operation(s) for configservice.
  name: Bigeye Config Service API
  phrasing_intents:
  - id: ConfigService_GetConfigs
    intent: Fetch the configuration
    question: What configuration is currently loaded?
  - id: ConfigService_UpdateConfigs
    intent: Update the configuration
    question: How do I change the configuration?
  phrasing_ops: 2
  slug: bigeye-configservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The CustomRuleService API from Bigeye — 8 operation(s) for customruleservice.
  name: Bigeye Custom Rule Service API
  phrasing_intents:
  - id: CustomRuleService_CreateCustomRule
    intent: Create a custom rule
    question: How do I define a custom rule for data quality monitoring?
  - id: CustomRuleService_DeleteCustomRule
    intent: Delete a custom rule
    question: How do I delete a custom rule I no longer need?
  - id: CustomRuleService_GetCustomRule
    intent: Get a custom rule
    question: What SQL does a particular custom rule run?
  - id: CustomRuleService_GetCustomRuleRevisions
    intent: List revisions of a custom rule
    question: Can I see the change history of a custom rule?
  - id: CustomRuleService_GetCustomRules
    intent: Search custom rules
    question: Which custom rules exist for a column or table?
  - id: CustomRuleService_GetCustomRulesForCollection
    intent: List custom rules in a collection
    question: What custom rules are in a given collection?
  - id: CustomRuleService_GetCustomRulesForWarehouse
    intent: List custom rules in a warehouse
    question: Which custom rules are defined for a warehouse?
  - id: CustomRuleService_RunCustomRule
    intent: Run a custom rule
    question: How do I test a custom rule on a table right now?
  phrasing_ops: 9
  slug: bigeye-customruleservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The DashboardService API from Bigeye — 2 operation(s) for dashboardservice.
  name: Bigeye Dashboard Service API
  phrasing_intents:
  - id: DashboardService_GetDashboardDataRefreshInfo
    intent: Get when dashboard data series were last updated
    question: When was each dashboard data series last refreshed?
  - id: DashboardService_GetDashboardDataSeries
    intent: Get dashboard data series for types
    question: What values are plotted on my dashboard for each type?
  phrasing_ops: 2
  slug: bigeye-dashboardservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The DataClassCategoryService API from Bigeye — 1 operation(s) for dataclasscategoryservice.
  name: Bigeye Data Class Category Service API
  phrasing_intents:
  - id: DataClassCategoryService_FetchDataClassCategories
    intent: List data class categories
    question: What data class categories are defined in my data sensitivity workspace?
  phrasing_ops: 1
  slug: bigeye-dataclasscategoryservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The DataClassService API from Bigeye — 4 operation(s) for dataclassservice.
  name: Bigeye Data Class Service API
  phrasing_intents:
  - id: DataClassService_CreateDataClass
    intent: Create a data class
    question: How do I create a new data class for a dataset?
  - id: DataClassService_FetchDataClasses
    intent: List data classes
    question: Which data classes exist in a workspace?
  - id: DataClassService_DeleteDataClass
    intent: Delete a data class
    question: How do I delete a data class I no longer use?
  - id: DataClassService_GetDataClass
    intent: Get a data class
    question: What sensitivity and color does a data class have?
  - id: DataClassService_UpdateDataClass
    intent: Update a data class
    question: How do I change the sensitivity of an existing data class?
  - id: DataClassService_ResetDataClass
    intent: Reset a built-in data class
    question: How do I restore a Bigeye-provided data class to its defaults?
  phrasing_ops: 6
  slug: bigeye-dataclassservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The DeltaService API from Bigeye — 5 operation(s) for deltaservice.
  name: Bigeye Delta Service API
  phrasing_intents:
  - id: DeltaService_BulkOperationDeltas
    intent: Edit or delete many deltas at once
    question: How do I update or delete several deltas in one request?
  - id: DeltaService_CreateDelta
    intent: Create a delta
    question: How do I create a new delta to compare tables?
  - id: DeltaService_EditDelta
    intent: Update a delta
    question: How do I change an existing delta's definition?
  - id: DeltaService_FetchDeltas
    intent: List deltas with filters
    question: Which deltas exist in my workspace?
  - id: DeltaService_DeleteDelta
    intent: Delete a delta by ID
    question: How do I delete a delta I no longer need?
  - id: DeltaService_GetDelta
    intent: Get a delta by ID
    question: What is the definition of one delta?
  - id: DeltaService_RunDelta
    intent: Run a delta by ID
    question: How do I trigger a delta to run now?
  phrasing_ops: 7
  slug: bigeye-deltaservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The DimensionService API from Bigeye — 5 operation(s) for dimensionservice.
  name: Bigeye Dimension Service API
  phrasing_intents:
  - id: DimensionService_BulkUpdateDimensions
    intent: Update several dimensions at once
    question: How do I update many dimensions in one request?
  - id: DimensionService_DeleteDimension
    intent: Delete a dimension
    question: How do I delete a dimension I no longer use?
  - id: DimensionService_UpdateDimension
    intent: Update a dimension
    question: How do I rename or edit one dimension?
  - id: DimensionService_GetDimension
    intent: Get a dimension
    question: What are the details of one dimension?
  - id: DimensionService_GetDimensions
    intent: List all dimensions
    question: Which dimensions are defined in my observability setup?
  - id: DimensionService_CreateDimension
    intent: Create a dimension
    question: How do I define a new dimension for my metrics?
  - id: DimensionService_SetStatDimension
    intent: Assign a statistic to a dimension
    question: How do I set an average or count statistic on a dimension?
  phrasing_ops: 7
  slug: bigeye-dimensionservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The FavoriteService API from Bigeye — 4 operation(s) for favoriteservice.
  name: Bigeye Favorite Service API
  phrasing_intents:
  - id: FavoriteService_BulkFavorite
    intent: Mark several entities as favorites
    question: How do I favorite a batch of dashboards or tables at once?
  - id: FavoriteService_BulkUnfavorite
    intent: Remove several entities from favorites
    question: How do I unfavorite many items in one request?
  - id: FavoriteService_GetFavorites
    intent: List my favorite entities
    question: What dashboards and tables have I favorited?
  - id: FavoriteService_Favorite
    intent: Mark an entity as a favorite
    question: How do I favorite a single dashboard or table?
  - id: FavoriteService_Unfavorite
    intent: Remove an entity from favorites
    question: How do I unfavorite a single item?
  phrasing_ops: 5
  slug: bigeye-favoriteservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The GroupService API from Bigeye — 4 operation(s) for groupservice.
  name: Bigeye Group Service API
  phrasing_intents:
  - id: GroupService_BulkChangeGroupGrants
    intent: Change a group's workspace access
    question: How do I give a group access to several workspaces at once?
  - id: GroupService_BulkChangeGroupUsers
    intent: Add or remove users from a group
    question: How do I add several users to a group in one request?
  - id: GroupService_GetAllGroups
    intent: List all groups
    question: Which groups exist in the organization?
  - id: GroupService_CreateGroup
    intent: Create a group
    question: How do I create a new group for a set of users?
  - id: GroupService_DeleteGroup
    intent: Delete a group
    question: How do I delete a group?
  - id: GroupService_GetGroup
    intent: Get a group
    question: What are the details of one group?
  - id: GroupService_UpdateGroup
    intent: Update a group
    question: How do I rename a group or change its IDP groups?
  phrasing_ops: 7
  slug: bigeye-groupservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The IntegrationService API from Bigeye — 7 operation(s) for integrationservice.
  name: Bigeye Integration Service API
  phrasing_intents:
  - id: IntegrationService_GetDbtJob
    intent: Get a dbt job
    question: What does a single dbt job record contain?
  - id: IntegrationService_GetDbtJobRunResponse
    intent: Get a dbt job run
    question: What happened when a particular dbt job ran?
  - id: IntegrationService_GetDbtJobsForProject
    intent: List a dbt project's jobs
    question: Which dbt jobs belong to a project?
  - id: IntegrationService_GetDbtProject
    intent: Get a dbt project
    question: What are the details of one dbt project?
  - id: IntegrationService_GetEntitiesForIntegration
    intent: List entities exposed by an integration
    question: Which data entities does an integration expose?
  - id: IntegrationService_DeleteIntegration
    intent: Delete an integration
    question: Can I remove an integration I no longer use?
  - id: IntegrationService_GetIntegration
    intent: Get an integration
    question: What are the settings of a single integration?
  - id: IntegrationService_UpdateIntegration
    intent: Update an integration
    question: Can I change the API base URI of an existing integration?
  phrasing_ops: 10
  slug: bigeye-integrationservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The IssueService API from Bigeye — 5 operation(s) for issueservice.
  name: Bigeye Issue Service API
  phrasing_intents:
  - id: IssueService_BatchUpdateIssues
    intent: Update several issues at once
    question: How do I close or resolve many issues in one call?
  - id: IssueService_BulkUpdateIssues
    intent: Update issues matching a filter
    question: Can I reassign all issues assigned to a given user?
  - id: IssueService_GetIssue
    intent: Get one issue
    question: What is the status of a specific issue?
  - id: IssueService_UpdateIssue
    intent: Update an issue
    question: How do I change the status of one issue?
  - id: IssueService_GetIssues
    intent: List issues
    question: Which issues are assigned to a particular user?
  - id: IssueService_GetTableIssues
    intent: Summarize issues by table
    question: How many issues are open per table?
  phrasing_ops: 6
  slug: bigeye-issueservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The JoinService API from Bigeye — 3 operation(s) for joinservice.
  name: Bigeye Join Service API
  phrasing_intents:
  - id: JoinService_CreateJoin
    intent: Create a column join
    question: How do I join two columns together in BigEye?
  - id: JoinService_DeleteJoin
    intent: Delete a column join
    question: How do I delete a column join?
  - id: JoinService_GetJoin
    intent: Get a column join
    question: What key columns and filters does a column join use?
  - id: JoinService_UpdateJoin
    intent: Update a column join
    question: Can I change the key columns of an existing column join?
  - id: JoinService_GetJoins
    intent: Search column joins
    question: Which column joins exist in a schema?
  phrasing_ops: 5
  slug: bigeye-joinservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The LineageService API from Bigeye — 8 operation(s) for lineageservice.
  name: Bigeye Lineage Service API
  phrasing_intents:
  - id: LineageService_CreateDataNode
    intent: Create a custom lineage node
    question: How do I add a custom node to my data lineage graph?
  - id: LineageService_CreateLineageRelationship
    intent: Connect two nodes with a lineage edge
    question: How do I record that one data node feeds into another?
  - id: LineageService_DeleteDataNode
    intent: Delete a lineage node
    question: How do I remove a node from my data lineage?
  - id: LineageService_GetDataNode
    intent: Get a lineage node
    question: What type and name does a given lineage node have?
  - id: LineageService_GetDownstreamDataNodes
    intent: List nodes a node feeds into
    question: Which nodes does a given node feed into?
  - id: LineageService_DeleteLineageRelationship
    intent: Delete a lineage edge
    question: How do I remove a connection between two nodes?
  - id: LineageService_GetLineageRelationship
    intent: Get a lineage edge
    question: What does a specific lineage edge connect?
  - id: LineageService_DeleteLineageRelationshipsForNode
    intent: Delete all edges for a node
    question: How do I disconnect a node from everything?
  phrasing_ops: 11
  slug: bigeye-lineageservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The LineageV2Service API from Bigeye — 7 operation(s) for lineagev2service.
  name: Bigeye Lineage V2 Service API
  phrasing_intents:
  - id: LineageV2Service_BulkCreateCustomLineageNodes
    intent: Bulk create custom lineage nodes
    question: How do I add many custom nodes to a lineage graph at once?
  - id: LineageV2Service_BulkCreateLineageEdge
    intent: Bulk create custom lineage edges
    question: How do I connect many nodes with edges in one call?
  - id: LineageV2Service_CreateCustomLineageNode
    intent: Create a custom lineage node
    question: How do I add a custom node to a lineage graph?
  - id: LineageV2Service_CreateLineageEdge
    intent: Create an edge between two lineage nodes
    question: How do I connect an upstream node to a downstream node in lineage?
  - id: LineageV2Service_DeleteLineageEdge
    intent: Delete a lineage edge
    question: How do I remove an edge from a lineage graph?
  - id: LineageV2Service_GetLineageEdge
    intent: Get a lineage edge
    question: What upstream and downstream nodes does a lineage edge connect?
  - id: LineageV2Service_GetLineageGraphForNode
    intent: Get the lineage graph around a node
    question: Where does a given data node come from and go to?
  - id: LineageV2Service_DeleteLineageNode
    intent: Delete a lineage node
    question: How do I remove a custom node from a lineage graph?
  phrasing_ops: 9
  slug: bigeye-lineagev2service-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The MetricObservedColumnService API from Bigeye — 7 operation(s) for metricobservedcolumnservice.
  name: Bigeye Metric Observed Column Service API
  phrasing_intents:
  - id: MetricObservedColumnService_BackfillMetricObservedColumns
    intent: Backfill observed columns for a metric
    question: How do I recompute the observed columns on a metric for a date range?
  - id: MetricObservedColumnService_CreateMetricObservedColumn
    intent: Link a column to a metric as an observed column
    question: How do I mark a column as an observed column on a metric?
  - id: MetricObservedColumnService_DeleteMetricObservedColumn
    intent: Remove a column from a metric's observed columns
    question: How do I stop a column from being an observed column on a metric?
  - id: MetricObservedColumnService_GetMetricObservedColumnsBulk
    intent: List observed column links for columns or metrics
    question: Which columns are observed columns on a set of metrics?
  - id: MetricObservedColumnService_GetMetricObservedColumnsForColumn
    intent: List metrics that observe a column
    question: Which metrics observe a given column?
  - id: MetricObservedColumnService_GetMetricObservedColumnsForMetric
    intent: List a metric's observed columns
    question: Which columns are observed columns on a metric?
  - id: MetricObservedColumnService_GetSuggestedColumnsForMetric
    intent: Suggest columns to observe on a metric
    question: What columns does BigEye suggest observing on a metric?
  phrasing_ops: 7
  slug: bigeye-metricobservedcolumnservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The MetricService API from Bigeye — 20 operation(s) for metricservice.
  name: Bigeye Metric Service API
  phrasing_intents:
  - id: MetricService_BatchEditMetrics
    intent: Update several metrics at once
    question: How do I edit a batch of metrics in one request?
  - id: MetricService_BulkUpdateMetrics
    intent: Update many metrics in one request
    question: Can I bulk update metrics by a filter?
  - id: MetricService_BulkUpdatesDeltas
    intent: Update many delta metrics in one request
    question: Can I bulk edit delta metrics?
  - id: MetricService_GetDebugPreview
    intent: Preview sample rows for a metric
    question: Can I see sample rows a metric would return?
  - id: MetricService_GetDebugQueries
    intent: Get the queries a metric runs
    question: Which queries does a metric actually run?
  - id: MetricService_GetMetadataMetricNames
    intent: List metadata metric names
    question: What metadata metric names exist?
  - id: MetricService_DeleteMetric
    intent: Delete a metric
    question: Can I delete a metric?
  - id: MetricService_GetMetricConfiguration
    intent: Get a metric's configuration
    question: What is the configuration of a metric?
  phrasing_ops: 24
  slug: bigeye-metricservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The MetricTemplateService API from Bigeye — 3 operation(s) for metrictemplateservice.
  name: Bigeye Metric Template Service API
  phrasing_intents:
  - id: MetricTemplateService_CreateMetricTemplate
    intent: Create or update a metric template
    question: How do I define a reusable metric template for my dashboards?
  - id: MetricTemplateService_DeleteMetricTemplate
    intent: Delete a metric template
    question: How do I delete a metric template I no longer use?
  - id: MetricTemplateService_GetMetricTemplate
    intent: Get a metric template
    question: What does one metric template contain?
  - id: MetricTemplateService_GetMetricTemplates
    intent: List metric templates
    question: Which metric templates exist in my workspace?
  phrasing_ops: 4
  slug: bigeye-metrictemplateservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The NamedScheduleService API from Bigeye — 3 operation(s) for namedscheduleservice.
  name: Bigeye Named Schedule Service API
  phrasing_intents:
  - id: NamedScheduleService_DeleteNamedSchedule
    intent: Delete a named schedule
    question: How do I delete a named schedule?
  - id: NamedScheduleService_GetNamedSchedule
    intent: List named schedules
    question: Which named schedules exist in my workspace?
  - id: NamedScheduleService_CreateNamedSchedule
    intent: Create a named schedule
    question: How do I create a recurring schedule from a cron expression?
  - id: NamedScheduleService_GetNamedScheduleEntities
    intent: List entities using a schedule
    question: Which entities are scheduled by a given named schedule?
  phrasing_ops: 4
  slug: bigeye-namedscheduleservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The ObjectOwnerService API from Bigeye — 2 operation(s) for objectownerservice.
  name: Bigeye Object Owner Service API
  phrasing_intents:
  - id: ObjectOwnerService_DeleteObjectOwner
    intent: Remove an object owner
    question: How do I revoke ownership of an object?
  - id: ObjectOwnerService_GetObjectOwner
    intent: Get who owns an object
    question: Who is the owner of a given object?
  - id: ObjectOwnerService_SetObjectOwner
    intent: Set an object's owner
    question: How do I assign ownership of a table to a user?
  phrasing_ops: 3
  slug: bigeye-objectownerservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The RoleService API from Bigeye — 4 operation(s) for roleservice.
  name: Bigeye Role Service API
  phrasing_intents:
  - id: RoleService_GetAllRoles
    intent: List all roles
    question: What roles exist in the metadata service?
  - id: RoleService_CreateRole
    intent: Create a role
    question: How do I create a new role with permissions?
  - id: RoleService_DeleteRole
    intent: Delete a role
    question: How do I delete a role?
  - id: RoleService_GetRole
    intent: Get a role
    question: What permissions does a given role have?
  - id: RoleService_GetRoleAccessors
    intent: List who has a role
    question: Which users and groups have been granted a role?
  - id: RoleService_UpdateRole
    intent: Update a role
    question: How do I change the permissions of an existing role?
  phrasing_ops: 6
  slug: bigeye-roleservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The ScanJobService API from Bigeye — 12 operation(s) for scanjobservice.
  name: Bigeye Scan Job Service API
  phrasing_intents:
  - id: ScanJobService_CancelScanJob
    intent: Cancel a running scan job
    question: How do I stop a scan job that's still running?
  - id: ScanJobService_CreateScanJob
    intent: Create a scan job
    question: How do I start a new data sensitivity scan on a set of tables?
  - id: ScanJobService_FetchScanJobs
    intent: List scan jobs
    question: Which data sensitivity scan jobs exist in my workspace?
  - id: ScanJobService_GetAggregateFindings
    intent: Get aggregate findings for a scan job
    question: What are the total sensitive findings across all tables in a scan job?
  - id: ScanJobService_DeleteScanJob
    intent: Delete a scan job
    question: How do I delete a scan job I no longer need?
  - id: ScanJobService_GetScanJob
    intent: Get a scan job
    question: What tables and schedule does a particular scan job have?
  - id: ScanJobService_UpdateScanJob
    intent: Update a scan job
    question: How do I change the schedule of an existing scan job?
  - id: ScanJobService_GetScanJobStatus
    intent: Get a scan job's status
    question: Is my scan job still running or has it finished?
  phrasing_ops: 14
  slug: bigeye-scanjobservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The ScanRunService API from Bigeye — 2 operation(s) for scanrunservice.
  name: Bigeye Scan Run Service API
  phrasing_intents:
  - id: ScanRunService_FetchScanRuns
    intent: List scan runs across data sources
    question: Which scans ran across my data sources last week?
  - id: ScanRunService_GetScanRun
    intent: Get a scan run
    question: What happened in one specific scan run?
  phrasing_ops: 2
  slug: bigeye-scanrunservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The SchemaChangeService API from Bigeye — 1 operation(s) for schemachangeservice.
  name: Bigeye Schema Change Service API
  phrasing_intents:
  - id: SchemaChangeService_GetSchemaChanges
    intent: List schema changes for a table
    question: Which column changes happened on a table in my workspace?
  phrasing_ops: 1
  slug: bigeye-schemachangeservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The SchemaService API from Bigeye — 6 operation(s) for schemaservice.
  name: Bigeye Schema Service API
  phrasing_intents:
  - id: SchemaService_DeleteBigQueryRegionOverride
    intent: Remove a BigQuery schema region override
    question: How do I clear a manual region override on a BigQuery schema?
  - id: SchemaService_GetBigQueryRegion
    intent: Get the region of a BigQuery schema
    question: Which BigQuery region is a schema's dataset in?
  - id: SchemaService_SetBigQueryRegion
    intent: Set the region of a BigQuery schema
    question: How do I change the region a BigQuery schema is in?
  - id: SchemaService_GetDbtJobsForSchema
    intent: List dbt jobs for a schema
    question: Which dbt jobs are configured for a schema?
  - id: SchemaService_GetSchemaWorkflow
    intent: Get a schema's workflow
    question: What workflow is attached to a schema?
  - id: SchemaService_GetSchemaWorkflowStatus
    intent: Get a schema's workflow status
    question: Is the workflow for a schema currently running?
  - id: SchemaService_GetSchemas
    intent: List schemas in a workspace
    question: How do I list all the schemas in a workspace?
  - id: SchemaService_SearchSchemas
    intent: Search schemas by name or ID
    question: Can I search schemas by name in a warehouse?
  phrasing_ops: 8
  slug: bigeye-schemaservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The ServiceAccountApiKeyService API from Bigeye — 4 operation(s) for serviceaccountapikeyservice.
  name: Bigeye Service Account API Key Service API
  phrasing_intents:
  - id: ServiceAccountApiKeyService_CreateServiceAccountApiKey
    intent: Create a service account API key
    question: How do I generate a personal API key for a service account?
  - id: ServiceAccountApiKeyService_DeleteServiceAccountApiKey
    intent: Delete a service account API key
    question: How do I revoke a personal API key from a service account?
  - id: ServiceAccountApiKeyService_ListAllServiceAccountKeys
    intent: List all service account API keys
    question: Which personal API keys exist across all service accounts?
  - id: ServiceAccountApiKeyService_ListKeysForServiceAccount
    intent: List a service account's API keys
    question: What personal API keys does a particular service account hold?
  phrasing_ops: 4
  slug: bigeye-serviceaccountapikeyservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The SourceService API from Bigeye — 7 operation(s) for sourceservice.
  name: Bigeye Source Service API
  phrasing_intents:
  - id: SourceService_CreateOrUpdateSource
    intent: Create or update a data source
    question: How do I add a new database connection as a data source?
  - id: SourceService_DeleteSource
    intent: Delete a data source
    question: How do I remove a data source I no longer use?
  - id: SourceService_GetSource
    intent: Get a data source
    question: What type and hostname does a given source use?
  - id: SourceService_GetSourceWorkflow
    intent: Get a source's indexing workflow
    question: What workflow is a source using for indexing?
  - id: SourceService_GetSourceWorkflowStatus
    intent: Check a source's indexing workflow status
    question: Is a source's indexing workflow currently running?
  - id: SourceService_GetSources
    intent: List data sources
    question: Which data sources exist in my workspace?
  - id: SourceService_SetMetadataSchemas
    intent: Set schemas for metadata metrics
    question: How do I make metadata metrics apply automatically to certain schemas?
  - id: SourceService_ValidateSource
    intent: Validate a data source connection
    question: How do I test a database connection before creating a source?
  phrasing_ops: 8
  slug: bigeye-sourceservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The TableService API from Bigeye — 14 operation(s) for tableservice.
  name: Bigeye Table Service API
  phrasing_intents:
  - id: TableService_GetDbtJobsForTable
    intent: List dbt jobs for a table
    question: Which dbt jobs are configured for a particular table?
  - id: TableService_GetDeltaApplicableMetricTypes
    intent: List metrics applicable for column deltas
    question: What metrics can I use to measure column-level data drift?
  - id: TableService_GetProfileForColumn
    intent: Profile a column
    question: What are the data quality metrics for one column of a table?
  - id: TableService_GetProfileForTable
    intent: Profile a table
    question: What does a full table profile look like?
  - id: TableService_GetTableInfoWithColumns
    intent: List a table's date columns
    question: Which columns in a table are set as date columns?
  - id: TableService_GetTableWorkflow
    intent: Get a table's workflow
    question: What workflow is attached to a table?
  - id: TableService_GetTableWorkflowStatus
    intent: Check a table's workflow status
    question: Is the workflow for a table currently running?
  - id: TableService_GetTables
    intent: Fetch tables by ID
    question: How do I fetch specific tables by their IDs?
  phrasing_ops: 15
  slug: bigeye-tableservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The TagService API from Bigeye — 5 operation(s) for tagservice.
  name: Bigeye Tag Service API
  phrasing_intents:
  - id: TagService_BulkTag
    intent: Add tags to many entities at once
    question: How do I tag a batch of tables or views in one call?
  - id: TagService_BulkUntag
    intent: Remove tags from many entities at once
    question: Can I remove a tag from several tables or views in one call?
  - id: TagService_GetTags
    intent: Get tags on an entity
    question: Which tags are applied to a table or view?
  - id: TagService_Tag
    intent: Add a tag to an entity
    question: How do I tag a single table or view?
  - id: TagService_Untag
    intent: Remove a tag from an entity
    question: How do I remove a tag from one table or view?
  phrasing_ops: 5
  slug: bigeye-tagservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The UserService API from Bigeye — 4 operation(s) for userservice.
  name: Bigeye User Service API
  phrasing_intents:
  - id: UserService_BulkDeleteUsers
    intent: Delete several users at once
    question: How do I remove a batch of users from BigEye in one call?
  - id: UserService_CreateServiceAccount
    intent: Create a service account
    question: How do I create a service account for an integration?
  - id: UserService_GetAllUsers
    intent: List all users
    question: Who are all the users in the BigEye platform?
  - id: UserService_InviteNewUser
    intent: Invite a new user
    question: How do I invite a new person to BigEye?
  - id: UserService_GetUser
    intent: Get a user
    question: What groups is a particular user in?
  - id: UserService_UpdateUser
    intent: Rename a user or change their groups
    question: How do I rename a user or move them into different groups?
  phrasing_ops: 6
  slug: bigeye-userservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The VirtualTableService API from Bigeye — 5 operation(s) for virtualtableservice.
  name: Bigeye Virtual Table Service API
  phrasing_intents:
  - id: VirtualTableService_GetAllVirtualTables
    intent: List virtual tables in a workspace
    question: Which virtual tables exist in my BigEye workspace?
  - id: VirtualTableService_CreateVirtualTable
    intent: Create a virtual table from SQL
    question: How do I create a virtual table from a SQL query?
  - id: VirtualTableService_DeleteVirtualTable
    intent: Delete a virtual table
    question: How do I delete a virtual table I no longer need?
  - id: VirtualTableService_GetVirtualTable
    intent: Get a virtual table
    question: How do I fetch one virtual table by ID?
  - id: VirtualTableService_UpdateVirtualTable
    intent: Update a virtual table's SQL or name
    question: Can I change the SQL of an existing virtual table?
  - id: VirtualTableService_GetVirtualTableCreateStatus
    intent: Check a virtual table creation workflow
    question: Has my queued virtual table creation finished?
  - id: VirtualTableService_GetVirtualTables
    intent: Search virtual tables
    question: Can I search virtual tables by name or SQL?
  - id: VirtualTableService_QueueCreateVirtualTable
    intent: Queue a virtual table for creation
    question: Can I queue a virtual table to be created later?
  phrasing_ops: 8
  slug: bigeye-virtualtableservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The WorkflowService API from Bigeye — 1 operation(s) for workflowservice.
  name: Bigeye Workflow Service API
  phrasing_intents:
  - id: WorkflowService_GetWorkflowStatus
    intent: Get a workflow's status
    question: Is my workflow running, paused or failed?
  phrasing_ops: 1
  slug: bigeye-workflowservice-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The WorkflowV2Service API from Bigeye — 2 operation(s) for workflowv2service.
  name: Bigeye Workflow V2 Service API
  phrasing_intents:
  - id: WorkflowV2Service_GetWorkflowV2Status
    intent: Get the status of a V2 workflow run
    question: Is a specific V2 workflow run finished yet?
  - id: WorkflowV2Service_GetWorkflowV2StatusWithoutRun
    intent: Get a V2 workflow's overall status
    question: How can I see where a Bigeye V2 workflow stands without naming a particular run?
  phrasing_ops: 2
  slug: bigeye-workflowv2service-api
- baseURL: https://app.bigeye.com
  baseurl_source: declared
  description: The WorkspaceService API from Bigeye — 4 operation(s) for workspaceservice.
  name: Bigeye Workspace Service API
  phrasing_intents:
  - id: WorkspaceService_GetAllWorkspaces
    intent: List all workspaces
    question: Which workspaces exist in my BigEye account?
  - id: WorkspaceService_CreateWorkspace
    intent: Create a workspace
    question: How do I create a new workspace for a team?
  - id: WorkspaceService_DeleteWorkspace
    intent: Delete a workspace
    question: How do I delete a workspace?
  - id: WorkspaceService_GetWorkspace
    intent: Get a workspace
    question: What are the details of a specific workspace?
  - id: WorkspaceService_UpdateWorkspace
    intent: Rename a workspace
    question: Can I rename an existing workspace?
  - id: WorkspaceService_GetWorkspaceAccessors
    intent: List who can access a workspace
    question: Who has access to a given workspace?
  - id: WorkspaceService_SetDefaultWorkspace
    intent: Set the default workspace
    question: How do I make one workspace my default?
  phrasing_ops: 7
  slug: bigeye-workspaceservice-api
- baseURL: https://mcpgateway.bigeye.com/mcp
  baseurl_source: declared
  description: The Api Key Service API from Bigeye — 6 operation(s) for api key service.
  name: Bigeye Api Key Service API
  phrasing_intents:
  - id: ApiKeyService_DeleteAgentApiKey
    intent: Revoke an agent API key
    question: How do I revoke an agent API key that was compromised?
  - id: ApiKeyService_DeletePersonalApiKey
    intent: Revoke a personal API key
    question: How do I revoke my own personal API key?
  - id: ApiKeyService_GetAllAgentApiKeys
    intent: List all agent API keys
    question: Which agent API keys exist in my account?
  - id: ApiKeyService_CreateAgentApiKey
    intent: Create an agent API key
    question: How do I create a new API key for an agent?
  - id: ApiKeyService_GetAllPersonalApiKeys
    intent: List all personal API keys
    question: What personal API keys do I have?
  - id: ApiKeyService_VerifyAgentApiKey
    intent: Verify an agent API key
    question: How do I check that an agent API key is valid?
  - id: ApiKeyService_VerifyPersonalApiKey
    intent: Verify a personal API key
    question: How do I confirm my personal API key works?
  phrasing_ops: 7
  slug: bigeye-api-key-service-api
- baseURL: https://mcpgateway.bigeye.com/mcp
  baseurl_source: declared
  description: The Query Service API from Bigeye — 1 operation(s) for query service.
  name: Bigeye Query Service API
  phrasing_intents:
  - id: QueryService_GetCountsBatchPost
    intent: Compute counts for queries
    question: How do I compute counts for several queries in one request?
  phrasing_ops: 1
  slug: bigeye-query-service-api
- baseURL: https://mcpgateway.bigeye.com/mcp
  baseurl_source: declared
  description: The Search Service API from Bigeye — 1 operation(s) for search service.
  name: Bigeye Search Service API
  phrasing_intents:
  - id: SearchService_Search
    intent: Search metadata entities
    question: How do I search tables, columns and dashboards by name?
  phrasing_ops: 1
  slug: bigeye-search-service-api
artifact_total: 103
asyncapis:
- description: ''
  name: Bigeye Webhooks
  slug: bigeye-webhooks
collections:
- collection_type: open
  name: Metadata Agent Service API
  slug: open-bigeye-agentservice-api
- collection_type: open
  name: Metadata API Key Service API
  slug: open-bigeye-apikeyservice-api
- collection_type: open
  name: Metadata Catalog Rebuilds Service API
  slug: open-bigeye-catalogrebuildsservice-api
- collection_type: open
  name: Sensitivity Classifier Service API
  slug: open-bigeye-classifierservice-api
- collection_type: open
  name: Observability Collection Service API
  slug: open-bigeye-collectionservice-api
- collection_type: open
  name: Observability Collection V2 Service API
  slug: open-bigeye-collectionv2service-api
- collection_type: open
  name: Metadata Column Service API
  slug: open-bigeye-columnservice-api
- collection_type: open
  name: Metadata Company Service API
  slug: open-bigeye-companyservice-api
- collection_type: open
  name: Observability Comparison Table Service API
  slug: open-bigeye-comparisontableservice-api
- collection_type: open
  name: Metadata Config Service API
  slug: open-bigeye-configservice-api
- collection_type: open
  name: Observability Custom Rule Service API
  slug: open-bigeye-customruleservice-api
- collection_type: open
  name: Metadata Dashboard Service API
  slug: open-bigeye-dashboardservice-api
- collection_type: open
  name: Sensitivity Data Class Category Service API
  slug: open-bigeye-dataclasscategoryservice-api
- collection_type: open
  name: Sensitivity Data Class Service API
  slug: open-bigeye-dataclassservice-api
- collection_type: open
  name: Observability Delta Service API
  slug: open-bigeye-deltaservice-api
- collection_type: open
  name: Observability Dimension Service API
  slug: open-bigeye-dimensionservice-api
- collection_type: open
  name: Metadata Favorite Service API
  slug: open-bigeye-favoriteservice-api
- collection_type: open
  name: Metadata Group Service API
  slug: open-bigeye-groupservice-api
- collection_type: open
  name: Metadata Integration Service API
  slug: open-bigeye-integrationservice-api
- collection_type: open
  name: Observability Issue Service API
  slug: open-bigeye-issueservice-api
- collection_type: open
  name: Observability Join Service API
  slug: open-bigeye-joinservice-api
- collection_type: open
  name: Metadata Lineage Service API
  slug: open-bigeye-lineageservice-api
- collection_type: open
  name: Metadata Lineage V2 Service API
  slug: open-bigeye-lineagev2service-api
- collection_type: open
  name: Observability Metric Observed Column Service API
  slug: open-bigeye-metricobservedcolumnservice-api
- collection_type: open
  name: Observability Metric Service API
  slug: open-bigeye-metricservice-api
- collection_type: open
  name: Observability Metric Template Service API
  slug: open-bigeye-metrictemplateservice-api
- collection_type: open
  name: Metadata Named Schedule Service API
  slug: open-bigeye-namedscheduleservice-api
- collection_type: open
  name: Metadata Object Owner Service API
  slug: open-bigeye-objectownerservice-api
- collection_type: open
  name: Metadata Query Service API
  slug: open-bigeye-queryservice-api
- collection_type: open
  name: Metadata Role Service API
  slug: open-bigeye-roleservice-api
- collection_type: open
  name: Sensitivity Scan Job Service API
  slug: open-bigeye-scanjobservice-api
- collection_type: open
  name: Sensitivity Scan Run Service API
  slug: open-bigeye-scanrunservice-api
- collection_type: open
  name: Metadata Schema Change Service API
  slug: open-bigeye-schemachangeservice-api
- collection_type: open
  name: Metadata Schema Service API
  slug: open-bigeye-schemaservice-api
- collection_type: open
  name: Metadata Search Service API
  slug: open-bigeye-searchservice-api
- collection_type: open
  name: Metadata Service Account API Key Service API
  slug: open-bigeye-serviceaccountapikeyservice-api
- collection_type: open
  name: Metadata Source Service API
  slug: open-bigeye-sourceservice-api
- collection_type: open
  name: Metadata Table Service API
  slug: open-bigeye-tableservice-api
- collection_type: open
  name: Metadata Tag Service API
  slug: open-bigeye-tagservice-api
- collection_type: open
  name: Metadata User Service API
  slug: open-bigeye-userservice-api
- collection_type: open
  name: Metadata Virtual Table Service API
  slug: open-bigeye-virtualtableservice-api
- collection_type: open
  name: Metadata Workflow Service API
  slug: open-bigeye-workflowservice-api
- collection_type: open
  name: Metadata Workflow V2 Service API
  slug: open-bigeye-workflowv2service-api
- collection_type: open
  name: Metadata Workspace Service API
  slug: open-bigeye-workspaceservice-api
common:
- group: other
  href: https://artifacts.apis.io/bigeye/capabilities/bigeye-capability-edges.yml
  title: Bigeye Business Capability Map
  type: CapabilityMap
  url: capabilities/bigeye-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/bigeyedata/bigeye-mcp-server/issues
- group: agent
  href: https://artifacts.apis.io/bigeye/agentic-access/bigeye-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bigeye-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bigeye/security/bigeye-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bigeye-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bigeye/security/bigeye-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bigeye-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bigeye/security/bigeye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bigeye-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bigeye/authentication/bigeye-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bigeye-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.bigeye.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.bigeye.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bigeye.com/docs/api-user-guide
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bigeye.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bigeye.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.bigeye.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.bigeye.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bigeyedata
- group: start
  title: ''
  type: SignUp
  url: https://app.bigeye.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bigeye.com/terms/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bigeye.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bigeye.com/
- group: auth
  title: ''
  type: Compliance
  url: https://docs.bigeye.com/docs/security-and-compliance
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.bigeye.com/docs/release-notes
- group: agent
  href: https://artifacts.apis.io/bigeye/mcp/bigeye-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bigeye-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bigeye/well-known/bigeye-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bigeye-well-known.yml
- group: other
  href: https://artifacts.apis.io/bigeye/well-known/bigeye-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/bigeye-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/bigeye/llms/bigeye-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bigeye-llms.txt
- group: build
  href: https://artifacts.apis.io/bigeye/packages/bigeye-packages.yml
  title: ''
  type: Packages
  url: packages/bigeye-packages.yml
- group: build
  href: https://artifacts.apis.io/bigeye/packages/bigeye-packages.yml
  title: ''
  type: SDKs
  url: packages/bigeye-packages.yml
- group: build
  href: https://artifacts.apis.io/bigeye/cli/bigeye-cli.yml
  title: ''
  type: CLI
  url: cli/bigeye-cli.yml
- group: build
  href: https://artifacts.apis.io/bigeye/mcp/bigeye-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bigeye-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/bigeye/conventions/bigeye-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bigeye-conventions.yml
- group: design
  href: https://artifacts.apis.io/bigeye/errors/bigeye-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bigeye-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bigeye/lifecycle/bigeye-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bigeye-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bigeye/conformance/bigeye-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bigeye-conformance.yml
- group: design
  href: https://artifacts.apis.io/bigeye/data-model/bigeye-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bigeye-data-model.yml
- group: design
  href: https://artifacts.apis.io/bigeye/asyncapi/bigeye-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bigeye-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/bigeye/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://www.bigeye.com/platform/security
- group: other
  href: https://artifacts.apis.io/bigeye/overlays/bigeye-metadata-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bigeye-metadata-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/bigeye/changelog/bigeye-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bigeye-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/bigeye/terms/bigeye-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bigeye-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bigeye/privacy/bigeye-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bigeye-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bigeye/compliance/bigeye-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bigeye-compliance.yml
- group: other
  href: https://artifacts.apis.io/bigeye/eligibility/bigeye-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bigeye-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bigeye/ai-preferences/bigeye-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bigeye-ai-preferences.yml
created: '2026-08-02'
description: 'Bigeye is an enterprise data observability and AI trust platform that monitors data quality, detects schema changes and anomalies, classifies sensitive data, and maps column-level lineage across warehouses, lakes, BI tools and ETL pipelines. The platform combines automated data quality monitoring, ML-powered anomaly detection and lineage-based root-cause and downstream-impact analysis so teams can find and resolve data issues before they reach dashboards, reports or AI systems. Bigeye is API-first: its REST API is published as three OpenAPI 3.0 definitions (Metadata, Observability and Sensitivity) covering 263 operations, and it ships a first-party Python SDK, a Python CLI, Airflow operators, YAML-based observability-as-code configuration, and a hosted Model Context Protocol gateway that exposes 56 agent tools over the same platform.'
image: https://cdn.prod.website-files.com/64b205c9041f2a26ac7cb23f/69135c34ecede8d3fb8c6be8_bigeye-logo-1200x1200.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcpgateway.bigeye.com over HTTP; 56 tools listed.
  name: Bigeye MCP Server
  slug: bigeye
modified: '2026-08-02'
name: Bigeye
nav: Providers
network: true
overview: 'Bigeye publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including Agent Service API, Catalog Rebuilds Service API, Classifier Service API, and 42 more. Tagged areas include Company, Data Observability, Data Quality, Data Lineage, and Data Governance.


  The Bigeye catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Bigeye''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 37 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Bigeye API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 4
  slug: bigeye-rules
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.59
  coverage:
    artifact_dirs: 36
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 55.6
    developer_ergonomics: 70.3
    discoverability: 80.0
    operational_transparency: 50.0
  previous_composite: 58.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 63.6
      total: 44
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/bigeye/bigeye-2026-08-07T162422.png
security:
- kind: authentication
  name: Bigeye Authentication
  slug: bigeye-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Bigeye Domain Security
  slug: bigeye-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bigeye Vulnerability Disclosure
  slug: bigeye-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Bigeye Trust Center
  slug: bigeye-trust-center
  summary_line: SOC 2 Type 2, ISO 27001
skill_count: 6
skills:
- name: Connect an agent to the Bigeye MCP Gateway
  slug: bigeye-connect-agent-to-mcp
  url: https://artifacts.apis.io/bigeye/skills/bigeye-connect-agent-to-mcp.md
- name: Deploy a Bigeye monitor on a table
  slug: bigeye-deploy-a-monitor
  url: https://artifacts.apis.io/bigeye/skills/bigeye-deploy-a-monitor.md
- name: Onboard a data source into Bigeye
  slug: bigeye-onboard-a-data-source
  url: https://artifacts.apis.io/bigeye/skills/bigeye-onboard-a-data-source.md
- name: Scan Bigeye sources for sensitive data
  slug: bigeye-scan-for-sensitive-data
  url: https://artifacts.apis.io/bigeye/skills/bigeye-scan-for-sensitive-data.md
- name: Trace Bigeye lineage for root cause and impact
  slug: bigeye-trace-lineage-impact
  url: https://artifacts.apis.io/bigeye/skills/bigeye-trace-lineage-impact.md
- name: Triage Bigeye data quality issues
  slug: bigeye-triage-data-quality-issues
  url: https://artifacts.apis.io/bigeye/skills/bigeye-triage-data-quality-issues.md
slug: bigeye
tags:
- Company
- Data Observability
- Data Quality
- Data Lineage
- Data Governance
- Metadata Management
- Data Catalog
- Sensitive Data Discovery
- Monitoring
- Analytics
- AI Trust
- Snowflake
- Databricks
website: https://www.bigeye.com/
---
