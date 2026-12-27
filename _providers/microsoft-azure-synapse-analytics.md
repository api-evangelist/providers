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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 93
  human_in_the_loop: 6
  name: Azure Synapse Analytics Agentic Access
  operation_count: 160
  slug: microsoft-azure-synapse-analytics-agentic-access
  summary_line: 160 operations · 93 acting · 6 human-in-the-loop
api_count: 45
apis:
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BigDataPools API from Azure Synapse Analytics — 2 operation(s) for bigdatapools.
  name: Azure Synapse Analytics BigDataPools API
  phrasing_intents:
  - id: BigDataPools_ListByWorkspace
    intent: List Big Data pools in a workspace
    question: Which Big Data pools exist in my Synapse workspace?
  - id: BigDataPools_Get
    intent: Get a Big Data pool
    question: How do I check the settings of one Big Data pool in Synapse?
  - id: BigDataPools_CreateOrUpdate
    intent: Create a Big Data pool
    question: How do I create a new Big Data pool powered by Apache Spark?
  - id: BigDataPools_Update
    intent: Update a Big Data pool
    question: How do I change the tags on a Big Data pool?
  - id: BigDataPools_Delete
    intent: Delete a Big Data pool
    question: How do I delete a Big Data pool from a Synapse workspace?
  phrasing_ops: 5
  slug: microsoft-azure-synapse-analytics-bigdatapools-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IpFirewallRules API from Azure Synapse Analytics — 3 operation(s) for ipfirewallrules.
  name: Azure Synapse Analytics IpFirewallRules API
  phrasing_intents:
  - id: IpFirewallRules_ListByWorkspace
    intent: List Synapse IP firewall rules
    question: Which IP firewall rules are set on my Synapse workspace?
  - id: IpFirewallRules_Get
    intent: Get one Synapse IP firewall rule
    question: What start and end IP range does a specific Synapse firewall rule cover?
  - id: IpFirewallRules_CreateOrUpdate
    intent: Create or update a Synapse IP firewall rule
    question: How do I allow a new IP range into my Synapse workspace?
  - id: IpFirewallRules_Delete
    intent: Delete a Synapse IP firewall rule
    question: Can I remove an IP range from my Synapse workspace's firewall?
  - id: IpFirewallRules_ReplaceAll
    intent: Replace all Synapse IP firewall rules
    question: How do I reset every IP firewall rule on a Synapse workspace at once?
  phrasing_ops: 5
  slug: microsoft-azure-synapse-analytics-ipfirewallrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Keys API from Azure Synapse Analytics — 2 operation(s) for keys.
  name: Azure Synapse Analytics Keys API
  phrasing_intents:
  - id: Keys_ListByWorkspace
    intent: List keys in a Synapse workspace
    question: Which keys are available in my Synapse workspace?
  - id: Keys_Get
    intent: Get a Synapse workspace key
    question: What are the details of one key in my Synapse workspace?
  - id: Keys_CreateOrUpdate
    intent: Create or update a Synapse workspace key
    question: How do I create a new access key for my Synapse workspace?
  - id: Keys_Delete
    intent: Delete a Synapse workspace key
    question: Can I remove an access key from my Synapse workspace?
  phrasing_ops: 4
  slug: microsoft-azure-synapse-analytics-keys-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkHubs API from Azure Synapse Analytics — 3 operation(s) for privatelinkhubs.
  name: Azure Synapse Analytics PrivateLinkHubs API
  phrasing_intents:
  - id: PrivateLinkHubs_ListByResourceGroup
    intent: List private link hubs in a resource group
    question: Which private link hubs exist in one resource group?
  - id: PrivateLinkHubs_Get
    intent: Get a private link hub
    question: What are the details of one private link hub?
  - id: PrivateLinkHubs_Update
    intent: Update a private link hub's tags
    question: Can I change the tags on a private link hub?
  - id: PrivateLinkHubs_CreateOrUpdate
    intent: Create or update a private link hub
    question: How do I create a private link hub for private endpoints?
  - id: PrivateLinkHubs_Delete
    intent: Delete a private link hub
    question: How do I delete a private link hub?
  - id: PrivateLinkHubs_List
    intent: List private link hubs in a subscription
    question: Which private link hubs exist across my whole subscription?
  - id: PrivateEndpointConnectionsPrivateLinkHub_List
    intent: List private endpoint connections on a hub
    question: Which private endpoint connections are attached to a private link hub?
  - id: PrivateEndpointConnectionsPrivateLinkHub_Get
    intent: Get one private endpoint connection on a hub
    question: What is the approval state of a specific private endpoint connection on a hub?
  phrasing_ops: 8
  slug: microsoft-azure-synapse-analytics-privatelinkhubs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Workspaces API from Azure Synapse Analytics — 3 operation(s) for workspaces.
  name: Azure Synapse Analytics Workspaces API
  phrasing_intents:
  - id: Workspaces_ListByResourceGroup
    intent: List Synapse workspaces in a resource group
    question: Which Synapse workspaces exist in a particular resource group?
  - id: Workspaces_Get
    intent: Get a Synapse workspace
    question: How do I look up one Synapse workspace by name?
  - id: Workspaces_Update
    intent: Update a Synapse workspace
    question: Can I change the tags on an existing Synapse workspace?
  - id: Workspaces_CreateOrUpdate
    intent: Create or replace a Synapse workspace
    question: How do I create a new Synapse workspace?
  - id: Workspaces_Delete
    intent: Delete a Synapse workspace
    question: How do I delete a Synapse workspace?
  - id: Workspaces_List
    intent: List Synapse workspaces in a subscription
    question: What Synapse workspaces exist across my whole subscription?
  - id: WorkspaceAadAdmins_Get
    intent: Get a workspace's Active Directory admin
    question: Who is the Active Directory admin for my Synapse workspace?
  - id: WorkspaceAadAdmins_CreateOrUpdate
    intent: Set the workspace's Active Directory admin
    question: How do I set the Active Directory admin for a Synapse workspace?
  phrasing_ops: 12
  slug: microsoft-azure-synapse-analytics-workspaces-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Databases API from Azure Synapse Analytics — 13 operation(s) for databases.
  name: Azure Synapse Analytics Databases API
  phrasing_intents:
  - id: ExecuteChange
    intent: Run a batch of DDL changes in a database
    question: How do I run several DDL statements against a Synapse database in one call?
  - id: ExecuteChangeWithValidation
    intent: Run DDL changes with a validation step
    question: Can I validate DDL changes before running them against a database?
  - id: ListDatabases
    intent: List databases in a Synapse workspace
    question: Which databases exist in my Synapse workspace?
  - id: ListArtifacts
    intent: List artifacts of a type in a database
    question: What tables or views exist in a Synapse database?
  - id: ListArtifactsInSchemaByType
    intent: List artifacts of a type in a schema
    question: What tables exist in a particular schema of a database?
  - id: ListPartitionInfosForTable
    intent: List partition info for a table
    question: Which partitions exist for a Synapse table?
  - id: ListPartitionInfosForView
    intent: List partition info for a database view
    question: Which partitions make up a partitioned view in my database?
  - id: ListPartitionInfosForSchemaAndTable
    intent: List partition info for a table in a schema
    question: What partition details are available for a table in a schema?
  phrasing_ops: 19
  slug: microsoft-azure-synapse-analytics-databases-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseVulnerabilityAssesmentRuleBaselines API from Azure Synapse Analytics — 1 operation(s) for databasevulnerabilityassesmentrulebaselines.
  name: Azure Synapse Analytics Database Vulnerability Assesment Rule Baselines API
  phrasing_intents:
  - id: SqlPoolVulnerabilityAssessmentRuleBaselines_Delete
    intent: Remove a SQL pool vulnerability rule baseline
    question: How do I remove a baseline from a SQL pool's vulnerability assessment rule?
  phrasing_ops: 1
  slug: microsoft-azure-synapse-analytics-databasevulnerabilityassesmentrulebaselines-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IntegrationRuntime API from Azure Synapse Analytics — 17 operation(s) for integrationruntime.
  name: Azure Synapse Analytics Integration Runtime API
  phrasing_intents:
  - id: IntegrationRuntimes_Update
    intent: Update an integration runtime's auto-update settings
    question: How do I change an integration runtime's auto-update setting?
  - id: IntegrationRuntimes_Get
    intent: Get an integration runtime
    question: What type and version is my Synapse integration runtime?
  - id: IntegrationRuntimes_Create
    intent: Create an integration runtime
    question: How do I create a managed integration runtime for my Synapse workspace?
  - id: IntegrationRuntimes_Delete
    intent: Delete an integration runtime
    question: How do I delete a managed integration runtime?
  - id: IntegrationRuntimeNodeIpAddress_Get
    intent: Get an integration runtime node's IP address
    question: What IP address is a specific integration runtime node using?
  - id: IntegrationRuntimes_Upgrade
    intent: Upgrade an integration runtime
    question: How do I upgrade a managed integration runtime to the latest version?
  - id: IntegrationRuntimeObjectMetadata_List
    intent: Get object metadata from an integration runtime
    question: What object metadata does my integration runtime expose?
  - id: IntegrationRuntimeNodes_Get
    intent: Get an integration runtime node
    question: What details does Synapse hold about one node in an integration runtime?
  phrasing_ops: 22
  slug: microsoft-azure-synapse-analytics-integrationruntime-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Libraries API from Azure Synapse Analytics — 2 operation(s) for libraries.
  name: Azure Synapse Analytics Libraries API
  phrasing_intents:
  - id: Library_Get
    intent: Get a Synapse library
    question: How do I check the details of a specific library in my Synapse workspace?
  - id: Libraries_ListByWorkspace
    intent: List libraries in a workspace
    question: Which libraries are uploaded to my Synapse workspace?
  phrasing_ops: 2
  slug: microsoft-azure-synapse-analytics-libraries-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Synapse Analytics — 5 operation(s) for operations.
  name: Azure Synapse Analytics Operations API
  phrasing_intents:
  - id: Operations_CheckNameAvailability
    intent: Check if a Synapse workspace name is free
    question: Is a Synapse workspace name still available to use?
  - id: Operations_List
    intent: List Synapse resource provider operations
    question: What operations does the Synapse resource provider support?
  - id: Operations_GetLocationHeaderResult
    intent: Get the result of a Synapse workspace operation
    question: Did the long-running operation on my Synapse workspace finish?
  - id: Operations_GetAzureAsyncHeaderResult
    intent: Check the status of a Synapse workspace operation
    question: Is my long-running operation on the Synapse workspace done?
  - id: SqlPoolOperationResults_GetLocationHeaderResult
    intent: Get the result of a SQL pool operation
    question: Did the long-running operation on my SQL pool finish?
  phrasing_ops: 5
  slug: microsoft-azure-synapse-analytics-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkHubPrivateLinkResources API from Azure Synapse Analytics — 2 operation(s) for privatelinkhubprivatelinkresources.
  name: Azure Synapse Analytics Private Link Hub Private Link Resources API
  phrasing_intents:
  - id: PrivateLinkHubPrivateLinkResources_List
    intent: List private link resources in a hub
    question: Which private link resources are registered in my Synapse private link hub?
  - id: PrivateLinkHubPrivateLinkResources_Get
    intent: Get one private link resource in a hub
    question: What are the details of a specific private link resource in my hub?
  phrasing_ops: 2
  slug: microsoft-azure-synapse-analytics-privatelinkhubprivatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkResources API from Azure Synapse Analytics — 2 operation(s) for privatelinkresources.
  name: Azure Synapse Analytics Private Link Resources API
  phrasing_intents:
  - id: PrivateLinkResources_List
    intent: List private link resources for a Synapse workspace
    question: Which private link resources exist for my Synapse workspace?
  - id: PrivateLinkResources_Get
    intent: Get one private link resource in a Synapse workspace
    question: What does a single private link resource in my Synapse workspace look like?
  phrasing_ops: 2
  slug: microsoft-azure-synapse-analytics-privatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The recoverableSqlPools API from Azure Synapse Analytics — 2 operation(s) for recoverablesqlpools.
  name: Azure Synapse Analytics Recoverable Sql Pools API
  phrasing_intents:
  - id: WorkspaceManagedSqlServerRecoverableSqlPools_List
    intent: List recoverable SQL pools for a Synapse workspace
    question: Which SQL pools in my Synapse workspace can be restored?
  - id: WorkspaceManagedSqlServerRecoverableSqlPools_Get
    intent: Get a recoverable SQL pool
    question: How do I look up one recoverable SQL pool by name?
  phrasing_ops: 2
  slug: microsoft-azure-synapse-analytics-recoverablesqlpools-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The RestorableDroppedSqlPools API from Azure Synapse Analytics — 2 operation(s) for restorabledroppedsqlpools.
  name: Azure Synapse Analytics Restorable Dropped Sql Pools API
  phrasing_intents:
  - id: RestorableDroppedSqlPools_Get
    intent: Get a restorable dropped SQL pool
    question: Can I see the details of a deleted SQL pool that can still be restored?
  - id: RestorableDroppedSqlPools_ListByWorkspace
    intent: List restorable dropped SQL pools
    question: Which deleted SQL pools in my Synapse workspace can still be restored?
  phrasing_ops: 2
  slug: microsoft-azure-synapse-analytics-restorabledroppedsqlpools-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SensitivityLabels API from Azure Synapse Analytics — 2 operation(s) for sensitivitylabels.
  name: Azure Synapse Analytics Sensitivity Labels API
  phrasing_intents:
  - id: SqlPoolSensitivityLabels_EnableRecommendation
    intent: Turn on sensitivity recommendations for a column
    question: How do I enable sensitivity recommendations on a column in a Synapse SQL pool?
  - id: SqlPoolSensitivityLabels_DisableRecommendation
    intent: Disable a sensitivity recommendation on a column
    question: How do I stop a sensitivity recommendation from showing up on a table column?
  phrasing_ops: 2
  slug: microsoft-azure-synapse-analytics-sensitivitylabels-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, Backup API from Azure Synapse Analytics — 1 operation(s) for sqlpools, backup.
  name: Azure Synapse Analytics SqlPools, Backup API
  phrasing_intents:
  - id: SqlPoolRestorePoints_List
    intent: List restore points for a SQL pool
    question: What restore points are available for a Synapse SQL pool?
  phrasing_ops: 1
  slug: microsoft-azure-synapse-analytics-sqlpools-backup-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, BlobAuditing API from Azure Synapse Analytics — 4 operation(s) for sqlpools, blobauditing.
  name: Azure Synapse Analytics SqlPools, BlobAuditing API
  phrasing_intents:
  - id: SqlPoolBlobAuditingPolicies_Get
    intent: Get a SQL pool's blob auditing policy
    question: Is blob auditing turned on for my Synapse SQL pool?
  - id: SqlPoolBlobAuditingPolicies_CreateOrUpdate
    intent: Create or update a SQL pool's blob auditing policy
    question: How do I turn on blob auditing for a Synapse SQL pool?
  - id: ExtendedSqlPoolBlobAuditingPolicies_Get
    intent: Get a SQL pool's blob auditing settings
    question: Where is the blob auditing policy for my Synapse SQL pool stored?
  - id: ExtendedSqlPoolBlobAuditingPolicies_CreateOrUpdate
    intent: Create or update a SQL pool's blob auditing settings
    question: Can I turn on blob auditing for a Synapse SQL pool and save it as extended auditing?
  - id: SqlPoolBlobAuditingPolicies_ListBySqlPool
    intent: List a SQL pool's auditing settings
    question: Which auditing settings are configured on my Synapse SQL pool?
  - id: ExtendedSqlPoolBlobAuditingPolicies_ListBySqlPool
    intent: List extended auditing policies of a SQL pool
    question: Which extended auditing policies exist on a Synapse dedicated SQL pool?
  phrasing_ops: 6
  slug: microsoft-azure-synapse-analytics-sqlpools-blobauditing-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, ConnectionPolicies API from Azure Synapse Analytics — 1 operation(s) for sqlpools, connectionpolicies.
  name: Azure Synapse Analytics SqlPools, ConnectionPolicies API
  phrasing_intents:
  - id: SqlPoolConnectionPolicies_Get
    intent: Get a SQL pool's connection policy
    question: What connection policy is set on my Synapse SQL pool?
  phrasing_ops: 1
  slug: microsoft-azure-synapse-analytics-sqlpools-connectionpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, DatabaseVulnerabilityAssesmentRuleBaselines API from Azure Synapse Analytics — 1 operation(s) for sqlpools, databasevulnerabilityassesmentrulebaselines.
  name: Azure Synapse Analytics SqlPools, DatabaseVulnerabilityAssesmentRuleBaselines API
  phrasing_intents:
  - id: SqlPoolVulnerabilityAssessmentRuleBaselines_CreateOrUpdate
    intent: Set a SQL pool vulnerability baseline
    question: How do I baseline a SQL pool rule result so it stops showing up in assessments?
  phrasing_ops: 1
  slug: microsoft-azure-synapse-analytics-sqlpools-databasevulnerabilityassesmentrulebaselines-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, DataMaskingPolicies API from Azure Synapse Analytics — 1 operation(s) for sqlpools, datamaskingpolicies.
  name: Azure Synapse Analytics SqlPools, DataMaskingPolicies API
  phrasing_intents:
  - id: DataMaskingPolicies_CreateOrUpdate
    intent: Create or update a SQL pool data masking policy
    question: How do I apply a data masking rule to a Synapse SQL pool?
  - id: DataMaskingPolicies_Get
    intent: Get a SQL pool's data masking policy
    question: What data masking policy is applied to my Synapse SQL pool?
  phrasing_ops: 2
  slug: microsoft-azure-synapse-analytics-sqlpools-datamaskingpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, DataMaskingRules API from Azure Synapse Analytics — 2 operation(s) for sqlpools, datamaskingrules.
  name: Azure Synapse Analytics SqlPools, DataMaskingRules API
  phrasing_intents:
  - id: DataMaskingRules_CreateOrUpdate
    intent: Create or update a data masking rule
    question: How do I add a rule that masks a column in a Synapse SQL pool?
  - id: DataMaskingRules_Get
    intent: Get one data masking rule
    question: How do I view a specific data masking rule on a Synapse SQL pool?
  - id: DataMaskingRules_ListBySqlPool
    intent: List data masking rules for a SQL pool
    question: Which data masking rules are on one Synapse SQL pool?
  phrasing_ops: 3
  slug: microsoft-azure-synapse-analytics-sqlpools-datamaskingrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, GeoBackupPolicies API from Azure Synapse Analytics — 2 operation(s) for sqlpools, geobackuppolicies.
  name: Azure Synapse Analytics SqlPools, GeoBackupPolicies API
  phrasing_intents:
  - id: SqlPoolGeoBackupPolicies_List
    intent: List geo backup policies for a SQL pool
    question: Which geo backup policies are set on my Synapse SQL pool?
  - id: SqlPoolGeoBackupPolicies_CreateOrUpdate
    intent: Set a SQL pool geo backup policy
    question: How do I enable geo backup for a Synapse SQL pool?
  - id: SqlPoolGeoBackupPolicies_Get
    intent: Get a SQL pool geo backup policy
    question: What are the settings of one geo backup policy on my SQL pool?
  phrasing_ops: 3
  slug: microsoft-azure-synapse-analytics-sqlpools-geobackuppolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, MaintenanceWindowOptions API from Azure Synapse Analytics — 1 operation(s) for sqlpools, maintenancewindowoptions.
  name: Azure Synapse Analytics SqlPools, MaintenanceWindowOptions API
  phrasing_intents:
  - id: SqlPoolMaintenanceWindowOptions_Get
    intent: List a SQL pool's maintenance windows
    question: Which maintenance windows are available for my Synapse SQL pool?
  phrasing_ops: 1
  slug: microsoft-azure-synapse-analytics-sqlpools-maintenancewindowoptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, MaintenanceWindows API from Azure Synapse Analytics — 1 operation(s) for sqlpools, maintenancewindows.
  name: Azure Synapse Analytics SqlPools, MaintenanceWindows API
  phrasing_intents:
  - id: SqlPoolMaintenanceWindows_Get
    intent: Get a SQL pool's maintenance windows
    question: What maintenance windows are set on my Synapse SQL pool?
  - id: SqlPoolMaintenanceWindows_CreateOrUpdate
    intent: Set a SQL pool's maintenance windows
    question: How do I set the maintenance windows for a Synapse SQL pool?
  phrasing_ops: 2
  slug: microsoft-azure-synapse-analytics-sqlpools-maintenancewindows-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, Operations API from Azure Synapse Analytics — 1 operation(s) for sqlpools, operations.
  name: Azure Synapse Analytics SqlPools, Operations API
  phrasing_intents:
  - id: SqlPoolOperations_List
    intent: List operations on a SQL pool
    question: What operations have been performed on my Synapse SQL pool?
  phrasing_ops: 1
  slug: microsoft-azure-synapse-analytics-sqlpools-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, ReplicationLinks API from Azure Synapse Analytics — 2 operation(s) for sqlpools, replicationlinks.
  name: Azure Synapse Analytics SqlPools, ReplicationLinks API
  phrasing_intents:
  - id: SqlPoolReplicationLinks_List
    intent: List replication links of a SQL pool
    question: Which replication links exist for my Synapse SQL pool?
  - id: SqlPoolReplicationLinks_GetByName
    intent: Get one SQL pool replication link
    question: How do I look up a single replication link by its ID?
  phrasing_ops: 2
  slug: microsoft-azure-synapse-analytics-sqlpools-replicationlinks-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, RestorePoints API from Azure Synapse Analytics — 2 operation(s) for sqlpools, restorepoints.
  name: Azure Synapse Analytics SqlPools, RestorePoints API
  phrasing_intents:
  - id: SqlPoolRestorePoints_Create
    intent: Create a restore point for a SQL pool
    question: How do I create a restore point on a Synapse SQL pool?
  - id: SqlPoolRestorePoints_Get
    intent: Get a SQL pool restore point
    question: What are the details of a restore point on my SQL pool?
  - id: SqlPoolRestorePoints_Delete
    intent: Delete a SQL pool restore point
    question: How do I delete a restore point from a SQL pool?
  phrasing_ops: 3
  slug: microsoft-azure-synapse-analytics-sqlpools-restorepoints-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, Schemas API from Azure Synapse Analytics — 3 operation(s) for sqlpools, schemas.
  name: Azure Synapse Analytics SqlPools, Schemas API
  phrasing_intents:
  - id: SqlPoolSchemas_List
    intent: List schemas of a SQL pool
    question: Which schemas exist in my Synapse SQL pool?
  - id: SqlPoolVulnerabilityAssessments_List
    intent: List vulnerability assessment policies of a SQL pool
    question: What vulnerability assessment policies are set on my SQL pool?
  - id: SqlPoolVulnerabilityAssessmentScans_List
    intent: List vulnerability assessment scans of a SQL pool
    question: What vulnerability assessment scans have run on my SQL pool?
  phrasing_ops: 3
  slug: microsoft-azure-synapse-analytics-sqlpools-schemas-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, SecurityAlertPolicies API from Azure Synapse Analytics — 2 operation(s) for sqlpools, securityalertpolicies.
  name: Azure Synapse Analytics SqlPools, SecurityAlertPolicies API
  phrasing_intents:
  - id: SqlPoolSecurityAlertPolicies_List
    intent: List a SQL pool's security alert policies
    question: Which security alert policies are configured on my Synapse SQL pool?
  - id: SqlPoolSecurityAlertPolicies_Get
    intent: Get a SQL pool's security alert policy
    question: What email alerts are set for a SQL pool's threat detection?
  - id: SqlPoolSecurityAlertPolicies_CreateOrUpdate
    intent: Create or update a SQL pool's security alert policy
    question: How do I turn on threat detection alerting for a Synapse SQL pool?
  phrasing_ops: 3
  slug: microsoft-azure-synapse-analytics-sqlpools-securityalertpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, SensitivityLabels API from Azure Synapse Analytics — 3 operation(s) for sqlpools, sensitivitylabels.
  name: Azure Synapse Analytics SqlPools, SensitivityLabels API
  phrasing_intents:
  - id: SqlPoolSensitivityLabels_ListCurrent
    intent: List current sensitivity labels on a SQL pool
    question: What sensitivity labels are currently applied to a Synapse SQL pool?
  - id: SqlPoolSensitivityLabels_Update
    intent: Apply a batch of sensitivity label changes
    question: How do I apply several sensitivity label changes to a SQL pool in one batch?
  - id: SqlPoolSensitivityLabels_ListRecommended
    intent: List recommended sensitivity labels on a SQL pool
    question: Which data classification recommendations does Synapse suggest for a SQL pool?
  - id: SqlPoolRecommendedSensitivityLabels_Update
    intent: Apply a batch of recommended label state changes
    question: How do I accept or dismiss several recommended sensitivity labels at once?
  - id: SqlPoolSensitivityLabels_CreateOrUpdate
    intent: Set a column's sensitivity label
    question: How do I classify a column as highly sensitive in a Synapse SQL pool?
  - id: SqlPoolSensitivityLabels_Delete
    intent: Remove a column's sensitivity label
    question: How do I remove a sensitivity label from a column?
  - id: SqlPoolSensitivityLabels_Get
    intent: Get a column's sensitivity label
    question: What sensitivity label is applied to a specific column in a SQL pool?
  phrasing_ops: 7
  slug: microsoft-azure-synapse-analytics-sqlpools-sensitivitylabels-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, SqlPoolColumns API from Azure Synapse Analytics — 1 operation(s) for sqlpools, sqlpoolcolumns.
  name: Azure Synapse Analytics SqlPools, SqlPoolColumns API
  phrasing_intents:
  - id: SqlPoolColumns_Get
    intent: Get a column in a SQL pool table
    question: What data type and nullability does a column have in a Synapse SQL pool?
  phrasing_ops: 1
  slug: microsoft-azure-synapse-analytics-sqlpools-sqlpoolcolumns-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, SqlPoolSchemas API from Azure Synapse Analytics — 1 operation(s) for sqlpools, sqlpoolschemas.
  name: Azure Synapse Analytics SqlPools, SqlPoolSchemas API
  phrasing_intents:
  - id: SqlPoolSchemas_Get
    intent: Get a SQL pool schema
    question: How do I read the definition of a schema in a Synapse SQL pool?
  phrasing_ops: 1
  slug: microsoft-azure-synapse-analytics-sqlpools-sqlpoolschemas-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, SqlPoolTables API from Azure Synapse Analytics — 1 operation(s) for sqlpools, sqlpooltables.
  name: Azure Synapse Analytics SqlPools, SqlPoolTables API
  phrasing_intents:
  - id: SqlPoolTables_Get
    intent: Get a SQL pool table
    question: What are the details of a table in a Synapse SQL pool?
  phrasing_ops: 1
  slug: microsoft-azure-synapse-analytics-sqlpools-sqlpooltables-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, SqlPoolUserActivities API from Azure Synapse Analytics — 1 operation(s) for sqlpools, sqlpooluseractivities.
  name: Azure Synapse Analytics SqlPools, SqlPoolUserActivities API
  phrasing_intents:
  - id: SqlPoolDataWarehouseUserActivities_Get
    intent: Get a SQL pool user activity
    question: Which queries are currently running or suspended in my Synapse SQL pool?
  phrasing_ops: 1
  slug: microsoft-azure-synapse-analytics-sqlpools-sqlpooluseractivities-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, SqlPoolVulnerabilityAssesmentRuleBaselines API from Azure Synapse Analytics — 1 operation(s) for sqlpools, sqlpoolvulnerabilityassesmentrulebaselines.
  name: Azure Synapse Analytics SqlPools, SqlPoolVulnerabilityAssesmentRuleBaselines API
  phrasing_intents:
  - id: SqlPoolVulnerabilityAssessmentRuleBaselines_Get
    intent: Get a SQL pool vulnerability rule baseline
    question: What baseline does a SQL pool vulnerability assessment rule have?
  phrasing_ops: 1
  slug: microsoft-azure-synapse-analytics-sqlpools-sqlpoolvulnerabilityassesmentrulebaselines-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools,SqlPoolVulnerabilityAssessmentScans API from Azure Synapse Analytics — 1 operation(s) for sqlpools,sqlpoolvulnerabilityassessmentscans.
  name: Azure Synapse Analytics Sql Pools,Sql Pool Vulnerability Assessment Scans API
  phrasing_intents:
  - id: SqlPoolVulnerabilityAssessmentScans_Get
    intent: Get a SQL pool vulnerability scan
    question: How do I see the results of one vulnerability scan on a Synapse SQL pool?
  phrasing_ops: 1
  slug: microsoft-azure-synapse-analytics-sqlpools-sqlpoolvulnerabilityassessmentscans-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, Tables API from Azure Synapse Analytics — 2 operation(s) for sqlpools, tables.
  name: Azure Synapse Analytics SqlPools, Tables API
  phrasing_intents:
  - id: SqlPoolTables_ListBySchema
    intent: List tables in a SQL pool schema
    question: Which tables exist in a schema of my Synapse SQL pool?
  - id: SqlPoolTableColumns_ListByTableName
    intent: List columns of a SQL pool table
    question: What columns does a table in my Synapse SQL pool have?
  phrasing_ops: 2
  slug: microsoft-azure-synapse-analytics-sqlpools-tables-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, TransparentDataEncryption API from Azure Synapse Analytics — 2 operation(s) for sqlpools, transparentdataencryption.
  name: Azure Synapse Analytics SqlPools, TransparentDataEncryption API
  phrasing_intents:
  - id: SqlPoolTransparentDataEncryptions_Get
    intent: Get a SQL pool's TDE configuration
    question: Is transparent data encryption enabled on my Synapse SQL pool?
  - id: SqlPoolTransparentDataEncryptions_CreateOrUpdate
    intent: Enable or change a SQL pool's TDE
    question: How do I turn on transparent data encryption for a Synapse SQL pool?
  - id: SqlPoolTransparentDataEncryptions_List
    intent: List a SQL pool's TDE configurations
    question: Which TDE configurations exist for a Synapse SQL pool?
  phrasing_ops: 3
  slug: microsoft-azure-synapse-analytics-sqlpools-transparentdataencryption-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, Usages API from Azure Synapse Analytics — 1 operation(s) for sqlpools, usages.
  name: Azure Synapse Analytics SqlPools, Usages API
  phrasing_intents:
  - id: SqlPoolUsages_List
    intent: Get usage of a SQL pool
    question: How much compute and storage is my Synapse SQL pool using?
  phrasing_ops: 1
  slug: microsoft-azure-synapse-analytics-sqlpools-usages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, VulnerabilityAssessments API from Azure Synapse Analytics — 1 operation(s) for sqlpools, vulnerabilityassessments.
  name: Azure Synapse Analytics SqlPools, VulnerabilityAssessments API
  phrasing_intents:
  - id: SqlPoolVulnerabilityAssessments_Get
    intent: Get a SQL pool's vulnerability assessment
    question: What does the vulnerability assessment on my Synapse SQL pool look like?
  - id: SqlPoolVulnerabilityAssessments_CreateOrUpdate
    intent: Create or update a SQL pool's vulnerability assessment
    question: How do I turn on vulnerability assessment for a Synapse SQL pool?
  - id: SqlPoolVulnerabilityAssessments_Delete
    intent: Remove a SQL pool's vulnerability assessment
    question: How do I disable the vulnerability assessment on a Synapse SQL pool?
  phrasing_ops: 3
  slug: microsoft-azure-synapse-analytics-sqlpools-vulnerabilityassessments-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, VulnerabilityAssessmentScansExecute API from Azure Synapse Analytics — 1 operation(s) for sqlpools, vulnerabilityassessmentscansexecute.
  name: Azure Synapse Analytics SqlPools, VulnerabilityAssessmentScansExecute API
  phrasing_intents:
  - id: SqlPoolVulnerabilityAssessmentScans_InitiateScan
    intent: Start a SQL pool vulnerability scan
    question: How do I kick off a vulnerability assessment scan on a Synapse SQL pool?
  phrasing_ops: 1
  slug: microsoft-azure-synapse-analytics-sqlpools-vulnerabilityassessmentscansexecute-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, VulnerabilityAssessmentScansExport API from Azure Synapse Analytics — 1 operation(s) for sqlpools, vulnerabilityassessmentscansexport.
  name: Azure Synapse Analytics SqlPools, VulnerabilityAssessmentScansExport API
  phrasing_intents:
  - id: SqlPoolVulnerabilityAssessmentScans_Export
    intent: Export a SQL pool vulnerability scan report
    question: How do I turn a Synapse vulnerability scan result into a readable report?
  phrasing_ops: 1
  slug: microsoft-azure-synapse-analytics-sqlpools-vulnerabilityassessmentscansexport-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, WorkloadClassifiers API from Azure Synapse Analytics — 2 operation(s) for sqlpools, workloadclassifiers.
  name: Azure Synapse Analytics SqlPools, WorkloadClassifiers API
  phrasing_intents:
  - id: SqlPoolWorkloadClassifier_Get
    intent: Get a SQL pool workload classifier
    question: What does a particular workload classifier on my Synapse SQL pool do?
  - id: SqlPoolWorkloadClassifier_CreateOrUpdate
    intent: Create or update a SQL pool workload classifier
    question: How do I create a classifier that routes queries by user or application?
  - id: SqlPoolWorkloadClassifier_Delete
    intent: Remove a SQL pool workload classifier
    question: How do I remove a workload classifier from a SQL pool workload group?
  - id: SqlPoolWorkloadClassifier_List
    intent: List workload classifiers on a SQL pool workload group
    question: Which classifiers are defined on a workload group of my SQL pool?
  phrasing_ops: 4
  slug: microsoft-azure-synapse-analytics-sqlpools-workloadclassifiers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, WorkloadGroups API from Azure Synapse Analytics — 2 operation(s) for sqlpools, workloadgroups.
  name: Azure Synapse Analytics SqlPools, WorkloadGroups API
  phrasing_intents:
  - id: SqlPoolWorkloadGroup_Get
    intent: Get a SQL pool's workload group
    question: What are the settings of a workload group in my Synapse SQL pool?
  - id: SqlPoolWorkloadGroup_CreateOrUpdate
    intent: Create or update a SQL pool workload group
    question: How do I create a new workload group in a Synapse SQL pool?
  - id: SqlPoolWorkloadGroup_Delete
    intent: Remove a SQL pool workload group
    question: How do I delete a workload group from a Synapse SQL pool?
  - id: SqlPoolWorkloadGroup_List
    intent: List a SQL pool's workload groups
    question: Which workload groups exist in my Synapse SQL pool?
  phrasing_ops: 4
  slug: microsoft-azure-synapse-analytics-sqlpools-workloadgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Synapse Analytics — 1 operation(s) for subscriptions.
  name: Azure Synapse Analytics Subscriptions API
  phrasing_intents:
  - id: WorkspaceManagedIdentitySqlControlSettings_Get
    intent: Get Synapse managed identity SQL control settings
    question: What SQL control settings does my Synapse workspace use for its managed identity?
  - id: WorkspaceManagedIdentitySqlControlSettings_CreateOrUpdate
    intent: Set Synapse managed identity SQL control settings
    question: How do I change the SQL control settings Synapse uses for its managed identity?
  phrasing_ops: 2
  slug: microsoft-azure-synapse-analytics-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WorkspaceManagedSqlServer API from Azure Synapse Analytics — 2 operation(s) for workspacemanagedsqlserver.
  name: Azure Synapse Analytics Workspace Managed Sql Server API
  phrasing_intents:
  - id: WorkspaceManagedSqlServerRecoverableSqlPools_List
    intent: List recoverable SQL pools on a managed server
    question: Which SQL pools on my Synapse workspace can be recovered after deletion?
  - id: WorkspaceManagedSqlServerRecoverableSqlPools_Get
    intent: Get a recoverable SQL pool
    question: Can I look up one recoverable SQL pool by name?
  phrasing_ops: 2
  slug: microsoft-azure-synapse-analytics-workspacemanagedsqlserver-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WorkspaceManagedSqlServer, BlobAuditing API from Azure Synapse Analytics — 4 operation(s) for workspacemanagedsqlserver, blobauditing.
  name: Azure Synapse Analytics WorkspaceManagedSqlServer, BlobAuditing API
  phrasing_intents:
  - id: WorkspaceManagedSqlServerBlobAuditingPolicies_Get
    intent: Get a workspace SQL server's blob auditing policy
    question: How do I read the blob auditing policy on a Synapse workspace SQL server?
  - id: WorkspaceManagedSqlServerBlobAuditingPolicies_CreateOrUpdate
    intent: Create or update a SQL server's blob auditing policy
    question: How do I enable blob auditing on a Synapse workspace SQL server?
  - id: WorkspaceManagedSqlServerBlobAuditingPolicies_ListByWorkspace
    intent: List a workspace SQL server's blob auditing policies
    question: Which blob auditing policies exist on my Synapse workspace SQL server?
  - id: WorkspaceManagedSqlServerExtendedBlobAuditingPolicies_Get
    intent: Get a SQL server's extended blob auditing policy
    question: What storage account and retention does my SQL server auditing use?
  - id: WorkspaceManagedSqlServerExtendedBlobAuditingPolicies_CreateOrUpdate
    intent: Create or update extended blob auditing policy
    question: How do I turn on extended auditing for a Synapse workspace's managed SQL server?
  - id: WorkspaceManagedSqlServerExtendedBlobAuditingPolicies_ListByWorkspace
    intent: List extended blob auditing policies for a SQL server
    question: Which auditing policies exist for a Synapse SQL workspace?
  phrasing_ops: 6
  slug: microsoft-azure-synapse-analytics-workspacemanagedsqlserver-blobauditing-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WorkspaceManagedSqlServer, DedicatedSQLminimalTlsSettings API from Azure Synapse Analytics — 2 operation(s) for workspacemanagedsqlserver, dedicatedsqlminimaltlssettings.
  name: Azure Synapse Analytics WorkspaceManagedSqlServer, DedicatedSQLminimalTlsSettings API
  phrasing_intents:
  - id: WorkspaceManagedSqlServerDedicatedSQLMinimalTlsSettings_Update
    intent: Update a workspace's minimal TLS settings
    question: How do I raise the minimum TLS version for a Synapse workspace?
  - id: WorkspaceManagedSqlServerDedicatedSQLMinimalTlsSettings_Get
    intent: Get a workspace's minimal TLS settings
    question: What TLS minimum version does my Synapse workspace require?
  - id: WorkspaceManagedSqlServerDedicatedSQLMinimalTlsSettings_List
    intent: List a workspace's minimal TLS settings
    question: Which minimal TLS settings exist for my Synapse workspace?
  phrasing_ops: 3
  slug: microsoft-azure-synapse-analytics-workspacemanagedsqlserver-dedicatedsqlminimaltlssettings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WorkspaceManagedSqlServer, SecurityAlertPolicies API from Azure Synapse Analytics — 2 operation(s) for workspacemanagedsqlserver, securityalertpolicies.
  name: Azure Synapse Analytics WorkspaceManagedSqlServer, SecurityAlertPolicies API
  phrasing_intents:
  - id: WorkspaceManagedSqlServerSecurityAlertPolicy_Get
    intent: Get a managed SQL server's threat detection policy
    question: Is threat detection enabled on my Synapse managed SQL server?
  - id: WorkspaceManagedSqlServerSecurityAlertPolicy_CreateOrUpdate
    intent: Set a managed SQL server's threat detection policy
    question: How do I set up threat detection on the managed SQL server of a Synapse workspace?
  - id: WorkspaceManagedSqlServerSecurityAlertPolicy_List
    intent: List a managed SQL server's threat detection policies
    question: Which threat detection policies exist on my managed SQL server?
  phrasing_ops: 3
  slug: microsoft-azure-synapse-analytics-workspacemanagedsqlserver-securityalertpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WorkspaceManagedSqlServer, ServerEncryptionProtector API from Azure Synapse Analytics — 3 operation(s) for workspacemanagedsqlserver, serverencryptionprotector.
  name: Azure Synapse Analytics WorkspaceManagedSqlServer, ServerEncryptionProtector API
  phrasing_intents:
  - id: WorkspaceManagedSqlServerEncryptionProtector_Get
    intent: Get a workspace SQL server's encryption protector
    question: What encryption protector is protecting my Synapse workspace's managed SQL server?
  - id: WorkspaceManagedSqlServerEncryptionProtector_CreateOrUpdate
    intent: Set or update a workspace SQL server's encryption protector
    question: How do I change the encryption protector on my Synapse workspace?
  - id: WorkspaceManagedSqlServerEncryptionProtector_List
    intent: List encryption protectors on a workspace SQL server
    question: Which encryption protectors exist for my Synapse workspace's managed SQL server?
  - id: WorkspaceManagedSqlServerEncryptionProtector_Revalidate
    intent: Revalidate a workspace SQL server's encryption protector
    question: How do I revalidate an existing encryption protector on my Synapse workspace?
  phrasing_ops: 4
  slug: microsoft-azure-synapse-analytics-workspacemanagedsqlserver-serverencryptionprotector-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WorkspaceManagedSqlServer, ServerVulnerabilityAssessments API from Azure Synapse Analytics — 2 operation(s) for workspacemanagedsqlserver, servervulnerabilityassessments.
  name: Azure Synapse Analytics WorkspaceManagedSqlServer, ServerVulnerabilityAssessments API
  phrasing_intents:
  - id: WorkspaceManagedSqlServerVulnerabilityAssessments_Get
    intent: Get a Synapse workspace's vulnerability assessment
    question: What are the vulnerability assessment settings for my Synapse workspace?
  - id: WorkspaceManagedSqlServerVulnerabilityAssessments_CreateOrUpdate
    intent: Create or update a workspace vulnerability assessment
    question: How do I create or replace a vulnerability assessment on a Synapse workspace?
  - id: WorkspaceManagedSqlServerVulnerabilityAssessments_Delete
    intent: Remove a Synapse workspace vulnerability assessment
    question: How do I disable vulnerability assessment on my Synapse workspace?
  - id: WorkspaceManagedSqlServerVulnerabilityAssessments_List
    intent: List vulnerability assessments for a Synapse workspace
    question: Which vulnerability assessment policies are set on my Synapse workspace?
  phrasing_ops: 4
  slug: microsoft-azure-synapse-analytics-workspacemanagedsqlserver-servervulnerabilityassessments-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WorkspaceManagedSqlServer, sqlUsages API from Azure Synapse Analytics — 1 operation(s) for workspacemanagedsqlserver, sqlusages.
  name: Azure Synapse Analytics WorkspaceManagedSqlServer, sqlUsages API
  phrasing_intents:
  - id: WorkspaceManagedSqlServerUsages_List
    intent: List SQL usage metrics for a Synapse workspace
    question: How much SQL compute is my Synapse workspace using?
  phrasing_ops: 1
  slug: microsoft-azure-synapse-analytics-workspacemanagedsqlserver-sqlusages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AzureADOnlyAuthentications API from Azure Synapse Analytics, for azureadonlyauthentications.
  name: Azure Synapse Analytics Azure AD Only Authentications API
  phrasing_intents:
  - id: AzureADOnlyAuthentications_List
    intent: List Azure AD-only auth settings for a workspace
    question: Which Azure AD-only authentication settings are configured on my Synapse workspace?
  - id: AzureADOnlyAuthentications_Get
    intent: Get an Azure AD-only auth setting
    question: What does a specific Azure AD-only auth setting on my workspace contain?
  - id: AzureADOnlyAuthentications_Create
    intent: Create or update an Azure AD-only auth setting
    question: How do I enforce Azure AD-only authentication on a Synapse workspace?
  phrasing_ops: 3
  slug: microsoft-azure-synapse-analytics-azureadonlyauthentications-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Credential API from Azure Synapse Analytics, for credential.
  name: Azure Synapse Analytics Credential API
  phrasing_intents:
  - id: Credential_GetCredentialsByWorkspace
    intent: List credentials in a Synapse workspace
    question: Which credentials are defined in my Synapse workspace?
  - id: Credential_GetCredential
    intent: Get a Synapse credential
    question: What type and properties does a specific credential have?
  - id: Credential_CreateOrUpdateCredential
    intent: Create or update a Synapse credential
    question: How do I create a new credential for a linked service?
  - id: Credential_DeleteCredential
    intent: Delete a Synapse credential
    question: How do I remove a credential I no longer use?
  - id: Credential_RenameCredential
    intent: Rename a Synapse credential
    question: Can I rename an existing credential?
  phrasing_ops: 5
  slug: microsoft-azure-synapse-analytics-credential-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DataFlow API from Azure Synapse Analytics, for dataflow.
  name: Azure Synapse Analytics Data Flow API
  phrasing_intents:
  - id: DataFlow_GetDataFlowsByWorkspace
    intent: List data flows in a workspace
    question: Which data flows exist in my Synapse workspace?
  - id: DataFlow_GetDataFlow
    intent: Get a data flow
    question: How do I read the definition of one data flow?
  - id: DataFlow_CreateOrUpdateDataFlow
    intent: Create or update a data flow
    question: How do I create a new data flow for data transformation?
  - id: DataFlow_DeleteDataFlow
    intent: Delete a data flow
    question: How do I delete a data flow I no longer need?
  - id: DataFlow_RenameDataFlow
    intent: Rename a data flow
    question: How do I rename an existing data flow?
  phrasing_ops: 5
  slug: microsoft-azure-synapse-analytics-dataflow-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DataFlowDebugSession API from Azure Synapse Analytics, for dataflowdebugsession.
  name: Azure Synapse Analytics Data Flow Debug Session API
  phrasing_intents:
  - id: DataFlowDebugSession_QueryDataFlowDebugSessionsByWorkspace
    intent: List active data flow debug sessions
    question: Which data flow debug sessions are currently active in my Synapse workspace?
  - id: DataFlowDebugSession_CreateDataFlowDebugSession
    intent: Start a data flow debug session
    question: How do I start a debug session to test a data flow transformation interactively?
  - id: DataFlowDebugSession_AddDataFlow
    intent: Add a data flow to a debug session
    question: How do I attach a data flow and its datasets to an existing debug session?
  - id: DataFlowDebugSession_DeleteDataFlowDebugSession
    intent: Delete a data flow debug session
    question: How do I end and delete a data flow debug session I no longer need?
  - id: DataFlowDebugSession_ExecuteCommand
    intent: Run a debug command on a data flow
    question: How do I send a debug command to a data flow inside a debug session?
  phrasing_ops: 5
  slug: microsoft-azure-synapse-analytics-dataflowdebugsession-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Dataset API from Azure Synapse Analytics, for dataset.
  name: Azure Synapse Analytics Dataset API
  phrasing_intents:
  - id: Dataset_GetDatasetsByWorkspace
    intent: List datasets in a Synapse workspace
    question: Which datasets are defined in my Synapse workspace?
  - id: Dataset_GetDataset
    intent: Get a dataset definition
    question: What type and location does a specific dataset have?
  - id: Dataset_CreateOrUpdateDataset
    intent: Create or update a dataset
    question: How do I define a new dataset pointing at a data store?
  - id: Dataset_DeleteDataset
    intent: Delete a dataset
    question: Can I remove a dataset I no longer use?
  - id: Dataset_RenameDataset
    intent: Rename a dataset
    question: How do I rename an existing dataset?
  phrasing_ops: 5
  slug: microsoft-azure-synapse-analytics-dataset-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The KqlScripts API from Azure Synapse Analytics, for kqlscripts.
  name: Azure Synapse Analytics Kql Scripts API
  phrasing_intents:
  - id: KqlScripts_GetAll
    intent: List KQL scripts in the workspace
    question: Which Kusto Query Language scripts are saved in my Synapse workspace?
  - id: KqlScript_GetByName
    intent: Get a KQL script by name
    question: How do I read the text of one saved KQL script?
  - id: KqlScript_CreateOrUpdate
    intent: Create or update a KQL script
    question: How do I save a new Kusto query script to the workspace?
  - id: KqlScript_DeleteByName
    intent: Delete a KQL script
    question: How do I delete a Kusto query script I no longer need?
  - id: KqlScript_Rename
    intent: Rename a KQL script
    question: How do I rename a saved Kusto query script?
  phrasing_ops: 5
  slug: microsoft-azure-synapse-analytics-kqlscripts-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The KustoPools API from Azure Synapse Analytics, for kustopools.
  name: Azure Synapse Analytics Kusto Pools API
  phrasing_intents:
  - id: KustoPools_ListByWorkspace
    intent: List Kusto pools in a Synapse workspace
    question: Which Kusto pools exist in my Synapse workspace?
  - id: KustoPools_Get
    intent: Get a Kusto pool
    question: What are the details of one Kusto pool?
  - id: KustoPools_CreateOrUpdate
    intent: Create or replace a Kusto pool
    question: How do I create a Kusto pool for real-time telemetry analytics?
  - id: KustoPools_Update
    intent: Update a Kusto pool
    question: Can I change the SKU of an existing Kusto pool?
  - id: KustoPools_Delete
    intent: Delete a Kusto pool
    question: Can I delete a Kusto pool I no longer need?
  phrasing_ops: 5
  slug: microsoft-azure-synapse-analytics-kustopools-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Library API from Azure Synapse Analytics, for library.
  name: Azure Synapse Analytics Library API
  phrasing_intents:
  - id: Library_List
    intent: List the workspace's uploaded libraries
    question: Which JAR files and Python wheels have I uploaded to Synapse?
  - id: Library_Get
    intent: Get a library resource
    question: How do I fetch the contents of one uploaded library?
  - id: Library_Append
    intent: Upload or append to a library resource
    question: How do I upload a JAR file to Synapse?
  - id: Library_Delete
    intent: Delete a library resource
    question: How do I remove an uploaded library?
  - id: Library_Flush
    intent: Flush a library resource
    question: How do I finalize an uploaded library?
  phrasing_ops: 5
  slug: microsoft-azure-synapse-analytics-library-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LinkConnection API from Azure Synapse Analytics, for linkconnection.
  name: Azure Synapse Analytics Link Connection API
  phrasing_intents:
  - id: LinkConnection_ListByWorkspace
    intent: List Synapse Link connections
    question: Which Synapse Link connections exist in my workspace?
  - id: LinkConnection_Get
    intent: Get a Synapse Link connection
    question: How do I view the configuration of one link connection?
  - id: LinkConnection_CreateOrUpdate
    intent: Create or update a Synapse Link connection
    question: How do I set up a new link connection for real-time replication?
  - id: LinkConnection_Delete
    intent: Delete a Synapse Link connection
    question: How do I remove a link connection I no longer need?
  - id: LinkConnection_Start
    intent: Start a Synapse Link connection
    question: How do I begin data replication on a link connection?
  - id: LinkConnection_Stop
    intent: Stop a Synapse Link connection
    question: How do I pause a link connection without deleting it?
  - id: LinkConnection_GetDetailedStatus
    intent: Get detailed status of a link connection
    question: What is the detailed status of a link connection?
  - id: LinkConnection_ListLinkTables
    intent: List tables replicated by a link connection
    question: Which tables are being replicated by a link connection?
  phrasing_ops: 8
  slug: microsoft-azure-synapse-analytics-linkconnection-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LinkedService API from Azure Synapse Analytics, for linkedservice.
  name: Azure Synapse Analytics Linked Service API
  phrasing_intents:
  - id: LinkedService_GetLinkedServicesByWorkspace
    intent: List linked services in the workspace
    question: Which linked services connect my Synapse workspace to data sources?
  - id: LinkedService_GetLinkedService
    intent: Get a linked service
    question: How do I view the connection details of one linked service?
  - id: LinkedService_CreateOrUpdateLinkedService
    intent: Create or update a linked service
    question: How do I add a new linked service to connect to a storage account?
  - id: LinkedService_DeleteLinkedService
    intent: Delete a linked service
    question: How do I remove a linked service I no longer use?
  - id: LinkedService_RenameLinkedService
    intent: Rename a linked service
    question: How do I rename a linked service?
  phrasing_ops: 5
  slug: microsoft-azure-synapse-analytics-linkedservice-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedPrivateEndpoints API from Azure Synapse Analytics, for managedprivateendpoints.
  name: Azure Synapse Analytics Managed Private Endpoints API
  phrasing_intents:
  - id: ManagedPrivateEndpoints_List
    intent: List managed private endpoints
    question: Which managed private endpoints exist in my Synapse managed virtual network?
  - id: ManagedPrivateEndpoints_Get
    intent: Get a managed private endpoint
    question: What are the details of one managed private endpoint?
  - id: ManagedPrivateEndpoints_Create
    intent: Create a managed private endpoint
    question: How do I attach a private endpoint to a managed virtual network?
  - id: ManagedPrivateEndpoints_Delete
    intent: Delete a managed private endpoint
    question: Can I remove a managed private endpoint from a managed VNet?
  phrasing_ops: 4
  slug: microsoft-azure-synapse-analytics-managedprivateendpoints-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Monitoring API from Azure Synapse Analytics, for monitoring.
  name: Azure Synapse Analytics Monitoring API
  phrasing_intents:
  - id: Monitoring_GetSparkJobList
    intent: List Spark applications in the workspace
    question: Which Spark applications are running in my Synapse workspace?
  - id: Monitoring_GetSqlJobQueryString
    intent: Get the SQL query string for a workspace
    question: What SQL query string is running in my Synapse workspace?
  phrasing_ops: 2
  slug: microsoft-azure-synapse-analytics-monitoring-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Notebook API from Azure Synapse Analytics, for notebook.
  name: Azure Synapse Analytics Notebook API
  phrasing_intents:
  - id: Notebook_GetNotebooksByWorkspace
    intent: List notebooks in the workspace
    question: Which notebooks exist in my Synapse workspace?
  - id: Notebook_GetNotebookSummaryByWorkSpace
    intent: Summarize notebooks in the workspace
    question: Can I get a quick summary of all notebooks without their full content?
  - id: Notebook_GetNotebook
    intent: Get a notebook's definition
    question: How do I read the full definition of one notebook?
  - id: Notebook_CreateOrUpdateNotebook
    intent: Create or update a notebook
    question: How do I create a new notebook in Synapse?
  - id: Notebook_DeleteNotebook
    intent: Delete a notebook
    question: How do I delete a notebook from the workspace?
  - id: Notebook_RenameNotebook
    intent: Rename a notebook
    question: How do I rename an existing notebook?
  phrasing_ops: 6
  slug: microsoft-azure-synapse-analytics-notebook-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Pipeline API from Azure Synapse Analytics, for pipeline.
  name: Azure Synapse Analytics Pipeline API
  phrasing_intents:
  - id: Pipeline_GetPipelinesByWorkspace
    intent: List pipelines in a Synapse workspace
    question: Which data integration pipelines exist in my Synapse workspace?
  - id: Pipeline_GetPipeline
    intent: Get a pipeline's definition
    question: What activities and settings does a specific pipeline have?
  - id: Pipeline_CreateOrUpdatePipeline
    intent: Create or update a pipeline
    question: How do I create a new data integration pipeline?
  - id: Pipeline_DeletePipeline
    intent: Delete a pipeline
    question: How do I delete a pipeline I no longer need?
  - id: Pipeline_RenamePipeline
    intent: Rename a pipeline
    question: Can I rename an existing pipeline?
  - id: Pipeline_CreatePipelineRun
    intent: Run a pipeline
    question: How do I trigger a pipeline to run?
  phrasing_ops: 6
  slug: microsoft-azure-synapse-analytics-pipeline-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SparkBatch API from Azure Synapse Analytics, for sparkbatch.
  name: Azure Synapse Analytics Spark Batch API
  phrasing_intents:
  - id: SparkBatch_GetSparkBatchJobs
    intent: List Spark batch jobs in a pool
    question: Which Spark batch jobs are running on a Synapse Spark pool?
  - id: SparkBatch_CreateSparkBatchJob
    intent: Submit a Spark batch job
    question: How do I run a Spark job on a Synapse Spark pool?
  - id: SparkBatch_GetSparkBatchJob
    intent: Get a Spark batch job
    question: What is the status of one Spark batch job?
  - id: SparkBatch_CancelSparkBatchJob
    intent: Cancel a Spark batch job
    question: How do I stop a Spark job that is still running?
  phrasing_ops: 4
  slug: microsoft-azure-synapse-analytics-sparkbatch-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SparkConfiguration API from Azure Synapse Analytics, for sparkconfiguration.
  name: Azure Synapse Analytics Spark Configuration API
  phrasing_intents:
  - id: SparkConfiguration_GetSparkConfigurationsByWorkspace
    intent: List Spark configurations in the workspace
    question: Which Spark configurations are available in my Synapse workspace?
  - id: SparkConfiguration_GetSparkConfiguration
    intent: Get a Spark configuration
    question: How do I read the Spark properties of one configuration?
  - id: SparkConfiguration_CreateOrUpdateSparkConfiguration
    intent: Create or update a Spark configuration
    question: How do I create a Spark configuration with custom Spark properties?
  - id: SparkConfiguration_DeleteSparkConfiguration
    intent: Delete a Spark configuration
    question: How do I delete a Spark configuration I no longer use?
  - id: SparkConfiguration_RenameSparkConfiguration
    intent: Rename a Spark configuration
    question: How do I rename a Spark configuration?
  phrasing_ops: 5
  slug: microsoft-azure-synapse-analytics-sparkconfiguration-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SparkJobDefinition API from Azure Synapse Analytics, for sparkjobdefinition.
  name: Azure Synapse Analytics Spark Job Definition API
  phrasing_intents:
  - id: SparkJobDefinition_GetSparkJobDefinitionsByWorkspace
    intent: List Spark job definitions
    question: Which Spark job definitions exist in my Synapse workspace?
  - id: SparkJobDefinition_GetSparkJobDefinition
    intent: Get a Spark job definition
    question: How do I view the configuration of one Spark job definition?
  - id: SparkJobDefinition_CreateOrUpdateSparkJobDefinition
    intent: Create or update a Spark job definition
    question: How do I create a reusable Spark job definition for batch jobs?
  - id: SparkJobDefinition_DeleteSparkJobDefinition
    intent: Delete a Spark job definition
    question: How do I remove a Spark job definition I no longer use?
  - id: SparkJobDefinition_RenameSparkJobDefinition
    intent: Rename a Spark job definition
    question: How do I rename a Spark job definition?
  - id: SparkJobDefinition_ExecuteSparkJobDefinition
    intent: Execute a Spark job definition
    question: How do I run a Spark job definition as a batch job?
  - id: SparkJobDefinition_DebugSparkJobDefinition
    intent: Debug a Spark job definition
    question: How do I debug a Spark job definition before running it?
  phrasing_ops: 7
  slug: microsoft-azure-synapse-analytics-sparkjobdefinition-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SparkSession API from Azure Synapse Analytics, for sparksession.
  name: Azure Synapse Analytics Spark Session API
  phrasing_intents:
  - id: SparkSession_GetSparkSessions
    intent: List Spark sessions in a pool
    question: Which Spark sessions are running on my Synapse Spark pool?
  - id: SparkSession_CreateSparkSession
    intent: Create a Spark session
    question: How do I start a new Spark session on a Synapse Spark pool?
  - id: SparkSession_GetSparkSession
    intent: Get a Spark session
    question: What are the details of one Spark session?
  - id: SparkSession_CancelSparkSession
    intent: Cancel a Spark session
    question: How do I stop a running Spark session?
  - id: SparkSession_GetSparkStatements
    intent: List statements in a Spark session
    question: What statements have been run in a Spark session?
  - id: SparkSession_CreateSparkStatement
    intent: Run a statement in a Spark session
    question: How do I run a Spark code snippet in an existing session?
  - id: SparkSession_CancelSparkStatement
    intent: Cancel a statement in a Spark session
    question: How do I stop a single statement in a Spark session?
  phrasing_ops: 7
  slug: microsoft-azure-synapse-analytics-sparksession-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlScript API from Azure Synapse Analytics, for sqlscript.
  name: Azure Synapse Analytics Sql Script API
  phrasing_intents:
  - id: SqlScript_GetSqlScriptsByWorkspace
    intent: List SQL scripts in a Synapse workspace
    question: Which SQL scripts are saved in my Synapse workspace?
  - id: SqlScript_GetSqlScript
    intent: Get a SQL script
    question: How do I read the SQL text of a saved script?
  - id: SqlScript_CreateOrUpdateSqlScript
    intent: Create or update a SQL script
    question: How do I save a new SQL script to Synapse?
  - id: SqlScript_DeleteSqlScript
    intent: Delete a SQL script
    question: How do I delete a SQL script I no longer need?
  - id: SqlScript_RenameSqlScript
    intent: Rename a SQL script
    question: How do I rename a saved SQL script?
  phrasing_ops: 5
  slug: microsoft-azure-synapse-analytics-sqlscript-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SynapseLink API from Azure Synapse Analytics, for synapselink.
  name: Azure Synapse Analytics Synapse Link API
  phrasing_intents:
  - id: SynapseLinks_ListByWorkspace
    intent: List Synapse Link configurations
    question: Which Synapse Link configurations exist in my Synapse workspace?
  phrasing_ops: 1
  slug: microsoft-azure-synapse-analytics-synapselink-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Trigger API from Azure Synapse Analytics, for trigger.
  name: Azure Synapse Analytics Trigger API
  phrasing_intents:
  - id: Trigger_GetTriggersByWorkspace
    intent: List triggers in the workspace
    question: Which triggers are defined in my Synapse workspace?
  - id: Trigger_GetTrigger
    intent: Get a trigger
    question: How do I view the definition of one trigger?
  - id: Trigger_CreateOrUpdateTrigger
    intent: Create or update a trigger
    question: How do I create a new schedule trigger?
  - id: Trigger_DeleteTrigger
    intent: Delete a trigger
    question: How do I remove a trigger I no longer need?
  - id: Trigger_SubscribeTriggerToEvents
    intent: Subscribe an event trigger to events
    question: How do I make an event-based trigger listen for events?
  - id: Trigger_GetEventSubscriptionStatus
    intent: Check an event trigger's subscription status
    question: Is my event trigger currently subscribed to events?
  - id: Trigger_UnsubscribeTriggerFromEvents
    intent: Unsubscribe an event trigger from events
    question: How do I stop an event trigger from listening for events?
  - id: Trigger_StartTrigger
    intent: Start a trigger
    question: How do I start a trigger so it runs?
  phrasing_ops: 9
  slug: microsoft-azure-synapse-analytics-trigger-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Git Integration API from Azure Synapse Analytics, for git integration.
  name: Azure Synapse Analytics Git Integration API
  phrasing_intents:
  - id: WorkspaceGitRepoManagement_GetGitHubAccessToken
    intent: Get a GitHub access token for Synapse Git integration
    question: How do I exchange a GitHub access code for a token Synapse can use?
  phrasing_ops: 1
  slug: microsoft-azure-synapse-analytics-git-integration-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IntegrationRuntimes API from Azure Synapse Analytics, for integrationruntimes.
  name: Azure Synapse Analytics Integration Runtimes API
  phrasing_intents:
  - id: IntegrationRuntimes_ListOutboundNetworkDependenciesEndpoints
    intent: List outbound network dependencies of an Azure-SSIS IR
    question: Which outbound network endpoints does an Azure-SSIS integration runtime need to reach?
  phrasing_ops: 1
  slug: microsoft-azure-synapse-analytics-integrationruntimes-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoint Connections API from Azure Synapse Analytics, for private endpoint connections.
  name: Azure Synapse Analytics Private Endpoint Connections API
  phrasing_intents:
  - id: PrivateEndpointConnections_List
    intent: List private endpoint connections on a workspace
    question: Which private endpoint connections are waiting on my Synapse workspace?
  - id: PrivateEndpointConnections_Get
    intent: Get a private endpoint connection
    question: What is the approval state of a private endpoint connection on my Synapse workspace?
  - id: PrivateEndpointConnections_Create
    intent: Approve or reject a private endpoint connection
    question: How do I approve a private endpoint connection request for my Synapse workspace?
  - id: PrivateEndpointConnections_Delete
    intent: Delete a private endpoint connection
    question: How do I remove a private endpoint connection from my Synapse workspace?
  - id: PrivateEndpointConnectionsPrivateLinkHub_List
    intent: List private endpoint connections in a private link hub
    question: What private endpoint connections are in my private link hub?
  - id: PrivateEndpointConnectionsPrivateLinkHub_Get
    intent: Get a private endpoint connection in a private link hub
    question: What is the state of one private endpoint connection in my private link hub?
  phrasing_ops: 6
  slug: microsoft-azure-synapse-analytics-private-endpoint-connections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Role Assignments API from Azure Synapse Analytics, for role assignments.
  name: Azure Synapse Analytics Role Assignments API
  phrasing_intents:
  - id: RoleAssignments_ListRoleAssignments
    intent: List Synapse role assignments
    question: Which users or groups have Synapse built-in roles assigned?
  - id: RoleAssignments_GetRoleAssignmentById
    intent: Get a Synapse role assignment
    question: How do I look up one Synapse role assignment by its ID?
  - id: RoleAssignments_CreateRoleAssignment
    intent: Assign a Synapse built-in role
    question: How do I grant a user a Synapse built-in role?
  - id: RoleAssignments_DeleteRoleAssignmentById
    intent: Revoke a Synapse role assignment
    question: How do I revoke a user's Synapse role?
  phrasing_ops: 4
  slug: microsoft-azure-synapse-analytics-role-assignments-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SQL Pools API from Azure Synapse Analytics, for sql pools.
  name: Azure Synapse Analytics SQL Pools API
  phrasing_intents:
  - id: SqlPools_Get
    intent: Get a Synapse SQL pool
    question: What are the properties of a Synapse SQL pool?
  - id: SqlPools_Update
    intent: Update a Synapse SQL pool
    question: Can I change the SKU of an existing Synapse SQL pool?
  - id: SqlPools_Create
    intent: Create a Synapse SQL pool
    question: How do I create a serverless SQL pool in a Synapse workspace?
  - id: SqlPools_Delete
    intent: Delete a Synapse SQL pool
    question: Can I delete a SQL pool from a Synapse workspace?
  - id: SqlPools_ListByWorkspace
    intent: List SQL pools in a Synapse workspace
    question: Which SQL pools exist in my Synapse workspace?
  - id: SqlPools_Pause
    intent: Pause a Synapse SQL pool
    question: Can I pause a Synapse SQL pool to save costs?
  - id: SqlPools_Resume
    intent: Resume a Synapse SQL pool
    question: Can I resume a paused Synapse SQL pool?
  phrasing_ops: 7
  slug: microsoft-azure-synapse-analytics-sql-pools-api
