---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 172
  human_in_the_loop: 6
  name: Druva Agentic Access
  operation_count: 581
  slug: druva-agentic-access
  summary_line: 581 operations · 172 acting · 6 human-in-the-loop
api_count: 19
apis:
- description: Druva's first-party hosted Model Context Protocol server. MCP-compatible AI clients connect to a single global endpoint over streamable HTTP, authenticate with 3-legged OAuth 2.1 and PKCE, and reach t
  name: Druva MCP Server
  slug: mcp
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: Accounts in your CloudRanger Organization
  name: Druva Accounts API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdAccounts
    intent: List accounts in an organization
    question: Which accounts are registered under my organization?
  - id: deleteOrganizationsByOrganizationIdAccountsByAccountId
    intent: Delete an account
    question: How do I remove an account from my organization?
  - id: getOrganizationsByOrganizationIdAccountsByAccountId
    intent: Get one account's details
    question: What are the details of a specific account in my organization?
  - id: putOrganizationsByOrganizationIdAccountsByAccountId
    intent: Update an account's details
    question: How do I change an account's name or color?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdAccessibleAccounts
    intent: List accounts an account can access
    question: Which accounts can a given account access?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdCredential
    intent: Create an account credential
    question: How do I register new credentials for an account?
  - id: putOrganizationsByOrganizationIdAccountsByAccountIdCredential
    intent: Update an account's credentials
    question: How do I rotate the credentials stored for an account?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdCredentialTest
    intent: Test an account's credentials
    question: Can I verify that an account's stored credentials actually work?
  phrasing_ops: 16
  slug: druva-accounts-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get information about the AD/LDAP Connectors configured for Endpoints & SaaS Apps.
  name: Druva AD/LDAP Management API
  phrasing_intents:
  - id: getAdmanagementV1AdConnectors
    intent: List AD/LDAP connectors
    question: Which AD/LDAP connectors are configured in my Druva Console?
  phrasing_ops: 1
  slug: druva-ad-ldap-management-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The Admin Roles API from Druva — 1 operation(s) for admin roles.
  name: Druva Admin Roles API
  phrasing_intents:
  - id: ListRolesRequest
    intent: List product administrator roles
    question: Which administrator roles exist for a product?
  phrasing_ops: 1
  slug: druva-admin-roles-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The Administration API from Druva — 1 operation(s) for administration.
  name: Druva Administration API
  phrasing_intents:
  - id: CreateSafeModeActivationSettings
    intent: Activate Safe Mode on the Cloud Console
    question: How do I put the Cloud Console into Safe Mode during a threat?
  phrasing_ops: 1
  slug: druva-administration-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The Administrators API from Druva — 4 operation(s) for administrators.
  name: Druva Administrators API
  phrasing_intents:
  - id: ListAdminsRequest
    intent: List administrators
    question: Who are the administrators in my Druva Cloud Console?
  - id: CreateAdminRequest
    intent: Create an administrator
    question: How do I add a new administrator to the console?
  - id: GetAdminRequest
    intent: Get an administrator
    question: What role and timezone does a specific administrator have?
  - id: DeleteAdminRequest
    intent: Delete an administrator
    question: How do I remove an administrator from the console?
  - id: UpdateAdminRequest
    intent: Update an administrator's name, timezone or status
    question: Can I rename an administrator or change their timezone?
  - id: UpdateAdminRoleRequest
    intent: Change an administrator's role and product access
    question: How do I promote an administrator to a Druva Cloud administrator?
  - id: ChangeAdminPassword
    intent: Change an administrator's password
    question: How do I reset an administrator's password?
  phrasing_ops: 7
  slug: druva-administrators-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get information about admins managed.
  name: Druva Admins API
  phrasing_intents:
  - id: ListAdminsV2
    intent: List administrators
    question: Which administrators are set up in my Druva MSP instance?
  phrasing_ops: 1
  slug: druva-admins-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The AHV API from Druva — 7 operation(s) for ahv.
  name: Druva AHV API
  phrasing_intents:
  - id: AHVGetBackupsetsRequest
    intent: List AHV backup sets
    question: Which backup sets exist for my AHV VMs?
  - id: AHVGetAllJobsInfoRequest
    intent: List all AHV jobs
    question: What backup, restore and log request jobs have run on my AHV hosts?
  - id: AHVGetAllBackupJobsInfoRequest
    intent: List AHV backup jobs
    question: Which backup jobs have run on my AHV hosts?
  - id: AHVGetAllRestoreJobsInfoRequest
    intent: List AHV restore jobs
    question: What restore jobs have been run on my AHV hosts?
  - id: AHVGetAllUploadLogsJobsInfoRequest
    intent: List AHV upload log jobs
    question: Which upload log jobs have run on my AHV hosts?
  - id: AHVGetPoliciesRequest
    intent: List AHV backup policies
    question: What backup policies are configured for my AHV hosts?
  - id: AHVGetBackupProxiesRequest
    intent: List AHV backup proxies
    question: Which backup proxies are registered on my AHV hosts?
  phrasing_ops: 7
  slug: druva-ahv-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The Alerts API from Druva — 3 operation(s) for alerts.
  name: Druva Alerts API
  phrasing_intents:
  - id: ListAlertsRequest
    intent: List all alerts for an organization
    question: What alerts exist across my whole organization?
  - id: ListAlertsByTypeRequest
    intent: List alerts of one type for an organization
    question: How do I see only license or upgrade alerts for my organization?
  - id: ListBackupFailureAlertsRequest
    intent: List backup failure alerts
    question: Which backup jobs failed for my organization?
  phrasing_ops: 3
  slug: druva-alerts-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get information and perform operations on M365 Apps managed in Druva SaaS Apps.
  name: Druva App Management API
  phrasing_intents:
  - id: getCloudAppStatus
    intent: Check Microsoft 365 app connection status
    question: Is my Microsoft 365 app connected to inSync?
  phrasing_ops: 1
  slug: druva-app-management-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: Audit specific API functions
  name: Druva Audit API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdAuditsCount
    intent: Count audit records for an account
    question: How many audit records exist for one CloudRanger account?
  - id: getOrganizationsByOrganizationIdAudits
    intent: List audit records for an organization
    question: What audit events have happened across all accounts in my organization?
  - id: getOrganizationsByOrganizationIdAuditsCount
    intent: Count audit records for an organization
    question: How many audit records exist across my whole organization?
  phrasing_ops: 3
  slug: druva-audit-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The Audit Trail API from Druva — 1 operation(s) for audit trail.
  name: Druva Audit Trail API
  phrasing_intents:
  - id: ListAuditTrailRequest
    intent: List audit trail events
    question: Who logged in to the Druva tenant and when?
  phrasing_ops: 1
  slug: druva-audit-trail-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get information about the Audit Trails generated in the Druva Console.
  name: Druva Audit Trail Management API
  phrasing_intents:
  - id: getAudittrailmanagementV1AuditTrailSettings
    intent: Get admin audit trail retention settings
    question: How long are administrator audit trails kept before they are deleted?
  phrasing_ops: 1
  slug: druva-audit-trail-management-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The Auth API from Druva — 1 operation(s) for auth.
  name: Druva Auth API
  phrasing_intents:
  - id: msp-authentication
    intent: Get an access token for an MSP
    question: How does an MSP authenticate and get an access token?
  phrasing_ops: 1
  slug: druva-auth-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: AutoScalingGroups specific API functions
  name: Druva Auto Scaling Groups API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdAsgroupsIds
    intent: List autoscaling group IDs for an account
    question: Which autoscaling group IDs exist for a CloudRanger account?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdAsgroupsTagsCount
    intent: Count autoscaling groups by tag
    question: How many autoscaling groups carry a given tag?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdAsgroupsTagsKeys
    intent: List autoscaling group tag keys
    question: What tag keys are used on autoscaling groups in an account?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdAsgroupsTagsKeysByKeyValues
    intent: List autoscaling group tag values for a key
    question: What values are used for a particular autoscaling group tag key?
  phrasing_ops: 4
  slug: druva-autoscalinggroups-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: AWS Account specific functions
  name: Druva Aws API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdAwsRegions
    intent: List AWS regions for an account
    question: Which AWS regions are available to my CloudRanger account?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdAwsRegionsByRegionAzs
    intent: List availability zones in a region
    question: Which availability zones exist in a given region?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdAwsRegionsByRegionDbclusterparametergroups
    intent: List RDS cluster parameter groups
    question: What cluster parameter groups exist for my RDS clusters in a region?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdAwsRegionsByRegionDboptiongroups
    intent: List RDS option groups
    question: Which RDS option groups are available for a database engine version?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdAwsRegionsByRegionDbparametergroups
    intent: List RDS parameter groups in a region
    question: Which parameter groups are available for my RDS instances in a region?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdAwsRegionsByRegionDbsubnetgroups
    intent: List RDS subnet groups
    question: Which RDS subnet groups exist in a region?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdAwsRegionsByRegionDbsubnets
    intent: List RDS subnets
    question: Which subnets contain my RDS instances in a region?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdAwsRegionsByRegionInstanceprofiles
    intent: List EC2 instance profiles
    question: Which EC2 instance profiles are available in a region?
  phrasing_ops: 22
  slug: druva-aws-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The Azure API from Druva — 3 operation(s) for azure.
  name: Druva Azure API
  phrasing_intents:
  - id: ListMetadataNamesByTypeRequest
    intent: List Azure metadata values for a resource type
    question: What resource group names exist for virtual machines in a region?
  - id: SearchRequest
    intent: Search Azure resources by tag, group or name
    question: How do I find virtual machines tagged with a certain value?
  - id: ListSubscriptionsRequest
    intent: List active Azure subscriptions
    question: Which Azure subscriptions are active for my organization?
  phrasing_ops: 3
  slug: druva-azure-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The Azure SQL API from Druva — 4 operation(s) for azure sql.
  name: Druva Azure SQL API
  phrasing_intents:
  - id: CreateAzureSQLBackup
    intent: Start an on-demand backup of Azure SQL
    question: How do I trigger a one-time backup of an Azure SQL backup set?
  - id: CancelAzureSQLBackup
    intent: Cancel an Azure SQL backup job
    question: How do I stop a backup job that is still running?
  - id: CreateAzureSQLRestore
    intent: Restore an Azure SQL backup set from a snapshot
    question: How do I restore an Azure SQL database from a snapshot?
  - id: CancelAzureSQLRestore
    intent: Cancel an Azure SQL restore job
    question: How do I stop a restore job that is still running?
  phrasing_ops: 4
  slug: druva-azure-sql-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: Backups in your CloudRanger Account
  name: Druva Backups API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdBackups
    intent: List backups for an account
    question: Which backups exist for a specific account in my organization?
  - id: putOrganizationsByOrganizationIdAccountsByAccountIdBackupsByBackupId
    intent: Update a backup's tags
    question: Can I change the tags on a backup?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdBackupsByBackupIdIndexdataforbackup
    intent: Get file-level search index data for a backup
    question: Can I get the file-level search index data for a backup snapshot?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdBackupsByBackupIdInstancerestore
    intent: Restore an EC2 instance from a backup
    question: How do I restore an EC2 instance from a backup snapshot?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdBackupsByBackupIdRdsclusterrestore
    intent: Restore an RDS cluster from a snapshot
    question: Can I restore an RDS cluster from a cluster snapshot?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdBackupsByBackupIdRdsrestore
    intent: Restore an RDS snapshot to an instance
    question: How do I restore an RDS snapshot to a new RDS instance?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdBackupsByBackupIdRestore
    intent: Restore a backup to a resource
    question: How do I restore a backup to a resource in a different account or region?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdBackupsByBackupIdVolumerestore
    intent: Restore a volume from a snapshot
    question: Can I restore a volume from a snapshot and choose its size and type?
  phrasing_ops: 17
  slug: druva-backups-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: The Buckets API from Druva — 1 operation(s) for buckets.
  name: Druva Buckets API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdBucketsByBucketId
    intent: Get a CloudRanger backup bucket
    question: What are the details of a CloudRanger backup bucket?
  phrasing_ops: 1
  slug: druva-buckets-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get reports for Chargeback and Telemetry.
  name: Druva Chargeback and Telemetry Reports API
  phrasing_intents:
  - id: GetCustomerAndLicenseDailyReport
    intent: Get daily license and add-on data for MSP customers
    question: How do I see daily license and add-on usage for all my managed customers?
  - id: GetCustomerAndLicenseMonthlyReport
    intent: Get a monthly snapshot of MSP customer licenses
    question: Can I get a monthly summary of license and feature usage across all my customers?
  - id: GetMSPChargebackTenantConsumptionReport
    intent: Get daily tenant consumption for chargeback
    question: How do I see daily product module consumption per customer for chargeback?
  - id: GetMSPChargebackTenantConsumptionMonthlyReport
    intent: Get a monthly tenant consumption report for chargeback
    question: Can I get a monthly usage trend report for each customer's product modules?
  phrasing_ops: 4
  slug: druva-chargeback-and-telemetry-reports-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The CloudCache API from Druva — 1 operation(s) for cloudcache.
  name: Druva Cloud Cache API
  phrasing_intents:
  - id: GetAllCloudCacheConfigRequest
    intent: List cloud cache configurations
    question: What cache servers and schedules are configured for my organization?
  phrasing_ops: 1
  slug: druva-cloudcache-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: The Credential API from Druva — 1 operation(s) for credential.
  name: Druva Credential API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdCredentialByAwsAccountId
    intent: Get a CloudRanger credential for an AWS account
    question: How do I look up the CloudRanger credential for an AWS account?
  phrasing_ops: 1
  slug: druva-credential-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: List of APIs to get information of and manage the Curated Snapshots for the resources managed in Druva Cloud.
  name: Druva Curated Snapshots API
  phrasing_intents:
  - id: postCuratedsnapshotV1Jobs
    intent: Create a curated snapshot
    question: How do I create a curated snapshot of files from a date range?
  - id: getCuratedsnapshotV1Jobs
    intent: List curated snapshot jobs
    question: Which curated snapshot jobs are running or failed?
  - id: getCuratedsnapshotV1JobsByJobID
    intent: Get a curated snapshot job
    question: What is the status of a specific curated snapshot job?
  - id: putCuratedsnapshotV1JobsCancel
    intent: Cancel a curated snapshot job
    question: How do I cancel a curated snapshot job that is still running?
  - id: getCuratedsnapshotV1JobsByJobIDReport
    intent: Download a curated snapshot job report
    question: Can I download the list of files scanned by a curated snapshot job?
  - id: getCuratedsnapshotV1Snapshots
    intent: List curated snapshots
    question: Which curated snapshots are still active?
  - id: deleteCuratedsnapshotV1Snapshots
    intent: Delete curated snapshots
    question: How do I delete a curated snapshot I no longer need?
  phrasing_ops: 7
  slug: druva-curated-snapshots-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get information and perform operations on customers managed.
  name: Druva Customers API
  phrasing_intents:
  - id: GetCustomersV3
    intent: List customers
    question: Which customers are managed by my Druva MSP account?
  - id: CreateCustomerV3
    intent: Create a managed customer
    question: How do I create a new customer managed through Druva MSP?
  - id: GetCustomerV3
    intent: Get a customer's details
    question: What are the details of a specific customer?
  - id: UpdateCustomerV3ForDoc
    intent: Update a managed customer
    question: How do I update an existing customer's details?
  - id: GenerateAPIAccessToken
    intent: Generate an API access token for a customer
    question: How do I get an API access token for a customer?
  phrasing_ops: 5
  slug: druva-customers-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get MSP Cyber Resilience reports data.
  name: Druva Cyber Resilience Reports API
  phrasing_intents:
  - id: GetRollbackActionsReportDataRequest
    intent: View the rollback actions report
    question: Which protected entities were deleted in my environment?
  - id: GetDataProtectionRiskReportDataRequest
    intent: View the data protection risk report
    question: Are my workloads connected to the cloud?
  phrasing_ops: 2
  slug: druva-cyber-resilience-reports-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: View a list of the resources managed in Druva Cloud detected with Data Anomalies.
  name: Druva Data Anomalies API
  phrasing_intents:
  - id: getUdaV1StatsByWorkloadResourcesByResourceID
    intent: Get snapshot statistics for a resource
    question: How many snapshots were anomalous on a device in the last 30 days?
  phrasing_ops: 1
  slug: druva-data-anomalies-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The Data Protection API from Druva — 8 operation(s) for data protection.
  name: Druva Data Protection API
  phrasing_intents:
  - id: GetRulesForCustomerRequestForDoc
    intent: List data protection rules for a customer
    question: Which data protection rules apply to one of my customers?
  - id: ListEntitiesRequestForDoc
    intent: List entities of a customer's workload
    question: What organizations or backup profiles exist in a customer's workload?
  - id: SearchResourcesRequestForDoc
    intent: Search backup sets for a customer's workload
    question: Which backup sets are available for a customer's workload?
  - id: ListRulesRequestForDoc
    intent: List data protection rules for the MSP
    question: What data protection rules does my MSP have?
  - id: CreateRuleRequestForDoc
    intent: Create a data protection rule
    question: How do I create a new data protection rule for my MSP?
  - id: GetRuleRequestForDoc
    intent: Get a data protection rule's details
    question: What configuration does a specific data protection rule have?
  - id: GetCustomersRequestForDoc
    intent: List customers mapped to a rule
    question: Which customers are mapped to a data protection rule?
  - id: ListExclusionsRequestForDoc
    intent: List exclusions on a data protection rule
    question: What exclusions are configured on a data protection rule?
  phrasing_ops: 9
  slug: druva-data-protection-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: Disaster Recovery Plan specific API functions
  name: Druva Disaster Recovery Plans API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdDisasterrecoveryplans
    intent: List disaster recovery plans
    question: Which disaster recovery plans are set up for my account?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdDisasterrecoveryplans
    intent: Create a disaster recovery plan
    question: How do I create a new DR plan to fail over to a different account?
  - id: deleteOrganizationsByOrganizationIdAccountsByAccountIdDisasterrecoveryplansByDrPlanId
    intent: Delete a disaster recovery plan
    question: How do I delete a disaster recovery plan I no longer use?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdDisasterrecoveryplansByDrPlanId
    intent: Get a disaster recovery plan
    question: What resources and rules does a specific DR plan include?
  - id: putOrganizationsByOrganizationIdAccountsByAccountIdDisasterrecoveryplansByDrPlanId
    intent: Update a disaster recovery plan
    question: How do I change the recovery time objective of an existing DR plan?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdDisasterrecoveryplansByDrPlanIdExecutions
    intent: List DR plan executions
    question: What DR plan executions have run for a disaster recovery plan?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdDisasterrecoveryplansByDrPlanIdExecutionsByExecutionId
    intent: Get a DR plan execution
    question: What happened during one specific DR plan execution?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdDisasterrecoveryplansByDrPlanIdFailback
    intent: Fail back a DR plan
    question: How do I fail back a disaster recovery plan to the original environment?
  phrasing_ops: 14
  slug: druva-disasterrecoveryplans-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The DRaaS API from Druva — 2 operation(s) for draas.
  name: Druva D Raa S API
  phrasing_intents:
  - id: ListRequest
    intent: List DR plans
    question: Which DR plans are configured for disaster recovery in my organization?
  - id: FailoverRequest
    intent: Fail over a DR plan
    question: How do I test failover for a DR plan?
  phrasing_ops: 2
  slug: druva-draas-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get information about devices managed in Druva inSync.
  name: Druva Endpoints API
  phrasing_intents:
  - id: getEndpointsV1Devices
    intent: List devices protected by inSync (v1)
    question: Which devices are protected by inSync, using the v1 endpoint?
  - id: getEndpointsV1DevicesByDeviceID
    intent: Get a protected device (v1)
    question: What is the status of one protected device, using the v1 endpoint?
  - id: deleteEndpointsV1DevicesByDeviceID
    intent: Delete a protected device (v1)
    question: How do I permanently delete a device from inSync?
  - id: postEndpointsV1DevicesByDeviceIDDisable
    intent: Disable a protected device (v1)
    question: How do I stop backups from a device without deleting it?
  - id: postEndpointsV1DevicesByDeviceIDEnable
    intent: Enable a protected device (v1)
    question: How do I turn backups back on for a disabled device?
  - id: postEndpointsV1Devicemappings
    intent: Create a user-to-device mapping (v1)
    question: How do I securely map a user to a device for mass deployment?
  - id: getEndpointsV1Devicemappings
    intent: List user-to-device mappings (v1)
    question: Which user-to-device mappings were created for mass deployment?
  - id: deleteEndpointsV1DevicemappingsByMappingID
    intent: Delete a user-to-device mapping (v1)
    question: How do I delete a device mapping created for mass deployment?
  phrasing_ops: 16
  slug: druva-endpoints-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get MSP Endpoints reports data.
  name: Druva Endpoints Reports API
  phrasing_intents:
  - id: GetAlertReportDataRequest
    intent: List alerts for MSP customers
    question: Which endpoints are generating alerts across my MSP customers?
  - id: GetUsersReportDataRequest
    intent: Report users added, deleted and preserved
    question: How many users have been added or deleted across my MSP customers?
  - id: GetLicenseUsageReportDataRequest
    intent: Report license usage for MSP customers
    question: How many endpoints are active and how many licenses are allocated for my MSP customers?
  - id: GetUserProvisioningReportDataRequest
    intent: Report users provisioned in Endpoints
    question: Which users have been provisioned in Endpoints for my MSP customers?
  - id: GetUserRolloutReportDataRequest
    intent: Report user devices and first backup status
    question: Which user devices have been activated and when was their first backup?
  - id: GetLastBackupStatusReportDataRequest
    intent: Report last backup status for MSP customers
    question: When was the last backup for each of my MSP customers?
  - id: GetStorageStatisticsDataRequest
    intent: Report storage usage for MSP customers
    question: How much storage is being used by my MSP customers?
  - id: GetStorageAlertsDataRequest
    intent: List storage alerts for MSP customers
    question: Which storage alerts are active for my MSP customers?
  phrasing_ops: 11
  slug: druva-endpoints-reports-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get MSP Enterprise Workload reports data.
  name: Druva Enterprise Workloads Reports API
  phrasing_intents:
  - id: GetAlertHistoryReportDataRequest
    intent: View alert history for MSP customers
    question: Which alerts have been raised for my MSP customers, by severity and type?
  - id: GetBackupActivityReportDataRequest
    intent: View backup activity for MSP customers
    question: What backup operations have been performed across my MSP customers?
  - id: GetResourceStatusReportDataRequest
    intent: View point-in-time status of MSP resources
    question: What is the current status of all resources and backup sets for my MSP customers?
  - id: GetStorageConsumptionbyBackupSetsReportDataRequest
    intent: View storage by backup set for MSP customers
    question: How much storage is each backup set using across my MSP customers?
  - id: GetDisasterRecoveryReplicationActivityReportDataRequest
    intent: View DR replication activity for MSP customers
    question: Which disaster recovery replication jobs have completed for my MSP customers?
  - id: GetDisasterRecoveryFailbackActivityReportDataRequest
    intent: View DR failback activity for MSP customers
    question: Which DR failback jobs have been triggered for my MSP customers?
  - id: GetDisasterRecoveryFailoverActivityReportDataRequest
    intent: View DR failover activity for MSP customers
    question: Which disaster recovery failover jobs have completed for my MSP customers?
  - id: GetEWRestoreActivityReportDataRequest
    intent: View restore activity for MSP customers
    question: What restore operations have been performed across my MSP customers?
  phrasing_ops: 8
  slug: druva-enterprise-workloads-reports-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: Environments specific API functions
  name: Druva Environments API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdEnvironments
    intent: List environments in an account
    question: Which environments are set up in my CloudRanger account?
  - id: deleteOrganizationsByOrganizationIdAccountsByAccountIdEnvironmentsByEnvironmentId
    intent: Delete an environment
    question: How do I remove an environment I no longer use?
  - id: putOrganizationsByOrganizationIdAccountsByAccountIdEnvironmentsByEnvironmentId
    intent: Update an environment
    question: How do I rename an existing environment?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdEnvironmentsByEnvironmentIdClone
    intent: Clone an environment
    question: How do I make a copy of an environment?
  - id: putOrganizationsByOrganizationIdAccountsByAccountIdEnvironmentsByEnvironmentIdClonesByCloneId
    intent: Update a cloned environment
    question: How do I change the schedule of a cloned environment?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdEnvironmentsByEnvironmentIdCloudformationtemplates
    intent: List an environment's CloudFormation templates
    question: Where can I download the CloudFormation templates for an environment?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdEnvironmentsByEnvironmentIdComponents
    intent: List components of an environment
    question: What components make up a given environment?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdEnvironmentsByEnvironmentIdDownload
    intent: Download an environment's CloudFormation template
    question: How do I download the CloudFormation template for an environment?
  phrasing_ops: 18
  slug: druva-environments-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get information about the events generated in Druva inSync.
  name: Druva Event Management API
  phrasing_intents:
  - id: getEventmanagementV2Events
    intent: List inSync events
    question: What events have been generated in inSync?
  phrasing_ops: 1
  slug: druva-event-management-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get events for MSP and Customer.
  name: Druva Events API
  phrasing_intents:
  - id: GetCustomerEvents
    intent: List a customer's events
    question: What events has a particular customer generated?
  - id: GetMSPEvents
    intent: List events at the MSP level
    question: What events have been generated across all customers at the MSP level?
  - id: ListEventsRequest
    intent: List Druva events by product, type or severity
    question: Can I pull the events for a given Druva product or feature?
  phrasing_ops: 3
  slug: druva-events-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Quickly find backed-up files and emails of end-users using metadata attributes.
  name: Druva Federated Search API
  phrasing_intents:
  - id: getSearchMdsV1UserFiles
    intent: Find backed-up files by SHA1 checksum
    question: How do I find a backed-up file when I only have its SHA1 checksum?
  - id: getSearchMdsV1UserEmails
    intent: Find backed-up emails by attachment SHA1
    question: How do I find an email that contains a file with a given SHA1 checksum?
  phrasing_ops: 2
  slug: druva-federated-search-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The File Server API from Druva — 13 operation(s) for file server.
  name: Druva File Server API
  phrasing_intents:
  - id: FSGetBackupsetsRequest
    intent: List backup sets for Windows/Linux servers
    question: Which backup sets are protecting my Windows or Linux servers?
  - id: FSGetContentRulesRequest
    intent: List content rules for Windows/Linux servers
    question: What content rules are applied to my Windows and Linux servers?
  - id: FSGetAllJobsReportRequest
    intent: List all jobs for Windows/Linux servers
    question: What backup, restore and log request jobs have run on my Windows and Linux servers?
  - id: FSGetBackupJobReportRequest
    intent: Report backup jobs for file servers
    question: How do I get the backup job report for my Windows and Linux servers?
  - id: FSGetRestoreJobReportRequest
    intent: List restore jobs for Windows/Linux servers
    question: Which restore jobs have been run on my Windows and Linux servers?
  - id: FSGetUploadLogJobReportRequest
    intent: List upload log jobs for Windows/Linux servers
    question: What upload log jobs have run on my Windows and Linux servers?
  - id: FSGetPoliciesRequest
    intent: List policies for Windows/Linux servers
    question: What backup policies are applied to my Windows and Linux servers?
  - id: FSListFileServerRequest
    intent: List Windows and Linux file servers
    question: Which Windows and Linux servers are registered in our file server backup?
  phrasing_ops: 13
  slug: druva-file-server-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: File Level Search specific API functions
  name: Druva File Level Search API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdFilelevelsearchBackupsByBackupIdFileTree
    intent: Get the file tree of a file search backup
    question: How do I see the folder structure of a file search backup?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdFilelevelsearchDownloadFiles
    intent: Request a file download from file search
    question: How do I download files found by file level search?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdFilelevelsearchIndexes
    intent: Query file search indexes
    question: How do I search file search indexes for files modified in a date range?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdFilelevelsearchNetworksettings
    intent: Get file search network settings
    question: What network settings does file level search use for an account?
  - id: putOrganizationsByOrganizationIdAccountsByAccountIdFilelevelsearchNetworksettingsByRegion
    intent: Update file search network settings for a region
    question: How do I change the subnet file search uses in a region?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdFilelevelsearchSearches
    intent: Start a file level search
    question: How do I start a file level search for files modified after a date?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdFilelevelsearchSearchesBySearchId
    intent: Poll a file level search
    question: Has my file level search finished yet?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdFilelevelsearchSearchesBySearchIdFiles
    intent: Get files from a file level search
    question: How do I get the files returned by a file level search?
  phrasing_ops: 8
  slug: druva-filelevelsearch-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get MSP Google Workspace reports data.
  name: Druva Google Workspace Reports API
  phrasing_intents:
  - id: GetGoogleUserRestoreActivityReportDataRequest
    intent: View user restore job activity
    question: How do I see the status of all restore jobs for user workloads?
  - id: GetGoogleSharedDriveRestoreActivityReportDataRequest
    intent: View shared drive restore activity
    question: What restore jobs have been run on Google Shared Drives?
  - id: GetGooglePreservedUsersDataSourcesReportDataRequest
    intent: View preserved users and their workloads
    question: Which users are preserved across SaaS apps and how much storage do they consume?
  - id: GetGoogleStorageConsumptionReportDataRequest
    intent: View user workload storage consumption
    question: How much storage are user workloads consuming?
  - id: GetGoogleSharedDriveBackupActivityReportDataRequest
    intent: View shared drive backup activity
    question: What backup jobs have been run on Google Shared Drives?
  - id: GetGoogleUserProvisioningReportDataRequest
    intent: View provisioned users in Google Workspace
    question: Which users have been provisioned into Google Workspace?
  - id: GetGoogleUserLastBackupStatusReportDataRequest
    intent: View last backup status for users
    question: When was each user's last backup job run?
  - id: GetGoogleUserCountAndStatusReportDataRequest
    intent: View user counts and status over time
    question: How many users were added, preserved or deleted each week?
  phrasing_ops: 11
  slug: druva-google-workspace-reports-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The Hyper-V API from Druva — 8 operation(s) for hyper-v.
  name: Druva Hyper V API
  phrasing_intents:
  - id: HVGetBackupSetReportRequest
    intent: List Hyper-V backup sets
    question: Which backup sets are protected for my Hyper-V hosts?
  - id: HVGetFLRProxyReportRequest
    intent: List Hyper-V FLR proxies
    question: Which file-level restore proxies are deployed on my Hyper-V hosts?
  - id: HVGetHostReportRequest
    intent: List Hyper-V host proxies
    question: What host proxies are protecting my Hyper-V hosts?
  - id: HVGetAllJobsReportRequest
    intent: List all Hyper-V jobs
    question: What backup, restore and log request jobs have run on my Hyper-V hosts?
  - id: HVGetBackupJobReportRequest
    intent: List Hyper-V backup jobs
    question: Which backup jobs have run on my Hyper-V hosts?
  - id: HVGetRestoreJobReportRequest
    intent: List Hyper-V restore jobs
    question: Which Hyper-V restores succeeded or failed?
  - id: HVGetUploadLogJobReportRequest
    intent: List Hyper-V upload log jobs
    question: Which upload log jobs have run on my Hyper-V hosts?
  - id: HVGetBackupPoliciesReportRequest
    intent: List Hyper-V backup policies
    question: What backup policies are configured for my Hyper-V hosts?
  phrasing_ops: 8
  slug: druva-hyper-v-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: Jobs in your CloudRanger Account
  name: Druva Jobs API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdJobCount
    intent: Count jobs running in an account
    question: How many jobs are currently running in a CloudRanger account?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdJobs
    intent: List jobs in an account
    question: What jobs are running in a CloudRanger account?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdJobsByJobId
    intent: Get one job
    question: How do I see the details of a single job?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdJobsByJobIdRetry
    intent: Retry a failed job
    question: How do I retry a job that failed?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdJobsByJobIdTasks
    intent: List tasks of a job
    question: Which tasks make up a job?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdJobsByJobIdTasksByTaskId
    intent: Get one task of a job
    question: How do I see the details of one task in a job?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdJobsByJobIdTasksByTaskIdStepsByStepIdRetry
    intent: Retry a failed step in a task
    question: How do I retry just one step of a task?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdJobsTagsByTagKey
    intent: Get a job tag
    question: What tag key is set on a job?
  phrasing_ops: 8
  slug: druva-jobs-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get information about the legal hold policies, manage users on legal hold and new APIs for eDiscovery Download Client.
  name: Druva Legal Hold API
  phrasing_intents:
  - id: getLegalholdsV3Policies
    intent: List legal hold policies (v3)
    question: Which legal hold policies are configured in inSync?
  - id: postLegalholdsV3Policies
    intent: Create a legal hold policy (v3)
    question: How do I create a legal hold policy in inSync?
  - id: getLegalholdsV3PoliciesByPolicyId
    intent: Get a legal hold policy (v3)
    question: What are the details of one v3 legal hold policy?
  - id: deleteLegalholdsV3PoliciesByPolicyId
    intent: Delete a legal hold policy (v3)
    question: How do I delete a v3 legal hold policy?
  - id: postLegalholdsV3PoliciesByPolicyIdUsers
    intent: Add or remove users from a legal hold (v3)
    question: How do I add custodians to a v3 legal hold policy?
  - id: getLegalholdsV3PoliciesByPolicyIdUsers
    intent: List users on a legal hold (v3)
    question: Who are the custodians on a v3 legal hold policy?
  - id: postLegalholdsV3UsersPolicies
    intent: List legal hold policies for a user (v3)
    question: Which legal hold policies is a user on?
  - id: PoliciesGet
    intent: List legal hold policies (v4)
    question: Which legal hold policies exist in inSync?
  phrasing_ops: 20
  slug: druva-legal-hold-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get MSP Microsoft 365 reports data.
  name: Druva Microsoft 365 Reports API
  phrasing_intents:
  - id: GetM365GroupsRestoreActivityReportDataRequest
    intent: Report restore activity for Groups
    question: How do I see daily restore trends for Microsoft 365 Groups?
  - id: GetM365TeamsRestoreActivityReportDataRequest
    intent: Report restore activity for Teams
    question: How do I see daily restore trends for Teams?
  - id: GetM365PFRestoreActivityReportDataRequest
    intent: Report restore activity for Public Folders
    question: How do I see daily restore trends for Public Folders?
  - id: GetM365SharePointRestoreActivityReportDataRequest
    intent: Report restore activity for SharePoint
    question: How do I see daily restore trends for SharePoint sites?
  - id: GetM365UserRestoreActivityReportDataRequest
    intent: Report restore activity for user workloads
    question: How do I see the status of all user restore jobs?
  - id: GetM365SharePointBackupActivityReportDataRequest
    intent: Report backup activity for SharePoint
    question: How do I see daily backup trends for SharePoint sites?
  - id: GetM365TeamsBackupActivityReportDataRequest
    intent: Report backup activity for Teams
    question: How do I see daily backup trends for Teams?
  - id: GetM365GroupsDiscoveryReportDataRequest
    intent: Report backup and storage for Groups
    question: How much storage are active and disabled Groups using?
  phrasing_ops: 20
  slug: druva-microsoft-365-reports-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The NAS API from Druva — 18 operation(s) for nas.
  name: Druva NAS API
  phrasing_intents:
  - id: ListSnapshots
    intent: List snapshots of a backup set
    question: What snapshots exist for a NAS backup set?
  - id: NASGetBackupsetsRequest
    intent: List NAS backup sets
    question: Which NAS hosts are being backed up?
  - id: NASGetContentRulesRequest
    intent: List NAS content rules
    question: What content rules are configured for NAS devices?
  - id: NASListHostRequest
    intent: List NAS hosts
    question: Which NAS hosts are configured?
  - id: NASGetAllJobsReportRequest
    intent: List all NAS jobs
    question: What backup, restore and log request jobs have run on NAS hosts?
  - id: NASGetBackupJobReportRequest
    intent: List NAS backup jobs
    question: Which backup jobs have run on NAS hosts?
  - id: NASGetRestoreJobReportRequest
    intent: List NAS restore jobs
    question: Which restore jobs have run on NAS hosts?
  - id: NASGetUploadLogJobReportRequest
    intent: List NAS upload log jobs
    question: Which upload log jobs have run on NAS hosts?
  phrasing_ops: 18
  slug: druva-nas-api
