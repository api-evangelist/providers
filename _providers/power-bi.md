---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    cli: quarter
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 153
  human_in_the_loop: 1
  name: Power BI Agentic Access
  operation_count: 332
  slug: power-bi-agentic-access
  summary_line: 332 operations · 153 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Microsoft-hosted (preview) and local stdio (GA) MCP server that lets AI agents create, change, validate and document Power BI semantic models, run DAX, and work with TMDL and PBIP files.
  name: Power BI Authoring MCP Server
  slug: power-bi-authoring-mcp-server
- description: Remote MCP endpoint (preview) where AI agents query Power BI semantic models in natural language, generating and executing DAX under the user's permissions.
  name: Power BI Consumption MCP Server
  slug: power-bi-consumption-mcp-server
- description: Azure service that enables ISVs and developers to embed Power BI visuals, reports, and dashboards into their applications.
  name: Power BI Embedded
  slug: power-bi-embedded
- description: API for managing Power BI capacity, workspaces, and tenant settings.
  name: Power BI Management API
  slug: power-bi-management-api
- description: The Push Datasets API enables real-time data streaming by allowing applications to create push datasets and post rows of data directly into Power BI datasets.
  name: Power BI Push Datasets API
  slug: power-bi-push-datasets-api
- description: The Power BI Report Server REST API provides programmatic access to report server catalog objects such as folders, reports, KPIs, data sources, datasets, refresh plans, and subscriptions.
  name: Power BI Report Server REST API
  slug: power-bi-report-server-rest-api
- description: The Power BI Visuals API enables developers to create custom visuals that can be used in Power BI reports and dashboards, extending the built-in visualization capabilities.
  name: Power BI Visuals API
  slug: power-bi-visuals-api
- baseURL: https://api.powerbi.com
  baseurl_source: declared
  description: Manage dashboards including listing, creating, and retrieving tiles. Dashboards are single-page canvases with pinned visualizations.
  name: Power BI Dashboards API
  phrasing_intents:
  - id: getDashboards
    intent: List dashboards in My Workspace
    question: What dashboards are in my personal My Workspace?
  - id: createDashboard
    intent: Create an empty dashboard
    question: How do I create a new blank dashboard in My Workspace?
  - id: getDashboard
    intent: Get a dashboard's details
    question: Where do I find the embed URL for one specific dashboard?
  - id: getTiles
    intent: List tiles on a dashboard
    question: Which visualizations are pinned to a given dashboard?
  - id: getTile
    intent: Get one dashboard tile
    question: How do I get the embed URL for a single tile on a dashboard?
  - id: getDashboardsInGroup
    intent: List dashboards in a workspace
    question: Which dashboards live in a shared workspace rather than My Workspace?
  phrasing_ops: 6
  slug: power-bi-dashboards-api
- baseURL: https://api.powerbi.com
  baseurl_source: declared
  description: Manage datasets including creating, updating, refreshing, and deleting datasets. Datasets represent the data model behind Power BI reports.
  name: Power BI Datasets API
  phrasing_intents:
  - id: getDatasets
    intent: List datasets in My Workspace
    question: What datasets are in my personal My Workspace?
  - id: createDataset
    intent: Create a push dataset
    question: How do I create a push dataset so my app can stream rows into Power BI?
  - id: getDataset
    intent: Get a dataset's details
    question: How can I see the tables and configuration of one dataset?
  - id: deleteDataset
    intent: Delete a dataset
    question: How do I delete a dataset from My Workspace?
  - id: getRefreshHistory
    intent: Check a dataset's refresh history
    question: Did my dataset's last refresh succeed or fail?
  - id: refreshDataset
    intent: Trigger a dataset refresh
    question: How do I kick off a refresh of a dataset on demand?
  - id: getDatasources
    intent: List a dataset's data sources
    question: Which server and database does a dataset pull its data from?
  - id: getParameters
    intent: List a dataset's parameters
    question: What parameters does a dataset expose for its connections and queries?
  phrasing_ops: 10
  slug: power-bi-datasets-api
- baseURL: https://api.powerbi.com
  baseurl_source: declared
  description: Manage on-premises data gateways and their data sources for connecting to on-premises data.
  name: Power BI Gateways API
  phrasing_intents:
  - id: getGateways
    intent: List on-premises gateways I administer
    question: Which on-premises data gateways am I an admin of?
  - id: getGateway
    intent: Get one on-premises gateway
    question: How can I look up the details of one specific gateway?
  - id: getGatewayDatasources
    intent: List data sources on a gateway
    question: Which data sources are configured on a given gateway?
  phrasing_ops: 3
  slug: power-bi-gateways-api
- baseURL: https://api.powerbi.com
  baseurl_source: declared
  description: Manage workspaces (groups) including listing, creating, deleting, and managing workspace users. Workspaces are containers for dashboards, reports, datasets, and dataflows.
  name: Power BI Groups API
  phrasing_intents:
  - id: getGroups
    intent: List workspaces I can access
    question: Which Power BI workspaces do I have access to?
  - id: createGroup
    intent: Create a workspace
    question: How do I create a new workspace for my team?
  - id: deleteGroup
    intent: Delete a workspace
    question: How do I delete a workspace I no longer need?
  - id: getGroupUsers
    intent: List a workspace's members
    question: Who has access to a particular workspace?
  - id: addGroupUser
    intent: Add a user to a workspace
    question: How do I give a colleague access to a workspace?
  - id: updateGroupUser
    intent: Change a workspace member's access right
    question: How do I promote an existing workspace member from Contributor to Admin?
  - id: deleteGroupUser
    intent: Remove a user from a workspace
    question: How do I revoke someone's access to a workspace?
  - id: getDatasetsInGroup
    intent: List datasets in a workspace
    question: Which datasets are in a shared team workspace?
  phrasing_ops: 12
  slug: power-bi-groups-api
- baseURL: https://api.powerbi.com
  baseurl_source: declared
  description: Import Power BI content such as PBIX files, Excel workbooks, and RDL reports into workspaces.
  name: Power BI Imports API
  phrasing_intents:
  - id: getImportsInGroup
    intent: List imports in a workspace
    question: Did my PBIX upload to a workspace finish importing?
  - id: createImportInGroup
    intent: Import a PBIX or Excel file into a workspace
    question: How do I upload a PBIX file into a workspace?
  phrasing_ops: 2
  slug: power-bi-imports-api
- baseURL: https://api.powerbi.com
  baseurl_source: declared
  description: Manage reports including listing, cloning, exporting, rebinding, and deleting reports. Reports are visual presentations of data from datasets.
  name: Power BI Reports API
  phrasing_intents:
  - id: getReports
    intent: List reports in My Workspace
    question: What reports are in my personal My Workspace?
  - id: getReport
    intent: Get a report's details
    question: How do I find the web URL and embed URL of one report?
  - id: deleteReport
    intent: Delete a report
    question: How do I delete a report from My Workspace?
  - id: cloneReport
    intent: Clone a report
    question: How do I make a copy of a report?
  - id: rebindReport
    intent: Point a report at a different dataset
    question: How do I switch an existing report to use another dataset?
  - id: exportReport
    intent: Export a report as a PBIX file
    question: How do I download a report as a PBIX file?
  - id: getPages
    intent: List a report's pages
    question: What pages does a report contain, and in what order?
  - id: getReportsInGroup
    intent: List reports in a workspace
    question: Which reports are in a shared team workspace?
  phrasing_ops: 8
  slug: power-bi-reports-api
- description: Power BI Embedded enables developers to embed interactive Power BI reports, dashboards, and tiles into custom applications. It provides client-side JavaScript APIs for rendering and interacting with e
  name: Power BI Embedded API
  slug: embedded-api
- baseURL: https://api.powerbi.com/v1.0/myorg/
  baseurl_source: declared
  description: The Apps API from Microsoft Power BI — 1 operation(s) for apps.
  name: Microsoft Power BI Apps API
  phrasing_intents:
  - id: getApps
    intent: List installed Power BI apps
    question: Which Power BI apps do I have installed?
  phrasing_ops: 1
  slug: microsoft-power-bi-apps-api
- baseURL: https://api.powerbi.com/v1.0/myorg/
  baseurl_source: declared
  description: The Capacities API from Microsoft Power BI — 1 operation(s) for capacities.
  name: Microsoft Power BI Capacities API
  phrasing_intents:
  - id: getCapacities
    intent: List capacities I can access
    question: What Premium capacities do I have access to in Power BI?
  phrasing_ops: 1
  slug: microsoft-power-bi-capacities-api
