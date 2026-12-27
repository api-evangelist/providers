---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 143
  human_in_the_loop: 5
  name: ArangoDB Agentic Access
  operation_count: 254
  slug: arangodb-agentic-access
  summary_line: 254 operations · 143 acting · 5 human-in-the-loop
api_count: 1
apis:
- description: The control-plane API of the Arango Managed Platform (formerly ArangoGraph Insights Platform / Oasis) — the managed ArangoDB cloud. It is a gRPC API defined in protocol buffers, covering organizations
  name: Arango Managed Platform (AMP) API
  slug: amp-api
- description: 'SCIM 2.0 user and group provisioning endpoint for Arango Managed Platform organizations, used to synchronize identities from an external identity provider into an AMP organization. Authenticated with '
  name: Arango Managed Platform SCIM API
  slug: amp-scim-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Get server information, manage licenses, shut down nodes, and more
  name: ArangoDB Administration API
  phrasing_intents:
  - id: compactAllDatabases
    intent: Compact all databases
    question: Can I reclaim disk space after deleting a lot of data by compacting all databases?
  - id: getDatabaseVersion
    intent: Get the database version (deprecated)
    question: Which database version does this server require, and is the deprecated endpoint still available?
  - id: getServerAvailability
    intent: Check whether a server is available
    question: Is the server currently available, or is it in read-only mode?
  - id: getEffectiveStartupOptions
    intent: Get the effective startup options
    question: What startup options are actually set on this server, including the config file ones?
  - id: getAvailableStartupOptions
    intent: List the startup options available
    question: Which startup options can I use to configure the server?
  - id: getSupportInfo
    intent: Get deployment support information
    question: Can I get deployment information for support purposes?
  - id: listEndpoints
    intent: List server endpoints (deprecated)
    question: Which endpoints is the server listening on, and is the deprecated endpoint still used?
  - id: listCrashDumps
    intent: List crash dumps
    question: What crash dumps are available from the server crashes?
  phrasing_ops: 26
  slug: arangodb-administration-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Manage Analyzers for transforming data
  name: ArangoDB Analyzers API
  phrasing_intents:
  - id: listAnalyzers
    intent: List analyzers in a database
    question: Which analyzers are defined in my ArangoDB database?
  - id: createAnalyzer
    intent: Create an analyzer
    question: How do I define a new analyzer for text search?
  - id: deleteAnalyzer
    intent: Remove an analyzer
    question: How do I drop an analyzer I no longer need?
  - id: getAnalyzer
    intent: Get an analyzer definition
    question: What type and properties does a specific analyzer have?
  phrasing_ops: 4
  slug: arangodb-analyzers-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Manage session tokens and JWT secrets
  name: ArangoDB Authentication API
  phrasing_intents:
  - id: reloadServerJwtSecrets
    intent: Reload the JWT secret from disk
    question: How do I reload the JWT secret files without restarting the server?
  - id: listAccessTokens
    intent: List a user's access tokens
    question: Which access tokens exist for a given user?
  - id: createAccessToken
    intent: Create an access token for a user
    question: How do I generate a new access token for a user?
  - id: deleteAccessToken
    intent: Delete an access token
    question: How do I revoke an access token a user no longer needs?
  - id: getServerJwtSecrets
    intent: Get information about loaded JWT secrets
    question: Which JWT secrets are currently loaded?
  - id: createSessionToken
    intent: Create a JWT session token
    question: How do I get a JWT session token from a user's password?
  phrasing_ops: 6
  slug: arangodb-authentication-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Run multiple operations using a single request
  name: ArangoDB Batch Requests API
  phrasing_intents:
  - id: executeBatchRequest
    intent: Run several database requests in one batch
    question: How do I send several ArangoDB requests in a single roundtrip?
  phrasing_ops: 1
  slug: arangodb-batch-requests-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Get information, monitor, and administrate cluster deployments
  name: ArangoDB Cluster API
  phrasing_intents:
  - id: getClusterHealth
    intent: Check the cluster's health
    question: Is my ArangoDB cluster healthy right now?
  - id: setClusterMaintenance
    intent: Enable or disable cluster maintenance mode
    question: Can I temporarily stop automatic failovers across the whole cluster?
  - id: getDbserverMaintenance
    intent: Check a DB-Server's maintenance mode
    question: Is a particular DB-Server currently in maintenance mode?
  - id: setDbserverMaintenance
    intent: Put a DB-Server in maintenance mode
    question: Can I put one DB-Server into maintenance mode for a rolling upgrade?
  - id: getClusterImbalance
    intent: Check the cluster's shard imbalance
    question: How unbalanced is my cluster's shard distribution right now?
  - id: computeClusterRebalancePlan
    intent: Compute a shard rebalance plan for the cluster
    question: How do I get a plan to rebalance shards across my cluster?
  - id: startClusterRebalance
    intent: Rebalance the cluster immediately
    question: Can I rebalance the cluster right now and execute the moves immediately?
  - id: executeClusterRebalancePlan
    intent: Run a precomputed set of shard moves
    question: Can I run a set of shard moves I already computed?
  phrasing_ops: 13
  slug: arangodb-cluster-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Manage collections for organizing documents
  name: ArangoDB Collections API
  phrasing_intents:
  - id: listCollections
    intent: List all collections in a database
    question: Which collections exist in my ArangoDB database?
  - id: createCollection
    intent: Create a collection
    question: How do I create a new document collection?
  - id: deleteCollection
    intent: Drop a collection and its documents
    question: How do I delete a collection and all of its documents?
  - id: getCollection
    intent: Get a collection's information
    question: What type and properties does a collection have?
  - id: getCollectionChecksum
    intent: Get a checksum of a collection's data
    question: Can I compare the contents of two collections on different instances?
  - id: compactCollection
    intent: Compact a collection's data
    question: How do I reclaim disk space used by a collection?
  - id: getCollectionCount
    intent: Count the documents in a collection
    question: How many documents are in a collection?
  - id: getCollectionFigures
    intent: Get document and storage statistics for a collection
    question: What are the document and storage figures for a collection?
  phrasing_ops: 20
  slug: arangodb-collections-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Manage databases for organizing collections
  name: ArangoDB Databases API
  phrasing_intents:
  - id: listDatabases
    intent: List databases
    question: Which databases exist in my ArangoDB instance?
  - id: createDatabase
    intent: Create a database
    question: How do I create a new database?
  - id: deleteDatabase
    intent: Drop a database
    question: How do I drop a database and its data?
  - id: getCurrentDatabase
    intent: Get the current database
    question: What are the properties of the database I'm connected to?
  - id: listUserAccessibleDatabases
    intent: List databases I can access
    question: Which databases can my current user access?
  phrasing_ops: 5
  slug: arangodb-databases-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Perform CRUD operations on JSON-based records
  name: ArangoDB Documents API
  phrasing_intents:
  - id: deleteDocuments
    intent: Remove many documents from a collection
    question: How do I delete several documents from a collection by key?
  - id: updateDocuments
    intent: Partially update many documents
    question: How do I patch several documents in a collection at once?
  - id: createDocument
    intent: Create one document in a collection
    question: How do I insert a single JSON document into a collection?
  - id: replaceDocuments
    intent: Replace many documents in a collection
    question: How do I overwrite several documents in a collection at once?
  - id: getDocuments
    intent: Read many documents by key
    question: How do I fetch several documents from a collection by key in one request?
  - id: createDocuments
    intent: Create many documents in a collection
    question: How do I insert a batch of documents into a collection?
  - id: deleteDocument
    intent: Delete one document by key
    question: How do I remove a single document from a collection?
  - id: getDocument
    intent: Get one document by key
    question: How do I read a single document from a collection by its key?
  phrasing_ops: 11
  slug: arangodb-documents-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Manage microservices written in JavaScript
  name: ArangoDB Foxx API
  phrasing_intents:
  - id: listFoxxServices
    intent: List Foxx services in a database
    question: Which Foxx microservices are installed in my database?
  - id: createFoxxService
    intent: Install a Foxx service
    question: How do I install a new Foxx service at a mount path?
  - id: commitFoxxServiceState
    intent: Commit local Foxx service state
    question: How do I commit the local service state to resolve coordinator conflicts?
  - id: getFoxxConfiguration
    intent: Get a Foxx service's configuration
    question: What configuration options does my Foxx service have?
  - id: updateFoxxConfiguration
    intent: Update a Foxx service's configuration
    question: Can I change just one configuration option of a Foxx service?
  - id: replaceFoxxConfiguration
    intent: Replace a Foxx service's configuration
    question: How do I reset a Foxx service's configuration to a new set of values?
  - id: getFoxxDependencies
    intent: Get a Foxx service's dependencies
    question: Which other Foxx services does my service depend on?
  - id: updateFoxxDependencies
    intent: Update a Foxx service's dependencies
    question: Can I change just one dependency mount path of a Foxx service?
  phrasing_ops: 21
  slug: arangodb-foxx-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Manage named graphs and query edges
  name: ArangoDB Graphs API
  phrasing_intents:
  - id: getVertexEdges
    intent: Get inbound and outbound edges of a node
    question: How do I find the edges coming into or going out of a vertex?
  - id: listGraphs
    intent: List graphs in a database
    question: Which named graphs exist in my database?
  - id: createGraph
    intent: Create a named graph
    question: How do I create a named graph with its edge definitions?
  - id: deleteGraph
    intent: Drop a named graph
    question: How do I delete a graph from my database?
  - id: getGraph
    intent: Get a named graph
    question: What edge definitions and orphan collections does a graph have?
  - id: listEdgeCollections
    intent: List edge collections in a graph
    question: Which edge collections belong to a graph?
  - id: createEdgeDefinition
    intent: Add an edge definition to a graph
    question: How do I add a new edge collection to a graph?
  - id: deleteEdgeDefinition
    intent: Remove an edge definition from a graph
    question: How do I remove an edge collection from a graph without dropping it?
  phrasing_ops: 22
  slug: arangodb-graphs-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Manage incremental data backups
  name: ArangoDB Hot Backups API
  phrasing_intents:
  - id: createBackup
    intent: Create a local backup of the database
    question: How do I take a consistent snapshot of my ArangoDB data?
  - id: deleteBackup
    intent: Delete a local backup
    question: How do I remove a local backup I no longer need?
  - id: downloadBackup
    intent: Download a backup from a remote repository
    question: How do I download a backup from a remote repository?
  - id: listBackups
    intent: List local backups
    question: Which local backups are available?
  - id: restoreBackup
    intent: Restore a backup from a snapshot
    question: How do I restore the database from a local backup?
  - id: uploadBackup
    intent: Upload a backup to a remote repository
    question: How do I upload a local backup to a remote repository?
  phrasing_ops: 6
  slug: arangodb-hot-backups-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Load JSON data in bulk
  name: ArangoDB Import API
  phrasing_intents:
  - id: importData
    intent: Import JSON data into a collection
    question: How do I load a JSON file into an ArangoDB collection?
  phrasing_ops: 1
  slug: arangodb-import-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Improve the performance of queries
  name: ArangoDB Indexes API
  phrasing_intents:
  - id: listIndexes
    intent: List all indexes on a collection
    question: What indexes exist on my ArangoDB collection?
  - id: createIndex
    intent: Create a persistent index on a collection
    question: How do I create a persistent index on a collection?
  - id: createIndexFulltext
    intent: Create a deprecated full-text index
    question: Can I still create a full-text index in ArangoDB 3.10?
  - id: createIndexGeo
    intent: Create a geo-spatial index
    question: How do I create a geo-spatial index for location queries?
  - id: createIndexInverted
    intent: Create an inverted index
    question: How do I create an inverted index for full-text search?
  - id: createIndexMdi
    intent: Create a multi-dimensional index
    question: How do I create a multi-dimensional index for spatial queries?
  - id: createIndexPersistent
    intent: Create a persistent index
    question: How do I create a persistent index that only indexes documents with values?
  - id: createIndexTtl
    intent: Create a TTL index
    question: How do I make documents expire after a set time in ArangoDB?
  phrasing_ops: 11
  slug: arangodb-indexes-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Execute requests asynchronously
  name: ArangoDB Jobs API
  phrasing_intents:
  - id: deleteJob
    intent: Delete async job results
    question: How do I clean up old async job results?
  - id: getJob
    intent: Check the status of async jobs
    question: How do I check whether an async job has finished?
  - id: getJobResult
    intent: Fetch the result of a finished async job
    question: How do I read the result of an async job once it's done?
  - id: cancelJob
    intent: Cancel a running async job
    question: How do I stop an async job that is still running?
  phrasing_ops: 4
  slug: arangodb-jobs-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Access logs, statistics, and metrics
  name: ArangoDB Monitoring API
  phrasing_intents:
  - id: getLog
    intent: Read the global server log (deprecated)
    question: How do I read the global server log with the older deprecated endpoint?
  - id: getLogEntries
    intent: Read the global server log
    question: Where can I read fatal, error, warning and info messages from the global log?
  - id: resetLogLevel
    intent: Reset log levels to startup values
    question: How do I reset the server's log levels back to what they were at startup?
  - id: getLogLevel
    intent: Get the server's log levels
    question: What log level is the server currently set to?
  - id: setLogLevel
    intent: Set log levels for the server
    question: How do I change the log level for a specific ArangoDB log topic?
  - id: getStructuredLog
    intent: Get structured log settings
    question: Is structured logging enabled on the server?
  - id: setStructuredLog
    intent: Enable or disable structured log parameters
    question: How do I enable structured logging for the database name?
  - id: getMetrics
    intent: Get instance metrics in Prometheus format
    question: How do I export instance metrics for Prometheus?
  phrasing_ops: 14
  slug: arangodb-monitoring-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Run, process, and manage AQL queries
  name: ArangoDB Queries API
  phrasing_intents:
  - id: listAqlUserFunctions
    intent: List user-defined AQL functions
    question: Which JavaScript functions have I registered for AQL in this database?
  - id: createAqlUserFunction
    intent: Register a user-defined AQL function
    question: How do I add a custom JavaScript function to AQL?
  - id: deleteAqlUserFunction
    intent: Remove a user-defined AQL function
    question: How do I delete a custom AQL function I registered?
  - id: createAqlQueryCursor
    intent: Run an AQL query and return a cursor
    question: How do I execute an AQL query and fetch its results in batches?
  - id: deleteAqlQueryCursor
    intent: Delete a query cursor
    question: How do I free the resources of a query cursor I'm done with?
  - id: getNextAqlQueryCursorBatch
    intent: Fetch the next batch from a cursor
    question: How do I get the next batch of results from a query cursor?
  - id: getNextAqlQueryCursorBatchPut
    intent: Fetch the next batch from a cursor (deprecated)
    question: Is there an older deprecated endpoint that still fetches the next batch from a cursor?
  - id: getPreviousAqlQueryCursorBatch
    intent: Retry fetching a cursor's latest batch
    question: How do I re-fetch the same batch of a cursor after a transfer error?
  phrasing_ops: 23
  slug: arangodb-queries-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Control data replication for deployments
  name: ArangoDB Replication API
  phrasing_intents:
  - id: getReplicationApplierConfig
    intent: Get the replication applier config
    question: What settings does the replication applier use for a database?
  - id: updateReplicationApplierConfig
    intent: Update the replication applier config
    question: How do I change the replication applier's endpoint or timeout?
  - id: startReplicationApplier
    intent: Start the replication applier
    question: How do I start replication on a follower database?
  - id: getReplicationApplierState
    intent: Get the replication applier state
    question: Is the replication applier running, and how far behind is it?
  - id: stopReplicationApplier
    intent: Stop the replication applier
    question: How do I stop replication on a follower database?
  - id: createReplicationBatch
    intent: Create a replication dump batch
    question: How do I start a new replication dump batch?
  - id: deleteReplicationBatch
    intent: Delete a replication dump batch
    question: How do I clean up an old replication dump batch?
  - id: extendReplicationBatch
    intent: Extend a replication dump batch's TTL
    question: Can I keep an existing replication dump batch alive longer?
  phrasing_ops: 25
  slug: arangodb-replication-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Configure audit logging, encryption at rest and encryption in transit
  name: ArangoDB Security API
  phrasing_intents:
  - id: rotateEncryptionAtRestKey
    intent: Rotate the encryption at rest key
    question: How do I rotate the encryption at rest key?
  - id: reloadServerTls
    intent: Reload the server TLS data
    question: How do I reload the server TLS key and client CA?
  - id: getServerTls
    intent: Get the server TLS data
    question: What key and client CA is the server using for TLS?
  phrasing_ops: 3
  slug: arangodb-security-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Set up JavaScript code to run periodically or timed
  name: ArangoDB Tasks API
  phrasing_intents:
  - id: listTasks
    intent: List scheduled tasks
    question: Which scheduled tasks are running on my ArangoDB server?
  - id: createTask
    intent: Schedule a JavaScript task
    question: How do I run a JavaScript function on a schedule?
  - id: deleteTask
    intent: Delete a scheduled task
    question: How do I stop a scheduled task permanently?
  - id: getTask
    intent: Get a scheduled task
    question: What command and period does a scheduled task run with?
  - id: createTaskWithId
    intent: Schedule a task with a chosen ID
    question: Can I register a scheduled task under a specific ID?
  phrasing_ops: 5
  slug: arangodb-tasks-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Execute JavaScript and Stream Transactions
  name: ArangoDB Transactions API
  phrasing_intents:
  - id: listStreamTransactions
    intent: List running stream transactions
    question: Which stream transactions are currently running in my database?
  - id: executeJavaScriptTransaction
    intent: Run a JavaScript transaction
    question: How do I run a JavaScript transaction on a database?
  - id: beginStreamTransaction
    intent: Begin a stream transaction
    question: How do I start a stream transaction that I commit later?
  - id: abortStreamTransaction
    intent: Abort a stream transaction
    question: How do I abort a stream transaction I started?
  - id: getStreamTransaction
    intent: Check a stream transaction's status
    question: Has my stream transaction been committed or aborted?
  - id: commitStreamTransaction
    intent: Commit a stream transaction
    question: How do I commit a stream transaction I began?
  phrasing_ops: 6
  slug: arangodb-transactions-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Manage ArangoDB user accounts
  name: ArangoDB Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in a database
    question: Which users exist in my ArangoDB database?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to a database?
  - id: deleteUser
    intent: Remove a user
    question: How do I delete a user account?
  - id: getUser
    intent: Get a user's details
    question: What are the details of a specific user?
  - id: updateUserData
    intent: Change a user's password or active state
    question: How do I deactivate a user without deleting them?
  - id: replaceUserData
    intent: Replace a user's data
    question: How do I overwrite a user's access levels for all databases?
  - id: listUserDatabases
    intent: List databases a user can access
    question: Which databases can a given user access?
  - id: deleteUserDatabasePermissions
    intent: Revoke a user's database access
    question: How do I clear a user's database access level?
  phrasing_ops: 13
  slug: arangodb-users-api
