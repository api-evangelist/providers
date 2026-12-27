---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 229
  human_in_the_loop: 4
  name: Oracle Essbase Agentic Access
  operation_count: 435
  slug: oracle-essbase-agentic-access
  summary_line: 435 operations · 229 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: 'Java API for developing applications that interact with Oracle Essbase for data loading, calculations, and retrievals. Provides libraries, samples, and documentation for building Essbase client tools '
  name: Essbase Java API
  slug: essbase-java-api
- description: 'MaxL is the multi-dimensional database access language for Essbase that provides a scripting-based interface for administering and querying Essbase. It enables automation of administrative operations '
  name: Essbase MaxL Scripting Interface
  slug: essbase-maxl-scripting-interface
- description: Command-line interface for administering and managing Essbase applications and databases. Provides command-line access for common administrative tasks including application management, data operations
  name: Essbase CLI (Command Line Interface)
  slug: essbase-cli-command-line-interface
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage application-level configuration settings
  name: Oracle Essbase Application Configuration API
  phrasing_intents:
  - id: listApplicationConfigurations
    intent: List an application's configuration properties
    question: What configuration properties are set on an Essbase application?
  - id: updateApplicationConfigurations
    intent: Update an application's configuration properties
    question: How do I change several configuration properties on an application at once?
  - id: ApplicationConfiguration.addConfiguration
    intent: Add a configuration property to an application
    question: How do I add a new configuration property to an application?
  - id: ApplicationConfiguration.getConfiguration
    intent: Get one application configuration property
    question: What value is a specific configuration property set to on an application?
  - id: ApplicationConfiguration.setConfiguration
    intent: Update one application configuration property
    question: How do I change the value of a single configuration property?
  - id: ApplicationConfiguration.deleteConfiguration
    intent: Delete an application configuration property
    question: How do I remove a configuration property from an application?
  - id: ApplicationConfiguration.getConfigurationKeys
    intent: List an application's configuration property names
    question: Which configuration property names are set on an application?
  phrasing_ops: 7
  slug: oracle-essbase-application-configuration-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage Essbase applications and their lifecycle
  name: Oracle Essbase Applications API
  phrasing_intents:
  - id: listApplications
    intent: List Essbase applications
    question: Which Essbase applications can I access?
  - id: createApplication
    intent: Create an Essbase application and database
    question: How do I create a new Essbase application with a database?
  - id: getApplication
    intent: Get an Essbase application
    question: What is the status and owner of an Essbase application?
  - id: startStopApplication
    intent: Start or stop an Essbase application
    question: How do I stop an Essbase application so no users can connect?
  - id: deleteApplication
    intent: Delete an Essbase application
    question: How do I delete an Essbase application and its databases?
  - id: copyApplication
    intent: Copy an Essbase application
    question: Can I make a copy of an existing Essbase application?
  - id: renameApplication
    intent: Rename an Essbase application
    question: How do I rename an existing Essbase application?
  - id: getApplicationTreeView
    intent: Get the application tree view
    question: Can I see all Essbase applications and databases in a tree?
  phrasing_ops: 33
  slug: oracle-essbase-applications-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage global and application-level connections
  name: Oracle Essbase Connections API
  phrasing_intents:
  - id: listApplicationConnections
    intent: List connections for an application
    question: Which database connections are defined for my Essbase application?
  - id: createApplicationConnection
    intent: Create a connection for an application
    question: How do I add a new database connection to an application?
  - id: getApplicationConnection
    intent: Get an application connection
    question: What host and port does a specific application connection use?
  - id: updateApplicationConnection
    intent: Update an application connection
    question: How do I change the host or password of an application connection?
  - id: deleteApplicationConnection
    intent: Delete an application connection
    question: How do I remove a connection from an application?
  - id: testSavedApplicationConnection
    intent: Test a saved application connection
    question: Can I check that an existing connection on an application still works?
  - id: testNewApplicationConnection
    intent: Test a new application connection before saving
    question: Can I test a connection configuration before saving it to an application?
  - id: listGlobalConnections
    intent: List global connections across applications
    question: Which global connections are available to all my applications?
  phrasing_ops: 12
  slug: oracle-essbase-connections-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage databases (cubes) within applications
  name: Oracle Essbase Databases API
  phrasing_intents:
  - id: listDatabases
    intent: List databases in an application
    question: Which cubes are in my Essbase application?
  - id: getDatabase
    intent: Get a database's details
    question: What is the status and type of a specific cube?
  - id: startStopDatabase
    intent: Start or stop a database
    question: How do I shut down a cube temporarily?
  - id: deleteDatabase
    intent: Delete a database
    question: How do I permanently remove a cube from an application?
  - id: copyDatabase
    intent: Copy a database within an application
    question: Can I duplicate a cube into a new database name in the same app?
  - id: renameDatabase
    intent: Rename a database
    question: How do I rename an existing cube?
  - id: listAliases
    intent: List alias tables for a database
    question: Which alias tables are defined for a cube?
  - id: getActiveAlias
    intent: Get the active alias table
    question: Which alias table is currently active on a cube?
  phrasing_ops: 14
  slug: oracle-essbase-databases-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: View dimension information, generations, and levels
  name: Oracle Essbase Dimensions API
  phrasing_intents:
  - id: listDimensions
    intent: List a database's dimensions
    question: Which dimensions are defined in my Essbase database outline?
  - id: getDimension
    intent: Get a dimension's type and storage
    question: Is a given dimension a dense or sparse dimension?
  - id: listDimensionGenerations
    intent: List a dimension's generation hierarchy
    question: How are the generations of a dimension nested?
  - id: listDimensionLevels
    intent: List a dimension's level hierarchy
    question: How are the levels of a dimension structured?
  - id: Dimensions.getDimGenerations
    intent: Get one generation of a dimension
    question: What are the properties of a specific generation of a dimension?
  - id: Dimensions.editDimGenerations
    intent: Update a dimension generation
    question: Can I rename a generation of a dimension?
  - id: Dimensions.getDimLevels
    intent: Get one level of a dimension
    question: What are the properties of a specific level of a dimension?
  - id: Dimensions.editDimLevels
    intent: Update a dimension level
    question: Can I rename a level of a dimension?
  phrasing_ops: 8
  slug: oracle-essbase-dimensions-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Upload, download, copy, move, and delete files in the Essbase file catalog
  name: Oracle Essbase Files API
  phrasing_intents:
  - id: listRootFolders
    intent: List root folders in the file catalog
    question: What root folders exist in the Essbase file catalog?
  - id: listFilesOrDownload
    intent: List files in a folder or download a file
    question: Can I list the files inside a folder in the file catalog?
  - id: uploadFile
    intent: Upload a file to the file catalog
    question: How do I upload a file into the Essbase file catalog?
  - id: deleteFile
    intent: Delete a file or folder from the file catalog
    question: Can I delete a file or folder from the file catalog?
  - id: copyFile
    intent: Copy a file or folder in the file catalog
    question: How do I copy a file from one folder to another in the file catalog?
  - id: moveFile
    intent: Move a file or folder in the file catalog
    question: How do I move a file to a different folder in the file catalog?
  - id: Files.abortUpload
    intent: Abort a multipart file upload
    question: How do I cancel a large file upload that's in progress?
  - id: Files.createUpload
    intent: Start a multipart file upload
    question: How do I begin a multipart upload of a large file?
  phrasing_ops: 16
  slug: oracle-essbase-files-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage database security filters
  name: Oracle Essbase Filters API
  phrasing_intents:
  - id: listFilters
    intent: List security filters on a database
    question: Which security filters are defined on my Essbase database?
  - id: createFilter
    intent: Create a security filter on a database
    question: How do I restrict access to certain members of a cube with a security filter?
  - id: getFilter
    intent: Get a security filter
    question: What rows does a particular security filter contain?
  - id: updateFilter
    intent: Update a security filter
    question: How do I change the rows in an existing security filter?
  - id: deleteFilter
    intent: Delete a security filter
    question: How do I remove a security filter from a database?
  - id: Filters.validateFilter
    intent: Validate a security filter
    question: Can I check a filter's rows are valid before saving it?
  - id: Filters.getFilterPermissions
    intent: Get who a filter grants access to
    question: Which users or groups does a security filter give access to?
  - id: Filters.addFilterPermission
    intent: Add a user or group to a filter
    question: How do I give a user or group access through a security filter?
  phrasing_ops: 13
  slug: oracle-essbase-filters-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage user groups and memberships
  name: Oracle Essbase Groups API
  phrasing_intents:
  - id: listGroups
    intent: List user groups in Essbase
    question: Which user groups are defined in my Essbase instance?
  - id: createGroup
    intent: Create a user group
    question: How do I create a new user group in Essbase?
  - id: getGroup
    intent: Get an Essbase user group
    question: What role and members does a particular group have?
  - id: updateGroup
    intent: Update an Essbase user group
    question: How do I rename an existing group or change its role?
  - id: deleteGroup
    intent: Delete an Essbase user group
    question: How do I delete a user group I no longer need?
  - id: listGroupMembers
    intent: List members of a group
    question: Who are the users and sub-groups in a particular group?
  - id: Users.deleteGroups
    intent: Bulk delete groups from a file
    question: How do I delete several groups at once from a text file?
  - id: Groups.getUserMembersOfGroup
    intent: List the user members of a group
    question: Which individual users belong to a given group?
  phrasing_ops: 17
  slug: oracle-essbase-groups-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Execute and monitor asynchronous jobs such as data loads, calculations, and exports
  name: Oracle Essbase Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List executed Essbase jobs
    question: Which Essbase jobs have run on a database?
  - id: executeJob
    intent: Run an asynchronous Essbase job
    question: How do I run a dataload or calc on an Essbase database asynchronously?
  - id: getJob
    intent: Get an executed job's status
    question: Has my Essbase job finished yet?
  - id: deleteJob
    intent: Delete a job record
    question: Can I remove the record of a job I already ran?
  - id: rerunJob
    intent: Rerun a previously executed job
    question: Can I rerun a job I already ran with the same parameters?
  - id: Jobs.getJobInfo
    intent: Get job information by ID
    question: What type and status is a given job?
  - id: Jobs.executeByJobId
    intent: Rerun a job and return new job info
    question: Can I rerun a job and get a new job ID back?
  - id: Jobs.purge
    intent: Purge Essbase job records
    question: Can I delete all job records older than a certain time?
  phrasing_ops: 9
  slug: oracle-essbase-jobs-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage locks on database objects and blocks
  name: Oracle Essbase Locks API
  phrasing_intents:
  - id: listLocks
    intent: List locks on an Essbase database
    question: Which objects are locked in my Essbase database right now?
  - id: unlockObject
    intent: Release a named lock on a database object
    question: How do I release a specific lock on a database object by its ID?
  - id: Locks.unLockObject
    intent: Unlock an object by name or type
    question: Can I unlock an object by its name instead of its lock ID?
  - id: Locks.getLockedBlocks
    intent: List locked blocks in a database
    question: Which blocks are currently locked in my Essbase database?
  - id: Locks.unLockBlock
    intent: Unlock a locked block
    question: How do I free a block that is locked in an Essbase database?
  - id: Locks.lockObject
    intent: Lock an object in a database
    question: How do I lock an object in an Essbase database?
  - id: Locks.getLockedObjects
    intent: List locked objects in a database
    question: Which objects are locked in my Essbase database?
  phrasing_ops: 7
  slug: oracle-essbase-locks-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage database partitions
  name: Oracle Essbase Partitions API
  phrasing_intents:
  - id: listPartitions
    intent: List a database's partitions
    question: Which partitions are defined on an Essbase database?
  - id: createPartition
    intent: Create a partition between databases
    question: How do I federate data between two Essbase databases with a partition?
  - id: Partition.deletePartition
    intent: Delete a partition
    question: How do I remove a transparent partition between cubes?
  - id: Partition.updatePartition
    intent: Update a partition's definition
    question: Can I change the source or target of an existing partition?
  - id: getSupportedPartitionTypes
    intent: List federated partition types
    question: Which federated partition types does the server support?
  - id: Partition.getSupportedFederatedTypes
    intent: Check federated partition support for a cube
    question: Does federated partitioning work for a particular database?
  - id: Partition.getPartitionCellCount
    intent: Count cells in a partition's areas
    question: How many cells are in the source and target areas of a partition?
  - id: Partition.validatePartition
    intent: Validate a partition's definition
    question: Can I check a partition's source and target area mappings before saving it?
  phrasing_ops: 11
  slug: oracle-essbase-partitions-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: MDX reports and drill-through reports
  name: Oracle Essbase Reports API
  phrasing_intents:
  - id: executeReportScript
    intent: Run a report script on a database
    question: How do I run a report script on an Essbase database and get the output?
  phrasing_ops: 1
  slug: oracle-essbase-reports-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Service and application role provisioning
  name: Oracle Essbase Roles API
  phrasing_intents:
  - id: getApplicationProvisioningReport
    intent: Get a role provisioning report for an app
    question: Who has what roles in my Essbase application?
  - id: Roles.getRoles
    intent: List Essbase roles
    question: What roles exist in Essbase?
  phrasing_ops: 2
  slug: oracle-essbase-roles-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage calculation and MDX scripts
  name: Oracle Essbase Scripts API
  phrasing_intents:
  - id: listScripts
    intent: List calculation and MDX scripts in a database
    question: Which calculation and MDX scripts are defined in my Essbase database?
  - id: createScript
    intent: Create a calculation or MDX script
    question: How do I add a new calculation script to an Essbase database?
  - id: getScript
    intent: Get a calculation or MDX script
    question: What does a specific calculation script contain?
  - id: updateScript
    intent: Update a calculation or MDX script
    question: Can I change the content of an existing calculation script?
  - id: deleteScript
    intent: Delete a calculation or MDX script
    question: How do I remove a calculation script from a database?
  - id: Scripts.copyScript
    intent: Copy a calculation script
    question: Can I duplicate a calculation script with a new name?
  - id: Scripts.renameScript
    intent: Rename a calculation script
    question: How do I rename a calculation script without copying it?
  - id: Scripts.getRTSVsForScripts
    intent: List runtime substitution variables in a script
    question: Which runtime substitution variables does a script use?
  phrasing_ops: 13
  slug: oracle-essbase-scripts-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Server properties, configuration, and about information
  name: Oracle Essbase Server API
  phrasing_intents:
  - id: getAboutEssbase
    intent: Get Essbase version and build info
    question: Which version and build of Essbase is my instance on?
  - id: getAboutEssbaseInstance
    intent: Get Essbase instance deployment details
    question: What deployment and configuration details does my Essbase instance report?
  - id: listServerProperties
    intent: List Essbase server properties
    question: What server-level properties are configured on my Essbase instance?
  - id: updateServerProperties
    intent: Update Essbase server properties
    question: How do I change a server-level property on Essbase?
  phrasing_ops: 4
  slug: oracle-essbase-server-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage active user sessions
  name: Oracle Essbase Sessions API
  phrasing_intents:
  - id: listSessions
    intent: List active Essbase sessions
    question: Which users are currently connected to an Essbase application?
  - id: Sessions.deleteAllActiveSessions
    intent: Kill or disconnect all active sessions
    question: How do I end every session on an Essbase application at once?
  - id: deleteSession
    intent: End one active session
    question: How do I end a single user's session by its ID?
  phrasing_ops: 3
  slug: oracle-essbase-sessions-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: User login, logout, and password management
  name: Oracle Essbase User Session API
  phrasing_intents:
  - id: login
    intent: Log in to Essbase
    question: How do I authenticate a user and get a session token for Essbase?
  - id: logout
    intent: Log out of Essbase (legacy)
    question: Is there a legacy logout call that invalidates the session token?
  - id: changePassword
    intent: Change the current user's password
    question: How do I change my Essbase password?
  - id: UserSession.getSession
    intent: Get the logged-in user
    question: Who am I logged in as in Essbase?
  - id: UserSession.signoff
    intent: Deactivate the current session
    question: How do I deactivate my current Essbase session?
  phrasing_ops: 5
  slug: oracle-essbase-user-session-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Create, search, update, and delete users
  name: Oracle Essbase Users API
  phrasing_intents:
  - id: listUsers
    intent: List Essbase users
    question: Which Essbase users exist in the security system?
  - id: createUser
    intent: Create an Essbase user
    question: How do I add a new user to Essbase with a role?
  - id: getUser
    intent: Get an Essbase user
    question: What roles and groups does a particular Essbase user have?
  - id: updateUser
    intent: Update an Essbase user
    question: How do I change an existing Essbase user's email or password?
  - id: deleteUser
    intent: Delete an Essbase user
    question: How do I remove a user from Essbase?
  - id: Users.deleteUsers
    intent: Bulk delete users from a file
    question: Can I delete many Essbase users at once from a text file?
  - id: Users.get
    intent: Get a user by ID
    question: Can I fetch a single user's details by ID?
  - id: Users.PUT
    intent: Update a user
    question: How do I change a user's role or groups?
  phrasing_ops: 9
  slug: oracle-essbase-users-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage server-level and application-level substitution variables
  name: Oracle Essbase Variables API
  phrasing_intents:
  - id: listServerVariables
    intent: List server-level substitution variables
    question: What server-level substitution variables are defined?
  - id: createServerVariable
    intent: Create a server-level substitution variable
    question: How do I define a new substitution variable at the server level?
  - id: updateServerVariable
    intent: Update a server-level substitution variable
    question: Can I change the value of an existing server-level variable?
  - id: deleteServerVariable
    intent: Delete a server-level substitution variable
    question: How do I remove a server-level substitution variable?
  - id: Variables.listAppVariables
    intent: List substitution variables in an application
    question: Which substitution variables are defined in my Essbase application?
  - id: Variables.createAppVariable
    intent: Create a substitution variable in an application
    question: How do I add a new substitution variable to an application?
  - id: Variables.getAppVariable
    intent: Get a substitution variable in an application
    question: What value does a particular application-level substitution variable hold?
  - id: Variables.editAppVariable
    intent: Update a substitution variable in an application
    question: Can I change the value of an application-level substitution variable?
  phrasing_ops: 14
  slug: oracle-essbase-variables-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The About Essbase API from Oracle Essbase — 2 operation(s) for about essbase.
  name: Oracle Essbase About Essbase API
  phrasing_intents:
  - id: About.getAbout
    intent: Get Essbase version and build
    question: Which version and build of Essbase is my server on?
  - id: About.getInstanceDetails
    intent: Get Essbase instance details
    question: What instance details does the Essbase server report?
  phrasing_ops: 2
  slug: oracle-essbase-about-essbase-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Aggregate Storage Load Buffers API from Oracle Essbase — 2 operation(s) for aggregate storage load buffers.
  name: Oracle Essbase Aggregate Storage Load Buffers API
  phrasing_intents:
  - id: ASOLoadBuffers.listBuffers
    intent: List aggregate storage load buffers
    question: Which data load buffers exist for an aggregate storage cube?
  - id: ASOLoadBuffers.createBuffer
    intent: Create an aggregate storage load buffer
    question: How do I create a buffer to load data into an aggregate storage cube?
  - id: ASOLoadBuffers.destroyBuffers
    intent: Destroy aggregate storage load buffers
    question: How do I delete data load buffers from an aggregate storage cube?
  - id: ASOLoadBuffers.merge
    intent: Merge incremental data slices into an aggregate storage cube
    question: How do I merge incremental data slices into an aggregate storage cube?
  phrasing_ops: 4
  slug: oracle-essbase-aggregate-storage-load-buffers-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The AI API from Oracle Essbase — 17 operation(s) for ai.
  name: Oracle Essbase AI API
  phrasing_intents:
  - id: AI.createOCIChatCredentialUsingSigningKey
    intent: Create an OCI chat credential with a signing key
    question: How do I create an OCI chat credential for a database connection using a private key?
  - id: AI.dropOCIChatCredential
    intent: Delete an OCI chat credential
    question: How do I remove an OCI chat credential from a database connection?
  - id: AI.createOCIVectorCredential
    intent: Create an OCI vector credential
    question: How do I create an OCI vector credential for a vector database connection?
  - id: AI.dropOCIVectorCredential
    intent: Delete an OCI vector credential
    question: How do I remove an OCI vector credential from a database connection?
  - id: AI.createOCIChatProfile
    intent: Create an OCI chat profile
    question: How do I create a chat profile for an AI connection?
  - id: AI.dropOCIChatProfile
    intent: Delete an OCI chat profile
    question: How do I remove an OCI chat profile from an AI connection?
  - id: AI.createVectorIndexJob
    intent: Enable Ask Essbase
    question: How do I turn on Ask Essbase for an AI connection?
  - id: AI.dropVectorIndexJob
    intent: Disable Ask Essbase
    question: How do I turn off Ask Essbase for an AI connection?
  phrasing_ops: 20
  slug: oracle-essbase-ai-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Application Connections API from Oracle Essbase — 5 operation(s) for application connections.
  name: Oracle Essbase Application Connections API
  phrasing_intents:
  - id: ApplicationConnections.getConnectionDetails
    intent: Get an application-level connection
    question: What details are stored for an application connection, like its host and port?
  - id: ApplicationConnections.updateConnection
    intent: Update an application-level connection
    question: How do I change the host or port of an existing application connection?
  - id: ApplicationConnections.deleteConnection
    intent: Delete an application-level connection
    question: How do I remove an application connection I no longer use?
  - id: ApplicationConnections.wallets
    intent: Upload a wallet file for an application connection
    question: How do I upload a wallet file to an application connection?
  - id: ApplicationConnections.getConnections
    intent: List an application's connections
    question: Which connections are defined for an application?
  - id: ApplicationConnections.createConnection
    intent: Create an application-level connection
    question: How do I create a new application connection to a file or database?
  - id: ApplicationConnections.testConnectionExisting
    intent: Test a saved application connection
    question: How do I verify a saved application connection actually works?
  - id: ApplicationConnections.testConnection
    intent: Test a new application connection without saving it
    question: Can I test a new connection definition without saving it?
  phrasing_ops: 8
  slug: oracle-essbase-application-connections-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Application Datasources API from Oracle Essbase — 3 operation(s) for application datasources.
  name: Oracle Essbase Application Datasources API
  phrasing_intents:
  - id: ApplicationDatasources.getDatasources
    intent: List an application's data sources
    question: Which data sources are configured on my Essbase application?
  - id: ApplicationDatasources.createDatasource
    intent: Create an application data source
    question: How do I connect a new data source to an Essbase application?
  - id: ApplicationDatasources.getDatasourceDetails
    intent: Get an application data source
    question: What type and connection does a specific data source use?
  - id: ApplicationDatasources.updateDatasource
    intent: Update an application data source
    question: Can I change the query or connection of an existing data source?
  - id: ApplicationDatasources.deleteDatasource
    intent: Delete an application data source
    question: How do I remove a data source from an Essbase application?
  - id: ApplicationDatasources.getDataStream
    intent: Stream results from an application data source
    question: Can I stream the rows of an application data source?
  phrasing_ops: 6
  slug: oracle-essbase-application-datasources-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Application Logs API from Oracle Essbase — 3 operation(s) for application logs.
  name: Oracle Essbase Application Logs API
  phrasing_intents:
  - id: ApplicationLogs.downloadAllLogFiles
    intent: Download all logs for an application
    question: How do I get every log file for an Essbase application?
  - id: ApplicationLogs.downloadLatestLogFile
    intent: Download the latest application log
    question: Where is the most recent application log file?
  - id: ApplicationLogs.downloadAppLogFiles
    intent: Get download links for all application logs
    question: What links do I need to download all application logs?
  phrasing_ops: 3
  slug: oracle-essbase-application-logs-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Application Role Provisioning API from Oracle Essbase — 2 operation(s) for application role provisioning.
  name: Oracle Essbase Application Role Provisioning API
  phrasing_intents:
  - id: ApplicationRoleProvisioning.searchProvision
    intent: Search user and group provisioning on an app
    question: Which users and groups have access to an Essbase application?
  - id: ApplicationRoleProvisioning.importProvision
    intent: Bulk import user and group provisioning
    question: How do I import many users' roles on an application at once?
  - id: ApplicationRoleProvisioning.getProvision
    intent: Get one user or group's provisioning
    question: What roles does a specific user have on an application?
  - id: ApplicationRoleProvisioning.provision
    intent: Provision a role to a user or group
    question: How do I give a user or group a role on an application?
  - id: ApplicationRoleProvisioning.deprovision
    intent: Remove a user or group from an application
    question: How do I revoke a user's access to an application?
  phrasing_ops: 5
  slug: oracle-essbase-application-role-provisioning-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Application Settings and Statistics API from Oracle Essbase — 4 operation(s) for application settings and statistics.
  name: Oracle Essbase Application Settings and Statistics API
  phrasing_intents:
  - id: ApplicationSettingsStatistics.getStartupSettings
    intent: Get an application's startup settings
    question: What startup settings does my Essbase application use?
  - id: ApplicationSettingsStatistics.getSettings
    intent: Get an application's general settings
    question: What general settings are configured on my application?
  - id: ApplicationSettingsStatistics.updateSettings
    intent: Update an application's settings
    question: How do I change the general settings of an application?
  - id: ApplicationSettingsStatistics.getSecuritySettings
    intent: Get an application's security settings
    question: What security settings does my application have?
  - id: ApplicationSettingsStatistics.getStatistics
    intent: Get an application's statistics
    question: What statistics are available for my application?
  phrasing_ops: 5
  slug: oracle-essbase-application-settings-and-statistics-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Audit Trail API from Oracle Essbase — 1 operation(s) for audit trail.
  name: Oracle Essbase Audit Trail API
  phrasing_intents:
  - id: AuditTrail.getDataAudit
    intent: Get the data audit trail
    question: How do I pull the data audit trail for a database?
  - id: AuditTrail.purge
    intent: Purge old data audit records
    question: How do I clear audit trail data older than a certain time?
  phrasing_ops: 2
  slug: oracle-essbase-audit-trail-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Batch Outline Editing API from Oracle Essbase — 1 operation(s) for batch outline editing.
  name: Oracle Essbase Batch Outline Editing API
  phrasing_intents:
  - id: BatchOutlineEditing.execute
    intent: Edit an outline with a batch of actions
    question: How do I add or remove members from an Essbase outline in one batch?
  phrasing_ops: 1
  slug: oracle-essbase-batch-outline-editing-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The CentralizedURL API from Oracle Essbase — 1 operation(s) for centralizedurl.
  name: Oracle Essbase Centralized URL API
  phrasing_intents:
  - id: centraliazedurl.getSingleURLList
    intent: List Essbase servers via centralized URL
    question: Which Essbase servers are configured to be accessed through the centralized URL?
  - id: CentralizedUrl.addHostSingleURL
    intent: Add an Essbase server to the centralized URL list
    question: How do I add a new Essbase server alias and agent URL to the centralized list?
  - id: CentralizedUrl.updateSingleURLProperties
    intent: Update the centralized URL list
    question: How do I change the URL of an Essbase server in the centralized list?
  - id: CentralizedUrl.deletSingleURLProperties
    intent: Remove an Essbase server from the centralized URL list
    question: How do I remove an Essbase server from the centralized URL list?
  phrasing_ops: 4
  slug: oracle-essbase-centralizedurl-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Database Settings and Statistics API from Oracle Essbase — 16 operation(s) for database settings and statistics.
  name: Oracle Essbase Database Settings and Statistics API
  phrasing_intents:
  - id: DatabaseSettingsStatistics.getOutlineSettings
    intent: Get an outline's settings
    question: What are the outline settings of an Essbase database?
  - id: DatabaseSettingsStatistics.updateOutlineSettings
    intent: Update an outline's settings
    question: How do I change an outline's settings?
  - id: DatabaseSettingsStatistics.getRuntimeStats
    intent: Get a database's runtime statistics
    question: How much memory and time is a database using right now?
  - id: DatabaseSettingsStatistics.getStorageStats
    intent: Get a database's storage statistics
    question: How much storage is a database using?
  - id: DatabaseSettingsStatistics.getCalculationSettings
    intent: Get a database's calculation settings
    question: What calculation settings does a database have?
  - id: DatabaseSettingsStatistics.getBuffersSettings
    intent: Get a database's buffer settings
    question: What buffer settings does a database use?
  - id: DatabaseSettingsStatistics.getCachesSettings
    intent: Get a database's cache settings
    question: What cache settings does a database have?
  - id: DatabaseSettingsStatistics.exportQueryData
    intent: Export query tracking data from an ASO database
    question: How do I export query tracking data from an aggregate storage database before a refresh?
  phrasing_ops: 18
  slug: oracle-essbase-database-settings-and-statistics-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Database Size Statistics API from Oracle Essbase — 1 operation(s) for database size statistics.
  name: Oracle Essbase Database Size Statistics API
  phrasing_intents:
  - id: DatabaseSizeStatistics.getDBSizes
    intent: Get page and index sizes of block storage databases
    question: How large are the page and index storage sizes of my block storage databases?
  phrasing_ops: 1
  slug: oracle-essbase-database-size-statistics-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Drill Through Reports API from Oracle Essbase — 3 operation(s) for drill through reports.
  name: Oracle Essbase Drill Through Reports API
  phrasing_intents:
  - id: DrillThroughReports.getReport
    intent: Get a drill through report
    question: How do I fetch the definition of one drill through report?
  - id: DrillThroughReports.execute
    intent: Run a drill through report
    question: How do I get the raw data behind a drill through report?
  - id: DrillThroughReports.updateReport
    intent: Update a drill through report
    question: Can I change the columns or drillable regions of an existing drill through report?
  - id: DrillThroughReports.delete
    intent: Delete a drill through report
    question: How do I remove a drill through report definition?
  - id: DrillThroughReports.getReports
    intent: List drill through reports for intersections
    question: Which drill through reports are available for a given cell intersection?
  - id: getApplicationsByApplicationNameDatabasesByDatabaseNameReports
    intent: List drill through reports in a database
    question: What drill through reports exist in a database?
  - id: DrillThroughReports.create
    intent: Create a drill through report
    question: How do I create a drill through report that pulls from an external data source?
  phrasing_ops: 7
  slug: oracle-essbase-drill-through-reports-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Email API from Oracle Essbase — 3 operation(s) for email.
  name: Oracle Essbase Email API
  phrasing_intents:
  - id: Email.getSMTPServerDetail
    intent: Get the SMTP email server settings
    question: What SMTP server and port is Essbase using for email approval notifications?
  - id: Email.addSMTPDetails
    intent: Configure the SMTP email server
    question: How do I set up the SMTP server for email approval notifications?
  - id: Email.deleteSMTPDetails
    intent: Delete the SMTP email configuration
    question: How do I remove the SMTP server settings?
  - id: Email.getIMAPServerDetail
    intent: Get the IMAP email server settings
    question: What IMAP server is Essbase using to receive approval emails?
  - id: Email.addIMAPDetails
    intent: Configure the IMAP email server
    question: How do I set up the IMAP server for receiving approval emails?
  - id: Email.deleteIMAPDetails
    intent: Delete the IMAP email configuration
    question: How do I remove the IMAP server settings?
  - id: Email.getEmailLinks
    intent: Get links to email configuration
    question: Where can I access the saved SMTP and IMAP settings?
  phrasing_ops: 7
  slug: oracle-essbase-email-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Execute MDX API from Oracle Essbase — 2 operation(s) for execute mdx.
  name: Oracle Essbase Execute MDX API
  phrasing_intents:
  - id: MDX.executenq
    intent: Run a saved MDX report
    question: How do I run a saved MDX report in Essbase and get the results back?
  - id: MDX.executeMDX
    intent: Run an MDX query
    question: How do I run an MDX query against an Essbase database?
  phrasing_ops: 2
  slug: oracle-essbase-execute-mdx-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The File Scanner API from Oracle Essbase — 2 operation(s) for file scanner.
  name: Oracle Essbase File Scanner API
  phrasing_intents:
  - id: FileScanner.validate
    intent: Validate antivirus scanner settings
    question: How do I test that my antivirus scanner host and port are correct?
  - id: FileScanner.get
    intent: Get antivirus scanner settings
    question: What antivirus host and port are currently configured?
  - id: FileScanner.set
    intent: Set antivirus scanner settings
    question: How do I point Essbase at my ICAP antivirus server?
  - id: FileScanner.delete
    intent: Remove antivirus scanner settings
    question: How do I stop scanning files for viruses by removing the antivirus settings?
  phrasing_ops: 4
  slug: oracle-essbase-file-scanner-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Global Connections API from Oracle Essbase — 6 operation(s) for global connections.
  name: Oracle Essbase Global Connections API
  phrasing_intents:
  - id: GlobalConnections.getConnectionDetails
    intent: Get a global connection
    question: What type and host does a saved global connection use?
  - id: GlobalConnections.updateConnection
    intent: Update a global connection
    question: How do I change the host or port of an existing global connection?
  - id: GlobalConnections.deleteConnection
    intent: Delete a global connection
    question: How do I remove a global connection I no longer use?
  - id: GlobalConnections.dependantconnections
    intent: List connections that depend on one
    question: Which connections rely on a given global connection?
  - id: GlobalConnections.wallets
    intent: Upload a wallet file to a connection
    question: How do I upload client credentials (wallet) to a global connection?
  - id: GlobalConnections.getConnections
    intent: List global connections
    question: What global connections are configured in Essbase?
  - id: GlobalConnections.createConnection
    intent: Create a global connection
    question: How do I create a new global connection to an external data source?
  - id: GlobalConnections.testConnection
    intent: Test a new global connection
    question: Can I test a global connection without saving it?
  phrasing_ops: 9
  slug: oracle-essbase-global-connections-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Global Datasources API from Oracle Essbase — 6 operation(s) for global datasources.
  name: Oracle Essbase Global Datasources API
  phrasing_intents:
  - id: GlobalDatasources.getDatasources
    intent: List global data sources
    question: Which global-level data sources are configured in Essbase?
  - id: GlobalDatasources.createDatasource
    intent: Create a global data source
    question: How do I create a global data source that reads from an Essbase cube?
  - id: GlobalDatasources.getDatasourceDetails
    intent: Get a global data source
    question: What type and connection does a specific global data source use?
  - id: GlobalDatasources.updateDatasource
    intent: Update a global data source
    question: Can I change the query or connection of an existing global data source?
  - id: GlobalDatasources.deleteDatasource
    intent: Delete a global data source
    question: How do I remove a global data source?
  - id: GlobalDatasources.getDataStream
    intent: Stream results from a global data source
    question: Can I stream the rows of a global data source as a file?
  - id: postDatasourcesCustomdelimitedQueryStream
    intent: Stream custom delimited results from a global datasource
    question: How do I fetch delimited stream results from a global-level datasource?
  - id: GlobalDatasources.getData
    intent: Get streamed global data source results by stream ID
    question: How do I fetch the rows of a global data source stream I started earlier?
  phrasing_ops: 9
  slug: oracle-essbase-global-datasources-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Grid API from Oracle Essbase — 4 operation(s) for grid.
  name: Oracle Essbase Grid API
  phrasing_intents:
  - id: Grid.getLayoutGrid
    intent: Get the layout grid for a cube
    question: How do I get the layout grid for a cube to save it as a layout?
  - id: Grid.executeLayout
    intent: Render a saved grid layout
    question: How do I render a saved layout for a cube?
  - id: Grid.executeMDX
    intent: Run an MDX report and return its grid
    question: How do I run an MDX report and get its output as a grid?
  - id: Grid.getDefault
    intent: Get the default grid for a cube
    question: What does the default grid look like for a cube before any grid operations?
  - id: Grid.execute
    intent: Execute a grid operation on a cube
    question: How do I zoom in or out on a cube's grid?
  phrasing_ops: 5
  slug: oracle-essbase-grid-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Grid Preferences API from Oracle Essbase — 1 operation(s) for grid preferences.
  name: Oracle Essbase Grid Preferences API
  phrasing_intents:
  - id: GridPreferences.get
    intent: Get the current grid preferences
    question: What grid preferences are set for my current session?
  - id: GridPreferences.set
    intent: Set grid preferences for the session
    question: How do I change the grid preferences for my session?
  phrasing_ops: 2
  slug: oracle-essbase-grid-preferences-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Group Provisioning Report API from Oracle Essbase — 6 operation(s) for group provisioning report.
  name: Oracle Essbase Group Provisioning Report API
  phrasing_intents:
  - id: GroupProvisioningReport.getFullReport
    intent: Get the full provisioning report for a group
    question: What does a service administrator see in the full provisioning report for a group?
  - id: GroupProvisioningReport.getReportForAllApplications
    intent: Get the provisioning report for every application in a group
    question: Which applications are provisioned for a group, and what roles do they have?
  - id: GroupProvisioningReport.getReportForApplication
    intent: Get the provisioning report for one application
    question: What roles and filters are provisioned for a single application?
  - id: GroupProvisioningReport.getFilters
    intent: Get the provisioning report for an application's filters
    question: Which filters are provisioned for an application?
  - id: GroupProvisioningReport.getScripts
    intent: Get the provisioning report for an application's scripts
    question: Which scripts are provisioned for an application?
  - id: GroupProvisioningReport.getRoles
    intent: Get the provisioning report for an application's roles
    question: Which roles are provisioned for an application?
  phrasing_ops: 6
  slug: oracle-essbase-group-provisioning-report-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Layouts API from Oracle Essbase — 3 operation(s) for layouts.
  name: Oracle Essbase Layouts API
  phrasing_intents:
  - id: Layouts.markDefaultLayout
    intent: Make a grid layout the default
    question: How do I make my saved grid layout the default view for a cube?
  - id: Layouts.getLayouts
    intent: List saved grid layouts
    question: Which saved grid layouts exist for a cube?
  - id: Layouts.saveLayout
    intent: Save a grid layout
    question: How do I save the current grid shape as a layout?
  - id: Layouts.getLayoutDetails
    intent: Get a saved grid layout's details
    question: What does a particular saved layout contain?
  - id: Layouts.editLayout
    intent: Update a saved grid layout
    question: How do I change the columns or rows of an existing layout?
  - id: Layouts.deleteLayout
    intent: Delete a saved grid layout
    question: How do I remove a layout I no longer use?
  phrasing_ops: 6
  slug: oracle-essbase-layouts-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Location Aliases API from Oracle Essbase — 2 operation(s) for location aliases.
  name: Oracle Essbase Location Aliases API
  phrasing_intents:
  - id: LocationAliases.getLocationAliases
    intent: List location aliases on a database
    question: Which cubes does a location alias point to on my Essbase database?
  - id: LocationAliases.create
    intent: Create a location alias to another cube
    question: How do I point a calculation script at a cube on another Essbase server?
  - id: LocationAliases.getLocationAlias
    intent: Get a location alias
    question: What target does a specific location alias point to?
  - id: LocationAliases.delete
    intent: Delete a location alias
    question: How do I remove a location alias from a database?
  - id: LocationAliases.update
    intent: Update a location alias
    question: Can I change which cube a location alias points to?
  phrasing_ops: 5
  slug: oracle-essbase-location-aliases-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The MDX Reports API from Oracle Essbase — 3 operation(s) for mdx reports.
  name: Oracle Essbase MDX Reports API
  phrasing_intents:
  - id: namedqueries.getNamedQueries
    intent: List saved MDX reports
    question: Which saved MDX reports exist in my Essbase cube?
  - id: namedqueries.saveNamedQuery
    intent: Save an MDX report
    question: How do I save a new MDX report for a cube?
  - id: namedqueries.getNamedQueryDetails
    intent: Get an MDX report's details
    question: What MDX and preferences are stored in a saved report?
  - id: namedqueries.editNamedQuery
    intent: Update an MDX report
    question: Can I change the MDX of a saved report?
  - id: namedqueries.deleteNamedQuery
    intent: Delete an MDX report
    question: How do I delete a saved MDX report?
  - id: rename
    intent: Rename an MDX report
    question: How do I rename a saved query without recreating it?
  phrasing_ops: 6
  slug: oracle-essbase-mdx-reports-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Outline Viewer API from Oracle Essbase — 7 operation(s) for outline viewer.
  name: Oracle Essbase Outline Viewer API
  phrasing_intents:
  - id: Outline.getAncestorsMemberInfo
    intent: Get a member's ancestors in an outline
    question: How do I find every parent of a member in an Essbase outline?
  - id: Outline.getAllSmartList
    intent: List text lists in an outline
    question: What text lists are defined in an Essbase outline?
  - id: Outline.getMemberInfo
    intent: Get properties of a member in an outline
    question: How do I read the properties of a member in an Essbase outline?
  - id: Outline.getDescendantsCount
    intent: Count descendants of a member
    question: How many descendants does a member have in an outline?
  - id: Outline.getPivotDimension
    intent: Get the pivot dimension of an outline
    question: Which dimension is the pivot dimension in an Essbase outline?
  - id: Outline.getOutlineXML
    intent: Export an outline to XML
    question: How do I export an Essbase outline to XML?
  - id: Outline.getMembers
    intent: List outline dimensions, children or search members
    question: How do I list the dimensions of an Essbase outline?
  phrasing_ops: 7
  slug: oracle-essbase-outline-viewer-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Performance Analyzer API from Oracle Essbase — 4 operation(s) for performance analyzer.
  name: Oracle Essbase Performance Analyzer API
  phrasing_intents:
  - id: Performance.downloadall
    intent: Download all performance files as one zip
    question: Can I download every performance analyzer file at once as a compressed archive?
  - id: Performance.download
    intent: Get one performance analyzer file
    question: How do I download a single performance activity data file?
  - id: Performance.getFiles
    intent: List performance analyzer files
    question: Which performance analyzer activity data files exist?
  - id: Performance.deleteall
    intent: Delete all performance analyzer files
    question: Can I delete every performance analyzer file at once?
  - id: Performance.getConfig
    intent: Get performance analyzer settings
    question: Is performance analyzer enabled and what interval does it use?
  - id: Performance.setConfig
    intent: Enable or change performance analyzer settings
    question: Can I turn performance analyzer on or off?
  phrasing_ops: 6
  slug: oracle-essbase-performance-analyzer-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Platform Service Settings API from Oracle Essbase — 3 operation(s) for platform service settings.
  name: Oracle Essbase Platform Service Settings API
  phrasing_intents:
  - id: PSMSettings.getSystemMaintenanceLimits
    intent: Get platform maintenance limits
    question: What disk space and memory limits does the platform service use?
  - id: getodllogsettings
    intent: Get Oracle Diagnostic Log settings
    question: How do I read the Oracle Diagnostic Log settings?
  - id: setodllogsettings
    intent: Set Oracle Diagnostic Log settings
    question: Can I change the Oracle Diagnostic Log settings?
  - id: PSMSettings.getAll
    intent: List all platform service settings
    question: Which platform service settings are available in this release?
  phrasing_ops: 4
  slug: oracle-essbase-platform-service-settings-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Preferences API from Oracle Essbase — 1 operation(s) for preferences.
  name: Oracle Essbase Preferences API
  phrasing_intents:
  - id: Preferences.get
    intent: Get my user preferences
    question: What user preferences are available in this release?
  phrasing_ops: 1
  slug: oracle-essbase-preferences-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Properties API from Oracle Essbase — 2 operation(s) for properties.
  name: Oracle Essbase Properties API
  phrasing_intents:
  - id: Properties.getProperty
    intent: Get an Essbase server property
    question: How do I read a specific configuration property from the Essbase server?
  - id: Properties.setProperty
    intent: Update one Essbase server property
    question: How do I change the value of a single server property?
  - id: Properties.deleteProperty
    intent: Delete an Essbase server property
    question: How do I remove a configuration property from the Essbase server?
  - id: Properties.getProperties
    intent: List Essbase server properties
    question: Which provider services configuration properties are available on the server?
  - id: Properties.addProperty
    intent: Create an Essbase server property
    question: How do I add a new configuration property to the Essbase server?
  - id: Properties.setProperties
    intent: Update several Essbase server properties
    question: Can I update multiple server properties in one request?
  phrasing_ops: 6
  slug: oracle-essbase-properties-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The ROCluster API from Oracle Essbase — 4 operation(s) for rocluster.
  name: Oracle Essbase RO Cluster API
  phrasing_intents:
  - id: ROCluster.getAppAndCubeListByServerName
    intent: List applications and databases on an Essbase server
    question: Which applications and databases live on a given Essbase server?
  - id: ROCluster.getROCluster
    intent: Find a read-only cluster by name
    question: How do I look up a read-only cluster by its name?
  - id: ROCluster.getClusterList
    intent: List all read-only clusters
    question: What read-only clusters exist in my Essbase domain?
  - id: ROCluster.createROCluster
    intent: Create a read-only cluster
    question: How do I add a new read-only cluster with selected nodes?
  - id: ROCluster.updateROCluster
    intent: Replace a read-only cluster with new nodes
    question: How do I refresh a read-only cluster with the latest node details?
  - id: ROCluster.deleteROCluster
    intent: Delete a read-only cluster
    question: How do I delete a read-only cluster and its nodes?
  - id: ROCluster.enableCluster
    intent: Enable or disable read-only cluster nodes
    question: How do I turn read-only cluster nodes on or off?
  phrasing_ops: 7
  slug: oracle-essbase-rocluster-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Rules API from Oracle Essbase — 5 operation(s) for rules.
  name: Oracle Essbase Rules API
  phrasing_intents:
  - id: Rules.importRule
    intent: Import a rules file
    question: How do I load a new rule file into the rules catalog?
  - id: Rules.getPreviewData
    intent: Preview a rules file on sample data
    question: Can I see how a rule file would load sample data before saving it?
  - id: Rules.verifyRule
    intent: Verify a rules file
    question: How do I check a rule file for syntax errors before saving it?
  - id: Rules.get
    intent: Get a rules file from the catalog
    question: Where can I fetch a rule file from the file catalog?
  - id: Rules.save
    intent: Create a rules file
    question: How do I create a new rule file in the rules catalog?
  - id: Rules.verify
    intent: Verify a rule file (deprecated)
    question: Is the older verify-rules endpoint still supported for checking a rule file?
  phrasing_ops: 6
  slug: oracle-essbase-rules-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Sandbox Dimension API from Oracle Essbase — 2 operation(s) for sandbox dimension.
  name: Oracle Essbase Sandbox Dimension API
  slug: oracle-essbase-sandbox-dimension-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Scenarios API from Oracle Essbase — 12 operation(s) for scenarios.
  name: Oracle Essbase Scenarios API
  phrasing_intents:
  - id: Scenarios.get
    intent: Get a scenario by ID
    question: How do I look up one scenario by its ID?
  - id: Scenarios.performAction
    intent: Submit, approve or apply a scenario
    question: How do I submit a scenario for approval?
  - id: Scenarios.update
    intent: Replace a scenario's full details
    question: How do I overwrite every field of a scenario at once?
  - id: Scenarios.delete
    intent: Delete a scenario
    question: How do I delete a scenario by ID?
  - id: Scenarios.patch
    intent: Update a scenario's basic info
    question: How do I change a scenario's due date or priority?
  - id: Scenarios.getScenarios
    intent: List scenarios matching a filter
    question: Which scenarios are overdue or in a certain state?
  - id: Scenarios.create
    intent: Create a new scenario
    question: How do I create a new scenario for a database?
  - id: Scenarios.getApprovers
    intent: List a scenario's approvers
    question: Who is approved to approve a scenario?
  phrasing_ops: 22
  slug: oracle-essbase-scenarios-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Server Variables API from Oracle Essbase — 2 operation(s) for server variables.
  name: Oracle Essbase Server Variables API
  phrasing_intents:
  - id: Variables.listServerVariables
    intent: List server substitution variables
    question: Which substitution variables are defined on my Essbase server?
  - id: Variables.createServerVariable
    intent: Create a server substitution variable
    question: How do I add a new substitution variable to the Essbase server?
  - id: Variables.getServerVariable
    intent: Get a server substitution variable
    question: What value does a particular server substitution variable hold?
  - id: Variables.editServerVariable
    intent: Update a server substitution variable
    question: How do I change the value of an existing server substitution variable?
  - id: Variables.deleteServerVariable
    intent: Delete a server substitution variable
    question: How do I remove a substitution variable from the Essbase server?
  phrasing_ops: 5
  slug: oracle-essbase-server-variables-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Service Role Provisioning API from Oracle Essbase — 2 operation(s) for service role provisioning.
  name: Oracle Essbase Service Role Provisioning API
  phrasing_intents:
  - id: ServiceRoleProvisioning.getProvision
    intent: Get a user's service role
    question: Which Essbase service role is a particular user or group provisioned with?
  - id: ServiceRoleProvisioning.provision
    intent: Provision a user or group for a service role
    question: How do I give a user or group a service role like Power User?
  - id: ServiceRoleProvisioning.deprovision
    intent: Deprovision a user from a service role
    question: How do I remove a user's service role?
  - id: ServiceRoleProvisioning.searchProvision
    intent: Search service role provisioning
    question: Which users or groups have a service role?
  phrasing_ops: 4
  slug: oracle-essbase-service-role-provisioning-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Streaming Data Load API from Oracle Essbase — 2 operation(s) for streaming data load.
  name: Oracle Essbase Streaming Data Load API
  phrasing_intents:
  - id: Dataload.streamData
    intent: Push data to a streaming load
    question: How do I send data chunks to a streaming data load?
  - id: Dataload.end
    intent: End a streaming data load
    question: How do I finish a streaming data load?
  - id: Dataload.start
    intent: Start a streaming data load
    question: How do I start a streaming data load?
  phrasing_ops: 3
  slug: oracle-essbase-streaming-data-load-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Streaming Dimension Build API from Oracle Essbase — 3 operation(s) for streaming dimension build.
  name: Oracle Essbase Streaming Dimension Build API
  phrasing_intents:
  - id: DimensionBuild.startDimBuild
    intent: Start a dimension build with a rule file
    question: How do I start a dimension build using a rules file?
  - id: DimensionBuild.endDimBuild
    intent: End a dimension build with a rule file
    question: How do I end a dimension build that used a rules file?
  - id: DimensionBuild.streamDimBuildData
    intent: Push data for a streaming dimension build
    question: How do I stream dimension data into a build?
  - id: DimensionBuild.end
    intent: End an incremental dimension build
    question: How do I end an incremental dimension build and restructure the cube?
  - id: DimensionBuild.start
    intent: Start a streaming dimension build
    question: How do I start an incremental dimension build to push outline metadata?
  phrasing_ops: 5
  slug: oracle-essbase-streaming-dimension-build-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Templates and Utilities API from Oracle Essbase — 2 operation(s) for templates and utilities.
  name: Oracle Essbase Templates and Utilities API
  phrasing_intents:
  - id: Resources.getUtilities
    intent: List available Essbase utilities
    question: Which utilities can I download for Essbase, like the export utility?
  - id: Resources.downloadUtility
    intent: Download an Essbase utility
    question: How do I download the command-line cube export utility?
  phrasing_ops: 2
  slug: oracle-essbase-templates-and-utilities-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The URLs API from Oracle Essbase — 1 operation(s) for urls.
  name: Oracle Essbase URLs API
  phrasing_intents:
  - id: URLs.get
    intent: List Essbase URLs
    question: Which URLs does Essbase expose for its web interface, Smart View and REST API?
  phrasing_ops: 1
  slug: oracle-essbase-urls-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The User Provisioning Report API from Oracle Essbase — 6 operation(s) for user provisioning report.
  name: Oracle Essbase User Provisioning Report API
  phrasing_intents:
  - id: UserProvisioningReport.getFullReport
    intent: Get a user's full provisioning report
    question: What does a user have provisioned across all applications?
  - id: UserProvisioningReport.getReportForAllApplications
    intent: Get a user's provisioning report across all apps
    question: Which applications has a user been provisioned in?
  - id: UserProvisioningReport.getReportForApplication
    intent: Get a user's provisioning report for one app
    question: What roles and filters has a user been given in one application?
  - id: UserProvisioningReport.getFilters
    intent: Get a user's filters provisioning report
    question: Which filters has a user been provisioned with in an application?
  - id: UserProvisioningReport.getScripts
    intent: Get a user's scripts provisioning report
    question: Which scripts has a user been provisioned with in an application?
  - id: UserProvisioningReport.getRoles
    intent: Get a user's application roles provisioning report
    question: What application roles has a user been given in an application?
  phrasing_ops: 6
  slug: oracle-essbase-user-provisioning-report-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Workbook Utilities API from Oracle Essbase — 1 operation(s) for workbook utilities.
  name: Oracle Essbase Workbook Utilities API
  phrasing_intents:
  - id: ExcelUtilities.analyzeDataFormat
    intent: Analyze an application workbook's format
    question: Is this application workbook structured or tabular?
  phrasing_ops: 1
  slug: oracle-essbase-workbook-utilities-api