- baseURL: https://govapis.druva.com
  baseurl_source: contract
  description: The New Endpoint API from Druva — 1 operation(s) for new endpoint.
  name: Druva New Endpoint API
  phrasing_intents:
  - id: get_new-endpoint
    intent: Get the new endpoint
    question: What does the new endpoint return?
  phrasing_ops: 1
  slug: druva-new-endpoint-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: The Onboarding API from Druva — 2 operation(s) for onboarding.
  name: Druva Onboarding API
  phrasing_intents:
  - id: postOrganizationsByOrganizationIdOnboarding
    intent: Initialize an AWS account for CloudRanger
    question: How do I start onboarding an AWS account into CloudRanger?
  - id: putOrganizationsByOrganizationIdOnboarding
    intent: Update an AWS account's initialization
    question: How do I change the AWS account ID on an initialization I already started?
  - id: postOrganizationsByOrganizationIdOnboardingByStackId
    intent: Finalize an AWS account's onboarding
    question: How do I finish onboarding an AWS account once the CloudFormation stack is created?
  phrasing_ops: 3
  slug: druva-onboarding-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The OracleDTC API from Druva — 12 operation(s) for oracledtc.
  name: Druva Oracle DTC API
  phrasing_intents:
  - id: ListDatabaseRequest
    intent: List Oracle databases in an organization
    question: Which Oracle databases are registered in my organization?
  - id: ListServerRequest
    intent: List Oracle servers in an organization
    question: What Oracle servers are registered in my organization?
  - id: ListPolicyRequest
    intent: List Oracle backup policies
    question: Which backup policies are configured for my Oracle databases?
  - id: ListBackupsetReportRequest
    intent: List backup sets
    question: Which backup sets exist for my databases?
  - id: OracleSBTGetAllJobsReportRequest
    intent: List all backup, restore and log jobs
    question: What backup, restore and log jobs have run in my organization?
  - id: OracleSBTGetBackupJobReportRequest
    intent: List backup jobs
    question: Which backup jobs have run for my databases?
  - id: OracleSBTGetRestoreJobReportRequest
    intent: List restore jobs
    question: Which databases have been restored in my organization?
  - id: OracleSBTGetUploadLogJobReportRequest
    intent: List upload log jobs
    question: Which upload log jobs have run for my databases?
  phrasing_ops: 12
  slug: druva-oracledtc-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: Your CloudRanger Organization and how to authenticate API Calls
  name: Druva Organization API
  phrasing_intents:
  - id: getOrganizations
    intent: List organizations
    question: Which organizations exist in my CloudRanger account?
  - id: putOrganizationsByOrganizationId
    intent: Update an organization's details
    question: How do I rename an organization or change its avatar?
  - id: getOrganizationsByOrganizationIdAccessibleAccountsByAccessType
    intent: List accounts with a given access level
    question: Which accounts in my organization have read or write access?
  - id: postOrganizationsByOrganizationIdAwsConnectionTest
    intent: Test an AWS assume-role connection
    question: How do I verify that my organization's AWS assume role connection works?
  - id: postOrganizationsByOrganizationIdCredential
    intent: Generate a CloudFormation template for an organization
    question: How do I generate a CloudFormation template for an organization account?
  - id: getOrganizationsByOrganizationIdMembers
    intent: List members of an organization
    question: Who are the members of a given organization?
  - id: postOrganizationsByOrganizationIdMembers
    intent: Add members to an organization
    question: How do I invite a new user to an organization?
  - id: deleteOrganizationsByOrganizationIdMembersByMemberId
    intent: Remove a member from an organization
    question: How do I remove a user from an organization?
  phrasing_ops: 11
  slug: druva-organization-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The PBS API from Druva — 6 operation(s) for pbs.
  name: Druva PBS API
  phrasing_intents:
  - id: PBSGetBackupsetsRequest
    intent: List backup sets for Phoenix Backup Stores
    question: Which backup sets exist in our Phoenix Backup Stores?
  - id: PBSListBackupstoreRequest
    intent: List backup stores
    question: What backup stores are available in my organization?
  - id: PBSGetAllJobsReportRequest
    intent: List all backup store jobs
    question: What backup, restore and log request jobs have run on my backup stores?
  - id: PBSGetBackupJobReportRequest
    intent: List backup jobs
    question: What backup jobs have run on our Phoenix Backup Stores?
  - id: PBSGetRestoreJobReportRequest
    intent: List restore jobs
    question: What file restores have been run on our Phoenix Backup Stores?
  - id: PBSGetUploadLogJobReportRequest
    intent: List upload logs jobs
    question: What log upload jobs have been run on our Phoenix Backup Stores?
  phrasing_ops: 6
  slug: druva-pbs-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get information about the profiles configured in Druva inSync.
  name: Druva Profile Management API
  phrasing_intents:
  - id: getProfilemanagementV1Profiles
    intent: List inSync profiles
    question: Which backup profiles are configured in my inSync tenant?
  - id: getProfilemanagementV1ProfilesByProfileID
    intent: Get an inSync profile
    question: How do I view the configuration of one inSync profile?
  phrasing_ops: 2
  slug: druva-profile-management-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get and manage quota configurations and warning thresholds.
  name: Druva Quota API
  phrasing_intents:
  - id: ListQuotaConfigRequestForDoc
    intent: List quota configurations for customers
    question: Which customers have quota configurations set in my Druva MSP tenant?
  - id: SaveQuotaConfigRequestForDoc
    intent: Set quota configurations for a customer product
    question: How do I set a storage quota for a customer's Enterprise Workloads?
  - id: GetWarningThresholdRequestForDoc
    intent: Get the MSP quota warning threshold
    question: What percentage triggers a quota warning across my MSP customers?
  - id: SetWarningThresholdRequestForDoc
    intent: Set or clear the MSP quota warning threshold
    question: How do I raise the quota warning threshold for my MSP?
  phrasing_ops: 4
  slug: druva-quota-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: List of APIs to get information and perform operations on ransomware affected resources managed in Druva Cloud.
  name: Druva Ransomware Recovery API
  phrasing_intents:
  - id: getRansomwarerecoveryV1SearchResource
    intent: Search for infected devices
    question: How do I find a device that was infected by ransomware?
  - id: postRansomwarerecoveryV1QuarantinerangesResourceByResourceID
    intent: Quarantine snapshots on a resource
    question: How do I quarantine all snapshots on a device after ransomware?
  - id: getRansomwarerecoveryV1Quarantineranges
    intent: List quarantined snapshot ranges
    question: Which resources have quarantined snapshots?
  - id: getRansomwarerecoveryV1QuarantinerangesResourceByResourceIDRangeByRangeID
    intent: Get a quarantined snapshot range
    question: What dates cover a specific quarantine range on a resource?
  - id: putRansomwarerecoveryV1QuarantinerangesResourceByResourceIDRangeByRangeID
    intent: Update a quarantined snapshot range
    question: Can I extend the end date of an existing quarantine range?
  - id: deleteRansomwarerecoveryV1QuarantinerangesResourceByResourceIDRangeByRangeID
    intent: Delete a quarantined snapshot range
    question: What happens to snapshots when I delete a quarantine range?
  - id: getRansomwarerecoveryV1SnapshotsResourceByResourceIDRangeByRangeID
    intent: List quarantined snapshots between two ranges
    question: Which snapshots are quarantined on a resource within a given range?
  - id: deleteRansomwarerecoveryV1SnapshotsResourceByResourceIDRangeByRangeIDSnapshotBySnapshotID
    intent: Delete an infected snapshot
    question: How do I delete one infected snapshot from a quarantined range?
  phrasing_ops: 13
  slug: druva-ransomware-recovery-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: List of APIs to get information of Events of Realize product in Druva Cloud.
  name: Druva Realize Events API
  phrasing_intents:
  - id: ListEvents
    intent: List all Realize events
    question: What events has Realize generated across my tenant?
  - id: ListEventsByTracker
    intent: List events for a tracker
    question: How do I see the events a specific tracker ID has generated?
  phrasing_ops: 2
  slug: druva-realize-events-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: The Reports API from Druva — 12 operation(s) for reports.
  name: Druva Reports API
  phrasing_intents:
  - id: postOrganizationsByOrganizationIdReports
    intent: Generate a CloudRanger report
    question: How do I generate a CloudRanger report for my organization?
  - id: getOrganizationsByOrganizationIdReportsByReportId
    intent: Check a CloudRanger report's status
    question: Has my CloudRanger report finished generating?
  - id: getOrganizationsByOrganizationIdReportsByReportIdDownload
    intent: Get a CloudRanger report download link
    question: How do I download a finished CloudRanger report?
  - id: GetMspCommitAndBalanceReport
    intent: Get an MSP commit and balance report
    question: How much of my MSP commitment is left and how much have I used?
  - id: GetGlobalUsageReport
    intent: Get the deprecated v2 global usage report
    question: Is there an older v2 API that still returns global usage across all customers?
  - id: GetTenantConsumptionV2ItemizedV2
    intent: Get the deprecated v2 tenant consumption report
    question: Is there an older v2 API that still returns daily tenant consumption?
  - id: GetTenantQuotaV2ItemizedV2
    intent: Get the deprecated v2 tenant quota report
    question: Is there an older v2 API that still returns daily tenant quota usage?
  - id: GetGlobalUsageReportV3
    intent: Get the v3 global usage report
    question: How do I get daily consumption usage across all customers and products?
  phrasing_ops: 12
  slug: druva-reports-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: Resource specific API functions
  name: Druva Resources API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdResources
    intent: List resources in an account
    question: Which EC2 instances in my CloudRanger account have backup policies?
  - id: putOrganizationsByOrganizationIdAccountsByAccountIdResourcesByResourceId
    intent: Update a resource
    question: How do I change the settings of a single resource?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdResourcesByResourceIdBackup
    intent: Back up a resource
    question: How do I trigger a backup of one EC2 instance?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdResourcesByResourceIdPolicies
    intent: Get a resource's backup policies
    question: Which backup policies apply to a given resource?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdResourcesByResourceIdSchedules
    intent: Get a resource's backup schedules
    question: What backup schedules are set on a resource?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdResourcesByResourceIdScripts
    intent: Get a resource's scripts
    question: Which pre- and post-backup scripts run on a resource?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdRulesResources
    intent: Find resources matching rules
    question: Which resources in my account match a set of rules?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdRulesResourcesCount
    intent: Count resources matching backup rules
    question: How many resources are covered by a CloudRanger backup rule?
  phrasing_ops: 10
  slug: druva-resources-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The Restore OneDrive/Exchange Online data API from Druva — 4 operation(s) for restore onedrive/exchange online data.
  name: Druva Restore OneDrive/Exchange Online data API
  phrasing_intents:
  - id: getUserList
    intent: List users in the user management profile
    question: Which users are managed under a given user management profile?
  - id: getDeviceList
    intent: List protected SaaS cloud apps
    question: Which cloud apps are protected by inSync?
  - id: getRestorePoints
    intent: List OneDrive or Exchange Online restore points
    question: What restore points exist for a user's OneDrive or Exchange Online account?
  - id: restore
    intent: Restore a OneDrive or Exchange Online mailbox
    question: How do I restore a deleted OneDrive folder to a new account?
  phrasing_ops: 4
  slug: druva-restore-onedrive-exchange-online-data-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: List of APIs to get information and perform operations of Restore scans on the resources managed in Druva Cloud.
  name: Druva Restore scans API
  phrasing_intents:
  - id: getRwcV1Settings
    intent: Get Restore scans settings
    question: What are the current settings for Restore scans?
  - id: putRwcV1Settings
    intent: Update Restore scans settings
    question: How do I turn on antivirus scanning for restore scans?
  - id: getRwcscanmasterV1Jobs
    intent: List Restore scans jobs
    question: Which Restore scans jobs are currently running?
  - id: getRwcscanmasterV1JobsByJobID
    intent: Get a Restore scans job
    question: What are the details of one Restore scans job?
  - id: getRwcscanmasterV1JobsByJobIDReport
    intent: Get affected and skipped files from a scan
    question: Which files were affected or skipped in a Restore scans job?
  - id: getRwcscanmasterV1JobsCount
    intent: Count Restore scans jobs
    question: How many Restore scans jobs have run in a given period?
  phrasing_ops: 6
  slug: druva-restore-scans-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The Restore SharePoint Online data API from Druva — 3 operation(s) for restore sharepoint online data.
  name: Druva Restore SharePoint Online data API
  phrasing_intents:
  - id: getSites
    intent: List SharePoint site collections
    question: Which SharePoint site collections are protected by Druva?
  - id: getInsyncSharepointmasterV2SiteCollectionsBySiteCollectionIdRestorePoints
    intent: List restore points for a SharePoint site
    question: What restore points exist for a protected SharePoint site?
  - id: restorePoints
    intent: Restore a SharePoint site
    question: How do I restore a SharePoint site to a new site collection?
  phrasing_ops: 3
  slug: druva-restore-sharepoint-online-data-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: Restores in your CloudRanger Account
  name: Druva Restores API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdRestores
    intent: List restores on an account
    question: What restores have been run on a CloudRanger account?
  - id: deleteOrganizationsByOrganizationIdAccountsByAccountIdRestoresByRestoreId
    intent: Delete a restore
    question: Can I delete a restore job I no longer need?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdRestoresByRestoreId
    intent: Get one restore
    question: How do I check the status of a single restore?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdRestoresByRestoreIdDownload
    intent: Download a restore
    question: How do I download the files from a restore?
  phrasing_ops: 4
  slug: druva-restores-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get MSP Salesforce reports data.
  name: Druva Salesforce Reports API
  phrasing_intents:
  - id: GetSfdcBackupActivityReportDataRequest
    intent: View Salesforce backup activity
    question: How do I see the backup status of my Salesforce instances?
  - id: GetSfdcDataRestoreActivityReportDataRequest
    intent: View Salesforce data restore jobs
    question: Which restore jobs have run on my Salesforce instances?
  - id: GetSfdcArchivalActivityReportDataRequest
    intent: View Salesforce archival activity
    question: How do I see the archival status of my Salesforce data?
  - id: GetSfdcArchivalRestoreActivityReportDataRequest
    intent: View Salesforce archival restore activity
    question: Which Salesforce backups have been restored under my MSP account?
  - id: GetSfdcSandboxSeedingActivityReportDataRequest
    intent: View Salesforce sandbox seeding
    question: How do I see sandbox seeding and data copy activity for my Salesforce instances?
  phrasing_ops: 5
  slug: druva-salesforce-reports-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: Schedules in your CloudRanger Account
  name: Druva Schedules API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdSchedules
    intent: List schedules for an account
    question: What schedules are configured for one of my CloudRanger accounts?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdSchedules
    intent: Create schedules for an account
    question: How do I create new schedules for an account?
  - id: putOrganizationsByOrganizationIdAccountsByAccountIdSchedulesByScheduleId
    intent: Update a schedule
    question: Can I rename or deactivate an existing schedule?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdSchedulesByScheduleIdScale
    intent: Add an up point to an ASG schedule
    question: How do I add an up point to an Auto Scaling group schedule?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdSchedulesByScheduleIdServers
    intent: List servers managed by a schedule
    question: Which servers does a given schedule manage?
  - id: deleteOrganizationsByOrganizationIdAccountsByAccountIdSchedulesByScheduleIdServersByServerId
    intent: Remove a server from a schedule
    question: How do I stop a schedule from managing a specific server?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdSchedulesByScheduleIdStart
    intent: Start a schedule
    question: How do I start a schedule immediately?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdSchedulesByScheduleIdStop
    intent: Stop a schedule
    question: How do I stop a schedule early?
  phrasing_ops: 14
  slug: druva-schedules-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: The Scripts API from Druva — 7 operation(s) for scripts.
  name: Druva Scripts API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdScripts
    intent: List imported scripts
    question: Which scripts have been imported into my organization?
  - id: putOrganizationsByOrganizationIdScriptsByScriptId
    intent: Use a script's latest version
    question: How do I make a script use its latest version?
  - id: postOrganizationsByOrganizationIdScriptsByScriptIdRules
    intent: Create a script rule
    question: How do I run a script on specific resources?
  - id: putOrganizationsByOrganizationIdScriptsByScriptIdRulesByRuleId
    intent: Update a script rule
    question: How do I change which resources a script rule applies to?
  - id: getOrganizationsByOrganizationIdScriptsTagsKeys
    intent: List script tag keys
    question: What tag keys are used on scripts in my organization?
  - id: getOrganizationsByOrganizationIdScriptsTagsKeysByKeyValues
    intent: List values for a script tag key
    question: What values are used for a script tag key?
  - id: getOrganizationsByOrganizationIdScriptscache
    intent: List scripts available for import
    question: Which scripts in my AWS accounts can I import?
  phrasing_ops: 7
  slug: druva-scripts-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists of APIs to get information and perform operations on Sensitive Data Governance.
  name: Druva Sensitive Data Governance API
  phrasing_intents:
  - id: getSdgV1Datatypes
    intent: List sensitive data types
    question: Which data types are available for sensitive data governance?
  - id: getSdgV1PolicyTemplates
    intent: List sensitive data policy templates
    question: What policy templates are available for sensitive data governance?
  - id: getSdgV1Policies
    intent: List configured sensitive data policies
    question: Which sensitive data governance policies are configured?
  - id: getSdgV1WhitelistKeywords
    intent: List whitelisted keywords
    question: Which keywords are on the sensitive data whitelist?
  - id: getSdgV1Settings
    intent: Get sensitive data governance settings
    question: What are the sensitive data governance settings for my tenant?
  - id: getSdgV1FileViolations
    intent: List file sensitive data violations
    question: Which files contain sensitive data that violate a policy?
  - id: getSdgV1EmailViolations
    intent: List email sensitive data violations
    question: Which emails contain sensitive data that violate a policy?
  phrasing_ops: 7
  slug: druva-sensitive-data-governance-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: Servers in your CloudRanger Account
  name: Druva Servers API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdServers
    intent: List servers in an account
    question: Which servers are attached to my CloudRanger account?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdServers
    intent: Attach a server to an account
    question: How do I attach a new server to a CloudRanger account?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdServersConfigured
    intent: List servers configured for a CloudRanger account
    question: Which servers are configured in my CloudRanger account?
  - id: putOrganizationsByOrganizationIdAccountsByAccountIdServersByServerId
    intent: Update a server's details
    question: How do I change the instance type or name of a server?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdServersByServerIdBackup
    intent: Back up a server
    question: How do I take a backup of a specific server?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdServersByServerIdPolicies
    intent: List policies attached to a server
    question: Which backup policies are attached to a server?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdServersByServerIdSchedules
    intent: List schedules for a server
    question: Which backup schedules are attached to a server?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdServersByServerIdStart
    intent: Start a server
    question: How do I start a stopped server?
  phrasing_ops: 25
  slug: druva-servers-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get MSP Service Monitoring reports data.
  name: Druva Service Monitoring Reports API
  phrasing_intents:
  - id: GetMSPServiceMonitoringDataProtectionViolationsReport
    intent: List data protection rule violations
    question: Which of my customers are violating data protection rules?
  - id: GetMSPServiceMonitoringDataProtectionCustomerCoverageReport
    intent: Report data protection coverage per customer
    question: How many of my customers are covered by data protection rules?
  - id: GetMSPServiceMonitoringQuotaManagementReport
    intent: View quota limits and increments
    question: What quota limits and increment settings are configured per customer and product?
  - id: GetMSPServiceMonitoringQuotaViolationsReport
    intent: List quota violations
    question: Which customers are exceeding their quota limits?
  phrasing_ops: 4
  slug: druva-service-monitoring-reports-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get information about service plans managed.
  name: Druva Service Plans API
  phrasing_intents:
  - id: ListServicePlansV3
    intent: List service plans
    question: Which service plans are configured in my Druva MSP account?
  - id: GetServicePlanV3
    intent: Get a service plan
    question: What are the details of a specific service plan?
  phrasing_ops: 2
  slug: druva-service-plans-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The SQLServer API from Druva — 15 operation(s) for sqlserver.
  name: Druva SQL Server API
  phrasing_intents:
  - id: SQLListSQLAvailabilityGroupRequest
    intent: List SQL Server availability groups
    question: Which availability groups are configured for my SQL Server backup sets?
  - id: SQLGetBackupsetsRequest
    intent: List SQL Server backup sets
    question: What backup sets exist for my SQL Server resources?
  - id: SQLListSQLInstancesRequest
    intent: List SQL Server instances
    question: Which SQL Server instances are registered in my organization?
  - id: SQLGetAllJobsReportRequest
    intent: List all SQL Server jobs
    question: What backup, restore and defreeze jobs have run on my SQL Server?
  - id: SQLGetBackupJobReportRequest
    intent: List SQL Server backup jobs
    question: Which SQL backup jobs have succeeded or failed?
  - id: SQLGetDefreezeJobReportRequest
    intent: List SQL Server defreeze jobs
    question: What defreeze jobs have run on my SQL Server?
  - id: SQLGetRestoreJobReportRequest
    intent: List SQL Server restore jobs
    question: Which SQL restore jobs have run, and on which destination server?
  - id: SQLGetUploadLogJobReportRequest
    intent: List SQL Server upload logs jobs
    question: What upload logs jobs have run for my SQL Server?
  phrasing_ops: 15
  slug: druva-sqlserver-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The Storage API from Druva — 1 operation(s) for storage.
  name: Druva Storage API
  phrasing_intents:
  - id: GetStorageUsagePerOrganizationRequest
    intent: Get storage usage per organization
    question: How much storage is each organization using, including deduplicated data?
  phrasing_ops: 1
  slug: druva-storage-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get information about the storages and inSync CloudCache Servers configured in Druva inSync.
  name: Druva Storage Management API
  phrasing_intents:
  - id: getStoragemanagementV1Storages
    intent: List all storages
    question: Which storages are configured for my account?
  - id: getStoragemanagementV1StoragesByStorageID
    intent: Get a storage's details
    question: What type and status does a particular storage have?
  - id: getStoragemanagementV1Cloudcaches
    intent: List CloudCache Servers
    question: Which CloudCache Servers are configured?
  - id: getStoragemanagementV1CloudcachesByCloudCacheID
    intent: Get a CloudCache Server's details
    question: What is the status of a particular CloudCache Server?
  phrasing_ops: 4
  slug: druva-storage-management-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get information about Storage Regions.
  name: Druva Storage Regions API
  phrasing_intents:
  - id: GetStorageRegions
    intent: List storage regions assigned to MSPs
    question: Which storage regions are assigned to my managed service provider?
  phrasing_ops: 1
  slug: druva-storage-regions-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: Task specific API functions
  name: Druva Tasks API
  phrasing_intents:
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdTasksByTaskIdStop
    intent: Stop a task in an account
    question: How do I stop a running task for a specific account?
  - id: getOrganizationsByOrganizationIdTasks
    intent: List tasks in an organization
    question: Which tasks are defined for my organization?
  - id: getOrganizationsByOrganizationIdTasksByTaskId
    intent: Get a task in an organization
    question: What are the details of a task in my organization?
  - id: postOrganizationsByOrganizationIdTasksByTaskIdStop
    intent: Stop a task in an organization
    question: How do I stop a task running at the organization level?
  - id: GetTask
    intent: Get an MSP task's status
    question: What is the current status of a task in my MSP account?
  phrasing_ops: 5
  slug: druva-tasks-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get information and perform operations on tenants managed.
  name: Druva Tenants API
  phrasing_intents:
  - id: CreateTenantV3
    intent: Create a new tenant for a customer
    question: How do I create a tenant for a customer in my MSP account?
  - id: GetTenantsV3
    intent: List tenants across customers
    question: Which tenants exist across all my customers?
  - id: SuspendTenant
    intent: Suspend a customer's tenant
    question: How do I suspend a customer's tenant so they lose console access?
  - id: UnsuspendTenant
    intent: Unsuspend a customer's tenant
    question: How do I restore a suspended customer's tenant?
  - id: GetTenantV3
    intent: Get a customer's tenant details
    question: What are the details of one tenant for a customer?
  - id: PatchTenant
    intent: Update an existing tenant
    question: How do I change the license expiry date of an existing tenant?
  phrasing_ops: 6
  slug: druva-tenants-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: List of APIs to get information and perform operations on the resources managed in Druva Cloud for threat hunt.
  name: Druva Threat Hunting API
  phrasing_intents:
  - id: postThreathuntingV1SearchBackupset
    intent: Search resources for threat hunting
    question: How do I find VMware resources for a threat hunt?
  - id: postThreathuntingV1Threathunts
    intent: Create a threat hunt
    question: How do I create a threat hunt for suspicious file hashes?
  - id: getThreathuntingV1Threathunts
    intent: List threat hunts
    question: Which threat hunts have I run?
  - id: putThreathuntingV1ThreathuntsByThreatHuntIDCancel
    intent: Cancel a threat hunt
    question: How do I stop a threat hunt that is still running?
  - id: deleteThreathuntingV1ThreathuntsByThreatHuntID
    intent: Delete a threat hunt
    question: How do I delete a threat hunt I no longer need?
  - id: getThreathuntingV1ThreathuntsByThreatHuntID
    intent: View a threat hunt's configuration
    question: What file hashes and extensions were set on a threat hunt?
  - id: getThreathuntingV1ThreathuntsByThreatHuntIDSummary
    intent: Get a threat hunt's scan summary
    question: What was the overall result of a threat hunt?
  - id: getThreathuntingV1ThreathuntsByThreatHuntIDDevices
    intent: List devices in a threat hunt
    question: Which devices were included in a threat hunt?
  phrasing_ops: 16
  slug: druva-threat-hunting-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: List of APIs to view details and manage IOC Sets in the IOC library.
  name: Druva Threat Intel API
  phrasing_intents:
  - id: ListIocSetRequest
    intent: List indicator of compromise sets
    question: Which IOC sets exist in the threat intelligence library?
  - id: CreateIOCSetRequest
    intent: Create an IOC set
    question: How do I add a new list of indicators of compromise to the library?
  - id: GetIOCsRequest
    intent: List IOCs in IOC sets
    question: Which indicators of compromise are in a particular IOC set?
  - id: IocSetDetailsRequest
    intent: Get details of an IOC set
    question: What IOCs are in a specific IOC set?
  - id: DeleteIocSetRequest
    intent: Delete an IOC set
    question: How do I remove an IOC set and all its indicators?
  - id: UpdateIocSetRequest
    intent: Update an IOC set
    question: Can I rename an existing IOC set or change its description?
  - id: DeleteIocsRequest
    intent: Delete IOCs from an IOC set
    question: How do I remove specific indicators from an IOC set?
  - id: IocLookupRequest
    intent: Check if an IOC exists in any set
    question: Is a given file hash already in any IOC set?
  phrasing_ops: 8
  slug: druva-threat-intel-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: List of APIs that helps to retrieve information and perform operations on Threat Watch. Threat Watch is an automated continuous monitoring feature that scans resources for threats every 8 hours.
  name: Druva Threat Watch API
  phrasing_intents:
  - id: getThreathuntingV1ThreatwatchConfig
    intent: Get Threat Watch auto-quarantine settings
    question: Is auto-quarantine turned on for Threat Watch in my organization?
  - id: putThreathuntingV1ThreatwatchConfig
    intent: Turn Threat Watch auto-quarantine on or off
    question: How do I enable auto-quarantine for Threat Watch?
  - id: getThreathuntingV1ThreatwatchDevices
    intent: List devices impacted by Threat Watch
    question: Which devices have been impacted by Threat Watch matches?
  - id: getThreathuntingV1ThreatwatchDevicesByDeviceID
    intent: Get Threat Watch results for one device
    question: What did Threat Watch find on a specific device?
  - id: getThreathuntingV1ThreatwatchDevicesByDeviceIDStats
    intent: Get statistics for one Threat Watch device
    question: How many snapshots and files were impacted on a device?
  - id: getThreathuntingV1ThreatwatchImpacteddevicesStats
    intent: Get aggregated Threat Watch impact statistics
    question: How many devices and files were impacted by Threat Watch overall?
  - id: getThreathuntingV1ThreatwatchIocs
    intent: List IOC sets and their impact trends
    question: Which Indicators of Compromise sets have Threat Watch found?
  - id: getThreathuntingV1ThreatwatchReportsBySnapshotID
    intent: Download a Threat Watch report for a snapshot
    question: Can I download the Threat Watch report for an impacted snapshot?
  phrasing_ops: 9
  slug: druva-threat-watch-api
