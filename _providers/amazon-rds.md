---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 167
  human_in_the_loop: 11
  name: Amazon RDS Agentic Access
  operation_count: 168
  slug: amazon-rds-agentic-access
  summary_line: 168 operations · 167 acting · 11 human-in-the-loop
api_count: 27
apis:
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing Aurora database clusters
  name: Amazon RDS DB Clusters API
  phrasing_intents:
  - id: CreateDBCluster
    intent: Create an Aurora or Multi-AZ DB cluster
    question: How do I create a new Aurora DB cluster?
  - id: DeleteDBCluster
    intent: Delete a DB cluster
    question: How do I delete a DB cluster I no longer need?
  - id: DescribeDBClusters
    intent: Describe DB clusters
    question: What are the details of my Aurora DB clusters?
  - id: ModifyDBCluster
    intent: Modify a DB cluster's settings
    question: How do I change the backup retention period of a DB cluster?
  - id: RestoreDBClusterFromS3
    intent: Restore an Aurora cluster from MySQL data in S3
    question: How do I restore an Aurora MySQL cluster from MySQL backups stored in an S3 bucket?
  - id: RestoreDBClusterFromSnapshot
    intent: Restore a DB cluster from a snapshot
    question: Can I restore an Aurora cluster from a snapshot into a different VPC?
  - id: RestoreDBClusterToPointInTime
    intent: Restore a DB cluster to a point in time
    question: Can I restore an Aurora cluster to a point before a failed change?
  - id: StartDBCluster
    intent: Start a stopped Aurora cluster
    question: How do I restart an Aurora cluster I stopped?
  phrasing_ops: 9
  slug: amazon-rds-db-clusters-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: Operations for describing available database engine versions
  name: Amazon RDS DB Engine Versions API
  phrasing_intents:
  - id: DescribeDBEngineVersions
    intent: Describe a DB engine version
    question: What does a given version of MySQL or PostgreSQL on RDS support?
  phrasing_ops: 1
  slug: amazon-rds-db-engine-versions-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: Operations for creating, managing, and deleting RDS database instances
  name: Amazon RDS DB Instances API
  phrasing_intents:
  - id: CreateDBInstance
    intent: Create a DB instance
    question: How do I provision a new RDS database instance?
  - id: DeleteDBInstance
    intent: Delete a DB instance
    question: How do I delete a database instance I no longer need?
  - id: DescribeDBInstances
    intent: Describe DB instances
    question: What is the status of my provisioned RDS instances?
  - id: ModifyDBInstance
    intent: Modify a DB instance's settings
    question: How do I change the storage or instance class of a running DB instance?
  - id: RestoreDBInstanceFromDBSnapshot
    intent: Restore a DB instance from a snapshot
    question: How do I restore a DB snapshot to a new DB instance?
  - id: RestoreDBInstanceFromS3
    intent: Restore a MySQL DB from S3
    question: How do I restore a MySQL database from backup files stored in S3?
  - id: RestoreDBInstanceToPointInTime
    intent: Restore a DB to a point in time
    question: How do I restore a stopped DB instance to a point in time before it was stopped?
  - id: StartDBInstance
    intent: Start a stopped DB instance
    question: How do I start a DB instance that was stopped?
  phrasing_ops: 10
  slug: amazon-rds-db-instances-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing database snapshots
  name: Amazon RDS DB Snapshots API
  phrasing_intents:
  - id: CreateDBSnapshot
    intent: Create a snapshot of a DB instance
    question: How do I back up a running RDS instance by taking a snapshot?
  - id: DeleteDBSnapshot
    intent: Delete a DB snapshot
    question: How do I remove an old snapshot I no longer need?
  - id: DescribeDBSnapshots
    intent: List or describe DB snapshots
    question: Which snapshots exist for one of my DB instances?
  - id: ModifyDBSnapshot
    intent: Upgrade a manual DB snapshot to a newer engine version
    question: How do I upgrade a manual snapshot to a newer MySQL version?
  phrasing_ops: 4
  slug: amazon-rds-db-snapshots-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Activity Stream API from Amazon RDS — 3 operation(s) for rds activity stream.
  name: Amazon RDS Rds Activity Stream API
  phrasing_intents:
  - id: ModifyActivityStream
    intent: Lock or unlock a database activity stream audit policy
    question: Can I edit the audit policy of a locked database activity stream?
  - id: StartActivityStream
    intent: Start a database activity stream
    question: How do I start monitoring database activity with an activity stream?
  - id: StopActivityStream
    intent: Stop a database activity stream
    question: How do I stop a database activity stream I no longer need?
  phrasing_ops: 3
  slug: amazon-rds-activity-stream-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Blue Green Deployment API from Amazon RDS — 3 operation(s) for rds blue green deployment.
  name: Amazon RDS Rds Blue Green Deployment API
  phrasing_intents:
  - id: CreateBlueGreenDeployment
    intent: Create a blue/green deployment
    question: How do I stage a production database upgrade in a green environment?
  - id: DeleteBlueGreenDeployment
    intent: Delete a blue/green deployment
    question: How do I tear down a blue/green deployment?
  - id: DescribeBlueGreenDeployments
    intent: Describe blue/green deployments
    question: What is the status of my blue/green deployments?
  phrasing_ops: 3
  slug: amazon-rds-blue-green-deployment-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Custom Db Engine Version API from Amazon RDS — 3 operation(s) for rds custom db engine version.
  name: Amazon RDS Rds Custom Db Engine Version API
  phrasing_intents:
  - id: CreateCustomDBEngineVersion
    intent: Create a custom DB engine version
    question: How do I create a custom Oracle engine version for RDS Custom?
  - id: DeleteCustomDBEngineVersion
    intent: Delete a custom DB engine version
    question: How do I remove a custom engine version I no longer use?
  - id: ModifyCustomDBEngineVersion
    intent: Change a custom engine version's status
    question: How do I make a custom engine version available or inactive?
  phrasing_ops: 3
  slug: amazon-rds-custom-db-engine-version-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Db Capacity Reservation API from Amazon RDS — 4 operation(s) for rds db capacity reservation.
  name: Amazon RDS Rds Db Capacity Reservation API
  phrasing_intents:
  - id: CancelDBCapacityReservation
    intent: Cancel a DB capacity reservation
    question: How do I release reserved capacity for DB instances I no longer need?
  - id: CreateDBCapacityReservation
    intent: Reserve capacity for DB instances
    question: How do I reserve compute and memory capacity for DB instances across Availability Zones?
  - id: DescribeDBCapacityReservations
    intent: Describe DB capacity reservations
    question: Which DB capacity reservations do I have in my account?
  - id: ModifyDBCapacityReservation
    intent: Change a DB capacity reservation
    question: How do I extend the end date of an existing capacity reservation?
  phrasing_ops: 4
  slug: amazon-rds-db-capacity-reservation-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Db Cluster Endpoint API from Amazon RDS — 4 operation(s) for rds db cluster endpoint.
  name: Amazon RDS Rds Db Cluster Endpoint API
  phrasing_intents:
  - id: CreateDBClusterEndpoint
    intent: Create a custom endpoint for an Aurora cluster
    question: How do I create a reader endpoint for an Aurora DB cluster?
  - id: DeleteDBClusterEndpoint
    intent: Delete a custom Aurora cluster endpoint
    question: How do I remove a custom endpoint from an Aurora DB cluster?
  - id: DescribeDBClusterEndpoints
    intent: List endpoints of an Aurora DB cluster
    question: Which endpoints exist for my Aurora DB cluster?
  - id: ModifyDBClusterEndpoint
    intent: Change a custom Aurora cluster endpoint
    question: How do I change which instances a custom Aurora cluster endpoint routes to?
  phrasing_ops: 4
  slug: amazon-rds-db-cluster-endpoint-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Db Cluster Parameter Group API from Amazon RDS — 5 operation(s) for rds db cluster parameter group.
  name: Amazon RDS Rds Db Cluster Parameter Group API
  phrasing_intents:
  - id: CreateDBClusterParameterGroup
    intent: Create a DB cluster parameter group
    question: How do I create a parameter group for all instances in an Aurora cluster?
  - id: DeleteDBClusterParameterGroup
    intent: Delete a DB cluster parameter group
    question: Can I delete a cluster parameter group that is still attached to a DB cluster?
  - id: DescribeDBClusterParameterGroups
    intent: List DB cluster parameter groups
    question: Which parameter groups exist for my Aurora clusters?
  - id: ModifyDBClusterParameterGroup
    intent: Change parameters in a DB cluster group
    question: How do I change a parameter value across every instance in a cluster?
  - id: ResetDBClusterParameterGroup
    intent: Reset a DB cluster parameter group to defaults
    question: How do I reset all cluster parameters back to their defaults?
  phrasing_ops: 5
  slug: amazon-rds-db-cluster-parameter-group-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Db Cluster Snapshot API from Amazon RDS — 3 operation(s) for rds db cluster snapshot.
  name: Amazon RDS Rds Db Cluster Snapshot API
  phrasing_intents:
  - id: CreateDBClusterSnapshot
    intent: Snapshot a DB cluster
    question: How do I back up an Aurora DB cluster before upgrading it?
  - id: DeleteDBClusterSnapshot
    intent: Delete a DB cluster snapshot
    question: How do I remove an old cluster snapshot?
  - id: DescribeDBClusterSnapshots
    intent: List snapshots of an Aurora cluster
    question: Which snapshots exist for my Aurora cluster?
  phrasing_ops: 3
  slug: amazon-rds-db-cluster-snapshot-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Db Parameter Group API from Amazon RDS — 5 operation(s) for rds db parameter group.
  name: Amazon RDS Rds Db Parameter Group API
  phrasing_intents:
  - id: CreateDBParameterGroup
    intent: Create a DB parameter group
    question: How do I create a parameter group for my RDS instances?
  - id: DeleteDBParameterGroup
    intent: Delete a DB parameter group
    question: Can I delete a parameter group that's still attached to an instance?
  - id: DescribeDBParameterGroups
    intent: List DB parameter groups
    question: Which parameter groups exist in my account?
  - id: ModifyDBParameterGroup
    intent: Change parameters in a DB parameter group
    question: How do I change a setting in a parameter group?
  - id: ResetDBParameterGroup
    intent: Reset a DB parameter group to defaults
    question: How do I reset a parameter group back to the engine defaults?
  phrasing_ops: 5
  slug: amazon-rds-db-parameter-group-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Db Proxy API from Amazon RDS — 4 operation(s) for rds db proxy.
  name: Amazon RDS Rds Db Proxy API
  phrasing_intents:
  - id: CreateDBProxy
    intent: Create a database proxy
    question: How do I create a DB proxy to route connections to my RDS databases?
  - id: DeleteDBProxy
    intent: Delete a database proxy
    question: How do I remove a DB proxy I no longer need?
  - id: DescribeDBProxies
    intent: Describe database proxies
    question: Which DB proxies exist in my account?
  - id: ModifyDBProxy
    intent: Modify a database proxy
    question: How do I rename an existing DB proxy?
  phrasing_ops: 4
  slug: amazon-rds-db-proxy-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Db Proxy Endpoint API from Amazon RDS — 4 operation(s) for rds db proxy endpoint.
  name: Amazon RDS Rds Db Proxy Endpoint API
  phrasing_intents:
  - id: CreateDBProxyEndpoint
    intent: Create a DB proxy endpoint
    question: How do I create a read/write endpoint for a DB proxy in a different VPC?
  - id: DeleteDBProxyEndpoint
    intent: Delete a DB proxy endpoint
    question: How do I stop a DB proxy from accepting connections by deleting its endpoint?
  - id: DescribeDBProxyEndpoints
    intent: Describe DB proxy endpoints
    question: Which endpoints does a DB proxy have, and which VPC subnet is each in?
  - id: ModifyDBProxyEndpoint
    intent: Modify a DB proxy endpoint
    question: Can I change the VPC security groups a DB proxy endpoint uses?
  phrasing_ops: 4
  slug: amazon-rds-db-proxy-endpoint-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Db Proxy Target API from Amazon RDS — 3 operation(s) for rds db proxy target.
  name: Amazon RDS Rds Db Proxy Target API
  phrasing_intents:
  - id: DeregisterDBProxyTargets
    intent: Remove database targets from a DB proxy group
    question: How do I take a DB instance out of a DB proxy target group?
  - id: DescribeDBProxyTargets
    intent: List database targets in a DB proxy group
    question: Which instances and clusters are in a DB proxy target group?
  - id: RegisterDBProxyTargets
    intent: Add database targets to a DB proxy group
    question: How do I add an instance to a DB proxy target group?
  phrasing_ops: 3
  slug: amazon-rds-db-proxy-target-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Db Security Group API from Amazon RDS — 3 operation(s) for rds db security group.
  name: Amazon RDS Rds Db Security Group API
  phrasing_intents:
  - id: CreateDBSecurityGroup
    intent: Create a DB security group
    question: How do I create a security group to control access to my EC2-Classic DB instances?
  - id: DeleteDBSecurityGroup
    intent: Delete a DB security group
    question: How do I remove a DB security group I no longer use?
  - id: DescribeDBSecurityGroups
    intent: Describe DB security groups
    question: Which DB security groups exist in my account?
  phrasing_ops: 3
  slug: amazon-rds-db-security-group-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Db Shard Group API from Amazon RDS — 4 operation(s) for rds db shard group.
  name: Amazon RDS Rds Db Shard Group API
  phrasing_intents:
  - id: CreateDBShardGroup
    intent: Create an Aurora Limitless Database shard group
    question: How do I create a shard group for an Aurora Limitless Database cluster?
  - id: DeleteDBShardGroup
    intent: Delete an Aurora Limitless Database shard group
    question: How do I delete a shard group from an Aurora Limitless Database cluster?
  - id: DescribeDBShardGroups
    intent: List Aurora Limitless Database shard groups
    question: Which shard groups exist on my Aurora Limitless Database cluster?
  - id: ModifyDBShardGroup
    intent: Change an Aurora Limitless Database shard group's capacity
    question: How do I raise the maximum capacity of an existing shard group?
  phrasing_ops: 4
  slug: amazon-rds-db-shard-group-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Db Subnet Group API from Amazon RDS — 4 operation(s) for rds db subnet group.
  name: Amazon RDS Rds Db Subnet Group API
  phrasing_intents:
  - id: CreateDBSubnetGroup
    intent: Create a DB subnet group
    question: How do I create a subnet group for my RDS instances?
  - id: DeleteDBSubnetGroup
    intent: Delete a DB subnet group
    question: How do I remove a DB subnet group I no longer use?
  - id: DescribeDBSubnetGroups
    intent: Describe DB subnet groups
    question: Which DB subnet groups exist in my account?
  - id: ModifyDBSubnetGroup
    intent: Replace the subnets in a DB subnet group
    question: How do I change the subnets in an existing DB subnet group?
  phrasing_ops: 4
  slug: amazon-rds-db-subnet-group-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Event Subscription API from Amazon RDS — 4 operation(s) for rds event subscription.
  name: Amazon RDS Rds Event Subscription API
  phrasing_intents:
  - id: CreateEventSubscription
    intent: Subscribe to RDS events
    question: How do I get RDS events pushed to an SNS topic?
  - id: DeleteEventSubscription
    intent: Delete an RDS event subscription
    question: How do I stop getting RDS events by deleting a subscription?
  - id: DescribeEventSubscriptions
    intent: List RDS event subscriptions
    question: Which RDS event subscriptions exist for my account?
  - id: ModifyEventSubscription
    intent: Change an RDS event subscription
    question: How do I change the SNS topic an event subscription sends to?
  phrasing_ops: 4
  slug: amazon-rds-event-subscription-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Export Task API from Amazon RDS — 3 operation(s) for rds export task.
  name: Amazon RDS Rds Export Task API
  phrasing_intents:
  - id: CancelExportTask
    intent: Cancel an export to S3
    question: How do I stop an export of a snapshot or cluster to S3?
  - id: DescribeExportTasks
    intent: Describe snapshot or cluster exports to S3
    question: Has my RDS snapshot export to S3 finished?
  - id: StartExportTask
    intent: Export a snapshot or cluster to S3
    question: How do I export an RDS snapshot to an S3 bucket?
  phrasing_ops: 3
  slug: amazon-rds-export-task-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Global Cluster API from Amazon RDS — 4 operation(s) for rds global cluster.
  name: Amazon RDS Rds Global Cluster API
  phrasing_intents:
  - id: CreateGlobalCluster
    intent: Create an Aurora global database cluster
    question: How do I create a global database cluster that spans multiple AWS Regions?
  - id: DeleteGlobalCluster
    intent: Delete an Aurora global database cluster
    question: How do I delete a global database cluster?
  - id: DescribeGlobalClusters
    intent: Describe Aurora global database clusters
    question: What global database clusters exist in my account?
  - id: ModifyGlobalCluster
    intent: Modify an Aurora global database cluster
    question: How do I upgrade the engine version of a global cluster?
  phrasing_ops: 4
  slug: amazon-rds-global-cluster-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Integration API from Amazon RDS — 4 operation(s) for rds integration.
  name: Amazon RDS Rds Integration API
  phrasing_intents:
  - id: CreateIntegration
    intent: Create a zero-ETL Redshift integration
    question: How do I replicate an Aurora database into a Redshift data warehouse without ETL?
  - id: DeleteIntegration
    intent: Delete a zero-ETL Redshift integration
    question: How do I stop and remove a zero-ETL integration?
  - id: DescribeIntegrations
    intent: Describe zero-ETL Redshift integrations
    question: Which zero-ETL integrations exist for my Redshift replication?
  - id: ModifyIntegration
    intent: Modify a zero-ETL Redshift integration
    question: How do I change the data filter on an existing zero-ETL integration?
  phrasing_ops: 4
  slug: amazon-rds-integration-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Operations API from Amazon RDS — 63 operation(s) for rds operations.
  name: Amazon RDS Rds Operations API
  phrasing_intents:
  - id: AuthorizeDBSecurityGroupIngress
    intent: Allow EC2 or IP access to a DB security group
    question: How do I let an EC2 instance connect to my DB security group?
  - id: BacktrackDBCluster
    intent: Backtrack an Aurora DB cluster to a time
    question: Can I roll an Aurora MySQL DB cluster back to a point in time without creating a new cluster?
  - id: CopyDBClusterParameterGroup
    intent: Copy a DB cluster parameter group
    question: How do I duplicate a custom Aurora DB cluster parameter group?
  - id: CopyDBClusterSnapshot
    intent: Copy a DB cluster snapshot
    question: How do I copy an Aurora cluster snapshot to another region?
  - id: CopyDBParameterGroup
    intent: Copy a DB parameter group
    question: How do I duplicate an existing parameter group?
  - id: CopyDBSnapshot
    intent: Copy a DB snapshot
    question: How do I create a copy of a DB snapshot?
  - id: CopyOptionGroup
    intent: Copy an option group
    question: How do I duplicate a custom option group?
  - id: DownloadDBLogFilePortion
    intent: Download a portion of a DB log file
    question: How do I download the last 100 lines of a DB log file?
  phrasing_ops: 69
  slug: amazon-rds-operations-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Option Group API from Amazon RDS — 4 operation(s) for rds option group.
  name: Amazon RDS Rds Option Group API
  phrasing_intents:
  - id: CreateOptionGroup
    intent: Create an option group for an engine
    question: How do I group options like TDE or SQL Server Agent together for an RDS engine?
  - id: DeleteOptionGroup
    intent: Delete an option group
    question: Can I delete a default option group?
  - id: DescribeOptionGroups
    intent: List option groups for an engine
    question: Which option groups exist for a given database engine?
  - id: ModifyOptionGroup
    intent: Add or remove options in an option group
    question: How do I add a new option to an existing option group?
  phrasing_ops: 4
  slug: amazon-rds-option-group-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Role API from Amazon RDS — 4 operation(s) for rds role.
  name: Amazon RDS Rds Role API
  phrasing_intents:
  - id: AddRoleToDBCluster
    intent: Associate an IAM role with a DB cluster
    question: How do I let an IAM role access an Aurora DB cluster?
  - id: AddRoleToDBInstance
    intent: Associate an IAM role with a DB instance
    question: How do I grant an IAM role access to a DB instance?
  - id: RemoveRoleFromDBCluster
    intent: Disassociate an IAM role from a DB cluster
    question: How do I revoke an IAM role from an Aurora DB cluster?
  - id: RemoveRoleFromDBInstance
    intent: Disassociate an IAM role from a DB instance
    question: How do I stop an IAM role from accessing a DB instance?
  phrasing_ops: 4
  slug: amazon-rds-role-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Tag API from Amazon RDS — 3 operation(s) for rds tag.
  name: Amazon RDS Rds Tag API
  phrasing_intents:
  - id: AddTagsToResource
    intent: Tag an RDS resource
    question: How do I tag an RDS instance for cost allocation?
  - id: ListTagsForResource
    intent: List tags on an RDS resource
    question: Which tags are on a given RDS resource?
  - id: RemoveTagsFromResource
    intent: Untag an RDS resource
    question: How do I remove a tag from an RDS resource?
  phrasing_ops: 3
  slug: amazon-rds-tag-api
