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
    agent_skills: verified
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 295
  human_in_the_loop: 11
  name: Yugabyte Agentic Access
  operation_count: 522
  slug: yugabyte-agentic-access
  summary_line: 522 operations · 295 acting · 11 human-in-the-loop
api_count: 73
apis:
- description: Programmatic management API for YugabyteDB Aeon, the fully managed cloud DBaaS. Deploy and manage clusters and read replicas, schedule and run on-demand backups and restores, manage IP allow lists, co
  name: YugabyteDB Aeon REST API
  slug: yugabytedb-aeon-rest-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: APIs for getting backup Details
  name: Yugabyte Backup Info API
  phrasing_intents:
  - id: getBackupDetails
    intent: List databases with backup enabled
    question: Which databases in my Yugabyte Cloud cluster have backup enabled?
  phrasing_ops: 1
  slug: yugabyte-backup-info-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: APIs for cluster CRUD
  name: Yugabyte Cluster API
  phrasing_intents:
  - id: deleteCluster
    intent: Delete a Yugabyte cluster
    question: How do I delete a Yugabyte cluster?
  - id: getCluster
    intent: Get a Yugabyte cluster
    question: What are the details of my Yugabyte cluster?
  - id: editCluster
    intent: Edit a Yugabyte cluster
    question: How do I rename my Yugabyte cluster?
  phrasing_ops: 3
  slug: yugabyte-cluster-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: APIs for getting information about an existing cluster
  name: Yugabyte Cluster Info API
  phrasing_intents:
  - id: getLiveQueries
    intent: List live queries on a cluster
    question: Which queries are currently running on my Yugabyte cluster?
  - id: getSlowQueries
    intent: List slow queries on a cluster
    question: What queries are running slowly on my cluster?
  - id: getClusterNodes
    intent: List nodes in a cluster
    question: Which nodes make up my Yugabyte cluster?
  - id: getClusterMetric
    intent: Get a metric for a cluster
    question: What is the CPU usage on my cluster right now?
  - id: getClusterActivities
    intent: Get cluster activity data
    question: What activities are in progress on my cluster?
  - id: getClusterTables
    intent: List tables per API
    question: Which tables exist in my cluster for YSQL or YCQL?
  - id: getTableInfo
    intent: Get info on a single table
    question: What is the info for a specific table by UUID?
  - id: getClusterHealthCheck
    intent: Check cluster health
    question: Is my Yugabyte cluster healthy?
  phrasing_ops: 15
  slug: yugabyte-cluster-info-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: APIs for getting Point-in-Time Recovery (PITR) schedules
  name: Yugabyte Pitr Info API
  phrasing_intents:
  - id: getPITRSchedules
    intent: List PITR schedules
    question: Which point-in-time recovery schedules are configured on my cluster?
  phrasing_ops: 1
  slug: yugabyte-pitr-info-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: APIs for getting restore Details
  name: Yugabyte Restore Info API
  phrasing_intents:
  - id: getRestoreDetails
    intent: List databases a restore ran on
    question: Which databases has a restore run on in my cluster?
  phrasing_ops: 1
  slug: yugabyte-restore-info-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: APIs for getting information about Voyager migrations
  name: Yugabyte Voyager Info API
  phrasing_intents:
  - id: GetVoyagerMigrationTasks
    intent: List Voyager migration tasks
    question: Which Voyager migrations have I started?
  - id: GetVoyagerMigrationAssesmentDetails
    intent: Get metrics for a Voyager migration
    question: What are the data migration metrics for a Voyager migration?
  - id: GetVoyagerMigrateSchemaTasks
    intent: Get Voyager schema migration metrics
    question: How far along is my Voyager data migration?
  - id: GetMigrationAssessmentInfo
    intent: Get the database assessment for a Voyager migration
    question: What database assessment does Voyager give for a migration?
  - id: GetAssessmentSourceDBInfo
    intent: Get source database details for a Voyager migration
    question: What are the source database details for a Voyager migration?
  - id: GetAssessmentTargetRecommendationInfo
    intent: Get target database recommendations for a Voyager migration
    question: What target database recommendations does Voyager give for a migration?
  phrasing_ops: 6
  slug: yugabyte-voyager-info-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: APIs for getting Voyager data migrations metrics
  name: Yugabyte Voyager Metrics API
  phrasing_intents:
  - id: GetVoyagerDataMigrationMetrics
    intent: Get Voyager data migration metrics
    question: How far along is a Voyager data migration?
  phrasing_ops: 1
  slug: yugabyte-voyager-metrics-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Xcluster Metrics API from Yugabyte — 1 operation(s) for xcluster metrics.
  name: Yugabyte Xcluster Metrics API
  phrasing_intents:
  - id: getXclusterReplicationIDs
    intent: List xCluster replication group IDs
    question: Which xCluster replication groups exist in my cluster?
  phrasing_ops: 1
  slug: yugabyte-xcluster-metrics-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Xcluster Namespace Details API from Yugabyte — 1 operation(s) for xcluster namespace details.
  name: Yugabyte Xcluster Namespace Details API
  phrasing_intents:
  - id: getXclusterReplicationNamespacesInfo
    intent: List namespaces and tables in an xCluster group
    question: Which namespaces and tables are in a given xCluster replication group?
  phrasing_ops: 1
  slug: yugabyte-xcluster-namespace-details-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Access Keys API from Yugabyte — 3 operation(s) for access keys.
  name: Yugabyte Access Keys API
  phrasing_intents:
  - id: listAllForCustomer
    intent: List a customer's access keys across all providers
    question: Which access keys does a customer hold across every cloud provider?
  - id: list
    intent: List a customer's access keys for one provider
    question: What access keys does a customer have for a single cloud provider?
  - id: createAccesskey
    intent: Create an access key for a provider (deprecated)
    question: How do I upload an access key for a cloud provider region?
  - id: delete_accesskey
    intent: Revoke an access key
    question: Can I revoke an access key a user no longer needs?
  - id: index
    intent: Get an access key
    question: How do I look up a user's access key?
  - id: editAccesskey
    intent: Modify an existing access key
    question: How do I rotate or update an access key I already uploaded?
  phrasing_ops: 6
  slug: yugabyte-access-keys-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: Retrieve account-level information for the authenticated user, including account ID and metadata used to scope all other API requests.
  name: Yugabyte Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List my Aeon accounts
    question: Which YugabyteDB Aeon accounts can my API key access?
  - id: getAccount
    intent: Get an Aeon account
    question: What metadata is stored for one Aeon account?
  phrasing_ops: 2
  slug: yugabyte-accounts-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Alerts API from Yugabyte — 24 operation(s) for alerts.
  name: Yugabyte Alerts API
  phrasing_intents:
  - id: listAlertChannelTemplates
    intent: List alert channel templates
    question: Which notification templates are configured for alert channels?
  - id: deleteAlertChannelTemplates
    intent: Delete an alert channel template
    question: Can I remove an alert channel template I no longer use?
  - id: getAlertChannelTemplates
    intent: Get an alert channel template
    question: What text template is used for a specific alert channel type?
  - id: setAlertChannelTemplates
    intent: Set an alert channel template
    question: How do I change the text template for an alert channel type?
  - id: listAlertChannels
    intent: List alert channels
    question: Which alert channels are configured for my customer?
  - id: createAlertChannel
    intent: Create a customer alert channel
    question: How do I set up email or Slack alerts for a customer cluster?
  - id: deleteAlertChannel
    intent: Delete a customer alert channel
    question: How do I remove an alert channel from a customer?
  - id: getAlertChannel
    intent: Get a customer alert channel
    question: How do I look up one alert channel by its UUID?
  phrasing_ops: 36
  slug: yugabyte-alerts-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: Manage IP allow lists that control which client IP addresses or CIDR ranges are permitted to connect to a cluster.
  name: Yugabyte Allow Lists API
  phrasing_intents:
  - id: listAllowLists
    intent: List IP allow lists in a project
    question: Which IP ranges are allowed to connect to my clusters?
  - id: createAllowList
    intent: Create an IP allow list
    question: How do I let a new office IP range connect to my clusters?
  - id: getAllowList
    intent: Get an IP allow list
    question: What CIDR ranges are in a particular allow list?
  - id: deleteAllowList
    intent: Delete an IP allow list
    question: How do I remove an allow list I no longer use?
  phrasing_ops: 4
  slug: yugabyte-allow-lists-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Asynchronous Replication API from Yugabyte — 6 operation(s) for asynchronous replication.
  name: Yugabyte Asynchronous Replication API
  phrasing_intents:
  - id: needBootstrapTable
    intent: Check whether tables need bootstrap
    question: Which source universe tables need to be bootstrapped before cross-cluster replication?
  - id: createXClusterConfig
    intent: Create an xCluster config
    question: How do I set up cross-cluster replication between two universes?
  - id: syncXClusterConfig
    intent: Sync an xCluster config (deprecated)
    question: Is there an older sync call that is deprecated for xCluster configs?
  - id: deleteXClusterConfig
    intent: Delete an xCluster config
    question: How do I remove a cross-cluster replication config?
  - id: getXClusterConfig
    intent: Get an xCluster replication config
    question: How do I view the tables and status of an xCluster config?
  - id: restartXClusterConfig
    intent: Restart an xCluster replication config
    question: How do I restart cross-cluster replication for a config?
  - id: editXClusterConfig
    intent: Edit an xCluster replication config
    question: How do I change the tables or databases in an existing xCluster config?
  - id: NeedBootstrapXClusterConfig
    intent: Check if xCluster tables need bootstrap
    question: Do the tables in my xCluster config need a bootstrap?
  phrasing_ops: 9
  slug: yugabyte-asynchronous-replication-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Audit API from Yugabyte — 3 operation(s) for audit.
  name: Yugabyte Audit API
  phrasing_intents:
  - id: getTaskAudit
    intent: Get audit info for a task
    question: Who changed a task and when?
  - id: getUserFromTask
    intent: Find who ran a task
    question: Which user ran a particular task?
  - id: ListOfAudit
    intent: List a user's audit trail
    question: What has a user done in the account?
  phrasing_ops: 3
  slug: yugabyte-audit-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: Authentication operations on YBA
  name: Yugabyte Authentication API
  phrasing_intents:
  - id: listMappings
    intent: List LDAP and OIDC group mappings
    question: Which LDAP and OIDC groups are mapped to YBA roles in my YugabyteDB Anywhere instance?
  - id: updateGroupMappings
    intent: Map LDAP and OIDC groups to roles
    question: How do I map an LDAP group to a YBA role?
  - id: deleteGroupMappings
    intent: Delete an LDAP or OIDC group mapping
    question: How do I remove an LDAP group mapping?
  phrasing_ops: 3
  slug: yugabyte-authentication-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Availability Zones API from Yugabyte — 4 operation(s) for availability zones.
  name: Yugabyte Availability Zones API
  phrasing_intents:
  - id: createZone
    intent: Create an availability zone in a region
    question: How do I add a new availability zone to a region?
  - id: editZone
    intent: Modify an availability zone
    question: How do I rename an existing availability zone?
  - id: listOfAZ
    intent: List availability zones in a region
    question: Which availability zones exist in a region?
  - id: createAZ
    intent: Create availability zones (deprecated)
    question: Can I still create AZs through the older zones endpoint?
  - id: deleteAZ
    intent: Delete an availability zone
    question: How do I remove an availability zone?
  - id: editAZ
    intent: Edit an availability zone (deprecated)
    question: Can I still edit an AZ through the older zones endpoint?
  phrasing_ops: 6
  slug: yugabyte-availability-zones-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: Operations related to universe backup and restore
  name: Yugabyte Backup And Restore API
  phrasing_intents:
  - id: listYbcGflagsMetadata
    intent: List YugaByte Cloud gflag metadata
    question: Which gflags does Yugabyte Cloud support and what do they mean?
  phrasing_ops: 1
  slug: yugabyte-backup-and-restore-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Backups API from Yugabyte — 23 operation(s) for backups.
  name: Yugabyte Backups API
  phrasing_intents:
  - id: deleteBackups
    intent: Delete backups (deprecated)
    question: Is there an older deprecated call to delete backups?
  - id: createbackup
    intent: Create a backup schedule via the legacy endpoint
    question: How do I schedule a backup through the original create-backups path?
  - id: deleteBackupsV2
    intent: Delete backups
    question: How do I delete a backup by its info?
  - id: listBackupsV2
    intent: List backups
    question: Which backups exist for my customer?
  - id: getBackupV2
    intent: Get a backup
    question: What are the details of one backup?
  - id: editBackupV2
    intent: Edit a backup's expiry or storage
    question: Can I change how long a backup is kept?
  - id: listIncrementalBackups
    intent: List incremental backups of a base backup
    question: What incremental backups exist under a base backup?
  - id: stopBackup
    intent: Stop an in-progress backup
    question: How do I halt a backup that is still running?
  phrasing_ops: 27
  slug: yugabyte-backups-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Certificate Info API from Yugabyte — 7 operation(s) for certificate info.
  name: Yugabyte Certificate Info API
  phrasing_intents:
  - id: getListOfCertificate
    intent: List a customer's certificates
    question: Which certificates does a customer have?
  - id: upload
    intent: Restore a certificate from backup
    question: How do I restore a certificate from a backup file?
  - id: createSelfSignedCert
    intent: Create a self-signed certificate
    question: Can Yugabyte create a self-signed certificate for a customer?
  - id: getCertificate
    intent: Look up a certificate's UUID
    question: How do I find the UUID of a certificate by name?
  - id: deleteCertificate
    intent: Delete a certificate
    question: How do I delete a certificate?
  - id: getClientCert
    intent: Add a client certificate
    question: How do I add a client certificate for a user?
  - id: getRootCert
    intent: Download a customer's root certificate
    question: Where do I download the root certificate?
  - id: editCertificate
    intent: Edit a TLS certificate's config
    question: How do I change the config of an existing TLS certificate?
  phrasing_ops: 9
  slug: yugabyte-certificate-info-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Cloud Providers API from Yugabyte — 8 operation(s) for cloud providers.
  name: Yugabyte Cloud Providers API
  phrasing_intents:
  - id: getListOfProviders
    intent: List cloud providers
    question: Which cloud providers are configured for my YugabyteDB Anywhere customer?
  - id: createProviders
    intent: Create a cloud provider
    question: How do I add a new cloud provider to YugabyteDB Anywhere?
  - id: getRegionMetadata
    intent: Get region metadata for a cloud provider
    question: What regions and subtypes does a cloud provider support?
  - id: delete
    intent: Delete a cloud provider
    question: How do I remove a cloud provider from YugabyteDB Anywhere?
  - id: getProvider
    intent: Get a cloud provider
    question: How do I view the details of one cloud provider?
  - id: accessKeyRotation
    intent: Rotate a cloud provider's access key now
    question: How do I rotate a cloud provider's access key immediately?
  - id: listSchedules
    intent: List access key rotation schedules
    question: Which access key rotation schedules are set up for a provider?
  - id: scheduledAccessKeyRotation
    intent: Rotate a provider's access key on a schedule
    question: How do I rotate a provider's access key for a cloud account?
  phrasing_ops: 11
  slug: yugabyte-cloud-providers-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: Create, list, retrieve, update, pause, resume, and delete YugabyteDB clusters within an account and project. Supports both single-region and multi-region cluster configurations.
  name: Yugabyte Clusters API
  phrasing_intents:
  - id: listClusters
    intent: List Aeon clusters in a project
    question: Which Aeon clusters exist in my project?
  - id: createCluster
    intent: Create an Aeon cluster
    question: How do I spin up a new Aeon cluster?
  - id: getCluster
    intent: Get an Aeon cluster
    question: What state is my Aeon cluster in?
  - id: updateCluster
    intent: Update an Aeon cluster
    question: Can I scale an existing Aeon cluster up or down?
  - id: deleteCluster
    intent: Delete an Aeon cluster
    question: How do I permanently delete an Aeon cluster and its data?
  - id: pauseCluster
    intent: Pause an Aeon cluster
    question: Can I stop compute billing on a running Aeon cluster but keep the data?
  - id: resumeCluster
    intent: Resume a paused Aeon cluster
    question: How do I bring a paused Aeon cluster back online?
  phrasing_ops: 7
  slug: yugabyte-clusters-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: CRUD operations for Continuous YBA Backups
  name: Yugabyte Continuous Backup API
  phrasing_intents:
  - id: GetContinuousBackup
    intent: Get a customer's continuous backup config
    question: What backup frequency and storage directory does a customer's continuous backup use?
  - id: CreateContinuousBackup
    intent: Create a continuous backup
    question: How do I set up continuous backups for a customer?
  - id: RestoreContinuousBackup
    intent: Restore from a continuous backup
    question: How do I restore a customer's cluster from its continuous backup?
  - id: DeleteContinuousBackup
    intent: Delete a continuous backup config
    question: How do I stop continuous backups for a customer?
  - id: EditContinuousBackup
    intent: Edit a continuous backup config
    question: Can I change the frequency of an existing continuous backup?
  phrasing_ops: 5
  slug: yugabyte-continuous-backup-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Custom CA Certificates API from Yugabyte — 4 operation(s) for custom ca certificates.
  name: Yugabyte Custom CA Certificates API
  phrasing_intents:
  - id: addCA
    intent: Add a custom CA certificate
    question: How do I add a custom CA certificate to a YugabyteDB Anywhere customer?
  - id: updateCA
    intent: Update a custom CA certificate
    question: Can I replace the contents of an existing custom CA certificate?
  - id: listAllCustomCaCertificates
    intent: List a customer's custom CA certificates
    question: Which custom CA certificates does a customer have?
  - id: DeleteCustomCACertificate
    intent: Delete a custom CA certificate
    question: How do I remove a custom CA certificate?
  - id: getAllCustomCaCertificates
    intent: Download a custom CA certificate
    question: How do I download one custom CA certificate?
  phrasing_ops: 5
  slug: yugabyte-custom-ca-certificates-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Customer Configuration API from Yugabyte — 7 operation(s) for customer configuration.
  name: Yugabyte Customer Configuration API
  phrasing_intents:
  - id: listBuckets
    intent: List cloud buckets for a customer
    question: Which cloud buckets are configured for my customer?
  - id: getListOfCustomerConfig
    intent: List a customer's configurations
    question: What configurations are set up for a customer?
  - id: createCustomerConfig
    intent: Create a customer configuration
    question: How do I create a new configuration for a customer?
  - id: deleteCustomerConfig
    intent: Delete a customer config (deprecated)
    question: Is the older customer config delete endpoint still supported?
  - id: editCustomerConfig
    intent: Update a customer configuration (legacy)
    question: How do I edit a customer config with the older update endpoint?
  - id: getListOfYbaBackupDirsCustomerConfig
    intent: List backup directories in a config
    question: Which backup directories are stored in a customer config?
  - id: deleteCustomerConfigV2
    intent: Delete a customer configuration
    question: How do I remove a customer configuration from a YugabyteDB Cloud customer?
  - id: putApiV1CustomersByCUUIDConfigsByConfigUUIDEdit
    intent: Update a customer config (V2)
    question: How do I edit a customer config with the V2 update endpoint?
  phrasing_ops: 9
  slug: yugabyte-customer-configuration-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Customer Management API from Yugabyte — 4 operation(s) for customer management.
  name: Yugabyte Customer Management API
  phrasing_intents:
  - id: ListOfCustomers
    intent: List customers
    question: Which customers are registered in YugabyteDB?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I delete a customer account?
  - id: CustomerDetail
    intent: Get a customer's details
    question: What are the details of a specific customer?
  - id: UpdateCustomer
    intent: Update a customer's alerting and call-home settings
    question: How do I change a customer's alert email and SMTP settings?
  - id: getHostInfo
    intent: Get a customer's host information
    question: What host information is stored for a customer?
  - id: metrics
    intent: Send metrics for a customer
    question: How do I send metrics for a customer's clusters?
  phrasing_ops: 6
  slug: yugabyte-customer-management-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Customer Tasks API from Yugabyte — 8 operation(s) for customer tasks.
  name: Yugabyte Customer Tasks API
  phrasing_intents:
  - id: taskStatus
    intent: Get the status of a customer task
    question: Has the backup or restore task I started on a customer's universe finished?
  - id: abortTask
    intent: Abort a running customer task
    question: How do I stop a backup or restore task that is still running?
  - id: failedSubtasks
    intent: List a task's failed subtasks (deprecated)
    question: Which subtasks failed on a customer task, using the older deprecated endpoint?
  - id: listFailedSubtasks
    intent: List a task's failed subtasks
    question: Which subtasks failed on a customer task?
  - id: retryTask
    intent: Retry a Universe or Provider task
    question: Can I retry a failed Universe or Provider task?
  - id: rollbackTask
    intent: Roll back a Universe or Provider task
    question: Can I roll back a Universe or Provider task that failed?
  - id: tasksList
    intent: List a customer's tasks
    question: What tasks have been run on a customer's universe?
  - id: listTasksV2
    intent: List a customer's tasks (paginated)
    question: Can I page through a customer's tasks with a filter?
  phrasing_ops: 8
  slug: yugabyte-customer-tasks-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Disaster Recovery API from Yugabyte — 15 operation(s) for disaster recovery.
  name: Yugabyte Disaster Recovery API
  phrasing_intents:
  - id: createDrConfig
    intent: Create a disaster recovery configuration
    question: How do I set up point-in-time recovery for a new DR config?
  - id: deleteXClusterConfig
    intent: Delete a disaster recovery config
    question: How do I remove a disaster recovery config?
  - id: getDrConfig
    intent: Get a disaster recovery config
    question: What source and target universes does a DR config use?
  - id: editDrConfig
    intent: Edit a disaster recovery config
    question: Can I change the bootstrap settings of an existing DR config?
  - id: failoverDrConfig
    intent: Fail over a disaster recovery config
    question: How do I promote the DR replica to primary after a disaster?
  - id: pauseDrConfig
    intent: Pause a disaster recovery config
    question: Can I temporarily pause cross-universe replication?
  - id: pauseDrUniverses
    intent: Pause DR and its universes
    question: Can I pause both the DR config and its universes at once?
  - id: replaceReplicaDrConfig
    intent: Replace the replica in a DR config
    question: How do I swap the DR replica universe for a new one?
  phrasing_ops: 16
  slug: yugabyte-disaster-recovery-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Encryption at rest API from Yugabyte — 7 operation(s) for encryption at rest.
  name: Yugabyte Encryption at rest API
  phrasing_intents:
  - id: listKMSConfigs
    intent: List KMS configurations for a customer
    question: Which key management service configurations are set up for my customer?
  - id: deleteKMSConfig
    intent: Delete a KMS configuration
    question: How do I remove a key management service configuration?
  - id: getKMSConfig
    intent: Get one KMS configuration
    question: What details are stored in a specific KMS configuration?
  - id: editKMSConfig
    intent: Edit a KMS configuration
    question: Can I change the settings of an existing KMS configuration?
  - id: refreshKMSConfig
    intent: Refresh a KMS configuration
    question: How do I reload a key management service configuration?
  - id: createKMSConfig
    intent: Create a KMS configuration
    question: How do I set up a new key management service configuration?
  - id: removeKeyRefHistory
    intent: Remove a universe's key reference history (deprecated)
    question: Is there still a deprecated way to clear a universe's key history?
  - id: getKeyRefHistory
    intent: Get a universe's key reference history
    question: Which key references has a universe used over time?
  phrasing_ops: 10
  slug: yugabyte-encryption-at-rest-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Extract metadata from remote tarball API from Yugabyte — 2 operation(s) for extract metadata from remote tarball.
  name: Yugabyte Extract metadata from remote tarball API
  phrasing_intents:
  - id: extractMetadata
    intent: Extract YugabyteDB release metadata from a remote tarball
    question: How do I pull YugabyteDB release metadata from a remote tarball URL?
  - id: getApiV1CustomersByCUUIDYbdbReleaseExtractMetadataByRUUID
    intent: Get remote tarball metadata extraction progress
    question: Has the metadata extraction from my remote tarball finished?
  phrasing_ops: 2
  slug: yugabyte-extract-metadata-from-remote-tarball-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The GFlags Validation APIs API from Yugabyte — 3 operation(s) for gflags validation apis.
  name: Yugabyte GFlags Validation APIs API
  phrasing_intents:
  - id: getGFlagMetadata
    intent: Get gflag metadata for a release
    question: What does a gflag do and what type is it?
  - id: listGFlags
    intent: List gflags for a release
    question: Which gflags are available in a YugabyteDB release?
  - id: validateGFlags
    intent: Validate gflags against a release
    question: Can I check whether a set of gflags is valid for a release?
  phrasing_ops: 3
  slug: yugabyte-gflags-validation-apis-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Grafana Dashboard API from Yugabyte — 1 operation(s) for grafana dashboard.
  name: Yugabyte Grafana Dashboard API
  phrasing_intents:
  - id: GrafanaDashboard
    intent: Get the Grafana dashboard
    question: Can I fetch the Grafana dashboard for YugabyteDB?
  phrasing_ops: 1
  slug: yugabyte-grafana-dashboard-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The HA API from Yugabyte — 3 operation(s) for ha.
  name: Yugabyte HA API
  phrasing_intents:
  - id: getHAConfig
    intent: Get the high availability config
    question: What high availability settings does YugabyteDB Anywhere use?
  - id: createHAConfig
    intent: Create a high availability config
    question: How do I set up high availability for a YugabyteDB cluster?
  - id: deleteHAConfig
    intent: Delete a high availability config
    question: How do I remove a cluster's high availability config?
  - id: editHAConfig
    intent: Edit a high availability config
    question: Can I change the high availability settings for a cluster?
  - id: generateClusterKey
    intent: Generate a cluster key
    question: How do I generate a cluster key for high availability?
  phrasing_ops: 5
  slug: yugabyte-ha-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Instance Types API from Yugabyte — 5 operation(s) for instance types.
  name: Yugabyte Instance Types API
  phrasing_intents:
  - id: listOfInstanceType
    intent: List instance types for a cloud provider
    question: Which instance types are available for my cloud provider?
  - id: createInstanceType
    intent: Create a custom instance type
    question: How do I add a new instance type with a specific memory and core count?
  - id: deleteInstanceType
    intent: Delete an instance type
    question: How do I remove an instance type I no longer offer?
  - id: instanceTypeDetail
    intent: Get details of an instance type
    question: What memory and core count does a given instance type have?
  - id: getAZUTypes
    intent: List supported Azure disk types
    question: Which Azure disk types does YugabyteDB support?
  - id: getEBSTypes
    intent: List supported EBS volume types
    question: Which EBS volume types can I use on AWS?
  - id: getGCPTypes
    intent: List supported GCP disk types
    question: Which GCP disk types does YugabyteDB support?
  phrasing_ops: 7
  slug: yugabyte-instance-types-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Internal HA API from Yugabyte — 5 operation(s) for internal ha.
  name: Yugabyte Internal HA API
  phrasing_intents:
  - id: validateBackup
    intent: Validate a backup
    question: Is a given backup valid for HA?
  - id: getHAConfigByClusterKey
    intent: Get HA config for a cluster key
    question: How do I get the HA configuration for a cluster key?
  - id: demoteLocalLeader
    intent: Demote the local leader
    question: How do I demote the local leader at a given time?
  - id: syncInstances
    intent: Sync HA instance configurations
    question: How do I sync HA instance configs at a given time?
  - id: syncBackups
    intent: Sync HA backups
    question: How do I sync HA backups?
  phrasing_ops: 5
  slug: yugabyte-internal-ha-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: Isolated backup/restore of YBA to local filesystem
  name: Yugabyte Isolated Backup API
  phrasing_intents:
  - id: CreateYbaBackup
    intent: Back up YBA to a storage location
    question: How do I back up my YugabyteDB Anywhere cluster to a local directory?
  - id: RestoreYbaBackup
    intent: Restore YBA from a backup
    question: How do I restore a YugabyteDB Anywhere cluster from a backup file?
  phrasing_ops: 2
  slug: yugabyte-isolated-backup-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: Job Scheduler
  name: Yugabyte Job Scheduler API
  phrasing_intents:
  - id: DeleteJobSchedule
    intent: Delete a job schedule
    question: How do I remove a scheduled job?
  - id: GetJobSchedule
    intent: Get a job schedule
    question: How do I see the interval and type of a scheduled job?
  - id: UpdateJobSchedule
    intent: Change a job schedule's interval or snooze
    question: How do I change how often a scheduled job runs?
  - id: PageListJobSchedules
    intent: List a customer's job schedules
    question: Which scheduled jobs exist for my customer?
  - id: PageListJobInstances
    intent: List a job schedule's past runs
    question: What has a scheduled job run so far?
  - id: SnoozeJobSchedule
    intent: Snooze a job schedule for a time
    question: How do I pause a scheduled job for a while?
  phrasing_ops: 6
  slug: yugabyte-job-scheduler-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The KubernetesOverridesController API from Yugabyte — 1 operation(s) for kubernetesoverridescontroller.
  name: Yugabyte Kubernetes Overrides Controller API
  phrasing_intents:
  - id: validateKubernetesOverrides
    intent: Validate Kubernetes overrides for a cluster
    question: Can I check Kubernetes overrides for a cluster before applying them?
  phrasing_ops: 1
  slug: yugabyte-kubernetesoverridescontroller-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The LDAP Role management API from Yugabyte — 1 operation(s) for ldap role management.
  name: Yugabyte LDAP Role management API
  phrasing_intents:
  - id: syncLdapUniverse
    intent: Sync LDAP users into a universe
    question: How do I pull LDAP users into a YugabyteDB universe?
  phrasing_ops: 1
  slug: yugabyte-ldap-role-management-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The LDAPOIDC Role management API from Yugabyte — 3 operation(s) for ldapoidc role management.
  name: Yugabyte LDAPOIDC Role management API
  phrasing_intents:
  - id: listLdapDnToYbaRoles
    intent: List LDAP group-to-role mappings
    question: Which LDAP groups are mapped to Yugabyte Anywhere roles?
  - id: setLdapDnToYbaRoles
    intent: Set LDAP group-to-role mappings
    question: How do I map LDAP groups to roles in Yugabyte Anywhere?
  - id: listOidcGroupToYbaRoles
    intent: List OIDC group-to-role mappings
    question: Which OIDC groups are mapped to roles?
  - id: mapOidcGroupToYbaRoles
    intent: Set OIDC group-to-role mappings
    question: How do I map OIDC groups to roles?
  - id: deleteOidcGroupMapping
    intent: Delete an OIDC group mapping
    question: How do I remove an OIDC group mapping?
  phrasing_ops: 5
  slug: yugabyte-ldapoidc-role-management-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The License Management API from Yugabyte — 2 operation(s) for license management.
  name: Yugabyte License Management API
  phrasing_intents:
  - id: upload_license
    intent: Upload a customer license
    question: How do I upload a license for a customer in YugabyteDB Anywhere?
  - id: deleteLicense
    intent: Delete a customer license
    question: How do I remove a license from a customer?
  phrasing_ops: 2
  slug: yugabyte-license-management-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The LoggingConfig API from Yugabyte — 2 operation(s) for loggingconfig.
  name: Yugabyte Logging Config API
  phrasing_intents:
  - id: setAuditLoggingSettings
    intent: Set the audit log level
    question: How do I turn on audit logging for the database?
  - id: setLoggingSettings
    intent: Set the application log level
    question: How do I change the application log level?
  phrasing_ops: 2
  slug: yugabyte-loggingconfig-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Maintenance Windows API from Yugabyte — 5 operation(s) for maintenance windows.
  name: Yugabyte Maintenance Windows API
  phrasing_intents:
  - id: create
    intent: Create a maintenance window
    question: How do I schedule a new maintenance window in YugabyteDB Anywhere?
  - id: listOfMaintenanceWindows
    intent: List maintenance windows
    question: Which maintenance windows are scheduled for a customer?
  - id: page
    intent: List maintenance windows with pagination
    question: Can I page through maintenance windows sorted by a field?
  - id: delete
    intent: Delete a maintenance window
    question: How do I remove a maintenance window?
  - id: get
    intent: Get a maintenance window
    question: What start and end times does a maintenance window have?
  - id: update
    intent: Update a maintenance window
    question: Can I change the end time of an existing maintenance window?
  - id: getMaintenanceWindow
    intent: Get a cluster's maintenance window
    question: When does Yugabyte apply patches to my cluster?
  - id: updateMaintenanceWindow
    intent: Update a cluster's maintenance window
    question: Can I change when Yugabyte patches my cluster?
  phrasing_ops: 8
  slug: yugabyte-maintenance-windows-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: CRUD operations for YBA metrics
  name: Yugabyte Metrics API
  phrasing_intents:
  - id: GetPrometheusHostInfo
    intent: Get the Prometheus URL for the current YBA
    question: Where is the Prometheus instance running for my current YugabyteDB Anywhere cluster?
  - id: MetricsDetail
    intent: Get Prometheus metrics for the cluster
    question: Can I fetch the Prometheus metrics for my YugabyteDB cluster?
  phrasing_ops: 2
  slug: yugabyte-metrics-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The New Release management API from Yugabyte — 2 operation(s) for new release management.
  name: Yugabyte New Release management API
  phrasing_intents:
  - id: listNewReleases
    intent: List new YugabyteDB releases
    question: Which new YugabyteDB releases are available for my customer?
  - id: createNewRelease
    intent: Create a new YugabyteDB release
    question: How do I add a new YugabyteDB release to a customer?
  - id: deleteNewRelease
    intent: Delete a new YugabyteDB release
    question: How do I remove a new release I no longer need?
  - id: getNewRelease
    intent: Get a new YugabyteDB release
    question: What state is a specific new release in?
  - id: updateNewRelease
    intent: Update a new YugabyteDB release
    question: How do I edit the notes or artifacts of a new release?
  phrasing_ops: 5
  slug: yugabyte-new-release-management-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Node Agents API from Yugabyte — 5 operation(s) for node agents.
  name: Yugabyte Node Agents API
  phrasing_intents:
  - id: ListNodeAgents
    intent: List node agents in a customer
    question: Which node agents are registered to my customer?
  - id: PageListNodeAgents
    intent: Paginate node agents with a filter
    question: How do I page through node agents with a filter?
  - id: GetNodeAgent
    intent: Get a node agent
    question: What is the status of one node agent?
  - id: ReinstallNodeAgent
    intent: Reinstall node agents in a universe
    question: How do I reinstall node agents on a universe?
  - id: DownloadNodeAgentInstaller
    intent: Download the node agent installer
    question: Where do I download the node agent installer?
  phrasing_ops: 5
  slug: yugabyte-node-agents-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Node instances API from Yugabyte — 10 operation(s) for node instances.
  name: Yugabyte Node instances API
  phrasing_intents:
  - id: List
    intent: List node instances in a customer
    question: Which node instances does a customer have?
  - id: getNodeInstance
    intent: Get a node instance
    question: What is the status of one node in my cluster?
  - id: deleteInstance
    intent: Delete a node instance
    question: How do I delete a node instance by IP?
  - id: detachedNodeAction
    intent: Run an action on a detached node
    question: How do I detach a node and run an action on it?
  - id: updateState
    intent: Update a node instance's state
    question: How do I change a node instance's state?
  - id: listByProvider
    intent: List a provider's node instances
    question: Which nodes belong to a provider?
  - id: nodeAction
    intent: Run an action on a universe node
    question: How do I restart or drain a node in a universe?
  - id: getNodeDetails
    intent: Get a universe node's details
    question: What are the details of a node in a universe?
  phrasing_ops: 11
  slug: yugabyte-node-instances-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The PA Collector API from Yugabyte — 4 operation(s) for pa collector.
  name: Yugabyte PA Collector API
  phrasing_intents:
  - id: listAllPACollectors
    intent: List performance archive collectors
    question: Which performance archive collectors are registered for my customer?
  - id: createPACollector
    intent: Create a performance archive collector
    question: How do I set up a brand-new PA collector for my customer account?
  - id: deletePACollector
    intent: Delete a performance archive collector
    question: How do I remove a performance archive collector?
  - id: getPACollector
    intent: Get a performance archive collector
    question: What metrics URL and scrape period does a PA collector use?
  - id: editPACollector
    intent: Update a performance archive collector
    question: How do I change the metrics URL or scrape period of an existing PA collector?
  - id: unregisterUniverse
    intent: Unregister a universe from a PA collector
    question: How do I unregister a universe from its performance archive collector?
  - id: checkRegistered
    intent: Check if a universe is registered with a PA collector
    question: Is my universe already registered with a performance archive collector?
  - id: registerUniverse
    intent: Register a universe with a PA collector
    question: How do I register a universe with a performance archive collector?
  phrasing_ops: 8
  slug: yugabyte-pa-collector-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The PackagesController API from Yugabyte — 1 operation(s) for packagescontroller.
  name: Yugabyte Packages Controller API
  phrasing_intents:
  - id: fetchPackage
    intent: Fetch a YugabyteDB package
    question: How do I download a YugabyteDB package for a given build?
  phrasing_ops: 1
  slug: yugabyte-packagescontroller-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Performance Advisor API from Yugabyte — 9 operation(s) for performance advisor.
  name: Yugabyte Performance Advisor API
  phrasing_intents:
  - id: pageAuditInfo
    intent: List performance recommendation state change audit events
    question: How do I audit the state changes of performance recommendations?
  - id: delete
    intent: Delete performance recommendations
    question: How do I delete stale performance recommendations?
  - id: hide
    intent: Hide performance recommendations
    question: How do I hide performance recommendations I don't care about?
  - id: page
    intent: List performance recommendations
    question: What performance recommendations does the advisor have?
  - id: resolve
    intent: Resolve performance recommendations
    question: How do I mark performance recommendations as resolved?
  - id: get
    intent: Get a performance recommendation
    question: What does a specific performance recommendation say?
  - id: getLatestRun
    intent: Get the last performance advisor run
    question: When did the performance advisor last run for my universe?
  - id: getSettings
    intent: Get a universe's performance advisor settings
    question: What performance advisor settings are configured for my universe?
  phrasing_ops: 10
  slug: yugabyte-performance-advisor-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The PITR management API from Yugabyte — 5 operation(s) for pitr management.
  name: Yugabyte PITR management API
  phrasing_intents:
  - id: cloneNamespace
    intent: Clone a namespace to a point in time
    question: Can I recover a lost namespace by cloning from a PITR snapshot?
  - id: createPitrConfig
    intent: Create a PITR config for a keyspace
    question: How do I set up PITR for a single keyspace?
  - id: performPitr
    intent: Restore a universe to a point in time
    question: How do I roll a universe back to a specific timestamp using PITR?
  - id: ListOfPitrConfigs
    intent: List PITR configs for a universe
    question: Which PITR configs exist for a universe?
  - id: deletePitrConfig
    intent: Delete a PITR config
    question: How do I remove a PITR config from a universe?
  - id: updatePitrConfig
    intent: Update an existing PITR config
    question: How do I extend the retention period of an existing PITR config?
  phrasing_ops: 6
  slug: yugabyte-pitr-management-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Platform Instance API from Yugabyte — 4 operation(s) for platform instance.
  name: Yugabyte Platform Instance API
  phrasing_intents:
  - id: createInstance
    intent: Create a platform instance
    question: How do I add a new platform instance to a cluster?
  - id: getLocal
    intent: Get the local platform instance
    question: Which instance is the local one in a cluster?
  - id: deleteInstance
    intent: Delete a platform instance
    question: How do I remove an instance from a cluster?
  - id: promoteInstance
    intent: Promote an instance to leader
    question: How do I promote an instance to leader?
  phrasing_ops: 4
  slug: yugabyte-platform-instance-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Platform Replication API from Yugabyte — 4 operation(s) for platform replication.
  name: Yugabyte Platform Replication API
  phrasing_intents:
  - id: listBackups
    intent: List backups for a cluster
    question: What backups exist for my YugabyteDB Anywhere cluster?
  - id: getBackupInfo
    intent: Get the replication schedule
    question: What is the current replication schedule for my cluster?
  - id: startPeriodicBackup
    intent: Start periodic backups
    question: How do I turn on periodic backups for my cluster?
  - id: stopPeriodicBackup
    intent: Stop periodic backups
    question: How do I stop periodic backups on my cluster?
  phrasing_ops: 4
  slug: yugabyte-platform-replication-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Preview API from Yugabyte — 2 operation(s) for preview.
  name: Yugabyte Preview API
  phrasing_intents:
  - id: getListOfImageBundles
    intent: List image bundles for a provider
    question: Which image bundles are available for my YugabyteDB Anywhere provider?
  - id: createImageBundle
    intent: Create an image bundle
    question: How do I add a new image bundle for a provider?
  - id: delete
    intent: Delete an image bundle
    question: How do I remove an image bundle?
  - id: getImageBundle
    intent: Get an image bundle
    question: What are the details of one image bundle?
  - id: editImageBundle
    intent: Update an image bundle
    question: How do I rename an existing image bundle?
  phrasing_ops: 5
  slug: yugabyte-preview-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: Manage projects within a YugabyteDB Aeon account. Projects provide organizational grouping for clusters, allow lists, and billing.
  name: Yugabyte Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects in an account
    question: Which projects exist in my Aeon account?
  phrasing_ops: 1
  slug: yugabyte-projects-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The RBAC management API from Yugabyte — 5 operation(s) for rbac management.
  name: Yugabyte RBAC management API
  phrasing_intents:
  - id: listPermissions
    intent: List RBAC permissions
    question: Which permissions can I assign to roles in YugabyteDB Anywhere?
  - id: listRoles
    intent: List RBAC roles
    question: What roles are defined in my YugabyteDB Anywhere customer?
  - id: createRole
    intent: Create a custom role
    question: How do I create a custom role with a set of permissions?
  - id: deleteRole
    intent: Delete a custom role
    question: How do I remove a custom role I no longer need?
  - id: getRole
    intent: Get a role's details
    question: What permissions does a particular role grant?
  - id: editRole
    intent: Edit a custom role
    question: How do I change the permissions of an existing role?
  - id: getRoleBindings
    intent: List role bindings
    question: Which users have which roles assigned?
  - id: setRoleBinding
    intent: Assign roles to a user
    question: How do I give a user a set of roles?
  phrasing_ops: 8
  slug: yugabyte-rbac-management-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: Manage read replicas for a cluster to serve low-latency read requests from remote regions without affecting the primary cluster workload.
  name: Yugabyte Read Replicas API
  phrasing_intents:
  - id: listReadReplicas
    intent: List read replicas on a cluster
    question: Which read replicas are configured on my cluster?
  - id: createReadReplica
    intent: Add a read replica to a cluster
    question: How do I add a read replica to my cluster in a new region?
  - id: deleteReadReplica
    intent: Remove all read replicas from a cluster
    question: Can I remove every read replica from a cluster at once?
  phrasing_ops: 3
  slug: yugabyte-read-replicas-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Region management API from Yugabyte — 5 operation(s) for region management.
  name: Yugabyte Region management API
  phrasing_intents:
  - id: createProviderRegion
    intent: Create a region in a cloud provider
    question: How do I add a new region to a cloud provider in YugabyteDB?
  - id: editProviderRegion
    intent: Edit a region in a cloud provider
    question: How do I change the zones of a region already in a cloud provider?
  - id: getRegion
    intent: List a cloud provider's regions
    question: Which regions are available in my cloud provider?
  - id: createRegion
    intent: Create a region (deprecated endpoint)
    question: Is there an older deprecated endpoint for creating a region with a VPC ID?
  - id: deleteRegion
    intent: Delete a region
    question: How do I remove a region from my cloud provider?
  - id: editRegion
    intent: Edit a region (deprecated endpoint)
    question: Can I still edit a region with the deprecated editRegion call?
  - id: listAllRegions
    intent: List regions across all providers
    question: What regions exist across every cloud provider in my account?
  phrasing_ops: 7
  slug: yugabyte-region-management-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Release management API from Yugabyte — 3 operation(s) for release management.
  name: Yugabyte Release management API
  phrasing_intents:
  - id: getListOfRegionReleases
    intent: List a provider's releases (deprecated)
    question: Which versions of YugabyteDB are available for a cloud provider?
  - id: getListOfReleases
    intent: List a customer's releases (deprecated)
    question: What YugabyteDB versions are available to my customer?
  - id: createRelease
    intent: Add a customer release from a storage URL
    question: How do I add a new YugabyteDB release to a customer?
  - id: refresh
    intent: Refresh a customer's release list
    question: How do I refresh the list of available releases for a customer?
  - id: deleteRelease
    intent: Delete a customer release (deprecated)
    question: Can I remove a release from a customer?
  - id: updateRelease
    intent: Update a customer release (deprecated)
    question: Can I edit a release that was added to a customer?
  phrasing_ops: 6
  slug: yugabyte-release-management-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: Restore a cluster from a previously created backup snapshot, enabling point-in-time recovery of database state.
  name: Yugabyte Restores API
  phrasing_intents:
  - id: restoreBackup
    intent: Restore a cluster from a backup
    question: How do I restore a cluster to an earlier backup snapshot?
  phrasing_ops: 1
  slug: yugabyte-restores-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Runtime configuration API from Yugabyte — 6 operation(s) for runtime configuration.
  name: Yugabyte Runtime configuration API
  phrasing_intents:
  - id: listScopes
    intent: List runtime configuration scopes
    question: Which runtime config scopes exist for my customer?
  - id: getConfig
    intent: List configuration entries for a scope
    question: What runtime config entries are set in a given scope?
  - id: deleteKey
    intent: Delete a runtime config key
    question: How do I remove a config key from a scope?
  - id: getConfigurationKey
    intent: Get a runtime config key
    question: What value is a specific runtime config key set to?
  - id: setKey
    intent: Update a runtime configuration key
    question: How do I change one key in a cluster's runtime config?
  - id: listFeatureFlags
    intent: List feature flag config values
    question: Which feature flags are enabled for my customer?
  - id: listKeyInfo
    intent: List mutable config keys with metadata
    question: Which config keys can be changed at runtime?
  - id: listKeys
    intent: List mutable config keys
    question: Which runtime config keys are mutable?
  phrasing_ops: 8
  slug: yugabyte-runtime-configuration-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Schedule management API from Yugabyte — 7 operation(s) for schedule management.
  name: Yugabyte Schedule management API
  phrasing_intents:
  - id: listSchedules
    intent: List backup schedules (deprecated)
    question: How do I list backup schedules with the older deprecated endpoint?
  - id: listSchedulesV2
    intent: List backup schedules with pagination
    question: Can I page through backup schedules with a filter and sort?
  - id: deleteSchedule
    intent: Delete a backup schedule (deprecated)
    question: How do I delete a backup schedule with the older deprecated call?
  - id: getSchedule
    intent: Get a backup schedule
    question: How do I read one backup schedule by its UUID?
  - id: editBackupScheduleV2
    intent: Edit a backup schedule (deprecated)
    question: How do I change a backup schedule's cron expression with the deprecated call?
  - id: deleteScheduleV2
    intent: Delete a backup schedule (deprecated V2)
    question: How do I delete a backup schedule through the V2 delete endpoint?
  - id: deleteBackupScheduleAsync
    intent: Delete a backup schedule asynchronously
    question: Can I delete a backup schedule without waiting for it to finish?
  - id: editBackupScheduleAsync
    intent: Edit a backup schedule asynchronously
    question: Can I change a backup schedule's frequency without waiting?
  phrasing_ops: 9
  slug: yugabyte-schedule-management-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Session Management API from Yugabyte — 9 operation(s) for session management.
  name: Yugabyte Session Management API
  phrasing_intents:
  - id: apiLogin
    intent: Log in to the YugabyteDB Admin UI
    question: How do I authenticate to the YugabyteDB Admin UI with my email and password?
  - id: appVersion
    intent: Get the YugabyteDB Admin UI version
    question: Which version of the YugabyteDB Admin UI is running?
  - id: customerCount
    intent: Count customers in the admin UI
    question: How many customers are registered in the YugabyteDB Admin UI?
  - id: getAdminNotifications
    intent: List admin notifications for a customer
    question: What notifications are waiting for me as an admin?
  - id: api_token
    intent: Regenerate a customer's API token
    question: How do I rotate a customer's API token?
  - id: getFilteredLogs
    intent: Search admin logs with a regex
    question: Can I search the admin logs for a pattern?
  - id: getLogs
    intent: Get the last N admin log lines
    question: What are the most recent lines of the admin log?
  - id: registerCustomer
    intent: Register a new customer and user
    question: How do I register a new customer and user in the admin UI?
  phrasing_ops: 9
  slug: yugabyte-session-management-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Support Bundle management API from Yugabyte — 5 operation(s) for support bundle management.
  name: Yugabyte Support Bundle management API
  phrasing_intents:
  - id: listSupportBundleComponents
    intent: List components available in a support bundle
    question: Which components can be included in a support bundle?
  - id: listSupportBundle
    intent: List support bundles for a universe
    question: What support bundles have been created for my universe?
  - id: createSupportBundle
    intent: Create a support bundle for a universe
    question: How do I create a support bundle for my universe?
  - id: estimateSupportBundleSize
    intent: Estimate a support bundle's size
    question: How big will a support bundle be before I create it?
  - id: deleteSupportBundle
    intent: Delete a support bundle
    question: How do I delete a support bundle?
  - id: getSupportBundle
    intent: Get a support bundle
    question: How do I check the status of a support bundle?
  - id: downloadSupportBundle
    intent: Download a support bundle
    question: How do I download a support bundle?
  phrasing_ops: 7
  slug: yugabyte-support-bundle-management-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Table Management API from Yugabyte — 8 operation(s) for table management.
  name: Yugabyte Table Management API
  phrasing_intents:
  - id: getAllNamespaces
    intent: List namespaces in a universe
    question: Which namespaces exist in my YugabyteDB universe?
  - id: getAllTables
    intent: List tables in a universe
    question: What tables are in my YugabyteDB universe?
  - id: createTable
    intent: Create a table in a universe
    question: How do I create a new table in a YugabyteDB universe?
  - id: dropTable
    intent: Drop a table
    question: How do I delete a table from my universe?
  - id: describeTable
    intent: Describe a table
    question: What are the details of a specific table in my universe?
  - id: alterTable
    intent: Alter a table
    question: How do I change a table's definition after it's created?
  - id: bulkImportData
    intent: Bulk import data into a table
    question: How do I bulk load data into a table from S3?
  - id: getAllTableSpaces
    intent: List tablespaces in a universe
    question: Which tablespaces exist in my universe?
  phrasing_ops: 12
  slug: yugabyte-table-management-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Tablet server management API from Yugabyte — 1 operation(s) for tablet server management.
  name: Yugabyte Tablet server management API
  phrasing_intents:
  - id: listTabletServers
    intent: List tablet servers in a universe
    question: Which tablet servers are running in my universe?
  phrasing_ops: 1
  slug: yugabyte-tablet-server-management-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: Operations for Telemetry Providers
  name: Yugabyte Telemetry Provider API
  phrasing_intents:
  - id: listTelemetryProviderTypes
    intent: List telemetry provider types
    question: Which telemetry providers can I configure for my YugabyteDB cluster?
  - id: listAllTelemetryProviders
    intent: List telemetry providers
    question: What telemetry providers are configured for my customer?
  - id: createTelemetry
    intent: Create a telemetry provider
    question: How do I send YugabyteDB telemetry to a third-party service?
  - id: deleteTelemetryProvider
    intent: Delete a telemetry provider
    question: How do I stop sending telemetry to a provider?
  - id: getTelemetryProvider
    intent: Get a telemetry provider
    question: How do I view one telemetry provider's configuration?
  phrasing_ops: 5
  slug: yugabyte-telemetry-provider-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Universe actions API from Yugabyte — 1 operation(s) for universe actions.
  name: Yugabyte Universe actions API
  phrasing_intents:
  - id: importUniverse
    intent: Import a universe (deprecated)
    question: Is there still a deprecated endpoint to import a universe?
  phrasing_ops: 1
  slug: yugabyte-universe-actions-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: CRUD operations for a Universe
  name: Yugabyte Universe API
  phrasing_intents:
  - id: deleteUniverse
    intent: Delete a YugabyteDB universe
    question: How do I delete a YugabyteDB universe?
  - id: getUniverse
    intent: Get a YugabyteDB universe
    question: What are the clusters and nodes in a YugabyteDB universe?
  - id: editUniverse
    intent: Edit a YugabyteDB universe's clusters
    question: How do I add or remove clusters from a universe?
  - id: createUniverse
    intent: Create a YugabyteDB universe
    question: How do I create a new YugabyteDB universe with several clusters?
  - id: pageListUniverses
    intent: List a customer's YugabyteDB universes
    question: Which YugabyteDB universes exist for my customer?
  - id: addCluster
    intent: Add a cluster to a YugabyteDB universe
    question: How do I add a read replica cluster to an existing universe?
  - id: deleteCluster
    intent: Delete an additional cluster from a universe
    question: How do I remove a read replica cluster from a universe?
  - id: getUniverseResources
    intent: Estimate resources for a universe
    question: How much CPU, memory and storage will a new universe use?
  phrasing_ops: 35
  slug: yugabyte-universe-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Universe CDC Management API from Yugabyte — 3 operation(s) for universe cdc management.
  name: Yugabyte Universe CDC Management API
  phrasing_intents:
  - id: listReplicationSlot
    intent: List CDC replication slots for a universe
    question: Which replication slots exist for a CDC-enabled universe?
  - id: listCdcStreams
    intent: List CDC streams for a universe
    question: What change data capture streams are set up on a universe?
  - id: createCdcStream
    intent: Create a CDC stream for a universe
    question: How do I start capturing changes from a CDC-enabled universe?
  - id: deleteCdcStream
    intent: Delete a CDC stream from a universe
    question: Can I remove a change data capture stream from a cluster?
  phrasing_ops: 4
  slug: yugabyte-universe-cdc-management-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Universe database management API from Yugabyte — 6 operation(s) for universe database management.
  name: Yugabyte Universe database management API
  phrasing_intents:
  - id: createUserInDB
    intent: Create a database user for a universe
    question: How do I create a database user for a universe?
  - id: runYsqlQueryUniverse
    intent: Run a YSQL query in a universe
    question: How do I run a YSQL query against a universe?
  - id: setDatabaseCredentials
    intent: Change a universe's database credentials
    question: How do I rotate the YSQL admin password of a universe?
  - id: configureYCQL
    intent: Enable or configure YCQL in a universe
    question: How do I turn on YCQL for a universe?
  - id: configureYSQL
    intent: Enable or configure YSQL in a universe
    question: How do I turn on YSQL for a universe?
  - id: runInShell
    intent: Run a shell command in a universe (deprecated)
    question: Can I still run shell commands in a universe?
  phrasing_ops: 6
  slug: yugabyte-universe-database-management-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Universe information API from Yugabyte — 11 operation(s) for universe information.
  name: Yugabyte Universe information API
  phrasing_intents:
  - id: getUniverseCostForAll
    intent: Estimate the cost of all universes
    question: How much would all of my universes cost to run?
  - id: getUniverseCost
    intent: Estimate the cost of one universe (deprecated)
    question: Can I still get a cost estimate for a single universe with the older endpoint?
  - id: healthCheckUniverse
    intent: Check a universe's health
    question: Is my universe healthy right now?
  - id: getMasterLeaderIP
    intent: Get a universe's master leader IP
    question: Which node is the master leader of my universe?
  - id: getLiveQueries
    intent: List live queries on a universe
    question: What queries are currently running on my universe?
  - id: getMasterInfos
    intent: List master server information
    question: What information is available about the master servers in a universe?
  - id: resetSlowQueries
    intent: Clear a universe's slow query log
    question: Can I clear the slow query log on a universe?
  - id: getSlowQueries
    intent: List slow queries on a universe
    question: Which queries are running slowly on my universe?
  phrasing_ops: 12
  slug: yugabyte-universe-information-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Universe management API from Yugabyte — 11 operation(s) for universe management.
  name: Yugabyte Universe management API
  phrasing_intents:
  - id: listUniverses
    intent: List universes in a customer account
    question: Which universes exist under my customer account?
  - id: deleteUniverse
    intent: Delete a universe
    question: How do I delete a universe I no longer need?
  - id: getUniverse
    intent: Get a universe
    question: What are the details of a specific universe?
  - id: configureUniverseAlerts
    intent: Configure alerts for a universe (deprecated)
    question: Can I still configure alerts on a universe with the old API?
  - id: setUniverseHelm3Compatible
    intent: Mark a universe as Helm 3-compatible (deprecated)
    question: Can I still flag a universe as Helm 3-compatible with the deprecated endpoint?
  - id: pauseUniverse
    intent: Pause a universe
    question: How do I pause a universe to save resources?
  - id: resumeUniverse
    intent: Resume a paused universe
    question: How do I unpause a universe that was paused?
  - id: setUniverseKey
    intent: Set a universe's encryption key
    question: How do I enable or rotate encryption at rest for a universe?
  phrasing_ops: 12
  slug: yugabyte-universe-management-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Universe node metadata (metamaster) API from Yugabyte — 6 operation(s) for universe node metadata (metamaster).
  name: Yugabyte Universe node metadata (metamaster) API
  phrasing_intents:
  - id: getMasterLBState
    intent: Check the master load balancer state
    question: Is master load balancing currently running for my universe?
  - id: getMasterAddresses
    intent: List addresses of a universe's master nodes
    question: Which addresses do the master nodes of my universe listen on?
  - id: getRedisServerAddresses
    intent: List addresses of a universe's Redis servers
    question: What addresses are my Redis servers listening on?
  - id: getYQLServerAddresses
    intent: List addresses of a universe's YQL servers
    question: Which addresses do the YQL servers of my universe use?
  - id: getYSQLServerAddresses
    intent: List addresses of a universe's YSQL servers
    question: What addresses are my YSQL servers listening on?
  - id: getUniverseMasterNodes
    intent: List a universe's master nodes
    question: Which master nodes belong to a universe?
  phrasing_ops: 6
  slug: yugabyte-universe-node-metadata-metamaster-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Universe performance suggestions API from Yugabyte — 3 operation(s) for universe performance suggestions.
  name: Yugabyte Universe performance suggestions API
  phrasing_intents:
  - id: getQueryDistributionSuggestions
    intent: Suggest how to improve query distribution
    question: How can I fix uneven query distribution across a universe?
  - id: getRangeHash
    intent: List hash indexes on timestamp columns
    question: Which hash indexes exist on timestamp columns in a universe?
  - id: getUnusedIndexes
    intent: List unused indexes in a universe
    question: Which indexes are unused across my universe?
  phrasing_ops: 3
  slug: yugabyte-universe-performance-suggestions-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Universe Upgrades Management API from Yugabyte — 20 operation(s) for universe upgrades management.
  name: Yugabyte Universe Upgrades Management API
  phrasing_intents:
  - id: modifyAuditLogging
    intent: Modify a universe's audit logging config
    question: How do I turn on audit logging for a universe?
  - id: upgradeCerts
    intent: Rotate a universe's certificates
    question: How do I rotate the client and server certificates in a universe?
  - id: upgradeDBVersion
    intent: Upgrade a universe's database version
    question: How do I upgrade a universe to a newer YugabyteDB version?
  - id: finalizeUpgrade
    intent: Finalize a universe's software upgrade
    question: How do I commit a software upgrade I've already run on a universe?
  - id: preFinalizeSoftwareUpgradeInfo
    intent: Get info before finalizing a software upgrade
    question: What checks does the software upgrade finalization need?
  - id: upgradeGFlags
    intent: Upgrade gflags in a universe
    question: How do I upgrade gflags for a universe with a rolling restart?
  - id: kubernetesToggleImmutableYbc
    intent: Toggle immutable YBC on a Kubernetes universe
    question: How do I switch a Kubernetes universe to use immutable YBC?
  - id: upgradeKubernetesOverrides
    intent: Upgrade Kubernetes overrides for a Kubernetes universe
    question: How do I upgrade the Kubernetes overrides on a Kubernetes universe?
  phrasing_ops: 20
  slug: yugabyte-universe-upgrades-management-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The UniverseClusterMutations API from Yugabyte — 4 operation(s) for universeclustermutations.
  name: Yugabyte Universe Cluster Mutations API
  phrasing_intents:
  - id: createAllClusters
    intent: Create a universe with multiple clusters
    question: How do I create a universe with both a primary and an async cluster?
  - id: updatePrimaryCluster
    intent: Update an existing universe's primary cluster
    question: How do I change the number of nodes in a universe's primary cluster?
  - id: createReadOnlyCluster
    intent: Add a read-only cluster to an existing universe
    question: How do I add a read-only cluster to a universe that already exists?
  - id: updateReadOnlyCluster
    intent: Update an existing universe's read-only cluster
    question: How do I resize the read-only cluster of a universe I already have?
  - id: deleteReadonlyCluster
    intent: Delete a universe's read-only cluster
    question: How do I remove the read-only cluster from a universe?
  phrasing_ops: 5
  slug: yugabyte-universeclustermutations-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Upload Release packages API from Yugabyte — 2 operation(s) for upload release packages.
  name: Yugabyte Upload Release packages API
  phrasing_intents:
  - id: uploadRelease
    intent: Upload a YugabyteDB release package
    question: How do I upload a YugabyteDB release package to a customer?
  - id: getUploadRelease
    intent: Get an uploaded release package
    question: What metadata was recorded for an uploaded release package?
  phrasing_ops: 2
  slug: yugabyte-upload-release-packages-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The User Management API from Yugabyte — 6 operation(s) for user management.
  name: Yugabyte User Management API
  phrasing_intents:
  - id: resetUserPassword
    intent: Reset a customer's password
    question: How do I reset a customer's password?
  - id: listUsers
    intent: List users in a customer
    question: Who are the users in a customer's YugabyteDB cluster?
  - id: createUser
    intent: Create a user in a customer
    question: How do I add a new user to a customer's cluster?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from a customer?
  - id: getUserDetails
    intent: Get a user's details
    question: What role and timezone does a specific user have?
  - id: updateUserRole
    intent: Change a user's role (deprecated)
    question: Is there a deprecated way to change a user's role?
  - id: changePassword
    intent: Change a user's password (deprecated)
    question: Is there a deprecated endpoint for a user to change their own password?
  - id: retrieveOIDCAuthToken
    intent: Get an OIDC auth token for a user
    question: How do I get an OIDC auth token for a user?
  phrasing_ops: 9
  slug: yugabyte-user-management-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: YBA Instance operations
  name: Yugabyte YBA Instance API
  phrasing_intents:
  - id: GetYBAInstanceInfo
    intent: Get YugabyteDB Anywhere instance info
    question: Which version of YugabyteDB Anywhere is my instance running?
  phrasing_ops: 1
  slug: yugabyte-yba-instance-api
