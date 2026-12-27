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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 272
  human_in_the_loop: 12
  name: MongoDB Agentic Access
  operation_count: 540
  slug: mongodb-agentic-access
  summary_line: 540 operations · 272 acting · 12 human-in-the-loop
api_count: 2
apis:
- description: The Atlas Data API lets you read and write data in MongoDB Atlas with standard HTTPS requests, without the need for a MongoDB driver.
  name: MongoDB Atlas Data API
  slug: mongodb-atlas-data-api
- description: Admin API for MongoDB Atlas App Services (formerly Realm), used to manage applications, services, functions, and triggers.
  name: MongoDB Atlas App Services Admin API
  slug: mongodb-atlas-app-services-admin-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns access logs for authentication attempts made to Atlas database deployments. To view database access history, you must have either the Project Owner or Organization Owner role.
  name: MongoDB Access Tracking API
  phrasing_intents:
  - id: getGroupDbAccessHistoryCluster
    intent: Get database access logs for a cluster by name
    question: Who logged in to one of my clusters, and when?
  - id: getGroupDbAccessHistoryProcess
    intent: Get database access logs for a cluster by hostname
    question: Can I pull database access logs using a cluster's hostname instead of its name?
  phrasing_ops: 2
  slug: mongodb-access-tracking-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns pre-filtered activity feed links for projects and organizations. The returned links can be shared and opened to view the activity feed with the specified filters applied.
  name: MongoDB Activity Feed API
  phrasing_intents:
  - id: getGroupActivityFeed
    intent: Get a filtered activity feed link for a project
    question: Can I share a filtered activity feed link for one project?
  - id: getOrgActivityFeed
    intent: Get a filtered activity feed link for an organization
    question: Can I generate a shareable activity feed link for my whole organization?
  phrasing_ops: 2
  slug: mongodb-activity-feed-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns and edits the conditions that trigger alerts and how MongoDB Cloud notifies users. This collection remains under revision and may change.
  name: MongoDB Alert Configurations API
  phrasing_intents:
  - id: listAlertConfigMatcherFieldNames
    intent: List field names alert matchers accept
    question: Which field names can I use in alert configuration matchers?
  - id: listGroupAlertConfigs
    intent: List alert configurations in a project
    question: What alert configurations exist in my project?
  - id: createGroupAlertConfig
    intent: Create an alert configuration in a project
    question: How do I create a new alert configuration for a project?
  - id: deleteGroupAlertConfig
    intent: Remove an alert configuration
    question: How do I delete an alert configuration from a project?
  - id: getGroupAlertConfig
    intent: Get one alert configuration
    question: How do I view a single alert configuration in a project?
  - id: toggleGroupAlertConfig
    intent: Enable or disable an alert configuration
    question: How do I temporarily turn off an alert configuration without deleting it?
  - id: updateGroupAlertConfig
    intent: Update an alert configuration
    question: How do I change the triggers or notifications of an existing alert config?
  - id: getGroupAlertAlertConfigs
    intent: List alert configurations set on an alert
    question: Which alert configurations are set on a specific alert?
  phrasing_ops: 8
  slug: mongodb-alert-configurations-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns and acknowledges alerts that MongoDB Cloud triggers based on the alert conditions that you define. This collection remains under revision and may change.
  name: MongoDB Alerts API
  phrasing_intents:
  - id: getGroupAlertConfigAlerts
    intent: List open alerts for one alert config
    question: Which alerts are currently open for a specific alert configuration?
  - id: listGroupAlerts
    intent: List all alerts in a project
    question: What alerts are firing across my whole project right now?
  - id: getGroupAlert
    intent: Get one alert in a project
    question: How do I look up a single alert by its ID?
  - id: acknowledgeGroupAlert
    intent: Acknowledge an alert in a project
    question: How do I acknowledge an alert so it stops notifying me?
  phrasing_ops: 4
  slug: mongodb-alerts-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, adds, edits, and removes Atlas Search indexes for the specified cluster. Also returns and updates user-defined analyzers for the specified cluster.
  name: MongoDB Atlas Search API
  phrasing_intents:
  - id: createGroupClusterFtsIndex
    intent: Create a legacy full-text search index
    question: How do I create a legacy full-text search index on a collection in a cluster?
  - id: listGroupClusterFtsIndex
    intent: List legacy full-text search indexes on a collection
    question: What legacy full-text search indexes exist on a collection?
  - id: deleteGroupClusterFtsIndex
    intent: Delete a legacy full-text search index
    question: How do I remove a legacy full-text search index?
  - id: getGroupClusterFtsIndex
    intent: Get a legacy full-text search index
    question: How do I look up one legacy full-text search index by ID?
  - id: updateGroupClusterFtsIndex
    intent: Update an Atlas Search index by its ID
    question: Can I rename or repartition an Atlas Search index I already created, using its index ID?
  - id: deleteGroupClusterSearchDeployment
    intent: Delete search nodes from a cluster
    question: How do I remove search nodes from a cluster?
  - id: getGroupClusterSearchDeployment
    intent: List search nodes on a cluster
    question: Which search nodes are deployed on my cluster?
  - id: updateGroupClusterSearchDeployment
    intent: Update search nodes on a cluster
    question: Can I change the search node specs on a cluster?
  phrasing_ops: 18
  slug: mongodb-atlas-search-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns and edits database auditing settings for MongoDB Cloud projects.
  name: MongoDB Auditing API
  phrasing_intents:
  - id: getGroupAuditLog
    intent: Get a project's audit log settings
    question: Which events does a project's audit log capture?
  - id: updateGroupAuditLog
    intent: Change a project's audit log settings
    question: How do I turn on database auditing for a project?
  phrasing_ops: 2
  slug: mongodb-auditing-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns and edits custom DNS configurations for MongoDB Cloud database deployments on AWS. The resource requires your Project ID. If you use the VPC peering on AWS and you use your own DNS servers ins
  name: MongoDB AWS Clusters DNS API
  phrasing_intents:
  - id: getGroupAwsCustomDns
    intent: Get the AWS custom DNS setting
    question: Is custom DNS enabled for my AWS clusters?
  - id: toggleGroupAwsCustomDns
    intent: Enable or disable custom DNS for AWS clusters
    question: How do I turn on custom DNS for clusters on AWS?
  phrasing_ops: 2
  slug: mongodb-aws-clusters-dns-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Manages Cloud Backup snapshots, snapshot export buckets, restore jobs, and schedules. This resource applies only to clusters that use Cloud Backups.
  name: MongoDB Cloud Backups API
  phrasing_intents:
  - id: listGroupBackupExportBuckets
    intent: List snapshot export buckets
    question: Which AWS S3 buckets are my Atlas snapshots exported to?
  - id: createGroupBackupExportBucket
    intent: Create a snapshot export bucket
    question: How do I export Atlas snapshots to an AWS S3 bucket?
  - id: deleteGroupBackupExportBucket
    intent: Delete a snapshot export bucket
    question: How do I stop exporting snapshots to a bucket?
  - id: getGroupBackupExportBucket
    intent: Get one snapshot export bucket
    question: What are the details of a specific snapshot export bucket?
  - id: updateGroupBackupExportBucket
    intent: Require private networking on an export bucket
    question: Can I force snapshot exports to go over a private network?
  - id: listGroupBackupPrivateEndpoints
    intent: List object storage private endpoints
    question: Which private endpoints exist for cloud backup object storage?
  - id: createGroupBackupPrivateEndpoint
    intent: Create an object storage private endpoint
    question: How do I create a private endpoint for secure Atlas-to-object storage backup connectivity?
  - id: deleteGroupBackupPrivateEndpoint
    intent: Delete an object storage private endpoint
    question: How do I remove a private endpoint for cloud backups?
  phrasing_ops: 44
  slug: mongodb-cloud-backups-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Manages the Cloud Migration Service. Source organizations, projects, and MongoDB clusters reside on Cloud Manager or Ops Manager. Destination organizations, projects, and MongoDB clusters reside on Mo
  name: MongoDB Cloud Migration Service API
  phrasing_intents:
  - id: createGroupLiveMigration
    intent: Migrate a local cluster to Atlas
    question: How do I push a local cluster into MongoDB Atlas?
  - id: validateGroupLiveMigrations
    intent: Validate a migration request before starting it
    question: Can I check credentials and disk space before migrating a cluster?
  - id: getGroupLiveMigrationValidateStatus
    intent: Check a live migration validation job
    question: Has my live migration validation finished?
  - id: getGroupLiveMigration
    intent: Get a live migration job
    question: Is my live migration still running?
  - id: cutoverGroupLiveMigration
    intent: Cut over a migrated cluster
    question: How do I finish a live migration by cutting over the cluster?
  - id: listOrgLiveMigrationAvailableProjects
    intent: List projects available for migration
    question: Which projects can I migrate into this organization?
  - id: deleteOrgLiveMigrationLinkTokens
    intent: Remove a live migration link token
    question: How do I revoke a live migration link token?
  - id: createOrgLiveMigrationLinkToken
    intent: Create a link token for live migration
    question: How do I create a link token to push data into Atlas?
  phrasing_ops: 8
  slug: mongodb-cloud-migration-service-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, adds, authorizes, and removes AWS IAM roles in Atlas.
  name: MongoDB Cloud Provider Access API
  phrasing_intents:
  - id: listGroupCloudProviderAccess
    intent: List cloud provider access roles for a project
    question: Which cloud provider access roles have access to my project?
  - id: createGroupCloudProviderAccess
    intent: Create a cloud provider access role
    question: How do I create a cloud provider access role for my project?
  - id: deauthorizeGroupCloudProviderAccessRole
    intent: Revoke a cloud provider access role
    question: How do I revoke a cloud provider access role from my project?
  - id: getGroupCloudProviderAccess
    intent: Get one cloud provider access role
    question: What provider and status does a specific cloud provider access role have?
  - id: authorizeGroupCloudProviderAccessRole
    intent: Grant a cloud provider access role to a project
    question: How do I grant a cloud provider access role to my project?
  phrasing_ops: 5
  slug: mongodb-cloud-provider-access-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, starts, or ends a cluster outage simulation.
  name: MongoDB Cluster Outage Simulation API
  phrasing_intents:
  - id: endGroupClusterOutageSimulation
    intent: End a cluster outage simulation
    question: How do I stop a cluster outage simulation early?
  - id: getGroupClusterOutageSimulation
    intent: Get a cluster outage simulation
    question: Is my cluster currently in an outage simulation?
  - id: startGroupClusterOutageSimulation
    intent: Start a cluster outage simulation
    question: How do I test my app's resilience by simulating a cluster outage?
  phrasing_ops: 3
  slug: mongodb-cluster-outage-simulation-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, adds, edits, and removes database deployments. Changes to cluster configurations can affect costs. This resource requires your Project ID.
  name: MongoDB Clusters API
  phrasing_intents:
  - id: listClusterDetails
    intent: List all clusters across all projects
    question: Which MongoDB clusters do I have access to across every project?
  - id: listGroupClusters
    intent: List clusters in one project
    question: What clusters are running in a single project?
  - id: createGroupCluster
    intent: Create a cluster in one project
    question: How do I spin up a new MongoDB cluster in a project?
  - id: listGroupClusterProviderRegions
    intent: List cloud regions available for clusters
    question: Which cloud regions can I deploy a cluster into at a given tier?
  - id: upgradeGroupClusterTenantUpgrade
    intent: Upgrade a shared-tier cluster to Flex or Dedicated
    question: How do I upgrade a shared-tier cluster to a Flex or M10+ cluster?
  - id: upgradeGroupClusterTenantUpgradeToServerless
    intent: Upgrade a shared-tier cluster to a serverless instance
    question: Can I still upgrade a shared-tier cluster to a serverless instance?
  - id: deleteGroupCluster
    intent: Delete a cluster from a project
    question: How do I delete a cluster from a project?
  - id: getGroupCluster
    intent: Get one cluster in a project
    question: What are the details of a specific cluster in a project?
  phrasing_ops: 22
  slug: mongodb-clusters-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, adds, and edits pinned namespaces for the specified cluster or process. Also returns collection level latency metric data.
  name: MongoDB Collection Level Metrics API
  phrasing_intents:
  - id: listGroupClusterCollStatPinnedNamespaces
    intent: List namespaces pinned for collection latency metrics
    question: Which namespaces am I currently pinning for collection-level latency metrics on a cluster?
  - id: updateGroupClusterCollStatPinnedNamespaces
    intent: Add namespaces to the pinned list
    question: Can I add more namespaces to the existing collection latency pinned list?
  - id: pinGroupClusterCollStatPinnedNamespaces
    intent: Pin namespaces for collection latency metrics
    question: How do I start collecting collection-level latency metrics on specific collections?
  - id: unpinGroupClusterCollStatUnpinNamespaces
    intent: Unpin namespaces from collection latency metrics
    question: How do I stop collecting collection-level latency metrics on certain namespaces?
  - id: getGroupClusterCollStatNamespaces
    intent: Rank a cluster's namespaces by execution time
    question: Which namespaces in a cluster spent the most total time executing?
  - id: listGroupClusterCollStatMeasurements
    intent: Get cluster-level collection latency measurements
    question: What query latency measurements are available for a collection at the cluster level?
  - id: listGroupCollStatMetrics
    intent: List available collection latency metric names
    question: What collection-level latency metric names and units are available in my project?
  - id: getGroupProcessCollStatNamespaces
    intent: Rank a process's namespaces by execution time
    question: Which namespaces on one MongoDB process used the most time?
  phrasing_ops: 9
  slug: mongodb-collection-level-metrics-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, adds, edits, and removes custom database user privilege roles. Use custom roles to specify custom sets of actions that the MongoDB Cloud built-in roles can't describe. You define custom roles
  name: MongoDB Custom Database Roles API
  phrasing_intents:
  - id: listGroupCustomDbRoleRoles
    intent: List custom database roles in a project
    question: What custom database roles exist in my MongoDB Cloud project?
  - id: createGroupCustomDbRoleRole
    intent: Create a custom database role
    question: How do I define a new custom role with specific actions?
  - id: deleteGroupCustomDbRoleRole
    intent: Remove a custom database role
    question: How do I delete a custom role from a project?
  - id: getGroupCustomDbRoleRole
    intent: Get one custom database role
    question: What actions does a specific custom role grant?
  - id: updateGroupCustomDbRoleRole
    intent: Update a custom database role
    question: Can I change the actions a custom role grants?
  phrasing_ops: 5
  slug: mongodb-custom-database-roles-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, adds, edits, and removes Federated Database Instances. This resource requires your project ID. Changes to federated database instance configurations can affect costs.
  name: MongoDB Data Federation API
  phrasing_intents:
  - id: listGroupDataFederation
    intent: List federated database instances in a project
    question: Which federated database instances exist in my project?
  - id: createGroupDataFederation
    intent: Create a federated database instance
    question: How do I federate an external data source into my project?
  - id: deleteGroupDataFederation
    intent: Remove a federated database instance
    question: How do I remove a federated database instance from a project?
  - id: getGroupDataFederation
    intent: Get one federated database instance
    question: What are the details of a specific federated database instance?
  - id: updateGroupDataFederation
    intent: Update a federated database instance
    question: Can I change the hostnames or state of an existing federated instance?
  - id: listGroupDataFederationLimits
    intent: List query limits for a federated instance
    question: What query limits are set on my federated database instance?
  - id: deleteGroupDataFederationLimit
    intent: Delete a query limit from a federated instance
    question: How do I remove a query limit from a federated database instance?
  - id: getGroupDataFederationLimit
    intent: Get one query limit on a federated instance
    question: What is the current value of a specific query limit on my federated instance?
  phrasing_ops: 14
  slug: mongodb-data-federation-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, edits, and removes Atlas Data Lake Pipelines and associated runs.
  name: MongoDB Data Lake Pipelines API
  phrasing_intents:
  - id: listGroupPipelines
    intent: List data lake pipelines in a project
    question: Which data lake pipelines exist in my project?
  - id: createGroupPipeline
    intent: Create a data lake pipeline
    question: How do I create a data lake pipeline that ingests from a cluster?
  - id: deleteGroupPipeline
    intent: Delete a data lake pipeline
    question: How do I remove a data lake pipeline I no longer need?
  - id: getGroupPipeline
    intent: Get a data lake pipeline
    question: What source and sink does a specific data lake pipeline use?
  - id: updateGroupPipeline
    intent: Update a data lake pipeline
    question: Can I change the source of an existing data lake pipeline?
  - id: getGroupPipelineAvailableSchedules
    intent: List ingestion schedules for a data lake pipeline
    question: Which backup schedules can I use as a source for a data lake pipeline?
  - id: getGroupPipelineAvailableSnapshots
    intent: List backup snapshots for a data lake pipeline
    question: Which backup snapshots can I trigger a data lake pipeline run from?
  - id: pauseGroupPipeline
    intent: Pause a data lake pipeline
    question: How do I temporarily stop a data lake pipeline from ingesting?
  phrasing_ops: 13
  slug: mongodb-data-lake-pipelines-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, adds, edits, and removes database users.
  name: MongoDB Database Users API
  phrasing_intents:
  - id: listGroupDatabaseUsers
    intent: List database users in a project
    question: Which database users exist in my MongoDB Cloud project?
  - id: createGroupDatabaseUser
    intent: Create a database user in a project
    question: How do I add a new database user to a project?
  - id: deleteGroupDatabaseUser
    intent: Delete a database user from a project
    question: How do I remove a database user from a project?
  - id: getGroupDatabaseUser
    intent: Get one database user in a project
    question: What roles and scopes does a specific database user have?
  - id: updateGroupDatabaseUser
    intent: Update a database user in a project
    question: How do I change the roles of an existing database user?
  phrasing_ops: 5
  slug: mongodb-database-users-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns and edits the Encryption at Rest using Customer Key Management configuration. MongoDB Cloud encrypts all storage whether or not you use your own key management.
  name: MongoDB Encryption at Rest using Customer Key Management API
  phrasing_intents:
  - id: getGroupEncryptionAtRest
    intent: View a project's encryption at rest key settings
    question: How is encryption at rest configured for my Atlas project using customer-managed keys?
  - id: updateGroupEncryptionAtRest
    intent: Update a project's encryption at rest key settings
    question: How do I change the key management provider used for encryption at rest in a project?
  - id: listGroupEncryptionAtRestPrivateEndpoints
    intent: List private endpoints for customer key management
    question: What private endpoints exist for customer key management on my cloud provider?
  - id: createGroupEncryptionAtRestPrivateEndpoint
    intent: Create a private endpoint for customer key management
    question: How do I add a new customer key management private endpoint to a region?
  - id: requestGroupEncryptionAtRestPrivateEndpointDeletion
    intent: Delete a private endpoint for customer key management
    question: How do I remove a customer key management private endpoint from a region?
  - id: getGroupEncryptionAtRestPrivateEndpoint
    intent: Get one private endpoint for customer key management
    question: What status is a specific customer key management private endpoint in?
  phrasing_ops: 6
  slug: mongodb-encryption-at-rest-using-customer-key-management-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns events. This collection remains under revision and may change.
  name: MongoDB Events API
  phrasing_intents:
  - id: listEventTypes
    intent: List all Atlas event types
    question: What event types does MongoDB Cloud record?
  - id: listGroupEvents
    intent: List events for one project
    question: What events happened in one of my projects?
  - id: getGroupEvent
    intent: Get one event from a project
    question: Can I read a single event from one project?
  - id: listOrgEvents
    intent: List events for one organization
    question: What events happened across my whole organization?
  - id: getOrgEvent
    intent: Get one event from an organization
    question: Can I read a single event from my organization?
  phrasing_ops: 5
  slug: mongodb-events-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, adds, edits, and removes federation-related features such as role mappings and connected organization configurations.
  name: MongoDB Federated Authentication API
  phrasing_intents:
  - id: deleteFederationSetting
    intent: Delete a federation and its data
    question: How do I delete a federation and everything in it?
  - id: listFederationSettingConnectedOrgConfigs
    intent: List organizations in a federation
    question: Which organizations are connected to my federation?
  - id: removeFederationSettingConnectedOrgConfig
    intent: Remove an organization from a federation
    question: How do I disconnect one organization from a federation?
  - id: getFederationSettingConnectedOrgConfig
    intent: Get one organization's federation config
    question: What role mappings and domain restrictions does one connected organization have?
  - id: updateFederationSettingConnectedOrgConfig
    intent: Update an organization's federation config
    question: How do I change the role mappings for one connected organization?
  - id: listFederationSettingConnectedOrgConfigRoleMappings
    intent: List role mappings for an organization
    question: What role mappings are configured for one organization in a federation?
  - id: createFederationSettingConnectedOrgConfigRoleMapping
    intent: Add a role mapping to an organization
    question: How do I map a group from my identity provider to Atlas roles?
  - id: deleteFederationSettingConnectedOrgConfigRoleMapping
    intent: Remove an organization role mapping
    question: How do I delete a role mapping from one organization?
  phrasing_ops: 18
  slug: mongodb-federated-authentication-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, adds, edits, and removes flex clusters.
  name: MongoDB Flex Clusters API
  phrasing_intents:
  - id: listGroupFlexClusters
    intent: List flex clusters in a project
    question: Which flex clusters exist in my project?
  - id: createGroupFlexCluster
    intent: Create a flex cluster
    question: How do I create a flex cluster in a project?
  - id: deleteGroupFlexCluster
    intent: Delete a flex cluster
    question: How do I remove a flex cluster from a project?
  - id: getGroupFlexCluster
    intent: Get a flex cluster
    question: What provider settings does a flex cluster have?
  - id: updateGroupFlexCluster
    intent: Update a flex cluster
    question: Can I change the tags on an existing flex cluster?
  - id: tenantGroupFlexClusterUpgrade
    intent: Upgrade a flex cluster to a dedicated cluster
    question: How do I upgrade a flex cluster to a dedicated M10+ cluster?
  phrasing_ops: 6
  slug: mongodb-flex-clusters-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns and adds restore jobs for flex database deployments.
  name: MongoDB Flex Restore Jobs API
  phrasing_intents:
  - id: listGroupFlexClusterBackupRestoreJobs
    intent: List restore jobs for a Flex cluster
    question: Which restore jobs have run on my Flex cluster?
  - id: createGroupFlexClusterBackupRestoreJob
    intent: Restore a Flex cluster snapshot
    question: How do I restore a Flex cluster from a snapshot?
  - id: getGroupFlexClusterBackupRestoreJob
    intent: Get one Flex cluster restore job
    question: What is the status of a Flex cluster restore job?
  phrasing_ops: 3
  slug: mongodb-flex-restore-jobs-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns and requests to download flex database deployment snapshots.
  name: MongoDB Flex Snapshots API
  phrasing_intents:
  - id: downloadGroupFlexClusterBackup
    intent: Download a Flex cluster snapshot
    question: How do I download a snapshot of a Flex cluster?
  - id: listGroupFlexClusterBackupSnapshots
    intent: List snapshots of a Flex cluster
    question: What snapshots exist for a Flex cluster?
  - id: getGroupFlexClusterBackupSnapshot
    intent: Get one snapshot of a Flex cluster
    question: How do I look up a single Flex cluster snapshot?
  phrasing_ops: 3
  slug: mongodb-flex-snapshots-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, adds, and removes Global Cluster managed namespaces and custom zone mappings. Each collection in a Global Cluster is associated with a managed namespace. When you create a managed namespace f
  name: MongoDB Global Clusters API
  phrasing_intents:
  - id: getGroupClusterGlobalWrites
    intent: Check global writes for a cluster
    question: Is global writes enabled on my cluster?
  - id: deleteGroupClusterGlobalWriteCustomZoneMapping
    intent: Remove all custom zone mappings from a global cluster
    question: How do I reset a global cluster's zone mappings to the defaults?
  - id: createGroupClusterGlobalWriteCustomZoneMapping
    intent: Add a custom zone mapping to a global cluster
    question: How do I map a country code to a zone in a global cluster?
  - id: deleteGroupClusterGlobalWriteManagedNamespaces
    intent: Remove a managed namespace from a global cluster
    question: How do I stop managing a collection in a global cluster?
  - id: createGroupClusterGlobalWriteManagedNamespace
    intent: Manage a collection in a global cluster
    question: How do I make a collection in a global cluster use a custom shard key?
  phrasing_ops: 5
  slug: mongodb-global-clusters-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns invoices.
  name: MongoDB Invoices API
  phrasing_intents:
  - id: createOrgBillingCostExplorerUsageProcess
    intent: Start a cost usage query
    question: How do I pull usage cost data for a date range?
  - id: getOrgBillingCostExplorerUsage
    intent: Get a cost usage query result
    question: Has my cost usage query finished?
  - id: listOrgInvoices
    intent: List all invoices for an organization
    question: Which invoices has MongoDB billed my organization?
  - id: listOrgInvoicePending
    intent: List pending invoices for an organization
    question: What invoices are still accruing charges for this billing cycle?
  - id: getOrgInvoice
    intent: Get one invoice for an organization
    question: How do I view a single invoice?
  - id: getOrgInvoiceCsv
    intent: Download one invoice as CSV
    question: Can I download an invoice as CSV?
  - id: searchOrgInvoiceLineItems
    intent: Search an invoice's line items
    question: Which line items make up a particular invoice?
  - id: listSkus
    intent: List stock keeping units
    question: What products and services are available to bill?
  phrasing_ops: 13
  slug: mongodb-invoices-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, edits, verifies, and removes LDAP configurations. An LDAP configuration defines settings for MongoDB Cloud to connect to your LDAP server over TLS for user authentication and authorization. Y
  name: MongoDB LDAP Configuration API
  phrasing_intents:
  - id: getGroupUserSecurity
    intent: Get a project's LDAP or X.509 config
    question: What LDAP configuration is set on my project?
  - id: updateGroupUserSecurity
    intent: Update a project's LDAP or X.509 config
    question: How do I change the LDAP settings on a project?
  - id: deleteGroupUserSecurityLdapUserToDnMapping
    intent: Remove a project's LDAP user-to-DN mapping
    question: How do I clear the LDAP user-to-DN mapping on a project?
  - id: verifyGroupUserSecurityLdap
    intent: Test an Atlas project's LDAP settings
    question: Can I test my project's LDAP configuration before saving it?
  - id: getGroupUserSecurityLdapVerify
    intent: Check an LDAP verification request
    question: Has my LDAP configuration verification finished?
  phrasing_ops: 5
  slug: mongodb-ldap-configuration-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Manages Legacy Backup snapshots, restore jobs, schedules and checkpoints.
  name: MongoDB Legacy Backup API
  phrasing_intents:
  - id: listGroupClusterBackupCheckpoints
    intent: List legacy backup checkpoints for a cluster
    question: What legacy backup checkpoints exist for a cluster?
  - id: getGroupClusterBackupCheckpoint
    intent: Get one legacy backup checkpoint
    question: How do I look up a single legacy backup checkpoint by ID?
  - id: listGroupClusterRestoreJobs
    intent: List legacy backup restore jobs for a cluster
    question: Which legacy backup restore jobs have run on a cluster?
  - id: createGroupClusterRestoreJob
    intent: Restore a legacy backup snapshot
    question: How do I restore a legacy backup snapshot to a cluster?
  - id: getGroupClusterRestoreJob
    intent: Get one legacy backup restore job
    question: How do I check the status of a legacy restore job?
  - id: getGroupClusterSnapshotSchedule
    intent: Get a cluster's legacy snapshot schedule
    question: What snapshot schedule is configured for a legacy cluster?
  - id: updateGroupClusterSnapshotSchedule
    intent: Update a cluster's legacy snapshot schedule
    question: How do I change how often a cluster takes legacy snapshots?
  - id: listGroupClusterSnapshots
    intent: List legacy backup snapshots for a cluster
    question: Which legacy backup snapshots exist for a cluster?
  phrasing_ops: 11
  slug: mongodb-legacy-backup-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, edits, and removes maintenance windows. The maintenance procedure that MongoDB Cloud performs requires at least one replica set election during the maintenance window per replica set. You can
  name: MongoDB Maintenance Windows API
  phrasing_intents:
  - id: resetGroupMaintenanceWindow
    intent: Reset a project's maintenance window
    question: How do I clear the maintenance window for a project so it starts over?
  - id: getGroupMaintenanceWindow
    intent: Get a project's maintenance window
    question: When is the next maintenance window scheduled for my project?
  - id: updateGroupMaintenanceWindow
    intent: Change a project's maintenance window
    question: How do I move my project's maintenance window to a different day and hour?
  - id: toggleGroupMaintenanceWindowAutoDefer
    intent: Turn automatic maintenance deferral on or off
    question: How do I turn on automatic deferral of maintenance windows for a project?
  - id: deferGroupMaintenanceWindow
    intent: Defer a project's maintenance window
    question: How do I push back the maintenance window for a project by one week?
  phrasing_ops: 5
  slug: mongodb-maintenance-windows-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, adds, and edits MongoDB Cloud users.
  name: MongoDB Cloud Users API
  phrasing_intents:
  - id: listGroupUsers
    intent: List users in a project
    question: Who has access to a particular project?
  - id: addGroupUsers
    intent: Add a user to a project
    question: How do I give someone access to a project?
  - id: removeGroupUser
    intent: Remove a user from a project
    question: How do I revoke someone's access to a project?
  - id: getGroupUser
    intent: Get a user in a project
    question: What roles does a user have in a project?
  - id: addGroupUserRole
    intent: Add a role to a user in a project
    question: How do I give a user a new role in a project?
  - id: removeGroupUserRole
    intent: Remove a role from a user in a project
    question: How do I take a role away from a user in a project?
  - id: listOrgTeamUsers
    intent: List users on a team
    question: Which users belong to a team?
  - id: addOrgTeamUser
    intent: Add a user to a team
    question: How do I add a user to a team?
  phrasing_ops: 19
  slug: mongodb-mongodb-cloud-users-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns database deployment monitoring and logging data.
  name: MongoDB Monitoring and Logs API
  phrasing_intents:
  - id: downloadGroupClusterLog
    intent: Download a cluster host's log file
    question: Can I download the audit log for one host in my project?
  - id: listGroupHostFtsMetrics
    intent: List Atlas Search metrics for a process
    question: Which Atlas Search metric types are available for a process?
  - id: listGroupHostFtsMetricIndexMeasurements
    intent: List search index metrics for a namespace
    question: What search index metrics are available for a collection?
  - id: getGroupHostFtsMetricIndexMeasurements
    intent: Get search metrics for one index
    question: What are the search metrics for a single index?
  - id: listGroupHostFtsMetricMeasurements
    intent: List search hardware and status metrics
    question: What hardware and status metrics does Atlas Search report?
  - id: listGroupProcesses
    intent: List MongoDB processes in a project
    question: Which mongod and mongos processes run in my project?
  - id: getGroupProcess
    intent: Get one MongoDB process
    question: What details are returned for a single process?
  - id: listGroupProcessDatabases
    intent: List databases on a process
    question: Which databases run on a given process?
  phrasing_ops: 14
  slug: mongodb-monitoring-and-logs-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: 'Returns, adds, edits, and removes network peering containers and peering connections. When you deploy an M10+ dedicated cluster, Atlas creates a VPC for the selected provider and region or regions if '
  name: MongoDB Network Peering API
  phrasing_intents:
  - id: listGroupContainers
    intent: List network peering containers for one cloud provider
    question: Which VPC peering containers exist in my project for AWS?
  - id: createGroupContainer
    intent: Create a network peering container
    question: How do I create a new VPC peering container in a project?
  - id: listGroupContainerAll
    intent: List all network peering containers in a project
    question: What network peering containers exist across every cloud provider in my project?
  - id: deleteGroupContainer
    intent: Remove a network peering container
    question: How do I delete a VPC peering container from a project?
  - id: getGroupContainer
    intent: Get one network peering container
    question: What cloud provider and provisioned state does one VPC peering container have?
  - id: updateGroupContainer
    intent: Update a network peering container
    question: Can I change the cloud provider settings of an existing VPC peering container?
  - id: listGroupPeers
    intent: List network peering connections in a project
    question: Which network peering connections exist in my project?
  - id: createGroupPeer
    intent: Create a network peering connection
    question: How do I create a new VPC peering connection in a project?
  phrasing_ops: 13
  slug: mongodb-network-peering-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, adds, edits, or removes an online archive.
  name: MongoDB Online Archive API
  phrasing_intents:
  - id: listGroupClusterOnlineArchives
    intent: List online archives for a cluster
    question: Which online archives exist for a cluster in my project?
  - id: createGroupClusterOnlineArchive
    intent: Create an online archive
    question: How do I archive old data from a collection into an online archive?
  - id: downloadGroupClusterOnlineArchiveQueryLogs
    intent: Download query logs from an online archive
    question: Can I download the query logs that were run against my online archive?
  - id: deleteGroupClusterOnlineArchive
    intent: Remove an online archive
    question: How do I delete an online archive?
  - id: getGroupClusterOnlineArchive
    intent: Get one online archive
    question: What are the settings of a specific online archive?
  - id: updateGroupClusterOnlineArchive
    intent: Pause, resume or update an online archive
    question: Can I pause an online archive without deleting it?
  phrasing_ops: 6
  slug: mongodb-online-archive-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, adds, and edits organizational units in MongoDB Cloud.
  name: MongoDB Organizations API
  phrasing_intents:
  - id: listOrgs
    intent: List organizations I can access
    question: Which MongoDB Cloud organizations does my API key have access to?
  - id: createOrg
    intent: Create a new organization
    question: How do I create a new organization in MongoDB Cloud?
  - id: deleteOrg
    intent: Delete an organization
    question: How do I remove an organization I no longer need?
  - id: getOrg
    intent: Get one organization
    question: What are the details of a specific organization?
  - id: updateOrg
    intent: Rename an organization
    question: Can I rename an existing organization?
  - id: getOrgGroups
    intent: List projects in an organization
    question: Which projects belong to a given organization?
  - id: listOrgInvites
    intent: List pending organization invitations
    question: Who is still waiting to accept an invitation to my organization?
  - id: updateOrgInvites
    intent: Update pending organization invitations
    question: Can I change the roles on several pending organization invitations at once?
  phrasing_ops: 20
  slug: mongodb-organizations-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns suggested indexes and slow query data for a database deployment. Also enables or disables MongoDB Cloud-managed slow operation thresholds. To view field values in a sample query, you must have
  name: MongoDB Performance Advisor API
  phrasing_intents:
  - id: listGroupClusterPerformanceAdvisorDropIndexSuggestions
    intent: List indexes the Performance Advisor suggests dropping
    question: Which indexes does the Performance Advisor recommend dropping to free up storage?
  - id: listGroupClusterPerformanceAdvisorSchemaAdvice
    intent: Get schema recommendations from Performance Advisor
    question: What schema changes does the Performance Advisor recommend for my cluster?
  - id: listGroupClusterPerformanceAdvisorSuggestedIndexes
    intent: List indexes suggested by Performance Advisor
    question: What indexes has Performance Advisor suggested to speed up slow queries?
  - id: getGroupManagedSlowMs
    intent: Check whether managed slow operation threshold is enabled
    question: Is the managed slow operation threshold turned on for my project?
  - id: disableGroupManagedSlowMs
    intent: Disable the managed slow operation threshold
    question: How do I turn off the managed slow operation threshold?
  - id: enableGroupManagedSlowMs
    intent: Enable the managed slow operation threshold
    question: How do I turn on the managed slow operation threshold?
  - id: listGroupProcessPerformanceAdvisorNamespaces
    intent: List namespaces with slow queries on a host
    question: Which namespaces on a host are experiencing slow queries?
  - id: listGroupProcessPerformanceAdvisorSlowQueryLogs
    intent: List slow queries from the Performance Advisor
    question: What slow queries has the Performance Advisor and Query Profiler found?
  phrasing_ops: 11
  slug: mongodb-performance-advisor-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, adds, edits, and removes private endpoint services.
  name: MongoDB Private Endpoint Services API
  phrasing_intents:
  - id: createGroupPrivateEndpointEndpointService
    intent: Create a private endpoint service
    question: How do I create a private endpoint service for AWS or Azure in a project?
  - id: updateGroupPrivateEndpointEndpointService
    intent: Update a private endpoint service
    question: How do I change the supported remote regions of an existing private endpoint service?
  - id: getGroupPrivateEndpointRegionalMode
    intent: Check regional private endpoint status
    question: Can each region in my project create multiple private endpoints?
  - id: toggleGroupPrivateEndpointRegionalMode
    intent: Enable or disable regional private endpoints
    question: How do I allow multiple private endpoints per region in a project?
  - id: listGroupPrivateEndpointEndpointService
    intent: List private endpoint services for a provider
    question: Which private endpoint services exist for AWS or Azure in my project?
  - id: deleteGroupPrivateEndpointEndpointService
    intent: Remove a private endpoint service
    question: How do I delete a private endpoint service from a project?
  - id: getGroupPrivateEndpointEndpointService
    intent: Get one private endpoint service
    question: How do I look up a single private endpoint service by ID?
  - id: createGroupPrivateEndpointEndpointServiceEndpoint
    intent: Create a private endpoint for a cloud provider
    question: How do I add a private endpoint so my cloud provider can connect to my project privately?
  phrasing_ops: 10
  slug: mongodb-private-endpoint-services-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: 'Returns, adds, edits, and removes access tokens to use the MongoDB Cloud API. MongoDB Cloud applies these keys to organizations. These resources can return, assign, or revoke use of these keys within '
  name: MongoDB Programmatic API Keys API
  phrasing_intents:
  - id: listGroupApiKeys
    intent: List API keys assigned to a project
    question: Which organization API keys are assigned to a particular project?
  - id: createGroupApiKey
    intent: Create an API key for a project
    question: How do I create a new API key for one project?
  - id: removeGroupApiKey
    intent: Unassign an API key from a project
    question: How do I take an API key off a project?
  - id: updateGroupApiKeyRoles
    intent: Change an API key's roles in a project
    question: Can I change the roles granted to an API key in a project?
  - id: addGroupApiKey
    intent: Assign an existing API key to a project
    question: Can I assign an organization API key I already created to a project?
  - id: listOrgApiKeys
    intent: List an organization's API keys
    question: What organization API keys exist across my whole organization?
  - id: createOrgApiKey
    intent: Create an organization API key
    question: How do I generate a programmatic API key for my whole organization?
  - id: deleteOrgApiKey
    intent: Remove an organization API key
    question: How do I delete an organization API key?
  phrasing_ops: 14
  slug: mongodb-programmatic-api-keys-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, adds, edits, and removes network access limits to database deployments in Atlas. This resource replaces the whitelist resource. Atlas removed whitelists in July 2021. Update your applications
  name: MongoDB Project IP Access List API
  phrasing_intents:
  - id: listGroupAccessListEntries
    intent: List a project's IP access list entries
    question: Which IP addresses and CIDR blocks are on my project's IP access list?
  - id: createGroupAccessListEntry
    intent: Add IP addresses to a project's access list
    question: How do I let a new IP address connect to my Atlas cluster?
  - id: deleteGroupAccessListEntry
    intent: Remove an entry from a project's IP access list
    question: How do I block an IP address from connecting to my project's clusters?
  - id: getGroupAccessListEntry
    intent: Get one entry from a project's IP access list
    question: Is a particular IP address on my project's access list?
  - id: getGroupAccessListStatus
    intent: Check whether an access list entry applies to all clouds
    question: Does a given IP access list entry apply to every cloud provider serving my project?
  phrasing_ops: 5
  slug: mongodb-project-ip-access-list-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, adds, and edits collections of clusters and users in MongoDB Cloud.
  name: MongoDB Projects API
  phrasing_intents:
  - id: listGroups
    intent: List all projects
    question: Which projects exist in my MongoDB Cloud organization?
  - id: createGroup
    intent: Create a project
    question: How do I create a new project to group clusters for a workload?
  - id: getGroupByName
    intent: Look up a project by name
    question: How do I find a project when I only know its name?
  - id: deleteGroup
    intent: Delete a project
    question: How do I remove a project I no longer use?
  - id: getGroup
    intent: Get one project by ID
    question: How do I fetch a single project's details from its ID?
  - id: updateGroup
    intent: Rename or retag a project
    question: How do I rename a project?
  - id: addGroupAccessUser
    intent: Add a user to a project
    question: How do I add an existing MongoDB Cloud user to a project?
  - id: listGroupInvites
    intent: List pending invitations to a project
    question: Who is still waiting to accept an invitation to my project?
  phrasing_ops: 23
  slug: mongodb-projects-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: You can continually export mongod, mongos, and audit logs to an AWS S3 bucket. The new `/logIntegrations` API provides 1-minute log export on a best-effort basis. The existing `/pushBasedLogExport` AP
  name: MongoDB Push-Based Log Export API
  phrasing_intents:
  - id: listGroupLogIntegrations
    intent: List a project's log integrations
    question: Which log integrations are configured for my project?
  - id: createGroupLogIntegration
    intent: Create a project log integration
    question: How do I send my project's logs to S3?
  - id: deleteGroupLogIntegration
    intent: Remove a project log integration
    question: How do I stop sending my project's logs to a destination?
  - id: getGroupLogIntegration
    intent: Get a project log integration
    question: What are the settings of one log integration in my project?
  - id: updateGroupLogIntegration
    intent: Update a project log integration
    question: How do I change which log types a project integration exports?
  - id: deleteGroupPushBasedLogExport
    intent: Disable push-based log export for a project
    question: How do I stop pushing my project's logs to S3?
  - id: getGroupPushBasedLogExport
    intent: Get a project's push-based log export
    question: Is push-based log export enabled for my project?
  - id: updateGroupPushBasedLogExport
    intent: Update a project's push-based log export
    question: How do I change the S3 bucket a project log export uses?
  phrasing_ops: 14
  slug: mongodb-push-based-log-export-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: The Query Shape Insights API from MongoDB — 4 operation(s) for query shape insights.
  name: MongoDB Query Shape Insights API
  phrasing_intents:
  - id: listGroupClusterQueryShapeInsightSummaries
    intent: Summarize query shape statistics for a cluster
    question: How do I get summary statistics for query shapes on a cluster?
  - id: getGroupClusterQueryShapeInsightDetails
    intent: Get details for a query shape hash
    question: What statistics are available for a specific query shape hash?
  - id: listGroupClusterQueryShapes
    intent: List rejected query shapes on a cluster
    question: Which query shapes have been rejected on my cluster?
  - id: getGroupClusterQueryShape
    intent: Get one rejected query shape
    question: What does a single rejected query shape look like?
  - id: updateGroupClusterQueryShape
    intent: Reject or unreject a query shape
    question: How do I stop a rejected query shape from running on my cluster?
  phrasing_ops: 5
  slug: mongodb-query-shape-insights-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns details about rate limit policies for the Atlas Administration API.
  name: MongoDB Rate Limiting API
  phrasing_intents:
  - id: listRateLimits
    intent: List rate limits for endpoints
    question: Which rate limits apply to a particular endpoint path?
  - id: getRateLimit
    intent: Get one rate limit endpoint set
    question: What are the rate limits for a specific endpoint set?
  phrasing_ops: 2
  slug: mongodb-rate-limiting-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Configure and manage Atlas Resource Policies within your organization.
  name: MongoDB Resource Policies API
  phrasing_intents:
  - id: getOrgNonCompliantResources
    intent: List resources that violate resource policies
    question: Which resources in my organization are non-compliant with our resource policies?
  - id: listOrgResourcePolicies
    intent: List all resource policies for an organization
    question: What resource policies exist across my organization?
  - id: createOrgResourcePolicy
    intent: Create an organization resource policy
    question: How do I create a new resource policy for my whole organization?
  - id: deleteOrgResourcePolicy
    intent: Delete an organization resource policy
    question: How do I remove a resource policy from my organization?
  - id: getOrgResourcePolicy
    intent: Get one organization resource policy
    question: What policies make up a specific resource policy?
  - id: updateOrgResourcePolicy
    intent: Update an organization resource policy
    question: Can I change the policies inside an existing resource policy?
  - id: validateOrgResourcePolicies
    intent: Validate a resource policy before creating it
    question: Can I check a resource policy for errors before saving it?
  phrasing_ops: 7
  slug: mongodb-resource-policies-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Creates one index to a database deployment in a rolling manner. Rolling indexes build indexes on the applicable nodes sequentially and may reduce the performance impact of an index build if your deplo
  name: MongoDB Rolling Index API
  phrasing_intents:
  - id: createGroupClusterIndexRollingIndex
    intent: Create a rolling index on a cluster
    question: How do I create an index on a cluster in a rolling way?
  phrasing_ops: 1
  slug: mongodb-rolling-index-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns details that describe the MongoDB Cloud build and the access token that requests this resource. This starts the MongoDB Cloud API.
  name: MongoDB Root API
  phrasing_intents:
  - id: getSystemStatus
    intent: Check the Atlas application status
    question: Is the MongoDB Atlas application up and running?
  - id: listControlPlaneIpAddresses
    intent: List control plane IP addresses
    question: Which IP addresses does the Atlas control plane use?
  phrasing_ops: 2
  slug: mongodb-root-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, adds, edits, and removes serverless instances.
  name: MongoDB Serverless Instances API
  phrasing_intents:
  - id: listGroupServerlessInstances
    intent: List serverless instances in a project
    question: Which serverless instances exist in my project?
  - id: getGroupServerlessInstance
    intent: Get one serverless instance
    question: How do I look up a single serverless instance by name?
  phrasing_ops: 2
  slug: mongodb-serverless-instances-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, adds, edits, and removes private endpoints for serverless instances. To learn more, see the Atlas Administration API tab on the following tutorial.
  name: MongoDB Serverless Private Endpoints API
  phrasing_intents:
  - id: listGroupPrivateEndpointServerlessInstanceEndpoint
    intent: List private endpoints for a serverless instance
    question: Which private endpoints are attached to my serverless instance?
  - id: createGroupPrivateEndpointServerlessInstanceEndpoint
    intent: Create a private endpoint for a serverless instance
    question: How do I attach a private endpoint to a serverless instance?
  - id: deleteGroupPrivateEndpointServerlessInstanceEndpoint
    intent: Remove a private endpoint from a serverless instance
    question: How do I detach a private endpoint from a serverless instance?
  - id: getGroupPrivateEndpointServerlessInstanceEndpoint
    intent: Get one private endpoint on a serverless instance
    question: What provider and status does one tenant endpoint on my serverless instance have?
  - id: updateGroupPrivateEndpointServerlessInstanceEndpoint
    intent: Update a private endpoint on a serverless instance
    question: Can I change the cloud provider of a tenant endpoint on a serverless instance?
  phrasing_ops: 5
  slug: mongodb-serverless-private-endpoints-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Endpoints for managing Service Accounts and secrets. Service Accounts are used for programmatic access to the Atlas Admin API through the OAuth 2.0 Client Credentials flow.
  name: MongoDB Service Accounts API
  phrasing_intents:
  - id: listGroupServiceAccounts
    intent: List a project's service accounts
    question: Which service accounts exist for a given project?
  - id: createGroupServiceAccount
    intent: Create a service account for a project
    question: How do I create a service account that can act on a single project?
  - id: deleteGroupServiceAccount
    intent: Remove a service account from a project
    question: How do I revoke a service account's access to one project?
  - id: getGroupServiceAccount
    intent: Get one project service account
    question: What roles does a specific service account in a project have?
  - id: updateGroupServiceAccount
    intent: Update a project service account
    question: Can I change the roles of a service account in a project?
  - id: listGroupServiceAccountAccessList
    intent: List a project service account's IP access list
    question: Which IP addresses are allowed to call a project service account?
  - id: createGroupServiceAccountAccessList
    intent: Add access list entries to a project service account
    question: How do I allow a new IP address on my project service account?
  - id: deleteGroupServiceAccountAccessListEntry
    intent: Remove an IP from a project service account's access list
    question: How do I block an IP address from calling a project service account?
  phrasing_ops: 22
  slug: mongodb-service-accounts-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, adds, edits, and removes Streams Workspaces. This resource requires your project ID.
  name: MongoDB Streams API
  phrasing_intents:
  - id: listGroupStreamWorkspaces
    intent: List stream workspaces in a project
    question: Which stream processing workspaces exist in my project?
  - id: createGroupStreamWorkspace
    intent: Create a stream workspace
    question: How do I create a stream workspace for a data pipeline in a project?
  - id: getGroupStreamAccountDetails
    intent: Get account and VPC IDs for a stream workspace region
    question: What account and VPC IDs does my stream workspace use in a cloud region?
  - id: listGroupStreamActiveVpcPeeringConnections
    intent: List active incoming VPC peering connections
    question: Which incoming VPC peering connections are active for my stream workspace?
  - id: listGroupStreamPrivateLinkConnections
    intent: List private link connections for a project
    question: Which private link connections are set up for my stream workspace?
  - id: createGroupStreamPrivateLinkConnection
    intent: Create a private link connection
    question: How do I connect a Kafka cluster to my stream workspace over a private link?
  - id: deleteGroupStreamPrivateLinkConnection
    intent: Delete a private link connection
    question: How do I remove a private link connection from my stream workspace?
  - id: getGroupStreamPrivateLinkConnection
    intent: Get one private link connection
    question: What are the details of a specific private link connection?
  phrasing_ops: 37
  slug: mongodb-streams-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, adds, edits, or removes teams.
  name: MongoDB Teams API
  phrasing_intents:
  - id: listGroupTeams
    intent: List teams in a project
    question: Which teams have access to a particular project?
  - id: addGroupTeams
    intent: Add teams to a project
    question: How do I add several teams to a project at once?
  - id: removeGroupTeam
    intent: Remove a team from a project
    question: How do I revoke a team's access to a project?
  - id: getGroupTeam
    intent: Get one team in a project
    question: What roles does a specific team have in a project?
  - id: updateGroupTeam
    intent: Change a team's roles in a project
    question: Can I change the roles a team holds in a project?
  - id: listOrgTeams
    intent: List teams in an organization
    question: Which teams exist across all of my organization's projects?
  - id: createOrgTeam
    intent: Create a team in an organization
    question: How do I create a new team for my organization?
  - id: getOrgTeamByName
    intent: Look up an organization team by name
    question: What team ID matches a team name in my organization?
  phrasing_ops: 13
  slug: mongodb-teams-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: 'Returns, adds, edits, and removes third-party service integration configurations. MongoDB Cloud sends alerts to each third-party service that you configure. **IMPORTANT**: Each project can only have o'
  name: MongoDB Third-Party Integrations API
  phrasing_intents:
  - id: listGroupIntegrations
    intent: List third-party service integrations
    question: Which third-party services are integrated into my project?
  - id: deleteGroupIntegration
    intent: Remove a third-party service integration
    question: How do I remove an integration from my project?
  - id: getGroupIntegration
    intent: Get one third-party service integration
    question: What are the settings for one specific integration type?
  - id: createGroupIntegration
    intent: Create a third-party service integration
    question: How do I add a new integration to my project?
  - id: updateGroupIntegration
    intent: Update a third-party service integration
    question: How do I change the settings of an existing integration?
  phrasing_ops: 5
  slug: mongodb-third-party-integrations-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: Returns, edits, and removes user-managed X.509 configurations. Also returns and generates MongoDB Cloud-managed X.509 certificates for database users. The following resources help manage database user
  name: MongoDB X.509 Authentication API
  phrasing_intents:
  - id: listGroupDatabaseUserCerts
    intent: List a database user's X.509 certificates
    question: Which X.509 certificates are assigned to a MongoDB Cloud database user?
  - id: createGroupDatabaseUserCert
    intent: Generate an X.509 certificate for a database user
    question: How do I generate a new X.509 certificate for a database user?
  - id: disableGroupUserSecurityCustomerX509
    intent: Disable customer-managed X.509
    question: How do I turn off self-managed X.509 for a project?
  phrasing_ops: 3
  slug: mongodb-x-509-authentication-api