arazzos:
- description: Stand up a linked service, a dataset, a pipeline, and trigger a run.
  name: Azure Synapse Analytics Build Data Integration Pipeline
  slug: microsoft-azure-synapse-analytics-build-data-integration-pipeline-workflow
- description: Create or update a pipeline, confirm it persisted, then trigger a run.
  name: Azure Synapse Analytics Deploy and Run Pipeline
  slug: microsoft-azure-synapse-analytics-deploy-and-run-pipeline-workflow
- description: Create or update a trigger, confirm it persisted, then start it.
  name: Azure Synapse Analytics Deploy and Start Trigger
  slug: microsoft-azure-synapse-analytics-deploy-and-start-trigger-workflow
- description: Publish a Spark job definition, execute it, and poll the resulting batch.
  name: Azure Synapse Analytics Deploy and Execute Spark Job Definition
  slug: microsoft-azure-synapse-analytics-deploy-execute-spark-job-definition-workflow
- description: Create an interactive Spark session, wait until idle, then run a statement.
  name: Azure Synapse Analytics Open Spark Session and Run Statement
  slug: microsoft-azure-synapse-analytics-open-spark-session-and-run-statement-workflow
- description: Create a dedicated SQL pool, resume its compute, and confirm its state.
  name: Azure Synapse Analytics Provision and Resume SQL Pool
  slug: microsoft-azure-synapse-analytics-provision-and-resume-sql-pool-workflow