- baseURL: https://rds.amazonaws.com
  baseurl_source: declared
  description: The Rds Tenant Database API from Amazon RDS — 4 operation(s) for rds tenant database.
  name: Amazon RDS Rds Tenant Database API
  phrasing_intents:
  - id: CreateTenantDatabase
    intent: Create a tenant database in a CDB
    question: How do I create a tenant database inside an Oracle container database?
  - id: DeleteTenantDatabase
    intent: Delete a tenant database from a CDB
    question: How do I remove a tenant database from a container database?
  - id: DescribeTenantDatabases
    intent: List tenant databases in a CDB
    question: Which tenant databases exist in my Oracle container database?
  - id: ModifyTenantDatabase
    intent: Rename or rotate a tenant database's master password
    question: How do I rename an existing tenant database?
  phrasing_ops: 4
  slug: amazon-rds-tenant-database-api
arazzos:
- description: Confirm a cluster is available, add a reader instance, and poll until it joins.
  name: Amazon RDS Add an Aurora Replica Instance
  slug: amazon-rds-add-aurora-replica-instance-workflow
- description: Confirm a manual snapshot is available, delete it, then verify removal.
  name: Amazon RDS Clean Up a DB Snapshot
  slug: amazon-rds-clean-up-snapshot-workflow
- description: Snapshot a source instance, wait for it, then build a fresh matching instance.
  name: Amazon RDS Snapshot and Rebuild a DB Instance
  slug: amazon-rds-clone-instance-from-snapshot-restore-workflow