- baseURL: https://cloud.mongodb.com
  baseurl_source: declared
  description: Returns, adds, edits, and removes API Keys for your AI Models.
  name: MongoDB AI Model API Keys API
  phrasing_intents:
  - id: listGroupAiModelApiKeys
    intent: List AI model API keys for a project
    question: Which AI model API keys are set up for my project?
  - id: createGroupAiModelApiKey
    intent: Create an AI model API key for a project
    question: How do I generate an AI model API key for a project?
  - id: deleteGroupAiModelApiKey
    intent: Delete an AI model API key from a project
    question: How do I revoke an AI model API key from a project?
  - id: getGroupAiModelApiKey
    intent: Get one AI model API key for a project
    question: What are the details of a single AI model key in my project?
  - id: updateGroupAiModelApiKey
    intent: Rename an AI model API key in a project
    question: Can I rename an AI model API key in my project?
  - id: listOrgAiModelApiKeys
    intent: List AI model API keys for an organization
    question: Which AI model API keys exist across all projects in my organization?
  - id: getOrgAiModelApiKey
    intent: Get one AI model API key for an org
    question: How do I look up a single AI model API key for an organization?
  phrasing_ops: 7
  slug: mongodb-ai-model-api-keys-api
- baseURL: https://cloud.mongodb.com
  baseurl_source: declared
  description: Returns, adds, edits, and removes Rate Limits for your AI Models.
  name: MongoDB AI Model Rate Limits API
  phrasing_intents:
  - id: getGroupAiModelApiCloudGeographyModelGroupNameRateLimits
    intent: Get a model group's scoped rate limit
    question: What are the requests per minute and tokens per minute limits for one model group in a geography?
  - id: updateGroupAiModelApiCloudGeographyModelGroupNameRateLimits
    intent: Update a model group's scoped rate limit
    question: How do I raise the requests per minute limit for one model group in a geography?
  - id: resetGroupAiModelApiCloudGeographyModelGroupNameRateLimits
    intent: Reset a model group's scoped rate limit to default
    question: How do I restore the default rate limit for one model group in a geography?
  - id: getGroupAiModelApiRateLimits
    intent: List a group's AI model rate limits
    question: What are the AI model rate limits for my project?
  - id: resetGroupAiModelApiRateLimits
    intent: Reset a group's AI model rate limits to default
    question: How do I restore all AI model rate limits for a group to default values?
  - id: getOrgAiModelApiCloudGeographyModelGroupNameRateLimits
    intent: Get an AI model group's rate limit
    question: What quota limit is set for an AI model group in a geography?
  - id: getOrgAiModelApiRateLimits
    intent: List an organization's AI model rate limits
    question: What are the AI model rate limits for my organization?
  phrasing_ops: 7
  slug: mongodb-ai-model-rate-limits-api