- baseURL: https://{deployment-id}.arangodb.cloud:8529
  baseurl_source: declared
  description: Manage Views to use ArangoSearch for information retrieval
  name: ArangoDB Views API
  phrasing_intents:
  - id: listViews
    intent: List all search views in a database
    question: Which search views exist in my ArangoDB database?
  - id: createView
    intent: Create an ArangoSearch view
    question: How do I create a new ArangoSearch view to index my collections?
  - id: createViewSearchAlias
    intent: Create a search-alias view
    question: How do I create a search-alias view that points at existing indexes?
  - id: deleteView
    intent: Drop an ArangoSearch view
    question: How do I drop an ArangoSearch view I no longer need?
  - id: getView
    intent: Get an ArangoSearch view
    question: What type and links does a specific ArangoSearch view have?
  - id: getViewSearchAlias
    intent: Get a search-alias view
    question: What indexes does a search-alias view currently point at?
  - id: getViewProperties
    intent: Get an ArangoSearch view's properties
    question: How do I read the properties of an ArangoSearch view?
  - id: updateViewProperties
    intent: Update an ArangoSearch view's properties
    question: How do I change just the consolidation policy of an ArangoSearch view?
  phrasing_ops: 14
  slug: arangodb-views-api
artifact_total: 58
collections:
- collection_type: open
  name: ArangoDB Core Administration API
  slug: open-arangodb-administration-api
