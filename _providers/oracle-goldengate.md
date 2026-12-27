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
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 115
  human_in_the_loop: 7
  name: Oracle GoldenGate Agentic Access
  operation_count: 249
  slug: oracle-goldengate-agentic-access
  summary_line: 249 operations · 115 acting · 7 human-in-the-loop
api_count: 6
apis:
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Import and export GGSA artifacts
  name: Oracle GoldenGate Artifacts API
  phrasing_intents:
  - id: importArtifacts
    intent: Import GGSA pipelines and artifacts
    question: How do I promote a Stream Analytics pipeline from test to production?
  phrasing_ops: 1
  slug: oracle-goldengate-artifacts-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage SSL certificates for deployments
  name: Oracle GoldenGate Certificates API
  phrasing_intents:
  - id: listCertificateTypes
    intent: List available certificate types
    question: What certificate types can I use in GoldenGate?
  - id: listCertificates
    intent: List certificate names of a type
    question: Which certificate names exist for a given certificate type?
  - id: getCertificate
    intent: Get a certificate's details
    question: What are the details of a specific certificate?
  - id: listCertificates
    intent: List SSL certificates on a deployment
    question: Which SSL certificates are installed on my GoldenGate deployment?
  - id: createCertificate
    intent: Add a trusted SSL certificate to a deployment
    question: How do I add a new trusted certificate to a GoldenGate deployment?
  phrasing_ops: 5
  slug: oracle-goldengate-certificates-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Execute GoldenGate commands
  name: Oracle GoldenGate Commands API
  phrasing_intents:
  - id: executeCommand
    intent: Run a GGSCI-style command on the Big Data Admin Server
    question: How do I run a GGSCI command against the Big Data Admin Server?
  phrasing_ops: 1
  slug: oracle-goldengate-commands-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage compare pairs within groups
  name: Oracle GoldenGate Compare Pairs API
  phrasing_intents:
  - id: createComparePairs
    intent: Add compare pairs to a group
    question: How do I add a new compare pair to an existing compare group?
  - id: getComparePair
    intent: Get a compare pair's configuration
    question: What source and target tables does a given compare pair map?
  - id: replaceComparePair
    intent: Replace a compare pair's configuration
    question: How do I change the target table a compare pair maps to?
  - id: deleteComparePair
    intent: Delete a compare pair
    question: How do I remove a compare pair from its group?
  - id: generateColumnMappings
    intent: Auto-generate column mappings for a pair
    question: Can Veridata automatically map columns between the source and target tables of a compare pair?
  - id: generateMappingObjects
    intent: Create compare pairs from mapping rules
    question: How do I generate compare pairs automatically from mapping rules?
  phrasing_ops: 6
  slug: oracle-goldengate-compare-pairs-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Configuration files and settings for big data handlers
  name: Oracle GoldenGate Configuration API
  phrasing_intents:
  - id: getApiVersions
    intent: List supported REST API versions
    question: Which REST API versions does this GoldenGate instance support?
  - id: describeApiVersion
    intent: Describe the v2 REST API
    question: What resources and metadata does the v2 REST API expose?
  - id: getConfigSummary
    intent: Get a service configuration summary
    question: What does the current service configuration summary look like?
  - id: listConfigTypes
    intent: List configuration data types
    question: What configuration data types are available?
  - id: listConfigFiles
    intent: List configuration files
    question: Which configuration files are available for big data targets?
  - id: getConfigFile
    intent: Get a configuration file's content
    question: How do I read the content of a Kafka handler properties file?
  - id: createConfigFile
    intent: Create a configuration file
    question: How do I create a Kafka handler properties file?
  - id: replaceConfigFile
    intent: Replace a configuration file
    question: How do I overwrite an existing configuration file?
  phrasing_ops: 11
  slug: oracle-goldengate-configuration-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage connection-to-deployment assignments
  name: Oracle GoldenGate Connection Assignments API
  phrasing_intents:
  - id: listConnectionAssignments
    intent: List connection-to-deployment assignments
    question: Which connections are assigned to which deployments?
  - id: createConnectionAssignment
    intent: Assign a connection to a deployment
    question: How do I assign a connection to a deployment for replication?
  - id: getConnectionAssignment
    intent: Get a connection assignment
    question: What deployment is a given connection assigned to?
  - id: deleteConnectionAssignment
    intent: Remove a connection assignment
    question: How do I detach a connection from a deployment?
  phrasing_ops: 4
  slug: oracle-goldengate-connection-assignments-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage database and service connections
  name: Oracle GoldenGate Connections API
  phrasing_intents:
  - id: listConnections
    intent: List database connections (v2)
    question: What database connections are configured through the v2 API?
  - id: getConnection
    intent: Get a database connection (v2)
    question: What does the v2 API return for one database connection?
  - id: createConnection
    intent: Create a database connection (v2)
    question: How do I create a new database connection through the v2 API?
  - id: replaceConnection
    intent: Replace a database connection (v2)
    question: How do I overwrite an existing database connection's credentials?
  - id: deleteConnection
    intent: Delete a database connection (v2)
    question: How do I delete a database connection through the v2 API?
  - id: manageTableSupplementalLogging
    intent: Add or remove supplemental logging on a table
    question: How do I enable supplemental logging on a single table for change capture?
  - id: manageSchemaSupplementalLogging
    intent: Add or remove supplemental logging on a schema
    question: How do I enable supplemental logging on every table in a schema?
  - id: getDatabaseNames
    intent: List databases available on a connection
    question: Which databases can I connect to from a given connection?
  phrasing_ops: 16
  slug: oracle-goldengate-connections-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage credential store for big data target connections
  name: Oracle GoldenGate Credentials API
  phrasing_intents:
  - id: listCredentialDomains
    intent: List credential domains
    question: Which credential store domains exist for big data target authentication?
  - id: listDomainAliases
    intent: List aliases in a credential domain
    question: Which credential aliases are stored in a given domain?
  - id: getCredentialAlias
    intent: Get a credential alias
    question: How do I read the user ID and password stored in a credential alias?
  - id: createCredentialAlias
    intent: Create a credential alias
    question: How do I add a new credential alias for a big data target?
  - id: replaceCredentialAlias
    intent: Replace a credential alias
    question: How do I change the password stored in an existing credential alias?
  - id: deleteCredentialAlias
    intent: Delete a credential alias
    question: How do I remove a credential alias from a domain?
  - id: validateCredentialAlias
    intent: Validate a credential alias
    question: Can I test that a credential alias can actually connect to its target?
  phrasing_ops: 7
  slug: oracle-goldengate-credentials-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage data stream configurations
  name: Oracle GoldenGate Data Streams API
  phrasing_intents:
  - id: listDataStreams
    intent: List data stream configurations
    question: Which data streams are configured for distributing trail data?
  - id: getDataStream
    intent: Get a data stream configuration
    question: What source and target does a particular data stream use?
  - id: createDataStream
    intent: Create a data stream
    question: How do I distribute trail data to Kafka or OCI Streaming?
  - id: updateDataStream
    intent: Update a data stream
    question: Can I change the target of an existing data stream?
  - id: deleteDataStream
    intent: Delete a data stream
    question: Can I remove a data stream configuration?
  phrasing_ops: 5
  slug: oracle-goldengate-data-streams-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage big data target type configurations
  name: Oracle GoldenGate Data Targets API
  phrasing_intents:
  - id: listDataTargetTypes
    intent: List big data target types
    question: Which big data targets can I replicate to, like Kafka, HDFS or Elasticsearch?
  - id: getDataTargetTypeSchema
    intent: Get the config schema for a data target type
    question: What configuration fields does a specific big data target type expect?
  phrasing_ops: 2
  slug: oracle-goldengate-data-targets-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage registered source and target databases
  name: Oracle GoldenGate Database Registrations API
  phrasing_intents:
  - id: listDatabaseRegistrations
    intent: List registered databases
    question: Which databases are registered for GoldenGate in my compartment?
  - id: createDatabaseRegistration
    intent: Register a database for GoldenGate
    question: How do I register an Oracle database for GoldenGate replication?
  - id: getDatabaseRegistration
    intent: Get a database registration
    question: What are the details of one registered database?
  - id: updateDatabaseRegistration
    intent: Update a database registration
    question: Can I change the connection string on an existing database registration?
  - id: deleteDatabaseRegistration
    intent: Delete a database registration
    question: How do I unregister a database from GoldenGate?
  phrasing_ops: 5
  slug: oracle-goldengate-database-registrations-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage deployment backups
  name: Oracle GoldenGate Deployment Backups API
  phrasing_intents:
  - id: listDeploymentBackups
    intent: List backups of GoldenGate deployments
    question: Which backups exist of my GoldenGate deployments in a compartment?
  - id: createDeploymentBackup
    intent: Back up a GoldenGate deployment
    question: How do I back up a GoldenGate deployment to an object storage bucket?
  - id: getDeploymentBackup
    intent: Get a deployment backup
    question: What are the details of one deployment backup?
  - id: deleteDeploymentBackup
    intent: Delete a deployment backup
    question: How do I delete a backup of a GoldenGate deployment?
  - id: restoreDeployment
    intent: Restore a deployment from a backup
    question: How do I restore a GoldenGate deployment from a backup?
  phrasing_ops: 5
  slug: oracle-goldengate-deployment-backups-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Query available deployment versions
  name: Oracle GoldenGate Deployment Versions API
  phrasing_intents:
  - id: listDeploymentVersions
    intent: List available GoldenGate deployment versions
    question: Which Oracle GoldenGate deployment versions are available in my compartment?
  phrasing_ops: 1
  slug: oracle-goldengate-deployment-versions-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage GoldenGate deployment instances
  name: Oracle GoldenGate Deployments API
  phrasing_intents:
  - id: listDeployments
    intent: List all deployments via the Service Manager
    question: Which GoldenGate deployments does the Service Manager manage?
  - id: getDeployment
    intent: Get a deployment via the Service Manager
    question: What does the Service Manager know about one deployment?
  - id: createDeployment
    intent: Create a deployment via the Service Manager
    question: How do I create a deployment through the Service Manager?
  - id: updateDeployment
    intent: Update a deployment via the Service Manager
    question: How do I change environment variables on a deployment the Service Manager manages?
  - id: deleteDeployment
    intent: Remove a deployment via the Service Manager
    question: How do I remove a deployment from the Service Manager?
  - id: listDeployments
    intent: List GoldenGate deployments in a compartment
    question: Which Oracle GoldenGate deployments exist in my compartment?
  - id: createDeployment
    intent: Create a GoldenGate deployment
    question: How do I create a new Oracle GoldenGate deployment?
  - id: getDeployment
    intent: Get a GoldenGate deployment
    question: What are the details of one GoldenGate deployment?
  phrasing_ops: 15
  slug: oracle-goldengate-deployments-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Distribution paths for trail data delivery
  name: Oracle GoldenGate Distribution API
  phrasing_intents:
  - id: listDistributionPaths
    intent: List distribution paths for big data
    question: Which distribution paths are configured for my big data deployment?
  - id: getDistributionPath
    intent: Get a big data distribution path
    question: How do I view the source and target of one distribution path?
  - id: createDistributionPath
    intent: Create a big data distribution path
    question: How do I deliver trail data to a big data target?
  - id: updateDistributionPath
    intent: Update a big data distribution path
    question: How do I change the source of an existing distribution path?
  - id: deleteDistributionPath
    intent: Delete a big data distribution path
    question: How do I remove a distribution path I no longer use?
  - id: getDistributionPathStats
    intent: Get performance stats for a big data path
    question: How is a big data distribution path performing?
  - id: listExtractTrails
    intent: List extracts with trail files
    question: Which extracts on the distribution server have trail files?
  phrasing_ops: 7
  slug: oracle-goldengate-distribution-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage encryption keys and profiles
  name: Oracle GoldenGate Encryption API
  phrasing_intents:
  - id: listEncryptionKeys
    intent: List wallet encryption keys
    question: Which encryption keys are in the wallet?
  - id: getEncryptionKey
    intent: Get an encryption key
    question: What are the details of one encryption key?
  - id: createEncryptionKey
    intent: Create an encryption key in the wallet
    question: How do I create an encryption key for secure data transfer in GoldenGate?
  - id: deleteEncryptionKey
    intent: Delete an encryption key
    question: Can I remove an encryption key from the wallet?
  - id: listMasterKeyVersions
    intent: List master key versions
    question: What versions of the master encryption key exist?
  - id: createMasterKeyVersion
    intent: Rotate the master key
    question: How do I rotate the master encryption key?
  phrasing_ops: 6
  slug: oracle-goldengate-encryption-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Run and stop comparison jobs
  name: Oracle GoldenGate Execution API
  phrasing_intents:
  - id: runJob
    intent: Run a Veridata comparison job
    question: How do I start a data comparison between my source and target databases?
  - id: stopJob
    intent: Stop a running comparison job
    question: Can I stop a Veridata job that is still running?
  phrasing_ops: 2
  slug: oracle-goldengate-execution-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage Extract processes for source data capture
  name: Oracle GoldenGate Extracts API
  phrasing_intents:
  - id: listExtracts
    intent: List all extract processes
    question: Which extract processes are configured for source capture?
  - id: getExtract
    intent: Get an extract process
    question: What is the configuration and status of one extract process?
  - id: createExtract
    intent: Create an extract process
    question: How do I create a new extract process for source capture?
  - id: updateExtract
    intent: Update an extract process
    question: Can I change the configuration of an existing extract process?
  - id: deleteExtract
    intent: Delete an extract process
    question: How do I delete an extract process?
  - id: issueExtractCommand
    intent: Start, stop or kill an extract
    question: How do I start or stop an extract process?
  - id: getExtractStatus
    intent: Get an extract's lag and position
    question: How far behind is an extract process?
  - id: getExtractCheckpoints
    intent: Get an extract's checkpoint info
    question: Where are the checkpoints of an extract process?
  phrasing_ops: 12
  slug: oracle-goldengate-extracts-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage compare groups
  name: Oracle GoldenGate Groups API
  phrasing_intents:
  - id: listGroups
    intent: List compare groups
    question: Which compare groups are configured for data comparison?
  - id: createGroup
    intent: Create a compare group
    question: How do I compare data between a source and target connection?
  - id: getGroup
    intent: Get a compare group
    question: Which source and target connections does a compare group use?
  - id: updateGroup
    intent: Update a compare group
    question: Can I change the profile on an existing compare group?
  - id: deleteGroup
    intent: Delete a compare group
    question: How do I remove a compare group and its pairs?
  - id: cloneGroup
    intent: Clone a compare group
    question: How do I copy a compare group with all its pairs?
  phrasing_ops: 6
  slug: oracle-goldengate-groups-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage heartbeat tables for lag monitoring
  name: Oracle GoldenGate Heartbeat API
  phrasing_intents:
  - id: getHeartbeatTable
    intent: Get a connection's heartbeat table config
    question: Which owner and retention time does a database connection's heartbeat table have?
  - id: createHeartbeatTable
    intent: Create a heartbeat table in a connection
    question: How do I create a heartbeat table in a target database for lag monitoring?
  - id: updateHeartbeatTable
    intent: Update a connection's heartbeat table
    question: How do I change how often a heartbeat table is purged?
  - id: deleteHeartbeatTable
    intent: Delete a connection's heartbeat table
    question: How do I drop the heartbeat table from a database connection?
  - id: getHeartbeatEntries
    intent: List heartbeat lag entries for a connection
    question: What is the current lag across all processes for a connection?
  phrasing_ops: 5
  slug: oracle-goldengate-heartbeat-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Import and export Veridata configurations
  name: Oracle GoldenGate Import/Export API
  phrasing_intents:
  - id: exportConfiguration
    intent: Export Veridata configurations to XML
    question: Can I export all Veridata connections, compare groups and jobs as XML?
  - id: importConfiguration
    intent: Import Veridata configurations from XML
    question: How do I restore Veridata connections and compare groups from an XML file?
  - id: importGoldenGateParameterFile
    intent: Import a GoldenGate parameter file to create compare pairs
    question: Can I create compare pairs automatically from a GoldenGate parameter file?
  phrasing_ops: 3
  slug: oracle-goldengate-import-export-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage and execute comparison jobs
  name: Oracle GoldenGate Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List comparison jobs
    question: Which comparison jobs are configured in Veridata?
  - id: createJob
    intent: Create a comparison job
    question: How do I schedule a data comparison by creating a job?
  - id: getJob
    intent: Get a comparison job
    question: What groups and profile does a specific job use?
  - id: replaceJob
    intent: Replace a comparison job
    question: Can I change the compare groups or profile on an existing job?
  - id: deleteJob
    intent: Delete a comparison job
    question: How do I remove a comparison job I no longer need?
  phrasing_ops: 5
  slug: oracle-goldengate-jobs-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Access service and process logs
  name: Oracle GoldenGate Logs API
  phrasing_intents:
  - id: listLogs
    intent: List available service log files
    question: Which service log files are available to download?
  - id: getLog
    intent: Download a service log file
    question: How do I download the content of a specific service log file?
  - id: modifyLogProperties
    intent: Change a log's level
    question: Can I change the log level of a service log file?
  - id: getCriticalEvents
    intent: Get critical event log entries
    question: Where can I see the critical event log entries?
  - id: getServerLogs
    intent: Get server log entries
    question: How do I read the server logs for a specific log type?
  phrasing_ops: 5
  slug: oracle-goldengate-logs-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Performance metrics and process monitoring
  name: Oracle GoldenGate Monitoring API
  phrasing_intents:
  - id: getServiceHealthDetails
    intent: Get detailed health of the Big Data service
    question: How healthy is my GoldenGate for Big Data service right now?
  - id: getServiceHealthCheck
    intent: Get a quick health summary of the service
    question: Is the GoldenGate service up and running overall?
  - id: listProcessMetrics
    intent: List performance metrics for all processes
    question: What performance metrics are available for every running process?
  - id: getProcessMetrics
    intent: Get performance metrics for one process
    question: What performance metrics does a specific GoldenGate process report?
  - id: getExtractDatabaseStats
    intent: Get database-level statistics for an Extract
    question: What database-level statistics does an Extract process report?
  - id: getReplicatDatabaseStats
    intent: Get handler-level statistics for a Replicat
    question: How many records has a Big Data Replicat written to the target?
  - id: getHeartbeatMetrics
    intent: Get heartbeat timing for a process
    question: How much replication lag is a process showing?
  - id: getCacheStatistics
    intent: Get cache manager statistics for a process
    question: What cache manager statistics does a process report?
  phrasing_ops: 21
  slug: oracle-goldengate-monitoring-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage comparison profiles
  name: Oracle GoldenGate Profiles API
  phrasing_intents:
  - id: listProfiles
    intent: List comparison profiles
    question: Which comparison profiles are defined for my Veridata jobs?
  - id: createProfile
    intent: Create a comparison profile
    question: How do I define a new comparison profile with a custom method?
  - id: getProfile
    intent: Get a comparison profile
    question: What settings does one comparison profile have?
  - id: updateProfile
    intent: Update a comparison profile
    question: Can I change the description of an existing comparison profile?
  - id: deleteProfile
    intent: Delete a comparison profile
    question: How do I remove a comparison profile I no longer use?
  - id: resetProfile
    intent: Reset a comparison profile to defaults
    question: How do I restore a comparison profile to its default settings?
  phrasing_ops: 6
  slug: oracle-goldengate-profiles-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage receiver/collector paths
  name: Oracle GoldenGate Receiver API
  phrasing_intents:
  - id: listCollectorPaths
    intent: List receiver collector paths
    question: Which collector paths are receiving trail data on my receiver server?
  - id: getCollectorPath
    intent: Get a receiver collector path
    question: What trail and port settings does a specific receiver collector path use?
  - id: createCollectorPath
    intent: Create a receiver collector path
    question: How do I set up a new collector path to receive trail data from a remote source?
  - id: updateCollectorPath
    intent: Update a receiver collector path
    question: Can I change the port a collector path listens on?
  - id: deleteCollectorPath
    intent: Delete a receiver collector path
    question: How do I stop receiving trail data by removing a collector path?
  phrasing_ops: 5
  slug: oracle-goldengate-receiver-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Repair out-of-sync data
  name: Oracle GoldenGate Repair API
  phrasing_intents:
  - id: repairJob
    intent: Repair out-of-sync rows
    question: How do I fix rows that were found out of sync in a comparison?
  - id: stopRepairJob
    intent: Stop a running repair job
    question: How do I halt a repair operation that is still running?
  - id: getRepairStatistics
    intent: Get repair job statistics
    question: What repair statistics are available for my repair runs?
  - id: getRepairedRowDetails
    intent: Get rows repaired in a run
    question: Which rows were actually changed during a repair run?
  - id: getRepairReport
    intent: Get a repair run's report
    question: Where can I read the full report for a repair run?
  phrasing_ops: 5
  slug: oracle-goldengate-repair-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage Replicat processes targeting big data systems
  name: Oracle GoldenGate Replicats API
  phrasing_intents:
  - id: listReplicats
    intent: List big data replicat processes
    question: Which replicat processes are configured for Kafka, HDFS, HBase and other big data targets?
  - id: getReplicat
    intent: Get a big data replicat's config and status
    question: What is the current status of a replicat targeting a big data system?
  - id: createReplicat
    intent: Create a replicat for a big data target
    question: How do I create a replicat that writes to Kafka or HDFS?
  - id: updateReplicat
    intent: Update a big data replicat's config
    question: Can I change the configuration of an existing big data replicat?
  - id: deleteReplicat
    intent: Delete a big data replicat
    question: How do I remove a replicat that targets a big data system?
  - id: issueReplicatCommand
    intent: Issue a command to a big data replicat
    question: How do I pause, resume or restart a big data replicat?
  - id: getReplicatStatus
    intent: Get a big data replicat's runtime status
    question: Is my big data replicat running or stopped right now?
  - id: getReplicatCheckpoints
    intent: Get a big data replicat's checkpoints
    question: Where is a big data replicat currently checkpointed?
  phrasing_ops: 10
  slug: oracle-goldengate-replicats-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Server information and configuration
  name: Oracle GoldenGate Server API
  phrasing_intents:
  - id: getServerInfo
    intent: Get Veridata server version and uptime
    question: Which version of Veridata is running on my server?
  - id: getServerConfiguration
    intent: Get Veridata server configuration
    question: What are the current server configuration settings?
  - id: updateServerConfiguration
    intent: Change Veridata server configuration
    question: How do I raise the maximum number of concurrent Veridata jobs?
  - id: resetServerConfiguration
    intent: Reset Veridata server to factory defaults
    question: How do I restore Veridata server settings to their defaults?
  - id: login
    intent: Log in to Veridata
    question: How do I authenticate to Veridata and start a session?
  - id: extendSession
    intent: Extend the user session timeout
    question: How do I keep my Veridata session alive without logging in again?
  - id: invalidateSession
    intent: Log out of Veridata
    question: How do I log out of Veridata and end my session?
  phrasing_ops: 7
  slug: oracle-goldengate-server-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: The Services API from Oracle GoldenGate — 2 operation(s) for services.
  name: Oracle GoldenGate Services API
  phrasing_intents:
  - id: listServices
    intent: List services in a deployment
    question: Which services are configured in my GoldenGate deployment?
  - id: getService
    intent: Get a service's status and configuration
    question: What is the current status of a service in my deployment?
  - id: createService
    intent: Create a service in a deployment
    question: How do I add a new service to a deployment?
  - id: updateService
    intent: Update a service's properties
    question: Can I change the port or secure setting of an existing service?
  - id: deleteService
    intent: Remove a service from a deployment
    question: Can I remove a service I no longer need from a deployment?
  phrasing_ops: 5
  slug: oracle-goldengate-services-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage automated tasks
  name: Oracle GoldenGate Tasks API
  phrasing_intents:
  - id: listTasks
    intent: List automated tasks
    question: Which automated tasks are configured for scheduled operations?
  - id: getTask
    intent: Get an automated task
    question: How do I see the schedule and action of one automated task?
  - id: createTask
    intent: Create an automated task
    question: How do I schedule a recurring operation with an automated task?
  - id: updateTask
    intent: Update an automated task
    question: How do I change the schedule of an existing automated task?
  - id: deleteTask
    intent: Delete an automated task
    question: How do I remove an automated task?
  phrasing_ops: 5
  slug: oracle-goldengate-tasks-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Trail file management
  name: Oracle GoldenGate Trails API
  phrasing_intents:
  - id: listTrails
    intent: List trail files used by big data replicats
    question: Which trail files are used by my big data replicats?
  phrasing_ops: 1
  slug: oracle-goldengate-trails-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: User management and authorization
  name: Oracle GoldenGate Users API
  phrasing_intents:
  - id: listUserRoles
    intent: List the authorization roles available
    question: Which authorization roles can I assign to users?
  - id: listUsers
    intent: List users assigned to a role
    question: Who are the users assigned to a particular role?
  - id: bulkCreateUsers
    intent: Bulk create users with a role
    question: Can I add many users to a role in one call?
  - id: getUser
    intent: Get a user's role and details
    question: What role is a specific user assigned to?
  - id: createUser
    intent: Create a user with a role and password
    question: How do I create a new user with a password?
  - id: updateUser
    intent: Update a user's password or description
    question: Can I change an existing user's password?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from the system?
  - id: getCurrentUser
    intent: Get the current user's information
    question: Who am I logged in as?
  phrasing_ops: 19
  slug: oracle-goldengate-users-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Validate connections and configurations
  name: Oracle GoldenGate Validation API
  phrasing_intents:
  - id: validateGroup
    intent: Validate a compare group configuration
    question: Is my compare group's source and target connection configured correctly?
  - id: validateComparePair
    intent: Validate a compare pair configuration
    question: Can I verify a compare pair's table and column accessibility?
  - id: validateAgentConnection
    intent: Test connectivity to a Veridata agent
    question: Can I test that a Veridata agent is reachable before sending jobs?
  - id: validateDatabaseConnection
    intent: Test database connectivity through a Veridata agent
    question: Can I test a database connection through a Veridata agent without a compare group?
  phrasing_ops: 4
  slug: oracle-goldengate-validation-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Track asynchronous operations
  name: Oracle GoldenGate Work Requests API
  phrasing_intents:
  - id: listWorkRequests
    intent: List asynchronous work requests
    question: Which long-running GoldenGate work requests are still in progress in my compartment?
  - id: getWorkRequest
    intent: Get a work request
    question: What is the status of a particular GoldenGate work request?
  - id: listWorkRequestLogs
    intent: List logs for a work request
    question: Where can I read the log output of a failed GoldenGate work request?
  - id: listWorkRequestErrors
    intent: List errors for a work request
    question: Which steps failed in a GoldenGate work request?
  phrasing_ops: 4
  slug: oracle-goldengate-work-requests-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage AsyncAPI specifications for data streams
  name: Oracle GoldenGate Async API
  phrasing_intents:
  - id: getAsyncApiSpec
    intent: Get a stream's AsyncAPI specification
    question: Where can I download the AsyncAPI YAML for a data stream?
  - id: updateAsyncApiSpec
    intent: Update a stream's AsyncAPI specification
    question: Can I change the AsyncAPI metadata consumers see for a stream?
  phrasing_ops: 2
  slug: oracle-goldengate-async-api-api