- description: Create a linked service, confirm it, then create a dataset bound to it.
  name: Azure Synapse Analytics Provision Linked Service and Dataset
  slug: microsoft-azure-synapse-analytics-provision-linked-service-and-dataset-workflow
- description: Create or update an Apache Spark (big data) pool and confirm its state.
  name: Azure Synapse Analytics Provision Spark Pool
  slug: microsoft-azure-synapse-analytics-provision-spark-pool-workflow
- description: Create or update a Synapse notebook, then read it back to verify it.
  name: Azure Synapse Analytics Publish and Verify Notebook
  slug: microsoft-azure-synapse-analytics-publish-and-verify-notebook-workflow
- description: Create or update a SQL script artifact, then read it back to verify it.
  name: Azure Synapse Analytics Publish and Verify SQL Script
  slug: microsoft-azure-synapse-analytics-publish-and-verify-sql-script-workflow
- description: Submit a Spark batch job to a pool and poll until it reaches a result.
  name: Azure Synapse Analytics Submit and Poll Spark Batch Job
  slug: microsoft-azure-synapse-analytics-submit-and-poll-spark-batch-job-workflow
- description: Subscribe an event trigger to its events and poll until the status settles.
  name: Azure Synapse Analytics Subscribe Trigger to Events
  slug: microsoft-azure-synapse-analytics-subscribe-trigger-to-events-workflow
