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
  band: agent-aware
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
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 94
  human_in_the_loop: 3
  name: Couchbase Agentic Access
  operation_count: 185
  slug: couchbase-agentic-access
  summary_line: 185 operations · 94 acting · 3 human-in-the-loop
api_count: 12
apis:
- baseURL: https://cloudapi.cloud.couchbase.com
  baseurl_source: declared
  description: Endpoints for managing allowed IP addresses and CIDR ranges for cluster access.
  name: Couchbase Allowed CIDRs API
  phrasing_intents:
  - id: listAllowedCIDRs
    intent: List a cluster's allowed IP ranges
    question: Which IP addresses and CIDR ranges are allowed to reach my cluster?
  - id: addAllowedCIDR
    intent: Allow an IP address or CIDR range on a cluster
    question: How do I let a new office IP range connect to my cluster?
  - id: deleteAllowedCIDR
    intent: Remove an allowed IP range from a cluster
    question: How do I revoke an IP range that is no longer used?
  phrasing_ops: 3
  slug: couchbase-allowed-cidrs-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for administering and monitoring the Analytics service.
  name: Couchbase Analytics Admin API
  phrasing_intents:
  - id: getAnalyticsRemainingMutations
    intent: Count unsynced mutations to Analytics
    question: How many mutations from the data service have not yet been synced to Analytics?
  - id: getAnalyticsIngestionStatus
    intent: Check Analytics data ingestion status
    question: Is Analytics ingestion currently running for each dataset?
  - id: getAnalyticsClusterStatus
    intent: Get the Analytics cluster status
    question: Which Analytics nodes are up and what state are they in?
  - id: restartAnalyticsCluster
    intent: Restart the Analytics cluster
    question: How do I restart the Analytics service across all nodes?
  phrasing_ops: 4
  slug: couchbase-analytics-admin-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for configuring Analytics nodes and clusters.
  name: Couchbase Analytics Configuration API
  phrasing_intents:
  - id: getAnalyticsServiceConfig
    intent: Get the Analytics service configuration
    question: What memory budget and log level is the Analytics service running with?
  - id: updateAnalyticsServiceConfig
    intent: Update the Analytics service configuration
    question: How do I raise the Analytics service's global memory budget?
  - id: getAnalyticsNodeConfig
    intent: Get the Analytics node configuration
    question: What buffer cache settings does this Analytics node use?
  - id: updateAnalyticsNodeConfig
    intent: Update the Analytics node configuration
    question: How do I resize the Analytics node's buffer cache?
  phrasing_ops: 4
  slug: couchbase-analytics-configuration-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for managing JavaScript libraries used for user-defined functions.
  name: Couchbase Analytics Library API
  phrasing_intents:
  - id: createOrUpdateLibrary
    intent: Create or update an analytics library
    question: How do I define a reusable JavaScript function for analytics queries?
  - id: deleteLibrary
    intent: Delete an analytics library
    question: How do I remove a JavaScript library from analytics?
  phrasing_ops: 2
  slug: couchbase-analytics-library-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for executing SQL++ analytics queries and retrieving results.
  name: Couchbase Analytics Query API
  phrasing_intents:
  - id: executeAnalyticsQuery
    intent: Run an analytics query against the Analytics service
    question: How do I run a SQL++ analytics query on my operational data?
  phrasing_ops: 1
  slug: couchbase-analytics-query-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for configuring Analytics service settings.
  name: Couchbase Analytics Settings API
  phrasing_intents:
  - id: getAnalyticsSettings
    intent: Get cluster analytics settings
    question: What cluster-level analytics settings are currently configured?
  - id: updateAnalyticsSettings
    intent: Change cluster analytics settings
    question: How do I change the number of Analytics replicas on the cluster?
  phrasing_ops: 2
  slug: couchbase-analytics-settings-api
- baseURL: https://cloudapi.cloud.couchbase.com
  baseurl_source: declared
  description: Endpoints for managing API keys used to authenticate with the Management API.
  name: Couchbase API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List an organization's API keys
    question: Which API keys are configured for my organization?
  - id: createApiKey
    intent: Create an API key for the management API
    question: How do I generate a new API key to authenticate with the management API?
  phrasing_ops: 2
  slug: couchbase-api-keys-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for user authentication and session management.
  name: Couchbase Authentication API
  phrasing_intents:
  - id: createSession
    intent: Log a user into a Sync Gateway database
    question: How do I authenticate a user and get a session cookie for a Sync Gateway database?
  - id: deleteSession
    intent: Log out the current user from a database
    question: How do I invalidate the current user's session on a Sync Gateway database?
  - id: oidcAuthenticate
    intent: Start OpenID Connect login for a database
    question: How do I start an OpenID Connect login flow for a Sync Gateway database?
  - id: oidcCallback
    intent: Complete the OpenID Connect login callback
    question: How does Sync Gateway turn an OIDC authorization code into a session?
  phrasing_ops: 4
  slug: couchbase-authentication-api
- baseURL: https://cloudapi.cloud.couchbase.com
  baseurl_source: declared
  description: Endpoints for managing buckets within Capella clusters.
  name: Couchbase Buckets API
  phrasing_intents:
  - id: listCapellaBuckets
    intent: List buckets in a Capella cluster
    question: Which buckets exist in my Capella cluster?
  - id: createCapellaBucket
    intent: Create a bucket in a Capella cluster
    question: How do I create a new bucket in a Capella cluster with a given RAM quota?
  - id: getCapellaBucket
    intent: Get a Capella bucket
    question: What is the RAM quota and replica count of a specific bucket in my Capella cluster?
  - id: updateCapellaBucket
    intent: Update a Capella bucket
    question: How do I increase the RAM quota of a bucket in my Capella cluster?
  - id: deleteCapellaBucket
    intent: Delete a bucket from a Capella cluster
    question: How do I delete a bucket and all its data from my Capella cluster?
  - id: listBuckets
    intent: List all buckets in a cluster
    question: Which buckets exist in my Couchbase Server cluster and how much RAM is allocated to each?
  - id: createBucket
    intent: Create a bucket in a Couchbase Server cluster
    question: How do I create a new bucket on a Couchbase Server cluster with a RAM quota?
  - id: getBucket
    intent: Get a bucket's details in a server cluster
    question: What is the RAM quota and replica count of a specific bucket on my server cluster?
  phrasing_ops: 10
  slug: couchbase-buckets-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for monitoring document changes and subscribing to change feeds.
  name: Couchbase Changes API
  phrasing_intents:
  - id: getChanges
    intent: Get a changes feed from a database
    question: How do I get the changes feed for a Couchbase Sync Gateway database?
  - id: postChanges
    intent: Get a changes feed with a POST body
    question: Can I send a complex filter for changes in a POST body?
  phrasing_ops: 2
  slug: couchbase-changes-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for managing cluster-level backup configuration.
  name: Couchbase Cluster API
  phrasing_intents:
  - id: getBackupClusterInfo
    intent: Get backup cluster information
    question: Which backup repositories and plans does the backup service see for my cluster?
  - id: getPools
    intent: Get cluster pool information
    question: What pools exist in my Couchbase cluster?
  - id: getPoolDefault
    intent: Get default pool details
    question: What is the default pool's RAM quota and node list?
  phrasing_ops: 3
  slug: couchbase-cluster-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for managing remote cluster references used as XDCR targets.
  name: Couchbase Cluster References API
  phrasing_intents:
  - id: listRemoteClusters
    intent: List remote cluster references
    question: Which remote clusters are configured for XDCR replication?
  - id: createRemoteCluster
    intent: Add a remote cluster for XDCR
    question: How do I add a remote cluster so I can replicate data to it?
  - id: updateRemoteCluster
    intent: Update a remote cluster reference
    question: How do I change the hostname of an existing remote cluster reference?
  - id: deleteRemoteCluster
    intent: Delete a remote cluster reference
    question: How do I remove a remote cluster reference I no longer replicate to?
  phrasing_ops: 4
  slug: couchbase-cluster-references-api