- baseURL: https://govapis.druva.com
  baseurl_source: contract
  description: The Token API from Druva — 1 operation(s) for token.
  name: Druva Token API
  phrasing_intents:
  - id: get_token
    intent: Get an OAuth2.0 access token
    question: How do I get an access token for the inSync GovCloud APIs?
  - id: getting-started-with-your-api
    intent: Generate an inSync GovCloud access token
    question: How do I generate an OAuth2.0 access token for the inSync GovCloud APIs?
  phrasing_ops: 2
  slug: druva-token-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: User specific API functions
  name: Druva User API
  phrasing_intents:
  - id: getAuthorize
    intent: Get an authentication token
    question: How do I get a bearer token for the CloudRanger API?
  - id: getMyip
    intent: Get my public IP address
    question: What public IP address is my CloudRanger account using?
  phrasing_ops: 2
  slug: druva-user-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: Lists the APIs to get information and perform operations on users managed in Druva inSync.
  name: Druva User Management API
  phrasing_intents:
  - id: getUsermanagementV1Users
    intent: List users
    question: Which users are in Druva inSync?
  - id: postUsermanagementV1Users
    intent: Create a user
    question: How do I add a new user to inSync?
  - id: getUsermanagementV1UsersByUserID
    intent: Get a user's details
    question: What profile and storage is a user assigned to?
  - id: patchUsermanagementV1UsersByUserID
    intent: Update a user's profile or storage
    question: Can I move an existing user to a different profile?
  - id: deleteUsermanagementV1UsersByUserID
    intent: Delete a user
    question: How do I delete a user and their data?
  - id: postUsermanagementV1UsersByUserIDResetPassword
    intent: Reset a user's password
    question: How do I send a password reset link to a user?
  - id: postUsermanagementV1UsersByUserIDPreserve
    intent: Preserve a user
    question: How do I stop backups for a user without deleting them?
  - id: postUsermanagementV1UsersByUserIDActivate
    intent: Activate a preserved user
    question: How do I reactivate a user I previously preserved?
  phrasing_ops: 9
  slug: druva-user-management-api