- baseURL: https://<goldengate-host>:<port>/services/v2
  baseurl_source: declared
  description: Manage data replication pipelines
  name: Oracle GoldenGate Pipelines API
  phrasing_intents:
  - id: listPipelines
    intent: List Goldengate data replication pipelines
    question: Which data replication pipelines exist in my compartment?
  - id: createPipeline
    intent: Create a data replication pipeline
    question: How do I set up a new data replication pipeline?
  - id: getPipeline
    intent: Get a data replication pipeline
    question: What are the details of one Goldengate replication pipeline?
  - id: updatePipeline
    intent: Update a data replication pipeline
    question: How do I rename an existing replication pipeline?
  - id: deletePipeline
    intent: Delete a data replication pipeline
    question: How do I remove a data replication pipeline?
  - id: startPipeline
    intent: Start a stopped pipeline
    question: How do I start a pipeline that is currently stopped?
  - id: stopPipeline
    intent: Stop a running pipeline
    question: How do I pause a pipeline that is currently running?
  - id: listPipelines
    intent: List all GGSA pipelines
    question: What pipelines exist in the Stream Analytics service, published and unpublished?
  phrasing_ops: 11
  slug: oracle-goldengate-pipelines-api
arazzos:
- description: Create a credential alias, create a Replicat with a checkpoint table, and start it.
  name: Oracle GoldenGate Create and Start Replicat With Checkpoint
  slug: oracle-goldengate-create-and-start-replicat-with-checkpoint-workflow
- description: Create a credential alias, validate it can connect, and create an Extract that uses it.
  name: Oracle GoldenGate Validate Credential Then Create Extract
  slug: oracle-goldengate-credential-validate-then-extract-workflow
- description: Run a service health check, then list all Extract and Replicat processes.
  name: Oracle GoldenGate Health Check and Process Inventory
  slug: oracle-goldengate-health-check-and-inventory-workflow
- description: Create a GoldenGate deployment and poll until it reports running.
  name: Oracle GoldenGate Provision Deployment
  slug: oracle-goldengate-provision-deployment-workflow
- description: Create a distribution path, confirm it, and poll its statistics until data flows.
  name: Oracle GoldenGate Provision Distribution Path
  slug: oracle-goldengate-provision-distribution-path-workflow
- description: Create a credential alias, create an Extract process, start it, and poll until running.
  name: Oracle GoldenGate Provision Extract Pipeline
  slug: oracle-goldengate-provision-extract-pipeline-workflow
- description: Create a Replicat process, start it, and poll until it reports running.
  name: Oracle GoldenGate Provision Replicat Pipeline
  slug: oracle-goldengate-provision-replicat-pipeline-workflow
- description: Inspect an Extract's status and restart it only when it has abended.
  name: Oracle GoldenGate Restart Abended Extract
  slug: oracle-goldengate-restart-abended-extract-workflow
- description: Create a database connection, enable table supplemental logging, and list databases.
  name: Oracle GoldenGate Set Up Source Connection
  slug: oracle-goldengate-setup-source-connection-workflow
- description: Confirm an Extract exists, start it, and poll until it is running.
  name: Oracle GoldenGate Start Extract and Verify
  slug: oracle-goldengate-start-extract-and-verify-workflow
- description: Confirm a Replicat exists, start it, and poll until it is running.
  name: Oracle GoldenGate Start Replicat and Verify
  slug: oracle-goldengate-start-replicat-and-verify-workflow
- description: Capture an Extract's status, issue a STOP command, and poll until stopped.
  name: Oracle GoldenGate Stop Extract Gracefully
  slug: oracle-goldengate-stop-extract-gracefully-workflow
- description: Capture a Replicat's status, issue a STOP command, and poll until stopped.
  name: Oracle GoldenGate Stop Replicat Gracefully
  slug: oracle-goldengate-stop-replicat-gracefully-workflow
- description: Stop an Extract, wait until it is stopped, then delete it.
  name: Oracle GoldenGate Tear Down Extract
  slug: oracle-goldengate-teardown-extract-workflow
artifact_total: 1459
collections:
- collection_type: postman
  name: Oracle GoldenGate for Big Data REST API
  slug: postman-oracle-goldengate-big-data-rest-api
- collection_type: postman
  name: Oracle GoldenGate Cloud Service API
  slug: postman-oracle-goldengate-cloud-service-api
- collection_type: postman
  name: Oracle GoldenGate Data Streams REST API
  slug: postman-oracle-goldengate-data-streams-rest-api
- collection_type: postman
  name: Oracle GoldenGate REST API
  slug: postman-oracle-goldengate-rest-api
- collection_type: postman
  name: Oracle GoldenGate Stream Analytics REST API
  slug: postman-oracle-goldengate-stream-analytics-rest-api
- collection_type: postman
  name: Oracle GoldenGate Veridata REST API
  slug: postman-oracle-goldengate-veridata-rest-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts API
  slug: open-oracle-goldengate-artifacts-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts AsyncAPI API
  slug: open-oracle-goldengate-asyncapi-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST API
  slug: open-oracle-goldengate-big-data-rest-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Certificates API
  slug: open-oracle-goldengate-certificates-api
- collection_type: open
  name: Oracle GoldenGate Cloud Service API
  slug: open-oracle-goldengate-cloud-service-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Commands API
  slug: open-oracle-goldengate-commands-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Compare Pairs API
  slug: open-oracle-goldengate-compare-pairs-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Configuration API
  slug: open-oracle-goldengate-configuration-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Connection Assignments API
  slug: open-oracle-goldengate-connection-assignments-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Connections API
  slug: open-oracle-goldengate-connections-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Credentials API
  slug: open-oracle-goldengate-credentials-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Data Streams API
  slug: open-oracle-goldengate-data-streams-api
- collection_type: open
  name: Oracle GoldenGate Data Streams REST API
  slug: open-oracle-goldengate-data-streams-rest-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Data Targets API
  slug: open-oracle-goldengate-data-targets-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Database Registrations API
  slug: open-oracle-goldengate-database-registrations-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Deployment Backups API
  slug: open-oracle-goldengate-deployment-backups-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Deployment Versions API
  slug: open-oracle-goldengate-deployment-versions-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Deployments API
  slug: open-oracle-goldengate-deployments-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Distribution API
  slug: open-oracle-goldengate-distribution-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Encryption API
  slug: open-oracle-goldengate-encryption-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Execution API
  slug: open-oracle-goldengate-execution-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Extracts API
  slug: open-oracle-goldengate-extracts-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Groups API
  slug: open-oracle-goldengate-groups-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Heartbeat API
  slug: open-oracle-goldengate-heartbeat-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Import/Export API
  slug: open-oracle-goldengate-import-export-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Jobs API
  slug: open-oracle-goldengate-jobs-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Logs API
  slug: open-oracle-goldengate-logs-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Monitoring API
  slug: open-oracle-goldengate-monitoring-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Pipelines API
  slug: open-oracle-goldengate-pipelines-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Profiles API
  slug: open-oracle-goldengate-profiles-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Receiver API
  slug: open-oracle-goldengate-receiver-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Repair API
  slug: open-oracle-goldengate-repair-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Replicats API
  slug: open-oracle-goldengate-replicats-api
- collection_type: open
  name: Oracle GoldenGate REST API
  slug: open-oracle-goldengate-rest-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Server API
  slug: open-oracle-goldengate-server-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Services API
  slug: open-oracle-goldengate-services-api
- collection_type: open
  name: Oracle GoldenGate Stream Analytics REST API
  slug: open-oracle-goldengate-stream-analytics-rest-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Tasks API
  slug: open-oracle-goldengate-tasks-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Trails API
  slug: open-oracle-goldengate-trails-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Users API
  slug: open-oracle-goldengate-users-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Validation API
  slug: open-oracle-goldengate-validation-api
- collection_type: open
  name: Oracle GoldenGate Veridata REST API
  slug: open-oracle-goldengate-veridata-rest-api
- collection_type: open
  name: Oracle GoldenGate for Big Data REST Artifacts Work Requests API
  slug: open-oracle-goldengate-work-requests-api
common:
- group: agent
  href: https://artifacts.apis.io/oracle-goldengate/llms/oracle-goldengate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oracle-goldengate-llms.txt
- group: build
  href: https://artifacts.apis.io/oracle-goldengate/packages/oracle-goldengate-packages.yml
  title: ''
  type: Packages
  url: packages/oracle-goldengate-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://www.oracle.com/cloud/console/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.oracle.com/mysql/roadmap/
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/rules/oracle-goldengate-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-goldengate-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/rules/oracle-goldengate-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-goldengate-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/rules/oracle-goldengate-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-goldengate-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/json-ld/oracle-goldengate-veridata-rest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oracle-goldengate-veridata-rest-context.jsonld
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/json-ld/oracle-goldengate-stream-analytics-rest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oracle-goldengate-stream-analytics-rest-context.jsonld
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/json-ld/oracle-goldengate-rest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oracle-goldengate-rest-context.jsonld
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/json-ld/oracle-goldengate-data-streams-rest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oracle-goldengate-data-streams-rest-context.jsonld
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/json-ld/oracle-goldengate-cloud-service-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oracle-goldengate-cloud-service-context.jsonld
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/json-ld/oracle-goldengate-big-data-rest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oracle-goldengate-big-data-rest-context.jsonld
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/vocabulary/oracle-goldengate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oracle-goldengate-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/oracle-goldengate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/data-model/oracle-goldengate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oracle-goldengate-data-model.yml
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/errors/oracle-goldengate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oracle-goldengate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/conformance/oracle-goldengate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oracle-goldengate-conformance.yml
- group: other
  href: https://artifacts.apis.io/oracle-goldengate/overlays/oracle-goldengate-artifacts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/oracle-goldengate-artifacts-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/oracle-goldengate/hosts/oracle-goldengate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oracle-goldengate-hosts.yml
- group: other
  href: https://artifacts.apis.io/oracle-goldengate/vendors/oracle-goldengate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oracle-goldengate-vendors.yml
- group: operate
  href: https://artifacts.apis.io/oracle-goldengate/rate-limits/oracle-goldengate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oracle-goldengate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-goldengate/finops/oracle-goldengate-finops.yml
  title: ''
  type: FinOps
  url: finops/oracle-goldengate-finops.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-goldengate/plans/oracle-goldengate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oracle-goldengate-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.oracle.com/integration/goldengate/
- group: other
  href: https://artifacts.apis.io/oracle-goldengate/capabilities/oracle-goldengate-capability-edges.yml
  title: Oracle GoldenGate Business Capability Map
  type: CapabilityMap
  url: capabilities/oracle-goldengate-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/oracle/docker-images/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/oracle/docker-images/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/oracle/docker-images/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/oracle/docker-images/blob/main/CONTRIBUTING.md
- group: commercial
  title: UPL-1.0
  type: License
  url: https://github.com/oracle/docker-images/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/oracle-goldengate/agentic-access/oracle-goldengate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oracle-goldengate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oracle-goldengate/security/oracle-goldengate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oracle-goldengate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oracle-goldengate/authentication/oracle-goldengate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oracle-goldengate-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/oracle-goldengate/overview
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/arazzo/oracle-goldengate-create-and-start-replicat-with-checkpoint-workflow.yml
  title: Oracle GoldenGate Create and Start Replicat With Checkpoint
  type: Arazzo
  url: arazzo/oracle-goldengate-create-and-start-replicat-with-checkpoint-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/arazzo/oracle-goldengate-credential-validate-then-extract-workflow.yml
  title: Oracle GoldenGate Validate Credential Then Create Extract
  type: Arazzo
  url: arazzo/oracle-goldengate-credential-validate-then-extract-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/arazzo/oracle-goldengate-health-check-and-inventory-workflow.yml
  title: Oracle GoldenGate Health Check and Process Inventory
  type: Arazzo
  url: arazzo/oracle-goldengate-health-check-and-inventory-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/arazzo/oracle-goldengate-provision-deployment-workflow.yml
  title: Oracle GoldenGate Provision Deployment
  type: Arazzo
  url: arazzo/oracle-goldengate-provision-deployment-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/arazzo/oracle-goldengate-provision-distribution-path-workflow.yml
  title: Oracle GoldenGate Provision Distribution Path
  type: Arazzo
  url: arazzo/oracle-goldengate-provision-distribution-path-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/arazzo/oracle-goldengate-provision-extract-pipeline-workflow.yml
  title: Oracle GoldenGate Provision Extract Pipeline
  type: Arazzo
  url: arazzo/oracle-goldengate-provision-extract-pipeline-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/arazzo/oracle-goldengate-provision-replicat-pipeline-workflow.yml
  title: Oracle GoldenGate Provision Replicat Pipeline
  type: Arazzo
  url: arazzo/oracle-goldengate-provision-replicat-pipeline-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/arazzo/oracle-goldengate-restart-abended-extract-workflow.yml
  title: Oracle GoldenGate Restart Abended Extract
  type: Arazzo
  url: arazzo/oracle-goldengate-restart-abended-extract-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/arazzo/oracle-goldengate-setup-source-connection-workflow.yml
  title: Oracle GoldenGate Set Up Source Connection
  type: Arazzo
  url: arazzo/oracle-goldengate-setup-source-connection-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/arazzo/oracle-goldengate-start-extract-and-verify-workflow.yml
  title: Oracle GoldenGate Start Extract and Verify
  type: Arazzo
  url: arazzo/oracle-goldengate-start-extract-and-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/arazzo/oracle-goldengate-start-replicat-and-verify-workflow.yml
  title: Oracle GoldenGate Start Replicat and Verify
  type: Arazzo
  url: arazzo/oracle-goldengate-start-replicat-and-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/arazzo/oracle-goldengate-stop-extract-gracefully-workflow.yml
  title: Oracle GoldenGate Stop Extract Gracefully
  type: Arazzo
  url: arazzo/oracle-goldengate-stop-extract-gracefully-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/arazzo/oracle-goldengate-stop-replicat-gracefully-workflow.yml
  title: Oracle GoldenGate Stop Replicat Gracefully
  type: Arazzo
  url: arazzo/oracle-goldengate-stop-replicat-gracefully-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/arazzo/oracle-goldengate-teardown-extract-workflow.yml
  title: Oracle GoldenGate Tear Down Extract
  type: Arazzo
  url: arazzo/oracle-goldengate-teardown-extract-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://www.oracle.com/integration/goldengate/
- group: company
  title: ''
  type: Blog
  url: https://blogs.oracle.com/dataintegration/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oracle.com/integration/goldengate/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oracle.com/en/middleware/goldengate/core/21.3/index.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/en/cloud/paas/goldengate-service/docs.html
- group: start
  title: ''
  type: Signup
  url: https://www.oracle.com/cloud/free/
- group: start
  title: ''
  type: Login
  url: https://cloud.oracle.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://ocistatus.oraclecloud.com/
- group: operate
  title: ''
  type: Support
  url: https://support.oracle.com
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://www.oracle.com/integration/goldengate/knowledge-hub/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/oracle/docker-images/tree/main/OracleGoldenGate
- group: learn
  title: ''
  type: Training
  url: https://education.oracle.com/data-integration/goldengate/product_148
- group: learn
  title: ''
  type: Tutorials
  url: https://docs.oracle.com/en/cloud/paas/goldengate-service/tutorials.html
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.oracle.com/en/database/goldengate/core/26/release-notes/
- group: docs
  href: https://artifacts.apis.io/oracle-goldengate/json-schema/oracle-goldengate-deployment-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/oracle-goldengate-deployment-schema.json
- group: design
  href: https://artifacts.apis.io/oracle-goldengate/json-ld/oracle-goldengate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oracle-goldengate-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/oracle-goldengate/terms/oracle-goldengate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oracle-goldengate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oracle-goldengate/eligibility/oracle-goldengate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oracle-goldengate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oracle-goldengate/ai-preferences/oracle-goldengate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oracle-goldengate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-goldengate/data-license/oracle-goldengate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oracle-goldengate-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: Oracle GoldenGate documentation pages are JavaScript‑rendered SPAs, returning only an HTML shell without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.oracle.com/en-us/iaas/api/#/en/goldengate/latest/
  reason: js-rendered-docs
  state: unreadable
created: '2024-01-15'
description: Oracle GoldenGate is a comprehensive real-time data integration and replication solution that enables seamless data movement across heterogeneous environments, supporting databases, cloud services, and big data platforms. The APIs provide programmatic access to configure, monitor, and manage GoldenGate deployments, processes, and configurations, facilitating high‑availability, low‑latency data pipelines for enterprise workloads.
examples:
- key_count: 1
  name: Oracle GoldenGate Big Data Rest Command Response Example
  slug: oracle-goldengate-big-data-rest-command-response-example
- key_count: 1
  name: Oracle GoldenGate Big Data Rest Config File Content Example
  slug: oracle-goldengate-big-data-rest-config-file-content-example
- key_count: 2
  name: Oracle GoldenGate Big Data Rest Config File Example
  slug: oracle-goldengate-big-data-rest-config-file-example
- key_count: 1
  name: Oracle GoldenGate Big Data Rest Config File List Example
  slug: oracle-goldengate-big-data-rest-config-file-list-example
- key_count: 2
  name: Oracle GoldenGate Big Data Rest Create Credential Request Example
  slug: oracle-goldengate-big-data-rest-create-credential-request-example
- key_count: 2
  name: Oracle GoldenGate Big Data Rest Create Distribution Path Request Example
  slug: oracle-goldengate-big-data-rest-create-distribution-path-request-example
- key_count: 4
  name: Oracle GoldenGate Big Data Rest Create Extract Request Example
  slug: oracle-goldengate-big-data-rest-create-extract-request-example
- key_count: 5
  name: Oracle GoldenGate Big Data Rest Create Replicat Request Example
  slug: oracle-goldengate-big-data-rest-create-replicat-request-example
- key_count: 3
  name: Oracle GoldenGate Big Data Rest Credential Alias Example
  slug: oracle-goldengate-big-data-rest-credential-alias-example
- key_count: 1
  name: Oracle GoldenGate Big Data Rest Credential Domain List Example
  slug: oracle-goldengate-big-data-rest-credential-domain-list-example
- key_count: 1
  name: Oracle GoldenGate Big Data Rest Data Target Type List Example
  slug: oracle-goldengate-big-data-rest-data-target-type-list-example
- key_count: 2
  name: Oracle GoldenGate Big Data Rest Data Target Type Schema Example
  slug: oracle-goldengate-big-data-rest-data-target-type-schema-example
- key_count: 4
  name: Oracle GoldenGate Big Data Rest Distribution Path Example
  slug: oracle-goldengate-big-data-rest-distribution-path-example
- key_count: 1
  name: Oracle GoldenGate Big Data Rest Distribution Path List Example
  slug: oracle-goldengate-big-data-rest-distribution-path-list-example
- key_count: 4
  name: Oracle GoldenGate Big Data Rest Distribution Path Summary Example
  slug: oracle-goldengate-big-data-rest-distribution-path-summary-example
- key_count: 3
  name: Oracle GoldenGate Big Data Rest Error Response Example
  slug: oracle-goldengate-big-data-rest-error-response-example
- key_count: 1
  name: Oracle GoldenGate Big Data Rest Execute Command Request Example
  slug: oracle-goldengate-big-data-rest-execute-command-request-example
- key_count: 5
  name: Oracle GoldenGate Big Data Rest Extract Example
  slug: oracle-goldengate-big-data-rest-extract-example
- key_count: 1
  name: Oracle GoldenGate Big Data Rest Extract List Example
  slug: oracle-goldengate-big-data-rest-extract-list-example
- key_count: 3
  name: Oracle GoldenGate Big Data Rest Extract Summary Example
  slug: oracle-goldengate-big-data-rest-extract-summary-example
- key_count: 1
  name: Oracle GoldenGate Big Data Rest Process Command Example
  slug: oracle-goldengate-big-data-rest-process-command-example
- key_count: 1
  name: Oracle GoldenGate Big Data Rest Process Metrics List Example
  slug: oracle-goldengate-big-data-rest-process-metrics-list-example
- key_count: 4
  name: Oracle GoldenGate Big Data Rest Process Status Example
  slug: oracle-goldengate-big-data-rest-process-status-example
- key_count: 7
  name: Oracle GoldenGate Big Data Rest Replicat Example
  slug: oracle-goldengate-big-data-rest-replicat-example
- key_count: 1
  name: Oracle GoldenGate Big Data Rest Replicat List Example
  slug: oracle-goldengate-big-data-rest-replicat-list-example
- key_count: 6
  name: Oracle GoldenGate Big Data Rest Replicat Statistics Example
  slug: oracle-goldengate-big-data-rest-replicat-statistics-example
- key_count: 4
  name: Oracle GoldenGate Big Data Rest Replicat Summary Example
  slug: oracle-goldengate-big-data-rest-replicat-summary-example
- key_count: 2
  name: Oracle GoldenGate Big Data Rest Service Health Example
  slug: oracle-goldengate-big-data-rest-service-health-example
- key_count: 1
  name: Oracle GoldenGate Big Data Rest Trail List Example
  slug: oracle-goldengate-big-data-rest-trail-list-example
- key_count: 2
  name: Oracle GoldenGate Big Data Rest Update Extract Request Example
  slug: oracle-goldengate-big-data-rest-update-extract-request-example
- key_count: 2
  name: Oracle GoldenGate Big Data Rest Update Replicat Request Example
  slug: oracle-goldengate-big-data-rest-update-replicat-request-example
- key_count: 6
  name: Oracle GoldenGate Bulkcreateusers Example
  slug: oracle-goldengate-bulkcreateusers-example
- key_count: 6
  name: Oracle GoldenGate Changedeploymentcompartment Example
  slug: oracle-goldengate-changedeploymentcompartment-example
- key_count: 6
  name: Oracle GoldenGate Clonegroup Example
  slug: oracle-goldengate-clonegroup-example
- key_count: 1
  name: Oracle GoldenGate Cloud Service Certificate Collection Example
  slug: oracle-goldengate-cloud-service-certificate-collection-example
- key_count: 13
  name: Oracle GoldenGate Cloud Service Certificate Example
  slug: oracle-goldengate-cloud-service-certificate-example
- key_count: 4
  name: Oracle GoldenGate Cloud Service Certificate Summary Example
  slug: oracle-goldengate-cloud-service-certificate-summary-example
- key_count: 1
  name: Oracle GoldenGate Cloud Service Change Compartment Details Example
  slug: oracle-goldengate-cloud-service-change-compartment-details-example
- key_count: 3
  name: Oracle GoldenGate Cloud Service Collect Diagnostics Details Example
  slug: oracle-goldengate-cloud-service-collect-diagnostics-details-example
- key_count: 1
  name: Oracle GoldenGate Cloud Service Connection Assignment Collection Example
  slug: oracle-goldengate-cloud-service-connection-assignment-collection-example
- key_count: 7
  name: Oracle GoldenGate Cloud Service Connection Assignment Example
  slug: oracle-goldengate-cloud-service-connection-assignment-example
- key_count: 4
  name: Oracle GoldenGate Cloud Service Connection Assignment Summary Example
  slug: oracle-goldengate-cloud-service-connection-assignment-summary-example
- key_count: 1
  name: Oracle GoldenGate Cloud Service Connection Collection Example
  slug: oracle-goldengate-cloud-service-connection-collection-example
- key_count: 10
  name: Oracle GoldenGate Cloud Service Connection Example
  slug: oracle-goldengate-cloud-service-connection-example
- key_count: 5
  name: Oracle GoldenGate Cloud Service Connection Summary Example
  slug: oracle-goldengate-cloud-service-connection-summary-example
- key_count: 2
  name: Oracle GoldenGate Cloud Service Create Certificate Details Example
  slug: oracle-goldengate-cloud-service-create-certificate-details-example
- key_count: 2
  name: Oracle GoldenGate Cloud Service Create Connection Assignment Details Example
  slug: oracle-goldengate-cloud-service-create-connection-assignment-details-example
- key_count: 6
  name: Oracle GoldenGate Cloud Service Create Connection Details Example
  slug: oracle-goldengate-cloud-service-create-connection-details-example
- key_count: 8
  name: Oracle GoldenGate Cloud Service Create Database Registration Details Example
  slug: oracle-goldengate-cloud-service-create-database-registration-details-example
- key_count: 6
  name: Oracle GoldenGate Cloud Service Create Deployment Backup Details Example
  slug: oracle-goldengate-cloud-service-create-deployment-backup-details-example
- key_count: 12
  name: Oracle GoldenGate Cloud Service Create Deployment Details Example
  slug: oracle-goldengate-cloud-service-create-deployment-details-example
- key_count: 5
  name: Oracle GoldenGate Cloud Service Create Pipeline Details Example
  slug: oracle-goldengate-cloud-service-create-pipeline-details-example
- key_count: 1
  name: Oracle GoldenGate Cloud Service Database Registration Collection Example
  slug: oracle-goldengate-cloud-service-database-registration-collection-example
- key_count: 10
  name: Oracle GoldenGate Cloud Service Database Registration Example
  slug: oracle-goldengate-cloud-service-database-registration-example
- key_count: 4
  name: Oracle GoldenGate Cloud Service Database Registration Summary Example
  slug: oracle-goldengate-cloud-service-database-registration-summary-example
- key_count: 1
  name: Oracle GoldenGate Cloud Service Deployment Backup Collection Example
  slug: oracle-goldengate-cloud-service-deployment-backup-collection-example
- key_count: 9
  name: Oracle GoldenGate Cloud Service Deployment Backup Example
  slug: oracle-goldengate-cloud-service-deployment-backup-example
- key_count: 5
  name: Oracle GoldenGate Cloud Service Deployment Backup Summary Example
  slug: oracle-goldengate-cloud-service-deployment-backup-summary-example
- key_count: 1
  name: Oracle GoldenGate Cloud Service Deployment Collection Example
  slug: oracle-goldengate-cloud-service-deployment-collection-example
- key_count: 19
  name: Oracle GoldenGate Cloud Service Deployment Example
  slug: oracle-goldengate-cloud-service-deployment-example
- key_count: 6
  name: Oracle GoldenGate Cloud Service Deployment Summary Example
  slug: oracle-goldengate-cloud-service-deployment-summary-example
- key_count: 1
  name: Oracle GoldenGate Cloud Service Deployment Version Collection Example
  slug: oracle-goldengate-cloud-service-deployment-version-collection-example
- key_count: 2
  name: Oracle GoldenGate Cloud Service Error Example
  slug: oracle-goldengate-cloud-service-error-example
- key_count: 1
  name: Oracle GoldenGate Cloud Service Pipeline Collection Example
  slug: oracle-goldengate-cloud-service-pipeline-collection-example
- key_count: 9
  name: Oracle GoldenGate Cloud Service Pipeline Example
  slug: oracle-goldengate-cloud-service-pipeline-example
- key_count: 4
  name: Oracle GoldenGate Cloud Service Pipeline Summary Example
  slug: oracle-goldengate-cloud-service-pipeline-summary-example
