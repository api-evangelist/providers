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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 21.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The activity-center API from Tessell — 2 operation(s) for activity-center.
  name: Tessell Activity Center API
  phrasing_intents:
  - id: getActivities
    intent: List activity center activities
    question: What actions have been taken on my resources in the activity center?
  - id: updateActivityNotifications
    intent: Mark activity center notifications as read
    question: How do I mark activity center notifications as read?
  phrasing_ops: 2
  slug: tessell-activity-center-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Ad Domain API from Tessell — 2 operation(s) for ad domain.
  name: Tessell Ad Domain API
  phrasing_intents:
  - id: getAdDomainsServiceView
    intent: List ad domains
    question: Which ad domains are available to my tenant?
  - id: getAdDomainById
    intent: Get an ad domain
    question: How do I look up one ad domain by id?
  phrasing_ops: 2
  slug: tessell-ad-domain-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Ad Domain Governance API from Tessell — 4 operation(s) for ad domain governance.
  name: Tessell Ad Domain Governance API
  phrasing_intents:
  - id: getAdDomainsGovernance
    intent: List registered Active Directory domains
    question: Which Active Directory domains are registered for my tenant?
  - id: registerAdDomain
    intent: Register an Active Directory domain
    question: How do I register a new Active Directory domain for my tenant?
  - id: reconfigureAdDomain
    intent: Reconfigure an Active Directory domain
    question: How do I change the DNS server or domain account on an existing AD domain?
  - id: deregisterAdDomain
    intent: Deregister an Active Directory domain
    question: How do I remove an Active Directory domain from governance?
  phrasing_ops: 4
  slug: tessell-ad-domain-governance-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The alert-controller API from Tessell — 10 operation(s) for alert-controller.
  name: Tessell Alert Controller API
  phrasing_intents:
  - id: createAlertProfile
    intent: Create an alert profile
    question: How do I create a new alert profile for a service?
  - id: getAlertProfiles
    intent: List alert profiles
    question: Which alert profiles are set up for my tenant?
  - id: getAlertProfileById
    intent: Get an alert profile
    question: What rules and status does a particular alert profile have?
  - id: updateAlertProfileById
    intent: Update an alert profile
    question: How do I change the rules on an existing alert profile?
  - id: deleteAlertProfileById
    intent: Delete an alert profile
    question: How do I delete an alert profile?
  - id: createAlertEntity
    intent: Add an entity to an alert profile
    question: How do I start monitoring a new service or compute resource with an alert profile?
  - id: getAlertEntities
    intent: List alert entities
    question: Which entities are monitored by a given alert profile?
  - id: getAlertEntity
    intent: Get an alert entity
    question: What alert profile and notification profile is a given alert entity using?
  phrasing_ops: 21
  slug: tessell-alert-controller-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Authorization API from Tessell — 3 operation(s) for authorization.
  name: Tessell Authorization API
  phrasing_intents:
  - id: authorizeApiKey
    intent: Authorize an API key
    question: How do I authorize an API key for my tenant?
  - id: createApiKey
    intent: Create an API key
    question: How do I create a new API key for my tenant?
  - id: getApiKeys
    intent: List API keys
    question: Which API keys exist for my tenant?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I delete an API key by its label?
  phrasing_ops: 4
  slug: tessell-authorization-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Availability Machine API from Tessell — 10 operation(s) for availability machine.
  name: Tessell Availability Machine API
  phrasing_intents:
  - id: getAvailabilityMachines
    intent: List Availability Machines
    question: Which Availability Machines exist in my account?
  - id: getAvailabilityMachine
    intent: Get an Availability Machine
    question: What are the details of one Availability Machine?
  - id: deleteAvailabilityMachine
    intent: Delete an Availability Machine
    question: How do I delete an Availability Machine and its data?
  - id: pauseAvailabilityMachine
    intent: Pause automated backups on an Availability Machine
    question: How do I stop automated backups on an Availability Machine?
  - id: updateBackupDownloadConfig
    intent: Allow or block backup downloads on an Availability Machine
    question: How do I let other users download backups from an Availability Machine?
  - id: resumeAvailabilityMachine
    intent: Resume automated backups on an Availability Machine
    question: How do I restart automated backups on an Availability Machine?
  - id: getAvailabilityMachineAcls
    intent: List ACLs on an Availability Machine
    question: Who has access to an Availability Machine?
  - id: createAvailabilityMachineAcls
    intent: Grant access to an Availability Machine
    question: How do I grant users access to an Availability Machine?
  phrasing_ops: 13
  slug: tessell-availability-machine-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The azure-netapp-admin-controller API from Tessell — 11 operation(s) for azure-netapp-admin-controller.
  name: Tessell Azure Netapp Admin Controller API
  phrasing_intents:
  - id: discoverAzureNetApps
    intent: Discover Azure NetApp accounts in a region
    question: Which Azure NetApp accounts exist in a given region?
  - id: discoverAzureNetAppCapacityPools
    intent: Discover capacity pools of a NetApp account
    question: What capacity pools exist on a NetApp account?
  - id: registerAzureNetApp
    intent: Register an Azure NetApp account
    question: How do I register a NetApp account with Tessell?
  - id: registerAzureNetAppCapacityPools
    intent: Register an Azure NetApp capacity pool
    question: How do I register Azure NetApp capacity pools that are not registered yet?
  - id: deRegisterAzureNetApp
    intent: De-register a NetApp account
    question: How do I de-register a NetApp account?
  - id: deRegisterAzureNetAppCapacityPool
    intent: De-register a capacity pool of a NetApp account
    question: How do I de-register a capacity pool of a NetApp account?
  - id: getAzureNetAppPolicy
    intent: Get the NetApp access policy for a subscription
    question: What access policy does Tessell use for a NetApp subscription?
  - id: getAzureNetApps
    intent: List registered Azure NetApp accounts
    question: Which Azure NetApp accounts are registered with Tessell?
  phrasing_ops: 11
  slug: tessell-azure-netapp-admin-controller-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The azure-netapp-service-controller API from Tessell — 1 operation(s) for azure-netapp-service-controller.
  name: Tessell Azure Netapp Service Controller API
  phrasing_intents:
  - id: getAzureNetAppsConsumerResponse
    intent: List Azure NetApp resources for DB provisioning
    question: Which Azure NetApp resources are available for provisioning database services?
  phrasing_ops: 1
  slug: tessell-azure-netapp-service-controller-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The cloud-resource API from Tessell — 3 operation(s) for cloud-resource.
  name: Tessell Cloud Resource API
  phrasing_intents:
  - id: getNetworkOutboundAccessRules
    intent: Get outbound access rules for data plane
    question: Which outbound access rules apply to my data plane vpc?
  - id: allowPrivateEndpointTenantInfra
    intent: Allow private endpoints between control and data planes
    question: How do I allow private endpoints between my control and data planes?
  - id: getDpCpCommunicationResources
    intent: Get control plane endpoint services
    question: What endpoint services does my tenant's control plane use?
  phrasing_ops: 3
  slug: tessell-cloud-resource-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Compute API from Tessell — 2 operation(s) for compute.
  name: Tessell Compute API
  phrasing_intents:
  - id: getComputeProfiles
    intent: List compute profiles
    question: Which compute profiles are available to me in a region?
  - id: getAllAvailableVcpus
    intent: List all available vCPUs
    question: How many vCPUs are available across all clouds right now?
  phrasing_ops: 2
  slug: tessell-compute-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Compute Governance API from Tessell — 3 operation(s) for compute governance.
  name: Tessell Compute Governance API
  phrasing_intents:
  - id: getAllComputeProfiles
    intent: List compute profiles
    question: Which compute profiles are available to my tenant?
  - id: updateComputeStatus
    intent: Enable or disable a compute profile
    question: How do I disable a compute profile I no longer use?
  - id: updateComputeRegions
    intent: Update the regions a compute profile covers
    question: How do I change which regions a compute profile is available in?
  phrasing_ops: 3
  slug: tessell-compute-governance-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Compute Resource API from Tessell — 13 operation(s) for compute resource.
  name: Tessell Compute Resource API
  phrasing_intents:
  - id: getDbserverComputeResources
    intent: List database server compute resources
    question: Which database server compute resources are available to me?
  - id: getDbserverComputeResource
    intent: Get a database server compute resource
    question: What are the details of one database server compute resource?
  - id: deleteDbserverComputeResource
    intent: Delete a database server compute resource
    question: How do I delete a database server compute resource?
  - id: updateDbServer
    intent: Update a database server compute resource
    question: Can I rename a database server compute resource?
  - id: getSharingEnabledDbserverComputeResources
    intent: List compute resources available for sharing
    question: Which database server compute resources can be shared with others?
  - id: enableComputeResourceSharing
    intent: Enable sharing on a database server
    question: How do I allow others to use my database server compute resource?
  - id: updateComputeResourceOwner
    intent: Change the owner of a database server
    question: Can I transfer ownership of a database server compute resource?
  - id: bulkUpdateComputeResourceOwner
    intent: Change the owner of all compute resources for a user
    question: Can I transfer ownership of every compute resource a user owns to someone else?
  phrasing_ops: 17
  slug: tessell-compute-resource-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Conversation API from Tessell — 3 operation(s) for conversation.
  name: Tessell Conversation API
  phrasing_intents:
  - id: getTicketConversationsV2
    intent: Get a ticket's conversation
    question: What has been said in the conversation on a support ticket?
  - id: postReplyV2
    intent: Reply to a ticket
    question: How do I reply to a customer on a support ticket?
  - id: postNotesV2
    intent: Add a note to a ticket
    question: Can I add internal notes to a support ticket?
  phrasing_ops: 3
  slug: tessell-conversation-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The conversationControllerDeprecated API from Tessell — 3 operation(s) for conversationcontrollerdeprecated.
  name: Tessell Conversation Controller Deprecated API
  phrasing_intents:
  - id: getTicketConversations
    intent: List a ticket's conversations
    question: What has been said in the conversation on a support ticket?
  - id: postNotes
    intent: Add a note to a ticket
    question: How do I add a reply to a support ticket?
  - id: addAttachment
    intent: Attach a file to a ticket
    question: How do I attach a file to a support ticket?
  phrasing_ops: 3
  slug: tessell-conversationcontrollerdeprecated-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Data Access Policy API from Tessell — 4 operation(s) for data access policy.
  name: Tessell Data Access Policy API
  phrasing_intents:
  - id: getDmmAvailabilityPoliciesServiceView
    intent: List access policies on an availability machine
    question: Which data access policies are attached to an availability machine?
  - id: createDmmAvailabilityPolicy
    intent: Create an access policy on an availability machine
    question: How do I attach a new data access policy to an availability machine?
  - id: getDmmAvailabilityPolicyServiceView
    intent: Get an access policy on an availability machine
    question: What are the details of one access policy on an availability machine?
  - id: deleteDmmAvailabilityPolicy
    intent: Delete an access policy from an availability machine
    question: How do I remove an access policy from an availability machine?
  - id: updateDmmAvailabilityPolicyServiceView
    intent: Update an access policy on an availability machine
    question: How do I change the name or cloud location of an availability machine policy?
  - id: getDapCatalogServiceView
    intent: View the catalog of an access policy
    question: What catalog entries does an availability machine policy cover?
  - id: manageUsersDmmAvailabilityPolicy
    intent: Add or remove users on an availability machine policy
    question: How do I grant or revoke users on an availability machine policy?
  phrasing_ops: 7
  slug: tessell-data-access-policy-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The data-pipeline API from Tessell — 14 operation(s) for data-pipeline.
  name: Tessell Data Pipeline API
  phrasing_intents:
  - id: getDataPipelines
    intent: List data pipelines
    question: Which data pipelines are running in my subscription?
  - id: createDataPipeline
    intent: Create a data pipeline
    question: How do I create a data pipeline that mirrors a database into a data warehouse?
  - id: getDataPipeline
    intent: Get a data pipeline
    question: What are the details of one data pipeline?
  - id: deleteDataPipeline
    intent: Delete a data pipeline
    question: How do I delete a data pipeline I no longer need?
  - id: startDataPipeline
    intent: Start a paused data pipeline
    question: How do I resume a data pipeline that was paused?
  - id: pauseDataPipeline
    intent: Pause a data pipeline
    question: How do I pause a running data pipeline?
  - id: getDataPipelineServiceDatabaseSchema
    intent: Get a pipeline's database service schema
    question: What does the database schema look like for one of my data pipeline's database services?
  - id: detachDbServiceFromDataPipeline
    intent: Detach a database service from a pipeline
    question: How do I detach a database service from a data pipeline?
  phrasing_ops: 16
  slug: tessell-data-pipeline-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Data Sanitization API from Tessell — 2 operation(s) for data sanitization.
  name: Tessell Data Sanitization API
  phrasing_intents:
  - id: getAmSanitizationSchedulesServiceView
    intent: List an availability machine's sanitization schedules
    question: Which data sanitization schedules are set up for an availability machine?
  - id: createAmSanitizationSchedulesServiceView
    intent: Create a sanitization schedule for an availability machine
    question: How do I schedule regular data sanitization for an availability machine?
  - id: getAmSanitizationScheduleServiceView
    intent: Get a sanitization schedule
    question: What script and schedule does one sanitization schedule use?
  - id: deleteAmSanitizationScheduleServiceView
    intent: Delete a sanitization schedule
    question: How do I stop a scheduled data sanitization on an availability machine?
  - id: updateAmSanitizationScheduleServiceView
    intent: Update a sanitization schedule
    question: Can I change the script used by an existing sanitization schedule?
  phrasing_ops: 5
  slug: tessell-data-sanitization-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Data Script API from Tessell — 8 operation(s) for data script.
  name: Tessell Data Script API
  phrasing_intents:
  - id: getScriptsServiceView
    intent: List Tessell scripts
    question: Which scripts are stored in Tessell?
  - id: createScriptServiceView
    intent: Create a script
    question: How do I create a new script to run on a database engine?
  - id: getScriptServiceView
    intent: Get a script
    question: What is the active version and description of a script?
  - id: updateScriptServiceView
    intent: Update a script
    question: Can I rename a script or change its description?
  - id: deleteScriptServiceView
    intent: Delete a script
    question: How do I delete a script I no longer need?
  - id: updateScriptMaturity
    intent: Publish or unpublish a script
    question: How do I publish a script so it can be run?
  - id: getScriptVersionsServiceView
    intent: List a script's versions
    question: What versions exist for a script?
  - id: createScriptVersionServiceView
    intent: Create a script version
    question: How do I add a new version to an existing script?
  phrasing_ops: 16
  slug: tessell-data-script-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Database API from Tessell — 6 operation(s) for database.
  name: Tessell Database API
  phrasing_intents:
  - id: createTessellServiceDatabase
    intent: Create a database in a DB service
    question: How do I create a new database inside an existing database service?
  - id: updateTessellServiceDatabase
    intent: Update a database's description
    question: How do I change the description of an existing database?
  - id: deleteTessellServiceDatabase
    intent: Delete a database from a DB service
    question: How do I delete a database from a database service?
  - id: cloneDatabaseFromBackup
    intent: Create a pluggable database from a PDB backup
    question: How do I create a new pluggable database in an existing Oracle service from a PDB-level backup?
  - id: validateDatabaseDelete
    intent: Check whether a database can be deleted
    question: Does this database have any backups that would prevent deletion?
  - id: startTessellServiceDatabase
    intent: Start a database in a DB service
    question: How do I start a stopped database in a database service?
  - id: stopTessellServiceDatabase
    intent: Stop a database in a DB service
    question: How do I stop a database that is running in a database service?
  phrasing_ops: 7
  slug: tessell-database-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The dataflix-controller API from Tessell — 5 operation(s) for dataflix-controller.
  name: Tessell Dataflix Controller API
  phrasing_intents:
  - id: getDataflixes
    intent: List accessible Dataflix
    question: Which Dataflix services can I see?
  - id: getDataflixByAmId
    intent: Get a Dataflix by Availability Machine id
    question: How do I look up a Dataflix by its Availability Machine id?
  - id: getDataflixCatalog
    intent: Get snapshots and PITR catalog for a Dataflix
    question: What snapshots and PITR points exist for a Dataflix?
  - id: getDataflixSanitizedCatalog
    intent: Get sanitized snapshots catalog for a Dataflix
    question: Can I get a sanitized snapshots catalog for a Dataflix?
  - id: getDataflixBackupsCatalog
    intent: Get native backups catalog for a Dataflix
    question: What native backups exist for a Dataflix?
  phrasing_ops: 5
  slug: tessell-dataflix-controller-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The DB Collection API from Tessell — 6 operation(s) for db collection.
  name: Tessell DB Collection API
  phrasing_intents:
  - id: getDbCollections
    intent: List a database's collections
    question: Which collections exist in a Milvus database?
  - id: createDbCollection
    intent: Create a collection in a database
    question: How do I create a new collection in a Milvus database?
  - id: getDbCollectionById
    intent: Get a database collection
    question: What are the details of one collection in a database?
  - id: updateDbCollection
    intent: Update a database collection
    question: Can I rename a collection or change its Milvus config?
  - id: deleteDbCollection
    intent: Delete a database collection
    question: How do I delete a collection from a database?
  - id: loadDbCollection
    intent: Load a collection into memory
    question: How do I load a collection into memory for faster queries?
  - id: releaseDbCollection
    intent: Release a collection from memory
    question: How do I free memory by releasing a collection?
  - id: getDbCollectionIndices
    intent: List a collection's indices
    question: What indices are built on a collection?
  phrasing_ops: 11
  slug: tessell-db-collection-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The DB Connection Pool API from Tessell — 2 operation(s) for db connection pool.
  name: Tessell DB Connection Pool API
  phrasing_intents:
  - id: getConnectionPoolsForTessellService
    intent: List connection pools for a DB service
    question: Which connection pools are configured for my database service?
  - id: createConnectionPoolForTessellService
    intent: Create a connection pool for a DB service
    question: How do I add a new connection pool to a database service?
  - id: deleteConnectionPoolForTessellService
    intent: Delete a connection pool from a DB service
    question: Can I remove a connection pool from a database service?
  - id: updateConnectionPoolForTessellService
    intent: Update a connection pool on a DB service
    question: How do I change the settings of an existing connection pool?
  phrasing_ops: 4
  slug: tessell-db-connection-pool-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The DB Profile ACLs API from Tessell — 6 operation(s) for db profile acls.
  name: Tessell DB Profile ACLs API
  phrasing_intents:
  - id: createDBParameterProfileAcls
    intent: Grant or update users' access to a parameter profile
    question: How do I grant users access to a database parameter profile?
  - id: revokeDBParameterProfileAcls
    intent: Revoke users' access to a parameter profile
    question: How do I remove specific users' access to a database parameter profile?
  - id: createDBOptionsProfileAcls
    intent: Grant or update users' access to an options profile
    question: How do I grant users access to a database options profile?
  - id: revokeDBOptionsProfileAcls
    intent: Revoke users' access to an options profile
    question: How do I take away users' access to a database options profile?
  - id: getPrivilegedUserForDBParameterProfile
    intent: List users eligible for roles on a parameter profile
    question: Which users are eligible for roles on a database parameter profile?
  - id: getPrivilegedUserForDBOptionsProfile
    intent: List users eligible for roles on an options profile
    question: Which users are eligible for roles on a database options profile?
  - id: updateOptionProfileStatus
    intent: Publish or unpublish an options profile
    question: How do I publish a database options profile?
  - id: updateParameterProfileStatus
    intent: Publish or unpublish a parameter profile
    question: How do I publish a database parameter profile?
  phrasing_ops: 8
  slug: tessell-db-profile-acls-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The DB Profile API from Tessell — 7 operation(s) for db profile.
  name: Tessell DB Profile API
  phrasing_intents:
  - id: getDatabaseOptionProfileTypes
    intent: List governance option profile types
    question: Which governance option profile types are available for my database engine?
  - id: getDatabaseOptionProfileTypesByName
    intent: Get a governance option profile type
    question: What options does a specific governance option profile type define?
  - id: createDatabaseOptionProfile
    intent: Create a governance option profile
    question: How do I create a governance option profile for a database engine?
  - id: getDatabaseOptionProfiles
    intent: List governance option profiles
    question: Which governance option profiles exist for a database engine?
  - id: getDatabaseOptionProfilesByName
    intent: Get a governance options profile
    question: Can I look up a governance options profile by name?
  - id: getDatabaseOptionProfilesForConsumption
    intent: List consumption option profiles
    question: Which option profiles can I consume for my database engine?
  - id: getDatabaseOptionProfilesConsumptionByName
    intent: Get a consumption options profile
    question: Can I retrieve a consumption options profile by name?
  - id: deleteDatabaseOptionProfile
    intent: Delete an option profile
    question: How do I delete an option profile?
  phrasing_ops: 9
  slug: tessell-db-profile-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The db-schema-controller API from Tessell — 1 operation(s) for db-schema-controller.
  name: Tessell Db Schema Controller API
  phrasing_intents:
  - id: getDBSchemaByTessellServiceId
    intent: Get a service's database schema
    question: What does the latest database schema look like for one of my services?
  phrasing_ops: 1
  slug: tessell-db-schema-controller-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The DB Service ACL API from Tessell — 2 operation(s) for db service acl.
  name: Tessell DB Service ACL API
  phrasing_intents:
  - id: updateTessellServiceAcls
    intent: Create or update database service ACLs
    question: How do I grant database access to users on a DB service?
  - id: revokeTessellServiceAcls
    intent: Revoke database service access for users
    question: How do I revoke access to a database service for specific users?
  - id: getPrivilegedUsersForTessellService
    intent: List users with privileges on a DB service
    question: Which users have privileges on a given database service?
  phrasing_ops: 3
  slug: tessell-db-service-acl-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The DB Service API from Tessell — 20 operation(s) for db service.
  name: Tessell DB Service API
  phrasing_intents:
  - id: getTessellServices
    intent: List DB services
    question: Which database services are available in my subscription?
  - id: provisionTessellService
    intent: Provision a DB service
    question: How do I create a new database service in Tessell?
  - id: getTessellService
    intent: Get a DB service
    question: What are the details of one database service?
  - id: updateTessellService
    intent: Update a DB service
    question: How do I rename a database service or change its description?
  - id: deleteTessellService
    intent: Delete a DB service
    question: How do I delete a database service?
  - id: addTessellServiceInstances
    intent: Add instances to a DB service
    question: How do I add new instances to an existing database service?
  - id: deleteTessellServiceInstances
    intent: Delete instances from a DB service
    question: How do I remove instances from a database service?
  - id: startTessellService
    intent: Start a stopped DB service
    question: How do I start a database service that is stopped?
  phrasing_ops: 26
  slug: tessell-db-service-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The DB Service Benchmark API from Tessell — 4 operation(s) for db service benchmark.
  name: Tessell DB Service Benchmark API
  phrasing_intents:
  - id: getBenchmarkCatalog
    intent: List supported benchmarks
    question: Which benchmark types are supported for my tenant?
  - id: getBenchmarkCatalogEntryById
    intent: Get a benchmark catalog entry
    question: What does a specific benchmark catalog entry define?
  - id: getBenchmarks
    intent: List current benchmarks
    question: What benchmarks have been submitted for a service?
  - id: createBenchmark
    intent: Submit a benchmark
    question: How do I submit a benchmark result for a service?
  - id: getBenchmarkById
    intent: Get a benchmark
    question: What are the results of a specific benchmark?
  phrasing_ops: 5
  slug: tessell-db-service-benchmark-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The DB Service Instance API from Tessell — 4 operation(s) for db service instance.
  name: Tessell DB Service Instance API
  phrasing_intents:
  - id: getTessellServiceInstances
    intent: List database service instances
    question: Which database service instances are available for my service?
  - id: createPrivateLinkForInstance
    intent: Create a private link to a DB service instance
    question: How do I privately connect a customer app to my database service instance?
  - id: updatePrivateLinkForInstance
    intent: Update a private link on a service instance
    question: Can I change the endpoint of a private link on a service instance?
  - id: deletePrivateLinkForInstance
    intent: Delete a private link from a service instance
    question: How do I remove a private link from a database service instance?
  - id: getTessellServiceInstance
    intent: Get a database service instance
    question: What are the details of one database service instance?
  phrasing_ops: 5
  slug: tessell-db-service-instance-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The DB Service Schedule API from Tessell — 6 operation(s) for db service schedule.
  name: Tessell DB Service Schedule API
  phrasing_intents:
  - id: createServiceDeletionSchedule
    intent: Schedule a DB service for deletion
    question: How do I schedule a database service for deletion?
  - id: updateServiceDeletionSchedule
    intent: Change a DB service's deletion schedule
    question: Can I reschedule when a DB service is deleted?
  - id: getServiceDeletionSchedule
    intent: Get a DB service's deletion schedule
    question: When is a DB service scheduled to be deleted?
  - id: deleteServiceDeletionSchedule
    intent: Cancel a DB service's deletion schedule
    question: How do I stop a DB service from being deleted?
  - id: getServiceSchedules
    intent: List all schedules on a DB service
    question: What automated schedules are set on a DB service?
  - id: createServiceStartStopSchedule
    intent: Create a DB service start/stop schedule
    question: How do I make a database service start and stop on a schedule?
  - id: getServiceStartStopSchedules
    intent: List a DB service's start/stop schedules
    question: Which days does a DB service start and stop automatically?
  - id: updateStartStopScheduleStatus
    intent: Pause or resume a DB service start/stop schedule
    question: Can I pause a DB service's start/stop schedule?
  phrasing_ops: 14
  slug: tessell-db-service-schedule-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The EncryptionKeysAdminView API from Tessell — 3 operation(s) for encryptionkeysadminview.
  name: Tessell EncryptionKeysAdminView API
  phrasing_intents:
  - id: validateEncryptionKeyPermissions
    intent: Validate permissions for an encryption key
    question: Can I check who has access to an encryption key in my tenant?
  - id: getEncryptionKeyPolicy
    intent: Get the encryption key policy
    question: What key policy governs encryption keys in a region?
  - id: getEncryptionKeysToRegister
    intent: List BYOA encryption keys waiting to register
    question: Which customer-managed encryption keys in my BYOA subscription are ready to register?
  - id: registerEncryptionKeyV2
    intent: Register a BYOA encryption key
    question: How do I register a customer-managed encryption key in Tessell?
  phrasing_ops: 4
  slug: tessell-encryptionkeysadminview-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Event API from Tessell — 3 operation(s) for event.
  name: Tessell Event API
  phrasing_intents:
  - id: getEvents
    intent: List events for the current user
    question: What events have happened on my account recently?
  - id: suppressEvent
    intent: Suppress an event type
    question: How do I stop alerts of a certain type from showing up?
  - id: unsuppressEvent
    intent: Unsuppress a previously suppressed event
    question: How do I bring back events I previously suppressed?
  phrasing_ops: 3
  slug: tessell-event-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The exadata-infrastructure API from Tessell — 10 operation(s) for exadata-infrastructure.
  name: Tessell Exadata Infrastructure API
  phrasing_intents:
  - id: discoverExadataInfrastructures
    intent: Discover Exadata infrastructures in a region
    question: Which Exadata infrastructures are discovered in my subscription?
  - id: discoverExadataVMClusters
    intent: Discover VM clusters in an Exadata infrastructure
    question: Which VM clusters are discovered in an Exadata infrastructure?
  - id: getExadataInfrastructures
    intent: List Exadata infrastructures
    question: What Exadata infrastructures exist in my subscription?
  - id: getExadataInfrastructureById
    intent: Get an Exadata infrastructure
    question: What details are stored for one Exadata infrastructure?
  - id: deregisterExadataInfrastructure
    intent: Deregister an Exadata infrastructure
    question: How do I remove an Exadata infrastructure from discovery?
  - id: getExadataVmClusters
    intent: List VM clusters in an Exadata infrastructure
    question: Which VM clusters belong to an Exadata infrastructure?
  - id: getExadataVmClusterById
    intent: Get a VM cluster in an Exadata infrastructure
    question: What are the details of one VM cluster in an Exadata infrastructure?
  - id: deregisterExadataVmCluster
    intent: Deregister a VM cluster from an Exadata infrastructure
    question: How do I remove a VM cluster from an Exadata infrastructure?
  phrasing_ops: 12
  slug: tessell-exadata-infrastructure-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The fsx-netapp-admin-controller API from Tessell — 13 operation(s) for fsx-netapp-admin-controller.
  name: Tessell Fsx Netapp Admin Controller API
  phrasing_intents:
  - id: getFsxNetApps
    intent: List registered FSx NetApp file systems
    question: Which FSx NetApp file systems are registered with Tessell?
  - id: getFsxNetAppPolicy
    intent: Get the policy for AWS access to FSx NetApp
    question: What policy does Tessell use to enable access to my FSx NetApp from AWS?
  - id: getFsxNetApp
    intent: Get an FSx NetApp file system
    question: How do I look up one registered FSx NetApp file system?
  - id: updateFsxNetAppCredentials
    intent: Update credentials of an FSx NetApp file system
    question: How do I rotate the password on an FSx NetApp file system?
  - id: syncFsxNetApp
    intent: Sync an FSx NetApp file system with the cloud
    question: How do I refresh the cloud details of a registered FSx NetApp file system?
  - id: discoverFsxNetApps
    intent: Discover FSx NetApp file systems in a region
    question: How do I discover FSx NetApp file systems in a cloud region?
  - id: registerFsxNetApp
    intent: Register an FSx NetApp file system
    question: How do I register an FSx NetApp file system with Tessell?
  - id: deRegisterFsxNetApp
    intent: De-register an FSx NetApp file system
    question: How do I de-register an FSx NetApp file system?
  phrasing_ops: 13
  slug: tessell-fsx-netapp-admin-controller-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The fsx-netapp-service-controller API from Tessell — 1 operation(s) for fsx-netapp-service-controller.
  name: Tessell Fsx Netapp Service Controller API
  phrasing_intents:
  - id: getFsxNetAppsConsumerResponse
    intent: List FSx NetApp file systems for DB provisioning
    question: Which FSx for NetApp file systems can I use to provision database services in Tessell?
  phrasing_ops: 1
  slug: tessell-fsx-netapp-service-controller-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Genie API from Tessell — 7 operation(s) for genie.
  name: Tessell Genie API
  phrasing_intents:
  - id: enableGenie
    intent: Enable Genie for a database system
    question: How do I turn on Genie for a specific database system?
  - id: disableGenie
    intent: Disable Genie for a database system
    question: How do I turn off Genie for a database system?
  - id: getAllRequests
    intent: List Genie access requests
    question: Which Genie access requests have been made?
  - id: requestAccess
    intent: Request Genie access to VMs
    question: How do I request Genie access to a database's VMs?
  - id: getGenieConfigExternal
    intent: Get a tenant's Genie config
    question: What Genie configuration does my tenant have?
  - id: extendCurrentGenieRequest
    intent: Extend a Genie request's expiry
    question: Can I extend the expiry of an existing Genie request?
  - id: checkRequestStatus
    intent: Check a Genie request's status
    question: Is my Genie request approved yet?
  - id: downloadGenieConnectionDetails
    intent: Download Genie connection details
    question: How do I get the connection details to reach a database's VMs?
  phrasing_ops: 8
  slug: tessell-genie-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Identity Providers API from Tessell — 3 operation(s) for identity providers.
  name: Tessell Identity Providers API
  phrasing_intents:
  - id: createIdpConfiguration
    intent: Integrate a single sign-on identity provider
    question: How do I set up SSO with an identity provider?
  - id: getConfiguredIdps
    intent: List configured identity providers
    question: Which identity providers are integrated for single sign-on?
  - id: updateIdpConfiguration
    intent: Update an identity provider integration
    question: How do I change the certificate on an existing IdP integration?
  - id: deleteIdpConfiguration
    intent: Delete an identity provider integration
    question: How do I remove an identity provider from single sign-on?
  phrasing_ops: 4
  slug: tessell-identity-providers-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The infra-deployment API from Tessell — 1 operation(s) for infra-deployment.
  name: Tessell Infra Deployment API
  phrasing_intents:
  - id: getRegions
    intent: List regions available for deployment
    question: Which regions can I deploy my infrastructure into?
  phrasing_ops: 1
  slug: tessell-infra-deployment-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Integration Governance API from Tessell — 9 operation(s) for integration governance.
  name: Tessell Integration Governance API
  phrasing_intents:
  - id: getIntegrationTypes
    intent: List supported integration types
    question: Which integration types can I use for my integrations?
  - id: getIntegrationTypeById
    intent: Get an integration type
    question: What are the details of a specific integration type?
  - id: getIntegrationsConsumerView
    intent: List active integrations (consumer view)
    question: Which integrations are active from my tenant's perspective?
  - id: getIntegrationByIdConsumerView
    intent: Get an active integration (consumer view)
    question: Can I look up one integration by id from the consumer view?
  - id: createIntegration
    intent: Create an integration
    question: How do I create a new integration for my tenant?
  - id: getIntegrations
    intent: List active integrations
    question: Which integrations are currently active?
  - id: getIntegrationById
    intent: Get an integration (governance view)
    question: Can I look up an integration by id in the governance view?
  - id: deleteIntegration
    intent: Delete an integration
    question: How do I delete an integration?
  phrasing_ops: 12
  slug: tessell-integration-governance-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The License Governance API from Tessell — 2 operation(s) for license governance.
  name: Tessell License Governance API
  phrasing_intents:
  - id: getLicensesFromDirectory
    intent: List licenses in the governance directory
    question: Which licenses are registered in the governance directory?
  - id: registerLicenseToDirectory
    intent: Register a license into the governance directory
    question: How do I add a new license to the governance directory?
  - id: deleteLicenseFromDirectory
    intent: Delete a license from the governance directory
    question: How do I remove a license from the governance directory?
  phrasing_ops: 3
  slug: tessell-license-governance-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Logs API from Tessell — 11 operation(s) for logs.
  name: Tessell Logs API
  phrasing_intents:
  - id: getLogsOnDB
    intent: Download database logs for a time range
    question: How do I download the database logs for a service instance between two timestamps?
  - id: streamDBLogs
    intent: Stream database logs in real time
    question: Can I stream database logs live instead of downloading a file?
  - id: getLogsForTask
    intent: Get logs for a task
    question: Where do I find the logs for a specific task?
  - id: getLogsForWorkflow
    intent: Download logs for a workflow
    question: How do I download all the logs for a workflow?
  - id: getDBLogFiles
    intent: List log files on a database
    question: Which log files are available for a database?
  - id: getDBLogFilesOps
    intent: List database log files
    question: Which database log files are available for my entity?
  - id: createLogGroup
    intent: Create a log group
    question: How do I create a new CloudWatch log group for my service?
  - id: downloadScriptLogs
    intent: Download script execution logs
    question: Where are the logs for a script that ran on a compute resource?
  phrasing_ops: 11
  slug: tessell-logs-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The maintenance-window API from Tessell — 3 operation(s) for maintenance-window.
  name: Tessell Maintenance Window API
  phrasing_intents:
  - id: getMaintenanceWindowsForService
    intent: List a service's maintenance windows
    question: What maintenance windows are scheduled for my service?
  - id: updateMaintenanceWindowForService
    intent: Set a service's maintenance window cadence
    question: How do I change when a service's maintenance window runs?
  - id: getMaintenanceWindowById
    intent: Get a maintenance window
    question: What are the details of a specific maintenance window?
  - id: updateMaintenanceWindow
    intent: Change a maintenance window's status or trigger time
    question: Can I pause or resume a maintenance window?
  - id: triggerMaintenanceWindow
    intent: Trigger a maintenance window now
    question: Can I force a maintenance window to run immediately?
  - id: applyMaintenanceWindowTasks
    intent: Add a task to a maintenance window
    question: How do I add a task to a maintenance window?
  - id: cancelMaintenanceWindowTask
    intent: Remove tasks from a maintenance window
    question: How do I remove tasks from a maintenance window?
  phrasing_ops: 7
  slug: tessell-maintenance-window-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Metering API from Tessell — 8 operation(s) for metering.
  name: Tessell Metering API
  phrasing_intents:
  - id: getMeteringData
    intent: Get usage and cost meters
    question: How much have my compute resources cost this month?
  - id: generateBill
    intent: Generate a bill
    question: How do I bill a customer for a period of usage?
  - id: getBills
    intent: List bills
    question: What bills have been issued for my tenant?
  - id: getRates
    intent: Get billing rates
    question: What are the rates for compute and storage?
  - id: getCredits
    intent: List credits
    question: What credits have been given to my tenant?
  - id: getCredit
    intent: Get a credit
    question: How do I look up one credit by its ID?
  - id: getBillingSummary
    intent: Get a billing summary
    question: What is my total spend and credit summary?
  - id: getBillingProfile
    intent: Get the billing profile
    question: Where are my billing address and payment details?
  phrasing_ops: 10
  slug: tessell-metering-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Monitoring API from Tessell — 12 operation(s) for monitoring.
  name: Tessell Monitoring API
  phrasing_intents:
  - id: getAvgDbLoad
    intent: Get average database load over a time range
    question: What is the average load on my database over the last hour?
  - id: getTopDimensions
    intent: Get top dimensions for a performance metric
    question: Which dimensions contribute most to a performance metric on my database instance?
  - id: getExtendedPerfMetrics
    intent: Get extended performance insights for a metric value
    question: What extended performance insights exist for a metric value that hit a threshold?
  - id: getTopProcesses
    intent: List top processes on a compute resource
    question: Which processes are using the most CPU on my compute resource?
  - id: getMonitoringMetrics
    intent: Get monitoring metrics for an entity
    question: What CPU and memory metrics are available for my database engine?
  - id: getComputeResourcesMonitoringSummary
    intent: Summarize monitoring for compute resources
    question: How are my compute resources performing overall?
  - id: getMonitoringFeature
    intent: Get a monitoring feature on a service
    question: Is a particular monitoring feature enabled on my service?
  - id: patchMonitoringFeature
    intent: Enable or disable a monitoring feature on a service
    question: Can I turn on a monitoring feature for a service?
  phrasing_ops: 14
  slug: tessell-monitoring-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Notification API from Tessell — 4 operation(s) for notification.
  name: Tessell Notification API
  phrasing_intents:
  - id: getNotificationsCount
    intent: Count active notifications
    question: How many active notifications do I have right now?
  - id: batchAcknowledgeNotification
    intent: Acknowledge notifications
    question: How do I acknowledge several notifications at once?
  - id: getNotificationSummary
    intent: Summarize notifications
    question: What is the latest summary of my notifications?
  - id: getNotifications
    intent: List notifications
    question: What notifications have I received?
  phrasing_ops: 4
  slug: tessell-notification-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Parameter Profile API from Tessell — 10 operation(s) for parameter profile.
  name: Tessell Parameter Profile API
  phrasing_intents:
  - id: getFactoryParameterProfiles
    intent: List supported parameter profiles for all engines
    question: Which parameter profiles are supported across every database engine?
  - id: createDatabaseParameterProfile
    intent: Create a parameter profile for a database engine
    question: How do I create a parameter profile for a specific database engine and version?
  - id: getDatabaseParameterProfiles
    intent: List parameter profiles for a database engine
    question: What parameter profiles exist for a given database engine and version?
  - id: getDatabaseParameterProfileById
    intent: Get a parameter profile by id
    question: How do I view one parameter profile's settings by its id?
  - id: deleteDatabaseParameterProfile
    intent: Delete a parameter profile
    question: How do I delete a parameter profile?
  - id: updateDatabaseParameterProfile
    intent: Update a parameter profile
    question: How do I change the parameters of an existing parameter profile?
  - id: compareDatabaseParameterConfigs
    intent: Compare two parameter profiles
    question: How do I compare two parameter profiles to see their differences?
  - id: copyDatabaseParameterConfigs
    intent: Copy parameters between parameter profiles
    question: How do I copy the parameters from one parameter profile to others?
  phrasing_ops: 13
  slug: tessell-parameter-profile-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Password Policy API from Tessell — 1 operation(s) for password policy.
  name: Tessell Password Policy API
  phrasing_intents:
  - id: updatePasswordPolicy
    intent: Update the tenant's password policy
    question: How do I require passwords to be at least 12 characters long?
  - id: getPasswordPolicyByID
    intent: Get the tenant's password policy
    question: What is the current password policy for my tenant?
  phrasing_ops: 2
  slug: tessell-password-policy-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Payment API from Tessell — 5 operation(s) for payment.
  name: Tessell Payment API
  phrasing_intents:
  - id: getInvoices
    intent: List invoices
    question: What invoices have I been billed for?
  - id: getInvoice
    intent: Get an invoice
    question: How do I read one invoice by its id?
  - id: createPaymentOptionRequest
    intent: Request a payment option update
    question: Can I ask to change the payment option on file for a tenant?
  - id: updatePaymentOption
    intent: Update the stored payment option
    question: Can I store a new card as the default payment option?
  - id: cancelPaymentOptionRequest
    intent: Cancel a pending payment option change
    question: How do I cancel a payment option change I requested but haven't applied yet?
  - id: getDefaultPaymentOption
    intent: Get the default payment option
    question: Which credit card is currently set as the default payment option?
  phrasing_ops: 6
  slug: tessell-payment-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Personas API from Tessell — 3 operation(s) for personas.
  name: Tessell Personas API
  phrasing_intents:
  - id: getPersonas
    intent: List personas in a tenant
    question: Which personas exist in my tenant?
  - id: createPersona
    intent: Create a persona with apps
    question: How do I create a persona that can access certain applications?
  - id: getUpgradablePersonas
    intent: List personas that can be upgraded
    question: Which personas are eligible for an upgrade?
  - id: deletePersona
    intent: Delete a persona
    question: How do I remove a persona from a tenant?
  - id: updatePersona
    intent: Update a persona's apps
    question: How do I change which applications a persona has access to?
  phrasing_ops: 5
  slug: tessell-personas-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Privileges API from Tessell — 2 operation(s) for privileges.
  name: Tessell Privileges API
  phrasing_intents:
  - id: createPrivilege
    intent: Create a privilege
    question: How do I create a new privilege for my IAM system?
  - id: deletePrivilege
    intent: Delete a privilege
    question: How do I delete a privilege by name?
  - id: updatePrivilege
    intent: Update a privilege
    question: How do I rename an existing privilege?
  phrasing_ops: 3
  slug: tessell-privileges-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Roles API from Tessell — 1 operation(s) for roles.
  name: Tessell Roles API
  phrasing_intents:
  - id: getRoles
    intent: List IAM roles
    question: What roles exist in the IAM system?
  phrasing_ops: 1
  slug: tessell-roles-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The rpo-policy API from Tessell — 6 operation(s) for rpo-policy.
  name: Tessell Rpo Policy API
  phrasing_intents:
  - id: getRpoPoliciesConsumptionView
    intent: List consumption RPO policies
    question: Which retention point policies are used for consumption availability machines?
  - id: getRpoPolicyConsumptionView
    intent: Get a consumption RPO policy
    question: What is configured on one consumption RPO policy?
  - id: getRpoPolicies
    intent: List custom RPO policies
    question: What custom RPO policies have been configured?
  - id: createRpoPolicy
    intent: Create a custom RPO policy
    question: How do I create a custom RPO policy with a retention schedule?
  - id: getRpoPolicy
    intent: Get a custom RPO policy
    question: What settings does a custom RPO policy have?
  - id: updateRpoPolicy
    intent: Update a custom RPO policy
    question: Can I change the retention schedule of an existing custom RPO policy?
  - id: deleteRpoPolicy
    intent: Delete a custom RPO policy
    question: How do I delete a custom RPO policy?
  - id: updateRpoPolicyMaturityStatus
    intent: Publish or unpublish a custom RPO policy
    question: How do I publish a custom RPO policy so it can be used?
  phrasing_ops: 9
  slug: tessell-rpo-policy-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Sample Dataset API from Tessell — 3 operation(s) for sample dataset.
  name: Tessell Sample Dataset API
  phrasing_intents:
  - id: getSampleDatasetSuggestions
    intent: Suggest sample datasets for a DB Service
    question: Which sample datasets can I load into my database service?
  - id: updateSampleDatasetSuggestion
    intent: Turn sample data suggestions on or off
    question: Can I hide the sample data loading suggestion popup?
  - id: getSampleDatasetLoadingInfo
    intent: Check existing sample datasets in a DB Service
    question: Which sample datasets are already loaded in my database service?
  - id: loadSampleDatasetRequest
    intent: Request to load a sample dataset
    question: How do I load a sample dataset into my database service?
  phrasing_ops: 4
  slug: tessell-sample-dataset-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The security-profiles-acls API from Tessell — 2 operation(s) for security-profiles-acls.
  name: Tessell Security Profiles Acls API
  phrasing_intents:
  - id: updateSecurityProfileAcls
    intent: Set a security profile's ACLs
    question: How do I grant privileged access to users on a security profile?
  - id: revokeSecurityProfileAcls
    intent: Revoke a security profile's ACLs
    question: How do I remove all privileged users from a security profile?
  - id: getPrivilegedUsersForSecurityProfile
    intent: List eligible users for a security profile
    question: Which users are eligible for a security profile?
  phrasing_ops: 3
  slug: tessell-security-profiles-acls-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The security-profiles API from Tessell — 9 operation(s) for security-profiles.
  name: Tessell Security Profiles API
  phrasing_intents:
  - id: createSecurityProfile
    intent: Create a security profile
    question: How do I create a security profile for a cloud subscription?
  - id: getSecurityProfiles
    intent: List security profiles
    question: Which security profiles exist in my account?
  - id: updateSecurityProfileInfo
    intent: Update a security profile's metadata
    question: Can I rename a security profile or change its description?
  - id: deleteSecurityProfile
    intent: Delete a security profile
    question: How do I delete a security profile?
  - id: getSecurityProfileById
    intent: Get a security profile
    question: What rules and status does a security profile have?
  - id: updateSecurityProfileStatus
    intent: Activate or deactivate a security profile
    question: How do I turn a security profile on or off?
  - id: getSecurityProfileUsages
    intent: List servers and databases using a profile
    question: Which servers and databases are using a given security profile?
  - id: isSecurityProfileDeletable
    intent: Check if a security profile can be deleted
    question: Is a security profile currently in use and therefore undeletable?
  phrasing_ops: 13
  slug: tessell-security-profiles-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Service Plan API from Tessell — 1 operation(s) for service plan.
  name: Tessell Service Plan API
  phrasing_intents:
  - id: getServicePlans
    intent: List service plans
    question: What service plans are available to my account?
  phrasing_ops: 1
  slug: tessell-service-plan-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The service-refresh-controller API from Tessell — 4 operation(s) for service-refresh-controller.
  name: Tessell Service Refresh Controller API
  phrasing_intents:
  - id: refreshService
    intent: Refresh a service from a snapshot or PITR
    question: How do I refresh a service from its parent availability machine's snapshot?
  - id: getRefreshSchedules
    intent: List a service's refresh schedules
    question: What refresh schedules are set up for a service?
  - id: createRefreshSchedule
    intent: Schedule a refresh for a service
    question: How do I schedule a regular refresh for a service?
  - id: updateRefreshSchedule
    intent: Update a service refresh schedule
    question: How do I change the schedule or mode of an existing refresh schedule?
  - id: deleteRefreshSchedule
    intent: Delete a service refresh schedule
    question: How do I remove a refresh schedule from a service?
  - id: updateRefreshScheduleStatus
    intent: Pause or resume a service refresh schedule
    question: How do I pause a refresh schedule without deleting it?
  phrasing_ops: 6
  slug: tessell-service-refresh-controller-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The SLA Policy API from Tessell — 3 operation(s) for sla policy.
  name: Tessell SLA Policy API
  phrasing_intents:
  - id: getAmRpoPolicy
    intent: Get the service-level RPO policy (deprecated)
    question: Is there still a deprecated endpoint that returns only the service-level RPO policy for an Availability Machine?
  - id: updateAmRpoPolicy
    intent: Update an Availability Machine's RPO policy
    question: How do I change the RPO policy for an Availability Machine?
  - id: getAmRpoPolicies
    intent: Get all RPO policies for an Availability Machine
    question: What service-level and database-level RPO policies does an Availability Machine have?
  - id: getDatabaseRpoPolicy
    intent: Get an Oracle PDB's RPO policy
    question: What RPO policy is set on a specific Oracle PDB within an Availability Machine?
  - id: createOrUpdateDatabaseRpoPolicy
    intent: Set a database's automated backup schedule
    question: How do I configure automated backups and retention for a single Oracle PDB?
  - id: deleteDatabaseRpoPolicy
    intent: Delete a database's RPO policy
    question: How do I stop automatic backups for one Oracle PDB?
  phrasing_ops: 6
  slug: tessell-sla-policy-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Snapshot and Backup API from Tessell — 8 operation(s) for snapshot and backup.
  name: Tessell Snapshot and Backup API
  phrasing_intents:
  - id: getDatabaseSnapshots
    intent: List snapshots of an Availability Machine
    question: What snapshots exist for my Availability Machine?
  - id: createDatabaseSnapshotRequest
    intent: Capture a snapshot of an Availability Machine
    question: How do I take a snapshot of my Availability Machine?
  - id: getDatabaseSnapshot
    intent: Get an Availability Machine snapshot
    question: What are the details of one snapshot on my Availability Machine?
  - id: deleteDatabaseSnapshotRequest
    intent: Delete an Availability Machine snapshot
    question: How do I delete a snapshot from my Availability Machine?
  - id: createDownloadUrlRequest
    intent: Create a download link for a backup
    question: How do I get a download link for an Availability Machine backup?
  - id: getBackupRestoreInfo
    intent: Get restore or clone info for a backup
    question: How do I restore an Availability Machine from a backup?
  - id: getDatabaseBackups
    intent: List backups of an Availability Machine
    question: What backups are available for my Availability Machine?
  - id: createBackupRequest
    intent: Create a backup from a snapshot
    question: How do I create a backup from a snapshot?
  phrasing_ops: 14
  slug: tessell-snapshot-and-backup-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Software Library API from Tessell — 2 operation(s) for software library.
  name: Tessell Software Library API
  phrasing_intents:
  - id: getSoftwareImages
    intent: List software images in the library
    question: Which software images are available in the software library?
  - id: getSoftwareImageByName
    intent: Get a software image by name
    question: How do I look up a software image by name?
  phrasing_ops: 2
  slug: tessell-software-library-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Software Library Governance API from Tessell — 6 operation(s) for software library governance.
  name: Tessell Software Library Governance API
  phrasing_intents:
  - id: disableSoftwareImages
    intent: Disable software images
    question: How do I disable a set of software images in my tenant?
  - id: enableSoftwareImages
    intent: Enable software images
    question: How do I re-enable software images I disabled?
  - id: restrictSoftwareImagesInRegions
    intent: Restrict software images to regions
    question: How do I limit which regions software images can be used in?
  - id: restrictAccessToSoftwareImages
    intent: Restrict software image access to personas
    question: How do I limit who can use certain software images?
  - id: getAllSoftwareImages
    intent: List software images including disabled ones
    question: Which software images are available in my tenant, including disabled ones?
  - id: getPatchableImageVersions
    intent: Get patchable versions of a software image
    question: What patchable versions exist for a given software image?
  phrasing_ops: 6
  slug: tessell-software-library-governance-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The SSO API from Tessell — 1 operation(s) for sso.
  name: Tessell SSO API
  phrasing_intents:
  - id: getSsoConfiguration
    intent: Get the SSO configuration for a tenant
    question: What SSO settings does my tenant use for single sign-on?
  phrasing_ops: 1
  slug: tessell-sso-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Subscription API from Tessell — 22 operation(s) for subscription.
  name: Tessell Subscription API
  phrasing_intents:
  - id: getUserViewSubscriptions
    intent: List my Tessell subscriptions
    question: Which Tessell subscriptions do I have access to?
  - id: createSubscription
    intent: Create a Tessell subscription
    question: How do I create a new Tessell subscription?
  - id: getAdminViewSubscriptions
    intent: List all Tessell subscriptions (admin)
    question: As an admin, how do I see every Tessell subscription?
  - id: getSubscriptionName
    intent: Get a Tessell subscription
    question: What are the details of one Tessell subscription?
  - id: updateSubscription
    intent: Rename a Tessell subscription
    question: Can I rename an existing Tessell subscription?
  - id: deleteSubscription
    intent: Delete a Tessell subscription
    question: How do I delete a Tessell subscription?
  - id: actionOnSubscription
    intent: Enable or disable a Tessell subscription
    question: How do I disable a Tessell subscription?
  - id: addCloudTypeToSubscription
    intent: Add a cloud type to a new subscription
    question: How do I add AWS or Azure to a brand-new Tessell subscription?
  phrasing_ops: 26
  slug: tessell-subscription-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Tessell App API from Tessell — 1 operation(s) for tessell app.
  name: Tessell App API
  phrasing_intents:
  - id: getApps
    intent: List Tessell apps
    question: Which Tessell apps are available to my tenant?
  phrasing_ops: 1
  slug: tessell-tessell-app-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The tessell-cloud-controller API from Tessell — 1 operation(s) for tessell-cloud-controller.
  name: Tessell-cloud-controller API
  phrasing_intents:
  - id: getClouds
    intent: List enabled clouds
    question: Which clouds are enabled in Tessell?
  - id: addCloud
    intent: Add a cloud
    question: How do I add a new cloud to Tessell?
  phrasing_ops: 2
  slug: tessell-tessell-cloud-controller-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The tessell-compute-resource-acl-controller API from Tessell — 4 operation(s) for tessell-compute-resource-acl-controller.
  name: Tessell-compute-resource-acl-controller API
  phrasing_intents:
  - id: updateDbServerAcls
    intent: Share a DB server with users
    question: How do I grant database access to a set of users?
  - id: revokeDbServerAcls
    intent: Revoke access to a DB server
    question: How do I remove specific users' access to a DB server?
  - id: getPrivilegedUsersForDbServer
    intent: List users eligible to access a DB server
    question: Which users are eligible to access a particular DB server?
  - id: listEligibleUsersForDbServers
    intent: List users eligible across DB servers
    question: Who can access a batch of DB servers, filtered by role?
  - id: updateDbServersAcls
    intent: Share many DB servers with users
    question: How do I share several DB servers with a set of users in one call?
  phrasing_ops: 5
  slug: tessell-tessell-compute-resource-acl-controller-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The tessell-database-security-config API from Tessell — 2 operation(s) for tessell-database-security-config.
  name: Tessell-database-security-config API
  phrasing_intents:
  - id: updateDbServerSecurityConfiguration
    intent: Set security config for a DB server
    question: How do I apply a security profile to a database server?
  - id: updateDBServiceSecurityConfiguration
    intent: Update security config for DB service instances
    question: How do I change the security settings across all instances of a DB service?
  phrasing_ops: 2
  slug: tessell-tessell-database-security-config-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The tessell-maintenance-center-controller API from Tessell — 14 operation(s) for tessell-maintenance-center-controller.
  name: Tessell-maintenance-center-controller API
  phrasing_intents:
  - id: getServiceMaintenanceDetails
    intent: List maintenance windows for services
    question: Which services are currently in maintenance?
  - id: startMaintenanceWindows
    intent: Start maintenance on services or servers
    question: How do I start maintenance on a group of services or servers at once?
  - id: scheduleServiceMaintenanceWindows
    intent: Schedule maintenance for services
    question: How do I schedule recurring maintenance for a set of services?
  - id: updateServiceMaintenanceWindows
    intent: Edit scheduled maintenance for services
    question: How do I change the schedule of maintenance windows already set for services?
  - id: getServerMaintenanceDetails
    intent: List maintenance windows for servers
    question: Which servers are currently in maintenance?
  - id: scheduleServerMaintenanceWindows
    intent: Schedule maintenance for servers
    question: How do I schedule recurring maintenance for a set of servers?
  - id: updateServerMaintenanceWindows
    intent: Edit scheduled maintenance for servers
    question: How do I change the schedule of maintenance windows already set for servers?
  - id: deleteServiceMaintenanceWindow
    intent: Delete a service maintenance window
    question: How do I remove a maintenance window from a service?
  phrasing_ops: 16
  slug: tessell-tessell-maintenance-center-controller-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The tessell-notification-channel-controller API from Tessell — 2 operation(s) for tessell-notification-channel-controller.
  name: Tessell-notification-channel-controller API
  phrasing_intents:
  - id: createNotificationChannel
    intent: Create a notification channel
    question: How do I add a new email or webhook notification channel?
  - id: getNotificationChannels
    intent: List notification channels
    question: Which notification channels are configured for my tenant?
  - id: getNotificationChannelById
    intent: Get a notification channel
    question: How do I look up one notification channel by ID?
  - id: deleteNotificationChannel
    intent: Delete a notification channel
    question: How do I remove a notification channel?
  - id: updateNotificationChannel
    intent: Update a notification channel
    question: How do I rename an existing notification channel?
  phrasing_ops: 5
  slug: tessell-tessell-notification-channel-controller-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The tessell-notification-profile-controller API from Tessell — 4 operation(s) for tessell-notification-profile-controller.
  name: Tessell-notification-profile-controller API
  phrasing_intents:
  - id: createNotificationProfile
    intent: Create a notification profile
    question: How do I create a notification profile that sends alerts to a destination?
  - id: getNotificationProfiles
    intent: List notification profiles
    question: Which notification profiles exist for my tenant?
  - id: getNotificationProfileById
    intent: Get a notification profile
    question: What destinations and source types does a notification profile have?
  - id: updateNotificationProfileInfoById
    intent: Rename or redescribe a notification profile
    question: Can I rename a notification profile?
  - id: deleteNotificationProfile
    intent: Delete a notification profile
    question: How do I delete a notification profile?
  - id: addNotificationProfileDestinations
    intent: Add destinations to a notification profile
    question: How do I add a new destination to an existing notification profile?
  - id: updateNotificationProfileDestinations
    intent: Replace a notification profile's destinations
    question: How do I replace all the destinations on a notification profile?
  - id: deleteNotificationProfileDestination
    intent: Remove a destination from a notification profile
    question: How do I remove one destination from a notification profile?
  phrasing_ops: 8
  slug: tessell-tessell-notification-profile-controller-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The tessell-service-option-profile API from Tessell — 2 operation(s) for tessell-service-option-profile.
  name: Tessell-service-option-profile API
  phrasing_intents:
  - id: updateDBServiceOptionProfiles
    intent: Update a service's option profiles
    question: How do I change the option profiles on a service?
  - id: getOptionProfileStatus
    intent: Check a service's option profile status
    question: Is the option profile on my service ready?
  phrasing_ops: 2
  slug: tessell-tessell-service-option-profile-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The tessell-service-precheck-controller API from Tessell — 6 operation(s) for tessell-service-precheck-controller.
  name: Tessell-service-precheck-controller API
  phrasing_intents:
  - id: runPrechecksForProvision
    intent: Run prechecks before provisioning a DB service
    question: Can I validate a new database service for provisioning before I create it?
  - id: getPrecheckStatus
    intent: Check a DB service precheck
    question: Has my DB service precheck finished yet?
  - id: getPrecheckReport
    intent: Get a DB service precheck report
    question: What did each check in my DB service precheck find?
  - id: runPrechecksForServiceInstances
    intent: Run prechecks before adding instances to a DB service
    question: Can I validate adding new instances to an existing DB service?
  - id: runPrechecksForResize
    intent: Run prechecks before resizing a DB service
    question: Can I validate a resize of an existing DB service before I apply it?
  - id: runPrechecksForClone
    intent: Run prechecks before cloning a DB service
    question: Will cloning a DB service to an availability machine pass cloud validation first?
  phrasing_ops: 6
  slug: tessell-tessell-service-precheck-controller-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The tessellGatewayServiceController API from Tessell — 1 operation(s) for tessellgatewayservicecontroller.
  name: Tessell Tessell Gateway Service Controller API
  phrasing_intents:
  - id: getTessellAgentStatus
    intent: Check a Tessell agent's status
    question: Is my Tessell agent up and running?
  phrasing_ops: 1
  slug: tessell-tessellgatewayservicecontroller-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Ticket API from Tessell — 4 operation(s) for ticket.
  name: Tessell Ticket API
  phrasing_intents:
  - id: getTicketsV2
    intent: List my support tickets
    question: Which support tickets have been raised for me?
  - id: createTicketV2
    intent: Create a Jira and Freshdesk ticket
    question: How do I raise a support ticket in Jira and Freshdesk from a ticket created by a user?
  - id: getTicketByIdV2
    intent: Get a support ticket
    question: What are the details of one support ticket?
  - id: updateTicketV2
    intent: Update a support ticket
    question: Can I change the subject or priority of an existing ticket?
  - id: updateTicketStatusV2
    intent: Open or close a support ticket
    question: How do I close a support ticket?
  - id: updateWatchersV2
    intent: Add or remove watchers on a ticket
    question: Can I add someone as a watcher on a ticket?
  phrasing_ops: 6
  slug: tessell-ticket-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The ticketControllerDeprecated API from Tessell — 5 operation(s) for ticketcontrollerdeprecated.
  name: Tessell Ticket Controller Deprecated API
  phrasing_intents:
  - id: getTickets
    intent: List my support tickets
    question: Which support tickets have been raised against my account?
  - id: createTicket
    intent: Raise a support ticket
    question: How do I create a Freshdesk ticket for a customer issue?
  - id: getTicketById
    intent: Get a support ticket
    question: What are the details of a specific ticket?
  - id: updateTicket
    intent: Update a ticket's status or priority
    question: How do I change the status of an existing ticket?
  - id: updateTicketStatus
    intent: Open or close a support ticket
    question: Can I reopen a support ticket that was closed by mistake?
  - id: updateWatchers
    intent: Add or remove watchers on a ticket
    question: How do I add someone as a watcher on a ticket?
  - id: getGlobalWatchers
    intent: List the global watchlist
    question: Who is on the global watchlist for my tenant?
  - id: createGlobalWatchers
    intent: Create a global watchlist
    question: How do I create a new global watchlist?
  phrasing_ops: 9
  slug: tessell-ticketcontrollerdeprecated-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Userpool API from Tessell — 2 operation(s) for userpool.
  name: Tessell Userpool API
  phrasing_intents:
  - id: getUserpools
    intent: List user pools
    question: Which user pools exist in my tenant?
  - id: createUserpool
    intent: Create a user pool
    question: How do I create a new user pool?
  - id: deleteUserpool
    intent: Delete a user pool
    question: How do I delete a user pool?
  - id: updateUserpool
    intent: Update a user pool
    question: How do I rename an existing user pool?
  phrasing_ops: 4
  slug: tessell-userpool-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Users API from Tessell — 17 operation(s) for users.
  name: Tessell Users API
  phrasing_intents:
  - id: getUsers
    intent: List all users in a tenant
    question: How do I list every user in my Tessell tenant?
  - id: inviteUser
    intent: Invite a new user to the tenant
    question: How do I invite a new person to my Tessell tenant?
  - id: acceptInvite
    intent: Accept a user invitation
    question: What do I do with the OTP when I accept an invitation?
  - id: changePassword
    intent: Change my own password
    question: How do I change the password on my own account?
  - id: forceResetPassword
    intent: Reset a user's password by admin
    question: How do I reset a user's password from the admin console?
  - id: login
    intent: Log in a user
    question: How do I log in a user with their email and password?
  - id: refreshToken
    intent: Exchange a refresh token for a new access token
    question: How do I get a fresh access token when mine expires?
  - id: logout
    intent: Log out a user
    question: How do I log a user out of their session?
  phrasing_ops: 18
  slug: tessell-users-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The VPC API from Tessell — 3 operation(s) for vpc.
  name: Tessell VPC API
  phrasing_intents:
  - id: getVpcs
    intent: List VPCs in a cloud region
    question: Which VPCs exist in my cloud region?
  - id: getVpcByName
    intent: Get a VPC by name
    question: What are the details of a VPC I named?
  - id: getDefaultVpcConfig
    intent: Get default VPC settings for a region
    question: What default VPC settings apply in a region?
  phrasing_ops: 3
  slug: tessell-vpc-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The VPC Governance API from Tessell — 17 operation(s) for vpc governance.
  name: Tessell VPC Governance API
  phrasing_intents:
  - id: getVpcsGovernance
    intent: List VPCs in a subscription
    question: Which VPCs exist in my subscription?
  - id: createVpcGovernance
    intent: Create a VPC
    question: How do I create a new VPC in a subscription?
  - id: getVpcByNameGovernance
    intent: Get a VPC by name
    question: What are the details of a VPC I know the name of?
  - id: deleteVpcGovernance
    intent: Delete a VPC
    question: How do I delete a VPC from a subscription?
  - id: registerVpcGovernance
    intent: Register a VPC from a BYOA subscription
    question: How do I register an existing VPC from my own cloud account?
  - id: getVpcAcls
    intent: Get a VPC's access control list
    question: Who has access to a VPC's ACL?
  - id: modifyVpcAcls
    intent: Add users to a VPC's ACL
    question: How do I grant access to new users on a VPC?
  - id: deleteVpcAcls
    intent: Remove users from a VPC's ACL
    question: How do I revoke access for specific users on a VPC?
  phrasing_ops: 21
  slug: tessell-vpc-governance-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The VPC Peering Governance API from Tessell — 4 operation(s) for vpc peering governance.
  name: Tessell VPC Peering Governance API
  phrasing_intents:
  - id: getVpcPeeringsGovernance
    intent: List VPC peerings for a VPC
    question: Which VPC peerings exist for my VPC in a region?
  - id: createVpcPeeringGovernance
    intent: Create a VPC peering
    question: How do I peer my VPC with a client VPC?
  - id: getVpcPeeringByNameGovernance
    intent: Get a VPC peering by name
    question: What is the status of a specific VPC peering?
  - id: deleteVpcPeeringGovernance
    intent: Delete a VPC peering
    question: How do I remove a VPC peering?
  - id: createVpcPeeringAwsCloudformation
    intent: Create a VPC peering with AWS CloudFormation
    question: Can I create a VPC peering using an AWS CloudFormation template?
  - id: getVpcPeeringCloudformationUrlGovernance
    intent: Get the CloudFormation URL for a VPC peering
    question: Where do I get the CloudFormation URL to accept a VPC peering?
  phrasing_ops: 6
  slug: tessell-vpc-peering-governance-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Agent Controller API from Tessell — 2 operation(s) for agent controller.
  name: Tessell Agent Controller API
  phrasing_intents:
  - id: getAgents
    intent: List ticket agents
    question: Which agents are available to handle tickets?
  - id: getAgentById
    intent: Get a ticket agent
    question: How do I look up one agent by id?
  phrasing_ops: 2
  slug: tessell-agent-controller-api