- baseURL: https://cloud.mongodb.com
  baseurl_source: declared
  description: Returns, creates, updates, and removes metric integration configurations for a project.
  name: MongoDB Metric Integrations API
  phrasing_intents:
  - id: listGroupMetricIntegrations
    intent: List metric integrations for a project
    question: Which metric integrations are configured on my project?
  - id: createGroupMetricIntegration
    intent: Create a metric integration for a project
    question: How do I send Atlas metrics to my own OpenTelemetry collector?
  - id: deleteGroupMetricIntegration
    intent: Remove a metric integration
    question: How do I remove a metric integration from my project?
  - id: getGroupMetricIntegration
    intent: Get one metric integration
    question: What endpoint and auth method does a specific metric integration use?
  - id: updateGroupMetricIntegration
    intent: Update a metric integration
    question: How do I change the endpoint a metric integration exports to?
  phrasing_ops: 5
  slug: mongodb-metric-integrations-api
- baseURL: https://cloud.mongodb.com
  baseurl_source: declared
  description: Returns and starts overload protection simulations for a cluster.
  name: MongoDB Overload Protection Simulation API
  phrasing_intents:
  - id: listGroupClusterOverloadSimulations
    intent: List overload protection simulations on a cluster
    question: Which overload protection simulations have run on my cluster?
  - id: createGroupClusterOverloadSimulation
    intent: Start an overload protection simulation
    question: How do I stress-test a cluster's overload protection?
  - id: deleteGroupClusterOverloadSimulation
    intent: Delete an overload protection simulation
    question: How do I clean up a completed overload protection simulation?
  - id: getGroupClusterOverloadSimulation
    intent: Get one overload protection simulation
    question: What is the status of a specific overload protection simulation?
  phrasing_ops: 4
  slug: mongodb-overload-protection-simulation-api