- collection_type: open
  name: ArangoDB Core Analyzers API
  slug: open-arangodb-analyzers-api
- collection_type: open
  name: ArangoDB Core Authentication API
  slug: open-arangodb-authentication-api
- collection_type: open
  name: ArangoDB Core Batch Requests API
  slug: open-arangodb-batch-requests-api
- collection_type: open
  name: ArangoDB Core Cluster API
  slug: open-arangodb-cluster-api
- collection_type: open
  name: ArangoDB Core Collections API
  slug: open-arangodb-collections-api
- collection_type: open
  name: ArangoDB Core Databases API
  slug: open-arangodb-databases-api
- collection_type: open
  name: ArangoDB Core Documents API
  slug: open-arangodb-documents-api
- collection_type: open
  name: ArangoDB Core Foxx API
  slug: open-arangodb-foxx-api
- collection_type: open
  name: ArangoDB Core Graphs API
  slug: open-arangodb-graphs-api
- collection_type: open
  name: ArangoDB Core Hot Backups API
  slug: open-arangodb-hot-backups-api
- collection_type: open
  name: ArangoDB Core Import API
  slug: open-arangodb-import-api
- collection_type: open
  name: ArangoDB Core Indexes API
  slug: open-arangodb-indexes-api
- collection_type: open
  name: ArangoDB Core Jobs API
  slug: open-arangodb-jobs-api
