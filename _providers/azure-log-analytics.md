---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 3
  name: Azure Log Analytics Agentic Access
  operation_count: 91
  slug: azure-log-analytics-agentic-access
  summary_line: 91 operations · 51 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.loganalytics.azure.com/v1
  baseurl_source: declared
  description: Manage workspace tables
  name: Azure Log Analytics Tables API
  phrasing_intents:
  - id: Tables_ListByWorkspace
    intent: List tables in a Log Analytics workspace
    question: What tables exist in my Log Analytics workspace?
  - id: Tables_Get
    intent: Get a Log Analytics workspace table
    question: How do I read the schema of one table in my Log Analytics workspace?
  - id: Tables_CreateOrUpdate
    intent: Create or replace a Log Analytics table
    question: How do I create a new table in a Log Analytics workspace?
  - id: Tables_Update
    intent: Update a Log Analytics table
    question: Can I change the properties of an existing Log Analytics table?
  - id: Tables_Delete
    intent: Delete a Log Analytics table
    question: How do I delete a table from my Log Analytics workspace?
  - id: Tables_CancelSearch
    intent: Cancel a running search on a Log Analytics table
    question: How do I stop a long-running query against a Log Analytics table?
  - id: Tables_Migrate
    intent: Migrate a Log Analytics table to custom logs
    question: How do I migrate a table from the Data Collector API to custom logs?
  phrasing_ops: 7
  slug: azure-log-analytics-tables-api