- baseURL: https://apis.druva.com
  baseurl_source: declared
  description: The VMware API from Druva — 11 operation(s) for vmware.
  name: Druva V Mware API
  phrasing_intents:
  - id: VMwareGetBackupsetsRequest
    intent: List VMware backup sets
    question: Which backup sets are configured for my VMware workloads?
  - id: VMwareGetBackupProxiesRequest
    intent: List VMware backup proxies
    question: Which backup proxies are registered for my VMware workloads?
  - id: VMwareGetAllJobsInfoRequest
    intent: List all VMware jobs
    question: What VMware backup, restore and log request jobs have run in my organization?
  - id: VMwareGetAllBackupJobsInfoRequest
    intent: List VMware backup jobs
    question: Which VMware backup jobs have run recently?
  - id: VMwareGetAllRestoreJobsInfoRequest
    intent: List VMware restore jobs
    question: Which VMware restore jobs have run in my organization?
  - id: VMwareGetAllUploadLogsJobsInfoRequest
    intent: List VMware upload logs jobs
    question: Which VMware upload logs jobs have run?
  - id: VMwareGetPoliciesRequest
    intent: List VMware backup policies
    question: Which backup policies are configured for my VMware workloads?
  - id: BackupNowRequest
    intent: Run an on-demand VMware backup
    question: How do I trigger a backup of a VMware VM right now?
  phrasing_ops: 11
  slug: druva-vmware-api
