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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 30.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The AD Base Entities API from SpecterOps — 3 operation(s) for ad base entities.
  name: SpecterOps AD Base Entities API
  phrasing_intents:
  - id: GetEntity
    intent: Get basic info about an AD object
    question: What are the basic details of a domain user or group?
  - id: GetEntityControllables
    intent: List who an object can control
    question: Which users or groups can a given object control?
  - id: GetEntityControllers
    intent: List who controls an object
    question: Who has control over a particular user or group?
  phrasing_ops: 3
  slug: specterops-ad-base-entities-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The AD Users API from SpecterOps — 11 operation(s) for ad users.
  name: SpecterOps AD Users API
  phrasing_intents:
  - id: GetUserEntity
    intent: Get a domain user's entity info
    question: What details are stored for a particular user node?
  - id: GetUserEntityAdminRights
    intent: List systems a user administers
    question: Which servers does a given user have administrative rights on?
  - id: GetUserEntityConstrainedDelegationRights
    intent: List systems a user can constrained-delegate to
    question: Which systems can a user perform constrained delegation to?
  - id: GetUserEntityControllables
    intent: List principals a user can control
    question: Which other users or groups can a given user control?
  - id: GetUserEntityControllers
    intent: List principals that control a user
    question: Who can control a particular user account?
  - id: GetUserEntityDcomRights
    intent: List systems a user can execute DCOM on
    question: Which systems can a user run DCOM commands on?
  - id: GetUserEntityMembership
    intent: List groups a user belongs to
    question: Which groups is a given user a member of?
  - id: GetUserEntityPsRemoteRights
    intent: List systems a user can PowerShell remote to
    question: Which systems can a user run PowerShell remote commands on?
  phrasing_ops: 11
  slug: specterops-ad-users-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The AIA CAs API from SpecterOps — 3 operation(s) for aia cas.
  name: SpecterOps AIA CAs API
  phrasing_intents:
  - id: GetAiaCaEntity
    intent: Get info about an AIA CA node
    question: What does an AIA CA node control and how many objects does it manage?
  - id: GetAiaCaEntityControllers
    intent: List principals that control an AIA CA
    question: Which users or groups can control a given AIA CA?
  - id: GetAiaCaEntityPkiHierarchy
    intent: Get the PKI hierarchy of an AIA CA
    question: What is the certificate hierarchy rooted at an AIA CA?
  phrasing_ops: 3
  slug: specterops-aia-cas-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Analysis API from SpecterOps — 3 operation(s) for analysis.
  name: SpecterOps Analysis API
  phrasing_intents:
  - id: GetLatestTierZeroComboNode
    intent: Get the latest tier zero node for a domain
    question: What is the most recent tier zero node in my domain?
  - id: GetComboTreeGraph
    intent: Get the meta tree graph for a domain
    question: Can I get the full graph of meta nodes and edges for a domain?
  - id: GetAssetGroupComboNode
    intent: Get the combo node for an asset group (deprecated)
    question: Can I still get the combo node for an asset group with the older endpoint?
  phrasing_ops: 3
  slug: specterops-analysis-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The API Info API from SpecterOps — 2 operation(s) for api info.
  name: SpecterOps API Info API
  phrasing_intents:
  - id: GetApiVersion
    intent: Get the supported API versions
    question: Which API versions does BloodHound support?
  - id: GetApiSpec
    intent: Get the OpenAPI 3.0 API specification
    question: Where can I download the OpenAPI 3.0 spec for the BloodHound API?
  phrasing_ops: 2
  slug: specterops-api-info-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The API Tokens API from SpecterOps — 2 operation(s) for api tokens.
  name: SpecterOps API Tokens API
  phrasing_intents:
  - id: ListAuthTokens
    intent: List request signing auth tokens
    question: Which request signing tokens exist for my BloodHound user?
  - id: CreateAuthToken
    intent: Create a request signing token for a user
    question: How do I generate a new auth token for a user to sign requests?
  - id: DeleteAuthToken
    intent: Delete a request signing token
    question: How do I revoke a request signing token?
  phrasing_ops: 3
  slug: specterops-api-tokens-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Asset Isolation API from SpecterOps — 21 operation(s) for asset isolation.
  name: SpecterOps Asset Isolation API
  phrasing_intents:
  - id: ListAssetGroups
    intent: List asset isolation groups
    question: What asset isolation groups are defined in my BloodHound tenant?
  - id: CreateAssetGroup
    intent: Create an asset isolation group
    question: How do I create a new asset isolation group?
  - id: GetAssetGroup
    intent: Get an asset isolation group
    question: What selectors does a given asset isolation group use?
  - id: UpdateAssetGroup
    intent: Rename an asset isolation group
    question: How do I rename an existing asset isolation group?
  - id: DeleteAssetGroup
    intent: Delete an asset isolation group
    question: How do I delete an asset isolation group?
  - id: ListAssetGroupCollections
    intent: List an asset group's historical memberships
    question: Which objects have been members of an asset group over time?
  - id: UpdateAssetGroupSelectorsDeprecated
    intent: Update an asset group's selectors (legacy POST)
    question: Is there a legacy POST call to update an asset group's selectors?
  - id: UpdateAssetGroupSelectors
    intent: Update an asset group's selectors
    question: How do I change which assets are included in an asset group?
  phrasing_ops: 33
  slug: specterops-asset-isolation-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Attack Paths API from SpecterOps — 10 operation(s) for attack paths.
  name: SpecterOps Attack Paths API
  phrasing_intents:
  - id: ExportAttackPathFindings
    intent: Export a domain's attack path findings
    question: How do I export the attack path findings for one domain?
  - id: FindingTrendsForEnvironment
    intent: Show how findings changed over time
    question: How have findings changed in my environment between two dates?
  - id: ListAttackPathTypes
    intent: List attack path types
    question: What attack path types are available?
  - id: StartAnalysisBhe
    intent: Start generating attack paths
    question: How do I kick off attack path generation?
  - id: GetAllAttackPathFindings
    intent: Get all attack path findings with details
    question: Can I fetch every attack path finding with its documentation?
  - id: ListAttackPathFindings
    intent: List attack path findings
    question: Which attack path findings are active in my environment?
  - id: ListAvailableAttackPathTypesForDomain
    intent: List attack path types available to a domain
    question: Which attack path types can my domain generate?
  - id: ListDomainAttackPathsDetails
    intent: List detailed attack path data for a domain
    question: What detailed data is available for each attack path in a domain?
  phrasing_ops: 10
  slug: specterops-attack-paths-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Audit API from SpecterOps — 1 operation(s) for audit.
  name: SpecterOps Audit API
  phrasing_intents:
  - id: ListAuditLogs
    intent: List audit log entries
    question: Who changed what in BloodHound Enterprise recently?
  phrasing_ops: 1
  slug: specterops-audit-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Auth API from SpecterOps — 12 operation(s) for auth.
  name: SpecterOps Auth API
  phrasing_intents:
  - id: Login
    intent: Log in to BloodHound
    question: How do I log in to BloodHound with a username and password?
  - id: Logout
    intent: Log out of BloodHound
    question: How do I log out of BloodHound and clear my session?
  - id: GetSelf
    intent: Get my own BloodHound account details
    question: Who am I logged in as in BloodHound?
  - id: ListSamlProviders
    intent: List SAML providers (deprecated)
    question: Which SAML providers are configured in BloodHound?
  - id: GetSamlSignSignOnEndpoints
    intent: Get SAML sign-on endpoints (deprecated)
    question: Where do users sign in to a SAML provider?
  - id: CreateSamlProvider
    intent: Create a SAML provider from metadata (deprecated)
    question: How do I add a SAML provider from an XML metadata file?
  - id: GetSamlProvider
    intent: Get a SAML provider (deprecated)
    question: How do I view one SAML provider's settings?
  - id: DeleteSamlProvider
    intent: Delete a SAML provider (deprecated)
    question: How do I remove a SAML provider?
  phrasing_ops: 14
  slug: specterops-auth-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Azure Entities API from SpecterOps — 1 operation(s) for azure entities.
  name: SpecterOps Azure Entities API
  phrasing_intents:
  - id: GetAzureEntity
    intent: Get an Azure entity by object ID
    question: How do I look up an Azure object by its object ID?
  phrasing_ops: 1
  slug: specterops-azure-entities-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The BloodHound Users API from SpecterOps — 6 operation(s) for bloodhound users.
  name: SpecterOps BloodHound Users API
  phrasing_intents:
  - id: ListUsers
    intent: List all BloodHound users with full details
    question: How do I see every BloodHound user with their full details?
  - id: CreateUser
    intent: Create a BloodHound user
    question: How do I add a new user to BloodHound?
  - id: ListUsersMinimal
    intent: List BloodHound users without sensitive data
    question: Is there a minimal user list that leaves out sensitive fields?
  - id: GetUser
    intent: Get one BloodHound user's details
    question: How do I look up a single BloodHound user by ID?
  - id: UpdateUser
    intent: Update a BloodHound user's properties
    question: How do I change an existing user's email or roles?
  - id: DeleteUser
    intent: Delete a BloodHound user
    question: How do I remove a user from BloodHound?
  - id: CreateOrSetUserSecret
    intent: Set a user's login password
    question: How do I set or reset a user's login password?
  - id: DeleteUserSecret
    intent: Expire a user's login password
    question: How do I expire a user's password so they must reset it?
  phrasing_ops: 12
  slug: specterops-bloodhound-users-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Cert Templates API from SpecterOps — 3 operation(s) for cert templates.
  name: SpecterOps Cert Templates API
  phrasing_intents:
  - id: GetCertTemplateEntity
    intent: Get a certificate template
    question: What does a certificate template allow and who can use it?
  - id: GetCertTemplateEntityControllers
    intent: List who controls a certificate template
    question: Which principals can control a given certificate template?
  - id: GetCertTemplateEntityPublishedToCAs
    intent: List Enterprise CAs a cert template is published to
    question: Which Enterprise CAs have a certificate template published to them?
  phrasing_ops: 3
  slug: specterops-cert-templates-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Client Ingest API from SpecterOps — 1 operation(s) for client ingest.
  name: SpecterOps Client Ingest API
  phrasing_intents:
  - id: IngestData
    intent: Ingest data from collector clients
    question: How do I send collected data from my BloodHound collector to the server?
  phrasing_ops: 1
  slug: specterops-client-ingest-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Clients API from SpecterOps — 11 operation(s) for clients.
  name: SpecterOps Clients API
  phrasing_intents:
  - id: ListClients
    intent: List clients for collection events
    question: Which clients are configured to collect events?
  - id: CreateClient
    intent: Create a client for collection events
    question: How do I register a new client for event collection?
  - id: LogClientError
    intent: Log an enumeration error from a client
    question: How does a client report an enumeration error?
  - id: UpdateClientInfo
    intent: Update a client's info at startup
    question: How do I let the client endpoint update its own info when it starts up?
  - id: GetClient
    intent: Get a client
    question: What information is stored for a client?
  - id: UpdateClient
    intent: Update a client
    question: How do I change a client's name or domain controller?
  - id: DeleteClient
    intent: Delete a client
    question: How do I remove a client from collection events?
  - id: ReplaceClientToken
    intent: Regenerate a client's authentication token
    question: How do I rotate a client's token?
  phrasing_ops: 14
  slug: specterops-clients-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Collection Uploads API from SpecterOps — 6 operation(s) for collection uploads.
  name: SpecterOps Collection Uploads API
  phrasing_intents:
  - id: ListFileUploadJobs
    intent: List collection file upload jobs
    question: Which file upload jobs have I started for BloodHound collection files?
  - id: CreateFileUploadJob
    intent: Start a file upload job
    question: How do I start a new file upload job for BloodHound collection files?
  - id: UploadFileToJob
    intent: Upload a collection file to a job
    question: How do I save a collection file to an existing upload job?
  - id: GetCompletedTasks
    intent: List tasks completed in a job
    question: Which individual tasks finished in a file upload job?
  - id: EndFileUploadJob
    intent: End a file upload job
    question: How do I close out a file upload job once all files are sent?
  - id: ListAcceptedFileUploadTypes
    intent: List accepted collection file types
    question: Which file types are accepted for BloodHound collection uploads?
  phrasing_ops: 6
  slug: specterops-collection-uploads-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Collectors API from SpecterOps — 6 operation(s) for collectors.
  name: SpecterOps Collectors API
  phrasing_intents:
  - id: GetCollectorManifest
    intent: Get a collector's version manifest
    question: What versions are available for a BloodHound collector?
  - id: DownloadCollector
    intent: Download a collector release
    question: How do I download a specific BloodHound collector version?
  - id: GetCollectorChecksum
    intent: Get a collector's checksum
    question: How do I verify the integrity of a downloaded collector?
  - id: GetKennelManifest
    intent: List community collectors
    question: Which community collectors are available in the kennel?
  - id: GetKennelEnterpriseManifest
    intent: List enterprise collectors
    question: Which enterprise collectors are available to me?
  - id: GetKennelAsset
    intent: Download an enterprise collector asset
    question: How do I download an enterprise collector or checksum file?
  phrasing_ops: 6
  slug: specterops-collectors-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Computers API from SpecterOps — 16 operation(s) for computers.
  name: SpecterOps Computers API
  phrasing_intents:
  - id: GetComputerEntity
    intent: Get a computer node's info and counts
    question: What is the name and OS of a particular computer node?
  - id: GetComputerEntityAdminRights
    intent: List systems a computer can admin
    question: Which systems does a given computer have admin rights to?
  - id: GetComputerEntityAdmins
    intent: List principals that admin a computer
    question: Who has admin rights on a particular computer?
  - id: GetComputerEntityConstrainedDelegationRights
    intent: List principals a computer can delegate to
    question: Which principals does a computer have constrained delegation rights to?
  - id: GetComputerEntityConstrainedUsers
    intent: List principals that delegate to a computer
    question: Who has constrained delegation rights to a particular computer?
  - id: GetComputerEntityControllables
    intent: List principals a computer can control
    question: Which principals can a given computer control?
  - id: GetComputerEntityControllers
    intent: List principals that control a computer
    question: Who can control a particular computer?
  - id: GetComputerEntityDcomRights
    intent: List systems a computer can execute DCOM on
    question: Which systems can a computer execute DCOM on?
  phrasing_ops: 16
  slug: specterops-computers-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Config API from SpecterOps — 3 operation(s) for config.
  name: SpecterOps Config API
  phrasing_intents:
  - id: ListAppConfigParams
    intent: List application configuration parameters
    question: What configuration parameters are set on this BloodHound instance?
  - id: SetAppConfigParam
    intent: Change an application configuration parameter
    question: How do I change a configuration value on the instance?
  - id: ListFeatureFlags
    intent: List feature flags on the instance
    question: Which feature flags are enabled on this instance?
  - id: ToggleFeatureFlag
    intent: Enable or disable a feature flag
    question: How do I turn a feature flag on or off?
  phrasing_ops: 4
  slug: specterops-config-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Containers API from SpecterOps — 2 operation(s) for containers.
  name: SpecterOps Containers API
  phrasing_intents:
  - id: GetContainerEntity
    intent: Get info about a container node
    question: What basic info and counts does a container node have?
  - id: GetContainerEntityControllers
    intent: List the principals that control a container
    question: Who can control a particular container?
  phrasing_ops: 2
  slug: specterops-containers-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Custom Node Management API from SpecterOps — 2 operation(s) for custom node management.
  name: SpecterOps Custom Node Management API
  phrasing_intents:
  - id: GetCustomNodes
    intent: List custom node kinds and their display settings
    question: Which custom node kinds are registered and how are they rendered in the UI?
  - id: CreateCustomNodes
    intent: Register new custom node kinds
    question: How do I add a new custom node kind with its own icon and color?
  - id: GetCustomNode
    intent: Get one custom node kind's configuration
    question: What icon and color are set for a specific custom node kind?
  - id: UpdateCustomNode
    intent: Update a custom node kind's icon and color
    question: How do I change the icon or color of an existing custom node kind?
  - id: DeleteCustomNode
    intent: Delete a custom node kind (deprecated)
    question: Is the endpoint for deleting a custom node kind still supported?
  phrasing_ops: 5
  slug: specterops-custom-node-management-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Cypher API from SpecterOps — 7 operation(s) for cypher.
  name: SpecterOps Cypher API
  phrasing_intents:
  - id: ListSavedQueries
    intent: List my saved Cypher queries
    question: Which saved queries do I have in BloodHound?
  - id: CreateSavedQuery
    intent: Save a new Cypher query
    question: How do I save a Cypher query for later?
  - id: GetSavedQuery
    intent: Get a saved query
    question: What Cypher query is saved under a given ID?
  - id: DeleteSavedQuery
    intent: Delete a saved query
    question: How do I remove a saved query I no longer use?
  - id: UpdateSavedQuery
    intent: Update a saved query
    question: Can I change the Cypher of a saved query?
  - id: GetSavedQueryPermissions
    intent: Check who can access a saved query
    question: Which users have access to a saved query?
  - id: DeleteSavedQueryPermissions
    intent: Revoke access to a saved query
    question: How do I stop certain users from seeing a saved query?
  - id: ShareSavedQuery
    intent: Share a saved query or make it public
    question: How do I share a saved query with colleagues?
  phrasing_ops: 12
  slug: specterops-cypher-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Data Quality API from SpecterOps — 6 operation(s) for data quality.
  name: SpecterOps Data Quality API
  phrasing_intents:
  - id: GetCompletenessStats
    intent: Get overall database completeness
    question: What percentage of local admin and session data is collected in my environment?
  - id: GetAdDomainDataQualityStats
    intent: Get data quality for an AD domain
    question: How complete is the Active Directory data quality for a specific domain?
  - id: GetAzureTenantDataQualityStats
    intent: Get data quality for an Azure tenant
    question: How complete is the Azure Active Directory data quality for a tenant?
  - id: GetPlatformDataQualityAggregate
    intent: Get aggregate data quality for a platform
    question: What is the aggregate data quality for a given platform?
  - id: GetDataQualityStats
    intent: Get data quality for an environment
    question: How complete is the data quality for a specific environment?
  - id: GetDataQualityAggregations
    intent: Get data quality counts by environment kind
    question: How many data quality metrics exist per environment kind?
  phrasing_ops: 6
  slug: specterops-data-quality-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Database API from SpecterOps — 1 operation(s) for database.
  name: SpecterOps Database API
  phrasing_intents:
  - id: DeleteBloodHoundDatabase
    intent: Wipe BloodHound data
    question: How do I permanently clear all collected BloodHound graph data?
  phrasing_ops: 1
  slug: specterops-database-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Datapipe API from SpecterOps — 2 operation(s) for datapipe.
  name: SpecterOps Datapipe API
  phrasing_intents:
  - id: GetDatapipeStatus
    intent: Check the data pipeline status
    question: Is the data pipeline currently running?
  - id: GetAnalysisRequest
    intent: Get the current analysis request
    question: Is an analysis request currently pending?
  - id: StartAnalysis
    intent: Start a new analysis request
    question: How do I submit a new analysis request?
  - id: CancelAnalysisRequest
    intent: Cancel a pending analysis request
    question: How do I cancel an analysis request that is still pending?
  phrasing_ops: 4
  slug: specterops-datapipe-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Domains API from SpecterOps — 16 operation(s) for domains.
  name: SpecterOps Domains API
  phrasing_intents:
  - id: GetDomainEntity
    intent: Get a domain's basic info and counts
    question: What basic info and counts does a domain node have?
  - id: UpdateDomainEntity
    intent: Update a domain entity
    question: Can I update properties on a domain entity?
  - id: GetDomainEntityComputers
    intent: List a domain's computers
    question: Which computers belong to a domain?
  - id: GetDomainEntityControllers
    intent: List principals that control a domain
    question: Who can control a domain?
  - id: GetDomainEntityDcSyncers
    intent: List principals that can DC sync a domain
    question: Who can domain controller sync a domain?
  - id: GetDomainEntityForeignAdmins
    intent: List foreign admins of a domain
    question: Which principals from outside a domain have admin rights on it?
  - id: GetDomainEntityForeignGpoControllers
    intent: List foreign principals that control a domain's GPOs
    question: Which principals from outside a domain can control its GPOs?
  - id: GetDomainEntityForeignGroups
    intent: List foreign groups in a domain
    question: Which groups from outside a domain are members of its groups?
  phrasing_ops: 17
  slug: specterops-domains-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Enterprise CAs API from SpecterOps — 4 operation(s) for enterprise cas.
  name: SpecterOps Enterprise CAs API
  phrasing_intents:
  - id: GetEnterpriseCaEntity
    intent: Get an enterprise CA node
    question: What information is stored on an enterprise CA node?
  - id: GetEnterpriseCaEntityControllers
    intent: List who controls an enterprise CA
    question: Which principals can control a given enterprise CA?
  - id: GetEnterpriseCaEntityPkiHierarchy
    intent: Get an enterprise CA's PKI hierarchy
    question: What is the public key infrastructure hierarchy of an enterprise CA?
  - id: GetEnterpriseCaEntityPublishedTemplates
    intent: List an enterprise CA's published templates
    question: Which certificate templates has an enterprise CA published?
  phrasing_ops: 4
  slug: specterops-enterprise-cas-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The EULA API from SpecterOps — 1 operation(s) for eula.
  name: SpecterOps EULA API
  phrasing_intents:
  - id: AcceptEula
    intent: Accept the BloodHound Enterprise EULA
    question: How do I accept the BloodHound Enterprise EULA as a logged-in user?
  phrasing_ops: 1
  slug: specterops-eula-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Events (Schedules) API from SpecterOps — 2 operation(s) for events (schedules).
  name: SpecterOps Events (Schedules) API
  phrasing_intents:
  - id: ListClientSchedules
    intent: List scheduled data collection events
    question: Which scheduled data collection events are set up for my clients?
  - id: CreateClientSchedule
    intent: Schedule a data collection event
    question: How do I schedule a recurring data collection job for a client?
  - id: GetClientSchedule
    intent: Get a scheduled event
    question: What recurrence and next run time does a scheduled event have?
  - id: UpdateClientEvent
    intent: Update a scheduled event
    question: Can I change the recurrence of an existing scheduled event?
  - id: DeleteClientEvent
    intent: Delete a scheduled event
    question: How do I stop a scheduled data collection job and its tasks?
  phrasing_ops: 5
  slug: specterops-events-schedules-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The GPOs API from SpecterOps — 6 operation(s) for gpos.
  name: SpecterOps GPOs API
  phrasing_intents:
  - id: GetGpoEntity
    intent: Get a Group Policy Object's info and counts
    question: What does a particular Group Policy Object cover?
  - id: GetGpoEntityComputers
    intent: List computers affected by a GPO
    question: Which computers are targeted by a Group Policy Object?
  - id: GetGpoEntityControllers
    intent: List principals that can control a GPO
    question: Who has control over a Group Policy Object?
  - id: GetGpoEntityOus
    intent: List OUs affected by a GPO
    question: Which Organizational Units does a Group Policy Object apply to?
  - id: GetGpoEntityTierZero
    intent: List tier-zero principals of a GPO
    question: Which tier-zero principals are associated with a Group Policy Object?
  - id: GetGpoEntityUsers
    intent: List users affected by a GPO
    question: Which users are targeted by a Group Policy Object?
  phrasing_ops: 6
  slug: specterops-gpos-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Graph API from SpecterOps — 7 operation(s) for graph.
  name: SpecterOps Graph API
  phrasing_intents:
  - id: GetKinds
    intent: List node and edge kinds
    question: What kinds of nodes and edges exist in the BloodHound graph?
  - id: Pathfinding
    intent: Find a deprecated path between nodes
    question: Is the legacy pathfinding endpoint still supported?
  - id: GetSearchResult
    intent: Search the graph for a node
    question: How do I find a domain object by name in the graph?
  - id: GetShortestPath
    intent: Find the shortest path between nodes
    question: What is the shortest path from one domain object to another?
  - id: GetPathComposition
    intent: Break down a complex edge
    question: What nodes and edges make up a complex post-processed edge?
  - id: GetRelayTargets
    intent: Find valid relay targets for an edge
    question: Which nodes can I relay to for a given edge type?
  - id: GetACLInheritancePath
    intent: Trace ACL inheritance for an edge
    question: How does an access control entry get inherited along an edge?
  phrasing_ops: 7
  slug: specterops-graph-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Groups API from SpecterOps — 10 operation(s) for groups.
  name: SpecterOps Groups API
  phrasing_intents:
  - id: GetGroupEntity
    intent: Get a group's information and counts
    question: What are the details and counts for a particular group?
  - id: GetGroupEntityAdminRights
    intent: List systems a group administers
    question: Which systems does a given group have admin rights on?
  - id: GetGroupEntityControllables
    intent: List principals a group can control
    question: Which principals can a group control?
  - id: GetGroupEntityControllers
    intent: List principals that control a group
    question: Who can control a given group?
  - id: GetGroupEntityDcomRights
    intent: List systems a group can execute DCOM on
    question: Which systems can a group execute DCOM on?
  - id: GetGroupEntityMembers
    intent: List a group's members
    question: Who are the members of a given group?
  - id: GetGroupEntityMemberships
    intent: List groups a group belongs to
    question: Which groups is a given group a member of?
  - id: GetGroupEntityPsRemoteRights
    intent: List systems a group can PowerShell remote to
    question: Which systems can a group execute PowerShell remote on?
  phrasing_ops: 10
  slug: specterops-groups-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Jobs API from SpecterOps — 9 operation(s) for jobs.
  name: SpecterOps Jobs API
  phrasing_intents:
  - id: ListAvailableClientJobs
    intent: List jobs available to the client
    question: Which jobs are waiting to be picked up by my client?
  - id: ListClientFinishedJobs
    intent: List finished jobs for the client
    question: What jobs has my client finished?
  - id: GetClientJobs
    intent: List all client jobs
    question: What jobs has my client run, scheduled or finished?
  - id: GetClientCurrentJob
    intent: Get the client's current job
    question: Which job is my client currently running?
  - id: StartClientJob
    intent: Notify the API a job has started
    question: How does my client tell the API it has started a job?
  - id: EndClientJob
    intent: Notify the API a job has ended
    question: How does my client tell the API it has finished a job?
  - id: GetClientJob
    intent: Get a client job
    question: What is the status of a specific job my client ran?
  - id: CancelClientJob
    intent: Cancel a scheduled client job
    question: How do I cancel a job my client scheduled but hasn't started?
  phrasing_ops: 9
  slug: specterops-jobs-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Meta Entities API from SpecterOps — 1 operation(s) for meta entities.
  name: SpecterOps Meta Entities API
  phrasing_intents:
  - id: GetMetaEntity
    intent: Get info and counts for a meta entity
    question: What does a given meta entity in BloodHound know about itself?
  phrasing_ops: 1
  slug: specterops-meta-entities-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The NT Auth Stores API from SpecterOps — 3 operation(s) for nt auth stores.
  name: SpecterOps NT Auth Stores API
  phrasing_intents:
  - id: GetNtAuthStoreEntity
    intent: Get an NT Auth Store node
    question: What does a particular NT Auth Store node contain?
  - id: GetNtAuthStoreEntityControllers
    intent: List the principals that control an NT Auth Store
    question: Which principals can control a given NT Auth Store?
  - id: GetNtAuthStoreEntityTrustedCas
    intent: List trusted Enterprise CAs of an NT Auth Store
    question: Which Enterprise CAs are trusted by an NT Auth Store?
  phrasing_ops: 3
  slug: specterops-nt-auth-stores-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The OpenGraph (Experimental) API from SpecterOps — 5 operation(s) for opengraph (experimental).
  name: SpecterOps OpenGraph (Experimental) API
  phrasing_intents:
  - id: GetRelationshipByID
    intent: Get a graph relationship
    question: How do I look up a single relationship in the graph by its ID?
  - id: GetNodeByID
    intent: Get a graph node
    question: How do I fetch the details of one node in the graph?
  - id: UpsertOpenGraphExtension
    intent: Create or update an OpenGraph extension
    question: How do I add a new OpenGraph extension to the graph?
  - id: ListExtensions
    intent: List OpenGraph extensions
    question: Which OpenGraph extensions are installed?
  - id: DeleteExtension
    intent: Delete an OpenGraph extension
    question: How do I remove an OpenGraph extension?
  - id: ListEdgeKinds
    intent: List edge kinds across OpenGraph schemas
    question: Which edge kinds exist across all OpenGraph schemas?
  phrasing_ops: 6
  slug: specterops-opengraph-experimental-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The OUs API from SpecterOps — 5 operation(s) for ous.
  name: SpecterOps OUs API
  phrasing_intents:
  - id: GetOuEntity
    intent: Get information about an organizational unit
    question: What is the name and GUID of an OU?
  - id: GetOuEntityComputers
    intent: List computers in an OU
    question: Which computers sit in a given OU?
  - id: GetOuEntityGpos
    intent: List GPOs affecting an OU
    question: Which group policies apply to an OU?
  - id: GetOuEntityGroups
    intent: List groups in an OU
    question: Which groups are contained in an OU?
  - id: GetOuEntityUsers
    intent: List users in an OU
    question: Which users are members of an OU?
  phrasing_ops: 5
  slug: specterops-ous-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Permissions API from SpecterOps — 2 operation(s) for permissions.
  name: SpecterOps Permissions API
  phrasing_intents:
  - id: ListPermissions
    intent: List authorization permissions
    question: Which authorization permissions exist in BloodHound?
  - id: GetPermission
    intent: Get an authorization permission
    question: What are the details of one authorization permission?
  phrasing_ops: 2
  slug: specterops-permissions-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Risk Posture API from SpecterOps — 2 operation(s) for risk posture.
  name: SpecterOps Risk Posture API
  phrasing_intents:
  - id: GetPostureStats
    intent: Get posture exposure history
    question: How has my exposure index changed over time?
  - id: PostureHistoryForEnvironments
    intent: Get posture history over time
    question: How has posture data changed over time for my environments?
  phrasing_ops: 2
  slug: specterops-risk-posture-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Roles API from SpecterOps — 2 operation(s) for roles.
  name: SpecterOps Roles API
  phrasing_intents:
  - id: ListRoles
    intent: List authorization roles
    question: Which authorization roles exist in BloodHound?
  - id: GetRole
    intent: Get an authorization role
    question: What does a specific authorization role contain?
  phrasing_ops: 2
  slug: specterops-roles-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Root CAs API from SpecterOps — 3 operation(s) for root cas.
  name: SpecterOps Root CAs API
  phrasing_intents:
  - id: GetRootCaEntity
    intent: Get a root CA entity's info and counts
    question: What does a particular root CA entity look like in the AD PKI?
  - id: GetRootCaEntityControllers
    intent: List who controls a root CA
    question: Which principals can control a given root CA?
  - id: GetRootCaEntityPkiHierarchy
    intent: Get the PKI hierarchy of a root CA
    question: What certificates sit under a root CA in the PKI hierarchy?
  phrasing_ops: 3
  slug: specterops-root-cas-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Search API from SpecterOps — 2 operation(s) for search.
  name: SpecterOps Search API
  phrasing_intents:
  - id: Search
    intent: Search the graph for objects by name
    question: How do I find a user or computer by name in the graph?
  - id: GetAvailableDomains
    intent: List domains and their collection status
    question: Which domains are available to search, and which have been collected?
  phrasing_ops: 2
  slug: specterops-search-api