- baseURL: https://cloud.mongodb.com
  baseurl_source: declared
  description: Returns and manages Remote MCP configurations for organizations and projects.
  name: MongoDB Remote MCP Configurations API
  phrasing_intents:
  - id: listGroupMcpConfigs
    intent: List MCP configurations for a project
    question: Which MCP configurations are set up for my project?
  - id: createGroupMcpConfig
    intent: Create an MCP configuration for a project
    question: How do I create an MCP configuration for a project?
  - id: deleteGroupMcpConfig
    intent: Delete an MCP configuration for a project
    question: Can I delete a project-level MCP configuration?
  - id: getGroupMcpConfig
    intent: Get one MCP configuration for a project
    question: What roles and IP access does a project-level MCP config have?
  - id: updateGroupMcpConfig
    intent: Update an MCP configuration for a project
    question: Can I change the IP access list of a project-level MCP config?
  - id: listGroupMcpConfigSecrets
    intent: List secrets for a project MCP configuration
    question: Which secrets exist on a project-level MCP configuration?
  - id: createGroupMcpConfigSecret
    intent: Create a secret for a project MCP configuration
    question: How do I generate a new secret for a project-level MCP configuration?
  - id: deleteGroupMcpConfigSecret
    intent: Delete a secret for a project MCP configuration
    question: Can I revoke one secret from a project-level MCP configuration?
  phrasing_ops: 18
  slug: mongodb-remote-mcp-configurations-api
