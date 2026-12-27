---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 190
  human_in_the_loop: 1
  name: Avaya Agentic Access
  operation_count: 336
  slug: avaya-agentic-access
  summary_line: 336 operations · 190 acting · 1 human-in-the-loop
api_count: 40
apis:
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Includes token related operations.
  name: Avaya Access Token API
  phrasing_intents:
  - id: postGenerateToken
    intent: Request an identity access token
    question: How do I get an access token for a customer account?
  - id: generateAccessToken
    intent: Get a server-to-server access token
    question: Can I exchange my client credentials for an access token?
  phrasing_ops: 2
  slug: avaya-access-token-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: APIs to manage Accounts.
  name: Avaya Account API
  phrasing_intents:
  - id: listAccounts
    intent: List accounts
    question: Which accounts exist in my multi-tenant solution?
  - id: getAccount
    intent: Get an account
    question: What are the details of a specific account?
  - id: updateAccount
    intent: Update an account
    question: How do I rename an account or change its domains?
  - id: listAccountStatuses
    intent: Check account update statuses
    question: Did the asynchronous updates to my accounts finish?
  phrasing_ops: 4
  slug: avaya-account-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Agent location Routing APIs for System Administrator. It will enable agents connecting from different countries to be able to go through specific trunks or connection.
  name: Avaya Agent Location API
  phrasing_intents:
  - id: createAgentLocation
    intent: Create an agent location
    question: How do I create a new agent location?
  - id: getAllAgentLocations
    intent: List agent locations
    question: Which agent locations exist in my account?
  - id: updateAgentLocation
    intent: Update an agent location
    question: How do I rename an existing agent location?
  - id: getAgentLocation
    intent: Get an agent location
    question: What are the details of one agent location?
  - id: deleteAgentLocation
    intent: Delete an agent location
    question: How do I delete an agent location?
  phrasing_ops: 5
  slug: avaya-agent-location-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: The Agent Notes API from Avaya — 4 operation(s) for agent notes.
  name: Avaya Agent Notes API
  phrasing_intents:
  - id: getAgentNotes
    intent: List agent notes on an engagement
    question: What notes have agents left on a customer engagement?
  - id: createAgentNote
    intent: Add an agent note to an engagement
    question: How do I add a note to a customer engagement?
  - id: updateAgentNote
    intent: Edit an agent note on an engagement
    question: Can I edit an existing agent note?
  - id: deleteAgentNote
    intent: Delete an agent note
    question: How do I remove an agent note?
  phrasing_ops: 4
  slug: avaya-agent-notes-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Monitor and manage agent status and activity
  name: Avaya Agents API
  phrasing_intents:
  - id: agentStatusHistory
    intent: Get an agent's status history for a date
    question: How do I see when an agent logged in, paused or went on call on a given day?
  - id: agentStatusTime
    intent: Get total time an agent spent in each status
    question: How long was an agent in each status on a specific day?
  - id: getAgentStatusIDs
    intent: List agent status IDs and names
    question: What status IDs and names are available for agents?
  - id: agentFirstLastActivity
    intent: Get an agent's first and last activity of the day
    question: When did an agent first log in and last log out on a given day?
  - id: getAgentStatus
    intent: Get an agent's current status
    question: What status is an agent currently in?
  - id: updateAgentStatus
    intent: Change an agent's status
    question: How do I log an agent out or pause them through the API?
  phrasing_ops: 6
  slug: avaya-agents-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Messages related to non-session based communication with the contact center are considered to be asynchronous messages. Based on the information passed, the contact center will either model this again
  name: Avaya Asynchronous Messages API
  phrasing_intents:
  - id: uploadDigitalAsyncAttachments
    intent: Upload attachments for async messages (deprecated)
    question: How do I upload attachments for asynchronous messages before the Media Store?
  - id: sendDigitalAsyncMessage
    intent: Send an asynchronous message to the contact center
    question: How do I send a text message to a contact center channel asynchronously?
  phrasing_ops: 2
  slug: avaya-asynchronous-messages-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Search or export audit records for auditable objects.
  name: Avaya Audit Records API
  phrasing_intents:
  - id: searchAuditRecords
    intent: Search audit records
    question: Who changed my account settings and when?
  - id: exportAuditRecords
    intent: Export audit records as CSV
    question: How do I download audit records as a CSV file?
  phrasing_ops: 2
  slug: avaya-audit-records-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: The available phone numbers that can be added to the contact center.
  name: Avaya Available Phone Numbers API
  phrasing_intents:
  - id: listAvailablePhoneNumbers
    intent: List available phone numbers
    question: Which local or toll-free phone numbers are still available in a country?
  phrasing_ops: 1
  slug: avaya-available-phone-numbers-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Administration of Avaya Aura Device Service Elements. These API are expected to be called by an account administrator. AADS is the abbreviated form for Avaya Aura Device Service and is commonly used i
  name: Avaya Avaya Aura Device Services API
  phrasing_intents:
  - id: createAvayaAuraDeviceService
    intent: Add an Avaya Aura Device Service
    question: How do I add a new device service for Avaya Aura?
  - id: getAllAvayaAuraDeviceService
    intent: List Avaya Aura Device Services
    question: Which Avaya Aura Device Services are configured for my account?
  - id: updateAvayaAuraDeviceService
    intent: Update an Avaya Aura Device Service
    question: How do I change the hostname of an existing device service?
  - id: getAvayaAuraDeviceService
    intent: Get an Avaya Aura Device Service
    question: What hostname and port does a specific device service use?
  - id: deleteAvayaAuraDeviceService
    intent: Delete an Avaya Aura Device Service
    question: How do I remove a device service I no longer use?
  - id: getOpenIDConnectDiscovery
    intent: Get the OIDC discovery URL
    question: Where is the OpenID Connect discovery URL for my account?
  phrasing_ops: 6
  slug: avaya-avaya-aura-device-services-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: APIs to manage Avaya Cloud Office element in voice service
  name: Avaya Avaya Cloud Office management API
  phrasing_intents:
  - id: createAco
    intent: Create an Avaya Cloud Office instance
    question: How do I set up a new Avaya Cloud Office instance for my account?
  - id: updateAco
    intent: Update an Avaya Cloud Office instance
    question: Can I change the DID numbers on an existing Avaya Cloud Office instance?
  - id: getAco
    intent: Get an Avaya Cloud Office instance
    question: What environment and DID numbers does my ACO instance use?
  - id: deleteAco
    intent: Delete an Avaya Cloud Office instance
    question: How do I remove an Avaya Cloud Office instance from my account?
  phrasing_ops: 4
  slug: avaya-avaya-cloud-office-management-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: APIs to manage Avaya Cloud Office SIP Trunk element in voice service
  name: Avaya Avaya Cloud Office SIP Trunks API
  phrasing_intents:
  - id: getACOSIPTrunk
    intent: Get an Avaya Cloud Office SIP trunk
    question: How do I look up a SIP trunk on Avaya Cloud Office by its element ID?
  phrasing_ops: 1
  slug: avaya-avaya-cloud-office-sip-trunks-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Bulk operations related to the Jobs responsible for creating users.
  name: Avaya Bulk Job API
  phrasing_intents:
  - id: listJobs
    intent: List bulk user jobs
    question: Which user provisioning jobs have run on my account?
  - id: getJob
    intent: Get a bulk job's details
    question: How many users did a bulk job process, and what's its status?
  - id: listUsersByJob
    intent: List users affected by a job
    question: Which users were added, updated or deleted by a bulk job?
  - id: stopJob
    intent: Stop a bulk job
    question: Can I cancel a bulk job that's still running?
  - id: bulkDeleteJobs
    intent: Delete completed bulk jobs
    question: Can I bulk delete several completed jobs at once?
  - id: exportFailedUsers
    intent: Export failed users from a job
    question: How do I get the list of users a bulk job failed to provision?
  - id: downloadExportedUsers
    intent: Download exported users
    question: Where do I download the exported users from a bulk job?
  phrasing_ops: 7
  slug: avaya-bulk-job-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Bulk operations related to Users, Add, Update, Delete, Export.
  name: Avaya Bulk User API
  phrasing_intents:
  - id: downloadBulkTemplate
    intent: Download the bulk user template for an account
    question: Where do I get the Excel template for bulk adding users to an account?
  - id: bulkAddUsers
    intent: Bulk add users to an account from a file
    question: How do I add many users to an account at once from an Excel file?
  - id: bulkUpdateUsers
    intent: Bulk update users in an account from a file
    question: Can I update many users in an account from a spreadsheet in one request?
  - id: bulkDeleteUsers
    intent: Bulk delete users from an account
    question: How do I remove many users from an account in one bulk operation?
  - id: bulkExportUsers
    intent: Bulk export users from an account
    question: Can I export all users in an account to a file?
  - id: getUsersBulkTemplate
    intent: Download the bulk user template
    question: Where do I get the bulk user template without an account ID?
  - id: postUsers:bulkAdd
    intent: Bulk add users from the generic endpoint
    question: Can I bulk add users through the generic /users endpoint?
  - id: postUsers:bulkUpdate
    intent: Bulk update users from the generic endpoint
    question: Can I bulk update users through the generic /users endpoint?
  phrasing_ops: 9
  slug: avaya-bulk-user-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Trigger and complete calls
  name: Avaya Calls API
  phrasing_intents:
  - id: completeCall
    intent: Complete a call and set its outcome
    question: How do I mark a campaign call as completed and set its outcome?
  - id: makeCall
    intent: Trigger a phone call
    question: How do I dial a phone number for a record in a campaign?
  phrasing_ops: 2
  slug: avaya-calls-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Manage outbound campaigns
  name: Avaya Campaigns API
  phrasing_intents:
  - id: getInitiatives
    intent: List outbound initiatives
    question: Which outbound calling campaigns are configured in my system?
  - id: getCLIs
    intent: List available caller IDs
    question: Which caller IDs can I use for outbound campaigns?
  - id: updateCLI
    intent: Set the caller ID for an initiative
    question: How do I change the caller ID on an outbound campaign?
  phrasing_ops: 3
  slug: avaya-campaigns-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Routing is implemented by matching the attributes specified on an engagement, either through customer choice or by business logic, against the attributes associated with the members of the pool of ava
  name: Avaya Category API
  phrasing_intents:
  - id: createCategory
    intent: Create a matching category
    question: How do I add a new category for matching?
  - id: listCategories
    intent: List matching categories
    question: What categories are defined for matching customer engagements?
  - id: getCategory
    intent: Get a matching category
    question: What attributes does a matching category have?
  - id: updateCategory
    intent: Replace a matching category's attributes
    question: How do I change the attributes on an existing matching category?
  - id: deleteCategory
    intent: Delete a matching category
    question: How do I remove a category from matching?
  - id: bulkCreateCategories
    intent: Create several matching categories at once
    question: Can I create many matching categories and their attributes in one call?
  - id: bulkDeleteCategories
    intent: Delete several matching categories at once
    question: Can I remove multiple matching categories in one call?
  phrasing_ops: 7
  slug: avaya-category-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: This API is used to get details of list of jobs or a single job for a specific Communication Manager. These API are expected to be called by an account administrator.
  name: Avaya Comm Manager Job Details API
  phrasing_intents:
  - id: getJob
    intent: Get a single sync job
    question: How do I look up one sync job by its id?
  - id: getJobDetails
    intent: Get the details of a sync job
    question: How do I see the details of a sync job?
  - id: getEntityDetails
    intent: Get sync entity details for a job
    question: How do I see which directory entities a sync job failed on?
  - id: listJobs
    intent: List sync jobs for a Communication Manager
    question: Which sync jobs have run on a Communication Manager?
  - id: abortJob
    intent: Abort a sync job
    question: How do I stop a sync job that is still running?
  phrasing_ops: 5
  slug: avaya-comm-manager-job-details-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Administration of Communication Manager configuration. These API are expected to be called by an account administrator. CM is the abbreviated form for Communication Manager and is commonly used in the
  name: Avaya Communication Manager API
  phrasing_intents:
  - id: createCommunicationManager
    intent: Create a Communication Manager server
    question: How do I add a new Communication Manager server for my account?
  - id: getAllCommunicationManagers
    intent: List Communication Manager servers
    question: Which Communication Manager servers are configured for my account?
  - id: updateCommunicationManager
    intent: Update a Communication Manager server
    question: Can I change the hostname or port of an existing CM server?
  - id: getCommunicationManagerById
    intent: Get a Communication Manager server
    question: What hostname and port does a particular CM server use?
  - id: deleteCommunicationManagerById
    intent: Delete a Communication Manager server
    question: How do I remove a Communication Manager server from my account?
  phrasing_ops: 5
  slug: avaya-communication-manager-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: The countries in which available phone numbers are available.
  name: Avaya Country API
  phrasing_intents:
  - id: getAvailableCountries
    intent: List countries where I can buy phone numbers
    question: Which countries offer local phone numbers?
  phrasing_ops: 1
  slug: avaya-country-api