artifact_total: 483
collections:
- collection_type: postman
  name: Azure Synapse Analytics - Access Control API
  slug: postman-azure-synapse-analytics-access-control
- collection_type: postman
  name: Azure Synapse Analytics - Azure AD Only Authentication API
  slug: postman-azure-synapse-analytics-azure-ad-only-auth
- collection_type: postman
  name: Azure Synapse Analytics - Credential API
  slug: postman-azure-synapse-analytics-credential
- collection_type: postman
  name: Azure Synapse Analytics - Data Flow Debug Session API
  slug: postman-azure-synapse-analytics-data-flow-debug-session
- collection_type: postman
  name: Azure Synapse Analytics - Data Flow API
  slug: postman-azure-synapse-analytics-data-flow
- collection_type: postman
  name: Azure Synapse Analytics - Dataset API
  slug: postman-azure-synapse-analytics-dataset
- collection_type: postman
  name: Azure Synapse Analytics - Firewall Rules API
  slug: postman-azure-synapse-analytics-firewall-rules
- collection_type: postman
  name: Azure Synapse Analytics - Git Integration API
  slug: postman-azure-synapse-analytics-git-integration
- collection_type: postman
  name: Azure Synapse Analytics - Integration Runtimes API
  slug: postman-azure-synapse-analytics-integration-runtimes
