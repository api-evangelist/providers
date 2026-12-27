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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 470
  human_in_the_loop: 7
  name: CESNET Agentic Access
  operation_count: 989
  slug: cesnet-agentic-access
  summary_line: 989 operations · 470 acting · 7 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: AttributesManager RPC API in Perun
  name: CESNET Attributes Manager API
  slug: cesnet-attributesmanager-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: AuditMessage RPC API in Perun
  name: CESNET Audit Messages Manager API
  phrasing_intents:
  - id: getMessages
    intent: Get the newest audit messages
    question: What are the 100 most recent audit log messages?
  - id: getMessagesByCount
    intent: Get audit messages by ID range
    question: How do I fetch audit messages between the newest and a number back?
  - id: getMessagesByIdAndCount
    intent: Get audit messages after a given ID
    question: Can I fetch audit messages starting from a specific message ID?
  - id: getMessagesPage
    intent: Page through audit messages
    question: How do I page through audit messages with a query?
  - id: pollConsumerMessages
    intent: Poll audit messages for a consumer
    question: How do I get audit messages a consumer hasn't processed yet?
  - id: setLastProcessedId
    intent: Set a consumer's last processed audit message
    question: How do I mark a consumer's last processed audit message?
  - id: createAuditerConsumer
    intent: Create an audit consumer
    question: How do I create a new consumer to read audit messages?
  - id: getAllAuditerConsumers
    intent: List all audit consumers
    question: Which consumers are reading audit messages?
  phrasing_ops: 12
  slug: cesnet-auditmessagesmanager-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: Endpoints for obtaining and managing API tokens.
  name: CESNET Authorization API
  phrasing_intents:
  - id: getAuth
    intent: Get a JWT token for the logged-in user
    question: How do I get an API key for the logged-in user?
  phrasing_ops: 1
  slug: cesnet-authorization-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: AuthzResolver RPC API in Perun
  name: CESNET Authz Resolver API
  phrasing_intents:
  - id: getPrincipalRoleNames
    intent: List my own role names
    question: Which roles am I currently assigned in Perun?
  - id: getPerunPrincipal
    intent: Get the current user
    question: Who am I authenticated as in Perun?
  - id: getAuthzRichAdmins
    intent: List rich admins for an object and role
    question: Who are the rich admins of a group or VO for a given role?
  - id: getAuthzAdmins
    intent: List admins for an object and role
    question: Who are the administrators of a group or VO for a given role?
  - id: someAdminExists
    intent: Check if an admin exists for an object and role
    question: Is there at least one valid admin of a group or VO for a given role?
  - id: getAuthzAdminGroups
    intent: List admin groups for an object and role
    question: Which authorized groups administer a group or VO for a given role?
  - id: setRoleForUser
    intent: Assign a role to a user
    question: How do I give a user a role in Perun?
  - id: unsetRoleForUser
    intent: Remove a role from a user
    question: How do I take a role away from a user?
  phrasing_ops: 44
  slug: cesnet-authzresolver-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: CabinetManager RPC API in Perun
  name: CESNET Cabinet Manager API
  phrasing_intents:
  - id: getPublicationSystems
    intent: List publication systems
    question: Which publication systems are configured in Perun?
  - id: deletePublicationSystem
    intent: Delete a publication system
    question: How do I remove a publication system?
  - id: createPublicationSystem
    intent: Create a publication system
    question: How do I add a new publication system?
  - id: updatePublicationSystem
    intent: Update a publication system
    question: How do I edit an existing publication system?
  - id: getCategories
    intent: List publication categories
    question: What publication categories exist?
  - id: createCategoryCat
    intent: Create a publication category (by name and rank)
    question: How do I add a category to the publications system?
  - id: createCategoryNR
    intent: Create a publication category by name and rank
    question: Can I create a publication category by specifying its name and rank?
  - id: updateCategory
    intent: Update a publication category
    question: How do I edit an existing publication category?
  phrasing_ops: 27
  slug: cesnet-cabinetmanager-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: Choices for rule actions and communities.
  name: CESNET Choices API
  phrasing_intents:
  - id: getActions
    intent: List actions allowed to the current user
    question: Which actions can the current user perform?
  - id: getCommunities
    intent: List RTBH communities the user can use
    question: Which RTBH communities can the current user apply?
  phrasing_ops: 2
  slug: cesnet-choices-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: ConfigManager RPC API in Perun
  name: CESNET Config Manager API
  phrasing_intents:
  - id: getPersonalDataChangeConfig
    intent: Get the personal data change config
    question: What personal data change settings are configured in Perun?
  phrasing_ops: 1
  slug: cesnet-configmanager-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: ConsentsManager RPC API in Perun
  name: CESNET Consents Manager API
  phrasing_intents:
  - id: getAllConsents
    intent: List all consents
    question: Which consents exist in the consent manager?
  - id: getConsentById
    intent: Get a consent by id
    question: How do I fetch one consent by its id?
  - id: getConsentsForUserWithStatus
    intent: List a user's consents by status
    question: Which consents has a user given, filtered by status?
  - id: getConsentsForUser
    intent: List a user's consents
    question: What consents has a particular user given?
  - id: getConsentsForConsentHubWithStatus
    intent: List a consent hub's consents by status
    question: Which consents are in a consent hub, filtered by status?
  - id: getConsentsForConsentHub
    intent: List a consent hub's consents
    question: What consents are held in a consent hub?
  - id: getConsentsForConsentHubByResource
    intent: List consents for members of a resource
    question: Which consents cover the members of a given resource?
  - id: getConsentsForUserAndConsentHub
    intent: Get a user's consents in a consent hub
    question: What consents has a user given in a given consent hub?
  phrasing_ops: 19
  slug: cesnet-consentsmanager-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: DatabaseManager RPC API in Perun
  name: CESNET Database Manager API
  phrasing_intents:
  - id: getCurrentDatabaseVersion
    intent: Get the database version
    question: Which version of the Perun database is running?
  - id: getDatabaseDriverInformation
    intent: Get the database driver info
    question: Which JDBC driver and version is the database manager using?
  - id: getDatabaseInformation
    intent: Get the database info
    question: What database server and version is the database manager connected to?
  - id: getTimeOfQueryPerformance
    intent: Measure round-trip time for a simple update
    question: How long does one simple update query take to round-trip to the database?
  phrasing_ops: 4
  slug: cesnet-databasemanager-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: ExtSourcesManager RPC API in Perun
  name: CESNET Ext Sources Manager API
  phrasing_intents:
  - id: createExtSourceFromExtSourceObject
    intent: Create an external source from a definition object
    question: How do I create an external source from an ExtSource definition object?
  - id: createExtSourceWithNameType
    intent: Create an external source by name and type
    question: How do I create an external source by its name and type?
  - id: deleteExtSource
    intent: Delete an external source
    question: How do I delete an external source by its id?
  - id: getExtSourceById
    intent: Get an external source by id
    question: What type and settings does an external source have?
  - id: getExtSourceByName
    intent: Look up an external source by its name
    question: How do I find an external source in Perun when I only know its name?
  - id: getVoExtSources
    intent: List external sources associated with a VO
    question: Which external sources are associated with a VO?
  - id: getGroupExtSources
    intent: List external sources associated with a group
    question: Which external sources are linked to a group?
  - id: getExtSources
    intent: List all external sources
    question: What external sources are defined in Perun?
  phrasing_ops: 17
  slug: cesnet-extsourcesmanager-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: FacilitiesManager RPC API in Perun
  name: CESNET Facilities Manager API
  slug: cesnet-facilitiesmanager-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: GroupsManager RPC API in Perun
  name: CESNET Groups Manager API
  phrasing_intents:
  - id: getGroupById
    intent: Look up a group by ID
    question: How do I fetch a group's details when I know its numeric ID?
  - id: getGroupByUUID
    intent: Look up a group by UUID
    question: Can I find a group using its UUID instead of its numeric ID?
  - id: getRichGroupByIdWithAttributesByNames
    intent: Get a group with selected attributes
    question: How do I fetch a group along with specific attribute values?
  - id: getGroupByName
    intent: Look up a group by VO and name
    question: How do I find a group by its full name within a VO?
  - id: getGroupsByIds
    intent: Look up several groups by ID
    question: Can I fetch multiple groups in one call using their IDs?
  - id: getSubGroups
    intent: List a group's direct subgroups
    question: Which groups sit directly under a parent group?
  - id: getGroupMembers
    intent: List the members of a group
    question: Who are the members of a particular group?
  - id: isGroupLastAdminInSomeFacility
    intent: Check which groups are last facility admins
    question: Which groups are the only facility administrators in some facility?
  phrasing_ops: 66
  slug: cesnet-groupsmanager-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: IntegrationManager RPC API in Perun
  name: CESNET Integration Manager API
  phrasing_intents:
  - id: getGroupMemberData
    intent: List member-group relations with attributes
    question: Which groups is a given user a member of, with all their attributes?
  phrasing_ops: 1
  slug: cesnet-integrationmanager-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: InvitationsManager RPC API in Perun
  name: CESNET Invitations Manager API
  phrasing_intents:
  - id: getInvitationByApplication
    intent: Get the invitation for an application
    question: What invitation was sent to an application?
  - id: getInvitationById
    intent: Get an invitation by its ID
    question: Can I fetch an invitation using its invitation ID?
  - id: getInvitationWithSenderByApplication
    intent: Get an invitation with sender info for an application
    question: Can I see who sent the invitation to an application?
  - id: inviteToGroup
    intent: Invite someone to a group by email
    question: How do I invite a person to a group and email them a link?
  - id: inviteToGroupFromCsv
    intent: Invite many people to a group from a CSV
    question: Can I bulk invite users to a group from a CSV file?
  - id: canInvitationBeAccepted
    intent: Check if an invitation can still be accepted
    question: Is a pending invitation still valid and can it be accepted?
  - id: revokeInvitationById
    intent: Revoke an invitation by its ID
    question: How do I cancel an invitation using its invitation ID?
  - id: revokeInvitationByUuid
    intent: Revoke an invitation by its UUID
    question: Can I revoke an invitation using its UUID instead of its ID?
  phrasing_ops: 12
  slug: cesnet-invitationsmanager-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: MembersManager RPC API in Perun
  name: CESNET Members Manager API
  phrasing_intents:
  - id: getMemberById
    intent: Get a member by ID
    question: How do I look up a member record by its numeric ID?
  - id: getRichMemberByUserUUID
    intent: Get a member's full record by user UUID
    question: How do I get a member's full record along with attributes from a user's UUID and VO?
  - id: getMembersByIds
    intent: Get several members by ID
    question: How do I fetch multiple member records from a list of IDs?
  - id: getRichMembersByIds
    intent: Get several members' attributes
    question: Can I fetch selected attributes for several members in one call?
  - id: getRichMember
    intent: Get a member's full record by ID
    question: How do I get a member's full record by its member ID?
  - id: getRichMemberWithAttributes
    intent: Get a member with user and member attributes
    question: How do I get a member's full record including both member and user attributes?
  - id: getRichMembersNoUserAttributes
    intent: List members of a VO without user attributes
    question: How do I list all members of a VO without their user attributes?
  - id: getMemberByUser
    intent: Get a member by VO and user ID
    question: How do I find the member record for a user in a specific VO?
  phrasing_ops: 67
  slug: cesnet-membersmanager-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: NotificationManager RPC API in Perun
  name: CESNET Notification Manager API
  phrasing_intents:
  - id: createPerunNotifTemplate
    intent: Create a notification template
    question: How do I create a notification template that matches incoming messages with regexes?
  - id: getPerunNotifTemplateById
    intent: Get a notification template
    question: What receivers and regexes does a particular notification template have?
  - id: updatePerunNotifTemplate
    intent: Update a notification template
    question: Can I change the receivers on an existing notification template?
  - id: removePerunNotifTemplateById
    intent: Delete a notification template
    question: How do I delete a notification template I no longer send?
  - id: getAllPerunNotifTemplates
    intent: List all notification templates
    question: Which notification templates are configured for message matching?
  - id: getAllPerunNotifRegexes
    intent: List all notification regexes
    question: What regular expressions are used to match notification messages?
  - id: createPerunNotifRegex
    intent: Create a notification message regex
    question: How do I add a new regular expression for matching notification messages?
  - id: getPerunNotifRegexById
    intent: Get a notification regex
    question: What pattern does a particular notification regex match?
  phrasing_ops: 23
  slug: cesnet-notificationmanager-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: OwnersManager RPC API in Perun
  name: CESNET Owners Manager API
  phrasing_intents:
  - id: createOwner
    intent: Create an owner
    question: How do I add a new owner to Perun?
  - id: deleteOwner
    intent: Delete an owner
    question: How do I remove a single owner?
  - id: deleteOwners
    intent: Delete several owners at once
    question: Can I remove multiple owners in one call?
  - id: getOwnerById
    intent: Get an owner by id
    question: How do I look up an owner by its numeric id?
  - id: getOwnerByName
    intent: Find an owner by name
    question: How do I find an owner by name?
  - id: getAllOwners
    intent: List all owners
    question: Which owners are defined in Perun?
  phrasing_ops: 6
  slug: cesnet-ownersmanager-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: RegistrarManager RPC API in Perun
  name: CESNET Registrar Manager API
  phrasing_intents:
  - id: checkCheckboxHtml
    intent: Check whether checkbox label HTML is safe
    question: Is this HTML safe to use as a checkbox label in a registrar form?
  - id: checkHtmlInput
    intent: Validate raw HTML input
    question: How do I check raw HTML against our registrar's rules before saving it?
  - id: consolidateIdentityUsingToken
    intent: Join a user's identities with a token
    question: How do I merge a user's identity with one they already submitted using a token?
  - id: sendInvitation
    intent: Send an invitation to a new user
    question: How do I invite someone who is not yet a member of a VO to apply?
  - id: sendInvitationsFromCsv
    intent: Send bulk invitations from a CSV
    question: Can I send invitations to many new users at once from a CSV file?
  - id: sendInvitationForGroup
    intent: Invite a new user to a VO and then its group
    question: How do I invite someone to a VO first and then to a group after?
  - id: sendInvitationToExistingUser
    intent: Invite an existing user to a VO
    question: How do I invite a user who already has an account to a VO?
  - id: sendInvitationGroupToExistingUser
    intent: Invite a user to a group
    question: How do I invite someone to a group they are not in?
  phrasing_ops: 82
  slug: cesnet-registrarmanager-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: ResourcesManager RPC API in Perun
  name: CESNET Resources Manager API
  phrasing_intents:
  - id: getAllResources
    intent: List all resources
    question: What resources are available in Perun?
  - id: getResourceById
    intent: Get a resource by id
    question: How do I look up one resource by its id?
  - id: getResourcesByIds
    intent: Get several resources by id
    question: Can I fetch multiple resources by their ids at once?
  - id: getEnrichedResourceById
    intent: Get a resource with attributes
    question: Can I fetch a resource along with specific attribute values?
  - id: getResourceByName
    intent: Find a resource by name in a facility
    question: How do I find a resource by name within a facility?
  - id: getRichResourceById
    intent: Get a resource with facility and Vo
    question: Can I get a resource together with its facility and Vo?
  - id: getRichResourcesByIds
    intent: Get several resources with facility and Vo
    question: Can I fetch a batch of resources with their facility and Vo?
  - id: createResource
    intent: Create a resource
    question: How do I create a new resource in a facility?
  phrasing_ops: 91
  slug: cesnet-resourcesmanager-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: RTMessagesManager RPC API in Perun
  name: CESNET RT Messages Manager API
  phrasing_intents:
  - id: sentMessageToRTWithQueue
    intent: Send a text message to an RT queue
    question: How do I send a text message to an RT queue?
  - id: sentMessageToRTWithMemberQueue
    intent: Send an RT message addressed to a member
    question: How do I send an RT message to a specific member?
  - id: sentMessageToRTWithVoQueue
    intent: Send an RT message to a VO's queue
    question: How do I send an RT message to a VO's queue?
  - id: sentMessageToRTWithVo
    intent: Send a VO message to RT over RPC
    question: How do I send a helpdesk ticket message from Perun to RT for a VO?
  phrasing_ops: 4
  slug: cesnet-rtmessagesmanager-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: Endpoints for managing IPv4, IPv6, and RTBH rules.
  name: CESNET Rules API
  phrasing_intents:
  - id: getRules
    intent: List all flow rules
    question: What flow rules have I created?
  - id: postRulesIpv4
    intent: Create an IPv4 flow rule
    question: How do I block traffic from a source IPv4 network to a destination?
  - id: postRulesIpv6
    intent: Create an IPv6 flow rule
    question: How do I block traffic from a source IPv6 network to a destination?
  - id: postRulesRtbh
    intent: Create a reachability blackhole rule
    question: How do I drop traffic to a network with an RTBH rule?
  - id: getRulesIpv4ByRuleId
    intent: Get an IPv4 flow rule
    question: What source, destination and action does a given IPv4 rule have?
  - id: deleteRulesIpv4ByRuleId
    intent: Delete an IPv4 flow rule
    question: How do I remove an IPv4 flow rule?
  - id: getRulesIpv6ByRuleId
    intent: Get an IPv6 flow rule
    question: What source, destination and action does a given IPv6 rule have?
  - id: deleteRulesIpv6ByRuleId
    intent: Delete an IPv6 flow rule
    question: How do I remove an IPv6 flow rule?
  phrasing_ops: 10
  slug: cesnet-rules-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: Searcher RPC API in Perun
  name: CESNET Searcher API
  phrasing_intents:
  - id: getUsersSearcher
    intent: Find users by attribute values
    question: Which users have a given attribute value?
  - id: getMembersByUserAttributes
    intent: Find members of a VO by user attributes
    question: Can I find members of a VO whose users have certain attributes?
  - id: getMembersSearcher
    intent: Find members by user and member attribute values
    question: Can I find members whose users or own attributes match values?
  - id: getFacilities
    intent: Find facilities by attribute values
    question: Which facilities have a given attribute value?
  - id: getAttributesResources
    intent: Find resources by attribute values
    question: Which resources have a given attribute value?
  - id: getAttributesMatchResources
    intent: Find resources with partial attribute matches
    question: Can I find resources whose attributes partially match a value?
  - id: globalSearch
    intent: Search everything globally
    question: Can I search users, members, facilities and resources with one query?
  phrasing_ops: 7
  slug: cesnet-searcher-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: ServicesManager RPC API in Perun
  name: CESNET Services Manager API
  phrasing_intents:
  - id: blockServiceOnFacility
    intent: Block one service on a facility
    question: How do I block a single service on a facility?
  - id: blockServicesOnFacility
    intent: Block several services on a facility
    question: Can I block many services on a facility at once?
  - id: blockServiceOnDestination
    intent: Block a service on a destination
    question: How do I block a service on one destination?
  - id: blockServiceOnDestinationWithNameAndType
    intent: Block a service on a destination by name and type
    question: Can I block a service on a destination when I only know its name and type?
  - id: blockServiceOnDestinations
    intent: Block a service on several destinations
    question: Can I block a service on a list of destinations?
  - id: blockServicesOnDestinations
    intent: Block services on destinations via rich destination objects
    question: Can I block services on destinations using rich destination objects?
  - id: blockAllServicesOnFacility
    intent: Block all services on a facility
    question: How do I block every service on a facility?
  - id: blockAllServicesOnDestinationById
    intent: Block all services on a destination
    question: How do I block every service on one destination?
  phrasing_ops: 63
  slug: cesnet-servicesmanager-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: TasksManager RPC API in Perun
  name: CESNET Tasks Manager API
  phrasing_intents:
  - id: getTask
    intent: Get a propagation task
    question: How do I check the status of a propagation task for a service and facility?
  - id: listAllTasks
    intent: List all propagation tasks
    question: What propagation tasks are running across all facilities?
  - id: listAllTasksForFacility
    intent: List tasks for one facility
    question: Which tasks are running for a particular facility?
  - id: isThereSuchTask
    intent: Check if a task exists
    question: Does a propagation task for a service and facility exist?
  - id: countTasks
    intent: Count all propagation tasks
    question: How many propagation tasks are there in total?
  - id: getTaskResults
    intent: List all task results
    question: What results have come back from all tasks?
  - id: getTaskResultsByTask
    intent: List results for a task
    question: What results came back for a specific task?
  - id: getTaskResultsForGUIByTaskOnlyNewest
    intent: Get only the newest result per task
    question: Can I get just the latest result for each task?
  phrasing_ops: 25
  slug: cesnet-tasksmanager-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: UsersManager RPC API in Perun
  name: CESNET Users Manager API
  phrasing_intents:
  - id: getUserById
    intent: Get a user by id
    question: How do I look up a Perun user when I only have their id?
  - id: getSponsorsForMember
    intent: Get a member's sponsors
    question: Who sponsors a member in Perun?
  - id: getSponsorsForMemberByVoAndLogin
    intent: Get sponsors for a user by VO and login
    question: How do I find who sponsors a user in a specific VO?
  - id: getUserByExtSourceNameAndExtLogin
    intent: Get a user by external login and source
    question: How do I find a user by their external login and source name?
  - id: getRichUserWithAttributes
    intent: Get a user with attributes
    question: How do I fetch a user along with their attributes?
  - id: getUsers
    intent: List all users
    question: How do I get every user in Perun?
  - id: getAllRichUsersWithAttributes
    intent: List all users with attributes
    question: How do I get every user with their attributes?
  - id: getRichUsersByIds
    intent: Get users by id without attributes
    question: How do I fetch several users by id without attributes?
  phrasing_ops: 89
  slug: cesnet-usersmanager-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: various utilities
  name: CESNET Utils API
  phrasing_intents:
  - id: getPerunRPCVersion
    intent: Get the Perun RPC version
    question: Which version of the Perun RPC server is running?
  - id: getPerunStatus
    intent: Get Perun runtime status
    question: What Perun version and database versions are running?
  - id: getPerunStatistics
    intent: Get Perun runtime statistics
    question: How many users and facilities does Perun manage?
  - id: getPerunSystemTimeInMillis
    intent: Get Perun system time in milliseconds
    question: What is the Perun server's system time in milliseconds since the epoch?
  - id: getGuiConfiguration
    intent: Get the Perun web GUI configuration
    question: What branding and configuration does the Perun web GUI use?
  - id: getAppsConfig
    intent: Get branding and app domain configuration
    question: Which branding and app domains are configured for Perun apps?
  - id: getNewGuiAlert
    intent: Get the GUI banner alert for the brand
    question: Is there a new banner alert shown on the Perun web GUI?
  phrasing_ops: 7
  slug: cesnet-utils-api