artifact_total: 156
collections:
- collection_type: postman
  name: Oracle Essbase REST Application Configuration API
  slug: postman-oracle-essbase-application-configuration-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Applications API
  slug: postman-oracle-essbase-applications-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Connections API
  slug: postman-oracle-essbase-connections-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Databases API
  slug: postman-oracle-essbase-databases-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Dimensions API
  slug: postman-oracle-essbase-dimensions-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Files API
  slug: postman-oracle-essbase-files-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Filters API
  slug: postman-oracle-essbase-filters-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Groups API
  slug: postman-oracle-essbase-groups-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Jobs API
  slug: postman-oracle-essbase-jobs-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Locks API
  slug: postman-oracle-essbase-locks-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Partitions API
  slug: postman-oracle-essbase-partitions-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Reports API
  slug: postman-oracle-essbase-reports-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Roles API
  slug: postman-oracle-essbase-roles-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Scripts API
  slug: postman-oracle-essbase-scripts-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Server API
  slug: postman-oracle-essbase-server-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Sessions API
  slug: postman-oracle-essbase-sessions-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration User Session API
  slug: postman-oracle-essbase-user-session-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Users API
  slug: postman-oracle-essbase-users-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Variables API
  slug: postman-oracle-essbase-variables-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration API
  slug: open-oracle-essbase-application-configuration-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Applications API
  slug: open-oracle-essbase-applications-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Connections API
  slug: open-oracle-essbase-connections-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Databases API
  slug: open-oracle-essbase-databases-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Dimensions API
  slug: open-oracle-essbase-dimensions-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Files API
  slug: open-oracle-essbase-files-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Filters API
  slug: open-oracle-essbase-filters-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Groups API
  slug: open-oracle-essbase-groups-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Jobs API
  slug: open-oracle-essbase-jobs-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Locks API
  slug: open-oracle-essbase-locks-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Partitions API
  slug: open-oracle-essbase-partitions-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Reports API
  slug: open-oracle-essbase-reports-api