- baseURL: https://cloudapi.cloud.couchbase.com
  baseurl_source: declared
  description: Endpoints for provisioning, managing, and scaling Capella database clusters.
  name: Couchbase Clusters API
  phrasing_intents:
  - id: listClusters
    intent: List database clusters in a project
    question: Which Couchbase clusters are running in my Capella project?
  - id: createCluster
    intent: Provision a new database cluster
    question: How do I spin up a new Couchbase cluster in a project?
  - id: getCluster
    intent: Get a cluster's configuration and status
    question: What is the current status and connection string of my cluster?
  - id: updateCluster
    intent: Scale or change a cluster's support plan
    question: How do I scale up my existing cluster's nodes?
  - id: deleteCluster
    intent: Delete a cluster and its data
    question: How do I delete a cluster and everything in it?
  phrasing_ops: 5
  slug: couchbase-clusters-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for managing auto-compaction settings and triggering compaction operations.
  name: Couchbase Compaction API
  phrasing_intents:
  - id: getAutoCompaction
    intent: Get auto-compaction settings
    question: What database and view fragmentation thresholds are set for auto-compaction?
  - id: updateAutoCompaction
    intent: Set auto-compaction thresholds and intervals
    question: How do I raise the database fragmentation threshold before auto-compaction runs?
  phrasing_ops: 2
  slug: couchbase-compaction-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for configuring Eventing Service settings.
  name: Couchbase Configuration API
  phrasing_intents:
  - id: getEventingConfig
    intent: Get Eventing Service configuration
    question: What RAM quota and debugger setting does Eventing use?
  - id: updateEventingConfig
    intent: Update Eventing Service configuration
    question: How do I raise the RAM quota for Eventing?
  phrasing_ops: 2
  slug: couchbase-configuration-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for triggering backup and restore data operations.
  name: Couchbase Data API
  phrasing_intents:
  - id: triggerImmediateBackup
    intent: Trigger an immediate backup
    question: How do I kick off a one-off backup of my active repository right now?
  - id: restoreFromBackup
    intent: Restore from a backup repository
    question: How do I restore data from an active backup repository?
  phrasing_ops: 2
  slug: couchbase-data-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for retrieving database information.
  name: Couchbase Database API
  phrasing_intents:
  - id: getDatabaseInfo
    intent: Get information about a database
    question: When was this database instance started?
  phrasing_ops: 1
  slug: couchbase-database-api
- baseURL: https://cloudapi.cloud.couchbase.com
  baseurl_source: declared
  description: Endpoints for managing database access credentials for clusters.
  name: Couchbase Database Credentials API
  phrasing_intents:
  - id: listDatabaseCredentials
    intent: List database access credentials
    question: Which database users and credentials are configured on my cluster?
  - id: createDatabaseCredential
    intent: Create database access credentials
    question: How do I add a new database user with a password to a cluster?
  phrasing_ops: 2
  slug: couchbase-database-credentials-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for creating, configuring, and managing databases.
  name: Couchbase Database Management API
  phrasing_intents:
  - id: getDatabaseConfig
    intent: Get a Sync Gateway database's config
    question: What sync function and security settings does a Sync Gateway database have?
  - id: updateDatabaseConfig
    intent: Update a Sync Gateway database's config
    question: How do I change the sync function on an existing Sync Gateway database?
  - id: createDatabase
    intent: Create a Sync Gateway database
    question: How do I create a new Sync Gateway database with a sync function?
  - id: deleteDatabase
    intent: Delete a Sync Gateway database
    question: How do I delete a Sync Gateway database?
  - id: getSyncFunction
    intent: Get a Sync Gateway database's sync function
    question: What JavaScript sync function is applied to a Sync Gateway database?
  - id: updateSyncFunction
    intent: Update a database's sync function
    question: How do I change the sync function that controls access to my database?
  - id: takeDatabaseOffline
    intent: Take a Sync Gateway database offline
    question: How do I stop Sync Gateway clients from accessing a database?
  - id: bringDatabaseOnline
    intent: Bring a Sync Gateway database back online
    question: How do I bring a Sync Gateway database back online after taking it offline?
  phrasing_ops: 11
  slug: couchbase-database-management-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for creating, reading, updating, and deleting documents.
  name: Couchbase Documents API
  phrasing_intents:
  - id: getAllDocs
    intent: List all documents in a database
    question: How do I get every document in a Couchbase Sync Gateway database?
  - id: getDocument
    intent: Get one document by ID
    question: How do I fetch a single document from a Sync Gateway database?
  - id: putDocument
    intent: Create or update a document
    question: How do I create a document in Couchbase Capella?
  - id: deleteDocument
    intent: Delete a document
    question: How do I delete a document from a Sync Gateway database?
  - id: bulkDocs
    intent: Create or update many documents at once
    question: How do I push a batch of documents from a Couchbase Lite client?
  - id: bulkGet
    intent: Fetch many documents at once
    question: How do I pull a batch of documents from a Sync Gateway database?
  phrasing_ops: 6
  slug: couchbase-documents-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for creating, retrieving, updating, and deleting Eventing Functions.
  name: Couchbase Functions API
  phrasing_intents:
  - id: listEventingFunctions
    intent: List all Eventing Functions
    question: Which Eventing Functions are defined in my cluster?
  - id: getEventingFunction
    intent: Get an Eventing Function
    question: What source code and bindings does one Eventing Function have?
  - id: createOrUpdateEventingFunction
    intent: Create or update an Eventing Function
    question: How do I deploy a new Eventing Function from my handler code?
  - id: deleteEventingFunction
    intent: Delete an undeployed Eventing Function
    question: Can I delete an Eventing Function I no longer need?
  phrasing_ops: 4
  slug: couchbase-functions-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for importing and exporting Eventing Function definitions.
  name: Couchbase Import Export API
  phrasing_intents:
  - id: exportAllFunctions
    intent: Export all Eventing Functions
    question: How do I export every Eventing Function definition at once?
  - id: exportEventingFunction
    intent: Export one Eventing Function
    question: Can I export a single Eventing Function definition?
  - id: importFunctions
    intent: Import Eventing Functions
    question: How do I import Eventing Function definitions?
  phrasing_ops: 3
  slug: couchbase-import-export-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for managing the Global Secondary Index service.
  name: Couchbase Index Service API
  phrasing_intents:
  - id: getIndexSettings
    intent: Get index service settings
    question: What storage mode and memory settings are configured for the index service?
  - id: updateIndexSettings
    intent: Update index service settings
    question: How do I change the index storage mode or memory allocation?
  phrasing_ops: 2
  slug: couchbase-index-service-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for deploying, undeploying, pausing, and resuming Eventing Functions.
  name: Couchbase Lifecycle API
  phrasing_intents:
  - id: deployEventingFunction
    intent: Deploy an Eventing Function
    question: How do I start an undeployed Eventing Function so it processes mutations?
  - id: undeployEventingFunction
    intent: Undeploy an Eventing Function
    question: How do I stop an Eventing Function from processing mutations?
  - id: pauseEventingFunction
    intent: Pause an Eventing Function
    question: How do I pause an Eventing Function without losing mutations?
  - id: resumeEventingFunction
    intent: Resume an Eventing Function
    question: How do I resume a paused Eventing Function from its checkpoint?
  phrasing_ops: 4
  slug: couchbase-lifecycle-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for managing local documents used by replication checkpoints.
  name: Couchbase Local Documents API
  phrasing_intents:
  - id: getLocalDocument
    intent: Read a local document
    question: How do I read a local document that Sync Gateway uses for replication checkpoints?
  - id: putLocalDocument
    intent: Create or update a local document
    question: How do I save a replication checkpoint as a local document?
  - id: deleteLocalDocument
    intent: Delete a local document
    question: How do I remove a local document from a database?
  phrasing_ops: 3
  slug: couchbase-local-documents-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for retrieving Eventing Function application logs.
  name: Couchbase Logging API
  phrasing_intents:
  - id: getEventingFunctionLog
    intent: Read an Eventing function's application log
    question: Where can I see the log output my Eventing function wrote with log()?
  phrasing_ops: 1
  slug: couchbase-logging-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for collecting and managing diagnostic logs.
  name: Couchbase Logs API
  phrasing_intents:
  - id: getDiagnostics
    intent: Get cluster diagnostic information
    question: How do I collect logs and system stats for troubleshooting a cluster?
  - id: startLogCollection
    intent: Start collecting diagnostic logs
    question: How do I kick off a diagnostic log collection across the cluster?
  phrasing_ops: 2
  slug: couchbase-logs-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for monitoring App Services health and performance.
  name: Couchbase Monitoring API
  phrasing_intents:
  - id: getExpvar
    intent: Get Sync Gateway runtime statistics
    question: What are the current runtime statistics of my Sync Gateway instance?
  - id: getServerStatus
    intent: Check Sync Gateway server and database status
    question: Is my Sync Gateway server up and running?
  phrasing_ops: 2
  slug: couchbase-monitoring-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for managing individual server nodes, including adding nodes, failover, recovery, and rebalance operations.
  name: Couchbase Nodes API
  phrasing_intents:
  - id: getNodes
    intent: List nodes in the cluster
    question: Which nodes are in my Couchbase cluster and what services do they run?
  - id: addNode
    intent: Add a node to the cluster
    question: How do I add a new server node to my Couchbase cluster?
  - id: rebalanceCluster
    intent: Rebalance the cluster
    question: How do I redistribute data after adding a node?
  - id: failOverNode
    intent: Fail over a node
    question: How do I force a node out of the cluster immediately?
  phrasing_ops: 4
  slug: couchbase-nodes-api