- baseURL: https://api.console.tessell.com
  baseurl_source: declared
  description: The Encryptionkey API from Tessell — 10 operation(s) for encryptionkey.
  name: Tessell Encryptionkey API
  phrasing_intents:
  - id: getEncryptionKeysConsumerView
    intent: List encryption keys for a consumer view
    question: Which encryption keys are available to me in my consumer view?
  - id: getEligibleEncryptionKeysConsumerView
    intent: List encryption keys eligible for consumers
    question: Which encryption keys can my tenant's consumers use?
  - id: getEligibleEncryptionKeys
    intent: List encryption keys eligible for governance
    question: Which encryption keys are eligible for governance?
  - id: createEncryptionKey
    intent: Create a governance encryption key
    question: How do I create a new encryption key in governance?
  - id: getEncryptionKeys
    intent: List governance encryption keys
    question: What encryption keys exist in my governance account?
  - id: disableEncryptionKeyById
    intent: Disable a governance encryption key
    question: How do I disable an encryption key I no longer use?
  - id: enableEncryptionKeyById
    intent: Enable a governance encryption key
    question: How do I re-enable a disabled encryption key?
  - id: registerEncryptionKeyExternal
    intent: Register an external encryption key
    question: How do I register an encryption key I manage outside Tessell?
  phrasing_ops: 12
  slug: tessell-encryptionkey-api
