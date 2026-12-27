---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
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
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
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
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 249
  human_in_the_loop: 7
  name: Azure SQL Database Agentic Access
  operation_count: 545
  slug: microsoft-azure-sql-database-agentic-access
  summary_line: 545 operations · 249 acting · 7 human-in-the-loop
api_count: 148
apis:
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Databases API from Azure SQL Database — 14 operation(s) from the Microsoft.Sql 2025-01-01 Azure Resource Manager contract (databases.json).
  name: Azure SQL Database Databases API
  slug: microsoft-azure-sql-database-databases-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ElasticPools API from Azure SQL Database — 6 operation(s) from the Microsoft.Sql 2025-01-01 Azure Resource Manager contract (elasticPools.json).
  name: Azure SQL Database ElasticPools API
  slug: microsoft-azure-sql-database-elasticpools-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FailoverGroups API from Azure SQL Database — 8 operation(s) from the Microsoft.Sql 2025-01-01 Azure Resource Manager contract (failoverGroups.json).
  name: Azure SQL Database FailoverGroups API
  slug: microsoft-azure-sql-database-failovergroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Servers API from Azure SQL Database — 9 operation(s) from the Microsoft.Sql 2025-01-01 Azure Resource Manager contract (servers.json).
  name: Azure SQL Database Servers API
  slug: microsoft-azure-sql-database-servers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupShortTermRetentionPolicies API from Azure SQL Database — 2 operation(s) for backupshorttermretentionpolicies.
  name: Azure SQL Database Backup Short Term Retention Policies API
  slug: microsoft-azure-sql-database-backupshorttermretentionpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BlobAuditing API from Azure SQL Database — 8 operation(s) for blobauditing.
  name: Azure SQL Database Blob Auditing API
  slug: microsoft-azure-sql-database-blobauditing-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseAdvancedThreatProtectionSettings API from Azure SQL Database — 2 operation(s) for databaseadvancedthreatprotectionsettings.
  name: Azure SQL Database Database Advanced Threat Protection Settings API
  slug: microsoft-azure-sql-database-databaseadvancedthreatprotectionsettings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseAdvisors API from Azure SQL Database — 2 operation(s) for databaseadvisors.
  name: Azure SQL Database Database Advisors API
  slug: microsoft-azure-sql-database-databaseadvisors-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseAutomaticTuning API from Azure SQL Database — 1 operation(s) for databaseautomatictuning.
  name: Azure SQL Database Database Automatic Tuning API
  slug: microsoft-azure-sql-database-databaseautomatictuning-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseColumns API from Azure SQL Database — 3 operation(s) for databasecolumns.
  name: Azure SQL Database Database Columns API
  slug: microsoft-azure-sql-database-databasecolumns-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseEncryptionProtectorRevalidate API from Azure SQL Database — 1 operation(s) for databaseencryptionprotectorrevalidate.
  name: Azure SQL Database Database Encryption Protector Revalidate API
  slug: microsoft-azure-sql-database-databaseencryptionprotectorrevalidate-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseEncryptionProtectorRevert API from Azure SQL Database — 1 operation(s) for databaseencryptionprotectorrevert.
  name: Azure SQL Database Database Encryption Protector Revert API
  slug: microsoft-azure-sql-database-databaseencryptionprotectorrevert-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseExtensions API from Azure SQL Database — 2 operation(s) for databaseextensions.
  name: Azure SQL Database Database Extensions API
  slug: microsoft-azure-sql-database-databaseextensions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseOperations API from Azure SQL Database — 2 operation(s) for databaseoperations.
  name: Azure SQL Database Database Operations API
  slug: microsoft-azure-sql-database-databaseoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseRecommendedActions API from Azure SQL Database — 2 operation(s) for databaserecommendedactions.
  name: Azure SQL Database Database Recommended Actions API
  slug: microsoft-azure-sql-database-databaserecommendedactions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseSchemas API from Azure SQL Database — 2 operation(s) for databaseschemas.
  name: Azure SQL Database Database Schemas API
  slug: microsoft-azure-sql-database-databaseschemas-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseSecurityAlertPolicies API from Azure SQL Database — 2 operation(s) for databasesecurityalertpolicies.
  name: Azure SQL Database Database Security Alert Policies API
  slug: microsoft-azure-sql-database-databasesecurityalertpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseSqlVulnerabilityAssessmentBaselines API from Azure SQL Database — 2 operation(s) for databasesqlvulnerabilityassessmentbaselines.
  name: Azure SQL Database Database Sql Vulnerability Assessment Baselines API
  slug: microsoft-azure-sql-database-databasesqlvulnerabilityassessmentbaselines-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseSqlVulnerabilityAssessmentExecuteScan API from Azure SQL Database — 1 operation(s) for databasesqlvulnerabilityassessmentexecutescan.
  name: Azure SQL Database Database Sql Vulnerability Assessment Execute Scan API
  slug: microsoft-azure-sql-database-databasesqlvulnerabilityassessmentexecutescan-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseSqlVulnerabilityAssessmentRuleBaselines API from Azure SQL Database — 2 operation(s) for databasesqlvulnerabilityassessmentrulebaselines.
  name: Azure SQL Database Database Sql Vulnerability Assessment Rule Baselines API
  slug: microsoft-azure-sql-database-databasesqlvulnerabilityassessmentrulebaselines-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseSqlVulnerabilityAssessmentScanResult API from Azure SQL Database — 2 operation(s) for databasesqlvulnerabilityassessmentscanresult.
  name: Azure SQL Database Database Sql Vulnerability Assessment Scan Result API
  slug: microsoft-azure-sql-database-databasesqlvulnerabilityassessmentscanresult-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseSqlVulnerabilityAssessmentScans API from Azure SQL Database — 2 operation(s) for databasesqlvulnerabilityassessmentscans.
  name: Azure SQL Database Database Sql Vulnerability Assessment Scans API
  slug: microsoft-azure-sql-database-databasesqlvulnerabilityassessmentscans-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseSqlVulnerabilityAssessmentsSettings API from Azure SQL Database — 2 operation(s) for databasesqlvulnerabilityassessmentssettings.
  name: Azure SQL Database Database Sql Vulnerability Assessments Settings API
  slug: microsoft-azure-sql-database-databasesqlvulnerabilityassessmentssettings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseTables API from Azure SQL Database — 2 operation(s) for databasetables.
  name: Azure SQL Database Database Tables API
  slug: microsoft-azure-sql-database-databasetables-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseUsages API from Azure SQL Database — 1 operation(s) for databaseusages.
  name: Azure SQL Database Database Usages API
  slug: microsoft-azure-sql-database-databaseusages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseVulnerabilityAssessmentRuleBaselines API from Azure SQL Database — 1 operation(s) for databasevulnerabilityassessmentrulebaselines.
  name: Azure SQL Database Database Vulnerability Assessment Rule Baselines API
  slug: microsoft-azure-sql-database-databasevulnerabilityassessmentrulebaselines-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseVulnerabilityAssessments API from Azure SQL Database — 2 operation(s) for databasevulnerabilityassessments.
  name: Azure SQL Database Database Vulnerability Assessments API
  slug: microsoft-azure-sql-database-databasevulnerabilityassessments-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseVulnerabilityAssessmentScans API from Azure SQL Database — 4 operation(s) for databasevulnerabilityassessmentscans.
  name: Azure SQL Database Database Vulnerability Assessment Scans API
  slug: microsoft-azure-sql-database-databasevulnerabilityassessmentscans-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DataMaskingPolicies API from Azure SQL Database — 1 operation(s) for datamaskingpolicies.
  name: Azure SQL Database Data Masking Policies API
  slug: microsoft-azure-sql-database-datamaskingpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DataMaskingRules API from Azure SQL Database — 2 operation(s) for datamaskingrules.
  name: Azure SQL Database Data Masking Rules API
  slug: microsoft-azure-sql-database-datamaskingrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DataWarehouseUserActivities API from Azure SQL Database — 2 operation(s) for datawarehouseuseractivities.
  name: Azure SQL Database Data Warehouse User Activities API
  slug: microsoft-azure-sql-database-datawarehouseuseractivities-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DeletedServers API from Azure SQL Database — 4 operation(s) for deletedservers.
  name: Azure SQL Database Deleted Servers API
  slug: microsoft-azure-sql-database-deletedservers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DistributedAvailabilityGroups API from Azure SQL Database — 4 operation(s) for distributedavailabilitygroups.
  name: Azure SQL Database Distributed Availability Groups API
  slug: microsoft-azure-sql-database-distributedavailabilitygroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ElasticPoolOperations API from Azure SQL Database — 2 operation(s) for elasticpooloperations.
  name: Azure SQL Database Elastic Pool Operations API
  slug: microsoft-azure-sql-database-elasticpooloperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The EncryptionProtectors API from Azure SQL Database — 3 operation(s) for encryptionprotectors.
  name: Azure SQL Database Encryption Protectors API
  slug: microsoft-azure-sql-database-encryptionprotectors-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The EndpointCertificates API from Azure SQL Database — 2 operation(s) for endpointcertificates.
  name: Azure SQL Database Endpoint Certificates API
  slug: microsoft-azure-sql-database-endpointcertificates-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The GeoBackupPolicies API from Azure SQL Database — 2 operation(s) for geobackuppolicies.
  name: Azure SQL Database Geo Backup Policies API
  slug: microsoft-azure-sql-database-geobackuppolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The InstanceFailoverGroups API from Azure SQL Database — 4 operation(s) for instancefailovergroups.
  name: Azure SQL Database Instance Failover Groups API
  slug: microsoft-azure-sql-database-instancefailovergroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The InstancePoolOperations API from Azure SQL Database — 2 operation(s) for instancepooloperations.
  name: Azure SQL Database Instance Pool Operations API
  slug: microsoft-azure-sql-database-instancepooloperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The InstancePools API from Azure SQL Database — 3 operation(s) for instancepools.
  name: Azure SQL Database Instance Pools API
  slug: microsoft-azure-sql-database-instancepools-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IPv6FirewallRules API from Azure SQL Database — 2 operation(s) for ipv6firewallrules.
  name: Azure SQL Database I Pv6 Firewall Rules API
  slug: microsoft-azure-sql-database-ipv6firewallrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The JobAgents API from Azure SQL Database — 2 operation(s) for jobagents.
  name: Azure SQL Database Job Agents API
  slug: microsoft-azure-sql-database-jobagents-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The JobCredentials API from Azure SQL Database — 2 operation(s) for jobcredentials.
  name: Azure SQL Database Job Credentials API
  slug: microsoft-azure-sql-database-jobcredentials-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The JobExecutions API from Azure SQL Database — 5 operation(s) for jobexecutions.
  name: Azure SQL Database Job Executions API
  slug: microsoft-azure-sql-database-jobexecutions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The JobPrivateEndpoints API from Azure SQL Database — 2 operation(s) for jobprivateendpoints.
  name: Azure SQL Database Job Private Endpoints API
  slug: microsoft-azure-sql-database-jobprivateendpoints-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Jobs API from Azure SQL Database — 2 operation(s) for jobs.
  name: Azure SQL Database Jobs API
  slug: microsoft-azure-sql-database-jobs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The JobStepExecutions API from Azure SQL Database — 2 operation(s) for jobstepexecutions.
  name: Azure SQL Database Job Step Executions API
  slug: microsoft-azure-sql-database-jobstepexecutions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The JobSteps API from Azure SQL Database — 4 operation(s) for jobsteps.
  name: Azure SQL Database Job Steps API
  slug: microsoft-azure-sql-database-jobsteps-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The JobTargetExecutions API from Azure SQL Database — 3 operation(s) for jobtargetexecutions.
  name: Azure SQL Database Job Target Executions API
  slug: microsoft-azure-sql-database-jobtargetexecutions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The JobTargetGroups API from Azure SQL Database — 2 operation(s) for jobtargetgroups.
  name: Azure SQL Database Job Target Groups API
  slug: microsoft-azure-sql-database-jobtargetgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The JobVersions API from Azure SQL Database — 2 operation(s) for jobversions.
  name: Azure SQL Database Job Versions API
  slug: microsoft-azure-sql-database-jobversions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LedgerDigestUploads API from Azure SQL Database — 3 operation(s) for ledgerdigestuploads.
  name: Azure SQL Database Ledger Digest Uploads API
  slug: microsoft-azure-sql-database-ledgerdigestuploads-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LocationCapabilities API from Azure SQL Database — 1 operation(s) for locationcapabilities.
  name: Azure SQL Database Location Capabilities API
  slug: microsoft-azure-sql-database-locationcapabilities-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LongTermRetentionBackups API from Azure SQL Database — 22 operation(s) for longtermretentionbackups.
  name: Azure SQL Database Long Term Retention Backups API
  slug: microsoft-azure-sql-database-longtermretentionbackups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LongTermRetentionManagedInstanceBackups API from Azure SQL Database — 8 operation(s) for longtermretentionmanagedinstancebackups.
  name: Azure SQL Database Long Term Retention Managed Instance Backups API
  slug: microsoft-azure-sql-database-longtermretentionmanagedinstancebackups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LongTermRetentionPolicies API from Azure SQL Database — 2 operation(s) for longtermretentionpolicies.
  name: Azure SQL Database Long Term Retention Policies API
  slug: microsoft-azure-sql-database-longtermretentionpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MaintenanceWindowOptions API from Azure SQL Database — 1 operation(s) for maintenancewindowoptions.
  name: Azure SQL Database Maintenance Window Options API
  slug: microsoft-azure-sql-database-maintenancewindowoptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedBackupShortTermRetentionPolicies API from Azure SQL Database — 2 operation(s) for managedbackupshorttermretentionpolicies.
  name: Azure SQL Database Managed Backup Short Term Retention Policies API
  slug: microsoft-azure-sql-database-managedbackupshorttermretentionpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedDatabaseAdvancedThreatProtectionSettings API from Azure SQL Database — 2 operation(s) for manageddatabaseadvancedthreatprotectionsettings.
  name: Azure SQL Database Managed Database Advanced Threat Protection Settings API
  slug: microsoft-azure-sql-database-manageddatabaseadvancedthreatprotectionsettings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedDatabaseColumns API from Azure SQL Database — 3 operation(s) for manageddatabasecolumns.
  name: Azure SQL Database Managed Database Columns API
  slug: microsoft-azure-sql-database-manageddatabasecolumns-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedDatabaseMoveOperations API from Azure SQL Database — 2 operation(s) for manageddatabasemoveoperations.
  name: Azure SQL Database Managed Database Move Operations API
  slug: microsoft-azure-sql-database-manageddatabasemoveoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedDatabaseQueries API from Azure SQL Database — 2 operation(s) for manageddatabasequeries.
  name: Azure SQL Database Managed Database Queries API
  slug: microsoft-azure-sql-database-manageddatabasequeries-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedDatabaseRestoreDetails API from Azure SQL Database — 1 operation(s) for manageddatabaserestoredetails.
  name: Azure SQL Database Managed Database Restore Details API
  slug: microsoft-azure-sql-database-manageddatabaserestoredetails-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedDatabases API from Azure SQL Database — 8 operation(s) for manageddatabases.
  name: Azure SQL Database Managed Databases API
  slug: microsoft-azure-sql-database-manageddatabases-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedDatabaseSchemas API from Azure SQL Database — 2 operation(s) for manageddatabaseschemas.
  name: Azure SQL Database Managed Database Schemas API
  slug: microsoft-azure-sql-database-manageddatabaseschemas-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedDatabaseSecurityAlertPolicies API from Azure SQL Database — 2 operation(s) for manageddatabasesecurityalertpolicies.
  name: Azure SQL Database Managed Database Security Alert Policies API
  slug: microsoft-azure-sql-database-manageddatabasesecurityalertpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedDatabaseSecurityEvents API from Azure SQL Database — 1 operation(s) for manageddatabasesecurityevents.
  name: Azure SQL Database Managed Database Security Events API
  slug: microsoft-azure-sql-database-manageddatabasesecurityevents-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedDatabaseSensitivityLabels API from Azure SQL Database — 6 operation(s) for manageddatabasesensitivitylabels.
  name: Azure SQL Database Managed Database Sensitivity Labels API
  slug: microsoft-azure-sql-database-manageddatabasesensitivitylabels-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedDatabaseTables API from Azure SQL Database — 2 operation(s) for manageddatabasetables.
  name: Azure SQL Database Managed Database Tables API
  slug: microsoft-azure-sql-database-manageddatabasetables-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedDatabaseTransparentDataEncryption API from Azure SQL Database — 2 operation(s) for manageddatabasetransparentdataencryption.
  name: Azure SQL Database Managed Database Transparent Data Encryption API
  slug: microsoft-azure-sql-database-manageddatabasetransparentdataencryption-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedDatabaseVulnerabilityAssessmentRuleBaselines API from Azure SQL Database — 1 operation(s) for manageddatabasevulnerabilityassessmentrulebaselines.
  name: Azure SQL Database Managed Database Vulnerability Assessment Rule Baselines API
  slug: microsoft-azure-sql-database-manageddatabasevulnerabilityassessmentrulebaselines-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedDatabaseVulnerabilityAssessments API from Azure SQL Database — 2 operation(s) for manageddatabasevulnerabilityassessments.
  name: Azure SQL Database Managed Database Vulnerability Assessments API
  slug: microsoft-azure-sql-database-manageddatabasevulnerabilityassessments-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedDatabaseVulnerabilityAssessmentScans API from Azure SQL Database — 4 operation(s) for manageddatabasevulnerabilityassessmentscans.
  name: Azure SQL Database Managed Database Vulnerability Assessment Scans API
  slug: microsoft-azure-sql-database-manageddatabasevulnerabilityassessmentscans-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedInstanceAdministrators API from Azure SQL Database — 2 operation(s) for managedinstanceadministrators.
  name: Azure SQL Database Managed Instance Administrators API
  slug: microsoft-azure-sql-database-managedinstanceadministrators-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedInstanceAdvancedThreatProtectionSettings API from Azure SQL Database — 2 operation(s) for managedinstanceadvancedthreatprotectionsettings.
  name: Azure SQL Database Managed Instance Advanced Threat Protection Settings API
  slug: microsoft-azure-sql-database-managedinstanceadvancedthreatprotectionsettings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedInstanceAzureADOnlyAuthentications API from Azure SQL Database — 2 operation(s) for managedinstanceazureadonlyauthentications.
  name: Azure SQL Database Managed Instance Azure AD Only Authentications API
  slug: microsoft-azure-sql-database-managedinstanceazureadonlyauthentications-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedInstanceDtcs API from Azure SQL Database — 2 operation(s) for managedinstancedtcs.
  name: Azure SQL Database Managed Instance Dtcs API
  slug: microsoft-azure-sql-database-managedinstancedtcs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedInstanceEncryptionProtectors API from Azure SQL Database — 3 operation(s) for managedinstanceencryptionprotectors.
  name: Azure SQL Database Managed Instance Encryption Protectors API
  slug: microsoft-azure-sql-database-managedinstanceencryptionprotectors-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedInstanceKeys API from Azure SQL Database — 2 operation(s) for managedinstancekeys.
  name: Azure SQL Database Managed Instance Keys API
  slug: microsoft-azure-sql-database-managedinstancekeys-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedInstanceLongTermRetentionPolicies API from Azure SQL Database — 2 operation(s) for managedinstancelongtermretentionpolicies.
  name: Azure SQL Database Managed Instance Long Term Retention Policies API
  slug: microsoft-azure-sql-database-managedinstancelongtermretentionpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedInstanceOperations API from Azure SQL Database — 3 operation(s) for managedinstanceoperations.
  name: Azure SQL Database Managed Instance Operations API
  slug: microsoft-azure-sql-database-managedinstanceoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedInstancePrivateEndpointConnections API from Azure SQL Database — 2 operation(s) for managedinstanceprivateendpointconnections.
  name: Azure SQL Database Managed Instance Private Endpoint Connections API
  slug: microsoft-azure-sql-database-managedinstanceprivateendpointconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedInstancePrivateLinkResources API from Azure SQL Database — 2 operation(s) for managedinstanceprivatelinkresources.
  name: Azure SQL Database Managed Instance Private Link Resources API
  slug: microsoft-azure-sql-database-managedinstanceprivatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedInstances API from Azure SQL Database — 12 operation(s) for managedinstances.
  name: Azure SQL Database Managed Instances API
  slug: microsoft-azure-sql-database-managedinstances-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedInstanceTdeCertificates API from Azure SQL Database — 1 operation(s) for managedinstancetdecertificates.
  name: Azure SQL Database Managed Instance Tde Certificates API
  slug: microsoft-azure-sql-database-managedinstancetdecertificates-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedInstanceVulnerabilityAssessments API from Azure SQL Database — 2 operation(s) for managedinstancevulnerabilityassessments.
  name: Azure SQL Database Managed Instance Vulnerability Assessments API
  slug: microsoft-azure-sql-database-managedinstancevulnerabilityassessments-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedLedgerDigestUploads API from Azure SQL Database — 3 operation(s) for managedledgerdigestuploads.
  name: Azure SQL Database Managed Ledger Digest Uploads API
  slug: microsoft-azure-sql-database-managedledgerdigestuploads-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedRestorableDroppedDatabaseBackupShortTermRetentionPolicies API from Azure SQL Database — 2 operation(s) for managedrestorabledroppeddatabasebackupshorttermretentionpolicies.
  name: Azure SQL Database Managed Restorable Dropped Database Backup Short Term Retention Policies API
  slug: microsoft-azure-sql-database-managedrestorabledroppeddatabasebackupshorttermretentionpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedServerDnsAliases API from Azure SQL Database — 3 operation(s) for managedserverdnsaliases.
  name: Azure SQL Database Managed Server Dns Aliases API
  slug: microsoft-azure-sql-database-managedserverdnsaliases-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedServerSecurityAlertPolicies API from Azure SQL Database — 2 operation(s) for managedserversecurityalertpolicies.
  name: Azure SQL Database Managed Server Security Alert Policies API
  slug: microsoft-azure-sql-database-managedserversecurityalertpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterConfigurations API from Azure SQL Database — 3 operation(s) for networksecurityperimeterconfigurations.
  name: Azure SQL Database Network Security Perimeter Configurations API
  slug: microsoft-azure-sql-database-networksecurityperimeterconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure SQL Database — 1 operation(s) for operations.
  name: Azure SQL Database Operations API
  slug: microsoft-azure-sql-database-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The OutboundFirewallRules API from Azure SQL Database — 2 operation(s) for outboundfirewallrules.
  name: Azure SQL Database Outbound Firewall Rules API
  slug: microsoft-azure-sql-database-outboundfirewallrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkResources API from Azure SQL Database — 2 operation(s) for privatelinkresources.
  name: Azure SQL Database Private Link Resources API
  slug: microsoft-azure-sql-database-privatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The RecoverableDatabases API from Azure SQL Database — 2 operation(s) for recoverabledatabases.
  name: Azure SQL Database Recoverable Databases API
  slug: microsoft-azure-sql-database-recoverabledatabases-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The RecoverableManagedDatabases API from Azure SQL Database — 2 operation(s) for recoverablemanageddatabases.
  name: Azure SQL Database Recoverable Managed Databases API
  slug: microsoft-azure-sql-database-recoverablemanageddatabases-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ReplicationLinks API from Azure SQL Database — 5 operation(s) for replicationlinks.
  name: Azure SQL Database Replication Links API
  slug: microsoft-azure-sql-database-replicationlinks-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The RestorableDroppedDatabases API from Azure SQL Database — 2 operation(s) for restorabledroppeddatabases.
  name: Azure SQL Database Restorable Dropped Databases API
  slug: microsoft-azure-sql-database-restorabledroppeddatabases-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The RestorableDroppedManagedDatabases API from Azure SQL Database — 2 operation(s) for restorabledroppedmanageddatabases.
  name: Azure SQL Database Restorable Dropped Managed Databases API
  slug: microsoft-azure-sql-database-restorabledroppedmanageddatabases-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The RestorePoints API from Azure SQL Database — 2 operation(s) for restorepoints.
  name: Azure SQL Database Restore Points API
  slug: microsoft-azure-sql-database-restorepoints-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SensitivityLabels API from Azure SQL Database — 6 operation(s) for sensitivitylabels.
  name: Azure SQL Database Sensitivity Labels API
  slug: microsoft-azure-sql-database-sensitivitylabels-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerAdvancedThreatProtectionSettings API from Azure SQL Database — 2 operation(s) for serveradvancedthreatprotectionsettings.
  name: Azure SQL Database Server Advanced Threat Protection Settings API
  slug: microsoft-azure-sql-database-serveradvancedthreatprotectionsettings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerAdvisors API from Azure SQL Database — 2 operation(s) for serveradvisors.
  name: Azure SQL Database Server Advisors API
  slug: microsoft-azure-sql-database-serveradvisors-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerAutomaticTuning API from Azure SQL Database — 1 operation(s) for serverautomatictuning.
  name: Azure SQL Database Server Automatic Tuning API
  slug: microsoft-azure-sql-database-serverautomatictuning-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerAzureADAdministrators API from Azure SQL Database — 2 operation(s) for serverazureadadministrators.
  name: Azure SQL Database Server Azure AD Administrators API
  slug: microsoft-azure-sql-database-serverazureadadministrators-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerAzureADOnlyAuthentications API from Azure SQL Database — 2 operation(s) for serverazureadonlyauthentications.
  name: Azure SQL Database Server Azure AD Only Authentications API
  slug: microsoft-azure-sql-database-serverazureadonlyauthentications-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerConfigurationOptions API from Azure SQL Database — 2 operation(s) for serverconfigurationoptions.
  name: Azure SQL Database Server Configuration Options API
  slug: microsoft-azure-sql-database-serverconfigurationoptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerConnectionPolicies API from Azure SQL Database — 2 operation(s) for serverconnectionpolicies.
  name: Azure SQL Database Server Connection Policies API
  slug: microsoft-azure-sql-database-serverconnectionpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerDevOpsAudit API from Azure SQL Database — 2 operation(s) for serverdevopsaudit.
  name: Azure SQL Database Server Dev Ops Audit API
  slug: microsoft-azure-sql-database-serverdevopsaudit-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerDnsAliases API from Azure SQL Database — 3 operation(s) for serverdnsaliases.
  name: Azure SQL Database Server Dns Aliases API
  slug: microsoft-azure-sql-database-serverdnsaliases-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerKeys API from Azure SQL Database — 2 operation(s) for serverkeys.
  name: Azure SQL Database Server Keys API
  slug: microsoft-azure-sql-database-serverkeys-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerOperations API from Azure SQL Database — 1 operation(s) for serveroperations.
  name: Azure SQL Database Server Operations API
  slug: microsoft-azure-sql-database-serveroperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerSecurityAlertPolicies API from Azure SQL Database — 2 operation(s) for serversecurityalertpolicies.
  name: Azure SQL Database Server Security Alert Policies API
  slug: microsoft-azure-sql-database-serversecurityalertpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerTrustCertificates API from Azure SQL Database — 2 operation(s) for servertrustcertificates.
  name: Azure SQL Database Server Trust Certificates API
  slug: microsoft-azure-sql-database-servertrustcertificates-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerTrustGroups API from Azure SQL Database — 3 operation(s) for servertrustgroups.
  name: Azure SQL Database Server Trust Groups API
  slug: microsoft-azure-sql-database-servertrustgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerUsages API from Azure SQL Database — 1 operation(s) for serverusages.
  name: Azure SQL Database Server Usages API
  slug: microsoft-azure-sql-database-serverusages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerVulnerabilityAssessments API from Azure SQL Database — 2 operation(s) for servervulnerabilityassessments.
  name: Azure SQL Database Server Vulnerability Assessments API
  slug: microsoft-azure-sql-database-servervulnerabilityassessments-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlAgent API from Azure SQL Database — 1 operation(s) for sqlagent.
  name: Azure SQL Database Sql Agent API
  slug: microsoft-azure-sql-database-sqlagent-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlVulnerabilityAssessmentBaseline API from Azure SQL Database — 2 operation(s) for sqlvulnerabilityassessmentbaseline.
  name: Azure SQL Database Sql Vulnerability Assessment Baseline API
  slug: microsoft-azure-sql-database-sqlvulnerabilityassessmentbaseline-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlVulnerabilityAssessmentExecuteScan API from Azure SQL Database — 1 operation(s) for sqlvulnerabilityassessmentexecutescan.
  name: Azure SQL Database Sql Vulnerability Assessment Execute Scan API
  slug: microsoft-azure-sql-database-sqlvulnerabilityassessmentexecutescan-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlVulnerabilityAssessmentRuleBaseline API from Azure SQL Database — 2 operation(s) for sqlvulnerabilityassessmentrulebaseline.
  name: Azure SQL Database Sql Vulnerability Assessment Rule Baseline API
  slug: microsoft-azure-sql-database-sqlvulnerabilityassessmentrulebaseline-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlVulnerabilityAssessmentScanResult API from Azure SQL Database — 2 operation(s) for sqlvulnerabilityassessmentscanresult.
  name: Azure SQL Database Sql Vulnerability Assessment Scan Result API
  slug: microsoft-azure-sql-database-sqlvulnerabilityassessmentscanresult-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlVulnerabilityAssessmentScans API from Azure SQL Database — 2 operation(s) for sqlvulnerabilityassessmentscans.
  name: Azure SQL Database Sql Vulnerability Assessment Scans API
  slug: microsoft-azure-sql-database-sqlvulnerabilityassessmentscans-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlVulnerabilityAssessmentsSettings API from Azure SQL Database — 2 operation(s) for sqlvulnerabilityassessmentssettings.
  name: Azure SQL Database Sql Vulnerability Assessments Settings API
  slug: microsoft-azure-sql-database-sqlvulnerabilityassessmentssettings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The StartStopManagedInstanceSchedules API from Azure SQL Database — 2 operation(s) for startstopmanagedinstanceschedules.
  name: Azure SQL Database Start Stop Managed Instance Schedules API
  slug: microsoft-azure-sql-database-startstopmanagedinstanceschedules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SubscriptionUsages API from Azure SQL Database — 2 operation(s) for subscriptionusages.
  name: Azure SQL Database Subscription Usages API
  slug: microsoft-azure-sql-database-subscriptionusages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SynapseLinkWorkspaces API from Azure SQL Database — 1 operation(s) for synapselinkworkspaces.
  name: Azure SQL Database Synapse Link Workspaces API
  slug: microsoft-azure-sql-database-synapselinkworkspaces-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SyncAgents API from Azure SQL Database — 4 operation(s) for syncagents.
  name: Azure SQL Database Sync Agents API
  slug: microsoft-azure-sql-database-syncagents-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SyncGroups API from Azure SQL Database — 8 operation(s) for syncgroups.
  name: Azure SQL Database Sync Groups API
  slug: microsoft-azure-sql-database-syncgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SyncMembers API from Azure SQL Database — 4 operation(s) for syncmembers.
  name: Azure SQL Database Sync Members API
  slug: microsoft-azure-sql-database-syncmembers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TdeCertificates API from Azure SQL Database — 1 operation(s) for tdecertificates.
  name: Azure SQL Database Tde Certificates API
  slug: microsoft-azure-sql-database-tdecertificates-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TimeZones API from Azure SQL Database — 2 operation(s) for timezones.
  name: Azure SQL Database Time Zones API
  slug: microsoft-azure-sql-database-timezones-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TransparentDataEncryptions API from Azure SQL Database — 4 operation(s) for transparentdataencryptions.
  name: Azure SQL Database Transparent Data Encryptions API
  slug: microsoft-azure-sql-database-transparentdataencryptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Usages API from Azure SQL Database — 1 operation(s) for usages.
  name: Azure SQL Database Usages API
  slug: microsoft-azure-sql-database-usages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualClusters API from Azure SQL Database — 4 operation(s) for virtualclusters.
  name: Azure SQL Database Virtual Clusters API
  slug: microsoft-azure-sql-database-virtualclusters-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualNetworkRules API from Azure SQL Database — 2 operation(s) for virtualnetworkrules.
  name: Azure SQL Database Virtual Network Rules API
  slug: microsoft-azure-sql-database-virtualnetworkrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WorkloadClassifiers API from Azure SQL Database — 2 operation(s) for workloadclassifiers.
  name: Azure SQL Database Workload Classifiers API
  slug: microsoft-azure-sql-database-workloadclassifiers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WorkloadGroups API from Azure SQL Database — 2 operation(s) for workloadgroups.
  name: Azure SQL Database Workload Groups API
  slug: microsoft-azure-sql-database-workloadgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Firewall Rules API from Azure SQL Database — 2 operation(s) for firewall rules.
  name: Azure SQL Database Firewall Rules API
  slug: microsoft-azure-sql-database-firewall-rules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Maintenance Windows API from Azure SQL Database — 1 operation(s) for maintenance windows.
  name: Azure SQL Database Maintenance Windows API
  slug: microsoft-azure-sql-database-maintenance-windows-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoint Connections API from Azure SQL Database — 2 operation(s) for private endpoint connections.
  name: Azure SQL Database Private Endpoint Connections API
  slug: microsoft-azure-sql-database-private-endpoint-connections-api