- baseURL: https://api.powerbi.com/v1.0/myorg/
  baseurl_source: declared
  description: The Dashboards API from Microsoft Power BI — 2 operation(s) for dashboards.
  name: Microsoft Power BI Dashboards API
  phrasing_intents:
  - id: getDashboards
    intent: List dashboards in My Workspace
    question: What dashboards are in my personal My Workspace?
  - id: createDashboard
    intent: Create an empty dashboard
    question: How do I create a new blank dashboard in My Workspace?
  - id: getDashboard
    intent: Get a dashboard's details
    question: Where do I find the embed URL for one specific dashboard?
  - id: getTiles
    intent: List tiles on a dashboard
    question: Which visualizations are pinned to a given dashboard?
  - id: getTile
    intent: Get one dashboard tile
    question: How do I get the embed URL for a single tile on a dashboard?
  - id: getDashboardsInGroup
    intent: List dashboards in a workspace
    question: Which dashboards live in a shared workspace rather than My Workspace?
  phrasing_ops: 6
  slug: microsoft-power-bi-dashboards-api
- baseURL: https://api.powerbi.com/v1.0/myorg/
  baseurl_source: declared
  description: The Dataflows API from Microsoft Power BI — 1 operation(s) for dataflows.
  name: Microsoft Power BI Dataflows API
  phrasing_intents:
  - id: getDataflows
    intent: List dataflows
    question: Which dataflows exist in my Power BI account?
  phrasing_ops: 1
  slug: microsoft-power-bi-dataflows-api
- baseURL: https://api.powerbi.com/v1.0/myorg/
  baseurl_source: declared
  description: The Datasets API from Microsoft Power BI — 5 operation(s) for datasets.
  name: Microsoft Power BI Datasets API
  phrasing_intents:
  - id: getDatasets
    intent: List datasets in My Workspace
    question: What datasets are in my personal My Workspace?
  - id: createDataset
    intent: Create a push dataset
    question: How do I create a push dataset so my app can stream rows into Power BI?
  - id: getDataset
    intent: Get a dataset's details
    question: How can I see the tables and configuration of one dataset?
  - id: deleteDataset
    intent: Delete a dataset
    question: How do I delete a dataset from My Workspace?
  - id: getRefreshHistory
    intent: Check a dataset's refresh history
    question: Did my dataset's last refresh succeed or fail?
  - id: refreshDataset
    intent: Trigger a dataset refresh
    question: How do I kick off a refresh of a dataset on demand?
  - id: getDatasources
    intent: List a dataset's data sources
    question: Which server and database does a dataset pull its data from?
  - id: getParameters
    intent: List a dataset's parameters
    question: What parameters does a dataset expose for its connections and queries?
  phrasing_ops: 10
  slug: microsoft-power-bi-datasets-api
- baseURL: https://api.powerbi.com/v1.0/myorg/
  baseurl_source: declared
  description: The EmbedToken API from Microsoft Power BI — 1 operation(s) for embedtoken.
  name: Microsoft Power BI EmbedToken API
  phrasing_intents:
  - id: generateToken
    intent: Generate an embed token
    question: How do I get an embed token to show Power BI content inside my own app?
  phrasing_ops: 1
  slug: microsoft-power-bi-embedtoken-api
- baseURL: https://api.powerbi.com/v1.0/myorg/
  baseurl_source: declared
  description: The Gateways API from Microsoft Power BI — 1 operation(s) for gateways.
  name: Microsoft Power BI Gateways API
  phrasing_intents:
  - id: getGateways
    intent: List on-premises gateways I administer
    question: Which on-premises data gateways am I an admin of?
  - id: getGateway
    intent: Get one on-premises gateway
    question: How can I look up the details of one specific gateway?
  - id: getGatewayDatasources
    intent: List data sources on a gateway
    question: Which data sources are configured on a given gateway?
  phrasing_ops: 3
  slug: microsoft-power-bi-gateways-api
- baseURL: https://api.powerbi.com/v1.0/myorg/
  baseurl_source: declared
  description: The Groups API from Microsoft Power BI — 2 operation(s) for groups.
  name: Microsoft Power BI Groups API
  phrasing_intents:
  - id: getGroups
    intent: List workspaces I can access
    question: Which Power BI workspaces do I have access to?
  - id: createGroup
    intent: Create a workspace
    question: How do I create a new workspace for my team?
  - id: deleteGroup
    intent: Delete a workspace
    question: How do I delete a workspace I no longer need?
  - id: getGroupUsers
    intent: List a workspace's members
    question: Who has access to a particular workspace?
  - id: addGroupUser
    intent: Add a user to a workspace
    question: How do I give a colleague access to a workspace?
  - id: updateGroupUser
    intent: Change a workspace member's access right
    question: How do I promote an existing workspace member from Contributor to Admin?
  - id: deleteGroupUser
    intent: Remove a user from a workspace
    question: How do I revoke someone's access to a workspace?
  - id: getDatasetsInGroup
    intent: List datasets in a workspace
    question: Which datasets are in a shared team workspace?
  phrasing_ops: 12
  slug: microsoft-power-bi-groups-api
- baseURL: https://api.powerbi.com/v1.0/myorg/
  baseurl_source: declared
  description: The Imports API from Microsoft Power BI — 1 operation(s) for imports.
  name: Microsoft Power BI Imports API
  phrasing_intents:
  - id: getImportsInGroup
    intent: List imports in a workspace
    question: Did my PBIX upload to a workspace finish importing?
  - id: createImportInGroup
    intent: Import a PBIX or Excel file into a workspace
    question: How do I upload a PBIX file into a workspace?
  phrasing_ops: 2
  slug: microsoft-power-bi-imports-api
- baseURL: https://api.powerbi.com/v1.0/myorg/
  baseurl_source: declared
  description: The Reports API from Microsoft Power BI — 5 operation(s) for reports.
  name: Microsoft Power BI Reports API
  phrasing_intents:
  - id: getReports
    intent: List reports in My Workspace
    question: What reports are in my personal My Workspace?
  - id: getReport
    intent: Get a report's details
    question: How do I find the web URL and embed URL of one report?
  - id: deleteReport
    intent: Delete a report
    question: How do I delete a report from My Workspace?
  - id: cloneReport
    intent: Clone a report
    question: How do I make a copy of a report?
  - id: rebindReport
    intent: Point a report at a different dataset
    question: How do I switch an existing report to use another dataset?
  - id: exportReport
    intent: Export a report as a PBIX file
    question: How do I download a report as a PBIX file?
  - id: getPages
    intent: List a report's pages
    question: What pages does a report contain, and in what order?
  - id: getReportsInGroup
    intent: List reports in a workspace
    question: Which reports are in a shared team workspace?
  phrasing_ops: 8
  slug: microsoft-power-bi-reports-api
- baseURL: https://api.powerbi.com
  baseurl_source: declared
  description: The Admin API from Power BI — 55 operation(s) for admin.
  name: Power BI Admin API
  phrasing_intents:
  - id: WorkspaceInfo_PostWorkspaceInfo
    intent: Scan workspaces for metadata
    question: How do I get lineage and data source details for a list of workspaces?
  - id: WorkspaceInfo_GetScanStatus
    intent: Check a workspace metadata scan
    question: Has my workspace metadata scan finished?
  - id: WorkspaceInfo_GetScanResult
    intent: Get results of a workspace metadata scan
    question: Where do I get the results of a workspace metadata scan?
  - id: WorkspaceInfo_GetModifiedWorkspaces
    intent: List workspaces changed since a date
    question: Which workspaces were changed since a given date?
  - id: Capacities_AssignWorkspacesToCapacity
    intent: Assign workspaces to a Premium capacity
    question: How do I move workspaces onto a Premium capacity?
  - id: Capacities_UnassignWorkspacesFromCapacity
    intent: Unassign workspaces from capacity
    question: How do I move workspaces off a Premium capacity?
  - id: Datasets_GetDatasetsAsAdmin
    intent: List all datasets in the organization
    question: What datasets exist across the whole organization?
  - id: Datasets_GetDatasourcesAsAdmin
    intent: List data sources for a dataset
    question: Which data sources feed a particular dataset?
  phrasing_ops: 59
  slug: power-bi-admin-api
- baseURL: https://api.powerbi.com
  baseurl_source: declared
  description: The AvailableFeatures API from Power BI — 2 operation(s) for availablefeatures.
  name: Power BI Available Features API
  phrasing_intents:
  - id: AvailableFeatures_GetAvailableFeatures
    intent: List features available to the user
    question: Which Power BI features are available to me right now?
  - id: AvailableFeatures_GetAvailableFeatureByName
    intent: Check whether a feature is available
    question: Is a particular feature enabled for my user?
  phrasing_ops: 2
  slug: power-bi-availablefeatures-api