- baseURL: https://core.{customerId}.ec.avayacloud.com
  baseurl_source: declared
  description: The Dataset API from Avaya — 1 operation(s) for dataset.
  name: Avaya Dataset API
  phrasing_intents:
  - id: getHistoricalDatasetData
    intent: Get historical contact center data
    question: How do I pull historical agent performance data for a date range?
  phrasing_ops: 1
  slug: avaya-dataset-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Dictionaries contain translations for measures for a specific locale and measure producer.
  name: Avaya Dictionaries API
  phrasing_intents:
  - id: getAnalyticsDictionary
    intent: Get a measure producer's dictionary for a locale
    question: What translations are in a measure producer's dictionary for a given locale?
  phrasing_ops: 1
  slug: avaya-dictionaries-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: A Dimension is a collection of related contact center objects used to provide a view of measurement data.
  name: Avaya Dimensions API
  phrasing_intents:
  - id: listDimensionNames
    intent: List an account's dimension names
    question: Which dimension names are available for my account?
  - id: getDimension
    intent: Get the data for a dimension
    question: What values does a particular dimension contain?
  phrasing_ops: 2
  slug: avaya-dimensions-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Do Not Call list management
  name: Avaya DNC API
  phrasing_intents:
  - id: checkDNC
    intent: Check whether a number is on the DNC list
    question: Is this phone number on the Do Not Call list for an initiative?
  - id: addToDNC
    intent: Add a number to the DNC list
    question: How do I add a phone number to the Do Not Call list for an initiative?
  - id: removeFromDNC
    intent: Remove a number from the DNC list
    question: How do I take a number off the Do Not Call list?
  phrasing_ops: 3
  slug: avaya-dnc-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Drafts prepared by an Agent at an early stage before it is in final form in response to Email or Messaging contact. At the moment, only one draft supported per engagement.
  name: Avaya Drafts API
  phrasing_intents:
  - id: listDraft
    intent: List drafts on an engagement
    question: What drafts are saved on a contact center engagement?
  - id: saveDraft
    intent: Save a draft on an engagement
    question: How do I save a draft reply on a contact center engagement?
  - id: deleteDrafts
    intent: Delete all drafts on an engagement
    question: How do I clear every draft from a contact center engagement?
  - id: getDraft
    intent: Get a draft on an engagement
    question: What does a specific draft on an engagement contain?
  - id: updateDraft
    intent: Update a draft on an engagement
    question: How do I edit an existing draft on a contact center engagement?
  - id: deleteDraft
    intent: Delete one draft on an engagement
    question: How do I delete a single draft from a contact center engagement?
  phrasing_ops: 6
  slug: avaya-drafts-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: An Element is a server instance which provides feature capability. Some examples of elements are Avaya Cloud Office, Chat Connector, Microsoft Teams and so on.
  name: Avaya Element Management API
  phrasing_intents:
  - id: listElements
    intent: List elements in an account
    question: Which elements are registered in my account?
  phrasing_ops: 1
  slug: avaya-element-management-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Represents a resource of the Contact Center being allocated. Engagements can be assigned to one or many Conversations, although this is not mandatory.
  name: Avaya Engagement API
  phrasing_intents:
  - id: getEngagements
    intent: Look up several engagements by id
    question: Can I fetch a batch of engagements by their ids in one call?
  - id: createEngagement
    intent: Add a new engagement to a journey
    question: How do I record a new touchpoint in a customer's journey?
  - id: getEngagement
    intent: Get one engagement
    question: What are the details of a single journey engagement?
  - id: updateEngagement
    intent: Update an existing engagement
    question: Can I update an engagement that already exists in a journey?
  - id: appendIdentifiers
    intent: Add identifiers to an engagement
    question: How do I add a phone number or email to an existing journey engagement?
  phrasing_ops: 5
  slug: avaya-engagement-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Inbound engagements can be created from the customer side which are then handled by contact center resources like agents, supervisors and bots. Session Id's can be passed on any explicit requests made
  name: Avaya Engagements API
  phrasing_intents:
  - id: createDigitalEngagement
    intent: Start a chat engagement
    question: How do I start a chat engagement with a customer?
  - id: listDigitalEngagements
    intent: List chat engagements for a session
    question: Which chat engagements exist for a session in my account?
  - id: getDigitalEngagement
    intent: Get a chat engagement
    question: What are the details of a chat engagement?
  - id: disconnectDigitalEngagement
    intent: Disconnect a chat dialog
    question: How do I disconnect a customer from a chat dialog?
  - id: joinDigitalEngagement
    intent: Have a customer join a chat dialog
    question: How does a customer join an active chat dialog?
  - id: listDigitalMessages
    intent: List messages in a chat dialog
    question: What messages have been exchanged in a chat dialog?
  - id: sendDigitalMessage
    intent: Send a message to a chat dialog
    question: How do I send a message to a customer in a chat dialog?
  phrasing_ops: 7
  slug: avaya-engagements-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Management of non e164 Extension that are assigned to Account. These API are expected to be called by an account administrator.
  name: Avaya Extension API
  phrasing_intents:
  - id: getExtensions
    intent: List extensions in an account
    question: Which extensions are set up in my account?
  - id: createExtension
    intent: Create an extension
    question: How do I add a new extension to my account?
  - id: getExtension
    intent: Get an extension
    question: What number and name does a specific extension have?
  - id: updateExtension
    intent: Update an extension
    question: How do I change an extension's number or name?
  - id: extensionDelete
    intent: Delete an extension
    question: How do I remove an extension from my account?
  phrasing_ops: 5
  slug: avaya-extension-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Get Details of Gateway Connection Manager. These API are expected to be called by an account administrator.
  name: Avaya Gateway Connection Manager API
  phrasing_intents:
  - id: getGatewayConnectionManager
    intent: Get Gateway Connection Manager details
    question: Which server is my account's Gateway Connection Manager on?
  phrasing_ops: 1
  slug: avaya-gateway-connection-manager-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: A Group is a logical collection of the resources like e.g. user. These groups can be assigned to a user to grant access to the resources present in the group.
  name: Avaya Group Management API
  phrasing_intents:
  - id: getGroupTypes
    intent: List supported group types
    question: What group types can I create, like user or device groups?
  - id: createGroup
    intent: Create a group
    question: How do I create a group of users or devices?
  - id: getGroups
    intent: List account groups
    question: Which groups of users exist in my account?
  - id: getGroup
    intent: Get a group
    question: What resources are in a specific group?
  - id: updateGroup
    intent: Update a group
    question: How do I rename a group or change its resources?
  - id: deleteGroup
    intent: Delete a group
    question: How do I delete a group?
  phrasing_ops: 6
  slug: avaya-group-management-api
