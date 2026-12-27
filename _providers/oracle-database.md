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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: quarter
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 148
  human_in_the_loop: 5
  name: Oracle Database Agentic Access
  operation_count: 407
  slug: oracle-database-agentic-access
  summary_line: 407 operations · 148 acting · 5 human-in-the-loop
api_count: 3
apis:
- description: MongoDB-compatible API for Oracle Database.
  name: Oracle Database API for MongoDB
  slug: oracle-database-api-for-mongodb
- description: Java Database Connectivity API for Oracle Database.
  name: Oracle Database JDBC
  slug: oracle-database-jdbc
- description: C/C++ API for Oracle Database access.
  name: Oracle Call Interface (OCI)
  slug: oracle-call-interface-oci
- description: RESTful services for Oracle SQL Developer.
  name: Oracle SQL Developer REST API
  slug: oracle-sql-developer-rest-api
- description: Kafka-compatible event streaming and message queuing built into Oracle Database.
  name: Oracle Transactional Event Queues (TxEventQ)
  slug: oracle-transactional-event-queues-txeventq
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: Oracle APEX workspace and application management
  name: Oracle Database APEX API
  phrasing_intents:
  - id: getAPEXWorkspaces
    intent: List all APEX workspaces
    question: Which Oracle APEX workspaces exist on my instance?
  - id: getAPEXWorkspace
    intent: Get one APEX workspace
    question: What are the details of a specific APEX workspace?
  - id: getAPEXApplications
    intent: List applications in an APEX workspace
    question: Which applications are in a given APEX workspace?
  - id: createOrUpdateAPEXApplication
    intent: Create or update an APEX application
    question: How do I create a new APEX application?
  - id: deleteAPEXApplication
    intent: Delete an APEX application
    question: How do I delete an APEX application?
  - id: getAPEXOverview
    intent: Get APEX instance overview statistics
    question: What are the overall APEX instance statistics?
  phrasing_ops: 6
  slug: oracle-database-apex-api
- baseURL_template: https://database.{region}.oraclecloud.com/20160918
  baseurl_source: spec_template
  description: Manage Oracle Autonomous Database instances
  name: Oracle Database Autonomous Databases API
  phrasing_intents:
  - id: listAutonomousDatabases
    intent: List autonomous databases
    question: Which autonomous databases exist in my compartment?
  - id: createAutonomousDatabase
    intent: Create an autonomous database
    question: How do I spin up a new autonomous database with a password and CPU count?
  - id: getAutonomousDatabase
    intent: Get an autonomous database
    question: What are the details of one autonomous database?
  - id: updateAutonomousDatabase
    intent: Scale or reconfigure an autonomous database
    question: How do I scale the CPU or storage of an existing autonomous database?
  - id: deleteAutonomousDatabase
    intent: Delete an autonomous database
    question: How do I permanently delete an autonomous database?
  - id: startAutonomousDatabase
    intent: Start a stopped autonomous database
    question: How do I start an autonomous database that was stopped?
  - id: stopAutonomousDatabase
    intent: Stop a running autonomous database
    question: How do I stop an autonomous database to save money?
  - id: restartAutonomousDatabase
    intent: Restart an autonomous database
    question: How do I restart an autonomous database after a configuration change?
  phrasing_ops: 11
  slug: oracle-database-autonomous-databases-api
- baseURL_template: https://database.{region}.oraclecloud.com/20160918
  baseurl_source: spec_template
  description: Manage database backups
  name: Oracle Database Backups API
  phrasing_intents:
  - id: listBackups
    intent: List database backups
    question: Which backups exist for my database?
  - id: createBackup
    intent: Create a database backup
    question: How do I back up an Oracle Database?
  - id: getBackup
    intent: Get a database backup
    question: What are the details of a specific backup?
  - id: deleteBackup
    intent: Delete a database backup
    question: How do I delete an old backup?
  phrasing_ops: 4
  slug: oracle-database-backups-api
- baseURL_template: https://{host}:{port}/ords/{schema}/soda/{version}
  baseurl_source: spec_template
  description: Bulk insert, delete, and update operations
  name: Oracle Database Bulk Operations API
  phrasing_intents:
  - id: bulkInsert
    intent: Insert many documents into a collection
    question: How do I bulk insert a batch of JSON documents into a SODA collection?
  - id: bulkDelete
    intent: Delete documents matching a query by example
    question: Can I delete all documents in a collection that match a query by example?
  - id: truncateCollection
    intent: Empty a collection of all its documents
    question: How do I clear every document out of a collection without dropping it?
  - id: bulkUpdate
    intent: Update documents matching a query by example
    question: Can I bulk update documents in a collection using JSON Patch operations?
  phrasing_ops: 4
  slug: oracle-database-bulk-operations-api
- baseURL_template: https://{host}:{port}/ords/{schema}/soda/{version}
  baseurl_source: spec_template
  description: Collection management operations (create, list, delete)
  name: Oracle Database Collections API
  phrasing_intents:
  - id: listCollections
    intent: List SODA document collections
    question: Which JSON document collections exist in my schema?
  - id: createCollection
    intent: Create a SODA document collection
    question: How do I create a new JSON document collection?
  - id: deleteCollection
    intent: Delete a SODA document collection
    question: How do I drop a collection and all its documents?
  phrasing_ops: 3
  slug: oracle-database-collections-api
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: Database tables, views, columns, indexes, and object metadata
  name: Oracle Database Data Dictionary API
  phrasing_intents:
  - id: getTables
    intent: List all database tables
    question: Which tables exist in my Oracle database?
  - id: getTable
    intent: Get a database table's metadata
    question: What are the details of a specific table?
  - id: getColumns
    intent: List all column metadata
    question: Which columns exist across all tables?
  - id: getColumn
    intent: Get metadata for one table column
    question: What data types, nullability and default values does a table column have?
  - id: getIndexes
    intent: List all database indexes
    question: Which indexes are defined on my database?
  - id: getIndex
    intent: Get metadata for one index
    question: Which column does a specific index on my table cover?
  - id: getFunctions
    intent: List all database functions
    question: Which functions are defined in the database?
  - id: getFunction
    intent: Get a function's metadata
    question: What are the details of a specific function?
  phrasing_ops: 28
  slug: oracle-database-data-dictionary-api
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: High-speed data and metadata export/import operations
  name: Oracle Database Data Pump API
  phrasing_intents:
  - id: createExportJob
    intent: Start a Data Pump export job
    question: How do I export selected schemas out of the database with Data Pump?
  - id: createImportJob
    intent: Start a Data Pump import job
    question: How do I load a dump file back into the database?
  - id: getDataPumpJobs
    intent: List all Data Pump jobs
    question: Which Data Pump jobs have run on the database?
  - id: getDataPumpJob
    intent: Get a Data Pump job
    question: What state is a specific Data Pump job in?
  - id: getDataPumpJobFile
    intent: Get a file from a Data Pump job
    question: Where do I read the log file a Data Pump job wrote?
  phrasing_ops: 5
  slug: oracle-database-data-pump-api
- baseURL_template: https://database.{region}.oraclecloud.com/20160918
  baseurl_source: spec_template
  description: Manage Oracle Database Home directories
  name: Oracle Database Homes API
  phrasing_intents:
  - id: listDbHomes
    intent: List database homes in a compartment
    question: Which database homes exist in my compartment?
  - id: createDbHome
    intent: Create a database home on a DB system
    question: How do I install a new Oracle Database home on a DB system?
  - id: getDbHome
    intent: Get a database home
    question: What version and status does a database home have?
  - id: deleteDbHome
    intent: Delete a database home
    question: How do I remove a database home from a DB system?
  phrasing_ops: 4
  slug: oracle-database-database-homes-api