- description: Enable Multi-AZ on a DB instance immediately and poll until stable.
  name: Amazon RDS Convert Instance to Multi-AZ
  slug: amazon-rds-convert-to-multi-az-workflow
- description: Snapshot member instances, delete them, then delete the Aurora cluster.
  name: Amazon RDS Delete an Aurora DB Cluster
  slug: amazon-rds-delete-aurora-cluster-workflow
- description: Set an instance backup retention period immediately and poll until stable.
  name: Amazon RDS Enable Backup Retention
  slug: amazon-rds-enable-backup-retention-workflow
- description: Resize a DB instance class immediately and poll until it stabilizes.
  name: Amazon RDS Modify a DB Instance Class
  slug: amazon-rds-modify-instance-class-workflow
- description: Create an Aurora DB cluster and poll until it reports the available status.
  name: Amazon RDS Provision an Aurora DB Cluster
  slug: amazon-rds-provision-aurora-cluster-workflow
- description: Create a DB instance and poll until it reports the available status.
  name: Amazon RDS Provision a DB Instance
  slug: amazon-rds-provision-db-instance-workflow
- description: Reboot a DB instance with optional failover and poll until it recovers.
  name: Amazon RDS Reboot a DB Instance
  slug: amazon-rds-reboot-instance-workflow