artifact_total: 328
collections:
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking API
  slug: open-mongodb-access-tracking-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Activity Feed API
  slug: open-mongodb-activity-feed-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Alert Configurations API
  slug: open-mongodb-alert-configurations-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Alerts API
  slug: open-mongodb-alerts-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Atlas Search API
  slug: open-mongodb-atlas-search-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Auditing API
  slug: open-mongodb-auditing-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking AWS Clusters DNS API
  slug: open-mongodb-aws-clusters-dns-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Cloud Backups API
  slug: open-mongodb-cloud-backups-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Cloud Migration Service API
  slug: open-mongodb-cloud-migration-service-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Cloud Provider Access API
  slug: open-mongodb-cloud-provider-access-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Cluster Outage Simulation API
  slug: open-mongodb-cluster-outage-simulation-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Clusters API
  slug: open-mongodb-clusters-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Collection Level Metrics API
  slug: open-mongodb-collection-level-metrics-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Custom Database Roles API
  slug: open-mongodb-custom-database-roles-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Data Federation API
  slug: open-mongodb-data-federation-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Data Lake Pipelines API
  slug: open-mongodb-data-lake-pipelines-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Database Users API
  slug: open-mongodb-database-users-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Encryption at Rest using Customer Key Management API
  slug: open-mongodb-encryption-at-rest-using-customer-key-management-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Events API
  slug: open-mongodb-events-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Federated Authentication API
  slug: open-mongodb-federated-authentication-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Flex Clusters API
  slug: open-mongodb-flex-clusters-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Flex Restore Jobs API
  slug: open-mongodb-flex-restore-jobs-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Flex Snapshots API
  slug: open-mongodb-flex-snapshots-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Global Clusters API
  slug: open-mongodb-global-clusters-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Invoices API
  slug: open-mongodb-invoices-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking LDAP Configuration API
  slug: open-mongodb-ldap-configuration-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Legacy Backup API
  slug: open-mongodb-legacy-backup-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Maintenance Windows API
  slug: open-mongodb-maintenance-windows-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking MongoDB Cloud Users API
  slug: open-mongodb-mongodb-cloud-users-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Monitoring and Logs API
  slug: open-mongodb-monitoring-and-logs-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Network Peering API
  slug: open-mongodb-network-peering-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Online Archive API
  slug: open-mongodb-online-archive-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Organizations API
  slug: open-mongodb-organizations-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Performance Advisor API
  slug: open-mongodb-performance-advisor-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Private Endpoint Services API
  slug: open-mongodb-private-endpoint-services-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Programmatic API Keys API
  slug: open-mongodb-programmatic-api-keys-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Project IP Access List API
  slug: open-mongodb-project-ip-access-list-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Projects API
  slug: open-mongodb-projects-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Push-Based Log Export API
  slug: open-mongodb-push-based-log-export-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Query Shape Insights API
  slug: open-mongodb-query-shape-insights-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Rate Limiting API
  slug: open-mongodb-rate-limiting-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Resource Policies API
  slug: open-mongodb-resource-policies-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Rolling Index API
  slug: open-mongodb-rolling-index-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Root API
  slug: open-mongodb-root-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Serverless Instances API
  slug: open-mongodb-serverless-instances-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Serverless Private Endpoints API
  slug: open-mongodb-serverless-private-endpoints-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Service Accounts API
  slug: open-mongodb-service-accounts-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Streams API
  slug: open-mongodb-streams-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Teams API
  slug: open-mongodb-teams-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking Third-Party Integrations API
  slug: open-mongodb-third-party-integrations-api
