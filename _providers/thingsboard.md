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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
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
- acting_count: 213
  human_in_the_loop: 6
  name: ThingsBoard Agentic Access
  operation_count: 491
  slug: thingsboard-agentic-access
  summary_line: 491 operations · 213 acting · 6 human-in-the-loop
api_count: 16
apis:
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Admin
  name: ThingsBoard Admin Controller API
  phrasing_intents:
  - id: saveAdminSettings
    intent: Save platform administration settings
    question: How do I change the platform's general settings, like mail or security?
  - id: sendTestSms
    intent: Send a test SMS to the admin
    question: Can I test the SMS provider settings by sending a message to the system administrator?
  - id: sendTestMail
    intent: Send a test email to the admin
    question: Can I send a test email to the system administrator to verify mail settings?
  - id: getSecuritySettings
    intent: Get the platform's security settings
    question: What password policy and login limits are configured for the platform?
  - id: saveSecuritySettings
    intent: Update the platform's security settings
    question: How do I change the maximum failed login attempts before accounts are locked?
  - id: getRepositorySettings
    intent: Get the Git repository settings
    question: What Git repository URI and branch are configured for the platform?
  - id: saveRepositorySettings
    intent: Set the Git repository settings
    question: How do I point the platform at a Git repository for auto commits?
  - id: deleteRepositorySettings
    intent: Remove the Git repository settings
    question: Can I clear the Git repository settings entirely?
  phrasing_ops: 24
  slug: thingsboard-admin-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Ai Model
  name: ThingsBoard AI Model Controller API
  phrasing_intents:
  - id: getAiModels
    intent: List AI models
    question: Which AI models are available for my tenant?
  - id: saveAiModel
    intent: Create or update an AI model
    question: How do I register a new AI model with ThingsBoard?
  - id: sendChatRequest
    intent: Ask a question of an AI chat model
    question: Can I send a prompt to an AI chat model and get an answer?
  - id: getAiModelById
    intent: Get an AI model
    question: What configuration does a specific AI model have?
  - id: deleteAiModelById
    intent: Delete an AI model
    question: How do I remove an AI model I no longer use?
  phrasing_ops: 5
  slug: thingsboard-ai-model-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Alarm Comment
  name: ThingsBoard Alarm Comment Controller API
  phrasing_intents:
  - id: getAlarmComments
    intent: List comments on an alarm
    question: What has been written on an alarm so far?
  - id: saveAlarmComment
    intent: Comment on an alarm
    question: How do I add a note to an alarm?
  - id: deleteAlarmComment
    intent: Delete an alarm comment
    question: How do I remove a comment from an alarm?
  phrasing_ops: 3
  slug: thingsboard-alarm-comment-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Alarm
  name: ThingsBoard Alarm Controller API
  phrasing_intents:
  - id: saveAlarm
    intent: Create or update an alarm
    question: How do I raise a new alarm on a device?
  - id: clearAlarm
    intent: Clear an alarm
    question: How do I clear an alarm that has been resolved?
  - id: assignAlarm
    intent: Assign an alarm to a user
    question: How do I assign an alarm to a technician?
  - id: ackAlarm
    intent: Acknowledge an alarm
    question: How do I acknowledge an alarm so it stops pinging?
  - id: getAllAlarmsV2
    intent: List alarms for the current user
    question: What alarms are open for me to handle?
  - id: getAlarmsV2
    intent: List alarms for an entity
    question: What alarms are raised on a particular device?
  - id: getAllAlarms
    intent: List alarms for the current user (legacy)
    question: Which alarms does the legacy alarms endpoint return for me?
  - id: getAlarms
    intent: List alarms on an entity with paging and filters
    question: What alarms has a particular device or asset raised, page by page?
  phrasing_ops: 14
  slug: thingsboard-alarm-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Api Key
  name: ThingsBoard API Key Controller API
  phrasing_intents:
  - id: enableApiKey
    intent: Enable or disable an API key
    question: How do I turn an API key on or off?
  - id: updateApiKeyDescription
    intent: Update an API key's description
    question: How do I change the note on an API key?
  - id: saveApiKey
    intent: Create an API key for a user
    question: How do I generate a new API key for a user?
  - id: getUserApiKeys
    intent: List a user's API keys
    question: Which API keys does a user own?
  - id: deleteApiKey
    intent: Delete an API key
    question: How do I permanently remove an API key?
  phrasing_ops: 5
  slug: thingsboard-api-key-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Asset
  name: ThingsBoard Asset Controller API
  phrasing_intents:
  - id: assignAssetToEdge
    intent: Assign an asset to an edge
    question: How do I push an asset onto an edge device?
  - id: unassignAssetFromEdge
    intent: Unassign an asset from an edge
    question: How do I remove an asset from an edge?
  - id: assignAssetToCustomer
    intent: Assign an asset to a customer
    question: How do I give a customer access to an asset?
  - id: assignAssetToPublicCustomer
    intent: Make an asset publicly available
    question: How do I share an asset with anyone on the web?
  - id: getAssetsByIds
    intent: Get assets by ID
    question: How do I fetch several assets by their IDs at once?
  - id: findByQuery_4
    intent: Find assets related to an entity
    question: How do I find assets that a device contains or manages?
  - id: saveAsset
    intent: Create or update an asset
    question: How do I create a new asset with a name and type?
  - id: processAssetsBulkImport
    intent: Import assets from a CSV file
    question: How do I bulk import assets from a CSV file?
  phrasing_ops: 18
  slug: thingsboard-asset-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Asset Profile
  name: ThingsBoard Asset Profile Controller API
  phrasing_intents:
  - id: saveAssetProfile
    intent: Create or update an asset profile
    question: How do I create a default asset profile for my assets?
  - id: setDefaultAssetProfile
    intent: Make an asset profile the default
    question: How do I make a specific asset profile the default for new assets?
  - id: getAssetProfiles
    intent: List asset profiles
    question: Which asset profiles exist in my tenant?
  - id: getAssetProfileInfos
    intent: Get asset profile info by id
    question: Can I fetch lightweight info for several asset profiles at once?
  - id: getAssetProfileInfoById
    intent: Get one asset profile info
    question: What is the name and description of a single asset profile?
  - id: getDefaultAssetProfileInfo
    intent: Get the default asset profile info
    question: Which asset profile is the default for my tenant?
  - id: getAssetProfileById
    intent: Get an asset profile
    question: Can I fetch the full asset profile object for an asset profile?
  - id: deleteAssetProfile
    intent: Delete an asset profile
    question: How do I delete an asset profile that is still referenced by assets?
  phrasing_ops: 9
  slug: thingsboard-asset-profile-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Audit Log
  name: ThingsBoard Audit Log Controller API
  phrasing_intents:
  - id: getAuditLogs
    intent: List audit logs for the tenant
    question: Who changed what across the whole tenant?
  - id: getAuditLogsByUserId
    intent: List audit logs for one user
    question: What did a particular user do in ThingsBoard?
  - id: getAuditLogsByEntityId
    intent: List audit logs for one entity
    question: What happened to a specific device or asset over time?
  - id: getAuditLogsByCustomerId
    intent: List audit logs for a customer's entities
    question: What did users do with the devices and assets belonging to a customer?
  phrasing_ops: 4
  slug: thingsboard-audit-log-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  conformant_ops: 0
  description: Auth
  name: ThingsBoard Auth Controller API
  phrasing_intents:
  - id: checkResetToken
    intent: Check a password reset token
    question: How do I check whether a password reset token is still valid?
  - id: resetPassword
    intent: Set a new password with a reset token
    question: How do I actually change my password using a reset token?
  - id: requestResetPasswordByEmail
    intent: Request a password reset email
    question: How do I request a password reset email for a user?
  - id: checkActivateToken
    intent: Check an account activation token
    question: How do I check whether an account activation token is valid?
  - id: activateUser
    intent: Activate an account with a token
    question: How do I activate a new user account with an activation token?
  - id: logout
    intent: Log out the current user
    question: How do I record a user logout for audit logs?
  - id: changePassword
    intent: Change the current user's password
    question: How do I change my own password?
  - id: getUserPasswordPolicy
    intent: Get the user password policy
    question: What are the password requirements for the current user?
  phrasing_ops: 9
  slug: thingsboard-auth-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Calculated Field
  name: ThingsBoard Calculated Field Controller API
  phrasing_intents:
  - id: saveCalculatedField
    intent: Create or update a calculated field
    question: How do I create a calculated field that computes a derived value from telemetry?
  - id: testScript_1
    intent: Test a calculated field script
    question: How do I test a calculated field expression against sample telemetry?
  - id: getCalculatedFieldsByEntityId
    intent: List calculated fields on an entity
    question: Which calculated fields are defined on a device or asset?
  - id: getCalculatedFields
    intent: List tenant calculated fields
    question: What calculated fields exist across my tenant?
  - id: getCalculatedFieldNames
    intent: List calculated field names of a type
    question: What calculated field names are available for a given type?
  - id: getCalculatedFieldById
    intent: Get a calculated field
    question: How do I read one calculated field's configuration?
  - id: deleteCalculatedField
    intent: Delete a calculated field
    question: How do I remove a calculated field I no longer need?
  - id: getLatestCalculatedFieldDebugEvent
    intent: Get the latest debug event for a calculated field
    question: What went wrong when a calculated field last ran?
  phrasing_ops: 8
  slug: thingsboard-calculated-field-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Component Descriptor
  name: ThingsBoard Component Descriptor Controller API
  phrasing_intents:
  - id: getComponentDescriptorsByTypes
    intent: List rule node descriptors for types
    question: Which rule nodes of type ENRICHMENT or FILTER are available for my rule chains?
  - id: getComponentDescriptorsByType
    intent: Get rule node descriptors for one type
    question: What configuration does the Save Timeseries rule node accept?
  - id: getComponentDescriptorByClazz
    intent: Get a rule node descriptor by class name
    question: Can I look up a rule node descriptor by its class name?
  phrasing_ops: 3
  slug: thingsboard-component-descriptor-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Customer
  name: ThingsBoard Customer Controller API
  phrasing_intents:
  - id: saveCustomer
    intent: Create or update a customer
    question: How do I create a customer for a tenant?
  - id: getTenantCustomer
    intent: Find a tenant customer by title
    question: How do I find a customer by its title?
  - id: getCustomers
    intent: Get several customers by ID
    question: How do I fetch a batch of customers by their IDs?
  - id: getCustomerById
    intent: Get a customer
    question: How do I look up one customer by its ID?
  - id: deleteCustomer
    intent: Delete a customer and its users
    question: How do I delete a customer and all its users?
  - id: getCustomerTitleById
    intent: Get a customer's title
    question: What is the title of a customer?
  - id: getShortCustomerInfoById
    intent: Get a customer's title and public flag
    question: Is a customer public?
  phrasing_ops: 7
  slug: thingsboard-customer-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Dashboard
  name: ThingsBoard Dashboard Controller API
  phrasing_intents:
  - id: getTenantHomeDashboardInfo
    intent: Get the tenant's home dashboard info
    question: Which dashboard is set as the home dashboard for my tenant?
  - id: setTenantHomeDashboardInfo
    intent: Set the tenant's home dashboard
    question: How do I make a dashboard the tenant's home dashboard?
  - id: assignDashboardToEdge
    intent: Assign a dashboard to an edge
    question: How do I push a dashboard to an edge device?
  - id: unassignDashboardFromEdge
    intent: Unassign a dashboard from an edge
    question: How do I remove a dashboard from an edge?
  - id: saveDashboard
    intent: Create or update a dashboard
    question: How do I create a new dashboard with a title and configuration?
  - id: updateDashboardCustomers
    intent: Replace the customers a dashboard is assigned to
    question: How do I replace the list of customers a dashboard is assigned to?
  - id: removeDashboardCustomers
    intent: Remove customers from a dashboard's assignment
    question: How do I remove specific customers from a dashboard without losing the others?
  - id: addDashboardCustomers
    intent: Add customers to a dashboard's assignment
    question: How do I add new customers to a dashboard without removing the existing ones?
  phrasing_ops: 24
  slug: thingsboard-dashboard-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Device Connectivity
  name: ThingsBoard Device Connectivity Controller API
  phrasing_intents:
  - id: downloadServerCertificate
    intent: Download a device connectivity server certificate
    question: Where do I get the server certificate for a device protocol like MQTT or CoAP?
  - id: getDevicePublishTelemetryCommands
    intent: Get telemetry publish commands for a device
    question: What commands does a device need to publish its telemetry?
  - id: downloadGatewayDockerCompose
    intent: Download a gateway's generated docker-compose.yml
    question: How do I download the docker-compose.yml file generated for a device gateway?
  phrasing_ops: 3
  slug: thingsboard-device-connectivity-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Device
  name: ThingsBoard Device Controller API
  phrasing_intents:
  - id: assignDeviceToTenant
    intent: Assign a device to a tenant
    question: How do I make a tenant able to reassign a device to a customer?
  - id: assignDeviceToEdge
    intent: Assign a device to an Edge
    question: How do I assign an existing device to an Edge instance?
  - id: unassignDeviceFromEdge
    intent: Unassign a device from an Edge
    question: How do I remove a device from an Edge so it can be reassigned?
  - id: getDevicesByIds
    intent: Get devices by ID
    question: How do I fetch several devices by their IDs at once?
  - id: findByQuery_3
    intent: Find devices related to an entity
    question: Which devices are managed by a specific entity?
  - id: saveDevice
    intent: Create or update a device
    question: How do I create a new device with a device profile?
  - id: updateDeviceCredentials
    intent: Update a device's credentials
    question: How do I change a device's access token or MQTT credentials?
  - id: processDevicesBulkImport
    intent: Import devices from a CSV file
    question: How do I bulk import many devices from a CSV file?
  phrasing_ops: 25
  slug: thingsboard-device-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Device Profile
  name: ThingsBoard Device Profile Controller API
  phrasing_intents:
  - id: saveDeviceProfile
    intent: Create or update a device profile
    question: How do I create a device profile that devices can connect with?
  - id: setDefaultDeviceProfile
    intent: Make a device profile the default
    question: How do I make one device profile the default for devices that don't specify one?
  - id: getDeviceProfiles
    intent: List device profiles
    question: Which device profiles have we defined for our devices?
  - id: getDeviceProfileInfos
    intent: Look up device profile info by id
    question: Can I fetch lightweight info for several device profiles at once?
  - id: getDeviceProfileInfoById
    intent: Get lightweight device profile info
    question: What transport type and default rule chain does a device profile use?
  - id: getDefaultDeviceProfileInfo
    intent: Get the default device profile info
    question: Which device profile is used for devices that don't have one set?
  - id: getDeviceProfileById
    intent: Get a full device profile
    question: Can I read the complete device profile with its rule chains and queues?
  - id: deleteDeviceProfile
    intent: Delete a device profile
    question: How do I delete a device profile?
  phrasing_ops: 11
  slug: thingsboard-device-profile-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Domain
  name: ThingsBoard Domain Controller API
  phrasing_intents:
  - id: updateOauth2Clients_1
    intent: Update a domain's OAuth2 clients
    question: How do I change the OAuth2 clients configured for a domain?
  - id: saveDomain
    intent: Create or update a domain
    question: How do I create a new domain for my ThingsBoard setup?
  - id: getTenantDomainInfos
    intent: List domains in the tenant
    question: Which domains exist in my ThingsBoard tenant?
  - id: getDomainInfoById
    intent: Get a domain's information
    question: What are the details of a specific domain?
  - id: deleteDomain
    intent: Delete a domain
    question: How do I delete a domain I no longer need?
  phrasing_ops: 5
  slug: thingsboard-domain-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Edge
  name: ThingsBoard Edge Controller API
  phrasing_intents:
  - id: getEdges
    intent: Get edges by id
    question: How do I fetch several edges by their ids at once?
  - id: findByQuery_2
    intent: Find edges related to an entity
    question: Which edges manage a given device or entity?
  - id: saveEdge
    intent: Create or update an edge
    question: How do I create an edge with a routing key and secret?
  - id: setEdgeRootRuleChain
    intent: Set an edge's root rule chain
    question: How do I change the root rule chain on an edge?
  - id: syncEdge
    intent: Sync an edge with the cloud
    question: How do I force an edge to sync its entities with the cloud?
  - id: processEdgesBulkImport
    intent: Import edges from a CSV file
    question: Can I bulk import edges from a CSV file?
  - id: assignEdgeToCustomer
    intent: Assign an edge to a customer
    question: How do I assign an edge to a customer so they can see it?
  - id: assignEdgeToPublicCustomer
    intent: Make an edge publicly available
    question: How do I make an edge dashboard viewable by anyone without logging in?
  phrasing_ops: 22
  slug: thingsboard-edge-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Edge Event
  name: ThingsBoard Edge Event Controller API
  phrasing_intents:
  - id: getEdgeEvents
    intent: List events generated by an edge device
    question: What events has my edge device generated?
  phrasing_ops: 1
  slug: thingsboard-edge-event-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Entities Version Control
  name: ThingsBoard Entities Version Control Controller API
  phrasing_intents:
  - id: listVersions
    intent: List all entity versions across branches
    question: Which versions exist across every entity type in a branch?
  - id: saveEntitiesVersion
    intent: Save a new version of entities
    question: How do I commit a new version of my devices and dashboards?
  - id: loadEntitiesVersion
    intent: Load a saved version of entities
    question: How do I restore a saved version of my devices?
  - id: getVersionCreateRequestStatus
    intent: Check a version create request
    question: Did my version create request finish?
  - id: listEntityTypeVersions
    intent: List versions of one entity type
    question: What versions exist for devices in a branch?
  - id: listEntityVersions
    intent: List versions of one entity
    question: Which versions exist for a specific device?
  - id: getEntityDataInfo
    intent: Check what a version contains
    question: Does a saved version include relations, attributes or credentials?
  - id: listAllEntitiesAtVersion
    intent: List every entity at a version
    question: What entities existed at a given version?
  phrasing_ops: 12
  slug: thingsboard-entities-version-control-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Entity Query
  name: ThingsBoard Entity Query Controller API
  phrasing_intents:
  - id: findEntityDataByQuery
    intent: Query entities with their attributes and telemetry
    question: How do I get the latest attribute and telemetry values for all devices matching a filter?
  - id: findAvailableEntityKeysByQuery
    intent: List telemetry and attribute keys for a query
    question: Which telemetry and attribute keys exist on devices matching a filter?
  - id: countEntitiesByQuery
    intent: Count entities matching a query
    question: How many devices match a given filter?
  - id: processSystemEdqsRequest
    intent: Process a system EDQS request
    question: How do I sync EDQS data with the system?
  - id: findAlarmDataByQuery
    intent: Query alarms with their entity data
    question: How do I get the latest alarm data along with the device it came from?
  - id: countAlarmsByQuery
    intent: Count alarms matching a query
    question: How many alarms of a given severity exist?
  - id: getEdqsState
    intent: Get the EDQS state
    question: Is EDQS currently enabled?
  phrasing_ops: 7
  slug: thingsboard-entity-query-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Entity Relation
  name: ThingsBoard Entity Relation Controller API
  phrasing_intents:
  - id: saveRelationV2
    intent: Create a relation between two entities (v2)
    question: How do I create a relation between two devices using the v2 endpoint?
  - id: deleteRelationV2
    intent: Delete a relation between two entities (v2)
    question: How do I remove a relation between two devices with the v2 endpoint?
  - id: findByTo
    intent: List relations to an entity (v2)
    question: Which relations point to a given device?
  - id: findByQuery
    intent: Find entities related to an entity (v2)
    question: How do I find all devices related to a gateway?
  - id: deleteRelations
    intent: Delete common relations from an entity (v2)
    question: How do I remove all common relations from a device?
  - id: findInfoByTo
    intent: List relations going to an entity
    question: What relations point to a particular device or asset?
  - id: findInfoByQuery
    intent: Find related entity info (v2)
    question: How do I get relation info for all devices a gateway manages?
  - id: getRelation
    intent: Get a relation between two entities (v2)
    question: Is there a relation between two specific devices?
  phrasing_ops: 10
  slug: thingsboard-entity-relation-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Entity View
  name: ThingsBoard Entity View Controller API
  phrasing_intents:
  - id: getEntityViewsByIds
    intent: Get entity views by id
    question: Can I fetch several entity views at once by their ids?
  - id: findByQuery_1
    intent: Find entity views related to an entity
    question: Which entity views are linked to a given device or asset?
  - id: saveEntityView
    intent: Create or update an entity view
    question: How do I create a new entity view for a device?
  - id: assignEntityViewToEdge
    intent: Assign an entity view to an edge
    question: How do I push an entity view down to an edge device?
  - id: unassignEntityViewFromEdge
    intent: Unassign an entity view from an edge
    question: How do I stop an edge from using a particular entity view?
  - id: assignEntityViewToCustomer
    intent: Assign an entity view to a customer
    question: How do I share an entity view with a customer?
  - id: assignEntityViewToPublicCustomer
    intent: Make an entity view public
    question: Can I make an entity view available to anyone on the web?
  - id: getTenantEntityViews
    intent: Get a tenant entity view by name
    question: How do I look up a tenant entity view by its name?
  phrasing_ops: 17
  slug: thingsboard-entity-view-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Event
  name: ThingsBoard Event Controller API
  phrasing_intents:
  - id: getEvents
    intent: List events for an entity (deprecated)
    question: How do I list all events for a device or other entity with the older deprecated call?
  - id: getEvents_1
    intent: List events for an entity by filter
    question: How do I list events for a device filtered by a specific event filter?
  - id: clearEvents
    intent: Clear events for an entity
    question: How do I clear all events for a device?
  - id: getEvents_2
    intent: List events for a device or user
    question: What events were recorded for one device?
  phrasing_ops: 4
  slug: thingsboard-event-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Image
  name: ThingsBoard Image Controller API
  phrasing_intents:
  - id: downloadImage
    intent: Download a tenant or system image
    question: How do I download a background image I uploaded to a dashboard?
  - id: updateImage
    intent: Replace a tenant or system image
    question: How do I upload a new file for an existing dashboard image?
  - id: deleteImage
    intent: Delete a tenant or system image
    question: How do I remove a dashboard background image?
  - id: updateImagePublicStatus
    intent: Make an image public or private
    question: How do I share an image uploaded to ThingsBoard with all users?
  - id: getImageInfo
    intent: Get a tenant or system image's metadata
    question: What title and type does a dashboard image have?
  - id: updateImageInfo
    intent: Update a tenant or system image's metadata
    question: How do I change the title or description of a dashboard image?
  - id: importImage
    intent: Import an image from a link or data
    question: How do I import an image from a URL into a dashboard?
  - id: uploadImage
    intent: Upload an image file
    question: How do I upload a new image file for a dashboard?
  phrasing_ops: 12
  slug: thingsboard-image-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Job
  name: ThingsBoard Job Controller API
  phrasing_intents:
  - id: reprocessJob
    intent: Reprocess a failed job
    question: How do I retry a job that failed?
  - id: cancelJob
    intent: Cancel a job
    question: How do I cancel a job that is still running?
  - id: getJobs
    intent: List scheduled jobs
    question: Which jobs are scheduled in ThingsBoard?
  - id: getJobById
    intent: Get a job
    question: What is the status of a specific job?
  - id: deleteJob
    intent: Delete a job
    question: How do I remove a job from the queue?
  phrasing_ops: 5
  slug: thingsboard-job-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Login
  name: ThingsBoard Login Endpoint API
  phrasing_intents:
  - id: postApiAuthLogin
    intent: Log in and get a JWT token
    question: How do I get a JWT token to call the ThingsBoard API?
  - id: postApiAuthToken
    intent: Refresh a JWT token
    question: Can I get a new JWT token without logging in again?
  phrasing_ops: 2
  slug: thingsboard-login-endpoint-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Lwm 2m
  name: ThingsBoard Lwm 2m Controller API
  phrasing_intents:
  - id: saveDeviceWithCredentials
    intent: Save LwM2M device credentials (deprecated)
    question: How do I register a device with LwM2M credentials using the deprecated endpoint?
  - id: getLwm2mBootstrapSecurityInfo
    intent: Get LwM2M bootstrap security settings
    question: What security settings does the LwM2M bootstrap server use?
  phrasing_ops: 2
  slug: thingsboard-lwm-2m-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Mail Config Template
  name: ThingsBoard Mail Config Template Controller API
  phrasing_intents:
  - id: getClientRegistrationTemplates_1
    intent: List mail config templates
    question: Which SMTP mail templates are available for my mail server?
  phrasing_ops: 1
  slug: thingsboard-mail-config-template-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Mobile App Bundle
  name: ThingsBoard Mobile App Bundle Controller API
  phrasing_intents:
  - id: updateOauth2Clients
    intent: Update OAuth2 clients on a mobile app bundle
    question: How do I change the OAuth2 clients configured on a mobile app bundle?
  - id: saveMobileAppBundle
    intent: Create or update a mobile app bundle
    question: How do I create a mobile app bundle that includes both Android and iOS apps?
  - id: getTenantMobileAppBundleInfos
    intent: List mobile app bundles
    question: Which mobile app bundles exist for my tenant?
  - id: getMobileAppBundleInfoById
    intent: Get a mobile app bundle
    question: What are the settings of one mobile app bundle?
  - id: deleteMobileAppBundle
    intent: Delete a mobile app bundle
    question: How do I delete a mobile app bundle?
  phrasing_ops: 5
  slug: thingsboard-mobile-app-bundle-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Mobile App
  name: ThingsBoard Mobile App Controller API
  phrasing_intents:
  - id: getTenantMobileApps
    intent: List mobile apps
    question: Which mobile apps are published for Android and iOS?
  - id: saveMobileApp
    intent: Create or update a mobile app
    question: How do I register a new mobile app for my tenant?
  - id: getLoginMobileInfo
    intent: Get login info for a mobile app
    question: What login info does my mobile app need to connect?
  - id: getUserMobileInfo
    intent: Get basic info for a user's mobile app
    question: What basic info is available for the mobile app I'm using?
  - id: getMobileAppById
    intent: Get a mobile app by ID
    question: How do I look up a mobile app by its ID?
  - id: deleteMobileApp
    intent: Delete a mobile app
    question: How do I remove a mobile app from my tenant?
  phrasing_ops: 6
  slug: thingsboard-mobile-app-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Notification
  name: ThingsBoard Notification Controller API
  phrasing_intents:
  - id: markAllNotificationsAsRead
    intent: Mark all my notifications as read
    question: How do I clear every unread notification at once?
  - id: markNotificationAsRead
    intent: Mark a notification as read
    question: How do I mark a single notification as read?
  - id: getNotificationSettings
    intent: Get the tenant's notification settings
    question: Which delivery methods are configured for my tenant?
  - id: saveNotificationSettings
    intent: Save the tenant's notification settings
    question: How do I configure how notifications are delivered?
  - id: getUserNotificationSettings
    intent: Get my notification preferences
    question: What notifications do I receive and how?
  - id: saveUserNotificationSettings
    intent: Save my notification preferences
    question: How do I change which notifications I get?
  - id: createNotificationRequest
    intent: Send a notification to targets
    question: How do I send a notification to a list of targets?
  - id: getNotificationRequestPreview
    intent: Preview a notification before sending
    question: What will a notification look like before I send it?
  phrasing_ops: 16
  slug: thingsboard-notification-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Notification Rule
  name: ThingsBoard Notification Rule Controller API
  phrasing_intents:
  - id: saveNotificationRule
    intent: Create or update a notification rule
    question: How do I send an email when a device goes offline?
  - id: getNotificationRules
    intent: List notification rules
    question: Which notification rules are set up on my ThingsBoard tenant?
  - id: getNotificationRuleById
    intent: Get a notification rule
    question: What trigger and recipients does a specific notification rule use?
  - id: deleteNotificationRule
    intent: Delete a notification rule
    question: How do I stop a notification rule from firing?
  phrasing_ops: 4
  slug: thingsboard-notification-rule-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Notification Target
  name: ThingsBoard Notification Target Controller API
  phrasing_intents:
  - id: saveNotificationTarget
    intent: Create or update a notification target
    question: How do I send notifications to a customer's users?
  - id: getRecipientsForNotificationTargetConfig
    intent: List recipients of a notification target
    question: Who will receive a notification sent by a given target?
  - id: getNotificationTargets
    intent: Get notification targets by id
    question: How do I fetch several notification targets by their ids?
  - id: getNotificationTargetById
    intent: Get a notification target
    question: What configuration does one notification target have?
  - id: deleteNotificationTargetById
    intent: Delete a notification target
    question: How do I remove a notification target?
  phrasing_ops: 5
  slug: thingsboard-notification-target-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Notification Template
  name: ThingsBoard Notification Template Controller API
  phrasing_intents:
  - id: saveNotificationTemplate
    intent: Create or update a notification template
    question: How do I create a template that sends a notification to Slack, email and SMS?
  - id: getNotificationTemplates
    intent: List notification templates
    question: What notification templates are available to send to users?
  - id: getNotificationTemplateById
    intent: Get a notification template
    question: How do I view the configuration of one notification template?
  - id: deleteNotificationTemplateById
    intent: Delete a notification template
    question: How do I delete a notification template I no longer use?
  - id: listSlackConversations
    intent: List Slack conversations
    question: Which Slack channels can I send notifications to?
  phrasing_ops: 5
  slug: thingsboard-notification-template-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: O Auth 2 Config Template
  name: ThingsBoard O Auth 2 Config Template Controller API
  phrasing_intents:
  - id: getClientRegistrationTemplates
    intent: List OAuth2 client registration templates
    question: Which OAuth2 client registration templates are configured for social login?
  - id: saveClientRegistrationTemplate
    intent: Create or update an OAuth2 client registration template
    question: How do I set up a new OAuth2 client registration template for a social login provider?
  - id: deleteClientRegistrationTemplate
    intent: Delete an OAuth2 client registration template
    question: How do I remove an OAuth2 client registration template?
  phrasing_ops: 3
  slug: thingsboard-o-auth-2-config-template-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: O Auth 2
  name: ThingsBoard O Auth 2 Controller API
  phrasing_intents:
  - id: saveOAuth2Client
    intent: Register an OAuth2 client for login
    question: How do I add a social login client so users can sign in with Google or GitHub?
  - id: getOAuth2Clients
    intent: List OAuth2 login clients for a domain
    question: Which OAuth2 clients are available for a given domain and port?
  - id: getLoginProcessingUrl
    intent: Get the OAuth2 login processing URL
    question: Where does the platform send the user after OAuth2 login?
  - id: getOAuth2ClientById
    intent: Get an OAuth2 client
    question: How do I view one OAuth2 client's settings?
  - id: deleteOauth2Client
    intent: Delete an OAuth2 client
    question: How do I remove an OAuth2 client I no longer use?
  - id: findTenantOAuth2ClientInfos
    intent: Get OAuth2 client info by ID
    question: Can I fetch OAuth2 client info for several IDs at once?
  phrasing_ops: 6
  slug: thingsboard-o-auth-2-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Ota Package
  name: ThingsBoard Ota Package Controller API
  phrasing_intents:
  - id: saveOtaPackageInfo
    intent: Create or update an OTA package
    question: How do I upload a firmware update package for over-the-air device updates?
  - id: getOtaPackageById
    intent: Get an OTA package with its data
    question: How do I fetch the full OTA package object including its data?
  - id: saveOtaPackageData
    intent: Save the firmware data of an OTA package
    question: How do I upload the actual firmware file to an OTA package?
  - id: deleteOtaPackage
    intent: Delete an OTA package
    question: How do I remove an OTA package I no longer distribute?
  - id: getOtaPackages
    intent: List over-the-air update packages
    question: What OTA packages are available to my tenant?
  - id: getOtaPackages_1
    intent: List OTA packages by type and device profile
    question: What OTA packages of a given type exist for a device profile?
  - id: downloadOtaPackage
    intent: Download an OTA package
    question: How do I download the firmware file of an OTA package?
  - id: getOtaPackageInfoById
    intent: Get an OTA package's info
    question: How do I get the title, version and checksum of an OTA package without its data?
  phrasing_ops: 8
  slug: thingsboard-ota-package-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Qr Code Settings
  name: ThingsBoard Qr Code Settings Controller API
  phrasing_intents:
  - id: getQrCodeSettings
    intent: Get the mobile app QR code settings
    question: What QR code settings are configured for the ThingsBoard mobile app?
  - id: saveQrCodeSettings
    intent: Set the mobile app QR code settings
    question: How do I change the Android and iOS app links shown in the mobile app QR code?
  - id: getApplicationRedirect
    intent: Get the QR code redirect for a user agent
    question: Where does a mobile browser get redirected when it scans a QR code?
  - id: getUserTokenByMobileSecret
    intent: Get a user token from a mobile secret
    question: How do I exchange a short-lived mobile secret for a user token?
  - id: getMobileAppDeepLink
    intent: Get the deep link to the mobile app
    question: What deep link opens the ThingsBoard mobile app for a user?
  - id: getAssetLinks
    intent: Get Android App Association file
    question: Where are the Android App Association file and digital asset links?
  - id: getAppleAppSiteAssociation
    intent: Get iOS App Association file
    question: Where are the iOS App Association file and universal links?
  phrasing_ops: 7
  slug: thingsboard-qr-code-settings-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Queue
  name: ThingsBoard Queue Controller API
  phrasing_intents:
  - id: getTenantQueuesByServiceType
    intent: List queues for a service type
    question: Which queues are registered for the rule engine service type?
  - id: saveQueue
    intent: Create or update a queue
    question: How do I create a new queue for the rule engine?
  - id: getQueueById
    intent: Get a queue by ID
    question: What topic and partitions does a specific queue have?
  - id: deleteQueue
    intent: Delete a queue
    question: How do I remove a queue I no longer need?
  - id: getQueueByName
    intent: Get a queue by name
    question: How do I look up a queue's details by its name, not its ID?
  phrasing_ops: 5
  slug: thingsboard-queue-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Queue Stats
  name: ThingsBoard Queue Stats Controller API
  phrasing_intents:
  - id: getQueueStatsByIds
    intent: Get queue statistics for several queues
    question: How do I see the queue stats for several services at once?
  - id: getQueueStatsById
    intent: Retrieve a single queue stats entity by ID
    question: What are the details of one specific queue stats entity when I know its ID?
  phrasing_ops: 2
  slug: thingsboard-queue-stats-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Rpc V 1
  name: ThingsBoard Rpc V 1 Controller API
  phrasing_intents:
  - id: handleTwoWayDeviceRPCRequest_1
    intent: Send a two-way RPC request to a device
    question: How do I send a request to a device that needs a response back?
  - id: handleOneWayDeviceRPCRequest_1
    intent: Send a one-way RPC request to a device
    question: How do I send a command to a device without waiting for a reply?
  phrasing_ops: 2
  slug: thingsboard-rpc-v-1-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Rpc V 2
  name: ThingsBoard Rpc V 2 Controller API
  phrasing_intents:
  - id: handleTwoWayDeviceRPCRequest
    intent: Send a two-way RPC request to a device
    question: How do I call a method on a device and wait for its response?
  - id: handleOneWayDeviceRPCRequest
    intent: Send a one-way RPC request to a device
    question: Can I send a method call to a device without waiting for a reply?
  - id: getPersistedRpc
    intent: Get a persistent RPC request
    question: What is the status of a persistent RPC I sent earlier?
  - id: deleteRpc
    intent: Delete a persistent RPC request
    question: How do I remove a persistent RPC request?
  - id: getPersistedRpcByDevice
    intent: List persistent RPCs for a device
    question: Which RPCs have been sent to a particular device?
  phrasing_ops: 5
  slug: thingsboard-rpc-v-2-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Rule Chain
  name: ThingsBoard Rule Chain Controller API
  phrasing_intents:
  - id: importRuleChains
    intent: Import rule chains from a JSON file
    question: How do I bulk import rule chains into ThingsBoard?
  - id: saveRuleChain
    intent: Create or update a rule chain
    question: How do I create a new rule chain for my tenant?
  - id: setRootRuleChain
    intent: Make a rule chain the root rule chain
    question: How do I make a rule chain the default root chain for all devices?
  - id: setEdgeTemplateRootRuleChain
    intent: Make a rule chain the edge template root
    question: How do I set a rule chain as the default root for new edge devices?
  - id: setAutoAssignToEdgeRuleChain
    intent: Auto-assign a rule chain to new edges
    question: How do I automatically assign a rule chain to every new edge device?
  - id: unsetAutoAssignToEdgeRuleChain
    intent: Stop auto-assigning a rule chain to new edges
    question: How do I stop a rule chain from being auto-assigned to new edges?
  - id: testScript
    intent: Dry-run a rule node script function
    question: How do I dry-run a rule node script against a sample message and see its output?
  - id: saveRuleChainMetaData
    intent: Update a rule chain's node connections
    question: How do I change the nodes and connections of an existing rule chain?
  phrasing_ops: 22
  slug: thingsboard-rule-chain-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Rule Engine
  name: ThingsBoard Rule Engine Controller API
  phrasing_intents:
  - id: handleRuleEngineRequest
    intent: Push a message from a device to the rule engine
    question: How can my app send a message to a device's rule chain through the REST API?
  - id: handleRuleEngineRequest_1
    intent: Push a timed message to the rule engine
    question: Can I set a timeout when sending a message to a device's rule engine?
  - id: handleRuleEngineRequest_2
    intent: Push a message to a specific rule engine queue
    question: Can I dispatch a device message to a named queue instead of the default rule engine queue?
  - id: handleRuleEngineRequest_3
    intent: Send a message as the current user to the rule engine
    question: Can I push a message to the rule engine using my own user credentials?
  phrasing_ops: 4
  slug: thingsboard-rule-engine-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Sign Up
  name: ThingsBoard Sign Up Controller API
  phrasing_intents:
  - id: acceptPrivacyPolicy
    intent: Accept the privacy policy
    question: How do I accept the privacy policy before signing up?
  - id: signUp
    intent: Sign up a new user
    question: How do I register a new user through the no-auth sign-up endpoint?
  - id: resendEmailActivation
    intent: Resend the email activation link
    question: How do I resend the activation email to a user who never got it?
  - id: activateUserByEmailCode
    intent: Activate a user by email activation code
    question: How do I activate a user account using the code from their email?
  - id: privacyPolicyAccepted
    intent: Check whether the privacy policy has been accepted
    question: Has the privacy policy been accepted yet?
  - id: getRecaptchaPublicKey
    intent: Get the reCAPTCHA public key
    question: Where do I get the reCAPTCHA public key for the sign-up form?
  - id: getRecaptchaParams
    intent: Get reCAPTCHA parameters for sign-up
    question: What reCAPTCHA parameters are needed to render the sign-up captcha?
  - id: mobileLogin
    intent: Log in a mobile app user
    question: How does a mobile app log in a user without a password?
  phrasing_ops: 10
  slug: thingsboard-sign-up-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Tb Resource
  name: ThingsBoard Tb Resource Controller API
  phrasing_intents:
  - id: updateResourceInfo
    intent: Update a resource's metadata
    question: How do I change the title or key of an existing resource?
  - id: updateResourceData
    intent: Replace a resource's file data
    question: How do I upload a new file for a resource?
  - id: getResources
    intent: Get resource info for a list of IDs
    question: How do I fetch the info for several resources at once?
  - id: saveResource
    intent: Create or update a resource
    question: How do I upload a new resource file and metadata?
  - id: uploadResource
    intent: Upload a resource file
    question: How do I upload a file to become a new resource?
  - id: downloadResourceIfChanged
    intent: Download a resource if it changed
    question: How do I download a resource only if it changed since my last fetch?
  - id: getResourceInfo
    intent: Get a resource's info by type, scope and key
    question: How do I get the info for a resource without its file?
  - id: getResourceById
    intent: Get a resource by ID
    question: How do I fetch a resource's full object by its ID?
  phrasing_ops: 18
  slug: thingsboard-tb-resource-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Telemetry
  name: ThingsBoard Telemetry Controller API
  phrasing_intents:
  - id: saveEntityAttributesV1
    intent: Save attributes on an entity by scope
    question: How do I set attributes on a device or user entity by scope?
  - id: deleteEntityAttributes
    intent: Delete attributes from an entity by scope
    question: How do I remove attributes from a device by scope?
  - id: saveEntityTelemetry
    intent: Save time series telemetry for an entity
    question: How do I send sensor readings as time series telemetry?
  - id: saveEntityTelemetryWithTTL
    intent: Save time series telemetry with a TTL
    question: How do I send telemetry that expires after a set time?
  - id: saveEntityAttributesV2
    intent: Save attributes on an entity by scope
    question: How do I create or overwrite key-value attributes on an entity within a specific scope?
  - id: saveDeviceAttributes
    intent: Save attributes on a device
    question: How do I set attributes on a device?
  - id: deleteDeviceAttributes
    intent: Delete attributes from a device
    question: How do I remove attributes from a device?
  - id: getLatestTimeseries
    intent: Get time series telemetry for a time range
    question: How do I get a device's temperature readings over a time range?
  phrasing_ops: 14
  slug: thingsboard-telemetry-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Tenant
  name: ThingsBoard Tenant Controller API
  phrasing_intents:
  - id: saveTenant
    intent: Create or update a tenant
    question: How do I create a new tenant with a title and email?
  - id: getTenantsByIds
    intent: Get tenants by ID
    question: How do I fetch several tenants at once by their IDs?
  - id: getTenantInfos
    intent: List tenants with profile names
    question: Which tenants have which tenant profile names?
  - id: getTenantById
    intent: Get a tenant
    question: How do I look up a single tenant by ID?
  - id: deleteTenant
    intent: Delete a tenant and everything under it
    question: How do I delete a tenant and all its customers, devices and rule chains?
  - id: getTenantInfoById
    intent: Get a tenant with its profile name
    question: What tenant profile name does a given tenant have?
  phrasing_ops: 6
  slug: thingsboard-tenant-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Tenant Profile
  name: ThingsBoard Tenant Profile Controller API
  phrasing_intents:
  - id: saveTenantProfile
    intent: Create or update a tenant profile
    question: How do I set up API limits for a new tenant profile?
  - id: setDefaultTenantProfile
    intent: Make a tenant profile the default
    question: How do I promote an existing tenant profile to be the platform default in ThingsBoard?
  - id: getTenantProfiles
    intent: List tenant profiles
    question: Which tenant profiles are registered on the platform?
  - id: getTenantProfileInfos
    intent: List tenant profile info objects
    question: What tenant profile info objects exist without their full configuration?
  - id: getTenantProfileInfoById
    intent: Get a tenant profile info object
    question: What is the name of a specific tenant profile?
  - id: getDefaultTenantProfileInfo
    intent: Get the default tenant profile info
    question: Which tenant profile is set as the default?
  - id: getTenantProfileById
    intent: Get a tenant profile
    question: How do I read the full configuration of a tenant profile?
  - id: deleteTenantProfile
    intent: Delete a tenant profile
    question: How do I delete a tenant profile I no longer use?
  phrasing_ops: 8
  slug: thingsboard-tenant-profile-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Trendz
  name: ThingsBoard Trendz Controller API
  phrasing_intents:
  - id: getTrendzSettings
    intent: Get Trendz settings
    question: Is Trendz enabled for my tenant?
  - id: saveTrendzSettings
    intent: Save Trendz settings
    question: How do I turn Trendz on or off?
  phrasing_ops: 2
  slug: thingsboard-trendz-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Two Factor Auth Config
  name: ThingsBoard Two Factor Auth Config Controller API
  phrasing_intents:
  - id: updateTwoFaAccountConfig
    intent: Update the 2FA settings for a provider type
    question: How do I change the 2FA settings for a specific provider type?
  - id: verifyAndSaveTwoFaAccountConfig
    intent: Verify and save a submitted 2FA config
    question: How do I confirm a submitted 2FA configuration with a verification code?
  - id: deleteTwoFaAccountConfig
    intent: Delete a 2FA config for a provider type
    question: How do I remove a 2FA provider from my account?
  - id: getPlatformTwoFaSettings
    intent: Get the platform's 2FA settings
    question: Which 2FA providers are allowed across the platform?
  - id: savePlatformTwoFaSettings
    intent: Save the platform's 2FA settings
    question: How do I allow only certain 2FA providers for the whole platform?
  - id: submitTwoFaAccountConfig
    intent: Submit a 2FA config to prepare for verification
    question: How do I send a verification code for a new 2FA setup?
  - id: generateTwoFaAccountConfig
    intent: Generate a 2FA config template for a provider
    question: How do I get a QR code setup link for an authenticator app?
  - id: getAvailableTwoFaProviders_1
    intent: List 2FA providers available to the user
    question: Which 2FA providers can I use on this platform?
  phrasing_ops: 9
  slug: thingsboard-two-factor-auth-config-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Two Factor Auth
  name: ThingsBoard Two Factor Auth Controller API
  phrasing_intents:
  - id: requestTwoFaVerificationCode
    intent: Request a 2FA verification code
    question: How do I get a one-time code for two-factor authentication?
  - id: checkTwoFaVerificationCode
    intent: Submit a 2FA verification code
    question: How do I confirm the one-time code I received for 2FA?
  - id: authenticateByTwoFaConfigurationToken
    intent: Get tokens after 2FA setup
    question: After setting up 2FA, how do I get my access and refresh tokens?
  - id: getAvailableTwoFaProviders
    intent: List 2FA providers available to me
    question: Which two-factor authentication methods can I choose from?
  phrasing_ops: 4
  slug: thingsboard-two-factor-auth-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Ui Settings
  name: ThingsBoard UI Settings Controller API
  phrasing_intents:
  - id: getHelpBaseUrl
    intent: Get the base URL for UI help assets
    question: Where does the UI help content come from?
  phrasing_ops: 1
  slug: thingsboard-ui-settings-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Usage Info
  name: ThingsBoard Usage Info Controller API
  phrasing_intents:
  - id: getTenantUsageInfo
    intent: Get tenant usage information
    question: How much of my tenant's usage has been consumed?
  phrasing_ops: 1
  slug: thingsboard-usage-info-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: User
  name: ThingsBoard User Controller API
  phrasing_intents:
  - id: getUserSettings
    intent: Get the logged-in user's settings
    question: What settings does the current user have saved in ThingsBoard?
  - id: putUserSettings
    intent: Update the logged-in user's settings by replacing them
    question: How do I overwrite all my saved user settings at once?
  - id: saveUserSettings
    intent: Save user settings for the logged-in user
    question: Can I save a new user preference without sending the whole settings object?
  - id: getUserSettings_1
    intent: Get a user's settings of a type
    question: Can I fetch only the quick links or dashboards settings for a user?
  - id: putUserSettings_1
    intent: Update a type of user settings
    question: Can I update only the dashboard settings of the current user?
  - id: saveUser
    intent: Create or update a user
    question: How do I add a new user to my ThingsBoard tenant?
  - id: setUserCredentialsEnabled
    intent: Enable or disable a user's credentials
    question: How do I lock a user out without deleting their account?
  - id: sendActivationEmail
    intent: Resend a user's activation email
    question: How do I resend the activation email to a user who lost it?
  phrasing_ops: 26
  slug: thingsboard-user-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Widget Type
  name: ThingsBoard Widget Type Controller API
  phrasing_intents:
  - id: getWidgetTypeByBundleAliasAndTypeAlias
    intent: Look up a widget type by FQN
    question: How do I find a widget type's full qualified name in a bundle?
  - id: saveWidgetType
    intent: Create or update a widget type
    question: How do I create a custom widget type for my dashboard?
  - id: getBundleWidgetTypes
    intent: List widget types in a bundle
    question: Which widget types are included in a given widget bundle?
  - id: getBundleWidgetTypesInfos
    intent: List lightweight widget type info for a bundle
    question: Can I get just the name and image of each widget type in a bundle?
  - id: getBundleWidgetTypesDetails
    intent: List full widget type details for a bundle
    question: Which widget types in a bundle come with their image and description details?
  - id: getWidgetTypeInfoById
    intent: Get lightweight widget type info by ID
    question: Can I fetch just the name and image of a widget type by its ID?
  - id: getBundleWidgetTypeFqns
    intent: List FQNs of widget types in a bundle
    question: What full qualified names do the widget types in a bundle have?
  - id: getWidgetTypeById
    intent: Get a widget type by ID
    question: How do I fetch the full descriptor of a widget type by its ID?
  phrasing_ops: 9
  slug: thingsboard-widget-type-controller-api
