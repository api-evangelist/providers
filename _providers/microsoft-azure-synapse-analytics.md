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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-11-28'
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
  slug: microsoft-azure-synapse-analytics-bigdatapools-api
- baseURL: https://{workspaceName}.dev.azuresynapse.net
  baseurl_source: declared
  description: The IntegrationRuntimes API from Azure Synapse Analytics — 2 operation(s) for integrationruntimes.
  name: Azure Synapse Analytics IntegrationRuntimes API
  slug: microsoft-azure-synapse-analytics-integrationruntimes-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IpFirewallRules API from Azure Synapse Analytics — 3 operation(s) for ipfirewallrules.
  name: Azure Synapse Analytics IpFirewallRules API
  slug: microsoft-azure-synapse-analytics-ipfirewallrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Keys API from Azure Synapse Analytics — 2 operation(s) for keys.
  name: Azure Synapse Analytics Keys API
  slug: microsoft-azure-synapse-analytics-keys-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkHubs API from Azure Synapse Analytics — 3 operation(s) for privatelinkhubs.
  name: Azure Synapse Analytics PrivateLinkHubs API
  slug: microsoft-azure-synapse-analytics-privatelinkhubs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Workspaces API from Azure Synapse Analytics — 3 operation(s) for workspaces.
  name: Azure Synapse Analytics Workspaces API
  slug: microsoft-azure-synapse-analytics-workspaces-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Databases API from Azure Synapse Analytics — 13 operation(s) for databases.
  name: Azure Synapse Analytics Databases API
  slug: microsoft-azure-synapse-analytics-databases-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseVulnerabilityAssesmentRuleBaselines API from Azure Synapse Analytics — 1 operation(s) for databasevulnerabilityassesmentrulebaselines.
  name: Azure Synapse Analytics Database Vulnerability Assesment Rule Baselines API
  slug: microsoft-azure-synapse-analytics-databasevulnerabilityassesmentrulebaselines-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IntegrationRuntime API from Azure Synapse Analytics — 17 operation(s) for integrationruntime.
  name: Azure Synapse Analytics Integration Runtime API
  slug: microsoft-azure-synapse-analytics-integrationruntime-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Libraries API from Azure Synapse Analytics — 2 operation(s) for libraries.
  name: Azure Synapse Analytics Libraries API
  slug: microsoft-azure-synapse-analytics-libraries-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Synapse Analytics — 5 operation(s) for operations.
  name: Azure Synapse Analytics Operations API
  slug: microsoft-azure-synapse-analytics-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkHubPrivateLinkResources API from Azure Synapse Analytics — 2 operation(s) for privatelinkhubprivatelinkresources.
  name: Azure Synapse Analytics Private Link Hub Private Link Resources API
  slug: microsoft-azure-synapse-analytics-privatelinkhubprivatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkResources API from Azure Synapse Analytics — 2 operation(s) for privatelinkresources.
  name: Azure Synapse Analytics Private Link Resources API
  slug: microsoft-azure-synapse-analytics-privatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The recoverableSqlPools API from Azure Synapse Analytics — 2 operation(s) for recoverablesqlpools.
  name: Azure Synapse Analytics Recoverable Sql Pools API
  slug: microsoft-azure-synapse-analytics-recoverablesqlpools-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The RestorableDroppedSqlPools API from Azure Synapse Analytics — 2 operation(s) for restorabledroppedsqlpools.
  name: Azure Synapse Analytics Restorable Dropped Sql Pools API
  slug: microsoft-azure-synapse-analytics-restorabledroppedsqlpools-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SensitivityLabels API from Azure Synapse Analytics — 2 operation(s) for sensitivitylabels.
  name: Azure Synapse Analytics Sensitivity Labels API
  slug: microsoft-azure-synapse-analytics-sensitivitylabels-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, Backup API from Azure Synapse Analytics — 1 operation(s) for sqlpools, backup.
  name: Azure Synapse Analytics SqlPools, Backup API
  slug: microsoft-azure-synapse-analytics-sqlpools-backup-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, BlobAuditing API from Azure Synapse Analytics — 4 operation(s) for sqlpools, blobauditing.
  name: Azure Synapse Analytics SqlPools, BlobAuditing API
  slug: microsoft-azure-synapse-analytics-sqlpools-blobauditing-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, ConnectionPolicies API from Azure Synapse Analytics — 1 operation(s) for sqlpools, connectionpolicies.
  name: Azure Synapse Analytics SqlPools, ConnectionPolicies API
  slug: microsoft-azure-synapse-analytics-sqlpools-connectionpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, DatabaseVulnerabilityAssesmentRuleBaselines API from Azure Synapse Analytics — 1 operation(s) for sqlpools, databasevulnerabilityassesmentrulebaselines.
  name: Azure Synapse Analytics SqlPools, DatabaseVulnerabilityAssesmentRuleBaselines API
  slug: microsoft-azure-synapse-analytics-sqlpools-databasevulnerabilityassesmentrulebaselines-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, DataMaskingPolicies API from Azure Synapse Analytics — 1 operation(s) for sqlpools, datamaskingpolicies.
  name: Azure Synapse Analytics SqlPools, DataMaskingPolicies API
  slug: microsoft-azure-synapse-analytics-sqlpools-datamaskingpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, DataMaskingRules API from Azure Synapse Analytics — 2 operation(s) for sqlpools, datamaskingrules.
  name: Azure Synapse Analytics SqlPools, DataMaskingRules API
  slug: microsoft-azure-synapse-analytics-sqlpools-datamaskingrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, GeoBackupPolicies API from Azure Synapse Analytics — 2 operation(s) for sqlpools, geobackuppolicies.
  name: Azure Synapse Analytics SqlPools, GeoBackupPolicies API
  slug: microsoft-azure-synapse-analytics-sqlpools-geobackuppolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, MaintenanceWindowOptions API from Azure Synapse Analytics — 1 operation(s) for sqlpools, maintenancewindowoptions.
  name: Azure Synapse Analytics SqlPools, MaintenanceWindowOptions API
  slug: microsoft-azure-synapse-analytics-sqlpools-maintenancewindowoptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, MaintenanceWindows API from Azure Synapse Analytics — 1 operation(s) for sqlpools, maintenancewindows.
  name: Azure Synapse Analytics SqlPools, MaintenanceWindows API
  slug: microsoft-azure-synapse-analytics-sqlpools-maintenancewindows-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, Operations API from Azure Synapse Analytics — 1 operation(s) for sqlpools, operations.
  name: Azure Synapse Analytics SqlPools, Operations API
  slug: microsoft-azure-synapse-analytics-sqlpools-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, ReplicationLinks API from Azure Synapse Analytics — 2 operation(s) for sqlpools, replicationlinks.
  name: Azure Synapse Analytics SqlPools, ReplicationLinks API
  slug: microsoft-azure-synapse-analytics-sqlpools-replicationlinks-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, RestorePoints API from Azure Synapse Analytics — 2 operation(s) for sqlpools, restorepoints.
  name: Azure Synapse Analytics SqlPools, RestorePoints API
  slug: microsoft-azure-synapse-analytics-sqlpools-restorepoints-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, Schemas API from Azure Synapse Analytics — 3 operation(s) for sqlpools, schemas.
  name: Azure Synapse Analytics SqlPools, Schemas API
  slug: microsoft-azure-synapse-analytics-sqlpools-schemas-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, SecurityAlertPolicies API from Azure Synapse Analytics — 2 operation(s) for sqlpools, securityalertpolicies.
  name: Azure Synapse Analytics SqlPools, SecurityAlertPolicies API
  slug: microsoft-azure-synapse-analytics-sqlpools-securityalertpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, SensitivityLabels API from Azure Synapse Analytics — 3 operation(s) for sqlpools, sensitivitylabels.
  name: Azure Synapse Analytics SqlPools, SensitivityLabels API
  slug: microsoft-azure-synapse-analytics-sqlpools-sensitivitylabels-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, SqlPoolColumns API from Azure Synapse Analytics — 1 operation(s) for sqlpools, sqlpoolcolumns.
  name: Azure Synapse Analytics SqlPools, SqlPoolColumns API
  slug: microsoft-azure-synapse-analytics-sqlpools-sqlpoolcolumns-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, SqlPoolSchemas API from Azure Synapse Analytics — 1 operation(s) for sqlpools, sqlpoolschemas.
  name: Azure Synapse Analytics SqlPools, SqlPoolSchemas API
  slug: microsoft-azure-synapse-analytics-sqlpools-sqlpoolschemas-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, SqlPoolTables API from Azure Synapse Analytics — 1 operation(s) for sqlpools, sqlpooltables.
  name: Azure Synapse Analytics SqlPools, SqlPoolTables API
  slug: microsoft-azure-synapse-analytics-sqlpools-sqlpooltables-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, SqlPoolUserActivities API from Azure Synapse Analytics — 1 operation(s) for sqlpools, sqlpooluseractivities.
  name: Azure Synapse Analytics SqlPools, SqlPoolUserActivities API
  slug: microsoft-azure-synapse-analytics-sqlpools-sqlpooluseractivities-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, SqlPoolVulnerabilityAssesmentRuleBaselines API from Azure Synapse Analytics — 1 operation(s) for sqlpools, sqlpoolvulnerabilityassesmentrulebaselines.
  name: Azure Synapse Analytics SqlPools, SqlPoolVulnerabilityAssesmentRuleBaselines API
  slug: microsoft-azure-synapse-analytics-sqlpools-sqlpoolvulnerabilityassesmentrulebaselines-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools,SqlPoolVulnerabilityAssessmentScans API from Azure Synapse Analytics — 1 operation(s) for sqlpools,sqlpoolvulnerabilityassessmentscans.
  name: Azure Synapse Analytics Sql Pools,Sql Pool Vulnerability Assessment Scans API
  slug: microsoft-azure-synapse-analytics-sqlpools-sqlpoolvulnerabilityassessmentscans-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, Tables API from Azure Synapse Analytics — 2 operation(s) for sqlpools, tables.
  name: Azure Synapse Analytics SqlPools, Tables API
  slug: microsoft-azure-synapse-analytics-sqlpools-tables-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, TransparentDataEncryption API from Azure Synapse Analytics — 2 operation(s) for sqlpools, transparentdataencryption.
  name: Azure Synapse Analytics SqlPools, TransparentDataEncryption API
  slug: microsoft-azure-synapse-analytics-sqlpools-transparentdataencryption-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, Usages API from Azure Synapse Analytics — 1 operation(s) for sqlpools, usages.
  name: Azure Synapse Analytics SqlPools, Usages API
  slug: microsoft-azure-synapse-analytics-sqlpools-usages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, VulnerabilityAssessments API from Azure Synapse Analytics — 1 operation(s) for sqlpools, vulnerabilityassessments.
  name: Azure Synapse Analytics SqlPools, VulnerabilityAssessments API
  slug: microsoft-azure-synapse-analytics-sqlpools-vulnerabilityassessments-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, VulnerabilityAssessmentScansExecute API from Azure Synapse Analytics — 1 operation(s) for sqlpools, vulnerabilityassessmentscansexecute.
  name: Azure Synapse Analytics SqlPools, VulnerabilityAssessmentScansExecute API
  slug: microsoft-azure-synapse-analytics-sqlpools-vulnerabilityassessmentscansexecute-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, VulnerabilityAssessmentScansExport API from Azure Synapse Analytics — 1 operation(s) for sqlpools, vulnerabilityassessmentscansexport.
  name: Azure Synapse Analytics SqlPools, VulnerabilityAssessmentScansExport API
  slug: microsoft-azure-synapse-analytics-sqlpools-vulnerabilityassessmentscansexport-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, WorkloadClassifiers API from Azure Synapse Analytics — 2 operation(s) for sqlpools, workloadclassifiers.
  name: Azure Synapse Analytics SqlPools, WorkloadClassifiers API
  slug: microsoft-azure-synapse-analytics-sqlpools-workloadclassifiers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlPools, WorkloadGroups API from Azure Synapse Analytics — 2 operation(s) for sqlpools, workloadgroups.
  name: Azure Synapse Analytics SqlPools, WorkloadGroups API
  slug: microsoft-azure-synapse-analytics-sqlpools-workloadgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Synapse Analytics — 1 operation(s) for subscriptions.
  name: Azure Synapse Analytics Subscriptions API
  slug: microsoft-azure-synapse-analytics-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WorkspaceAzureADOnlyAuthentications API from Azure Synapse Analytics — 2 operation(s) for workspaceazureadonlyauthentications.
  name: Azure Synapse Analytics Workspace Azure AD Only Authentications API
  slug: microsoft-azure-synapse-analytics-workspaceazureadonlyauthentications-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WorkspaceManagedSqlServer API from Azure Synapse Analytics — 2 operation(s) for workspacemanagedsqlserver.
  name: Azure Synapse Analytics Workspace Managed Sql Server API
  slug: microsoft-azure-synapse-analytics-workspacemanagedsqlserver-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WorkspaceManagedSqlServer, BlobAuditing API from Azure Synapse Analytics — 4 operation(s) for workspacemanagedsqlserver, blobauditing.
  name: Azure Synapse Analytics WorkspaceManagedSqlServer, BlobAuditing API
  slug: microsoft-azure-synapse-analytics-workspacemanagedsqlserver-blobauditing-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WorkspaceManagedSqlServer, DedicatedSQLminimalTlsSettings API from Azure Synapse Analytics — 2 operation(s) for workspacemanagedsqlserver, dedicatedsqlminimaltlssettings.
  name: Azure Synapse Analytics WorkspaceManagedSqlServer, DedicatedSQLminimalTlsSettings API
  slug: microsoft-azure-synapse-analytics-workspacemanagedsqlserver-dedicatedsqlminimaltlssettings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WorkspaceManagedSqlServer, SecurityAlertPolicies API from Azure Synapse Analytics — 2 operation(s) for workspacemanagedsqlserver, securityalertpolicies.
  name: Azure Synapse Analytics WorkspaceManagedSqlServer, SecurityAlertPolicies API
  slug: microsoft-azure-synapse-analytics-workspacemanagedsqlserver-securityalertpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WorkspaceManagedSqlServer, ServerEncryptionProtector API from Azure Synapse Analytics — 3 operation(s) for workspacemanagedsqlserver, serverencryptionprotector.
  name: Azure Synapse Analytics WorkspaceManagedSqlServer, ServerEncryptionProtector API
  slug: microsoft-azure-synapse-analytics-workspacemanagedsqlserver-serverencryptionprotector-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WorkspaceManagedSqlServer, ServerVulnerabilityAssessments API from Azure Synapse Analytics — 2 operation(s) for workspacemanagedsqlserver, servervulnerabilityassessments.
  name: Azure Synapse Analytics WorkspaceManagedSqlServer, ServerVulnerabilityAssessments API
  slug: microsoft-azure-synapse-analytics-workspacemanagedsqlserver-servervulnerabilityassessments-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WorkspaceManagedSqlServer, sqlUsages API from Azure Synapse Analytics — 1 operation(s) for workspacemanagedsqlserver, sqlusages.
  name: Azure Synapse Analytics WorkspaceManagedSqlServer, sqlUsages API
  slug: microsoft-azure-synapse-analytics-workspacemanagedsqlserver-sqlusages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoint Connections API from Azure Synapse Analytics — 4 operation(s) for private endpoint connections.
  name: Azure Synapse Analytics Private Endpoint Connections API
  slug: microsoft-azure-synapse-analytics-private-endpoint-connections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SQL Pools API from Azure Synapse Analytics — 4 operation(s) for sql pools.
  name: Azure Synapse Analytics SQL Pools API
  slug: microsoft-azure-synapse-analytics-sql-pools-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AzureADOnlyAuthentications API from Azure Synapse Analytics, for azureadonlyauthentications.
  name: Azure Synapse Analytics Azure AD Only Authentications API
  slug: microsoft-azure-synapse-analytics-azureadonlyauthentications-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Credential API from Azure Synapse Analytics, for credential.
  name: Azure Synapse Analytics Credential API
  slug: microsoft-azure-synapse-analytics-credential-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DataFlow API from Azure Synapse Analytics, for dataflow.
  name: Azure Synapse Analytics Data Flow API
  slug: microsoft-azure-synapse-analytics-dataflow-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DataFlowDebugSession API from Azure Synapse Analytics, for dataflowdebugsession.
  name: Azure Synapse Analytics Data Flow Debug Session API
  slug: microsoft-azure-synapse-analytics-dataflowdebugsession-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Dataset API from Azure Synapse Analytics, for dataset.
  name: Azure Synapse Analytics Dataset API
  slug: microsoft-azure-synapse-analytics-dataset-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Git Integration API from Azure Synapse Analytics, for git integration.
  name: Azure Synapse Analytics Git Integration API
  slug: microsoft-azure-synapse-analytics-git-integration-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The KqlScripts API from Azure Synapse Analytics, for kqlscripts.
  name: Azure Synapse Analytics Kql Scripts API
  slug: microsoft-azure-synapse-analytics-kqlscripts-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The KustoPools API from Azure Synapse Analytics, for kustopools.
  name: Azure Synapse Analytics Kusto Pools API
  slug: microsoft-azure-synapse-analytics-kustopools-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Library API from Azure Synapse Analytics, for library.
  name: Azure Synapse Analytics Library API
  slug: microsoft-azure-synapse-analytics-library-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LinkConnection API from Azure Synapse Analytics, for linkconnection.
  name: Azure Synapse Analytics Link Connection API
  slug: microsoft-azure-synapse-analytics-linkconnection-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LinkedService API from Azure Synapse Analytics, for linkedservice.
  name: Azure Synapse Analytics Linked Service API
  slug: microsoft-azure-synapse-analytics-linkedservice-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedPrivateEndpoints API from Azure Synapse Analytics, for managedprivateendpoints.
  name: Azure Synapse Analytics Managed Private Endpoints API
  slug: microsoft-azure-synapse-analytics-managedprivateendpoints-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Monitoring API from Azure Synapse Analytics, for monitoring.
  name: Azure Synapse Analytics Monitoring API
  slug: microsoft-azure-synapse-analytics-monitoring-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Notebook API from Azure Synapse Analytics, for notebook.
  name: Azure Synapse Analytics Notebook API
  slug: microsoft-azure-synapse-analytics-notebook-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Pipeline API from Azure Synapse Analytics, for pipeline.
  name: Azure Synapse Analytics Pipeline API
  slug: microsoft-azure-synapse-analytics-pipeline-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Role Assignments API from Azure Synapse Analytics, for role assignments.
  name: Azure Synapse Analytics Role Assignments API
  slug: microsoft-azure-synapse-analytics-role-assignments-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SparkBatch API from Azure Synapse Analytics, for sparkbatch.
  name: Azure Synapse Analytics Spark Batch API
  slug: microsoft-azure-synapse-analytics-sparkbatch-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SparkConfiguration API from Azure Synapse Analytics, for sparkconfiguration.
  name: Azure Synapse Analytics Spark Configuration API
  slug: microsoft-azure-synapse-analytics-sparkconfiguration-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SparkJobDefinition API from Azure Synapse Analytics, for sparkjobdefinition.
  name: Azure Synapse Analytics Spark Job Definition API
  slug: microsoft-azure-synapse-analytics-sparkjobdefinition-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SparkSession API from Azure Synapse Analytics, for sparksession.
  name: Azure Synapse Analytics Spark Session API
  slug: microsoft-azure-synapse-analytics-sparksession-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlScript API from Azure Synapse Analytics, for sqlscript.
  name: Azure Synapse Analytics Sql Script API
  slug: microsoft-azure-synapse-analytics-sqlscript-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SynapseLink API from Azure Synapse Analytics, for synapselink.
  name: Azure Synapse Analytics Synapse Link API
  slug: microsoft-azure-synapse-analytics-synapselink-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Trigger API from Azure Synapse Analytics, for trigger.
  name: Azure Synapse Analytics Trigger API
  slug: microsoft-azure-synapse-analytics-trigger-api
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
artifact_total: 424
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
  type: Hosts
  url: hosts/microsoft-azure-synapse-analytics-hosts.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/integrations/microsoft-azure-synapse-analytics-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/microsoft-azure-synapse-analytics-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/vendors/microsoft-azure-synapse-analytics-vendors.yml
  title: ''
  type: Vendors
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
  title: ''
  type: CapabilityMap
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
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-build-data-integration-pipeline-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-deploy-and-run-pipeline-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-deploy-and-run-pipeline-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-deploy-and-start-trigger-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-deploy-and-start-trigger-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-deploy-execute-spark-job-definition-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-deploy-execute-spark-job-definition-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-open-spark-session-and-run-statement-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-open-spark-session-and-run-statement-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-provision-and-resume-sql-pool-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-provision-and-resume-sql-pool-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-provision-linked-service-and-dataset-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-provision-linked-service-and-dataset-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-provision-spark-pool-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-provision-spark-pool-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-publish-and-verify-notebook-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-publish-and-verify-notebook-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-publish-and-verify-sql-script-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-publish-and-verify-sql-script-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-submit-and-poll-spark-batch-job-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-synapse-analytics-submit-and-poll-spark-batch-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-synapse-analytics/arazzo/microsoft-azure-synapse-analytics-subscribe-trigger-to-events-workflow.yml
  title: ''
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
created: '2024-01-01'
description: Azure Synapse Analytics is an enterprise analytics service that accelerates time to insight across data warehouses and big data systems. It brings together the best of SQL technologies used in enterprise data warehousing, Spark technologies for big data, and Pipelines for data integration and ETL/ELT.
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
- name: Credential
  property_count: 4
  slug: microsoft-azure-synapse-analytics-credential