- baseURL: https://api.loganalytics.azure.com/v1
  baseurl_source: declared
  description: Manage Log Analytics workspaces
  name: Azure Log Analytics Workspaces API
  phrasing_intents:
  - id: Workspaces_List
    intent: List Log Analytics workspaces in a subscription
    question: Which Log Analytics workspaces exist across my whole subscription?
  - id: Workspaces_Failover
    intent: Fail over a workspace to its replication location
    question: How do I activate failover for a Log Analytics workspace?
  - id: Workspaces_ListByResourceGroup
    intent: List Log Analytics workspaces in a resource group
    question: What workspaces are in one resource group?
  - id: Workspaces_Get
    intent: Get a Log Analytics workspace
    question: How do I look up one Log Analytics workspace by name?
  - id: Workspaces_CreateOrUpdate
    intent: Create or update a Log Analytics workspace
    question: How do I create a new Log Analytics workspace?
  - id: Workspaces_Update
    intent: Update a Log Analytics workspace
    question: How do I change the tags on an existing workspace?
  - id: Workspaces_Delete
    intent: Delete a Log Analytics workspace
    question: How do I delete a Log Analytics workspace?
  - id: Workspaces_Failback
    intent: Fail back a workspace from its replication location
    question: How do I switch a workspace back from its replication location?
  phrasing_ops: 20
  slug: azure-log-analytics-workspaces-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AvailableServiceTiers API from Azure Log Analytics — 1 operation(s) for availableservicetiers.
  name: Azure Log Analytics Available Service Tiers API
  phrasing_intents:
  - id: AvailableServiceTiers_ListByWorkspace
    intent: List available service tiers for a workspace
    question: Which Log Analytics service tiers can I choose for my workspace?
  phrasing_ops: 1
  slug: azure-log-analytics-availableservicetiers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Clusters API from Azure Log Analytics — 3 operation(s) for clusters.
  name: Azure Log Analytics Clusters API
  phrasing_intents:
  - id: Clusters_List
    intent: List Log Analytics clusters in a subscription
    question: Which Log Analytics clusters exist across my whole subscription?
  - id: Clusters_ListByResourceGroup
    intent: List Log Analytics clusters in a resource group
    question: What Log Analytics clusters live in one resource group?
  - id: Clusters_Get
    intent: Get a Log Analytics cluster
    question: How do I look up one Log Analytics cluster by name?
  - id: Clusters_CreateOrUpdate
    intent: Create or replace a Log Analytics cluster
    question: How do I create a new Log Analytics cluster?
  - id: Clusters_Update
    intent: Update a Log Analytics cluster
    question: Can I change the SKU of an existing Log Analytics cluster?
  - id: Clusters_Delete
    intent: Delete a Log Analytics cluster
    question: How do I delete a Log Analytics cluster?
  phrasing_ops: 6
  slug: azure-log-analytics-clusters-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DeletedWorkspaces API from Azure Log Analytics — 2 operation(s) for deletedworkspaces.
  name: Azure Log Analytics Deleted Workspaces API
  phrasing_intents:
  - id: DeletedWorkspaces_List
    intent: List recently deleted Log Analytics workspaces
    question: Which Log Analytics workspaces were deleted in my subscription and can still be recovered?
  - id: DeletedWorkspaces_ListByResourceGroup
    intent: List recently deleted Log Analytics workspaces
    question: Which Log Analytics workspaces were deleted in my resource group?
  phrasing_ops: 2
  slug: azure-log-analytics-deletedworkspaces-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IntelligencePacks API from Azure Log Analytics — 3 operation(s) for intelligencepacks.
  name: Azure Log Analytics Intelligence Packs API
  phrasing_intents:
  - id: IntelligencePacks_List
    intent: List intelligence packs in a workspace
    question: Which Log Analytics intelligence packs are enabled in my workspace?
  - id: IntelligencePacks_Disable
    intent: Disable an intelligence pack
    question: How do I turn off an intelligence pack in a Log Analytics workspace?
  - id: IntelligencePacks_Enable
    intent: Enable an intelligence pack
    question: How do I turn on an intelligence pack for my Log Analytics workspace?
  phrasing_ops: 3
  slug: azure-log-analytics-intelligencepacks-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LinkedServices API from Azure Log Analytics — 2 operation(s) for linkedservices.
  name: Azure Log Analytics Linked Services API
  phrasing_intents:
  - id: LinkedServices_ListByWorkspace
    intent: List linked services in a Log Analytics workspace
    question: Which linked services are configured in my Log Analytics workspace?
  - id: LinkedServices_Get
    intent: Get a linked service in a workspace
    question: How do I view one linked service in my workspace?
  - id: LinkedServices_CreateOrUpdate
    intent: Create or update a linked service
    question: How do I link a storage account or event hub to my workspace?
  - id: LinkedServices_Delete
    intent: Delete a linked service
    question: How do I unlink a storage account from my workspace?
  phrasing_ops: 4
  slug: azure-log-analytics-linkedservices-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LinkedStorageAccounts API from Azure Log Analytics — 2 operation(s) for linkedstorageaccounts.
  name: Azure Log Analytics Linked Storage Accounts API
  phrasing_intents:
  - id: LinkedStorageAccounts_ListByWorkspace
    intent: List linked storage accounts for a workspace
    question: Which storage accounts are linked to my Log Analytics workspace?
  - id: LinkedStorageAccounts_Get
    intent: Get linked storage accounts of one data source type
    question: How do I see the storage accounts linked to a workspace for one data source type?
  - id: LinkedStorageAccounts_CreateOrUpdate
    intent: Link storage accounts to a workspace
    question: How do I link a storage account to a Log Analytics workspace?
  - id: LinkedStorageAccounts_Delete
    intent: Unlink storage accounts from a workspace
    question: How do I unlink storage accounts from a workspace?
  phrasing_ops: 4
  slug: azure-log-analytics-linkedstorageaccounts-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterConfigurations API from Azure Log Analytics — 3 operation(s) for networksecurityperimeterconfigurations.
  name: Azure Log Analytics Network Security Perimeter Configurations API
  phrasing_intents:
  - id: Workspaces_ListNSP
    intent: List network security perimeter configurations
    question: Which network security perimeter configurations exist in my Log Analytics workspace?
  - id: Workspaces_GetNSP
    intent: Get a network security perimeter configuration
    question: What are the settings of one network security perimeter configuration?
  - id: Workspaces_ReconcileNSP
    intent: Reconcile a network security perimeter configuration
    question: How do I reconcile a network security perimeter configuration with its target state?
  phrasing_ops: 3
  slug: azure-log-analytics-networksecurityperimeterconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Log Analytics — 1 operation(s) for operations.
  name: Azure Log Analytics Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List Log Analytics management operations
    question: Which management operations does the Log Analytics resource provider support?
  phrasing_ops: 1
  slug: azure-log-analytics-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The StorageInsights API from Azure Log Analytics — 2 operation(s) for storageinsights.
  name: Azure Log Analytics Storage Insights API
  phrasing_intents:
  - id: StorageInsightConfigs_ListByWorkspace
    intent: List storage insights in a Log Analytics workspace
    question: Which storage accounts are connected to my Log Analytics workspace?
  - id: StorageInsightConfigs_Get
    intent: Get a storage insight config
    question: What storage accounts does one storage insight connect to?
  - id: StorageInsightConfigs_CreateOrUpdate
    intent: Create or update a storage insight
    question: How do I connect a storage account to Log Analytics for storage insights?
  - id: StorageInsightConfigs_Delete
    intent: Delete a storage insight
    question: Can I disconnect a storage account from Log Analytics by removing its storage insight?
  phrasing_ops: 4
  slug: azure-log-analytics-storageinsights-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Log Analytics — 6 operation(s) for subscriptions.
  name: Azure Log Analytics Subscriptions API
  phrasing_intents:
  - id: QueryPacks_List
    intent: List all Log Analytics query packs in a subscription
    question: Which Log Analytics query packs exist across my whole subscription?
  - id: QueryPacks_ListByResourceGroup
    intent: List Log Analytics query packs in a resource group
    question: What query packs are in one resource group?
  - id: QueryPacks_CreateOrUpdateWithoutName
    intent: Create a query pack without naming it
    question: Can I create a query pack without giving it a name in the request body?
  - id: QueryPacks_Get
    intent: Get a Log Analytics query pack
    question: How do I read one Log Analytics query pack by name?
  - id: QueryPacks_CreateOrUpdate
    intent: Create or update a Log Analytics query pack
    question: How do I create a Log Analytics query pack with a name?
  - id: QueryPacks_UpdateTags
    intent: Update tags on a Log Analytics query pack
    question: Can I change the tags on a Log Analytics query pack?
  - id: QueryPacks_Delete
    intent: Delete a Log Analytics query pack
    question: How do I delete a Log Analytics query pack?
  - id: Queries_List
    intent: List queries in a Log Analytics query pack
    question: What queries are defined inside a Log Analytics query pack?
  phrasing_ops: 13
  slug: azure-log-analytics-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SummaryRules API from Azure Log Analytics — 5 operation(s) for summaryrules.
  name: Azure Log Analytics Summary Rules API
  phrasing_intents:
  - id: SummaryLogs_ListByWorkspace
    intent: List summary logs in a Log Analytics workspace
    question: Which summary logs are configured in my Log Analytics workspace?
  - id: SummaryLogs_Get
    intent: Get a summary log rule
    question: What are the settings of one summary log rule?
  - id: SummaryLogs_CreateOrUpdate
    intent: Create or update a summary log rule
    question: How do I create a summary log rule for my Log Analytics workspace?
  - id: SummaryLogs_Delete
    intent: Delete a summary log rule
    question: How do I delete a summary log rule?
  - id: SummaryLogs_RetryBin
    intent: Retry a failed summary log bin
    question: Can I retry a summary log bin that failed?
  - id: SummaryLogs_Start
    intent: Start an inactive summary log rule
    question: How do I start a summary log rule that is currently inactive?
  - id: SummaryLogs_Stop
    intent: Stop an active summary log rule
    question: How do I stop a summary log rule that is currently running?
  phrasing_ops: 7
  slug: azure-log-analytics-summaryrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Async Operations API from Azure Log Analytics — 1 operation(s) for async operations.
  name: Azure Log Analytics Async Operations API
  phrasing_intents:
  - id: OperationStatuses_Get
    intent: Check the status of an async Log Analytics operation
    question: Has my long-running Log Analytics operation finished?
  phrasing_ops: 1
  slug: azure-log-analytics-async-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Data Export API from Azure Log Analytics — 2 operation(s) for data export.
  name: Azure Log Analytics Data Export API
  phrasing_intents:
  - id: DataExports_ListByWorkspace
    intent: List data export rules in a workspace
    question: Which data export rules are configured in my Log Analytics workspace?
  - id: DataExports_Get
    intent: Get a data export rule
    question: How do I view the settings of one data export rule?
  - id: DataExports_CreateOrUpdate
    intent: Create or update a data export rule
    question: How do I export data from my Log Analytics workspace to a storage account?
  - id: DataExports_Delete
    intent: Delete a data export rule
    question: How do I stop exporting data by deleting a data export rule?
  phrasing_ops: 4
  slug: azure-log-analytics-data-export-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Data Sources API from Azure Log Analytics — 2 operation(s) for data sources.
  name: Azure Log Analytics Data Sources API
  phrasing_intents:
  - id: DataSources_ListByWorkspace
    intent: List data sources in a Log Analytics workspace
    question: Which data sources are connected to my Log Analytics workspace?
  - id: DataSources_Get
    intent: Get a Log Analytics data source
    question: How do I look up one data source in a workspace?
  - id: DataSources_CreateOrUpdate
    intent: Create or update a Log Analytics data source
    question: How do I add a new data source to a Log Analytics workspace?
  - id: DataSources_Delete
    intent: Delete a Log Analytics data source
    question: How do I remove a data source from a Log Analytics workspace?
  phrasing_ops: 4
  slug: azure-log-analytics-data-sources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Saved Searches API from Azure Log Analytics — 2 operation(s) for saved searches.
  name: Azure Log Analytics Saved Searches API
  phrasing_intents:
  - id: SavedSearches_ListByWorkspace
    intent: List saved searches in a workspace
    question: What saved searches are saved in my Log Analytics workspace?
  - id: SavedSearches_Get
    intent: Get a saved search
    question: How do I read the definition of one saved search?
  - id: SavedSearches_CreateOrUpdate
    intent: Create or update a saved search
    question: How do I save a new Kusto query as a saved search?
  - id: SavedSearches_Delete
    intent: Delete a saved search
    question: How do I delete a saved search from a workspace?
  phrasing_ops: 4
  slug: azure-log-analytics-saved-searches-api