- collection_type: open
  name: MongoDB Atlas Administration Access Tracking X.509 Authentication API
  slug: open-mongodb-x-509-authentication-api
common:
- group: commercial
  href: https://artifacts.apis.io/mongodb/finops/mongodb-finops.yml
  title: ''
  type: FinOps
  url: finops/mongodb-finops.yml
- group: design
  href: https://artifacts.apis.io/mongodb/rules/mongodb-rules.yml
  title: ''
  type: Spectral
  url: rules/mongodb-rules.yml
- group: design
  href: https://artifacts.apis.io/mongodb/json-ld/mongodb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mongodb-context.jsonld
- group: design
  href: https://artifacts.apis.io/mongodb/vocabulary/mongodb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mongodb-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mongodb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mongodb/data-model/mongodb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mongodb-data-model.yml
- group: build
  href: https://artifacts.apis.io/mongodb/cli/mongodb-cli.yml
  title: ''
  type: CLI
  url: cli/mongodb-cli.yml
- group: operate
  href: https://artifacts.apis.io/mongodb/changelog/mongodb-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mongodb-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.mongodb.com/
- group: design
  href: https://artifacts.apis.io/mongodb/errors/mongodb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mongodb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mongodb/conformance/mongodb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mongodb-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mongodb/llms/mongodb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mongodb-llms.txt
- group: agent
  href: https://artifacts.apis.io/mongodb/well-known/mongodb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mongodb-well-known.yml
- group: other
  href: https://artifacts.apis.io/mongodb/hosts/mongodb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mongodb-hosts.yml
- group: other
  href: https://artifacts.apis.io/mongodb/vendors/mongodb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mongodb-vendors.yml
- group: build
  href: https://artifacts.apis.io/mongodb/packages/mongodb-packages.yml
  title: ''
  type: SDKs
  url: packages/mongodb-packages.yml
- group: build
  href: https://artifacts.apis.io/mongodb/packages/mongodb-packages.yml
  title: ''
  type: Packages
  url: packages/mongodb-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.mongodb.com/products/capabilities/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.mongodb.com/company/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.mongodb.com/company/leadership
- group: docs
  title: ''
  type: Documentation
  url: https://www.mongodb.com/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.mongodb.com/docs/manual/release-notes/
- group: docs
  title: ''
  type: APIReference
  url: https://www.mongodb.com/docs/manual/reference/geojson/
- group: start
  title: ''
  type: SignUp
  url: https://www.mongodb.com/cloud/atlas/register
- group: operate
  href: https://artifacts.apis.io/mongodb/rate-limits/mongodb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mongodb-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mongodb.com/pricing
- group: commercial
  href: https://artifacts.apis.io/mongodb/plans/mongodb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mongodb-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/mongodb/capabilities/mongodb-capability-edges.yml
  title: MongoDB Business Capability Map
  type: CapabilityMap
  url: capabilities/mongodb-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mongodb/agentic-access/mongodb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mongodb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mongodb/security/mongodb-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mongodb-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mongodb/security/mongodb-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mongodb-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mongodb/security/mongodb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mongodb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mongodb/authentication/mongodb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mongodb-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mongodb/scopes/mongodb-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mongodb-scopes.yml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/mongodb-js/mongodb-mcp-server
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mongodbinc
- group: company
  title: ''
  type: Website
  url: https://www.mongodb.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mongodb.com/docs/atlas/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://www.mongodb.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.mongodb.com/support
- group: operate
  title: ''
  type: Community
  url: https://www.mongodb.com/community
- group: start
  title: ''
  type: Portal
  url: https://www.mongodb.com/developer/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mongodb.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mongodb.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mongodb.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mongodb
- group: build
  title: ''
  type: Integrations
  url: https://www.mongodb.com/company/partners
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mongodb/agent-skills
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/mongodb/openapi/blob/e579b1476f09280be945ffc1872c92f5a7e84c61/tools/spectral/.spectral.yaml
- group: commercial
  href: https://artifacts.apis.io/mongodb/terms/mongodb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mongodb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mongodb/privacy/mongodb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mongodb-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mongodb/compliance/mongodb-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mongodb-compliance.yml
- group: other
  href: https://artifacts.apis.io/mongodb/eligibility/mongodb-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mongodb-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mongodb/ai-preferences/mongodb-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mongodb-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mongodb/data-license/mongodb-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mongodb-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mongodb/skill-gate
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mongodb/agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mongodb/agent-engine-examples
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mongodb/agent-engine-client-libraries
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mongodb/tines-claude
created: '2024'
description: MongoDB provides a document‑model database platform that can be deployed on any cloud or on‑premises infrastructure. It offers services such as MongoDB Atlas for multi‑cloud data management, vector search, real‑time operational workloads, and tools like Compass for GUI access. The platform is used by developers and enterprises building applications that require scalable, searchable, and AI‑enabled data handling.
features:
- Atlas M0 Free shared cluster (512 MB, 100 ops/sec)
- Atlas Flex with $8-$30/month capped pricing
- Atlas Dedicated M10+ from ~$0.08/hr ($57/month)
- 'Atlas Serverless: $0.10/M reads, $1.00/M writes, $0.025/GB-month storage'
- Atlas Search and Atlas Vector Search
- Atlas Stream Processing
- Atlas Data Federation across S3 and Atlas
- Atlas Data API and GraphQL API
- Atlas App Services (formerly Realm)
- Atlas Admin API for programmatic cluster management
- Multi-cloud across AWS, Azure, GCP
- Multi-region clusters with global write zones
- BI Connector for SQL access
- Online archive for cold data tiering
- Backups with point-in-time restore
- VPC Peering and Private Endpoints
- LDAP, X.509, and AWS IAM authentication
finops:
- has_sources: true
  method: derived
  name: MongoDB Finops
  primary_unit: hour
  service_category: ''
  slug: mongodb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mongodb.png