- baseURL_template: https://database.{region}.oraclecloud.com/20160918
  baseurl_source: spec_template
  description: Manage databases within DB Systems
  name: Oracle Database Databases API
  phrasing_intents:
  - id: listDatabases
    intent: List databases in a compartment
    question: Which databases are running in my compartment?
  - id: createDatabase
    intent: Create a database in a DB home
    question: How do I create a new database in an existing DB home?
  - id: getDatabase
    intent: Get a database
    question: What are the details of a specific database?
  - id: updateDatabase
    intent: Update a database
    question: How do I change the backup settings of an existing database?
  - id: deleteDatabase
    intent: Delete a database
    question: How do I delete a database I no longer need?
  phrasing_ops: 5
  slug: oracle-database-databases-api
- baseURL_template: https://database.{region}.oraclecloud.com/20160918
  baseurl_source: spec_template
  description: Manage Oracle Database Cloud Service DB Systems
  name: Oracle Database DB Systems API
  phrasing_intents:
  - id: listDbSystems
    intent: List database systems in a compartment
    question: Which Oracle Database Systems are running in my compartment?
  - id: launchDbSystem
    intent: Launch a new database system
    question: How do I spin up a new Oracle Database System in a subnet?
  - id: getDbSystem
    intent: Get a database system
    question: What shape, subnet and CPU count does a particular DB System have?
  - id: updateDbSystem
    intent: Update a database system
    question: Can I resize the CPU cores or data storage of an existing DB System?
  - id: terminateDbSystem
    intent: Terminate a database system
    question: How do I shut down and delete a database system?
  phrasing_ops: 5
  slug: oracle-database-db-systems-api
- baseURL_template: https://{host}:{port}/ords/{schema}/soda/{version}
  baseurl_source: spec_template
  description: Document CRUD operations (get, insert, update, delete)
  name: Oracle Database Documents API
  phrasing_intents:
  - id: getCollection
    intent: List documents in a SODA collection
    question: How do I list all documents in a SODA collection?
  - id: insertDocument
    intent: Insert a document with a server-assigned key
    question: How do I insert a new document and get a server-generated key back?
  - id: putDocumentNoKey
    intent: Insert or replace a document with a client key
    question: How do I insert a document into a collection when I choose the key myself?
  - id: getDocument
    intent: Get a document by key
    question: How do I fetch one document from a collection by its key?
  - id: putDocument
    intent: Replace or insert a document by key
    question: How do I replace an existing document or insert a new one at a key I choose?
  - id: patchDocument
    intent: Patch a document with JSON Patch
    question: How do I update a document using JSON Patch operations?
  - id: deleteDocument
    intent: Delete a document by key
    question: How do I delete a single document from a collection?
  phrasing_ops: 7
  slug: oracle-database-documents-api
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: Core database instance status, version, and configuration services
  name: Oracle Database General API
  phrasing_intents:
  - id: getDatabaseStatus
    intent: Check the Oracle Database instance status
    question: Is the Oracle Database instance up and running?
  - id: getDatabaseVersion
    intent: Get the Oracle Database version
    question: Which version of Oracle Database is running?
  - id: getDatabaseComponents
    intent: List all installed database components
    question: Which database components are installed and what are their statuses?
  - id: getDatabaseParameters
    intent: List all database initialization parameters
    question: What are all the database initialization parameters and their values?
  - id: getDatabaseParameter
    intent: Get one database parameter's value
    question: What is the current value of a specific initialization parameter?
  - id: getDatabaseUsers
    intent: List all database users
    question: Who are the users in the Oracle Database?
  - id: getStorageBytes
    intent: Get total database storage usage in bytes
    question: How much storage is the database using in total?
  - id: getTablespaces
    intent: List storage for all tablespaces
    question: How much storage does each tablespace have?
  phrasing_ops: 31
  slug: oracle-database-general-api
- baseURL_template: https://{host}:{port}/ords/{schema}/soda/{version}
  baseurl_source: spec_template
  description: Collection index management
  name: Oracle Database Indexes API
  phrasing_intents:
  - id: createIndex
    intent: Create an index on a SODA collection
    question: How do I speed up text searches on a JSON collection?
  - id: dropIndex
    intent: Drop an index from a SODA collection
    question: How do I remove an index I no longer need?
  phrasing_ops: 2
  slug: oracle-database-indexes-api
- baseURL_template: https://{host}:{port}/ords/{schema}/soda/{version}
  baseurl_source: spec_template
  description: Collection metadata and catalog operations
  name: Oracle Database Metadata API
  phrasing_intents:
  - id: getCatalog
    intent: List SODA collections with metadata
    question: Which SODA collections exist in my schema with their metadata?
  - id: getCollectionSchema
    intent: Get a SODA collection's JSON schema
    question: What document structure does a SODA collection expect?
  - id: listCustomActions
    intent: List SODA custom actions
    question: What custom actions can I run on SODA collections?
  phrasing_ops: 3
  slug: oracle-database-metadata-api
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: Database session monitoring, locks, alerts, and wait metrics
  name: Oracle Database Monitoring API
  phrasing_intents:
  - id: getSessions
    intent: List active database sessions
    question: Which sessions are currently connected to my Oracle database?
  - id: getSession
    intent: Get a database session
    question: What are the details of one specific database session?
  - id: getSessionLocks
    intent: List all session locks
    question: Which sessions are currently holding locks on the database?
  - id: getBlockingLocks
    intent: List sessions holding blocking locks
    question: Which sessions are blocking other sessions by holding locks?
  - id: getWaitingLocks
    intent: List sessions waiting on locks
    question: Which sessions are waiting to acquire locks?
  - id: getAlerts
    intent: List database alerts
    question: What database alerts and notifications are currently raised?
  - id: getAlertSummaries
    intent: Summarize alerts by message level
    question: How many alerts are at each message level, like warning or critical?
  - id: getWaitClassMetrics
    intent: Get wait class performance metrics
    question: How long are sessions waiting on different wait classes?
  phrasing_ops: 25
  slug: oracle-database-monitoring-api
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: Open Service Broker API compliant service provisioning
  name: Oracle Database Open Service Broker API
  phrasing_intents:
  - id: getServiceCatalog
    intent: List the service catalog
    question: Which Oracle Database services are available to provision?
  - id: provisionServiceInstance
    intent: Provision a database service instance
    question: How do I provision a new Oracle Database service instance?
  - id: deprovisionServiceInstance
    intent: Deprovision a database service instance
    question: How do I deprovision an Oracle Database service instance?
  phrasing_ops: 3
  slug: oracle-database-open-service-broker-api
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: PDB snapshot carousel management
  name: Oracle Database PDB Snapshots API
  phrasing_intents:
  - id: getSnapshots
    intent: List all PDB snapshots
    question: Which snapshots exist of my pluggable database?
  - id: createSnapshot
    intent: Take a PDB snapshot now
    question: How do I capture the current state of my PDB as a snapshot?
  - id: configureAutoSnapshots
    intent: Configure automatic PDB snapshots
    question: How do I schedule automatic snapshots of my PDB?
  - id: getSnapshot
    intent: Get a PDB snapshot
    question: What are the details of a specific PDB snapshot?
  - id: createNamedSnapshot
    intent: Name a new PDB snapshot
    question: How do I create a snapshot and give it a name?
  - id: deleteSnapshot
    intent: Delete a PDB snapshot
    question: How do I delete an old PDB snapshot?
  - id: getSnapshotMode
    intent: Get PDB snapshot mode
    question: Is automatic snapshotting turned on for my PDB?
  phrasing_ops: 7
  slug: oracle-database-pdb-snapshots-api
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: SQL performance analysis, execution plans, and active session history
  name: Oracle Database Performance API
  phrasing_intents:
  - id: getSQLStatements
    intent: List all SQL statements in the shared pool
    question: Which SQL statements are currently in the shared pool?
  - id: getTopSQLStatements
    intent: List the top SQL by CPU usage
    question: Which SQL statements use the most CPU time?
  - id: getSQLStatementStats
    intent: Get performance statistics for one SQL statement
    question: What are the performance statistics for a specific SQL statement?
  - id: getSQLStatementText
    intent: Get the full text of a SQL statement
    question: What exactly does a given SQL statement look like?
  - id: getSQLExecutionPlan
    intent: Get the execution plan of a SQL statement
    question: What execution plan did Oracle pick for a SQL statement?
  - id: getSQLHistory
    intent: Get historical performance data for a SQL statement
    question: How has a SQL statement performed over time?
  - id: getActiveSessionsHistory
    intent: Get active session history (ASH) data
    question: Which sessions were active on the database recently?
  - id: getActiveSessionsHistoryWaits
    intent: Get wait event data from active session history
    question: What wait events are sessions waiting on in active session history?
  phrasing_ops: 15
  slug: oracle-database-performance-api