- baseURL: https://core.{customerId}.ec.avayacloud.com
  baseurl_source: declared
  description: Group membership operations
  name: Avaya Group Users API
  phrasing_intents:
  - id: patchGroupsByGroupIdUsers
    intent: Add several users to a group
    question: How do I add a batch of users to a group?
  phrasing_ops: 1
  slug: avaya-group-users-api
- baseURL: https://core.{customerId}.ec.avayacloud.com
  baseurl_source: declared
  description: Group management operations
  name: Avaya Groups API
  phrasing_intents:
  - id: getGroups
    intent: List active user groups
    question: Which user groups exist in my account?
  - id: postGroups
    intent: Create a user group
    question: How do I create a new team group?
  - id: getGroupsByGroupId
    intent: Get a user group
    question: Who are the members of a specific group?
  - id: patchGroupsByGroupId
    intent: Update a user group
    question: How do I rename a group?
  phrasing_ops: 4
  slug: avaya-groups-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Holidays are non-working days where the contact center is not staffed by agents and therefore fall outside of the operating business hours.
  name: Avaya Holiday API
  phrasing_intents:
  - id: listHolidays
    intent: List holidays on a timetable
    question: Which holidays are set on a timetable?
  - id: createHoliday
    intent: Add a holiday to a timetable
    question: How do I add a bank holiday to a timetable?
  - id: getHoliday
    intent: Get a timetable holiday
    question: What dates does a particular holiday cover?
  - id: updateHoliday
    intent: Change a timetable holiday
    question: Can I change the dates of an existing holiday?
  - id: deleteHoliday
    intent: Remove a holiday from a timetable
    question: How do I remove a holiday from a timetable?
  phrasing_ops: 5
  slug: avaya-holiday-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: 'Administration of Avaya Hybrid Cloud Gateway. These API are expected to be called by an account administrator. HCG is the abbreviated form for Hybrid Cloud Gateway and is commonly used in the summary '
  name: Avaya Hybrid Cloud Gateway API
  phrasing_intents:
  - id: createHybridCloudGateway
    intent: Register a Hybrid Cloud Gateway
    question: How do I register a Hybrid Cloud Gateway with the cloud?
  - id: getAllHybridCloudGateways
    intent: List Hybrid Cloud Gateways
    question: Which Hybrid Cloud Gateways are registered in my account?
  - id: updateHybridCloudGateway
    intent: Update a Hybrid Cloud Gateway
    question: Can I change the public key or session managers on an existing HCG?
  - id: getHybridCloudGateway
    intent: Get a Hybrid Cloud Gateway
    question: What are the details of one Hybrid Cloud Gateway?
  - id: deleteHybridCloudGateway
    intent: Delete a Hybrid Cloud Gateway
    question: How do I remove a Hybrid Cloud Gateway from the cloud?
  - id: pushConfig
    intent: Re-push HCG configuration
    question: How do I force the cloud to re-push config to a Hybrid Cloud Gateway?
  - id: updateHCGConfigBySystemId
    intent: Update an HCG by system ID
    question: Can I change an existing Hybrid Cloud Gateway's public key by its system ID?
  phrasing_ops: 7
  slug: avaya-hybrid-cloud-gateway-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Administration of Hybrid Cloud Manager.This API is expected to be called by an account administrator.
  name: Avaya Hybrid Cloud Manager API
  phrasing_intents:
  - id: getHybridCloudManager
    intent: Get Hybrid Cloud Manager details
    question: What is the Hybrid Cloud Manager for my account?
  phrasing_ops: 1
  slug: avaya-hybrid-cloud-manager-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Management of hybrid extensions assigned to users. These API are expected to be called by an account administrator.
  name: Avaya Hybrid Extension API
  phrasing_intents:
  - id: listExtensions
    intent: List phone extensions
    question: Which phone extensions are on my account?
  - id: deleteExtension
    intent: Delete a phone extension
    question: How do I remove an old phone extension?
  phrasing_ops: 2
  slug: avaya-hybrid-extension-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Administration of Hybrid Skills. These APIs are expected to be called by an account administrator.
  name: Avaya Hybrid Skill API
  phrasing_intents:
  - id: createSkill
    intent: Create a hybrid agent skill
    question: How do I add a new agent skill like Sales to a communication manager?
  - id: getAllSkills
    intent: List hybrid agent skills
    question: Which agent skills are set up on my communication manager?
  - id: updateSkill
    intent: Update an existing hybrid skill
    question: Can I rename or renumber an existing agent skill?
  - id: getSkill
    intent: Get a hybrid skill
    question: What number and extension does a particular hybrid skill have?
  - id: deleteSkill
    intent: Delete a hybrid skill
    question: How do I remove a hybrid skill I no longer use?
  phrasing_ops: 5
  slug: avaya-hybrid-skill-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Represents the criteria with which a customer may be identified (Phone numbers, e-mail addresses, social media handles).
  name: Avaya Identifiers API
  phrasing_intents:
  - id: createIdentifier
    intent: Create a journey identifier
    question: How do I start collecting a new journey identifier like phone numbers?
  - id: getIdentifiers
    intent: List identifiers configured for journeys
    question: Which identifiers are configured to collect journey data for my account?
  - id: getIdentifier
    intent: Get one journey identifier
    question: What strength is a particular journey identifier set to?
  - id: updateIdentifier
    intent: Update a journey identifier
    question: How do I change the strength of an existing journey identifier?
  - id: deleteIdentifiers
    intent: Delete journey identifiers
    question: How do I stop collecting journey identifiers we no longer use?
  phrasing_ops: 5
  slug: avaya-identifiers-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Indicators are used to indicate the status of the conversation or the activity. For example, when a customer is typing a message, the typing indicator is sent to the contact center.
  name: Avaya Indicators API
  phrasing_intents:
  - id: sendTypingIndicator
    intent: Send a typing indicator to the contact center
    question: How do I tell the contact center the customer is typing?
  phrasing_ops: 1
  slug: avaya-indicators-api