artifact_total: 174
asyncapis:
- description: ''
  name: Tessell Notifications Webhooks
  slug: tessell-notifications-webhooks
collections:
- collection_type: open
  name: Tessell APIs activity-center API
  slug: open-tessell-activity-center-api
- collection_type: open
  name: Tessell APIs activity-center Ad Domain API
  slug: open-tessell-ad-domain-api
- collection_type: open
  name: Tessell APIs activity-center Ad Domain Governance API
  slug: open-tessell-ad-domain-governance-api
- collection_type: open
  name: Tessell APIs activity-center agentController API
  slug: open-tessell-agentcontroller-api
- collection_type: open
  name: Tessell APIs activity-center alert-controller API
  slug: open-tessell-alert-controller-api
- collection_type: open
  name: Tessell APIs activity-center Authorization API
  slug: open-tessell-authorization-api
- collection_type: open
  name: Tessell APIs activity-center Availability Machine API
  slug: open-tessell-availability-machine-api
- collection_type: open
  name: Tessell APIs activity-center azure-netapp-admin-controller API
  slug: open-tessell-azure-netapp-admin-controller-api
- collection_type: open
  name: Tessell APIs activity-center azure-netapp-service-controller API
  slug: open-tessell-azure-netapp-service-controller-api
- collection_type: open
  name: Tessell APIs activity-center cloud-resource API
  slug: open-tessell-cloud-resource-api