- baseURL: https://api.powerbi.com
  baseurl_source: declared
  description: The DataflowStorageAccounts API from Power BI — 2 operation(s) for dataflowstorageaccounts.
  name: Power BI Dataflow Storage Accounts API
  phrasing_intents:
  - id: DataflowStorageAccounts_GetDataflowStorageAccounts
    intent: List dataflow storage accounts
    question: Which dataflow storage accounts can I assign workspaces to?
  - id: Groups_AssignToDataflowStorage
    intent: Assign a workspace to a dataflow storage account
    question: How do I assign a workspace to a dataflow storage account?
  phrasing_ops: 2
  slug: power-bi-dataflowstorageaccounts-api
- baseURL: https://api.powerbi.com
  baseurl_source: declared
  description: The GoalNotes_(Preview) API from Power BI — 2 operation(s) for goalnotes_(preview).
  name: Power BI Goal Notes (Preview) API
  phrasing_intents:
  - id: GoalNotes_(Preview)_Post
    intent: Add a note to a goal check-in
    question: How do I add a note to a goal's check-in value?
  - id: GoalNotes_(Preview)_PatchByID
    intent: Update a goal check-in note
    question: How do I edit a note on a goal check-in?
  - id: GoalNotes_(Preview)_DeleteByID
    intent: Delete a goal check-in note
    question: How do I remove a note from a goal check-in?
  phrasing_ops: 3
  slug: power-bi-goalnotes-preview-api
- baseURL: https://api.powerbi.com
  baseurl_source: declared
  description: The Goals_(Preview) API from Power BI — 7 operation(s) for goals_(preview).
  name: Power BI Goals (Preview) API
  phrasing_intents:
  - id: Goals_(Preview)_Get
    intent: List goals on a scorecard
    question: What goals are on a Power BI scorecard?
  - id: Goals_(Preview)_Post
    intent: Add a goal to a scorecard
    question: How do I add a new goal to a Power BI scorecard?
  - id: Goals_(Preview)_GetByID
    intent: Get one goal from a scorecard
    question: How do I read a single goal on a scorecard?
  - id: Goals_(Preview)_PatchByID
    intent: Update a goal on a scorecard
    question: How do I change a goal's target date on a scorecard?
  - id: Goals_(Preview)_DeleteByID
    intent: Delete a goal from a scorecard
    question: How do I delete a goal from a Power BI scorecard?
  - id: Goals_(Preview)_GetRefreshHistory
    intent: Read a goal's refresh history
    question: When did a goal's values last refresh?
  - id: Goals_(Preview)_DeleteGoalCurrentValueConnection
    intent: Disconnect a goal's current value
    question: How do I disconnect the current value from a goal?
  - id: Goals_(Preview)_DeleteGoalTargetValueConnection
    intent: Disconnect a goal's target value
    question: How do I disconnect the target value from a goal?
  phrasing_ops: 10
  slug: power-bi-goals-preview-api
- baseURL: https://api.powerbi.com
  baseurl_source: declared
  description: The GoalsStatusRules_(Preview) API from Power BI — 1 operation(s) for goalsstatusrules_(preview).
  name: Power BI Goals Status Rules (Preview) API
  phrasing_intents:
  - id: GoalsStatusRules_(Preview)_Get
    intent: Get a goal's status rules
    question: What status rules are defined for a goal?
  - id: GoalsStatusRules_(Preview)_Post
    intent: Set a goal's status rules
    question: How do I define what status a goal gets when its metric crosses a threshold?
  - id: GoalsStatusRules_(Preview)_Delete
    intent: Remove a goal's status rules
    question: How do I clear the status rules from a goal?
  phrasing_ops: 3
  slug: power-bi-goalsstatusrules-preview-api
- baseURL: https://api.powerbi.com
  baseurl_source: declared
  description: The GoalValues_(Preview) API from Power BI — 2 operation(s) for goalvalues_(preview).
  name: Power BI Goal Values (Preview) API
  phrasing_intents:
  - id: GoalValues_(Preview)_Get
    intent: List a goal's value check-ins
    question: What values have been recorded for a goal over time?
  - id: GoalValues_(Preview)_Post
    intent: Record a goal value check-in
    question: How do I record a team's progress against a goal?
  - id: GoalValues_(Preview)_GetByID
    intent: Read one goal value check-in by date
    question: What value was recorded for a goal on a specific day?
  - id: GoalValues_(Preview)_PatchByID
    intent: Update a goal value check-in
    question: Can I correct a goal value I already recorded?
  - id: GoalValues_(Preview)_DeleteByID
    intent: Delete a goal value check-in
    question: How do I remove a goal check-in I recorded by mistake?
  phrasing_ops: 5
  slug: power-bi-goalvalues-preview-api
- baseURL: https://api.powerbi.com
  baseurl_source: declared
  description: The Pipelines API from Power BI — 12 operation(s) for pipelines.
  name: Power BI Pipelines API
  phrasing_intents:
  - id: Pipelines_GetPipelines
    intent: List deployment pipelines
    question: Which deployment pipelines do I have access to?
  - id: Pipelines_CreatePipeline
    intent: Create a deployment pipeline
    question: How do I create a new deployment pipeline?
  - id: Pipelines_GetPipeline
    intent: Get a deployment pipeline
    question: What are the details of one deployment pipeline?
  - id: Pipelines_UpdatePipeline
    intent: Update a deployment pipeline
    question: Can I rename an existing deployment pipeline?
  - id: Pipelines_DeletePipeline
    intent: Delete a deployment pipeline
    question: How do I delete a deployment pipeline?
  - id: Pipelines_GetPipelineUsers
    intent: List users with access to a pipeline
    question: Who has access to a given deployment pipeline?
  - id: Pipelines_UpdatePipelineUser
    intent: Grant a user access to a pipeline
    question: How do I give a user access to a deployment pipeline?
  - id: Pipelines_DeletePipelineUser
    intent: Revoke a user's access to a pipeline
    question: How do I remove a user's permissions from a deployment pipeline?
  phrasing_ops: 16
  slug: power-bi-pipelines-api
- baseURL: https://api.powerbi.com
  baseurl_source: declared
  description: The Profiles API from Power BI — 2 operation(s) for profiles.
  name: Power BI Profiles API
  phrasing_intents:
  - id: Profiles_GetProfiles
    intent: List my service principal profiles
    question: Which service principal profiles do I have in my tenant?
  - id: Profiles_CreateProfile
    intent: Create a service principal profile
    question: How do I create a new service principal profile for my app?
  - id: Profiles_GetProfile
    intent: Get a service principal profile
    question: What are the details of one of my service principal profiles?
  - id: Profiles_UpdateProfile
    intent: Rename a service principal profile
    question: Can I rename an existing service principal profile?
  - id: Profiles_DeleteProfile
    intent: Delete a service principal profile
    question: How do I delete a service principal profile I no longer use?
  phrasing_ops: 5
  slug: power-bi-profiles-api
- baseURL: https://api.powerbi.com
  baseurl_source: declared
  description: The PushDatasets API from Power BI — 8 operation(s) for pushdatasets.
  name: Power BI Push Datasets API
  phrasing_intents:
  - id: Datasets_PostDataset
    intent: Create a push dataset in My workspace
    question: How do I create a new push dataset in my own workspace?
  - id: Datasets_GetTables
    intent: List tables in a push dataset
    question: What tables are in my push dataset?
  - id: Datasets_PutTable
    intent: Update a table's schema in My workspace
    question: How do I change the column schema of a table in my own dataset?
  - id: Datasets_PostRows
    intent: Add rows to a table in My workspace
    question: How do I push new data rows into a table of my own dataset?
  - id: Datasets_DeleteRows
    intent: Clear all rows from a table in My workspace
    question: How do I empty a table in my own dataset?
  - id: Datasets_PostDatasetInGroup
    intent: Create a push dataset in a group workspace
    question: How do I create a dataset in a shared group workspace?
  - id: Datasets_GetTablesInGroup
    intent: List tables in a dataset of a group workspace
    question: What tables are in a dataset of a shared group workspace?
  - id: Datasets_PutTableInGroup
    intent: Update a table's schema in a group workspace
    question: How do I change a table's schema in a shared group dataset?
  phrasing_ops: 10
  slug: power-bi-pushdatasets-api