- collection_type: open
  name: ArangoDB Core Monitoring API
  slug: open-arangodb-monitoring-api
- collection_type: open
  name: ArangoDB Core Queries API
  slug: open-arangodb-queries-api
- collection_type: open
  name: ArangoDB Core Replication API
  slug: open-arangodb-replication-api
- collection_type: open
  name: ArangoDB Core Security API
  slug: open-arangodb-security-api
- collection_type: open
  name: ArangoDB Core Tasks API
  slug: open-arangodb-tasks-api
- collection_type: open
  name: ArangoDB Core Transactions API
  slug: open-arangodb-transactions-api
- collection_type: open
  name: ArangoDB Core Users API
  slug: open-arangodb-users-api
- collection_type: open
  name: ArangoDB Core Views API
  slug: open-arangodb-views-api
common:
- group: commercial
  href: https://artifacts.apis.io/arangodb/plans/arangodb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arangodb-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://arango.ai/feed/
- group: other
  href: https://artifacts.apis.io/arangodb/capabilities/arangodb-capability-edges.yml
  title: ArangoDB Business Capability Map
  type: CapabilityMap
  url: capabilities/arangodb-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/arangodb/overlays/arangodb-core-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arangodb-core-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://arango.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://arango.ai/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arango.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.arango.ai/arangodb/stable/develop/http-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.arango.ai/arangodb/stable/get-started/