- baseURL: https://core.{customerId}.ec.avayacloud.com
  baseurl_source: declared
  description: The Interactions API from Avaya — 1 operation(s) for interactions.
  name: Avaya Interactions API
  phrasing_intents:
  - id: createInteraction
    intent: Create a customer interaction
    question: How do I start a new customer engagement across voice, email or chat?
  phrasing_ops: 1
  slug: avaya-interactions-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Intervals are specific dates or working days of the week when the contact center is fully operational and staffed by agents and therefore fall with the operating business hours.
  name: Avaya Interval API
  phrasing_intents:
  - id: listIntervals
    intent: List intervals on a timetable
    question: What working hours intervals are set on a timetable?
  - id: createInterval
    intent: Add a working hours interval to a timetable
    question: How do I add a new working hours interval to a timetable?
  - id: getInterval
    intent: Get a timetable interval
    question: What hours does a specific interval on a timetable cover?
  - id: updateInterval
    intent: Change a timetable interval
    question: How do I change the hours of an existing interval on a timetable?
  - id: deleteInterval
    intent: Delete a timetable interval
    question: How do I remove an interval from a timetable?
  phrasing_ops: 5
  slug: avaya-interval-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Represents the history of Conversations and Engagements that a Customer has had with the business.
  name: Avaya Journey API
  phrasing_intents:
  - id: getJourneys
    intent: Search a customer's journey
    question: Can I find a customer's journey through a phone number?
  - id: createJourney
    intent: Link identifiers into a journey
    question: How do I link a phone number and email together as one customer journey?
  - id: unlinkIdentifier
    intent: Unlink an identifier from a journey
    question: Can I unlink a phone number from a customer's journey without deleting it?
  - id: listAgents
    intent: List agents on a journey
    question: Which agents handled a customer's journey on a channel in the last 30 days?
  phrasing_ops: 4
  slug: avaya-journey-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: The API provides jwt token used by SDK
  name: Avaya JWT Token API
  phrasing_intents:
  - id: generateDigitalChatToken
    intent: Generate a JWT token for web chat
    question: How do I get a chat token for a web chat integration?
  phrasing_ops: 1
  slug: avaya-jwt-token-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: The Locales supported for a each measure producer.
  name: Avaya Locales API
  phrasing_intents:
  - id: listAnalyticsLocales
    intent: List locales of a measure producer
    question: Which locales are available for a measure producer?
  phrasing_ops: 1
  slug: avaya-locales-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: This API is for managing location profiles. These API are expected to be called by an account administrator.
  name: Avaya Location Profile API
  phrasing_intents:
  - id: createLocationProfile
    intent: Create a location profile
    question: How do I create a location profile for a country code?
  - id: getAllLocationProfiles
    intent: List location profiles
    question: Which location profiles are available in my account?
  - id: updateLocationProfile
    intent: Update a location profile
    question: How do I change the country code on an existing location profile?
  - id: getLocationProfile
    intent: Get a location profile
    question: What country code and SIP servers does a location profile use?
  - id: deleteLocationProfile
    intent: Delete a location profile
    question: How do I delete a location profile?
  phrasing_ops: 5
  slug: avaya-location-profile-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Operations connected to measure producer management.
  name: Avaya Measure Producers API
  phrasing_intents:
  - id: getAnalyticsMeasureProducers
    intent: List measure producers
    question: Which measure producers are registered for my account?
  - id: getAnalyticsMeasureProducerDetails
    intent: Get a measure producer's details
    question: What dimensions and measures does a specific measure producer expose?
  phrasing_ops: 2
  slug: avaya-measure-producers-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: This tag is used to upload or download media using signed URI.
  name: Avaya Media API
  phrasing_intents:
  - id: uploadSignedMedia
    intent: Upload a media file with a signed URI
    question: How do I upload an image or video to a message using a signed media URI?
  - id: getSignedMedia
    intent: Download a media file with a signed URI
    question: How do I download an audio, video or image file using its signed media URI?
  phrasing_ops: 2
  slug: avaya-media-api
- baseURL: https://core.{customerId}.ec.avayacloud.com
  baseurl_source: declared
  description: Send end user messages to the contact center.
  name: Avaya Messaging API
  phrasing_intents:
  - id: sendDigitalAsyncMessage
    intent: Send a message to the contact center
    question: How do I send a customer's text message into the contact center?
  - id: endConversationSession
    intent: End a conversation session
    question: How do I end a conversation session that's still open?
  - id: generateSignedUploadUriv1
    intent: Get a signed upload URI for an attachment
    question: How do I upload a file for a message?
  - id: generateSignedDownloadUriv1
    intent: Get a signed download URI for an attachment
    question: How do I download a file attached to a message?
  phrasing_ops: 4
  slug: avaya-messaging-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: APIs to manage Microsoft Teams element in voice service.
  name: Avaya Microsoft Teams management API
  phrasing_intents:
  - id: createMSTeams
    intent: Add a Microsoft Teams element to an account
    question: How do I connect Microsoft Teams for VoIP on my account?
  - id: updateMSTeams
    intent: Update a Microsoft Teams element
    question: How do I change the domain on an existing Teams element?
  - id: getMSTeams
    intent: Get a Microsoft Teams element
    question: What domain and DID numbers are set on my Teams element?
  - id: deleteMSTeams
    intent: Delete a Microsoft Teams element
    question: How do I remove Microsoft Teams from my account?
  phrasing_ops: 4
  slug: avaya-microsoft-teams-management-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: APIs to manage Microsoft Teams SIP Trunk element in voice service.
  name: Avaya Microsoft Teams SIP Trunks API
  phrasing_intents:
  - id: getMSTeamsSIPTrunk
    intent: Get a Teams SIP trunk element
    question: How do I look up a Microsoft Teams SIP trunk by its element ID?
  phrasing_ops: 1
  slug: avaya-microsoft-teams-sip-trunks-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: APIs to manage a customer's organization structure
  name: Avaya Organization Structure API
  phrasing_intents:
  - id: createOrganizationNode
    intent: Create an organization node
    question: How do I add a new location or department node to the account hierarchy?
  - id: listOrganizationNodes
    intent: List organization nodes
    question: What organization nodes exist under an account?
  - id: getOrganizationNode
    intent: Get an organization node
    question: What are the details of one organization node?
  - id: updateOrganizationNode
    intent: Update an organization node
    question: How do I rename an existing organization node?
  - id: listOrganizationNodeStatuses
    intent: Check statuses of organization nodes
    question: What are the current statuses of several organization nodes?
  phrasing_ops: 5
  slug: avaya-organization-structure-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: APIs to manage Outbound Call Number Routing Rules in voice service by an account administrator.
  name: Avaya Outbound Number Routing Rules API
  phrasing_intents:
  - id: createOutboundRoutingRule
    intent: Add an outbound call routing rule
    question: How do I route calls starting with a prefix to a specific SIP trunk?
  - id: bulkUpdateOutboundRoutingRule
    intent: Update many outbound routing rules at once
    question: Can I change priority on several outbound routing rules in one request?
  - id: listOutboundRoutingRule
    intent: List outbound call routing rules
    question: Which SIP trunks route outbound calls in my account?
  - id: getOutboundRoutingRule
    intent: Get one outbound routing rule
    question: Which SIP trunk does a particular outbound routing rule send calls to?
  - id: updateOutboundRoutingRule
    intent: Update an outbound routing rule
    question: Can I change the SIP trunk a routing rule sends calls to?
  - id: deleteOutboundRoutingRule
    intent: Delete an outbound routing rule
    question: How do I stop a routing rule from sending outbound calls?
  phrasing_ops: 6
  slug: avaya-outbound-number-routing-rules-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: The Participant API from Avaya — 2 operation(s) for participant.
  name: Avaya Participant API
  phrasing_intents:
  - id: addParticipant
    intent: Add a participant to a journey engagement
    question: How do I add a treatment participant to a journey engagement?
  - id: removeParticipant
    intent: Remove a participant from a journey engagement
    question: How do I remove a participant from a journey engagement?
  phrasing_ops: 2
  slug: avaya-participant-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Management of phone numbers that are the entry point for contact center voice engagements. Phone number can be assigned and released.
  name: Avaya Phone Number API
  phrasing_intents:
  - id: addPhoneNumber
    intent: Assign an available phone number
    question: How do I assign a new phone number to my account?
  - id: searchPhoneNumbers
    intent: List phone numbers on an account
    question: Which phone numbers are assigned to my account?
  - id: releasePhoneNumber
    intent: Release a phone number from an account
    question: How do I remove a phone number from my account?
  - id: getPhoneNumber
    intent: Get a phone number's details
    question: What is the status and preferred media location of a phone number?
  - id: updatePhoneNumber
    intent: Rename or reassign a phone number
    question: Can I change the display name of an existing phone number?
  - id: listPhoneNumbers
    intent: Fetch several phone numbers by ID
    question: Can I fetch multiple phone numbers at once by their IDs?
  - id: validatePhoneNumbers
    intent: Check a batch of phone number IDs
    question: How do I find which phone number IDs in a batch are invalid?
  - id: getByPhoneNumbers
    intent: Look up phone number details by number
    question: What are the details of a specific phone number?
  phrasing_ops: 8
  slug: avaya-phone-number-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: A Profile is a grouping of individual features which are provisioned with pre-defined values that can be applied to a User.
  name: Avaya Profile API
  phrasing_intents:
  - id: listProfiles
    intent: List user profiles in an account
    question: Which user profiles exist in my account?
  - id: createProfile
    intent: Create a user profile
    question: How do I create a new user profile with roles and features?
  - id: updateProfile
    intent: Update a user profile
    question: How do I change the roles or features on an existing profile?
  - id: getProfile
    intent: Get a user profile
    question: What roles and features does a specific profile have?
  - id: deleteProfile
    intent: Delete a user profile
    question: How do I delete a user profile?
  - id: listProfileStatuses
    intent: Check status of profile changes
    question: Did the changes I made to my profiles finish?
  phrasing_ops: 6
  slug: avaya-profile-api