- collection_type: open
  name: Tessell APIs activity-center Compute API
  slug: open-tessell-compute-api
- collection_type: open
  name: Tessell APIs activity-center Compute Governance API
  slug: open-tessell-compute-governance-api
- collection_type: open
  name: Tessell APIs activity-center Compute Resource API
  slug: open-tessell-compute-resource-api
- collection_type: open
  name: Tessell APIs activity-center Conversation API
  slug: open-tessell-conversation-api
- collection_type: open
  name: Tessell APIs activity-center conversationControllerDeprecated API
  slug: open-tessell-conversationcontrollerdeprecated-api
- collection_type: open
  name: Tessell APIs activity-center Data Access Policy API
  slug: open-tessell-data-access-policy-api
- collection_type: open
  name: Tessell APIs activity-center data-pipeline API
  slug: open-tessell-data-pipeline-api
- collection_type: open
  name: Tessell APIs activity-center Data Sanitization API
  slug: open-tessell-data-sanitization-api
- collection_type: open
  name: Tessell APIs activity-center Data Script API
  slug: open-tessell-data-script-api
- collection_type: open
  name: Tessell APIs activity-center Database API
  slug: open-tessell-database-api
- collection_type: open
  name: Tessell APIs activity-center dataflix-controller API
  slug: open-tessell-dataflix-controller-api