- baseURL: https://api-dev.perun-aai.org/ba/rpc
  baseurl_source: declared
  description: VosManager RPC API in Perun
  name: CESNET Vos Manager API
  phrasing_intents:
  - id: getMyVos
    intent: List VOs I belong to
    question: Which virtual organizations am I a member of?
  - id: getMyEnrichedVos
    intent: List enriched VOs I belong to
    question: Can I get enriched details for the VOs I am a member of?
  - id: getAllVos
    intent: List all virtual organizations
    question: What VOs exist in Perun?
  - id: deleteVo
    intent: Delete a virtual organization
    question: How do I delete a VO?
  - id: createVoWithVo
    intent: Create a VO from a VO object
    question: Can I create a virtual organization by passing a VO object?
  - id: createVoWithName
    intent: Create a VO by name and short name
    question: How do I create a new virtual organization with a name and short name?
  - id: updateVo
    intent: Update a virtual organization
    question: Can I change the details of an existing virtual organization?
  - id: getVoByShortName
    intent: Look up a VO by short name
    question: What is the full name of a virtual organization from its short name?
  phrasing_ops: 41
  slug: cesnet-vosmanager-api
artifact_total: 79
common:
- group: other
  href: https://artifacts.apis.io/cesnet/capabilities/cesnet-capability-edges.yml
  title: CESNET Business Capability Map
  type: CapabilityMap
  url: capabilities/cesnet-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/cesnet/well-known/cesnet-csirt-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cesnet-csirt-security.txt