- baseURL: https://core.{customerId}.ec.avayacloud.com
  baseurl_source: declared
  description: 'Operations related to profile management: Create, Get, Update, Delete, List profiles.'
  name: Avaya Profile Management API
  phrasing_intents:
  - id: createProfile
    intent: Create a user profile
    question: How do I create a new profile with default settings for a license type?
  - id: listProfiles
    intent: List user profiles
    question: Which user profiles exist in my account?
  - id: getProfile
    intent: Get a user profile
    question: What settings does a particular profile have?
  - id: deleteProfile
    intent: Delete a user profile
    question: Can I permanently delete a profile?
  - id: updateProfile
    intent: Update a user profile
    question: How do I change the license type of an existing profile?
  - id: listProfileUsers
    intent: List users assigned to a profile
    question: Which users are assigned to a profile and which fields have they overridden?
  phrasing_ops: 6
  slug: avaya-profile-management-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: When a message for a conversation, represented by providerDialogId, is sent, a corresponding engagement and dialog is either created or existing engagement and dialog is utilized. The engagement and d
  name: Avaya Provider Dialogs API
  phrasing_intents:
  - id: disconnectProviderDialog
    intent: Close a live dialog with the customer
    question: How do I end a live conversation with a customer in AXP?
  phrasing_ops: 1
  slug: avaya-provider-dialogs-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Queue's are used to identify a pool of contact center agents for which Customer engagements can be matched and routed.
  name: Avaya Queue API
  phrasing_intents:
  - id: createQueue
    intent: Create a match queue
    question: How do I add a new queue for matching contacts?
  - id: listQueues
    intent: List match queues
    question: What queues are set up for matching contacts to agents?
  - id: getQueue
    intent: Get a match queue
    question: What timetable and after-contact work settings does a queue have?
  - id: updateQueue
    intent: Replace a match queue
    question: How do I change the name or timetable of an existing queue?
  - id: deleteQueue
    intent: Delete a match queue
    question: How do I remove a queue I no longer use?
  - id: bulkCreateQueues
    intent: Create several match queues at once
    question: Can I create many queues in one request?
  - id: bulkDeleteQueues
    intent: Delete several match queues at once
    question: Can I remove multiple queues in a single request?
  phrasing_ops: 7
  slug: avaya-queue-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Metrics associated with a routing queue.
  name: Avaya Queue Metrics API
  phrasing_intents:
  - id: getMetricsRequestPriorityAttributesOptional
    intent: Get metrics for a queue channel
    question: How long has the oldest engagement waited in a queue channel?
  - id: queryQueueMetrics
    intent: Get real-time queue metrics
    question: What is the queue occupancy and wait count for a queue right now?
  phrasing_ops: 2
  slug: avaya-queue-metrics-api
- baseURL: https://core.{customerId}.ec.avayacloud.com
  baseurl_source: declared
  description: Queue lifecycle management — create, retrieve, update, and delete queues.
  name: Avaya Queues API
  phrasing_intents:
  - id: createQueue
    intent: Create a queue
    question: How do I create a new queue for inbound calls?
  - id: listQueues
    intent: List queues
    question: Which queues are set up in my contact center?
  - id: describeQueue
    intent: Get a queue's configuration
    question: What are the full settings of one queue?
  - id: updateQueue
    intent: Update a queue
    question: How do I rename an existing queue?
  - id: deleteQueue
    intent: Delete a queue
    question: How do I delete a queue I no longer use?
  phrasing_ops: 5
  slug: avaya-queues-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Reason codes are a set of codes that agents can select from agent desktop clients to further describe their current activity or state. Reason Codes consist of a unique codeName, codeNumber and codeTyp
  name: Avaya Reason Codes API
  phrasing_intents:
  - id: listReasonCodes
    intent: List reason codes for a communication manager
    question: What reason codes are defined for a communication manager?
  - id: createReasonCode
    intent: Create a reason code
    question: How do I add a reason code agents can select in the agent desktop?
  - id: updateReasonCode
    intent: Update a reason code
    question: Can I change the name or description of an existing reason code?
  - id: getReasonCode
    intent: Get a reason code
    question: What name and number does a given reason code have?
  - id: deleteReasonCode
    intent: Delete a reason code
    question: How do I remove a reason code agents no longer use?
  phrasing_ops: 5
  slug: avaya-reason-codes-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Manage outbound campaign records
  name: Avaya Records API
  phrasing_intents:
  - id: setValue
    intent: Set a field value on a call record
    question: How do I update a field on a record using its call ID?
  - id: getData
    intent: Extract initiative records for a date range
    question: How do I pull all the records from an initiative between two dates?
  - id: getDataWithAgent
    intent: Extract initiative records with agent names
    question: How do I get the attempted records from an initiative along with the agent names?
  - id: getRecord
    intent: Get a single record by call ID
    question: How do I look up one record by its call ID?
  - id: searchRecord
    intent: Search initiative records by field value
    question: How do I find records in an initiative that match a field value?
  - id: insertRecord
    intent: Insert a record into a data set
    question: How do I add a new record to a data set?
  - id: insertNextRecord
    intent: Insert a record as the next for an agent
    question: How do I put a new record at the top of an agent's queue?
  - id: insertRecordWithCallback
    intent: Insert a record and set an agent callback
    question: How do I schedule a callback for an agent on a new record?
  phrasing_ops: 15
  slug: avaya-records-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: A Report is a collection of contact center measurements related to a particular dimension.
  name: Avaya Reports API
  phrasing_intents:
  - id: listHistoricalReportNames
    intent: List an account's historical reports
    question: Which historical reports are available for my account?
  - id: getHistoricalReport
    intent: Get historical report data
    question: How do I pull the historical data for a report?
  phrasing_ops: 2
  slug: avaya-reports-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Resource Partitions are grouping of any resources like CLID which are used while making outgoing communication. These resource partitions ultimately assigned to the user. This will help to provide acc
  name: Avaya Resource Partition API
  phrasing_intents:
  - id: listResourcePartitions
    intent: List resource partitions
    question: Which resource partitions exist in my account?
  - id: createResourcePartition
    intent: Create a resource partition
    question: How do I create a partition to group resources?
  - id: getResourcePartition
    intent: Get a resource partition
    question: What resources are in a particular partition?
  - id: updateResourcePartition
    intent: Update a resource partition
    question: How do I change the resources in an existing partition?
  - id: deleteResourcePartition
    intent: Delete a resource partition
    question: How do I remove a resource partition?
  - id: deleteResourceId
    intent: Delete a resource partition
    question: How do I delete an LU or IVR resource partition from an account?
  phrasing_ops: 6
  slug: avaya-resource-partition-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Sessions are used to hold context information about the customer and the clients used by the customer. A customer can have multiple active sessions at the same time. Sessions can be passed on any expl
  name: Avaya Sessions API
  phrasing_intents:
  - id: createDigitalSession
    intent: Start a chat session for a customer
    question: How do I open a chat session for a customer on my account?
  - id: getDigitalSession
    intent: Get a chat session's details
    question: What are the details of a customer's chat session?
  - id: deleteDigitalSession
    intent: Close a customer's chat session
    question: How do I end a customer's chat session?
  - id: appendIdentifiersInDigitalSession
    intent: Add customer identifiers to a session
    question: How do I add another phone number to an existing chat session?
  - id: updateSessionParametersInDigitalSession
    intent: Update session parameters
    question: How do I change the session parameters of an existing chat session?
  phrasing_ops: 5
  slug: avaya-sessions-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: This section is to used to generate signed uri for the respective request.
  name: Avaya Signed URI API
  phrasing_intents:
  - id: signedMediaUploadUri
    intent: Generate a signed upload URI for media
    question: How do I get a signed link to upload an audio file to a media store?
  - id: signedMediaDownloadUri
    intent: Get a signed download URI for media
    question: How do I download a stored image using a signed link?
  phrasing_ops: 2
  slug: avaya-signed-uri-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: This API is used to get list of all SIP trunk elements and update caller id for an account administrator.
  name: Avaya SIP Trunks API
  phrasing_intents:
  - id: getSipTrunks
    intent: List SIP trunks
    question: Which SIP trunks are configured for my account?
  - id: UpdateSipTrunk
    intent: Update a SIP trunk's caller ID
    question: How do I change the caller ID on a SIP trunk?
  phrasing_ops: 2
  slug: avaya-sip-trunks-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Manage skills and agent/campaigns assignments
  name: Avaya Skills API
  phrasing_intents:
  - id: getSkillIDs
    intent: Find skill IDs by initiative, name or agent
    question: Which skills are assigned to a particular agent?
  - id: getSkillsInfo
    intent: Get detailed information about a skill
    question: Which agents and groups are assigned to a skill?
  - id: addEditInitiativeToSkill
    intent: Add an initiative to a skill
    question: How do I connect an outbound initiative to an existing skill?
  - id: addEditUserToSkill
    intent: Add a user to a skill
    question: How do I assign an agent to a skill?
  - id: removeInitiativeFromSkill
    intent: Remove an initiative from a skill
    question: How do I disconnect an initiative from a skill?
  - id: removeUserFromSkill
    intent: Remove a user from a skill
    question: How do I take a user off a skill so they stop receiving calls for it?
  phrasing_ops: 6
  slug: avaya-skills-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Manage subscriptions for digital events.
  name: Avaya Subscriptions API
  phrasing_intents:
  - id: createDigitalWebhookSubscription
    intent: Subscribe to digital events with a callback URL
    question: How do I get notified by webhook when a digital event happens?
  - id: listDigitalWebhookSubscriptions
    intent: List webhook subscriptions for a channel provider
    question: Which webhook subscriptions exist for a given channel provider?
  - id: getDigitalWebhookSubscription
    intent: Get a digital webhook subscription
    question: What callback URL and event types does a digital subscription use?
  - id: deleteDigitalWebhookSubscription
    intent: Delete a digital webhook subscription
    question: How do I stop a digital subscription from receiving notifications?
  - id: updateDigitalWebhookSubscription
    intent: Replace a digital webhook subscription
    question: How do I change the callback URL of an existing digital subscription?
  - id: updateSubscriptionLegacy
    intent: Update a digital subscription (legacy)
    question: Is there an older endpoint that updates a digital subscription's events?
  - id: createSubscription
    intent: Subscribe to event families with a callback URL
    question: How do I receive notifications for a family of events at a webhook URL?
  - id: listSubscriptions
    intent: List all notification subscriptions
    question: Which notification subscriptions exist for my account?
  phrasing_ops: 13
  slug: avaya-subscriptions-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Set of API to initiate synchronization of data from Aura to AXP admin. These API are expected to be called by an account administrator.
  name: Avaya Sync Aura Entities API
  phrasing_intents:
  - id: initiateSync
    intent: Sync Aura entities from a Communication Manager
    question: How do I sync Aura entities from a Communication Manager?
  phrasing_ops: 1
  slug: avaya-sync-aura-entities-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Administration of System Manager. These API are expected to be called by an account administrator.
  name: Avaya System Manager API
  phrasing_intents:
  - id: createSystemManager
    intent: Create a system manager
    question: How do I add a new system manager to an account?
  - id: getAllSystemManagers
    intent: List system managers
    question: Which system managers are registered for my account?
  - id: updateSystemManager
    intent: Update a system manager
    question: Can I change the hostname or username of an existing system manager?
  - id: getSystemManager
    intent: Get a system manager
    question: What hostname and credentials does a particular system manager use?
  - id: deleteSystemManager
    intent: Delete a system manager
    question: How do I remove a system manager from an account?
  phrasing_ops: 5
  slug: avaya-system-manager-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Timetables are a time zone specific schedule of holidays (non-working days) and intervals (working days).
  name: Avaya Timetable API
  phrasing_intents:
  - id: listTimetables
    intent: List an account's working hour timetables
    question: Which working hour timetables are configured for my account?
  - id: createTimetable
    intent: Create a working hour timetable
    question: How do I define a new set of working hours for an account?
  - id: getTimetable
    intent: Get a working hour timetable
    question: What time zone and hours does a particular timetable use?
  - id: updateTimetable
    intent: Update a working hour timetable
    question: Can I change the hours or time zone of an existing timetable?
  - id: deleteTimetable
    intent: Delete a working hour timetable
    question: How do I remove a timetable I no longer use?
  phrasing_ops: 5
  slug: avaya-timetable-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Save transcript of a dialog that captures messages exchanged between different participants
  name: Avaya Transcript API
  phrasing_intents:
  - id: saveTranscript
    intent: Save a dialog's transcript
    question: How do I save the messages exchanged in a dialog?
  phrasing_ops: 1
  slug: avaya-transcript-api