- collection_type: open
  name: Tessell APIs activity-center DB Collection API
  slug: open-tessell-db-collection-api
- collection_type: open
  name: Tessell APIs activity-center DB Connection Pool API
  slug: open-tessell-db-connection-pool-api
- collection_type: open
  name: Tessell APIs activity-center DB Profile ACLs API
  slug: open-tessell-db-profile-acls-api
- collection_type: open
  name: Tessell APIs activity-center DB Profile API
  slug: open-tessell-db-profile-api
- collection_type: open
  name: Tessell APIs activity-center db-schema-controller API
  slug: open-tessell-db-schema-controller-api
- collection_type: open
  name: Tessell APIs activity-center DB Service ACL API
  slug: open-tessell-db-service-acl-api
- collection_type: open
  name: Tessell APIs activity-center DB Service API
  slug: open-tessell-db-service-api
- collection_type: open
  name: Tessell APIs activity-center DB Service Benchmark API
  slug: open-tessell-db-service-benchmark-api
- collection_type: open
  name: Tessell APIs activity-center DB Service Instance API
  slug: open-tessell-db-service-instance-api
- collection_type: open
  name: Tessell APIs activity-center DB Service Schedule API
  slug: open-tessell-db-service-schedule-api
- collection_type: open
  name: Tessell APIs activity-center Encryption Key API
  slug: open-tessell-encryption-key-api