- baseURL: https://cloudapi.cloud.couchbase.com
  baseurl_source: declared
  description: Endpoints for managing Capella organizations.
  name: Couchbase Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List organizations I can access
    question: Which organizations does my API key have access to?
  - id: getOrganization
    intent: Get an organization's details
    question: What are the details of a specific organization?
  phrasing_ops: 2
  slug: couchbase-organizations-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for managing backup plans that define backup schedules and data retention policies.
  name: Couchbase Plans API
  phrasing_intents:
  - id: listBackupPlans
    intent: List backup plans
    question: Which backup plans are configured on my cluster?
  - id: getBackupPlan
    intent: Get a backup plan
    question: What tasks and services does a particular backup plan include?
  - id: createOrUpdateBackupPlan
    intent: Create or update a backup plan
    question: How do I create a backup plan that backs up only the data service?
  - id: deleteBackupPlan
    intent: Delete a backup plan
    question: How do I remove a backup plan I no longer use?
  phrasing_ops: 4
  slug: couchbase-plans-api
- baseURL: https://cloudapi.cloud.couchbase.com
  baseurl_source: declared
  description: Endpoints for creating, listing, updating, and deleting projects within an organization.
  name: Couchbase Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects in an organization
    question: Which projects exist in my organization?
  - id: createProject
    intent: Create a project
    question: How do I create a new project in an organization?
  - id: getProject
    intent: Get a project's details
    question: What are the details of one project?
  - id: updateProject
    intent: Update a project's configuration
    question: Can I rename an existing project?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project?
  phrasing_ops: 5
  slug: couchbase-projects-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for administrative operations on the Query service including monitoring active requests, completed requests, and prepared statements.
  name: Couchbase Query Admin API
  phrasing_intents:
  - id: listActiveRequests
    intent: List currently running queries
    question: Which queries are running on the Query service right now?
  - id: getActiveRequest
    intent: Get one active query request
    question: How long has a particular running query been executing?
  - id: cancelActiveRequest
    intent: Cancel a running query
    question: Can I stop a long-running query that is still active?
  - id: listCompletedRequests
    intent: List recently completed queries
    question: What queries have finished recently on the Query service?
  - id: listPreparedStatements
    intent: List cached prepared statements
    question: Which prepared statements are cached on the Query service node?
  - id: getPreparedStatement
    intent: Get a prepared statement
    question: What statement does a given prepared statement name refer to?
  - id: deletePreparedStatement
    intent: Remove a prepared statement
    question: Can I drop a prepared statement from the cache?
  - id: listActiveIndexRequests
    intent: List active index requests
    question: Which index requests are currently being processed by the Query service?
  phrasing_ops: 9
  slug: couchbase-query-admin-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for executing SQL++ queries and managing query results.
  name: Couchbase Query Execution API
  phrasing_intents:
  - id: executeQueryGet
    intent: Run a SQL++ query via GET
    question: Can I run a SQL++ query as a GET request with a statement in the URL?
  - id: executeQueryPost
    intent: Run a SQL++ query via POST
    question: What's the main way to run a SQL++ query with parameters in the body?
  phrasing_ops: 2
  slug: couchbase-query-execution-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for configuring Query service settings at the node and cluster level.
  name: Couchbase Query Settings API
  phrasing_intents:
  - id: getQuerySettings
    intent: Get the Query service settings
    question: What timeout and memory settings does the Query service use?
  - id: updateQuerySettings
    intent: Update the Query service settings
    question: How do I raise the maximum number of prepared statements cached?
  phrasing_ops: 2
  slug: couchbase-query-settings-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for managing inter-Sync Gateway replications.
  name: Couchbase Replication API
  phrasing_intents:
  - id: listReplications
    intent: List inter-Sync Gateway replications
    question: Which inter-Sync Gateway replications are configured on my database?
  - id: createReplication
    intent: Create an inter-Sync Gateway replication
    question: How do I set up continuous replication from my Sync Gateway to another Sync Gateway?
  - id: getReplication
    intent: Get an inter-Sync Gateway replication
    question: What direction and state is a specific replication running in?
  - id: updateReplication
    intent: Update an inter-Sync Gateway replication
    question: Can I change an existing replication's direction or filter?
  - id: deleteReplication
    intent: Delete an inter-Sync Gateway replication
    question: How do I stop and remove an inter-Sync Gateway replication?
  phrasing_ops: 5
  slug: couchbase-replication-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for configuring replication-level and global XDCR settings.
  name: Couchbase Replication Settings API
  phrasing_intents:
  - id: getGlobalReplicationSettings
    intent: Get global XDCR settings
    question: What are the global default settings for all cross-data-center replications?
  - id: updateGlobalReplicationSettings
    intent: Update global XDCR settings
    question: How do I change the default replication priority for all XDCR streams?
  - id: getReplicationSettings
    intent: Get settings for one XDCR replication
    question: What are the settings for a specific cross-data-center replication stream?
  - id: updateReplicationSettings
    intent: Update settings for one XDCR replication
    question: How do I change the priority of a single XDCR replication stream?
  phrasing_ops: 4
  slug: couchbase-replication-settings-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for monitoring replication progress and performance statistics.
  name: Couchbase Replication Statistics API
  phrasing_intents:
  - id: getReplicationStats
    intent: Get XDCR replication statistics
    question: How many documents have been replicated to a target bucket?
  phrasing_ops: 1
  slug: couchbase-replication-statistics-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for creating, managing, and deleting XDCR replication streams.
  name: Couchbase Replications API
  phrasing_intents:
  - id: createReplication
    intent: Create an XDCR replication stream
    question: How do I replicate data from one bucket to another across clusters?
  - id: deleteReplication
    intent: Delete an XDCR replication stream
    question: How do I stop data replication for a replication stream?
  phrasing_ops: 2
  slug: couchbase-replications-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for creating, managing, and querying backup repositories.
  name: Couchbase Repositories API
  phrasing_intents:
  - id: listActiveRepositories
    intent: List active backup repositories
    question: Which backup repositories are active on my cluster?
  - id: getActiveRepository
    intent: Get details of an active backup repository
    question: What backup names, buckets and mutations does an active repository hold?
  - id: createActiveRepository
    intent: Create an active backup repository
    question: How do I create a new active backup repository with a plan and archive path?
  - id: deleteActiveRepository
    intent: Delete an active backup repository
    question: How do I remove an active backup repository?
  - id: listImportedRepositories
    intent: List imported backup repositories
    question: Which backup repositories have been imported into the cluster?
  - id: listArchivedRepositories
    intent: List archived backup repositories
    question: What backup repositories are archived?
  phrasing_ops: 6
  slug: couchbase-repositories-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for managing roles and their channel assignments.
  name: Couchbase Role Management API
  phrasing_intents:
  - id: listRoles
    intent: List roles in a Sync Gateway database
    question: What roles are configured for my Sync Gateway database?
  - id: createRole
    intent: Create a role with channel access
    question: How do I create a role that grants access to certain channels?
  - id: getRole
    intent: Get a role's channel assignments
    question: Which channels does a particular role grant?
  - id: updateRole
    intent: Change a role's channel assignments
    question: Can I change which channels a role grants?
  - id: deleteRole
    intent: Delete a role
    question: How do I remove a role from my Sync Gateway database?
  phrasing_ops: 5
  slug: couchbase-role-management-api