- collection_type: open
  name: Oracle Essbase REST API
  slug: open-oracle-essbase-rest-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Roles API
  slug: open-oracle-essbase-roles-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Scripts API
  slug: open-oracle-essbase-scripts-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Server API
  slug: open-oracle-essbase-server-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Sessions API
  slug: open-oracle-essbase-sessions-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration User Session API
  slug: open-oracle-essbase-user-session-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Users API
  slug: open-oracle-essbase-users-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Variables API
  slug: open-oracle-essbase-variables-api
common:
- group: agent
  href: https://artifacts.apis.io/oracle-essbase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oracle-essbase/conventions/oracle-essbase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oracle-essbase-conventions.yml
- group: design
  href: https://artifacts.apis.io/oracle-essbase/rules/oracle-essbase-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-essbase-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-essbase/rules/oracle-essbase-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-essbase-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-essbase/json-ld/oracle-essbase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oracle-essbase-context.jsonld
- group: design
  href: https://artifacts.apis.io/oracle-essbase/vocabulary/oracle-essbase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oracle-essbase-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oracle-essbase/data-model/oracle-essbase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oracle-essbase-data-model.yml
- group: design
  href: https://artifacts.apis.io/oracle-essbase/errors/oracle-essbase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oracle-essbase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oracle-essbase/conformance/oracle-essbase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oracle-essbase-conformance.yml