- collection_type: open
  name: Tessell APIs activity-center EncryptionKeysAdminView API
  slug: open-tessell-encryptionkeysadminview-api
- collection_type: open
  name: Tessell APIs activity-center Event API
  slug: open-tessell-event-api
- collection_type: open
  name: Tessell APIs activity-center exadata-infrastructure API
  slug: open-tessell-exadata-infrastructure-api
- collection_type: open
  name: Tessell APIs activity-center fsx-netapp-admin-controller API
  slug: open-tessell-fsx-netapp-admin-controller-api
- collection_type: open
  name: Tessell APIs activity-center fsx-netapp-service-controller API
  slug: open-tessell-fsx-netapp-service-controller-api
- collection_type: open
  name: Tessell APIs activity-center Genie API
  slug: open-tessell-genie-api
- collection_type: open
  name: Tessell APIs activity-center Identity Providers API
  slug: open-tessell-identity-providers-api
- collection_type: open
  name: Tessell APIs activity-center infra-deployment API
  slug: open-tessell-infra-deployment-api
- collection_type: open
  name: Tessell APIs activity-center Integration Governance API
  slug: open-tessell-integration-governance-api
- collection_type: open
  name: Tessell APIs activity-center License Governance API
  slug: open-tessell-license-governance-api
- collection_type: open
  name: Tessell APIs activity-center Logs API
  slug: open-tessell-logs-api