- baseURL: https://api.powerbi.com
  baseurl_source: declared
  description: The Scorecards_(Preview) API from Power BI — 4 operation(s) for scorecards_(preview).
  name: Power BI Scorecards (Preview) API
  phrasing_intents:
  - id: Scorecards_(Preview)_Get
    intent: List scorecards in a workspace
    question: Which scorecards exist in my Power BI workspace?
  - id: Scorecards_(Preview)_Post
    intent: Create a scorecard in a workspace
    question: How do I create a new scorecard in a workspace?
  - id: Scorecards_(Preview)_GetByID
    intent: Get a scorecard by ID
    question: What are the details of one scorecard?
  - id: Scorecards_(Preview)_PatchByID
    intent: Update a scorecard by ID
    question: Can I rename an existing scorecard?
  - id: Scorecards_(Preview)_DeleteByID
    intent: Delete a scorecard by ID
    question: How do I delete a scorecard?
  - id: Scorecards_(Preview)_GetScorecardByReportId
    intent: Find the scorecard behind a report
    question: Which scorecard is linked to a given report?
  - id: Scorecards_(Preview)_MoveGoals
    intent: Reorder goals within a scorecard
    question: How do I change the rank of a goal inside a scorecard?
  phrasing_ops: 7
  slug: power-bi-scorecards-preview-api
- baseURL: https://api.powerbi.com
  baseurl_source: declared
  description: The TemplateApps API from Power BI — 1 operation(s) for templateapps.
  name: Power BI Template Apps API
  phrasing_intents:
  - id: TemplateApps_CreateInstallTicket
    intent: Create a ticket to install a template app
    question: How do I generate an install ticket for a template app?
  phrasing_ops: 1
  slug: power-bi-templateapps-api
- baseURL: https://api.powerbi.com
  baseurl_source: declared
  description: The Users API from Power BI — 1 operation(s) for users.
  name: Power BI Users API
  phrasing_intents:
  - id: Users_RefreshUserPermissions
    intent: Refresh a user's permissions after granting them
    question: Why can't a newly granted user see a workspace through the API?
  phrasing_ops: 1
  slug: power-bi-users-api
arazzos:
- description: Walk from the dashboard list down to a single tile and capture the embed URL, report, and dataset it needs.
  name: Power BI Resolve a Dashboard Tile for Embedding
  slug: power-bi-dashboard-tile-embed-workflow
- description: Confirm a dataset, find the reports bound to it, delete the dependent report, and then delete the dataset.
  name: Power BI Decommission a Dataset After Clearing Dependents
  slug: power-bi-dataset-decommission-workflow
- description: Kick off an on-demand dataset refresh and poll the refresh history until it reaches a terminal state.
  name: Power BI Trigger a Dataset Refresh and Poll to Completion
  slug: power-bi-dataset-refresh-poll-workflow
- description: Walk the gateway inventory and cross-reference a dataset's datasources to prove which gateway backs it.
  name: Power BI Audit Gateway-Bound Datasources
  slug: power-bi-gateway-datasource-audit-workflow
- description: Read a dataset's mashup parameters, update them, confirm the new values, and refresh so the change takes effect.
  name: Power BI Update Dataset Parameters and Refresh
  slug: power-bi-parameter-update-refresh-workflow
- description: Upload a PBIX file into a workspace, wait for the import to finish publishing, and list the resulting reports and datasets.
  name: Power BI Import a PBIX and Poll Until Published
  slug: power-bi-pbix-import-publish-workflow
- description: Provision a push-mode dataset with an inline table schema and read it back to confirm the row API is enabled.
  name: Power BI Create a Push Dataset and Verify Its Schema
  slug: power-bi-push-dataset-provision-workflow
- description: Copy a report into a target workspace and repoint the copy at a different dataset, then verify the binding.
  name: Power BI Clone a Report and Rebind It to Another Dataset
  slug: power-bi-report-clone-rebind-workflow
- description: Capture a report's metadata and page structure, then download the underlying PBIX file.
  name: Power BI Export a Report for Archive
  slug: power-bi-report-export-archive-workflow
- description: List a workspace's members, downgrade an over-privileged principal, remove a departed one, and confirm the final membership.
  name: Power BI Review and Adjust Workspace Access
  slug: power-bi-workspace-access-review-workflow
- description: Find a workspace by OData filter and enumerate every dataset, report, dashboard, and import it contains.
  name: Power BI Inventory a Workspace's Content
  slug: power-bi-workspace-content-inventory-workflow
- description: Create a workspace, add a principal with a specific access right, and verify the resulting membership.
  name: Power BI Provision a Workspace and Grant Access
  slug: power-bi-workspace-provision-access-workflow
artifact_total: 345
collections:
- collection_type: postman
  name: Power BI REST Dashboards API
  slug: postman-power-bi-dashboards-api
- collection_type: postman
  name: Power BI REST Dashboards Datasets API
  slug: postman-power-bi-datasets-api
- collection_type: postman
  name: Power BI REST Dashboards Gateways API
  slug: postman-power-bi-gateways-api
- collection_type: postman
  name: Power BI REST Dashboards Groups API
  slug: postman-power-bi-groups-api
- collection_type: postman
  name: Power BI REST Dashboards Imports API
  slug: postman-power-bi-imports-api
- collection_type: postman
  name: Power BI REST Dashboards Reports API
  slug: postman-power-bi-reports-api
- collection_type: open
  name: Power BI REST Dashboards API
  slug: open-power-bi-dashboards-api
- collection_type: open
  name: Power BI REST Dashboards Datasets API
  slug: open-power-bi-datasets-api
- collection_type: open
  name: Power BI REST Dashboards Gateways API
  slug: open-power-bi-gateways-api
- collection_type: open
  name: Power BI REST Dashboards Groups API
  slug: open-power-bi-groups-api
- collection_type: open
  name: Power BI REST Dashboards Imports API
  slug: open-power-bi-imports-api
- collection_type: open
  name: Power BI REST Dashboards Reports API
  slug: open-power-bi-reports-api
- collection_type: open
  name: Power BI REST API
  slug: open-power-bi-rest-api
common:
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/power-bi/developer/embedded/embedded-analytics-power-bi-changelog
- group: agent
  href: https://artifacts.apis.io/power-bi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/power-bi/rules/power-bi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/power-bi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/power-bi/rules/power-bi-rules.yml
  title: ''
  type: Spectral
  url: rules/power-bi-rules.yml
- group: design
  href: https://artifacts.apis.io/power-bi/rules/power-bi-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/power-bi-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/power-bi/vocabulary/power-bi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/power-bi-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: other
  href: https://artifacts.apis.io/power-bi/hosts/power-bi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/power-bi-hosts.yml
- group: build
  href: https://artifacts.apis.io/power-bi/integrations/power-bi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/power-bi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/power-bi/vendors/power-bi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/power-bi-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: commercial
  href: https://artifacts.apis.io/power-bi/plans/power-bi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/power-bi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/power-bi/rate-limits/power-bi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/power-bi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/power-bi/finops/power-bi-finops.yml
  title: ''
  type: FinOps
  url: finops/power-bi-finops.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoft
- group: operate
  title: ''
  type: Community
  url: https://community.fabric.microsoft.com/t5/Power-BI-forums/ct-p/pbi_english
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: other
  href: https://artifacts.apis.io/power-bi/capabilities/power-bi-capability-edges.yml
  title: Power BI Business Capability Map
  type: CapabilityMap
  url: capabilities/power-bi-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Microsoft/PowerBI-JavaScript/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Microsoft/PowerBI-JavaScript/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/microsoft/PowerBI-JavaScript/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/microsoft/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/microsoft/PowerBI-JavaScript/blob/master/CONTRIBUTING.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/power-bi/overview
- group: agent
  href: https://artifacts.apis.io/power-bi/agentic-access/power-bi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/power-bi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/power-bi/security/power-bi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/power-bi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/power-bi/authentication/power-bi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/power-bi-authentication.yml
- group: build
  href: https://artifacts.apis.io/power-bi/packages/power-bi-packages.yml
  title: ''
  type: Packages
  url: packages/power-bi-packages.yml
- group: agent
  href: https://artifacts.apis.io/power-bi/well-known/power-bi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/power-bi-well-known.yml
- group: auth
  href: https://artifacts.apis.io/power-bi/well-known/power-bi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/power-bi-security.txt
- group: agent
  href: https://artifacts.apis.io/power-bi/mcp/power-bi-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/power-bi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/power-bi/llms/power-bi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/power-bi-llms.txt
- group: other
  href: https://artifacts.apis.io/power-bi/overlays/power-bi-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/power-bi-rest-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/power-bi/conformance/power-bi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/power-bi-conformance.yml
- group: design
  href: https://artifacts.apis.io/power-bi/errors/power-bi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/power-bi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/power-bi/lifecycle/power-bi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/power-bi-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/power-bi/scopes/power-bi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/power-bi-scopes.yml
- group: auth
  href: https://artifacts.apis.io/power-bi/security/power-bi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/power-bi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/power-bi/security/power-bi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/power-bi-trust-center.yml
- group: start
  href: https://artifacts.apis.io/power-bi/sandbox/power-bi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/power-bi-sandbox.yml
- group: design
  href: https://artifacts.apis.io/power-bi/conventions/power-bi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/power-bi-conventions.yml