- group: company
  title: ''
  type: Blog
  url: https://arango.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arangodb
- group: operate
  title: ''
  type: Support
  url: https://arango.ai/contact-us/
- group: commercial
  title: ''
  type: Pricing
  url: https://arango.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.arangodb.cloud/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arango.ai/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.arangodb.cloud/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.arango.ai/arangodb/stable/release-notes/deprecated-and-removed-features/
- group: operate
  href: https://artifacts.apis.io/arangodb/changelog/arangodb-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/arangodb-changelog.yml
- group: design
  href: https://artifacts.apis.io/arangodb/lifecycle/arangodb-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arangodb-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/arangodb/authentication/arangodb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arangodb-authentication.yml
- group: design
  href: https://artifacts.apis.io/arangodb/conventions/arangodb-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arangodb-conventions.yml
- group: design
  href: https://artifacts.apis.io/arangodb/errors/arangodb-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/arangodb-error-codes.yml
- group: build
  href: https://artifacts.apis.io/arangodb/packages/arangodb-packages.yml
  title: ''
  type: Packages
  url: packages/arangodb-packages.yml
- group: build
  href: https://artifacts.apis.io/arangodb/packages/arangodb-packages.yml
  title: ''
  type: SDKs
  url: packages/arangodb-packages.yml