- group: other
  href: https://artifacts.apis.io/oracle-essbase/hosts/oracle-essbase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oracle-essbase-hosts.yml
- group: other
  href: https://artifacts.apis.io/oracle-essbase/vendors/oracle-essbase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oracle-essbase-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-essbase/plans/oracle-essbase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oracle-essbase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oracle-essbase/rate-limits/oracle-essbase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oracle-essbase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-essbase/finops/oracle-essbase-finops.yml
  title: ''
  type: FinOps
  url: finops/oracle-essbase-finops.yml
- group: other
  href: https://artifacts.apis.io/oracle-essbase/capabilities/oracle-essbase-capability-edges.yml
  title: Oracle Essbase Business Capability Map
  type: CapabilityMap
  url: capabilities/oracle-essbase-capability-edges.yml
- group: other
  title: Oracle
  type: ParentCompany
  url: https://apis.io/providers/oracle/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/oracle-essbase/overview
- group: agent
  href: https://artifacts.apis.io/oracle-essbase/agentic-access/oracle-essbase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oracle-essbase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oracle-essbase/security/oracle-essbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oracle-essbase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oracle-essbase/authentication/oracle-essbase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oracle-essbase-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://docs.oracle.com/en/database/other-databases/essbase/21/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oracle.com/en/database/other-databases/essbase/21/essst/what-is-oracle-essbase.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/en/database/other-databases/essbase/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.oracle.com/en/database/other-databases/essbase/21/essoa/weblogic-authentication.html