- name: CredentialListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-credentiallistresponse
- name: CredentialResource
  property_count: 5
  slug: microsoft-azure-synapse-analytics-credentialresource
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
- name: KqlScript
  property_count: 3
  slug: microsoft-azure-synapse-analytics-kqlscript
- name: KqlScriptResource
  property_count: 4
  slug: microsoft-azure-synapse-analytics-kqlscriptresource
- name: KqlScriptsResourceCollectionResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-kqlscriptsresourcecollectionresponse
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
  slug: microsoft-azure-synapse-analytics-linkconnectiondetailedstatus
- name: LinkConnectionListResponse
  property_count: 2
  slug: microsoft-azure-synapse-analytics-linkconnectionlistresponse
- name: LinkConnectionResource
  property_count: 4
  slug: microsoft-azure-synapse-analytics-linkconnectionresource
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
- name: Trigger
  property_count: 5
  slug: microsoft-azure-synapse-analytics-trigger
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
overview: 'Azure Synapse Analytics publishes 45 API contracts, indexed on the [APIs.io](https://apis.io/) network as 79 APIs, including BigDataPools API, IntegrationRuntimes API, IpFirewallRules API, and 76 more. Tagged areas include Analytics, Apache Spark, Big Data, Data Integration, and Data Warehouse.


  The Azure Synapse Analytics catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Azure Synapse Analytics'' developer surface includes CLI, authentication, developer portal, documentation, getting-started guide, changelog, engineering blog, and 55 more developer resources.'
plans:
- name: Azure Synapse Analytics Plans Pricing
  plan_count: 6
  slug: microsoft-azure-synapse-analytics-plans-pricing
random_paper: 1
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
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Azure Synapse Analytics API Rules
  rule_count: 54
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 17
  slug: microsoft-azure-synapse-analytics-rules
scopes:
- name: Azure Synapse Analytics Scopes
  scope_count: 1
  slug: microsoft-azure-synapse-analytics-scopes
  summary_line: 1 scope · implicit
score:
  band: strong
  composite: 64.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 60.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.63
  coverage:
    artifact_dirs: 39
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 65.1
    developer_ergonomics: 53.6
    discoverability: 89.3
    operational_transparency: 61.9
  previous_composite: 64.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 99.0
      derived: 0
      marker_coverage: 0.0
      total: 192
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