- group: operate
  href: https://artifacts.apis.io/power-bi/changelog/power-bi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/power-bi-changelog.yml
- group: build
  href: https://artifacts.apis.io/power-bi/cli/power-bi-cli.yml
  title: ''
  type: CLI
  url: cli/power-bi-cli.yml
- group: design
  href: https://artifacts.apis.io/power-bi/components/power-bi-components.yml
  title: ''
  type: Components
  url: components/power-bi-components.yml
- group: design
  href: https://artifacts.apis.io/power-bi/data-model/power-bi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/power-bi-data-model.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://community.fabric.microsoft.com/t5/Power-BI-Updates-Blog/AI-Powered-Power-BI-reporting-From-design-to-deployment-with/ba-p/5190703
- group: start
  title: ''
  type: Portal
  url: https://app.powerbi.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://powerbi.microsoft.com/en-us/developers/
- group: company
  title: ''
  type: Blog
  url: https://powerbi.microsoft.com/en-us/blog/
- group: operate
  title: ''
  type: Support
  url: https://powerbi.microsoft.com/en-us/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://powerbi.microsoft.com/en-us/status/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://powerbi.microsoft.com/en-us/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Microsoft/PowerBI-JavaScript
- group: build
  title: Developer Samples
  type: GitHubRepository
  url: https://github.com/microsoft/PowerBI-Developer-Samples
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/microsoft-power-bi/
- group: other
  title: ''
  type: X
  url: https://twitter.com/MSPowerBI
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/mspowerbi
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/power-bi/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.microsoft.com/en-us/power-platform/products/power-bi/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.powerbi.com/signupredirect?pbi_source=web
- group: start
  title: ''
  type: Login
  url: https://app.powerbi.com/signin
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://learn.microsoft.com/en-us/power-bi/fundamentals/whats-new
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/powerbi
- group: design
  href: https://artifacts.apis.io/power-bi/json-ld/power-bi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/power-bi-context.jsonld
- group: docs
  href: https://artifacts.apis.io/power-bi/json-schema/power-bi-dataset-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/power-bi-dataset-schema.json
- group: docs
  href: https://artifacts.apis.io/power-bi/json-schema/power-bi-report-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/power-bi-report-schema.json
- group: build
  title: .NET SDK
  type: SDKs
  url: https://github.com/microsoft/PowerBI-CSharp
- group: design
  href: https://artifacts.apis.io/power-bi/arazzo/power-bi-dataset-refresh-poll-workflow.yml
  title: Power BI Trigger a Dataset Refresh and Poll to Completion
  type: Arazzo
  url: arazzo/power-bi-dataset-refresh-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/power-bi/arazzo/power-bi-push-dataset-provision-workflow.yml
  title: Power BI Create a Push Dataset and Verify Its Schema
  type: Arazzo
  url: arazzo/power-bi-push-dataset-provision-workflow.yml
- group: design
  href: https://artifacts.apis.io/power-bi/arazzo/power-bi-parameter-update-refresh-workflow.yml
  title: Power BI Update Dataset Parameters and Refresh
  type: Arazzo
  url: arazzo/power-bi-parameter-update-refresh-workflow.yml
- group: design
  href: https://artifacts.apis.io/power-bi/arazzo/power-bi-report-clone-rebind-workflow.yml
  title: Power BI Clone a Report and Rebind It to Another Dataset
  type: Arazzo
  url: arazzo/power-bi-report-clone-rebind-workflow.yml
- group: design
  href: https://artifacts.apis.io/power-bi/arazzo/power-bi-workspace-provision-access-workflow.yml
  title: Power BI Provision a Workspace and Grant Access
  type: Arazzo
  url: arazzo/power-bi-workspace-provision-access-workflow.yml
- group: design
  href: https://artifacts.apis.io/power-bi/arazzo/power-bi-pbix-import-publish-workflow.yml
  title: Power BI Import a PBIX and Poll Until Published
  type: Arazzo
  url: arazzo/power-bi-pbix-import-publish-workflow.yml
- group: design
  href: https://artifacts.apis.io/power-bi/arazzo/power-bi-workspace-content-inventory-workflow.yml
  title: Power BI Inventory a Workspace's Content
  type: Arazzo
  url: arazzo/power-bi-workspace-content-inventory-workflow.yml
- group: design
  href: https://artifacts.apis.io/power-bi/arazzo/power-bi-gateway-datasource-audit-workflow.yml
  title: Power BI Audit Gateway-Bound Datasources
  type: Arazzo
  url: arazzo/power-bi-gateway-datasource-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/power-bi/arazzo/power-bi-dashboard-tile-embed-workflow.yml
  title: Power BI Resolve a Dashboard Tile for Embedding
  type: Arazzo
  url: arazzo/power-bi-dashboard-tile-embed-workflow.yml
- group: design
  href: https://artifacts.apis.io/power-bi/arazzo/power-bi-report-export-archive-workflow.yml
  title: Power BI Export a Report for Archive
  type: Arazzo
  url: arazzo/power-bi-report-export-archive-workflow.yml
- group: design
  href: https://artifacts.apis.io/power-bi/arazzo/power-bi-dataset-decommission-workflow.yml
  title: Power BI Decommission a Dataset After Clearing Dependents
  type: Arazzo
  url: arazzo/power-bi-dataset-decommission-workflow.yml
- group: design
  href: https://artifacts.apis.io/power-bi/arazzo/power-bi-workspace-access-review-workflow.yml
  title: Power BI Review and Adjust Workspace Access
  type: Arazzo
  url: arazzo/power-bi-workspace-access-review-workflow.yml
- group: commercial
  href: https://artifacts.apis.io/power-bi/terms/power-bi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/power-bi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/power-bi/eligibility/power-bi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/power-bi-eligibility.yml
created: '2024'
description: Microsoft Power BI is a business analytics service that delivers insights to enable fast, informed decisions. It provides interactive visualizations and business intelligence capabilities with an interface simple enough for end users to create their own reports and dashboards.
examples:
- key_count: 6
  name: Power BI Addgroupuser Example
  slug: power-bi-addgroupuser-example
- key_count: 6
  name: Power BI Clonereport Example
  slug: power-bi-clonereport-example
- key_count: 6
  name: Power BI Createdashboard Example
  slug: power-bi-createdashboard-example
- key_count: 6
  name: Power BI Createdataset Example
  slug: power-bi-createdataset-example
- key_count: 6
  name: Power BI Creategroup Example
  slug: power-bi-creategroup-example
- key_count: 6
  name: Power BI Createimportingroup Example
  slug: power-bi-createimportingroup-example
- key_count: 6
  name: Power BI Deletedataset Example
  slug: power-bi-deletedataset-example
- key_count: 6
  name: Power BI Deletegroup Example
  slug: power-bi-deletegroup-example
- key_count: 6
  name: Power BI Deletegroupuser Example
  slug: power-bi-deletegroupuser-example
- key_count: 6
  name: Power BI Deletereport Example
  slug: power-bi-deletereport-example
- key_count: 6
  name: Power BI Exportreport Example
  slug: power-bi-exportreport-example
- key_count: 6
  name: Power BI Getdashboard Example
  slug: power-bi-getdashboard-example
- key_count: 6
  name: Power BI Getdashboards Example
  slug: power-bi-getdashboards-example
- key_count: 6
  name: Power BI Getdashboardsingroup Example
  slug: power-bi-getdashboardsingroup-example
- key_count: 6
  name: Power BI Getdataset Example
  slug: power-bi-getdataset-example
- key_count: 6
  name: Power BI Getdatasets Example
  slug: power-bi-getdatasets-example
- key_count: 6
  name: Power BI Getdatasetsingroup Example
  slug: power-bi-getdatasetsingroup-example
- key_count: 6
  name: Power BI Getdatasources Example
  slug: power-bi-getdatasources-example
- key_count: 6
  name: Power BI Getgateway Example
  slug: power-bi-getgateway-example
- key_count: 6
  name: Power BI Getgatewaydatasources Example
  slug: power-bi-getgatewaydatasources-example
- key_count: 6
  name: Power BI Getgateways Example
  slug: power-bi-getgateways-example
- key_count: 6
  name: Power BI Getgroups Example
  slug: power-bi-getgroups-example
- key_count: 6
  name: Power BI Getgroupusers Example
  slug: power-bi-getgroupusers-example
- key_count: 6
  name: Power BI Getimportsingroup Example
  slug: power-bi-getimportsingroup-example
- key_count: 6
  name: Power BI Getpages Example
  slug: power-bi-getpages-example
- key_count: 6
  name: Power BI Getparameters Example
  slug: power-bi-getparameters-example
- key_count: 6
  name: Power BI Getrefreshhistory Example
  slug: power-bi-getrefreshhistory-example