- group: agent
  href: https://artifacts.apis.io/cesnet/agentic-access/cesnet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cesnet-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cesnet/rules/cesnet-rules.yml
  title: ''
  type: Spectral
  url: rules/cesnet-rules.yml
- group: design
  href: https://artifacts.apis.io/cesnet/rules/cesnet-perun-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cesnet-perun-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cesnet/json-ld/cesnet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cesnet-context.jsonld
- group: design
  href: https://artifacts.apis.io/cesnet/vocabulary/cesnet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cesnet-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cesnet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cesnet/data-model/cesnet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cesnet-data-model.yml
- group: build
  href: https://artifacts.apis.io/cesnet/cli/cesnet-cli.yml
  title: ''
  type: CLI
  url: cli/cesnet-cli.yml
- group: operate
  href: https://artifacts.apis.io/cesnet/changelog/cesnet-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cesnet-changelog.yml
- group: design
  href: https://artifacts.apis.io/cesnet/conventions/cesnet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cesnet-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://csirt.cesnet.cz/en/vulnerability_report
- group: operate
  href: https://artifacts.apis.io/cesnet/lifecycle/cesnet-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cesnet-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cesnet/lifecycle/cesnet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cesnet-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cesnet/errors/cesnet-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cesnet-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cesnet/errors/cesnet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cesnet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cesnet/conformance/cesnet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cesnet-conformance.yml