artifact_total: 349
collections:
- collection_type: open
  name: Azure SQL Database REST Databases API
  slug: open-microsoft-azure-sql-database-databases-api
- collection_type: open
  name: Azure SQL Database REST Databases ElasticPools API
  slug: open-microsoft-azure-sql-database-elasticpools-api
- collection_type: open
  name: Azure SQL Database REST Databases FailoverGroups API
  slug: open-microsoft-azure-sql-database-failovergroups-api
- collection_type: open
  name: Azure SQL Database REST Databases FirewallRules API
  slug: open-microsoft-azure-sql-database-firewallrules-api
- collection_type: open
  name: Azure SQL Database REST Databases Servers API
  slug: open-microsoft-azure-sql-database-servers-api
- collection_type: open
  name: Azure SQL Database REST API
  slug: open-microsoft-azure-sql-database
common:
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-sql-database/changelog/microsoft-azure-sql-database-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-azure-sql-database-changelog.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-sql-database/rules/microsoft-azure-sql-database-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-sql-database-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-sql-database/json-ld/microsoft-azure-sql-database-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-sql-database-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-sql-database/vocabulary/microsoft-azure-sql-database-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-sql-database-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-sql-database/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-sql-database/data-model/microsoft-azure-sql-database-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-sql-database-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-sql-database/cli/microsoft-azure-sql-database-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-sql-database-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-sql-database/conventions/microsoft-azure-sql-database-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/microsoft-azure-sql-database-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-sql-database/conventions/microsoft-azure-sql-database-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-sql-database-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: design
  href: https://artifacts.apis.io/microsoft-azure-sql-database/lifecycle/microsoft-azure-sql-database-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-sql-database-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-sql-database/errors/microsoft-azure-sql-database-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-sql-database-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-sql-database/conformance/microsoft-azure-sql-database-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-sql-database-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-sql-database/llms/microsoft-azure-sql-database-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-sql-database-llms.txt