json_schemas:
- name: Acknowledge Alert
  property_count: 4
  slug: mongodb-acknowledge-alert
- name: ActivityFeedLinkResponse
  property_count: 2
  slug: mongodb-activity-feed-link-response
- name: AlertViewForNdsGroup
  property_count: 0
  slug: mongodb-alert-view-for-nds-group
- name: Toggle Request
  property_count: 1
  slug: mongodb-alerts-toggle
- name: ApiAtlasCheckpointView
  property_count: 9
  slug: mongodb-api-atlas-checkpoint-view
- name: ApiAtlasModifyEndpointServiceRequestView
  property_count: 2
  slug: mongodb-api-atlas-modify-endpoint-service-request-view
- name: ApiAtlasNonCompliantResourceView
  property_count: 5
  slug: mongodb-api-atlas-non-compliant-resource-view
- name: ApiAtlasResourcePolicyCreateView
  property_count: 3
  slug: mongodb-api-atlas-resource-policy-create-view
- name: ApiAtlasResourcePolicyEditView
  property_count: 3
  slug: mongodb-api-atlas-resource-policy-edit-view
- name: ApiAtlasResourcePolicyView
  property_count: 10
  slug: mongodb-api-atlas-resource-policy-view
- name: ApiAtlasSnapshotScheduleView
  property_count: 10
  slug: mongodb-api-atlas-snapshot-schedule-view
- name: ApiHostView_Atlas
  property_count: 12
  slug: mongodb-api-host-view-atlas
- name: ApiKeyUserDetails
  property_count: 6
  slug: mongodb-api-key-user-details
- name: ApiMeasurementsGeneralView_Atlas
  property_count: 10
  slug: mongodb-api-measurements-general-view-atlas
- name: ApiSearchDeploymentRequestView
  property_count: 1
  slug: mongodb-api-search-deployment-request-view
- name: ApiSearchDeploymentResponseView
  property_count: 5
  slug: mongodb-api-search-deployment-response-view
- name: AtlasOrganization
  property_count: 5
  slug: mongodb-atlas-organization
- name: Tenant Cluster Upgrade Request
  property_count: 36
  slug: mongodb-atlas-tenant-cluster-upgrade-request20240805
- name: AuditLog
  property_count: 4
  slug: mongodb-audit-log
- name: Federated Authentication Role Mapping
  property_count: 3
  slug: mongodb-auth-federation-role-mapping
- name: AWSCustomDNSEnabledView
  property_count: 1
  slug: mongodb-awscustom-dnsenabled-view
- name: BackupOnlineArchiveCreate
  property_count: 14
  slug: mongodb-backup-online-archive-create
- name: BackupRestoreJob
  property_count: 19
  slug: mongodb-backup-restore-job
- name: BackupSnapshot
  property_count: 12
  slug: mongodb-backup-snapshot
- name: BaseNetworkPeeringConnectionSettings
  property_count: 3
  slug: mongodb-base-network-peering-connection-settings
- name: BillingInvoice
  property_count: 18
  slug: mongodb-billing-invoice
- name: CloudAppUser
  property_count: 13
  slug: mongodb-cloud-app-user
- name: CloudDatabaseUser
  property_count: 14
  slug: mongodb-cloud-database-user
- name: CloudProviderAccessRoleRequest
  property_count: 1
  slug: mongodb-cloud-provider-access-role-request
- name: CloudProviderAccessRoleRequestUpdate
  property_count: 1
  slug: mongodb-cloud-provider-access-role-request-update
- name: CloudProviderAccessRole
  property_count: 1
  slug: mongodb-cloud-provider-access-role
- name: CloudProviderAccessRoles
  property_count: 3
  slug: mongodb-cloud-provider-access-roles
- name: CloudProviderContainer
  property_count: 3
  slug: mongodb-cloud-provider-container
- name: CloudProviderEndpointServiceRequest
  property_count: 4
  slug: mongodb-cloud-provider-endpoint-service-request
- name: CloudSearchMetrics
  property_count: 6
  slug: mongodb-cloud-search-metrics
- name: ClusterDescriptionProcessArgs20240805
  property_count: 16
  slug: mongodb-cluster-description-process-args20240805
- name: ClusterDescription20240805
  property_count: 36
  slug: mongodb-cluster-description20240805
- name: ClusterOutageSimulation
  property_count: 7
  slug: mongodb-cluster-outage-simulation
- name: ClusterSearchIndex
  property_count: 8
  slug: mongodb-cluster-search-index
- name: CollStatsRankedNamespacesView
  property_count: 3
  slug: mongodb-coll-stats-ranked-namespaces-view
- name: ConnectedOrgConfig
  property_count: 8
  slug: mongodb-connected-org-config
- name: Control Plane IP Addresses
  property_count: 2
  slug: mongodb-control-plane-ipaddresses
- name: CostExplorerFilterRequestBody
  property_count: 8
  slug: mongodb-cost-explorer-filter-request-body
- name: CreateAtlasOrganizationApiKey
  property_count: 2
  slug: mongodb-create-atlas-organization-api-key
- name: CreateEndpointRequest
  property_count: 0
  slug: mongodb-create-endpoint-request
- name: CreateOrganizationRequest
  property_count: 6
  slug: mongodb-create-organization-request
- name: CreateOrganizationResponse
  property_count: 6
  slug: mongodb-create-organization-response
- name: CreatePushBasedLogExportProjectRequest
  property_count: 3
  slug: mongodb-create-push-based-log-export-project-request
- name: CustomZoneMappings
  property_count: 1
  slug: mongodb-custom-zone-mappings
- name: Limits
  property_count: 5
  slug: mongodb-data-federation-limit
- name: Data Federation Tenant-Level Query Limit
  property_count: 8
  slug: mongodb-data-federation-tenant-query-limit
- name: Data Lake Pipeline
  property_count: 10
  slug: mongodb-data-lake-ingestion-pipeline
- name: DataLakeTenant
  property_count: 8
  slug: mongodb-data-lake-tenant
- name: DataProtectionSettings20231001
  property_count: 14
  slug: mongodb-data-protection-settings20231001
- name: DatabaseRollingIndexRequest
  property_count: 5
  slug: mongodb-database-rolling-index-request
- name: DiskBackupApiPolicyItem
  property_count: 5
  slug: mongodb-disk-backup-api-policy-item
- name: Replica Set Snapshot
  property_count: 16
  slug: mongodb-disk-backup-replica-set
- name: Sharded Cluster Snapshot
  property_count: 16
  slug: mongodb-disk-backup-sharded-cluster-snapshot
- name: DiskBackupSnapshotRestoreJob
  property_count: 19
  slug: mongodb-disk-backup-snapshot-restore-job
- name: DiskBackupSnapshotSchedule20240805
  property_count: 20
  slug: mongodb-disk-backup-snapshot-schedule20240805
- name: DropIndexSuggestionsResponse
  property_count: 3
  slug: mongodb-drop-index-suggestions-response
- name: Encryption At Rest Private Endpoint
  property_count: 5
  slug: mongodb-earprivate-endpoint
- name: EndpointService
  property_count: 5
  slug: mongodb-endpoint-service
- name: EventViewForNdsGroup
  property_count: 0
  slug: mongodb-event-view-for-nds-group
- name: EventViewForOrg
  property_count: 0
  slug: mongodb-event-view-for-org
- name: FederationIdentityProvider
  property_count: 10
  slug: mongodb-federation-identity-provider
- name: FederationOidcIdentityProvider
  property_count: 14
  slug: mongodb-federation-oidc-identity-provider
- name: FederationOidcIdentityProviderUpdate
  property_count: 9
  slug: mongodb-federation-oidc-identity-provider-update
- name: Create Flex Backup Restore Job
  property_count: 14
  slug: mongodb-flex-backup-restore-job-create20241113
- name: Flex Backup Restore Job
  property_count: 14
  slug: mongodb-flex-backup-restore-job20241113
- name: Flex Backup Snapshot Download Create
  property_count: 2
  slug: mongodb-flex-backup-snapshot-download-create20241113
- name: Flex Backup Snapshot
  property_count: 8
  slug: mongodb-flex-backup-snapshot20241113
- name: Flex Cluster Description Create
  property_count: 5
  slug: mongodb-flex-cluster-description-create20241113
- name: Flex Cluster Description Update
  property_count: 3
  slug: mongodb-flex-cluster-description-update20241113
- name: Flex Cluster Description
  property_count: 14
  slug: mongodb-flex-cluster-description20241113
- name: GeoSharding20240805
  property_count: 3
  slug: mongodb-geo-sharding20240805
- name: GroupAlertsConfig
  property_count: 0
  slug: mongodb-group-alerts-config
- name: GroupInvitation
  property_count: 9
  slug: mongodb-group-invitation
- name: GroupMaintenanceWindow
  property_count: 7
  slug: mongodb-group-maintenance-window
- name: GroupMigrationRequest
  property_count: 3
  slug: mongodb-group-migration-request
- name: GroupPaginatedEventView
  property_count: 3
  slug: mongodb-group-paginated-event-view
- name: Group
  property_count: 9
  slug: mongodb-group
- name: GroupServiceAccount
  property_count: 6
  slug: mongodb-group-service-account
- name: GroupSettings
  property_count: 10
  slug: mongodb-group-settings
- name: GroupUserRequest
  property_count: 2
  slug: mongodb-group-user-request
- name: GroupUserResponse
  property_count: 4
  slug: mongodb-group-user-response
- name: Data Lake Pipeline Run
  property_count: 13
  slug: mongodb-ingestion-pipeline-run
- name: LDAPVerifyConnectivityJobRequestParams
  property_count: 7
  slug: mongodb-ldapverify-connectivity-job-request-params
- name: LDAPVerifyConnectivityJobRequest
  property_count: 6
  slug: mongodb-ldapverify-connectivity-job-request
- name: Cluster Description
  property_count: 44
  slug: mongodb-legacy-atlas-cluster
- name: Tenant Cluster Upgrade Request
  property_count: 44
  slug: mongodb-legacy-atlas-tenant-cluster-upgrade-request
- name: LiveImportAvailableProject
  property_count: 4
  slug: mongodb-live-import-available-project
- name: LiveImportValidation
  property_count: 5
  slug: mongodb-live-import-validation
- name: LiveMigrationRequest20240530
  property_count: 7
  slug: mongodb-live-migration-request20240530
- name: LiveMigrationResponse
  property_count: 5
  slug: mongodb-live-migration-response
- name: Log Export Integration Request
  property_count: 2
  slug: mongodb-log-integration-request
- name: Log Integration Response
  property_count: 3
  slug: mongodb-log-integration-response
- name: ManagedNamespaces
  property_count: 7
  slug: mongodb-managed-namespaces
- name: MatcherFieldView
  property_count: 0
  slug: mongodb-matcher-field-view
- name: MeasurementsCollStatsLatencyCluster
  property_count: 11
  slug: mongodb-measurements-coll-stats-latency-cluster
- name: MeasurementsCollStatsLatencyHost
  property_count: 9
  slug: mongodb-measurements-coll-stats-latency-host
- name: MeasurementsIndexes
  property_count: 10
  slug: mongodb-measurements-indexes