- baseURL: https://core.{customerId}.ec.avayacloud.com
  baseurl_source: declared
  description: The Transcription API from Avaya — 2 operation(s) for transcription.
  name: Avaya Transcription API
  phrasing_intents:
  - id: postTranscript
    intent: Add messages to a conversation transcript
    question: How do I log a customer message into a conversation's transcript?
  - id: getTranscript
    intent: Get the full transcript of a conversation
    question: How do I get every message exchanged in a conversation?
  - id: getEmailTranscript
    intent: Get the email transcript of a conversation
    question: How do I get the full email thread for a conversation?
  phrasing_ops: 3
  slug: avaya-transcription-api
- baseURL: https://core.{customerId}.ec.avayacloud.com
  baseurl_source: declared
  description: Endpoints for creating and retrieving transcript messages
  name: Avaya Transcripts API
  phrasing_intents:
  - id: transcripts.sendBatch
    intent: Send transcript messages for an interaction
    question: How do I send a batch of transcript lines for a contact center interaction?
  - id: transcripts.get
    intent: Get an interaction's transcript messages
    question: What did the agent and customer say in a contact center interaction?
  phrasing_ops: 2
  slug: avaya-transcripts-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Represents a user in the system. A user can be an Agent, Supervisor or an Administrator.
  name: Avaya User API
  phrasing_intents:
  - id: listUsers
    intent: List users in an account
    question: Who are all the users in my account?
  - id: createUser
    intent: Create a user in an account
    question: How do I add a new user to an account?
  - id: updateUser
    intent: Update a user
    question: How do I change a user's email or roles?
  - id: getUser
    intent: Get a user
    question: What are the details of a specific user?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from an account?
  - id: searchUsers
    intent: Search users by criteria
    question: Can I search users by a filter like login ID?
  - id: listUserStatuses
    intent: List statuses of users
    question: What is the current status of several users?
  - id: listResourcePartitionsByUserId
    intent: List a user's resource partitions
    question: Which resource partitions does a user belong to?
  phrasing_ops: 17
  slug: avaya-user-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Represents the set of rules to be followed for the user passwords.
  name: Avaya User Password Policy API
  phrasing_intents:
  - id: getPasswordPolicy
    intent: Get an account's password policy
    question: What password rules apply to my account?
  - id: updatePasswordPolicy
    intent: Update an account's password policy
    question: How do I make passwords longer or require more special characters?
  phrasing_ops: 2
  slug: avaya-user-password-policy-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Manage system users
  name: Avaya Users API
  phrasing_intents:
  - id: getUsers
    intent: List all users
    question: Which users are configured in the outbound system?
  - id: createApiUser
    intent: Create an API-only user
    question: How do I create a user that can only call the API and not log in to the outbound interface?
  - id: deleteUsers
    intent: Delete a user
    question: How do I remove a user from the outbound system?
  - id: setCRMID
    intent: Set a user's CRM ID
    question: How do I link a user to a CRM record by setting their CRM ID?
  - id: setExtension
    intent: Set an agent's extension
    question: How do I set the SIP extension or dial-in number for an agent?
  - id: getUserId
    intent: Find a user by a CRM key-value pair
    question: How do I find a user's ID when I only have a value stored in their CRM field?
  phrasing_ops: 6
  slug: avaya-users-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: A UX Profile represents a layout that can be applied to a user when using Avaya Workspaces.
  name: Avaya UX Profile API
  phrasing_intents:
  - id: listUXProfiles
    intent: List user experience profiles
    question: Which user experience profiles exist in my account?
  phrasing_ops: 1
  slug: avaya-ux-profile-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: APIs to export the Voice Numbers and Agent Extensions and its associated fields in a CSV file for account administrator.
  name: Avaya Voice Numbers And Extensions API
  phrasing_intents:
  - id: exportNumbersAndExtensions
    intent: Export voice numbers and extensions as CSV
    question: Can I export my account's phone numbers and agent extensions to a CSV file?
  phrasing_ops: 1
  slug: avaya-voice-numbers-and-extensions-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Represents Voice Plan of configured Communication Managers for Account Administrator. These API are expected to be called by an account administrator.
  name: Avaya Voice Plan API
  phrasing_intents:
  - id: getVoicePlans
    intent: List voice plans on a Communication Manager
    question: Which voice plans are configured on our Communication Manager server?
  - id: createVoicePlan
    intent: Create a voice plan
    question: How do I create a new voice plan for a user profile?
  - id: updateVoicePlan
    intent: Update a voice plan
    question: How do I change the dial ranges on an existing voice plan?
  - id: getVoicePlan
    intent: Get a voice plan
    question: What type and status does a particular voice plan have?
  - id: deleteVoicePlan
    intent: Delete a voice plan
    question: How do I remove a voice plan I no longer use?
  phrasing_ops: 5
  slug: avaya-voice-plan-api
- baseURL: https://core.{customerId}.ec.avayacloud.com
  baseurl_source: declared
  description: The Workflow Sessions API from Avaya — 5 operation(s) for workflow sessions.
  name: Avaya Workflow Sessions API
  phrasing_intents:
  - id: startWorkflowSession
    intent: Start a workflow session
    question: How do I kick off a workflow session from my own app?
  - id: getWorkflowSessionStatus
    intent: Check a workflow session's status
    question: Has my workflow session finished yet?
  - id: postWorkflowsSessions
    intent: Start a workflow session (legacy path)
    question: Is there an older /workflows/sessions endpoint for starting workflows?
  - id: getApiWorkflowV1WorkflowsSessionsByWorkflowSessionId
    intent: Get a workflow session's status
    question: Can I fetch a workflow session's status from the /api/workflow/v1 path?
  - id: processWorkflowSession
    intent: Advance a workflow session to the next step
    question: How do I advance a workflow session to the next step manually?
  phrasing_ops: 5
  slug: avaya-workflow-sessions-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Workspaces is a web-based application that provides a unified agent desktop. This API return the URL details.
  name: Avaya Workspaces API
  phrasing_intents:
  - id: getWorkspaces
    intent: List workspaces in an account
    question: Which workspaces exist in my account?
  phrasing_ops: 1
  slug: avaya-workspaces-api
- baseURL: https://{region}.api.avayacloud.com
  baseurl_source: declared
  description: Manage data sets within campaigns
  name: Avaya Datasets API
  phrasing_intents:
  - id: createDataSet
    intent: Create a data set for an initiative
    question: How do I create a data set of phone numbers for an outbound calling initiative?
  - id: updateDataSetStatus
    intent: Activate, hide or deactivate a data set
    question: How do I hide a data set so it's not used in campaigns?
  phrasing_ops: 2
  slug: avaya-datasets-api
