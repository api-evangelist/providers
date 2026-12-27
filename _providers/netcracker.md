---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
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
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 145
  human_in_the_loop: 2
  name: Netcracker Agentic Access
  operation_count: 320
  slug: netcracker-agentic-access
  summary_line: 320 operations · 145 acting · 2 human-in-the-loop
api_count: 4
apis:
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: APIs for technical administration.
  name: Netcracker Admin API
  phrasing_intents:
  - id: listBuilds
    intent: List builds with persisted configuration
    question: Which builds have a persisted build configuration?
  - id: getBuild
    intent: Get a build's configuration
    question: What configuration was used to build a particular build?
  - id: getBuildResult
    intent: Download a build's artifacts
    question: Where do I download the built artifacts for a completed build?
  - id: getBuildSources
    intent: Download a build's source archive
    question: Can I download the source files used to build a build?
  - id: startOpsMigration
    intent: Start an operations migration job
    question: How do I migrate operations data to a new format?
  - id: getMigrationReport
    intent: Get an operations migration's status and report
    question: Has my operations migration finished?
  - id: getSuspiciousBuilds
    intent: List builds flagged in an operations migration
    question: Which builds were flagged as suspicious during an operations migration?
  - id: getMigrationPerfReport
    intent: Get performance metrics for an operations migration
    question: How long did each stage of my operations migration take?
  phrasing_ops: 22
  slug: netcracker-admin-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Aggregated Database Administration No Namespace Controller V 3 API from Netcracker — 3 operation(s) for aggregated database administration no namespace controller v 3.
  name: Netcracker Aggregated Database Administration No Namespace Controller V 3 API
  phrasing_intents:
  - id: getApiV3DbaasDatabasesChanged
    intent: List databases whose credentials changed
    question: Which databases had their passwords rotated or restored since a given time?
  - id: getApiV3DbaasDatabasesFindByNameByDbname
    intent: Find databases by logical name
    question: Which databases are named for a particular logical database name?
  - id: postApiV3DbaasDatabasesMarkedForDrop
    intent: List databases marked for deletion
    question: Which databases are waiting to be dropped?
  - id: deleteApiV3DbaasDatabasesMarkedForDrop
    intent: Clean up databases marked for deletion
    question: How do I clean up databases that are marked for drop?
  phrasing_ops: 4
  slug: netcracker-aggregated-database-administration-no-namespace-controller-v-3-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: APIs for AI chat assistant. Each user has their own chat list; chats are persisted on the server with a configurable TTL and pinning support. Conversations support streaming responses (SSE) and automa
  name: Netcracker AI Chat API
  phrasing_intents:
  - id: listAiChats
    intent: List my AI chats
    question: Which AI chats do I have?
  - id: createAiChat
    intent: Start a new AI chat
    question: How do I start a new chat with the AI?
  - id: getAiChat
    intent: Get an AI chat's metadata
    question: What is the title and last message time of a chat?
  - id: updateAiChat
    intent: Rename or pin an AI chat
    question: Can I pin a chat so it stays at the top?
  - id: deleteAiChat
    intent: Delete an AI chat
    question: How do I delete a chat and all its messages?
  - id: listAiChatMessages
    intent: List the messages in an AI chat
    question: What did the AI and I say in a chat?
  - id: sendAiChatMessage
    intent: Send a message to an AI chat
    question: Can I send a message to an AI chat and wait for the answer?
  - id: sendAiChatMessageStream
    intent: Send a message to an AI chat with streaming
    question: Can I stream the AI's response to a chat message?
  phrasing_ops: 8
  slug: netcracker-ai-chat-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Providing API version info
  name: Netcracker API version controller API
  phrasing_intents:
  - id: getApiVersion
    intent: Get the database service API version
    question: Which version of the database as a service API is this?
  phrasing_ops: 1
  slug: netcracker-api-version-controller-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: APIs for auth integrations.
  name: Netcracker Auth API
  phrasing_intents:
  - id: getSystemConfiguration
    intent: Get the system configuration (v1)
    question: What global parameters are set in the v1 system configuration?
  - id: getSystemConfigurationV2
    intent: Get the system configuration (v2)
    question: What global parameters are set in the v2 system configuration?
  - id: logoutUser
    intent: Log out the authenticated user
    question: How do I log out the current user and invalidate all their sessions?
  - id: getLoginSsoSaml
    intent: Start SAML login (legacy)
    question: Can I still use the legacy SAML login endpoint to start single sign-on?
  - id: postAuthSAML
    intent: Start SAML authentication
    question: How do I start SAML authentication through the v2 API?
  - id: DeleteClientAccount
    intent: Delete a client account
    question: How do I delete a client account using the manager role?
  - id: CreateAccount
    intent: Create a client account
    question: How do I create a new client account with a username and password?
  - id: SaveManagerAccount
    intent: Save a manager account
    question: How do I save a new manager account with a username and password?
  phrasing_ops: 10
  slug: netcracker-auth-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Allows to get list of available backups, trigger backup collector and restore some specific backup. All backup management is per namespace.
  name: Netcracker Backups administration API
  phrasing_intents:
  - id: getApiV3DbaasBackupsByBackupIdRestorationsByRestorationId
    intent: Get a DBaaS backup restoration
    question: How do I check the status of a database restore from a backup?
  - id: postApiV3DbaasBackupsByBackupIdByParameter
    intent: Restore a database from a backup
    question: How do I restore a DBaaS backup into a different project's namespace?
  - id: getApiV3DbaasByNamespaceBackups
    intent: List DBaaS backups in a namespace
    question: Which backups exist for a DBaaS namespace?
  - id: postApiV3DbaasByNamespaceBackupsCollect
    intent: Start a DBaaS backup collection
    question: How do I start a backup of a DBaaS namespace?
  - id: getApiV3DbaasByNamespaceBackupsByBackupId
    intent: Get DBaaS backup info
    question: What is the status of a DBaaS backup?
  - id: deleteApiV3DbaasByNamespaceBackupsByBackupId
    intent: Delete a DBaaS backup
    question: How do I delete a DBaaS backup?
  - id: putApiV3DbaasByNamespaceBackupsByBackupId
    intent: Add DBaaS backup info
    question: How do I record new backup info for a backup ID?
  - id: getApiV3DbaasByNamespaceBackupsByBackupIdRestorationsByRestorationId
    intent: Get details of a backup restoration
    question: Has the restoration of my DBaaS backup finished?
  phrasing_ops: 10
  slug: netcracker-backups-administration-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Allows to configure a logic of balancing logical databases over physical.
  name: Netcracker Balancing Rules Administration V3 API
  phrasing_intents:
  - id: getApiV3DbaasBalancingRulesPermanent
    intent: List permanent namespace balancing rules
    question: Which permanent namespace balancing rules are applied?
  - id: deleteApiV3DbaasBalancingRulesPermanent
    intent: Delete all permanent namespace balancing rules
    question: Can I remove every permanent balancing rule from a namespace at once?
  - id: putApiV3DbaasBalancingRulesPermanent
    intent: Add a permanent namespace balancing rule
    question: How do I permanently pin a namespace's logical databases to a physical database?
  - id: deleteApiV3DbaasByNamespacePhysicalDatabasesBalancingRulesByRuleName
    intent: Delete a per-type balancing rule
    question: Can I delete one per-type balancing rule by name?
  - id: putApiV3DbaasByNamespacePhysicalDatabasesBalancingRulesByRuleName
    intent: Set the auto-balance rule for a DB type
    question: How do I decide which physical database a new logical DB chooses?
  - id: postApiV3DbaasByNamespacePhysicalDatabasesRulesDebug
    intent: Debug balancing rules for microservices
    question: Which physical database would each microservice get under my balancing rules?
  - id: getApiV3DbaasByNamespacePhysicalDatabasesRulesOnMicroservices
    intent: List per-microservice balancing rules
    question: Which per-microservice balancing rules exist for a namespace?
  - id: putApiV3DbaasByNamespacePhysicalDatabasesRulesOnMicroservices
    intent: Add per-microservice balancing rules
    question: How do I assign a physical database to each microservice's logical database?
  phrasing_ops: 9
  slug: netcracker-balancing-rules-administration-v3-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Blue Green Controller V 1 API from Netcracker — 12 operation(s) for blue green controller v 1.
  name: Netcracker Blue Green Controller V 1 API
  phrasing_intents:
  - id: postApiBluegreenV1OperationCommit
    intent: Commit a Blue-Green domain
    question: How do I commit a Blue-Green domain so both sides are ready?
  - id: deleteApiBluegreenV1OperationDestroyDomain
    intent: Destroy a Blue-Green domain
    question: How do I destroy a Blue-Green domain I no longer need?
  - id: getApiBluegreenV1OperationGetDomains
    intent: List all Blue-Green domains
    question: Which Blue-Green domains are registered?
  - id: getApiBluegreenV1OperationGetDomainsByNamespace
    intent: Get one Blue-Green domain
    question: What is the state of a specific Blue-Green domain?
  - id: postApiBluegreenV1OperationInitDomain
    intent: Initialize a Blue-Green domain
    question: How do I start a new Blue-Green domain?
  - id: getApiBluegreenV1OperationListDomains
    intent: List Blue-Green domains
    question: Can I get a simple list of Blue-Green domains?
  - id: postApiBluegreenV1OperationOrphans
    intent: List orphan databases
    question: Which databases are orphaned from their Blue-Green domain?
  - id: deleteApiBluegreenV1OperationOrphans
    intent: Drop orphan databases
    question: How do I clean up databases that are orphaned?
  phrasing_ops: 13
  slug: netcracker-blue-green-controller-v-1-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Changes APIs.
  name: Netcracker Changes API
  phrasing_intents:
  - id: getPackageIdVersionChangesSummary
    intent: Summarize changes between two package versions
    question: What changed between two versions of a package?
  - id: getPackagesIdVersionsIdApiTypeChangesV4
    intent: List changed operations between package versions
    question: Which operations changed between two versions of a package?
  - id: getPackageIdVersionIdChangesExportV3
    intent: Export package version changes to Excel
    question: Can I download a package version comparison as an Excel file?
  - id: getPackageIdVersionIdChangesExport
    intent: Export package version changes to Excel
    question: Can I export a package version comparison to Excel?
  - id: postCompare
    intent: Calculate changes between any two package versions
    question: How do I calculate changes between any two package versions, not just the latest?
  - id: getPackageVersionDdlEntityChanges
    intent: Show changes to one DDL entity
    question: What changed in a single database table between two package versions?
  - id: getPackageVersionDdlChanges
    intent: List changed DDL entities
    question: Which database tables changed between two package versions?
  - id: getPackageVersionDdlEntityChangesSummary
    intent: Summarize changes to one DDL entity
    question: Can I get a summary of changes for a single database table?
  phrasing_ops: 13
  slug: netcracker-changes-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Composite Controller API from Netcracker — 3 operation(s) for composite controller.
  name: Netcracker Composite Controller API
  phrasing_intents:
  - id: postApiCompositeV1Structures
    intent: Create or update a DBaaS composite
    question: How do I create a composite structure from a baseline and its satellites?
  - id: getApiCompositeV1Structures
    intent: List DBaaS composite structures
    question: Which composite structures are registered in DBaaS?
  - id: getApiCompositeV1StructuresByCompositeId
    intent: Get a DBaaS composite structure
    question: What namespaces does a particular DBaaS composite contain?
  - id: deleteApiCompositeV1StructuresByCompositeIdDelete
    intent: Delete a DBaaS composite
    question: How do I delete a DBaaS composite structure?
  phrasing_ops: 4
  slug: netcracker-composite-controller-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Config Controller V 1 API from Netcracker — 4 operation(s) for config controller v 1.
  name: Netcracker Config Controller V 1 API
  phrasing_intents:
  - id: postApiDeclarationsV1Apply
    intent: Apply a declarative configuration
    question: How do I apply a declarative configuration to my DBaaS setup?
  - id: getApiDeclarationsV1OperationByTrackingIdExtendedTroubleshootingInfo
    intent: Get extended troubleshooting info for a config operation
    question: Where can I see extended troubleshooting details for a configuration operation?
  - id: getApiDeclarationsV1OperationByTrackingIdStatus
    intent: Check the status of a config operation
    question: Has my declarative configuration operation finished?
  - id: postApiDeclarationsV1OperationByTrackingIdTerminate
    intent: Terminate a config operation
    question: How do I cancel a configuration operation that is still running?
  phrasing_ops: 4
  slug: netcracker-config-controller-v-1-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: DDL and MCP contract APIs.
  name: Netcracker Contracts API
  phrasing_intents:
  - id: getPackageVersionDdlEntities
    intent: List DDL contract entities of a package version
    question: Which database tables are defined in a package version?
  - id: getPackageVersionDdlEntity
    intent: Get one DDL entity's details
    question: What does the raw SQL of a single table entity look like?
  - id: getPackageVersionDdlEntityChanges
    intent: Compare one DDL entity across two package versions
    question: What changed in a single table entity between two package versions?
  - id: getPackageVersionDdlChanges
    intent: List DDL changes between two package versions
    question: What changed in a package's DDL contract between two versions?
  - id: getPackageVersionDdlEntityChangesSummary
    intent: Summarize changes to one DDL entity
    question: Can I get a summary of what changed in one table entity?
  - id: getPackageVersionDdlEntitiesExport
    intent: Export a package version's DDL entities to Excel
    question: Can I export all DDL entities of a package version to an Excel file?
  - id: getPackageVersionDdlChangesExport
    intent: Export DDL changes between two package versions to Excel
    question: Can I export the DDL contract changes between two package versions to Excel?
  - id: getPackageVersionMcpEntities
    intent: List MCP discovery contract entities
    question: What discovery contract entities does a package version expose?
  phrasing_ops: 10
  slug: netcracker-contracts-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Allows to create, access and drop databases. This API uses classifier as a key to create and retrieve databases. Classifier is an abstract key that could be any JSON object mapping to (String -> Objec
  name: Netcracker Controller Database administration API
  phrasing_intents:
  - id: putApiV3DbaasByNamespaceDatabases
    intent: Create a database in a namespace
    question: How do I create a new PostgreSQL database in a namespace?
  - id: postApiV3DbaasByNamespaceDatabasesGetByClassifierByType
    intent: Get a database by classifier
    question: How do I get connection details for a database using its classifier?
  - id: getApiV3DbaasByNamespaceDatabasesList
    intent: List databases in a namespace
    question: Which databases exist in my namespace?
  - id: putApiV3DbaasByNamespaceDatabasesRegistrationExternallyManageable
    intent: Register an external database
    question: How do I register an external database in DBaaS?
  - id: getApiV3DbaasByNamespaceDatabasesStatuses
    intent: List lost and ghost databases
    question: Which databases were marked for deletion but still exist?
  - id: deleteApiV3DbaasByNamespaceDatabasesByType
    intent: Delete a database by classifier
    question: How do I delete a database by its classifier?
  phrasing_ops: 6
  slug: netcracker-controller-database-administration-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Controller for debug operations API from Netcracker — 5 operation(s) for controller for debug operations.
  name: Netcracker Controller for debug operations API
  phrasing_intents:
  - id: getApiV3DbaasDebugInternalDatabases
    intent: List logical databases
    question: Which logical databases are registered in DBaaS?
  - id: getApiV3DbaasDebugInternalDump
    intent: Export DBaaS database dump
    question: Can I export a full dump of DBaaS databases and configurations?
  - id: getApiV3DbaasDebugInternalGhost
    intent: List ghost databases
    question: Which databases exist in the adapter but are not registered in DBaaS?
  - id: getApiV3DbaasDebugInternalInfo
    intent: Get DBaaS overall status
    question: What is the overall status of DBaaS?
  - id: getApiV3DbaasDebugInternalLost
    intent: List lost databases
    question: Which databases are registered in DBaaS but missing from the adapter?
  phrasing_ops: 5
  slug: netcracker-controller-for-debug-operations-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Custom APIs.
  name: Netcracker Custom API
  phrasing_intents:
  - id: getInfo
    intent: Get system information
    question: What version and build is the system running?
  phrasing_ops: 1
  slug: netcracker-custom-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: This controller contains API for operations with already created databases, users.
  name: Netcracker Database operation controller v3 API
  phrasing_intents:
  - id: postApiV3DbaasNamespacesByNamespaceDatabasesLink
    intent: Link microservice databases to a namespace
    question: How do I create classifiers for microservice databases in a namespace?
  - id: postApiV3DbaasNamespacesByNamespaceDatabasesRecreate
    intent: Recreate a database within a namespace
    question: Can I recreate a database using its existing classifier?
  - id: putApiV3DbaasNamespacesByNamespaceDatabasesUpdateClassifierByType
    intent: Change a database's classifier
    question: How do I move a database's classifier from one type to another?
  - id: putApiV3DbaasNamespacesByNamespaceDatabasesUpdateConnectionByType
    intent: Update a database's connection properties
    question: How do I change the connection properties of an existing database?
  - id: postApiV3DbaasNamespacesByNamespacePasswordChanges
    intent: Rotate a database user's password
    question: How do I rotate the password of a database user?
  phrasing_ops: 5
  slug: netcracker-database-operation-controller-v3-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: This controller contains API for operations with database users.
  name: Netcracker Database users controller v3 API
  phrasing_intents:
  - id: putApiV3DbaasUsers
    intent: Get or create a database user
    question: How do I get or create a user for a database in DBaaS?
  - id: deleteApiV3DbaasUsers
    intent: Delete a database user
    question: How do I delete a user from a database?
  - id: postApiV3DbaasUsersRestore
    intent: Restore deleted database users
    question: How do I restore users deleted from a database?
  - id: postApiV3DbaasUsersRotatePassword
    intent: Rotate a database user's password
    question: How do I rotate the password of a database user?
  phrasing_ops: 4
  slug: netcracker-database-users-controller-v3-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Declarative Controller API from Netcracker — 2 operation(s) for declarative controller.
  name: Netcracker Declarative Controller API
  phrasing_intents:
  - id: postApiDbaasDeclarativeNamespacesByNamespaceServiceByServiceName
    intent: Apply declarative DBaaS settings
    question: How do I apply declarative settings to a DBaaS service in a namespace?
  - id: getApiDbaasDeclarativeStatusByTrackingId
    intent: Check a DBaaS declarative operation
    question: Has my DBaaS declarative operation finished?
  phrasing_ops: 2
  slug: netcracker-declarative-controller-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Documents APIs.
  name: Netcracker Documents API
  phrasing_intents:
  - id: getPackagesIdVersionsIdDocuments
    intent: List the documents in a package version
    question: Which documents are published in a particular version of my package?
  - id: getPackagesIdVersionsIdDocumentsSlugV2
    intent: Get a published document's details
    question: How do I read the published content of one document in a package version?
  - id: updateDocumentShareability
    intent: Change one published document's shareability
    question: How do I make a single published document private again?
  - id: bulkUpdateDocumentShareability
    intent: Bulk update shareability from an XLSX report
    question: How do I update shareability for many documents at once?
  - id: getPackagesIdVersionsIdTransformationDocumentsV3
    intent: List documents of an operation group
    question: Which documents belong to a specific operation group in a package version?
  - id: getPackagesIdVersionsIdReferencesv3
    intent: List a package version's references
    question: What does a package version reference, and how do I see them all?
  phrasing_ops: 6
  slug: netcracker-documents-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: APIs for short-lived file downloads. Files are stored temporarily on the server and accessed via signed tokens embedded in producer responses (e.g. AI chat assistant markdown links).
  name: Netcracker Ephemeral Files API
  phrasing_intents:
  - id: downloadEphemeralFile
    intent: Download a short-lived ephemeral file
    question: How do I download a file the AI assistant sent me as a signed link?
  phrasing_ops: 1
  slug: netcracker-ephemeral-files-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Export API documentation.
  name: Netcracker Export API
  phrasing_intents:
  - id: postExport
    intent: Start an async export job
    question: How do I kick off a background export of a package version in APIHUB?
  - id: getExportIdStatus
    intent: Check the status of an async export
    question: Has my async export finished and is the file ready?
  - id: getPackagesIdVersionsIdSources
    intent: Export a package version's sources as a zip
    question: How do I download the source files of a package version?
  - id: getPackagesIdVersionsIdExportGroupNameV3
    intent: Export an operations group as OpenAPI specs
    question: How do I export all REST operations in a group as OpenAPI specifications?
  - id: getPackagesIdVersionsIdFilesSlugDoc
    intent: Export offline documentation for a file
    question: How do I export offline API documentation for one file in a package version?
  - id: getPackageVersionSourcesWithBuildConfig
    intent: Export a package version's sources with build config
    question: How do I export a package version's sources along with the build configuration?
  - id: getPackagesIdVersionsIdDoc
    intent: Export a package's offline API docs
    question: Where do I get the offline zip archive of a package's API documentation?
  - id: getPackageVersionDdlEntitiesExport
    intent: Export DDL contract entities to Excel
    question: How do I export the DDL contract entities of a package version to Excel?
  phrasing_ops: 11
  slug: netcracker-export-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: This controller provides APIs for performing operations on existing databases and users without requiring a specific namespace in the endpoints.
  name: Netcracker Global Database Operation Controller v3 API
  phrasing_intents:
  - id: postApiV3DbaasDatabasesUpdateHost
    intent: Update the physical host of logical databases
    question: How do I point all logical databases to a new physical database host?
  phrasing_ops: 1
  slug: netcracker-global-database-operation-controller-v3-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: This controller contains APIs based on microservice value.
  name: Netcracker Microservice controller v3 API
  phrasing_intents:
  - id: getApiV3DbaasNamespacesByNamespaceServicesByServiceNameAccessGrants
    intent: List actual access grants for a microservice database
    question: Which users currently have actual access grants to my microservice's databases?
  phrasing_ops: 1
  slug: netcracker-microservice-controller-v3-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: 'Provides API to migrate: database registration from another source, database passwords to external system.'
  name: Netcracker Migration controller API
  phrasing_intents:
  - id: putApiV3DbaasMigrationDatabases
    intent: Register an existing database in DBaaS
    question: How do I register a database that was created outside DBaaS?
  - id: putApiV3DbaasMigrationDatabasesWithUserCreation
    intent: Register a database and create a user for it
    question: Can I register a database and have a user created for it at the same time?
  phrasing_ops: 2
  slug: netcracker-migration-controller-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Operation groups
  name: Netcracker Operation groups API
  phrasing_intents:
  - id: postGenerateDocumentV3
    intent: Generate OpenAPI documents for an operation group
    question: How do I export an operations group as OpenAPI documents?
  - id: getPackagesIdVersionsIdExportGroupNameV3
    intent: Export an operations group as OpenAPI documents
    question: How do I download an operations group as an OpenAPI specification?
  - id: PostPackageIdVersionApiTypeGroupsV3
    intent: Create a manual operations group
    question: How do I create a manual group of operations for a package?
  - id: getPackagesIdVersionsIdApiTypeGroupsGroupName
    intent: List operations in an operations group
    question: Which operations are in a given operations group?
  - id: getPackagesIdVersionsIdApiTypeGroups
    intent: Delete an operations group
    question: How do I delete an operations group?
  - id: patchPackageIdVersionApiTypeGroupName
    intent: Update an operations group
    question: How do I rename an operations group?
  - id: getPackageIdVersionApiTypeGroupNameTemplate
    intent: Get an operations group's export template
    question: What template is used to export an operations group?
  - id: postOperationGroupPublish
    intent: Publish an operations group to a package version
    question: How do I publish an operations group to a package version?
  phrasing_ops: 9
  slug: netcracker-operation-groups-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Operations APIs.
  name: Netcracker Operations API
  phrasing_intents:
  - id: getPackagesIdVersionsIdApiTypeOperations
    intent: List operations of a published API type
    question: What operations does a published package version expose for a given API type?
  - id: getPackagesIdVersionsApiTypeOperationsIddeprecatedItems
    intent: List deprecated items inside an operation
    question: Which parameters or schema elements of an operation have been deprecated?
  - id: getPackagesIdVersionsApiTypeOperationsIdModelsModelName
    intent: List operations sharing a model
    question: Which other operations use the same model as this one?
  - id: getPackagesIdVersionsIdApiTypeOperationsExport
    intent: Export an API type's operations to Excel
    question: Can I export all operations of a published API type to an Excel file?
  - id: getPackagesIdVersionsIdApiTypeDeprecatedOperationsExport
    intent: Export deprecated operations to Excel
    question: Can I export only the deprecated operations of an API type to an Excel file?
  - id: getPackagesIdVersionsIdApiTypeOperationsId
    intent: Get an operation's details
    question: What parameters and data does a specific operation carry?
  - id: getPackagesIdVersionsApiTypeOperationsIdChanges
    intent: Compare an operation between versions
    question: What changed in an operation between two published package versions?
  - id: getPackagesIdVersionsApiTypeOperationsIdChangesSummary
    intent: Summarize an operation's changes between versions
    question: Can I get a summary of what changed in an operation between versions?
  phrasing_ops: 9
  slug: netcracker-operations-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: APIs for the package management.
  name: Netcracker Packages API
  phrasing_intents:
  - id: getActivityV4
    intent: List my APIHUB activity history
    question: What has been happening with the packages I follow?
  - id: postPackages
    intent: Create a package
    question: How do I create a new package in APIHUB?
  - id: getPackages
    intent: List packages in APIHUB
    question: Which packages are in the APIHUB registry?
  - id: getPackagesId
    intent: Get a package's details
    question: What are the details of a package without its files?
  - id: patchPackagesId
    intent: Update a package's settings
    question: How do I change a package's default role or release version?
  - id: deletePackagesId
    intent: Delete a package and its versions
    question: Can I delete a package along with all of its published versions?
  - id: getPackageIdExportConfig
    intent: Get a package's document export settings
    question: What document export settings are configured for a package?
  - id: patchPackagesIdExportConfig
    intent: Change a package's document export settings
    question: How do I keep certain OAS extensions when exporting a package's documentation?
  phrasing_ops: 12
  slug: netcracker-packages-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Provides API to register new physical databases
  name: Netcracker Physical databases registration controller API
  phrasing_intents:
  - id: getApiV3DbaasByTypePhysicalDatabases
    intent: List registered physical databases
    question: Which physical databases of a given type are registered?
  - id: putApiV3DbaasByTypePhysicalDatabasesByPhydbid
    intent: Register a physical database
    question: How do I register a new physical database for a cluster?
  - id: deleteApiV3DbaasByTypePhysicalDatabasesByPhydbid
    intent: Delete a physical database
    question: Can I remove a physical database from a cluster?
  - id: putApiV3DbaasByTypePhysicalDatabasesByPhydbidGlobal
    intent: Make a physical database the default
    question: How do I make a physical database the default for its type?
  phrasing_ops: 4
  slug: netcracker-physical-databases-registration-controller-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Publish version API
  name: Netcracker Publish API
  phrasing_intents:
  - id: postPackagesIdPublish
    intent: Publish a package version from uploaded sources
    question: How do I publish a package version when I upload the source files myself?
  - id: getPackagesIdPublishIdStatus
    intent: Check a package publish process status
    question: Has my package publish finished yet?
  - id: DashboardPublishWithOperationsGroup
    intent: Publish a dashboard version from a CSV of services
    question: How do I publish a dashboard version from a CSV of service versions and operations?
  - id: getDashboardPublishWithOperationsGroupStatus
    intent: Check a dashboard CSV publish status
    question: Did my dashboard version published from a CSV succeed?
  - id: getDashboardPublishWithOperationsGroupStatusReport
    intent: Download a CSV report of a dashboard CSV publish
    question: Can I download a CSV report with row-by-row status of a dashboard CSV publish?
  - id: DashboardPublishWithOperationsGroupV2
    intent: Publish dashboard versions from a CSV
    question: How do I publish a REST or GraphQL dashboard version from a CSV file listing services and operations?
  - id: getPackageIdVersionIdCopy
    intent: Copy a package version to another package
    question: How do I copy a package version into a different package?
  - id: postOperationGroupPublish
    intent: Publish an operation group to a package version
    question: How do I publish all operations in an operation group to a package version?
  phrasing_ops: 12
  slug: netcracker-publish-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: APIs for role management.
  name: Netcracker Roles API
  phrasing_intents:
  - id: postRoles
    intent: Create a role with permissions
    question: How do I create a role that can read public packages?
  - id: getRoles
    intent: List roles and their permissions
    question: What roles exist and what permissions do they carry?
  - id: patchRolesId
    intent: Update a role's permissions
    question: How do I change the permissions on an existing role?
  - id: deleteRolesId
    intent: Delete a role
    question: How do I permanently remove a role?
  - id: postRolesChangeOrder
    intent: Reorder the roles globally
    question: How do I change the global order of roles?
  - id: getAdmins
    intent: List system administrators
    question: Who are the system administrators?
  - id: postAdmins
    intent: Add a user as a system administrator
    question: How do I make an existing user a system administrator?
  - id: deleteAdminsId
    intent: Remove a user from system administrators
    question: How do I take a user off the admin group?
  phrasing_ops: 14
  slug: netcracker-roles-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Search functions.
  name: Netcracker Search API
  phrasing_intents:
  - id: postSearch
    intent: Search published API packages across versions
    question: Can I search published API packages by description text at the package level?
  - id: postSearchV4
    intent: Search published API operations
    question: Can I search only the API operation definitions in a workspace?
  phrasing_ops: 2
  slug: netcracker-search-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Operations to move packages
  name: Netcracker Transition API
  phrasing_intents:
  - id: movePackage
    intent: Rename or move a package
    question: How do I rename a package by changing its ID?
  - id: getMoveStatus
    intent: Check a package move's status
    question: Has my package move finished?
  - id: listActivities
    intent: List completed transition activities
    question: Which package transitions have completed recently?
  - id: listPackageTransitions
    intent: List historical package ID transitions
    question: Which old package IDs now point to new ones?
  phrasing_ops: 4
  slug: netcracker-transition-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: API for 'try it' functionality
  name: Netcracker Try It API
  phrasing_intents:
  - id: getAgentsIdNamespacesIdServicesProxy
    intent: Proxy a request to an arbitrary URL
    question: How do I send a request to a non-cloud endpoint through APIHUB?
  phrasing_ops: 1
  slug: netcracker-tryit-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: APIs for user's personal settings.
  name: Netcracker User profile API
  phrasing_intents:
  - id: postPersonalAccessToken
    intent: Create a personal access token
    question: How do I generate a personal access token for APIHUB?
  - id: getPersonalAccessToken
    intent: List my personal access tokens
    question: Which personal access tokens have I generated?
  - id: deletePersonalAccessToken
    intent: Revoke a personal access token
    question: How do I revoke a personal access token I no longer use?
  phrasing_ops: 3
  slug: netcracker-user-profile-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: APIs for the user operations.
  name: Netcracker Users API
  phrasing_intents:
  - id: postPackagesIdFavor
    intent: Add a package to my favorites
    question: How do I favorite a package I like?
  - id: postPackagesIdDisfavor
    intent: Remove a package from my favorites
    question: How do I unfavorite a package?
  - id: postPackagesIdMembers
    intent: Add users to a package
    question: How do I add new users to a package?
  - id: getPackagesIdMembers
    intent: List the members of a package
    question: Who are the members of a package and what roles do they have?
  - id: patchPackagesIdMembersId
    intent: Change a user's role on a package
    question: How do I change a member's role on a package?
  - id: deletePackagesIdMembersId
    intent: Remove a user from a package
    question: How do I remove someone from a package?
  - id: getExtendedUser
    intent: Get my extended user profile
    question: What detailed information is stored about the user I'm authenticated as?
  - id: getExtendedUserV2
    intent: Get my extended user profile (v2)
    question: Is there a v2 endpoint for my extended user profile?
  phrasing_ops: 15
  slug: netcracker-users-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Published package versions API.
  name: Netcracker Versions API
  phrasing_intents:
  - id: getPackagesIdVersionsV3
    intent: List a package's published versions
    question: Which published versions of a package exist?
  - id: patchPackagesIdVersionsIdV2
    intent: Update a package version's status or labels
    question: Can I change the status of a package version?
  - id: deletePackagesIdVersionsId
    intent: Delete a package version
    question: How do I delete an old version of a package?
  - id: getPackagesIdVersionsIdV4
    intent: Get a published package version's content
    question: What does a published package version contain?
  - id: getPackagesIdVersionsIdApiTypeChangesV4
    intent: Compare a package version's operations to the previous one
    question: What changed between two versions of a package?
  - id: getPackagesIdVersionsIdSources
    intent: Export a package version's sources as a zip
    question: How do I download the source files of a package version?
  - id: getPackagesIdVersionsIdConfig
    intent: Get a package version's config
    question: What configuration was used to build a package version?
  - id: postGenerateDocumentV3
    intent: Generate transformed documents for an operations group
    question: How do I generate transformed documents for an operations group?
  phrasing_ops: 28
  slug: netcracker-versions-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Bg Status API from Netcracker — 1 operation(s) for bg status.
  name: Netcracker Bg Status API
  phrasing_intents:
  - id: GetBgStatusByNamespace
    intent: Get background status for a namespace
    question: What background status is set for a namespace?
  - id: ApplyBgStatus
    intent: Apply a background status change
    question: Can a background status change be applied through the agent role?
  phrasing_ops: 2
  slug: netcracker-bg-status-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Composite API from Netcracker — 3 operation(s) for composite.
  name: Netcracker Composite API
  phrasing_intents:
  - id: Create
    intent: Register a composite
    question: How do I register a new composite?
  - id: DeleteById
    intent: Destroy a composite registration
    question: How do I remove a composite registration?
  - id: GetById
    intent: Get a composite registration
    question: What namespaces is a composite registered in?
  - id: GetAll
    intent: List all composite registrations
    question: Which composites are registered?
  phrasing_ops: 4
  slug: netcracker-composite-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Config API from Netcracker — 2 operation(s) for config.
  name: Netcracker Config API
  phrasing_intents:
  - id: ApplyConfig
    intent: Apply a configuration change
    question: How do I push a configuration change through the agent role?
  - id: ApplyConfigV2
    intent: Apply a configuration using the agent role (v2)
    question: Can I apply a configuration with the agent role using the v2 endpoint?
  phrasing_ops: 2
  slug: netcracker-config-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Kafka API from Netcracker — 13 operation(s) for kafka.
  name: Netcracker Kafka API
  phrasing_intents:
  - id: UnregisterKafkaInstance
    intent: Unregister a Kafka instance
    question: How do I unregister a Kafka cluster from MAAS?
  - id: RegisterNewKafkaInstance
    intent: Register a new Kafka instance
    question: How do I register a new Kafka cluster with MAAS?
  - id: UpdateKafkaInstance
    intent: Update a Kafka instance
    question: How do I change the addresses or credentials of an existing Kafka instance?
  - id: SetDefaultKafkaInstance
    intent: Set the default Kafka instance
    question: How do I make one Kafka instance the default?
  - id: GetAllKafkaInstances
    intent: List Kafka instances
    question: Which Kafka clusters are registered with MAAS?
  - id: DeleteTopic
    intent: Delete a topic (v1)
    question: How do I delete a topic through the v1 endpoint?
  - id: GetOrCreateTopicV1
    intent: Get or create a topic (v1)
    question: How do I get a topic by name or create it if it doesn't exist, v1?
  - id: GetTopicByClassifierV1
    intent: Look up a Kafka topic by classifier (v1)
    question: How do I find the Kafka topic behind a classifier with the v1 agent-role lookup?
  phrasing_ops: 16
  slug: netcracker-kafka-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Monitoring API from Netcracker — 2 operation(s) for monitoring.
  name: Netcracker Monitoring API
  phrasing_intents:
  - id: GetMonitoringEntities
    intent: Get the distribution of monitoring entities
    question: Which monitoring entities are distributed across my Maas service?
  - id: GetMonitoringEntityRequests
    intent: Get the audit trail of monitoring entity requests
    question: What monitoring entity requests have been made and audited?
  phrasing_ops: 2
  slug: netcracker-monitoring-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Namespace API from Netcracker — 1 operation(s) for namespace.
  name: Netcracker Namespace API
  phrasing_intents:
  - id: DeleteNamespace
    intent: Delete a namespace
    question: How do I delete a namespace as a manager?
  phrasing_ops: 1
  slug: netcracker-namespace-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Rabbit API from Netcracker — 7 operation(s) for rabbit.
  name: Netcracker Rabbit API
  phrasing_intents:
  - id: UnregisterRabbitInstance
    intent: Unregister a RabbitMQ instance
    question: How do I remove a Rabbit instance from the platform?
  - id: RegisterNewRabbitInstance
    intent: Register a new RabbitMQ instance
    question: How do I add a new RabbitMQ instance to the platform?
  - id: UpdateRabbitInstance
    intent: Update a RabbitMQ instance
    question: How do I change the AMQP URL of an existing Rabbit instance?
  - id: SetDefaultRabbitInstance
    intent: Set the default RabbitMQ instance
    question: How do I make one Rabbit instance the default?
  - id: GetAllRabbitInstances
    intent: List RabbitMQ instances
    question: Which Rabbit instances are registered?
  - id: DeleteVHost
    intent: Delete a Rabbit vhost
    question: How do I delete a vhost?
  - id: GetOrCreateVHost
    intent: Get or create a Rabbit vhost
    question: How do I create a vhost for a classifier?
  - id: GetVHostAndConfigByClassifier
    intent: Get a RabbitMQ vhost and config by classifier
    question: How do I get the RabbitMQ vhost and configuration for a classifier as an agent?
  phrasing_ops: 10
  slug: netcracker-rabbit-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Synchronize Tenants API from Netcracker — 1 operation(s) for synchronize tenants.
  name: Netcracker Synchronize Tenants API
  phrasing_intents:
  - id: SyncTenants
    intent: Synchronize tenants
    question: How do I sync tenants using the agent role?
  phrasing_ops: 1
  slug: netcracker-synchronize-tenants-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Tenants API from Netcracker — 1 operation(s) for tenants.
  name: Netcracker Tenants API
  phrasing_intents:
  - id: GetTenantsByNamespace
    intent: List tenants in a namespace
    question: Which tenants exist in a given namespace?
  phrasing_ops: 1
  slug: netcracker-tenants-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Backup & Restore operations for DBaaS
  name: Netcracker Backup And Restore API
  phrasing_intents:
  - id: postApiBackupsV1Backup
    intent: Start a database backup
    question: How do I back up databases to a storage backend?
  - id: getApiBackupsV1BackupByBackupName
    intent: Get a backup's details
    question: What databases were included in a backup?
  - id: deleteApiBackupsV1BackupByBackupName
    intent: Delete a backup
    question: How do I remove a backup I no longer need?
  - id: getApiBackupsV1BackupByBackupNameMetadata
    intent: Get metadata of a completed backup
    question: What size and error details does a completed backup have?
  - id: postApiBackupsV1BackupByBackupNameRestore
    intent: Restore databases from a backup
    question: How do I restore databases from a backup?
  - id: getApiBackupsV1BackupByBackupNameStatus
    intent: Check a backup's status
    question: Is my backup finished?
  - id: postApiBackupsV1OperationUploadMetadata
    intent: Upload backup metadata
    question: How do I record the size and error of a backup?
  - id: getApiBackupsV1RestoreByRestoreName
    intent: Get a restore's details
    question: What databases were restored in a restore?
  phrasing_ops: 11
  slug: netcracker-backup-and-restore-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: APIs for internal documents management.
  name: Netcracker Internaldocuments API
  phrasing_intents:
  - id: getVersionInternalDocumentsHash
    intent: Get the internal document for a hash
    question: Can I fetch the internal document content for a given hash?
  - id: getComparisonInternalDocumentsHash
    intent: Get internal documents for a hash
    question: Can I get the internal documents that a hash refers to?
  - id: getPackagesIdVersionsIdVersionInternalDocuments
    intent: List a package version's internal documents
    question: Which internal documents belong to a package version?
  - id: getPackagesIdVersionsIdComparisonInternalDocuments
    intent: Get internal documents for a version comparison
    question: Which internal documents are created for comparing two versions of a package?
  phrasing_ops: 4
  slug: netcracker-internaldocuments-api
artifact_total: 63
collections:
- collection_type: open
  name: APIHUB system administrators API – External
  slug: open-netcracker-qubership-apihub-admin
- collection_type: open
  name: APIHUB Registry – External API
  slug: open-netcracker-qubership-apihub-registry
- collection_type: open
  name: DBaaS Aggregator API
  slug: open-netcracker-qubership-dbaas
- collection_type: open
  name: Maas Service API
  slug: open-netcracker-qubership-maas-swagger
common:
- group: other
  href: https://artifacts.apis.io/netcracker/capabilities/netcracker-capability-edges.yml
  title: Netcracker Business Capability Map
  type: CapabilityMap
  url: capabilities/netcracker-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/netcracker/overlays/netcracker-qubership-apihub-registry-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/netcracker-qubership-apihub-registry-overlay.yaml
- group: other
  href: https://artifacts.apis.io/netcracker/overlays/netcracker-qubership-apihub-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/netcracker-qubership-apihub-admin-overlay.yaml
- group: other
  href: https://artifacts.apis.io/netcracker/overlays/netcracker-qubership-maas-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/netcracker-qubership-maas-overlay.yaml
- group: other
  href: https://artifacts.apis.io/netcracker/overlays/netcracker-qubership-dbaas-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/netcracker-qubership-dbaas-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Netcracker/qubership-apihub-backend/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Netcracker/qubership-apihub-backend/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/Netcracker/qubership-apihub-backend/blob/develop/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Netcracker/qubership-apihub-backend/blob/develop/CODE-OF-CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Netcracker/qubership-apihub-backend/blob/develop/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/Netcracker/qubership-apihub-backend/blob/develop/LICENSE
- group: agent
  href: https://artifacts.apis.io/netcracker/agentic-access/netcracker-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/netcracker-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/netcracker/security/netcracker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netcracker-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/netcracker/authentication/netcracker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/netcracker-authentication.yml
- group: build
  href: https://artifacts.apis.io/netcracker/packages/netcracker-packages.yml
  title: ''
  type: Packages
  url: packages/netcracker-packages.yml
- group: build
  href: https://artifacts.apis.io/netcracker/packages/netcracker-packages.yml
  title: ''
  type: SDKs
  url: packages/netcracker-packages.yml
- group: agent
  href: https://artifacts.apis.io/netcracker/mcp/netcracker-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/netcracker-mcp.yml
- group: build
  href: https://artifacts.apis.io/netcracker/mcp/netcracker-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/netcracker-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/netcracker/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/netcracker/llms/netcracker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/netcracker-llms.txt
- group: agent
  href: https://artifacts.apis.io/netcracker/well-known/netcracker-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/netcracker-well-known.yml
- group: design
  href: https://artifacts.apis.io/netcracker/conventions/netcracker-conventions.yml
  title: ''
  type: Conventions
  url: conventions/netcracker-conventions.yml
- group: design
  href: https://artifacts.apis.io/netcracker/conventions/netcracker-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/netcracker-conventions.yml
- group: design
  href: https://artifacts.apis.io/netcracker/errors/netcracker-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/netcracker-problem-types.yml
- group: design
  href: https://artifacts.apis.io/netcracker/lifecycle/netcracker-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/netcracker-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/netcracker/changelog/netcracker-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/netcracker-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://netcracker.github.io/apihub/releases/
- group: design
  href: https://artifacts.apis.io/netcracker/conformance/netcracker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/netcracker-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.netcracker.com/portfolio/services/netcracker-cybersecurity
- group: auth
  href: https://artifacts.apis.io/netcracker/security/netcracker-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/netcracker-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/netcracker/security/netcracker-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/netcracker-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/Netcracker/qubership-apihub/blob/main/SECURITY.md
- group: build
  href: https://artifacts.apis.io/netcracker/cli/netcracker-cli.yml
  title: ''
  type: CLI
  url: cli/netcracker-cli.yml
- group: design
  href: https://artifacts.apis.io/netcracker/components/netcracker-components.yml
  title: ''
  type: Components
  url: components/netcracker-components.yml
- group: design
  href: https://artifacts.apis.io/netcracker/data-model/netcracker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/netcracker-data-model.yml
- group: start
  href: https://artifacts.apis.io/netcracker/sandbox/netcracker-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/netcracker-sandbox.yml
- group: other
  href: https://artifacts.apis.io/netcracker/grpc/netcracker-qubership-control-plane-bus.proto
  title: ''
  type: Protobuf
  url: grpc/netcracker-qubership-control-plane-bus.proto
- group: company
  title: ''
  type: Website
  url: https://www.netcracker.com/
- group: docs
  title: ''
  type: Documentation
  url: https://netcracker.github.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://netcracker.github.io/apihub/deploy/
- group: operate
  title: ''
  type: Support
  url: https://github.com/Netcracker/qubership-apihub/issues
- group: build
  title: ''
  type: Postman
  url: https://github.com/Netcracker/qubership-apihub-postman-collections
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.netcracker.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.netcracker.com/privacy-notice
- group: operate
  title: ''
  type: ContactUs
  url: https://www.netcracker.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Netcracker
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/netcracker-technology
- group: company
  title: ''
  type: Blog
  url: https://www.netcracker.com/blog
- group: operate
  title: ''
  type: PressReleases
  url: https://www.netcracker.com/news/press-releases
- group: other
  title: ''
  type: ProductPage
  url: https://www.netcracker.com/portfolio/products/netcracker-api-management-integration
- group: other
  title: ''
  type: Portfolio
  url: https://www.netcracker.com/portfolio
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/Netcracker/qubership-api-linter-service/blob/08730a6744a3efab7521aae436dbf0c9ff1a54d5/qubership-api-linter-service/resources/vacuum/rules/rules.yaml
- group: commercial
  href: https://artifacts.apis.io/netcracker/terms/netcracker-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/netcracker-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/netcracker/privacy/netcracker-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/netcracker-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/netcracker/compliance/netcracker-compliance.yml
  title: ''
  type: Attestations
  url: compliance/netcracker-compliance.yml
- group: other
  href: https://artifacts.apis.io/netcracker/eligibility/netcracker-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/netcracker-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/netcracker/data-license/netcracker-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/netcracker-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/netcracker/qubership-profiler-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/netcracker/qubership-ai-agent-telemetry
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/netcracker/qubership-authz-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/netcracker/qubership-apihub
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/netcracker/qubership-ai-packages
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/netcracker/qubership-testing-platform-ai-packages
created: '2026-07-25'
description: 'Netcracker Technology is a Waltham, Massachusetts-based BSS/OSS and digital business software vendor and a wholly owned subsidiary of NEC Corporation. It sells cloud BSS, digital commerce and monetization, convergent charging, service and network orchestration, and API management and integration software to communications service providers worldwide — it is a supplier to carriers rather than a carrier itself, sitting one layer behind the operator in the telecom value chain and never touching a public developer directly. Netcracker is a long-standing TM Forum participant, claims the TM Forum Platinum Badge for Open API and "Ready for ODA" certification for its BSS/OSS portfolio, and contributed conformance toolkits to the TM Forum Open API program. Its API posture toward the outside world is honestly partner-gated: netcracker.com publishes no developer portal (developer., developers., docs., api. subdomains do not resolve; /developer, /developers and /api all return 404), no
  product OpenAPI is downloadable, and every commercial API — the TM Forum Open APIs its products implement — reaches integrators only through a customer or partner engagement. The one genuinely public, self-serve API surface Netcracker publishes is Qubership, its open-source cloud platform at github.com/Netcracker and netcracker.github.io, which ships real, downloadable OpenAPI contracts for its APIHUB API registry, integration, messaging and database services. On CAMARA, Netcracker names the standard in product marketing alongside TM Forum, MEF, ETSI, 3GPP and O-RAN and says CSPs can monetize "plug and play developer APIs, such as those from CAMARA" — but no CAMARA API is implemented, specified or callable anywhere in its public surface. That is a positioning statement, not an implementation.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at {apihub-host}.
  name: Netcracker MCP Server
  slug: netcracker-mcp-yml
modified: '2026-07-25'
name: Netcracker
nav: Providers
network: true
overview: 'Netcracker publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 47 APIs, including Admin API, Aggregated Database Administration No Namespace Controller V 3 API, AI Chat API, and 44 more. Tagged areas include Telecommunications, United States, BSS, OSS, and Network Vendor.


  The Netcracker catalog on APIs.io includes 1 Spectral governance ruleset.


  Netcracker''s developer surface includes authentication, changelog, CLI, sandbox, documentation, getting-started guide, support, and 56 more developer resources.'
random_paper: 18
rules:
- authorship: provider
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Netcracker — qubership api linter service rules
  rule_count: 10
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 10
  slug: netcracker-qubership-api-linter-service-spectral-rules
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 20.4
      score: 31.4
      weight: 0.15
    - against: base
      contribution: 4.4
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.34
  coverage:
    artifact_dirs: 37
    catalog_earned: 55.0
    catalog_earned_first_party: 15.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 63.6
    contract_quality: 56.5
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  open_source:
    applies: true
    score: 100.0
  previous_composite: 61.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 44.7
      derived: 0
      marker_coverage: 0.0
      total: 47
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/netcracker/netcracker-2026-08-07T184931.png
security:
- kind: authentication
  name: Netcracker Authentication
  slug: netcracker-authentication
  summary_line: apiKey/http · 6 schemes
- kind: domain-security
  name: Netcracker Domain Security
  slug: netcracker-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Netcracker Vulnerability Disclosure
  slug: netcracker-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Netcracker Trust Center
  slug: netcracker-trust-center
  summary_line: PCI DSS, ISO 27001, ISO 27018, ISO 22301, SOC reporting
skill_count: 5
skills:
- name: apihub-deployment-authoring
  slug: netcracker-apihub-deployment-authoring
  url: https://artifacts.apis.io/netcracker/skills/netcracker-apihub-deployment-authoring.md
- name: netcracker-discover-api-operations
  slug: netcracker-discover-api-operations
  url: https://artifacts.apis.io/netcracker/skills/netcracker-discover-api-operations.md
- name: netcracker-provision-messaging
  slug: netcracker-provision-messaging
  url: https://artifacts.apis.io/netcracker/skills/netcracker-provision-messaging.md
- name: netcracker-publish-api-version
  slug: netcracker-publish-api-version
  url: https://artifacts.apis.io/netcracker/skills/netcracker-publish-api-version.md
- name: netcracker-review-api-changes
  slug: netcracker-review-api-changes
  url: https://artifacts.apis.io/netcracker/skills/netcracker-review-api-changes.md
slug: netcracker
tags:
- Telecommunications
- United States
- BSS
- OSS
- Network Vendor
- API Management
- TM Forum
- OpenAPI
- CAMARA
- Standards
- Orchestration
- Monetization
- Open Source
website: https://www.netcracker.com/
---