- baseURL: https://api.cloudranger.com/202004
  baseurl_source: contract
  description: AWS Volume specific API functions
  name: Druva Volumes API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdVolumes
    intent: List volumes on an account
    question: Which EBS volumes are on a CloudRanger account?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdVolumesByVolumeId
    intent: Get one volume
    question: What are the details of a single volume on an account?
  - id: putOrganizationsByOrganizationIdAccountsByAccountIdVolumesByVolumeId
    intent: Update a volume's tags
    question: Can I change the tags on a volume?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdVolumesIds
    intent: List volume ids on an account
    question: Can I get just the volume ids for an account?
  - id: postOrganizationsByOrganizationIdAccountsByAccountIdVolumesTagsCount
    intent: Count volumes by tag
    question: How many volumes carry a given tag?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdVolumesTagsKeys
    intent: List volume tag keys
    question: What tag keys are used on an account's volumes?
  - id: getOrganizationsByOrganizationIdAccountsByAccountIdVolumesTagsKeysByKeyValues
    intent: List values for a volume tag key
    question: What values are used for a particular volume tag key?
  phrasing_ops: 7
  slug: druva-volumes-api
- baseURL: https://mcp.druva.com/mcp
  baseurl_source: declared
  description: VPC specific API functions
  name: Druva VP Cs API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdSubnets
    intent: List subnets in an organization
    question: Which subnets are in my organization?
  - id: getOrganizationsByOrganizationIdVpcs
    intent: List VPCs in an organization
    question: What VPCs exist in my organization?
  phrasing_ops: 2
  slug: druva-vpcs-api