- group: build
  href: https://artifacts.apis.io/arangodb/cli/arangodb-cli.yml
  title: ''
  type: CLI
  url: cli/arangodb-cli.yml
- group: agent
  href: https://artifacts.apis.io/arangodb/mcp/arangodb-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arangodb-mcp.yml
- group: build
  href: https://artifacts.apis.io/arangodb/mcp/arangodb-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/arangodb-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/arangodb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/arangodb/llms/arangodb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arangodb-llms.txt
- group: agent
  href: https://artifacts.apis.io/arangodb/well-known/arangodb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arangodb-well-known.yml
- group: other
  href: https://artifacts.apis.io/arangodb/grpc/
  title: ''
  type: Protobuf
  url: grpc/
- group: design
  href: https://artifacts.apis.io/arangodb/conformance/arangodb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arangodb-conformance.yml
- group: design
  href: https://artifacts.apis.io/arangodb/data-model/arangodb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arangodb-data-model.yml
- group: auth
  href: https://artifacts.apis.io/arangodb/security/arangodb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arangodb-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/arangodb/agentic-access/arangodb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arangodb-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/arangodb/privacy/arangodb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arangodb-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/arangodb/deprecation/arangodb-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/arangodb-deprecation-policy.yml
created: '2026-08-02'
description: ArangoDB (now operating as Arango) is the company behind the open-source, graph-native multi-model database of the same name, which unifies graph, document, key/value, vector and full-text search in a single core with one declarative query language, AQL. The database exposes its entire feature surface over a RESTful HTTP API documented with OpenAPI 3.1, and the company also runs the Arango Managed Platform (AMP, formerly ArangoGraph Insights Platform / Oasis) — a managed cloud on AWS, GCP and Azure whose control plane is a gRPC/Protobuf API at api.cloud.arangodb.com with a companion oasisctl CLI. Arango publishes official drivers for JavaScript, Python, Java, Go and PHP, an official Model Context Protocol server for AQL generation, and a Kubernetes operator.
finops:
- has_sources: true
  method: derived
  name: ArangoDB Finops
  primary_unit: ''
  service_category: ''
  slug: arangodb-finops
  template: true