- baseURL: https://cloudapi.cloud.couchbase.com
  baseurl_source: declared
  description: Endpoints for managing scopes and collections within Capella buckets.
  name: Couchbase Scopes and Collections API
  phrasing_intents:
  - id: listCapellaScopes
    intent: List scopes in a Capella bucket
    question: Which scopes exist in a Capella cluster bucket?
  - id: createCapellaScope
    intent: Create a scope in a Capella bucket
    question: How do I create a new scope in a Capella cluster bucket?
  - id: listScopes
    intent: List scopes and collections in a bucket
    question: Which scopes and collections exist in my bucket?
  - id: createScope
    intent: Create a scope in a bucket
    question: How do I create a new scope in a bucket?
  - id: createCollection
    intent: Create a collection in a scope
    question: How do I create a collection inside a scope?
  phrasing_ops: 5
  slug: couchbase-scopes-and-collections-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for creating, retrieving, updating, and deleting Full Text Search index definitions.
  name: Couchbase Search Indexes API
  phrasing_intents:
  - id: listSearchIndexes
    intent: List all full-text search indexes
    question: Which full-text search indexes are configured on my cluster?
  - id: getSearchIndex
    intent: Get a full-text search index definition
    question: How is a specific full-text search index configured?
  - id: createOrUpdateSearchIndex
    intent: Create or update a Full Text Search index
    question: How do I create a Full Text Search index on one of my buckets?
  - id: deleteSearchIndex
    intent: Delete a full-text search index
    question: How do I delete a full-text search index and its data?
  - id: controlSearchIndexIngest
    intent: Pause or resume search index ingestion
    question: Can I pause data ingestion into a search index?
  - id: controlSearchIndexQuery
    intent: Allow or disallow queries on a search index
    question: How do I stop queries hitting a search index?
  - id: controlSearchIndexPlanFreeze
    intent: Freeze or unfreeze search index partition assignment
    question: How do I freeze the partition-to-node assignment of a search index?
  phrasing_ops: 7
  slug: couchbase-search-indexes-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for monitoring search index statistics and service status.
  name: Couchbase Search Monitoring API
  phrasing_intents:
  - id: getSearchIndexDocCount
    intent: Count documents in a search index
    question: How many documents has my full text index indexed?
  - id: getSearchStats
    intent: Get aggregate search service statistics
    question: What are the overall search service statistics across all indexes?
  - id: getSearchIndexStats
    intent: Get detailed statistics for a search index
    question: How is a particular search index performing in terms of throughput and queries?
  - id: getSearchNamespaceStats
    intent: Get namespace-level search stats for monitoring
    question: Can monitoring tools like Prometheus pull namespace-level search statistics?
  phrasing_ops: 4
  slug: couchbase-search-monitoring-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for executing full-text search queries against search indexes.
  name: Couchbase Search Queries API
  phrasing_intents:
  - id: querySearchIndex
    intent: Search a full-text index
    question: How do I search a full-text index for documents matching a term?
  phrasing_ops: 1
  slug: couchbase-search-queries-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for managing security settings, users, roles, certificates, and audit configurations.
  name: Couchbase Security API
  phrasing_intents:
  - id: listUsers
    intent: List all users in the cluster
    question: Which users are configured on my Couchbase cluster and what roles do they have?
  - id: getUser
    intent: Get a user's roles and authentication
    question: What roles does a specific user have in my cluster?
  - id: createOrUpdateUser
    intent: Create or update a user
    question: How do I add a new user to the cluster with roles?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from the cluster?
  - id: listRoles
    intent: List available RBAC roles
    question: What roles can I assign to users in the cluster?
  - id: getClusterCertificate
    intent: Get the cluster CA certificate
    question: Where do I get the cluster's CA certificate to trust it?
  phrasing_ops: 6
  slug: couchbase-security-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for managing the Sync Gateway server instance.
  name: Couchbase Server API
  phrasing_intents:
  - id: listDatabases
    intent: List Sync Gateway databases
    question: Which databases are configured on my Sync Gateway?
  - id: getServerConfig
    intent: Get Sync Gateway server configuration
    question: How is Sync Gateway configured?
  - id: getServerInfo
    intent: Get Sync Gateway server information
    question: What version and uptime does Sync Gateway report?
  phrasing_ops: 3
  slug: couchbase-server-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for managing server groups for rack-zone awareness.
  name: Couchbase Server Groups API
  phrasing_intents:
  - id: listServerGroups
    intent: List server groups
    question: Which server groups exist for rack-zone awareness?
  - id: createServerGroup
    intent: Create a server group
    question: How do I create a server group for rack-zone awareness?
  phrasing_ops: 2
  slug: couchbase-server-groups-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for managing server-wide settings and configuration parameters.
  name: Couchbase Settings API
  phrasing_intents:
  - id: configureWebSettings
    intent: Configure the web console settings
    question: How do I set the admin username and password for the web console?
  phrasing_ops: 1
  slug: couchbase-settings-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for monitoring Eventing Function execution statistics and status.
  name: Couchbase Statistics API
  phrasing_intents:
  - id: getEventingStatus
    intent: Check Eventing Service status
    question: Is the Eventing Service up and processing mutations?
  - id: getEventingStats
    intent: Get Eventing Function statistics
    question: How many mutations has each Eventing Function processed?
  phrasing_ops: 2
  slug: couchbase-statistics-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for monitoring and managing backup and restore tasks.
  name: Couchbase Tasks API
  phrasing_intents:
  - id: getRepositoryTaskHistory
    intent: Get backup and restore task history for a repository
    question: What backup and restore tasks have run on my active repository?
  - id: pauseRepositoryTasks
    intent: Pause all tasks on an active repository
    question: How do I stop scheduled tasks on an active backup repository?
  - id: resumeRepositoryTasks
    intent: Resume paused tasks on an active repository
    question: How do I restart tasks on an active repository that were paused?
  phrasing_ops: 3
  slug: couchbase-tasks-api