- key_count: 1
  name: Oracle GoldenGate Cloud Service Restore Deployment Details Example
  slug: oracle-goldengate-cloud-service-restore-deployment-details-example
- key_count: 1
  name: Oracle GoldenGate Cloud Service Start Deployment Details Example
  slug: oracle-goldengate-cloud-service-start-deployment-details-example
- key_count: 1
  name: Oracle GoldenGate Cloud Service Stop Deployment Details Example
  slug: oracle-goldengate-cloud-service-stop-deployment-details-example
- key_count: 3
  name: Oracle GoldenGate Cloud Service Update Connection Details Example
  slug: oracle-goldengate-cloud-service-update-connection-details-example
- key_count: 6
  name: Oracle GoldenGate Cloud Service Update Database Registration Details Example
  slug: oracle-goldengate-cloud-service-update-database-registration-details-example
- key_count: 7
  name: Oracle GoldenGate Cloud Service Update Deployment Details Example
  slug: oracle-goldengate-cloud-service-update-deployment-details-example
- key_count: 2
  name: Oracle GoldenGate Cloud Service Update Pipeline Details Example
  slug: oracle-goldengate-cloud-service-update-pipeline-details-example
- key_count: 2
  name: Oracle GoldenGate Cloud Service Upgrade Deployment Details Example
  slug: oracle-goldengate-cloud-service-upgrade-deployment-details-example
- key_count: 1
  name: Oracle GoldenGate Cloud Service Work Request Collection Example
  slug: oracle-goldengate-cloud-service-work-request-collection-example
- key_count: 1
  name: Oracle GoldenGate Cloud Service Work Request Error Collection Example
  slug: oracle-goldengate-cloud-service-work-request-error-collection-example
- key_count: 8
  name: Oracle GoldenGate Cloud Service Work Request Example
  slug: oracle-goldengate-cloud-service-work-request-example
- key_count: 1
  name: Oracle GoldenGate Cloud Service Work Request Log Entry Collection Example
  slug: oracle-goldengate-cloud-service-work-request-log-entry-collection-example
- key_count: 5
  name: Oracle GoldenGate Cloud Service Work Request Summary Example
  slug: oracle-goldengate-cloud-service-work-request-summary-example
- key_count: 6
  name: Oracle GoldenGate Collectdeploymentdiagnostics Example
  slug: oracle-goldengate-collectdeploymentdiagnostics-example
- key_count: 6
  name: Oracle GoldenGate Createcertificate Example
  slug: oracle-goldengate-createcertificate-example
- key_count: 6
  name: Oracle GoldenGate Createcollectorpath Example
  slug: oracle-goldengate-createcollectorpath-example
- key_count: 6
  name: Oracle GoldenGate Createcomparepairs Example
  slug: oracle-goldengate-createcomparepairs-example
- key_count: 6
  name: Oracle GoldenGate Createconfigfile Example
  slug: oracle-goldengate-createconfigfile-example
- key_count: 6
  name: Oracle GoldenGate Createconnection Example
  slug: oracle-goldengate-createconnection-example
- key_count: 6
  name: Oracle GoldenGate Createconnectionassignment Example
  slug: oracle-goldengate-createconnectionassignment-example
- key_count: 6
  name: Oracle GoldenGate Createcredentialalias Example
  slug: oracle-goldengate-createcredentialalias-example
- key_count: 6
  name: Oracle GoldenGate Createdatabaseregistration Example
  slug: oracle-goldengate-createdatabaseregistration-example
- key_count: 6
  name: Oracle GoldenGate Createdatastream Example
  slug: oracle-goldengate-createdatastream-example
- key_count: 6
  name: Oracle GoldenGate Createdeployment Example
  slug: oracle-goldengate-createdeployment-example
- key_count: 6
  name: Oracle GoldenGate Createdeploymentbackup Example
  slug: oracle-goldengate-createdeploymentbackup-example
- key_count: 6
  name: Oracle GoldenGate Createdistributionpath Example
  slug: oracle-goldengate-createdistributionpath-example
- key_count: 6
  name: Oracle GoldenGate Createencryptionkey Example
  slug: oracle-goldengate-createencryptionkey-example
- key_count: 6
  name: Oracle GoldenGate Createextract Example
  slug: oracle-goldengate-createextract-example
- key_count: 6
  name: Oracle GoldenGate Creategroup Example
  slug: oracle-goldengate-creategroup-example
- key_count: 6
  name: Oracle GoldenGate Createheartbeattable Example
  slug: oracle-goldengate-createheartbeattable-example
- key_count: 6
  name: Oracle GoldenGate Createjob Example
  slug: oracle-goldengate-createjob-example
- key_count: 6
  name: Oracle GoldenGate Createmasterkeyversion Example
  slug: oracle-goldengate-createmasterkeyversion-example
- key_count: 6
  name: Oracle GoldenGate Createpipeline Example
  slug: oracle-goldengate-createpipeline-example
- key_count: 6
  name: Oracle GoldenGate Createprofile Example
  slug: oracle-goldengate-createprofile-example
- key_count: 6
  name: Oracle GoldenGate Createreplicat Example
  slug: oracle-goldengate-createreplicat-example
- key_count: 6
  name: Oracle GoldenGate Createservice Example
  slug: oracle-goldengate-createservice-example
- key_count: 6
  name: Oracle GoldenGate Createtask Example
  slug: oracle-goldengate-createtask-example
- key_count: 6
  name: Oracle GoldenGate Createuser Example
  slug: oracle-goldengate-createuser-example
- key_count: 6
  name: Oracle GoldenGate Createusergroup Example
  slug: oracle-goldengate-createusergroup-example
- key_count: 4
  name: Oracle GoldenGate Data Streams Rest Create Data Stream Request Example
  slug: oracle-goldengate-data-streams-rest-create-data-stream-request-example
- key_count: 9
  name: Oracle GoldenGate Data Streams Rest Data Stream Example
  slug: oracle-goldengate-data-streams-rest-data-stream-example
- key_count: 1
  name: Oracle GoldenGate Data Streams Rest Data Stream List Example
  slug: oracle-goldengate-data-streams-rest-data-stream-list-example
- key_count: 3
  name: Oracle GoldenGate Data Streams Rest Data Stream Summary Example
  slug: oracle-goldengate-data-streams-rest-data-stream-summary-example
- key_count: 2
  name: Oracle GoldenGate Data Streams Rest Error Response Example
  slug: oracle-goldengate-data-streams-rest-error-response-example
- key_count: 4
  name: Oracle GoldenGate Data Streams Rest Update Data Stream Request Example
  slug: oracle-goldengate-data-streams-rest-update-data-stream-request-example
- key_count: 6
  name: Oracle GoldenGate Describeapiversion Example
  slug: oracle-goldengate-describeapiversion-example
- key_count: 6
  name: Oracle GoldenGate Executecommand Example
  slug: oracle-goldengate-executecommand-example
- key_count: 6
  name: Oracle GoldenGate Exportconfiguration Example
  slug: oracle-goldengate-exportconfiguration-example
- key_count: 6
  name: Oracle GoldenGate Exportpipeline Example
  slug: oracle-goldengate-exportpipeline-example
- key_count: 6
  name: Oracle GoldenGate Generatecolumnmappings Example
  slug: oracle-goldengate-generatecolumnmappings-example
- key_count: 6
  name: Oracle GoldenGate Generatemappingobjects Example
  slug: oracle-goldengate-generatemappingobjects-example
- key_count: 6
  name: Oracle GoldenGate Getapiversions Example
  slug: oracle-goldengate-getapiversions-example
- key_count: 6
  name: Oracle GoldenGate Getasyncapispec Example
  slug: oracle-goldengate-getasyncapispec-example
- key_count: 6
  name: Oracle GoldenGate Getcachestatistics Example
  slug: oracle-goldengate-getcachestatistics-example
- key_count: 6
  name: Oracle GoldenGate Getcertificate Example
  slug: oracle-goldengate-getcertificate-example
- key_count: 6
  name: Oracle GoldenGate Getcollectorpath Example
  slug: oracle-goldengate-getcollectorpath-example
- key_count: 6
  name: Oracle GoldenGate Getcomparepair Example
  slug: oracle-goldengate-getcomparepair-example
- key_count: 6
  name: Oracle GoldenGate Getcomparepairstatistics Example
  slug: oracle-goldengate-getcomparepairstatistics-example
- key_count: 6
  name: Oracle GoldenGate Getcomparisonreport Example
  slug: oracle-goldengate-getcomparisonreport-example
- key_count: 6
  name: Oracle GoldenGate Getconfigfile Example
  slug: oracle-goldengate-getconfigfile-example
- key_count: 6
  name: Oracle GoldenGate Getconfigsummary Example
  slug: oracle-goldengate-getconfigsummary-example
- key_count: 6
  name: Oracle GoldenGate Getconnection Example
  slug: oracle-goldengate-getconnection-example
- key_count: 6
  name: Oracle GoldenGate Getconnectionassignment Example
  slug: oracle-goldengate-getconnectionassignment-example
- key_count: 6
  name: Oracle GoldenGate Getconnectionmetadata Example
  slug: oracle-goldengate-getconnectionmetadata-example
- key_count: 6
  name: Oracle GoldenGate Getconnectionstatus Example
  slug: oracle-goldengate-getconnectionstatus-example
- key_count: 6
  name: Oracle GoldenGate Getcredentialalias Example
  slug: oracle-goldengate-getcredentialalias-example
- key_count: 6
  name: Oracle GoldenGate Getcriticalevents Example
  slug: oracle-goldengate-getcriticalevents-example
- key_count: 6
  name: Oracle GoldenGate Getcurrentuser Example
  slug: oracle-goldengate-getcurrentuser-example
- key_count: 6
  name: Oracle GoldenGate Getdatabasenames Example
  slug: oracle-goldengate-getdatabasenames-example
- key_count: 6
  name: Oracle GoldenGate Getdatabaseregistration Example
  slug: oracle-goldengate-getdatabaseregistration-example
- key_count: 6
  name: Oracle GoldenGate Getdatabasetables Example
  slug: oracle-goldengate-getdatabasetables-example
- key_count: 6
  name: Oracle GoldenGate Getdatastream Example
  slug: oracle-goldengate-getdatastream-example
- key_count: 6
  name: Oracle GoldenGate Getdatatargettypeschema Example
  slug: oracle-goldengate-getdatatargettypeschema-example
- key_count: 6
  name: Oracle GoldenGate Getdeployment Example
  slug: oracle-goldengate-getdeployment-example
- key_count: 6
  name: Oracle GoldenGate Getdeploymentbackup Example
  slug: oracle-goldengate-getdeploymentbackup-example
- key_count: 6
  name: Oracle GoldenGate Getdistributionpath Example
  slug: oracle-goldengate-getdistributionpath-example
- key_count: 6
  name: Oracle GoldenGate Getdistributionpathstats Example
  slug: oracle-goldengate-getdistributionpathstats-example
- key_count: 6
  name: Oracle GoldenGate Getencryptionkey Example
  slug: oracle-goldengate-getencryptionkey-example
- key_count: 6
  name: Oracle GoldenGate Getextract Example
  slug: oracle-goldengate-getextract-example
- key_count: 6
  name: Oracle GoldenGate Getextractcheckpoints Example
  slug: oracle-goldengate-getextractcheckpoints-example
- key_count: 6
  name: Oracle GoldenGate Getextractdatabasestats Example
  slug: oracle-goldengate-getextractdatabasestats-example
- key_count: 6
  name: Oracle GoldenGate Getextracthistory Example
  slug: oracle-goldengate-getextracthistory-example
- key_count: 6
  name: Oracle GoldenGate Getextractreport Example
  slug: oracle-goldengate-getextractreport-example
- key_count: 6
  name: Oracle GoldenGate Getextractstatus Example
  slug: oracle-goldengate-getextractstatus-example
- key_count: 6
  name: Oracle GoldenGate Getgroup Example
  slug: oracle-goldengate-getgroup-example
- key_count: 6
  name: Oracle GoldenGate Getheartbeatentries Example
  slug: oracle-goldengate-getheartbeatentries-example
- key_count: 6
  name: Oracle GoldenGate Getheartbeatmetrics Example
  slug: oracle-goldengate-getheartbeatmetrics-example
- key_count: 6
  name: Oracle GoldenGate Getheartbeattable Example
  slug: oracle-goldengate-getheartbeattable-example
- key_count: 6
  name: Oracle GoldenGate Getjob Example
  slug: oracle-goldengate-getjob-example
- key_count: 6
  name: Oracle GoldenGate Getjobstatistics Example
  slug: oracle-goldengate-getjobstatistics-example
- key_count: 6
  name: Oracle GoldenGate Getlog Example
  slug: oracle-goldengate-getlog-example
- key_count: 6
  name: Oracle GoldenGate Getmessageexplanation Example
  slug: oracle-goldengate-getmessageexplanation-example
- key_count: 6
  name: Oracle GoldenGate Getoutofsyncdata Example
  slug: oracle-goldengate-getoutofsyncdata-example
- key_count: 6
  name: Oracle GoldenGate Getparameterinfo Example
  slug: oracle-goldengate-getparameterinfo-example
- key_count: 6
  name: Oracle GoldenGate Getpipeline Example
  slug: oracle-goldengate-getpipeline-example
- key_count: 6
  name: Oracle GoldenGate Getprocessmetrics Example
  slug: oracle-goldengate-getprocessmetrics-example
- key_count: 6
  name: Oracle GoldenGate Getprocessperformance Example
  slug: oracle-goldengate-getprocessperformance-example
- key_count: 6
  name: Oracle GoldenGate Getprofile Example
  slug: oracle-goldengate-getprofile-example
- key_count: 6
  name: Oracle GoldenGate Getrepairedrowdetails Example
  slug: oracle-goldengate-getrepairedrowdetails-example
- key_count: 6
  name: Oracle GoldenGate Getrepairreport Example
  slug: oracle-goldengate-getrepairreport-example
- key_count: 6
  name: Oracle GoldenGate Getrepairstatistics Example
  slug: oracle-goldengate-getrepairstatistics-example
- key_count: 6
  name: Oracle GoldenGate Getreplicat Example
  slug: oracle-goldengate-getreplicat-example
- key_count: 6
  name: Oracle GoldenGate Getreplicatcheckpoints Example
  slug: oracle-goldengate-getreplicatcheckpoints-example
- key_count: 6
  name: Oracle GoldenGate Getreplicatdatabasestats Example
  slug: oracle-goldengate-getreplicatdatabasestats-example
- key_count: 6
  name: Oracle GoldenGate Getreplicathistory Example
  slug: oracle-goldengate-getreplicathistory-example
- key_count: 6
  name: Oracle GoldenGate Getreplicatstats Example
  slug: oracle-goldengate-getreplicatstats-example
- key_count: 6
  name: Oracle GoldenGate Getreplicatstatus Example
  slug: oracle-goldengate-getreplicatstatus-example
- key_count: 6
  name: Oracle GoldenGate Getrequeststatus Example
  slug: oracle-goldengate-getrequeststatus-example
- key_count: 6
  name: Oracle GoldenGate Getserverconfiguration Example
  slug: oracle-goldengate-getserverconfiguration-example
- key_count: 6
  name: Oracle GoldenGate Getserverinfo Example
  slug: oracle-goldengate-getserverinfo-example
- key_count: 6
  name: Oracle GoldenGate Getserverlogs Example
  slug: oracle-goldengate-getserverlogs-example
- key_count: 6
  name: Oracle GoldenGate Getservice Example
  slug: oracle-goldengate-getservice-example
- key_count: 6
  name: Oracle GoldenGate Getservicehealth Example
  slug: oracle-goldengate-getservicehealth-example
- key_count: 6
  name: Oracle GoldenGate Getservicehealthcheck Example
  slug: oracle-goldengate-getservicehealthcheck-example
- key_count: 6
  name: Oracle GoldenGate Getservicehealthdetails Example
  slug: oracle-goldengate-getservicehealthdetails-example
- key_count: 6
  name: Oracle GoldenGate Gettask Example
  slug: oracle-goldengate-gettask-example
- key_count: 6
  name: Oracle GoldenGate Getuser Example
  slug: oracle-goldengate-getuser-example
- key_count: 6
  name: Oracle GoldenGate Getusergroup Example
  slug: oracle-goldengate-getusergroup-example
- key_count: 6
  name: Oracle GoldenGate Getworkrequest Example
  slug: oracle-goldengate-getworkrequest-example
- key_count: 6
  name: Oracle GoldenGate Importartifacts Example
  slug: oracle-goldengate-importartifacts-example
- key_count: 6
  name: Oracle GoldenGate Importconfiguration Example
  slug: oracle-goldengate-importconfiguration-example
- key_count: 6
  name: Oracle GoldenGate Importgoldengateparameterfile Example
  slug: oracle-goldengate-importgoldengateparameterfile-example
- key_count: 6
  name: Oracle GoldenGate Issueextractcommand Example
  slug: oracle-goldengate-issueextractcommand-example
- key_count: 6
  name: Oracle GoldenGate Issuereplicatcommand Example
  slug: oracle-goldengate-issuereplicatcommand-example
- key_count: 6
  name: Oracle GoldenGate Listbackgroundrequests Example
  slug: oracle-goldengate-listbackgroundrequests-example
- key_count: 6
  name: Oracle GoldenGate Listcertificates Example
  slug: oracle-goldengate-listcertificates-example
- key_count: 6
  name: Oracle GoldenGate Listcertificatetypes Example
  slug: oracle-goldengate-listcertificatetypes-example
- key_count: 6
  name: Oracle GoldenGate Listcollectorpaths Example
  slug: oracle-goldengate-listcollectorpaths-example
- key_count: 6
  name: Oracle GoldenGate Listconfigfiles Example
  slug: oracle-goldengate-listconfigfiles-example
- key_count: 6
  name: Oracle GoldenGate Listconfigtypes Example
  slug: oracle-goldengate-listconfigtypes-example
- key_count: 6
  name: Oracle GoldenGate Listconnectionassignments Example
  slug: oracle-goldengate-listconnectionassignments-example
- key_count: 6
  name: Oracle GoldenGate Listconnections Example
  slug: oracle-goldengate-listconnections-example
- key_count: 6
  name: Oracle GoldenGate Listcredentialdomains Example
  slug: oracle-goldengate-listcredentialdomains-example
- key_count: 6
  name: Oracle GoldenGate Listdatabaseregistrations Example
  slug: oracle-goldengate-listdatabaseregistrations-example
- key_count: 6
  name: Oracle GoldenGate Listdatastreams Example
  slug: oracle-goldengate-listdatastreams-example
- key_count: 6
  name: Oracle GoldenGate Listdatatargettypes Example
  slug: oracle-goldengate-listdatatargettypes-example
- key_count: 6
  name: Oracle GoldenGate Listdeploymentbackups Example
  slug: oracle-goldengate-listdeploymentbackups-example
- key_count: 6
  name: Oracle GoldenGate Listdeployments Example
  slug: oracle-goldengate-listdeployments-example
- key_count: 6
  name: Oracle GoldenGate Listdeploymentversions Example
  slug: oracle-goldengate-listdeploymentversions-example
- key_count: 6
  name: Oracle GoldenGate Listdistributionpaths Example
  slug: oracle-goldengate-listdistributionpaths-example
- key_count: 6
  name: Oracle GoldenGate Listdomainaliases Example
  slug: oracle-goldengate-listdomainaliases-example
- key_count: 6
  name: Oracle GoldenGate Listencryptionkeys Example
  slug: oracle-goldengate-listencryptionkeys-example
- key_count: 6
  name: Oracle GoldenGate Listextractlogs Example
  slug: oracle-goldengate-listextractlogs-example
- key_count: 6
  name: Oracle GoldenGate Listextractreports Example
  slug: oracle-goldengate-listextractreports-example
- key_count: 6
  name: Oracle GoldenGate Listextracts Example
  slug: oracle-goldengate-listextracts-example
- key_count: 6
  name: Oracle GoldenGate Listextracttrails Example
  slug: oracle-goldengate-listextracttrails-example
- key_count: 6
  name: Oracle GoldenGate Listgroups Example
  slug: oracle-goldengate-listgroups-example
- key_count: 6
  name: Oracle GoldenGate Listjobs Example
  slug: oracle-goldengate-listjobs-example
- key_count: 6
  name: Oracle GoldenGate Listlogs Example
  slug: oracle-goldengate-listlogs-example
- key_count: 6
  name: Oracle GoldenGate Listmasterkeyversions Example
  slug: oracle-goldengate-listmasterkeyversions-example
- key_count: 6
  name: Oracle GoldenGate Listmessagecodes Example
  slug: oracle-goldengate-listmessagecodes-example
- key_count: 6
  name: Oracle GoldenGate Listmessages Example
  slug: oracle-goldengate-listmessages-example
- key_count: 6
  name: Oracle GoldenGate Listmonitoringmessages Example
  slug: oracle-goldengate-listmonitoringmessages-example
- key_count: 6
  name: Oracle GoldenGate Listparameters Example
  slug: oracle-goldengate-listparameters-example
- key_count: 6
  name: Oracle GoldenGate Listpipelines Example
  slug: oracle-goldengate-listpipelines-example
- key_count: 6
  name: Oracle GoldenGate Listprocessmetrics Example
  slug: oracle-goldengate-listprocessmetrics-example
- key_count: 6
  name: Oracle GoldenGate Listprofiles Example
  slug: oracle-goldengate-listprofiles-example
- key_count: 6
  name: Oracle GoldenGate Listreplicatreports Example
  slug: oracle-goldengate-listreplicatreports-example
- key_count: 6
  name: Oracle GoldenGate Listreplicats Example
  slug: oracle-goldengate-listreplicats-example
- key_count: 6
  name: Oracle GoldenGate Listservices Example
  slug: oracle-goldengate-listservices-example
- key_count: 6
  name: Oracle GoldenGate Liststatuschanges Example
  slug: oracle-goldengate-liststatuschanges-example
- key_count: 6
  name: Oracle GoldenGate Listtasks Example
  slug: oracle-goldengate-listtasks-example
- key_count: 6
  name: Oracle GoldenGate Listtrails Example
  slug: oracle-goldengate-listtrails-example
- key_count: 6
  name: Oracle GoldenGate Listusergroups Example
  slug: oracle-goldengate-listusergroups-example
- key_count: 6
  name: Oracle GoldenGate Listuserroles Example
  slug: oracle-goldengate-listuserroles-example
- key_count: 6
  name: Oracle GoldenGate Listusers Example
  slug: oracle-goldengate-listusers-example
- key_count: 6
  name: Oracle GoldenGate Listworkrequesterrors Example
  slug: oracle-goldengate-listworkrequesterrors-example
- key_count: 6
  name: Oracle GoldenGate Listworkrequestlogs Example
  slug: oracle-goldengate-listworkrequestlogs-example
- key_count: 6
  name: Oracle GoldenGate Listworkrequests Example
  slug: oracle-goldengate-listworkrequests-example
- key_count: 6
  name: Oracle GoldenGate Login Example
  slug: oracle-goldengate-login-example
- key_count: 6
  name: Oracle GoldenGate Manageschemasupplementallogging Example
  slug: oracle-goldengate-manageschemasupplementallogging-example
- key_count: 6
  name: Oracle GoldenGate Managetablesupplementallogging Example
  slug: oracle-goldengate-managetablesupplementallogging-example
- key_count: 6
  name: Oracle GoldenGate Modifylogproperties Example
  slug: oracle-goldengate-modifylogproperties-example
- key_count: 6
  name: Oracle GoldenGate Publishpipeline Example
  slug: oracle-goldengate-publishpipeline-example
- key_count: 6
  name: Oracle GoldenGate Repairjob Example
  slug: oracle-goldengate-repairjob-example
- key_count: 6
  name: Oracle GoldenGate Replacecomparepair Example
  slug: oracle-goldengate-replacecomparepair-example
- key_count: 6
  name: Oracle GoldenGate Replaceconfigfile Example
  slug: oracle-goldengate-replaceconfigfile-example
- key_count: 6
  name: Oracle GoldenGate Replaceconnection Example
  slug: oracle-goldengate-replaceconnection-example
- key_count: 6
  name: Oracle GoldenGate Replacecredentialalias Example
  slug: oracle-goldengate-replacecredentialalias-example
- key_count: 6
  name: Oracle GoldenGate Replacejob Example
  slug: oracle-goldengate-replacejob-example
- key_count: 6
  name: Oracle GoldenGate Replaceuser Example
  slug: oracle-goldengate-replaceuser-example
- key_count: 6
  name: Oracle GoldenGate Replaceusergroup Example
  slug: oracle-goldengate-replaceusergroup-example
- key_count: 6
  name: Oracle GoldenGate Resetprofile Example
  slug: oracle-goldengate-resetprofile-example
- key_count: 6
  name: Oracle GoldenGate Resetserverconfiguration Example
  slug: oracle-goldengate-resetserverconfiguration-example
- key_count: 4
  name: Oracle GoldenGate Rest Api Version Details Example
  slug: oracle-goldengate-rest-api-version-details-example
- key_count: 1
  name: Oracle GoldenGate Rest Api Version List Example
  slug: oracle-goldengate-rest-api-version-list-example
- key_count: 1
  name: Oracle GoldenGate Rest Bulk Create Users Request Example
  slug: oracle-goldengate-rest-bulk-create-users-request-example
- key_count: 4
  name: Oracle GoldenGate Rest Cache Statistics Example
  slug: oracle-goldengate-rest-cache-statistics-example
- key_count: 6
  name: Oracle GoldenGate Rest Certificate Example
  slug: oracle-goldengate-rest-certificate-example
- key_count: 1
  name: Oracle GoldenGate Rest Certificate Name List Example
  slug: oracle-goldengate-rest-certificate-name-list-example
- key_count: 1
  name: Oracle GoldenGate Rest Certificate Type List Example
  slug: oracle-goldengate-rest-certificate-type-list-example
- key_count: 3
  name: Oracle GoldenGate Rest Checkpoints Example
  slug: oracle-goldengate-rest-checkpoints-example
- key_count: 4
  name: Oracle GoldenGate Rest Collector Path Example
  slug: oracle-goldengate-rest-collector-path-example
- key_count: 1
  name: Oracle GoldenGate Rest Collector Path List Example
  slug: oracle-goldengate-rest-collector-path-list-example
- key_count: 2
  name: Oracle GoldenGate Rest Collector Path Summary Example
  slug: oracle-goldengate-rest-collector-path-summary-example
- key_count: 1
  name: Oracle GoldenGate Rest Command Response Example
  slug: oracle-goldengate-rest-command-response-example
- key_count: 1
  name: Oracle GoldenGate Rest Config File Content Example
  slug: oracle-goldengate-rest-config-file-content-example
- key_count: 3
  name: Oracle GoldenGate Rest Config File Example
  slug: oracle-goldengate-rest-config-file-example
- key_count: 1
  name: Oracle GoldenGate Rest Config File List Example
  slug: oracle-goldengate-rest-config-file-list-example