- baseURL: https://cloud.yugabyte.com/api/public/v1
  baseurl_source: declared
  description: The Ybc Management API from Yugabyte — 5 operation(s) for ybc management.
  name: Yugabyte Ybc Management API
  phrasing_intents:
  - id: disableYbc
    intent: Disable YugaByte Cloud on a universe
    question: How do I turn off YugaByte Cloud on a universe's nodes?
  - id: installYbc
    intent: Install YugaByte Cloud on a universe
    question: How do I install YugaByte Cloud on a universe's nodes?
  - id: upgradeYbc
    intent: Upgrade YugaByte Cloud on a universe
    question: How do I upgrade YugaByte Cloud on a universe's nodes?
  - id: upgradeYbcGflags
    intent: Upgrade YBController flags on a universe
    question: How do I push a YBController gflag upgrade to a universe's nodes?
  - id: setThrottleParams
    intent: Set backup restore throttle limits
    question: Can I cap disk reads and writes during a backup?
  phrasing_ops: 5
  slug: yugabyte-ybc-management-api
artifact_total: 100
collections:
- collection_type: open
  name: Yugabyte Cloud backup-info API
  slug: open-yugabyte-backup-info-api
- collection_type: open
  name: Yugabyte Cloud backup-info cluster API
  slug: open-yugabyte-cluster-api