- baseURL: https://bloodhoundenterprise.io/api/v2
  baseurl_source: declared
  description: The Tasks API from SpecterOps — 9 operation(s) for tasks.
  name: SpecterOps Tasks API
  phrasing_intents:
  - id: ListAvailableClientTasks
    intent: List tasks available to run
    question: Which tasks are available to run on a client?
  - id: ListClientFinishedTasks
    intent: List finished tasks
    question: What tasks have finished running?
  - id: GetClientTasks
    intent: List all client tasks
    question: What tasks are scheduled or running for a client?
  - id: GetClientCurrentTask
    intent: Get the client's current task (deprecated)
    question: Is there still a deprecated call to get my current task?
  - id: StartClientTask
    intent: Notify the API a task has started
    question: How do I tell the API a client task has started?
  - id: EndClientTask
    intent: Notify the API a task has ended
    question: How do I tell the API a client task has ended?
  - id: GetClientTask
    intent: Get a client task
    question: What is the status of a specific client task?
  - id: CancelClientTask
    intent: Cancel a scheduled client task
    question: How do I cancel a task that is scheduled but not yet run?
  phrasing_ops: 9
  slug: specterops-tasks-api
artifact_total: 96
collections:
- collection_type: open
  name: BloodHound AD Base Entities API
  slug: open-specterops-ad-base-entities-api