- description: Reset the master user password immediately and poll until the instance stabilizes.
  name: Amazon RDS Rotate Master Password
  slug: amazon-rds-rotate-master-password-workflow
- description: Increase allocated storage immediately and poll until the instance stabilizes.
  name: Amazon RDS Scale DB Instance Storage
  slug: amazon-rds-scale-instance-storage-workflow
- description: Create a manual DB snapshot and poll until it reports the available status.
  name: Amazon RDS Snapshot a DB Instance
  slug: amazon-rds-snapshot-db-instance-workflow
- description: Take a final manual snapshot, wait for it, then safely delete the instance.
  name: Amazon RDS Snapshot Then Delete a DB Instance
  slug: amazon-rds-snapshot-then-delete-instance-workflow
- description: Resolve a target engine version, upgrade the instance, and poll until stable.
  name: Amazon RDS Upgrade DB Engine Version
  slug: amazon-rds-upgrade-engine-version-workflow
- description: Validate the engine version is offered, then provision an instance and wait.
  name: Amazon RDS Verify Engine Support Then Provision
  slug: amazon-rds-verify-engine-then-provision-workflow
artifact_total: 225
collections:
- collection_type: postman
  name: Amazon RDS API
  slug: postman-amazon-rds
- collection_type: open
  name: Amazon RDS DB Clusters API
  slug: open-amazon-rds-db-clusters-api
- collection_type: open
  name: Amazon RDS DB Clusters DB Engine Versions API
  slug: open-amazon-rds-db-engine-versions-api
- collection_type: open
  name: Amazon RDS DB Clusters DB Instances API
  slug: open-amazon-rds-db-instances-api
- collection_type: open
  name: Amazon RDS DB Clusters DB Snapshots API
  slug: open-amazon-rds-db-snapshots-api
- collection_type: open
  name: Amazon RDS API
  slug: open-amazon-rds
common:
- group: design
  href: https://artifacts.apis.io/amazon-rds/rules/amazon-rds-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-rds-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/rules/amazon-rds-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-rds-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/rules/amazon-rds-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-rds-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/vocabulary/amazon-rds-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-rds-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/data-model/amazon-rds-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-rds-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/errors/amazon-rds-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-rds-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/conformance/amazon-rds-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-rds-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-rds/llms/amazon-rds-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-rds-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-rds/mcp/amazon-rds-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-rds-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-rds/well-known/amazon-rds-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-rds-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-rds/well-known/amazon-rds-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-rds-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-rds/well-known/amazon-rds-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-rds-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-rds/hosts/amazon-rds-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-rds-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-rds/integrations/amazon-rds-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-rds-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-rds/vendors/amazon-rds-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-rds-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-rds/packages/amazon-rds-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-rds-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-rds/packages/amazon-rds-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-rds-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-rds/plans/amazon-rds-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-rds-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-rds/rate-limits/amazon-rds-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-rds-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-rds/finops/amazon-rds-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-rds-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-rds/capabilities/amazon-rds-capability-edges.yml
  title: Amazon RDS Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-rds-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/rds/
- group: agent
  href: https://artifacts.apis.io/amazon-rds/agentic-access/amazon-rds-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-rds-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-rds/security/amazon-rds-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-rds-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-rds/security/amazon-rds-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-rds-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-rds/security/amazon-rds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-rds-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-rds/authentication/amazon-rds-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-rds-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-rds/overview