- collection_type: open
  name: Yugabyte Cloud backup-info cluster-info API
  slug: open-yugabyte-cluster-info-api
- collection_type: open
  name: Yugabyte Cloud backup-info pitr-info API
  slug: open-yugabyte-pitr-info-api
- collection_type: open
  name: Yugabyte Cloud backup-info restore-info API
  slug: open-yugabyte-restore-info-api
- collection_type: open
  name: Yugabyte Cloud backup-info voyager-info API
  slug: open-yugabyte-voyager-info-api
- collection_type: open
  name: Yugabyte Cloud backup-info voyager-metrics API
  slug: open-yugabyte-voyager-metrics-api
- collection_type: open
  name: Yugabyte Cloud backup-info Xcluster Metrics API
  slug: open-yugabyte-xcluster-metrics-api
- collection_type: open
  name: Yugabyte Cloud backup-info Xcluster Namespace Details API
  slug: open-yugabyte-xcluster-namespace-details-api
common:
- group: commercial
  href: https://artifacts.apis.io/yugabyte/plans/yugabyte-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yugabyte-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.yugabyte.com/
- group: other
  href: https://artifacts.apis.io/yugabyte/overlays/yugabyte-yugabyted-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/yugabyte-yugabyted-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.yugabyte.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.yugabyte.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.yugabyte.com/docs/managed-apis/9u5yqnccbe8lk-yugabyte-db-aeon-rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.yugabyte.com/stable/quick-start/