arazzos:
- description: List saved searches, inspect one, then delete it if it is uncategorized.
  name: Azure Log Analytics Audit and Clean Up a Saved Search
  slug: azure-log-analytics-audit-and-cleanup-saved-search-workflow
- description: Create a workspace, add a baseline custom table, then read the table back.
  name: Azure Log Analytics Create Workspace and Baseline Custom Table
  slug: azure-log-analytics-create-workspace-and-baseline-table-workflow
- description: Discover subscription workspaces, then run one KQL query spanning several of them.
  name: Azure Log Analytics Cross-Workspace Query
  slug: azure-log-analytics-cross-workspace-query-workflow
- description: Find a workspace in a subscription, confirm it, then run a KQL query against it.
  name: Azure Log Analytics Discover and Query Workspace
  slug: azure-log-analytics-discover-and-query-workspace-workflow
- description: Confirm a target table exists, upload logs via a DCR, then query to verify.
  name: Azure Log Analytics Ingest Logs and Verify
  slug: azure-log-analytics-ingest-and-verify-workflow
- description: List a workspace's saved searches, fetch one's KQL, then execute it.
  name: Azure Log Analytics Browse Saved Searches and Run One
  slug: azure-log-analytics-list-saved-searches-and-run-workflow
- description: List a workspace's tables, inspect one table's schema, then query that table.
  name: Azure Log Analytics Inspect Table Schema then Query
  slug: azure-log-analytics-list-tables-then-query-workflow