- baseURL: https://mcp.druva.com/mcp
  baseurl_source: declared
  description: Backup Policies specific API functions
  name: Druva Backup Policies API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdPolicies
    intent: List backup policies
    question: Which backup policies are configured for my organization?
  - id: deleteOrganizationsByOrganizationIdPoliciesByPolicyId
    intent: Delete a backup policy
    question: What happens to backups created by a policy I delete?
  - id: getOrganizationsByOrganizationIdPoliciesByPolicyId
    intent: Get a backup policy
    question: What schedule and rules does one backup policy have?
  - id: putOrganizationsByOrganizationIdPoliciesByPolicyId
    intent: Update a backup policy
    question: Can I change the schedule of an existing backup policy?
  - id: getOrganizationsByOrganizationIdPoliciesByPolicyIdBackupsCount
    intent: Count backups managed by a policy
    question: How many backups does a given policy manage?
  - id: postOrganizationsByOrganizationIdPoliciesByPolicyIdExecute
    intent: Run a backup policy immediately
    question: Can I trigger a backup policy on demand right now?
  - id: postOrganizationsByOrganizationIdPoliciesByPolicyIdImport
    intent: Import backups into a policy
    question: Can I import existing backups into a backup policy?
  - id: postOrganizationsByOrganizationIdPoliciesByPolicyIdRules
    intent: Add a rule to a backup policy
    question: Can I add a rule that backs up only certain accounts or regions?
  phrasing_ops: 13
  slug: druva-backup-policies-api