- collection_type: postman
  name: Azure Synapse Analytics - Keys API
  slug: postman-azure-synapse-analytics-keys
- collection_type: postman
  name: Azure Synapse Analytics - KQL Script API
  slug: postman-azure-synapse-analytics-kql-script
- collection_type: postman
  name: Azure Synapse Analytics - Kusto Pools API
  slug: postman-azure-synapse-analytics-kusto-pools
- collection_type: postman
  name: Azure Synapse Analytics - Library API
  slug: postman-azure-synapse-analytics-library
- collection_type: postman
  name: Azure Synapse Analytics - Link Connection API
  slug: postman-azure-synapse-analytics-link-connection
- collection_type: postman
  name: Azure Synapse Analytics - Linked Service API
  slug: postman-azure-synapse-analytics-linked-service
- collection_type: postman
  name: Azure Synapse Analytics - Managed Private Endpoints API
  slug: postman-azure-synapse-analytics-managed-private-endpoints
- collection_type: postman
  name: Azure Synapse Analytics - Monitoring API
  slug: postman-azure-synapse-analytics-monitoring
- collection_type: postman
  name: Azure Synapse Analytics - Notebook API
  slug: postman-azure-synapse-analytics-notebook
- collection_type: postman
  name: Azure Synapse Analytics - Pipeline API
  slug: postman-azure-synapse-analytics-pipeline
- collection_type: postman
  name: Azure Synapse Analytics - Private Endpoint Connections API
  slug: postman-azure-synapse-analytics-private-endpoint-connections
- collection_type: postman
  name: Azure Synapse Analytics - Private Link Hubs API
  slug: postman-azure-synapse-analytics-private-link-hubs
- collection_type: postman
  name: Azure Synapse Analytics - Spark Configuration API
  slug: postman-azure-synapse-analytics-spark-configuration
- collection_type: postman
  name: Azure Synapse Analytics - Spark Job Definition API
  slug: postman-azure-synapse-analytics-spark-job-definition
- collection_type: postman
  name: Azure Synapse Analytics - Spark Job API
  slug: postman-azure-synapse-analytics-spark-job
- collection_type: postman
  name: Azure Synapse Analytics - Spark Pools API
  slug: postman-azure-synapse-analytics-spark-pools
- collection_type: postman
  name: Azure Synapse Analytics - SQL Pools API
  slug: postman-azure-synapse-analytics-sql-pools
- collection_type: postman
  name: Azure Synapse Analytics - SQL Script API
  slug: postman-azure-synapse-analytics-sql-script
- collection_type: postman
  name: Azure Synapse Analytics - Synapse Link API
  slug: postman-azure-synapse-analytics-synapse-link
- collection_type: postman
  name: Azure Synapse Analytics - Trigger API
  slug: postman-azure-synapse-analytics-trigger
- collection_type: postman
  name: Azure Synapse Analytics - Workspace API
  slug: postman-azure-synapse-analytics-workspace
- collection_type: open
  name: Azure Synapse Analytics - Access Control API
  slug: open-azure-synapse-analytics-access-control
- collection_type: open
  name: Azure Synapse Analytics - Azure AD Only Authentication API
  slug: open-azure-synapse-analytics-azure-ad-only-auth
- collection_type: open
  name: Azure Synapse Analytics - Credential API
  slug: open-azure-synapse-analytics-credential
- collection_type: open
  name: Azure Synapse Analytics - Data Flow Debug Session API
  slug: open-azure-synapse-analytics-data-flow-debug-session
- collection_type: open
  name: Azure Synapse Analytics - Data Flow API
  slug: open-azure-synapse-analytics-data-flow
- collection_type: open
  name: Azure Synapse Analytics - Dataset API
  slug: open-azure-synapse-analytics-dataset
- collection_type: open
  name: Azure Synapse Analytics - Firewall Rules API
  slug: open-azure-synapse-analytics-firewall-rules
- collection_type: open
  name: Azure Synapse Analytics - Git Integration API
  slug: open-azure-synapse-analytics-git-integration
- collection_type: open
  name: Azure Synapse Analytics - Integration Runtimes API
  slug: open-azure-synapse-analytics-integration-runtimes
- collection_type: open
  name: Azure Synapse Analytics - Keys API
  slug: open-azure-synapse-analytics-keys
- collection_type: open
  name: Azure Synapse Analytics - KQL Script API
  slug: open-azure-synapse-analytics-kql-script
- collection_type: open
  name: Azure Synapse Analytics - Kusto Pools API
  slug: open-azure-synapse-analytics-kusto-pools
- collection_type: open
  name: Azure Synapse Analytics - Library API
  slug: open-azure-synapse-analytics-library
- collection_type: open
  name: Azure Synapse Analytics - Link Connection API
  slug: open-azure-synapse-analytics-link-connection
- collection_type: open
  name: Azure Synapse Analytics - Linked Service API
  slug: open-azure-synapse-analytics-linked-service
- collection_type: open
  name: Azure Synapse Analytics - Managed Private Endpoints API
  slug: open-azure-synapse-analytics-managed-private-endpoints
- collection_type: open
  name: Azure Synapse Analytics - Monitoring API
  slug: open-azure-synapse-analytics-monitoring
- collection_type: open
  name: Azure Synapse Analytics - Notebook API
  slug: open-azure-synapse-analytics-notebook
- collection_type: open
  name: Azure Synapse Analytics - Pipeline API
  slug: open-azure-synapse-analytics-pipeline