- group: build
  href: https://artifacts.apis.io/microsoft-azure-sql-database/mcp/microsoft-azure-sql-database-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-azure-sql-database-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-sql-database/mcp/microsoft-azure-sql-database-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-azure-sql-database-mcp.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-sql-database/well-known/microsoft-azure-sql-database-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-sql-database-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-sql-database/well-known/microsoft-azure-sql-database-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-sql-database-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-sql-database/hosts/microsoft-azure-sql-database-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-sql-database-hosts.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-sql-database/integrations/microsoft-azure-sql-database-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/microsoft-azure-sql-database-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-sql-database/vendors/microsoft-azure-sql-database-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-sql-database-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-sql-database/packages/microsoft-azure-sql-database-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-azure-sql-database-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-sql-database/packages/microsoft-azure-sql-database-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-sql-database-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://techcommunity.microsoft.com/tag/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-sql-database/scopes/microsoft-azure-sql-database-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-sql-database-scopes.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-sql-database/security/microsoft-azure-sql-database-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-azure-sql-database-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-sql-database/security/microsoft-azure-sql-database-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-azure-sql-database-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-sql-database/plans/microsoft-azure-sql-database-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-sql-database-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-sql-database/rate-limits/microsoft-azure-sql-database-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-sql-database-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-sql-database/finops/microsoft-azure-sql-database-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-sql-database-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-sql-database/capabilities/microsoft-azure-sql-database-capability-edges.yml
  title: Azure SQL Database Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-sql-database-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://microsoft.com
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-sql-database/agentic-access/microsoft-azure-sql-database-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-sql-database-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-sql-database/security/microsoft-azure-sql-database-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-sql-database-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-sql-database/authentication/microsoft-azure-sql-database-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-sql-database-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoft
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/azure-sql-database/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/azure-sql/database/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/azure-sql/database/single-database-create-quickstart
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/product/azure-sql-database/
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/azure-sql-database
- group: agent
  title: ''
  type: LlmsText
  url: https://portal.azure.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-sql-database/terms/microsoft-azure-sql-database-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-azure-sql-database-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-sql-database/eligibility/microsoft-azure-sql-database-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-azure-sql-database-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-azure-sql-database/ai-preferences/microsoft-azure-sql-database-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-azure-sql-database-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-sql-database/data-license/microsoft-azure-sql-database-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-azure-sql-database-data-license.yml