- group: other
  href: https://artifacts.apis.io/cesnet/overlays/cesnet-exafs-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cesnet-exafs-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/cesnet/well-known/cesnet-vidcon-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cesnet-vidcon-security.txt
- group: auth
  href: https://artifacts.apis.io/cesnet/well-known/cesnet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cesnet-security.txt
- group: auth
  href: https://artifacts.apis.io/cesnet/well-known/cesnet-perun-aai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cesnet-perun-aai-security.txt
- group: auth
  href: https://artifacts.apis.io/cesnet/well-known/cesnet-du-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cesnet-du-security.txt
- group: auth
  href: https://artifacts.apis.io/cesnet/well-known/cesnet-api-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cesnet-api-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/cesnet/well-known/cesnet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cesnet-well-known.yml
- group: other
  href: https://artifacts.apis.io/cesnet/hosts/cesnet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cesnet-hosts.yml
- group: build
  href: https://artifacts.apis.io/cesnet/packages/cesnet-packages.yml
  title: ''
  type: SDKs
  url: packages/cesnet-packages.yml
- group: build
  href: https://artifacts.apis.io/cesnet/packages/cesnet-packages.yml
  title: ''
  type: Packages
  url: packages/cesnet-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.du.cesnet.cz/en/docs/object-storage-rbd/rbd-setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.du.cesnet.cz/