- group: design
  href: https://artifacts.apis.io/amazon-rds/arazzo/amazon-rds-add-aurora-replica-instance-workflow.yml
  title: Amazon RDS Add an Aurora Replica Instance
  type: Arazzo
  url: arazzo/amazon-rds-add-aurora-replica-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/arazzo/amazon-rds-clean-up-snapshot-workflow.yml
  title: Amazon RDS Clean Up a DB Snapshot
  type: Arazzo
  url: arazzo/amazon-rds-clean-up-snapshot-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/arazzo/amazon-rds-clone-instance-from-snapshot-restore-workflow.yml
  title: Amazon RDS Snapshot and Rebuild a DB Instance
  type: Arazzo
  url: arazzo/amazon-rds-clone-instance-from-snapshot-restore-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/arazzo/amazon-rds-convert-to-multi-az-workflow.yml
  title: Amazon RDS Convert Instance to Multi-AZ
  type: Arazzo
  url: arazzo/amazon-rds-convert-to-multi-az-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/arazzo/amazon-rds-delete-aurora-cluster-workflow.yml
  title: Amazon RDS Delete an Aurora DB Cluster
  type: Arazzo
  url: arazzo/amazon-rds-delete-aurora-cluster-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/arazzo/amazon-rds-enable-backup-retention-workflow.yml
  title: Amazon RDS Enable Backup Retention
  type: Arazzo
  url: arazzo/amazon-rds-enable-backup-retention-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/arazzo/amazon-rds-modify-instance-class-workflow.yml
  title: Amazon RDS Modify a DB Instance Class
  type: Arazzo
  url: arazzo/amazon-rds-modify-instance-class-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/arazzo/amazon-rds-provision-aurora-cluster-workflow.yml
  title: Amazon RDS Provision an Aurora DB Cluster
  type: Arazzo
  url: arazzo/amazon-rds-provision-aurora-cluster-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/arazzo/amazon-rds-provision-db-instance-workflow.yml
  title: Amazon RDS Provision a DB Instance
  type: Arazzo
  url: arazzo/amazon-rds-provision-db-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/arazzo/amazon-rds-reboot-instance-workflow.yml
  title: Amazon RDS Reboot a DB Instance
  type: Arazzo
  url: arazzo/amazon-rds-reboot-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/arazzo/amazon-rds-rotate-master-password-workflow.yml
  title: Amazon RDS Rotate Master Password
  type: Arazzo
  url: arazzo/amazon-rds-rotate-master-password-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/arazzo/amazon-rds-scale-instance-storage-workflow.yml
  title: Amazon RDS Scale DB Instance Storage
  type: Arazzo
  url: arazzo/amazon-rds-scale-instance-storage-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/arazzo/amazon-rds-snapshot-db-instance-workflow.yml
  title: Amazon RDS Snapshot a DB Instance
  type: Arazzo
  url: arazzo/amazon-rds-snapshot-db-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/arazzo/amazon-rds-snapshot-then-delete-instance-workflow.yml
  title: Amazon RDS Snapshot Then Delete a DB Instance
  type: Arazzo
  url: arazzo/amazon-rds-snapshot-then-delete-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/arazzo/amazon-rds-upgrade-engine-version-workflow.yml
  title: Amazon RDS Upgrade DB Engine Version
  type: Arazzo
  url: arazzo/amazon-rds-upgrade-engine-version-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/arazzo/amazon-rds-verify-engine-then-provision-workflow.yml
  title: Amazon RDS Verify Engine Support Then Provision
  type: Arazzo
  url: arazzo/amazon-rds-verify-engine-then-provision-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/rds/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/rds/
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
  url: https://aws.amazon.com/blogs/database/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Portal
  url: https://console.aws.amazon.com/rds/
- group: start
  title: ''
  type: Signup
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: other
  title: ''
  type: Knowledge Center
  url: https://repost.aws/knowledge-center
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-rds
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Security
  url: https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.html
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-rds/json-ld/amazon-rds-context-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-rds-context-context.jsonld
- group: docs
  href: https://artifacts.apis.io/amazon-rds/json-schema/amazon-rds-openapi-create-db-cluster-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rds-openapi-create-db-cluster-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rds/json-schema/amazon-rds-openapi-create-db-instance-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rds-openapi-create-db-instance-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rds/json-schema/amazon-rds-openapi-create-db-snapshot-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rds-openapi-create-db-snapshot-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rds/json-schema/amazon-rds-openapi-db-cluster-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rds-openapi-db-cluster-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rds/json-schema/amazon-rds-openapi-db-instance-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rds-openapi-db-instance-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rds/json-schema/amazon-rds-openapi-db-snapshot-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rds-openapi-db-snapshot-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rds/json-schema/amazon-rds-openapi-describe-db-clusters-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rds-openapi-describe-db-clusters-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rds/json-schema/amazon-rds-openapi-describe-db-instances-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rds-openapi-describe-db-instances-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rds/json-schema/amazon-rds-openapi-describe-db-snapshots-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rds-openapi-describe-db-snapshots-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rds/json-schema/amazon-rds-openapi-modify-db-instance-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rds-openapi-modify-db-instance-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-rds/json-schema/amazon-rds-openapi-tag-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-rds-openapi-tag-schema.json
- group: design
  href: https://artifacts.apis.io/amazon-rds/json-structure/amazon-rds-instance-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rds-instance-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rds/json-structure/amazon-rds-openapi-create-db-cluster-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rds-openapi-create-db-cluster-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rds/json-structure/amazon-rds-openapi-create-db-instance-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rds-openapi-create-db-instance-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rds/json-structure/amazon-rds-openapi-create-db-snapshot-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rds-openapi-create-db-snapshot-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rds/json-structure/amazon-rds-openapi-db-cluster-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rds-openapi-db-cluster-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rds/json-structure/amazon-rds-openapi-db-instance-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rds-openapi-db-instance-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rds/json-structure/amazon-rds-openapi-db-snapshot-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rds-openapi-db-snapshot-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rds/json-structure/amazon-rds-openapi-describe-db-clusters-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rds-openapi-describe-db-clusters-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rds/json-structure/amazon-rds-openapi-describe-db-instances-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rds-openapi-describe-db-instances-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rds/json-structure/amazon-rds-openapi-describe-db-snapshots-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rds-openapi-describe-db-snapshots-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rds/json-structure/amazon-rds-openapi-modify-db-instance-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rds-openapi-modify-db-instance-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-rds/json-structure/amazon-rds-openapi-tag-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-rds-openapi-tag-structure.json
- group: build
  href: https://artifacts.apis.io/amazon-rds/examples/amazon-rds-instance-example.json
  title: ''
  type: Examples
  url: examples/amazon-rds-instance-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rds/examples/amazon-rds-openapi-create-db-cluster-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rds-openapi-create-db-cluster-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rds/examples/amazon-rds-openapi-create-db-instance-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rds-openapi-create-db-instance-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rds/examples/amazon-rds-openapi-create-db-snapshot-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rds-openapi-create-db-snapshot-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rds/examples/amazon-rds-openapi-db-cluster-example.json
  title: ''
  type: Examples
  url: examples/amazon-rds-openapi-db-cluster-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rds/examples/amazon-rds-openapi-db-instance-example.json
  title: ''
  type: Examples
  url: examples/amazon-rds-openapi-db-instance-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rds/examples/amazon-rds-openapi-db-snapshot-example.json
  title: ''
  type: Examples
  url: examples/amazon-rds-openapi-db-snapshot-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rds/examples/amazon-rds-openapi-describe-db-clusters-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rds-openapi-describe-db-clusters-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rds/examples/amazon-rds-openapi-describe-db-instances-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rds-openapi-describe-db-instances-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rds/examples/amazon-rds-openapi-describe-db-snapshots-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rds-openapi-describe-db-snapshots-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rds/examples/amazon-rds-openapi-modify-db-instance-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-rds-openapi-modify-db-instance-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-rds/examples/amazon-rds-openapi-tag-example.json
  title: ''
  type: Examples
  url: examples/amazon-rds-openapi-tag-example.json
- group: design
  href: https://artifacts.apis.io/amazon-rds/rules/amazon-rds-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-rds-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-rds/vocabulary/amazon-rds-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-rds-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-rds/terms/amazon-rds-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-rds-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-rds/privacy/amazon-rds-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-rds-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-rds/compliance/amazon-rds-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-rds-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-rds/eligibility/amazon-rds-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-rds-eligibility.yml
created: '2024-01-15'
description: Amazon Relational Database Service (RDS) makes it easy to set up, operate, and scale a relational database in the cloud, providing cost-efficient and resizable capacity while automating time-consuming administration tasks such as hardware provisioning, database setup, patching, and backups.
examples:
- key_count: 10
  name: Amazon RDS Instance Example
  slug: amazon-rds-instance-example
- key_count: 1
  name: Amazon RDS Openapi Create Db Cluster Response Example
  slug: amazon-rds-openapi-create-db-cluster-response-example
- key_count: 1
  name: Amazon RDS Openapi Create Db Instance Response Example
  slug: amazon-rds-openapi-create-db-instance-response-example