- key_count: 5
  name: Oracle GoldenGate Rest Config Summary Example
  slug: oracle-goldengate-rest-config-summary-example
- key_count: 1
  name: Oracle GoldenGate Rest Config Type List Example
  slug: oracle-goldengate-rest-config-type-list-example
- key_count: 1
  name: Oracle GoldenGate Rest Connection List Example
  slug: oracle-goldengate-rest-connection-list-example
- key_count: 2
  name: Oracle GoldenGate Rest Create Collector Path Request Example
  slug: oracle-goldengate-rest-create-collector-path-request-example
- key_count: 3
  name: Oracle GoldenGate Rest Create Connection Request Example
  slug: oracle-goldengate-rest-create-connection-request-example
- key_count: 2
  name: Oracle GoldenGate Rest Create Credential Alias Request Example
  slug: oracle-goldengate-rest-create-credential-alias-request-example
- key_count: 4
  name: Oracle GoldenGate Rest Create Deployment Request Example
  slug: oracle-goldengate-rest-create-deployment-request-example
- key_count: 4
  name: Oracle GoldenGate Rest Create Distribution Path Request Example
  slug: oracle-goldengate-rest-create-distribution-path-request-example
- key_count: 8
  name: Oracle GoldenGate Rest Create Extract Request Example
  slug: oracle-goldengate-rest-create-extract-request-example
- key_count: 4
  name: Oracle GoldenGate Rest Create Heartbeat Table Request Example
  slug: oracle-goldengate-rest-create-heartbeat-table-request-example
- key_count: 7
  name: Oracle GoldenGate Rest Create Replicat Request Example
  slug: oracle-goldengate-rest-create-replicat-request-example
- key_count: 3
  name: Oracle GoldenGate Rest Create Service Request Example
  slug: oracle-goldengate-rest-create-service-request-example
- key_count: 3
  name: Oracle GoldenGate Rest Create Task Request Example
  slug: oracle-goldengate-rest-create-task-request-example
- key_count: 2
  name: Oracle GoldenGate Rest Create User Request Example
  slug: oracle-goldengate-rest-create-user-request-example
- key_count: 3
  name: Oracle GoldenGate Rest Credential Alias Example
  slug: oracle-goldengate-rest-credential-alias-example
- key_count: 1
  name: Oracle GoldenGate Rest Credential Alias List Example
  slug: oracle-goldengate-rest-credential-alias-list-example
- key_count: 1
  name: Oracle GoldenGate Rest Credential Domain List Example
  slug: oracle-goldengate-rest-credential-domain-list-example
- key_count: 4
  name: Oracle GoldenGate Rest Database Connection Example
  slug: oracle-goldengate-rest-database-connection-example
- key_count: 1
  name: Oracle GoldenGate Rest Database Name List Example
  slug: oracle-goldengate-rest-database-name-list-example
- key_count: 6
  name: Oracle GoldenGate Rest Database Statistics Example
  slug: oracle-goldengate-rest-database-statistics-example
- key_count: 7
  name: Oracle GoldenGate Rest Deployment Example
  slug: oracle-goldengate-rest-deployment-example
- key_count: 1
  name: Oracle GoldenGate Rest Deployment List Example
  slug: oracle-goldengate-rest-deployment-list-example
- key_count: 3
  name: Oracle GoldenGate Rest Deployment Summary Example
  slug: oracle-goldengate-rest-deployment-summary-example
- key_count: 6
  name: Oracle GoldenGate Rest Distribution Path Example
  slug: oracle-goldengate-rest-distribution-path-example
- key_count: 1
  name: Oracle GoldenGate Rest Distribution Path List Example
  slug: oracle-goldengate-rest-distribution-path-list-example
- key_count: 4
  name: Oracle GoldenGate Rest Distribution Path Summary Example
  slug: oracle-goldengate-rest-distribution-path-summary-example
- key_count: 3
  name: Oracle GoldenGate Rest Encryption Key Example
  slug: oracle-goldengate-rest-encryption-key-example
- key_count: 1
  name: Oracle GoldenGate Rest Encryption Key List Example
  slug: oracle-goldengate-rest-encryption-key-list-example
- key_count: 3
  name: Oracle GoldenGate Rest Error Response Example
  slug: oracle-goldengate-rest-error-response-example
- key_count: 1
  name: Oracle GoldenGate Rest Event List Example
  slug: oracle-goldengate-rest-event-list-example
- key_count: 1
  name: Oracle GoldenGate Rest Execute Command Request Example
  slug: oracle-goldengate-rest-execute-command-request-example
- key_count: 10
  name: Oracle GoldenGate Rest Extract Example
  slug: oracle-goldengate-rest-extract-example
- key_count: 1
  name: Oracle GoldenGate Rest Extract List Example
  slug: oracle-goldengate-rest-extract-list-example
- key_count: 4
  name: Oracle GoldenGate Rest Extract Summary Example
  slug: oracle-goldengate-rest-extract-summary-example
- key_count: 1
  name: Oracle GoldenGate Rest Extract Trail List Example
  slug: oracle-goldengate-rest-extract-trail-list-example
- key_count: 3
  name: Oracle GoldenGate Rest Health Check Summary Example
  slug: oracle-goldengate-rest-health-check-summary-example
- key_count: 1
  name: Oracle GoldenGate Rest Heartbeat Entries Example
  slug: oracle-goldengate-rest-heartbeat-entries-example
- key_count: 3
  name: Oracle GoldenGate Rest Heartbeat Metrics Example
  slug: oracle-goldengate-rest-heartbeat-metrics-example
- key_count: 5
  name: Oracle GoldenGate Rest Heartbeat Table Example
  slug: oracle-goldengate-rest-heartbeat-table-example
- key_count: 3
  name: Oracle GoldenGate Rest Link Example
  slug: oracle-goldengate-rest-link-example
- key_count: 3
  name: Oracle GoldenGate Rest Log Content Example
  slug: oracle-goldengate-rest-log-content-example
- key_count: 1
  name: Oracle GoldenGate Rest Log List Example
  slug: oracle-goldengate-rest-log-list-example
- key_count: 3
  name: Oracle GoldenGate Rest Master Key Version Example
  slug: oracle-goldengate-rest-master-key-version-example
- key_count: 1
  name: Oracle GoldenGate Rest Master Key Version List Example
  slug: oracle-goldengate-rest-master-key-version-list-example
- key_count: 1
  name: Oracle GoldenGate Rest Message Code List Example
  slug: oracle-goldengate-rest-message-code-list-example
- key_count: 4
  name: Oracle GoldenGate Rest Message Explanation Example
  slug: oracle-goldengate-rest-message-explanation-example
- key_count: 1
  name: Oracle GoldenGate Rest Message List Example
  slug: oracle-goldengate-rest-message-list-example
- key_count: 1
  name: Oracle GoldenGate Rest Modify Log Request Example
  slug: oracle-goldengate-rest-modify-log-request-example
- key_count: 1
  name: Oracle GoldenGate Rest Monitoring Message List Example
  slug: oracle-goldengate-rest-monitoring-message-list-example
- key_count: 5
  name: Oracle GoldenGate Rest Parameter Info Example
  slug: oracle-goldengate-rest-parameter-info-example
- key_count: 1
  name: Oracle GoldenGate Rest Parameter Name List Example
  slug: oracle-goldengate-rest-parameter-name-list-example
- key_count: 4
  name: Oracle GoldenGate Rest Path Statistics Example
  slug: oracle-goldengate-rest-path-statistics-example
- key_count: 2
  name: Oracle GoldenGate Rest Process Command Example
  slug: oracle-goldengate-rest-process-command-example
- key_count: 2
  name: Oracle GoldenGate Rest Process History Example
  slug: oracle-goldengate-rest-process-history-example
- key_count: 8
  name: Oracle GoldenGate Rest Process Metrics Example
  slug: oracle-goldengate-rest-process-metrics-example
- key_count: 1
  name: Oracle GoldenGate Rest Process Metrics List Example
  slug: oracle-goldengate-rest-process-metrics-list-example
- key_count: 4
  name: Oracle GoldenGate Rest Process Performance Example
  slug: oracle-goldengate-rest-process-performance-example
- key_count: 5
  name: Oracle GoldenGate Rest Process Status Example
  slug: oracle-goldengate-rest-process-status-example
- key_count: 8
  name: Oracle GoldenGate Rest Replicat Example
  slug: oracle-goldengate-rest-replicat-example
- key_count: 1
  name: Oracle GoldenGate Rest Replicat List Example
  slug: oracle-goldengate-rest-replicat-list-example
- key_count: 3
  name: Oracle GoldenGate Rest Replicat Summary Example
  slug: oracle-goldengate-rest-replicat-summary-example
- key_count: 2
  name: Oracle GoldenGate Rest Report Example
  slug: oracle-goldengate-rest-report-example
- key_count: 1
  name: Oracle GoldenGate Rest Report List Example
  slug: oracle-goldengate-rest-report-list-example
- key_count: 1
  name: Oracle GoldenGate Rest Request List Example
  slug: oracle-goldengate-rest-request-list-example
- key_count: 5
  name: Oracle GoldenGate Rest Request Status Example
  slug: oracle-goldengate-rest-request-status-example
- key_count: 1
  name: Oracle GoldenGate Rest Role List Example
  slug: oracle-goldengate-rest-role-list-example
- key_count: 5
  name: Oracle GoldenGate Rest Service Example
  slug: oracle-goldengate-rest-service-example
- key_count: 2
  name: Oracle GoldenGate Rest Service Health Details Example
  slug: oracle-goldengate-rest-service-health-details-example
- key_count: 1
  name: Oracle GoldenGate Rest Service List Example
  slug: oracle-goldengate-rest-service-list-example
- key_count: 4
  name: Oracle GoldenGate Rest Service Summary Example
  slug: oracle-goldengate-rest-service-summary-example
- key_count: 1
  name: Oracle GoldenGate Rest Status Change List Example
  slug: oracle-goldengate-rest-status-change-list-example
- key_count: 1
  name: Oracle GoldenGate Rest Table List Example
  slug: oracle-goldengate-rest-table-list-example
- key_count: 5
  name: Oracle GoldenGate Rest Task Example
  slug: oracle-goldengate-rest-task-example
- key_count: 1
  name: Oracle GoldenGate Rest Task List Example
  slug: oracle-goldengate-rest-task-list-example
- key_count: 3
  name: Oracle GoldenGate Rest Task Summary Example
  slug: oracle-goldengate-rest-task-summary-example
- key_count: 1
  name: Oracle GoldenGate Rest Trail List Example
  slug: oracle-goldengate-rest-trail-list-example
- key_count: 2
  name: Oracle GoldenGate Rest Trandata Request Example
  slug: oracle-goldengate-rest-trandata-request-example
- key_count: 2
  name: Oracle GoldenGate Rest Trandata Response Example
  slug: oracle-goldengate-rest-trandata-response-example
- key_count: 3
  name: Oracle GoldenGate Rest Update Collector Path Request Example
  slug: oracle-goldengate-rest-update-collector-path-request-example
- key_count: 3
  name: Oracle GoldenGate Rest Update Deployment Request Example
  slug: oracle-goldengate-rest-update-deployment-request-example
- key_count: 3
  name: Oracle GoldenGate Rest Update Distribution Path Request Example
  slug: oracle-goldengate-rest-update-distribution-path-request-example
- key_count: 5
  name: Oracle GoldenGate Rest Update Extract Request Example
  slug: oracle-goldengate-rest-update-extract-request-example
- key_count: 3
  name: Oracle GoldenGate Rest Update Heartbeat Table Request Example
  slug: oracle-goldengate-rest-update-heartbeat-table-request-example
- key_count: 5
  name: Oracle GoldenGate Rest Update Replicat Request Example
  slug: oracle-goldengate-rest-update-replicat-request-example
- key_count: 3
  name: Oracle GoldenGate Rest Update Service Request Example
  slug: oracle-goldengate-rest-update-service-request-example
- key_count: 3
  name: Oracle GoldenGate Rest Update Task Request Example
  slug: oracle-goldengate-rest-update-task-request-example
- key_count: 2
  name: Oracle GoldenGate Rest Update User Request Example
  slug: oracle-goldengate-rest-update-user-request-example
- key_count: 3
  name: Oracle GoldenGate Rest User Example
  slug: oracle-goldengate-rest-user-example
- key_count: 1
  name: Oracle GoldenGate Rest User List Example
  slug: oracle-goldengate-rest-user-list-example
- key_count: 2
  name: Oracle GoldenGate Rest Validation Result Example
  slug: oracle-goldengate-rest-validation-result-example
- key_count: 6
  name: Oracle GoldenGate Restoredeployment Example
  slug: oracle-goldengate-restoredeployment-example
- key_count: 6
  name: Oracle GoldenGate Runjob Example
  slug: oracle-goldengate-runjob-example
- key_count: 6
  name: Oracle GoldenGate Startdeployment Example
  slug: oracle-goldengate-startdeployment-example
- key_count: 6
  name: Oracle GoldenGate Stopdeployment Example
  slug: oracle-goldengate-stopdeployment-example
- key_count: 6
  name: Oracle GoldenGate Stopjob Example
  slug: oracle-goldengate-stopjob-example
- key_count: 3
  name: Oracle GoldenGate Stream Analytics Rest Artifact Import Example
  slug: oracle-goldengate-stream-analytics-rest-artifact-import-example
- key_count: 2
  name: Oracle GoldenGate Stream Analytics Rest Create User Request Example
  slug: oracle-goldengate-stream-analytics-rest-create-user-request-example
- key_count: 2
  name: Oracle GoldenGate Stream Analytics Rest Error Response Example
  slug: oracle-goldengate-stream-analytics-rest-error-response-example
- key_count: 3
  name: Oracle GoldenGate Stream Analytics Rest Import Result Example
  slug: oracle-goldengate-stream-analytics-rest-import-result-example
- key_count: 10
  name: Oracle GoldenGate Stream Analytics Rest Pipeline Example
  slug: oracle-goldengate-stream-analytics-rest-pipeline-example
- key_count: 3
  name: Oracle GoldenGate Stream Analytics Rest Pipeline Export Example
  slug: oracle-goldengate-stream-analytics-rest-pipeline-export-example
- key_count: 1
  name: Oracle GoldenGate Stream Analytics Rest Pipeline List Example
  slug: oracle-goldengate-stream-analytics-rest-pipeline-list-example
- key_count: 4
  name: Oracle GoldenGate Stream Analytics Rest Pipeline Source Example
  slug: oracle-goldengate-stream-analytics-rest-pipeline-source-example
- key_count: 4
  name: Oracle GoldenGate Stream Analytics Rest Pipeline Stage Example
  slug: oracle-goldengate-stream-analytics-rest-pipeline-stage-example
- key_count: 4
  name: Oracle GoldenGate Stream Analytics Rest Pipeline Target Example
  slug: oracle-goldengate-stream-analytics-rest-pipeline-target-example
- key_count: 1
  name: Oracle GoldenGate Stream Analytics Rest Publish Pipeline Request Example
  slug: oracle-goldengate-stream-analytics-rest-publish-pipeline-request-example
- key_count: 2
  name: Oracle GoldenGate Stream Analytics Rest Update User Request Example
  slug: oracle-goldengate-stream-analytics-rest-update-user-request-example
- key_count: 3
  name: Oracle GoldenGate Stream Analytics Rest User Example
  slug: oracle-goldengate-stream-analytics-rest-user-example
- key_count: 1
  name: Oracle GoldenGate Stream Analytics Rest User List Example
  slug: oracle-goldengate-stream-analytics-rest-user-list-example
- key_count: 6
  name: Oracle GoldenGate Unpublishpipeline Example
  slug: oracle-goldengate-unpublishpipeline-example
- key_count: 6
  name: Oracle GoldenGate Updateasyncapispec Example
  slug: oracle-goldengate-updateasyncapispec-example
- key_count: 6
  name: Oracle GoldenGate Updatecollectorpath Example
  slug: oracle-goldengate-updatecollectorpath-example
- key_count: 6
  name: Oracle GoldenGate Updateconnection Example
  slug: oracle-goldengate-updateconnection-example
- key_count: 6
  name: Oracle GoldenGate Updatedatabaseregistration Example
  slug: oracle-goldengate-updatedatabaseregistration-example
- key_count: 6
  name: Oracle GoldenGate Updatedatastream Example
  slug: oracle-goldengate-updatedatastream-example
- key_count: 6
  name: Oracle GoldenGate Updatedeployment Example
  slug: oracle-goldengate-updatedeployment-example
- key_count: 6
  name: Oracle GoldenGate Updatedistributionpath Example
  slug: oracle-goldengate-updatedistributionpath-example
- key_count: 6
  name: Oracle GoldenGate Updateextract Example
  slug: oracle-goldengate-updateextract-example
- key_count: 6
  name: Oracle GoldenGate Updategroup Example
  slug: oracle-goldengate-updategroup-example
- key_count: 6
  name: Oracle GoldenGate Updateheartbeattable Example
  slug: oracle-goldengate-updateheartbeattable-example
- key_count: 6
  name: Oracle GoldenGate Updatepipeline Example
  slug: oracle-goldengate-updatepipeline-example
- key_count: 6
  name: Oracle GoldenGate Updateprofile Example
  slug: oracle-goldengate-updateprofile-example
- key_count: 6
  name: Oracle GoldenGate Updatereplicat Example
  slug: oracle-goldengate-updatereplicat-example
- key_count: 6
  name: Oracle GoldenGate Updateserverconfiguration Example
  slug: oracle-goldengate-updateserverconfiguration-example
- key_count: 6
  name: Oracle GoldenGate Updateservice Example
  slug: oracle-goldengate-updateservice-example
- key_count: 6
  name: Oracle GoldenGate Updatetask Example
  slug: oracle-goldengate-updatetask-example
- key_count: 6
  name: Oracle GoldenGate Updateuser Example
  slug: oracle-goldengate-updateuser-example
- key_count: 6
  name: Oracle GoldenGate Upgradedeployment Example
  slug: oracle-goldengate-upgradedeployment-example
- key_count: 6
  name: Oracle GoldenGate Validateagentconnection Example
  slug: oracle-goldengate-validateagentconnection-example
- key_count: 6
  name: Oracle GoldenGate Validatecomparepair Example
  slug: oracle-goldengate-validatecomparepair-example
- key_count: 6
  name: Oracle GoldenGate Validatecredentialalias Example
  slug: oracle-goldengate-validatecredentialalias-example
- key_count: 6
  name: Oracle GoldenGate Validatedatabaseconnection Example
  slug: oracle-goldengate-validatedatabaseconnection-example
- key_count: 6
  name: Oracle GoldenGate Validategroup Example
  slug: oracle-goldengate-validategroup-example
- key_count: 1
  name: Oracle GoldenGate Veridata Rest Clone Group Request Example
  slug: oracle-goldengate-veridata-rest-clone-group-request-example
- key_count: 3
  name: Oracle GoldenGate Veridata Rest Column Mapping Example
  slug: oracle-goldengate-veridata-rest-column-mapping-example
- key_count: 1
  name: Oracle GoldenGate Veridata Rest Column Mapping List Example
  slug: oracle-goldengate-veridata-rest-column-mapping-list-example
- key_count: 8
  name: Oracle GoldenGate Veridata Rest Compare Pair Example
  slug: oracle-goldengate-veridata-rest-compare-pair-example
- key_count: 1
  name: Oracle GoldenGate Veridata Rest Compare Pair List Example
  slug: oracle-goldengate-veridata-rest-compare-pair-list-example
- key_count: 1
  name: Oracle GoldenGate Veridata Rest Compare Pair Statistics List Example
  slug: oracle-goldengate-veridata-rest-compare-pair-statistics-list-example
- key_count: 6
  name: Oracle GoldenGate Veridata Rest Comparison Report Example
  slug: oracle-goldengate-veridata-rest-comparison-report-example
- key_count: 10
  name: Oracle GoldenGate Veridata Rest Connection Example
  slug: oracle-goldengate-veridata-rest-connection-example
- key_count: 1
  name: Oracle GoldenGate Veridata Rest Connection List Example
  slug: oracle-goldengate-veridata-rest-connection-list-example
- key_count: 1
  name: Oracle GoldenGate Veridata Rest Connection Metadata Example
  slug: oracle-goldengate-veridata-rest-connection-metadata-example
- key_count: 3
  name: Oracle GoldenGate Veridata Rest Connection Status Example
  slug: oracle-goldengate-veridata-rest-connection-status-example
- key_count: 1
  name: Oracle GoldenGate Veridata Rest Create Compare Pairs Request Example
  slug: oracle-goldengate-veridata-rest-create-compare-pairs-request-example
- key_count: 11
  name: Oracle GoldenGate Veridata Rest Create Connection Request Example
  slug: oracle-goldengate-veridata-rest-create-connection-request-example
- key_count: 5
  name: Oracle GoldenGate Veridata Rest Create Group Request Example
  slug: oracle-goldengate-veridata-rest-create-group-request-example
- key_count: 4
  name: Oracle GoldenGate Veridata Rest Create Job Request Example
  slug: oracle-goldengate-veridata-rest-create-job-request-example
- key_count: 5
  name: Oracle GoldenGate Veridata Rest Create Profile Request Example
  slug: oracle-goldengate-veridata-rest-create-profile-request-example
- key_count: 3
  name: Oracle GoldenGate Veridata Rest Create User Group Request Example
  slug: oracle-goldengate-veridata-rest-create-user-group-request-example
- key_count: 7
  name: Oracle GoldenGate Veridata Rest Create User Request Example
  slug: oracle-goldengate-veridata-rest-create-user-request-example
- key_count: 2
  name: Oracle GoldenGate Veridata Rest Error Response Example
  slug: oracle-goldengate-veridata-rest-error-response-example
- key_count: 7
  name: Oracle GoldenGate Veridata Rest Group Example
  slug: oracle-goldengate-veridata-rest-group-example
- key_count: 1
  name: Oracle GoldenGate Veridata Rest Group List Example
  slug: oracle-goldengate-veridata-rest-group-list-example
- key_count: 3
  name: Oracle GoldenGate Veridata Rest Import Result Example
  slug: oracle-goldengate-veridata-rest-import-result-example
- key_count: 6
  name: Oracle GoldenGate Veridata Rest Job Example
  slug: oracle-goldengate-veridata-rest-job-example
- key_count: 5
  name: Oracle GoldenGate Veridata Rest Job Execution Example
  slug: oracle-goldengate-veridata-rest-job-execution-example
- key_count: 1
  name: Oracle GoldenGate Veridata Rest Job List Example
  slug: oracle-goldengate-veridata-rest-job-list-example
- key_count: 1
  name: Oracle GoldenGate Veridata Rest Job Statistics List Example
  slug: oracle-goldengate-veridata-rest-job-statistics-list-example
- key_count: 3
  name: Oracle GoldenGate Veridata Rest Login Response Example
  slug: oracle-goldengate-veridata-rest-login-response-example
- key_count: 1
  name: Oracle GoldenGate Veridata Rest Mapping Object List Example
  slug: oracle-goldengate-veridata-rest-mapping-object-list-example
- key_count: 3
  name: Oracle GoldenGate Veridata Rest Mapping Rules Request Example
  slug: oracle-goldengate-veridata-rest-mapping-rules-request-example
- key_count: 2
  name: Oracle GoldenGate Veridata Rest Metadata Request Example
  slug: oracle-goldengate-veridata-rest-metadata-request-example
- key_count: 2
  name: Oracle GoldenGate Veridata Rest Out Of Sync Data Example
  slug: oracle-goldengate-veridata-rest-out-of-sync-data-example
- key_count: 7
  name: Oracle GoldenGate Veridata Rest Profile Example
  slug: oracle-goldengate-veridata-rest-profile-example
- key_count: 1
  name: Oracle GoldenGate Veridata Rest Profile List Example
  slug: oracle-goldengate-veridata-rest-profile-list-example
- key_count: 3
  name: Oracle GoldenGate Veridata Rest Repair Execution Example
  slug: oracle-goldengate-veridata-rest-repair-execution-example
- key_count: 1
  name: Oracle GoldenGate Veridata Rest Repair Job Request Example
  slug: oracle-goldengate-veridata-rest-repair-job-request-example
- key_count: 6
  name: Oracle GoldenGate Veridata Rest Repair Report Example
  slug: oracle-goldengate-veridata-rest-repair-report-example
- key_count: 1
  name: Oracle GoldenGate Veridata Rest Repair Statistics List Example
  slug: oracle-goldengate-veridata-rest-repair-statistics-list-example
- key_count: 2
  name: Oracle GoldenGate Veridata Rest Repaired Row Details Example
  slug: oracle-goldengate-veridata-rest-repaired-row-details-example
- key_count: 5
  name: Oracle GoldenGate Veridata Rest Replace Compare Pair Request Example
  slug: oracle-goldengate-veridata-rest-replace-compare-pair-request-example
- key_count: 4
  name: Oracle GoldenGate Veridata Rest Replace Job Request Example
  slug: oracle-goldengate-veridata-rest-replace-job-request-example
- key_count: 3
  name: Oracle GoldenGate Veridata Rest Replace User Group Request Example
  slug: oracle-goldengate-veridata-rest-replace-user-group-request-example
- key_count: 5
  name: Oracle GoldenGate Veridata Rest Replace User Request Example
  slug: oracle-goldengate-veridata-rest-replace-user-request-example
- key_count: 1
  name: Oracle GoldenGate Veridata Rest Run Job Request Example
  slug: oracle-goldengate-veridata-rest-run-job-request-example
- key_count: 4
  name: Oracle GoldenGate Veridata Rest Server Configuration Example
  slug: oracle-goldengate-veridata-rest-server-configuration-example
- key_count: 4
  name: Oracle GoldenGate Veridata Rest Server Info Example
  slug: oracle-goldengate-veridata-rest-server-info-example
- key_count: 1
  name: Oracle GoldenGate Veridata Rest Server Logs Example
  slug: oracle-goldengate-veridata-rest-server-logs-example
- key_count: 6
  name: Oracle GoldenGate Veridata Rest Update Connection Request Example
  slug: oracle-goldengate-veridata-rest-update-connection-request-example
- key_count: 3
  name: Oracle GoldenGate Veridata Rest Update Group Request Example
  slug: oracle-goldengate-veridata-rest-update-group-request-example
- key_count: 4
  name: Oracle GoldenGate Veridata Rest Update Profile Request Example
  slug: oracle-goldengate-veridata-rest-update-profile-request-example
- key_count: 3
  name: Oracle GoldenGate Veridata Rest Update Server Configuration Request Example
  slug: oracle-goldengate-veridata-rest-update-server-configuration-request-example
- key_count: 7
  name: Oracle GoldenGate Veridata Rest User Example
  slug: oracle-goldengate-veridata-rest-user-example
- key_count: 4
  name: Oracle GoldenGate Veridata Rest User Group Example
  slug: oracle-goldengate-veridata-rest-user-group-example
- key_count: 1
  name: Oracle GoldenGate Veridata Rest User Group List Example
  slug: oracle-goldengate-veridata-rest-user-group-list-example