- collection_type: open
  name: Tessell APIs activity-center maintenance-window API
  slug: open-tessell-maintenance-window-api
- collection_type: open
  name: Tessell APIs activity-center Metering API
  slug: open-tessell-metering-api
- collection_type: open
  name: Tessell APIs activity-center Monitoring API
  slug: open-tessell-monitoring-api
- collection_type: open
  name: Tessell APIs activity-center Notification API
  slug: open-tessell-notification-api
- collection_type: open
  name: Tessell APIs activity-center Parameter Profile API
  slug: open-tessell-parameter-profile-api
- collection_type: open
  name: Tessell APIs activity-center Password Policy API
  slug: open-tessell-password-policy-api
- collection_type: open
  name: Tessell APIs activity-center Payment API
  slug: open-tessell-payment-api
- collection_type: open
  name: Tessell APIs activity-center Personas API
  slug: open-tessell-personas-api
- collection_type: open
  name: Tessell APIs activity-center Privileges API
  slug: open-tessell-privileges-api
- collection_type: open
  name: Tessell APIs activity-center Roles API
  slug: open-tessell-roles-api
- collection_type: open
  name: Tessell APIs activity-center rpo-policy API
  slug: open-tessell-rpo-policy-api
- collection_type: open
  name: Tessell APIs activity-center Sample Dataset API
  slug: open-tessell-sample-dataset-api