- key_count: 1
  name: Amazon RDS Openapi Create Db Snapshot Response Example
  slug: amazon-rds-openapi-create-db-snapshot-response-example
- key_count: 10
  name: Amazon RDS Openapi Db Cluster Example
  slug: amazon-rds-openapi-db-cluster-example
- key_count: 10
  name: Amazon RDS Openapi Db Instance Example
  slug: amazon-rds-openapi-db-instance-example
- key_count: 10
  name: Amazon RDS Openapi Db Snapshot Example
  slug: amazon-rds-openapi-db-snapshot-example
- key_count: 2
  name: Amazon RDS Openapi Describe Db Clusters Response Example
  slug: amazon-rds-openapi-describe-db-clusters-response-example
- key_count: 2
  name: Amazon RDS Openapi Describe Db Instances Response Example
  slug: amazon-rds-openapi-describe-db-instances-response-example
- key_count: 2
  name: Amazon RDS Openapi Describe Db Snapshots Response Example
  slug: amazon-rds-openapi-describe-db-snapshots-response-example
- key_count: 1
  name: Amazon RDS Openapi Modify Db Instance Response Example
  slug: amazon-rds-openapi-modify-db-instance-response-example
- key_count: 2
  name: Amazon RDS Openapi Tag Example
  slug: amazon-rds-openapi-tag-example
finops:
- has_sources: true
  method: derived
  name: Amazon RDS Finops
  primary_unit: single-az instance hours
  service_category: ''
  slug: amazon-rds-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
json_schemas:
- name: AddRoleToDBClusterMessage
  property_count: 3
  slug: amazon-rds-add-role-to-dbcluster-message
- name: AddRoleToDBInstanceMessage
  property_count: 3
  slug: amazon-rds-add-role-to-dbinstance-message
- name: AddTagsToResourceMessage
  property_count: 2
  slug: amazon-rds-add-tags-to-resource-message
- name: CancelDBCapacityReservationRequest
  property_count: 1
  slug: amazon-rds-cancel-dbcapacity-reservation-request
- name: CancelDBCapacityReservationResponse
  property_count: 1
  slug: amazon-rds-cancel-dbcapacity-reservation-response
- name: CancelExportTaskMessage
  property_count: 1
  slug: amazon-rds-cancel-export-task-message
- name: CopyDBClusterSnapshotMessage
  property_count: 6
  slug: amazon-rds-copy-dbcluster-snapshot-message
- name: CopyDBSnapshotMessage
  property_count: 12
  slug: amazon-rds-copy-dbsnapshot-message
- name: CreateBlueGreenDeploymentRequest
  property_count: 13
  slug: amazon-rds-create-blue-green-deployment-request
- name: CreateBlueGreenDeploymentResponse
  property_count: 1
  slug: amazon-rds-create-blue-green-deployment-response
- name: CreateCustomDBEngineVersionMessage
  property_count: 12
  slug: amazon-rds-create-custom-dbengine-version-message
- name: CreateDBCapacityReservationRequest
  property_count: 10
  slug: amazon-rds-create-dbcapacity-reservation-request
- name: CreateDBClusterEndpointMessage
  property_count: 6
  slug: amazon-rds-create-dbcluster-endpoint-message
- name: CreateDBClusterParameterGroupMessage
  property_count: 4
  slug: amazon-rds-create-dbcluster-parameter-group-message
- name: CreateDBClusterSnapshotMessage
  property_count: 3
  slug: amazon-rds-create-dbcluster-snapshot-message
- name: CreateDBClusterSnapshotResult
  property_count: 1
  slug: amazon-rds-create-dbcluster-snapshot-result
- name: CreateDBInstanceReadReplicaMessage
  property_count: 50
  slug: amazon-rds-create-dbinstance-read-replica-message
- name: CreateDBParameterGroupMessage
  property_count: 4
  slug: amazon-rds-create-dbparameter-group-message
- name: CreateDBProxyEndpointRequest
  property_count: 7
  slug: amazon-rds-create-dbproxy-endpoint-request
- name: CreateDBProxyEndpointResponse
  property_count: 1
  slug: amazon-rds-create-dbproxy-endpoint-response
- name: CreateDBProxyRequest
  property_count: 13
  slug: amazon-rds-create-dbproxy-request
- name: CreateDBProxyResponse
  property_count: 1
  slug: amazon-rds-create-dbproxy-response
- name: CreateDBSecurityGroupMessage
  property_count: 3
  slug: amazon-rds-create-dbsecurity-group-message
- name: CreateDBSecurityGroupResult
  property_count: 1
  slug: amazon-rds-create-dbsecurity-group-result
- name: CreateDBShardGroupMessage
  property_count: 7
  slug: amazon-rds-create-dbshard-group-message
- name: CreateDBSubnetGroupMessage
  property_count: 4
  slug: amazon-rds-create-dbsubnet-group-message
- name: CreateDBSubnetGroupResult
  property_count: 1
  slug: amazon-rds-create-dbsubnet-group-result
- name: CreateEventSubscriptionMessage
  property_count: 7
  slug: amazon-rds-create-event-subscription-message
- name: CreateEventSubscriptionResult
  property_count: 1
  slug: amazon-rds-create-event-subscription-result
- name: CreateGlobalClusterMessage
  property_count: 9
  slug: amazon-rds-create-global-cluster-message
- name: CreateGlobalClusterResult
  property_count: 1
  slug: amazon-rds-create-global-cluster-result
- name: CreateIntegrationMessage
  property_count: 8
  slug: amazon-rds-create-integration-message
- name: CreateOptionGroupMessage
  property_count: 5
  slug: amazon-rds-create-option-group-message
- name: CreateOptionGroupResult
  property_count: 1
  slug: amazon-rds-create-option-group-result
- name: CreateTenantDatabaseMessage
  property_count: 9
  slug: amazon-rds-create-tenant-database-message
- name: CreateTenantDatabaseResult
  property_count: 1
  slug: amazon-rds-create-tenant-database-result
- name: DBClusterEndpointMessage
  property_count: 2
  slug: amazon-rds-dbcluster-endpoint-message
- name: DBClusterEndpoint
  property_count: 10
  slug: amazon-rds-dbcluster-endpoint
- name: DBClusterParameterGroupsMessage
  property_count: 2
  slug: amazon-rds-dbcluster-parameter-groups-message
- name: DBClusterSnapshotMessage
  property_count: 2
  slug: amazon-rds-dbcluster-snapshot-message
- name: DBEngineVersion
  property_count: 37
  slug: amazon-rds-dbengine-version
- name: DBParameterGroupsMessage
  property_count: 2
  slug: amazon-rds-dbparameter-groups-message
- name: DBSecurityGroupMessage
  property_count: 2
  slug: amazon-rds-dbsecurity-group-message
- name: DBShardGroup
  property_count: 11
  slug: amazon-rds-dbshard-group
- name: DBSubnetGroupMessage
  property_count: 2
  slug: amazon-rds-dbsubnet-group-message
- name: DeleteBlueGreenDeploymentRequest
  property_count: 2
  slug: amazon-rds-delete-blue-green-deployment-request
- name: DeleteBlueGreenDeploymentResponse
  property_count: 1
  slug: amazon-rds-delete-blue-green-deployment-response
- name: DeleteCustomDBEngineVersionMessage
  property_count: 2
  slug: amazon-rds-delete-custom-dbengine-version-message