- key_count: 1
  name: Oracle GoldenGate Veridata Rest User List Example
  slug: oracle-goldengate-veridata-rest-user-list-example
- key_count: 2
  name: Oracle GoldenGate Veridata Rest Validate Connection Request Example
  slug: oracle-goldengate-veridata-rest-validate-connection-request-example
- key_count: 6
  name: Oracle GoldenGate Veridata Rest Validate Database Request Example
  slug: oracle-goldengate-veridata-rest-validate-database-request-example
- key_count: 2
  name: Oracle GoldenGate Veridata Rest Validation Result Example
  slug: oracle-goldengate-veridata-rest-validation-result-example
features:
- Real-time data replication across heterogeneous databases
- Change data capture (CDC) with minimal impact on source systems
- Zero-downtime migration and database upgrades
- Multi-cloud and hybrid cloud data integration
- Bidirectional replication for active-active architectures
- Stream analytics for real-time event processing
- Data verification and repair with Veridata
- Big data target support including Kafka, HDFS, and MongoDB
finops:
- has_sources: true
  method: derived
  name: Oracle GoldenGate Finops
  primary_unit: function invocation
  service_category: ''
  slug: oracle-goldengate-finops
  template: false
image: /assets/icons/oracle-goldengate.png
integrations:
- Oracle Database
- MySQL
- PostgreSQL
- SQL Server
- MongoDB
- Apache Kafka
- Apache Hadoop / HDFS
- Elasticsearch
- Google BigQuery
- Amazon Kinesis
- Snowflake
- Oracle Cloud Infrastructure
json_schemas:
- name: ApiVersionDetails
  property_count: 4
  slug: oracle-goldengate-api-version-details
- name: ApiVersionList
  property_count: 1
  slug: oracle-goldengate-api-version-list
- name: ApiVersionDetails
  property_count: 4
  slug: oracle-goldengate-apiversiondetails
- name: ApiVersionList
  property_count: 1
  slug: oracle-goldengate-apiversionlist
- name: ArtifactImport
  property_count: 3
  slug: oracle-goldengate-artifact-import
- name: ArtifactImport
  property_count: 3
  slug: oracle-goldengate-artifactimport
- name: CommandResponse
  property_count: 1
  slug: oracle-goldengate-big-data-rest-command-response
- name: ConfigFileContent
  property_count: 1
  slug: oracle-goldengate-big-data-rest-config-file-content
- name: ConfigFileList
  property_count: 1
  slug: oracle-goldengate-big-data-rest-config-file-list
- name: ConfigFile
  property_count: 2
  slug: oracle-goldengate-big-data-rest-config-file
- name: CreateCredentialRequest
  property_count: 2
  slug: oracle-goldengate-big-data-rest-create-credential-request
- name: CreateDistributionPathRequest
  property_count: 2
  slug: oracle-goldengate-big-data-rest-create-distribution-path-request
- name: CreateExtractRequest
  property_count: 4
  slug: oracle-goldengate-big-data-rest-create-extract-request
- name: CreateReplicatRequest
  property_count: 5
  slug: oracle-goldengate-big-data-rest-create-replicat-request
- name: CredentialAlias
  property_count: 3
  slug: oracle-goldengate-big-data-rest-credential-alias
- name: CredentialDomainList
  property_count: 1
  slug: oracle-goldengate-big-data-rest-credential-domain-list
- name: DataTargetTypeList
  property_count: 1
  slug: oracle-goldengate-big-data-rest-data-target-type-list
- name: DataTargetTypeSchema
  property_count: 2
  slug: oracle-goldengate-big-data-rest-data-target-type-schema
- name: DistributionPathList
  property_count: 1
  slug: oracle-goldengate-big-data-rest-distribution-path-list
- name: DistributionPath
  property_count: 4
  slug: oracle-goldengate-big-data-rest-distribution-path
- name: DistributionPathSummary
  property_count: 4
  slug: oracle-goldengate-big-data-rest-distribution-path-summary
- name: ErrorResponse
  property_count: 3
  slug: oracle-goldengate-big-data-rest-error-response
- name: ExecuteCommandRequest
  property_count: 1
  slug: oracle-goldengate-big-data-rest-execute-command-request
- name: ExtractList
  property_count: 1
  slug: oracle-goldengate-big-data-rest-extract-list
- name: Extract
  property_count: 5
  slug: oracle-goldengate-big-data-rest-extract
- name: ExtractSummary
  property_count: 3
  slug: oracle-goldengate-big-data-rest-extract-summary
- name: ProcessCommand
  property_count: 1
  slug: oracle-goldengate-big-data-rest-process-command
- name: ProcessMetricsList
  property_count: 1
  slug: oracle-goldengate-big-data-rest-process-metrics-list
- name: ProcessStatus
  property_count: 4
  slug: oracle-goldengate-big-data-rest-process-status
- name: ReplicatList
  property_count: 1
  slug: oracle-goldengate-big-data-rest-replicat-list
- name: Replicat
  property_count: 7
  slug: oracle-goldengate-big-data-rest-replicat
- name: ReplicatStatistics
  property_count: 6
  slug: oracle-goldengate-big-data-rest-replicat-statistics
- name: ReplicatSummary
  property_count: 4
  slug: oracle-goldengate-big-data-rest-replicat-summary
- name: ServiceHealth
  property_count: 2
  slug: oracle-goldengate-big-data-rest-service-health
- name: TrailList
  property_count: 1
  slug: oracle-goldengate-big-data-rest-trail-list
- name: UpdateExtractRequest
  property_count: 2
  slug: oracle-goldengate-big-data-rest-update-extract-request
- name: UpdateReplicatRequest
  property_count: 2
  slug: oracle-goldengate-big-data-rest-update-replicat-request
- name: BulkCreateUsersRequest
  property_count: 1
  slug: oracle-goldengate-bulkcreateusersrequest
- name: CacheStatistics
  property_count: 4
  slug: oracle-goldengate-cachestatistics
- name: Certificate_2
  property_count: 6
  slug: oracle-goldengate-certificate-2
- name: CertificateCollection
  property_count: 1
  slug: oracle-goldengate-certificate-collection
- name: CertificateNameList
  property_count: 1
  slug: oracle-goldengate-certificate-name-list
- name: Certificate
  property_count: 13
  slug: oracle-goldengate-certificate
- name: CertificateTypeList
  property_count: 1
  slug: oracle-goldengate-certificate-type-list
- name: CertificateCollection
  property_count: 1
  slug: oracle-goldengate-certificatecollection
- name: CertificateNameList
  property_count: 1
  slug: oracle-goldengate-certificatenamelist
- name: CertificateSummary
  property_count: 4
  slug: oracle-goldengate-certificatesummary
- name: CertificateTypeList
  property_count: 1
  slug: oracle-goldengate-certificatetypelist
- name: ChangeCompartmentDetails
  property_count: 1
  slug: oracle-goldengate-changecompartmentdetails
- name: Checkpoints
  property_count: 3
  slug: oracle-goldengate-checkpoints
- name: CloneGroupRequest
  property_count: 1
  slug: oracle-goldengate-clone-group-request
- name: CloneGroupRequest
  property_count: 1
  slug: oracle-goldengate-clonegrouprequest
- name: CertificateCollection
  property_count: 1
  slug: oracle-goldengate-cloud-service-certificate-collection
- name: Certificate
  property_count: 13
  slug: oracle-goldengate-cloud-service-certificate
- name: CertificateSummary
  property_count: 4
  slug: oracle-goldengate-cloud-service-certificate-summary
- name: ChangeCompartmentDetails
  property_count: 1
  slug: oracle-goldengate-cloud-service-change-compartment-details
- name: CollectDiagnosticsDetails
  property_count: 3
  slug: oracle-goldengate-cloud-service-collect-diagnostics-details
- name: ConnectionAssignmentCollection
  property_count: 1
  slug: oracle-goldengate-cloud-service-connection-assignment-collection
- name: ConnectionAssignment
  property_count: 7
  slug: oracle-goldengate-cloud-service-connection-assignment
- name: ConnectionAssignmentSummary
  property_count: 4
  slug: oracle-goldengate-cloud-service-connection-assignment-summary
- name: ConnectionCollection
  property_count: 1
  slug: oracle-goldengate-cloud-service-connection-collection
- name: Connection
  property_count: 10
  slug: oracle-goldengate-cloud-service-connection
- name: ConnectionSummary
  property_count: 5
  slug: oracle-goldengate-cloud-service-connection-summary
- name: CreateCertificateDetails
  property_count: 2
  slug: oracle-goldengate-cloud-service-create-certificate-details
- name: CreateConnectionAssignmentDetails
  property_count: 2
  slug: oracle-goldengate-cloud-service-create-connection-assignment-details
- name: CreateConnectionDetails
  property_count: 6
  slug: oracle-goldengate-cloud-service-create-connection-details
- name: CreateDatabaseRegistrationDetails
  property_count: 8
  slug: oracle-goldengate-cloud-service-create-database-registration-details
- name: CreateDeploymentBackupDetails
  property_count: 6
  slug: oracle-goldengate-cloud-service-create-deployment-backup-details
- name: CreateDeploymentDetails
  property_count: 12
  slug: oracle-goldengate-cloud-service-create-deployment-details
- name: CreatePipelineDetails
  property_count: 5
  slug: oracle-goldengate-cloud-service-create-pipeline-details
- name: DatabaseRegistrationCollection
  property_count: 1
  slug: oracle-goldengate-cloud-service-database-registration-collection
- name: DatabaseRegistration
  property_count: 10
  slug: oracle-goldengate-cloud-service-database-registration
- name: DatabaseRegistrationSummary
  property_count: 4
  slug: oracle-goldengate-cloud-service-database-registration-summary
- name: DeploymentBackupCollection
  property_count: 1
  slug: oracle-goldengate-cloud-service-deployment-backup-collection
- name: DeploymentBackup
  property_count: 9
  slug: oracle-goldengate-cloud-service-deployment-backup
- name: DeploymentBackupSummary
  property_count: 5
  slug: oracle-goldengate-cloud-service-deployment-backup-summary
- name: DeploymentCollection
  property_count: 1
  slug: oracle-goldengate-cloud-service-deployment-collection
- name: Deployment
  property_count: 19
  slug: oracle-goldengate-cloud-service-deployment
- name: DeploymentSummary
  property_count: 6
  slug: oracle-goldengate-cloud-service-deployment-summary
- name: DeploymentVersionCollection
  property_count: 1
  slug: oracle-goldengate-cloud-service-deployment-version-collection
- name: Error
  property_count: 2
  slug: oracle-goldengate-cloud-service-error
- name: PipelineCollection
  property_count: 1
  slug: oracle-goldengate-cloud-service-pipeline-collection
- name: Pipeline
  property_count: 9
  slug: oracle-goldengate-cloud-service-pipeline
- name: PipelineSummary
  property_count: 4
  slug: oracle-goldengate-cloud-service-pipeline-summary
- name: RestoreDeploymentDetails
  property_count: 1
  slug: oracle-goldengate-cloud-service-restore-deployment-details
- name: StartDeploymentDetails
  property_count: 1
  slug: oracle-goldengate-cloud-service-start-deployment-details
- name: StopDeploymentDetails
  property_count: 1
  slug: oracle-goldengate-cloud-service-stop-deployment-details
- name: UpdateConnectionDetails
  property_count: 3
  slug: oracle-goldengate-cloud-service-update-connection-details
- name: UpdateDatabaseRegistrationDetails
  property_count: 6
  slug: oracle-goldengate-cloud-service-update-database-registration-details
- name: UpdateDeploymentDetails
  property_count: 7
  slug: oracle-goldengate-cloud-service-update-deployment-details
- name: UpdatePipelineDetails
  property_count: 2
  slug: oracle-goldengate-cloud-service-update-pipeline-details
- name: UpgradeDeploymentDetails
  property_count: 2
  slug: oracle-goldengate-cloud-service-upgrade-deployment-details
- name: WorkRequestCollection
  property_count: 1
  slug: oracle-goldengate-cloud-service-work-request-collection
- name: WorkRequestErrorCollection
  property_count: 1
  slug: oracle-goldengate-cloud-service-work-request-error-collection
- name: WorkRequestLogEntryCollection
  property_count: 1
  slug: oracle-goldengate-cloud-service-work-request-log-entry-collection
- name: WorkRequest
  property_count: 8
  slug: oracle-goldengate-cloud-service-work-request
- name: WorkRequestSummary
  property_count: 5
  slug: oracle-goldengate-cloud-service-work-request-summary
- name: CollectDiagnosticsDetails
  property_count: 3
  slug: oracle-goldengate-collect-diagnostics-details
- name: CollectDiagnosticsDetails
  property_count: 3
  slug: oracle-goldengate-collectdiagnosticsdetails
- name: CollectorPathList
  property_count: 1
  slug: oracle-goldengate-collector-path-list
- name: CollectorPath
  property_count: 4
  slug: oracle-goldengate-collector-path
- name: CollectorPath
  property_count: 4
  slug: oracle-goldengate-collectorpath
- name: CollectorPathList
  property_count: 1
  slug: oracle-goldengate-collectorpathlist
- name: CollectorPathSummary
  property_count: 2
  slug: oracle-goldengate-collectorpathsummary
- name: ColumnMapping
  property_count: 3
  slug: oracle-goldengate-columnmapping
- name: ColumnMappingList
  property_count: 1
  slug: oracle-goldengate-columnmappinglist
- name: CommandResponse
  property_count: 1
  slug: oracle-goldengate-command-response
- name: CommandResponse
  property_count: 1
  slug: oracle-goldengate-commandresponse
- name: ComparePairList
  property_count: 1
  slug: oracle-goldengate-compare-pair-list
- name: ComparePair
  property_count: 8
  slug: oracle-goldengate-compare-pair
- name: ComparePairStatisticsList
  property_count: 1
  slug: oracle-goldengate-compare-pair-statistics-list
- name: ComparePair
  property_count: 8
  slug: oracle-goldengate-comparepair
- name: ComparePairList
  property_count: 1
  slug: oracle-goldengate-comparepairlist
- name: ComparePairStatisticsList
  property_count: 1
  slug: oracle-goldengate-comparepairstatisticslist
- name: ComparisonReport
  property_count: 6
  slug: oracle-goldengate-comparison-report
- name: ComparisonReport
  property_count: 6
  slug: oracle-goldengate-comparisonreport
- name: ConfigFileList
  property_count: 1
  slug: oracle-goldengate-config-file-list
- name: ConfigFile
  property_count: 2
  slug: oracle-goldengate-config-file
- name: ConfigSummary
  property_count: 5
  slug: oracle-goldengate-config-summary
- name: ConfigFile
  property_count: 2
  slug: oracle-goldengate-configfile
- name: ConfigFileContent
  property_count: 1
  slug: oracle-goldengate-configfilecontent
- name: ConfigFileList
  property_count: 1
  slug: oracle-goldengate-configfilelist
- name: ConfigSummary
  property_count: 5
  slug: oracle-goldengate-configsummary
- name: ConfigTypeList
  property_count: 1
  slug: oracle-goldengate-configtypelist
- name: Connection_2
  property_count: 10
  slug: oracle-goldengate-connection-2
- name: ConnectionAssignmentCollection
  property_count: 1
  slug: oracle-goldengate-connection-assignment-collection
- name: ConnectionAssignment
  property_count: 7
  slug: oracle-goldengate-connection-assignment
- name: ConnectionMetadata
  property_count: 1
  slug: oracle-goldengate-connection-metadata
- name: Connection
  property_count: 10
  slug: oracle-goldengate-connection
- name: ConnectionAssignment
  property_count: 7
  slug: oracle-goldengate-connectionassignment
- name: ConnectionAssignmentCollection
  property_count: 1
  slug: oracle-goldengate-connectionassignmentcollection
- name: ConnectionAssignmentSummary
  property_count: 4
  slug: oracle-goldengate-connectionassignmentsummary
- name: ConnectionCollection
  property_count: 1
  slug: oracle-goldengate-connectioncollection
- name: ConnectionList
  property_count: 1
  slug: oracle-goldengate-connectionlist
- name: ConnectionMetadata
  property_count: 1
  slug: oracle-goldengate-connectionmetadata
- name: ConnectionStatus
  property_count: 3
  slug: oracle-goldengate-connectionstatus
- name: ConnectionSummary
  property_count: 5
  slug: oracle-goldengate-connectionsummary
- name: CreateCertificateDetails
  property_count: 2
  slug: oracle-goldengate-create-certificate-details
- name: CreateCollectorPathRequest
  property_count: 2
  slug: oracle-goldengate-create-collector-path-request
- name: CreateComparePairsRequest
  property_count: 1
  slug: oracle-goldengate-create-compare-pairs-request
- name: CreateConnectionAssignmentDetails
  property_count: 2
  slug: oracle-goldengate-create-connection-assignment-details
- name: CreateConnectionDetails
  property_count: 6
  slug: oracle-goldengate-create-connection-details
- name: CreateConnectionRequest_2
  property_count: 11
  slug: oracle-goldengate-create-connection-request-2
- name: CreateCredentialRequest
  property_count: 2
  slug: oracle-goldengate-create-credential-request
- name: CreateDataStreamRequest
  property_count: 4
  slug: oracle-goldengate-create-data-stream-request
- name: CreateDatabaseRegistrationDetails
  property_count: 8
  slug: oracle-goldengate-create-database-registration-details
- name: CreateDeploymentBackupDetails
  property_count: 6
  slug: oracle-goldengate-create-deployment-backup-details
- name: CreateDeploymentDetails
  property_count: 12
  slug: oracle-goldengate-create-deployment-details
- name: CreateDeploymentRequest
  property_count: 4
  slug: oracle-goldengate-create-deployment-request
- name: CreateExtractRequest
  property_count: 4
  slug: oracle-goldengate-create-extract-request
- name: CreateGroupRequest
  property_count: 5
  slug: oracle-goldengate-create-group-request
- name: CreateHeartbeatTableRequest
  property_count: 4
  slug: oracle-goldengate-create-heartbeat-table-request
- name: CreateJobRequest
  property_count: 4
  slug: oracle-goldengate-create-job-request
- name: CreatePipelineDetails
  property_count: 5
  slug: oracle-goldengate-create-pipeline-details
- name: CreateProfileRequest
  property_count: 5
  slug: oracle-goldengate-create-profile-request
- name: CreateReplicatRequest
  property_count: 5
  slug: oracle-goldengate-create-replicat-request
- name: CreateServiceRequest
  property_count: 3
  slug: oracle-goldengate-create-service-request
- name: CreateTaskRequest
  property_count: 3
  slug: oracle-goldengate-create-task-request
- name: CreateUserGroupRequest
  property_count: 3
  slug: oracle-goldengate-create-user-group-request
- name: CreateUserRequest
  property_count: 2
  slug: oracle-goldengate-create-user-request
- name: CreateCertificateDetails
  property_count: 2
  slug: oracle-goldengate-createcertificatedetails
- name: CreateCollectorPathRequest
  property_count: 2
  slug: oracle-goldengate-createcollectorpathrequest
- name: CreateComparePairsRequest
  property_count: 1
  slug: oracle-goldengate-createcomparepairsrequest
- name: CreateConnectionAssignmentDetails
  property_count: 2
  slug: oracle-goldengate-createconnectionassignmentdetails
- name: CreateConnectionDetails
  property_count: 6
  slug: oracle-goldengate-createconnectiondetails
- name: CreateConnectionRequest
  property_count: 3
  slug: oracle-goldengate-createconnectionrequest
- name: CreateCredentialAliasRequest
  property_count: 2
  slug: oracle-goldengate-createcredentialaliasrequest
- name: CreateCredentialRequest
  property_count: 2
  slug: oracle-goldengate-createcredentialrequest
- name: CreateDatabaseRegistrationDetails
  property_count: 8
  slug: oracle-goldengate-createdatabaseregistrationdetails
- name: CreateDataStreamRequest
  property_count: 4
  slug: oracle-goldengate-createdatastreamrequest
- name: CreateDeploymentBackupDetails
  property_count: 6
  slug: oracle-goldengate-createdeploymentbackupdetails
- name: CreateDeploymentDetails
  property_count: 12
  slug: oracle-goldengate-createdeploymentdetails
- name: CreateDeploymentRequest
  property_count: 4
  slug: oracle-goldengate-createdeploymentrequest
- name: CreateDistributionPathRequest
  property_count: 2
  slug: oracle-goldengate-createdistributionpathrequest
- name: CreateExtractRequest
  property_count: 4
  slug: oracle-goldengate-createextractrequest
- name: CreateGroupRequest
  property_count: 5
  slug: oracle-goldengate-creategrouprequest
- name: CreateHeartbeatTableRequest
  property_count: 4
  slug: oracle-goldengate-createheartbeattablerequest
- name: CreateJobRequest
  property_count: 4
  slug: oracle-goldengate-createjobrequest
- name: CreatePipelineDetails
  property_count: 5
  slug: oracle-goldengate-createpipelinedetails
- name: CreateProfileRequest
  property_count: 5
  slug: oracle-goldengate-createprofilerequest
- name: CreateReplicatRequest
  property_count: 5
  slug: oracle-goldengate-createreplicatrequest
- name: CreateServiceRequest
  property_count: 3
  slug: oracle-goldengate-createservicerequest
- name: CreateTaskRequest
  property_count: 3
  slug: oracle-goldengate-createtaskrequest
- name: CreateUserGroupRequest
  property_count: 3
  slug: oracle-goldengate-createusergrouprequest
- name: CreateUserRequest
  property_count: 2
  slug: oracle-goldengate-createuserrequest
- name: CredentialAliasList
  property_count: 1
  slug: oracle-goldengate-credential-alias-list
- name: CredentialAlias
  property_count: 3
  slug: oracle-goldengate-credential-alias
- name: CredentialDomainList
  property_count: 1
  slug: oracle-goldengate-credential-domain-list
- name: CredentialAlias
  property_count: 3
  slug: oracle-goldengate-credentialalias
- name: CredentialAliasList
  property_count: 1
  slug: oracle-goldengate-credentialaliaslist
- name: CredentialDomainList
  property_count: 1
  slug: oracle-goldengate-credentialdomainlist
- name: DataStreamList
  property_count: 1
  slug: oracle-goldengate-data-stream-list
- name: DataStream
  property_count: 9
  slug: oracle-goldengate-data-stream
- name: CreateDataStreamRequest
  property_count: 4
  slug: oracle-goldengate-data-streams-rest-create-data-stream-request
- name: DataStreamList
  property_count: 1
  slug: oracle-goldengate-data-streams-rest-data-stream-list
- name: DataStream
  property_count: 9
  slug: oracle-goldengate-data-streams-rest-data-stream
- name: DataStreamSummary
  property_count: 3
  slug: oracle-goldengate-data-streams-rest-data-stream-summary
- name: ErrorResponse
  property_count: 2
  slug: oracle-goldengate-data-streams-rest-error-response
- name: UpdateDataStreamRequest
  property_count: 4
  slug: oracle-goldengate-data-streams-rest-update-data-stream-request
- name: DataTargetTypeList
  property_count: 1
  slug: oracle-goldengate-data-target-type-list
- name: DataTargetTypeSchema
  property_count: 2
  slug: oracle-goldengate-data-target-type-schema
- name: DatabaseConnection
  property_count: 4
  slug: oracle-goldengate-database-connection
- name: DatabaseRegistrationCollection
  property_count: 1
  slug: oracle-goldengate-database-registration-collection
- name: DatabaseRegistration
  property_count: 10
  slug: oracle-goldengate-database-registration
- name: DatabaseConnection
  property_count: 4
  slug: oracle-goldengate-databaseconnection
- name: DatabaseNameList
  property_count: 1
  slug: oracle-goldengate-databasenamelist
- name: DatabaseRegistration
  property_count: 10
  slug: oracle-goldengate-databaseregistration
- name: DatabaseRegistrationCollection
  property_count: 1
  slug: oracle-goldengate-databaseregistrationcollection
- name: DatabaseRegistrationSummary
  property_count: 4
  slug: oracle-goldengate-databaseregistrationsummary
- name: DatabaseStatistics
  property_count: 6
  slug: oracle-goldengate-databasestatistics
- name: DataStream
  property_count: 9
  slug: oracle-goldengate-datastream
- name: DataStreamList
  property_count: 1
  slug: oracle-goldengate-datastreamlist
- name: DataStreamSummary
  property_count: 3
  slug: oracle-goldengate-datastreamsummary
- name: DataTargetTypeList
  property_count: 1
  slug: oracle-goldengate-datatargettypelist
- name: DataTargetTypeSchema
  property_count: 2
  slug: oracle-goldengate-datatargettypeschema
- name: Deployment_2
  property_count: 7
  slug: oracle-goldengate-deployment-2
- name: DeploymentBackupCollection
  property_count: 1
  slug: oracle-goldengate-deployment-backup-collection
- name: DeploymentBackup
  property_count: 9
  slug: oracle-goldengate-deployment-backup
- name: Oracle GoldenGate Deployment
  property_count: 10
  slug: oracle-goldengate-deployment
- name: DeploymentVersionCollection
  property_count: 1
  slug: oracle-goldengate-deployment-version-collection
- name: DeploymentBackup
  property_count: 9
  slug: oracle-goldengate-deploymentbackup
- name: DeploymentBackupCollection
  property_count: 1
  slug: oracle-goldengate-deploymentbackupcollection
- name: DeploymentBackupSummary
  property_count: 5
  slug: oracle-goldengate-deploymentbackupsummary
- name: DeploymentCollection
  property_count: 1
  slug: oracle-goldengate-deploymentcollection
- name: DeploymentList
  property_count: 1
  slug: oracle-goldengate-deploymentlist
- name: DeploymentSummary
  property_count: 6
  slug: oracle-goldengate-deploymentsummary
- name: DeploymentVersionCollection
  property_count: 1
  slug: oracle-goldengate-deploymentversioncollection
- name: DistributionPath_2
  property_count: 6
  slug: oracle-goldengate-distribution-path-2
- name: DistributionPath
  property_count: 4
  slug: oracle-goldengate-distribution-path
- name: DistributionPath
  property_count: 4
  slug: oracle-goldengate-distributionpath
- name: DistributionPathList
  property_count: 1
  slug: oracle-goldengate-distributionpathlist
- name: DistributionPathSummary
  property_count: 4
  slug: oracle-goldengate-distributionpathsummary
- name: EncryptionKeyList
  property_count: 1
  slug: oracle-goldengate-encryption-key-list
- name: EncryptionKey
  property_count: 3
  slug: oracle-goldengate-encryption-key
- name: EncryptionKey
  property_count: 3
  slug: oracle-goldengate-encryptionkey
- name: EncryptionKeyList
  property_count: 1
  slug: oracle-goldengate-encryptionkeylist
- name: Error
  property_count: 2
  slug: oracle-goldengate-error
- name: ErrorResponse
  property_count: 3
  slug: oracle-goldengate-errorresponse
- name: EventList
  property_count: 1
  slug: oracle-goldengate-event-list