- collection_type: open
  name: Tessell APIs activity-center security-profiles-acls API
  slug: open-tessell-security-profiles-acls-api
- collection_type: open
  name: Tessell APIs activity-center security-profiles API
  slug: open-tessell-security-profiles-api
- collection_type: open
  name: Tessell APIs activity-center Service Plan API
  slug: open-tessell-service-plan-api
- collection_type: open
  name: Tessell APIs activity-center service-refresh-controller API
  slug: open-tessell-service-refresh-controller-api
- collection_type: open
  name: Tessell APIs activity-center SLA Policy API
  slug: open-tessell-sla-policy-api
- collection_type: open
  name: Tessell APIs activity-center Snapshot and Backup API
  slug: open-tessell-snapshot-and-backup-api
- collection_type: open
  name: Tessell APIs activity-center Software Library API
  slug: open-tessell-software-library-api
- collection_type: open
  name: Tessell APIs activity-center Software Library Governance API
  slug: open-tessell-software-library-governance-api
- collection_type: open
  name: Tessell APIs activity-center SSO API
  slug: open-tessell-sso-api
- collection_type: open
  name: Tessell APIs activity-center Subscription API
  slug: open-tessell-subscription-api
- collection_type: open
  name: Tessell APIs activity-center Tessell App API
  slug: open-tessell-tessell-app-api
- collection_type: open
  name: Tessell APIs activity-center tessell-cloud-controller API
  slug: open-tessell-tessell-cloud-controller-api
- collection_type: open
  name: Tessell APIs activity-center tessell-compute-resource-acl-controller API
  slug: open-tessell-tessell-compute-resource-acl-controller-api
- collection_type: open
  name: Tessell APIs activity-center tessell-database-security-config API
  slug: open-tessell-tessell-database-security-config-api
- collection_type: open
  name: Tessell APIs activity-center tessell-maintenance-center-controller API
  slug: open-tessell-tessell-maintenance-center-controller-api
- collection_type: open
  name: Tessell APIs activity-center tessell-notification-channel-controller API
  slug: open-tessell-tessell-notification-channel-controller-api
- collection_type: open
  name: Tessell APIs activity-center tessell-notification-profile-controller API
  slug: open-tessell-tessell-notification-profile-controller-api
- collection_type: open
  name: Tessell APIs activity-center tessell-service-option-profile API
  slug: open-tessell-tessell-service-option-profile-api
- collection_type: open
  name: Tessell APIs activity-center tessell-service-precheck-controller API
  slug: open-tessell-tessell-service-precheck-controller-api
- collection_type: open
  name: Tessell APIs activity-center tessellGatewayServiceController API
  slug: open-tessell-tessellgatewayservicecontroller-api
- collection_type: open
  name: Tessell APIs activity-center Ticket API
  slug: open-tessell-ticket-api
- collection_type: open
  name: Tessell APIs activity-center ticketControllerDeprecated API
  slug: open-tessell-ticketcontrollerdeprecated-api
- collection_type: open
  name: Tessell APIs activity-center Userpool API
  slug: open-tessell-userpool-api
- collection_type: open
  name: Tessell APIs activity-center Users API
  slug: open-tessell-users-api
- collection_type: open
  name: Tessell APIs activity-center VPC API
  slug: open-tessell-vpc-api
- collection_type: open
  name: Tessell APIs activity-center VPC Governance API
  slug: open-tessell-vpc-governance-api
- collection_type: open
  name: Tessell APIs activity-center VPC Peering Governance API
  slug: open-tessell-vpc-peering-governance-api
common:
- group: commercial
  href: https://artifacts.apis.io/tessell/plans/tessell-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tessell-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/tessell/capabilities/tessell-capability-edges.yml
  title: Tessell Business Capability Map
  type: CapabilityMap
  url: capabilities/tessell-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.tessell.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.tessell.com/
- group: start
  title: ''
  type: Portal
  url: https://console.tessell.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tessell.com/tessell
- group: docs
  title: ''
  type: APIReference
  url: https://developer.tessell.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.tessell.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.tessell.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.tessell.com
- group: company
  title: ''
  type: Blog
  url: https://www.tessell.com/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tessell-cloud
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tessell.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.tessell.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tessell.com/privacy-policy
- group: operate
  title: ''
  type: SLA
  url: https://www.tessell.com/service-level-agreement
- group: auth
  title: ''
  type: Compliance
  url: https://www.tessell.com/platform/security-and-compliance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tessell-inc/
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/tessell_ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCMSdbKchVXPIEreaRbW-fLw
- group: other
  title: ''
  type: Terraform Provider
  url: https://registry.terraform.io/providers/tessell-cloud/tessell/latest
- group: agent
  href: https://artifacts.apis.io/tessell/llms/tessell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tessell-llms.txt
- group: auth
  href: https://artifacts.apis.io/tessell/authentication/tessell-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tessell-authentication.yml
- group: agent
  href: https://artifacts.apis.io/tessell/well-known/tessell-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tessell-well-known.yml
- group: build
  href: https://artifacts.apis.io/tessell/packages/tessell-packages.yml
  title: ''
  type: Packages
  url: packages/tessell-packages.yml
- group: build
  href: https://artifacts.apis.io/tessell/packages/tessell-packages.yml
  title: ''
  type: SDKs
  url: packages/tessell-packages.yml
- group: agent
  href: https://artifacts.apis.io/tessell/mcp/tessell-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tessell-mcp.yml
- group: design
  href: https://artifacts.apis.io/tessell/errors/tessell-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tessell-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tessell/lifecycle/tessell-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tessell-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tessell/conventions/tessell-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tessell-conventions.yml
- group: design
  href: https://artifacts.apis.io/tessell/conformance/tessell-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tessell-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tessell/security/tessell-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tessell-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tessell/security/tessell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tessell-domain-security.yml
- group: design
  href: https://artifacts.apis.io/tessell/data-model/tessell-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tessell-data-model.yml
- group: other
  href: https://artifacts.apis.io/tessell/overlays/tessell-apis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tessell-apis-overlay.yaml
- group: design
  href: https://artifacts.apis.io/tessell/asyncapi/tessell-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tessell-notifications-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/tessell/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/tessell/privacy/tessell-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tessell-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tessell/compliance/tessell-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tessell-compliance.yml
created: '2026-07-17'
description: Tessell is a multi-cloud database-as-a-service (DBaaS) platform that runs Oracle, SQL Server, PostgreSQL, MySQL, MongoDB, Milvus, and Apache Kafka inside a customer's own AWS, Azure, or GCP account, under the customer's encryption keys and network policies. The platform is API-first — everything available in the Tessell console is also available through its REST API and Terraform provider — covering database provisioning, availability machines (backup/recovery), Dataflix data access, governance, security profiles, monitoring, and metering across engines and clouds.
finops:
- has_sources: true
  method: derived
  name: Tessell Finops
  primary_unit: ''
  service_category: ''
  slug: tessell-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tessell.png
layout: provider
modified: '2026-09-16'
name: Tessell
nav: Providers
network: true
overview: 'Tessell publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 82 APIs, including Activity Center API, Ad Domain API, Ad Domain Governance API, and 79 more. Tagged areas include Database, Database-as-a-Service, Multi-Cloud, Oracle, and PostgreSQL.


  The Tessell catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Tessell''s developer surface includes developer portal, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: Tessell Plans Pricing
  plan_count: 1
  slug: tessell-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Tessell API Rules
  rule_count: 60
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 11
  slug: tessell-rules
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 48.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.74
  coverage:
    artifact_dirs: 34
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 57.8
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 50.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 82
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/tessell/tessell-2026-08-17T082320.png
security:
- kind: authentication
  name: Tessell Authentication
  slug: tessell-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tessell Domain Security
  slug: tessell-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: Tessell Trust Center
  slug: tessell-trust-center
  summary_line: PCI DSS v4.1, SOC 2, ISO 27001, ISO/IEC 27701
skill_count: 3
skills:
- name: Authenticate and list Tessell DB services
  slug: tessell-authenticate-and-list-services
  url: https://artifacts.apis.io/tessell/skills/tessell-authenticate-and-list-services.md
- name: Provision a Tessell DB service and track it to ready
  slug: tessell-provision-db-service
  url: https://artifacts.apis.io/tessell/skills/tessell-provision-db-service.md
- name: Snapshot a database and clone a Tessell service
  slug: tessell-snapshot-and-clone
  url: https://artifacts.apis.io/tessell/skills/tessell-snapshot-and-clone.md
slug: tessell
tags:
- Database
- Database-as-a-Service
- Multi-Cloud
- Oracle
- PostgreSQL
- MySQL
- SQL Server
- Data Infrastructure
website: https://www.tessell.com
---