- baseURL: https://demo.thingsboard.io
  baseurl_source: spec
  description: Widgets Bundle
  name: ThingsBoard Widgets Bundle Controller API
  phrasing_intents:
  - id: saveWidgetsBundle
    intent: Create or update a widget bundle
    question: How do I group a set of widgets into a bundle for reuse?
  - id: updateWidgetsBundleWidgetTypes
    intent: Add widget types to a bundle
    question: How do I add existing widget types to a widget bundle?
  - id: updateWidgetsBundleWidgetFqns
    intent: Add widgets by fully qualified name to a bundle
    question: Can I add widgets to a bundle by their fully qualified name?
  - id: getWidgetsBundles
    intent: List widget bundles
    question: Which widget bundles exist in my tenant?
  - id: getWidgetsBundleById
    intent: Get a widget bundle
    question: What title and image does a widget bundle have?
  - id: deleteWidgetsBundle
    intent: Delete a widget bundle
    question: How do I remove a widget bundle I no longer use?
  phrasing_ops: 6
  slug: thingsboard-widgets-bundle-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The agent-app-profile-controller API from ThingsBoard, for agent-app-profile-controller.
  name: ThingsBoard Agent App Profile Controller API
  slug: thingsboard-agent-app-profile-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The agent-app-template-controller API from ThingsBoard, for agent-app-template-controller.
  name: ThingsBoard Agent App Template Controller API
  slug: thingsboard-agent-app-template-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The agent-application-controller API from ThingsBoard, for agent-application-controller.
  name: ThingsBoard Agent Application Controller API
  slug: thingsboard-agent-application-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The agent-bulk-action-controller API from ThingsBoard, for agent-bulk-action-controller.
  name: ThingsBoard Agent Bulk Action Controller API
  slug: thingsboard-agent-bulk-action-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The agent-controller API from ThingsBoard, for agent-controller.
  name: ThingsBoard Agent Controller API
  slug: thingsboard-agent-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The agent-profile-controller API from ThingsBoard, for agent-profile-controller.
  name: ThingsBoard Agent Profile Controller API
  slug: thingsboard-agent-profile-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The ai-chat-controller API from ThingsBoard, for ai-chat-controller.
  name: ThingsBoard AI Chat Controller API
  slug: thingsboard-ai-chat-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The ai-device-dashboard-controller API from ThingsBoard, for ai-device-dashboard-controller.
  name: ThingsBoard AI Device Dashboard Controller API
  slug: thingsboard-ai-device-dashboard-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The ai-resource-controller API from ThingsBoard, for ai-resource-controller.
  name: ThingsBoard AI Resource Controller API
  slug: thingsboard-ai-resource-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The ai-solution-controller API from ThingsBoard, for ai-solution-controller.
  name: ThingsBoard AI Solution Controller API
  slug: thingsboard-ai-solution-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The ai-tool-controller API from ThingsBoard, for ai-tool-controller.
  name: ThingsBoard AI Tool Controller API
  slug: thingsboard-ai-tool-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The alarm-rule-controller API from ThingsBoard, for alarm-rule-controller.
  name: ThingsBoard Alarm Rule Controller API
  slug: thingsboard-alarm-rule-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The billing-endpoint-controller API from ThingsBoard, for billing-endpoint-controller.
  name: ThingsBoard Billing Endpoint Controller API
  slug: thingsboard-billing-endpoint-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The blob-entity-controller API from ThingsBoard, for blob-entity-controller.
  name: ThingsBoard Blob Entity Controller API
  slug: thingsboard-blob-entity-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The cloud-endpoint-controller API from ThingsBoard, for cloud-endpoint-controller.
  name: ThingsBoard Cloud Endpoint Controller API
  slug: thingsboard-cloud-endpoint-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The converter-controller API from ThingsBoard, for converter-controller.
  name: ThingsBoard Converter Controller API
  slug: thingsboard-converter-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The converter-library-controller API from ThingsBoard, for converter-library-controller.
  name: ThingsBoard Converter Library Controller API
  slug: thingsboard-converter-library-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The custom-menu-controller API from ThingsBoard, for custom-menu-controller.
  name: ThingsBoard Custom Menu Controller API
  slug: thingsboard-custom-menu-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The custom-translation-controller API from ThingsBoard, for custom-translation-controller.
  name: ThingsBoard Custom Translation Controller API
  slug: thingsboard-custom-translation-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The dashboard-report-controller API from ThingsBoard, for dashboard-report-controller.
  name: ThingsBoard Dashboard Report Controller API
  slug: thingsboard-dashboard-report-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The device-group-ota-package-controller API from ThingsBoard, for device-group-ota-package-controller.
  name: ThingsBoard Device Group Ota Package Controller API
  slug: thingsboard-device-group-ota-package-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The entity-group-controller API from ThingsBoard, for entity-group-controller.
  name: ThingsBoard Entity Group Controller API
  slug: thingsboard-entity-group-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The group-permission-controller API from ThingsBoard, for group-permission-controller.
  name: ThingsBoard Group Permission Controller API
  slug: thingsboard-group-permission-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The integration-controller API from ThingsBoard, for integration-controller.
  name: ThingsBoard Integration Controller API
  slug: thingsboard-integration-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The owner-controller API from ThingsBoard, for owner-controller.
  name: ThingsBoard Owner Controller API
  slug: thingsboard-owner-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The report-controller API from ThingsBoard, for report-controller.
  name: ThingsBoard Report Controller API
  slug: thingsboard-report-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The report-template-controller API from ThingsBoard, for report-template-controller.
  name: ThingsBoard Report Template Controller API
  slug: thingsboard-report-template-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The role-controller API from ThingsBoard, for role-controller.
  name: ThingsBoard Role Controller API
  slug: thingsboard-role-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The scheduler-event-controller API from ThingsBoard, for scheduler-event-controller.
  name: ThingsBoard Scheduler Event Controller API
  slug: thingsboard-scheduler-event-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The secret-controller API from ThingsBoard, for secret-controller.
  name: ThingsBoard Secret Controller API
  slug: thingsboard-secret-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The self-registration-controller API from ThingsBoard, for self-registration-controller.
  name: ThingsBoard Self Registration Controller API
  slug: thingsboard-self-registration-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The solution-export-import-controller API from ThingsBoard, for solution-export-import-controller.
  name: ThingsBoard Solution Export Import Controller API
  slug: thingsboard-solution-export-import-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The subscription-controller API from ThingsBoard, for subscription-controller.
  name: ThingsBoard Subscription Controller API
  slug: thingsboard-subscription-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The system-info-controller API from ThingsBoard, for system-info-controller.
  name: ThingsBoard System Info Controller API
  slug: thingsboard-system-info-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The thingsboard-error-response-handler API from ThingsBoard, for thingsboard-error-response-handler.
  name: ThingsBoard Thingsboard Error Response Handler API
  slug: thingsboard-thingsboard-error-response-handler-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The translation-controller API from ThingsBoard, for translation-controller.
  name: ThingsBoard Translation Controller API
  slug: thingsboard-translation-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The trendz-api-controller API from ThingsBoard, for trendz-api-controller.
  name: ThingsBoard Trendz API Controller API
  slug: thingsboard-trendz-api-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The trendz-proxy-controller API from ThingsBoard, for trendz-proxy-controller.
  name: ThingsBoard Trendz Proxy Controller API
  slug: thingsboard-trendz-proxy-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The user-permissions-controller API from ThingsBoard, for user-permissions-controller.
  name: ThingsBoard User Permissions Controller API
  slug: thingsboard-user-permissions-controller-api