- group: auth
  href: https://artifacts.apis.io/cesnet/authentication/cesnet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cesnet-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cesnet/security/cesnet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cesnet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cesnet/security/cesnet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cesnet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cesnet.cz/
- group: company
  title: ''
  type: Newsroom
  url: https://www.cesnet.cz/en/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cesnet.cz/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cesnet.cz/en/gdpr
- group: operate
  title: ''
  type: Support
  url: https://www.cesnet.cz/en/contacts
- group: start
  title: ''
  type: Login
  url: https://muj.cesnet.cz/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CESNET
- group: company
  title: ''
  type: LinkedIn
  url: https://cz.linkedin.com/company/cesnet-z.s.p.o
- group: other
  title: ''
  type: X
  url: https://twitter.com/CESNET_cz
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCtnBLNeqJ6wlRK0Dtq5Ch5A
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/CESNET/perun/blob/fde3db50b38f793c941b3cb1fc99ec1b24b8bd88/ruleset-vacuum.yaml
created: '2026-10-09'
description: 'CESNET (CESNET, z.s.p.o., an association of legal entities) is the Czech national research and education network operator, an association of top Czech universities and the Czech Academy of Sciences. It runs the high-performance CESNET3 academic backbone and delivers ICT services to its members: networking, MetaCentrum computing, data storage (FileSender, ownCloud), identity federation and eduroam, multimedia/videoconferencing, and security services, and is part of the e-INFRA CZ research infrastructure. It publishes open-source projects, including the Perun identity and access management system, on GitHub.'
image: https://avatars.githubusercontent.com/u/1116469?v=4
json_schemas:
- name: ApplicationFormItem
  property_count: 17
  slug: cesnet-application-form-item