- group: company
  title: ''
  type: Blog
  url: https://blogs.oracle.com/proactivesupportepm/category/pse-essbase-on-premise
- group: operate
  title: ''
  type: StatusPage
  url: https://ocistatus.oraclecloud.com/
- group: operate
  title: ''
  type: Support
  url: https://support.oracle.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle-quickstart/oci-essbase
- group: operate
  title: ''
  type: Community
  url: https://community.oracle.com/customerconnect/categories/oci-essbase
- group: company
  title: ''
  type: Website
  url: https://docs.oracle.com/en/database/other-databases/essbase/
- group: start
  title: ''
  type: Login
  url: https://www.oracle.com/cloud/sign-in.html
- group: start
  title: ''
  type: Signup
  url: https://www.oracle.com/cloud/free/
- group: other
  title: ''
  type: Licensing
  url: https://www.oracle.com/corporate/pricing/specialty-topics.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.oracle.com/en/database/other-databases/essbase/21/essop/index.html
- group: commercial
  href: https://artifacts.apis.io/oracle-essbase/terms/oracle-essbase-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oracle-essbase-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oracle-essbase/eligibility/oracle-essbase-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oracle-essbase-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oracle-essbase/ai-preferences/oracle-essbase-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oracle-essbase-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-essbase/data-license/oracle-essbase-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oracle-essbase-data-license.yml