- group: operate
  title: ''
  type: Support
  url: https://forum.yugabyte.com/
- group: company
  title: ''
  type: Blog
  url: https://www.yugabyte.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yugabyte
- group: commercial
  title: ''
  type: Pricing
  url: https://www.yugabyte.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://cloud.yugabyte.com/signup
- group: start
  title: ''
  type: Login
  url: https://cloud.yugabyte.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.yugabyte.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yugabyte.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://yugabytedb.statuspage.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.yugabyte.com/stable/releases/
- group: auth
  title: ''
  type: TrustCenter
  url: https://compliance.yugabyte.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.yugabyte.com/compliance/
- group: build
  href: https://artifacts.apis.io/yugabyte/packages/yugabyte-packages.yml
  title: ''
  type: Packages
  url: packages/yugabyte-packages.yml
- group: build
  href: https://artifacts.apis.io/yugabyte/packages/yugabyte-packages.yml
  title: ''
  type: SDKs
  url: packages/yugabyte-packages.yml
- group: build
  href: https://artifacts.apis.io/yugabyte/cli/yugabyte-cli.yml
  title: ''
  type: CLI
  url: cli/yugabyte-cli.yml
- group: auth
  href: https://artifacts.apis.io/yugabyte/authentication/yugabyte-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yugabyte-authentication.yml