- description: Run a KQL query to validate it, then persist it as a saved search.
  name: Azure Log Analytics Validate then Save a KQL Query
  slug: azure-log-analytics-promote-query-to-saved-search-workflow
- description: Create a custom table, upload logs through a DCR, then query the table to verify.
  name: Azure Log Analytics Provision Custom Table then Ingest and Verify
  slug: azure-log-analytics-provision-table-and-ingest-workflow
- description: Confirm a workspace exists, then run a KQL query via the GET query endpoint.
  name: Azure Log Analytics Query Workspace by Name (GET)
  slug: azure-log-analytics-query-workspace-by-name-workflow
- description: Narrow workspaces to a resource group, resolve one, then run a KQL query.
  name: Azure Log Analytics Resolve Workspace by Resource Group and Run KQL
  slug: azure-log-analytics-resolve-workspace-and-run-kql-workflow
- description: Fetch a saved search's KQL definition, then execute it against the workspace.
  name: Azure Log Analytics Run a Saved Search
  slug: azure-log-analytics-saved-search-to-query-workflow
- description: Read a workspace's current retention, patch it, then read it back to confirm.
  name: Azure Log Analytics Update Workspace Retention and Verify
  slug: azure-log-analytics-update-workspace-retention-workflow
- description: Resolve a workspace, then list its tables and its saved searches together.
  name: Azure Log Analytics Workspace Inventory Report
  slug: azure-log-analytics-workspace-inventory-report-workflow
artifact_total: 127
collections:
- collection_type: postman
  name: Azure Log Analytics Ingestion API
  slug: postman-azure-log-analytics-ingestion-api
- collection_type: postman
  name: Azure Log Analytics Management API
  slug: postman-azure-log-analytics-management-api
- collection_type: postman
  name: Azure Log Analytics Query API
  slug: postman-azure-log-analytics-query-api
- collection_type: open
  name: Azure Log Analytics Ingestion API
  slug: open-azure-log-analytics-ingestion-api
- collection_type: open
  name: Azure Log Analytics Ingestion Query API
  slug: open-azure-log-analytics-query-api
- collection_type: open
  name: Azure Log Analytics Ingestion Saved Searches API
  slug: open-azure-log-analytics-saved-searches-api
- collection_type: open
  name: Azure Log Analytics Ingestion Tables API
  slug: open-azure-log-analytics-tables-api
- collection_type: open
  name: Azure Log Analytics Ingestion Workspaces API
  slug: open-azure-log-analytics-workspaces-api
common:
- group: build
  href: https://artifacts.apis.io/azure-log-analytics/cli/azure-log-analytics-cli.yml
  title: ''
  type: CLI
  url: cli/azure-log-analytics-cli.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/conventions/azure-log-analytics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/azure-log-analytics-conventions.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/lifecycle/azure-log-analytics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/azure-log-analytics-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/azure-log-analytics/rate-limits/azure-log-analytics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/azure-log-analytics-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/rules/azure-log-analytics-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-log-analytics-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/rules/azure-log-analytics-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-log-analytics-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/rules/azure-log-analytics-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-log-analytics-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/json-ld/azure-log-analytics-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/azure-log-analytics-context.jsonld
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/vocabulary/azure-log-analytics-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/azure-log-analytics-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/data-model/azure-log-analytics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/azure-log-analytics-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/errors/azure-log-analytics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/azure-log-analytics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/conformance/azure-log-analytics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/azure-log-analytics-conformance.yml
- group: agent
  href: https://artifacts.apis.io/azure-log-analytics/llms/azure-log-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/azure-log-analytics-llms.txt