created: '2026-03-13'
description: Azure SQL Database is a fully managed relational database service built on the SQL Server engine with built-in intelligence, high availability, and elastic scaling. It is managed through the Microsoft.Sql Azure Resource Manager REST API at management.azure.com (servers, databases, elastic pools, failover groups, firewall rules), with first-party SDKs for Python, JavaScript, .NET, Go and Java.
finops:
- has_sources: true
  method: derived
  name: Azure SQL Database Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-azure-sql-database-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-azure-sql-database.png
json_schemas:
- name: Advisor
  property_count: 3
  slug: microsoft-azure-sql-database-advisor
- name: BackupShortTermRetentionPolicyListResult
  property_count: 2
  slug: microsoft-azure-sql-database-backup-short-term-retention-policy-list-result
- name: BackupShortTermRetentionPolicy
  property_count: 1
  slug: microsoft-azure-sql-database-backup-short-term-retention-policy
- name: ChangeLongTermRetentionBackupAccessTierParameters
  property_count: 2
  slug: microsoft-azure-sql-database-change-long-term-retention-backup-access-tier-parameters
- name: CheckNameAvailabilityRequest
  property_count: 2
  slug: microsoft-azure-sql-database-check-name-availability-request
- name: CheckNameAvailabilityResponse
  property_count: 4
  slug: microsoft-azure-sql-database-check-name-availability-response