- baseURL: https://thingsboard.cloud
  baseurl_source: declared
  description: The white-labeling-controller API from ThingsBoard, for white-labeling-controller.
  name: ThingsBoard White Labeling Controller API
  slug: thingsboard-white-labeling-controller-api
artifact_total: 278
asyncapis:
- description: ''
  name: Thingsboard Webhooks
  slug: thingsboard-webhooks
collections:
- collection_type: postman
  name: ThingsBoard Admin admin-controller API
  slug: postman-thingsboard-admin-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller ai-model-controller API
  slug: postman-thingsboard-ai-model-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller alarm-comment-controller API
  slug: postman-thingsboard-alarm-comment-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller alarm-controller API
  slug: postman-thingsboard-alarm-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller api-key-controller API
  slug: postman-thingsboard-api-key-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller asset-controller API
  slug: postman-thingsboard-asset-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller asset-profile-controller API
  slug: postman-thingsboard-asset-profile-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller audit-log-controller API
  slug: postman-thingsboard-audit-log-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller auth-controller API
  slug: postman-thingsboard-auth-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller calculated-field-controller API
  slug: postman-thingsboard-calculated-field-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller component-descriptor-controller API
  slug: postman-thingsboard-component-descriptor-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller customer-controller API
  slug: postman-thingsboard-customer-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller dashboard-controller API
  slug: postman-thingsboard-dashboard-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller device-connectivity-controller API
  slug: postman-thingsboard-device-connectivity-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller device-controller API
  slug: postman-thingsboard-device-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller device-profile-controller API
  slug: postman-thingsboard-device-profile-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller domain-controller API
  slug: postman-thingsboard-domain-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller edge-controller API
  slug: postman-thingsboard-edge-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller edge-event-controller API
  slug: postman-thingsboard-edge-event-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller entities-version-control-controller API
  slug: postman-thingsboard-entities-version-control-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller entity-query-controller API
  slug: postman-thingsboard-entity-query-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller entity-relation-controller API
  slug: postman-thingsboard-entity-relation-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller entity-view-controller API
  slug: postman-thingsboard-entity-view-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller event-controller API
  slug: postman-thingsboard-event-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller image-controller API
  slug: postman-thingsboard-image-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller job-controller API
  slug: postman-thingsboard-job-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller login-endpoint API
  slug: postman-thingsboard-login-endpoint-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller lwm-2m-controller API
  slug: postman-thingsboard-lwm-2m-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller mail-config-template-controller API
  slug: postman-thingsboard-mail-config-template-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller mobile-app-bundle-controller API
  slug: postman-thingsboard-mobile-app-bundle-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller mobile-app-controller API
  slug: postman-thingsboard-mobile-app-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller notification-controller API
  slug: postman-thingsboard-notification-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller notification-rule-controller API
  slug: postman-thingsboard-notification-rule-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller notification-target-controller API
  slug: postman-thingsboard-notification-target-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller notification-template-controller API
  slug: postman-thingsboard-notification-template-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller o-auth-2-config-template-controller API
  slug: postman-thingsboard-o-auth-2-config-template-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller o-auth-2-controller API
  slug: postman-thingsboard-o-auth-2-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller ota-package-controller API
  slug: postman-thingsboard-ota-package-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller qr-code-settings-controller API
  slug: postman-thingsboard-qr-code-settings-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller queue-controller API
  slug: postman-thingsboard-queue-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller queue-stats-controller API
  slug: postman-thingsboard-queue-stats-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller rpc-v-1-controller API
  slug: postman-thingsboard-rpc-v-1-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller rpc-v-2-controller API
  slug: postman-thingsboard-rpc-v-2-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller rule-chain-controller API
  slug: postman-thingsboard-rule-chain-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller rule-engine-controller API
  slug: postman-thingsboard-rule-engine-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller sign-up-controller API
  slug: postman-thingsboard-sign-up-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller tb-resource-controller API
  slug: postman-thingsboard-tb-resource-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller telemetry-controller API
  slug: postman-thingsboard-telemetry-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller tenant-controller API
  slug: postman-thingsboard-tenant-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller tenant-profile-controller API
  slug: postman-thingsboard-tenant-profile-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller trendz-controller API
  slug: postman-thingsboard-trendz-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller two-factor-auth-config-controller API
  slug: postman-thingsboard-two-factor-auth-config-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller two-factor-auth-controller API
  slug: postman-thingsboard-two-factor-auth-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller ui-settings-controller API
  slug: postman-thingsboard-ui-settings-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller usage-info-controller API
  slug: postman-thingsboard-usage-info-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller user-controller API
  slug: postman-thingsboard-user-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller widget-type-controller API
  slug: postman-thingsboard-widget-type-controller-api