- group: build
  href: https://artifacts.apis.io/azure-log-analytics/mcp/azure-log-analytics-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/azure-log-analytics-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/azure-log-analytics/mcp/azure-log-analytics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/azure-log-analytics-mcp.yml
- group: auth
  href: https://artifacts.apis.io/azure-log-analytics/well-known/azure-log-analytics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/azure-log-analytics-security.txt
- group: agent
  href: https://artifacts.apis.io/azure-log-analytics/well-known/azure-log-analytics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/azure-log-analytics-well-known.yml
- group: other
  href: https://artifacts.apis.io/azure-log-analytics/hosts/azure-log-analytics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/azure-log-analytics-hosts.yml
- group: other
  href: https://artifacts.apis.io/azure-log-analytics/vendors/azure-log-analytics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/azure-log-analytics-vendors.yml
- group: build
  href: https://artifacts.apis.io/azure-log-analytics/packages/azure-log-analytics-packages.yml
  title: ''
  type: Packages
  url: packages/azure-log-analytics-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/category/azure/blog/analyticsonazure
- group: auth
  href: https://artifacts.apis.io/azure-log-analytics/security/azure-log-analytics-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/azure-log-analytics-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/azure-log-analytics/security/azure-log-analytics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/azure-log-analytics-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/azure-log-analytics/plans/azure-log-analytics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/azure-log-analytics-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/azure-log-analytics/finops/azure-log-analytics-finops.yml
  title: ''
  type: FinOps
  url: finops/azure-log-analytics-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Azure/azure-rest-api-specs/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Azure/azure-rest-api-specs/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/Azure/azure-rest-api-specs/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Azure/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Azure/azure-rest-api-specs/blob/main/.github/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/Azure/azure-rest-api-specs/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/azure-log-analytics/agentic-access/azure-log-analytics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/azure-log-analytics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/azure-log-analytics/security/azure-log-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azure-log-analytics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/azure-log-analytics/authentication/azure-log-analytics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/azure-log-analytics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/azure-log-analytics/scopes/azure-log-analytics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/azure-log-analytics-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/azure-log-analytics/overview
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/arazzo/azure-log-analytics-audit-and-cleanup-saved-search-workflow.yml
  title: Azure Log Analytics Audit and Clean Up a Saved Search
  type: Arazzo
  url: arazzo/azure-log-analytics-audit-and-cleanup-saved-search-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/arazzo/azure-log-analytics-create-workspace-and-baseline-table-workflow.yml
  title: Azure Log Analytics Create Workspace and Baseline Custom Table
  type: Arazzo
  url: arazzo/azure-log-analytics-create-workspace-and-baseline-table-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/arazzo/azure-log-analytics-cross-workspace-query-workflow.yml
  title: Azure Log Analytics Cross-Workspace Query
  type: Arazzo
  url: arazzo/azure-log-analytics-cross-workspace-query-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/arazzo/azure-log-analytics-discover-and-query-workspace-workflow.yml
  title: Azure Log Analytics Discover and Query Workspace
  type: Arazzo
  url: arazzo/azure-log-analytics-discover-and-query-workspace-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/arazzo/azure-log-analytics-ingest-and-verify-workflow.yml
  title: Azure Log Analytics Ingest Logs and Verify
  type: Arazzo
  url: arazzo/azure-log-analytics-ingest-and-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/arazzo/azure-log-analytics-list-saved-searches-and-run-workflow.yml
  title: Azure Log Analytics Browse Saved Searches and Run One
  type: Arazzo
  url: arazzo/azure-log-analytics-list-saved-searches-and-run-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/arazzo/azure-log-analytics-list-tables-then-query-workflow.yml
  title: Azure Log Analytics Inspect Table Schema then Query
  type: Arazzo
  url: arazzo/azure-log-analytics-list-tables-then-query-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/arazzo/azure-log-analytics-promote-query-to-saved-search-workflow.yml
  title: Azure Log Analytics Validate then Save a KQL Query
  type: Arazzo
  url: arazzo/azure-log-analytics-promote-query-to-saved-search-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/arazzo/azure-log-analytics-provision-table-and-ingest-workflow.yml
  title: Azure Log Analytics Provision Custom Table then Ingest and Verify
  type: Arazzo
  url: arazzo/azure-log-analytics-provision-table-and-ingest-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/arazzo/azure-log-analytics-query-workspace-by-name-workflow.yml
  title: Azure Log Analytics Query Workspace by Name (GET)
  type: Arazzo
  url: arazzo/azure-log-analytics-query-workspace-by-name-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/arazzo/azure-log-analytics-resolve-workspace-and-run-kql-workflow.yml
  title: Azure Log Analytics Resolve Workspace by Resource Group and Run KQL
  type: Arazzo
  url: arazzo/azure-log-analytics-resolve-workspace-and-run-kql-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/arazzo/azure-log-analytics-saved-search-to-query-workflow.yml
  title: Azure Log Analytics Run a Saved Search
  type: Arazzo
  url: arazzo/azure-log-analytics-saved-search-to-query-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/arazzo/azure-log-analytics-update-workspace-retention-workflow.yml
  title: Azure Log Analytics Update Workspace Retention and Verify
  type: Arazzo
  url: arazzo/azure-log-analytics-update-workspace-retention-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/arazzo/azure-log-analytics-workspace-inventory-report-workflow.yml
  title: Azure Log Analytics Workspace Inventory Report
  type: Arazzo
  url: arazzo/azure-log-analytics-workspace-inventory-report-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/azure-monitor/logs/log-analytics-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/azure-monitor/logs/log-analytics-tutorial
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/monitor/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azure.microsoft.com/en-us/support/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Azure/azure-rest-api-specs
- group: build
  title: ''
  type: CLI
  url: https://learn.microsoft.com/en-us/cli/azure/monitor/log-analytics