- name: MeasurementsNonIndex
  property_count: 8
  slug: mongodb-measurements-non-index
- name: MongoDBAccessLogsList
  property_count: 1
  slug: mongodb-mongo-dbaccess-logs-list
- name: NamespacesRequest
  property_count: 1
  slug: mongodb-namespaces-request
- name: Namespaces
  property_count: 1
  slug: mongodb-namespaces
- name: NetworkPermissionEntry
  property_count: 7
  slug: mongodb-network-permission-entry
- name: NetworkPermissionEntryStatus
  property_count: 1
  slug: mongodb-network-permission-entry-status
- name: Organization Federation Settings
  property_count: 5
  slug: mongodb-org-federation-settings
- name: OrgPaginatedEventView
  property_count: 3
  slug: mongodb-org-paginated-event-view
- name: OrgServiceAccountRequest
  property_count: 4
  slug: mongodb-org-service-account-request
- name: OrgServiceAccount
  property_count: 6
  slug: mongodb-org-service-account
- name: OrgUserResponse
  property_count: 5
  slug: mongodb-org-user-response
- name: OrganizationInvitationRequest
  property_count: 4
  slug: mongodb-organization-invitation-request
- name: OrganizationInvitation
  property_count: 11
  slug: mongodb-organization-invitation
- name: OrganizationSettings
  property_count: 8
  slug: mongodb-organization-settings
- name: PaginatedAlertConfigView
  property_count: 3
  slug: mongodb-paginated-alert-config-view
- name: PaginatedAlertView
  property_count: 3
  slug: mongodb-paginated-alert-view
- name: PaginatedApiApiUserView
  property_count: 3
  slug: mongodb-paginated-api-api-user-view
- name: PaginatedApiAtlasCheckpointView
  property_count: 3
  slug: mongodb-paginated-api-atlas-checkpoint-view
- name: PaginatedApiAtlasDatabaseUserView
  property_count: 3
  slug: mongodb-paginated-api-atlas-database-user-view
- name: PaginatedApiAtlasFlexBackupRestoreJob20241113View
  property_count: 3
  slug: mongodb-paginated-api-atlas-flex-backup-restore-job20241113-view
- name: PaginatedApiAtlasFlexBackupSnapshot20241113View
  property_count: 3
  slug: mongodb-paginated-api-atlas-flex-backup-snapshot20241113-view
- name: PaginatedApiInvoiceMetadataView
  property_count: 3
  slug: mongodb-paginated-api-invoice-metadata-view
- name: PaginatedApiInvoiceView
  property_count: 3
  slug: mongodb-paginated-api-invoice-view
- name: PaginatedApiSKUView
  property_count: 3
  slug: mongodb-paginated-api-skuview
- name: PaginatedApiUserAccessListResponseView
  property_count: 3
  slug: mongodb-paginated-api-user-access-list-response-view
- name: PaginatedBackupSnapshotView
  property_count: 3
  slug: mongodb-paginated-backup-snapshot-view
- name: Network Peering
  property_count: 3
  slug: mongodb-paginated-cloud-provider-container-view
- name: PaginatedContainerPeerView
  property_count: 3
  slug: mongodb-paginated-container-peer-view
- name: PaginatedDiskPartitionView
  property_count: 3
  slug: mongodb-paginated-disk-partition-view
- name: PaginatedEventTypeDetailsResponse
  property_count: 3
  slug: mongodb-paginated-event-type-details-response
- name: PaginatedFlexClusters20241113
  property_count: 3
  slug: mongodb-paginated-flex-clusters20241113
- name: PaginatedGroupUserView
  property_count: 3
  slug: mongodb-paginated-group-user-view
- name: PaginatedLogIntegrationResponse
  property_count: 3
  slug: mongodb-paginated-log-integration-response
- name: PaginatedNetworkAccessView
  property_count: 3
  slug: mongodb-paginated-network-access-view
- name: PaginatedOrgUserView
  property_count: 3
  slug: mongodb-paginated-org-user-view
- name: PaginatedPipelineRunView
  property_count: 3
  slug: mongodb-paginated-pipeline-run-view
- name: PaginatedPrivateNetworkEndpointIdEntryView
  property_count: 3
  slug: mongodb-paginated-private-network-endpoint-id-entry-view
- name: PaginatedPublicApiUsageDetailsLineItemView
  property_count: 3
  slug: mongodb-paginated-public-api-usage-details-line-item-view
- name: PaginatedQueryShapes
  property_count: 3
  slug: mongodb-paginated-query-shapes
- name: PaginatedRateLimitEndpointSets
  property_count: 3
  slug: mongodb-paginated-rate-limit-endpoint-sets
- name: PaginatedRestoreJobView
  property_count: 3
  slug: mongodb-paginated-restore-job-view
- name: PaginatedServerlessInstanceDescriptionView
  property_count: 3
  slug: mongodb-paginated-serverless-instance-description-view
- name: PerformanceAdvisorResponse
  property_count: 2
  slug: mongodb-performance-advisor-response
- name: PerformanceAdvisorSlowQueryList
  property_count: 1
  slug: mongodb-performance-advisor-slow-query-list
- name: PinnedNamespaces
  property_count: 3
  slug: mongodb-pinned-namespaces
- name: PrivateIPModeView
  property_count: 1
  slug: mongodb-private-ipmode-view
- name: PrivateLinkEndpoint
  property_count: 3
  slug: mongodb-private-link-endpoint
- name: PrivateNetworkEndpointIdEntry
  property_count: 10
  slug: mongodb-private-network-endpoint-id-entry
- name: ProjectSettingItemView
  property_count: 1
  slug: mongodb-project-setting-item-view
- name: PushBasedLogExportProject
  property_count: 6
  slug: mongodb-push-based-log-export-project
- name: QueryShapeResponse
  property_count: 5
  slug: mongodb-query-shape-response
- name: QueryShapeUpdateRequest
  property_count: 1
  slug: mongodb-query-shape-update-request
- name: QueryStatsDetailsResponse
  property_count: 3
  slug: mongodb-query-stats-details-response
- name: QueryStatsSummaryListResponse
  property_count: 1
  slug: mongodb-query-stats-summary-list-response
- name: RateLimitEndpointSetResponse
  property_count: 7
  slug: mongodb-rate-limit-endpoint-set-response
- name: RequestAccepted
  property_count: 0
  slug: mongodb-request-accepted
- name: SampleDatasetStatus
  property_count: 6
  slug: mongodb-sample-dataset-status
- name: SchemaAdvisorResponse
  property_count: 1
  slug: mongodb-schema-advisor-response
- name: SearchIndexCreateRequest
  property_count: 4
  slug: mongodb-search-index-create-request
- name: Search Index Response
  property_count: 10
  slug: mongodb-search-index-response
- name: Search Index Update Request
  property_count: 1
  slug: mongodb-search-index-update-request
- name: ServerlessBackupRestoreJob
  property_count: 17
  slug: mongodb-serverless-backup-restore-job
- name: Serverless Instance Description
  property_count: 12
  slug: mongodb-serverless-instance-description
- name: ServerlessTenantCreateRequest
  property_count: 1
  slug: mongodb-serverless-tenant-create-request
- name: ServerlessTenantEndpoint
  property_count: 6
  slug: mongodb-serverless-tenant-endpoint
- name: ServerlessTenantEndpointUpdate
  property_count: 2
  slug: mongodb-serverless-tenant-endpoint-update
- name: ServiceAccountIPAccessListEntry
  property_count: 6
  slug: mongodb-service-account-ipaccess-list-entry
- name: ServiceAccountSecret
  property_count: 6
  slug: mongodb-service-account-secret
- name: SystemStatus
  property_count: 5
  slug: mongodb-system-status
- name: TargetOrgRequest
  property_count: 1
  slug: mongodb-target-org-request
- name: TargetOrg
  property_count: 1
  slug: mongodb-target-org
- name: TriggerIngestionPipelineRequest
  property_count: 2
  slug: mongodb-trigger-ingestion-pipeline-request
- name: UpdateCustomDBRole
  property_count: 2
  slug: mongodb-update-custom-dbrole
- name: UserAccessListRequest
  property_count: 2
  slug: mongodb-user-access-list-request
- name: UserAccessListResponse
  property_count: 7
  slug: mongodb-user-access-list-response
- name: UserCustomDBRole
  property_count: 3
  slug: mongodb-user-custom-dbrole
- name: UserSecurity
  property_count: 3
  slug: mongodb-user-security
jsonld:
- class_count: 120
  name: Mongodb Context
  property_count: 59
  slug: mongodb-context
layout: provider
mcp_servers:
- description: MongoDB MCP Server for natural-language queries, aggregations, and Atlas management; runs via npx with connection-string or Atlas API auth and read-only / disabled-tools flags.
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.mongodb.com over HTTP.
  name: MongoDB MCP Server
  slug: mongodb
modified: '2026-09-16'
name: MongoDB
nav: Providers
network: true
overview: 'MongoDB publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 58 APIs, including Access Tracking API, Activity Feed API, Alert Configurations API, and 55 more. Tagged areas include Cloud Database, Database, Document Database, NoSQL, and MongoDB.


  The MongoDB catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  MongoDB''s developer surface includes CLI, changelog, documentation, API reference, signup flow, pricing, authentication, and 53 more developer resources.'
plans:
- name: MongoDB Plans Pricing
  plan_count: 6
  slug: mongodb-plans-pricing
- name: MongoDB Price Estimates
  plan_count: 1
  slug: mongodb-price-estimates
random_paper: 22
rate_limits:
- limit_count: 12
  name: MongoDB Rate Limits
  slug: mongodb-rate-limits
rules:
- authorship: provider
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: MongoDB — openapi rules
  rule_count: 10
  severity_counts:
    error: 10
    hint: 0
    info: 0
    warn: 0
  slug: mongodb-openapi-spectral-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: MongoDB API Rules
  rule_count: 18
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 3
  slug: mongodb-rules
scopes:
- name: MongoDB Scopes
  scope_count: 1
  slug: mongodb-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: exemplar
  composite: 77.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 73.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.93
  coverage:
    artifact_dirs: 43
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 22.0
    contract_quality: 82.1
    developer_ergonomics: 73.8
    discoverability: 78.3
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 77.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 56
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/mongodb/mongodb-2026-06-20T185729.png
security:
- kind: authentication
  name: MongoDB Authentication
  slug: mongodb-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: MongoDB Domain Security
  slug: mongodb-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: MongoDB Vulnerability Disclosure
  slug: mongodb-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: MongoDB Trust Center
  slug: mongodb-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
skill_count: 8
skills:
- name: mongodb-atlas-stream-processing
  slug: mongodb-atlas-stream-processing
- name: mongodb-connection
  slug: mongodb-connection
- name: mongodb-mcp-setup
  slug: mongodb-mcp-setup
- name: mongodb-natural-language-querying
  slug: mongodb-natural-language-querying
- name: mongodb-query-optimizer
  slug: mongodb-query-optimizer
- name: mongodb-schema-design
  slug: mongodb-schema-design
- name: mongodb-search-and-ai
  slug: mongodb-search-and-ai
- name: review-skill
  slug: review-skill
slug: mongodb
tags:
- Cloud Database
- Database
- Document Database
- NoSQL
- MongoDB
website: https://www.mongodb.com
---