- collection_type: postman
  name: ThingsBoard Admin admin-controller widgets-bundle-controller API
  slug: postman-thingsboard-widgets-bundle-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller API
  slug: open-thingsboard-admin-controller-api
- collection_type: open
  name: ThingsBoard Admin API
  slug: open-thingsboard-admin
- collection_type: open
  name: ThingsBoard Admin admin-controller ai-model-controller API
  slug: open-thingsboard-ai-model-controller-api
- collection_type: open
  name: ThingsBoard AI API
  slug: open-thingsboard-ai
- collection_type: open
  name: ThingsBoard Admin admin-controller alarm-comment-controller API
  slug: open-thingsboard-alarm-comment-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller alarm-controller API
  slug: open-thingsboard-alarm-controller-api
- collection_type: open
  name: ThingsBoard Alarms API
  slug: open-thingsboard-alarms
- collection_type: open
  name: ThingsBoard Admin admin-controller api-key-controller API
  slug: open-thingsboard-api-key-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller asset-controller API
  slug: open-thingsboard-asset-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller asset-profile-controller API
  slug: open-thingsboard-asset-profile-controller-api
- collection_type: open
  name: ThingsBoard Assets API
  slug: open-thingsboard-assets
- collection_type: open
  name: ThingsBoard Admin admin-controller audit-log-controller API
  slug: open-thingsboard-audit-log-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller auth-controller API
  slug: open-thingsboard-auth-controller-api