- baseURL: https://mcp.druva.com/mcp
  baseurl_source: declared
  description: The Notification Settings API from Druva — 1 operation(s) for notification settings.
  name: Druva Notification Settings API
  phrasing_intents:
  - id: putOrganizationsByOrganizationIdNotificationSettings
    intent: Update an organization's notification settings
    question: How do I change the email and SMS notification settings for my organization?
  phrasing_ops: 1
  slug: druva-notification-settings-api
- baseURL: https://mcp.druva.com/mcp
  baseurl_source: declared
  description: The Report Subscriptions API from Druva — 4 operation(s) for report subscriptions.
  name: Druva Report Subscriptions API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdReportsubscriptions
    intent: List report subscriptions
    question: Which report subscriptions exist in my organization?
  - id: putOrganizationsByOrganizationIdReportsubscriptionsBySubscriptionId
    intent: Update a report subscription
    question: How do I change the schedule of an existing report subscription?
  - id: postOrganizationsByOrganizationIdReportsubscriptionsBySubscriptionIdRecipients
    intent: Add a recipient to a report subscription
    question: How do I add an email to an existing report subscription?
  - id: deleteOrganizationsByOrganizationIdReportsubscriptionsBySubscriptionIdRecipientsByEmail
    intent: Remove a recipient from a report subscription
    question: How do I stop a specific email from receiving a report subscription?
  phrasing_ops: 4
  slug: druva-report-subscriptions-api