- baseURL: https://localhost:8091
  baseurl_source: declared
  description: Endpoints for managing users and their access permissions.
  name: Couchbase User Management API
  phrasing_intents:
  - id: listUsers
    intent: List users in a Sync Gateway database
    question: Which users are configured in my Sync Gateway database?
  - id: createUser
    intent: Create a user in a Sync Gateway database
    question: How do I add a new user to a Sync Gateway database with a password?
  - id: getUser
    intent: Get a user's roles and channels
    question: What roles and channels does a particular Sync Gateway user have?
  - id: updateUser
    intent: Update a Sync Gateway user
    question: How do I change a user's password or roles?
  - id: deleteUser
    intent: Delete a Sync Gateway user
    question: How do I remove a user from a Sync Gateway database?
  - id: createUserSession
    intent: Create a session for a Sync Gateway user
    question: How do I create a session for a user with an expiration time?
  phrasing_ops: 6
  slug: couchbase-user-management-api
- baseURL: https://cloudapi.cloud.couchbase.com
  baseurl_source: declared
  description: Endpoints for managing users within a Capella organization.
  name: Couchbase Users API
  phrasing_intents:
  - id: listCapellaUsers
    intent: List users in an organization
    question: Who are the users in my Capella organization?
  phrasing_ops: 1
  slug: couchbase-users-api
artifact_total: 295
collections:
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs API
  slug: open-couchbase-allowed-cidrs-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Analytics Admin API
  slug: open-couchbase-analytics-admin-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Analytics Configuration API
  slug: open-couchbase-analytics-configuration-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Analytics Library API
  slug: open-couchbase-analytics-library-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Analytics Query API
  slug: open-couchbase-analytics-query-api
- collection_type: open
  name: Couchbase Analytics Service REST API
  slug: open-couchbase-analytics-service-rest-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Analytics Settings API
  slug: open-couchbase-analytics-settings-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs API Keys API
  slug: open-couchbase-api-keys-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Authentication API
  slug: open-couchbase-authentication-api
- collection_type: open
  name: Couchbase Backup Service REST API
  slug: open-couchbase-backup-service-rest-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Buckets API
  slug: open-couchbase-buckets-api
- collection_type: open
  name: Couchbase Capella App Services Admin API
  slug: open-couchbase-capella-app-services-admin-api
- collection_type: open
  name: Couchbase Capella App Services Public API
  slug: open-couchbase-capella-app-services-public-api
- collection_type: open
  name: Couchbase Capella Management API
  slug: open-couchbase-capella-management-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Changes API
  slug: open-couchbase-changes-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Cluster API
  slug: open-couchbase-cluster-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Cluster References API
  slug: open-couchbase-cluster-references-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Clusters API
  slug: open-couchbase-clusters-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Compaction API
  slug: open-couchbase-compaction-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Configuration API
  slug: open-couchbase-configuration-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Data API
  slug: open-couchbase-data-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Database Administration API
  slug: open-couchbase-database-administration-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Database API
  slug: open-couchbase-database-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Database Credentials API
  slug: open-couchbase-database-credentials-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Database Management API
  slug: open-couchbase-database-management-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Documents API
  slug: open-couchbase-documents-api
- collection_type: open
  name: Couchbase Eventing Service REST API
  slug: open-couchbase-eventing-service-rest-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Functions API
  slug: open-couchbase-functions-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Import Export API
  slug: open-couchbase-import-export-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Index Service API
  slug: open-couchbase-index-service-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Lifecycle API
  slug: open-couchbase-lifecycle-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Local Documents API
  slug: open-couchbase-local-documents-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Logging API
  slug: open-couchbase-logging-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Logs API
  slug: open-couchbase-logs-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Monitoring API
  slug: open-couchbase-monitoring-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Nodes API
  slug: open-couchbase-nodes-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Organizations API
  slug: open-couchbase-organizations-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Plans API
  slug: open-couchbase-plans-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Projects API
  slug: open-couchbase-projects-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Query Admin API
  slug: open-couchbase-query-admin-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Query Execution API
  slug: open-couchbase-query-execution-api
- collection_type: open
  name: Couchbase Query Service REST API
  slug: open-couchbase-query-service-rest-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Query Settings API
  slug: open-couchbase-query-settings-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Replication API
  slug: open-couchbase-replication-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Replication Settings API
  slug: open-couchbase-replication-settings-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Replication Statistics API
  slug: open-couchbase-replication-statistics-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Replications API
  slug: open-couchbase-replications-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Repositories API
  slug: open-couchbase-repositories-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Role Management API
  slug: open-couchbase-role-management-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Scopes and Collections API
  slug: open-couchbase-scopes-and-collections-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Search Indexes API
  slug: open-couchbase-search-indexes-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Search Monitoring API
  slug: open-couchbase-search-monitoring-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Search Queries API
  slug: open-couchbase-search-queries-api
- collection_type: open
  name: Couchbase Search Service REST API
  slug: open-couchbase-search-service-rest-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Security API
  slug: open-couchbase-security-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Server API
  slug: open-couchbase-server-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Server Groups API
  slug: open-couchbase-server-groups-api
- collection_type: open
  name: Couchbase Server REST API
  slug: open-couchbase-server-rest-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Settings API
  slug: open-couchbase-settings-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Statistics API
  slug: open-couchbase-statistics-api
- collection_type: open
  name: Couchbase Sync Gateway Admin REST API
  slug: open-couchbase-sync-gateway-admin-rest-api
- collection_type: open
  name: Couchbase Sync Gateway Public REST API
  slug: open-couchbase-sync-gateway-public-rest-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Tasks API
  slug: open-couchbase-tasks-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs User Management API
  slug: open-couchbase-user-management-api
- collection_type: open
  name: Couchbase Analytics Service REST Allowed CIDRs Users API
  slug: open-couchbase-users-api
- collection_type: open
  name: Couchbase XDCR REST API
  slug: open-couchbase-xdcr-rest-api
