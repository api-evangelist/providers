---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: true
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 110
  human_in_the_loop: 6
  name: PingCAP Agentic Access
  operation_count: 237
  slug: pingcap-agentic-access
  summary_line: 237 operations · 110 acting · 6 human-in-the-loop
api_count: 22
apis:
- description: Official Model Context Protocol server maintained by PingCAP that exposes a TiDB or TiDB Cloud database to MCP-capable agents and IDEs. Ships in the pytidb package, runs over stdio by default or SSE w
  name: TiDB MCP Server
  slug: tidb-mcp-server
- baseURL: https://iam.tidbapi.com/v1beta1
  baseurl_source: contract
  description: The API Key API from PingCAP — 2 operation(s) for api key.
  name: PingCAP API Key API
  phrasing_intents:
  - id: getApikeys
    intent: List API keys
    question: Which API keys have been issued in my project?
  - id: postApikeys
    intent: Create an API key
    question: How do I generate a new API key with a role?
  - id: getApikeysByAccessKey
    intent: Get an API key
    question: What role does a specific API key have?
  - id: deleteApikeysByAccessKey
    intent: Delete an API key
    question: How do I revoke an API key?
  - id: patchApikeysByAccessKey
    intent: Update an API key
    question: Can I change the role of an existing API key?
  phrasing_ops: 5
  slug: pingcap-api-key-api
- baseURL: https://iam.tidbapi.com/v1beta1
  baseurl_source: contract
  description: The Audit Log API from PingCAP — 1 operation(s) for audit log.
  name: PingCAP Audit Log API
  phrasing_intents:
  - id: getAuditLogs
    intent: List console audit logs
    question: Who changed settings in the TiDB Cloud console recently?
  phrasing_ops: 1
  slug: pingcap-audit-log-api