artifact_total: 100
asyncapis:
- description: ''
  name: Avaya Webhooks
  slug: avaya-webhooks
common:
- group: other
  href: https://artifacts.apis.io/avaya/capabilities/avaya-capability-edges.yml
  title: Avaya Business Capability Map
  type: CapabilityMap
  url: capabilities/avaya-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.avaya.com/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.avayacloud.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.avayacloud.com/avaya-infinity/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developers.avayacloud.com/avaya-infinity/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.avayacloud.com/avaya-infinity/docs/quick-start
- group: operate
  title: ''
  type: Support
  url: https://support.avaya.com/support/en/public
- group: company
  title: ''
  type: Blog
  url: https://www.avaya.com/en/blogs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/avaya
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/avaya/
- group: start
  title: ''
  type: SignUp
  url: https://developers.avayacloud.com/avaya-infinity/docs/obtaining-a-client-id-and-secret-from-avaya
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avaya.com/en/privacy/commitment/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avaya.com/en/legal/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/avaya-axp/avaya-experience-platform
- group: commercial
  href: https://artifacts.apis.io/avaya/plans/avaya-plans-pricing.yml
  title: ''
  type: Pricing
  url: plans/avaya-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/avaya/plans/avaya-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/avaya-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/avaya/rate-limits/avaya-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/avaya-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/avaya/packages/avaya-packages.yml
  title: ''
  type: Packages
  url: packages/avaya-packages.yml
- group: build
  href: https://artifacts.apis.io/avaya/packages/avaya-packages.yml
  title: ''
  type: SDKs
  url: packages/avaya-packages.yml
- group: build
  href: https://artifacts.apis.io/avaya/cli/avaya-cli.yml
  title: ''
  type: CLI
  url: cli/avaya-cli.yml
- group: design
  href: https://artifacts.apis.io/avaya/components/avaya-components.yml
  title: ''
  type: Components
  url: components/avaya-components.yml
- group: agent
  href: https://artifacts.apis.io/avaya/well-known/avaya-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avaya-well-known.yml
- group: other
  href: https://artifacts.apis.io/avaya/well-known/avaya-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/avaya-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/avaya/llms/avaya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avaya-llms.txt
- group: design
  href: https://artifacts.apis.io/avaya/asyncapi/avaya-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/avaya-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/avaya/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/avaya/conventions/avaya-conventions.yml
  title: ''
  type: Conventions
  url: conventions/avaya-conventions.yml
- group: design
  href: https://artifacts.apis.io/avaya/errors/avaya-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/avaya-problem-types.yml
- group: design
  href: https://artifacts.apis.io/avaya/data-model/avaya-data-model.yml
  title: ''
  type: DataModel
  url: data-model/avaya-data-model.yml
- group: design
  href: https://artifacts.apis.io/avaya/lifecycle/avaya-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/avaya-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.avayacloud.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.avayacloud.com/avaya-experience-platform/docs/api-deprecation-notices
- group: operate
  href: https://artifacts.apis.io/avaya/changelog/avaya-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/avaya-changelog.yml
- group: design
  href: https://artifacts.apis.io/avaya/conformance/avaya-conformance.yml
  title: ''
  type: Conformance
  url: conformance/avaya-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.avaya.com/en/trust-center/compliance/
- group: auth
  href: https://artifacts.apis.io/avaya/security/avaya-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/avaya-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/avaya/security/avaya-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/avaya-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://support.avaya.com/css/public/documents/100045520
- group: auth
  href: https://artifacts.apis.io/avaya/security/avaya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avaya-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/avaya/authentication/avaya-authentication.yml
  title: ''
  type: Authentication
  url: authentication/avaya-authentication.yml
- group: auth
  href: https://artifacts.apis.io/avaya/scopes/avaya-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/avaya-scopes.yml
- group: agent
  href: https://artifacts.apis.io/avaya/agentic-access/avaya-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/avaya-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/avaya/mcp/avaya-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/avaya-mcp.yml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-admin-account-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-admin-account-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-admin-element-inventory-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-admin-element-inventory-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-admin-group-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-admin-group-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-admin-match-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-admin-match-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-admin-timetable-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-admin-timetable-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-admin-user-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-admin-user-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-admin-voice-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-admin-voice-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-analytics-historical-data-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-analytics-historical-data-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-analytics-historical-data-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-analytics-historical-data-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-analytics-producer-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-analytics-producer-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-auth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-auth-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-customer-journey-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-customer-journey-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-digital-custom-chat-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-digital-custom-chat-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-digital-custom-messaging-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-digital-custom-messaging-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-digital-notification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-digital-notification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-digital-sdk-auth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-digital-sdk-auth-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-digital-signed-media-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-digital-signed-media-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-digital-signed-media-uri-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-digital-signed-media-uri-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-draft-retrieval-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-draft-retrieval-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-draft-save-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-draft-save-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-notification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-notification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-routing-queue-metrics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-routing-queue-metrics-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-transcript-retrieval-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-transcript-retrieval-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-axp-transcript-save-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-axp-transcript-save-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-infinity-access-token-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-infinity-access-token-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-infinity-analytics-historical-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-infinity-analytics-historical-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-infinity-groups-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-infinity-groups-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-infinity-messaging-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-infinity-messaging-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-infinity-notification-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-infinity-notification-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-infinity-notifications-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-infinity-notifications-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-infinity-outbound-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-infinity-outbound-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-infinity-profile-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-infinity-profile-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-infinity-queue-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-infinity-queue-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-infinity-queue-metrics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-infinity-queue-metrics-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-infinity-transcription-interactions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-infinity-transcription-interactions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-infinity-transcripts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-infinity-transcripts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-infinity-user-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-infinity-user-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-infinity-workflow-execution-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-infinity-workflow-execution-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-infinity-workflow-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-infinity-workflow-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/overlays/avaya-infinity-workflow-sessions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avaya-infinity-workflow-sessions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-open-interfaces-sessionserviceinterface.wsdl
  title: AACC Open Interfaces — SessionService (43 operations)
  type: WSDL
  url: wsdl/avaya-aacc-open-interfaces-sessionserviceinterface.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-open-interfaces-contactserviceinterface.wsdl
  title: AACC Open Interfaces — ContactService (25 operations)
  type: WSDL
  url: wsdl/avaya-aacc-open-interfaces-contactserviceinterface.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-open-interfaces-addressserviceinterface.wsdl
  title: AACC Open Interfaces — AddressService (22 operations)
  type: WSDL
  url: wsdl/avaya-aacc-open-interfaces-addressserviceinterface.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-open-interfaces-terminalconnectionserviceinterface.wsdl
  title: AACC Open Interfaces — TerminalConnectionService (20 operations)
  type: WSDL
  url: wsdl/avaya-aacc-open-interfaces-terminalconnectionserviceinterface.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-open-interfaces-agentserviceinterface.wsdl
  title: AACC Open Interfaces — AgentService (18 operations)
  type: WSDL
  url: wsdl/avaya-aacc-open-interfaces-agentserviceinterface.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-open-interfaces-terminalserviceinterface.wsdl
  title: AACC Open Interfaces — TerminalService (17 operations)
  type: WSDL
  url: wsdl/avaya-aacc-open-interfaces-terminalserviceinterface.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-open-interfaces-agentterminalserviceinterface.wsdl
  title: AACC Open Interfaces — AgentTerminalService (16 operations)
  type: WSDL
  url: wsdl/avaya-aacc-open-interfaces-agentterminalserviceinterface.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-open-interfaces-connectionserviceinterface.wsdl
  title: AACC Open Interfaces — ConnectionService (16 operations)
  type: WSDL
  url: wsdl/avaya-aacc-open-interfaces-connectionserviceinterface.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-open-interfaces-contactmanagerserviceinterface.wsdl
  title: AACC Open Interfaces — ContactManagerService (15 operations)
  type: WSDL
  url: wsdl/avaya-aacc-open-interfaces-contactmanagerserviceinterface.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-open-interfaces-openqinterface.wsdl
  title: AACC Open Interfaces — OpenQ (15 operations)
  type: WSDL
  url: wsdl/avaya-aacc-open-interfaces-openqinterface.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-open-interfaces-dalcallbackserviceinterface.wsdl
  title: AACC Open Interfaces — DALCallbackService (13 operations)
  type: WSDL
  url: wsdl/avaya-aacc-open-interfaces-dalcallbackserviceinterface.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-open-interfaces-agentterminalconnectionserviceinterface.wsdl
  title: AACC Open Interfaces — AgentTerminalConnectionService (12 operations)
  type: WSDL
  url: wsdl/avaya-aacc-open-interfaces-agentterminalconnectionserviceinterface.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-open-interfaces-userserviceinterface.wsdl
  title: AACC Open Interfaces — UserService (10 operations)
  type: WSDL
  url: wsdl/avaya-aacc-open-interfaces-userserviceinterface.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-open-interfaces-routepointconnectionserviceinterface.wsdl
  title: AACC Open Interfaces — RoutePointConnectionService (5 operations)
  type: WSDL
  url: wsdl/avaya-aacc-open-interfaces-routepointconnectionserviceinterface.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-open-interfaces-metricsserviceinterface.wsdl
  title: AACC Open Interfaces — MetricsService (5 operations)
  type: WSDL
  url: wsdl/avaya-aacc-open-interfaces-metricsserviceinterface.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-open-interfaces-routepointaddressserviceinterface.wsdl
  title: AACC Open Interfaces — RoutePointAddressService (4 operations)
  type: WSDL
  url: wsdl/avaya-aacc-open-interfaces-routepointaddressserviceinterface.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-open-interfaces-notificationproducerinterface.wsdl
  title: AACC Open Interfaces — NotificationProducer (WS-BaseNotification, 4 operations)
  type: WSDL
  url: wsdl/avaya-aacc-open-interfaces-notificationproducerinterface.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-open-interfaces-opennetworkinginterface.wsdl
  title: AACC Open Interfaces — OpenNetworking (3 operations)
  type: WSDL
  url: wsdl/avaya-aacc-open-interfaces-opennetworkinginterface.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-open-interfaces-statsnotificationproducerinterface.wsdl
  title: AACC Open Interfaces — StatsNotificationProducer (3 operations)
  type: WSDL
  url: wsdl/avaya-aacc-open-interfaces-statsnotificationproducerinterface.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-ccmm-agent-agentemailws.wsdl
  title: AACC CCMM Agent Web Services — Email (17 operations)
  type: WSDL
  url: wsdl/avaya-aacc-ccmm-agent-agentemailws.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-ccmm-agent-agentwebcommws.wsdl
  title: AACC CCMM Agent Web Services — Web Communication (5 operations)
  type: WSDL
  url: wsdl/avaya-aacc-ccmm-agent-agentwebcommws.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-ccmm-agent-agentcontactws.wsdl
  title: AACC CCMM Agent Web Services — Contact (3 operations)
  type: WSDL
  url: wsdl/avaya-aacc-ccmm-agent-agentcontactws.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-ccmm-agent-agentutilityws.wsdl
  title: AACC CCMM Agent Web Services — Utility (2 operations)
  type: WSDL
  url: wsdl/avaya-aacc-ccmm-agent-agentutilityws.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-ccmm-outbound-outboundcontactws.wsdl
  title: AACC CCMM Outbound Web Services — Contact (5 operations)
  type: WSDL
  url: wsdl/avaya-aacc-ccmm-outbound-outboundcontactws.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-ccmm-outbound-outboundcampaignws.wsdl
  title: AACC CCMM Outbound Web Services — Campaign (3 operations)
  type: WSDL
  url: wsdl/avaya-aacc-ccmm-outbound-outboundcampaignws.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-aacc-ccmm-outbound-outboundutilityws.wsdl
  title: AACC CCMM Outbound Web Services — Utility (2 operations)
  type: WSDL
  url: wsdl/avaya-aacc-ccmm-outbound-outboundutilityws.wsdl