- collection_type: open
  name: ThingsBoard Authentication API
  slug: open-thingsboard-auth
- collection_type: open
  name: ThingsBoard Admin admin-controller calculated-field-controller API
  slug: open-thingsboard-calculated-field-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller component-descriptor-controller API
  slug: open-thingsboard-component-descriptor-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller customer-controller API
  slug: open-thingsboard-customer-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller dashboard-controller API
  slug: open-thingsboard-dashboard-controller-api
- collection_type: open
  name: ThingsBoard Dashboards API
  slug: open-thingsboard-dashboards
- collection_type: open
  name: ThingsBoard Admin admin-controller device-connectivity-controller API
  slug: open-thingsboard-device-connectivity-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller device-controller API
  slug: open-thingsboard-device-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller device-profile-controller API
  slug: open-thingsboard-device-profile-controller-api
- collection_type: open
  name: ThingsBoard Devices API
  slug: open-thingsboard-devices
- collection_type: open
  name: ThingsBoard Admin admin-controller domain-controller API
  slug: open-thingsboard-domain-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller edge-controller API
  slug: open-thingsboard-edge-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller edge-event-controller API
  slug: open-thingsboard-edge-event-controller-api
- collection_type: open
  name: ThingsBoard Edge API
  slug: open-thingsboard-edge