- baseURL_template: https://{host}:{port}/ords/{schema}/soda/{version}
  baseurl_source: spec_template
  description: Query by Example (QBE) and filter operations
  name: Oracle Database Queries API
  phrasing_intents:
  - id: queryCollection
    intent: Query a SODA collection with a filter
    question: How do I find documents in a SODA collection that match a filter?
  phrasing_ops: 1
  slug: oracle-database-queries-api
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: Knowledge graph management using W3C RDF, OWL, and SPARQL standards
  name: Oracle Database RDF Graph API
  phrasing_intents:
  - id: getRDFNetworks
    intent: List RDF semantic networks
    question: Which RDF semantic networks exist in my Oracle Database?
  - id: getRDFNetwork
    intent: Get RDF network details
    question: What owner and name does a given RDF network have?
  - id: createRDFNetwork
    intent: Create an RDF network
    question: How do I create a new RDF semantic network?
  - id: deleteDatabaseRdfNetworksByNetworkOwner},{networkName
    intent: Drop an RDF network
    question: How do I drop an RDF network from the database?
  - id: getRDFModels
    intent: List RDF models in a network
    question: Which RDF models are in a semantic network?
  - id: executeSPARQLQueryGET
    intent: Run a SPARQL query on an RDF model (GET)
    question: How do I run a SPARQL query against an RDF model with a GET request?
  - id: executeSPARQLQueryPOST
    intent: Run a SPARQL query on an RDF model (POST)
    question: How do I run a long SPARQL query against an RDF model with a POST request?
  - id: getDatabaseRdfNetworksByNetworkOwner},{networkNameModelsByModelName
    intent: Get RDF model metadata
    question: What metadata does a specific RDF model have?
  phrasing_ops: 25
  slug: oracle-database-rdf-graph-api
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: Custom REST API module, handler, and OAuth management
  name: Oracle Database REST Services API
  phrasing_intents:
  - id: getRESTModules
    intent: List custom REST API modules
    question: Which custom REST modules have I built for ORDS?
  - id: createRESTModule
    intent: Create a custom REST module
    question: How do I create a new REST module with its own URI prefix?
  - id: updateRESTModule
    intent: Update a custom REST module
    question: Can I rename an existing REST module or change its URI prefix?
  - id: getRESTHandlers
    intent: List REST API handlers
    question: Which handlers exist for my REST modules?
  - id: createRESTHandler
    intent: Create a REST API handler
    question: How do I create a handler that runs a stored procedure or view?
  - id: deleteRESTHandler
    intent: Delete a REST handler
    question: Can I remove a handler I no longer need?
  - id: getOAuthClients
    intent: List registered OAuth clients
    question: Which OAuth clients are registered for REST API access?
  - id: createOAuthClient
    intent: Register an OAuth client
    question: How do I register a new OAuth client for REST API authentication?
  phrasing_ops: 15
  slug: oracle-database-rest-services-api
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: Oracle Scheduler job management
  name: Oracle Database Scheduler API
  phrasing_intents:
  - id: getSchedulerJobs
    intent: List all database scheduler jobs
    question: Which jobs are scheduled in the database?
  - id: getSchedulerJob
    intent: Get a database scheduler job
    question: What are the details of one scheduled job?
  phrasing_ops: 2
  slug: oracle-database-scheduler-api
- description: 'ORDS Database API services for loading, manipulating and analyzing data: data load jobs, cloud storage links, credentials and table surveys.'
  name: Oracle Database Data Tools API
  phrasing_intents:
  - id: createDataLoadJobs
    intent: Create a data load job
    question: How do I schedule a data load job to import data?
  - id: getDataLoadJobs
    intent: List data load jobs
    question: Which data load jobs have been run on my database?
  - id: getDataLoadJob
    intent: Get a data load job
    question: What are the details of one data load job?
  - id: deleteDataLoadJob
    intent: Delete a data load job
    question: How do I remove a data load job I no longer need?
  - id: getDataLoadJobProgress
    intent: Get progress of a data load job
    question: How far along is a particular data load job?
  - id: createDataToolsJobs
    intent: Create a Data Tools job
    question: How do I create a scheduled Data Tools job?
  - id: getDataToolsJobs
    intent: List Data Tools jobs
    question: What Data Tools jobs are scheduled on my database?
  - id: runDataToolsJobs
    intent: Run a Data Tools job now
    question: How do I trigger a Data Tools job immediately instead of waiting for its schedule?
  phrasing_ops: 36
  slug: oracle-database-data-tools-api
- description: 'ORDS Database API services for the Oracle Database installation: Oracle Homes, databases in a home, DBCA jobs and DBCA templates. Available on Unix-based operating systems only.'
  name: Oracle Database Environment API
  phrasing_intents:
  - id: getEnvironmentDatabases
    intent: List databases in the default Oracle Home
    question: Which databases are defined in the default Oracle Home on the same host as ORDS?
  - id: postEnvironmentDatabases
    intent: Create a database in the default Oracle Home
    question: How do I create a new database in the default Oracle Home?
  - id: getEnvironmentDatabasesByDatabaseName
    intent: Get a database in the default Oracle Home
    question: What are the details of one database in the default Oracle Home?
  - id: getEnvironmentDbcaJobs
    intent: List DBCA jobs in the default Oracle Home
    question: Which Database Configuration Assistant jobs have been created in the default Oracle Home?
  - id: postEnvironmentDbcaJobs
    intent: Submit a DBCA job to create or delete a database
    question: How do I create a new database through the Database Configuration Assistant with ORDS?
  - id: getEnvironmentDbcaJobsByJobId
    intent: Get a DBCA job in the default Oracle Home
    question: What is the status of a DBCA job in the default Oracle Home?
  - id: deleteEnvironmentDbcaJobsByJobId
    intent: Delete a DBCA job in the default Oracle Home
    question: How do I cancel a DBCA job in the default Oracle Home?
  - id: getEnvironmentDbcaJobsByJobIdLog
    intent: Get the DBCA log of a job in the default Oracle Home
    question: Where can I read the Database Configuration Assistant log for a job in the default Oracle Home?
  phrasing_ops: 21
  slug: oracle-database-environment-api
- description: Services related to Oracle APEX. The product must be installed in the Oracle database that ORDS is configured to use.
  name: Oracle Database Oracle APEX API
  phrasing_intents:
  - id: getApexStatisticsApplicationByApplicationId
    intent: Get statistics for one APEX application
    question: How much usage has a particular APEX application had?
  - id: getApexStatisticsInstance
    intent: Get statistics for the whole APEX instance
    question: What is the overall usage of the APEX instance?
  - id: getApexStatisticsWorkspaceByWorkspaceName
    intent: Get statistics for one APEX workspace
    question: How is a single workspace performing in APEX?
  - id: getApexWorkspacesByWorkspaceNameDatasets
    intent: List datasets in a workspace
    question: What datasets exist in a given workspace?
  - id: getApexWorkspacesByWorkspaceNameDatasetsByDatasetName
    intent: Get one APEX dataset
    question: What are the details of a specific dataset in a workspace?
  - id: getApexApplicationsByApplicationId
    intent: Get or export an APEX application
    question: How do I export an APEX application with its source?
  - id: postApexApplicationsByApplicationId
    intent: Export selected components of an APEX app
    question: How do I export only certain components of an APEX application?
  phrasing_ops: 7
  slug: oracle-database-oracle-apex-api
- description: Services related to Oracle Transactional Event Queues.
  name: Oracle Database Oracle Transactional Event Queues API
  phrasing_intents:
  - id: getDatabaseTxeventqTopics
    intent: List transactional event queue topics
    question: Which transactional event queue topics exist in my schema?
  - id: postDatabaseTxeventqTopicsByTopicName
    intent: Produce a message to an event queue topic
    question: How do I publish a message to a transactional event queue topic?
  - id: getDatabaseTxeventqTopicsByTopicName
    intent: Describe a transactional event queue topic
    question: What is the description of a specific transactional event queue topic?
  - id: getDatabaseTxeventqClustersByClusterIdConsumerGroups
    intent: List consumer groups in a cluster
    question: Which consumer groups exist in a given transactional event queue cluster?
  - id: postDatabaseTxeventqClustersByClusterIdConsumerGroupsByConsumerGroupId
    intent: Create a consumer group
    question: How do I create a new consumer group in a cluster?
  - id: getDatabaseTxeventqClustersByClusterIdConsumerGroupsByConsumerGroupId
    intent: Get a consumer group
    question: What are the details of one consumer group in a cluster?
  - id: deleteDatabaseTxeventqClustersByClusterIdConsumerGroupsByConsumerGroupId
    intent: Delete a consumer group
    question: How do I delete a consumer group from a cluster?
  - id: getDatabaseTxeventqClustersByClusterIdConsumerGroupsByConsumerGroupIdLagSummary
    intent: Get consumer group lag summary
    question: What is the maximum and total lag for a consumer group?
  phrasing_ops: 28
  slug: oracle-database-oracle-transactional-event-queues-api
- description: Custom Oracle REST Data Services built with SQL & PL/SQL.
  name: Oracle Database ORDS REST Services API
  phrasing_intents:
  - id: ordsPropertiesKeyGet
    intent: Get a database-wide ORDS property value
    question: What is the current value of a database-wide ORDS property?
  - id: ordsPropertiesSchemaKeyGet
    intent: Get an ORDS property value for a schema
    question: How do I read an ORDS property value that is scoped to one REST-enabled schema?
  - id: ordsPropertiesSchemaKeyPut
    intent: Set an ORDS property value for a schema
    question: How do I set a property value for a single REST-enabled schema?
  - id: ordsPropertiesSchemaKeyDelete
    intent: Unset an ORDS property value for a schema
    question: How do I remove a property value that is scoped to one schema?
  - id: getOrdsRestModulesById
    intent: Get a REST module
    question: What does a particular REST module contain?
  - id: getOrdsRestModulesByIdSource
    intent: Export a REST module's source code
    question: Can I export the source code of a REST module?
  - id: getOrdsRestTemplates
    intent: List REST module templates
    question: What REST module templates are available?
  - id: postOrdsRestTemplates
    intent: Create a REST module template
    question: How do I create a new REST module template?
  phrasing_ops: 46
  slug: oracle-database-ords-rest-services-api
- description: Services related to managing pluggable databases in an Oracle multitenant database instance.
  name: Oracle Database Pluggable Database Lifecycle Management API
  phrasing_intents:
  - id: getDatabasePdbSnapshots
    intent: List snapshots of all PDBs
    question: What snapshots exist across every pluggable database in my container database?
  - id: getDatabasePdbSnapshotsByPdbName
    intent: List snapshots of one PDB
    question: When were snapshots taken of a particular pluggable database?
  - id: getDatabasePdbSnapshotsByPdbNameBySnapshotName
    intent: Get one PDB snapshot
    question: Can I fetch a specific snapshot of a pluggable database by name?
  phrasing_ops: 3
  slug: oracle-database-pluggable-database-lifecycle-management-api
- description: The operations from the Vector Database/Inference Operations category.
  name: Oracle Database Vector Database/Inference Operations API
  phrasing_intents:
  - id: generate_embedding
    intent: Generate vector embeddings for text
    question: How do I turn a search phrase into vector embeddings?
  - id: rerank
    intent: Rerank documents by query relevance
    question: How do I rank a list of documents by how well they answer a question?
  phrasing_ops: 2
  slug: oracle-database-vector-database-inference-operations-api
- description: The operations from the Vector Database/Models category.
  name: Oracle Database Vector Database/Models API
  phrasing_intents:
  - id: list_models
    intent: List ONNX models in the vector database
    question: Which ONNX models are hosted in the vector database?
  - id: load_model
    intent: Load an ONNX model into the vector database
    question: How do I load a new ONNX model into the vector database?
  - id: describe_model
    intent: Describe an ONNX model in the vector database
    question: What are the details of a specific ONNX model in the database?
  - id: drop_model
    intent: Delete an ONNX model from the vector database
    question: How do I delete an ONNX model from the vector database?
  phrasing_ops: 4
  slug: oracle-database-vector-database-models-api
- description: The operations from the Vector Database/Summary category.
  name: Oracle Database Vector Database/Summary API
  phrasing_intents:
  - id: describe_vector_database
    intent: Summarize vector database objects in a schema
    question: What vector database objects exist in my schema?
  phrasing_ops: 1
  slug: oracle-database-vector-database-summary-api
- description: The operations from the Vector Database/Vector Indexes category.
  name: Oracle Database Vector Database/Vector Indexes API
  phrasing_intents:
  - id: create_index
    intent: Create a vector index on a table
    question: How do I create an IVF or HNSW vector index on a table?
  - id: list_index_jobs
    intent: List scheduled vector index jobs
    question: Which vector index jobs are scheduled to run?
  - id: describe_index_job
    intent: Describe a scheduled vector index job
    question: What are the details of a scheduled vector index job?
  - id: get_index_job_log
    intent: Get logs for a scheduled vector index job
    question: Where can I see the log output of a vector index job?
  - id: rebuild_index
    intent: Rebuild a vector index
    question: How do I rebuild an existing IVF or HNSW vector index?
  - id: describe_index
    intent: Check the status of a vector index
    question: Is the vector index on my table built yet?
  - id: drop_index
    intent: Drop a vector index
    question: How do I drop a vector index from a table?
  phrasing_ops: 7
  slug: oracle-database-vector-database-vector-indexes-api
- description: The operations from the Vector Database/Vector Operations category.
  name: Oracle Database Vector Database/Vector Operations API
  phrasing_intents:
  - id: upsert_vectors
    intent: Insert or update vectors in a vector table
    question: How do I add new vectors to a vector table?
  - id: list_vectors
    intent: Look up vectors in a vector table
    question: How do I fetch specific vectors from a vector table by ID?
  - id: delete_vectors
    intent: Delete vectors from a vector table
    question: How do I remove vectors from a vector table by ID?
  - id: load_vectors
    intent: Load a CSV dataset into a vector table
    question: How do I load a CSV file into a vector table?
  - id: list_vector_load_jobs
    intent: List scheduled vector load jobs
    question: Which jobs are scheduled to load data into my vector tables?
  - id: describe_vector_load_job
    intent: Get details of a vector load job
    question: How do I see the details of one scheduled load job?
  - id: get_vector_load_job_log
    intent: Get the log of a vector load job
    question: How do I read the log of a scheduled vector load job?
  phrasing_ops: 7
  slug: oracle-database-vector-database-vector-operations-api
- description: The operations from the Vector Database/Vector Search category.
  name: Oracle Database Vector Database/Vector Search API
  phrasing_intents:
  - id: query_vectors
    intent: Find similar vectors in a vector table
    question: How do I find the most similar vectors to a text query in a vector table?
  phrasing_ops: 1
  slug: oracle-database-vector-database-vector-search-api
- description: The operations from the Vector Database/Vector Tables category.
  name: Oracle Database Vector Database/Vector Tables API
  phrasing_intents:
  - id: list_vector_tables
    intent: List vector tables
    question: Which vector tables exist in my vector database?
  - id: create_vector_table
    intent: Create a vector table
    question: How do I create a vector table for storing embeddings?
  - id: describe_vector_table
    intent: Describe a vector table
    question: What metadata does a particular vector table have?
  - id: drop_vector_table
    intent: Delete a vector table
    question: How do I drop a vector table I no longer need?
  - id: update_vector_table_annotation
    intent: Update a vector table's description and annotations
    question: Can I change the description and annotations on an existing vector table?
  phrasing_ops: 5
  slug: oracle-database-vector-database-vector-tables-api
- baseURL_template: https://database.{region}.oraclecloud.com/20160918
  baseurl_source: spec_template
  description: Manage Data Guard associations for high availability
  name: Oracle Database Data Guard API
  phrasing_intents:
  - id: listDataGuardAssociations
    intent: List Data Guard associations for a database
    question: Which databases are in Data Guard associations with my primary?
  - id: getDatabaseDataguardDatabasesByDatabase
    intent: Get the broker configuration database
    question: What does the Data Guard broker currently see as the configuration database?
  - id: updateDataGuardDatabase
    intent: Convert, enable or disable a Data Guard database
    question: Can I convert a database to a primary or standby in Data Guard?
  - id: removeDataGuardDatabase
    intent: Remove a database from Data Guard
    question: How do I remove a database from the Data Guard broker configuration?
  - id: getDatabaseDataguardConfigurationProperties
    intent: Get all Data Guard broker properties
    question: What are all the current broker configuration properties?
  - id: getDatabaseDataguardConfigurationPropertiesByProperty
    intent: Get one Data Guard broker property
    question: What is the current value of a single broker configuration property?
  - id: putDatabaseDataguardConfigurationPropertiesByProperty
    intent: Alter a Data Guard broker property
    question: Can I change a single broker configuration property?
  - id: getDatabaseDataguardDatabasesByDatabaseInstances
    intent: List Data Guard broker database instances
    question: Which database instances does the Data Guard broker know about?
  phrasing_ops: 18
  slug: oracle-database-data-guard-api
- baseURL_template: https://database.{region}.oraclecloud.com/20160918
  baseurl_source: spec_template
  description: Manage pluggable databases in multitenant architecture
  name: Oracle Database Pluggable Databases API
  phrasing_intents:
  - id: listPluggableDatabases
    intent: List pluggable databases
    question: Which pluggable databases are in my container database?
  - id: createPluggableDatabase
    intent: Create a pluggable database
    question: How do I create a new pluggable database in a container database?
  - id: getPluggableDatabase
    intent: Get a pluggable database
    question: What are the details of a specific pluggable database?
  - id: updatePluggableDatabase
    intent: Update a pluggable database
    question: How do I change the tags on an existing pluggable database?
  - id: deletePluggableDatabase
    intent: Delete a pluggable database
    question: How do I drop a pluggable database I no longer need?
  - id: getPDBs
    intent: List all pluggable databases in a container
    question: What pluggable databases exist in my container database?
  - id: createPDB
    intent: Create a pluggable database by name
    question: How do I add a new PDB with its own admin user to the container?
  - id: getPDB
    intent: Look up a pluggable database by name
    question: Can I fetch a single PDB using just its name?
  phrasing_ops: 10
  slug: oracle-database-pluggable-databases-api
artifact_total: 276
asyncapis:
- description: Oracle Transactional Event Queues provide Kafka-compatible event streaming and message queuing capabilities built into Oracle Database. TxEventQ enables event-driven architectures with transactional g
  name: Oracle Transactional Event Queues (TxEventQ) API
  slug: oracle-database-txeventq-asyncapi
collections:
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX API
  slug: postman-oracle-database-apex-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Autonomous Databases API
  slug: postman-oracle-database-autonomous-databases-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Backups API
  slug: postman-oracle-database-backups-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Bulk Operations API
  slug: postman-oracle-database-bulk-operations-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Collections API
  slug: postman-oracle-database-collections-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Data Dictionary API
  slug: postman-oracle-database-data-dictionary-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Data Guard API
  slug: postman-oracle-database-data-guard-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Data Pump API
  slug: postman-oracle-database-data-pump-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Database Homes API
  slug: postman-oracle-database-database-homes-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Databases API
  slug: postman-oracle-database-databases-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX DB Systems API
  slug: postman-oracle-database-db-systems-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Documents API
  slug: postman-oracle-database-documents-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX General API
  slug: postman-oracle-database-general-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Indexes API
  slug: postman-oracle-database-indexes-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Metadata API
  slug: postman-oracle-database-metadata-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Monitoring API
  slug: postman-oracle-database-monitoring-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Open Service Broker API
  slug: postman-oracle-database-open-service-broker-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX PDB Snapshots API
  slug: postman-oracle-database-pdb-snapshots-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Performance API
  slug: postman-oracle-database-performance-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Pluggable Databases API
  slug: postman-oracle-database-pluggable-databases-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Queries API
  slug: postman-oracle-database-queries-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX RDF Graph API
  slug: postman-oracle-database-rdf-graph-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX REST Services API
  slug: postman-oracle-database-rest-services-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Scheduler API
  slug: postman-oracle-database-scheduler-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX API
  slug: open-oracle-database-apex-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Autonomous Databases API
  slug: open-oracle-database-autonomous-databases-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Backups API
  slug: open-oracle-database-backups-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Bulk Operations API
  slug: open-oracle-database-bulk-operations-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Collections API
  slug: open-oracle-database-collections-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Data Dictionary API
  slug: open-oracle-database-data-dictionary-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Data Guard API
  slug: open-oracle-database-data-guard-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Data Pump API
  slug: open-oracle-database-data-pump-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Database Homes API
  slug: open-oracle-database-database-homes-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Databases API
  slug: open-oracle-database-databases-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX DB Systems API
  slug: open-oracle-database-db-systems-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Documents API
  slug: open-oracle-database-documents-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX General API
  slug: open-oracle-database-general-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Indexes API
  slug: open-oracle-database-indexes-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Metadata API
  slug: open-oracle-database-metadata-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Monitoring API
  slug: open-oracle-database-monitoring-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database API
  slug: open-oracle-database-oci
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Open Service Broker API
  slug: open-oracle-database-open-service-broker-api
- collection_type: open
  name: Oracle Database Oracle REST Data Services (ORDS) API
  slug: open-oracle-database-ords
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX PDB Snapshots API
  slug: open-oracle-database-pdb-snapshots-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Performance API
  slug: open-oracle-database-performance-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Pluggable Databases API
  slug: open-oracle-database-pluggable-databases-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Queries API
  slug: open-oracle-database-queries-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX RDF Graph API
  slug: open-oracle-database-rdf-graph-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX REST Services API
  slug: open-oracle-database-rest-services-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Scheduler API
  slug: open-oracle-database-scheduler-api
- collection_type: open
  name: Oracle Database Oracle SODA (Simple Oracle Document Access) REST API
  slug: open-oracle-database-soda
common:
- group: design
  href: https://artifacts.apis.io/oracle-database/rules/oracle-database-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-database-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-database/rules/oracle-database-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-database-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-database/rules/oracle-database-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-database-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-database/vocabulary/oracle-database-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oracle-database-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/oracle-database/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oracle-database/data-model/oracle-database-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oracle-database-data-model.yml
- group: build
  href: https://artifacts.apis.io/oracle-database/cli/oracle-database-cli.yml
  title: ''
  type: CLI
  url: cli/oracle-database-cli.yml
- group: design
  href: https://artifacts.apis.io/oracle-database/conventions/oracle-database-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/oracle-database-conventions.yml
- group: design
  href: https://artifacts.apis.io/oracle-database/conventions/oracle-database-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oracle-database-conventions.yml
- group: auth
  href: https://artifacts.apis.io/oracle-database/security/oracle-database-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oracle-database-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/oracle-database/lifecycle/oracle-database-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oracle-database-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oracle-database/errors/oracle-database-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oracle-database-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oracle-database/conformance/oracle-database-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oracle-database-conformance.yml
- group: build
  href: https://artifacts.apis.io/oracle-database/mcp/oracle-database-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/oracle-database-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/oracle-database/mcp/oracle-database-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oracle-database-mcp.yml
- group: other
  href: https://artifacts.apis.io/oracle-database/hosts/oracle-database-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oracle-database-hosts.yml
- group: build
  href: https://artifacts.apis.io/oracle-database/integrations/oracle-database-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/oracle-database-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/oracle-database/vendors/oracle-database-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oracle-database-vendors.yml
- group: build
  href: https://artifacts.apis.io/oracle-database/packages/oracle-database-packages.yml
  title: ''
  type: Packages
  url: packages/oracle-database-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.oracle.com/security/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.oracle.com/mysql/roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oracle.com/cloud/pricing/
- group: start
  title: ''
  type: Login
  url: https://www.oracle.com/human-capital-management/taleo/signin/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.oracle.com/health/whats-new/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.oracle.com/iaas/Content/General/Reference/docconventions.htm
- group: commercial
  href: https://artifacts.apis.io/oracle-database/plans/oracle-database-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oracle-database-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oracle-database/rate-limits/oracle-database-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oracle-database-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-database/finops/oracle-database-finops.yml
  title: ''
  type: FinOps
  url: finops/oracle-database-finops.yml
- group: other
  href: https://artifacts.apis.io/oracle-database/capabilities/oracle-database-capability-edges.yml
  title: Oracle Database Business Capability Map
  type: CapabilityMap
  url: capabilities/oracle-database-capability-edges.yml
- group: other
  title: Oracle
  type: ParentCompany
  url: https://apis.io/providers/oracle/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/oracle-database/overview
- group: agent
  href: https://artifacts.apis.io/oracle-database/agentic-access/oracle-database-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oracle-database-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oracle-database/security/oracle-database-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oracle-database-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oracle-database/authentication/oracle-database-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oracle-database-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/oracleautonomousdatabase
- group: start
  title: ''
  type: Portal
  url: https://www.oracle.com/database/technologies/application-development.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/en/database/oracle/oracle-database/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.oracle.com/database/free/get-started/
- group: operate
  title: ''
  type: Support
  url: https://www.oracle.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://ocistatus.oraclecloud.com/
- group: company
  title: ''
  type: Blog
  url: https://blogs.oracle.com/database/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/
- group: company
  title: ''
  type: Website
  url: https://www.oracle.com/database/
- group: start
  title: ''
  type: Console
  url: https://cloud.oracle.com/
- group: start
  title: ''
  type: Signup
  url: https://signup.cloud.oracle.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle
- group: operate
  title: ''
  type: Community
  url: https://forums.oracle.com/ords/apexds/domain/dev-community
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/oracle
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/Oracle
- group: commercial
  href: https://artifacts.apis.io/oracle-database/terms/oracle-database-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oracle-database-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oracle-database/privacy/oracle-database-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oracle-database-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oracle-database/eligibility/oracle-database-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oracle-database-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oracle-database/ai-preferences/oracle-database-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oracle-database-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-database/data-license/oracle-database-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oracle-database-data-license.yml
created: '2024-01-20'
description: APIs and interfaces for Oracle Database management, querying, and administration.
finops:
- has_sources: true
  method: generated
  name: Oracle Database Finops
  primary_unit: ''
  service_category: Database
  slug: oracle-database-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oracle-database.png
json_schemas:
- name: ActiveSessionHistoryList
  property_count: 1
  slug: oracle-database-activesessionhistorylist
- name: ActiveSessionWaitList
  property_count: 1
  slug: oracle-database-activesessionwaitlist
- name: AddDataGuardDatabaseRequest
  property_count: 2
  slug: oracle-database-adddataguarddatabaserequest
- name: AlertList
  property_count: 1
  slug: oracle-database-alertlist
- name: AlertSummaryList
  property_count: 1
  slug: oracle-database-alertsummarylist
- name: APEXApplicationList
  property_count: 1
  slug: oracle-database-apexapplicationlist
- name: APEXApplicationRequest
  property_count: 2
  slug: oracle-database-apexapplicationrequest
- name: APEXApplicationsItem
  property_count: 11
  slug: oracle-database-apexapplications-item
- name: APEXDatasets
  property_count: 6
  slug: oracle-database-apexdatasets
- name: APEXOverview
  property_count: 3
  slug: oracle-database-apexoverview
- name: APEXUsageStatistics
  property_count: 6
  slug: oracle-database-apexusage-statistics
- name: APEXWorkspace
  property_count: 3
  slug: oracle-database-apexworkspace
- name: APEXWorkspaceList
  property_count: 1
  slug: oracle-database-apexworkspacelist
- name: Oracle Autonomous Database
  property_count: 27
  slug: oracle-database-autonomous-database
- name: AutonomousDatabase
  property_count: 20
  slug: oracle-database-autonomousdatabase
- name: AutonomousDatabaseBackup
  property_count: 9
  slug: oracle-database-autonomousdatabasebackup
- name: AutonomousDatabaseBackupSummary
  property_count: 7
  slug: oracle-database-autonomousdatabasebackupsummary
- name: AutonomousDatabaseSummary
  property_count: 10
  slug: oracle-database-autonomousdatabasesummary
- name: AutoRESTRequest
  property_count: 4
  slug: oracle-database-autorestrequest
- name: AutoSnapshotConfig
  property_count: 3
  slug: oracle-database-autosnapshotconfig
- name: Backup
  property_count: 8
  slug: oracle-database-backup
- name: BackupSummary
  property_count: 6
  slug: oracle-database-backupsummary
- name: BulkDeleteResponse
  property_count: 2
  slug: oracle-database-bulkdeleteresponse
- name: BulkInsertResponse
  property_count: 2
  slug: oracle-database-bulkinsertresponse
- name: BulkUpdateRequest
  property_count: 1
  slug: oracle-database-bulkupdaterequest
- name: BulkUpdateResponse
  property_count: 2
  slug: oracle-database-bulkupdateresponse
- name: CatalogResponse
  property_count: 2
  slug: oracle-database-catalogresponse
- name: cloud-storage-links
  property_count: 1
  slug: oracle-database-cloud-storage-links
- name: Oracle SODA Collection
  property_count: 3
  slug: oracle-database-collection
- name: CollectionList
  property_count: 2
  slug: oracle-database-collectionlist
- name: CollectionMetadata
  property_count: 5
  slug: oracle-database-collectionmetadata
- name: CollectionSchema
  property_count: 4
  slug: oracle-database-collectionschema
- name: ColumnList
  property_count: 1
  slug: oracle-database-columnlist
- name: ColumnMetadata
  property_count: 7
  slug: oracle-database-columnmetadata
- name: ComponentList
  property_count: 1
  slug: oracle-database-componentlist
- name: CreateAutonomousDatabaseBackupDetails
  property_count: 4
  slug: oracle-database-createautonomousdatabasebackupdetails
- name: CreateAutonomousDatabaseDetails
  property_count: 13
  slug: oracle-database-createautonomousdatabasedetails
- name: CreateBackupDetails
  property_count: 2
  slug: oracle-database-createbackupdetails
- name: CreateDatabaseDetails
  property_count: 6
  slug: oracle-database-createdatabasedetails
- name: CreateDataGuardConfigRequest
  property_count: 2
  slug: oracle-database-createdataguardconfigrequest
- name: CreateDbHomeDetails
  property_count: 3
  slug: oracle-database-createdbhomedetails
- name: CreateOAuthClientRequest
  property_count: 4
  slug: oracle-database-createoauthclientrequest
- name: CreatePDBRequest
  property_count: 5
  slug: oracle-database-createpdbrequest
- name: CreatePluggableDatabaseDetails
  property_count: 5
  slug: oracle-database-createpluggabledatabasedetails
- name: CreatePrivilegeRequest
  property_count: 4
  slug: oracle-database-createprivilegerequest
- name: CreateRESTHandlerRequest
  property_count: 3
  slug: oracle-database-createresthandlerrequest
- name: CreateRESTModuleRequest
  property_count: 4
  slug: oracle-database-createrestmodulerequest
- name: CreateRoleRequest
  property_count: 2
  slug: oracle-database-createrolerequest
- name: DatabasePluggableSnapshotWithFileItem
  property_count: 11
  slug: oracle-database-database-pluggable-snapshot-with-file-item
- name: DatabasePluggableSnapshots
  property_count: 6
  slug: oracle-database-database-pluggable-snapshots
- name: Database
  property_count: 11
  slug: oracle-database-database
- name: DatabaseLink
  property_count: 5
  slug: oracle-database-databaselink
- name: DatabaseLinkList
  property_count: 1
  slug: oracle-database-databaselinklist
- name: DatabaseParameter
  property_count: 7
  slug: oracle-database-databaseparameter
- name: DatabaseStatus
  property_count: 5
  slug: oracle-database-databasestatus
- name: DatabaseSummary
  property_count: 6
  slug: oracle-database-databasesummary
- name: DatabaseVersion
  property_count: 3
  slug: oracle-database-databaseversion
- name: DatafileList
  property_count: 1
  slug: oracle-database-datafilelist
- name: DataGuardAssociationSummary
  property_count: 11
  slug: oracle-database-dataguardassociationsummary
- name: DataGuardConfiguration
  property_count: 4
  slug: oracle-database-dataguardconfiguration
- name: DataGuardDatabase
  property_count: 5
  slug: oracle-database-dataguarddatabase
- name: DataGuardDatabaseList
  property_count: 1
  slug: oracle-database-dataguarddatabaselist
- name: DataPumpExportRequest
  property_count: 6
  slug: oracle-database-datapumpexportrequest
- name: DataPumpImportRequest
  property_count: 5
  slug: oracle-database-datapumpimportrequest
- name: DataPumpJob
  property_count: 7
  slug: oracle-database-datapumpjob
- name: DataPumpJobList
  property_count: 1
  slug: oracle-database-datapumpjoblist
- name: DatasetItem
  property_count: 10
  slug: oracle-database-dataset-item
- name: DbHome
  property_count: 7
  slug: oracle-database-dbhome
- name: DbHomeSummary
  property_count: 5
  slug: oracle-database-dbhomesummary
- name: DbSystem
  property_count: 18
  slug: oracle-database-dbsystem
- name: DbSystemSummary
  property_count: 8
  slug: oracle-database-dbsystemsummary
- name: Document
  property_count: 7
  slug: oracle-database-document
- name: Oracle SODA Document
  property_count: 7
  slug: oracle-database-document
- name: DocumentList
  property_count: 7
  slug: oracle-database-documentlist
- name: DocumentMetadata
  property_count: 4
  slug: oracle-database-documentmetadata
- name: EnvironmentDatabasesItem
  property_count: 3
  slug: oracle-database-environment-databases-item
- name: EnvironmentDatabases
  property_count: 6
  slug: oracle-database-environment-databases
- name: EnvironmentDbcaJobsItem
  property_count: 8
  slug: oracle-database-environment-dbca-jobs-item
- name: EnvironmentDbcaJobs
  property_count: 6
  slug: oracle-database-environment-dbca-jobs
- name: EnvironmentDbcaTemplates
  property_count: 2
  slug: oracle-database-environment-dbca-templates
- name: EnvironmentHomes
  property_count: 6
  slug: oracle-database-environment-homes
- name: Error
  property_count: 2
  slug: oracle-database-error
- name: Oracle Transactional Event Queue Message
  property_count: 8
  slug: oracle-database-event-message
- name: ExecutionPlan
  property_count: 3
  slug: oracle-database-executionplan
- name: FeatureUsageList
  property_count: 1
  slug: oracle-database-featureusagelist
- name: ForeignKeyList
  property_count: 1
  slug: oracle-database-foreignkeylist
- name: FunctionList
  property_count: 1
  slug: oracle-database-functionlist
- name: FunctionMetadata
  property_count: 5
  slug: oracle-database-functionmetadata
- name: GenerateAutonomousDatabaseWalletDetails
  property_count: 2
  slug: oracle-database-generateautonomousdatabasewalletdetails
- name: IndexList
  property_count: 1
  slug: oracle-database-indexlist
- name: IndexMetadata
  property_count: 6
  slug: oracle-database-indexmetadata
- name: IndexSpecification
  property_count: 6
  slug: oracle-database-indexspecification
- name: InsertResponse
  property_count: 2
  slug: oracle-database-insertresponse
- name: ItemsCollection
  property_count: 6
  slug: oracle-database-items-collection
- name: JsonPatchOperation
  property_count: 4
  slug: oracle-database-jsonpatchoperation
- name: LaunchDbSystemDetails
  property_count: 14
  slug: oracle-database-launchdbsystemdetails
- name: Link
  property_count: 2
  slug: oracle-database-link
- name: live-table-feeds
  property_count: 1
  slug: oracle-database-live-table-feeds
- name: ModelItem
  property_count: 5
  slug: oracle-database-model-item
- name: ModelsCollection
  property_count: 6
  slug: oracle-database-models-collection
- name: OAuthClientList
  property_count: 1
  slug: oracle-database-oauthclientlist
- name: ORDSPropertyList
  property_count: 1
  slug: oracle-database-ordspropertylist
- name: ORDSPropertyValue
  property_count: 1
  slug: oracle-database-ordspropertyvalue
- name: PaginatedResponse
  property_count: 6
  slug: oracle-database-paginatedresponse
- name: ParameterList
  property_count: 1
  slug: oracle-database-parameterlist
- name: PDB
  property_count: 6
  slug: oracle-database-pdb
- name: PDBList
  property_count: 1
  slug: oracle-database-pdblist
- name: Oracle Pluggable Database
  property_count: 14
  slug: oracle-database-pluggable-database
- name: PluggableDatabase
  property_count: 8
  slug: oracle-database-pluggabledatabase
- name: PluggableDatabaseSummary
  property_count: 6
  slug: oracle-database-pluggabledatabasesummary
- name: ProvisionRequest
  property_count: 3
  slug: oracle-database-provisionrequest
- name: QBEFilter
  property_count: 0
  slug: oracle-database-qbefilter
- name: RDFModelList
  property_count: 1
  slug: oracle-database-rdfmodellist
- name: RDFNetwork
  property_count: 2
  slug: oracle-database-rdfnetwork
- name: RDFNetworkList
  property_count: 1
  slug: oracle-database-rdfnetworklist
- name: ResourceItem
  property_count: 1
  slug: oracle-database-resource-item
- name: RestClientCollectionItem
  property_count: 29
  slug: oracle-database-rest-client-collection-item
- name: RestClientSecretItem
  property_count: 5
  slug: oracle-database-rest-client-secret-item
- name: RESTHandlerList
  property_count: 1
  slug: oracle-database-resthandlerlist
- name: RESTModule
  property_count: 5
  slug: oracle-database-restmodule
- name: RESTModuleList
  property_count: 1
  slug: oracle-database-restmodulelist
- name: SchedulerJob
  property_count: 8
  slug: oracle-database-schedulerjob
- name: SchedulerJobList
  property_count: 1
  slug: oracle-database-schedulerjoblist
- name: ServiceCatalog
  property_count: 1
  slug: oracle-database-servicecatalog
- name: SessionDetail
  property_count: 10
  slug: oracle-database-sessiondetail
- name: SessionlessTransaction
  property_count: 1
  slug: oracle-database-sessionlesstransaction
- name: SessionLimitList
  property_count: 1
  slug: oracle-database-sessionlimitlist
- name: SessionList
  property_count: 1
  slug: oracle-database-sessionlist
- name: SessionLockList
  property_count: 1
  slug: oracle-database-sessionlocklist
- name: Snapshot
  property_count: 4
  slug: oracle-database-snapshot
- name: SnapshotList
  property_count: 1
  slug: oracle-database-snapshotlist
- name: SnapshotMode
  property_count: 1
  slug: oracle-database-snapshotmode
- name: SPARQLResults
  property_count: 2
  slug: oracle-database-sparqlresults
- name: SQLHistoryList
  property_count: 1
  slug: oracle-database-sqlhistorylist
- name: SQLStatementDetail
  property_count: 8
  slug: oracle-database-sqlstatementdetail
- name: SQLStatementList
  property_count: 1
  slug: oracle-database-sqlstatementlist
- name: SQLText
  property_count: 2
  slug: oracle-database-sqltext
- name: StorageInfo
  property_count: 3
  slug: oracle-database-storageinfo
- name: SummaryItem
  property_count: 3
  slug: oracle-database-summary-item
- name: Oracle Database Table
  property_count: 14
  slug: oracle-database-table
- name: TableList
  property_count: 1
  slug: oracle-database-tablelist
- name: TableMetadata
  property_count: 7
  slug: oracle-database-tablemetadata
- name: Tablespace
  property_count: 7
  slug: oracle-database-tablespace
- name: TablespaceList
  property_count: 1
  slug: oracle-database-tablespacelist
- name: UpdateAutonomousDatabaseDetails
  property_count: 7
  slug: oracle-database-updateautonomousdatabasedetails
- name: UpdateDatabaseDetails
  property_count: 2
  slug: oracle-database-updatedatabasedetails
- name: UpdateDataGuardConfigRequest
  property_count: 2
  slug: oracle-database-updatedataguardconfigrequest
- name: UpdateDataGuardDatabaseRequest
  property_count: 1
  slug: oracle-database-updatedataguarddatabaserequest
- name: UpdateDbSystemDetails
  property_count: 5
  slug: oracle-database-updatedbsystemdetails
- name: UpdatePDBRequest
  property_count: 2
  slug: oracle-database-updatepdbrequest
- name: UpdatePluggableDatabaseDetails
  property_count: 2
  slug: oracle-database-updatepluggabledatabasedetails
- name: UserList
  property_count: 1
  slug: oracle-database-userlist
- name: VecDBJobCollection
  property_count: 6
  slug: oracle-database-vec-dbjob-collection
- name: VecDBJobItem
  property_count: 7
  slug: oracle-database-vec-dbjob-item
- name: VecDBJobLogItem
  property_count: 8
  slug: oracle-database-vec-dbjob-log-item
- name: VecDBSearchItem
  property_count: 4
  slug: oracle-database-vec-dbsearch-item
- name: VecDBTableCollection
  property_count: 6
  slug: oracle-database-vec-dbtable-collection
- name: VecDBTableNoLinks
  property_count: 14
  slug: oracle-database-vec-dbtable-no-links
- name: VecDBVectorVectorCollection
  property_count: 4
  slug: oracle-database-vec-dbvector-vector-collection
- name: VectorDebugFlags
  property_count: 18
  slug: oracle-database-vector-debug-flags
- name: VectorEmbedRequest
  property_count: 3
  slug: oracle-database-vector-embed-request
- name: VectorEmbedResponse
  property_count: 1
  slug: oracle-database-vector-embed-response
- name: VectorIndexParams
  property_count: 5
  slug: oracle-database-vector-index-params
- name: VectorRerankRequest
  property_count: 5
  slug: oracle-database-vector-rerank-request
- name: VectorRerankResponse
  property_count: 0
  slug: oracle-database-vector-rerank-response
- name: WaitClassMetricList
  property_count: 1
  slug: oracle-database-waitclassmetriclist
- name: WaitClassTotalList
  property_count: 1
  slug: oracle-database-waitclasstotallist
json_structures:
- name: Oracle Database Structure
  property_count: 0
  slug: oracle-database-structure
jsonld:
- class_count: 12
  name: Oracle Database Context
  property_count: 30
  slug: oracle-database-context
layout: provider
mcp_servers:
- description: MCP server; 5 tools listed.
  name: Oracle SQLcl MCP Server
  slug: oracle-sqlcl-mcp-server
modified: '2026-09-16'
name: Oracle Database
nav: Providers
network: true
overview: 'Oracle Database publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Oracle Transactional Event Queues (TxEventQ), APEX API, Autonomous Databases API, and 39 more. Tagged areas include Cloud, Database, Enterprise, Oracle, and REST API.


  The Oracle Database catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Oracle Database''s developer surface includes CLI, pricing, changelog, API reference, authentication, developer portal, documentation, and 48 more developer resources.'
plans:
- name: Oracle Database Plans Pricing
  plan_count: 6
  slug: oracle-database-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 4
  name: Oracle Database Rate Limits
  slug: oracle-database-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Oracle Database — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: oracle-database-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Oracle Database — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: oracle-database-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Oracle Database API Rules
  rule_count: 66
  severity_counts:
    error: 42
    hint: 0
    info: 10
    warn: 14
  slug: oracle-database-rules
scopes:
- name: Oracle Database Scopes
  scope_count: 0
  slug: oracle-database-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 58.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.46
  coverage:
    artifact_dirs: 48
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 75.0
    discoverability: 45.0
    operational_transparency: 54.8
  previous_composite: 63.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 35.0
      derived: 0
      marker_coverage: 0.0
      total: 37
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/oracle-database/oracle-database-2026-06-20T191126.png
security:
- kind: authentication
  name: Oracle Database Authentication
  slug: oracle-database-authentication
  summary_line: http/oauth2 · 4 schemes
- kind: domain-security
  name: Oracle Database Domain Security
  slug: oracle-database-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Oracle Database Vulnerability Disclosure
  slug: oracle-database-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: oracle-database-autonomous-database-lifecycle
  slug: oracle-database-autonomous-database-lifecycle
  url: https://artifacts.apis.io/oracle-database/skills/oracle-database-autonomous-database-lifecycle.md
slug: oracle-database
tags:
- Cloud
- Database
- Enterprise
- Oracle
- REST API
- SQL
website: https://www.oracle.com/database/
---