- key_count: 6
  name: Power BI Getreport Example
  slug: power-bi-getreport-example
- key_count: 6
  name: Power BI Getreports Example
  slug: power-bi-getreports-example
- key_count: 6
  name: Power BI Getreportsingroup Example
  slug: power-bi-getreportsingroup-example
- key_count: 6
  name: Power BI Gettile Example
  slug: power-bi-gettile-example
- key_count: 6
  name: Power BI Gettiles Example
  slug: power-bi-gettiles-example
- key_count: 6
  name: Power BI Rebindreport Example
  slug: power-bi-rebindreport-example
- key_count: 6
  name: Power BI Refreshdataset Example
  slug: power-bi-refreshdataset-example
- key_count: 3
  name: Power BI Rest Clone Report Request Example
  slug: power-bi-rest-clone-report-request-example
- key_count: 5
  name: Power BI Rest Column Example
  slug: power-bi-rest-column-example
- key_count: 1
  name: Power BI Rest Create Dashboard Request Example
  slug: power-bi-rest-create-dashboard-request-example
- key_count: 4
  name: Power BI Rest Create Dataset Request Example
  slug: power-bi-rest-create-dataset-request-example
- key_count: 1
  name: Power BI Rest Create Group Request Example
  slug: power-bi-rest-create-group-request-example
- key_count: 6
  name: Power BI Rest Dashboard Example
  slug: power-bi-rest-dashboard-example
- key_count: 2
  name: Power BI Rest Dashboard List Example
  slug: power-bi-rest-dashboard-list-example
- key_count: 14
  name: Power BI Rest Dataset Example
  slug: power-bi-rest-dataset-example
- key_count: 2
  name: Power BI Rest Dataset List Example
  slug: power-bi-rest-dataset-list-example
- key_count: 4
  name: Power BI Rest Datasource Example
  slug: power-bi-rest-datasource-example
- key_count: 2
  name: Power BI Rest Datasource List Example
  slug: power-bi-rest-datasource-list-example
- key_count: 1
  name: Power BI Rest Error Response Example
  slug: power-bi-rest-error-response-example
- key_count: 6
  name: Power BI Rest Gateway Datasource Example
  slug: power-bi-rest-gateway-datasource-example
- key_count: 2
  name: Power BI Rest Gateway Datasource List Example
  slug: power-bi-rest-gateway-datasource-list-example
- key_count: 5
  name: Power BI Rest Gateway Example
  slug: power-bi-rest-gateway-example
- key_count: 2
  name: Power BI Rest Gateway List Example
  slug: power-bi-rest-gateway-list-example
- key_count: 7
  name: Power BI Rest Group Example
  slug: power-bi-rest-group-example
- key_count: 2
  name: Power BI Rest Group List Example
  slug: power-bi-rest-group-list-example
- key_count: 6
  name: Power BI Rest Group User Example
  slug: power-bi-rest-group-user-example
- key_count: 2
  name: Power BI Rest Group User List Example
  slug: power-bi-rest-group-user-list-example
- key_count: 7
  name: Power BI Rest Import Example
  slug: power-bi-rest-import-example
- key_count: 2
  name: Power BI Rest Import List Example
  slug: power-bi-rest-import-list-example
- key_count: 4
  name: Power BI Rest Measure Example
  slug: power-bi-rest-measure-example
- key_count: 3
  name: Power BI Rest Page Example
  slug: power-bi-rest-page-example
- key_count: 2
  name: Power BI Rest Page List Example
  slug: power-bi-rest-page-list-example
- key_count: 5
  name: Power BI Rest Parameter Example
  slug: power-bi-rest-parameter-example
- key_count: 2
  name: Power BI Rest Parameter List Example
  slug: power-bi-rest-parameter-list-example
- key_count: 1
  name: Power BI Rest Rebind Report Request Example
  slug: power-bi-rest-rebind-report-request-example
- key_count: 7
  name: Power BI Rest Refresh Example
  slug: power-bi-rest-refresh-example
- key_count: 2
  name: Power BI Rest Refresh List Example
  slug: power-bi-rest-refresh-list-example
- key_count: 5
  name: Power BI Rest Refresh Request Example
  slug: power-bi-rest-refresh-request-example
- key_count: 6
  name: Power BI Rest Relationship Example
  slug: power-bi-rest-relationship-example
- key_count: 10
  name: Power BI Rest Report Example
  slug: power-bi-rest-report-example
- key_count: 2
  name: Power BI Rest Report List Example
  slug: power-bi-rest-report-list-example
- key_count: 4
  name: Power BI Rest Table Example
  slug: power-bi-rest-table-example
- key_count: 9
  name: Power BI Rest Tile Example
  slug: power-bi-rest-tile-example
- key_count: 2
  name: Power BI Rest Tile List Example
  slug: power-bi-rest-tile-list-example
- key_count: 1
  name: Power BI Rest Update Parameters Request Example
  slug: power-bi-rest-update-parameters-request-example
- key_count: 6
  name: Power BI Updategroupuser Example
  slug: power-bi-updategroupuser-example
- key_count: 6
  name: Power BI Updateparameters Example
  slug: power-bi-updateparameters-example
features:
- description: Create and share interactive dashboards with real-time data visualizations and drill-down capabilities.
  name: Interactive Dashboards
- description: Ask questions about your data in plain English and get instant visualizations with Q&A.
  name: Natural Language Queries
- description: Connect to hundreds of data sources including databases, cloud services, files, and streaming data.
  name: Data Connectivity
- description: Embed Power BI reports and dashboards into custom applications using REST APIs and JavaScript SDK.
  name: Embedded Analytics
- description: Create pixel-perfect, print-ready reports designed for printing or PDF generation.
  name: Paginated Reports
- description: Push real-time data to dashboards with streaming datasets and live tile updates.
  name: Real-Time Streaming
- description: Control data access at the row level based on user identity and roles.
  name: Row-Level Security
- description: Self-service data preparation with Power Query Online for creating reusable data transformation logic.
  name: Dataflows
finops:
- has_sources: true
  method: derived
  name: Power BI Finops
  primary_unit: ''
  service_category: ''
  slug: power-bi-finops
  template: true
image: https://powerbi.microsoft.com/pictures/shared/social/social-default-image.png
integrations:
- description: View and interact with Power BI reports directly within Microsoft Teams channels and chats.
  name: Microsoft Teams
- description: Analyze Power BI datasets in Excel with connected tables and PivotTables.
  name: Excel
- description: Embed Power BI reports in SharePoint Online pages for enterprise-wide distribution.
  name: SharePoint
- description: Connect to Azure Synapse workspaces for big data analytics and data warehousing.
  name: Azure Synapse Analytics
- description: Pre-built analytics templates and data connectors for Dynamics 365 business applications.
  name: Dynamics 365
- description: Trigger automated workflows based on Power BI data alerts and refresh events.
  name: Power Automate
- description: Enterprise authentication and authorization with Azure AD for secure API access.
  name: Azure Active Directory
- description: Connect to Salesforce data with native connectors for CRM analytics and reporting.
  name: Salesforce
json_schemas:
- name: ActivityEventResponse
  property_count: 3
  slug: power-bi-activity-event-response
- name: AssignToDataflowStorageRequest
  property_count: 1
  slug: power-bi-assign-to-dataflow-storage-request
- name: AvailableFeature
  property_count: 4
  slug: power-bi-available-feature
- name: AvailableFeatures
  property_count: 2
  slug: power-bi-available-features
- name: CloneReportRequest
  property_count: 3
  slug: power-bi-clone-report-request
- name: CloneReportRequest
  property_count: 3
  slug: power-bi-clonereportrequest
- name: Column
  property_count: 5
  slug: power-bi-column
- name: CreateDashboardRequest
  property_count: 1
  slug: power-bi-create-dashboard-request
- name: CreateDatasetRequest
  property_count: 4
  slug: power-bi-create-dataset-request
- name: CreateInstallTicketRequest
  property_count: 1
  slug: power-bi-create-install-ticket-request
- name: CreateOrUpdateProfileRequest
  property_count: 1
  slug: power-bi-create-or-update-profile-request
- name: CreatePipelineRequest
  property_count: 2
  slug: power-bi-create-pipeline-request
- name: CreateDashboardRequest
  property_count: 1
  slug: power-bi-createdashboardrequest
- name: CreateDatasetRequest
  property_count: 4
  slug: power-bi-createdatasetrequest
- name: CreateGroupRequest
  property_count: 1
  slug: power-bi-creategrouprequest
- name: DashboardList
  property_count: 2
  slug: power-bi-dashboard-list
- name: Dashboard
  property_count: 6
  slug: power-bi-dashboard
- name: DashboardList
  property_count: 2
  slug: power-bi-dashboardlist