- group: other
  href: https://artifacts.apis.io/avaya/wsdl/avaya-wsdl.yml
  title: SOAP contract inventory — 56 WSDLs, 25 services, 307 operations (provenance + harvest record)
  type: WSDL
  url: wsdl/avaya-wsdl.yml
- group: other
  href: https://artifacts.apis.io/avaya/grpc/avaya-ip-office-mtcti3.proto
  title: IP Office MTCTI-3 message schema (proto3, 68 messages, 12 enums, no rpc services)
  type: Protobuf
  url: grpc/avaya-ip-office-mtcti3.proto
- group: other
  href: https://artifacts.apis.io/avaya/grpc/avaya-protobuf.yml
  title: Protobuf harvest record
  type: Protobuf
  url: grpc/avaya-protobuf.yml
- group: other
  href: https://artifacts.apis.io/avaya/compliance/avaya-compliance.yml
  title: ''
  type: Attestations
  url: compliance/avaya-compliance.yml
created: '2026-01-01'
description: 'Avaya is a global enterprise communications company whose developer surface spans two cloud platforms: Avaya Infinity, the cloud-native customer experience platform launched in 2025, and Avaya Experience Platform (AXP), the CCaaS generation that preceded it. Between them they publish 40 OpenAPI 3.0 documents and 367 operations across administration (users, groups, profiles, queues, timetables, extensions, Communication Manager and hybrid cloud gateways), customer journey and engagement history, digital chat and custom messaging, transcripts, historical and real-time analytics, workflow sessions, outbound campaigns, and a webhook/WebSocket event surface. Authentication is a bearer JWT issued by a per-tenant Keycloak realm, carried alongside a tenant appkey header; every path is rooted at an account id and the Infinity host itself is per-tenant. Avaya publishes an llms.txt, an RFC 9727 API catalog, a public Postman workspace and first-party JavaScript SDKs, but no MCP server,
  no idempotency mechanism and no public pricing.'
finops:
- has_sources: true
  method: derived
  name: Avaya Finops
  primary_unit: ''
  service_category: ''
  slug: avaya-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/avaya.png
layout: provider
modified: '2026-09-17'
name: Avaya
nav: Providers
network: true
overview: 'Avaya publishes 40 API contracts, indexed on the [APIs.io](https://apis.io/) network as 84 APIs, including Access Token API, Account API, Agent Location API, and 81 more. Tagged areas include Communications, Contact Center, Collaboration, Artificial Intelligence, and UCaaS.


  The Avaya catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Avaya''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, pricing, and 106 more developer resources.'
plans:
- name: Avaya Plans Pricing
  plan_count: 0
  slug: avaya-plans-pricing
press:
- date: ''
  title: Avaya Chooses Gemini Enterprise and Google Workspace ...
  url: https://www.businesswire.com/news/home/20251230219645/en/Avaya-Chooses-Gemini-Enterprise-and-Google-Workspace-for-AI-Driven-Collaboration-and-Next-Gen-Workplace-Productivity
- date: ''
  title: 'Avaya news: Avaya Infinity to support secure AI interaction'
  url: https://www.convergedsystems.com/blog/avaya-news-july-2025-avaya-infinity-platform-to-add-ai-model-context-protocol-mcp/
- date: ''
  title: 'Avaya Infinity Platform: AI-Powered CCaaS & CX Solutions'
  url: https://www.avaya.com/en/products/infinity-platform/
- date: ''
  title: Avaya to support Model Context Protocol, collaborate with ...
  url: https://www.linkedin.com/posts/avaya_avaya-is-thrilled-to-share-that-the-avaya-activity-7353409534989635584-MN14
- date: ''
  title: Artificial Intelligence | Avaya Trust Center
  url: https://www.avaya.com/en/trust-center/artificial-intelligence/
random_paper: 10
rate_limits:
- limit_count: 0
  name: Avaya Rate Limits
  slug: avaya-rate-limits
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Avaya API Rules
  rule_count: 75
  severity_counts:
    error: 45
    hint: 0
    info: 8
    warn: 22
  slug: avaya-rules
scopes:
- name: Avaya Scopes
  scope_count: 1
  slug: avaya-scopes
  summary_line: 1 scope · clientCredentials/password
score:
  band: strong
  composite: 64.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.3
      facet: regulatory
      mean: 15.1
      score: 43.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 60.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.87
  coverage:
    artifact_dirs: 41
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 64.5
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 57.1
  previous_composite: 64.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 84
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/avaya/avaya-2026-06-20T172723.png
security:
- kind: authentication
  name: Avaya Authentication
  slug: avaya-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Avaya Domain Security
  slug: avaya-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Avaya Vulnerability Disclosure
  slug: avaya-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Avaya Trust Center
  slug: avaya-trust-center
  summary_line: FedRAMP
skill_count: 5
skills:
- name: Bulk-provision Avaya Experience Platform users as an async job
  slug: avaya-axp-bulk-provision-users
  url: https://artifacts.apis.io/avaya/skills/avaya-axp-bulk-provision-users.md
- name: Look up a customer journey and annotate an engagement on AXP
  slug: avaya-axp-customer-journey-lookup
  url: https://artifacts.apis.io/avaya/skills/avaya-axp-customer-journey-lookup.md
- name: Run a custom digital chat engagement on Avaya Experience Platform
  slug: avaya-axp-run-a-digital-engagement
  url: https://artifacts.apis.io/avaya/skills/avaya-axp-run-a-digital-engagement.md
- name: Authenticate with Avaya Infinity and read live queue metrics
  slug: avaya-infinity-authenticate-and-read-queue-metrics
  url: https://artifacts.apis.io/avaya/skills/avaya-infinity-authenticate-and-read-queue-metrics.md
- name: Subscribe to Avaya Infinity events and keep the subscription alive
  slug: avaya-infinity-subscribe-to-events
  url: https://artifacts.apis.io/avaya/skills/avaya-infinity-subscribe-to-events.md
slug: avaya
tags:
- Communications
- Contact Center
- Collaboration
- Artificial Intelligence
- UCaaS
- CCaaS
- Customer Experience
- Telephony
- Webhook
- Enterprise Software
- Unified Communications
- Customer Service
website: https://www.avaya.com/en/
---