- group: agent
  href: https://artifacts.apis.io/yugabyte/mcp/yugabyte-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/yugabyte-mcp.yml
- group: agent
  href: https://artifacts.apis.io/yugabyte/llms/yugabyte-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yugabyte-llms.txt
- group: agent
  href: https://artifacts.apis.io/yugabyte/well-known/yugabyte-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yugabyte-well-known.yml
- group: design
  href: https://artifacts.apis.io/yugabyte/errors/yugabyte-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yugabyte-problem-types.yml
- group: design
  href: https://artifacts.apis.io/yugabyte/conventions/yugabyte-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yugabyte-conventions.yml
- group: design
  href: https://artifacts.apis.io/yugabyte/lifecycle/yugabyte-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/yugabyte-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/yugabyte/lifecycle/yugabyte-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/yugabyte-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/yugabyte/conformance/yugabyte-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yugabyte-conformance.yml
- group: design
  href: https://artifacts.apis.io/yugabyte/data-model/yugabyte-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yugabyte-data-model.yml
- group: operate
  href: https://artifacts.apis.io/yugabyte/changelog/yugabyte-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/yugabyte-changelog.yml
- group: auth
  href: https://artifacts.apis.io/yugabyte/security/yugabyte-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yugabyte-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/yugabyte/agentic-access/yugabyte-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yugabyte-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/yugabyte/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/yugabyte/terms/yugabyte-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yugabyte-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/yugabyte/privacy/yugabyte-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yugabyte-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/yugabyte/eligibility/yugabyte-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/yugabyte-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/yugabyte/ai-preferences/yugabyte-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/yugabyte-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/yugabyte/data-license/yugabyte-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/yugabyte-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/yugabyte/meko-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/yugabyte/meko
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/yugabyte/canned-agents
crds:
- name: yugabytedb backup schedule
  url: https://artifacts.apis.io/yugabyte/crd/yugabytedb-backup-schedule.yaml