- group: build
  title: Python SDK
  type: SDKs
  url: https://pypi.org/project/azure-monitor-query/
- group: build
  title: JavaScript SDK
  type: SDKs
  url: https://www.npmjs.com/package/@azure/monitor-query
- group: build
  title: Go SDK
  type: SDKs
  url: https://pkg.go.dev/github.com/Azure/azure-sdk-for-go/sdk/monitor/query/azlogs
- group: build
  title: .NET SDK
  type: SDKs
  url: https://learn.microsoft.com/en-us/dotnet/api/overview/azure/Monitor.Query-readme
- group: build
  title: Java SDK
  type: SDKs
  url: https://learn.microsoft.com/en-us/java/api/overview/azure/monitor-query-readme
- group: operate
  title: ''
  type: RateLimits
  url: https://learn.microsoft.com/en-us/azure/azure-monitor/service-limits#query-api
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/rules/azure-log-analytics-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/azure-log-analytics-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-log-analytics/vocabulary/azure-log-analytics-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/azure-log-analytics-vocabulary.yaml
- group: other
  href: https://artifacts.apis.io/azure-log-analytics/privacy/azure-log-analytics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/azure-log-analytics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/azure-log-analytics/compliance/azure-log-analytics-compliance.yml
  title: ''
  type: Attestations
  url: compliance/azure-log-analytics-compliance.yml
created: '2024-01-01'
description: Azure Log Analytics is a service that helps you collect and analyze data generated by resources in your cloud and on-premises environments, providing query, management, and data collection APIs for monitoring and analytics.
examples:
- key_count: 3
  name: Ingestion Api Log Entry Example
  slug: ingestion-api-log-entry-example
- key_count: 5
  name: Management Api Saved Search Example
  slug: management-api-saved-search-example
- key_count: 6
  name: Management Api Workspace Example
  slug: management-api-workspace-example
- key_count: 3
  name: Query Api Query Body Example
  slug: query-api-query-body-example
- key_count: 1
  name: Query Api Query Results Example
  slug: query-api-query-results-example
features:
- description: Full KQL query language support for complex log analytics and data exploration across cloud and on-premises resources.
  name: Kusto Query Language
- description: Send custom log data from any source using the Logs Ingestion API with data collection rules and transformations.
  name: Custom Log Ingestion
- description: Create, configure, and manage Log Analytics workspaces including data sources, retention policies, and access control.
  name: Workspace Management
- description: Save and reuse KQL queries across workspace sessions for consistent monitoring and reporting.
  name: Saved Searches
- description: Define data collection pipelines with transformations that shape incoming data before it reaches the workspace.
  name: Data Collection Rules
- description: Query data across multiple Log Analytics workspaces in a single query for centralized analysis.
  name: Cross-Workspace Queries
- description: Point-and-click spreadsheet-like query experience for users who do not need full KQL knowledge.
  name: Simple Mode Queries
- description: Create alert rules directly from log queries to enable proactive monitoring and automated responses.
  name: Alert Rule Integration
- description: Activate and deactivate failover for workspace disaster recovery and high availability.
  name: Workspace Failover