- name: CompleteDatabaseRestoreDefinition
  property_count: 1
  slug: microsoft-azure-sql-database-complete-database-restore-definition
- name: CopyLongTermRetentionBackupParameters
  property_count: 1
  slug: microsoft-azure-sql-database-copy-long-term-retention-backup-parameters
- name: DataMaskingPolicy
  property_count: 3
  slug: microsoft-azure-sql-database-data-masking-policy
- name: DataMaskingRuleListResult
  property_count: 2
  slug: microsoft-azure-sql-database-data-masking-rule-list-result
- name: DataMaskingRule
  property_count: 3
  slug: microsoft-azure-sql-database-data-masking-rule
- name: DataWarehouseUserActivitiesListResult
  property_count: 2
  slug: microsoft-azure-sql-database-data-warehouse-user-activities-list-result
- name: DataWarehouseUserActivities
  property_count: 1
  slug: microsoft-azure-sql-database-data-warehouse-user-activities
- name: DatabaseAdvancedThreatProtectionListResult
  property_count: 2
  slug: microsoft-azure-sql-database-database-advanced-threat-protection-list-result
- name: DatabaseAdvancedThreatProtection
  property_count: 1
  slug: microsoft-azure-sql-database-database-advanced-threat-protection
- name: DatabaseAutomaticTuning
  property_count: 1
  slug: microsoft-azure-sql-database-database-automatic-tuning
- name: DatabaseBlobAuditingPolicyListResult
  property_count: 2
  slug: microsoft-azure-sql-database-database-blob-auditing-policy-list-result
- name: DatabaseBlobAuditingPolicy
  property_count: 2
  slug: microsoft-azure-sql-database-database-blob-auditing-policy