- group: learn
  title: ''
  type: Tutorials
  url: https://docs.oracle.com/en/database/other-databases/essbase/21/tutorials.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.oracle.com/en/database/other-databases/essbase/21/essrt/rest-endpoints.html
created: '2024-01-01'
description: Oracle Essbase is a multi-dimensional database management system that provides a multidimensional analytical platform for business intelligence applications, financial consolidation, planning, budgeting, and forecasting. Oracle publishes a 383-operation REST API (Swagger 2.0) for Essbase 21c, alongside Java API, MaxL scripting and a command line interface for automating application, database, calculation and security administration on self-managed and OCI-deployed Essbase servers.
finops:
- has_sources: true
  method: generated
  name: Oracle Essbase Finops
  primary_unit: ''
  service_category: Analytics
  slug: oracle-essbase-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oracle-essbase.png
json_schemas:
- name: AboutInfo
  property_count: 3
  slug: oracle-essbase-aboutinfo
- name: Oracle Essbase Application
  property_count: 18
  slug: oracle-essbase-application
- name: ApplicationList
  property_count: 7
  slug: oracle-essbase-applicationlist
- name: AttributeOutlineSettings
  property_count: 13
  slug: oracle-essbase-attribute-outline-settings
- name: Oracle Essbase Connection
  property_count: 10
  slug: oracle-essbase-connection