- name: yugabytedb backup
  url: https://artifacts.apis.io/yugabyte/crd/yugabytedb-backup.yaml
- name: yugabytedb dr config
  url: https://artifacts.apis.io/yugabyte/crd/yugabytedb-dr-config.yaml
- name: yugabytedb pitr config
  url: https://artifacts.apis.io/yugabyte/crd/yugabytedb-pitr-config.yaml
- name: yugabytedb release
  url: https://artifacts.apis.io/yugabyte/crd/yugabytedb-release.yaml
- name: yugabytedb restore job
  url: https://artifacts.apis.io/yugabyte/crd/yugabytedb-restore-job.yaml
- name: yugabytedb storage config
  url: https://artifacts.apis.io/yugabyte/crd/yugabytedb-storage-config.yaml
- name: yugabytedb support bundle
  url: https://artifacts.apis.io/yugabyte/crd/yugabytedb-support-bundle.yaml
- name: yugabytedb ybcertificate
  url: https://artifacts.apis.io/yugabyte/crd/yugabytedb-ybcertificate.yaml
- name: yugabytedb ybplatform
  url: https://artifacts.apis.io/yugabyte/crd/yugabytedb-ybplatform.yaml
- name: yugabytedb ybprovider
  url: https://artifacts.apis.io/yugabyte/crd/yugabytedb-ybprovider.yaml