- name: EventList
  property_count: 1
  slug: oracle-goldengate-eventlist
- name: ExecuteCommandRequest
  property_count: 1
  slug: oracle-goldengate-execute-command-request
- name: ExecuteCommandRequest
  property_count: 1
  slug: oracle-goldengate-executecommandrequest
- name: Extract
  property_count: 5
  slug: oracle-goldengate-extract
- name: ExtractList
  property_count: 1
  slug: oracle-goldengate-extractlist
- name: ExtractSummary
  property_count: 3
  slug: oracle-goldengate-extractsummary
- name: ExtractTrailList
  property_count: 1
  slug: oracle-goldengate-extracttraillist
- name: GroupList
  property_count: 1
  slug: oracle-goldengate-group-list
- name: Group
  property_count: 7
  slug: oracle-goldengate-group
- name: GroupList
  property_count: 1
  slug: oracle-goldengate-grouplist
- name: HealthCheckSummary
  property_count: 3
  slug: oracle-goldengate-healthchecksummary
- name: HeartbeatEntries
  property_count: 1
  slug: oracle-goldengate-heartbeat-entries
- name: HeartbeatTable
  property_count: 5
  slug: oracle-goldengate-heartbeat-table
- name: HeartbeatEntries
  property_count: 1
  slug: oracle-goldengate-heartbeatentries
- name: HeartbeatMetrics
  property_count: 3
  slug: oracle-goldengate-heartbeatmetrics
- name: HeartbeatTable
  property_count: 5
  slug: oracle-goldengate-heartbeattable
- name: ImportResult
  property_count: 3
  slug: oracle-goldengate-import-result
- name: ImportResult
  property_count: 3
  slug: oracle-goldengate-importresult
- name: JobExecution
  property_count: 5
  slug: oracle-goldengate-job-execution
- name: JobList
  property_count: 1
  slug: oracle-goldengate-job-list
- name: Job
  property_count: 6
  slug: oracle-goldengate-job
- name: JobStatisticsList
  property_count: 1
  slug: oracle-goldengate-job-statistics-list
- name: JobExecution
  property_count: 5
  slug: oracle-goldengate-jobexecution
- name: JobList
  property_count: 1
  slug: oracle-goldengate-joblist
- name: JobStatisticsList
  property_count: 1
  slug: oracle-goldengate-jobstatisticslist
- name: Link
  property_count: 3
  slug: oracle-goldengate-link
- name: LogContent
  property_count: 3
  slug: oracle-goldengate-log-content
- name: LogList
  property_count: 1
  slug: oracle-goldengate-log-list
- name: LogContent
  property_count: 3
  slug: oracle-goldengate-logcontent
- name: LoginResponse
  property_count: 3
  slug: oracle-goldengate-loginresponse
- name: LogList
  property_count: 1
  slug: oracle-goldengate-loglist
- name: MappingObjectList
  property_count: 1
  slug: oracle-goldengate-mapping-object-list
- name: MappingRulesRequest
  property_count: 3
  slug: oracle-goldengate-mapping-rules-request
- name: MappingObjectList
  property_count: 1
  slug: oracle-goldengate-mappingobjectlist
- name: MappingRulesRequest
  property_count: 3
  slug: oracle-goldengate-mappingrulesrequest
- name: MasterKeyVersionList
  property_count: 1
  slug: oracle-goldengate-master-key-version-list
- name: MasterKeyVersion
  property_count: 3
  slug: oracle-goldengate-master-key-version
- name: MasterKeyVersion
  property_count: 3
  slug: oracle-goldengate-masterkeyversion
- name: MasterKeyVersionList
  property_count: 1
  slug: oracle-goldengate-masterkeyversionlist
- name: MessageCodeList
  property_count: 1
  slug: oracle-goldengate-messagecodelist
- name: MessageExplanation
  property_count: 4
  slug: oracle-goldengate-messageexplanation
- name: MessageList
  property_count: 1
  slug: oracle-goldengate-messagelist
- name: MetadataRequest
  property_count: 2
  slug: oracle-goldengate-metadatarequest
- name: ModifyLogRequest
  property_count: 1
  slug: oracle-goldengate-modify-log-request
- name: ModifyLogRequest
  property_count: 1
  slug: oracle-goldengate-modifylogrequest
- name: MonitoringMessageList
  property_count: 1
  slug: oracle-goldengate-monitoringmessagelist
- name: OutOfSyncData
  property_count: 2
  slug: oracle-goldengate-out-of-sync-data
- name: OutOfSyncData
  property_count: 2
  slug: oracle-goldengate-outofsyncdata
- name: ParameterInfo
  property_count: 5
  slug: oracle-goldengate-parameter-info
- name: ParameterInfo
  property_count: 5
  slug: oracle-goldengate-parameterinfo
- name: ParameterNameList
  property_count: 1
  slug: oracle-goldengate-parameternamelist
- name: PathStatistics
  property_count: 4
  slug: oracle-goldengate-path-statistics
- name: PathStatistics
  property_count: 4
  slug: oracle-goldengate-pathstatistics
- name: Pipeline_2
  property_count: 10
  slug: oracle-goldengate-pipeline-2
- name: PipelineExport
  property_count: 4
  slug: oracle-goldengate-pipeline-export
- name: Pipeline
  property_count: 9
  slug: oracle-goldengate-pipeline
- name: PipelineCollection
  property_count: 1
  slug: oracle-goldengate-pipelinecollection
- name: PipelineExport
  property_count: 4
  slug: oracle-goldengate-pipelineexport
- name: PipelineList
  property_count: 1
  slug: oracle-goldengate-pipelinelist
- name: PipelineSource
  property_count: 4
  slug: oracle-goldengate-pipelinesource
- name: PipelineStage
  property_count: 4
  slug: oracle-goldengate-pipelinestage
- name: PipelineSummary
  property_count: 4
  slug: oracle-goldengate-pipelinesummary
- name: PipelineTarget
  property_count: 4
  slug: oracle-goldengate-pipelinetarget
- name: ProcessHistory
  property_count: 2
  slug: oracle-goldengate-process-history
- name: ProcessMetrics
  property_count: 8
  slug: oracle-goldengate-process-metrics
- name: ProcessStatus
  property_count: 5
  slug: oracle-goldengate-process-status
- name: ProcessCommand
  property_count: 1
  slug: oracle-goldengate-processcommand
- name: ProcessHistory
  property_count: 2
  slug: oracle-goldengate-processhistory
- name: ProcessMetrics
  property_count: 8
  slug: oracle-goldengate-processmetrics
- name: ProcessMetricsList
  property_count: 1
  slug: oracle-goldengate-processmetricslist
- name: ProcessPerformance
  property_count: 4
  slug: oracle-goldengate-processperformance
- name: ProcessStatus
  property_count: 4
  slug: oracle-goldengate-processstatus
- name: ProfileList
  property_count: 1
  slug: oracle-goldengate-profile-list
- name: Profile
  property_count: 7
  slug: oracle-goldengate-profile
- name: ProfileList
  property_count: 1
  slug: oracle-goldengate-profilelist
- name: PublishPipelineRequest
  property_count: 1
  slug: oracle-goldengate-publish-pipeline-request
- name: PublishPipelineRequest
  property_count: 1
  slug: oracle-goldengate-publishpipelinerequest
- name: RepairExecution
  property_count: 3
  slug: oracle-goldengate-repair-execution
- name: RepairJobRequest
  property_count: 1
  slug: oracle-goldengate-repair-job-request
- name: RepairReport
  property_count: 6
  slug: oracle-goldengate-repair-report
- name: RepairStatisticsList
  property_count: 1
  slug: oracle-goldengate-repair-statistics-list
- name: RepairedRowDetails
  property_count: 2
  slug: oracle-goldengate-repaired-row-details
- name: RepairedRowDetails
  property_count: 2
  slug: oracle-goldengate-repairedrowdetails
- name: RepairExecution
  property_count: 3
  slug: oracle-goldengate-repairexecution
- name: RepairJobRequest
  property_count: 1
  slug: oracle-goldengate-repairjobrequest
- name: RepairReport
  property_count: 6
  slug: oracle-goldengate-repairreport
- name: RepairStatisticsList
  property_count: 1
  slug: oracle-goldengate-repairstatisticslist
- name: ReplaceComparePairRequest
  property_count: 5
  slug: oracle-goldengate-replace-compare-pair-request
- name: ReplaceJobRequest
  property_count: 4
  slug: oracle-goldengate-replace-job-request
- name: ReplaceUserGroupRequest
  property_count: 3
  slug: oracle-goldengate-replace-user-group-request
- name: ReplaceUserRequest
  property_count: 5
  slug: oracle-goldengate-replace-user-request
- name: ReplaceComparePairRequest
  property_count: 5
  slug: oracle-goldengate-replacecomparepairrequest
- name: ReplaceJobRequest
  property_count: 4
  slug: oracle-goldengate-replacejobrequest
- name: ReplaceUserGroupRequest
  property_count: 3
  slug: oracle-goldengate-replaceusergrouprequest
- name: ReplaceUserRequest
  property_count: 5
  slug: oracle-goldengate-replaceuserrequest
- name: Replicat
  property_count: 7
  slug: oracle-goldengate-replicat
- name: ReplicatStatistics
  property_count: 6
  slug: oracle-goldengate-replicat-statistics
- name: ReplicatList
  property_count: 1
  slug: oracle-goldengate-replicatlist
- name: ReplicatStatistics
  property_count: 6
  slug: oracle-goldengate-replicatstatistics
- name: ReplicatSummary
  property_count: 4
  slug: oracle-goldengate-replicatsummary
- name: ReportList
  property_count: 1
  slug: oracle-goldengate-report-list
- name: Report
  property_count: 2
  slug: oracle-goldengate-report
- name: ReportList
  property_count: 1
  slug: oracle-goldengate-reportlist
- name: RequestList
  property_count: 1
  slug: oracle-goldengate-requestlist
- name: RequestStatus
  property_count: 5
  slug: oracle-goldengate-requeststatus
- name: ApiVersionDetails
  property_count: 4
  slug: oracle-goldengate-rest-api-version-details
- name: ApiVersionList
  property_count: 1
  slug: oracle-goldengate-rest-api-version-list
- name: BulkCreateUsersRequest
  property_count: 1
  slug: oracle-goldengate-rest-bulk-create-users-request
- name: CacheStatistics
  property_count: 4
  slug: oracle-goldengate-rest-cache-statistics
- name: CertificateNameList
  property_count: 1
  slug: oracle-goldengate-rest-certificate-name-list
- name: Certificate
  property_count: 6
  slug: oracle-goldengate-rest-certificate
- name: CertificateTypeList
  property_count: 1
  slug: oracle-goldengate-rest-certificate-type-list
- name: Checkpoints
  property_count: 3
  slug: oracle-goldengate-rest-checkpoints
- name: CollectorPathList
  property_count: 1
  slug: oracle-goldengate-rest-collector-path-list
- name: CollectorPath
  property_count: 4
  slug: oracle-goldengate-rest-collector-path
- name: CollectorPathSummary
  property_count: 2
  slug: oracle-goldengate-rest-collector-path-summary
- name: CommandResponse
  property_count: 1
  slug: oracle-goldengate-rest-command-response
- name: ConfigFileContent
  property_count: 1
  slug: oracle-goldengate-rest-config-file-content
- name: ConfigFileList
  property_count: 1
  slug: oracle-goldengate-rest-config-file-list
- name: ConfigFile
  property_count: 3
  slug: oracle-goldengate-rest-config-file
- name: ConfigSummary
  property_count: 5
  slug: oracle-goldengate-rest-config-summary
- name: ConfigTypeList
  property_count: 1
  slug: oracle-goldengate-rest-config-type-list
- name: ConnectionList
  property_count: 1
  slug: oracle-goldengate-rest-connection-list
- name: CreateCollectorPathRequest
  property_count: 2
  slug: oracle-goldengate-rest-create-collector-path-request
- name: CreateConnectionRequest
  property_count: 3
  slug: oracle-goldengate-rest-create-connection-request
- name: CreateCredentialAliasRequest
  property_count: 2
  slug: oracle-goldengate-rest-create-credential-alias-request
- name: CreateDeploymentRequest
  property_count: 4
  slug: oracle-goldengate-rest-create-deployment-request
- name: CreateDistributionPathRequest
  property_count: 4
  slug: oracle-goldengate-rest-create-distribution-path-request
- name: CreateExtractRequest
  property_count: 8
  slug: oracle-goldengate-rest-create-extract-request
- name: CreateHeartbeatTableRequest
  property_count: 4
  slug: oracle-goldengate-rest-create-heartbeat-table-request
- name: CreateReplicatRequest
  property_count: 7
  slug: oracle-goldengate-rest-create-replicat-request
- name: CreateServiceRequest
  property_count: 3
  slug: oracle-goldengate-rest-create-service-request
- name: CreateTaskRequest
  property_count: 3
  slug: oracle-goldengate-rest-create-task-request
- name: CreateUserRequest
  property_count: 2
  slug: oracle-goldengate-rest-create-user-request
- name: CredentialAliasList
  property_count: 1
  slug: oracle-goldengate-rest-credential-alias-list
- name: CredentialAlias
  property_count: 3
  slug: oracle-goldengate-rest-credential-alias
- name: CredentialDomainList
  property_count: 1
  slug: oracle-goldengate-rest-credential-domain-list
- name: DatabaseConnection
  property_count: 4
  slug: oracle-goldengate-rest-database-connection
- name: DatabaseNameList
  property_count: 1
  slug: oracle-goldengate-rest-database-name-list
- name: DatabaseStatistics
  property_count: 6
  slug: oracle-goldengate-rest-database-statistics
- name: DeploymentList
  property_count: 1
  slug: oracle-goldengate-rest-deployment-list
- name: Deployment
  property_count: 7
  slug: oracle-goldengate-rest-deployment
- name: DeploymentSummary
  property_count: 3
  slug: oracle-goldengate-rest-deployment-summary
- name: DistributionPathList
  property_count: 1
  slug: oracle-goldengate-rest-distribution-path-list
- name: DistributionPath
  property_count: 6
  slug: oracle-goldengate-rest-distribution-path
- name: DistributionPathSummary
  property_count: 4
  slug: oracle-goldengate-rest-distribution-path-summary
- name: EncryptionKeyList
  property_count: 1
  slug: oracle-goldengate-rest-encryption-key-list
- name: EncryptionKey
  property_count: 3
  slug: oracle-goldengate-rest-encryption-key
- name: ErrorResponse
  property_count: 3
  slug: oracle-goldengate-rest-error-response
- name: EventList
  property_count: 1
  slug: oracle-goldengate-rest-event-list
- name: ExecuteCommandRequest
  property_count: 1
  slug: oracle-goldengate-rest-execute-command-request
- name: ExtractList
  property_count: 1
  slug: oracle-goldengate-rest-extract-list
- name: Extract
  property_count: 10
  slug: oracle-goldengate-rest-extract
- name: ExtractSummary
  property_count: 4
  slug: oracle-goldengate-rest-extract-summary
- name: ExtractTrailList
  property_count: 1
  slug: oracle-goldengate-rest-extract-trail-list
- name: HealthCheckSummary
  property_count: 3
  slug: oracle-goldengate-rest-health-check-summary
- name: HeartbeatEntries
  property_count: 1
  slug: oracle-goldengate-rest-heartbeat-entries
- name: HeartbeatMetrics
  property_count: 3
  slug: oracle-goldengate-rest-heartbeat-metrics
- name: HeartbeatTable
  property_count: 5
  slug: oracle-goldengate-rest-heartbeat-table
- name: Link
  property_count: 3
  slug: oracle-goldengate-rest-link
- name: LogContent
  property_count: 3
  slug: oracle-goldengate-rest-log-content
- name: LogList
  property_count: 1
  slug: oracle-goldengate-rest-log-list
- name: MasterKeyVersionList
  property_count: 1
  slug: oracle-goldengate-rest-master-key-version-list
- name: MasterKeyVersion
  property_count: 3
  slug: oracle-goldengate-rest-master-key-version
- name: MessageCodeList
  property_count: 1
  slug: oracle-goldengate-rest-message-code-list
- name: MessageExplanation
  property_count: 4
  slug: oracle-goldengate-rest-message-explanation
- name: MessageList
  property_count: 1
  slug: oracle-goldengate-rest-message-list
- name: ModifyLogRequest
  property_count: 1
  slug: oracle-goldengate-rest-modify-log-request
- name: MonitoringMessageList
  property_count: 1
  slug: oracle-goldengate-rest-monitoring-message-list
- name: ParameterInfo
  property_count: 5
  slug: oracle-goldengate-rest-parameter-info
- name: ParameterNameList
  property_count: 1
  slug: oracle-goldengate-rest-parameter-name-list
- name: PathStatistics
  property_count: 4
  slug: oracle-goldengate-rest-path-statistics
- name: ProcessCommand
  property_count: 2
  slug: oracle-goldengate-rest-process-command
- name: ProcessHistory
  property_count: 2
  slug: oracle-goldengate-rest-process-history
- name: ProcessMetricsList
  property_count: 1
  slug: oracle-goldengate-rest-process-metrics-list
- name: ProcessMetrics
  property_count: 8
  slug: oracle-goldengate-rest-process-metrics
- name: ProcessPerformance
  property_count: 4
  slug: oracle-goldengate-rest-process-performance
- name: ProcessStatus
  property_count: 5
  slug: oracle-goldengate-rest-process-status
- name: ReplicatList
  property_count: 1
  slug: oracle-goldengate-rest-replicat-list
- name: Replicat
  property_count: 8
  slug: oracle-goldengate-rest-replicat
- name: ReplicatSummary
  property_count: 3
  slug: oracle-goldengate-rest-replicat-summary
- name: ReportList
  property_count: 1
  slug: oracle-goldengate-rest-report-list
- name: Report
  property_count: 2
  slug: oracle-goldengate-rest-report
- name: RequestList
  property_count: 1
  slug: oracle-goldengate-rest-request-list
- name: RequestStatus
  property_count: 5
  slug: oracle-goldengate-rest-request-status
- name: RoleList
  property_count: 1
  slug: oracle-goldengate-rest-role-list
- name: ServiceHealthDetails
  property_count: 2
  slug: oracle-goldengate-rest-service-health-details
- name: ServiceList
  property_count: 1
  slug: oracle-goldengate-rest-service-list
- name: Service
  property_count: 5
  slug: oracle-goldengate-rest-service
- name: ServiceSummary
  property_count: 4
  slug: oracle-goldengate-rest-service-summary
- name: StatusChangeList
  property_count: 1
  slug: oracle-goldengate-rest-status-change-list
- name: TableList
  property_count: 1
  slug: oracle-goldengate-rest-table-list
- name: TaskList
  property_count: 1
  slug: oracle-goldengate-rest-task-list
- name: Task
  property_count: 5
  slug: oracle-goldengate-rest-task
- name: TaskSummary
  property_count: 3
  slug: oracle-goldengate-rest-task-summary
- name: TrailList
  property_count: 1
  slug: oracle-goldengate-rest-trail-list
- name: TrandataRequest
  property_count: 2
  slug: oracle-goldengate-rest-trandata-request
- name: TrandataResponse
  property_count: 2
  slug: oracle-goldengate-rest-trandata-response
- name: UpdateCollectorPathRequest
  property_count: 3
  slug: oracle-goldengate-rest-update-collector-path-request
- name: UpdateDeploymentRequest
  property_count: 3
  slug: oracle-goldengate-rest-update-deployment-request
- name: UpdateDistributionPathRequest
  property_count: 3
  slug: oracle-goldengate-rest-update-distribution-path-request
- name: UpdateExtractRequest
  property_count: 5
  slug: oracle-goldengate-rest-update-extract-request
- name: UpdateHeartbeatTableRequest
  property_count: 3
  slug: oracle-goldengate-rest-update-heartbeat-table-request
- name: UpdateReplicatRequest
  property_count: 5
  slug: oracle-goldengate-rest-update-replicat-request
- name: UpdateServiceRequest
  property_count: 3
  slug: oracle-goldengate-rest-update-service-request
- name: UpdateTaskRequest
  property_count: 3
  slug: oracle-goldengate-rest-update-task-request
- name: UpdateUserRequest
  property_count: 2
  slug: oracle-goldengate-rest-update-user-request
- name: UserList
  property_count: 1
  slug: oracle-goldengate-rest-user-list
- name: User
  property_count: 3
  slug: oracle-goldengate-rest-user
- name: ValidationResult
  property_count: 2
  slug: oracle-goldengate-rest-validation-result
- name: RestoreDeploymentDetails
  property_count: 1
  slug: oracle-goldengate-restore-deployment-details
- name: RestoreDeploymentDetails
  property_count: 1
  slug: oracle-goldengate-restoredeploymentdetails
- name: RoleList
  property_count: 1
  slug: oracle-goldengate-rolelist
- name: RunJobRequest
  property_count: 1
  slug: oracle-goldengate-run-job-request
- name: RunJobRequest
  property_count: 1
  slug: oracle-goldengate-runjobrequest
- name: ServerConfiguration
  property_count: 4
  slug: oracle-goldengate-server-configuration
- name: ServerInfo
  property_count: 4
  slug: oracle-goldengate-server-info
- name: ServerLogs
  property_count: 1
  slug: oracle-goldengate-server-logs
- name: ServerConfiguration
  property_count: 4
  slug: oracle-goldengate-serverconfiguration
- name: ServerInfo
  property_count: 4
  slug: oracle-goldengate-serverinfo
- name: ServerLogs
  property_count: 1
  slug: oracle-goldengate-serverlogs
- name: ServiceList
  property_count: 1
  slug: oracle-goldengate-service-list
- name: Service
  property_count: 5
  slug: oracle-goldengate-service
- name: ServiceHealth
  property_count: 2
  slug: oracle-goldengate-servicehealth
- name: ServiceHealthDetails
  property_count: 2
  slug: oracle-goldengate-servicehealthdetails
- name: ServiceList
  property_count: 1
  slug: oracle-goldengate-servicelist
- name: ServiceSummary
  property_count: 4
  slug: oracle-goldengate-servicesummary
- name: StartDeploymentDetails
  property_count: 1
  slug: oracle-goldengate-startdeploymentdetails
- name: StatusChangeList
  property_count: 1
  slug: oracle-goldengate-statuschangelist
- name: StopDeploymentDetails
  property_count: 1
  slug: oracle-goldengate-stopdeploymentdetails
- name: ArtifactImport
  property_count: 3
  slug: oracle-goldengate-stream-analytics-rest-artifact-import
- name: CreateUserRequest
  property_count: 2
  slug: oracle-goldengate-stream-analytics-rest-create-user-request
- name: ErrorResponse
  property_count: 2
  slug: oracle-goldengate-stream-analytics-rest-error-response
- name: ImportResult
  property_count: 3
  slug: oracle-goldengate-stream-analytics-rest-import-result
- name: PipelineExport
  property_count: 3
  slug: oracle-goldengate-stream-analytics-rest-pipeline-export
- name: PipelineList
  property_count: 1
  slug: oracle-goldengate-stream-analytics-rest-pipeline-list
- name: Pipeline
  property_count: 10
  slug: oracle-goldengate-stream-analytics-rest-pipeline
- name: PipelineSource
  property_count: 4
  slug: oracle-goldengate-stream-analytics-rest-pipeline-source
- name: PipelineStage
  property_count: 4
  slug: oracle-goldengate-stream-analytics-rest-pipeline-stage
- name: PipelineTarget
  property_count: 4
  slug: oracle-goldengate-stream-analytics-rest-pipeline-target
- name: PublishPipelineRequest
  property_count: 1
  slug: oracle-goldengate-stream-analytics-rest-publish-pipeline-request
- name: UpdateUserRequest
  property_count: 2
  slug: oracle-goldengate-stream-analytics-rest-update-user-request
- name: UserList
  property_count: 1
  slug: oracle-goldengate-stream-analytics-rest-user-list
- name: User
  property_count: 3
  slug: oracle-goldengate-stream-analytics-rest-user
- name: TableList
  property_count: 1
  slug: oracle-goldengate-tablelist
- name: TaskList
  property_count: 1
  slug: oracle-goldengate-task-list
- name: Task
  property_count: 5
  slug: oracle-goldengate-task
- name: TaskList
  property_count: 1
  slug: oracle-goldengate-tasklist
- name: TaskSummary
  property_count: 3
  slug: oracle-goldengate-tasksummary
- name: TrailList
  property_count: 1
  slug: oracle-goldengate-trail-list
- name: TrailList
  property_count: 1
  slug: oracle-goldengate-traillist
- name: TrandataRequest
  property_count: 2
  slug: oracle-goldengate-trandatarequest
- name: TrandataResponse
  property_count: 2
  slug: oracle-goldengate-trandataresponse
- name: UpdateCollectorPathRequest
  property_count: 3
  slug: oracle-goldengate-update-collector-path-request
- name: UpdateDataStreamRequest
  property_count: 4
  slug: oracle-goldengate-update-data-stream-request
- name: UpdateDatabaseRegistrationDetails
  property_count: 6
  slug: oracle-goldengate-update-database-registration-details
- name: UpdateDeploymentDetails
  property_count: 7
  slug: oracle-goldengate-update-deployment-details
- name: UpdateGroupRequest
  property_count: 3
  slug: oracle-goldengate-update-group-request
- name: UpdateHeartbeatTableRequest
  property_count: 3
  slug: oracle-goldengate-update-heartbeat-table-request
- name: UpdatePipelineDetails
  property_count: 2
  slug: oracle-goldengate-update-pipeline-details
- name: UpdateProfileRequest
  property_count: 4
  slug: oracle-goldengate-update-profile-request
- name: UpdateServiceRequest
  property_count: 3
  slug: oracle-goldengate-update-service-request
- name: UpdateTaskRequest
  property_count: 3
  slug: oracle-goldengate-update-task-request
- name: UpdateCollectorPathRequest
  property_count: 3
  slug: oracle-goldengate-updatecollectorpathrequest
- name: UpdateConnectionDetails
  property_count: 3
  slug: oracle-goldengate-updateconnectiondetails
- name: UpdateConnectionRequest
  property_count: 6
  slug: oracle-goldengate-updateconnectionrequest
- name: UpdateDatabaseRegistrationDetails
  property_count: 6
  slug: oracle-goldengate-updatedatabaseregistrationdetails
- name: UpdateDataStreamRequest
  property_count: 4
  slug: oracle-goldengate-updatedatastreamrequest
- name: UpdateDeploymentDetails
  property_count: 7
  slug: oracle-goldengate-updatedeploymentdetails
- name: UpdateDeploymentRequest
  property_count: 3
  slug: oracle-goldengate-updatedeploymentrequest
- name: UpdateDistributionPathRequest
  property_count: 3
  slug: oracle-goldengate-updatedistributionpathrequest
- name: UpdateExtractRequest
  property_count: 2
  slug: oracle-goldengate-updateextractrequest
- name: UpdateGroupRequest
  property_count: 3
  slug: oracle-goldengate-updategrouprequest