- name: DataflowStorageAccounts
  property_count: 2
  slug: power-bi-dataflow-storage-accounts
- name: DatasetList
  property_count: 2
  slug: power-bi-dataset-list
- name: Power BI Dataset
  property_count: 18
  slug: power-bi-dataset
- name: DatasetList
  property_count: 2
  slug: power-bi-datasetlist
- name: Datasource
  property_count: 4
  slug: power-bi-datasource
- name: DatasourceList
  property_count: 2
  slug: power-bi-datasourcelist
- name: ErrorResponse
  property_count: 1
  slug: power-bi-errorresponse
- name: GatewayDatasourceList
  property_count: 2
  slug: power-bi-gateway-datasource-list
- name: GatewayList
  property_count: 2
  slug: power-bi-gateway-list
- name: Gateway
  property_count: 5
  slug: power-bi-gateway
- name: GatewayDatasource
  property_count: 6
  slug: power-bi-gatewaydatasource
- name: GatewayDatasourceList
  property_count: 2
  slug: power-bi-gatewaydatasourcelist
- name: GatewayList
  property_count: 2
  slug: power-bi-gatewaylist
- name: GenericList
  property_count: 1
  slug: power-bi-generic-list
- name: GenericObject
  property_count: 0
  slug: power-bi-generic-object
- name: GoalCreateRequest
  property_count: 6
  slug: power-bi-goal-create-request
- name: GoalNoteRequest
  property_count: 1
  slug: power-bi-goal-note-request
- name: GoalNote
  property_count: 8
  slug: power-bi-goal-note
- name: GoalRefreshHistories
  property_count: 2
  slug: power-bi-goal-refresh-histories
- name: Goal
  property_count: 19
  slug: power-bi-goal
- name: GoalValueCreateRequest
  property_count: 6
  slug: power-bi-goal-value-create-request
- name: GoalValue
  property_count: 13
  slug: power-bi-goal-value
- name: GoalValues
  property_count: 2
  slug: power-bi-goal-values
- name: GoalsMoveRequest
  property_count: 4
  slug: power-bi-goals-move-request
- name: Goals.Rules.GoalStatusRules
  property_count: 5
  slug: power-bi-goals-rules-goal-status-rules
- name: Goals.Rules.GoalStatusRulesUpdateRequest
  property_count: 2
  slug: power-bi-goals-rules-goal-status-rules-update-request
- name: Goals
  property_count: 2
  slug: power-bi-goals
- name: GroupList
  property_count: 2
  slug: power-bi-group-list
- name: Group
  property_count: 7
  slug: power-bi-group
- name: GroupUser
  property_count: 6
  slug: power-bi-group-user
- name: GroupList
  property_count: 2
  slug: power-bi-grouplist
- name: GroupUser
  property_count: 6
  slug: power-bi-groupuser
- name: GroupUserList
  property_count: 2
  slug: power-bi-groupuserlist
- name: ImportList
  property_count: 2
  slug: power-bi-import-list
- name: Import
  property_count: 7
  slug: power-bi-import
- name: ImportList
  property_count: 2
  slug: power-bi-importlist
- name: InformationProtectionArtifactsChangeLabel
  property_count: 4
  slug: power-bi-information-protection-artifacts-change-label
- name: InformationProtectionChangeLabelDetails
  property_count: 4
  slug: power-bi-information-protection-change-label-details
- name: InformationProtectionChangeLabelResponse
  property_count: 4
  slug: power-bi-information-protection-change-label-response
- name: InstallTicket
  property_count: 3
  slug: power-bi-install-ticket
- name: Measure
  property_count: 4
  slug: power-bi-measure
- name: PageList
  property_count: 2
  slug: power-bi-page-list
- name: Page
  property_count: 3
  slug: power-bi-page
- name: PageList
  property_count: 2
  slug: power-bi-pagelist
- name: Parameter
  property_count: 5
  slug: power-bi-parameter
- name: ParameterList
  property_count: 2
  slug: power-bi-parameterlist
- name: PipelineOperation
  property_count: 12
  slug: power-bi-pipeline-operation
- name: PipelineStageArtifacts
  property_count: 5
  slug: power-bi-pipeline-stage-artifacts
- name: PipelineUser
  property_count: 3
  slug: power-bi-pipeline-user
- name: PostRowsRequest
  property_count: 1
  slug: power-bi-post-rows-request
- name: RebindReportRequest
  property_count: 1
  slug: power-bi-rebind-report-request
- name: RebindReportRequest
  property_count: 1
  slug: power-bi-rebindreportrequest
- name: RefreshList
  property_count: 2
  slug: power-bi-refresh-list
- name: RefreshRequest
  property_count: 5
  slug: power-bi-refresh-request
- name: Refresh
  property_count: 7
  slug: power-bi-refresh
- name: RefreshList
  property_count: 2
  slug: power-bi-refreshlist
- name: RefreshRequest
  property_count: 5
  slug: power-bi-refreshrequest
- name: Relationship
  property_count: 6
  slug: power-bi-relationship
- name: ReportList
  property_count: 2
  slug: power-bi-report-list
- name: Power BI Report
  property_count: 17
  slug: power-bi-report
- name: ReportList
  property_count: 2
  slug: power-bi-reportlist
- name: CloneReportRequest
  property_count: 3
  slug: power-bi-rest-clone-report-request
- name: Column
  property_count: 5
  slug: power-bi-rest-column
- name: CreateDashboardRequest
  property_count: 1
  slug: power-bi-rest-create-dashboard-request
- name: CreateDatasetRequest
  property_count: 4
  slug: power-bi-rest-create-dataset-request
- name: CreateGroupRequest
  property_count: 1
  slug: power-bi-rest-create-group-request
- name: DashboardList
  property_count: 2
  slug: power-bi-rest-dashboard-list
- name: Dashboard
  property_count: 6
  slug: power-bi-rest-dashboard
- name: DatasetList
  property_count: 2
  slug: power-bi-rest-dataset-list
- name: Dataset
  property_count: 14
  slug: power-bi-rest-dataset
- name: DatasourceList
  property_count: 2
  slug: power-bi-rest-datasource-list
- name: Datasource
  property_count: 4
  slug: power-bi-rest-datasource
- name: ErrorResponse
  property_count: 1
  slug: power-bi-rest-error-response
- name: GatewayDatasourceList
  property_count: 2
  slug: power-bi-rest-gateway-datasource-list
- name: GatewayDatasource
  property_count: 6
  slug: power-bi-rest-gateway-datasource
- name: GatewayList
  property_count: 2
  slug: power-bi-rest-gateway-list
- name: Gateway
  property_count: 5
  slug: power-bi-rest-gateway
- name: GroupList
  property_count: 2
  slug: power-bi-rest-group-list
- name: Group
  property_count: 7
  slug: power-bi-rest-group
- name: GroupUserList
  property_count: 2
  slug: power-bi-rest-group-user-list
- name: GroupUser
  property_count: 6
  slug: power-bi-rest-group-user
- name: ImportList
  property_count: 2
  slug: power-bi-rest-import-list
- name: Import
  property_count: 7
  slug: power-bi-rest-import
- name: Measure
  property_count: 4
  slug: power-bi-rest-measure
- name: PageList
  property_count: 2
  slug: power-bi-rest-page-list
- name: Page
  property_count: 3
  slug: power-bi-rest-page
- name: ParameterList
  property_count: 2
  slug: power-bi-rest-parameter-list
- name: Parameter
  property_count: 5
  slug: power-bi-rest-parameter
- name: RebindReportRequest
  property_count: 1
  slug: power-bi-rest-rebind-report-request
- name: RefreshList
  property_count: 2
  slug: power-bi-rest-refresh-list
- name: RefreshRequest
  property_count: 5
  slug: power-bi-rest-refresh-request
- name: Refresh
  property_count: 7
  slug: power-bi-rest-refresh
- name: Relationship
  property_count: 6
  slug: power-bi-rest-relationship
- name: ReportList
  property_count: 2
  slug: power-bi-rest-report-list
- name: Report
  property_count: 10
  slug: power-bi-rest-report
- name: Table
  property_count: 4
  slug: power-bi-rest-table
- name: TileList
  property_count: 2
  slug: power-bi-rest-tile-list
- name: Tile
  property_count: 9
  slug: power-bi-rest-tile
- name: UpdateParametersRequest
  property_count: 1
  slug: power-bi-rest-update-parameters-request
- name: ScorecardCreateRequest
  property_count: 3
  slug: power-bi-scorecard-create-request
- name: Scorecard
  property_count: 12
  slug: power-bi-scorecard
- name: Scorecards
  property_count: 4
  slug: power-bi-scorecards