- name: yugabytedb ybuniverse
  url: https://artifacts.apis.io/yugabyte/crd/yugabytedb-ybuniverse.yaml
created: '2026-07-17'
description: 'Yugabyte is the company behind YugabyteDB, an open source (Apache 2.0), PostgreSQL-compatible distributed SQL database built for cloud-native and mission-critical applications. It pairs PostgreSQL wire-compatibility (the YSQL API) and a Cassandra-inspired API (YCQL) with horizontal scalability, built-in resilience, automatic sharding, and automatic failover across multi-region and multi-cloud deployments. Yugabyte ships the database in three form factors: self-managed YugabyteDB, YugabyteDB Anywhere for private and hybrid clouds, and YugabyteDB Aeon, a fully managed database-as-a-service. Developers integrate through PostgreSQL-compatible smart drivers, the YugabyteDB Aeon REST management API, the open source ybm CLI, a Terraform provider, and the yugabyted local admin API.'
finops:
- has_sources: true
  method: derived
  name: Yugabyte Finops
  primary_unit: gb
  service_category: ''
  slug: yugabyte-finops
  template: false
image: https://github.com/yugabyte.png
layout: provider
modified: '2026-07-21'
name: Yugabyte
nav: Providers
network: true
overview: 'Yugabyte publishes 73 API contracts, indexed on the [APIs.io](https://apis.io/) network as 82 APIs, including Backup Info API, Cluster API, Cluster Info API, and 79 more. Tagged areas include Company, Database, Distributed SQL, PostgreSQL, and Cloud.


  The Yugabyte catalog on APIs.io includes 1 Spectral governance ruleset.


  Yugabyte''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 37 more developer resources.'