- name: UpdateHeartbeatTableRequest
  property_count: 3
  slug: oracle-goldengate-updateheartbeattablerequest
- name: UpdatePipelineDetails
  property_count: 2
  slug: oracle-goldengate-updatepipelinedetails
- name: UpdateProfileRequest
  property_count: 4
  slug: oracle-goldengate-updateprofilerequest
- name: UpdateReplicatRequest
  property_count: 2
  slug: oracle-goldengate-updatereplicatrequest
- name: UpdateServerConfigurationRequest
  property_count: 3
  slug: oracle-goldengate-updateserverconfigurationrequest
- name: UpdateServiceRequest
  property_count: 3
  slug: oracle-goldengate-updateservicerequest
- name: UpdateTaskRequest
  property_count: 3
  slug: oracle-goldengate-updatetaskrequest
- name: UpdateUserRequest
  property_count: 2
  slug: oracle-goldengate-updateuserrequest
- name: UpgradeDeploymentDetails
  property_count: 2
  slug: oracle-goldengate-upgradedeploymentdetails
- name: UserGroup
  property_count: 4
  slug: oracle-goldengate-user-group
- name: User
  property_count: 3
  slug: oracle-goldengate-user
- name: UserGroup
  property_count: 4
  slug: oracle-goldengate-usergroup
- name: UserGroupList
  property_count: 1
  slug: oracle-goldengate-usergrouplist
- name: UserList
  property_count: 1
  slug: oracle-goldengate-userlist
- name: ValidateConnectionRequest
  property_count: 2
  slug: oracle-goldengate-validate-connection-request
- name: ValidateDatabaseRequest
  property_count: 6
  slug: oracle-goldengate-validate-database-request
- name: ValidateConnectionRequest
  property_count: 2
  slug: oracle-goldengate-validateconnectionrequest
- name: ValidateDatabaseRequest
  property_count: 6
  slug: oracle-goldengate-validatedatabaserequest
- name: ValidationResult
  property_count: 2
  slug: oracle-goldengate-validation-result
- name: ValidationResult
  property_count: 2
  slug: oracle-goldengate-validationresult
- name: CloneGroupRequest
  property_count: 1
  slug: oracle-goldengate-veridata-rest-clone-group-request
- name: ColumnMappingList
  property_count: 1
  slug: oracle-goldengate-veridata-rest-column-mapping-list
- name: ColumnMapping
  property_count: 3
  slug: oracle-goldengate-veridata-rest-column-mapping
- name: ComparePairList
  property_count: 1
  slug: oracle-goldengate-veridata-rest-compare-pair-list
- name: ComparePair
  property_count: 8
  slug: oracle-goldengate-veridata-rest-compare-pair
- name: ComparePairStatisticsList
  property_count: 1
  slug: oracle-goldengate-veridata-rest-compare-pair-statistics-list
- name: ComparisonReport
  property_count: 6
  slug: oracle-goldengate-veridata-rest-comparison-report
- name: ConnectionList
  property_count: 1
  slug: oracle-goldengate-veridata-rest-connection-list
- name: ConnectionMetadata
  property_count: 1
  slug: oracle-goldengate-veridata-rest-connection-metadata
- name: Connection
  property_count: 10
  slug: oracle-goldengate-veridata-rest-connection
- name: ConnectionStatus
  property_count: 3
  slug: oracle-goldengate-veridata-rest-connection-status
- name: CreateComparePairsRequest
  property_count: 1
  slug: oracle-goldengate-veridata-rest-create-compare-pairs-request
- name: CreateConnectionRequest
  property_count: 11
  slug: oracle-goldengate-veridata-rest-create-connection-request
- name: CreateGroupRequest
  property_count: 5
  slug: oracle-goldengate-veridata-rest-create-group-request
- name: CreateJobRequest
  property_count: 4
  slug: oracle-goldengate-veridata-rest-create-job-request
- name: CreateProfileRequest
  property_count: 5
  slug: oracle-goldengate-veridata-rest-create-profile-request
- name: CreateUserGroupRequest
  property_count: 3
  slug: oracle-goldengate-veridata-rest-create-user-group-request
- name: CreateUserRequest
  property_count: 7
  slug: oracle-goldengate-veridata-rest-create-user-request
- name: ErrorResponse
  property_count: 2
  slug: oracle-goldengate-veridata-rest-error-response
- name: GroupList
  property_count: 1
  slug: oracle-goldengate-veridata-rest-group-list
- name: Group
  property_count: 7
  slug: oracle-goldengate-veridata-rest-group
- name: ImportResult
  property_count: 3
  slug: oracle-goldengate-veridata-rest-import-result
- name: JobExecution
  property_count: 5
  slug: oracle-goldengate-veridata-rest-job-execution
- name: JobList
  property_count: 1
  slug: oracle-goldengate-veridata-rest-job-list
- name: Job
  property_count: 6
  slug: oracle-goldengate-veridata-rest-job
- name: JobStatisticsList
  property_count: 1
  slug: oracle-goldengate-veridata-rest-job-statistics-list
- name: LoginResponse
  property_count: 3
  slug: oracle-goldengate-veridata-rest-login-response
- name: MappingObjectList
  property_count: 1
  slug: oracle-goldengate-veridata-rest-mapping-object-list
- name: MappingRulesRequest
  property_count: 3
  slug: oracle-goldengate-veridata-rest-mapping-rules-request
- name: MetadataRequest
  property_count: 2
  slug: oracle-goldengate-veridata-rest-metadata-request
- name: OutOfSyncData
  property_count: 2
  slug: oracle-goldengate-veridata-rest-out-of-sync-data
- name: ProfileList
  property_count: 1
  slug: oracle-goldengate-veridata-rest-profile-list
- name: Profile
  property_count: 7
  slug: oracle-goldengate-veridata-rest-profile
- name: RepairExecution
  property_count: 3
  slug: oracle-goldengate-veridata-rest-repair-execution
- name: RepairJobRequest
  property_count: 1
  slug: oracle-goldengate-veridata-rest-repair-job-request
- name: RepairReport
  property_count: 6
  slug: oracle-goldengate-veridata-rest-repair-report
- name: RepairStatisticsList
  property_count: 1
  slug: oracle-goldengate-veridata-rest-repair-statistics-list
- name: RepairedRowDetails
  property_count: 2
  slug: oracle-goldengate-veridata-rest-repaired-row-details
- name: ReplaceComparePairRequest
  property_count: 5
  slug: oracle-goldengate-veridata-rest-replace-compare-pair-request
- name: ReplaceJobRequest
  property_count: 4
  slug: oracle-goldengate-veridata-rest-replace-job-request
- name: ReplaceUserGroupRequest
  property_count: 3
  slug: oracle-goldengate-veridata-rest-replace-user-group-request
- name: ReplaceUserRequest
  property_count: 5
  slug: oracle-goldengate-veridata-rest-replace-user-request
- name: RunJobRequest
  property_count: 1
  slug: oracle-goldengate-veridata-rest-run-job-request
- name: ServerConfiguration
  property_count: 4
  slug: oracle-goldengate-veridata-rest-server-configuration
- name: ServerInfo
  property_count: 4
  slug: oracle-goldengate-veridata-rest-server-info
- name: ServerLogs
  property_count: 1
  slug: oracle-goldengate-veridata-rest-server-logs
- name: UpdateConnectionRequest
  property_count: 6
  slug: oracle-goldengate-veridata-rest-update-connection-request
- name: UpdateGroupRequest
  property_count: 3
  slug: oracle-goldengate-veridata-rest-update-group-request
- name: UpdateProfileRequest
  property_count: 4
  slug: oracle-goldengate-veridata-rest-update-profile-request
- name: UpdateServerConfigurationRequest
  property_count: 3
  slug: oracle-goldengate-veridata-rest-update-server-configuration-request
- name: UserGroupList
  property_count: 1
  slug: oracle-goldengate-veridata-rest-user-group-list
- name: UserGroup
  property_count: 4
  slug: oracle-goldengate-veridata-rest-user-group
- name: UserList
  property_count: 1
  slug: oracle-goldengate-veridata-rest-user-list
- name: User
  property_count: 7
  slug: oracle-goldengate-veridata-rest-user
- name: ValidateConnectionRequest
  property_count: 2
  slug: oracle-goldengate-veridata-rest-validate-connection-request
- name: ValidateDatabaseRequest
  property_count: 6
  slug: oracle-goldengate-veridata-rest-validate-database-request
- name: ValidationResult
  property_count: 2
  slug: oracle-goldengate-veridata-rest-validation-result
- name: WorkRequestCollection
  property_count: 1
  slug: oracle-goldengate-work-request-collection
- name: WorkRequestErrorCollection
  property_count: 1
  slug: oracle-goldengate-work-request-error-collection
- name: WorkRequestLogEntryCollection
  property_count: 1
  slug: oracle-goldengate-work-request-log-entry-collection
- name: WorkRequest
  property_count: 8
  slug: oracle-goldengate-work-request
- name: WorkRequest
  property_count: 8
  slug: oracle-goldengate-workrequest
- name: WorkRequestCollection
  property_count: 1
  slug: oracle-goldengate-workrequestcollection
- name: WorkRequestErrorCollection
  property_count: 1
  slug: oracle-goldengate-workrequesterrorcollection
- name: WorkRequestLogEntryCollection
  property_count: 1
  slug: oracle-goldengate-workrequestlogentrycollection
- name: WorkRequestSummary
  property_count: 5
  slug: oracle-goldengate-workrequestsummary
json_structures:
- name: Oracle GoldenGate Big Data Rest Command Response Structure
  property_count: 1
  slug: oracle-goldengate-big-data-rest-command-response-structure
- name: Oracle GoldenGate Big Data Rest Config File Content Structure
  property_count: 1
  slug: oracle-goldengate-big-data-rest-config-file-content-structure
- name: Oracle GoldenGate Big Data Rest Config File List Structure
  property_count: 1
  slug: oracle-goldengate-big-data-rest-config-file-list-structure
- name: Oracle GoldenGate Big Data Rest Config File Structure
  property_count: 2
  slug: oracle-goldengate-big-data-rest-config-file-structure
- name: Oracle GoldenGate Big Data Rest Create Credential Request Structure
  property_count: 2
  slug: oracle-goldengate-big-data-rest-create-credential-request-structure
- name: Oracle GoldenGate Big Data Rest Create Distribution Path Request Structure
  property_count: 2
  slug: oracle-goldengate-big-data-rest-create-distribution-path-request-structure
- name: Oracle GoldenGate Big Data Rest Create Extract Request Structure
  property_count: 4
  slug: oracle-goldengate-big-data-rest-create-extract-request-structure
- name: Oracle GoldenGate Big Data Rest Create Replicat Request Structure
  property_count: 5
  slug: oracle-goldengate-big-data-rest-create-replicat-request-structure
- name: Oracle GoldenGate Big Data Rest Credential Alias Structure
  property_count: 3
  slug: oracle-goldengate-big-data-rest-credential-alias-structure
- name: Oracle GoldenGate Big Data Rest Credential Domain List Structure
  property_count: 1
  slug: oracle-goldengate-big-data-rest-credential-domain-list-structure
- name: Oracle GoldenGate Big Data Rest Data Target Type List Structure
  property_count: 1
  slug: oracle-goldengate-big-data-rest-data-target-type-list-structure
- name: Oracle GoldenGate Big Data Rest Data Target Type Schema Structure
  property_count: 2
  slug: oracle-goldengate-big-data-rest-data-target-type-schema-structure
- name: Oracle GoldenGate Big Data Rest Distribution Path List Structure
  property_count: 1
  slug: oracle-goldengate-big-data-rest-distribution-path-list-structure
- name: Oracle GoldenGate Big Data Rest Distribution Path Structure
  property_count: 4
  slug: oracle-goldengate-big-data-rest-distribution-path-structure
- name: Oracle GoldenGate Big Data Rest Distribution Path Summary Structure
  property_count: 4
  slug: oracle-goldengate-big-data-rest-distribution-path-summary-structure
- name: Oracle GoldenGate Big Data Rest Error Response Structure
  property_count: 3
  slug: oracle-goldengate-big-data-rest-error-response-structure
- name: Oracle GoldenGate Big Data Rest Execute Command Request Structure
  property_count: 1
  slug: oracle-goldengate-big-data-rest-execute-command-request-structure
- name: Oracle GoldenGate Big Data Rest Extract List Structure
  property_count: 1
  slug: oracle-goldengate-big-data-rest-extract-list-structure
- name: Oracle GoldenGate Big Data Rest Extract Structure
  property_count: 5
  slug: oracle-goldengate-big-data-rest-extract-structure
- name: Oracle GoldenGate Big Data Rest Extract Summary Structure
  property_count: 3
  slug: oracle-goldengate-big-data-rest-extract-summary-structure
- name: Oracle GoldenGate Big Data Rest Process Command Structure
  property_count: 1
  slug: oracle-goldengate-big-data-rest-process-command-structure
- name: Oracle GoldenGate Big Data Rest Process Metrics List Structure
  property_count: 1
  slug: oracle-goldengate-big-data-rest-process-metrics-list-structure
- name: Oracle GoldenGate Big Data Rest Process Status Structure
  property_count: 4
  slug: oracle-goldengate-big-data-rest-process-status-structure
- name: Oracle GoldenGate Big Data Rest Replicat List Structure
  property_count: 1
  slug: oracle-goldengate-big-data-rest-replicat-list-structure
- name: Oracle GoldenGate Big Data Rest Replicat Statistics Structure
  property_count: 6
  slug: oracle-goldengate-big-data-rest-replicat-statistics-structure
- name: Oracle GoldenGate Big Data Rest Replicat Structure
  property_count: 7
  slug: oracle-goldengate-big-data-rest-replicat-structure
- name: Oracle GoldenGate Big Data Rest Replicat Summary Structure
  property_count: 4
  slug: oracle-goldengate-big-data-rest-replicat-summary-structure
- name: Oracle GoldenGate Big Data Rest Service Health Structure
  property_count: 2
  slug: oracle-goldengate-big-data-rest-service-health-structure
- name: Oracle GoldenGate Big Data Rest Trail List Structure
  property_count: 1
  slug: oracle-goldengate-big-data-rest-trail-list-structure
- name: Oracle GoldenGate Big Data Rest Update Extract Request Structure
  property_count: 2
  slug: oracle-goldengate-big-data-rest-update-extract-request-structure
- name: Oracle GoldenGate Big Data Rest Update Replicat Request Structure
  property_count: 2
  slug: oracle-goldengate-big-data-rest-update-replicat-request-structure
- name: Oracle GoldenGate Cloud Service Certificate Collection Structure
  property_count: 1
  slug: oracle-goldengate-cloud-service-certificate-collection-structure
- name: Oracle GoldenGate Cloud Service Certificate Structure
  property_count: 13
  slug: oracle-goldengate-cloud-service-certificate-structure
- name: Oracle GoldenGate Cloud Service Certificate Summary Structure
  property_count: 4
  slug: oracle-goldengate-cloud-service-certificate-summary-structure
- name: Oracle GoldenGate Cloud Service Change Compartment Details Structure
  property_count: 1
  slug: oracle-goldengate-cloud-service-change-compartment-details-structure
- name: Oracle GoldenGate Cloud Service Collect Diagnostics Details Structure
  property_count: 3
  slug: oracle-goldengate-cloud-service-collect-diagnostics-details-structure
- name: Oracle GoldenGate Cloud Service Connection Assignment Collection Structure
  property_count: 1
  slug: oracle-goldengate-cloud-service-connection-assignment-collection-structure
- name: Oracle GoldenGate Cloud Service Connection Assignment Structure
  property_count: 7
  slug: oracle-goldengate-cloud-service-connection-assignment-structure
- name: Oracle GoldenGate Cloud Service Connection Assignment Summary Structure
  property_count: 4
  slug: oracle-goldengate-cloud-service-connection-assignment-summary-structure
- name: Oracle GoldenGate Cloud Service Connection Collection Structure
  property_count: 1
  slug: oracle-goldengate-cloud-service-connection-collection-structure
- name: Oracle GoldenGate Cloud Service Connection Structure
  property_count: 10
  slug: oracle-goldengate-cloud-service-connection-structure
- name: Oracle GoldenGate Cloud Service Connection Summary Structure
  property_count: 5
  slug: oracle-goldengate-cloud-service-connection-summary-structure
- name: Oracle GoldenGate Cloud Service Create Certificate Details Structure
  property_count: 2
  slug: oracle-goldengate-cloud-service-create-certificate-details-structure
- name: Oracle GoldenGate Cloud Service Create Connection Assignment Details Structure
  property_count: 2
  slug: oracle-goldengate-cloud-service-create-connection-assignment-details-structure
- name: Oracle GoldenGate Cloud Service Create Connection Details Structure
  property_count: 6
  slug: oracle-goldengate-cloud-service-create-connection-details-structure
- name: Oracle GoldenGate Cloud Service Create Database Registration Details Structure
  property_count: 8
  slug: oracle-goldengate-cloud-service-create-database-registration-details-structure
- name: Oracle GoldenGate Cloud Service Create Deployment Backup Details Structure
  property_count: 6
  slug: oracle-goldengate-cloud-service-create-deployment-backup-details-structure
- name: Oracle GoldenGate Cloud Service Create Deployment Details Structure
  property_count: 12
  slug: oracle-goldengate-cloud-service-create-deployment-details-structure
- name: Oracle GoldenGate Cloud Service Create Pipeline Details Structure
  property_count: 5
  slug: oracle-goldengate-cloud-service-create-pipeline-details-structure
- name: Oracle GoldenGate Cloud Service Database Registration Collection Structure
  property_count: 1
  slug: oracle-goldengate-cloud-service-database-registration-collection-structure
- name: Oracle GoldenGate Cloud Service Database Registration Structure
  property_count: 10
  slug: oracle-goldengate-cloud-service-database-registration-structure
- name: Oracle GoldenGate Cloud Service Database Registration Summary Structure
  property_count: 4
  slug: oracle-goldengate-cloud-service-database-registration-summary-structure
- name: Oracle GoldenGate Cloud Service Deployment Backup Collection Structure
  property_count: 1
  slug: oracle-goldengate-cloud-service-deployment-backup-collection-structure
- name: Oracle GoldenGate Cloud Service Deployment Backup Structure
  property_count: 9
  slug: oracle-goldengate-cloud-service-deployment-backup-structure
- name: Oracle GoldenGate Cloud Service Deployment Backup Summary Structure
  property_count: 5
  slug: oracle-goldengate-cloud-service-deployment-backup-summary-structure
- name: Oracle GoldenGate Cloud Service Deployment Collection Structure
  property_count: 1
  slug: oracle-goldengate-cloud-service-deployment-collection-structure
- name: Oracle GoldenGate Cloud Service Deployment Structure
  property_count: 19
  slug: oracle-goldengate-cloud-service-deployment-structure
- name: Oracle GoldenGate Cloud Service Deployment Summary Structure
  property_count: 6
  slug: oracle-goldengate-cloud-service-deployment-summary-structure
- name: Oracle GoldenGate Cloud Service Deployment Version Collection Structure
  property_count: 1
  slug: oracle-goldengate-cloud-service-deployment-version-collection-structure
- name: Oracle GoldenGate Cloud Service Error Structure
  property_count: 2
  slug: oracle-goldengate-cloud-service-error-structure
- name: Oracle GoldenGate Cloud Service Pipeline Collection Structure
  property_count: 1
  slug: oracle-goldengate-cloud-service-pipeline-collection-structure
- name: Oracle GoldenGate Cloud Service Pipeline Structure
  property_count: 9
  slug: oracle-goldengate-cloud-service-pipeline-structure
- name: Oracle GoldenGate Cloud Service Pipeline Summary Structure
  property_count: 4
  slug: oracle-goldengate-cloud-service-pipeline-summary-structure
- name: Oracle GoldenGate Cloud Service Restore Deployment Details Structure
  property_count: 1
  slug: oracle-goldengate-cloud-service-restore-deployment-details-structure
- name: Oracle GoldenGate Cloud Service Start Deployment Details Structure
  property_count: 1
  slug: oracle-goldengate-cloud-service-start-deployment-details-structure
- name: Oracle GoldenGate Cloud Service Stop Deployment Details Structure
  property_count: 1
  slug: oracle-goldengate-cloud-service-stop-deployment-details-structure
- name: Oracle GoldenGate Cloud Service Update Connection Details Structure
  property_count: 3
  slug: oracle-goldengate-cloud-service-update-connection-details-structure
- name: Oracle GoldenGate Cloud Service Update Database Registration Details Structure
  property_count: 6
  slug: oracle-goldengate-cloud-service-update-database-registration-details-structure
- name: Oracle GoldenGate Cloud Service Update Deployment Details Structure
  property_count: 7
  slug: oracle-goldengate-cloud-service-update-deployment-details-structure
- name: Oracle GoldenGate Cloud Service Update Pipeline Details Structure
  property_count: 2
  slug: oracle-goldengate-cloud-service-update-pipeline-details-structure
- name: Oracle GoldenGate Cloud Service Upgrade Deployment Details Structure
  property_count: 2
  slug: oracle-goldengate-cloud-service-upgrade-deployment-details-structure
- name: Oracle GoldenGate Cloud Service Work Request Collection Structure
  property_count: 1
  slug: oracle-goldengate-cloud-service-work-request-collection-structure
- name: Oracle GoldenGate Cloud Service Work Request Error Collection Structure
  property_count: 1
  slug: oracle-goldengate-cloud-service-work-request-error-collection-structure
- name: Oracle GoldenGate Cloud Service Work Request Log Entry Collection Structure
  property_count: 1
  slug: oracle-goldengate-cloud-service-work-request-log-entry-collection-structure
- name: Oracle GoldenGate Cloud Service Work Request Structure
  property_count: 8
  slug: oracle-goldengate-cloud-service-work-request-structure
- name: Oracle GoldenGate Cloud Service Work Request Summary Structure
  property_count: 5
  slug: oracle-goldengate-cloud-service-work-request-summary-structure
- name: Oracle GoldenGate Data Streams Rest Create Data Stream Request Structure
  property_count: 4
  slug: oracle-goldengate-data-streams-rest-create-data-stream-request-structure
- name: Oracle GoldenGate Data Streams Rest Data Stream List Structure
  property_count: 1
  slug: oracle-goldengate-data-streams-rest-data-stream-list-structure
- name: Oracle GoldenGate Data Streams Rest Data Stream Structure
  property_count: 9
  slug: oracle-goldengate-data-streams-rest-data-stream-structure
- name: Oracle GoldenGate Data Streams Rest Data Stream Summary Structure
  property_count: 3
  slug: oracle-goldengate-data-streams-rest-data-stream-summary-structure
- name: Oracle GoldenGate Data Streams Rest Error Response Structure
  property_count: 2
  slug: oracle-goldengate-data-streams-rest-error-response-structure
- name: Oracle GoldenGate Data Streams Rest Update Data Stream Request Structure
  property_count: 4
  slug: oracle-goldengate-data-streams-rest-update-data-stream-request-structure
- name: Oracle GoldenGate Rest Api Version Details Structure
  property_count: 4
  slug: oracle-goldengate-rest-api-version-details-structure
- name: Oracle GoldenGate Rest Api Version List Structure
  property_count: 1
  slug: oracle-goldengate-rest-api-version-list-structure
- name: Oracle GoldenGate Rest Bulk Create Users Request Structure
  property_count: 1
  slug: oracle-goldengate-rest-bulk-create-users-request-structure
- name: Oracle GoldenGate Rest Cache Statistics Structure
  property_count: 4
  slug: oracle-goldengate-rest-cache-statistics-structure
- name: Oracle GoldenGate Rest Certificate Name List Structure
  property_count: 1
  slug: oracle-goldengate-rest-certificate-name-list-structure
- name: Oracle GoldenGate Rest Certificate Structure
  property_count: 6
  slug: oracle-goldengate-rest-certificate-structure
- name: Oracle GoldenGate Rest Certificate Type List Structure
  property_count: 1
  slug: oracle-goldengate-rest-certificate-type-list-structure
- name: Oracle GoldenGate Rest Checkpoints Structure
  property_count: 3
  slug: oracle-goldengate-rest-checkpoints-structure
- name: Oracle GoldenGate Rest Collector Path List Structure
  property_count: 1
  slug: oracle-goldengate-rest-collector-path-list-structure
- name: Oracle GoldenGate Rest Collector Path Structure
  property_count: 4
  slug: oracle-goldengate-rest-collector-path-structure
- name: Oracle GoldenGate Rest Collector Path Summary Structure
  property_count: 2
  slug: oracle-goldengate-rest-collector-path-summary-structure
- name: Oracle GoldenGate Rest Command Response Structure
  property_count: 1
  slug: oracle-goldengate-rest-command-response-structure
- name: Oracle GoldenGate Rest Config File Content Structure
  property_count: 1
  slug: oracle-goldengate-rest-config-file-content-structure
- name: Oracle GoldenGate Rest Config File List Structure
  property_count: 1
  slug: oracle-goldengate-rest-config-file-list-structure
- name: Oracle GoldenGate Rest Config File Structure
  property_count: 3
  slug: oracle-goldengate-rest-config-file-structure
- name: Oracle GoldenGate Rest Config Summary Structure
  property_count: 5
  slug: oracle-goldengate-rest-config-summary-structure
- name: Oracle GoldenGate Rest Config Type List Structure
  property_count: 1
  slug: oracle-goldengate-rest-config-type-list-structure
- name: Oracle GoldenGate Rest Connection List Structure
  property_count: 1
  slug: oracle-goldengate-rest-connection-list-structure
- name: Oracle GoldenGate Rest Create Collector Path Request Structure
  property_count: 2
  slug: oracle-goldengate-rest-create-collector-path-request-structure
- name: Oracle GoldenGate Rest Create Connection Request Structure
  property_count: 3
  slug: oracle-goldengate-rest-create-connection-request-structure
- name: Oracle GoldenGate Rest Create Credential Alias Request Structure
  property_count: 2
  slug: oracle-goldengate-rest-create-credential-alias-request-structure
- name: Oracle GoldenGate Rest Create Deployment Request Structure
  property_count: 4
  slug: oracle-goldengate-rest-create-deployment-request-structure
- name: Oracle GoldenGate Rest Create Distribution Path Request Structure
  property_count: 4
  slug: oracle-goldengate-rest-create-distribution-path-request-structure
- name: Oracle GoldenGate Rest Create Extract Request Structure
  property_count: 8
  slug: oracle-goldengate-rest-create-extract-request-structure
- name: Oracle GoldenGate Rest Create Heartbeat Table Request Structure
  property_count: 4
  slug: oracle-goldengate-rest-create-heartbeat-table-request-structure
- name: Oracle GoldenGate Rest Create Replicat Request Structure
  property_count: 7
  slug: oracle-goldengate-rest-create-replicat-request-structure
- name: Oracle GoldenGate Rest Create Service Request Structure
  property_count: 3
  slug: oracle-goldengate-rest-create-service-request-structure