- name: SelectiveDeployRequest
  property_count: 11
  slug: power-bi-selective-deploy-request
- name: ServicePrincipalProfile
  property_count: 2
  slug: power-bi-service-principal-profile
- name: ServicePrincipalProfiles
  property_count: 2
  slug: power-bi-service-principal-profiles
- name: Table
  property_count: 4
  slug: power-bi-table
- name: Tables
  property_count: 2
  slug: power-bi-tables
- name: TenantKey
  property_count: 6
  slug: power-bi-tenant-key
- name: TileList
  property_count: 2
  slug: power-bi-tile-list
- name: Tile
  property_count: 9
  slug: power-bi-tile
- name: TileList
  property_count: 2
  slug: power-bi-tilelist
- name: UpdateParametersRequest
  property_count: 1
  slug: power-bi-update-parameters-request
- name: UpdatePipelineRequest
  property_count: 2
  slug: power-bi-update-pipeline-request
- name: UpdateParametersRequest
  property_count: 1
  slug: power-bi-updateparametersrequest
json_structures:
- name: Power BI Rest Clone Report Request Structure
  property_count: 3
  slug: power-bi-rest-clone-report-request-structure
- name: Power BI Rest Column Structure
  property_count: 5
  slug: power-bi-rest-column-structure
- name: Power BI Rest Create Dashboard Request Structure
  property_count: 1
  slug: power-bi-rest-create-dashboard-request-structure
- name: Power BI Rest Create Dataset Request Structure
  property_count: 4
  slug: power-bi-rest-create-dataset-request-structure
- name: Power BI Rest Create Group Request Structure
  property_count: 1
  slug: power-bi-rest-create-group-request-structure
- name: Power BI Rest Dashboard List Structure
  property_count: 2
  slug: power-bi-rest-dashboard-list-structure
- name: Power BI Rest Dashboard Structure
  property_count: 6
  slug: power-bi-rest-dashboard-structure
- name: Power BI Rest Dataset List Structure
  property_count: 2
  slug: power-bi-rest-dataset-list-structure
- name: Power BI Rest Dataset Structure
  property_count: 14
  slug: power-bi-rest-dataset-structure
- name: Power BI Rest Datasource List Structure
  property_count: 2
  slug: power-bi-rest-datasource-list-structure
- name: Power BI Rest Datasource Structure
  property_count: 4
  slug: power-bi-rest-datasource-structure
- name: Power BI Rest Error Response Structure
  property_count: 1
  slug: power-bi-rest-error-response-structure
- name: Power BI Rest Gateway Datasource List Structure
  property_count: 2
  slug: power-bi-rest-gateway-datasource-list-structure
- name: Power BI Rest Gateway Datasource Structure
  property_count: 6
  slug: power-bi-rest-gateway-datasource-structure
- name: Power BI Rest Gateway List Structure
  property_count: 2
  slug: power-bi-rest-gateway-list-structure
- name: Power BI Rest Gateway Structure
  property_count: 5
  slug: power-bi-rest-gateway-structure
- name: Power BI Rest Group List Structure
  property_count: 2
  slug: power-bi-rest-group-list-structure
- name: Power BI Rest Group Structure
  property_count: 7
  slug: power-bi-rest-group-structure
- name: Power BI Rest Group User List Structure
  property_count: 2
  slug: power-bi-rest-group-user-list-structure
- name: Power BI Rest Group User Structure
  property_count: 6
  slug: power-bi-rest-group-user-structure
- name: Power BI Rest Import List Structure
  property_count: 2
  slug: power-bi-rest-import-list-structure
- name: Power BI Rest Import Structure
  property_count: 7
  slug: power-bi-rest-import-structure
- name: Power BI Rest Measure Structure
  property_count: 4
  slug: power-bi-rest-measure-structure
- name: Power BI Rest Page List Structure
  property_count: 2
  slug: power-bi-rest-page-list-structure
- name: Power BI Rest Page Structure
  property_count: 3
  slug: power-bi-rest-page-structure
- name: Power BI Rest Parameter List Structure
  property_count: 2
  slug: power-bi-rest-parameter-list-structure
- name: Power BI Rest Parameter Structure
  property_count: 5
  slug: power-bi-rest-parameter-structure
- name: Power BI Rest Rebind Report Request Structure
  property_count: 1
  slug: power-bi-rest-rebind-report-request-structure
- name: Power BI Rest Refresh List Structure
  property_count: 2
  slug: power-bi-rest-refresh-list-structure
- name: Power BI Rest Refresh Request Structure
  property_count: 5
  slug: power-bi-rest-refresh-request-structure
- name: Power BI Rest Refresh Structure
  property_count: 7
  slug: power-bi-rest-refresh-structure
- name: Power BI Rest Relationship Structure
  property_count: 6
  slug: power-bi-rest-relationship-structure
- name: Power BI Rest Report List Structure
  property_count: 2
  slug: power-bi-rest-report-list-structure
- name: Power BI Rest Report Structure
  property_count: 10
  slug: power-bi-rest-report-structure
- name: Power BI Rest Table Structure
  property_count: 4
  slug: power-bi-rest-table-structure
- name: Power BI Rest Tile List Structure
  property_count: 2
  slug: power-bi-rest-tile-list-structure
- name: Power BI Rest Tile Structure
  property_count: 9
  slug: power-bi-rest-tile-structure
- name: Power BI Rest Update Parameters Request Structure
  property_count: 1
  slug: power-bi-rest-update-parameters-request-structure
- name: Power BI Structure
  property_count: 0
  slug: power-bi-structure
jsonld:
- class_count: 0
  name: Power Bi Context
  property_count: 15
  slug: power-bi-context
- class_count: 0
  name: Power Bi Rest Context
  property_count: 0
  slug: power-bi-rest-context
layout: provider
modified: '2026-06-20'
name: Power BI
nav: Providers
network: true
overview: 'Power BI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Dashboards API, Datasets API, Gateways API, and 34 more. Tagged areas include Analytics, Business Intelligence, Dashboards, Data Analysis, and Reporting.


  The Power BI catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Power BI''s developer surface includes getting-started guide, authentication, sandbox, changelog, CLI, developer portal, engineering blog, and 76 more developer resources.'
plans:
- name: Power BI Plans Pricing
  plan_count: 8
  slug: power-bi-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Power BI Rate Limits
  slug: power-bi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Power BI — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: power-bi-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Power BI API Rules
  rule_count: 57
  severity_counts:
    error: 38
    hint: 0
    info: 6
    warn: 13
  slug: power-bi-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Power BI API Rules
  rule_count: 16
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 7
  slug: power-bi-spectral-rules
scopes:
- name: Power BI Scopes
  scope_count: 17
  slug: power-bi-scopes
  summary_line: 17 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 77.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.84
      facet: regulatory
      mean: 13.2
      score: 38.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 73.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.07
  coverage:
    artifact_dirs: 47
    catalog_earned: 87.0
    catalog_earned_first_party: 24.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 74.9
    developer_ergonomics: 91.3
    discoverability: 76.7
    operational_transparency: 71.4
  previous_composite: 77.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 38.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/power-bi/power-bi-2026-06-20T192022.png
security:
- kind: authentication
  name: Power BI Authentication
  slug: power-bi-authentication
  summary_line: http/oauth2 · 1 scheme
- kind: domain-security
  name: Power BI Domain Security
  slug: power-bi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Power BI Vulnerability Disclosure
  slug: power-bi-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Power BI Trust Center
  slug: power-bi-trust-center
  summary_line: GDPR
skill_count: 2
skills:
- name: power-bi-export-report
  slug: power-bi-export-report
  url: https://artifacts.apis.io/power-bi/skills/power-bi-export-report.md
- name: power-bi-refresh-dataset
  slug: power-bi-refresh-dataset
  url: https://artifacts.apis.io/power-bi/skills/power-bi-refresh-dataset.md
slug: power-bi
tags:
- Analytics
- Business Intelligence
- Dashboards
- Data Analysis
- Reporting
- Visualization
- Power BI
- Data Visualization
use_cases:
- description: Provide C-suite executives with real-time KPI dashboards for data-driven decision making.
  name: Executive Dashboards
- description: Track sales performance, pipeline metrics, and revenue forecasting with interactive reports.
  name: Sales Analytics
- description: Automate financial reporting with scheduled refreshes and pixel-perfect paginated reports.
  name: Financial Reporting
- description: Embed Power BI visualizations into SaaS applications to provide analytics to end customers.
  name: Embedded Analytics for ISVs
- description: Visualize real-time IoT sensor data with streaming datasets and live dashboard tiles.
  name: IoT Monitoring
- description: Analyze workforce metrics, retention rates, and employee engagement across the organization.
  name: HR Analytics
website: https://www.microsoft.com/
---