plans:
- name: Yugabyte Plans Pricing
  plan_count: 12
  slug: yugabyte-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Yugabyte API Rules
  rule_count: 63
  severity_counts:
    error: 36
    hint: 0
    info: 7
    warn: 20
  slug: yugabyte-rules
score:
  band: exemplar
  composite: 69.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 63.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.86
  coverage:
    artifact_dirs: 39
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 18.2
    contract_quality: 55.4
    developer_ergonomics: 73.8
    discoverability: 78.6
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 69.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 11.1
      derived: 6
      marker_coverage: 7.4
      total: 81
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/yugabyte/yugabyte-2026-08-17T083024.png
security:
- kind: authentication
  name: Yugabyte Authentication
  slug: yugabyte-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Yugabyte Domain Security
  slug: yugabyte-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Yugabyte Trust Center
  slug: yugabyte-trust-center
  summary_line: SOC 2 Type II, SOC 3, ISO 27001, PCI DSS Level 1
skill_count: 2
skills:
- name: Diagnose YugabyteDB query performance
  slug: yugabyte-diagnose-query-performance
  url: https://artifacts.apis.io/yugabyte/skills/yugabyte-diagnose-query-performance.md
- name: Inspect YugabyteDB cluster health
  slug: yugabyte-inspect-cluster-health
  url: https://artifacts.apis.io/yugabyte/skills/yugabyte-inspect-cluster-health.md
slug: yugabyte
tags:
- Company
- Database
- Distributed SQL
- PostgreSQL
- Cloud
- Database-as-a-Service
- Open Source
- SQL
- Data
- Infrastructure
website: https://www.yugabyte.com/
---