- collection_type: open
  name: BloodHound AD Base Entities AD Users API
  slug: open-specterops-ad-users-api
- collection_type: open
  name: BloodHound AD Base Entities AIA CAs API
  slug: open-specterops-aia-cas-api
- collection_type: open
  name: BloodHound AD Base Entities Analysis API
  slug: open-specterops-analysis-api
- collection_type: open
  name: BloodHound AD Base Entities API Info API
  slug: open-specterops-api-info-api
- collection_type: open
  name: BloodHound AD Base Entities API Tokens API
  slug: open-specterops-api-tokens-api
- collection_type: open
  name: BloodHound AD Base Entities Asset Isolation API
  slug: open-specterops-asset-isolation-api
- collection_type: open
  name: BloodHound AD Base Entities Attack Paths API
  slug: open-specterops-attack-paths-api
- collection_type: open
  name: BloodHound AD Base Entities Audit API
  slug: open-specterops-audit-api
- collection_type: open
  name: BloodHound AD Base Entities Auth API
  slug: open-specterops-auth-api
- collection_type: open
  name: BloodHound AD Base Entities Azure Entities API
  slug: open-specterops-azure-entities-api
- collection_type: open
  name: BloodHound AD Base Entities BloodHound Users API
  slug: open-specterops-bloodhound-users-api