image: https://arango.ai/wp-content/uploads/2026/03/arango-home-social-horz-2026.03-compress.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 4 tools listed.
  name: ArangoDB MCP Server
  slug: arangodb
modified: '2026-10-06'
name: ArangoDB
nav: Providers
network: true
overview: 'ArangoDB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Administration API, Analyzers API, Authentication API, and 21 more. Tagged areas include Company, Database, Graph Database, Multi-Model Database, and NoSQL.


  The ArangoDB catalog on APIs.io includes 1 Spectral governance ruleset.


  ArangoDB''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 30 more developer resources.'
plans:
- name: ArangoDB Plans Pricing
  plan_count: 4
  slug: arangodb-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: ArangoDB API Rules
  rule_count: 50
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 8
  slug: arangodb-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 15.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 53.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.16
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 48.0
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/arangodb/arangodb-2026-08-07T161603.png
security:
- kind: authentication
  name: ArangoDB Authentication
  slug: arangodb-authentication
  summary_line: http/apiKey · 0 schemes
- kind: domain-security
  name: ArangoDB Domain Security
  slug: arangodb-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: Build a named graph and traverse it
  slug: arangodb-build-a-named-graph
  url: https://artifacts.apis.io/arangodb/skills/arangodb-build-a-named-graph.md
- name: Provision an ArangoDB database and grant least-privilege access
  slug: arangodb-provision-database-and-access
  url: https://artifacts.apis.io/arangodb/skills/arangodb-provision-database-and-access.md
- name: Run an AQL query against ArangoDB and page the whole result set
  slug: arangodb-run-aql-query
  url: https://artifacts.apis.io/arangodb/skills/arangodb-run-aql-query.md
- name: Index a collection for search and vector similarity
  slug: arangodb-search-and-vector-index
  url: https://artifacts.apis.io/arangodb/skills/arangodb-search-and-vector-index.md
- name: Create and update ArangoDB documents safely
  slug: arangodb-write-documents-safely
  url: https://artifacts.apis.io/arangodb/skills/arangodb-write-documents-safely.md
slug: arangodb
tags:
- Company
- Database
- Graph Database
- Multi-Model Database
- NoSQL
- Vector Search
- Knowledge Graph
- Developer Tools
- Cloud Infrastructure
- Artificial Intelligence
website: https://arango.ai/
---