- collection_type: open
  name: ThingsBoard Admin admin-controller entities-version-control-controller API
  slug: open-thingsboard-entities-version-control-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller entity-query-controller API
  slug: open-thingsboard-entity-query-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller entity-relation-controller API
  slug: open-thingsboard-entity-relation-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller entity-view-controller API
  slug: open-thingsboard-entity-view-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller event-controller API
  slug: open-thingsboard-event-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller image-controller API
  slug: open-thingsboard-image-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller job-controller API
  slug: open-thingsboard-job-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller login-endpoint API
  slug: open-thingsboard-login-endpoint-api
- collection_type: open
  name: ThingsBoard Admin admin-controller lwm-2m-controller API
  slug: open-thingsboard-lwm-2m-controller-api
- collection_type: open
  name: ThingsBoard LwM2M API
  slug: open-thingsboard-lwm2m
- collection_type: open
  name: ThingsBoard Admin admin-controller mail-config-template-controller API
  slug: open-thingsboard-mail-config-template-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller mobile-app-bundle-controller API
  slug: open-thingsboard-mobile-app-bundle-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller mobile-app-controller API
  slug: open-thingsboard-mobile-app-controller-api
- collection_type: open
  name: ThingsBoard Mobile App API
  slug: open-thingsboard-mobile