- name: Application
  property_count: 18
  slug: cesnet-application
- name: ApplicationsPageQuery
  property_count: 13
  slug: cesnet-applications-page-query
- name: AttributeDefinition
  property_count: 18
  slug: cesnet-attribute-definition
- name: AttributePolicyCollection
  property_count: 4
  slug: cesnet-attribute-policy-collection
- name: Attribute
  property_count: 23
  slug: cesnet-attribute
- name: AuditMessagesPageQuery
  property_count: 4
  slug: cesnet-audit-messages-page-query
- name: BanOnFacility
  property_count: 12
  slug: cesnet-ban-on-facility
- name: BanOnResource
  property_count: 12
  slug: cesnet-ban-on-resource
- name: BanOnVo
  property_count: 12
  slug: cesnet-ban-on-vo
- name: BlockedLoginsPageQuery
  property_count: 6
  slug: cesnet-blocked-logins-page-query
- name: Candidate
  property_count: 22
  slug: cesnet-candidate
- name: ConsentHub
  property_count: 11
  slug: cesnet-consent-hub
- name: DestinationPropagationType
  property_count: 0
  slug: cesnet-destination-propagation-type
- name: DestinationType
  property_count: 0
  slug: cesnet-destination-type
- name: ExtSource
  property_count: 10
  slug: cesnet-ext-source