- name: DeleteDBClusterEndpointMessage
  property_count: 1
  slug: amazon-rds-delete-dbcluster-endpoint-message
- name: DeleteDBClusterParameterGroupMessage
  property_count: 1
  slug: amazon-rds-delete-dbcluster-parameter-group-message
- name: DeleteDBClusterSnapshotMessage
  property_count: 1
  slug: amazon-rds-delete-dbcluster-snapshot-message
- name: DeleteDBClusterSnapshotResult
  property_count: 1
  slug: amazon-rds-delete-dbcluster-snapshot-result
- name: DeleteDBParameterGroupMessage
  property_count: 1
  slug: amazon-rds-delete-dbparameter-group-message
- name: DeleteDBProxyEndpointRequest
  property_count: 1
  slug: amazon-rds-delete-dbproxy-endpoint-request
- name: DeleteDBProxyRequest
  property_count: 1
  slug: amazon-rds-delete-dbproxy-request
- name: DeleteDBSecurityGroupMessage
  property_count: 1
  slug: amazon-rds-delete-dbsecurity-group-message
- name: DeleteDBShardGroupMessage
  property_count: 1
  slug: amazon-rds-delete-dbshard-group-message
- name: DeleteDBSubnetGroupMessage
  property_count: 1
  slug: amazon-rds-delete-dbsubnet-group-message
- name: DeleteEventSubscriptionMessage
  property_count: 1
  slug: amazon-rds-delete-event-subscription-message
- name: DeleteGlobalClusterMessage
  property_count: 1
  slug: amazon-rds-delete-global-cluster-message
- name: DeleteIntegrationMessage
  property_count: 1
  slug: amazon-rds-delete-integration-message
- name: DeleteOptionGroupMessage
  property_count: 1
  slug: amazon-rds-delete-option-group-message
- name: DeleteTenantDatabaseMessage
  property_count: 4
  slug: amazon-rds-delete-tenant-database-message
- name: DeregisterDBProxyTargetsRequest
  property_count: 4
  slug: amazon-rds-deregister-dbproxy-targets-request
- name: DescribeBlueGreenDeploymentsRequest
  property_count: 4
  slug: amazon-rds-describe-blue-green-deployments-request
- name: DescribeBlueGreenDeploymentsResponse
  property_count: 2
  slug: amazon-rds-describe-blue-green-deployments-response
- name: DescribeDBCapacityReservationsRequest
  property_count: 4
  slug: amazon-rds-describe-dbcapacity-reservations-request
- name: DescribeDBCapacityReservationsResponse
  property_count: 2
  slug: amazon-rds-describe-dbcapacity-reservations-response
- name: DescribeDBClusterEndpointsMessage
  property_count: 5
  slug: amazon-rds-describe-dbcluster-endpoints-message
- name: DescribeDBClusterParameterGroupsMessage
  property_count: 4
  slug: amazon-rds-describe-dbcluster-parameter-groups-message
- name: DescribeDBClusterSnapshotsMessage
  property_count: 9
  slug: amazon-rds-describe-dbcluster-snapshots-message
- name: DescribeDBParameterGroupsMessage
  property_count: 4
  slug: amazon-rds-describe-dbparameter-groups-message
- name: DescribeDBProxiesRequest
  property_count: 4
  slug: amazon-rds-describe-dbproxies-request
- name: DescribeDBProxiesResponse
  property_count: 2
  slug: amazon-rds-describe-dbproxies-response
- name: DescribeDBProxyEndpointsRequest
  property_count: 5
  slug: amazon-rds-describe-dbproxy-endpoints-request
- name: DescribeDBProxyEndpointsResponse
  property_count: 2
  slug: amazon-rds-describe-dbproxy-endpoints-response
- name: DescribeDBProxyTargetsRequest
  property_count: 5
  slug: amazon-rds-describe-dbproxy-targets-request
- name: DescribeDBSecurityGroupsMessage
  property_count: 4
  slug: amazon-rds-describe-dbsecurity-groups-message
- name: DescribeDBShardGroupsMessage
  property_count: 4
  slug: amazon-rds-describe-dbshard-groups-message
- name: DescribeDBShardGroupsResponse
  property_count: 2
  slug: amazon-rds-describe-dbshard-groups-response
- name: DescribeDBSnapshotTenantDatabasesMessage
  property_count: 7
  slug: amazon-rds-describe-dbsnapshot-tenant-databases-message
- name: DescribeDBSubnetGroupsMessage
  property_count: 4
  slug: amazon-rds-describe-dbsubnet-groups-message
- name: DescribeEventSubscriptionsMessage
  property_count: 4
  slug: amazon-rds-describe-event-subscriptions-message
- name: DescribeEventsMessage
  property_count: 9
  slug: amazon-rds-describe-events-message
- name: DescribeExportTasksMessage
  property_count: 6
  slug: amazon-rds-describe-export-tasks-message
- name: DescribeGlobalClustersMessage
  property_count: 4
  slug: amazon-rds-describe-global-clusters-message
- name: DescribeIntegrationsMessage
  property_count: 4
  slug: amazon-rds-describe-integrations-message
- name: DescribeIntegrationsResponse
  property_count: 2
  slug: amazon-rds-describe-integrations-response
- name: DescribeOptionGroupsMessage
  property_count: 6
  slug: amazon-rds-describe-option-groups-message
- name: DescribeTenantDatabasesMessage
  property_count: 5
  slug: amazon-rds-describe-tenant-databases-message
- name: EventSubscriptionsMessage
  property_count: 2
  slug: amazon-rds-event-subscriptions-message
- name: ExecuteStatementRequest
  property_count: 11
  slug: amazon-rds-execute-statement-request
- name: ExportTask
  property_count: 16
  slug: amazon-rds-export-task
- name: ExportTasksMessage
  property_count: 2
  slug: amazon-rds-export-tasks-message
- name: GlobalClustersMessage
  property_count: 2
  slug: amazon-rds-global-clusters-message
- name: Amazon RDS DB Instance
  property_count: 26
  slug: amazon-rds-instance
- name: Integration
  property_count: 12
  slug: amazon-rds-integration
- name: ListTagsForResourceMessage
  property_count: 2
  slug: amazon-rds-list-tags-for-resource-message
- name: ModifyActivityStreamRequest
  property_count: 2
  slug: amazon-rds-modify-activity-stream-request
- name: ModifyActivityStreamResponse
  property_count: 6
  slug: amazon-rds-modify-activity-stream-response
- name: ModifyCustomDBEngineVersionMessage
  property_count: 4
  slug: amazon-rds-modify-custom-dbengine-version-message
- name: ModifyDBCapacityReservationRequest
  property_count: 4
  slug: amazon-rds-modify-dbcapacity-reservation-request
- name: ModifyDBClusterEndpointMessage
  property_count: 4
  slug: amazon-rds-modify-dbcluster-endpoint-message
- name: ModifyDBClusterParameterGroupMessage
  property_count: 2
  slug: amazon-rds-modify-dbcluster-parameter-group-message
- name: ModifyDBParameterGroupMessage
  property_count: 2
  slug: amazon-rds-modify-dbparameter-group-message
- name: ModifyDBProxyEndpointRequest
  property_count: 3
  slug: amazon-rds-modify-dbproxy-endpoint-request
- name: ModifyDBProxyRequest
  property_count: 9
  slug: amazon-rds-modify-dbproxy-request