- collection_type: open
  name: BloodHound AD Base Entities Cert Templates API
  slug: open-specterops-cert-templates-api
- collection_type: open
  name: BloodHound AD Base Entities Client Ingest API
  slug: open-specterops-client-ingest-api
- collection_type: open
  name: BloodHound AD Base Entities Clients API
  slug: open-specterops-clients-api
- collection_type: open
  name: BloodHound AD Base Entities Collection Uploads API
  slug: open-specterops-collection-uploads-api
- collection_type: open
  name: BloodHound AD Base Entities Collectors API
  slug: open-specterops-collectors-api
- collection_type: open
  name: BloodHound AD Base Entities Community API
  slug: open-specterops-community-api
- collection_type: open
  name: BloodHound AD Base Entities Computers API
  slug: open-specterops-computers-api
- collection_type: open
  name: BloodHound AD Base Entities Config API
  slug: open-specterops-config-api
- collection_type: open
  name: BloodHound AD Base Entities Containers API
  slug: open-specterops-containers-api
- collection_type: open
  name: BloodHound AD Base Entities Custom Node Management API
  slug: open-specterops-custom-node-management-api
- collection_type: open
  name: BloodHound AD Base Entities Cypher API
  slug: open-specterops-cypher-api
- collection_type: open
  name: BloodHound AD Base Entities Data Quality API
  slug: open-specterops-data-quality-api