- collection_type: open
  name: ThingsBoard Admin admin-controller notification-controller API
  slug: open-thingsboard-notification-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller notification-rule-controller API
  slug: open-thingsboard-notification-rule-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller notification-target-controller API
  slug: open-thingsboard-notification-target-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller notification-template-controller API
  slug: open-thingsboard-notification-template-controller-api
- collection_type: open
  name: ThingsBoard Notifications API
  slug: open-thingsboard-notifications
- collection_type: open
  name: ThingsBoard Admin admin-controller o-auth-2-config-template-controller API
  slug: open-thingsboard-o-auth-2-config-template-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller o-auth-2-controller API
  slug: open-thingsboard-o-auth-2-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller ota-package-controller API
  slug: open-thingsboard-ota-package-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller qr-code-settings-controller API
  slug: open-thingsboard-qr-code-settings-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller queue-controller API
  slug: open-thingsboard-queue-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller queue-stats-controller API
  slug: open-thingsboard-queue-stats-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller rpc-v-1-controller API
  slug: open-thingsboard-rpc-v-1-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller rpc-v-2-controller API
  slug: open-thingsboard-rpc-v-2-controller-api
- collection_type: open
  name: ThingsBoard RPC API
  slug: open-thingsboard-rpc
- collection_type: open
  name: ThingsBoard Admin admin-controller rule-chain-controller API
  slug: open-thingsboard-rule-chain-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller rule-engine-controller API
  slug: open-thingsboard-rule-engine-controller-api
- collection_type: open
  name: ThingsBoard Rule Engine API
  slug: open-thingsboard-rule-engine
- collection_type: open
  name: ThingsBoard Admin admin-controller sign-up-controller API
  slug: open-thingsboard-sign-up-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller tb-resource-controller API
  slug: open-thingsboard-tb-resource-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller telemetry-controller API
  slug: open-thingsboard-telemetry-controller-api
- collection_type: open
  name: ThingsBoard Telemetry API
  slug: open-thingsboard-telemetry
- collection_type: open
  name: ThingsBoard Admin admin-controller tenant-controller API
  slug: open-thingsboard-tenant-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller tenant-profile-controller API
  slug: open-thingsboard-tenant-profile-controller-api
- collection_type: open
  name: ThingsBoard Tenants and Customers API
  slug: open-thingsboard-tenants
- collection_type: open
  name: ThingsBoard Admin admin-controller trendz-controller API
  slug: open-thingsboard-trendz-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller two-factor-auth-config-controller API
  slug: open-thingsboard-two-factor-auth-config-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller two-factor-auth-controller API
  slug: open-thingsboard-two-factor-auth-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller ui-settings-controller API
  slug: open-thingsboard-ui-settings-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller usage-info-controller API
  slug: open-thingsboard-usage-info-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller user-controller API
  slug: open-thingsboard-user-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller widget-type-controller API
  slug: open-thingsboard-widget-type-controller-api
- collection_type: open
  name: ThingsBoard Admin admin-controller widgets-bundle-controller API
  slug: open-thingsboard-widgets-bundle-controller-api
common:
- group: design
  href: https://artifacts.apis.io/thingsboard/asyncapi/thingsboard-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/thingsboard-webhooks.yml
- group: build
  href: https://artifacts.apis.io/thingsboard/cli/thingsboard-cli.yml
  title: ''
  type: CLI
  url: cli/thingsboard-cli.yml
- group: build
  href: https://artifacts.apis.io/thingsboard/packages/thingsboard-packages.yml
  title: ''
  type: Packages
  url: packages/thingsboard-packages.yml
- group: design
  href: https://artifacts.apis.io/thingsboard/rules/thingsboard-rules.yml
  title: ''
  type: Spectral
  url: rules/thingsboard-rules.yml
- group: design
  href: https://artifacts.apis.io/thingsboard/rules/thingsboard-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/thingsboard-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/thingsboard/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/thingsboard/data-model/thingsboard-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thingsboard-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://thingsboard.io/trust-center/report-vulnerability/
- group: design
  href: https://artifacts.apis.io/thingsboard/errors/thingsboard-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thingsboard-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thingsboard/conformance/thingsboard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thingsboard-conformance.yml
- group: other
  href: https://artifacts.apis.io/thingsboard/overlays/thingsboard-admin-controller-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/thingsboard-admin-controller-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/thingsboard/llms/thingsboard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thingsboard-llms.txt
- group: auth
  href: https://artifacts.apis.io/thingsboard/well-known/thingsboard-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thingsboard-www-security.txt
- group: auth
  href: https://artifacts.apis.io/thingsboard/well-known/thingsboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thingsboard-security.txt
- group: agent
  href: https://artifacts.apis.io/thingsboard/well-known/thingsboard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thingsboard-well-known.yml
- group: other
  href: https://artifacts.apis.io/thingsboard/hosts/thingsboard-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thingsboard-hosts.yml
- group: build
  href: https://artifacts.apis.io/thingsboard/integrations/thingsboard-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/thingsboard-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/thingsboard/vendors/thingsboard-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thingsboard-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://thingsboard.io/trust-center/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thingsboard.io/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thingsboard.io/legal/privacy-policy/
- group: docs
  title: ''
  type: APIReference
  url: https://thingsboard.io/docs/pe/reference/
- group: auth
  href: https://artifacts.apis.io/thingsboard/security/thingsboard-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thingsboard-vulnerability-disclosure.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://thingsboard.io/pricing/
- group: company
  title: ''
  type: Website
  url: https://www.thingsboard.io/
- group: other
  href: https://artifacts.apis.io/thingsboard/capabilities/thingsboard-capability-edges.yml
  title: ThingsBoard Business Capability Map
  type: CapabilityMap
  url: capabilities/thingsboard-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/thingsboard/overview
- group: agent
  href: https://artifacts.apis.io/thingsboard/agentic-access/thingsboard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thingsboard-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/thingsboard/security/thingsboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thingsboard-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/thingsboard/authentication/thingsboard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thingsboard-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://thingsboard.io
- group: docs
  title: ''
  type: Documentation
  url: https://thingsboard.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://thingsboard.io/docs/getting-started-guides/helloworld/
- group: docs
  title: REST API Reference
  type: Documentation
  url: https://thingsboard.io/docs/reference/rest-api/
- group: docs
  title: Live OpenAPI 3.1 Spec
  type: OpenAPI
  url: https://demo.thingsboard.io/v3/api-docs
- group: docs
  title: Swagger UI
  type: Documentation
  url: https://demo.thingsboard.io/swagger-ui/index.html
- group: commercial
  title: Pricing
  type: Pricing
  url: https://thingsboard.io/pricing/
- group: start
  title: ''
  type: Portal
  url: https://thingsboard.io/products/thingsboard/