- name: Facility
  property_count: 11
  slug: cesnet-facility
- name: Group
  property_count: 14
  slug: cesnet-group
- name: GroupsPageQuery
  property_count: 8
  slug: cesnet-groups-page-query
- name: InvitationsPageQuery
  property_count: 8
  slug: cesnet-invitations-page-query
- name: IPv4RuleInput
  property_count: 13
  slug: cesnet-ipv4-rule-input
- name: IPv4Rule
  property_count: 17
  slug: cesnet-ipv4-rule
- name: IPv6RuleInput
  property_count: 12
  slug: cesnet-ipv6-rule-input
- name: IPv6Rule
  property_count: 16
  slug: cesnet-ipv6-rule
- name: PerunBean
  property_count: 2
  slug: cesnet-perun-bean
- name: PerunNotifTemplate
  property_count: 11
  slug: cesnet-perun-notif-template
- name: PerunPrincipal
  property_count: 9
  slug: cesnet-perun-principal
- name: Publication
  property_count: 16
  slug: cesnet-publication
- name: RegistrarApplicationInput
  property_count: 4
  slug: cesnet-registrar-application-input
- name: Resource
  property_count: 13
  slug: cesnet-resource
- name: ResourceTag
  property_count: 10
  slug: cesnet-resource-tag