common:
- group: commercial
  href: https://artifacts.apis.io/couchbase/finops/couchbase-finops.yml
  title: ''
  type: FinOps
  url: finops/couchbase-finops.yml
- group: operate
  href: https://artifacts.apis.io/couchbase/rate-limits/couchbase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/couchbase-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/couchbase/rules/couchbase-sync-gateway-rules.yml
  title: ''
  type: Spectral
  url: rules/couchbase-sync-gateway-rules.yml
- group: design
  href: https://artifacts.apis.io/couchbase/rules/couchbase-server-rules.yml
  title: ''
  type: Spectral
  url: rules/couchbase-server-rules.yml
- group: design
  href: https://artifacts.apis.io/couchbase/rules/couchbase-search-rules.yml
  title: ''
  type: Spectral
  url: rules/couchbase-search-rules.yml
- group: design
  href: https://artifacts.apis.io/couchbase/rules/couchbase-rules.yml
  title: ''
  type: Spectral
  url: rules/couchbase-rules.yml
- group: design
  href: https://artifacts.apis.io/couchbase/rules/couchbase-query-rules.yml
  title: ''
  type: Spectral
  url: rules/couchbase-query-rules.yml
- group: design
  href: https://artifacts.apis.io/couchbase/rules/couchbase-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/couchbase-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/couchbase/rules/couchbase-capella-management-rules.yml
  title: ''
  type: Spectral
  url: rules/couchbase-capella-management-rules.yml
- group: agent
  href: https://artifacts.apis.io/couchbase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/couchbase/data-model/couchbase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/couchbase-data-model.yml
- group: design
  href: https://artifacts.apis.io/couchbase/errors/couchbase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/couchbase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/couchbase/conformance/couchbase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/couchbase-conformance.yml
- group: agent
  href: https://artifacts.apis.io/couchbase/llms/couchbase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/couchbase-llms.txt
- group: auth
  href: https://artifacts.apis.io/couchbase/well-known/couchbase-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/couchbase-status-security.txt
- group: auth
  href: https://artifacts.apis.io/couchbase/well-known/couchbase-learn-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/couchbase-learn-security.txt
- group: agent
  href: https://artifacts.apis.io/couchbase/well-known/couchbase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/couchbase-well-known.yml
- group: other
  href: https://artifacts.apis.io/couchbase/hosts/couchbase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/couchbase-hosts.yml
- group: other
  href: https://artifacts.apis.io/couchbase/vendors/couchbase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/couchbase-vendors.yml
- group: build
  href: https://artifacts.apis.io/couchbase/packages/couchbase-packages.yml
  title: ''
  type: SDKs
  url: packages/couchbase-packages.yml
- group: build
  href: https://artifacts.apis.io/couchbase/packages/couchbase-packages.yml
  title: ''
  type: Packages
  url: packages/couchbase-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.couchbase.com/products/capella/trust/
- group: other
  title: ''
  type: Leadership
  url: https://www.couchbase.com/leadership
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.couchbase.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.couchbase.com/elasticsearch-connector/current/getting-started.html
- group: commercial
  href: https://artifacts.apis.io/couchbase/plans/couchbase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/couchbase-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/couchbase/capabilities/couchbase-capability-edges.yml
  title: Couchbase Business Capability Map
  type: CapabilityMap
  url: capabilities/couchbase-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/couchbase/agentic-access/couchbase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/couchbase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/couchbase/security/couchbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/couchbase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/couchbase/authentication/couchbase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/couchbase-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/couchbase
- group: company
  title: ''
  type: Website
  url: https://www.couchbase.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.couchbase.com/
- group: other
  title: ''
  type: Capella
  url: https://www.couchbase.com/products/capella/
- group: other
  title: ''
  type: Server
  url: https://www.couchbase.com/products/server/
- group: other
  title: ''
  type: Mobile
  url: https://www.couchbase.com/products/mobile/
- group: start
  title: ''
  type: Login
  url: https://cloud.couchbase.com/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://www.couchbase.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.couchbase.com/blog/
- group: operate
  title: ''
  type: Forums
  url: https://www.couchbase.com/forums/
- group: operate
  title: ''
  type: Support
  url: https://support.couchbase.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.couchbase.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/couchbase
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.couchbase.com/server/current/release-notes/relnotes.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.couchbase.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.couchbase.com/terms-of-use/
- group: design
  href: https://artifacts.apis.io/couchbase/json-ld/couchbase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/couchbase-context.jsonld
- group: docs
  href: https://artifacts.apis.io/couchbase/json-schema/couchbase-document-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/couchbase-document-schema.json
- group: docs
  href: https://artifacts.apis.io/couchbase/json-schema/couchbase-bucket-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/couchbase-bucket-schema.json
- group: docs
  href: https://artifacts.apis.io/couchbase/json-schema/couchbase-cluster-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/couchbase-cluster-schema.json
- group: design
  href: https://artifacts.apis.io/couchbase/vocabulary/couchbase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/couchbase-vocabulary.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.couchbase.com/llms.txt
created: '2025-03-01'
description: Couchbase is a distributed, document-oriented NoSQL cloud database platform that combines the flexibility of JSON, the power of SQL++ querying, and the performance of an in-memory key-value store. The Couchbase product line includes Couchbase Server (self-managed), Couchbase Capella (fully managed database-as-a-service across AWS, Azure, and Google Cloud), Sync Gateway and App Services for mobile and edge synchronization, and Couchbase Lite embedded databases. Couchbase exposes a comprehensive set of REST APIs covering cluster administration, SQL++ query execution, full-text and vector search, analytics, eventing, backup, cross data center replication, and Capella management.
features:
- 'Free: 1 node, 8 GB capacity'
- 'Basic from $0.15/hr/node: single AZ, 24h backup'
- 'Developer Pro from $0.35/hr/node: multi-AZ 3 nodes, 99.99% SLA'
- 'Enterprise from $0.49/hr/node: CMEK, 30-min response'
- 'Backup: $0.06-$0.07/GB monthly'
- Data transfer fees typically <10% of billing
- SQL++ (N1QL) query language
- Full-text search built-in
- Mobile sync via Sync Gateway
- 'Multi-cloud: AWS, GCP, Azure'
- 'Management API: 600 req/min/org'
- App Services for embedded apps
- Eventing service for triggers
- Analytics service for ad-hoc queries
- Multi-document ACID transactions
- Built-in caching (Memcached compatible)
finops:
- has_sources: true
  method: derived
  name: Couchbase Finops
  primary_unit: node per hour
  service_category: ''
  slug: couchbase-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/couchbase.png
json_schemas:
- name: ActiveRequest
  property_count: 8
  slug: couchbase-active-request
- name: ActiveRequest
  property_count: 8
  slug: couchbase-activerequest
- name: AllDocsResponse
  property_count: 3
  slug: couchbase-all-docs-response
- name: AllDocsResponse
  property_count: 3
  slug: couchbase-alldocsresponse
- name: AllowedCIDR
  property_count: 6
  slug: couchbase-allowed-cidr
- name: AllowedCIDRCreateRequest
  property_count: 3
  slug: couchbase-allowed-cidrcreate-request
- name: AllowedCIDR
  property_count: 6
  slug: couchbase-allowedcidr
- name: AllowedCIDRCreateRequest
  property_count: 3
  slug: couchbase-allowedcidrcreaterequest
- name: AnalyticsClusterStatus
  property_count: 2
  slug: couchbase-analytics-cluster-status