- name: ConnectionInput
  property_count: 8
  slug: oracle-essbase-connectioninput
- name: CreateApplication
  property_count: 9
  slug: oracle-essbase-createapplication
- name: Oracle Essbase Database
  property_count: 16
  slug: oracle-essbase-database
- name: DatabaseList
  property_count: 6
  slug: oracle-essbase-databaselist
- name: Datasource
  property_count: 20
  slug: oracle-essbase-datasource
- name: Oracle Essbase Dimension
  property_count: 5
  slug: oracle-essbase-dimension
- name: DrillthroughBean
  property_count: 10
  slug: oracle-essbase-drillthrough-bean
- name: Error
  property_count: 3
  slug: oracle-essbase-error
- name: FileItem
  property_count: 4
  slug: oracle-essbase-fileitem
- name: FileList
  property_count: 7
  slug: oracle-essbase-filelist
- name: Oracle Essbase Filter
  property_count: 4
  slug: oracle-essbase-filter
- name: FilterInput
  property_count: 3
  slug: oracle-essbase-filterinput
- name: FilterList
  property_count: 1
  slug: oracle-essbase-filterlist
- name: FilterRow
  property_count: 2
  slug: oracle-essbase-filterrow
- name: Group
  property_count: 6
  slug: oracle-essbase-group