- description: Export query results to Excel, CSV, Power BI, and Grafana dashboards for external analysis.
  name: Data Export
finops:
- has_sources: true
  method: derived
  name: Azure Log Analytics Finops
  primary_unit: gb
  service_category: ''
  slug: azure-log-analytics-finops
  template: false
image: /assets/icons/azure-log-analytics.png
integrations:
- description: Core integration with Azure Monitor for unified observability across metrics, logs, and traces.
  name: Azure Monitor
- description: Feed log data into Microsoft Sentinel for SIEM and SOAR capabilities.
  name: Microsoft Sentinel
- description: Built on Azure Data Explorer engine, supports the same KQL query language for advanced analytics.
  name: Azure Data Explorer
- description: Export and visualize log query results in Power BI dashboards for business intelligence reporting.
  name: Power BI
- description: Connect Azure Monitor Logs as a data source in managed Grafana dashboards for visualization.
  name: Grafana
- description: Create interactive visual reports using log query results within Azure Workbooks.
  name: Azure Workbooks
- description: Trigger automation runbooks based on log query results and alert rules.
  name: Azure Automation
- description: Integrate log analytics alerts with Logic Apps workflows for automated incident response.
  name: Azure Logic Apps
- description: Combine application telemetry from Application Insights with infrastructure logs for full-stack observability.
  name: Application Insights
- description: Manage Log Analytics resources programmatically through Azure Resource Manager REST APIs.
  name: Azure Resource Manager
json_schemas:
- name: AvailableServiceTier
  property_count: 7
  slug: azure-log-analytics-available-service-tier
- name: ClusterListResult
  property_count: 2
  slug: azure-log-analytics-cluster-list-result
- name: ClusterPatch
  property_count: 4
  slug: azure-log-analytics-cluster-patch
- name: Cluster
  property_count: 9
  slug: azure-log-analytics-cluster
- name: DataExportListResult
  property_count: 2
  slug: azure-log-analytics-data-export-list-result
- name: DataExport
  property_count: 5
  slug: azure-log-analytics-data-export
- name: DataSourceListResult
  property_count: 2
  slug: azure-log-analytics-data-source-list-result
- name: DataSource
  property_count: 8
  slug: azure-log-analytics-data-source
- name: IntelligencePack
  property_count: 3
  slug: azure-log-analytics-intelligence-pack
- name: LinkedServiceListResult
  property_count: 2
  slug: azure-log-analytics-linked-service-list-result
- name: LinkedService
  property_count: 6
  slug: azure-log-analytics-linked-service
- name: LinkedStorageAccountsListResult
  property_count: 2
  slug: azure-log-analytics-linked-storage-accounts-list-result
- name: LinkedStorageAccountsResource
  property_count: 5
  slug: azure-log-analytics-linked-storage-accounts-resource
- name: LogAnalyticsQueryPackListResult
  property_count: 2
  slug: azure-log-analytics-log-analytics-query-pack-list-result
- name: LogAnalyticsQueryPackQueryListResult
  property_count: 2
  slug: azure-log-analytics-log-analytics-query-pack-query-list-result
- name: LogAnalyticsQueryPackQuery
  property_count: 5
  slug: azure-log-analytics-log-analytics-query-pack-query
- name: LogAnalyticsQueryPackQuerySearchProperties
  property_count: 2
  slug: azure-log-analytics-log-analytics-query-pack-query-search-properties
- name: LogAnalyticsQueryPack
  property_count: 7
  slug: azure-log-analytics-log-analytics-query-pack
- name: NetworkSecurityPerimeterConfigurationListResult
  property_count: 2
  slug: azure-log-analytics-network-security-perimeter-configuration-list-result
- name: NetworkSecurityPerimeterConfiguration
  property_count: 5
  slug: azure-log-analytics-network-security-perimeter-configuration
- name: OperationListResult
  property_count: 2
  slug: azure-log-analytics-operation-list-result
- name: OperationStatus
  property_count: 6
  slug: azure-log-analytics-operation-status
- name: StorageInsightListResult
  property_count: 2
  slug: azure-log-analytics-storage-insight-list-result
- name: StorageInsight
  property_count: 7
  slug: azure-log-analytics-storage-insight
- name: SummaryLogsListResult
  property_count: 2
  slug: azure-log-analytics-summary-logs-list-result
- name: SummaryLogsRetryBin
  property_count: 1
  slug: azure-log-analytics-summary-logs-retry-bin
- name: SummaryLogs
  property_count: 6
  slug: azure-log-analytics-summary-logs
- name: Table
  property_count: 4
  slug: azure-log-analytics-table
- name: TablesListResult
  property_count: 1
  slug: azure-log-analytics-tables-list-result
- name: TagsResource
  property_count: 1
  slug: azure-log-analytics-tags-resource