- baseURL: https://mcp.druva.com/mcp
  baseurl_source: declared
  description: The Report Templates API from Druva — 2 operation(s) for report templates.
  name: Druva Report Templates API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdReporttemplates
    intent: List report templates
    question: Which report templates are available for my organization?
  - id: getOrganizationsByOrganizationIdReporttemplatesByReportTemplateId
    intent: Get a report template
    question: How do I fetch one report template by its ID?
  phrasing_ops: 2
  slug: druva-report-templates-api
artifact_total: 101
common:
- group: other
  href: https://artifacts.apis.io/druva/capabilities/druva-capability-edges.yml
  title: Druva Business Capability Map
  type: CapabilityMap
  url: capabilities/druva-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/druva/scopes/druva-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/druva-scopes.yml
- group: agent
  href: https://artifacts.apis.io/druva/agentic-access/druva-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/druva-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/druva/security/druva-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/druva-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/druva/security/druva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/druva-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/druva/authentication/druva-authentication.yml
  title: ''
  type: Authentication
  url: authentication/druva-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/druva
- group: company
  title: ''
  type: Website
  url: https://www.druva.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.druva.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.druva.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.druva.com/reference
- group: operate
  title: ''
  type: Support
  url: https://support.druva.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/druvainc
- group: build
  title: ''
  type: Integrations
  url: https://www.druva.com/partners/ecosystem/technology-alliance-program
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.druva.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.druva.com/blog
- group: agent
  href: https://artifacts.apis.io/druva/well-known/druva-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/druva-well-known.yml
- group: other
  href: https://artifacts.apis.io/druva/well-known/druva-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/druva-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/druva/mcp/druva-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/druva-mcp.yml
- group: build
  href: https://artifacts.apis.io/druva/mcp/druva-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/druva-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/druva/packages/druva-packages.yml
  title: ''
  type: Packages
  url: packages/druva-packages.yml
- group: agent
  href: https://artifacts.apis.io/druva/llms/druva-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/druva-llms.txt
- group: design
  href: https://artifacts.apis.io/druva/conformance/druva-conformance.yml
  title: ''
  type: Conformance
  url: conformance/druva-conformance.yml
- group: auth
  href: https://artifacts.apis.io/druva/security/druva-trust-center.yml
  title: ''
  type: Compliance
  url: security/druva-trust-center.yml
- group: design
  href: https://artifacts.apis.io/druva/errors/druva-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/druva-problem-types.yml
- group: design
  href: https://artifacts.apis.io/druva/lifecycle/druva-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/druva-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://support.druva.com/s/druvacloudstatus
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.druva.com/docs/migration-process
- group: operate
  href: https://artifacts.apis.io/druva/changelog/druva-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/druva-changelog.yml
- group: design
  href: https://artifacts.apis.io/druva/conventions/druva-conventions.yml
  title: ''
  type: Conventions
  url: conventions/druva-conventions.yml
- group: design
  href: https://artifacts.apis.io/druva/data-model/druva-data-model.yml
  title: ''
  type: DataModel
  url: data-model/druva-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/druva/plans/druva-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/druva-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/druva/rate-limits/druva-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/druva-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/druva/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/druva/finops/druva-finops.yml
  title: ''
  type: FinOps
  url: finops/druva-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.druva.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://login.druva.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.druva.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.druva.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.druva.com/docs/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/druvainc
- group: other
  href: https://artifacts.apis.io/druva/overlays/druva-aws-native-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/druva-aws-native-overlay.yaml
- group: other
  href: https://artifacts.apis.io/druva/overlays/druva-cloudranger-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/druva-cloudranger-overlay.yaml
- group: other
  href: https://artifacts.apis.io/druva/overlays/druva-cyber-resilience-govcloud-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/druva-cyber-resilience-govcloud-overlay.yaml
- group: other
  href: https://artifacts.apis.io/druva/overlays/druva-cyber-resilience-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/druva-cyber-resilience-overlay.yaml
- group: other
  href: https://artifacts.apis.io/druva/overlays/druva-insync-cloud-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/druva-insync-cloud-overlay.yaml
- group: other
  href: https://artifacts.apis.io/druva/overlays/druva-insync-govcloud-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/druva-insync-govcloud-overlay.yaml
- group: other
  href: https://artifacts.apis.io/druva/overlays/druva-microsoft-365-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/druva-microsoft-365-overlay.yaml
- group: build
  href: https://artifacts.apis.io/druva/packages/druva-packages.yml
  title: ''
  type: SDKs
  url: packages/druva-packages.yml
- group: start
  title: ''
  type: Console
  url: https://login.druva.com/
- group: commercial
  href: https://artifacts.apis.io/druva/terms/druva-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/druva-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/druva/privacy/druva-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/druva-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/druva/eligibility/druva-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/druva-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/druva/ai-preferences/druva-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/druva-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/druva/data-license/druva-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/druva-data-license.yml
created: '2026-03-27'
description: Druva is a cloud data protection and management company running the Druva Resilience Cloud, a fully managed SaaS platform for backup, disaster recovery, cyber resilience and data governance across endpoints, data centres, AWS and Azure workloads, and SaaS applications including Microsoft 365, Google Workspace, Salesforce, Dynamics 365, Entra ID and Okta. Druva publishes 19 first-party OpenAPI and Swagger definitions covering roughly 970 operations from its developer portal, advertised in an RFC 9727 API catalog document, spanning Endpoints and Data Governance, Enterprise Workloads, Cyber Resilience, AWS Native Workloads and CloudRanger, MSP tenant management, Platform administration and job management - each with a separate GovCloud contract where one exists. Authentication is OAuth 2.0 client credentials against a per-cloud token endpoint, and Druva also runs a first-party hosted MCP server at mcp.druva.com for AI agents.
finops:
- has_sources: true
  method: derived
  name: Druva Finops
  primary_unit: ''
  service_category: ''
  slug: druva-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/druva.png
layout: provider
mcp_servers:
- description: 'Druva publishes a first-party hosted MCP server that connects MCP-compatible AI clients (Claude Desktop, Cursor, VS Code, Microsoft Copilot) to the Druva Resilience Cloud under the caller''s own Druva '
  name: Druva MCP Server
  slug: druva-mcp-server
modified: '2026-09-06'
name: Druva
nav: Providers
network: true
overview: 'Druva publishes 19 API contracts, indexed on the [APIs.io](https://apis.io/) network as 86 APIs, including Accounts API, AD/LDAP Management API, Admin Roles API, and 83 more. Tagged areas include Backup, Cyber Resilience, Data Protection, Disaster Recovery, and SaaS Backup.


  The Druva catalog on APIs.io includes 1 Spectral governance ruleset.


  Druva''s developer surface includes authentication, documentation, API reference, support, GitHub presence, engineering blog, changelog, and 48 more developer resources.'
plans:
- name: Druva Plans Pricing
  plan_count: 0
  slug: druva-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Druva Rate Limits
  slug: druva-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Druva API Rules
  rule_count: 58
  severity_counts:
    error: 31
    hint: 0
    info: 9
    warn: 18
  slug: druva-rules
scopes:
- name: Druva Scopes
  scope_count: 1
  slug: druva-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.22
      facet: regulatory
      mean: 13.3
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.38
  coverage:
    artifact_dirs: 39
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 62.3
    developer_ergonomics: 61.0
    discoverability: 90.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 74.1
      total: 85
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/druva/druva-2026-06-20T180253.png
security:
- kind: authentication
  name: Druva Authentication
  slug: druva-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Druva Domain Security
  slug: druva-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Druva Trust Center
  slug: druva-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR, FIPS 140
skill_count: 5
skills:
- name: druva-authenticate
  slug: druva-authenticate
  url: https://artifacts.apis.io/druva/skills/druva-authenticate.md
- name: druva-msp-provision-tenant
  slug: druva-msp-provision-tenant
  url: https://artifacts.apis.io/druva/skills/druva-msp-provision-tenant.md
- name: druva-on-demand-backup
  slug: druva-on-demand-backup
  url: https://artifacts.apis.io/druva/skills/druva-on-demand-backup.md
- name: druva-restore-workload
  slug: druva-restore-workload
  url: https://artifacts.apis.io/druva/skills/druva-restore-workload.md
- name: druva-threat-intel-ioc
  slug: druva-threat-intel-ioc
  url: https://artifacts.apis.io/druva/skills/druva-threat-intel-ioc.md
slug: druva
tags:
- Backup
- Cyber Resilience
- Data Protection
- Disaster Recovery
- SaaS Backup
- Ransomware Recovery
- Data Governance
- Enterprise Workloads
- MSP
- Legal Hold
- Gov Cloud
- MCP
website: https://www.druva.com
---