- name: AnalyticsNodeConfig
  property_count: 3
  slug: couchbase-analytics-node-config
- name: AnalyticsQueryRequest
  property_count: 7
  slug: couchbase-analytics-query-request
- name: AnalyticsQueryResult
  property_count: 7
  slug: couchbase-analytics-query-result
- name: AnalyticsServiceConfig
  property_count: 9
  slug: couchbase-analytics-service-config
- name: AnalyticsSettings
  property_count: 1
  slug: couchbase-analytics-settings
- name: AnalyticsClusterStatus
  property_count: 2
  slug: couchbase-analyticsclusterstatus
- name: AnalyticsNodeConfig
  property_count: 3
  slug: couchbase-analyticsnodeconfig
- name: AnalyticsQueryRequest
  property_count: 7
  slug: couchbase-analyticsqueryrequest
- name: AnalyticsQueryResult
  property_count: 7
  slug: couchbase-analyticsqueryresult
- name: AnalyticsServiceConfig
  property_count: 9
  slug: couchbase-analyticsserviceconfig
- name: AnalyticsSettings
  property_count: 1
  slug: couchbase-analyticssettings
- name: ApiKeyCreateRequest
  property_count: 6
  slug: couchbase-api-key-create-request
- name: ApiKeyCreateResponse
  property_count: 2
  slug: couchbase-api-key-create-response
- name: ApiKeyCreateRequest
  property_count: 6
  slug: couchbase-apikeycreaterequest
- name: ApiKeyCreateResponse
  property_count: 2
  slug: couchbase-apikeycreateresponse
- name: AuditInfo
  property_count: 5
  slug: couchbase-auditinfo
- name: AutoCompactionSettings
  property_count: 3
  slug: couchbase-auto-compaction-settings
- name: AutoCompactionSettings
  property_count: 3
  slug: couchbase-autocompactionsettings
- name: BackupClusterInfo
  property_count: 3
  slug: couchbase-backup-cluster-info
- name: BackupPlan
  property_count: 5
  slug: couchbase-backup-plan
- name: BackupRepositoryCreateRequest
  property_count: 3
  slug: couchbase-backup-repository-create-request
- name: BackupRepository
  property_count: 6
  slug: couchbase-backup-repository
- name: BackupTask
  property_count: 6
  slug: couchbase-backup-task
- name: BackupClusterInfo
  property_count: 3
  slug: couchbase-backupclusterinfo
- name: BackupPlan
  property_count: 5
  slug: couchbase-backupplan
- name: BackupRepository
  property_count: 6
  slug: couchbase-backuprepository
- name: BackupRepositoryCreateRequest
  property_count: 3
  slug: couchbase-backuprepositorycreaterequest
- name: BackupTask
  property_count: 6
  slug: couchbase-backuptask
- name: BucketCreateRequest
  property_count: 7
  slug: couchbase-bucket-create-request
- name: Couchbase Bucket Configuration
  property_count: 13
  slug: couchbase-bucket
- name: BucketUpdateRequest
  property_count: 3
  slug: couchbase-bucket-update-request
- name: BucketCreateRequest
  property_count: 7
  slug: couchbase-bucketcreaterequest
- name: BucketUpdateRequest
  property_count: 3
  slug: couchbase-bucketupdaterequest
- name: CapellaBucketCreateRequest
  property_count: 8
  slug: couchbase-capella-bucket-create-request
- name: CapellaBucket
  property_count: 10
  slug: couchbase-capella-bucket
- name: CapellaBucketUpdateRequest
  property_count: 5
  slug: couchbase-capella-bucket-update-request
- name: CapellaBucket
  property_count: 10
  slug: couchbase-capellabucket
- name: CapellaBucketCreateRequest
  property_count: 8
  slug: couchbase-capellabucketcreaterequest
- name: CapellaBucketUpdateRequest
  property_count: 5
  slug: couchbase-capellabucketupdaterequest
- name: CapellaScope
  property_count: 2
  slug: couchbase-capellascope
- name: ChangesResponse
  property_count: 3
  slug: couchbase-changes-response
- name: ChangesResponse
  property_count: 3
  slug: couchbase-changesresponse
- name: ClusterCreateRequest
  property_count: 7
  slug: couchbase-cluster-create-request
- name: Couchbase Cluster Configuration
  property_count: 7
  slug: couchbase-cluster
- name: ClusterUpdateRequest
  property_count: 4
  slug: couchbase-cluster-update-request
- name: ClusterCreateRequest
  property_count: 7
  slug: couchbase-clustercreaterequest
- name: ClusterUpdateRequest
  property_count: 4
  slug: couchbase-clusterupdaterequest
- name: CompletedRequest
  property_count: 8
  slug: couchbase-completed-request
- name: CompletedRequest
  property_count: 8
  slug: couchbase-completedrequest
- name: DatabaseConfig
  property_count: 9
  slug: couchbase-database-config
- name: DatabaseCredentialCreateRequest
  property_count: 3
  slug: couchbase-database-credential-create-request
- name: DatabaseCredential
  property_count: 4
  slug: couchbase-database-credential
- name: DatabaseInfo
  property_count: 6
  slug: couchbase-database-info
- name: DatabaseConfig
  property_count: 9
  slug: couchbase-databaseconfig
- name: DatabaseCredential
  property_count: 4
  slug: couchbase-databasecredential
- name: DatabaseCredentialCreateRequest
  property_count: 3
  slug: couchbase-databasecredentialcreaterequest
- name: DatabaseInfo
  property_count: 6
  slug: couchbase-databaseinfo
- name: DocumentResponse
  property_count: 3
  slug: couchbase-document-response
- name: Couchbase Document
  property_count: 6
  slug: couchbase-document
- name: DocumentWriteResponse
  property_count: 3
  slug: couchbase-document-write-response
- name: DocumentResponse
  property_count: 3
  slug: couchbase-documentresponse
- name: DocumentWriteResponse
  property_count: 3
  slug: couchbase-documentwriteresponse
- name: EventingConfig
  property_count: 2
  slug: couchbase-eventing-config
- name: EventingFunction
  property_count: 5
  slug: couchbase-eventing-function
- name: EventingFunctionStats
  property_count: 3
  slug: couchbase-eventing-function-stats
- name: EventingStatus
  property_count: 2
  slug: couchbase-eventing-status
- name: EventingConfig
  property_count: 2
  slug: couchbase-eventingconfig
- name: EventingFunction
  property_count: 5
  slug: couchbase-eventingfunction
- name: EventingFunctionStats
  property_count: 3
  slug: couchbase-eventingfunctionstats
- name: EventingStatus
  property_count: 2
  slug: couchbase-eventingstatus
- name: IndexSettings
  property_count: 5
  slug: couchbase-index-settings
- name: IndexSettings
  property_count: 5
  slug: couchbase-indexsettings
- name: Node
  property_count: 8
  slug: couchbase-node
- name: NodesInfo
  property_count: 1
  slug: couchbase-nodes-info
- name: NodesInfo
  property_count: 1
  slug: couchbase-nodesinfo
- name: Organization
  property_count: 5
  slug: couchbase-organization
- name: PaginatedResponse
  property_count: 2
  slug: couchbase-paginated-response
- name: PaginatedResponse
  property_count: 2
  slug: couchbase-paginatedresponse
- name: PoolDetails
  property_count: 5
  slug: couchbase-pool-details