- group: start
  title: ''
  type: Portal
  url: https://thingsboard.io/products/thingsboard-cloud/
- group: start
  title: ''
  type: Portal
  url: https://thingsboard.io/products/thingsboard-pe/
- group: start
  title: ''
  type: Portal
  url: https://thingsboard.io/products/thingsboard-edge/
- group: start
  title: ''
  type: Portal
  url: https://thingsboard.io/products/tbmq/
- group: start
  title: ''
  type: Portal
  url: https://thingsboard.io/products/trendz/
- group: start
  title: ''
  type: Portal
  url: https://thingsboard.io/products/iot-gateway/
- group: company
  title: ''
  type: Blog
  url: https://thingsboard.io/blog/
- group: operate
  title: ''
  type: ReleasePolicy
  url: https://thingsboard.io/docs/releases/release-policy/
- group: operate
  title: Releases Table
  type: ChangeLog
  url: https://thingsboard.io/docs/releases/releases-table/
- group: start
  title: ''
  type: Signup
  url: https://thingsboard.cloud/signup
- group: start
  title: ''
  type: Sandbox
  url: https://demo.thingsboard.io/
- group: operate
  title: ''
  type: Support
  url: https://thingsboard.io/docs/contact-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thingsboard
- group: build
  title: ThingsBoard core repo
  type: SourceCode
  url: https://github.com/thingsboard/thingsboard
- group: build
  title: ThingsBoard IoT Gateway
  type: Tools
  url: https://github.com/thingsboard/thingsboard-gateway
- group: build
  title: ThingsBoard Edge
  type: Tools
  url: https://github.com/thingsboard/thingsboard-edge
- group: build
  title: TBMQ — distributed MQTT broker
  type: Tools
  url: https://github.com/thingsboard/tbmq
- group: build
  title: Java REST client
  type: SDKs
  url: https://github.com/thingsboard/thingsboard-java-client
- group: build
  title: Python REST client
  type: SDKs
  url: https://github.com/thingsboard/thingsboard-python-client
- group: build
  title: Mobile app (Flutter)
  type: Tools
  url: https://github.com/thingsboard/flutter_thingsboard_app
- group: build
  title: PE Mobile app (Flutter)
  type: Tools
  url: https://github.com/thingsboard/flutter_thingsboard_pe_app
- group: build
  title: ngx-flowchart (Angular)
  type: SDKs
  url: https://github.com/thingsboard/ngx-flowchart
- group: build
  title: Docker images
  type: Tools
  url: https://hub.docker.com/u/thingsboard
- group: operate
  title: ''
  type: Forums
  url: https://stackoverflow.com/questions/tagged/thingsboard
- group: commercial
  title: ''
  type: License
  url: https://github.com/thingsboard/thingsboard/blob/master/LICENSE
- group: commercial
  title: Apache 2.0
  type: License
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: commercial
  href: https://artifacts.apis.io/thingsboard/plans/thingsboard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thingsboard-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/thingsboard/rate-limits/thingsboard-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thingsboard-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thingsboard/finops/thingsboard-finops.yml
  title: ''
  type: FinOps
  url: finops/thingsboard-finops.yml
- group: design
  href: https://artifacts.apis.io/thingsboard/vocabulary/thingsboard-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thingsboard-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/thingsboard/rules/thingsboard-rules.yml
  title: ''
  type: SpectralRules
  url: rules/thingsboard-rules.yml
- group: design
  href: https://artifacts.apis.io/thingsboard/json-ld/thingsboard-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thingsboard-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/thingsboard/data-license/thingsboard-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thingsboard-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: HTML documentation pages exist (e.g., https://thingsboard.io/docs/reference/rest-api/) but no OpenAPI/AsyncAPI/GraphQL/etc. spec could be retrieved.
  evidence:
  - status: 200
    url: https://thingsboard.io/docs/reference/rest-api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-25'
description: ThingsBoard is an open-source IoT platform for device connectivity, data collection, processing, and visualization. Licensed under Apache 2.0 and developed by ThingsBoard Inc., it supports multi-tenant device management, telemetry over MQTT/HTTP/CoAP/LwM2M/SNMP, a drag-and-drop rule engine, calculated fields, 600+ customizable dashboard widgets, alarms, RPC, OTA firmware updates, edge computing, mobile apps, and a distributed MQTT broker (TBMQ). Available as Community Edition (free, self-hosted), Professional Edition (self-hosted subscription), and ThingsBoard Cloud (managed PaaS).
examples:
- key_count: 4
  name: ThingsBoard Login Example
  slug: thingsboard-login-example
- key_count: 3
  name: ThingsBoard Telemetry Post Example
  slug: thingsboard-telemetry-post-example
features:
- Open-source (Apache 2.0) IoT platform written in Java/Spring with a TypeScript/Angular UI
- 409 REST endpoints across 59 controllers exposed via OpenAPI 3.1 (live spec at /v3/api-docs)
- Device, asset, customer, tenant, and user management with multi-tenant isolation
- Device connectivity over MQTT, HTTP, CoAP, LwM2M, and SNMP
- Time-series telemetry storage with PostgreSQL, Cassandra, or TimescaleDB backends
- Calculated fields — simple, script-based (TBEL), geofencing, and aggregation
- Rule engine with drag-and-drop rule chains and rule nodes
- 600+ customizable widgets, SCADA dashboards, and white-labelling
- Alarm management with severity, status, acknowledgement, assignment, and comments
- Remote Procedure Calls (one-way, two-way, and persistent v2)
- OTA package delivery for firmware/software updates
- Edge computing with the ThingsBoard Edge sidecar and bidirectional sync
- TBMQ distributed MQTT broker (100M+ connections, 10M msg/sec)
- IoT Gateway with adapters for Modbus, OPC-UA, BLE, BACnet, CAN, ODBC, REST, MQTT
- Notification center with email, SMS, Slack, MS Teams, mobile push, and web delivery
- JWT and API-key (4.3+) authentication, OAuth2 federation, two-factor auth
- Mobile applications for Android and iOS built with Flutter
- Trendz Analytics for forecasting and predictive maintenance (PE)
- Java and Python REST client SDKs
- Horizontal scalability via microservices architecture and Kafka/RabbitMQ queues
finops:
- has_sources: true
  method: derived
  name: ThingsBoard Finops
  primary_unit: pack
  service_category: ''
  slug: thingsboard-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thingsboard.png
json_schemas:
- name: ThingsBoard Alarm
  property_count: 22
  slug: thingsboard-alarm
- name: ThingsBoard Asset
  property_count: 10
  slug: thingsboard-asset
- name: ThingsBoard AssetProfile
  property_count: 12
  slug: thingsboard-assetprofile
- name: ThingsBoard Customer
  property_count: 15
  slug: thingsboard-customer
- name: ThingsBoard Dashboard
  property_count: 12
  slug: thingsboard-dashboard
- name: ThingsBoard Device
  property_count: 13
  slug: thingsboard-device
- name: ThingsBoard DeviceProfile
  property_count: 19
  slug: thingsboard-deviceprofile
- name: ThingsBoard EntityRelation
  property_count: 6
  slug: thingsboard-entityrelation
- name: ThingsBoard RuleChain
  property_count: 11
  slug: thingsboard-rulechain
- name: ThingsBoard Tenant
  property_count: 16
  slug: thingsboard-tenant
- name: ThingsBoard User
  property_count: 12
  slug: thingsboard-user
jsonld:
- class_count: 24
  name: Thingsboard Context
  property_count: 16
  slug: thingsboard-context
layout: provider
modified: '2026-05-25'
name: ThingsBoard
nav: Providers
network: true
overview: 'ThingsBoard publishes 16 API contracts, indexed on the [APIs.io](https://apis.io/) network as 98 APIs, including Admin Controller API, AI Model Controller API, Alarm Comment Controller API, and 95 more. Tagged areas include IoT, Device Management, Telemetry, Open Source, and Apache 2.0.


  The ThingsBoard catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  ThingsBoard''s developer surface includes CLI, API reference, pricing, authentication, developer portal, documentation, getting-started guide, and 64 more developer resources.'
plans:
- name: ThingsBoard Plans Pricing
  plan_count: 41
  slug: thingsboard-plans-pricing
- name: ThingsBoard Price Estimates
  plan_count: 0
  slug: thingsboard-price-estimates
random_paper: 13
rate_limits:
- limit_count: 0
  name: ThingsBoard Rate Limits
  slug: thingsboard-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ThingsBoard — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: thingsboard-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: ThingsBoard API Rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 4
  slug: thingsboard-rules
score:
  band: exemplar
  composite: 74.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 68.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.6
  coverage:
    artifact_dirs: 42
    catalog_earned: 79.0
    catalog_earned_first_party: 12.0
    catalog_gap: 36.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 71.7
    developer_ergonomics: 95.8
    discoverability: 80.4
    operational_transparency: 35.7
  previous_composite: 74.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 98
    mcp: derived
    skills: unknown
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
    score: 33.3
screenshot: https://apis.io/screenshots/thingsboard/thingsboard-2026-06-20T195300.png
security:
- kind: authentication
  name: ThingsBoard Authentication
  slug: thingsboard-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: ThingsBoard Domain Security
  slug: thingsboard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ThingsBoard Vulnerability Disclosure
  slug: thingsboard-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: thingsboard-alarm-management
  slug: thingsboard-alarm-management
  url: https://artifacts.apis.io/thingsboard/skills/thingsboard-alarm-management.md
- name: thingsboard-create-and-fetch-customer
  slug: thingsboard-create-and-fetch-customer
  url: https://artifacts.apis.io/thingsboard/skills/thingsboard-create-and-fetch-customer.md
- name: thingsboard-manage-api-keys
  slug: thingsboard-manage-api-keys
  url: https://artifacts.apis.io/thingsboard/skills/thingsboard-manage-api-keys.md
- name: thingsboard-save-and-manage-notification-rule
  slug: thingsboard-save-and-manage-notification-rule
  url: https://artifacts.apis.io/thingsboard/skills/thingsboard-save-and-manage-notification-rule.md
slug: thingsboard
tags:
- IoT
- Device Management
- Telemetry
- Open Source
- Apache 2.0
- MQTT
- LwM2M
- CoAP
- Rule Engine
- Dashboards
- Edge
- Multi-Tenant
- Java
- Spring
website: https://www.thingsboard.io/
---