- collection_type: open
  name: Azure Synapse Analytics - Private Endpoint Connections API
  slug: open-azure-synapse-analytics-private-endpoint-connections
- collection_type: open
  name: Azure Synapse Analytics - Private Link Hubs API
  slug: open-azure-synapse-analytics-private-link-hubs
- collection_type: open
  name: Azure Synapse Analytics - Spark Configuration API
  slug: open-azure-synapse-analytics-spark-configuration
- collection_type: open
  name: Azure Synapse Analytics - Spark Job Definition API
  slug: open-azure-synapse-analytics-spark-job-definition
- collection_type: open
  name: Azure Synapse Analytics - Spark Job API
  slug: open-azure-synapse-analytics-spark-job
- collection_type: open
  name: Azure Synapse Analytics - Spark Pools API
  slug: open-azure-synapse-analytics-spark-pools
- collection_type: open
  name: Azure Synapse Analytics - SQL Pools API
  slug: open-azure-synapse-analytics-sql-pools
- collection_type: open
  name: Azure Synapse Analytics - SQL Script API
  slug: open-azure-synapse-analytics-sql-script
- collection_type: open
  name: Azure Synapse Analytics - Synapse Link API
  slug: open-azure-synapse-analytics-synapse-link
- collection_type: open
  name: Azure Synapse Analytics - Trigger API
  slug: open-azure-synapse-analytics-trigger
- collection_type: open
  name: Azure Synapse Analytics - Workspace API
  slug: open-azure-synapse-analytics-workspace
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications API
  slug: open-microsoft-azure-synapse-analytics-azureadonlyauthentications-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications BigDataPools API
  slug: open-microsoft-azure-synapse-analytics-bigdatapools-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications Credential API
  slug: open-microsoft-azure-synapse-analytics-credential-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications DataFlow API
  slug: open-microsoft-azure-synapse-analytics-dataflow-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications DataFlowDebugSession API
  slug: open-microsoft-azure-synapse-analytics-dataflowdebugsession-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications Dataset API
  slug: open-microsoft-azure-synapse-analytics-dataset-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications GitIntegration API
  slug: open-microsoft-azure-synapse-analytics-gitintegration-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications IntegrationRuntimes API
  slug: open-microsoft-azure-synapse-analytics-integrationruntimes-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications IpFirewallRules API
  slug: open-microsoft-azure-synapse-analytics-ipfirewallrules-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications Keys API
  slug: open-microsoft-azure-synapse-analytics-keys-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications KqlScripts API
  slug: open-microsoft-azure-synapse-analytics-kqlscripts-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications KustoPools API
  slug: open-microsoft-azure-synapse-analytics-kustopools-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications Library API
  slug: open-microsoft-azure-synapse-analytics-library-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications LinkConnection API
  slug: open-microsoft-azure-synapse-analytics-linkconnection-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications LinkedService API
  slug: open-microsoft-azure-synapse-analytics-linkedservice-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications ManagedPrivateEndpoints API
  slug: open-microsoft-azure-synapse-analytics-managedprivateendpoints-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications Monitoring API
  slug: open-microsoft-azure-synapse-analytics-monitoring-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications Notebook API
  slug: open-microsoft-azure-synapse-analytics-notebook-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications Pipeline API
  slug: open-microsoft-azure-synapse-analytics-pipeline-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications PrivateEndpointConnections API
  slug: open-microsoft-azure-synapse-analytics-privateendpointconnections-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications PrivateLinkHubs API
  slug: open-microsoft-azure-synapse-analytics-privatelinkhubs-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications RoleAssignments API
  slug: open-microsoft-azure-synapse-analytics-roleassignments-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications SparkBatch API
  slug: open-microsoft-azure-synapse-analytics-sparkbatch-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications SparkConfiguration API
  slug: open-microsoft-azure-synapse-analytics-sparkconfiguration-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications SparkJobDefinition API
  slug: open-microsoft-azure-synapse-analytics-sparkjobdefinition-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications SparkSession API
  slug: open-microsoft-azure-synapse-analytics-sparksession-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications SqlPoolRestorePoints API
  slug: open-microsoft-azure-synapse-analytics-sqlpoolrestorepoints-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications SqlPools API
  slug: open-microsoft-azure-synapse-analytics-sqlpools-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications SqlPoolTransparentDataEncryption API
  slug: open-microsoft-azure-synapse-analytics-sqlpooltransparentdataencryption-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications SqlScript API
  slug: open-microsoft-azure-synapse-analytics-sqlscript-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications SynapseLink API
  slug: open-microsoft-azure-synapse-analytics-synapselink-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications Trigger API
  slug: open-microsoft-azure-synapse-analytics-trigger-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications WorkspaceAadAdmins API
  slug: open-microsoft-azure-synapse-analytics-workspaceaadadmins-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications WorkspaceManagedIdentity API
  slug: open-microsoft-azure-synapse-analytics-workspacemanagedidentity-api
- collection_type: open
  name: Azure Synapse Analytics - Access Control AzureADOnlyAuthentications Workspaces API
  slug: open-microsoft-azure-synapse-analytics-workspaces-api
common:
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/overlays/microsoft-azure-synapse-analytics-azureadonlyauthentications-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-azure-synapse-analytics-azureadonlyauthentications-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/well-known/microsoft-azure-synapse-analytics-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-synapse-analytics-www-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/well-known/microsoft-azure-synapse-analytics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-synapse-analytics-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/rules/microsoft-azure-synapse-analytics-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-synapse-analytics-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/rules/microsoft-azure-synapse-analytics-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-synapse-analytics-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/json-ld/microsoft-azure-synapse-analytics-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-synapse-analytics-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/vocabulary/microsoft-azure-synapse-analytics-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-synapse-analytics-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/data-model/microsoft-azure-synapse-analytics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-synapse-analytics-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/cli/microsoft-azure-synapse-analytics-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-synapse-analytics-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/conventions/microsoft-azure-synapse-analytics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-synapse-analytics-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/lifecycle/microsoft-azure-synapse-analytics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-synapse-analytics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/errors/microsoft-azure-synapse-analytics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-synapse-analytics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/conformance/microsoft-azure-synapse-analytics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-synapse-analytics-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/llms/microsoft-azure-synapse-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-synapse-analytics-llms.txt
- group: other
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/hosts/microsoft-azure-synapse-analytics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/microsoft-azure-synapse-analytics-hosts.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/integrations/microsoft-azure-synapse-analytics-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/microsoft-azure-synapse-analytics-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/vendors/microsoft-azure-synapse-analytics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/microsoft-azure-synapse-analytics-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/packages/microsoft-azure-synapse-analytics-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-synapse-analytics-packages.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/rate-limits/microsoft-azure-synapse-analytics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-synapse-analytics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/finops/microsoft-azure-synapse-analytics-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-synapse-analytics-finops.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/plans/microsoft-azure-synapse-analytics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-synapse-analytics-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/capabilities/microsoft-azure-synapse-analytics-capability-edges.yml
  title: Azure Synapse Analytics Business Capability Map
  type: X-CapabilityMap
  url: capabilities/microsoft-azure-synapse-analytics-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/agentic-access/microsoft-azure-synapse-analytics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-synapse-analytics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/security/microsoft-azure-synapse-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-synapse-analytics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/authentication/microsoft-azure-synapse-analytics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-synapse-analytics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/scopes/microsoft-azure-synapse-analytics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-synapse-analytics-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/azure-synapse-analytics/overview
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-build-data-integration-pipeline-workflow.yml
  title: Azure Synapse Analytics Build Data Integration Pipeline
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-build-data-integration-pipeline-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-deploy-and-run-pipeline-workflow.yml
  title: Azure Synapse Analytics Deploy and Run Pipeline
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-deploy-and-run-pipeline-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-deploy-and-start-trigger-workflow.yml
  title: Azure Synapse Analytics Deploy and Start Trigger
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-deploy-and-start-trigger-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-deploy-execute-spark-job-definition-workflow.yml
  title: Azure Synapse Analytics Deploy and Execute Spark Job Definition
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-deploy-execute-spark-job-definition-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-open-spark-session-and-run-statement-workflow.yml
  title: Azure Synapse Analytics Open Spark Session and Run Statement
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-open-spark-session-and-run-statement-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-provision-and-resume-sql-pool-workflow.yml
  title: Azure Synapse Analytics Provision and Resume SQL Pool
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-provision-and-resume-sql-pool-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-provision-linked-service-and-dataset-workflow.yml
  title: Azure Synapse Analytics Provision Linked Service and Dataset
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-provision-linked-service-and-dataset-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-provision-spark-pool-workflow.yml
  title: Azure Synapse Analytics Provision Spark Pool
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-provision-spark-pool-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-publish-and-verify-notebook-workflow.yml
  title: Azure Synapse Analytics Publish and Verify Notebook
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-publish-and-verify-notebook-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-publish-and-verify-sql-script-workflow.yml
  title: Azure Synapse Analytics Publish and Verify SQL Script
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-publish-and-verify-sql-script-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-submit-and-poll-spark-batch-job-workflow.yml
  title: Azure Synapse Analytics Submit and Poll Spark Batch Job
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-submit-and-poll-spark-batch-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-subscribe-trigger-to-events-workflow.yml
  title: Azure Synapse Analytics Subscribe Trigger to Events
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-subscribe-trigger-to-events-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/synapse-analytics/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/synapse-analytics/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://learn.microsoft.com/en-us/azure/synapse-analytics/whats-new
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/category/azuredatabases/blog/azuresynapseanalyticsblog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/synapse-analytics/
- group: other
  title: ''
  type: Best Practices
  url: https://learn.microsoft.com/en-us/azure/synapse-analytics/sql-data-warehouse/sql-data-warehouse-best-practices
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
  type: SDKs
  url: https://learn.microsoft.com/en-us/azure/synapse-analytics/
- group: build
  title: ''
  type: SDK - Python
  url: https://pypi.org/project/azure-synapse-artifacts/
- group: build
  title: ''
  type: SDK - .NET
  url: https://www.nuget.org/packages/Azure.ResourceManager.Synapse/
- group: build
  title: ''
  type: SDK - Java
  url: https://learn.microsoft.com/en-us/java/api/overview/azure/analytics-synapse-artifacts-readme
- group: build
  title: ''
  type: SDK - JavaScript
  url: https://www.npmjs.com/package/@azure/synapse-artifacts
- group: operate
  title: ''
  type: Community
  url: https://techcommunity.microsoft.com/category/azuredatabases/blog/azuresynapseanalyticsblog
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/synapse-analytics
- group: start
  title: ''
  type: Login
  url: https://portal.azure.com/
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.microsoft.com/en-us/azure/synapse-analytics/
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/t5/azure-synapse-analytics-blog/bg-p/AzureSynapseAnalyticsBlog
coverage:
  checked: '2026-12-24'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://learn.microsoft.com/en-us/rest/api/synapse/
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-01-01'
description: Azure Synapse Analytics is a unified analytics service that brings together big data and data warehousing. It enables data engineers, data scientists, and business analysts to ingest, prepare, manage, and serve data for immediate insights. By integrating SQL data warehousing, Apache Spark, and data pipelines, it supports end‑to‑end analytics, from data ingestion and transformation to advanced analytics and reporting, all within a secure, scalable Azure environment.
finops:
- has_sources: true
  method: derived
  name: Azure Synapse Analytics Finops
  primary_unit: 5,000 synapse commit units (scus) over 12 months
  service_category: ''
  slug: microsoft-azure-synapse-analytics-finops
  template: false
image: https://azure.microsoft.com/svghandler/synapse-analytics/
json_schemas:
- name: Azure Synapse Analytics Dataset
  property_count: 5
  slug: azure-synapse-analytics-dataset
- name: Azure Synapse Analytics Firewall Rule
  property_count: 4
  slug: azure-synapse-analytics-firewall-rule
- name: Azure Synapse Analytics Linked Service
  property_count: 5
  slug: azure-synapse-analytics-linked-service
- name: Azure Synapse Analytics Notebook
  property_count: 5
  slug: azure-synapse-analytics-notebook
- name: Azure Synapse Analytics Pipeline
  property_count: 5
  slug: azure-synapse-analytics-pipeline
- name: Azure Synapse Analytics Role Assignment
  property_count: 5
  slug: azure-synapse-analytics-role-assignment
- name: Azure Synapse Analytics Spark Batch Job
  property_count: 14
  slug: azure-synapse-analytics-spark-batch-job
- name: Azure Synapse Analytics Spark Pool
  property_count: 6
  slug: azure-synapse-analytics-spark-pool
- name: Azure Synapse Analytics SQL Pool
  property_count: 7
  slug: azure-synapse-analytics-sql-pool
- name: Azure Synapse Analytics Trigger
  property_count: 5
  slug: azure-synapse-analytics-trigger
- name: Azure Synapse Analytics Workspace
  property_count: 7
  slug: azure-synapse-analytics-workspace
- name: Activity
  property_count: 4
  slug: microsoft-azure-synapse-analytics-activity
- name: AddDataFlowToDebugSessionResponse
  property_count: 1
  slug: microsoft-azure-synapse-analytics-adddataflowtodebugsessionresponse
- name: ArtifactRenameRequest
  property_count: 1
  slug: microsoft-azure-synapse-analytics-artifact-rename-request
- name: ArtifactRenameRequest
  property_count: 1
  slug: microsoft-azure-synapse-analytics-artifactrenamerequest
- name: AutoPauseProperties
  property_count: 2
  slug: microsoft-azure-synapse-analytics-autopauseproperties
- name: AutoScaleProperties
  property_count: 3
  slug: microsoft-azure-synapse-analytics-autoscaleproperties
- name: AvailableRpOperation
  property_count: 5
  slug: microsoft-azure-synapse-analytics-available-rp-operation
- name: AzureADOnlyAuthenticationListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-azure-adonly-authentication-list-result
- name: AzureADOnlyAuthentication
  property_count: 1
  slug: microsoft-azure-synapse-analytics-azure-adonly-authentication
- name: AzureADOnlyAuthentication
  property_count: 4
  slug: microsoft-azure-synapse-analytics-azureadonlyauthentication
- name: AzureADOnlyAuthenticationListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-azureadonlyauthenticationlistresult
- name: BigDataPoolPatchInfo
  property_count: 1
  slug: microsoft-azure-synapse-analytics-bigdatapoolpatchinfo
- name: BigDataPoolResourceInfo
  property_count: 6
  slug: microsoft-azure-synapse-analytics-bigdatapoolresourceinfo
- name: BigDataPoolResourceInfoListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-bigdatapoolresourceinfolistresult
- name: BigDataPoolResourceProperties
  property_count: 16
  slug: microsoft-azure-synapse-analytics-bigdatapoolresourceproperties
- name: Check name availability request
  property_count: 2
  slug: microsoft-azure-synapse-analytics-check-name-availability-request
- name: Check name availability response
  property_count: 4
  slug: microsoft-azure-synapse-analytics-check-name-availability-response
- name: CreateDataFlowDebugSessionRequest
  property_count: 4
  slug: microsoft-azure-synapse-analytics-create-data-flow-debug-session-request
- name: CreateDataFlowDebugSessionResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-create-data-flow-debug-session-response
- name: CreateRunResponse
  property_count: 1
  slug: microsoft-azure-synapse-analytics-create-run-response