- name: PoolDetails
  property_count: 5
  slug: couchbase-pooldetails
- name: Pools
  property_count: 6
  slug: couchbase-pools
- name: PreparedStatement
  property_count: 4
  slug: couchbase-prepared-statement
- name: PreparedStatement
  property_count: 4
  slug: couchbase-preparedstatement
- name: ProjectCreateRequest
  property_count: 2
  slug: couchbase-project-create-request
- name: Project
  property_count: 4
  slug: couchbase-project
- name: ProjectCreateRequest
  property_count: 2
  slug: couchbase-projectcreaterequest
- name: QueryRequest
  property_count: 10
  slug: couchbase-query-request
- name: QueryResult
  property_count: 8
  slug: couchbase-query-result
- name: QuerySettings
  property_count: 12
  slug: couchbase-query-settings
- name: QueryVitals
  property_count: 15
  slug: couchbase-query-vitals
- name: QueryRequest
  property_count: 10
  slug: couchbase-queryrequest
- name: QueryResult
  property_count: 8
  slug: couchbase-queryresult
- name: QuerySettings
  property_count: 12
  slug: couchbase-querysettings
- name: QueryVitals
  property_count: 15
  slug: couchbase-queryvitals
- name: RemoteClusterCreateRequest
  property_count: 7
  slug: couchbase-remote-cluster-create-request
- name: RemoteClusterReference
  property_count: 8
  slug: couchbase-remote-cluster-reference
- name: RemoteClusterCreateRequest
  property_count: 7
  slug: couchbase-remoteclustercreaterequest
- name: RemoteClusterReference
  property_count: 8
  slug: couchbase-remoteclusterreference
- name: ReplicationConfig
  property_count: 10
  slug: couchbase-replication-config
- name: ReplicationCreateRequest
  property_count: 7
  slug: couchbase-replication-create-request
- name: ReplicationSettings
  property_count: 12
  slug: couchbase-replication-settings
- name: ReplicationConfig
  property_count: 11
  slug: couchbase-replicationconfig
- name: ReplicationCreateRequest
  property_count: 7
  slug: couchbase-replicationcreaterequest
- name: ReplicationSettings
  property_count: 12
  slug: couchbase-replicationsettings
- name: RestoreRequest
  property_count: 8
  slug: couchbase-restore-request
- name: RestoreRequest
  property_count: 8
  slug: couchbase-restorerequest
- name: RoleConfig
  property_count: 2
  slug: couchbase-role-config
- name: RoleInfo
  property_count: 3
  slug: couchbase-role-info
- name: Role
  property_count: 4
  slug: couchbase-role
- name: RoleConfig
  property_count: 2
  slug: couchbase-roleconfig
- name: RoleInfo
  property_count: 3
  slug: couchbase-roleinfo
- name: ScopesList
  property_count: 2
  slug: couchbase-scopes-list
- name: ScopesList
  property_count: 2
  slug: couchbase-scopeslist
- name: SearchIndexDefinition
  property_count: 8
  slug: couchbase-search-index-definition
- name: SearchIndexList
  property_count: 2
  slug: couchbase-search-index-list
- name: SearchIndexResponse
  property_count: 2
  slug: couchbase-search-index-response
- name: SearchQueryRequest
  property_count: 9
  slug: couchbase-search-query-request
- name: SearchQueryResult
  property_count: 6
  slug: couchbase-search-query-result
- name: SearchIndexDefinition
  property_count: 8
  slug: couchbase-searchindexdefinition
- name: SearchIndexList
  property_count: 2
  slug: couchbase-searchindexlist
- name: SearchIndexResponse
  property_count: 2
  slug: couchbase-searchindexresponse
- name: SearchQueryRequest
  property_count: 9
  slug: couchbase-searchqueryrequest
- name: SearchQueryResult
  property_count: 6
  slug: couchbase-searchqueryresult
- name: ServerGroups
  property_count: 1
  slug: couchbase-server-groups
- name: ServerGroups
  property_count: 1
  slug: couchbase-servergroups
- name: ServerStatus
  property_count: 4
  slug: couchbase-serverstatus
- name: ServiceGroup
  property_count: 3
  slug: couchbase-servicegroup
- name: SessionResponse
  property_count: 3
  slug: couchbase-session-response
- name: SessionResponse
  property_count: 3
  slug: couchbase-sessionresponse
- name: UserConfig
  property_count: 6
  slug: couchbase-user-config
- name: UserInfo
  property_count: 7
  slug: couchbase-user-info
- name: User
  property_count: 4
  slug: couchbase-user
- name: UserConfig
  property_count: 6
  slug: couchbase-userconfig
- name: UserInfo
  property_count: 7
  slug: couchbase-userinfo
json_structures:
- name: Couchbase Structure
  property_count: 0
  slug: couchbase-structure
jsonld:
- class_count: 0
  name: Couchbase Context
  property_count: 14
  slug: couchbase-context
layout: provider
modified: '2026-05-19'
name: Couchbase
nav: Providers
network: true
overview: 'Couchbase publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 53 APIs, including Allowed CIDRs API, Analytics Admin API, Analytics Configuration API, and 50 more. Tagged areas include Analytics, App Services, Backup, Capella, and Cloud.


  The Couchbase catalog on APIs.io includes 1 JSON-LD context and 7 Spectral governance rulesets.


  Couchbase''s developer surface includes getting-started guide, authentication, documentation, pricing, engineering blog, support, changelog, and 45 more developer resources.'
plans:
- name: Couchbase Plans Pricing
  plan_count: 11
  slug: couchbase-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: Couchbase Rate Limits
  slug: couchbase-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Couchbase — capella management rules
  rule_count: 5
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 2
  slug: couchbase-capella-management-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Couchbase — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: couchbase-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Couchbase — query rules
  rule_count: 4
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 1
  slug: couchbase-query-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Couchbase API Rules
  rule_count: 18
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 6
  slug: couchbase-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Couchbase — search rules
  rule_count: 4
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 1
  slug: couchbase-search-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Couchbase — server rules
  rule_count: 5
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 1
  slug: couchbase-server-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Couchbase — sync gateway rules
  rule_count: 4
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 1
  slug: couchbase-sync-gateway-rules
score:
  band: strong
  composite: 65.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.91
  coverage:
    artifact_dirs: 37
    catalog_earned: 79.0
    catalog_earned_first_party: 12.0
    catalog_gap: 36.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 70.1
    developer_ergonomics: 57.6
    discoverability: 82.1
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 53
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/couchbase/couchbase-2026-06-20T175100.png
security:
- kind: authentication
  name: Couchbase Authentication
  slug: couchbase-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Couchbase Domain Security
  slug: couchbase-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: couchbase-create-and-get-bucket
  slug: couchbase-create-and-get-bucket
  url: https://artifacts.apis.io/couchbase/skills/couchbase-create-and-get-bucket.md
- name: couchbase-create-and-list-scopes
  slug: couchbase-create-and-list-scopes
  url: https://artifacts.apis.io/couchbase/skills/couchbase-create-and-list-scopes.md
slug: couchbase
tags:
- Analytics
- App Services
- Backup
- Capella
- Cloud
- Database
- Database-as-a-Service
- Eventing
- Full-Text Search
- Gateways
- JSON
- Mobile
- NoSQL
- Replication
- SQL++
- Sync
- Vector Search
- XDCR
website: https://www.couchbase.com/
---