- name: DatabaseColumnListResult
  property_count: 2
  slug: microsoft-azure-sql-database-database-column-list-result
- name: DatabaseColumn
  property_count: 1
  slug: microsoft-azure-sql-database-database-column
- name: DatabaseExtensions
  property_count: 1
  slug: microsoft-azure-sql-database-database-extensions
- name: DatabaseListResult
  property_count: 2
  slug: microsoft-azure-sql-database-database-list-result
- name: DatabaseOperationListResult
  property_count: 2
  slug: microsoft-azure-sql-database-database-operation-list-result
- name: DatabaseSchemaListResult
  property_count: 2
  slug: microsoft-azure-sql-database-database-schema-list-result
- name: DatabaseSchema
  property_count: 0
  slug: microsoft-azure-sql-database-database-schema
- name: Database
  property_count: 11
  slug: microsoft-azure-sql-database-database
- name: DatabaseSecurityAlertListResult
  property_count: 2
  slug: microsoft-azure-sql-database-database-security-alert-list-result
- name: DatabaseSecurityAlertPolicy
  property_count: 1
  slug: microsoft-azure-sql-database-database-security-alert-policy
- name: DatabaseSqlVulnerabilityAssessmentBaselineSetListResult
  property_count: 2
  slug: microsoft-azure-sql-database-database-sql-vulnerability-assessment-baseline-set-list-result
- name: DatabaseSqlVulnerabilityAssessmentBaselineSet
  property_count: 1
  slug: microsoft-azure-sql-database-database-sql-vulnerability-assessment-baseline-set
- name: DatabaseSqlVulnerabilityAssessmentRuleBaselineInput
  property_count: 1
  slug: microsoft-azure-sql-database-database-sql-vulnerability-assessment-rule-baseline-input
- name: DatabaseSqlVulnerabilityAssessmentRuleBaselineListInput
  property_count: 1
  slug: microsoft-azure-sql-database-database-sql-vulnerability-assessment-rule-baseline-list-input
- name: DatabaseSqlVulnerabilityAssessmentRuleBaselineListResult
  property_count: 2
  slug: microsoft-azure-sql-database-database-sql-vulnerability-assessment-rule-baseline-list-result
- name: DatabaseSqlVulnerabilityAssessmentRuleBaseline
  property_count: 1
  slug: microsoft-azure-sql-database-database-sql-vulnerability-assessment-rule-baseline
- name: DatabaseTableListResult
  property_count: 2
  slug: microsoft-azure-sql-database-database-table-list-result
- name: DatabaseTable
  property_count: 1
  slug: microsoft-azure-sql-database-database-table
- name: DatabaseUpdate
  property_count: 4
  slug: microsoft-azure-sql-database-database-update
- name: DatabaseUsageListResult
  property_count: 2
  slug: microsoft-azure-sql-database-database-usage-list-result
- name: DatabaseVulnerabilityAssessmentListResult
  property_count: 2
  slug: microsoft-azure-sql-database-database-vulnerability-assessment-list-result
- name: DatabaseVulnerabilityAssessmentRuleBaseline
  property_count: 1
  slug: microsoft-azure-sql-database-database-vulnerability-assessment-rule-baseline
- name: DatabaseVulnerabilityAssessmentScansExport
  property_count: 1
  slug: microsoft-azure-sql-database-database-vulnerability-assessment-scans-export
- name: DatabaseVulnerabilityAssessment
  property_count: 1
  slug: microsoft-azure-sql-database-database-vulnerability-assessment
- name: DeletedServerListResult
  property_count: 2
  slug: microsoft-azure-sql-database-deleted-server-list-result
- name: DeletedServer
  property_count: 1
  slug: microsoft-azure-sql-database-deleted-server
- name: DistributedAvailabilityGroup
  property_count: 1
  slug: microsoft-azure-sql-database-distributed-availability-group
- name: DistributedAvailabilityGroupSetRole
  property_count: 2
  slug: microsoft-azure-sql-database-distributed-availability-group-set-role
- name: DistributedAvailabilityGroupsFailoverRequest
  property_count: 1
  slug: microsoft-azure-sql-database-distributed-availability-groups-failover-request
- name: DistributedAvailabilityGroupsListResult
  property_count: 2
  slug: microsoft-azure-sql-database-distributed-availability-groups-list-result
- name: ElasticPoolListResult
  property_count: 2
  slug: microsoft-azure-sql-database-elastic-pool-list-result
- name: ElasticPoolOperationListResult
  property_count: 2
  slug: microsoft-azure-sql-database-elastic-pool-operation-list-result
- name: ElasticPool
  property_count: 9
  slug: microsoft-azure-sql-database-elastic-pool
- name: ElasticPoolUpdate
  property_count: 3
  slug: microsoft-azure-sql-database-elastic-pool-update
- name: EncryptionProtectorListResult
  property_count: 2
  slug: microsoft-azure-sql-database-encryption-protector-list-result
- name: EncryptionProtector
  property_count: 3
  slug: microsoft-azure-sql-database-encryption-protector
- name: EndpointCertificateListResult
  property_count: 2
  slug: microsoft-azure-sql-database-endpoint-certificate-list-result
- name: EndpointCertificate
  property_count: 1
  slug: microsoft-azure-sql-database-endpoint-certificate
- name: ExportDatabaseDefinition
  property_count: 7
  slug: microsoft-azure-sql-database-export-database-definition
- name: ExtendedDatabaseBlobAuditingPolicyListResult
  property_count: 2
  slug: microsoft-azure-sql-database-extended-database-blob-auditing-policy-list-result
- name: ExtendedDatabaseBlobAuditingPolicy
  property_count: 1
  slug: microsoft-azure-sql-database-extended-database-blob-auditing-policy
- name: ExtendedServerBlobAuditingPolicyListResult
  property_count: 2
  slug: microsoft-azure-sql-database-extended-server-blob-auditing-policy-list-result
- name: FailoverGroupListResult
  property_count: 2
  slug: microsoft-azure-sql-database-failover-group-list-result
- name: FailoverGroup
  property_count: 7
  slug: microsoft-azure-sql-database-failover-group
- name: FailoverGroupUpdate
  property_count: 2
  slug: microsoft-azure-sql-database-failover-group-update
- name: FirewallRuleListResult
  property_count: 2
  slug: microsoft-azure-sql-database-firewall-rule-list-result
- name: FirewallRuleList
  property_count: 1
  slug: microsoft-azure-sql-database-firewall-rule-list
- name: FirewallRule
  property_count: 4
  slug: microsoft-azure-sql-database-firewall-rule
- name: GeoBackupPolicyListResult
  property_count: 2
  slug: microsoft-azure-sql-database-geo-backup-policy-list-result
- name: GeoBackupPolicy
  property_count: 3
  slug: microsoft-azure-sql-database-geo-backup-policy
- name: ImportExistingDatabaseDefinition
  property_count: 7
  slug: microsoft-azure-sql-database-import-existing-database-definition
- name: ImportExportExtensionsOperationListResult
  property_count: 2
  slug: microsoft-azure-sql-database-import-export-extensions-operation-list-result
- name: ImportExportExtensionsOperationResult
  property_count: 1
  slug: microsoft-azure-sql-database-import-export-extensions-operation-result
- name: ImportExportOperationResult
  property_count: 5
  slug: microsoft-azure-sql-database-import-export-operation-result
- name: ImportNewDatabaseDefinition
  property_count: 11
  slug: microsoft-azure-sql-database-import-new-database-definition
- name: InstanceFailoverGroupListResult
  property_count: 2
  slug: microsoft-azure-sql-database-instance-failover-group-list-result
- name: InstanceFailoverGroup
  property_count: 1
  slug: microsoft-azure-sql-database-instance-failover-group
- name: InstancePoolListResult
  property_count: 2
  slug: microsoft-azure-sql-database-instance-pool-list-result
- name: InstancePoolOperationListResult
  property_count: 2
  slug: microsoft-azure-sql-database-instance-pool-operation-list-result
- name: InstancePoolOperation
  property_count: 1
  slug: microsoft-azure-sql-database-instance-pool-operation
- name: InstancePool
  property_count: 4
  slug: microsoft-azure-sql-database-instance-pool