- name: CreateSqlPoolRestorePointDefinition
  property_count: 1
  slug: microsoft-azure-synapse-analytics-create-sql-pool-restore-point-definition
- name: CreateDataFlowDebugSessionRequest
  property_count: 4
  slug: microsoft-azure-synapse-analytics-createdataflowdebugsessionrequest
- name: CreateDataFlowDebugSessionResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-createdataflowdebugsessionresponse
- name: CreateRunResponse
  property_count: 1
  slug: microsoft-azure-synapse-analytics-createrunresponse
- name: CreateSqlPoolRestorePointDefinition
  property_count: 1
  slug: microsoft-azure-synapse-analytics-createsqlpoolrestorepointdefinition
- name: CredentialListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-credential-list-response
- name: CredentialResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-credential-resource
- name: Credential
  property_count: 4
  slug: microsoft-azure-synapse-analytics-credential
- name: CredentialListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-credentiallistresponse
- name: CredentialResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-credentialresource
- name: DataFlowDebugCommandRequest
  property_count: 3
  slug: microsoft-azure-synapse-analytics-data-flow-debug-command-request
- name: DataFlowDebugCommandResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-data-flow-debug-command-response
- name: DataFlowDebugPackage
  property_count: 6
  slug: microsoft-azure-synapse-analytics-data-flow-debug-package
- name: DataFlowListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-data-flow-list-response
- name: DataFlowResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-data-flow-resource
- name: DataMaskingPolicy
  property_count: 4
  slug: microsoft-azure-synapse-analytics-data-masking-policy
- name: DataMaskingRuleListResult
  property_count: 1
  slug: microsoft-azure-synapse-analytics-data-masking-rule-list-result
- name: DataMaskingRule
  property_count: 3
  slug: microsoft-azure-synapse-analytics-data-masking-rule
- name: DataWarehouseUserActivities
  property_count: 1
  slug: microsoft-azure-synapse-analytics-data-warehouse-user-activities
- name: DatabaseEntity
  property_count: 4
  slug: microsoft-azure-synapse-analytics-database-entity
- name: DataFlow
  property_count: 5
  slug: microsoft-azure-synapse-analytics-dataflow
- name: DataFlowDebugCommandRequest
  property_count: 3
  slug: microsoft-azure-synapse-analytics-dataflowdebugcommandrequest
- name: DataFlowDebugCommandResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-dataflowdebugcommandresponse
- name: DataFlowDebugPackage
  property_count: 6
  slug: microsoft-azure-synapse-analytics-dataflowdebugpackage
- name: DataFlowListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-dataflowlistresponse
- name: DataFlowResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-dataflowresource
- name: DataLakeStorageAccountDetails
  property_count: 4
  slug: microsoft-azure-synapse-analytics-datalakestorageaccountdetails
- name: DatasetListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-dataset-list-response
- name: DatasetResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-dataset-resource
- name: Dataset
  property_count: 8
  slug: microsoft-azure-synapse-analytics-dataset
- name: DatasetListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-datasetlistresponse
- name: DatasetResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-datasetresource
- name: DDLBatch
  property_count: 1
  slug: microsoft-azure-synapse-analytics-ddlbatch
- name: DedicatedSQLminimalTlsSettingsListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-dedicated-sqlminimal-tls-settings-list-result
- name: DedicatedSQLminimalTlsSettings
  property_count: 2
  slug: microsoft-azure-synapse-analytics-dedicated-sqlminimal-tls-settings
- name: DeleteDataFlowDebugSessionRequest
  property_count: 1
  slug: microsoft-azure-synapse-analytics-deletedataflowdebugsessionrequest
- name: DynamicExecutorAllocation
  property_count: 3
  slug: microsoft-azure-synapse-analytics-dynamicexecutorallocation
- name: EncryptionProtectorListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-encryption-protector-list-result
- name: EncryptionProtector
  property_count: 3
  slug: microsoft-azure-synapse-analytics-encryption-protector
- name: ErrorResponse
  property_count: 1
  slug: microsoft-azure-synapse-analytics-errorresponse
- name: ExtendedServerBlobAuditingPolicyListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-extended-server-blob-auditing-policy-list-result
- name: ExtendedServerBlobAuditingPolicy
  property_count: 1
  slug: microsoft-azure-synapse-analytics-extended-server-blob-auditing-policy
- name: ExtendedSqlPoolBlobAuditingPolicyListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-extended-sql-pool-blob-auditing-policy-list-result
- name: ExtendedSqlPoolBlobAuditingPolicy
  property_count: 1
  slug: microsoft-azure-synapse-analytics-extended-sql-pool-blob-auditing-policy
- name: GeoBackupPolicyListResult
  property_count: 1
  slug: microsoft-azure-synapse-analytics-geo-backup-policy-list-result
- name: GeoBackupPolicy
  property_count: 3
  slug: microsoft-azure-synapse-analytics-geo-backup-policy
- name: GitHubAccessTokenRequest
  property_count: 3
  slug: microsoft-azure-synapse-analytics-git-hub-access-token-request
- name: GitHubAccessTokenResponse
  property_count: 1
  slug: microsoft-azure-synapse-analytics-git-hub-access-token-response
- name: GitHubAccessTokenRequest
  property_count: 3
  slug: microsoft-azure-synapse-analytics-githubaccesstokenrequest
- name: GitHubAccessTokenResponse
  property_count: 1
  slug: microsoft-azure-synapse-analytics-githubaccesstokenresponse
- name: IntegrationRuntimeConnectionInfo
  property_count: 6
  slug: microsoft-azure-synapse-analytics-integration-runtime-connection-info
- name: IntegrationRuntimeListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-integration-runtime-list-response
- name: IntegrationRuntimeMonitoringData
  property_count: 2
  slug: microsoft-azure-synapse-analytics-integration-runtime-monitoring-data
- name: IntegrationRuntimeOutboundNetworkDependenciesEndpointsResponse
  property_count: 1
  slug: microsoft-azure-synapse-analytics-integration-runtime-outbound-network-dependencies-endpoints-response
- name: IntegrationRuntime
  property_count: 2
  slug: microsoft-azure-synapse-analytics-integrationruntime
- name: IntegrationRuntimeListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-integrationruntimelistresponse
- name: IntegrationRuntimeResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-integrationruntimeresource
- name: IpFirewallRuleInfo
  property_count: 4
  slug: microsoft-azure-synapse-analytics-ipfirewallruleinfo
- name: IpFirewallRuleInfoListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-ipfirewallruleinfolistresult
- name: Key
  property_count: 4
  slug: microsoft-azure-synapse-analytics-key
- name: KeyInfoListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-keyinfolistresult
- name: KqlScriptResource
  property_count: 4
  slug: microsoft-azure-synapse-analytics-kql-script-resource
- name: KqlScriptsResourceCollectionResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-kql-scripts-resource-collection-response
- name: KqlScript
  property_count: 3
  slug: microsoft-azure-synapse-analytics-kqlscript
- name: KqlScriptResource
  property_count: 4
  slug: microsoft-azure-synapse-analytics-kqlscriptresource
- name: KqlScriptsResourceCollectionResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-kqlscriptsresourcecollectionresponse
- name: KustoPoolListResult
  property_count: 1
  slug: microsoft-azure-synapse-analytics-kusto-pool-list-result
- name: KustoPool
  property_count: 8
  slug: microsoft-azure-synapse-analytics-kusto-pool
- name: KustoPoolUpdate
  property_count: 3
  slug: microsoft-azure-synapse-analytics-kusto-pool-update
- name: KustoPool
  property_count: 8
  slug: microsoft-azure-synapse-analytics-kustopool
- name: KustoPoolListResult
  property_count: 1
  slug: microsoft-azure-synapse-analytics-kustopoollistresult
- name: KustoPoolUpdate
  property_count: 3
  slug: microsoft-azure-synapse-analytics-kustopoolupdate
- name: LibraryListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-library-list-response
- name: LibraryResource
  property_count: 2
  slug: microsoft-azure-synapse-analytics-library-resource
- name: LibraryInfo
  property_count: 4
  slug: microsoft-azure-synapse-analytics-libraryinfo
- name: LibraryListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-librarylistresponse
- name: LibraryResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-libraryresource
- name: LinkConnectionDetailedStatus
  property_count: 9
  slug: microsoft-azure-synapse-analytics-link-connection-detailed-status
- name: LinkConnectionListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-link-connection-list-response
- name: LinkConnectionResource
  property_count: 4
  slug: microsoft-azure-synapse-analytics-link-connection-resource
- name: LinkTableListResponse
  property_count: 1
  slug: microsoft-azure-synapse-analytics-link-table-list-response
- name: LinkConnectionDetailedStatus
  property_count: 9
  slug: microsoft-azure-synapse-analytics-linkconnectiondetailedstatus
- name: LinkConnectionListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-linkconnectionlistresponse
- name: LinkConnectionResource
  property_count: 4
  slug: microsoft-azure-synapse-analytics-linkconnectionresource
- name: LinkedServiceListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-linked-service-list-response
- name: LinkedServiceResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-linked-service-resource
- name: LinkedService
  property_count: 6
  slug: microsoft-azure-synapse-analytics-linkedservice
- name: LinkedServiceListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-linkedservicelistresponse
- name: LinkedServiceReference
  property_count: 2
  slug: microsoft-azure-synapse-analytics-linkedservicereference
- name: LinkedServiceResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-linkedserviceresource
- name: LinkTableListResponse
  property_count: 1
  slug: microsoft-azure-synapse-analytics-linktablelistresponse
- name: ListSqlPoolSecurityAlertPolicies
  property_count: 2
  slug: microsoft-azure-synapse-analytics-list-sql-pool-security-alert-policies
- name: MaintenanceWindowOptions
  property_count: 1
  slug: microsoft-azure-synapse-analytics-maintenance-window-options
- name: MaintenanceWindows
  property_count: 1
  slug: microsoft-azure-synapse-analytics-maintenance-windows
- name: Managed Identity Sql Control Settings
  property_count: 1
  slug: microsoft-azure-synapse-analytics-managed-identity-sql-control-settings-model
- name: ManagedPrivateEndpointListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-managed-private-endpoint-list-response
- name: ManagedPrivateEndpoint
  property_count: 4
  slug: microsoft-azure-synapse-analytics-managed-private-endpoint
- name: ManagedIdentity
  property_count: 3
  slug: microsoft-azure-synapse-analytics-managedidentity
- name: ManagedIdentitySqlControlSettingsModel
  property_count: 4
  slug: microsoft-azure-synapse-analytics-managedidentitysqlcontrolsettingsmodel
- name: ManagedPrivateEndpoint
  property_count: 4
  slug: microsoft-azure-synapse-analytics-managedprivateendpoint
- name: ManagedPrivateEndpointListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-managedprivateendpointlistresponse
- name: MDEntity
  property_count: 4
  slug: microsoft-azure-synapse-analytics-mdentity
- name: NotebookListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-notebook-list-response
- name: NotebookResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-notebook-resource
- name: Notebook
  property_count: 8
  slug: microsoft-azure-synapse-analytics-notebook
- name: NotebookCell
  property_count: 4
  slug: microsoft-azure-synapse-analytics-notebookcell
- name: NotebookListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-notebooklistresponse
- name: NotebookResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-notebookresource
- name: OperationResource
  property_count: 8
  slug: microsoft-azure-synapse-analytics-operation-resource
- name: ParameterSpecification
  property_count: 2
  slug: microsoft-azure-synapse-analytics-parameterspecification
- name: PipelineListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-pipeline-list-response
- name: PipelineResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-pipeline-resource
- name: Pipeline
  property_count: 7
  slug: microsoft-azure-synapse-analytics-pipeline
- name: PipelineListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-pipelinelistresponse
- name: PipelineResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-pipelineresource
- name: PrivateEndpointConnectionForPrivateLinkHub_ResourceCollectionResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-private-endpoint-connection-for-private-link-hub-resource-collection-response
- name: PrivateEndpointConnectionForPrivateLinkHub
  property_count: 4
  slug: microsoft-azure-synapse-analytics-private-endpoint-connection-for-private-link-hub
- name: PrivateEndpointConnectionList
  property_count: 2
  slug: microsoft-azure-synapse-analytics-private-endpoint-connection-list
- name: PrivateEndpointConnection
  property_count: 1
  slug: microsoft-azure-synapse-analytics-private-endpoint-connection
- name: PrivateLinkResourceListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-private-link-resource-list-result
- name: PrivateLinkResource
  property_count: 1
  slug: microsoft-azure-synapse-analytics-private-link-resource
- name: PrivateEndpointConnection
  property_count: 4
  slug: microsoft-azure-synapse-analytics-privateendpointconnection
- name: PrivateEndpointConnectionList
  property_count: 2
  slug: microsoft-azure-synapse-analytics-privateendpointconnectionlist
- name: PrivateLinkHub
  property_count: 6
  slug: microsoft-azure-synapse-analytics-privatelinkhub
- name: PrivateLinkHubInfoListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-privatelinkhubinfolistresult
- name: PrivateLinkHubPatchInfo
  property_count: 1
  slug: microsoft-azure-synapse-analytics-privatelinkhubpatchinfo
- name: QueryArtifactsResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-query-artifacts-response
- name: QueryDataFlowDebugSessionsResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-query-data-flow-debug-sessions-response
- name: QueryDataFlowDebugSessionsResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-querydataflowdebugsessionsresponse
- name: RecommendedSensitivityLabelUpdateList
  property_count: 1
  slug: microsoft-azure-synapse-analytics-recommended-sensitivity-label-update-list
- name: RecoverableSqlPoolListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-recoverable-sql-pool-list-result
- name: RecoverableSqlPool
  property_count: 1
  slug: microsoft-azure-synapse-analytics-recoverable-sql-pool
- name: ReplaceAllFirewallRulesOperationResponse
  property_count: 1
  slug: microsoft-azure-synapse-analytics-replaceallfirewallrulesoperationresponse
- name: ReplaceAllIpFirewallRulesRequest
  property_count: 1
  slug: microsoft-azure-synapse-analytics-replaceallipfirewallrulesrequest
- name: ReplicationLinkListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-replication-link-list-result
- name: ReplicationLink
  property_count: 3
  slug: microsoft-azure-synapse-analytics-replication-link
- name: RestorableDroppedSqlPoolListResult
  property_count: 1
  slug: microsoft-azure-synapse-analytics-restorable-dropped-sql-pool-list-result
- name: RestorableDroppedSqlPool
  property_count: 2
  slug: microsoft-azure-synapse-analytics-restorable-dropped-sql-pool
- name: RestorePointListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-restore-point-list-result
- name: RestorePoint
  property_count: 2
  slug: microsoft-azure-synapse-analytics-restore-point
- name: RestorePoint
  property_count: 5
  slug: microsoft-azure-synapse-analytics-restorepoint
- name: RestorePointListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-restorepointlistresult
- name: RoleAssignmentDetails
  property_count: 5
  slug: microsoft-azure-synapse-analytics-role-assignment-details
- name: RoleAssignmentDetails
  property_count: 5
  slug: microsoft-azure-synapse-analytics-roleassignmentdetails
- name: RoleAssignmentDetailsList
  property_count: 2
  slug: microsoft-azure-synapse-analytics-roleassignmentdetailslist