- name: GroupInput
  property_count: 4
  slug: oracle-essbase-groupinput
- name: GroupList
  property_count: 6
  slug: oracle-essbase-grouplist
- name: Oracle Essbase Job
  property_count: 13
  slug: oracle-essbase-job
- name: JobInput
  property_count: 4
  slug: oracle-essbase-jobinput
- name: JobList
  property_count: 6
  slug: oracle-essbase-joblist
- name: JobParameters
  property_count: 33
  slug: oracle-essbase-jobparameters
- name: JobRecord
  property_count: 13
  slug: oracle-essbase-jobrecord
- name: Link
  property_count: 4
  slug: oracle-essbase-link
- name: Lock
  property_count: 5
  slug: oracle-essbase-lock
- name: MemberBean
  property_count: 19
  slug: oracle-essbase-member-bean
- name: RuntimeSubstitutionVariable
  property_count: 6
  slug: oracle-essbase-runtimesubstitutionvariable
- name: Oracle Essbase Script
  property_count: 5
  slug: oracle-essbase-script
- name: ScriptInput
  property_count: 2
  slug: oracle-essbase-scriptinput
- name: ScriptList
  property_count: 1
  slug: oracle-essbase-scriptlist
- name: Oracle Essbase Session
  property_count: 10
  slug: oracle-essbase-session
- name: StorageStatistics
  property_count: 23
  slug: oracle-essbase-storage-statistics
- name: Oracle Essbase User
  property_count: 8
  slug: oracle-essbase-user
- name: UserInput
  property_count: 6
  slug: oracle-essbase-userinput
- name: UserList
  property_count: 6
  slug: oracle-essbase-userlist
- name: Variable
  property_count: 2
  slug: oracle-essbase-variable
- name: VariablesSetting
  property_count: 2
  slug: oracle-essbase-variablessetting
json_structures:
- name: Oracle Essbase Structure
  property_count: 0
  slug: oracle-essbase-structure
jsonld:
- class_count: 0
  name: Oracle Essbase Context
  property_count: 13
  slug: oracle-essbase-context
layout: provider
modified: '2026-11-25'
name: Oracle Essbase
nav: Providers
network: true
overview: 'Oracle Essbase publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 64 APIs, including Application Configuration API, Applications API, Connections API, and 61 more. Tagged areas include Analytics, Budgeting, Business Intelligence, Financial Consolidation, and Multi-Dimensional Database.


  The Oracle Essbase catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Oracle Essbase''s developer surface includes authentication, developer portal, getting-started guide, documentation, engineering blog, support, signup flow, and 35 more developer resources.'
plans:
- name: Oracle Essbase Plans Pricing
  plan_count: 2
  slug: oracle-essbase-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: Oracle Essbase Rate Limits
  slug: oracle-essbase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Oracle Essbase — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: oracle-essbase-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Oracle Essbase API Rules
  rule_count: 67
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 23
  slug: oracle-essbase-rules
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 50.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.3
  coverage:
    artifact_dirs: 42
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 66.3
    developer_ergonomics: 58.7
    discoverability: 57.1
    operational_transparency: 38.1
  previous_composite: 55.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 61
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/oracle-essbase/oracle-essbase-2026-06-20T191127.png
security:
- kind: authentication
  name: Oracle Essbase Authentication
  slug: oracle-essbase-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Oracle Essbase Domain Security
  slug: oracle-essbase-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: manage-essbase-applications
  slug: oracle-essbase-manage-applications
  url: https://artifacts.apis.io/oracle-essbase/skills/oracle-essbase-manage-applications.md
- name: run-essbase-job
  slug: oracle-essbase-run-essbase-job
  url: https://artifacts.apis.io/oracle-essbase/skills/oracle-essbase-run-essbase-job.md
slug: oracle-essbase
tags:
- Analytics
- Budgeting
- Business Intelligence
- Financial Consolidation
- Multi-Dimensional Database
- OLAP
- Planning
website: https://docs.oracle.com/en/database/other-databases/essbase/
---