- collection_type: open
  name: BloodHound AD Base Entities Database API
  slug: open-specterops-database-api
- collection_type: open
  name: BloodHound AD Base Entities Datapipe API
  slug: open-specterops-datapipe-api
- collection_type: open
  name: BloodHound AD Base Entities Domains API
  slug: open-specterops-domains-api
- collection_type: open
  name: BloodHound AD Base Entities Enterprise API
  slug: open-specterops-enterprise-api
- collection_type: open
  name: BloodHound AD Base Entities Enterprise CAs API
  slug: open-specterops-enterprise-cas-api
- collection_type: open
  name: BloodHound AD Base Entities EULA API
  slug: open-specterops-eula-api
- collection_type: open
  name: BloodHound AD Base Entities Events (Schedules) API
  slug: open-specterops-events-schedules-api
- collection_type: open
  name: BloodHound AD Base Entities GPOs API
  slug: open-specterops-gpos-api
- collection_type: open
  name: BloodHound AD Base Entities Graph API
  slug: open-specterops-graph-api
- collection_type: open
  name: BloodHound AD Base Entities Groups API
  slug: open-specterops-groups-api
- collection_type: open
  name: BloodHound AD Base Entities Jobs API
  slug: open-specterops-jobs-api
- collection_type: open
  name: BloodHound AD Base Entities Meta Entities API
  slug: open-specterops-meta-entities-api