- name: RoleAssignmentRequest
  property_count: 4
  slug: microsoft-azure-synapse-analytics-roleassignmentrequest
- name: SelfHostedIntegrationRuntimeNode
  property_count: 18
  slug: microsoft-azure-synapse-analytics-self-hosted-integration-runtime-node
- name: SensitivityLabelListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-sensitivity-label-list-result
- name: SensitivityLabel
  property_count: 2
  slug: microsoft-azure-synapse-analytics-sensitivity-label
- name: SensitivityLabelUpdateList
  property_count: 1
  slug: microsoft-azure-synapse-analytics-sensitivity-label-update-list
- name: ServerBlobAuditingPolicyListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-server-blob-auditing-policy-list-result
- name: ServerBlobAuditingPolicy
  property_count: 1
  slug: microsoft-azure-synapse-analytics-server-blob-auditing-policy
- name: ServerSecurityAlertPolicyListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-server-security-alert-policy-list-result
- name: ServerSecurityAlertPolicy
  property_count: 1
  slug: microsoft-azure-synapse-analytics-server-security-alert-policy
- name: ServerUsageListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-server-usage-list-result
- name: ServerVulnerabilityAssessmentListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-server-vulnerability-assessment-list-result
- name: ServerVulnerabilityAssessment
  property_count: 1
  slug: microsoft-azure-synapse-analytics-server-vulnerability-assessment
- name: Sku
  property_count: 3
  slug: microsoft-azure-synapse-analytics-sku
- name: SparkBatchJobCollection
  property_count: 3
  slug: microsoft-azure-synapse-analytics-spark-batch-job-collection
- name: SparkBatchJobOptions
  property_count: 14
  slug: microsoft-azure-synapse-analytics-spark-batch-job-options
- name: SparkBatchJob
  property_count: 14
  slug: microsoft-azure-synapse-analytics-spark-batch-job
- name: SparkConfigurationListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-spark-configuration-list-response
- name: SparkConfigurationResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-spark-configuration-resource
- name: SparkJobDefinitionListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-spark-job-definition-list-response
- name: SparkJobDefinitionResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-spark-job-definition-resource
- name: SparkJobListViewResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-spark-job-list-view-response
- name: SparkSessionCollection
  property_count: 3
  slug: microsoft-azure-synapse-analytics-spark-session-collection
- name: SparkSessionOptions
  property_count: 7
  slug: microsoft-azure-synapse-analytics-spark-session-options
- name: SparkSession
  property_count: 10
  slug: microsoft-azure-synapse-analytics-spark-session
- name: SparkStatementCollection
  property_count: 2
  slug: microsoft-azure-synapse-analytics-spark-statement-collection
- name: SparkStatementOptions
  property_count: 2
  slug: microsoft-azure-synapse-analytics-spark-statement-options
- name: SparkStatement
  property_count: 4
  slug: microsoft-azure-synapse-analytics-spark-statement
- name: SparkBatchJob
  property_count: 5
  slug: microsoft-azure-synapse-analytics-sparkbatchjob
- name: SparkBatchJobCollection
  property_count: 3
  slug: microsoft-azure-synapse-analytics-sparkbatchjobcollection
- name: SparkBatchJobOptions
  property_count: 14
  slug: microsoft-azure-synapse-analytics-sparkbatchjoboptions
- name: SparkConfigProperties
  property_count: 4
  slug: microsoft-azure-synapse-analytics-sparkconfigproperties
- name: SparkConfiguration
  property_count: 7
  slug: microsoft-azure-synapse-analytics-sparkconfiguration
- name: SparkConfigurationListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-sparkconfigurationlistresponse
- name: SparkConfigurationResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-sparkconfigurationresource
- name: SparkJob
  property_count: 15
  slug: microsoft-azure-synapse-analytics-sparkjob
- name: SparkJobDefinition
  property_count: 6
  slug: microsoft-azure-synapse-analytics-sparkjobdefinition
- name: SparkJobDefinitionListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-sparkjobdefinitionlistresponse
- name: SparkJobDefinitionResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-sparkjobdefinitionresource
- name: SparkJobListViewResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-sparkjoblistviewresponse
- name: SparkSession
  property_count: 10
  slug: microsoft-azure-synapse-analytics-sparksession
- name: SparkSessionCollection
  property_count: 3
  slug: microsoft-azure-synapse-analytics-sparksessioncollection
- name: SparkSessionOptions
  property_count: 7
  slug: microsoft-azure-synapse-analytics-sparksessionoptions
- name: SparkStatement
  property_count: 4
  slug: microsoft-azure-synapse-analytics-sparkstatement
- name: SparkStatementCancellationResult
  property_count: 1
  slug: microsoft-azure-synapse-analytics-sparkstatementcancellationresult
- name: SparkStatementCollection
  property_count: 2
  slug: microsoft-azure-synapse-analytics-sparkstatementcollection
- name: SparkStatementOptions
  property_count: 2
  slug: microsoft-azure-synapse-analytics-sparkstatementoptions
- name: SqlPoolBlobAuditingPolicyListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-sql-pool-blob-auditing-policy-list-result
- name: SqlPoolBlobAuditingPolicy
  property_count: 2
  slug: microsoft-azure-synapse-analytics-sql-pool-blob-auditing-policy
- name: SqlPoolBlobAuditingPolicySqlPoolOperationListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-sql-pool-blob-auditing-policy-sql-pool-operation-list-result
- name: SqlPoolColumnListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-sql-pool-column-list-result
- name: SqlPoolColumn
  property_count: 1
  slug: microsoft-azure-synapse-analytics-sql-pool-column
- name: SqlPoolConnectionPolicy
  property_count: 3
  slug: microsoft-azure-synapse-analytics-sql-pool-connection-policy
- name: SQL pool collection
  property_count: 2
  slug: microsoft-azure-synapse-analytics-sql-pool-info-list-result
- name: SQL pool patch info
  property_count: 4
  slug: microsoft-azure-synapse-analytics-sql-pool-patch-info
- name: SqlPoolSchemaListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-sql-pool-schema-list-result
- name: SqlPoolSchema
  property_count: 0
  slug: microsoft-azure-synapse-analytics-sql-pool-schema
- name: SQL pool
  property_count: 4
  slug: microsoft-azure-synapse-analytics-sql-pool
- name: SqlPoolSecurityAlertPolicy
  property_count: 1
  slug: microsoft-azure-synapse-analytics-sql-pool-security-alert-policy
- name: SqlPoolTableListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-sql-pool-table-list-result
- name: SqlPoolTable
  property_count: 0
  slug: microsoft-azure-synapse-analytics-sql-pool-table
- name: SqlPoolUsageListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-sql-pool-usage-list-result
- name: SqlPoolVulnerabilityAssessmentListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-sql-pool-vulnerability-assessment-list-result
- name: SqlPoolVulnerabilityAssessmentRuleBaseline
  property_count: 1
  slug: microsoft-azure-synapse-analytics-sql-pool-vulnerability-assessment-rule-baseline
- name: SqlPoolVulnerabilityAssessmentScansExport
  property_count: 1
  slug: microsoft-azure-synapse-analytics-sql-pool-vulnerability-assessment-scans-export
- name: SqlPoolVulnerabilityAssessment
  property_count: 1
  slug: microsoft-azure-synapse-analytics-sql-pool-vulnerability-assessment
- name: SqlQueryStringDataModel
  property_count: 1
  slug: microsoft-azure-synapse-analytics-sql-query-string-data-model
- name: SqlScriptListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-sql-script-list-response
- name: SqlScriptResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-sql-script-resource
- name: SqlPool
  property_count: 7
  slug: microsoft-azure-synapse-analytics-sqlpool
- name: SqlPoolInfoListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-sqlpoolinfolistresult
- name: SqlPoolPatchInfo
  property_count: 4
  slug: microsoft-azure-synapse-analytics-sqlpoolpatchinfo
- name: SqlPoolProperties
  property_count: 10
  slug: microsoft-azure-synapse-analytics-sqlpoolproperties
- name: SqlQueryStringDataModel
  property_count: 1
  slug: microsoft-azure-synapse-analytics-sqlquerystringdatamodel
- name: SqlScript
  property_count: 4
  slug: microsoft-azure-synapse-analytics-sqlscript
- name: SqlScriptContent
  property_count: 4
  slug: microsoft-azure-synapse-analytics-sqlscriptcontent
- name: SqlScriptListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-sqlscriptlistresponse
- name: SqlScriptResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-sqlscriptresource
- name: SsisObjectMetadataStatusResponse
  property_count: 4
  slug: microsoft-azure-synapse-analytics-ssis-object-metadata-status-response
- name: SyMSAPIDDLResponse
  property_count: 7
  slug: microsoft-azure-synapse-analytics-sy-msapiddlresponse
- name: SyMSAPIDDLResponses
  property_count: 1
  slug: microsoft-azure-synapse-analytics-sy-msapiddlresponses
- name: SynapseLinkListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-synapse-link-list-result
- name: SynapseLink
  property_count: 4
  slug: microsoft-azure-synapse-analytics-synapselink
- name: SynapseLinkListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-synapselinklistresult
- name: TransparentDataEncryptionListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-transparent-data-encryption-list-result
- name: TransparentDataEncryption
  property_count: 2
  slug: microsoft-azure-synapse-analytics-transparent-data-encryption
- name: TransparentDataEncryption
  property_count: 5
  slug: microsoft-azure-synapse-analytics-transparentdataencryption
- name: TriggerListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-trigger-list-response
- name: TriggerResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-trigger-resource
- name: Trigger
  property_count: 5
  slug: microsoft-azure-synapse-analytics-trigger
- name: TriggerSubscriptionOperationStatus
  property_count: 2
  slug: microsoft-azure-synapse-analytics-trigger-subscription-operation-status
- name: TriggerListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-triggerlistresponse
- name: TriggerResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-triggerresource
- name: TriggerSubscriptionOperationStatus
  property_count: 2
  slug: microsoft-azure-synapse-analytics-triggersubscriptionoperationstatus
- name: UpdateIntegrationRuntimeRequest
  property_count: 2
  slug: microsoft-azure-synapse-analytics-update-integration-runtime-request
- name: VariableSpecification
  property_count: 2
  slug: microsoft-azure-synapse-analytics-variablespecification
- name: VulnerabilityAssessmentScanRecordListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-vulnerability-assessment-scan-record-list-result
- name: VulnerabilityAssessmentScanRecord
  property_count: 1
  slug: microsoft-azure-synapse-analytics-vulnerability-assessment-scan-record
- name: WorkloadClassifierListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-workload-classifier-list-result
- name: WorkloadClassifier
  property_count: 1
  slug: microsoft-azure-synapse-analytics-workload-classifier
- name: WorkloadGroupListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-workload-group-list-result
- name: WorkloadGroup
  property_count: 1
  slug: microsoft-azure-synapse-analytics-workload-group
- name: Workspace
  property_count: 7
  slug: microsoft-azure-synapse-analytics-workspace
- name: WorkspaceAadAdminInfo
  property_count: 4
  slug: microsoft-azure-synapse-analytics-workspaceaadadmininfo
- name: WorkspaceInfoListResult
  property_count: 2
  slug: microsoft-azure-synapse-analytics-workspaceinfolistresult
- name: WorkspacePatchInfo
  property_count: 3
  slug: microsoft-azure-synapse-analytics-workspacepatchinfo
- name: WorkspaceProperties
  property_count: 12
  slug: microsoft-azure-synapse-analytics-workspaceproperties
json_structures:
- name: Azure Synapse Analytics Structure
  property_count: 0
  slug: microsoft-azure-synapse-analytics-structure
jsonld:
- class_count: 0
  name: Azure Synapse Analytics Context
  property_count: 25
  slug: azure-synapse-analytics-context
- class_count: 120
  name: Microsoft Azure Synapse Analytics Context
  property_count: 179
  slug: microsoft-azure-synapse-analytics-context
layout: provider
modified: '2026-11-04'
name: Azure Synapse Analytics
nav: Providers
network: true
overview: 'Azure Synapse Analytics publishes 45 API contracts, indexed on the [APIs.io](https://apis.io/) network as 78 APIs, including BigDataPools API, IpFirewallRules API, Keys API, and 75 more. Tagged areas include Analytics, Apache Spark, Big Data, Data Integration, and Data Warehouse.


  The Azure Synapse Analytics catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Azure Synapse Analytics'' developer surface includes CLI, authentication, developer portal, documentation, getting-started guide, changelog, engineering blog, and 57 more developer resources.'
plans:
- name: Azure Synapse Analytics Plans Pricing
  plan_count: 6
  slug: microsoft-azure-synapse-analytics-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 10
  name: Azure Synapse Analytics Rate Limits
  slug: microsoft-azure-synapse-analytics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Azure Synapse Analytics — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: microsoft-azure-synapse-analytics-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Azure Synapse Analytics API Rules
  rule_count: 57
  severity_counts:
    error: 40
    hint: 0
    info: 4
    warn: 13
  slug: microsoft-azure-synapse-analytics-rules
scopes:
- name: Azure Synapse Analytics Scopes
  scope_count: 1
  slug: microsoft-azure-synapse-analytics-scopes
  summary_line: 1 scope · implicit
score:
  band: exemplar
  composite: 69.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 64.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.03
  coverage:
    artifact_dirs: 44
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 65.4
    developer_ergonomics: 68.0
    discoverability: 89.3
    operational_transparency: 71.4
  previous_composite: 68.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 98.7
      derived: 0
      marker_coverage: 0.0
      total: 78
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-azure-synapse-analytics/microsoft-azure-synapse-analytics-2026-06-20T185441.png
security:
- kind: authentication
  name: Azure Synapse Analytics Authentication
  slug: microsoft-azure-synapse-analytics-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Synapse Analytics Domain Security
  slug: microsoft-azure-synapse-analytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: microsoft-azure-synapse-analytics-create-and-run-pipeline
  slug: microsoft-azure-synapse-analytics-create-and-run-pipeline
  url: https://artifacts.apis.io/microsoft-azure-synapse-analytics/skills/microsoft-azure-synapse-analytics-create-and-run-pipeline.md
- name: microsoft-azure-synapse-analytics-create-and-start-trigger
  slug: microsoft-azure-synapse-analytics-create-and-start-trigger
  url: https://artifacts.apis.io/microsoft-azure-synapse-analytics/skills/microsoft-azure-synapse-analytics-create-and-start-trigger.md
- name: microsoft-azure-synapse-analytics-create-or-update-dataset
  slug: microsoft-azure-synapse-analytics-create-or-update-dataset
  url: https://artifacts.apis.io/microsoft-azure-synapse-analytics/skills/microsoft-azure-synapse-analytics-create-or-update-dataset.md
- name: microsoft-azure-synapse-analytics-create-or-update-notebook
  slug: microsoft-azure-synapse-analytics-create-or-update-notebook
  url: https://artifacts.apis.io/microsoft-azure-synapse-analytics/skills/microsoft-azure-synapse-analytics-create-or-update-notebook.md
slug: microsoft-azure-synapse-analytics
tags:
- Analytics
- Apache Spark
- Big Data
- Data Integration
- Data Warehouse
- ETL
- SQL
website: https://azure.microsoft.com/en-us/products/synapse-analytics
---