- name: LogEntry
  property_count: 3
  slug: ingestion-api-log-entry
- name: SavedSearch
  property_count: 5
  slug: management-api-saved-search
- name: Workspace
  property_count: 7
  slug: management-api-workspace
- name: QueryBody
  property_count: 3
  slug: query-api-query-body
- name: QueryResults
  property_count: 2
  slug: query-api-query-results
json_structures:
- name: Ingestion Api Log Entry Structure
  property_count: 3
  slug: ingestion-api-log-entry-structure
- name: Management Api Saved Search Structure
  property_count: 5
  slug: management-api-saved-search-structure
- name: Management Api Workspace Structure
  property_count: 7
  slug: management-api-workspace-structure
- name: Query Api Query Body Structure
  property_count: 3
  slug: query-api-query-body-structure
- name: Query Api Query Results Structure
  property_count: 2
  slug: query-api-query-results-structure
jsonld:
- class_count: 24
  name: Azure Log Analytics Context
  property_count: 62
  slug: azure-log-analytics-context
- class_count: 3
  name: Azure Log Analytics Ingestion Api Context
  property_count: 10
  slug: azure-log-analytics-ingestion-api-context
- class_count: 5
  name: Azure Log Analytics Management Api Context
  property_count: 20
  slug: azure-log-analytics-management-api-context
- class_count: 6
  name: Azure Log Analytics Query Api Context
  property_count: 11
  slug: azure-log-analytics-query-api-context
layout: provider
mcp_servers:
- description: ''
  name: Azure MCP Server (Azure Monitor tools)
  slug: azure-mcp-server-azure-monitor-tools
modified: '2026-05-19'
name: Azure Log Analytics
nav: Providers
network: true
overview: 'Azure Log Analytics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Tables API, Workspaces API, Available Service Tiers API, and 14 more. Tagged areas include Analytics, Microsoft Azure, Cloud, Logging, and Monitoring.


  The Azure Log Analytics catalog on APIs.io includes 4 JSON-LD contexts and 3 Spectral governance rulesets.


  Azure Log Analytics'' developer surface includes CLI, engineering blog, authentication, developer portal, documentation, getting-started guide, pricing, and 67 more developer resources.'
plans:
- name: Azure Log Analytics Plans Pricing
  plan_count: 2
  slug: azure-log-analytics-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 19
  name: Azure Log Analytics Rate Limits
  slug: azure-log-analytics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Azure Log Analytics — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: azure-log-analytics-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Azure Log Analytics API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 7
  slug: azure-log-analytics-rules
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Azure Log Analytics API Rules
  rule_count: 45
  severity_counts:
    error: 20
    hint: 0
    info: 10
    warn: 15
  slug: azure-log-analytics-spectral-rules
scopes:
- name: Azure Log Analytics Scopes
  scope_count: 1
  slug: azure-log-analytics-scopes
  summary_line: 1 scope · implicit
score:
  band: exemplar
  composite: 75.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: base
      contribution: 3.46
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 65.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.95
  coverage:
    artifact_dirs: 43
    catalog_earned: 80.0
    catalog_earned_first_party: 8.0
    catalog_gap: 35.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 31.8
    contract_quality: 64.6
    developer_ergonomics: 82.6
    discoverability: 83.3
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 100.0
  previous_composite: 75.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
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
    score: 22.2
screenshot: https://apis.io/screenshots/azure-log-analytics/azure-log-analytics-2026-07-25T202128.png
security:
- kind: authentication
  name: Azure Log Analytics Authentication
  slug: azure-log-analytics-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Azure Log Analytics Domain Security
  slug: azure-log-analytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Log Analytics Vulnerability Disclosure
  slug: azure-log-analytics-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Azure Log Analytics Trust Center
  slug: azure-log-analytics-trust-center
  summary_line: GDPR
slug: azure-log-analytics
tags:
- Analytics
- Microsoft Azure
- Cloud
- Logging
- Monitoring
use_cases:
- description: Collect and analyze logs from virtual machines, containers, and network resources to monitor infrastructure health.
  name: Infrastructure Monitoring
- description: Query security events and audit logs to investigate incidents and detect threats across Azure resources.
  name: Security Investigation
- description: Analyze application logs and telemetry to identify performance bottlenecks and errors.
  name: Application Performance Monitoring
- description: Collect and retain audit logs to meet regulatory compliance requirements and generate compliance reports.
  name: Compliance Auditing
- description: Ingest custom log data from third-party systems and on-premises resources using the Logs Ingestion API.
  name: Custom Data Integration
- description: Analyze resource usage patterns and log data to identify cost-saving opportunities across Azure deployments.
  name: Cost Optimization
website: https://www.microsoft.com/
---