- name: InstancePoolUpdate
  property_count: 3
  slug: microsoft-azure-sql-database-instance-pool-update
- name: IPv6FirewallRuleListResult
  property_count: 2
  slug: microsoft-azure-sql-database-ipv6-firewall-rule-list-result
- name: IPv6FirewallRule
  property_count: 1
  slug: microsoft-azure-sql-database-ipv6-firewall-rule
- name: JobAgentListResult
  property_count: 2
  slug: microsoft-azure-sql-database-job-agent-list-result
- name: JobAgent
  property_count: 5
  slug: microsoft-azure-sql-database-job-agent
- name: JobAgentUpdate
  property_count: 3
  slug: microsoft-azure-sql-database-job-agent-update
- name: JobCredentialListResult
  property_count: 2
  slug: microsoft-azure-sql-database-job-credential-list-result
- name: JobCredential
  property_count: 1
  slug: microsoft-azure-sql-database-job-credential
- name: JobExecutionListResult
  property_count: 2
  slug: microsoft-azure-sql-database-job-execution-list-result
- name: JobExecution
  property_count: 1
  slug: microsoft-azure-sql-database-job-execution
- name: JobListResult
  property_count: 2
  slug: microsoft-azure-sql-database-job-list-result
- name: JobPrivateEndpointListResult
  property_count: 2
  slug: microsoft-azure-sql-database-job-private-endpoint-list-result
- name: JobPrivateEndpoint
  property_count: 1
  slug: microsoft-azure-sql-database-job-private-endpoint
- name: Job
  property_count: 1
  slug: microsoft-azure-sql-database-job
- name: JobStepListResult
  property_count: 2
  slug: microsoft-azure-sql-database-job-step-list-result
- name: JobStep
  property_count: 1
  slug: microsoft-azure-sql-database-job-step
- name: JobTargetGroupListResult
  property_count: 2
  slug: microsoft-azure-sql-database-job-target-group-list-result
- name: JobTargetGroup
  property_count: 1
  slug: microsoft-azure-sql-database-job-target-group
- name: JobVersionListResult
  property_count: 2
  slug: microsoft-azure-sql-database-job-version-list-result
- name: JobVersion
  property_count: 0
  slug: microsoft-azure-sql-database-job-version
- name: LedgerDigestUploadsListResult
  property_count: 2
  slug: microsoft-azure-sql-database-ledger-digest-uploads-list-result
- name: LedgerDigestUploads
  property_count: 1
  slug: microsoft-azure-sql-database-ledger-digest-uploads
- name: LocationCapabilities
  property_count: 7
  slug: microsoft-azure-sql-database-location-capabilities
- name: LongTermRetentionBackupListResult
  property_count: 2
  slug: microsoft-azure-sql-database-long-term-retention-backup-list-result
- name: LongTermRetentionBackupOperationResult
  property_count: 1
  slug: microsoft-azure-sql-database-long-term-retention-backup-operation-result
- name: LongTermRetentionBackup
  property_count: 1
  slug: microsoft-azure-sql-database-long-term-retention-backup
- name: LongTermRetentionPolicyListResult
  property_count: 2
  slug: microsoft-azure-sql-database-long-term-retention-policy-list-result
- name: LongTermRetentionPolicy
  property_count: 1
  slug: microsoft-azure-sql-database-long-term-retention-policy
- name: MaintenanceWindowOptions
  property_count: 1
  slug: microsoft-azure-sql-database-maintenance-window-options
- name: ManagedBackupShortTermRetentionPolicyListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-backup-short-term-retention-policy-list-result
- name: ManagedBackupShortTermRetentionPolicy
  property_count: 1
  slug: microsoft-azure-sql-database-managed-backup-short-term-retention-policy
- name: ManagedDatabaseAdvancedThreatProtectionListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-database-advanced-threat-protection-list-result
- name: ManagedDatabaseAdvancedThreatProtection
  property_count: 1
  slug: microsoft-azure-sql-database-managed-database-advanced-threat-protection
- name: ManagedDatabaseListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-database-list-result
- name: ManagedDatabaseMoveDefinition
  property_count: 1
  slug: microsoft-azure-sql-database-managed-database-move-definition
- name: ManagedDatabaseMoveOperationListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-database-move-operation-list-result
- name: ManagedDatabaseMoveOperationResult
  property_count: 1
  slug: microsoft-azure-sql-database-managed-database-move-operation-result
- name: ManagedDatabaseRestoreDetailsResult
  property_count: 1
  slug: microsoft-azure-sql-database-managed-database-restore-details-result
- name: ManagedDatabase
  property_count: 3
  slug: microsoft-azure-sql-database-managed-database
- name: ManagedDatabaseSecurityAlertPolicyListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-database-security-alert-policy-list-result
- name: ManagedDatabaseSecurityAlertPolicy
  property_count: 1
  slug: microsoft-azure-sql-database-managed-database-security-alert-policy
- name: ManagedDatabaseStartMoveDefinition
  property_count: 2
  slug: microsoft-azure-sql-database-managed-database-start-move-definition
- name: ManagedDatabaseUpdate
  property_count: 2
  slug: microsoft-azure-sql-database-managed-database-update
- name: ManagedInstanceAdministratorListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-instance-administrator-list-result
- name: ManagedInstanceAdministrator
  property_count: 1
  slug: microsoft-azure-sql-database-managed-instance-administrator
- name: ManagedInstanceAdvancedThreatProtectionListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-instance-advanced-threat-protection-list-result
- name: ManagedInstanceAdvancedThreatProtection
  property_count: 1
  slug: microsoft-azure-sql-database-managed-instance-advanced-threat-protection
- name: ManagedInstanceAzureADOnlyAuthListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-instance-azure-adonly-auth-list-result
- name: ManagedInstanceAzureADOnlyAuthentication
  property_count: 1
  slug: microsoft-azure-sql-database-managed-instance-azure-adonly-authentication
- name: ManagedInstanceDtcListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-instance-dtc-list-result
- name: ManagedInstanceDtc
  property_count: 1
  slug: microsoft-azure-sql-database-managed-instance-dtc
- name: ManagedInstanceEncryptionProtectorListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-instance-encryption-protector-list-result
- name: ManagedInstanceEncryptionProtector
  property_count: 2
  slug: microsoft-azure-sql-database-managed-instance-encryption-protector
- name: ManagedInstanceKeyListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-instance-key-list-result
- name: ManagedInstanceKey
  property_count: 2
  slug: microsoft-azure-sql-database-managed-instance-key
- name: ManagedInstanceListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-instance-list-result
- name: ManagedInstanceLongTermRetentionBackupListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-instance-long-term-retention-backup-list-result
- name: ManagedInstanceLongTermRetentionBackup
  property_count: 1
  slug: microsoft-azure-sql-database-managed-instance-long-term-retention-backup
- name: ManagedInstanceLongTermRetentionPolicyListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-instance-long-term-retention-policy-list-result
- name: ManagedInstanceLongTermRetentionPolicy
  property_count: 1
  slug: microsoft-azure-sql-database-managed-instance-long-term-retention-policy
- name: ManagedInstanceOperationListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-instance-operation-list-result
- name: ManagedInstanceOperation
  property_count: 1
  slug: microsoft-azure-sql-database-managed-instance-operation
- name: ManagedInstancePrivateEndpointConnectionListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-instance-private-endpoint-connection-list-result
- name: ManagedInstancePrivateEndpointConnection
  property_count: 1
  slug: microsoft-azure-sql-database-managed-instance-private-endpoint-connection
- name: ManagedInstancePrivateLinkListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-instance-private-link-list-result
- name: ManagedInstancePrivateLink
  property_count: 1
  slug: microsoft-azure-sql-database-managed-instance-private-link
- name: ManagedInstanceQuery
  property_count: 1
  slug: microsoft-azure-sql-database-managed-instance-query
- name: ManagedInstanceQueryStatistics
  property_count: 2
  slug: microsoft-azure-sql-database-managed-instance-query-statistics
- name: ManagedInstance
  property_count: 5
  slug: microsoft-azure-sql-database-managed-instance
- name: ManagedInstanceUpdate
  property_count: 4
  slug: microsoft-azure-sql-database-managed-instance-update