- name: ModifyDBShardGroupMessage
  property_count: 4
  slug: amazon-rds-modify-dbshard-group-message
- name: ModifyDBSubnetGroupMessage
  property_count: 3
  slug: amazon-rds-modify-dbsubnet-group-message
- name: ModifyEventSubscriptionMessage
  property_count: 5
  slug: amazon-rds-modify-event-subscription-message
- name: ModifyGlobalClusterMessage
  property_count: 5
  slug: amazon-rds-modify-global-cluster-message
- name: ModifyIntegrationMessage
  property_count: 4
  slug: amazon-rds-modify-integration-message
- name: ModifyOptionGroupMessage
  property_count: 4
  slug: amazon-rds-modify-option-group-message
- name: ModifyTenantDatabaseMessage
  property_count: 7
  slug: amazon-rds-modify-tenant-database-message
- name: CreateDBClusterResponse
  property_count: 1
  slug: amazon-rds-openapi-create-db-cluster-response
- name: CreateDBInstanceResponse
  property_count: 1
  slug: amazon-rds-openapi-create-db-instance-response
- name: CreateDBSnapshotResponse
  property_count: 1
  slug: amazon-rds-openapi-create-db-snapshot-response
- name: DBCluster
  property_count: 18
  slug: amazon-rds-openapi-db-cluster
- name: DBInstance
  property_count: 22
  slug: amazon-rds-openapi-db-instance
- name: DBSnapshot
  property_count: 17
  slug: amazon-rds-openapi-db-snapshot
- name: DescribeDBClustersResponse
  property_count: 2
  slug: amazon-rds-openapi-describe-db-clusters-response
- name: DescribeDBInstancesResponse
  property_count: 2
  slug: amazon-rds-openapi-describe-db-instances-response
- name: DescribeDBSnapshotsResponse
  property_count: 2
  slug: amazon-rds-openapi-describe-db-snapshots-response
- name: ModifyDBInstanceResponse
  property_count: 1
  slug: amazon-rds-openapi-modify-db-instance-response
- name: Tag
  property_count: 2
  slug: amazon-rds-openapi-tag
- name: OptionGroups
  property_count: 2
  slug: amazon-rds-option-groups
- name: RemoveRoleFromDBClusterMessage
  property_count: 3
  slug: amazon-rds-remove-role-from-dbcluster-message
- name: RemoveRoleFromDBInstanceMessage
  property_count: 3
  slug: amazon-rds-remove-role-from-dbinstance-message
- name: RemoveTagsFromResourceMessage
  property_count: 2
  slug: amazon-rds-remove-tags-from-resource-message
- name: ResetDBClusterParameterGroupMessage
  property_count: 3
  slug: amazon-rds-reset-dbcluster-parameter-group-message
- name: ResetDBParameterGroupMessage
  property_count: 3
  slug: amazon-rds-reset-dbparameter-group-message
- name: StartActivityStreamRequest
  property_count: 5
  slug: amazon-rds-start-activity-stream-request
- name: StartActivityStreamResponse
  property_count: 6
  slug: amazon-rds-start-activity-stream-response
- name: StartExportTaskMessage
  property_count: 7
  slug: amazon-rds-start-export-task-message
- name: StopActivityStreamRequest
  property_count: 2
  slug: amazon-rds-stop-activity-stream-request
- name: StopActivityStreamResponse
  property_count: 3
  slug: amazon-rds-stop-activity-stream-response
- name: TagListMessage
  property_count: 1
  slug: amazon-rds-tag-list-message
- name: TenantDatabasesMessage
  property_count: 2
  slug: amazon-rds-tenant-databases-message
json_structures:
- name: Amazon RDS Instance Structure
  property_count: 26
  slug: amazon-rds-instance-structure
- name: Amazon RDS Openapi Create Db Cluster Response Structure
  property_count: 1
  slug: amazon-rds-openapi-create-db-cluster-response-structure
- name: Amazon RDS Openapi Create Db Instance Response Structure
  property_count: 1
  slug: amazon-rds-openapi-create-db-instance-response-structure
- name: Amazon RDS Openapi Create Db Snapshot Response Structure
  property_count: 1
  slug: amazon-rds-openapi-create-db-snapshot-response-structure
- name: Amazon RDS Openapi Db Cluster Structure
  property_count: 18
  slug: amazon-rds-openapi-db-cluster-structure
- name: Amazon RDS Openapi Db Instance Structure
  property_count: 22
  slug: amazon-rds-openapi-db-instance-structure
- name: Amazon RDS Openapi Db Snapshot Structure
  property_count: 17
  slug: amazon-rds-openapi-db-snapshot-structure
- name: Amazon RDS Openapi Describe Db Clusters Response Structure
  property_count: 2
  slug: amazon-rds-openapi-describe-db-clusters-response-structure
- name: Amazon RDS Openapi Describe Db Instances Response Structure
  property_count: 2
  slug: amazon-rds-openapi-describe-db-instances-response-structure
- name: Amazon RDS Openapi Describe Db Snapshots Response Structure
  property_count: 2
  slug: amazon-rds-openapi-describe-db-snapshots-response-structure
- name: Amazon RDS Openapi Modify Db Instance Response Structure
  property_count: 1
  slug: amazon-rds-openapi-modify-db-instance-response-structure
- name: Amazon RDS Openapi Tag Structure
  property_count: 2
  slug: amazon-rds-openapi-tag-structure
jsonld:
- class_count: 12
  name: Amazon Rds Context
  property_count: 48
  slug: amazon-rds-context-context
- class_count: 0
  name: Amazon Rds Context
  property_count: 3
  slug: amazon-rds-context
layout: provider
mcp_servers:
- description: ''
  name: Amazon RDS MCP servers
  slug: amazon-rds-mcp-servers
modified: '2026-09-16'
name: Amazon RDS
nav: Providers
network: true
overview: 'Amazon RDS is listed with 27 APIs on the [APIs.io](https://apis.io/) network, including DB Clusters API, DB Engine Versions API, DB Instances API, and 24 more. Tagged areas include Amazon Web Services, Cloud Databases, Database Service, Database-as-a-Service, and Managed Database.


  The Amazon RDS catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon RDS''s developer surface includes sandbox, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 101 more developer resources.'
plans:
- name: Amazon RDS Plans Pricing
  plan_count: 3
  slug: amazon-rds-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Amazon RDS Rate Limits
  slug: amazon-rds-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Amazon RDS — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: amazon-rds-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Amazon RDS API Rules
  rule_count: 58
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 5
  slug: amazon-rds-rules
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Amazon RDS API Rules
  rule_count: 27
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 17
  slug: amazon-rds-spectral-rules
score:
  band: exemplar
  composite: 77.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 74.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.09
  coverage:
    artifact_dirs: 44
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 86.5
    developer_ergonomics: 80.2
    discoverability: 88.3
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 77.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 27
    mcp: first-party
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
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-rds/amazon-rds-2026-06-20T171805.png
security:
- kind: authentication
  name: Amazon RDS Authentication
  slug: amazon-rds-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon RDS Domain Security
  slug: amazon-rds-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon RDS Vulnerability Disclosure
  slug: amazon-rds-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon RDS Trust Center
  slug: amazon-rds-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-rds
tags:
- Amazon Web Services
- Cloud Databases
- Database Service
- Database-as-a-Service
- Managed Database
- Relational Databases
- Database
website: https://aws.amazon.com/rds/
---