- collection_type: open
  name: BloodHound AD Base Entities NT Auth Stores API
  slug: open-specterops-nt-auth-stores-api
- collection_type: open
  name: BloodHound AD Base Entities OpenGraph (Experimental) API
  slug: open-specterops-opengraph-experimental-api
- collection_type: open
  name: BloodHound AD Base Entities OUs API
  slug: open-specterops-ous-api
- collection_type: open
  name: BloodHound AD Base Entities Permissions API
  slug: open-specterops-permissions-api
- collection_type: open
  name: BloodHound AD Base Entities Risk Posture API
  slug: open-specterops-risk-posture-api
- collection_type: open
  name: BloodHound AD Base Entities Roles API
  slug: open-specterops-roles-api
- collection_type: open
  name: BloodHound AD Base Entities Root CAs API
  slug: open-specterops-root-cas-api
- collection_type: open
  name: BloodHound AD Base Entities Search API
  slug: open-specterops-search-api
- collection_type: open
  name: BloodHound AD Base Entities Tasks API
  slug: open-specterops-tasks-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://specterops.io/feed/podcast/the-state-of-apm/
- group: other
  href: https://artifacts.apis.io/specterops/capabilities/specterops-capability-edges.yml
  title: SpecterOps Business Capability Map
  type: CapabilityMap
  url: capabilities/specterops-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://bloodhound.specterops.io/