- name: RichDestination
  property_count: 16
  slug: cesnet-rich-destination
- name: RTBHRuleInput
  property_count: 7
  slug: cesnet-rtbhrule-input
- name: RTBHRule
  property_count: 11
  slug: cesnet-rtbhrule
- name: Service
  property_count: 17
  slug: cesnet-service
- name: UserExtSource
  property_count: 14
  slug: cesnet-user-ext-source
- name: User
  property_count: 18
  slug: cesnet-user
- name: UsersPageQuery
  property_count: 12
  slug: cesnet-users-page-query
- name: Vo
  property_count: 11
  slug: cesnet-vo
jsonld:
- class_count: 120
  name: Cesnet Context
  property_count: 245
  slug: cesnet-context
layout: provider
modified: '2026-10-09'
name: CESNET
nav: Providers
network: true
overview: 'CESNET publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Attributes Manager API, Audit Messages Manager API, Authorization API, and 24 more. Tagged areas include Company, Research and Education Network, Academic Networks, Czech Republic, and High Performance Computing.


  The CESNET catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  CESNET''s developer surface includes CLI, changelog, getting-started guide, documentation, authentication, support, YouTube channel, and 37 more developer resources.'
plans:
- name: CESNET Plans Pricing
  plan_count: 0
  slug: cesnet-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: CESNET Rate Limits
  slug: cesnet-rate-limits
rules:
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  - vacuum:owasp
  name: CESNET — perun rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 1
  slug: cesnet-perun-spectral-rules
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: CESNET API Rules
  rule_count: 12
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 3
  slug: cesnet-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 18.4
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.25
  coverage:
    artifact_dirs: 33
    catalog_earned: 60.3
    catalog_earned_first_party: 0.0
    catalog_gap: 54.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 14.4
    contract_quality: 64.3
    developer_ergonomics: 41.3
    discoverability: 78.6
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 88.9
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cesnet/cesnet-2026-10-11T102831.png
security:
- kind: authentication
  name: CESNET Authentication
  slug: cesnet-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: CESNET Domain Security
  slug: cesnet-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CESNET Vulnerability Disclosure
  slug: cesnet-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: cesnet-perun-add-user-to-group
  slug: cesnet-perun-add-user-to-group
  url: https://artifacts.apis.io/cesnet/skills/cesnet-perun-add-user-to-group.md
- name: cesnet-perun-check-my-access
  slug: cesnet-perun-check-my-access
  url: https://artifacts.apis.io/cesnet/skills/cesnet-perun-check-my-access.md
- name: cesnet-perun-grant-group-access-to-facility
  slug: cesnet-perun-grant-group-access-to-facility
  url: https://artifacts.apis.io/cesnet/skills/cesnet-perun-grant-group-access-to-facility.md
- name: cesnet-perun-propagate-facility-services
  slug: cesnet-perun-propagate-facility-services
  url: https://artifacts.apis.io/cesnet/skills/cesnet-perun-propagate-facility-services.md
slug: cesnet
tags:
- Company
- Research and Education Network
- Academic Networks
- Czech Republic
- High Performance Computing
- Data Storage
- Identity Federation
- Cybersecurity
website: https://www.cesnet.cz/
---