- name: Oracle GoldenGate Rest Create Task Request Structure
  property_count: 3
  slug: oracle-goldengate-rest-create-task-request-structure
- name: Oracle GoldenGate Rest Create User Request Structure
  property_count: 2
  slug: oracle-goldengate-rest-create-user-request-structure
- name: Oracle GoldenGate Rest Credential Alias List Structure
  property_count: 1
  slug: oracle-goldengate-rest-credential-alias-list-structure
- name: Oracle GoldenGate Rest Credential Alias Structure
  property_count: 3
  slug: oracle-goldengate-rest-credential-alias-structure
- name: Oracle GoldenGate Rest Credential Domain List Structure
  property_count: 1
  slug: oracle-goldengate-rest-credential-domain-list-structure
- name: Oracle GoldenGate Rest Database Connection Structure
  property_count: 4
  slug: oracle-goldengate-rest-database-connection-structure
- name: Oracle GoldenGate Rest Database Name List Structure
  property_count: 1
  slug: oracle-goldengate-rest-database-name-list-structure
- name: Oracle GoldenGate Rest Database Statistics Structure
  property_count: 6
  slug: oracle-goldengate-rest-database-statistics-structure
- name: Oracle GoldenGate Rest Deployment List Structure
  property_count: 1
  slug: oracle-goldengate-rest-deployment-list-structure
- name: Oracle GoldenGate Rest Deployment Structure
  property_count: 7
  slug: oracle-goldengate-rest-deployment-structure
- name: Oracle GoldenGate Rest Deployment Summary Structure
  property_count: 3
  slug: oracle-goldengate-rest-deployment-summary-structure
- name: Oracle GoldenGate Rest Distribution Path List Structure
  property_count: 1
  slug: oracle-goldengate-rest-distribution-path-list-structure
- name: Oracle GoldenGate Rest Distribution Path Structure
  property_count: 6
  slug: oracle-goldengate-rest-distribution-path-structure
- name: Oracle GoldenGate Rest Distribution Path Summary Structure
  property_count: 4
  slug: oracle-goldengate-rest-distribution-path-summary-structure
- name: Oracle GoldenGate Rest Encryption Key List Structure
  property_count: 1
  slug: oracle-goldengate-rest-encryption-key-list-structure
- name: Oracle GoldenGate Rest Encryption Key Structure
  property_count: 3
  slug: oracle-goldengate-rest-encryption-key-structure
- name: Oracle GoldenGate Rest Error Response Structure
  property_count: 3
  slug: oracle-goldengate-rest-error-response-structure
- name: Oracle GoldenGate Rest Event List Structure
  property_count: 1
  slug: oracle-goldengate-rest-event-list-structure
- name: Oracle GoldenGate Rest Execute Command Request Structure
  property_count: 1
  slug: oracle-goldengate-rest-execute-command-request-structure
- name: Oracle GoldenGate Rest Extract List Structure
  property_count: 1
  slug: oracle-goldengate-rest-extract-list-structure
- name: Oracle GoldenGate Rest Extract Structure
  property_count: 10
  slug: oracle-goldengate-rest-extract-structure
- name: Oracle GoldenGate Rest Extract Summary Structure
  property_count: 4
  slug: oracle-goldengate-rest-extract-summary-structure
- name: Oracle GoldenGate Rest Extract Trail List Structure
  property_count: 1
  slug: oracle-goldengate-rest-extract-trail-list-structure
- name: Oracle GoldenGate Rest Health Check Summary Structure
  property_count: 3
  slug: oracle-goldengate-rest-health-check-summary-structure
- name: Oracle GoldenGate Rest Heartbeat Entries Structure
  property_count: 1
  slug: oracle-goldengate-rest-heartbeat-entries-structure
- name: Oracle GoldenGate Rest Heartbeat Metrics Structure
  property_count: 3
  slug: oracle-goldengate-rest-heartbeat-metrics-structure
- name: Oracle GoldenGate Rest Heartbeat Table Structure
  property_count: 5
  slug: oracle-goldengate-rest-heartbeat-table-structure
- name: Oracle GoldenGate Rest Link Structure
  property_count: 3
  slug: oracle-goldengate-rest-link-structure
- name: Oracle GoldenGate Rest Log Content Structure
  property_count: 3
  slug: oracle-goldengate-rest-log-content-structure
- name: Oracle GoldenGate Rest Log List Structure
  property_count: 1
  slug: oracle-goldengate-rest-log-list-structure
- name: Oracle GoldenGate Rest Master Key Version List Structure
  property_count: 1
  slug: oracle-goldengate-rest-master-key-version-list-structure
- name: Oracle GoldenGate Rest Master Key Version Structure
  property_count: 3
  slug: oracle-goldengate-rest-master-key-version-structure
- name: Oracle GoldenGate Rest Message Code List Structure
  property_count: 1
  slug: oracle-goldengate-rest-message-code-list-structure
- name: Oracle GoldenGate Rest Message Explanation Structure
  property_count: 4
  slug: oracle-goldengate-rest-message-explanation-structure
- name: Oracle GoldenGate Rest Message List Structure
  property_count: 1
  slug: oracle-goldengate-rest-message-list-structure
- name: Oracle GoldenGate Rest Modify Log Request Structure
  property_count: 1
  slug: oracle-goldengate-rest-modify-log-request-structure
- name: Oracle GoldenGate Rest Monitoring Message List Structure
  property_count: 1
  slug: oracle-goldengate-rest-monitoring-message-list-structure
- name: Oracle GoldenGate Rest Parameter Info Structure
  property_count: 5
  slug: oracle-goldengate-rest-parameter-info-structure
- name: Oracle GoldenGate Rest Parameter Name List Structure
  property_count: 1
  slug: oracle-goldengate-rest-parameter-name-list-structure
- name: Oracle GoldenGate Rest Path Statistics Structure
  property_count: 4
  slug: oracle-goldengate-rest-path-statistics-structure
- name: Oracle GoldenGate Rest Process Command Structure
  property_count: 2
  slug: oracle-goldengate-rest-process-command-structure
- name: Oracle GoldenGate Rest Process History Structure
  property_count: 2
  slug: oracle-goldengate-rest-process-history-structure
- name: Oracle GoldenGate Rest Process Metrics List Structure
  property_count: 1
  slug: oracle-goldengate-rest-process-metrics-list-structure
- name: Oracle GoldenGate Rest Process Metrics Structure
  property_count: 8
  slug: oracle-goldengate-rest-process-metrics-structure
- name: Oracle GoldenGate Rest Process Performance Structure
  property_count: 4
  slug: oracle-goldengate-rest-process-performance-structure
- name: Oracle GoldenGate Rest Process Status Structure
  property_count: 5
  slug: oracle-goldengate-rest-process-status-structure
- name: Oracle GoldenGate Rest Replicat List Structure
  property_count: 1
  slug: oracle-goldengate-rest-replicat-list-structure
- name: Oracle GoldenGate Rest Replicat Structure
  property_count: 8
  slug: oracle-goldengate-rest-replicat-structure
- name: Oracle GoldenGate Rest Replicat Summary Structure
  property_count: 3
  slug: oracle-goldengate-rest-replicat-summary-structure
- name: Oracle GoldenGate Rest Report List Structure
  property_count: 1
  slug: oracle-goldengate-rest-report-list-structure
- name: Oracle GoldenGate Rest Report Structure
  property_count: 2
  slug: oracle-goldengate-rest-report-structure
- name: Oracle GoldenGate Rest Request List Structure
  property_count: 1
  slug: oracle-goldengate-rest-request-list-structure
- name: Oracle GoldenGate Rest Request Status Structure
  property_count: 5
  slug: oracle-goldengate-rest-request-status-structure
- name: Oracle GoldenGate Rest Role List Structure
  property_count: 1
  slug: oracle-goldengate-rest-role-list-structure
- name: Oracle GoldenGate Rest Service Health Details Structure
  property_count: 2
  slug: oracle-goldengate-rest-service-health-details-structure
- name: Oracle GoldenGate Rest Service List Structure
  property_count: 1
  slug: oracle-goldengate-rest-service-list-structure
- name: Oracle GoldenGate Rest Service Structure
  property_count: 5
  slug: oracle-goldengate-rest-service-structure
- name: Oracle GoldenGate Rest Service Summary Structure
  property_count: 4
  slug: oracle-goldengate-rest-service-summary-structure
- name: Oracle GoldenGate Rest Status Change List Structure
  property_count: 1
  slug: oracle-goldengate-rest-status-change-list-structure
- name: Oracle GoldenGate Rest Table List Structure
  property_count: 1
  slug: oracle-goldengate-rest-table-list-structure
- name: Oracle GoldenGate Rest Task List Structure
  property_count: 1
  slug: oracle-goldengate-rest-task-list-structure
- name: Oracle GoldenGate Rest Task Structure
  property_count: 5
  slug: oracle-goldengate-rest-task-structure
- name: Oracle GoldenGate Rest Task Summary Structure
  property_count: 3
  slug: oracle-goldengate-rest-task-summary-structure
- name: Oracle GoldenGate Rest Trail List Structure
  property_count: 1
  slug: oracle-goldengate-rest-trail-list-structure
- name: Oracle GoldenGate Rest Trandata Request Structure
  property_count: 2
  slug: oracle-goldengate-rest-trandata-request-structure
- name: Oracle GoldenGate Rest Trandata Response Structure
  property_count: 2
  slug: oracle-goldengate-rest-trandata-response-structure
- name: Oracle GoldenGate Rest Update Collector Path Request Structure
  property_count: 3
  slug: oracle-goldengate-rest-update-collector-path-request-structure
- name: Oracle GoldenGate Rest Update Deployment Request Structure
  property_count: 3
  slug: oracle-goldengate-rest-update-deployment-request-structure
- name: Oracle GoldenGate Rest Update Distribution Path Request Structure
  property_count: 3
  slug: oracle-goldengate-rest-update-distribution-path-request-structure
- name: Oracle GoldenGate Rest Update Extract Request Structure
  property_count: 5
  slug: oracle-goldengate-rest-update-extract-request-structure
- name: Oracle GoldenGate Rest Update Heartbeat Table Request Structure
  property_count: 3
  slug: oracle-goldengate-rest-update-heartbeat-table-request-structure
- name: Oracle GoldenGate Rest Update Replicat Request Structure
  property_count: 5
  slug: oracle-goldengate-rest-update-replicat-request-structure
- name: Oracle GoldenGate Rest Update Service Request Structure
  property_count: 3
  slug: oracle-goldengate-rest-update-service-request-structure
- name: Oracle GoldenGate Rest Update Task Request Structure
  property_count: 3
  slug: oracle-goldengate-rest-update-task-request-structure
- name: Oracle GoldenGate Rest Update User Request Structure
  property_count: 2
  slug: oracle-goldengate-rest-update-user-request-structure
- name: Oracle GoldenGate Rest User List Structure
  property_count: 1
  slug: oracle-goldengate-rest-user-list-structure
- name: Oracle GoldenGate Rest User Structure
  property_count: 3
  slug: oracle-goldengate-rest-user-structure
- name: Oracle GoldenGate Rest Validation Result Structure
  property_count: 2
  slug: oracle-goldengate-rest-validation-result-structure
- name: Oracle GoldenGate Stream Analytics Rest Artifact Import Structure
  property_count: 3
  slug: oracle-goldengate-stream-analytics-rest-artifact-import-structure
- name: Oracle GoldenGate Stream Analytics Rest Create User Request Structure
  property_count: 2
  slug: oracle-goldengate-stream-analytics-rest-create-user-request-structure
- name: Oracle GoldenGate Stream Analytics Rest Error Response Structure
  property_count: 2
  slug: oracle-goldengate-stream-analytics-rest-error-response-structure
- name: Oracle GoldenGate Stream Analytics Rest Import Result Structure
  property_count: 3
  slug: oracle-goldengate-stream-analytics-rest-import-result-structure
- name: Oracle GoldenGate Stream Analytics Rest Pipeline Export Structure
  property_count: 3
  slug: oracle-goldengate-stream-analytics-rest-pipeline-export-structure
- name: Oracle GoldenGate Stream Analytics Rest Pipeline List Structure
  property_count: 1
  slug: oracle-goldengate-stream-analytics-rest-pipeline-list-structure
- name: Oracle GoldenGate Stream Analytics Rest Pipeline Source Structure
  property_count: 4
  slug: oracle-goldengate-stream-analytics-rest-pipeline-source-structure
- name: Oracle GoldenGate Stream Analytics Rest Pipeline Stage Structure
  property_count: 4
  slug: oracle-goldengate-stream-analytics-rest-pipeline-stage-structure
- name: Oracle GoldenGate Stream Analytics Rest Pipeline Structure
  property_count: 10
  slug: oracle-goldengate-stream-analytics-rest-pipeline-structure
- name: Oracle GoldenGate Stream Analytics Rest Pipeline Target Structure
  property_count: 4
  slug: oracle-goldengate-stream-analytics-rest-pipeline-target-structure
- name: Oracle GoldenGate Stream Analytics Rest Publish Pipeline Request Structure
  property_count: 1
  slug: oracle-goldengate-stream-analytics-rest-publish-pipeline-request-structure
- name: Oracle GoldenGate Stream Analytics Rest Update User Request Structure
  property_count: 2
  slug: oracle-goldengate-stream-analytics-rest-update-user-request-structure
- name: Oracle GoldenGate Stream Analytics Rest User List Structure
  property_count: 1
  slug: oracle-goldengate-stream-analytics-rest-user-list-structure
- name: Oracle GoldenGate Stream Analytics Rest User Structure
  property_count: 3
  slug: oracle-goldengate-stream-analytics-rest-user-structure
- name: Oracle GoldenGate Structure
  property_count: 0
  slug: oracle-goldengate-structure
- name: Oracle GoldenGate Veridata Rest Clone Group Request Structure
  property_count: 1
  slug: oracle-goldengate-veridata-rest-clone-group-request-structure
- name: Oracle GoldenGate Veridata Rest Column Mapping List Structure
  property_count: 1
  slug: oracle-goldengate-veridata-rest-column-mapping-list-structure
- name: Oracle GoldenGate Veridata Rest Column Mapping Structure
  property_count: 3
  slug: oracle-goldengate-veridata-rest-column-mapping-structure
- name: Oracle GoldenGate Veridata Rest Compare Pair List Structure
  property_count: 1
  slug: oracle-goldengate-veridata-rest-compare-pair-list-structure
- name: Oracle GoldenGate Veridata Rest Compare Pair Statistics List Structure
  property_count: 1
  slug: oracle-goldengate-veridata-rest-compare-pair-statistics-list-structure
- name: Oracle GoldenGate Veridata Rest Compare Pair Structure
  property_count: 8
  slug: oracle-goldengate-veridata-rest-compare-pair-structure
- name: Oracle GoldenGate Veridata Rest Comparison Report Structure
  property_count: 6
  slug: oracle-goldengate-veridata-rest-comparison-report-structure
- name: Oracle GoldenGate Veridata Rest Connection List Structure
  property_count: 1
  slug: oracle-goldengate-veridata-rest-connection-list-structure
- name: Oracle GoldenGate Veridata Rest Connection Metadata Structure
  property_count: 1
  slug: oracle-goldengate-veridata-rest-connection-metadata-structure
- name: Oracle GoldenGate Veridata Rest Connection Status Structure
  property_count: 3
  slug: oracle-goldengate-veridata-rest-connection-status-structure
- name: Oracle GoldenGate Veridata Rest Connection Structure
  property_count: 10
  slug: oracle-goldengate-veridata-rest-connection-structure
- name: Oracle GoldenGate Veridata Rest Create Compare Pairs Request Structure
  property_count: 1
  slug: oracle-goldengate-veridata-rest-create-compare-pairs-request-structure
- name: Oracle GoldenGate Veridata Rest Create Connection Request Structure
  property_count: 11
  slug: oracle-goldengate-veridata-rest-create-connection-request-structure
- name: Oracle GoldenGate Veridata Rest Create Group Request Structure
  property_count: 5
  slug: oracle-goldengate-veridata-rest-create-group-request-structure
- name: Oracle GoldenGate Veridata Rest Create Job Request Structure
  property_count: 4
  slug: oracle-goldengate-veridata-rest-create-job-request-structure
- name: Oracle GoldenGate Veridata Rest Create Profile Request Structure
  property_count: 5
  slug: oracle-goldengate-veridata-rest-create-profile-request-structure
- name: Oracle GoldenGate Veridata Rest Create User Group Request Structure
  property_count: 3
  slug: oracle-goldengate-veridata-rest-create-user-group-request-structure
- name: Oracle GoldenGate Veridata Rest Create User Request Structure
  property_count: 7
  slug: oracle-goldengate-veridata-rest-create-user-request-structure
- name: Oracle GoldenGate Veridata Rest Error Response Structure
  property_count: 2
  slug: oracle-goldengate-veridata-rest-error-response-structure
- name: Oracle GoldenGate Veridata Rest Group List Structure
  property_count: 1
  slug: oracle-goldengate-veridata-rest-group-list-structure
- name: Oracle GoldenGate Veridata Rest Group Structure
  property_count: 7
  slug: oracle-goldengate-veridata-rest-group-structure
- name: Oracle GoldenGate Veridata Rest Import Result Structure
  property_count: 3
  slug: oracle-goldengate-veridata-rest-import-result-structure
- name: Oracle GoldenGate Veridata Rest Job Execution Structure
  property_count: 5
  slug: oracle-goldengate-veridata-rest-job-execution-structure
- name: Oracle GoldenGate Veridata Rest Job List Structure
  property_count: 1
  slug: oracle-goldengate-veridata-rest-job-list-structure
- name: Oracle GoldenGate Veridata Rest Job Statistics List Structure
  property_count: 1
  slug: oracle-goldengate-veridata-rest-job-statistics-list-structure
- name: Oracle GoldenGate Veridata Rest Job Structure
  property_count: 6
  slug: oracle-goldengate-veridata-rest-job-structure
- name: Oracle GoldenGate Veridata Rest Login Response Structure
  property_count: 3
  slug: oracle-goldengate-veridata-rest-login-response-structure
- name: Oracle GoldenGate Veridata Rest Mapping Object List Structure
  property_count: 1
  slug: oracle-goldengate-veridata-rest-mapping-object-list-structure
- name: Oracle GoldenGate Veridata Rest Mapping Rules Request Structure
  property_count: 3
  slug: oracle-goldengate-veridata-rest-mapping-rules-request-structure
- name: Oracle GoldenGate Veridata Rest Metadata Request Structure
  property_count: 2
  slug: oracle-goldengate-veridata-rest-metadata-request-structure
- name: Oracle GoldenGate Veridata Rest Out Of Sync Data Structure
  property_count: 2
  slug: oracle-goldengate-veridata-rest-out-of-sync-data-structure
- name: Oracle GoldenGate Veridata Rest Profile List Structure
  property_count: 1
  slug: oracle-goldengate-veridata-rest-profile-list-structure
- name: Oracle GoldenGate Veridata Rest Profile Structure
  property_count: 7
  slug: oracle-goldengate-veridata-rest-profile-structure
- name: Oracle GoldenGate Veridata Rest Repair Execution Structure
  property_count: 3
  slug: oracle-goldengate-veridata-rest-repair-execution-structure
- name: Oracle GoldenGate Veridata Rest Repair Job Request Structure
  property_count: 1
  slug: oracle-goldengate-veridata-rest-repair-job-request-structure
- name: Oracle GoldenGate Veridata Rest Repair Report Structure
  property_count: 6
  slug: oracle-goldengate-veridata-rest-repair-report-structure
- name: Oracle GoldenGate Veridata Rest Repair Statistics List Structure
  property_count: 1
  slug: oracle-goldengate-veridata-rest-repair-statistics-list-structure
- name: Oracle GoldenGate Veridata Rest Repaired Row Details Structure
  property_count: 2
  slug: oracle-goldengate-veridata-rest-repaired-row-details-structure
- name: Oracle GoldenGate Veridata Rest Replace Compare Pair Request Structure
  property_count: 5
  slug: oracle-goldengate-veridata-rest-replace-compare-pair-request-structure
- name: Oracle GoldenGate Veridata Rest Replace Job Request Structure
  property_count: 4
  slug: oracle-goldengate-veridata-rest-replace-job-request-structure
- name: Oracle GoldenGate Veridata Rest Replace User Group Request Structure
  property_count: 3
  slug: oracle-goldengate-veridata-rest-replace-user-group-request-structure
- name: Oracle GoldenGate Veridata Rest Replace User Request Structure
  property_count: 5
  slug: oracle-goldengate-veridata-rest-replace-user-request-structure
- name: Oracle GoldenGate Veridata Rest Run Job Request Structure
  property_count: 1
  slug: oracle-goldengate-veridata-rest-run-job-request-structure
- name: Oracle GoldenGate Veridata Rest Server Configuration Structure
  property_count: 4
  slug: oracle-goldengate-veridata-rest-server-configuration-structure
- name: Oracle GoldenGate Veridata Rest Server Info Structure
  property_count: 4
  slug: oracle-goldengate-veridata-rest-server-info-structure
- name: Oracle GoldenGate Veridata Rest Server Logs Structure
  property_count: 1
  slug: oracle-goldengate-veridata-rest-server-logs-structure
- name: Oracle GoldenGate Veridata Rest Update Connection Request Structure
  property_count: 6
  slug: oracle-goldengate-veridata-rest-update-connection-request-structure
- name: Oracle GoldenGate Veridata Rest Update Group Request Structure
  property_count: 3
  slug: oracle-goldengate-veridata-rest-update-group-request-structure
- name: Oracle GoldenGate Veridata Rest Update Profile Request Structure
  property_count: 4
  slug: oracle-goldengate-veridata-rest-update-profile-request-structure
- name: Oracle GoldenGate Veridata Rest Update Server Configuration Request Structure
  property_count: 3
  slug: oracle-goldengate-veridata-rest-update-server-configuration-request-structure
- name: Oracle GoldenGate Veridata Rest User Group List Structure
  property_count: 1
  slug: oracle-goldengate-veridata-rest-user-group-list-structure
- name: Oracle GoldenGate Veridata Rest User Group Structure
  property_count: 4
  slug: oracle-goldengate-veridata-rest-user-group-structure
- name: Oracle GoldenGate Veridata Rest User List Structure
  property_count: 1
  slug: oracle-goldengate-veridata-rest-user-list-structure
- name: Oracle GoldenGate Veridata Rest User Structure
  property_count: 7
  slug: oracle-goldengate-veridata-rest-user-structure
- name: Oracle GoldenGate Veridata Rest Validate Connection Request Structure
  property_count: 2
  slug: oracle-goldengate-veridata-rest-validate-connection-request-structure
- name: Oracle GoldenGate Veridata Rest Validate Database Request Structure
  property_count: 6
  slug: oracle-goldengate-veridata-rest-validate-database-request-structure
- name: Oracle GoldenGate Veridata Rest Validation Result Structure
  property_count: 2
  slug: oracle-goldengate-veridata-rest-validation-result-structure
jsonld:
- class_count: 0
  name: Oracle Goldengate Big Data Rest Context
  property_count: 0
  slug: oracle-goldengate-big-data-rest-context
- class_count: 0
  name: Oracle Goldengate Cloud Service Context
  property_count: 0
  slug: oracle-goldengate-cloud-service-context
- class_count: 0
  name: Oracle Goldengate Context
  property_count: 16
  slug: oracle-goldengate-context
- class_count: 0
  name: Oracle Goldengate Data Streams Rest Context
  property_count: 0
  slug: oracle-goldengate-data-streams-rest-context
- class_count: 0
  name: Oracle Goldengate Rest Context
  property_count: 0
  slug: oracle-goldengate-rest-context
- class_count: 0
  name: Oracle Goldengate Stream Analytics Rest Context
  property_count: 0
  slug: oracle-goldengate-stream-analytics-rest-context
- class_count: 0
  name: Oracle Goldengate Veridata Rest Context
  property_count: 0
  slug: oracle-goldengate-veridata-rest-context
layout: provider
modified: '2026-09-16'
name: Oracle GoldenGate
nav: Providers
network: true
overview: 'Oracle GoldenGate publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Artifacts API, Certificates API, Commands API, and 34 more. Tagged areas include Change Data Capture, Data Integration, Data Synchronization, Database, and Enterprise.


  The Oracle GoldenGate catalog on APIs.io includes 7 JSON-LD contexts and 3 Spectral governance rulesets.


  Oracle GoldenGate''s developer surface includes sandbox, authentication, developer portal, engineering blog, pricing, getting-started guide, documentation, and 65 more developer resources.'
plans:
- name: Oracle GoldenGate Plans Pricing
  plan_count: 8
  slug: oracle-goldengate-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: Oracle GoldenGate Rate Limits
  slug: oracle-goldengate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Oracle GoldenGate — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: oracle-goldengate-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Oracle GoldenGate API Rules
  rule_count: 71
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 13
  slug: oracle-goldengate-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Oracle GoldenGate API Rules
  rule_count: 17
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 7
  slug: oracle-goldengate-spectral-rules
score:
  band: exemplar
  composite: 70.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: base
      contribution: 0.67
      facet: open_source
      score: 75.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.99
  coverage:
    artifact_dirs: 43
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 78.0
    developer_ergonomics: 82.0
    discoverability: 78.6
    operational_transparency: 54.8
  open_source:
    applies: true
    score: 75.0
  previous_composite: 70.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 37
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/oracle-goldengate/oracle-goldengate-2026-06-20T191134.png
security:
- kind: authentication
  name: Oracle GoldenGate Authentication
  slug: oracle-goldengate-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Oracle GoldenGate Domain Security
  slug: oracle-goldengate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: oracle-goldengate-create-and-start-pipeline
  slug: oracle-goldengate-create-and-start-pipeline
  url: https://artifacts.apis.io/oracle-goldengate/skills/oracle-goldengate-create-and-start-pipeline.md
- name: oracle-goldengate-create-data-stream
  slug: oracle-goldengate-create-data-stream
  url: https://artifacts.apis.io/oracle-goldengate/skills/oracle-goldengate-create-data-stream.md
- name: oracle-goldengate-create-replicat-and-check-status
  slug: oracle-goldengate-create-replicat-and-check-status
  url: https://artifacts.apis.io/oracle-goldengate/skills/oracle-goldengate-create-replicat-and-check-status.md
- name: oracle-goldengate-manage-extracts
  slug: oracle-goldengate-manage-extracts
  url: https://artifacts.apis.io/oracle-goldengate/skills/oracle-goldengate-manage-extracts.md
slug: oracle-goldengate
tags:
- Change Data Capture
- Data Integration
- Data Synchronization
- Database
- Enterprise
- Real-Time Replication
use_cases:
- Real-time data warehouse loading and synchronization
- Database migration with zero downtime
- Active-active database replication for high availability
- Streaming data to big data platforms (Kafka, Hadoop, Elasticsearch)
- Cloud migration from on-premises Oracle databases to OCI
- Data verification and compliance auditing
- Real-time analytics pipeline construction
website: https://www.oracle.com/integration/goldengate/
---