- group: docs
  title: ''
  type: Documentation
  url: https://bloodhound.specterops.io/
- group: docs
  title: ''
  type: APIReference
  url: https://bloodhound.specterops.io/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://bloodhound.specterops.io/integrations/bloodhound-api/working-with-api
- group: company
  title: ''
  type: Blog
  url: https://specterops.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SpecterOps
- group: operate
  title: ''
  type: Support
  url: https://slack.specterops.io/
- group: start
  title: ''
  type: SignUp
  url: https://specterops.io/get-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://specterops.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://specterops.io/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/specterops/authentication/specterops-authentication.yml
  title: ''
  type: Authentication
  url: authentication/specterops-authentication.yml
- group: build
  href: https://artifacts.apis.io/specterops/packages/specterops-packages.yml
  title: ''
  type: Packages
  url: packages/specterops-packages.yml
- group: build
  href: https://artifacts.apis.io/specterops/packages/specterops-packages.yml
  title: ''
  type: SDKs
  url: packages/specterops-packages.yml
- group: agent
  href: https://artifacts.apis.io/specterops/mcp/specterops-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/specterops-mcp.yml
- group: agent
  href: https://artifacts.apis.io/specterops/llms/specterops-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/specterops-llms.txt
- group: other
  href: https://artifacts.apis.io/specterops/overlays/specterops-bloodhound-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/specterops-bloodhound-overlay.yaml