- baseURL: https://api.tidbcloud.com
  baseurl_source: contract
  description: Create, get, modify, and delete backups for TiDB clusters. For TiDB Cloud Starter instances, you cannot create or manage backups via API. You can use [Dumpling](https://docs.pingcap.com/tidb/stable/du
  name: PingCAP Backup API
  phrasing_intents:
  - id: ListBackUpOfCluster
    intent: List backups for a TiDB Cloud Dedicated cluster
    question: Which backups exist for my TiDB Cloud Dedicated cluster?
  - id: CreateBackup
    intent: Create a manual backup of a TiDB Cloud Dedicated cluster
    question: How do I take a manual backup of my Dedicated cluster?
  - id: GetBackupOfCluster
    intent: Get a backup of a TiDB Cloud Dedicated cluster
    question: What state is a specific backup of my Dedicated cluster in?
  - id: DeleteBackup
    intent: Delete a backup of a TiDB Cloud Dedicated cluster
    question: How do I delete a backup from my Dedicated cluster?
  - id: TidbService_ListTidbBackups
    intent: List backups of a TiDB Cloud Premium instance
    question: Which backups exist for my TiDB Cloud Premium instance?
  - id: TidbService_CreateTidbBackup
    intent: Create a manual backup of a TiDB Cloud Premium instance
    question: How do I create a manual backup of my TiDB Cloud Premium instance?
  - id: TidbService_DeleteTidbBackup
    intent: Delete a backup of a TiDB Cloud Premium instance
    question: How do I delete a backup from my TiDB Cloud Premium instance?
  - id: TidbService_RestoreTidb
    intent: Restore a TiDB Cloud Premium instance from a backup
    question: How do I restore a new Premium instance from a backup?
  phrasing_ops: 11
  slug: pingcap-backup-api
- baseURL: https://billing.tidbapi.com/v1beta1
  baseurl_source: contract
  description: The Billing API from PingCAP — 4 operation(s) for billing.
  name: PingCAP Billing API
  phrasing_intents:
  - id: getBillsByBilledMonth
    intent: Get an organization's monthly bill
    question: How much did my organization owe for a past month?
  - id: postBillsCostExplorer
    intent: Run a cost explorer query
    question: How do I break down usage costs by project or cloud provider?
  - id: getBillsCostExplorerArgs
    intent: Get info for a cost explorer query
    question: What service, cloud and project info do I need to run a cost explorer query?
  - id: getBillsDetailsByBilledMonth
    intent: Get an organization's monthly bill with daily usage
    question: Can I see daily usage details for my monthly bill?
  - id: getCredits
    intent: Get credits applied to an MSP
    question: What credits have been applied to my MSP account?
  - id: getDiscounts
    intent: Get discounts applied to an MSP
    question: What discounts are applied to my MSP account?
  - id: getMspCustomerBillsByBilledMonthMspCustomersByMspCustomerId
    intent: Get a managed customer's monthly bill
    question: How do I get the bill for one end customer of my MSP?
  phrasing_ops: 7
  slug: pingcap-billing-api
- baseURL: https://serverless.tidbapi.com/v1beta1
  baseurl_source: declared
  description: The Branch API from PingCAP — 3 operation(s) for branch.
  name: PingCAP Branch API
  phrasing_intents:
  - id: BranchService_ListBranches
    intent: List branches of a Starter or Essential cluster
    question: Which branches exist on my TiDB Cloud Starter or Essential cluster?
  - id: BranchService_CreateBranch
    intent: Create a branch on a Starter or Essential cluster
    question: How do I create a new branch on a Starter or Essential cluster?
  - id: BranchService_GetBranch
    intent: Get a branch's details
    question: What are the endpoints and state of one branch?
  - id: BranchService_DeleteBranch
    intent: Delete a branch
    question: How do I delete a branch from a Starter or Essential cluster?
  - id: BranchService_ResetBranch
    intent: Reset a branch to its parent's state
    question: How do I reset a branch so it matches its parent again?
  phrasing_ops: 5
  slug: pingcap-branch-api
- baseURL: https://dedicated.tidbapi.com/v1beta1
  baseurl_source: contract
  description: List changefeed RCU options, list changefeeds, create a changefeed, get a changefeed, delete a changefeed, update a changefeed downstream config, pause a changefeed, resume a changefeed, and scale a c
  name: PingCAP Changefeed API
  phrasing_intents:
  - id: ListChangefeedRCUs
    intent: List replication capacity options for changefeeds
    question: Which replication capacity units (RCUs) can I choose for a changefeed?
  - id: ListChangefeeds
    intent: List changefeeds on a cluster
    question: Which changefeeds are running on my TiDB cluster?
  - id: CreateChangefeed
    intent: Create a change data capture changefeed
    question: How do I replicate data from my TiDB cluster to a downstream system?
  - id: GetChangefeed
    intent: Get a changefeed's state and checkpoint
    question: Is my changefeed running or paused, and where is its checkpoint?
  - id: DeleteChangefeed
    intent: Delete a changefeed
    question: How do I delete a changefeed I no longer need?
  - id: EditChangefeedDownstreamConfig
    intent: Update a changefeed's downstream config
    question: How do I change the Kafka or MySQL settings of an existing changefeed?
  - id: PauseChangefeed
    intent: Pause a running changefeed
    question: How do I temporarily stop a changefeed without deleting it?
  - id: ResumeChangefeed
    intent: Resume a paused changefeed
    question: How do I restart a changefeed after pausing it?
  phrasing_ops: 10
  slug: pingcap-changefeed-api
- baseURL: https://dataservice.tidbapi.com
  baseurl_source: contract
  description: The Chat2Query API from PingCAP — 1 operation(s) for chat2query.
  name: PingCAP Chat2 Query API
  phrasing_intents:
  - id: DataApp_GetChat2QuerySettings
    intent: Get a Chat2Query Data App's settings
    question: What LLM model and language does my Chat2Query Data App use?
  - id: DataApp_UpdateChat2QuerySettings
    intent: Update a Chat2Query Data App's settings
    question: How do I change the LLM model my Chat2Query Data App uses?
  phrasing_ops: 2
  slug: pingcap-chat2query-api
- baseURL: https://dedicated.tidbapi.com/v1beta1
  baseurl_source: contract
  description: Create, get, update, delete, pause, resume, reset the root password, and list node quotas of a cluster.
  name: PingCAP Cluster API
  phrasing_intents:
  - id: ClusterService_ListClusters
    intent: List TiDB Cloud clusters
    question: Which TiDB Cloud clusters exist in my organization?
  - id: ClusterService_CreateCluster
    intent: Create a TiDB Cloud Dedicated cluster
    question: How do I create a dedicated TiDB cluster in a specific region?
  - id: ClusterService_GetCluster
    intent: Get a TiDB Cloud cluster
    question: What are the details of one TiDB Cloud cluster?
  - id: ClusterService_DeleteCluster
    intent: Delete a TiDB Cloud cluster
    question: How do I delete a TiDB Cloud cluster?
  - id: ClusterService_UpdateCluster
    intent: Update a TiDB Cloud cluster
    question: How do I change the node settings of an existing TiDB Cloud cluster?
  - id: ClusterService_PauseCluster
    intent: Pause a TiDB Cloud cluster
    question: How do I pause a TiDB Cloud cluster?
  - id: ClusterService_ResumeCluster
    intent: Resume a paused TiDB Cloud cluster
    question: How do I resume a cluster that was paused?
  - id: ClusterService_ResetRootPassword
    intent: Reset a cluster's root password
    question: How do I reset the root password of a TiDB Cloud cluster?
  phrasing_ops: 32
  slug: pingcap-cluster-api
- baseURL: https://api.ossinsight.io/v1
  baseurl_source: contract
  conformant_ops: 1
  description: The Collections API from PingCAP — 6 operation(s) for collections.
  name: PingCAP Collections API
  phrasing_intents:
  - id: list-collections
    intent: List OSSInsight collections
    question: Which collections of open source projects does OSSInsight offer?
  - id: list-hot-collections
    intent: List trending collections
    question: Which collections have the most trending repositories right now?
  - id: collection-repo-ranking-by-issues
    intent: Rank a collection's repos by issues
    question: Which repos in a collection have the most issues?
  - id: collection-repo-ranking-by-prs
    intent: Rank a collection's repos by pull requests
    question: Which repos in a collection have the most pull requests?
  - id: collection-repo-ranking-by-stars
    intent: Rank a collection's repos by stars
    question: Which repos in a collection have the most stars?
  - id: list-repos-of-collection
    intent: List the repositories in a collection
    question: What repositories belong to a given collection?
  phrasing_ops: 6
  slug: pingcap-collections-api
- baseURL: https://dataservice.tidbapi.com
  baseurl_source: contract
  description: Create, get, update, delete, and list Data API keys of a Data App. The Data API key in Data Service is different from the key used in the [TiDB Cloud API](https://docs.pingcap.com/tidbcloud/api/v1beta
  name: PingCAP Data API Key API
  phrasing_intents:
  - id: APIKey_ListApiKeys
    intent: List API keys for a Data App
    question: Which API keys have been issued for my Data App?
  - id: APIKey_CreateApiKey
    intent: Create an API key for a Data App
    question: How do I generate a new API key for my Data App?
  - id: APIKey_UpdateApiKey
    intent: Update an API key on a Data App
    question: Can I change the rate limit or role of an existing API key?
  - id: APIKey_GetApiKey
    intent: Get an API key by ID
    question: What role and rate limit does a specific API key have?
  - id: APIKey_DeleteApiKey
    intent: Delete an API key from a Data App
    question: How do I revoke an API key that is no longer used?
  phrasing_ops: 5
  slug: pingcap-data-api-key-api
- baseURL: https://dataservice.tidbapi.com
  baseurl_source: contract
  description: Create, get, update, delete, and list Data Apps.
  name: PingCAP Data App API
  phrasing_intents:
  - id: DataApp_ListDataApps
    intent: List Data Apps in a project
    question: Which Data Apps exist in my project?
  - id: DataApp_CreateDataApp
    intent: Create a Data App
    question: How do I create a new Data App linked to my clusters?
  - id: DataAppsService_GetSystemEndpointConfig
    intent: List system endpoints in a Data App
    question: What system endpoints does my Data App have?
  - id: DataAppsService_UpdateSystemEndpointConfig
    intent: Enable or disable a Data App's system endpoints
    question: How do I turn off the system endpoints in a Data App?
  - id: DataApp_GetChat2QuerySettings
    intent: Get a Chat2Query Data App's settings
    question: What LLM model and language does my Chat2Query Data App use?
  - id: DataApp_UpdateChat2QuerySettings
    intent: Update a Chat2Query Data App's settings
    question: How do I change the LLM model my Chat2Query App uses?
  - id: DataApp_UpdateDataApp
    intent: Update a Data App's name, version or description
    question: How do I rename a Data App or change its description?
  - id: DataApp_GetDataApp
    intent: Get a Data App's basic information
    question: What version and clusters does a Data App use?
  phrasing_ops: 9
  slug: pingcap-data-app-api
- baseURL: https://dataservice.tidbapi.com
  baseurl_source: contract
  description: Create, get, delete, and list data sources of a Data App.
  name: PingCAP Data Source API
  phrasing_intents:
  - id: DataSource_ListDataSources
    intent: List data sources linked to a Data App
    question: Which clusters are linked to my Data App?
  - id: DataSource_CreateDataSource
    intent: Link a cluster to a Data App
    question: How do I let my Data App access a TiDB cluster?
  - id: DataSource_GetDataSource
    intent: Get a data source of a Data App
    question: What cluster is linked to a specific data source?
  - id: DataSource_DeleteDataSource
    intent: Unlink a cluster from a Data App
    question: How do I stop a Data App from accessing a cluster?
  phrasing_ops: 4
  slug: pingcap-data-source-api
- baseURL: https://dataservice.tidbapi.com
  baseurl_source: contract
  description: Create, get, and list deployments of a Data App.
  name: PingCAP Deployment API
  phrasing_intents:
  - id: Deployment_ListDeployments
    intent: List deployments of a Data App
    question: Which deployments exist for my Data App?
  - id: Deployment_CreateDeployment
    intent: Create a deployment for a Data App
    question: How do I deploy a new instance of a Data App?
  - id: Deployment_GetDeployment
    intent: Get a Data App deployment
    question: What is the status of one deployment of my Data App?
  phrasing_ops: 3
  slug: pingcap-deployment-api
- baseURL: https://you.domain.com
  baseurl_source: contract
  description: The doc API from PingCAP — 2 operation(s) for doc.
  name: PingCAP Doc API
  phrasing_intents:
  - id: GetDocHTML
    intent: Get the DM documentation as HTML
    question: Where is the DM documentation served as HTML?
  - id: GetDocJSON
    intent: Get the DM documentation as JSON
    question: Can I get the DM documentation as JSON?
  phrasing_ops: 2
  slug: pingcap-doc-api
- baseURL: https://dataservice.tidbapi.com
  baseurl_source: contract
  description: Create, get, delete, list, and test endpoints of a Data App.
  name: PingCAP Endpoint API
  phrasing_intents:
  - id: Endpoint_ListEndpoints
    intent: List endpoints in a Data App
    question: Which endpoints are exposed on my Data App?
  - id: Endpoint_CreateEndpoint
    intent: Create an endpoint on a Data App
    question: How do I expose a SQL query as an HTTP endpoint on my Data App?
  - id: Endpoint_UpdateEndpoint
    intent: Update an endpoint on a Data App
    question: Can I change the SQL behind an existing endpoint?
  - id: Endpoint_GetEndpoint
    intent: Get an endpoint on a Data App
    question: What SQL and method does a given endpoint use?
  - id: Endpoint_DeleteEndpoint
    intent: Delete an endpoint from a Data App
    question: How do I remove an endpoint from my Data App?
  - id: Endpoint_TestEndpoint
    intent: Test an endpoint against a Data App
    question: Can I run a test request against an endpoint before exposing it?
  phrasing_ops: 6
  slug: pingcap-endpoint-api
- baseURL: https://serverless.tidbapi.com/v1beta1
  baseurl_source: declared
  description: The Export API from PingCAP — 3 operation(s) for export.
  name: PingCAP Export API
  phrasing_intents:
  - id: ExportService_ListExports
    intent: List export tasks for a Starter or Essential cluster
    question: Which export tasks have run on my Starter or Essential cluster?
  - id: ExportService_CreateExport
    intent: Export data from a Starter or Essential cluster
    question: How do I export my database from a Starter or Essential cluster?
  - id: ExportService_GetExport
    intent: Get a cluster export task
    question: What is the status of one export task on my cluster?
  - id: ExportService_DeleteExport
    intent: Delete a cluster export task
    question: Can I delete an export task I no longer need?
  - id: ExportService_CancelExport
    intent: Cancel a cluster export task
    question: How do I stop an export that is still running?
  phrasing_ops: 5
  slug: pingcap-export-api
- baseURL: https://dedicated.tidbapi.com/v1beta1
  baseurl_source: contract
  description: List import tasks, create an import task, get an import task, and cancel an import task.
  name: PingCAP Import API
  phrasing_intents:
  - id: ListImports
    intent: List import tasks on a cluster
    question: Which data import tasks have run on my cluster?
  - id: CreateImport
    intent: Start an import into a cluster
    question: How do I import data into a TiDB Cloud cluster?
  - id: GetImport
    intent: Get an import task on a cluster
    question: What state is a particular import task on my cluster in?
  - id: CancelImport
    intent: Cancel an import on a cluster
    question: How do I stop an import that is still running on a cluster?
  - id: ImportService_GetImport
    intent: Get an import task on Starter or Essential
    question: Can I fetch an import task from a Starter or Essential cluster by its ID?
  - id: ImportService_CancelImport
    intent: Cancel an import task on a Starter or Essential instance
    question: How do I abort a data load running on my TiDB Cloud Starter or Essential instance?
  - id: ListImportTasks
    intent: List import tasks in a project cluster
    question: Which import tasks exist for a cluster in my project?
  - id: CreateImportTask
    intent: Start an import task in a project cluster
    question: How do I create an import task in a project cluster?
  phrasing_ops: 13
  slug: pingcap-import-api
- baseURL: https://dedicated.tidbapi.com/v1beta1
  baseurl_source: contract
  description: List integrations, create an integration, and delete an integration.
  name: PingCAP Integration API
  phrasing_intents:
  - id: IntegrationService_ListIntegrations
    intent: List a cluster's integrations
    question: Which external metrics integrations are configured on my cluster?
  - id: IntegrationService_CreateIntegration
    intent: Create a metrics integration
    question: How do I send my cluster's metrics to Datadog?
  - id: IntegrationService_DeleteIntegration
    intent: Remove an integration
    question: How do I stop sending metrics to an integration?
  phrasing_ops: 3
  slug: pingcap-integration-api
- baseURL: https://api.ossinsight.io/v1
  baseurl_source: contract
  description: The Issue Creators API from PingCAP — 4 operation(s) for issue creators.
  name: PingCAP Issue Creators API
  phrasing_intents:
  - id: list-issue-creators
    intent: List who opens issues in a repo
    question: Who are the top issue creators in a GitHub repository?
  - id: list-countries-of-issue-creators
    intent: Map issue creators by country
    question: Which countries do the issue creators of a repo come from?
  - id: issue-creators-history
    intent: Show the trend of issue creators over time
    question: How has the number of issue creators in a repo changed over time?
  - id: list-organizations-of-issue-creators
    intent: List organizations of issue creators
    question: Which organizations do the issue creators of a repo belong to?
  phrasing_ops: 4
  slug: pingcap-issue-creators-api
- baseURL: https://iam.tidbapi.com/v1beta1
  baseurl_source: contract
  description: The Member API from PingCAP — 4 operation(s) for member.
  name: PingCAP Member API
  phrasing_intents:
  - id: getMembers
    intent: List members of my organization
    question: Who are the members of my TiDB Cloud organization?
  - id: postMembers
    intent: Invite members to an organization
    question: How do I invite new users to my organization?
  - id: postMembersBatchUpdate
    intent: Update roles of many members at once
    question: Can I change the roles of several members in one request?
  - id: deleteMembersByUserId
    intent: Remove a member from the organization
    question: How do I remove a member from my organization?
  - id: patchMembersByUserId
    intent: Update a member's roles
    question: How do I change one member's organization or project roles?
  - id: postMembersByUserIdResendInvitation
    intent: Resend an invitation to a member
    question: How do I resend an invitation to someone who hasn't accepted?
  phrasing_ops: 6
  slug: pingcap-member-api
- baseURL: https://dataservice.tidbapi.com
  baseurl_source: contract
  description: Get the OpenAPI specification of a Data App.
  name: PingCAP OpenAPI Specification API
  phrasing_intents:
  - id: APISpecification_GetApiSpec
    intent: Get a Data App's OpenAPI spec
    question: How do I get the OpenAPI specification for a Data App?
  phrasing_ops: 1
  slug: pingcap-openapi-specification-api
- baseURL: https://dedicated.tidbapi.com/v1beta1
  baseurl_source: contract
  description: Get private link service for a TiDB node group, create a private endpoint connection, list private endpoint connections, get a private endpoint connection, and delete a private endpoint connection.
  name: PingCAP Private Endpoint Connection API
  phrasing_intents:
  - id: PrivateEndpointConnectionService_GetPrivateLinkService
    intent: Get the private link service for a node group
    question: How do I find the private link service configuration for a TiDB node group?
  - id: PrivateEndpointConnectionService_ListPrivateEndpointConnections
    intent: List private endpoint connections
    question: Which private endpoint connections are attached to my TiDB node group?
  - id: PrivateEndpointConnectionService_CreatePrivateEndpointConnection
    intent: Create a private endpoint connection
    question: How do I connect my VPC to a TiDB node group over a private endpoint?
  - id: PrivateEndpointConnectionService_GetPrivateEndpointConnection
    intent: Get a private endpoint connection
    question: What state is a specific private endpoint connection in?
  - id: PrivateEndpointConnectionService_DeletePrivateEndpointConnection
    intent: Delete a private endpoint connection
    question: How do I disconnect a VPC from a TiDB node group by removing its private endpoint connection?
  phrasing_ops: 5
  slug: pingcap-private-endpoint-connection-api
- baseURL: https://api.tidbcloud.com
  baseurl_source: contract
  description: List projects.
  name: PingCAP Project API
  phrasing_intents:
  - id: ListProjects
    intent: List projects
    question: Which projects can I access?
  - id: CreateProject
    intent: Create a project
    question: How do I create a new project?
  phrasing_ops: 2
  slug: pingcap-project-api
- baseURL: https://serverless.tidbapi.com/v1beta1
  baseurl_source: declared
  description: The PublicShadowPoolService API from PingCAP — 1 operation(s) for publicshadowpoolservice.
  name: PingCAP Public Shadow Pool Service API
  phrasing_intents:
  - id: PublicShadowPoolService_RequireDatabase
    intent: Request a database for the public shadow pool
    question: How do I ask for a database to be provisioned for the public shadow pool?
  phrasing_ops: 1
  slug: pingcap-publicshadowpoolservice-api
- baseURL: https://api.ossinsight.io/v1
  baseurl_source: contract
  description: The Pull Request Creators API from PingCAP — 4 operation(s) for pull request creators.
  name: PingCAP Pull Request Creators API
  phrasing_intents:
  - id: list-pull-request-creators
    intent: List contributors by PR count
    question: Who are the top contributors to a GitHub repo by number of pull requests?
  - id: list-countries-of-pr-creators
    intent: List countries of PR creators
    question: Which countries do the contributors to a repo come from?
  - id: pull-request-creators-history
    intent: Show the trend of PR creators over time
    question: How has the number of pull request creators changed over time in a repo?
  - id: list-organizations-of-pr-creators
    intent: List organizations of PR creators
    question: Which organizations do the contributors to a repo belong to?
  phrasing_ops: 4
  slug: pingcap-pull-request-creators-api
- baseURL: https://dedicated.tidbapi.com/v1beta1
  baseurl_source: contract
  description: List regions, get a region, and list cloud providers and node specs of a region.
  name: PingCAP Region API
  phrasing_intents:
  - id: RegionService_ListRegions
    intent: List regions where clusters can be created
    question: Which cloud regions can I create a TiDB cluster in?
  - id: RegionService_GetRegion
    intent: Get a region's details
    question: What are the details of a specific region?
  - id: RegionService_ShowCloudProviders
    intent: List cloud providers for clusters
    question: Which cloud providers can I create a cluster on?
  - id: RegionService_ListNodeSpecs
    intent: List node specs available in a region
    question: Which node specs can I use to create or scale a cluster in a region?
  - id: RegionService_GetNodeSpec
    intent: Get a node spec's details
    question: What does a specific node spec include?
  phrasing_ops: 5
  slug: pingcap-region-api
- baseURL: https://api.tidbcloud.com
  baseurl_source: contract
  description: Get and create restore tasks for TiDB clusters. You can only restore data to a new cluster. For more information on restoration on TiDB Cloud, refer to [Restore](https://docs.pingcap.com/tidbcloud/bac
  name: PingCAP Restore API
  phrasing_intents:
  - id: ListRestoreTasks
    intent: List restore tasks in a project
    question: Which restore tasks have run in my project?
  - id: CreateRestoreTask
    intent: Restore a backup to a new cluster
    question: How do I restore a backup to a new cluster?
  - id: GetRestoreTask
    intent: Get a restore task
    question: Has my restore finished?
  phrasing_ops: 3
  slug: pingcap-restore-api
- baseURL: https://you.domain.com
  baseurl_source: contract
  description: source
  name: PingCAP Source API
  phrasing_intents:
  - id: DMAPICreateSource
    intent: Create and enable a data source
    question: How do I add a new data source to my DM cluster?
  - id: DMAPIGetSourceList
    intent: List data sources
    question: Which data sources are configured in my DM cluster?
  - id: DMAPIGetSource
    intent: Get a data source
    question: What configuration does a specific data source have?
  - id: DMAPIDeleteSource
    intent: Delete a data source
    question: How do I remove a data source from my cluster?
  - id: DMAPIUpdateSource
    intent: Update a data source
    question: How do I change the configuration of an existing data source?
  - id: DMAPIGetSourceStatus
    intent: Get a data source's status
    question: Is my data source currently running?
  - id: DMAPIEnableSource
    intent: Enable a data source
    question: How do I start a data source that is disabled?
  - id: DMAPIDisableSource
    intent: Disable a data source
    question: How do I pause a data source without deleting it?
  phrasing_ops: 14
  slug: pingcap-source-api
- baseURL: https://api.ossinsight.io/v1
  baseurl_source: contract
  description: The Stargazers API from PingCAP — 3 operation(s) for stargazers.
  name: PingCAP Stargazers API
  phrasing_intents:
  - id: list-countries-of-stargazers
    intent: List countries where stargazers are located
    question: Which countries do the stargazers of a repo come from?
  - id: stargazers-history
    intent: Get the stargazer trend for a repo
    question: How has the number of stargazers on a repo changed over time?
  - id: list-organizations-of-stargazers
    intent: List organizations of stargazers
    question: Which companies employ the stargazers of a repo?
  phrasing_ops: 3
  slug: pingcap-stargazers-api
- baseURL: https://you.domain.com
  baseurl_source: contract
  description: task
  name: PingCAP Task API
  phrasing_intents:
  - id: DMAPICreateTask
    intent: Create a data migration task
    question: How do I create a new data migration task?
  - id: DMAPIGetTaskList
    intent: List data migration tasks
    question: Which data migration tasks are configured in DM?
  - id: DMAPIGetTask
    intent: Get a data migration task
    question: What are the settings of one data migration task?
  - id: DMAPIDeleteTask
    intent: Delete a data migration task
    question: How do I delete a data migration task?
  - id: DMAPIUpdateTask
    intent: Update a data migration task
    question: How do I change the configuration of an existing data migration task?
  - id: DMAPIGetTaskStatus
    intent: Get a data migration task's status
    question: Is my data migration task running, paused or stopped?
  - id: DMAPIStartTask
    intent: Start a data migration task
    question: How do I start a data migration task?
  - id: DMAPIStopTask
    intent: Stop a data migration task
    question: How do I stop a data migration task?
  phrasing_ops: 21
  slug: pingcap-task-api
- baseURL: https://api.ossinsight.io/v1
  baseurl_source: contract
  conformant_ops: 1
  description: The Trends API from PingCAP — 1 operation(s) for trends.
  name: PingCAP Trends API
  phrasing_intents:
  - id: list-trending-repos
    intent: List trending open source repos
    question: Which open source repos are trending on GitHub right now?
  phrasing_ops: 1
  slug: pingcap-trends-api
- baseURL: https://docs.pingcap.com/ai/tidb-mcp-server/
  baseurl_source: declared
  description: The Account API from PingCAP — 3 operation(s) for account.
  name: PingCAP Account API
  phrasing_intents:
  - id: postCustomerSignupUrl
    intent: Create a signup URL for an MSP customer
    question: How do I generate a new signup link for a managed service provider customer?
  - id: getMspCustomers
    intent: List MSP customers
    question: Which customers are signed up under my managed service provider account?
  - id: getMspCustomersByCustomerOrgId
    intent: Get one MSP customer
    question: How do I look up a single managed service provider customer by org ID?
  phrasing_ops: 3
  slug: pingcap-account-api
- baseURL: https://docs.pingcap.com/ai/tidb-mcp-server/
  baseurl_source: declared
  description: Operations for translating natural language questions into SQL and executing them against TiDB Cloud clusters.
  name: PingCAP Chat2 Data API
  phrasing_intents:
  - id: generateAndExecuteSql
    intent: Generate and run SQL from a natural language question
    question: How do I turn a plain-English question into a SQL query that runs on my TiDB Cloud cluster?
  - id: suggestQuestions
    intent: Suggest natural language questions for a database
    question: What questions can I ask about the schema of my database?
  - id: generateAndExecuteSqlV2
    intent: Run a natural language question as an async SQL job
    question: How do I run a natural language question against a cluster asynchronously?
  - id: getJobStatus
    intent: Check the status of an async Chat2Query job
    question: Has my asynchronous Chat2Query job finished yet?
  phrasing_ops: 4
  slug: pingcap-chat2data-api
- baseURL: https://docs.pingcap.com/ai/tidb-mcp-server/
  baseurl_source: declared
  description: Operations for generating and managing AI summaries of database schemas used as context for SQL generation.
  name: PingCAP Data Summaries API
  phrasing_intents:
  - id: listDataSummaries
    intent: List data summaries
    question: Which databases have data summaries for my Chat2Query app?
  - id: createDataSummary
    intent: Generate a data summary for a database
    question: How do I get Chat2Query to learn a database's schema before I ask it SQL questions?
  - id: getDataSummary
    intent: Check a data summary's status
    question: Has my data summary finished generating yet?
  - id: updateDataSummary
    intent: Regenerate a data summary
    question: How do I refresh a data summary after I changed my database schema?
  - id: createDataSummaryV2
    intent: Summarize a cluster database's schema
    question: Can I get a data summary of my TiDB Cloud database schema?
  phrasing_ops: 5
  slug: pingcap-data-summaries-api
- baseURL: https://docs.pingcap.com/ai/tidb-mcp-server/
  baseurl_source: declared
  description: Endpoints for managing and inspecting DDL jobs, including ownership and history.
  name: PingCAP DDL API
  phrasing_intents:
  - id: getDdlHistory
    intent: List DDL job history
    question: Which schema changes have been run on my TiDB cluster?
  - id: resignDdlOwner
    intent: Resign the DDL owner role
    question: How do I force the current DDL owner to step down?
  phrasing_ops: 2
  slug: pingcap-ddl-api
- baseURL: https://docs.pingcap.com/ai/tidb-mcp-server/
  baseurl_source: declared
  description: Endpoints for downloading debug information and managing server diagnostics.
  name: PingCAP Diagnostics API
  phrasing_intents:
  - id: downloadDebugZip
    intent: Download a debug zip for support
    question: How do I collect heap and CPU profiles for a TiDB bug report?
  phrasing_ops: 1
  slug: pingcap-diagnostics-api
- baseURL: https://docs.pingcap.com/ai/tidb-mcp-server/
  baseurl_source: declared
  description: Endpoints for retrieving multi-version concurrency control (MVCC) key details for debugging.
  name: PingCAP MVCC API
  phrasing_intents:
  - id: getMvccByHandle
    intent: Show MVCC versions of a row by handle
    question: How do I see all versions of a row across transactions by its handle?
  - id: getMvccByHexKey
    intent: Show MVCC history of a raw encoded key
    question: How do I look up MVCC history for a raw key from TiKV region info?
  phrasing_ops: 2
  slug: pingcap-mvcc-api
- baseURL: https://docs.pingcap.com/ai/tidb-mcp-server/
  baseurl_source: declared
  description: Endpoints for retrieving database and table schema information from the TiDB information schema.
  name: PingCAP Schema API
  phrasing_intents:
  - id: getAllSchemas
    intent: List all database schemas
    question: Which databases does my TiDB instance know about?
  - id: getDatabaseSchema
    intent: Get the schema of one database
    question: What tables and columns exist in a particular database?
  - id: getTableSchema
    intent: Get a table's full schema
    question: What column types and indexes does a specific table have?
  - id: getTableByID
    intent: Look up a table by its ID
    question: How do I find which database and table a table ID belongs to?
  phrasing_ops: 4
  slug: pingcap-schema-api
- baseURL: https://docs.pingcap.com/ai/tidb-mcp-server/
  baseurl_source: declared
  description: Operations for creating and managing multi-round conversational chat sessions.
  name: PingCAP Sessions API
  phrasing_intents:
  - id: createChatSession
    intent: Start a chat session for Chat2Query
    question: How do I start a multi-round chat session to ask follow-up questions about my data?
  phrasing_ops: 1
  slug: pingcap-sessions-api
- baseURL: https://docs.pingcap.com/ai/tidb-mcp-server/
  baseurl_source: declared
  description: Endpoints for retrieving and modifying TiDB server runtime settings.
  name: PingCAP Settings API
  phrasing_intents:
  - id: getSettings
    intent: Get TiDB server runtime settings
    question: What log level and DDL slow threshold is my TiDB server running at?
  - id: updateSettings
    intent: Change TiDB server runtime settings
    question: Can I raise the DDL slow threshold without restarting TiDB?
  phrasing_ops: 2
  slug: pingcap-settings-api
- baseURL: https://docs.pingcap.com/ai/tidb-mcp-server/
  baseurl_source: declared
  description: Operations for refining and improving previously generated SQL queries.
  name: PingCAP SQL Refinement API
  phrasing_intents:
  - id: refineSql
    intent: Improve a generated SQL query
    question: Can I fix a generated SQL query without asking for a new one?
  phrasing_ops: 1
  slug: pingcap-sql-refinement-api
- baseURL: https://docs.pingcap.com/ai/tidb-mcp-server/
  baseurl_source: declared
  description: Endpoints for exporting optimizer statistics used for query planning.
  name: PingCAP Statistics API
  phrasing_intents:
  - id: dumpTableStats
    intent: Dump table statistics
    question: How do I get the histogram and count-min sketch stats for a table?
  phrasing_ops: 1
  slug: pingcap-statistics-api
- baseURL: https://docs.pingcap.com/ai/tidb-mcp-server/
  baseurl_source: declared
  description: Endpoints for retrieving the operational status of the TiDB server instance.
  name: PingCAP Status API
  phrasing_intents:
  - id: getServerStatus
    intent: Check the TiDB server's operational status
    question: Is my TiDB server up and accepting connections?
  - id: getMetrics
    intent: Get Prometheus metrics for the TiDB server
    question: How do I scrape Prometheus metrics from my TiDB server?
  - id: getServerInfo
    intent: Get information about one TiDB server
    question: What version and IP address does this TiDB server report?
  - id: getAllServersInfo
    intent: Get information about all TiDB servers in the cluster
    question: Which TiDB servers are running in my cluster?
  phrasing_ops: 4
  slug: pingcap-status-api
- baseURL: https://docs.pingcap.com/ai/tidb-mcp-server/
  baseurl_source: declared
  description: Manage the lifecycle and configuration of TiDB Cloud Premium instances, including passwords, CA certificates, and cloud provider information.
  name: PingCAP TiDB Cloud Premium Instance API
  phrasing_intents:
  - id: TidbService_ListTidbs
    intent: List TiDB Cloud Premium instances
    question: Which TiDB Cloud Premium instances exist in my organization?
  - id: TidbService_CreateTidb
    intent: Create a TiDB Cloud Premium instance
    question: How do I spin up a new TiDB Cloud Premium instance?
  - id: TidbService_GetTidb
    intent: Get a TiDB Cloud Premium instance
    question: What are the details of one Premium instance?
  - id: TidbService_DeleteTidb
    intent: Delete a TiDB Cloud Premium instance
    question: How do I delete a Premium instance?
  - id: TidbService_UpdateTidb
    intent: Update a TiDB Cloud Premium instance
    question: Can I change the name or max RCU of an existing Premium instance?
  - id: TidbService_ResetRootPassword
    intent: Reset the root password of a Premium instance
    question: How do I reset the root password of a Premium instance?
  - id: TidbService_GetCloudProviderInfo
    intent: Get cloud provider info for a Premium instance
    question: What cloud account and external ID does a Premium instance use?
  - id: TidbService_GetCaCertificateDownloadUrl
    intent: Get the CA certificate download URL for a Premium instance
    question: Where do I download the CA certificate to connect to a Premium instance over TLS?
  phrasing_ops: 8
  slug: pingcap-tidb-cloud-premium-instance-api
artifact_total: 97
collections:
- collection_type: open
  name: IAM System OPEN API Key API
  slug: open-pingcap-api-key-api
- collection_type: open
  name: IAM System OPEN Audit Log API
  slug: open-pingcap-audit-log-api
- collection_type: open
  name: TiDB Cloud Backup API
  slug: open-pingcap-backup-api
- collection_type: open
  name: System OPEN Billing API
  slug: open-pingcap-billing-api
- collection_type: open
  name: TiDB Cloud Starter and Essential Branch API
  slug: open-pingcap-branch-api
- collection_type: open
  name: TiDB Cloud Dedicated Changefeed API
  slug: open-pingcap-changefeed-api
- collection_type: open
  name: TiDB Cloud Data Service OPEN Chat2 Query API
  slug: open-pingcap-chat2query-api
- collection_type: open
  name: Pingcap Cluster API
  slug: open-pingcap-cluster-api
- collection_type: open
  name: OSSInsight Public Collections API
  slug: open-pingcap-collections-api
- collection_type: open
  name: TiDB Cloud Data Service OPEN Data API Key API
  slug: open-pingcap-data-api-key-api
- collection_type: open
  name: TiDB Cloud Data Service OPEN Data App API
  slug: open-pingcap-data-app-api
- collection_type: open
  name: TiDB Cloud Data Service OPEN Data Source API
  slug: open-pingcap-data-source-api
- collection_type: open
  name: TiDB Cloud Data Service OPEN Deployment API
  slug: open-pingcap-deployment-api
- collection_type: open
  name: DM OpenAPI Doc API
  slug: open-pingcap-doc-api
- collection_type: open
  name: TiDB Cloud Data Service OPEN Endpoint API
  slug: open-pingcap-endpoint-api
- collection_type: open
  name: TiDB Cloud Starter and Essential Export API
  slug: open-pingcap-export-api
- collection_type: open
  name: Pingcap Import API
  slug: open-pingcap-import-api
- collection_type: open
  name: TiDB Cloud Dedicated Integration API
  slug: open-pingcap-integration-api
- collection_type: open
  name: OSSInsight Public Issue Creators API
  slug: open-pingcap-issue-creators-api
- collection_type: open
  name: IAM System OPEN Member API
  slug: open-pingcap-member-api
- collection_type: open
  name: TiDB Cloud Data Service OPEN OpenAPI Specification API
  slug: open-pingcap-openapi-specification-api
- collection_type: open
  name: TiDB Cloud Dedicated Private Endpoint Connection API
  slug: open-pingcap-private-endpoint-connection-api
- collection_type: open
  name: TiDB Cloud Project API
  slug: open-pingcap-project-api
- collection_type: open
  name: Control Plane Internal Public Shadow Pool Service API
  slug: open-pingcap-publicshadowpoolservice-api
- collection_type: open
  name: OSSInsight Public Pull Request Creators API
  slug: open-pingcap-pull-request-creators-api
- collection_type: open
  name: TiDB Cloud Dedicated Region API
  slug: open-pingcap-region-api
- collection_type: open
  name: TiDB Cloud Restore API
  slug: open-pingcap-restore-api
- collection_type: open
  name: DM OpenAPI DOC Source API
  slug: open-pingcap-source-api
- collection_type: open
  name: OSSInsight Public Stargazers API
  slug: open-pingcap-stargazers-api
- collection_type: open
  name: DM OpenAPI DOC Task API
  slug: open-pingcap-task-api
- collection_type: open
  name: OSSInsight Public Trends API
  slug: open-pingcap-trends-api
common:
- group: commercial
  href: https://artifacts.apis.io/pingcap/plans/pingcap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pingcap-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.pingcap.com/feed/
- group: other
  href: https://artifacts.apis.io/pingcap/overlays/tidb-premium-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tidb-premium-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pingcap/overlays/tidb-msp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tidb-msp-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pingcap/capabilities/pingcap-capability-edges.yml
  title: PingCAP Business Capability Map
  type: CapabilityMap
  url: capabilities/pingcap-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/pingcap/pytidb/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/pingcap/pytidb/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/pingcap/pytidb/blob/main/CONTRIBUTING.md
- group: other
  href: https://artifacts.apis.io/pingcap/overlays/pingcap-ossinsight-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pingcap-ossinsight-overlay.yaml
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/pingcap/pytidb/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/pingcap/agentic-access/pingcap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pingcap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pingcap/security/pingcap-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pingcap-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.pingcap.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.pingcap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pingcap.com/tidbcloud/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pingcap.com/tidbcloud/api-overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pingcap.com/tidbcloud/tidb-cloud-quickstart/
- group: operate
  title: ''
  type: Support
  url: https://tidb.support.pingcap.com/servicedesk/customer/portals
- group: operate
  title: ''
  type: HelpCenter
  url: https://tidb.support.pingcap.com/servicedesk/customer/portals
- group: company
  title: ''
  type: Blog
  url: https://www.pingcap.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pingcap
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/pingcap/tidb
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pingcap.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://tidbcloud.com/free-trial
- group: start
  title: ''
  type: Login
  url: https://tidbcloud.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pingcap.com/legal/tidb-cloud-services-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pingcap.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.pingcap.com/trust-hub/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.pingcap.com/trust-hub/
- group: operate
  title: ''
  type: SLA
  url: https://www.pingcap.com/legal/service-level-agreement-for-tidb-cloud-services/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tidbcloud.com/
- group: auth
  title: ''
  type: Security
  url: https://www.pingcap.com/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.pingcap.com/tidbcloud/tidb-cloud-release-notes/
- group: operate
  title: ''
  type: Community
  url: https://discord.com/invite/KVRZBR2DrG
- group: agent
  href: https://artifacts.apis.io/pingcap/llms/pingcap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pingcap-llms.txt
- group: agent
  href: https://artifacts.apis.io/pingcap/well-known/pingcap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pingcap-well-known.yml
- group: build
  href: https://artifacts.apis.io/pingcap/packages/pingcap-packages.yml
  title: ''
  type: Packages
  url: packages/pingcap-packages.yml
- group: build
  href: https://artifacts.apis.io/pingcap/packages/pingcap-packages.yml
  title: ''
  type: SDKs
  url: packages/pingcap-packages.yml
- group: build
  href: https://artifacts.apis.io/pingcap/cli/pingcap-cli.yml
  title: ''
  type: CLI
  url: cli/pingcap-cli.yml
- group: start
  href: https://artifacts.apis.io/pingcap/sandbox/pingcap-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pingcap-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/pingcap/mcp/pingcap-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pingcap-mcp.yml
- group: build
  href: https://artifacts.apis.io/pingcap/mcp/pingcap-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pingcap-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pingcap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/pingcap/authentication/pingcap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pingcap-authentication.yml
- group: design
  href: https://artifacts.apis.io/pingcap/conventions/pingcap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pingcap-conventions.yml
- group: operate
  href: https://artifacts.apis.io/pingcap/rate-limits/pingcap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pingcap-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/pingcap/errors/pingcap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pingcap-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pingcap/errors/pingcap-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/pingcap-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pingcap/lifecycle/pingcap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pingcap-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pingcap/conformance/pingcap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pingcap-conformance.yml
- group: design
  href: https://artifacts.apis.io/pingcap/data-model/pingcap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pingcap-data-model.yml
- group: auth
  href: https://artifacts.apis.io/pingcap/security/pingcap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pingcap-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pingcap/security/pingcap-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pingcap-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/pingcap/changelog/pingcap-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pingcap-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/pingcap/terms/pingcap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pingcap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pingcap/privacy/pingcap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pingcap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pingcap/compliance/pingcap-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pingcap-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/pingcap/data-license/pingcap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pingcap-data-license.yml
created: '2026-08-02'
description: PingCAP is the company behind TiDB, an open-source, MySQL-compatible distributed SQL database built for hybrid transactional and analytical processing (HTAP), horizontal scale-out, Raft-based strong consistency, and vector search for AI workloads. PingCAP operates TiDB Cloud, the fully managed DBaaS delivered in Starter, Essential, Premium, Dedicated, BYOC and Lake tiers across AWS, Google Cloud, Azure and Alibaba Cloud. Developers manage the platform programmatically through the TiDB Cloud REST API family (cluster, branch, import, export, changefeed, IAM, billing and Data Service surfaces), the `ticloud` CLI, a Terraform provider, the TiDB Cloud Serverless JavaScript driver, the PyTiDB Python SDK, and an official TiDB MCP Server for agents. PingCAP also publishes OpenAPI for the TiDB Data Migration (DM) control plane and the OSS Insight public API.
finops:
- has_sources: true
  method: derived
  name: PingCAP Finops
  primary_unit: compute
  service_category: ''
  slug: pingcap-finops
  template: false
image: https://static.pingcap.com/files/2024/09/11005522/Homepage-Ad.png
json_schemas:
- name: TiDB Cloud Cluster
  property_count: 14
  slug: tidb-cluster
- name: TiDB Cloud Data Service
  property_count: 6
  slug: tidb-data-service
layout: provider
mcp_servers:
- description: MCP server; 7 tools listed.
  name: PingCAP MCP Server
  slug: tidb-mcp-server
modified: '2026-10-06'
name: PingCAP
nav: Providers
network: true
overview: 'PingCAP publishes 22 API contracts, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including API Key API, Audit Log API, Backup API, and 42 more. Tagged areas include Distributed SQL, Database, tidb, HTAP, and MySQL Compatible.


  The PingCAP catalog on APIs.io includes 1 Spectral governance ruleset.


  PingCAP''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 51 more developer resources.'
plans:
- name: PingCAP Plans Pricing
  plan_count: 8
  slug: pingcap-plans-pricing
- name: PingCAP Price Estimates
  plan_count: 0
  slug: pingcap-price-estimates
random_paper: 18
rate_limits:
- limit_count: 1
  name: PingCAP Rate Limits
  slug: pingcap-rate-limits
- limit_count: 6
  name: Tidb Rate Limits
  slug: tidb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: PingCAP API Rules
  rule_count: 54
  severity_counts:
    error: 29
    hint: 0
    info: 6
    warn: 19
  slug: pingcap-rules
score:
  band: exemplar
  composite: 71.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: base
      contribution: -2.02
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 70.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.65
  coverage:
    artifact_dirs: 41
    catalog_earned: 71.5
    catalog_earned_first_party: 24.0
    catalog_gap: 43.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 58.3
    developer_ergonomics: 86.0
    discoverability: 76.7
    operational_transparency: 76.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 50.0
  previous_composite: 71.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 89.2
      derived: 0
      marker_coverage: 0.0
      total: 44
    mcp: first-party
    skills: first-party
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
    score: 11.1
screenshot: https://apis.io/screenshots/pingcap/pingcap-2026-08-17T081238.png
security:
- kind: authentication
  name: PingCAP Authentication
  slug: pingcap-authentication
  summary_line: http · 4 schemes
- kind: authentication
  name: Tidb Authentication
  slug: tidb-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PingCAP Domain Security
  slug: pingcap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PingCAP Vulnerability Disclosure
  slug: pingcap-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: PingCAP Trust Center
  slug: pingcap-trust-center
  summary_line: ISO 27001, ISO 27701, SOC 2, PCI DSS, GDPR, HIPAA, EU-US Data Privacy Framework
skill_count: 6
skills:
- name: mysql
  slug: pingcap-agent-rules-mysql
  url: https://artifacts.apis.io/pingcap/skills/pingcap-agent-rules-mysql.md
- name: pytidb
  slug: pingcap-agent-rules-pytidb
  url: https://artifacts.apis.io/pingcap/skills/pingcap-agent-rules-pytidb.md
- name: tidb-cloud-zero
  slug: pingcap-agent-rules-tidb-cloud-zero
  url: https://artifacts.apis.io/pingcap/skills/pingcap-agent-rules-tidb-cloud-zero.md
- name: tidb-query-tuning
  slug: pingcap-agent-rules-tidb-query-tuning
  url: https://artifacts.apis.io/pingcap/skills/pingcap-agent-rules-tidb-query-tuning.md
- name: tidb-zero
  slug: pingcap-tidbcloud-tidb-zero
  url: https://artifacts.apis.io/pingcap/skills/pingcap-tidbcloud-tidb-zero.md
- name: tidbcloud-manager
  slug: pingcap-tidbcloud-tidbcloud-manager
  url: https://artifacts.apis.io/pingcap/skills/pingcap-tidbcloud-tidbcloud-manager.md
slug: pingcap
tags:
- Distributed SQL
- Database
- tidb
- HTAP
- MySQL Compatible
- Cloud Database
- Database-as-a-Service
- Vector Search
- Data Migration
- Change Data Capture
- Open Source
- Infrastructure
website: https://www.pingcap.com/
---