- name: ManagedInstanceVulnerabilityAssessmentListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-instance-vulnerability-assessment-list-result
- name: ManagedInstanceVulnerabilityAssessment
  property_count: 1
  slug: microsoft-azure-sql-database-managed-instance-vulnerability-assessment
- name: ManagedLedgerDigestUploadsListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-ledger-digest-uploads-list-result
- name: ManagedLedgerDigestUploads
  property_count: 1
  slug: microsoft-azure-sql-database-managed-ledger-digest-uploads
- name: ManagedServerDnsAliasAcquisition
  property_count: 1
  slug: microsoft-azure-sql-database-managed-server-dns-alias-acquisition
- name: ManagedServerDnsAliasCreation
  property_count: 1
  slug: microsoft-azure-sql-database-managed-server-dns-alias-creation
- name: ManagedServerDnsAliasListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-server-dns-alias-list-result
- name: ManagedServerDnsAlias
  property_count: 1
  slug: microsoft-azure-sql-database-managed-server-dns-alias
- name: ManagedServerSecurityAlertPolicyListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-server-security-alert-policy-list-result
- name: ManagedServerSecurityAlertPolicy
  property_count: 1
  slug: microsoft-azure-sql-database-managed-server-security-alert-policy
- name: ManagedTransparentDataEncryptionListResult
  property_count: 2
  slug: microsoft-azure-sql-database-managed-transparent-data-encryption-list-result
- name: ManagedTransparentDataEncryption
  property_count: 1
  slug: microsoft-azure-sql-database-managed-transparent-data-encryption
- name: NetworkSecurityPerimeterConfigurationListResult
  property_count: 2
  slug: microsoft-azure-sql-database-network-security-perimeter-configuration-list-result
- name: NetworkSecurityPerimeterConfiguration
  property_count: 1
  slug: microsoft-azure-sql-database-network-security-perimeter-configuration
- name: OperationListResult
  property_count: 2
  slug: microsoft-azure-sql-database-operation-list-result
- name: OutboundEnvironmentEndpointCollection
  property_count: 2
  slug: microsoft-azure-sql-database-outbound-environment-endpoint-collection
- name: OutboundFirewallRuleListResult
  property_count: 2
  slug: microsoft-azure-sql-database-outbound-firewall-rule-list-result
- name: RecommendedAction
  property_count: 3
  slug: microsoft-azure-sql-database-recommended-action
- name: RecommendedSensitivityLabelUpdateList
  property_count: 1
  slug: microsoft-azure-sql-database-recommended-sensitivity-label-update-list
- name: RefreshExternalGovernanceStatusOperationResultMI
  property_count: 1
  slug: microsoft-azure-sql-database-refresh-external-governance-status-operation-result-mi
- name: RefreshExternalGovernanceStatusOperationResult
  property_count: 5
  slug: microsoft-azure-sql-database-refresh-external-governance-status-operation-result
- name: SecurityEventCollection
  property_count: 2
  slug: microsoft-azure-sql-database-security-event-collection
- name: SensitivityLabelListResult
  property_count: 2
  slug: microsoft-azure-sql-database-sensitivity-label-list-result
- name: SensitivityLabel
  property_count: 2
  slug: microsoft-azure-sql-database-sensitivity-label
- name: SensitivityLabelUpdateList
  property_count: 1
  slug: microsoft-azure-sql-database-sensitivity-label-update-list
- name: ServerBlobAuditingPolicyListResult
  property_count: 2
  slug: microsoft-azure-sql-database-server-blob-auditing-policy-list-result
- name: Server
  property_count: 9
  slug: microsoft-azure-sql-database-server
- name: ServerUpdate
  property_count: 3
  slug: microsoft-azure-sql-database-server-update
- name: SqlVulnerabilityAssessmentListResult
  property_count: 2
  slug: microsoft-azure-sql-database-sql-vulnerability-assessment-list-result
- name: SqlVulnerabilityAssessmentScanRecordListResult
  property_count: 2
  slug: microsoft-azure-sql-database-sql-vulnerability-assessment-scan-record-list-result
- name: SqlVulnerabilityAssessmentScanRecord
  property_count: 1
  slug: microsoft-azure-sql-database-sql-vulnerability-assessment-scan-record
- name: SqlVulnerabilityAssessmentScanResults
  property_count: 1
  slug: microsoft-azure-sql-database-sql-vulnerability-assessment-scan-results
- name: SqlVulnerabilityAssessment
  property_count: 1
  slug: microsoft-azure-sql-database-sql-vulnerability-assessment
- name: SQLVulnerabilityAssessmentScanListResult
  property_count: 2
  slug: microsoft-azure-sql-database-sqlvulnerability-assessment-scan-list-result
- name: TdeCertificate
  property_count: 1
  slug: microsoft-azure-sql-database-tde-certificate
- name: TopQueriesListResult
  property_count: 2
  slug: microsoft-azure-sql-database-top-queries-list-result
- name: UpdateLongTermRetentionBackupParameters
  property_count: 1
  slug: microsoft-azure-sql-database-update-long-term-retention-backup-parameters
- name: VulnerabilityAssessmentScanRecordListResult
  property_count: 2
  slug: microsoft-azure-sql-database-vulnerability-assessment-scan-record-list-result
- name: VulnerabilityAssessmentScanRecord
  property_count: 1
  slug: microsoft-azure-sql-database-vulnerability-assessment-scan-record
jsonld:
- class_count: 42
  name: Microsoft Azure Sql Database Context
  property_count: 120
  slug: microsoft-azure-sql-database-context
layout: provider
mcp_servers:
- description: MCP server requiring OAuth; 13 tools listed.
  name: Azure MCP Server - Azure SQL Database tools
  slug: azure-mcp-server---azure-sql-database-tools
modified: '2026-11-05'
name: Azure SQL Database
nav: Providers
network: true
overview: 'Azure SQL Database publishes 148 API contracts, indexed on the [APIs.io](https://apis.io/) network as 141 APIs, including Databases API, ElasticPools API, FailoverGroups API, and 138 more. Tagged areas include Database, SQL, Relational Database, Microsoft Azure, and Microsoft.


  The Azure SQL Database catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure SQL Database''s developer surface includes changelog, CLI, authentication, developer portal, pricing, documentation, getting-started guide, and 46 more developer resources.'
plans:
- name: Azure SQL Database Plans Pricing
  plan_count: 0
  slug: microsoft-azure-sql-database-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 6
  name: Azure SQL Database Rate Limits
  slug: microsoft-azure-sql-database-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Azure SQL Database API Rules
  rule_count: 61
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 11
  slug: microsoft-azure-sql-database-rules
scopes:
- name: Azure SQL Database Scopes
  scope_count: 1
  slug: microsoft-azure-sql-database-scopes
  summary_line: 1 scope · implicit
score:
  band: strong
  composite: 65.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 59.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.3
  coverage:
    artifact_dirs: 43
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 61.0
    developer_ergonomics: 66.9
    discoverability: 88.3
    operational_transparency: 71.4
  previous_composite: 65.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 142
    mcp: first-party
    skills: derived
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
screenshot: https://apis.io/screenshots/microsoft-azure-sql-database/microsoft-azure-sql-database-2026-06-20T185438.png
security:
- kind: authentication
  name: Azure SQL Database Authentication
  slug: microsoft-azure-sql-database-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure SQL Database Domain Security
  slug: microsoft-azure-sql-database-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure SQL Database Vulnerability Disclosure
  slug: microsoft-azure-sql-database-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Azure SQL Database Trust Center
  slug: microsoft-azure-sql-database-trust-center
  summary_line: GDPR
skill_count: 2
skills:
- name: geo-failover
  slug: microsoft-azure-sql-database-geo-failover
  url: https://artifacts.apis.io/microsoft-azure-sql-database/skills/microsoft-azure-sql-database-geo-failover.md
- name: provision-database
  slug: microsoft-azure-sql-database-provision-database
  url: https://artifacts.apis.io/microsoft-azure-sql-database/skills/microsoft-azure-sql-database-provision-database.md
slug: microsoft-azure-sql-database
tags:
- Database
- SQL
- Relational Database
- Microsoft Azure
- Microsoft
- Cloud Database
- Managed Database
- SQL Server
website: https://microsoft.com
---