- group: design
  href: https://artifacts.apis.io/specterops/conformance/specterops-conformance.yml
  title: ''
  type: Conformance
  url: conformance/specterops-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.specterops.io/
- group: design
  href: https://artifacts.apis.io/specterops/errors/specterops-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/specterops-problem-types.yml
- group: design
  href: https://artifacts.apis.io/specterops/lifecycle/specterops-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/specterops-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/specterops/lifecycle/specterops-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/specterops-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/specterops/changelog/specterops-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/specterops-changelog.yml
- group: design
  href: https://artifacts.apis.io/specterops/conventions/specterops-conventions.yml
  title: ''
  type: Conventions
  url: conventions/specterops-conventions.yml
- group: design
  href: https://artifacts.apis.io/specterops/data-model/specterops-data-model.yml
  title: ''
  type: DataModel
  url: data-model/specterops-data-model.yml
- group: auth
  href: https://artifacts.apis.io/specterops/security/specterops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/specterops-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/specterops/security/specterops-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/specterops-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://trust.specterops.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.specterops.io/
- group: agent
  href: https://artifacts.apis.io/specterops/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://specterops.io/
- group: commercial
  href: https://artifacts.apis.io/specterops/terms/specterops-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/specterops-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/specterops/privacy/specterops-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/specterops-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/specterops/eligibility/specterops-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/specterops-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/specterops/ai-preferences/specterops-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/specterops-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/specterops/data-license/specterops-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/specterops-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/specterops/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/specterops/Blacklight
created: '2026-07-17'
description: SpecterOps is a cybersecurity company specializing in identity attack path management and offensive security. Its flagship BloodHound platform continuously maps identity relationships and permissions across Active Directory, Entra ID, and cloud/SaaS environments to reveal and eliminate hidden attack paths before they are exploited. Offerings include BloodHound Enterprise (SaaS), BloodHound Community Edition (open source), OpenGraph for custom data sources, Privilege Zones, and the SharpHound/AzureHound collectors, alongside adversary-focused services (red team, penetration testing, attack path assessments) and training. The BloodHound API is a documented REST API (OpenAPI 3.0.3, v2) covering 270+ operations for data ingest, Cypher graph queries, analysis, attack-path findings, and administration.
image: https://specterops.io/wp-content/uploads/sites/3/2022/04/SO-Icon-Color.png
layout: provider
modified: '2026-10-06'
name: SpecterOps
nav: Providers
network: true
overview: 'SpecterOps publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including AD Base Entities API, AD Users API, AIA CAs API, and 40 more. Tagged areas include Company, Cybersecurity, Identity, Active Directory, and Attack Path Management.


  The SpecterOps catalog on APIs.io includes 1 Spectral governance ruleset.


  SpecterOps'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 32 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: SpecterOps API Rules
  rule_count: 68
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 14
  slug: specterops-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 52.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.41
  coverage:
    artifact_dirs: 38
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 58.2
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 57.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 43
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/specterops/specterops-2026-08-17T082020.png
security:
- kind: authentication
  name: SpecterOps Authentication
  slug: specterops-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: SpecterOps Domain Security
  slug: specterops-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SpecterOps Vulnerability Disclosure
  slug: specterops-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: SpecterOps Trust Center
  slug: specterops-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, FedRAMP, GDPR
skill_count: 3
skills:
- name: Ingest collection data and run analysis
  slug: specterops-ingest-and-analyze
  url: https://artifacts.apis.io/specterops/skills/specterops-ingest-and-analyze.md
- name: Create and manage API tokens
  slug: specterops-manage-api-tokens
  url: https://artifacts.apis.io/specterops/skills/specterops-manage-api-tokens.md
- name: Run a Cypher query against the BloodHound graph
  slug: specterops-run-cypher-query
  url: https://artifacts.apis.io/specterops/skills/specterops-run-cypher-query.md
slug: specterops
tags:
- Company
- Cybersecurity
- Identity
- Active Directory
- Attack Path Management
- Offensive Security
- Graph
- Blood Hound
website: https://specterops.io/
---
