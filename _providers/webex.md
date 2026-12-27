---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1071
  human_in_the_loop: 131
  name: Webex Agentic Access
  operation_count: 2068
  slug: webex-agentic-access
  summary_line: 2068 operations · 1071 acting · 131 human-in-the-loop
api_count: 10
apis:
- description: The Address Book API from Webex — 11 operation(s) for address book.
  name: Webex Address Book API
  phrasing_intents:
  - id: getAllConfigWithEntries
    intent: List address books (legacy v2)
    question: How do I list address books in an organization with the older v2 API?
  - id: createConfigWithEntries
    intent: Create an address book with entries
    question: How do I create an address book and populate it with entries?
  - id: bulkExport_22
    intent: Bulk export address books (legacy v2)
    question: How do I export all address books from an organization with the legacy v2 API?
  - id: createConfig_31
    intent: Add an entry to an address book
    question: Can I add a phone number to an existing address book?
  - id: saveAllConfig_24
    intent: Bulk save address book entries
    question: How do I create, update or delete many address book entries at once?
  - id: getConfig_31
    intent: Get an address book entry
    question: How do I look up one phone number in an address book?
  - id: updateConfig_31
    intent: Update an address book entry
    question: How do I change the phone number of an existing address book entry?
  - id: deleteConfig_28
    intent: Delete an address book entry
    question: How do I remove a phone number from an address book?
  phrasing_ops: 19
  slug: webex-address-book-api
- description: The Admin Audit Events API from Webex — 2 operation(s) for admin audit events.
  name: Webex Admin Audit Events API
  phrasing_intents:
  - id: ListAdminAuditEvents
    intent: List admin audit events
    question: Who changed settings in my organization last week?
  - id: ListAdminAuditEventCategories
    intent: List admin audit event categories
    question: What categories of admin events can I audit?
  phrasing_ops: 2
  slug: webex-admin-audit-events-api
- description: The Agent Personal Greeting Files API from Webex — 6 operation(s) for agent personal greeting files.
  name: Webex Agent Personal Greeting Files API
  phrasing_intents:
  - id: createConfigAgentPersonalGreeting
    intent: Create an agent personal greeting file (legacy)
    question: How do I upload a personal greeting audio for an agent using the legacy endpoint?
  - id: deleteReferencesAgentPersonalGreeting
    intent: Remove an agent's references from greeting files
    question: How do I clean up greeting files when an agent is deleted or unassigned?
  - id: getConfigAgentPersonalGreeting
    intent: Get an agent personal greeting file (legacy)
    question: How do I fetch a personal greeting file by ID with the legacy API?
  - id: updateConfigAgentPersonalGreeting
    intent: Replace an agent personal greeting file (legacy)
    question: How do I replace an existing personal greeting file with a new audio file using the legacy API?
  - id: deleteConfigAgentPersonalGreeting
    intent: Delete an agent's personal greeting file
    question: How do I delete a greeting file that an agent created for personal greetings?
  - id: patchConfigAgentPersonalGreeting
    intent: Change a greeting file's purpose (legacy)
    question: How do I change the greeting purpose of an existing personal greeting file with the legacy API?
  - id: getAllConfigWithMetaDataAgentPersonalGreeting
    intent: List agent personal greeting files (legacy)
    question: How do I list all personal greeting files in an organization with the legacy API?
  - id: createV2ConfigAgentPersonalGreeting
    intent: Create an agent personal greeting file
    question: How do I upload a new personal greeting audio for an agent?
  phrasing_ops: 13
  slug: webex-agent-personal-greeting-files-api
- description: The Agent Summaries API from Webex — 1 operation(s) for agent summaries.
  name: Webex Agent Summaries API
  phrasing_intents:
  - id: listSummaries
    intent: List agent summaries
    question: Can I get a list of agent summaries generated for my contact center?
  phrasing_ops: 1
  slug: webex-agent-summaries-api
- description: The Agent Wellbeing API from Webex — 4 operation(s) for agent wellbeing.
  name: Webex Agent Wellbeing API
  phrasing_intents:
  - id: subscribe_agentburnout
    intent: Subscribe to agent burnout events
    question: How do I get real-time burnout alerts for my agents?
  - id: post_action
    intent: Record an action on an agent burnout event
    question: How do I log a wellness action taken because of an agent burnout alert?
  - id: getConfigAgentBurnout
    intent: Get an agent burnout configuration
    question: What burnout settings are configured for my organization?
  - id: updateConfigAgentBurnout
    intent: Update an agent burnout configuration
    question: How do I turn agent burnout monitoring on or off?
  - id: getAllConfigWithMetaDataAgentBurnout
    intent: List agent burnout configurations
    question: Which agent burnout configurations exist in my organization?
  phrasing_ops: 5
  slug: webex-agent-wellbeing-api
- description: The Agents API from Webex — 7 operation(s) for agents.
  name: Webex Agents API
  phrasing_intents:
  - id: loginRoute
    intent: Log an agent into the desktop
    question: How do I log an agent into the contact center desktop?
  - id: logoutRoute
    intent: Log out the agent from the desktop
    question: How do I log an agent out of the Agent Desktop after their session starts?
  - id: stateRoute
    intent: Set an agent's state on the desktop
    question: How do I make an agent available or idle on the Agent Desktop?
  - id: reloadRoute
    intent: Reload an agent's assigned contacts (v1)
    question: How does an agent pull back their assigned contacts after a reconnect using the v1 reload endpoint?
  - id: buddyAgentsRoute
    intent: Find buddy agents in a state and media
    question: Which agents on my buddy list are available on a given media?
  - id: getAgentActivities
    intent: List an agent's desktop activities
    question: What has an agent been doing on the desktop recently?
  - id: getDocumentByQueryParam
    intent: Get agent statistics for a time period
    question: How many calls did an agent handle in a given time window?
  - id: LoginRoute
    intent: Log an agent into the desktop (v2)
    question: How do I log an agent into the desktop using the v2 endpoint?
  phrasing_ops: 11
  slug: webex-agents-api
- description: The AI Feature API from Webex — 6 operation(s) for ai feature.
  name: Webex AI Feature API
  phrasing_intents:
  - id: createConfigAutoCSATQuestion2
    intent: Map a question to Auto CSAT
    question: How do I add a question to the Auto CSAT survey?
  - id: saveAllConfigAutoCSATQuestion2
    intent: Bulk save Auto CSAT questions
    question: Can I create, update or delete several Auto CSAT questions in one request?
  - id: getConfigAutoCSATQuestion2
    intent: Get an Auto CSAT question
    question: What questionnaire is a particular Auto CSAT question mapped to?
  - id: deleteConfigAutoCSATQuestion2
    intent: Delete an Auto CSAT question
    question: How do I remove a question from the Auto CSAT survey?
  - id: getConfigAiFeature
    intent: Get an AI Feature resource
    question: Which AI features are enabled for my organization?
  - id: patchConfigAiFeature
    intent: Update an AI Feature resource
    question: How do I turn on suggested responses for my agents?
  - id: getAllConfigWithPagedMetaDataAiFeature
    intent: List AI Feature resources
    question: Which AI features are configured across my organization?
  - id: getAllConfigWithMetaDataAutoCSATQuestion2
    intent: List Auto CSAT questions
    question: What questions are mapped to Auto CSAT?
  phrasing_ops: 8
  slug: webex-ai-feature-api
- description: The API - Domain Management API from Webex — 5 operation(s) for api - domain management.
  name: Webex API - Domain Management API
  phrasing_intents:
  - id: GetDomainVerificationToken
    intent: Generate a domain verification token
    question: How do I get a TXT record token to prove I own a domain in my organization?
  - id: VerifyDomain
    intent: Verify a domain's ownership
    question: How do I prove I own a domain by checking its DNS TXT record?
  - id: ClaimDomain
    intent: Claim a verified domain
    question: How do I claim a domain that's already verified?
  - id: UnverifyDomain
    intent: Remove a domain's verification
    question: How do I remove a domain's DNS verification without unclaiming it?
  - id: UnclaimDomain
    intent: Unclaim a domain
    question: How do I stop claiming a domain but keep it verified?
  phrasing_ops: 5
  slug: webex-api-domain-management-api
- description: The Archive Users API from Webex — 1 operation(s) for archive users.
  name: Webex Archive Users API
  phrasing_intents:
  - id: queryArchiveUser
    intent: Search archived users in an organization
    question: Which users were archived in my organization?
  - id: getArchiveUser
    intent: Get an archived user
    question: What are the details of one archived user?
  phrasing_ops: 2
  slug: webex-archive-users-api
- description: The Attachment Actions API from Webex — 2 operation(s) for attachment actions.
  name: Webex Attachment Actions API
  phrasing_intents:
  - id: CreateAnAttachmentAction
    intent: Create an action on an attachment
    question: How do I add an action to an attachment in a message?
  - id: GetAttachmentActionDetails
    intent: Get an attachment action
    question: What inputs did an attachment action receive?
  phrasing_ops: 2
  slug: webex-attachment-actions-api
- description: The Audio Files API from Webex — 4 operation(s) for audio files.
  name: Webex Audio Files API
  phrasing_intents:
  - id: createConfig_26
    intent: Create an audio file
    question: How do I upload an audio file for use in IVR?
  - id: getConfig_26
    intent: Get an audio file
    question: How do I look up an audio file by ID?
  - id: updateConfig_26
    intent: Replace an audio file
    question: How do I overwrite an audio file with a new one?
  - id: deleteConfig_24
    intent: Delete an audio file
    question: How do I remove an audio file I no longer need?
  - id: patchConfig_1
    intent: Rename or redescribe an audio file
    question: How do I change just the description of an audio file?
  - id: getIncomingReferences_19
    intent: Find what uses an audio file
    question: Which IVR menus or agents reference a given audio file?
  - id: getAllConfigWithMetaData_24
    intent: List audio files in an organization
    question: What audio files are available in my contact center organization?
  phrasing_ops: 7
  slug: webex-audio-files-api
- description: The Authorizations API from Webex — 3 operation(s) for authorizations.
  name: Webex Authorizations API
  phrasing_intents:
  - id: listAuthorizationsForUser
    intent: List a user's authorizations
    question: Which OAuth apps has a user authorized?
  - id: DeleteAuthorizationOfOrgAndClientID
    intent: Revoke an app's authorization for an org
    question: How do I revoke an OAuth app's access to my organization?
  - id: DeleteAuthorization
    intent: Revoke an authorization
    question: How do I revoke a single app authorization?
  - id: getTokenExpirationStatus
    intent: Check when the token expires
    question: When does my current token expire?
  phrasing_ops: 4
  slug: webex-authorizations-api
- description: The Auto CSAT API from Webex — 6 operation(s) for auto csat.
  name: Webex Auto CSAT API
  phrasing_intents:
  - id: createConfigAutoCSATQuestion1
    intent: Map a question to Auto CSAT (deprecated)
    question: How do I map a survey question to Auto CSAT using the deprecated endpoint?
  - id: saveAllConfigAutoCSATQuestion1
    intent: Bulk save Auto CSAT questions (deprecated)
    question: Can I create, update or delete several Auto CSAT questions in one request with the deprecated endpoint?
  - id: getConfigAutoCSATQuestion1
    intent: Get an Auto CSAT question mapping (deprecated)
    question: How do I read one mapped question on an Auto CSAT resource with the deprecated endpoint?
  - id: deleteConfigAutoCSATQuestion1
    intent: Delete an Auto CSAT question mapping (deprecated)
    question: How do I remove a question mapping from Auto CSAT with the deprecated endpoint?
  - id: getConfigAutoCSAT
    intent: Get an Auto CSAT resource (deprecated)
    question: How do I read the Auto CSAT configuration with the deprecated endpoint?
  - id: updateConfigAutoCSAT
    intent: Enable or disable Auto CSAT (deprecated)
    question: How do I turn Auto CSAT on or off with the deprecated endpoint?
  - id: getAllConfigWithMetaDataAutoCSAT
    intent: List Auto CSAT resources (deprecated)
    question: How do I list Auto CSAT resources with the deprecated endpoint?
  - id: getAllConfigWithMetaDataAutoCSATQuestion1
    intent: List Auto CSAT question mappings (deprecated)
    question: How do I list the questions mapped to Auto CSAT with the deprecated endpoint?
  phrasing_ops: 8
  slug: webex-auto-csat-api
- description: The Auxiliary Code API from Webex — 7 operation(s) for auxiliary code.
  name: Webex Auxiliary Code API
  phrasing_intents:
  - id: getAllConfig_12
    intent: List auxiliary codes in an org
    question: Which auxiliary codes are configured in my contact center organization?
  - id: createConfig_23
    intent: Create an auxiliary code
    question: How do I add a new idle or wrap-up code to my contact center?
  - id: saveAllConfig_20
    intent: Create, update or delete auxiliary codes in bulk
    question: Can I create, update or delete several auxiliary codes in one request?
  - id: patchAllConfig_2
    intent: Partially update auxiliary codes in bulk
    question: Can I deactivate several auxiliary codes without resending their full definition?
  - id: bulkExport_20
    intent: Export all auxiliary codes
    question: How do I export every auxiliary code in my organization?
  - id: purgeInactiveConfig_10
    intent: Purge old inactive auxiliary codes
    question: How do I clean up auxiliary codes that have been inactive for a while?
  - id: getConfig_24
    intent: Get one auxiliary code
    question: What work type and default status does a specific auxiliary code have?
  - id: updateConfig_24
    intent: Update one auxiliary code
    question: How do I deactivate an auxiliary code I no longer use?
  phrasing_ops: 11
  slug: webex-auxiliary-code-api
- description: The Beta Call Settings For Me With Userhub Phase1 API from Webex — 9 operation(s) for beta call settings for me with userhub phase1.
  name: Webex Beta Call Settings For Me With Userhub Phase1 API
  phrasing_intents:
  - id: getMyCallPoliciesSettings
    intent: Get my call privacy settings
    question: How do I see the privacy settings for my connected line ID on redirected calls?
  - id: updateMyCallPoliciesSettings
    intent: Change my call privacy settings
    question: How do I stop my connected line ID from being shown on redirected calls?
  - id: getMyExecutiveScreeningSettings
    intent: Get my executive screening settings
    question: How do I check whether executive screening is enabled for me?
  - id: updateMyExecutiveScreeningSettings
    intent: Change my executive screening settings
    question: How do I turn off executive screening for my phone?
  - id: getMyExecutiveCallFilteringSettings
    intent: Get my executive call filtering settings
    question: How do I check whether executive call filtering is enabled for me?
  - id: updateMyExecutiveCallFilteringSettings
    intent: Change my executive call filtering settings
    question: How do I turn off executive call filtering?
  - id: getMyExecutiveCallFilteringCriteria
    intent: Get one executive call filtering rule
    question: How do I see the schedule and phone number filters of one executive call filtering rule?
  - id: updateMyExecutiveCallFilteringCriteria
    intent: Change an executive call filtering rule
    question: How do I change the schedule of an executive call filtering rule?
  phrasing_ops: 16
  slug: webex-beta-call-settings-for-me-with-userhub-phase1-api
- description: The Beta Settings Features For Barge-In API from Webex — 1 operation(s) for beta settings features for barge-in.
  name: Webex Beta Settings Features For Barge-In API
  phrasing_intents:
  - id: getBargeInSettings
    intent: Get my Barge-In settings
    question: Is Barge-In enabled for my user?
  - id: configureBargeInSettings
    intent: Enable or disable Barge-In
    question: How do I turn on Barge-In for my account?
  phrasing_ops: 2
  slug: webex-beta-settings-features-for-barge-in-api
- description: The BroadWorks Billing Reports API from Webex — 2 operation(s) for broadworks billing reports.
  name: Webex BroadWorks Billing Reports API
  phrasing_intents:
  - id: ListBroadWorksBillingReports
    intent: List BroadWorks billing reconciliation reports
    question: Which BroadWorks billing reports exist for a given month?
  - id: CreateABroadWorksBillingReport
    intent: Generate a BroadWorks billing reconciliation report
    question: How do I generate a monthly BroadWorks billing reconciliation report?
  - id: GetABroadWorksBillingReport
    intent: Get a BroadWorks billing reconciliation report
    question: What does a specific BroadWorks billing report contain?
  - id: DeleteABroadWorksBillingReport
    intent: Delete a BroadWorks billing reconciliation report
    question: How do I delete a BroadWorks billing report?
  phrasing_ops: 4
  slug: webex-broadworks-billing-reports-api
- description: The BroadWorks Enterprises API from Webex — 3 operation(s) for broadworks enterprises.
  name: Webex BroadWorks Enterprises API
  phrasing_intents:
  - id: ListBroadWorksEnterprises
    intent: List BroadWorks enterprises
    question: Which BroadWorks enterprises has my service provider provisioned?
  - id: UpdateDirectorySyncForABroadWorksEnterprise
    intent: Enable or disable directory sync for an enterprise
    question: Can I turn directory sync on or off for a customer's enterprise?
  - id: TriggerDirectorySyncForAnEnterprise
    intent: Trigger a directory sync for an enterprise
    question: Can I force a directory sync for an enterprise right now?
  - id: GetDirectorySyncStatusForAnEnterprise
    intent: Get directory sync status for an enterprise
    question: When did the directory sync last run for a customer's enterprise?
  - id: TriggerDirectorySyncForAUser
    intent: Trigger a directory sync for an external user
    question: Can I sync just one external user instead of the whole enterprise?
  phrasing_ops: 5
  slug: webex-broadworks-enterprises-api
- description: The BroadWorks Subscribers API from Webex — 4 operation(s) for broadworks subscribers.
  name: Webex BroadWorks Subscribers API
  phrasing_intents:
  - id: ListBroadWorksSubscribers
    intent: List BroadWorks subscribers
    question: Which Webex Calling users are still pending BroadWorks provisioning?
  - id: ProvisionABroadWorksSubscriber
    intent: Provision a BroadWorks subscriber
    question: How do I map a BroadWorks user to a Webex user and assign licenses?
  - id: GetABroadWorksSubscriber
    intent: Get a BroadWorks subscriber
    question: What are the current details of a provisioned BroadWorks subscriber?
  - id: UpdateABroadWorksSubscriber
    intent: Update a BroadWorks subscriber
    question: Can I change a BroadWorks subscriber's phone number or extension?
  - id: RemoveABroadWorksSubscriber
    intent: Remove a BroadWorks subscriber mapping
    question: How do I unlink a BroadWorks user from its Webex user?
  - id: PrecheckABroadworksSubscriberProvisioning
    intent: Precheck a BroadWorks provisioning
    question: Will provisioning this BroadWorks user succeed before I send the full request?
  - id: SendConsentUserMoveEmailToPendingBroadworksSubscribers
    intent: Email a pending BroadWorks user to consent to move
    question: How do I remind a BroadWorks user who is waiting for a user move?
  phrasing_ops: 7
  slug: webex-broadworks-subscribers-api
- description: APIs for managing BroadWorks Workspaces.
  name: Webex BroadWorks Workspaces API
  phrasing_intents:
  - id: provisionBroadWorksWorkspace
    intent: Provision a BroadWorks workspace
    question: How do I provision a new BroadWorks workspace for a customer?
  - id: updateBroadworksWorkspace
    intent: Update a BroadWorks workspace
    question: Can I change the primary number or extension of an existing BroadWorks workspace?
  - id: removeBroadWorksWorkspace
    intent: Remove a BroadWorks workspace mapping
    question: How do I unlink a BroadWorks workspace from its Webex device?
  phrasing_ops: 3
  slug: webex-broadworks-workspaces-api
- description: The Bulk Manage SCIM 2 Users and Groups API from Webex — 1 operation(s) for bulk manage scim 2 users and groups.
  name: Webex Bulk Manage SCIM 2 Users and Groups API
  phrasing_intents:
  - id: UserBulkAPI
    intent: Run a bulk SCIM user operation
    question: How do I create, update or delete many users in one SCIM request?
  phrasing_ops: 1
  slug: webex-bulk-manage-scim-2-users-and-groups-api
- description: The Business Hour API from Webex — 6 operation(s) for business hour.
  name: Webex Business Hour API
  phrasing_intents:
  - id: getAllConfigBusinessHours
    intent: List business hours (legacy list)
    question: How do I list business hours using the older legacy list endpoint?
  - id: createConfigBusinessHours
    intent: Create a business hours schedule
    question: How do I set up a new business hours schedule for a contact center?
  - id: saveAllConfigBusinessHours
    intent: Create, update or delete business hours in bulk
    question: How do I create, update or delete several business hours at once?
  - id: getConfigBusinessHours
    intent: Get a business hours schedule
    question: How do I read one business hours schedule by its ID?
  - id: updateConfigBusinessHours
    intent: Update a business hours schedule
    question: How do I change the working hours on an existing business hours schedule?
  - id: deleteConfigBusinessHours
    intent: Delete a business hours schedule
    question: How do I delete a business hours schedule?
  - id: getIncomingReferencesBusinessHours
    intent: List entities referencing a business hours schedule
    question: Which agents or queues reference a particular business hours schedule?
  - id: getAllConfigWithMetaDataBusinessHours
    intent: List business hours with metadata
    question: How do I list business hours sorted by name with metadata?
  phrasing_ops: 9
  slug: webex-business-hour-api
- description: The Call Controls API from Webex — 29 operation(s) for call controls.
  name: Webex Call Controls API
  phrasing_intents:
  - id: dial
    intent: Dial a number from a device
    question: How do I dial a number from a user's device?
  - id: answer
    intent: Answer an incoming call
    question: How do I answer an incoming call on a specific device?
  - id: reject
    intent: Reject an unanswered incoming call
    question: How do I reject an unanswered incoming call?
  - id: hangup
    intent: Hang up a call
    question: How do I hang up a call?
  - id: hold
    intent: Put a connected call on hold
    question: How do I put a connected call on hold?
  - id: resume
    intent: Resume a held call
    question: How do I resume a call that is on hold?
  - id: mute
    intent: Mute a call
    question: How do I mute a call?
  - id: unmute
    intent: Unmute a call using the original call-ID endpoint
    question: Which original endpoint unmutes a call when I only have the call ID in the body?
  phrasing_ops: 73
  slug: webex-call-controls-api
- description: The Call Monitoring API from Webex — 7 operation(s) for call monitoring.
  name: Webex Call Monitoring API
  phrasing_intents:
  - id: createMonitoringRequest
    intent: Start monitoring a call
    question: How do I listen in on an agent's call in real time?
  - id: bargeInRoute
    intent: Barge into a monitored call
    question: Can a supervisor jump into a call that is already being monitored?
  - id: endActiveMonitoringRoute
    intent: End a monitoring session
    question: How do I stop listening in on a call?
  - id: supervisorHoldMonitoringRoute
    intent: Hold a monitoring session
    question: Can I pause monitoring without ending it?
  - id: supervisorUnHoldMonitoringRoute
    intent: Resume a held monitoring session
    question: Can I resume a monitoring session I paused?
  - id: fetchMonitoringSessionsRoute
    intent: List active monitoring sessions
    question: Which calls am I currently monitoring?
  - id: deleteMonitoringRequestRoute
    intent: Delete a monitoring request
    question: How do I cancel a monitoring request I created?
  phrasing_ops: 7
  slug: webex-call-monitoring-api
- description: The Call Queue Settings with Playlist Settings API from Webex — 1 operation(s) for call queue settings with playlist settings.
  name: Webex Call Queue Settings with Playlist Settings API
  phrasing_intents:
  - id: getPlaylistUsage
    intent: See where an announcement playlist is used
    question: Which call queues and IVR menus use a given announcement playlist?
  phrasing_ops: 1
  slug: webex-call-queue-settings-with-playlist-settings-api
- description: The Call Routing API from Webex — 28 operation(s) for call routing.
  name: Webex Call Routing API
  phrasing_intents:
  - id: TestCallRouting
    intent: Test whether an incoming call routes correctly
    question: Can I test how a call would be routed before it actually goes through?
  - id: GetLocalGatewayDialPlanUsageForATrunk
    intent: See which dial plan a trunk uses
    question: Which dial plan is a particular trunk using for its PSTN calls?
  - id: GetLocationsUsingTheLocalGatewayAsPSTNConnectionRouting
    intent: List locations using a trunk as PSTN connection
    question: Which locations use a trunk as their PSTN connection?
  - id: GetRouteGroupsUsingTheLocalGateway
    intent: List route groups a trunk belongs to
    question: Which route group is a trunk assigned to?
  - id: GetLocalGatewayUsageCount
    intent: Count calls routed through a trunk
    question: How many calls has a trunk handled?
  - id: ModifyDialPatterns
    intent: Add or remove dial patterns on a dial plan
    question: Can I add new dial patterns to a dial plan?
  - id: ValidateADialPattern
    intent: Check that dial patterns are valid
    question: Can I validate a dial pattern before adding it to a dial plan?
  - id: ReadTheListOfDialPlans
    intent: List dial plans for an organization
    question: What dial plans exist for my organization?
  phrasing_ops: 47
  slug: webex-call-routing-api
- description: The Call Settings For Me API from Webex — 41 operation(s) for call settings for me.
  name: Webex Call Settings For Me API
  phrasing_intents:
  - id: getListAvailablePreferredAnswerEndpoints
    intent: List preferred answer endpoints available to me
    question: Which devices can I choose as my preferred answer endpoint?
  - id: getSecondaryLinesAvailablePreferredAnswerEndpointList
    intent: List preferred answer endpoints for a secondary line
    question: What devices can I choose as the preferred answer endpoint for a secondary line?
  - id: getMyPreferredAnswerEndpoint
    intent: Get my preferred answer endpoint
    question: Which device is my preferred answer endpoint?
  - id: modifyMyPreferredAnswerEndpoint
    intent: Set my preferred answer endpoint
    question: How do I make my desk phone my preferred answer device?
  - id: getMySecondaryLinesPreferredAnswerEndpoint
    intent: Get a secondary line's preferred answer endpoint
    question: What is the preferred answer endpoint for a secondary line?
  - id: modifyMySecondaryLinesPreferredAnswerEndpoint
    intent: Set a secondary line's preferred answer endpoint
    question: How do I change the preferred answer endpoint for a secondary line?
  - id: getMyWebexGoOverrideSettings
    intent: Get my Do Not Disturb override setting
    question: Does my mobile device still ring when Do Not Disturb is on?
  - id: modifyMyWebexGoOverrideSettings
    intent: Set my Do Not Disturb override setting
    question: How do I make my mobile ring even during Do Not Disturb?
  phrasing_ops: 65
  slug: webex-call-settings-for-me-api
- description: The Call Settings For Me Phase 4 API from Webex — 6 operation(s) for call settings for me phase 4.
  name: Webex Call Settings For Me Phase 4 API
  phrasing_intents:
  - id: uploadVoicemailBusyGreeting
    intent: Upload a busy greeting for my voicemail
    question: How do I set a busy greeting for my voicemail?
  - id: uploadVoicemailNoAnswerGreeting
    intent: Upload a no-answer greeting for my voicemail
    question: How do I set a voicemail greeting that plays when I don't answer?
  - id: getMySimultaneousRingSettings
    intent: Get my simultaneous ring settings
    question: Which phones ring at the same time when I'm not at my desk?
  - id: updateMySimultaneousRingSettings
    intent: Change my simultaneous ring settings
    question: How do I change which phones ring at the same time?
  - id: getMySimultaneousRingCriteria
    intent: Get a simultaneous ring schedule
    question: What schedule is a particular simultaneous ring rule based on?
  - id: updateMySimultaneousRingCriteria
    intent: Change a simultaneous ring schedule
    question: How do I change when a simultaneous ring rule applies?
  - id: deleteMySimultaneousRingCriteria
    intent: Delete a simultaneous ring schedule
    question: How do I remove a simultaneous ring schedule?
  - id: createMySimultaneousRingCriteria
    intent: Create a simultaneous ring schedule
    question: How do I set up simultaneous ring for certain hours of the day?
  phrasing_ops: 9
  slug: webex-call-settings-for-me-phase-4-api
- description: The Call Settings For Me Phase 5 API from Webex — 5 operation(s) for call settings for me phase 5.
  name: Webex Call Settings For Me Phase 5 API
  phrasing_intents:
  - id: getPersonalAssistantSettings
    intent: Get my personal assistant settings
    question: How do I see the personal assistant settings on my phone?
  - id: updatePersonalAssistantSettings
    intent: Turn on or off my personal assistant
    question: How do I set my personal assistant to answer calls when I'm away?
  - id: getUserVoicemailRules
    intent: Get my voicemail passcode rules
    question: What passcode rules apply to my voicemail PIN?
  - id: updateVoicemailPin
    intent: Set my voicemail PIN
    question: How do I set a new PIN to access my voicemail?
  - id: getHotelingGuestSettings
    intent: Get my hoteling guest settings
    question: How do I see whether I am currently a hoteling guest on a device?
  - id: updateHotelingGuestSettings
    intent: Enable or disable hoteling guest access
    question: How do I let a guest use my hoteling host device?
  - id: getAvailableHotelingHosts
    intent: Find hoteling hosts I can guest on
    question: Which hoteling hosts are available for me to guest on?
  phrasing_ops: 7
  slug: webex-call-settings-for-me-phase-5-api
- description: The Call Settings For Me With UserHub Phase2 API from Webex — 18 operation(s) for call settings for me with userhub phase2.
  name: Webex Call Settings For Me With UserHub Phase2 API
  phrasing_intents:
  - id: getMyPriorityAlertSettings
    intent: Get my priority alert settings
    question: Is priority alerting turned on for me?
  - id: updateMyPriorityAlertSettings
    intent: Turn my priority alert on or off
    question: How do I silence priority alerting for a while?
  - id: createMyPriorityAlertCriteria
    intent: Add a priority alert rule
    question: How do I get a special ringtone for calls from a specific number?
  - id: getMyPriorityAlertCriteriaSettings
    intent: Get a priority alert rule
    question: What does one priority alert rule include?
  - id: updateMyPriorityAlertCriteriaSettings
    intent: Change a priority alert rule
    question: How do I change the ringtone on an existing priority alert rule?
  - id: deleteMyPriorityAlertCriteria
    intent: Delete a priority alert rule
    question: How do I remove a priority alert rule?
  - id: getMySchedules
    intent: List my call schedules
    question: What business hours and holiday schedules do I have?
  - id: createMySchedule
    intent: Create a call schedule
    question: How do I create a business hours schedule?
  phrasing_ops: 35
  slug: webex-call-settings-for-me-with-userhub-phase2-api
- description: The Call Settings For Me With UserHub Phase3 API from Webex — 8 operation(s) for call settings for me with userhub phase3.
  name: Webex Call Settings For Me With UserHub Phase3 API
  phrasing_intents:
  - id: getMySelectiveRejectSettings
    intent: Get selective call reject settings
    question: Is selective call reject enabled for me?
  - id: updateMySelectiveRejectSettings
    intent: Enable or disable selective call reject
    question: How do I turn selective call reject on or off?
  - id: createMySelectiveRejectCriteria
    intent: Add a selective reject rule
    question: How do I block calls from private or unavailable callers?
  - id: getMyAnonymousCallRejectSettings
    intent: Get anonymous call rejection settings
    question: Is anonymous call rejection turned on for me?
  - id: updateMyAnonymousCallRejectSettings
    intent: Enable or disable anonymous call rejection
    question: How do I block calls from anonymous callers?
  - id: getMySelectiveRejectCriteriaSettings
    intent: Get one selective reject rule
    question: What does a specific selective reject rule block?
  - id: updateMySelectiveCallRejectCriteriaSettings
    intent: Modify a selective reject rule
    question: How do I change the phone numbers a selective reject rule applies to?
  - id: deleteMySelectiveCallRejectCriteria
    intent: Delete a selective reject rule
    question: How do I remove a selective reject rule?
  phrasing_ops: 16
  slug: webex-call-settings-for-me-with-userhub-phase3-api
- description: APIs for scheduling and managing callbacks for customers.
  name: Webex Callbacks API
  phrasing_intents:
  - id: ScheduleCallback
    intent: Schedule a callback for a customer
    question: How do I schedule a callback for a customer who called in?
  - id: GetScheduledCallbacks
    intent: List scheduled callbacks
    question: Which customers are waiting for a callback in my contact center?
  - id: GetScheduledCallbackById
    intent: Get a scheduled callback
    question: What time and queue is a scheduled callback set for?
  - id: UpdateScheduledCallbackById
    intent: Update a scheduled callback
    question: Can I reschedule a callback that's already scheduled?
  - id: DeleteScheduledCallbackById
    intent: Delete a scheduled callback
    question: Can I cancel a callback that hasn't happened yet?
  phrasing_ops: 5
  slug: webex-callbacks-api
- description: The Caller Reputation Provider API from Webex — 4 operation(s) for caller reputation provider.
  name: Webex Caller Reputation Provider API
  phrasing_intents:
  - id: getCallerReputationProviderSettings
    intent: Get caller reputation provider settings
    question: Is caller reputation filtering turned on for my organization?
  - id: updateCallerReputationProviderSettings
    intent: Configure caller reputation filtering
    question: How do I turn on caller reputation filtering for Webex Calling?
  - id: getCallerReputationProviderStatus
    intent: Check caller reputation integration status
    question: Is the caller reputation provider currently integrated?
  - id: unlockCallerReputationProvider
    intent: Unlock the caller reputation provider
    question: How do I unlock a caller reputation provider that is locked out?
  - id: getCallerReputationProviderProviders
    intent: List caller reputation providers
    question: Which caller reputation providers are available and in which regions?
  phrasing_ops: 5
  slug: webex-caller-reputation-provider-api
- description: The Calling Service Settings API from Webex — 6 operation(s) for calling service settings.
  name: Webex Calling Service Settings API
  phrasing_intents:
  - id: ReadTheListOfAnnouncementLanguages
    intent: List languages for announcement prompts
    question: Which languages does Webex Calling support for voice prompts?
  - id: GetVoicemailSettings
    intent: Get the organization's voicemail settings
    question: What voicemail features can users configure in my organization?
  - id: UpdateVoicemailSettings
    intent: Change the organization's voicemail settings
    question: Can I change how long voicemail messages are kept before they expire?
  - id: GetVoicemailRules
    intent: View the organization's voicemail passcode rules
    question: What passcode rules does the organization enforce for voicemail?
  - id: UpdateVoicemailRules
    intent: Change the organization's voicemail passcode rules
    question: Can I set a default passcode for new people added to the organization?
  - id: GetTheOrganizationMusicOnHoldConfiguration
    intent: Get the organization's Music on Hold settings
    question: What Music on Hold options does the organization use?
  - id: UpdateTheOrganizationMusicOnHoldConfiguration
    intent: Change the organization's Music on Hold settings
    question: Can I change the default Music on Hold option for the organization?
  - id: getLargeOrganizationStatus
    intent: Check whether an organization is large
    question: Is my organization categorized as a large organization?
  phrasing_ops: 10
  slug: webex-calling-service-settings-api
- description: The Campaign Manager API from Webex — 2 operation(s) for campaign manager.
  name: Webex Campaign Manager API
  phrasing_intents:
  - id: startCampaignRoute
    intent: Start an outbound dialer campaign
    question: How do I start an outbound dialer campaign from my own software?
  - id: getValidCampaignTimesRoute
    intent: Get valid campaign times for an agent
    question: When can a specific agent run a campaign?
  - id: updateCampaignRoute
    intent: Update an outbound dialer campaign
    question: How do I change the dialing rate of an existing campaign?
  - id: stopCampaignRoute
    intent: Stop an outbound dialer campaign
    question: How do I stop an outbound dialer campaign?
  phrasing_ops: 4
  slug: webex-campaign-manager-api
- description: The Captures API from Webex — 1 operation(s) for captures.
  name: Webex Captures API
  phrasing_intents:
  - id: downloadMultiRecordingPath
    intent: Download recordings for several tasks
    question: How do I download recordings for a batch of tasks?
  phrasing_ops: 1
  slug: webex-captures-api
- description: The Chats API from Webex — 1 operation(s) for chats.
  name: Webex Chats API
  phrasing_intents:
  - id: ListMeetingChats
    intent: List a finished meeting's chats
    question: Can I read the chat messages from a meeting that has already ended?
  - id: DeleteMeetingChats
    intent: Delete a finished meeting's chats
    question: How do I clear the chat history from a meeting that has already ended?
  phrasing_ops: 2
  slug: webex-chats-api
- description: The Classifications API from Webex — 1 operation(s) for classifications.
  name: Webex Classifications API
  phrasing_intents:
  - id: ListClassifications
    intent: List space classifications
    question: Which space classifications are configured in my organization?
  phrasing_ops: 1
  slug: webex-classifications-api
- description: The Client Call Settings API from Webex — 1 operation(s) for client call settings.
  name: Webex Client Call Settings API
  phrasing_intents:
  - id: GetAnOrganization'sMSTeamsSettings
    intent: Get an organization's MS Teams settings
    question: How do I see the Hide Webex App and Presence Sync settings for my organization?
  - id: UpdateAnOrganization'sMSTeamsSetting
    intent: Update an organization's MS Teams setting
    question: How do I hide the Webex app on Microsoft Teams for everyone in my organization?
  phrasing_ops: 2
  slug: webex-client-call-settings-api
- description: The Closed Captions API from Webex — 3 operation(s) for closed captions.
  name: Webex Closed Captions API
  phrasing_intents:
  - id: getMeetingClosedCaptions
    intent: List closed captions of a finished meeting
    question: Where can I get the closed captions of a finished meeting?
  - id: getMeetingClosedCaptionsSnippets
    intent: List snippets of a meeting's closed captions
    question: Can I get the individual caption snippets of a finished meeting?
  - id: downloadTranscript
    intent: Download a finished meeting's closed captions
    question: How do I download the closed captions of a finished meeting?
  phrasing_ops: 3
  slug: webex-closed-captions-api
- description: The Conference Controls API from Webex — 8 operation(s) for conference controls.
  name: Webex Conference Controls API
  phrasing_intents:
  - id: StartConference
    intent: Join calls into a conference
    question: How do I conference several calls together?
  - id: ReleaseConference
    intent: Release the conference
    question: How do I end a conference and hang up everyone?
  - id: GetConferenceDetails
    intent: Get the conference details for a line owner
    question: Is there an active conference on the line owner's device?
  - id: AddParticipant
    intent: Add a participant to a conference
    question: How do I add a new participant to an existing conference?
  - id: Mute
    intent: Mute the conference host or a participant
    question: How do I mute the host of a conference?
  - id: Unmute
    intent: Unmute the conference host or a participant
    question: How do I unmute the host of a conference?
  - id: DeafenParticipant
    intent: Deafen a conference participant
    question: How do I stop a participant from hearing the conference?
  - id: UndeafenParticipant
    intent: Undeafen a conference participant
    question: How do I let a deafened participant hear the conference again?
  phrasing_ops: 36
  slug: webex-conference-controls-api
- description: Operations for managing contact lists and contacts
  name: Webex Contact List Management API
  phrasing_intents:
  - id: createContactList
    intent: Create and activate a contact list
    question: How do I create a contact list for a campaign?
  - id: createContactsInContactList
    intent: Add contacts to a contact list
    question: How do I add contacts to a contact list created by the API?
  - id: updateContactStatusInContactList
    intent: Close a contact in a contact list
    question: How do I close a contact within a single contact list?
  - id: updateContactStatusInCampaignChain
    intent: Close a contact across the campaign chain
    question: Can I close a contact across all campaigns in its chain?
  - id: updateContactListStatus
    intent: Update a campaign contact list's status
    question: How do I mark an entire contact list as expired in a campaign?
  - id: getContactListsInCampaign
    intent: List contact lists (v3)
    question: Which contact lists exist in a campaign using the v3 endpoint?
  - id: getContactListsInACampaign
    intent: List contact lists (v4)
    question: What does the v4 endpoint return for each contact list?
  phrasing_ops: 7
  slug: webex-contact-list-management-api
- description: The Contact Number API from Webex — 6 operation(s) for contact number.
  name: Webex Contact Number API
  phrasing_intents:
  - id: createConfig_20
    intent: Create a contact number
    question: How do I add a new phone number to my contact center?
  - id: getAllContactNumbers
    intent: List contact numbers only
    question: What phone numbers are configured in my contact center?
  - id: saveAllConfig_17
    intent: Create, update or delete contact numbers in bulk
    question: Can I create and update several contact numbers in one request?
  - id: bulkExport_17
    intent: Export all contact numbers
    question: Can I export every contact number in my organization?
  - id: getConfig_21
    intent: Get a contact number
    question: What number is configured for a specific contact number ID?
  - id: updateConfig_21
    intent: Update a contact number
    question: Can I change the number on an existing contact number?
  - id: deleteConfig_19
    intent: Delete a contact number
    question: Can I remove a contact number from my organization?
  - id: getAllConfigWithMetaData_19
    intent: List contact numbers with metadata
    question: Can I filter contact numbers by number or search text?
  phrasing_ops: 8
  slug: webex-contact-number-api
- description: The Contact Service Queue API from Webex — 24 operation(s) for contact service queue.
  name: Webex Contact Service Queue API
  phrasing_intents:
  - id: getAllFilteredConfigContactServiceQueue
    intent: List contact service queues (legacy)
    question: How do I list contact service queues in an organization using the older contact-service-queue endpoint?
  - id: createConfig_16
    intent: Create a contact service queue
    question: How do I create a new contact service queue for inbound or outbound calls?
  - id: saveAllConfigContactServiceQueue
    intent: Bulk create, update or delete contact service queues
    question: Can I create several contact service queues in one request?
  - id: patchAllConfigContactServiceQueue
    intent: Bulk partially update contact service queues
    question: Can I change just some fields on many contact service queues at once?
  - id: getSkillBasedCSQsBySkillProfileIdPublicContactServiceQueue
    intent: List skill-based queues for a skill profile
    question: Which skill-based contact service queues are linked to a given skill profile?
  - id: deleteReferencesContactServiceQueue
    intent: Remove references to teams, sites or agents from queues
    question: How do I unlink teams, sites or agents from contact service queues?
  - id: getSkillBasedCSQsByDynamicSkillsAndSkillProfileContactServiceQueue
    intent: Find queues matching dynamic skills and a skill profile
    question: Which skill-based queues match a set of dynamic skills for a skill profile?
  - id: getSkillBasedCSQsBySkillProfileIdAndUserIdContactServiceQueue
    intent: List queues for a user and skill profile
    question: What skill-based queues can a specific user be assigned to?
  phrasing_ops: 30
  slug: webex-contact-service-queue-api
- description: The Converged Recordings API from Webex — 8 operation(s) for converged recordings.
  name: Webex Converged Recordings API
  phrasing_intents:
  - id: list_recordings
    intent: List my recordings
    question: How do I list my own recordings?
  - id: list_recordings_for_admin_or_compliance_officer
    intent: List recordings for a user
    question: How do I list recordings for a specific user?
  - id: get_recording_details
    intent: Get a recording's details
    question: How do I get the details of one recording?
  - id: delete_a_recording
    intent: Delete a recording
    question: How do I permanently delete a recording?
  - id: get_recording_metadata
    intent: Get a recording's metadata
    question: How do I see the metadata of a recording?
  - id: reassign_recordings
    intent: Reassign recordings to another user
    question: How do I transfer recordings to a different owner?
  - id: move_recordings_into_the_recycle_bin
    intent: Move recordings to the recycle bin
    question: How do I move recordings to the recycle bin?
  - id: restore_recordings_from_recycle_bin
    intent: Restore recordings from the recycle bin
    question: How do I restore recordings from the recycle bin?
  phrasing_ops: 9
  slug: webex-converged-recordings-api
- description: The DECT Devices Settings API from Webex — 14 operation(s) for dect devices settings.
  name: Webex DECT Devices Settings API
  phrasing_intents:
  - id: CreateADECTNetwork
    intent: Create a DECT network
    question: How do I set up a multi-cell DECT network for wireless handsets?
  - id: GetTheListOfDECTNetworksForAnOrganization
    intent: List DECT networks in an organization
    question: Which DECT networks exist across my organization?
  - id: GetDECTNetworkDetails
    intent: Get DECT network details
    question: What are the details of a DECT network at a location?
  - id: UpdateDECTNetwork
    intent: Update a DECT network
    question: How do I rename a DECT network or change its default access code?
  - id: DeleteDECTNetwork
    intent: Delete a DECT network
    question: How do I delete a DECT network I no longer need?
  - id: CreateMultipleBaseStations
    intent: Add base stations to a DECT network
    question: How do I add several base stations to a DECT network at once?
  - id: GetAListOfDECTNetworkBaseStations
    intent: List base stations in a DECT network
    question: Which base stations belong to a DECT network?
  - id: DeleteBulkDECTNetworkBaseStations
    intent: Remove all base stations from a DECT network
    question: How do I clear every base station from a DECT network?
  phrasing_ops: 23
  slug: webex-dect-devices-settings-api
- description: The Desktop Layout API from Webex — 7 operation(s) for desktop layout.
  name: Webex Desktop Layout API
  phrasing_intents:
  - id: createConfig_14
    intent: Create a desktop layout
    question: How do I create a new desktop layout for my contact center agents?
  - id: saveAllConfig_13
    intent: Create, update or delete desktop layouts in bulk
    question: Can I create or update several desktop layouts in one request?
  - id: purgeInactiveConfig_6
    intent: Purge old inactive desktop layouts
    question: How do I clean up desktop layouts older than the retention interval?
  - id: getConfig_14
    intent: Get a desktop layout
    question: What does a specific desktop layout contain?
  - id: updateConfig_14
    intent: Update a desktop layout
    question: How do I change the file content of an existing desktop layout?
  - id: deleteConfig_14
    intent: Delete a desktop layout
    question: How do I remove a desktop layout I no longer use?
  - id: getIncomingReferences_12
    intent: List entities that reference a desktop layout
    question: Which other entities reference a given desktop layout?
  - id: getAllConfigWithMetaData_14
    intent: List desktop layouts
    question: What desktop layouts exist in my organization?
  phrasing_ops: 9
  slug: webex-desktop-layout-api
- description: The Desktop Profile API from Webex — 7 operation(s) for desktop profile.
  name: Webex Desktop Profile API
  phrasing_intents:
  - id: getAllConfigDesktopProfile
    intent: List desktop profiles (legacy)
    question: How do I list desktop profiles in an organization with the older desktop-profile endpoint?
  - id: createConfigDesktopProfile
    intent: Create a desktop profile
    question: How do I create a new desktop profile for agents in an organization?
  - id: saveAllConfigDesktopProfile
    intent: Create, update or delete desktop profiles in bulk
    question: How do I bulk create, update or delete desktop profiles at once?
  - id: purgeInactiveConfigDesktopProfile
    intent: Purge inactive desktop profiles
    question: How do I clean up desktop profiles that have been inactive for a while?
  - id: getConfigDesktopProfile
    intent: Get a desktop profile by ID
    question: How do I look up one desktop profile by its ID?
  - id: updateConfigDesktopProfile
    intent: Update a desktop profile by ID
    question: How do I change the settings of an existing desktop profile?
  - id: deleteConfigDesktopProfile
    intent: Delete a desktop profile by ID
    question: How do I delete a desktop profile I no longer use?
  - id: getIncomingReferencesDesktopProfile
    intent: List entities referencing a desktop profile
    question: Which other entities reference a given desktop profile?
  phrasing_ops: 10
  slug: webex-desktop-profile-api
- description: The Device Configurations API from Webex — 1 operation(s) for device configurations.
  name: Webex Device Configurations API
  phrasing_intents:
  - id: ListDeviceConfigurationsForDevice
    intent: List a device's configurations
    question: What configurations are set on a specific device?
  - id: UpdateDeviceConfigurations
    intent: Update a device's configurations
    question: How do I change a setting on a device?
  phrasing_ops: 2
  slug: webex-device-configurations-api
- description: The Dial Number API from Webex — 8 operation(s) for dial number.
  name: Webex Dial Number API
  phrasing_intents:
  - id: getAllConfig_9
    intent: List dialed number mappings (legacy v2)
    question: How do I list the dialed number mappings in an organization using the older v2 endpoint?
  - id: createConfig_14
    intent: Create a dialed number mapping
    question: How do I map a dialed number to an entry point in a contact center?
  - id: deleteAllConfig
    intent: Delete all dialed number mappings
    question: How do I clear every dialed number mapping from an organization?
  - id: saveAllConfig_14
    intent: Bulk save dialed number mappings
    question: How do I create, update or delete many dial number mappings in one request?
  - id: bulkExport_12
    intent: Export all dialed number mappings
    question: How do I export every dialed number mapping from an organization?
  - id: getDNsbyOrgID
    intent: List only dialed numbers
    question: How do I get just the dialed numbers from dial number mappings?
  - id: getConfig_16
    intent: Get a dialed number mapping
    question: How do I look up one dialed number mapping by ID?
  - id: updateConfig_16
    intent: Update a dialed number mapping
    question: How do I change which entry point a dialed number maps to?
  phrasing_ops: 12
  slug: webex-dial-number-api
- description: The Dial Plan API from Webex — 6 operation(s) for dial plan.
  name: Webex Dial Plan API
  phrasing_intents:
  - id: getAllConfigDialPlan
    intent: List dial plans (deprecated)
    question: Which dial plans are configured in my contact center?
  - id: createConfigDialPlan
    intent: Create a dial plan (deprecated)
    question: How do I create a dial plan that validates agent dial numbers?
  - id: saveAllConfigDialPlan
    intent: Bulk save dial plans (deprecated)
    question: Can I create, update or delete several dial plans in one request?
  - id: getConfigDialPlan
    intent: Get a dial plan (deprecated)
    question: What regular expression does a specific dial plan use?
  - id: updateConfigDialPlan
    intent: Update a dial plan (deprecated)
    question: How do I change the regular expression on an existing dial plan?
  - id: deleteConfigDialPlan
    intent: Delete a dial plan (deprecated)
    question: How do I delete a dial plan I no longer use?
  - id: getIncomingReferencesDialPlan
    intent: List entities that reference a dial plan
    question: Which agents or other entities use a given dial plan?
  - id: getAllConfigWithMetaDataDialPlan
    intent: List dial plans with metadata
    question: Can I search dial plans by name with the v2 endpoint?
  phrasing_ops: 9
  slug: webex-dial-plan-api
- description: Operations for managing Do Not Contact (DNC) lists and phone number entries
  name: Webex DNC Management API
  phrasing_intents:
  - id: addPhoneNumberToDncList
    intent: Add a number to a Do Not Call list
    question: How do I add a phone number to a DNC list so we stop calling it?
  - id: getPhoneNumberFromDncList
    intent: Check a number on a Do Not Call list
    question: Is a particular phone number already on a Do Not Call list?
  - id: removePhoneNumberFromDncList
    intent: Remove a number from a Do Not Call list
    question: How do I take a number off a Do Not Call list so we can call it again?
  phrasing_ops: 3
  slug: webex-dnc-management-api
- description: The ECM folder linking API from Webex — 2 operation(s) for ecm folder linking.
  name: Webex ECM folder linking API
  phrasing_intents:
  - id: ListECMFolder
    intent: List a room's ECM folder
    question: Which SharePoint or OneDrive folder is linked to a room?
  - id: CreateAnECMFolderConfiguration
    intent: Link an ECM folder to a room
    question: How do I make a SharePoint folder the default file storage for a room?
  - id: GetECMFolderDetails
    intent: Get a linked ECM folder
    question: What are the details of a room's linked ECM folder?
  - id: UpdateAnECMLinkedFolder
    intent: Update a linked ECM folder
    question: How do I change the folder a room is linked to?
  - id: UnlinkAnECMLinkedFolder
    intent: Unlink an ECM folder from a room
    question: How do I unlink a SharePoint folder from a room?
  phrasing_ops: 5
  slug: webex-ecm-folder-linking-api
- description: The Emergency Services Settings API from Webex — 17 operation(s) for emergency services settings.
  name: Webex Emergency Services Settings API
  phrasing_intents:
  - id: UpdateRedSkyServiceSettings
    intent: Enable or configure the RedSky E911 service
    question: How do I turn on enhanced 911 for my Webex Calling organization?
  - id: CreateAnAccountAndAdminInRedSky
    intent: Create a RedSky E911 account and admin
    question: How do I create a RedSky account for E911 calling?
  - id: RetrieveRedSkyAccountDetailsForAnOrganization
    intent: Get the RedSky E911 account details
    question: What company ID and secret does my organization use for RedSky E911?
  - id: UpdateTheOrganizationRedSkyAccount'sComplianceStatus
    intent: Update the E911 compliance status
    question: How do I mark my organization as compliant with E911?
  - id: GetTheOrganizationComplianceStatusForARedSkyAccount
    intent: Check the E911 compliance status
    question: Is my organization compliant with the E911 service?
  - id: GetTheOrganizationComplianceStatusAndTheLocationStatusList
    intent: List E911 compliance for all locations
    question: Which of my locations are compliant with E911?
  - id: LoginToARedSkyAdminAccount
    intent: Log in to a RedSky admin account
    question: How do I get the RedSky company ID for an existing admin?
  - id: GetALocation'sRedSkyEmergencyCallingParameters
    intent: Get a location's E911 calling parameters
    question: What emergency calling parameters are set for a location?
  phrasing_ops: 26
  slug: webex-emergency-services-settings-api
- description: The Entry Point API from Webex — 7 operation(s) for entry point.
  name: Webex Entry Point API
  phrasing_intents:
  - id: getAllFilteredConfig
    intent: List entry points in an organization
    question: Which entry points are configured in my contact center organization?
  - id: createConfig_14
    intent: Create an entry point
    question: How do I add a new entry point for inbound calls?
  - id: saveAllConfig_12
    intent: Create, update or delete entry points in bulk
    question: Can I create or update several entry points in one request?
  - id: bulkExport_12
    intent: Export all entry points in an organization
    question: Can I export every entry point in my organization?
  - id: purgeInactiveConfig_6
    intent: Purge old inactive entry points
    question: How do I clean up entry points that have been inactive for a while?
  - id: getConfig_15
    intent: Get an entry point by ID
    question: What are the settings of one specific entry point?
  - id: updateConfig_15
    intent: Update an entry point
    question: How do I change the service level threshold on an existing entry point?
  - id: deleteConfig_14
    intent: Delete an entry point
    question: How do I delete an entry point I no longer use?
  phrasing_ops: 10
  slug: webex-entry-point-api
- description: The Estimated Wait Time API from Webex — 1 operation(s) for estimated wait time.
  name: Webex Estimated Wait Time API
  phrasing_intents:
  - id: getEwt
    intent: Get estimated wait time for a queue
    question: How long do callers wait on average in a queue?
  phrasing_ops: 1
  slug: webex-estimated-wait-time-api
- description: Operations related to external voicemail Message Waiting Indicator (MWI) status.
  name: Webex External Voicemail API
  phrasing_intents:
  - id: dial
    intent: Dial a number from a device
    question: How do I dial a number from a user's device?
  - id: answer
    intent: Answer an incoming call
    question: How do I answer an incoming call on a specific endpoint?
  - id: reject
    intent: Reject an unanswered incoming call
    question: How do I reject an unanswered incoming call?
  - id: hangup
    intent: Hang up a call
    question: How do I hang up a call?
  - id: hold
    intent: Put a connected call on hold
    question: How do I put a connected call on hold?
  - id: resume
    intent: Resume a held call
    question: How do I resume a held call?
  - id: mute
    intent: Mute a call
    question: How do I mute a call?
  - id: unmute
    intent: Unmute a muted call
    question: How do I unmute a call on a device that reports it supports muting?
  phrasing_ops: 27
  slug: webex-external-voicemail-api
- description: 'The Features: Announcement Playlist API from Webex — 3 operation(s) for features: announcement playlist.'
  name: 'Webex Features: Announcement Playlist API'
  phrasing_intents:
  - id: listAnnouncementPlaylists
    intent: List announcement playlists
    question: Which music on hold playlists are configured in my organization?
  - id: createAnnouncementPlaylist
    intent: Create an announcement playlist
    question: How do I group several announcement files into one playlist?
  - id: getAnnouncementPlaylist
    intent: Get an announcement playlist
    question: What announcement files are in a particular playlist?
  - id: updateAnnouncementPlaylist
    intent: Update an announcement playlist
    question: Can I change the announcement files in an existing playlist?
  - id: deleteAnnouncementPlaylist
    intent: Delete an announcement playlist
    question: How do I remove an announcement playlist?
  - id: listPlaylistLocations
    intent: List locations using a playlist
    question: Which locations play a given announcement playlist?
  - id: updatePlaylistLocations
    intent: Assign a playlist to locations
    question: How do I make an announcement playlist play on hold at certain locations?
  phrasing_ops: 7
  slug: webex-features-announcement-playlist-api
- description: 'The Features: Announcement Repository API from Webex — 10 operation(s) for features: announcement repository.'
  name: 'Webex Features: Announcement Repository API'
  phrasing_intents:
  - id: FetchListOfAnnouncementGreetingsOnLocationAndOrganizationLevel
    intent: List organization and location announcement greetings
    question: Which phone system announcements have been uploaded at the organization level?
  - id: UploadABinaryAnnouncementGreetingAtOrganizationLevel
    intent: Upload an announcement greeting at the organization level
    question: How do I upload a custom phone system greeting for the whole organization?
  - id: FetchRepositoryUsageForAnnouncementsForAnOrganization
    intent: Get announcement repository usage for an organization
    question: How much of the announcement repository has the organization used?
  - id: DeleteAnAnnouncementGreetingOfTheOrganization
    intent: Delete an organization announcement greeting
    question: How do I remove an announcement from the whole organization?
  - id: FetchDetailsOfABinaryAnnouncementGreetingAtTheOrganizationLevel
    intent: Get an organization announcement greeting
    question: What file type and size is a specific organization announcement?
  - id: ModifyABinaryAnnouncementGreetingAtOrganizationLevel
    intent: Replace an organization announcement greeting
    question: How do I replace an existing organization-wide announcement?
  - id: getAnnouncementFileUri
    intent: Get the file URI of an organization announcement
    question: Where is the media file for an organization announcement stored?
  - id: generateUploadUrl
    intent: Generate an upload URL for an organization announcement
    question: How do I upload an announcement media file to the organization announcement repository?
  phrasing_ops: 19
  slug: webex-features-announcement-repository-api
- description: 'The Features: Auto Attendant API from Webex — 12 operation(s) for features: auto attendant.'
  name: 'Webex Features:  Auto Attendant API'
  phrasing_intents:
  - id: listAutoAttendants
    intent: List call handling auto attendants
    question: Which auto attendants route callers in my organization?
  - id: getAutoAttendant
    intent: Get an auto attendant's details
    question: What are the settings of a specific auto attendant?
  - id: updateAutoAttendant
    intent: Update an auto attendant
    question: How do I change the phone number on an auto attendant?
  - id: deleteAutoAttendant
    intent: Delete an auto attendant
    question: How do I remove an auto attendant I no longer need?
  - id: createAutoAttendant
    intent: Create an auto attendant
    question: How do I set up a new auto attendant for a location?
  - id: getAutoAttendantCallForwardingSettings
    intent: Get an auto attendant's call forwarding settings
    question: Which call forwarding rules are set on an auto attendant?
  - id: updateAutoAttendantCallForwardingSettings
    intent: Update an auto attendant's call forwarding settings
    question: How do I change the call forwarding rules on an auto attendant?
  - id: createAutoAttendantSelectiveCallForwardingRule
    intent: Forward auto attendant calls selectively
    question: How do I forward auto attendant calls only during the holidays?
  phrasing_ops: 17
  slug: webex-features-auto-attendant-api
- description: 'The Features: Call Park API from Webex — 8 operation(s) for features: call park.'
  name: 'Webex Features:  Call Park API'
  phrasing_intents:
  - id: ReadTheListOfCallParks
    intent: List call parks in a location
    question: Which call parks exist in my location for parking calls?
  - id: CreateACallPark
    intent: Create a call park
    question: How do I create a call park so callers can be parked and retrieved?
  - id: DeleteACallPark
    intent: Delete a call park
    question: How do I delete a call park I no longer use?
  - id: GetDetailsForACallPark
    intent: Get a call park's settings
    question: What are the settings of a specific call park?
  - id: UpdateACallPark
    intent: Update a call park
    question: How do I change the name or recall settings of an existing call park?
  - id: GetAvailableAgentsFromCallParks
    intent: List agents available to call parks
    question: Which users can answer calls parked in a call park?
  - id: GetAvailableRecallHuntGroupsFromCallParks
    intent: List hunt groups available to call parks
    question: Which hunt groups can receive calls parked in a call park?
  - id: GetCallParkSettings
    intent: Get call park settings for a location
    question: What call park settings are configured for my location?
  phrasing_ops: 14
  slug: webex-features-call-park-api
- description: 'The Features: Call Pickup API from Webex — 3 operation(s) for features: call pickup.'
  name: 'Webex Features:  Call Pickup API'
  phrasing_intents:
  - id: ReadTheListOfCallPickups
    intent: List call pickup groups
    question: Which call pickup groups are configured for my location?
  - id: CreateACallPickup
    intent: Create a call pickup group
    question: How do I let agents answer ringing lines in a pickup group?
  - id: DeleteACallPickup
    intent: Delete a call pickup group
    question: How do I remove a call pickup group?
  - id: GetDetailsForACallPickup
    intent: Get a call pickup group
    question: What agents are in a particular call pickup group?
  - id: UpdateACallPickup
    intent: Update a call pickup group
    question: Can I rename an existing call pickup group?
  - id: GetAvailableAgentsFromCallPickups
    intent: List agents available to answer pickup calls
    question: Which agents can answer calls in a pickup group?
  phrasing_ops: 6
  slug: webex-features-call-pickup-api
- description: 'The Features: Call Queue API from Webex — 24 operation(s) for features: call queue.'
  name: 'Webex Features:  Call Queue API'
  phrasing_intents:
  - id: listCallQueues
    intent: List call queues in an organization
    question: Which call queues are set up in my organization?
  - id: getCallQueueSettings
    intent: Get organization call queue settings
    question: What tone notifications do call queues use for barge in and silent monitoring?
  - id: updateCallQueueSettings
    intent: Update organization call queue settings
    question: Can I change the organization-wide call queue settings?
  - id: createCallQueue
    intent: Create a call queue
    question: How do I set up a new call queue for my location?
  - id: deleteCallQueue
    intent: Delete a call queue
    question: How do I remove a call queue I no longer need?
  - id: getCallQueueWithCustomerAssist
    intent: Get a call queue's details
    question: What are the settings of a specific call queue?
  - id: updateCallQueue
    intent: Update a call queue
    question: How do I change the agents on an existing call queue?
  - id: listCallQueueAnnouncementFiles
    intent: List announcement files for a call queue
    question: Which announcement files are attached to a call queue?
  phrasing_ops: 50
  slug: webex-features-call-queue-api
- description: 'The Features: Call Recording API from Webex — 14 operation(s) for features: call recording.'
  name: 'Webex Features: Call Recording API'
  phrasing_intents:
  - id: getCallRecordingSettings
    intent: Get the organization's call recording settings
    question: Is call recording enabled for my organization?
  - id: updateCallRecordingSettings
    intent: Turn call recording on or off for the org
    question: How do I enable call recording for my Webex Contact Center organization?
  - id: getCallRecordingTermsOfServiceSettings
    intent: Get call recording terms of service for a vendor
    question: What terms of service does a specific call recording vendor require?
  - id: updateCallRecordingTermsOfServiceSettings
    intent: Set call recording terms of service for a vendor
    question: How do I require agents to accept the call recording terms of service for a vendor?
  - id: getDetailsForTheOrganizationComplianceAnnouncementSetting
    intent: Get the org call recording compliance announcement
    question: Is the compliance announcement played to PSTN callers when call recording is on?
  - id: updateTheOrganizationComplianceAnnouncement
    intent: Update the org compliance announcement
    question: Can I change the compliance announcement played before calls start recording?
  - id: getDetailsOfCallRecordingComplianceAnnouncementForTheLocation
    intent: Get a location's call recording compliance announcement
    question: What compliance announcement settings does a specific location have?
  - id: updateCallRecordingComplianceAnnouncementForTheLocation
    intent: Update a location's call recording compliance announcement
    question: How do I change the compliance announcement for one location?
  phrasing_ops: 22
  slug: webex-features-call-recording-api
- description: 'The Features: Customer Assist API from Webex — 7 operation(s) for features: customer assist.'
  name: 'Webex Features: Customer Assist API'
  phrasing_intents:
  - id: ListWrapUpReasons
    intent: List wrap-up reasons for calls
    question: What wrap-up reasons are configured for my call queues?
  - id: CreateWrapUpReason
    intent: Create a wrap-up reason
    question: How do I add a new wrap-up reason for agents to select after calls?
  - id: ReadWrapUpReason
    intent: Get a wrap-up reason by ID
    question: How do I look up one wrap-up reason by its ID?
  - id: UpdateWrapUpReason
    intent: Update a wrap-up reason
    question: How do I rename an existing wrap-up reason?
  - id: DeleteWrapUpReason
    intent: Delete a wrap-up reason
    question: How do I remove a wrap-up reason no agent uses anymore?
  - id: ValidateWrapUpReason
    intent: Check a wrap-up reason name is valid
    question: Is a wrap-up reason name already taken before I create it?
  - id: ReadAvailableQueues
    intent: List queues a wrap-up reason can be assigned to
    question: Which queues can I assign a wrap-up reason to?
  - id: ReadWrapUpReasonSettings
    intent: Get a queue's wrap-up settings
    question: What wrap-up reason is set for a queue at a location?
  phrasing_ops: 13
  slug: webex-features-customer-assist-api
- description: 'The Features: Hot Desking Sign-in via Voice Portal API from Webex — 2 operation(s) for features: hot desking sign-in via voice portal.'
  name: 'Webex Features: Hot Desking Sign-in via Voice Portal API'
  phrasing_intents:
  - id: VoicePortalHotDeskingSignInDetailsForALocation
    intent: Get hot desking sign-in settings for a location
    question: Is hot desking sign-in enabled for a location?
  - id: UpdateVoicePortalHotDeskingSignInDetailsForALocation
    intent: Enable or disable hot desking sign-in for a location
    question: How do I turn on Voice Portal hot desking for a location?
  - id: VoicePortalHotDeskingSignInDetailsForAUser
    intent: Get hot desking sign-in settings for a user
    question: Can I see a user's Voice Portal hot desking settings?
  - id: UpdateVoicePortalHotDeskingSignInDetailsForAUser
    intent: Enable or disable hot desking sign-in for a user
    question: How do I give a user Voice Portal hot desking access?
  phrasing_ops: 4
  slug: webex-features-hot-desking-sign-in-via-voice-portal-api
- description: 'The Features: Hunt Group API from Webex — 10 operation(s) for features: hunt group.'
  name: 'Webex Features:  Hunt Group API'
  phrasing_intents:
  - id: listHuntGroups
    intent: List hunt groups
    question: Which hunt groups exist for my organization?
  - id: createHuntGroup
    intent: Create a hunt group
    question: How do I set up a hunt group that routes calls to several agents?
  - id: deleteHuntGroup
    intent: Delete a hunt group
    question: How do I remove a hunt group from a location?
  - id: getHuntGroup
    intent: Get a hunt group's details
    question: What agents and call policies does a specific hunt group have?
  - id: updateHuntGroup
    intent: Update a hunt group
    question: How do I change the agents or call policies on an existing hunt group?
  - id: getHuntGroupCallForwardingSettings
    intent: Get a hunt group's call forwarding rules
    question: Which call forwarding rules apply to a hunt group?
  - id: updateHuntGroupCallForwardingSettings
    intent: Change a hunt group's call forwarding
    question: How do I forward all calls to a hunt group automatically?
  - id: createHuntGroupSelectiveCallForwardingRule
    intent: Create a selective call forwarding rule for a hunt group
    question: How do I forward calls from certain callers to a different number?
  phrasing_ops: 15
  slug: webex-features-hunt-group-api
- description: 'The Features: Operating Modes API from Webex — 7 operation(s) for features: operating modes.'
  name: 'Webex Features: Operating Modes API'
  phrasing_intents:
  - id: ReadTheListOfOperatingModes
    intent: List operating modes at a location
    question: Which call routing operating modes are defined at my location?
  - id: GetDetailsForAnOperatingMode
    intent: Get an operating mode
    question: What hours and holidays does a particular operating mode use?
  - id: ModifyAnOperatingMode
    intent: Change an operating mode's hours or holidays
    question: Can I change the business hours or holidays on an operating mode?
  - id: DeleteAnOperatingMode
    intent: Delete an operating mode
    question: Can I delete an operating mode I no longer use?
  - id: CreateAnOperatingMode
    intent: Create an operating mode
    question: How do I create a new operating mode for business hours?
  - id: GetDetailsForAnOperatingModeHoliday
    intent: Get a holiday on an operating mode
    question: When is a specific holiday on an operating mode?
  - id: ModifyAnOperatingModeHoliday
    intent: Change a holiday on an operating mode
    question: Can I extend the end date of a holiday on an operating mode?
  - id: DeleteAnOperatingModeHoliday
    intent: Delete a holiday from an operating mode
    question: Can I remove a holiday from an operating mode?
  phrasing_ops: 11
  slug: webex-features-operating-modes-api
- description: 'The Features: Paging Group API from Webex — 4 operation(s) for features: paging group.'
  name: 'Webex Features:  Paging Group API'
  phrasing_intents:
  - id: ReadTheListOfPagingGroups
    intent: List paging groups
    question: How do I find out which paging groups exist for an organization?
  - id: CreateANewPagingGroup
    intent: Create a paging group
    question: How do I set up a paging group for a location?
  - id: DeleteAPagingGroup
    intent: Delete a paging group
    question: How do I remove a paging group?
  - id: GetDetailsForAPagingGroup
    intent: Get a paging group's details
    question: What targets and originators does a paging group have?
  - id: UpdateAPagingGroup
    intent: Update a paging group
    question: How do I change the targets on an existing paging group?
  - id: GetPagingGroupPrimaryAvailablePhoneNumbers
    intent: List available paging group numbers
    question: Which phone numbers can I assign to a new paging group?
  phrasing_ops: 6
  slug: webex-features-paging-group-api
- description: 'The Features: Single Number Reach API from Webex — 4 operation(s) for features: single number reach.'
  name: 'Webex Features: Single Number Reach API'
  phrasing_intents:
  - id: GetSingleNumberReachPrimaryAvailablePhoneNumbers
    intent: List numbers available for single number reach
    question: Which PSTN numbers can I assign as a single number reach primary number?
  - id: CreateSingleNumberReachForAPerson
    intent: Set up single number reach for a person
    question: How do I make a person's personal phone ring for work calls?
  - id: GetSingleNumberReachSettingsForAPerson
    intent: Get a person's single number reach settings
    question: Which numbers ring for a user's single number reach?
  - id: UpdateSingleNumberReachSettingsForAPerson
    intent: Update a person's single number reach settings
    question: Can I change the alerting of a user's single number reach numbers?
  - id: UpdateSingleNumberReachSettingsForANumber
    intent: Update a single number reach number
    question: Can I change the phone number or name of a single number reach number?
  - id: DeleteASingleNumberReachNumber
    intent: Delete a single number reach number
    question: How do I remove a phone number from a user's single number reach?
  phrasing_ops: 6
  slug: webex-features-single-number-reach-api
- description: 'The Features: Virtual Extensions API from Webex — 8 operation(s) for features: virtual extensions.'
  name: 'Webex Features: Virtual Extensions API'
  phrasing_intents:
  - id: CreateAVirtualExtension
    intent: Create a virtual extension
    question: How do I set up a virtual extension so remote workers can be reached by extension?
  - id: ReadTheListOfVirtualExtensions
    intent: List virtual extensions
    question: Which virtual extensions are set up for my Webex Calling organization?
  - id: GetAVirtualExtension
    intent: Get a virtual extension
    question: What phone number and display name does a given virtual extension have?
  - id: UpdateAVirtualExtension
    intent: Update a virtual extension
    question: How do I change the phone number behind an existing virtual extension?
  - id: DeleteAVirtualExtension
    intent: Delete a virtual extension
    question: How do I stop a virtual extension from routing calls?
  - id: GetVirtualExtensionSettings
    intent: Get virtual extension mode
    question: Which virtual extension mode is my organization using?
  - id: ModifyVirtualExtensionSettings
    intent: Change virtual extension mode
    question: How do I switch virtual extensions to enhanced mode?
  - id: ValidateAnExternalPhoneNumber
    intent: Validate an external phone number
    question: Can I check that a phone number is valid and unused before making it a virtual extension?
  phrasing_ops: 15
  slug: webex-features-virtual-extensions-api
- description: The Flow API from Webex — 4 operation(s) for flow.
  name: Webex Flow API
  phrasing_intents:
  - id: findFlowsUsingGET
    intent: List flows and subflows in a project
    question: Which flows and subflows are in my contact center project?
  - id: publishFlowVersionUsingPOST
    intent: Publish a flow or subflow
    question: How do I publish a flow so it can be used in contact center flows?
  phrasing_ops: 2
  slug: webex-flow-api
- description: The Generated Summaries API from Webex — 2 operation(s) for generated summaries.
  name: Webex Generated Summaries API
  phrasing_intents:
  - id: getConfigGeneratedSummaries
    intent: Get a generated summaries config (deprecated)
    question: How do I read the generated summaries settings for an organization?
  - id: updateConfigGeneratedSummaries
    intent: Update generated summaries config (deprecated)
    question: How do I turn call drop summaries on for generated summaries?
  - id: getAllConfigWithMetaDataGeneratedSummaries
    intent: List generated summaries configs
    question: Which organizations have generated summaries configured?
  phrasing_ops: 3
  slug: webex-generated-summaries-api
- description: The Global Variables API from Webex — 8 operation(s) for global variables.
  name: Webex Global Variables API
  phrasing_intents:
  - id: createConfig_21
    intent: Create a global variable
    question: How do I create a reusable global variable for contact center scripts?
  - id: saveAllConfig_18
    intent: Bulk save global variables
    question: How do I save many global variables in one request?
  - id: bulkExport_18
    intent: Export all global variables
    question: How do I export every global variable in an organization?
  - id: purgeInactiveConfig_9
    intent: Purge inactive global variables
    question: How do I clean up global variables that have been inactive for a while?
  - id: getReportableCountConfig
    intent: Count reportable global variables
    question: How many global variables are reportable in my organization?
  - id: getConfig_22
    intent: Get a global variable
    question: How do I look up one global variable by ID?
  - id: updateConfig_22
    intent: Update a global variable
    question: How do I change the default value of an existing global variable?
  - id: deleteConfig_20
    intent: Delete a global variable
    question: How do I delete a global variable I no longer use?
  phrasing_ops: 10
  slug: webex-global-variables-api
- description: The Groups API from Webex — 3 operation(s) for groups.
  name: Webex Groups API
  phrasing_intents:
  - id: CreateAGroup
    intent: Create a group
    question: How do I create a new group for my organization?
  - id: ListAndSearchGroups
    intent: List and search groups
    question: How do I find a group by its display name?
  - id: UpdateAGroup
    intent: Update a group's details
    question: How do I rename an existing group?
  - id: GetGroupDetails
    intent: Get a group's details
    question: What are the details of a specific group?
  - id: DeleteAGroup
    intent: Delete a group
    question: How do I remove a group from my organization?
  - id: GetGroupMembers
    intent: List a group's members
    question: Who are the members of a particular group?
  phrasing_ops: 6
  slug: webex-groups-api
- description: The Guest Management API from Webex — 2 operation(s) for guest management.
  name: Webex Guest Management API
  phrasing_intents:
  - id: CreateAGuest
    intent: Create a guest access token
    question: How do I issue a guest access token for a contractor?
  - id: GetGuestCount
    intent: Count guest users
    question: How many guest users are in my organization?
  phrasing_ops: 2
  slug: webex-guest-management-api
- description: The Historical Analytics APIs API from Webex — 3 operation(s) for historical analytics apis.
  name: Webex Historical Analytics APIs API
  phrasing_intents:
  - id: HistoricalDataRelatedToMessaging
    intent: Get daily messaging metrics
    question: How many messages were sent each day in my organization?
  - id: HistoricalDataRelatedToRoomDevices
    intent: Get daily room device metrics
    question: How are my room devices performing each day?
  - id: HistoricalDataRelatedToMeetings
    intent: Get meeting metrics for a site
    question: What are the meeting metrics for my Webex site?
  phrasing_ops: 3
  slug: webex-historical-analytics-apis-api
- description: The Holiday List API from Webex — 5 operation(s) for holiday list.
  name: Webex Holiday List API
  phrasing_intents:
  - id: getAllConfigHolidayList
    intent: List holiday lists in an org (legacy)
    question: Which holiday lists exist in my contact center organization?
  - id: createConfigHolidayList
    intent: Create a holiday list
    question: How do I add a new holiday list to my contact center?
  - id: saveAllConfigHolidayList
    intent: Bulk save holiday lists
    question: Can I create, update or delete several holiday lists in one request?
  - id: getConfigHolidayList
    intent: Get a holiday list
    question: What holidays are in a specific holiday list?
  - id: updateConfigHolidayList
    intent: Update a holiday list
    question: How do I change the holidays in an existing holiday list?
  - id: deleteConfigHolidayList
    intent: Delete a holiday list
    question: How do I remove a holiday list from my contact center?
  - id: getIncomingReferencesHolidayList
    intent: Find entities that reference a holiday list
    question: Which objects in my contact center reference a given holiday list?
  - id: getAllConfigWithMetaDataHolidayList
    intent: List holiday lists with metadata
    question: Can I search holiday lists by name and sort them?
  phrasing_ops: 8
  slug: webex-holiday-list-api
- description: The Hybrid Clusters API from Webex — 2 operation(s) for hybrid clusters.
  name: Webex Hybrid Clusters API
  phrasing_intents:
  - id: ListHybridClusters
    intent: List hybrid clusters
    question: Which hybrid clusters are set up in my organization?
  - id: GetHybridClusterDetails
    intent: Get details of a hybrid cluster
    question: What are the details of a specific hybrid cluster?
  phrasing_ops: 2
  slug: webex-hybrid-clusters-api
- description: The Hybrid Connectors API from Webex — 2 operation(s) for hybrid connectors.
  name: Webex Hybrid Connectors API
  phrasing_intents:
  - id: ListHybridConnectors
    intent: List hybrid connectors
    question: Which hybrid connectors are registered in my organization?
  - id: GetHybridConnectorDetails
    intent: Get a hybrid connector's details
    question: What are the details of a specific hybrid connector?
  phrasing_ops: 2
  slug: webex-hybrid-connectors-api
- description: The Identity Organization API from Webex — 2 operation(s) for identity organization.
  name: Webex Identity Organization API
  phrasing_intents:
  - id: GetAnOrganization
    intent: Get an organization's details
    question: What are the details of a Webex organization?
  - id: UpdateAnOrganization
    intent: Rename an organization
    question: How do I rename an organization?
  - id: UpdateOrganizationAuthenticationConfigurationSettings
    intent: Change an organization's login settings
    question: How do I turn on multi-factor authentication for an organization?
  - id: UpdateOrganizationPasswordPolicy
    intent: Update an organization's password policy
    question: How do I require users to include special characters in their passwords?
  - id: GenerateOTP
    intent: Generate a one-time password for a user
    question: How can I give a partner user a one-time password to log in?
  phrasing_ops: 5
  slug: webex-identity-organization-api
- description: The Invitees API from Webex — 3 operation(s) for invitees.
  name: Webex Invitees API
  phrasing_intents:
  - id: ListMeetingInvitees
    intent: List invitees of a meeting
    question: Who has been invited to a scheduled meeting?
  - id: CreateAMeetingInvitee
    intent: Invite one person to a meeting
    question: How do I invite a single person to a Webex meeting?
  - id: CreateMeetingInvitees
    intent: Invite many people to a meeting
    question: Can I bulk invite a list of people to a meeting?
  - id: GetAMeetingInvitee
    intent: Get one meeting invitee
    question: What are the details of a single meeting invitee?
  - id: UpdateAMeetingInvitee
    intent: Update a meeting invitee
    question: How do I change the email or display name of an invitee?
  - id: DeleteAMeetingInvitee
    intent: Remove a meeting invitee
    question: How do I remove someone from a meeting?
  phrasing_ops: 6
  slug: webex-invitees-api
- description: The Journey - Customer Identification API API from Webex — 7 operation(s) for journey - customer identification api.
  name: Webex Journey - Customer Identification API
  phrasing_intents:
  - id: deletePersonbyId
    intent: Delete a person record
    question: How do I remove a person record from Journey Data Services?
  - id: addRemoveAliases
    intent: Add, remove or replace a person's identities
    question: How do I add an email or phone to an existing person?
  - id: addIdentitiesToPerson
    intent: Add identities to a person
    question: How do I add a phone number to an existing person?
  - id: removeIdentitiesFromPerson
    intent: Remove identities from a person
    question: How do I remove a phone number from a person?
  - id: getPersonDetails
    intent: Get a person's details
    question: How do I look up a person's details by person ID?
  - id: createPerson
    intent: Create a person record in Journey Data Service
    question: How do I create a person record in Journey Data Service for contact center customer identification?
  - id: mergeAliases
    intent: Merge identities into a primary person
    question: How do I merge several identities into one primary person?
  - id: mergeIdentities
    intent: Create or merge aliases into a person
    question: How do I consolidate multiple customer identifiers into one profile?
  phrasing_ops: 9
  slug: webex-journey-customer-identification-api-api
- description: The Journey - Data Ingestion API API from Webex — 1 operation(s) for journey - data ingestion api.
  name: Webex Journey - Data Ingestion API
  phrasing_intents:
  - id: journeyEventPosting
    intent: Post a journey event
    question: How do I record an interaction event across touch points?
  phrasing_ops: 1
  slug: webex-journey-data-ingestion-api-api
- description: The Journey - Profile Creation & Insights API API from Webex — 11 operation(s) for journey - profile creation & insights api.
  name: Webex Journey - Profile Creation & Insights API
  phrasing_intents:
  - id: getTemplatebyId
    intent: Get a profile view template by ID
    question: How do I fetch a profile view template's attributes by its template ID?
  - id: updateProfileViewTemplate
    intent: Update a profile view template
    question: Can I rename a profile view template or change its attributes?
  - id: deleteTemplatebyId
    intent: Delete a profile view template
    question: How do I delete a profile view template?
  - id: getAllTemplates
    intent: List profile view templates in a workspace
    question: Which profile view templates exist in my workspace?
  - id: createTemplate
    intent: Create a profile view template
    question: How do I create a new profile view template?
  - id: getTemplatebyName
    intent: Get a profile view template by name
    question: Can I look up a JDS profile view template by its name?
  - id: getProgressiveProfileViewByTemplateName
    intent: Get a person's progressive profile view by template name
    question: How do I see a contact's progressive profile view using the template name?
  - id: getProgressiveProfileView
    intent: Get historic profile views for a person
    question: How do I see a contact's full profile history over time?
  phrasing_ops: 14
  slug: webex-journey-profile-creation-insights-api-api
- description: The Journey - Subscription API API from Webex — 1 operation(s) for journey - subscription api.
  name: Webex Journey - Subscription API
  phrasing_intents:
  - id: getWXCCSubscription
    intent: Get a workspace's contact center subscription
    question: Is my workspace subscribed to Webex Contact Center?
  - id: createWXCCSubscription
    intent: Subscribe a workspace to Webex Contact Center
    question: How do I turn on contact center for a workspace?
  - id: deleteWXCCSubscription
    intent: Unsubscribe a workspace from Webex Contact Center
    question: How do I remove contact center from a workspace?
  phrasing_ops: 3
  slug: webex-journey-subscription-api-api
- description: The Journey - Trigger Actions API API from Webex — 4 operation(s) for journey - trigger actions api.
  name: Webex Journey - Trigger Actions API
  phrasing_intents:
  - id: getAllJourneyActions
    intent: List all journey actions in a workspace
    question: What journey actions are configured in my workspace?
  - id: getAllJourneyActionsForATemplate
    intent: List journey actions for a template
    question: Which journey actions belong to a template?
  - id: createJourneyActionConfiguration
    intent: Create a journey action
    question: How do I add a new journey action to a template?
  - id: getJourneyActionDetailsByName
    intent: Get a journey action by name
    question: How do I look up a journey action by its name?
  - id: getJourneyActionDetailsById
    intent: Get a journey action by its action ID
    question: What are the details of a journey action when I already know its action ID?
  - id: updateJourneyActionConfiguration
    intent: Update a journey action
    question: How do I change the rules of an existing journey action?
  - id: deleteJourneyActionById
    intent: Delete a journey action
    question: How do I remove a journey action from a template?
  phrasing_ops: 7
  slug: webex-journey-trigger-actions-api-api
- description: The Journey - Workspace management API API from Webex — 2 operation(s) for journey - workspace management api.
  name: Webex Journey - Workspace management API
  phrasing_intents:
  - id: getWorkspaceById
    intent: Get a workspace
    question: What are the details of a contact center workspace?
  - id: updateWorkspaceById
    intent: Rename a workspace
    question: How do I rename a contact center workspace?
  - id: deleteWorkspaceById
    intent: Delete a workspace
    question: How do I delete a contact center workspace?
  - id: getAllWorkspaces
    intent: List all workspaces
    question: Which workspaces exist in my organization?
  - id: createWorkspace
    intent: Create a workspace
    question: How do I create a new contact center workspace?
  phrasing_ops: 5
  slug: webex-journey-workspace-management-api-api
- description: The Licenses API from Webex — 3 operation(s) for licenses.
  name: Webex Licenses API
  phrasing_intents:
  - id: List_Licenses
    intent: List licenses in an organization
    question: Which licenses are available in my organization?
  - id: Get_License_Details
    intent: Get details of one license
    question: What are the details of a specific license?
  - id: Assign_Licenses_to_Users
    intent: Assign licenses to users
    question: How do I give a license to an existing user?
  phrasing_ops: 3
  slug: webex-licenses-api
- description: The Live Monitoring API from Webex — 1 operation(s) for live monitoring.
  name: Webex Live Monitoring API
  phrasing_intents:
  - id: getLiveMeetingMetricsByCountry
    intent: Get live meeting metrics by country
    question: How many live meetings are happening in each country right now?
  phrasing_ops: 1
  slug: webex-live-monitoring-api
- description: The Location Call Settings API from Webex — 28 operation(s) for location call settings.
  name: Webex Location Call Settings API
  phrasing_intents:
  - id: ReadTheListOfDialPatterns
    intent: List dial patterns for a dial plan
    question: Which dial patterns route calls to our on-premises PBX?
  - id: ListLocationsWebexCallingDetails
    intent: List locations with Webex Calling details
    question: Which locations in my organization have Webex Calling enabled?
  - id: EnableALocationForWebexCalling
    intent: Enable a location for Webex Calling
    question: How do I add a new location to Webex Calling?
  - id: GetLocationWebexCallingDetails
    intent: Get Webex Calling details for a location
    question: What calling settings does a specific location have?
  - id: UpdateLocationWebexCallingDetails
    intent: Update a location's Webex Calling settings
    question: How do I change the calling line ID or emergency callback number for a location?
  - id: GetAListOfUpdateRoutingPrefixJobs
    intent: List routing prefix update jobs
    question: Which routing prefix update jobs are running in my organization?
  - id: GetTheJobStatusOfUpdateRoutingPrefixJob
    intent: Check a routing prefix update job
    question: Has my routing prefix update job finished?
  - id: GetJobErrorsForUpdateRoutingPrefixJob
    intent: Get errors from a routing prefix job
    question: Which numbers failed when I updated the routing prefix?
  phrasing_ops: 38
  slug: webex-location-call-settings-api
- description: 'The Location Call Settings: Call Handling API from Webex — 8 operation(s) for location call settings: call handling.'
  name: 'Webex Location Call Settings: Call Handling API'
  phrasing_intents:
  - id: GenerateExamplePasswordForLocation
    intent: Generate a SIP password example for a location
    question: Can I get a sample SIP password for a location's trunk settings?
  - id: ReadTheInternalDialingConfigurationForALocation
    intent: Read a location's internal dialing settings
    question: How do I check whether unknown extensions are routed to the PBX at a location?
  - id: ModifyTheInternalDialingConfigurationForALocation
    intent: Change a location's internal dialing settings
    question: Can I route unknown extensions to the PBX trunk at a location?
  - id: GetLocationIntercept
    intent: Get a location's call intercept settings
    question: Is call intercept enabled for a location, and where are calls routed?
  - id: PutLocationIntercept
    intent: Enable or disable a location's call intercept
    question: Can I turn on call intercept for a location so calls go to voicemail?
  - id: GetLocationOutgoingPermission
    intent: Get a location's outgoing call settings
    question: What outgoing call permissions are set for a location?
  - id: UpdateLocationOutgoingPermission
    intent: Update a location's outgoing call settings
    question: Can I change the outgoing call permissions for a location?
  - id: GetOutgoingPermissionAutoTransferNumber
    intent: Get a location's auto transfer numbers
    question: Which numbers do outbound calls transfer to automatically at a location?
  phrasing_ops: 19
  slug: webex-location-call-settings-call-handling-api
- description: 'The Location Call Settings: Schedules API from Webex — 4 operation(s) for location call settings: schedules.'
  name: 'Webex Location Call Settings:  Schedules API'
  phrasing_intents:
  - id: ReadTheListOfSchedules
    intent: List a location's schedules
    question: What business hours and holiday schedules are configured for a location?
  - id: CreateASchedule
    intent: Create a business hours or holiday schedule
    question: How do I set up a business hours schedule for a location?
  - id: GetDetailsForASchedule
    intent: Get a schedule's details
    question: What events make up a business hours or holiday schedule?
  - id: UpdateASchedule
    intent: Rename or change a schedule's events
    question: Can I rename a business hours schedule?
  - id: DeleteASchedule
    intent: Delete a schedule
    question: How do I remove a holiday schedule from a location?
  - id: GetDetailsForAScheduleEvent
    intent: Get a schedule event's details
    question: When does a particular holiday event run?
  - id: UpdateAScheduleEvent
    intent: Change a schedule event
    question: Can I move a holiday event to a different date?
  - id: DeleteAScheduleEvent
    intent: Delete a schedule event
    question: How do I remove a single event from a holiday schedule?
  phrasing_ops: 9
  slug: webex-location-call-settings-schedules-api
- description: 'The Location Call Settings: Voicemail API from Webex — 9 operation(s) for location call settings: voicemail.'
  name: 'Webex Location Call Settings:  Voicemail API'
  phrasing_intents:
  - id: GetLocationVoicemail
    intent: Get a location's voicemail settings
    question: Is voicemail transcription turned on for a location?
  - id: UpdateLocationVoicemail
    intent: Enable voicemail transcription for a location
    question: How do I turn on voicemail transcription for a location?
  - id: GetVoicePortal
    intent: Get a location's voice portal settings
    question: What voice portal settings does a location have?
  - id: UpdateVoicePortal
    intent: Update a location's voice portal settings
    question: How do I change the voice portal passcode for a location?
  - id: GetVoicePortalPasscodeRule
    intent: Get a location's voice portal passcode rules
    question: What complexity requirements must a voice portal passcode meet at a location?
  - id: ListVoicemailGroup
    intent: List voicemail groups
    question: Which shared voicemail and inbound fax boxes exist in the organization?
  - id: GetLocationVoicemailGroup
    intent: Get a location's voicemail group
    question: What are the settings of one voicemail group at a location?
  - id: ModifyLocationVoicemailGroup
    intent: Update a location's voicemail group
    question: How do I change the passcode of a location voicemail group?
  phrasing_ops: 13
  slug: webex-location-call-settings-voicemail-api
- description: The Meeting Polls API from Webex — 3 operation(s) for meeting polls.
  name: Webex Meeting Polls API
  phrasing_intents:
  - id: ListMeetingPolls
    intent: List the polls in a meeting
    question: What polls were run in a meeting?
  - id: GetMeetingPollResults
    intent: Get poll results for a meeting
    question: How did attendees vote in a meeting's polls?
  - id: ListRespondentsOfAQuestion
    intent: List who answered a poll question
    question: Who voted in a particular poll question?
  phrasing_ops: 3
  slug: webex-meeting-polls-api
- description: The Meeting Q and A API from Webex — 2 operation(s) for meeting q and a.
  name: Webex Meeting Q and A API
  phrasing_intents:
  - id: ListMeetingQAndA
    intent: List a meeting's Q&A
    question: What questions and answers were collected in a finished meeting?
  - id: ListAnswersOfAQuestion
    intent: List answers to one meeting question
    question: How was a specific question in a meeting answered?
  phrasing_ops: 2
  slug: webex-meeting-q-and-a-api
- description: The Meetings API from Webex — 30 operation(s) for meetings.
  name: Webex Meetings API
  phrasing_intents:
  - id: adminGetMeetingById
    intent: Get a meeting as an admin
    question: Can an admin see the password of a meeting?
  - id: adminListMeetings
    intent: Find meetings by number or web link
    question: How do I find a meeting by its web link?
  - id: listGroupMeetings
    intent: List a user's meetings
    question: Which meetings does a particular user host?
  - id: patchGroupMeeting
    intent: Update a meeting's details
    question: How do I change a meeting's password?
  - id: updateGroupMeetingControl
    intent: Start, stop or pause a meeting's recording
    question: How do I start recording a meeting?
  - id: createMeeting
    intent: Schedule a meeting
    question: How do I schedule a meeting for a room?
  - id: listMeetings
    intent: List meetings
    question: Which meetings are scheduled for a given room?
  - id: getMeetingById
    intent: Get a meeting's details
    question: What are the details of a meeting?
  phrasing_ops: 48
  slug: webex-meetings-api
- description: The Meetings Summary Report API from Webex — 2 operation(s) for meetings summary report.
  name: Webex Meetings Summary Report API
  phrasing_intents:
  - id: ListMeetingUsageReports
    intent: List meeting usage reports for a site
    question: How many meetings were hosted on my Webex site last month?
  - id: ListMeetingAttendeeReports
    intent: List meeting attendee reports
    question: Who attended a particular meeting hosted on my site?
  phrasing_ops: 2
  slug: webex-meetings-summary-report-api
- description: The Memberships API from Webex — 2 operation(s) for memberships.
  name: Webex Memberships API
  phrasing_intents:
  - id: ListMemberships
    intent: List who belongs to a room
    question: Who are the members of a room?
  - id: CreateAMembership
    intent: Add someone to a room
    question: How do I add a person to a room by email?
  - id: GetMembershipDetails
    intent: Get a room membership
    question: What role does a specific person have in a room?
  - id: UpdateAMembership
    intent: Change a room membership
    question: How do I make someone a room moderator?
  - id: DeleteAMembership
    intent: Remove someone from a room
    question: How do I remove a person from a room?
  phrasing_ops: 5
  slug: webex-memberships-api
- description: The Mode Management API from Webex — 9 operation(s) for mode management.
  name: Webex Mode Management API
  phrasing_intents:
  - id: getModeManagementFeatures
    intent: List mode management features I manage
    question: Which Auto Attendants, Call Queues and Hunt Groups am I a mode manager for?
  - id: getCommonModes
    intent: Find common operating modes across features
    question: Which operating modes exist in common across several of my features?
  - id: switchModeMultipleFeatures
    intent: Switch several features to the same mode
    question: How do I switch all my Auto Attendants and Call Queues to Holiday mode at once?
  - id: getModeManagementFeature
    intent: Get the current mode of a feature
    question: What operating mode is my Auto Attendant in right now?
  - id: getNormalOperationMode
    intent: Get a feature's scheduled operating mode
    question: What operating mode should my feature be in according to its schedule?
  - id: getOperatingMode
    intent: Get details of an operating mode
    question: What does a specific operating mode on a feature do?
  - id: switchToNormalOperation
    intent: Return a feature to its scheduled mode
    question: How do I undo a manual mode change and go back to the schedule?
  - id: switchModeForFeature
    intent: Switch a single feature to a mode
    question: How do I temporarily put one Auto Attendant into After-Hours mode?
  phrasing_ops: 9
  slug: webex-mode-management-api
- description: The Multimedia Profile API from Webex — 7 operation(s) for multimedia profile.
  name: Webex Multimedia Profile API
  phrasing_intents:
  - id: getAllConfig_6
    intent: List multimedia profiles (legacy)
    question: What multimedia profiles are configured in my contact center?
  - id: createConfig_11
    intent: Create a multimedia profile
    question: How do I cap how many chat, email and social contacts an agent can handle?
  - id: saveAllConfig_10
    intent: Create, update or delete multimedia profiles in bulk
    question: Can I bulk create or update several multimedia profiles at once?
  - id: bulkExport_10
    intent: Export all multimedia profiles
    question: How do I export every multimedia profile in my organization?
  - id: purgeInactiveConfig_5
    intent: Purge inactive multimedia profiles
    question: How do I clean up multimedia profiles older than the retention interval?
  - id: getConfig_12
    intent: Get a multimedia profile
    question: What chat, email and social limits does a specific multimedia profile have?
  - id: updateConfig_12
    intent: Update a multimedia profile
    question: How do I change the chat and email limits on an existing multimedia profile?
  - id: deleteConfig_11
    intent: Delete a multimedia profile
    question: How do I delete a multimedia profile I no longer use?
  phrasing_ops: 10
  slug: webex-multimedia-profile-api
- description: The Notification API from Webex — 1 operation(s) for notification.
  name: Webex Notification API
  phrasing_intents:
  - id: subscribeNotificationRoute
    intent: Subscribe to contact center notifications
    question: How do I register for a WebSocket session to receive contact center notifications?
  phrasing_ops: 1
  slug: webex-notification-api
- description: The Numbers API from Webex — 8 operation(s) for numbers.
  name: Webex Numbers API
  phrasing_intents:
  - id: AddPhoneNumbersToALocation
    intent: Add phone numbers to a location
    question: How do I add new DID or toll-free numbers to a location?
  - id: ManageNumberStateInALocation
    intent: Activate or deactivate phone numbers in a location
    question: How do I deactivate several phone numbers in a location at once?
  - id: RemovePhoneNumbersFromALocation
    intent: Remove phone numbers from a location
    question: How do I remove phone numbers from a location?
  - id: ValidatePhoneNumbers
    intent: Check phone number availability
    question: Are these phone numbers still available to add to a location?
  - id: GetPhoneNumbersForAnOrganizationWithGivenCriteria
    intent: List an organization's phone numbers
    question: Which phone numbers in my organization are assigned to a location?
  - id: ListManageNumbersJobs
    intent: List pending number move jobs
    question: Which number move jobs are still running in my organization?
  - id: InitiateNumberJobs
    intent: Move numbers between locations or change usage type
    question: How do I move unassigned numbers from one location to another?
  - id: GetManageNumbersJobStatus
    intent: Check a number move job's status
    question: Has my number move job finished?
  phrasing_ops: 11
  slug: webex-numbers-api
- description: The Organization Contacts API from Webex — 5 operation(s) for organization contacts.
  name: Webex Organization Contacts API
  phrasing_intents:
  - id: CreateAContact
    intent: Create an organization contact
    question: How do I add a new person to my organization's contact directory?
  - id: GetAContact
    intent: Get an organization contact
    question: What details are stored for a specific organization contact?
  - id: UpdateAContact
    intent: Update an organization contact
    question: How do I change a contact's phone number or email in the directory?
  - id: DeleteAContact
    intent: Delete an organization contact
    question: How do I remove someone from my organization's contact directory?
  - id: ListContacts
    intent: List organization contacts
    question: Which contacts are in my organization?
  - id: BulkCreateOrUpdateContacts
    intent: Create or update contacts in bulk
    question: Can I add many contacts to the directory at once?
  - id: BulkDeleteContacts
    intent: Delete contacts in bulk
    question: How do I remove several contacts from the directory at once?
  phrasing_ops: 7
  slug: webex-organization-contacts-api
- description: The Organizations API from Webex — 2 operation(s) for organizations.
  name: Webex Organizations API
  phrasing_intents:
  - id: ListOrganizations
    intent: List my organizations
    question: Which Webex organizations can my account see?
  - id: GetOrganizationDetails
    intent: Get an organization's details
    question: What are the details of a specific organization?
  - id: DeleteOrganization
    intent: Delete an organization
    question: How do I delete an organization?
  phrasing_ops: 3
  slug: webex-organizations-api
- description: The Outdial ANI API from Webex — 11 operation(s) for outdial ani.
  name: Webex Outdial ANI API
  phrasing_intents:
  - id: getAllConfigOutdialANI
    intent: List outdial ANIs (legacy)
    question: How do I list the outdial ANIs in an organization with the older outdial-ani path?
  - id: createConfigOutdialANI
    intent: Create an outdial ANI
    question: How do I add a new outdial ANI to an organization?
  - id: saveAllConfigOutdialANI
    intent: Bulk create, update or delete outdial ANIs
    question: How do I create or update many outdial ANIs in one request?
  - id: getAllConfigWithMetaDataOutDialANIEntry2
    intent: List outdial ANI entries (legacy)
    question: How do I list the entries of an outdial ANI with the older outdial-ani path?
  - id: getConfigOutdialANI
    intent: Get an outdial ANI
    question: How do I look up one outdial ANI by ID?
  - id: updateConfigOutdialANI
    intent: Update an outdial ANI
    question: How do I change the ANI entries on an existing outdial ANI?
  - id: deleteConfigOutdialANI
    intent: Delete an outdial ANI
    question: How do I remove an outdial ANI from an organization?
  - id: getIncomingReferencesOutdialANI
    intent: Find what references an outdial ANI
    question: Which other objects in my contact center reference a given outdial ANI?
  phrasing_ops: 16
  slug: webex-outdial-ani-api
- description: The Overrides API from Webex — 5 operation(s) for overrides.
  name: Webex Overrides API
  phrasing_intents:
  - id: getAllConfig_4
    intent: List overrides in an org (legacy)
    question: How do I list overrides in an organization with the older overrides endpoint?
  - id: createConfig_6
    intent: Create an overrides profile
    question: How do I set work hours overrides for a contact center?
  - id: saveAllConfig_5
    intent: Bulk save overrides
    question: Can I create, update or delete overrides in one bulk request?
  - id: getConfig_6
    intent: Get an overrides profile
    question: How do I read one overrides profile by ID?
  - id: updateConfig_6
    intent: Update an overrides profile
    question: How do I change the work hours overrides on an existing profile?
  - id: deleteConfig_6
    intent: Delete an overrides profile
    question: How do I delete an overrides profile?
  - id: getIncomingReferences_5
    intent: List entities referencing an overrides profile
    question: Which entities reference a particular overrides profile?
  - id: getAllConfigWithMetaData_7
    intent: List overrides with metadata (v2)
    question: How do I list overrides with metadata using the v2 endpoint?
  phrasing_ops: 8
  slug: webex-overrides-api
- description: The Participants API from Webex — 6 operation(s) for participants.
  name: Webex Participants API
  phrasing_intents:
  - id: ListMeetingParticipants
    intent: List participants in a meeting
    question: Who joined a Webex meeting and when?
  - id: QueryMeetingParticipantsWithEmail
    intent: Find meeting participants by email
    question: Can I look up who attended a meeting by email?
  - id: GetMeetingParticipantDetails
    intent: Get a participant of a meeting
    question: How do I see a person's details in a scheduled Webex meeting?
  - id: UpdateAParticipant
    intent: Mute, admit or expel a meeting participant
    question: How do I mute a noisy participant in a live meeting?
  - id: AdmitParticipants
    intent: Admit several participants at once
    question: Can I admit a batch of people from the lobby in one call?
  - id: CallOutASIPParticipant
    intent: Call a SIP participant into a meeting
    question: How do I invite a phone participant to a Webex meeting?
  - id: CancelCallingOutASIPParticipant
    intent: Cancel calling a SIP participant
    question: Can I stop a call-out to a SIP participant before they answer?
  phrasing_ops: 7
  slug: webex-participants-api
- description: The Partner Administrators API from Webex — 5 operation(s) for partner administrators.
  name: Webex Partner Administrators API
  phrasing_intents:
  - id: GetAllCustomersManagedByAPartnerAdmin
    intent: List customers a partner admin manages
    question: Which customer organizations does a given partner admin manage?
  - id: GetAllPartnerAdminsAssignedToACustomer
    intent: List partner admins on a customer
    question: Who are the partner admins assigned to a customer organization?
  - id: AssignPartnerAdminToACustomer
    intent: Assign a partner admin to a customer
    question: How do I give a partner admin access to a customer organization?
  - id: UnassignPartnerAdminFromACustomer
    intent: Remove a partner admin from a customer
    question: How do I take a partner admin's access away from a customer?
  - id: RevokeAllPartnerAdminRolesForAGivenPersonID
    intent: Revoke all partner admin roles from a user
    question: How do I revoke a user's partner administrator roles across all customers?
  phrasing_ops: 5
  slug: webex-partner-administrators-api
- description: The Partner Tags API from Webex — 7 operation(s) for partner tags.
  name: Webex Partner Tags API
  phrasing_intents:
  - id: RetrieveAllCustomerTags
    intent: List tags used by customer organizations
    question: Which tags are currently assigned to any customer organization?
  - id: CreateOrReplaceExistingCustomerTagsWithTheProvidedOnes
    intent: Assign tags to a customer organization
    question: How do I tag a customer organization for reporting?
  - id: GetCustomerOrganization'sTags
    intent: Get tags on a customer organization
    question: What tags are assigned to a customer organization?
  - id: FetchAllCustomersForAGivenSetOfTags
    intent: Find customer organizations matching tags
    question: Which customer organizations carry a given tag?
  - id: CreateOrReplaceExistingSubscriptionTagsWithTheProvidedOnes
    intent: Assign tags to a customer subscription
    question: How do I tag a specific subscription of a customer organization?
  - id: SubscriptionListOnAGivenTagNameOrASetOfTags
    intent: List customer subscriptions tagged with a name
    question: Which subscriptions carry a given tag?
  - id: FetchASubscription
    intent: Get a customer subscription with its tags
    question: What are the tags on a specific subscription of a customer organization?
  phrasing_ops: 7
  slug: webex-partner-tags-api
- description: The Preferences API from Webex — 9 operation(s) for preferences.
  name: Webex Preferences API
  phrasing_intents:
  - id: GetMeetingPreferenceDetails
    intent: Get a user's meeting preferences
    question: What meeting preferences are set for a user?
  - id: GetPersonalMeetingRoomOptions
    intent: Get a user's Personal Meeting Room options
    question: What Personal Meeting Room options does a user have?
  - id: UpdatePersonalMeetingRoomOptions
    intent: Update a user's Personal Meeting Room options
    question: How do I change the Personal Meeting Room PIN and auto-lock settings?
  - id: GetAudioOptions
    intent: Get a user's audio options
    question: What audio options are set for a user?
  - id: UpdateAudioOptions
    intent: Update a user's audio options
    question: How do I change a user's default audio type and office phone number?
  - id: GetVideoOptions
    intent: Get a user's video options
    question: What video options are set for a user?
  - id: UpdateVideoOptions
    intent: Update a user's video options
    question: How do I change a user's default video device?
  - id: GetSchedulingOptions
    intent: Get a user's meeting scheduling options
    question: What scheduling options are set for a user?
  phrasing_ops: 14
  slug: webex-preferences-api
- description: The PSTN API from Webex — 6 operation(s) for pstn.
  name: Webex PSTN API
  phrasing_intents:
  - id: RetrievePSTNConnectionOptionsForALocation
    intent: List PSTN connection options for a location
    question: Which PSTN providers can I choose for a location?
  - id: SetupPSTNConnectionForALocation
    intent: Set up or update a location's PSTN connection
    question: How do I change the PSTN provider for a location?
  - id: RetrievePSTNConnectionForALocation
    intent: Get the PSTN connection configured for a location
    question: What PSTN provider is currently configured for a location?
  - id: updateEmergencyAddressForPhoneNumber
    intent: Update a phone number's emergency address
    question: How do I set the emergency address for a phone number?
  - id: emergencyAddressLookup
    intent: Check whether an emergency address is valid
    question: Is this address valid for emergency services?
  - id: getModifiableNumbers
    intent: List numbers eligible for a PSTN action at a location
    question: Which phone numbers at a location can be reassigned or changed?
  - id: performNumbersAction
    intent: Change the usage type of PSTN numbers
    question: How do I change several phone numbers from standard to service or emergency location?
  - id: addEmergencyAddressToLocation
    intent: Add an emergency address to a location
    question: How do I add a new emergency address to a location?
  phrasing_ops: 9
  slug: webex-pstn-api
- description: The Queues API from Webex — 1 operation(s) for queues.
  name: Webex Queues API
  phrasing_intents:
  - id: getDocumentByQueryParam_1
    intent: Get queue statistics for a time range
    question: How many contacts entered and were handled in my queues over the last hour?
  phrasing_ops: 1
  slug: webex-queues-api
- description: The Realtime API from Webex — 1 operation(s) for realtime.
  name: Webex Realtime API
  phrasing_intents:
  - id: subscribeRealtimeRoute
    intent: Subscribe to contact center realtime events
    question: How do I start receiving contact center realtime events over a WebSocket?
  phrasing_ops: 1
  slug: webex-realtime-api
- description: The Report Templates API from Webex — 1 operation(s) for report templates.
  name: Webex Report Templates API
  phrasing_intents:
  - id: ListReportTemplates
    intent: List report templates
    question: Which report templates can I generate for my organization?
  phrasing_ops: 1
  slug: webex-report-templates-api
- description: 'The Reports: Detailed Call History API from Webex — 2 operation(s) for reports: detailed call history.'
  name: 'Webex Reports: Detailed Call History API'
  phrasing_intents:
  - id: getDetailedCallHistory
    intent: Get detailed call history for a time range
    question: How do I pull detailed call history for a specific date range?
  - id: getLiveStreamDetailedCallHistory
    intent: Stream detailed call history as it arrives
    question: Can I get detailed call history as it is inserted into the cloud?
  phrasing_ops: 2
  slug: webex-reports-detailed-call-history-api
- description: The Resource Collection API from Webex — 6 operation(s) for resource collection.
  name: Webex Resource Collection API
  phrasing_intents:
  - id: createResourceCollection
    intent: Create a resource collection
    question: How do I group resources into a collection?
  - id: bulkPatchResourceCollections
    intent: Update several resource collections at once
    question: Can I change properties of many resource collections in one call?
  - id: updateResourceToResourceCollection
    intent: Assign a resource to its default collection
    question: How do I put a resource that has no collection into its default resource collection?
  - id: getResourceCollectionById
    intent: Get a resource collection
    question: What resources are in a particular collection?
  - id: updateResourceCollection
    intent: Update a resource collection
    question: How do I rename or change a resource collection?
  - id: deleteResourceCollection
    intent: Delete a resource collection
    question: How do I delete a resource collection?
  - id: getIncomingReferencesForResourceCollection
    intent: List entities that reference a collection
    question: Which other entities point to a given resource collection?
  - id: getAllResourceCollections
    intent: List resource collections
    question: What resource collections exist in my organization?
  phrasing_ops: 8
  slug: webex-resource-collection-api
- description: The Resource Group Memberships API from Webex — 3 operation(s) for resource group memberships.
  name: Webex Resource Group Memberships API
  phrasing_intents:
  - id: ListResourceGroupMemberships
    intent: List resource group memberships (legacy)
    question: Which users and workspaces are members of resource groups in my organization?
  - id: listResourceGroupMembershipsV2
    intent: List resource group memberships by entity type
    question: Can I filter resource group memberships by user or workspace?
  - id: GetResourceGroupMembershipDetails
    intent: Get a resource group membership
    question: What resource group and license does a membership belong to?
  - id: UpdateAResourceGroupMembership
    intent: Move a resource group membership to another group
    question: Can I change which resource group a membership belongs to?
  phrasing_ops: 4
  slug: webex-resource-group-memberships-api
- description: The Resource Groups API from Webex — 2 operation(s) for resource groups.
  name: Webex Resource Groups API
  phrasing_intents:
  - id: ListResourceGroups
    intent: List resource groups
    question: Which resource groups exist in my organization?
  - id: GetResourceGroupDetails
    intent: Get a resource group's details
    question: What are the details of a resource group?
  phrasing_ops: 2
  slug: webex-resource-groups-api
- description: The Roles API from Webex — 2 operation(s) for roles.
  name: Webex Roles API
  phrasing_intents:
  - id: ListRoles
    intent: List admin roles
    question: Which admin roles can I assign to users?
  - id: GetRoleDetails
    intent: Get a role's details
    question: What permissions does a particular role grant?
  phrasing_ops: 2
  slug: webex-roles-api
- description: The Room Tabs API from Webex — 2 operation(s) for room tabs.
  name: Webex Room Tabs API
  phrasing_intents:
  - id: ListRoomTabs
    intent: List tabs in a room
    question: Which tabs are added to a Webex room?
  - id: CreateARoomTab
    intent: Add a tab to a room
    question: How do I add a new tab to a Webex room?
  - id: GetRoomTabDetails
    intent: Get a room tab's details
    question: What URL and name does a room tab have?
  - id: UpdateARoomTab
    intent: Change a room tab's URL
    question: How do I point an existing room tab at a new URL?
  - id: DeleteARoomTab
    intent: Remove a room tab
    question: How do I remove a tab from a room?
  phrasing_ops: 5
  slug: webex-room-tabs-api
- description: The Rooms API from Webex — 3 operation(s) for rooms.
  name: Webex Rooms API
  phrasing_intents:
  - id: ListRooms
    intent: List rooms I belong to
    question: Which Webex Teams rooms do I belong to?
  - id: CreateARoom
    intent: Create a room
    question: How do I create a new room for a team?
  - id: GetRoomDetails
    intent: Get a room's details
    question: What is the title and description of a room?
  - id: UpdateARoom
    intent: Rename or reclassify a room
    question: How do I rename an existing room?
  - id: DeleteARoom
    intent: Delete a room
    question: How do I delete a room?
  - id: GetRoomMeetingDetails
    intent: Get a room's meeting details
    question: How do I get the SIP address and dial-in numbers for a room's meeting?
  phrasing_ops: 6
  slug: webex-rooms-api
- description: The SCIM 2 Groups API from Webex — 3 operation(s) for scim 2 groups.
  name: Webex SCIM 2 Groups API
  phrasing_intents:
  - id: CreateAGroup
    intent: Create a SCIM group
    question: How do I create a new SCIM group?
  - id: SearchGroups
    intent: Search SCIM groups in an organization
    question: Which SCIM groups exist in my organization?
  - id: GetAGroup
    intent: Get a SCIM group
    question: What are the details of a SCIM group?
  - id: UpdateAGroupWithPUT
    intent: Replace a SCIM group's members
    question: How do I overwrite all members of a SCIM group?
  - id: UpdateAGroupWithPATCH
    intent: Patch a SCIM group's attributes
    question: Can I change only a few attributes of a SCIM group?
  - id: DeleteAGroup
    intent: Delete a SCIM group
    question: How do I remove a SCIM group?
  - id: GetGroupMembers
    intent: List a SCIM group's members
    question: Who are the members of a SCIM group?
  phrasing_ops: 7
  slug: webex-scim-2-groups-api
- description: The SCIM 2 Schemas API from Webex — 3 operation(s) for scim 2 schemas.
  name: Webex SCIM 2 Schemas API
  phrasing_intents:
  - id: GetGroupSchema
    intent: Get the SCIM group schema
    question: What attributes does the SCIM group schema define?
  - id: GetUserSchema
    intent: Get the SCIM user schema
    question: What attributes does the SCIM user schema define?
  - id: GetSchemaUsingGroupSchemaID
    intent: Get a SCIM schema by ID
    question: How do I fetch a specific SCIM schema by its ID?
  phrasing_ops: 3
  slug: webex-scim-2-schemas-api
- description: The SCIM 2 Users API from Webex — 3 operation(s) for scim 2 users.
  name: Webex SCIM 2 Users API
  phrasing_intents:
  - id: CreateAUser
    intent: Create a user in an organization
    question: How do I provision a new user in my organization?
  - id: SearchUsers
    intent: Search users in an organization
    question: How do I find users in my Webex organization by email?
  - id: GetAUser
    intent: Get a user
    question: How do I look up one user's details by ID?
  - id: UpdateAUserWithPUT
    intent: Replace a user's details
    question: How do I overwrite a user's profile with a full update?
  - id: UpdateAUserWithPATCH
    intent: Patch a user's details
    question: How do I change just a user's email address without resending everything?
  - id: DeleteAUser
    intent: Delete a user
    question: How do I remove a user from my organization?
  - id: GetMe
    intent: Get my own user profile
    question: How do I see my own user details with my access token?
  phrasing_ops: 7
  slug: webex-scim-2-users-api
- description: The Search API from Webex — 1 operation(s) for search.
  name: Webex Search API
  phrasing_intents:
  - id: getSearchResults
    intent: Search Webex Contact Center tasks with GraphQL
    question: Can I pull task records for a specific time window from the contact center search API?
  phrasing_ops: 1
  slug: webex-search-api
- description: The Security Audit Events API from Webex — 1 operation(s) for security audit events.
  name: Webex Security Audit Events API
  phrasing_intents:
  - id: ListSecurityAuditEvents
    intent: List security audit events
    question: Who signed in or out of our organization recently?
  phrasing_ops: 1
  slug: webex-security-audit-events-api
- description: The Send Activation Email API from Webex — 3 operation(s) for send activation email.
  name: Webex Send Activation Email API
  phrasing_intents:
  - id: InitiateBulkActivationEmailResendJob
    intent: Resend activation emails to all users
    question: How do I send activation emails to every user in an organization at once?
  - id: GetBulkActivationEmailResendJobStatus
    intent: Check a bulk activation email resend job
    question: Has the activation email resend job finished?
  - id: GetBulkActivationEmailResendJobErrors
    intent: List errors from an activation email resend job
    question: Which users failed to receive their activation email?
  phrasing_ops: 3
  slug: webex-send-activation-email-api
- description: Operations for managing Service App access tokens
  name: Webex Service Apps API
  phrasing_intents:
  - id: createServiceAppAccessToken
    intent: Get a token for a service app
    question: How does a service app get an access token after being authorized?
  phrasing_ops: 1
  slug: webex-service-apps-api
- description: The Session Types API from Webex — 2 operation(s) for session types.
  name: Webex Session Types API
  phrasing_intents:
  - id: ListSiteSessionTypes
    intent: List a site's meeting session types
    question: What session types are available for a Webex site?
  - id: ListUserSessionType
    intent: List a user's meeting session types
    question: Which session types are available to a user?
  - id: UpdateUserSessionTypes
    intent: Assign meeting session types to a user
    question: How do I give a user specific session types?
  phrasing_ops: 3
  slug: webex-session-types-api
- description: The Settings API from Webex — 2 operation(s) for settings.
  name: Webex Settings API
  phrasing_intents:
  - id: GetAnOrganizationSetting
    intent: Get an organization setting
    question: What is a particular setting value for my organization?
  - id: CreateOrUpdateAnOrganizationSetting
    intent: Set an organization setting
    question: How do I change a setting value for my whole organization?
  phrasing_ops: 2
  slug: webex-settings-api
- description: The Skill API from Webex — 7 operation(s) for skill.
  name: Webex Skill API
  phrasing_intents:
  - id: getAllConfig_2
    intent: List skills in an organization (legacy)
    question: How do I list all skills in an organization using the older v1 endpoint?
  - id: createConfig_3
    intent: Create a skill
    question: How do I add a new skill to an organization?
  - id: saveAllConfig_2
    intent: Bulk create, update or delete skills
    question: Can I create, update or delete several skills in one request?
  - id: populateJsonAttributesByOrgIdAndSkillId
    intent: Populate a skill's JSON attributes
    question: How do I populate the JSON attributes field for a skill?
  - id: purgeInactiveConfig_2
    intent: Purge inactive skills
    question: How do I remove skills that have been inactive for a while?
  - id: getConfig_3
    intent: Get a skill by ID
    question: How do I look up one skill by its ID?
  - id: updateConfig_3
    intent: Update a skill
    question: How do I change an existing skill's configuration?
  - id: deleteConfig_3
    intent: Delete a skill
    question: How do I delete a skill?
  phrasing_ops: 10
  slug: webex-skill-api
- description: The Skill Profile API from Webex — 5 operation(s) for skill profile.
  name: Webex Skill Profile API
  phrasing_intents:
  - id: getAllConfig_3
    intent: List skill profiles (legacy)
    question: What skill profiles exist in my contact center org?
  - id: createConfig_4
    intent: Create a skill profile
    question: How do I add a new skill profile to a contact center org?
  - id: saveAllConfig_3
    intent: Bulk save skill profiles
    question: Can I create, update or delete several skill profiles in one call?
  - id: getConfig_4
    intent: Get a skill profile
    question: How do I look up one skill profile by ID?
  - id: updateConfig_4
    intent: Update a skill profile
    question: How do I change an existing skill profile?
  - id: deleteConfig_4
    intent: Delete a skill profile
    question: How do I remove a skill profile from a contact center org?
  - id: getIncomingReferences_3
    intent: List entities that reference a skill profile
    question: Which other contact center entities reference a given skill profile?
  - id: getAllConfigWithMetaData_5
    intent: List skill profiles (v2)
    question: What skill profiles exist in my contact center org using the v2 API?
  phrasing_ops: 8
  slug: webex-skill-profile-api
- description: APIs for Slido Secure Premium integration with Webex Meetings.
  name: Webex Slido Secure Premium API
  phrasing_intents:
  - id: listComplianceEvents
    intent: List Slido Secure Premium compliance events
    question: Who created or modified a poll in a Slido Secure Premium session?
  phrasing_ops: 1
  slug: webex-slidosecurepremium-api
- description: The Subscriptions API from Webex — 6 operation(s) for subscriptions.
  name: Webex Subscriptions API
  phrasing_intents:
  - id: getSubscriptionByOrgId
    intent: List V1 event subscriptions
    question: Which V1 event subscriptions exist in my organization?
  - id: createSubscription
    intent: Register a V1 event subscription
    question: How do I register a webhook subscription to receive event notifications?
  - id: getSubscriptionById
    intent: Get a V1 event subscription
    question: What events and destination does a specific V1 subscription listen to?
  - id: deleteSubscriptionById
    intent: Delete a V1 event subscription
    question: How do I stop a V1 subscription from receiving events?
  - id: updateSubscriptionById
    intent: Update a V1 event subscription
    question: Can I change the destination URL of an existing V1 subscription?
  - id: getAllEventTypes
    intent: List V1 event types
    question: Which event types can I subscribe to with the V1 API?
  - id: getSubscriptionByOrgIdV2
    intent: List V2 event subscriptions
    question: Which V2 event subscriptions exist in my organization?
  - id: createSubscriptionWithV2
    intent: Register a V2 event subscription
    question: How do I register a webhook subscription for a specific resource version?
  phrasing_ops: 12
  slug: webex-subscriptions-api
- description: The Summaries API from Webex — 3 operation(s) for summaries.
  name: Webex Summaries API
  phrasing_intents:
  - id: getSummaryByMeetingID
    intent: Get a meeting summary by meeting ID
    question: Can I get the summary of a meeting I hosted?
  - id: getSummaryForComplianceOfficer
    intent: List summaries for a compliance officer
    question: Can a compliance officer see summaries that were deleted?
  - id: deleteSummary
    intent: Delete a meeting summary
    question: Can a deleted meeting summary be recovered?
  phrasing_ops: 3
  slug: webex-summaries-api
- description: The Tasks API from Webex — 21 operation(s) for tasks.
  name: Webex Tasks API
  phrasing_intents:
  - id: CreateTaskRoute
    intent: Create a contact center task
    question: How do I create a callback task for a customer?
  - id: searchTasks
    intent: List contact center tasks
    question: Which inbound and outbound tasks are open or closed in my contact center?
  - id: PatchTaskRoute
    intent: Update a contact center task
    question: How do I update the attributes of an existing contact center task?
  - id: acceptTaskRoute
    intent: Accept a contact center task
    question: How do I accept an inbound or outbound contact center task?
  - id: endTaskRoute
    intent: End a contact center task
    question: How do I end a contact center task when the conversation is over?
  - id: agentWrapUpRoute
    intent: Wrap up a contact center task
    question: How do I end a call and select a wrap-up reason?
  - id: agentHoldRoute
    intent: Hold a contact center task
    question: How do I put a contact center call on hold?
  - id: agentUnHoldRoute
    intent: Resume a held contact center task
    question: How do I resume a call that was on hold?
  phrasing_ops: 24
  slug: webex-tasks-api
- description: The Team API from Webex — 6 operation(s) for team.
  name: Webex Team API
  phrasing_intents:
  - id: getAllConfigTeam
    intent: List contact center teams (legacy)
    question: Which contact center teams exist in my organization?
  - id: createConfigTeam
    intent: Create a contact center team
    question: How do I create a new team for contact center agents?
  - id: saveAllConfigTeam
    intent: Create, update or delete teams in bulk
    question: Can I bulk create, update or delete several teams at once?
  - id: purgeInactiveConfigTeam
    intent: Purge inactive contact center teams
    question: How do I remove teams that have been inactive for a while?
  - id: getConfigTeam
    intent: Get a contact center team
    question: What are the details of one contact center team?
  - id: updateConfigTeam
    intent: Update a contact center team
    question: How do I rename or reconfigure an existing team?
  - id: deleteConfigTeam
    intent: Delete a contact center team
    question: How do I delete a team I no longer use?
  - id: getIncomingReferencesTeam
    intent: List entities that reference a team
    question: Which queues or users reference a given team?
  phrasing_ops: 9
  slug: webex-team-api
- description: The Team Memberships API from Webex — 2 operation(s) for team memberships.
  name: Webex Team Memberships API
  phrasing_intents:
  - id: listTeamMemberships
    intent: List members of a team
    question: Who are the members of a team?
  - id: createTeamMembership
    intent: Add a person to a team
    question: How do I add a person to a team by email?
  - id: GetTeamMembershipDetails
    intent: Get a team membership
    question: What are the details of one team membership?
  - id: UpdateATeamMembership
    intent: Make someone a team moderator
    question: How do I promote a team member to moderator?
  - id: DeleteATeamMembership
    intent: Remove a team member
    question: How do I remove someone from a team?
  phrasing_ops: 5
  slug: webex-team-memberships-api
- description: The Teams API from Webex — 2 operation(s) for teams.
  name: Webex Teams API
  phrasing_intents:
  - id: ListTeams
    intent: List the teams I belong to
    question: Which Webex Teams do I belong to?
  - id: CreateATeam
    intent: Create a team
    question: How do I create a new team?
  - id: GetTeamDetails
    intent: Get a team's details
    question: What are the details of a team I know the ID of?
  - id: UpdateATeam
    intent: Rename or redescribe a team
    question: How do I rename an existing team?
  - id: DeleteATeam
    intent: Delete a team
    question: How do I delete a team?
  phrasing_ops: 5
  slug: webex-teams-api
- description: The Telephony API from Webex — 1 operation(s) for telephony.
  name: Webex Telephony API
  phrasing_intents:
  - id: ReadTheContactCenterExtensions
    intent: Get my contact center phone numbers and endpoints
    question: Which contact center extensions are assigned to me?
  phrasing_ops: 1
  slug: webex-telephony-api
- description: The Tracking Codes API from Webex — 3 operation(s) for tracking codes.
  name: Webex Tracking Codes API
  phrasing_intents:
  - id: ListTrackingCodes
    intent: List a site's tracking codes
    question: Which tracking codes are set up for my site?
  - id: CreateATrackingCode
    intent: Create a tracking code
    question: How do I add a new tracking code for a site?
  - id: GetATrackingCode
    intent: Get a tracking code
    question: What options does a particular tracking code have?
  - id: UpdateATrackingCode
    intent: Update a meeting tracking code
    question: How does an admin change the details of a tracking code?
  - id: DeleteATrackingCode
    intent: Delete a tracking code
    question: How do I remove a tracking code from a site?
  - id: GetUserTrackingCodes
    intent: List a user's tracking codes
    question: Which tracking codes are assigned to a particular user?
  - id: UpdateUserTrackingCodes
    intent: Set a user's tracking codes
    question: How do I assign tracking codes to a specific user?
  phrasing_ops: 7
  slug: webex-tracking-codes-api
- description: The Transcripts API from Webex — 6 operation(s) for transcripts.
  name: Webex Transcripts API
  phrasing_intents:
  - id: ListMeetingTranscripts
    intent: List transcripts of ended meetings
    question: Can I get the transcripts of a meeting that already ended?
  - id: ListMeetingTranscriptsForComplianceOfficer
    intent: List transcripts for a site (admin)
    question: Can a compliance officer list transcripts for a whole site?
  - id: DownloadAMeetingTranscript
    intent: Download a meeting transcript
    question: How do I download the transcript of a meeting?
  - id: ListSnippetsOfAMeetingTranscript
    intent: List snippets of a transcript
    question: Can I see the highlighted snippets of a meeting transcript?
  - id: GetATranscriptSnippet
    intent: Get one transcript snippet
    question: Can I read the text of a single transcript snippet?
  - id: UpdateATranscriptSnippet
    intent: Edit a transcript snippet
    question: Can I correct the text of a transcript snippet?
  - id: DeleteATranscript
    intent: Delete a meeting transcript
    question: Can I permanently delete a meeting transcript?
  phrasing_ops: 7
  slug: webex-transcripts-api
- description: The UCM Profile API from Webex — 1 operation(s) for ucm profile.
  name: Webex UCM Profile API
  phrasing_intents:
  - id: ReadTheListOfUCManagerProfiles
    intent: List UC Manager calling profiles
    question: Which UC Manager profiles are configured for calling in my organization?
  phrasing_ops: 1
  slug: webex-ucm-profile-api
- description: The User Call Settings (1/2) API from Webex — 27 operation(s) for user call settings (1/2).
  name: Webex User Call Settings (1/2) API
  phrasing_intents:
  - id: ModifyApplicationServicesSettingsOfAPerson
    intent: Configure ringing and app usage for a person
    question: How do I make a person's devices ring for Click to Dial calls?
  - id: ReadBargeInSettingsForAPerson
    intent: Read a person's Barge In settings
    question: Can a user barge in on another person's call with a Feature Access Code?
  - id: ConfigureBargeInSettingsForAPerson
    intent: Enable or disable Barge In for a person
    question: How do I let a user barge in on another's call?
  - id: ReadForwardingSettingsForAPerson
    intent: Read a person's call forwarding settings
    question: Where are a person's calls forwarded when they are busy or away?
  - id: ConfigureCallForwardingSettingsForAPerson
    intent: Set a person's call forwarding
    question: How do I forward all calls to a user's mobile phone?
  - id: ReadCallInterceptSettingsForAPerson
    intent: Read a person's call intercept settings
    question: Is a person's phone being intercepted so callers hear an announcement?
  - id: ConfigureCallInterceptSettingsForAPerson
    intent: Enable or disable call intercept for a person
    question: How do I put a person's phone on call intercept?
  - id: ConfigureCallInterceptGreetingForAPerson
    intent: Upload a call intercept greeting
    question: How do I record a custom greeting for when a person is on call intercept?
  phrasing_ops: 47
  slug: webex-user-call-settings-1-2-api
- description: APIs for managing user call settings including music on hold, access codes, transfer numbers, digit patterns, and more.
  name: Webex User Call Settings (2/2) API
  phrasing_intents:
  - id: getPersonsAppServicesSettingsNew
    intent: Get a user's app ringing settings
    question: How do I see the mobile and PC app settings for a user?
  - id: validateOrInitiateMoveUsersJob
    intent: Validate or start a user move job
    question: How do I validate a list of users being moved to a new location?
  - id: listMoveUsersJobs
    intent: List user move jobs
    question: Which users are being moved to a new location?
  - id: getMoveUsersJobStatus
    intent: Get a user move job's status
    question: Has my user move job finished?
  - id: pauseMoveUsersJob
    intent: Pause a user move job
    question: How do I pause a user move job that's in progress?
  - id: resumeMoveUsersJob
    intent: Resume a paused user move job
    question: How do I resume a user move job I paused?
  - id: listMoveUsersJobErrors
    intent: List errors in a user move job
    question: Which users failed to move in my user move job?
  - id: retrieveMusicOnHoldSettingsForPerson
    intent: Get a user's music on hold settings
    question: How do I see the music on hold settings for a person?
  phrasing_ops: 94
  slug: webex-user-call-settings-2-2-api
- description: The User Profiles API from Webex — 5 operation(s) for user profiles.
  name: Webex User Profiles API
  phrasing_intents:
  - id: getIncomingReferencesUserProfile
    intent: List entities that reference a user profile
    question: Which reports, queues or other entities reference a given user profile?
  - id: getAllConfigWithPagedMetaDataUserProfileGranularAccess
    intent: List user profiles in an organization
    question: What user profiles exist in my contact center organization?
  - id: createConfigUserProfileGranularAccess
    intent: Create a user profile
    question: How do I create a new user profile with specific permissions?
  - id: saveAllConfigUserProfileGranularAccess
    intent: Create, update or delete user profiles in bulk
    question: Can I create or delete several user profiles in one request?
  - id: getConfigUserProfileGranularAccess
    intent: Get a user profile
    question: What permissions and access level does a specific user profile have?
  - id: updateConfigUserProfileGranularAccess
    intent: Update a user profile
    question: How do I deactivate a user profile?
  - id: deleteConfigUserProfileGranularAccess
    intent: Delete a user profile
    question: How do I remove a user profile I no longer need?
  - id: getACLByUserProfileUserProfileGranularAccess
    intent: Get a user profile's access control list
    question: Which resources and permissions does a user profile have?
  phrasing_ops: 8
  slug: webex-user-profiles-api
- description: The Users API from Webex — 14 operation(s) for users.
  name: Webex Users API
  phrasing_intents:
  - id: getAllConfigUser
    intent: List users in an organization (deprecated)
    question: How do I list all users in a Webex Contact Center organization with the older List Users endpoint?
  - id: patchAllConfigUser
    intent: Bulk update users in an organization
    question: How do I update several users' profiles in bulk for an organization?
  - id: patchDynamicSkillsUser
    intent: Assign or unassign a dynamic skill across users
    question: How do I assign a dynamic skill to a group of users in bulk?
  - id: getUsersByCallMonitoringIdUser
    intent: List users on a call monitoring team
    question: Which agents are on a given call monitoring team?
  - id: getUserByCiUserIdUser
    intent: Get a user by CI user ID (deprecated)
    question: How do I look up a Webex Contact Center user by their Common Identity user ID with the older endpoint?
  - id: getUsersByDynamicSkillIdUser
    intent: List users assigned to a dynamic skill
    question: Who has a particular dynamic skill assigned?
  - id: getUsersBySkillRequirementsUser
    intent: Find agents matching skill requirements
    question: Which agents match a set of skill requirements?
  - id: getUserdataByIdsUser
    intent: Get user details by ID list
    question: How do I fetch first name, last name and email for several users by their IDs?
  phrasing_ops: 17
  slug: webex-users-api
- description: The Video Mesh API from Webex — 29 operation(s) for video mesh.
  name: Webex Video Mesh API
  phrasing_intents:
  - id: ListClustersAvailability
    intent: List Video Mesh cluster availability
    question: Which Video Mesh clusters are available to handle calls in my organization?
  - id: GetClusterAvailability
    intent: Get Video Mesh cluster availability
    question: Is a specific Video Mesh cluster available to take calls?
  - id: ListNodeAvailability
    intent: List node availability in a Video Mesh cluster
    question: Which nodes inside a Video Mesh cluster were up or down during a time window?
  - id: GetNodeAvailability
    intent: Get Video Mesh node availability
    question: Is a specific Video Mesh node available?
  - id: ListMediaHealthMonitoringToolTestResultsV2
    intent: List Video Mesh media health test results
    question: What did the Video Mesh media health monitoring tool find in my organization?
  - id: GetMediaHealthMonitoringToolTestResultsForClustersV2
    intent: Get Media Health Tool results for a cluster
    question: Can I see the Media Health Monitoring Tool results for a Video Mesh cluster?
  - id: GetMediaHealthMonitoringToolTestResultsForNodeV2
    intent: Get Media Health Tool results for a node
    question: What media health test results did a Video Mesh node report?
  - id: ListOverflowToCloudDetails
    intent: List Video Mesh overflows to the cloud
    question: Which Video Mesh clusters overflowed to the cloud?
  phrasing_ops: 30
  slug: webex-video-mesh-api
- description: The Virtual Line Call Settings API from Webex — 36 operation(s) for virtual line call settings.
  name: Webex Virtual Line Call Settings API
  phrasing_intents:
  - id: ReadTheListOfVirtualLines
    intent: List virtual lines in an organization
    question: Which virtual lines exist in my Webex Calling organization?
  - id: CreateAVirtualLine
    intent: Create a virtual line
    question: How do I add a virtual line for a user?
  - id: ReadCallRecordingSettingsForAVirtualLine
    intent: Get a virtual line's call recording settings
    question: Is call recording enabled for a virtual line?
  - id: ConfigureCallRecordingSettingsForAVirtualLine
    intent: Set a virtual line's call recording settings
    question: How do I turn on call recording for a virtual line?
  - id: DeleteAVirtualLine
    intent: Delete a virtual line
    question: How do I remove a virtual line?
  - id: GetDetailsForAVirtualLine
    intent: Get a virtual line's details
    question: What are the details of a virtual line?
  - id: UpdateAVirtualLine
    intent: Update a virtual line
    question: How do I change a virtual line's phone number?
  - id: GetPhoneNumberAssignedForAVirtualLine
    intent: Get a virtual line's phone number and extension
    question: Which phone number and extension is assigned to a virtual line?
  phrasing_ops: 68
  slug: webex-virtual-line-call-settings-api
- description: The Wholesale Billing Reports API from Webex — 2 operation(s) for wholesale billing reports.
  name: Webex Wholesale Billing Reports API
  phrasing_intents:
  - id: ListWholesaleBillingReports
    intent: List wholesale billing reconciliation reports
    question: Which wholesale billing reconciliation reports exist for a partner?
  - id: CreateAWholesaleBillingReport
    intent: Generate a wholesale billing reconciliation report
    question: How do I generate a partner billing reconciliation report?
  - id: GetAWholesaleBillingReport
    intent: Get a wholesale billing reconciliation report
    question: How do I view the details of one wholesale billing report?
  - id: DeleteAWholesaleBillingReport
    intent: Delete a wholesale billing reconciliation report
    question: How do I delete a partner billing reconciliation report?
  phrasing_ops: 4
  slug: webex-wholesale-billing-reports-api
- description: The Wholesale Provisioning API from Webex — 8 operation(s) for wholesale provisioning.
  name: Webex Wholesale Provisioning API
  phrasing_intents:
  - id: ListWholesaleCustomers
    intent: List wholesale customers
    question: Which wholesale customers have a given status?
  - id: ProvisionAWholesaleCustomer
    intent: Provision a wholesale customer
    question: How do I provision a new wholesale customer with Webex Calling and Meetings?
  - id: GetAWholesaleCustomer
    intent: Get a wholesale customer
    question: What packages and license info are provisioned for a wholesale customer?
  - id: UpdateAWholesaleCustomer
    intent: Update a wholesale customer
    question: How do I change the packages on an existing wholesale customer?
  - id: RemoveAWholesaleCustomer
    intent: Remove a wholesale customer
    question: How do I unmap a wholesale customer from its Webex organization?
  - id: PrecheckAWholesaleCustomerProvisioning
    intent: Check wholesale customer provisioning
    question: Will provisioning this wholesale customer succeed before I send the real request?
  - id: ListWholesaleSub-partners
    intent: List wholesale sub-partners
    question: Which sub-partners are provisioned and which are still pending?
  - id: ListWholesaleSubscribers
    intent: List wholesale subscribers
    question: Which subscribers belong to a particular wholesale customer?
  phrasing_ops: 14
  slug: webex-wholesale-provisioning-api
- description: The Work Types API from Webex — 7 operation(s) for work types.
  name: Webex Work Types API
  phrasing_intents:
  - id: createConfig
    intent: Create a wrap-up or idle work type
    question: How do I add a wrap-up code for agents to use after handling a contact?
  - id: saveAllConfig
    intent: Create, update or delete work types in bulk
    question: Can I create several work types in one request?
  - id: bulkExport
    intent: Export all work types
    question: How do I export every wrap-up and idle work type in an organization?
  - id: purgeInactiveConfig
    intent: Purge old inactive work types
    question: How do I clean up work types that have been inactive for a while?
  - id: getConfig
    intent: Get a work type by ID
    question: What code and name does a particular work type have?
  - id: updateConfig
    intent: Update a work type
    question: How do I rename an existing work type?
  - id: deleteConfig
    intent: Delete a work type
    question: How do I remove a work type from an organization?
  - id: getIncomingReferences
    intent: List entities that reference a work type
    question: Which workflows or queues still reference a given work type?
  phrasing_ops: 9
  slug: webex-work-types-api
- description: The Workspace Call Settings (1/2) API from Webex — 10 operation(s) for workspace call settings (1/2).
  name: Webex Workspace Call Settings (1/2) API
  phrasing_intents:
  - id: RetrieveCallForwardingSettingsForAWorkspace
    intent: Get a workspace's call forwarding settings
    question: How do I see where a workspace forwards its calls?
  - id: ModifyCallForwardingSettingsForAWorkspace
    intent: Change a workspace's call forwarding settings
    question: How do I forward a workspace's calls to a different number?
  - id: RetrieveCallWaitingSettingsForAWorkspace
    intent: Get a workspace's call waiting settings
    question: Is call waiting enabled on a workspace?
  - id: ModifyCallWaitingSettingsForAWorkspace
    intent: Turn call waiting on or off for a workspace
    question: How do I turn call waiting on for a workspace?
  - id: ReadCallerIDSettingsForAWorkspace
    intent: Get a workspace's caller ID settings
    question: What caller ID does a workspace show when it calls out?
  - id: ConfigureCallerIDSettingsForAWorkspace
    intent: Set a workspace's caller ID settings
    question: How do I make a workspace show a custom caller ID number?
  - id: ListNumbersAssociatedWithASpecificWorkspace
    intent: List PSTN numbers for a workspace
    question: Which PSTN phone numbers are assigned to a workspace?
  - id: RetrieveIncomingPermissionSettingsForAWorkspace
    intent: Get a workspace's incoming call permissions
    question: What incoming call permissions does a workspace have?
  phrasing_ops: 19
  slug: webex-workspace-call-settings-1-2-api
- description: The Workspace Call Settings (2/2) API from Webex — 42 operation(s) for workspace call settings (2/2).
  name: Webex Workspace Call Settings (2/2) API
  phrasing_intents:
  - id: RetrieveMusicOnHoldSettingsForAWorkspace
    intent: Get a workspace's music on hold settings
    question: What music on hold is played when a caller is put on hold?
  - id: ModifyMusicOnHoldSettingsForAWorkspace
    intent: Set a workspace's music on hold settings
    question: How do I change the music on hold for a workspace?
  - id: DeleteASpecificAccessCodeForAWorkspace
    intent: Delete an access code from a workspace
    question: How do I remove an access code from a workspace?
  - id: RetrieveAllDigitPatternsForAWorkspace
    intent: List a workspace's digit patterns
    question: Which digit patterns bypass permissions for a workspace?
  - id: CreateDigitPatternForAWorkspace
    intent: Add a digit pattern to a workspace
    question: How do I create a new digit pattern for a workspace?
  - id: ModifyTheDigitPatternCategoryControlSettingsForTheWorkspace
    intent: Control digit pattern bypass for a workspace
    question: How do I stop a workspace from using its custom digit patterns?
  - id: DeleteAllDigitPatternsForAWorkspace
    intent: Delete all digit patterns from a workspace
    question: How do I clear every digit pattern from a workspace?
  - id: RetrieveADigitPatternDetailsForTheWorkspace
    intent: Get one digit pattern of a workspace
    question: What does a specific digit pattern in a workspace do?
  phrasing_ops: 80
  slug: webex-workspace-call-settings-2-2-api
- description: The Workspace Personalization API from Webex — 2 operation(s) for workspace personalization.
  name: Webex Workspace Personalization API
  phrasing_intents:
  - id: PersonalizeAWorkspace
    intent: Personalize a workspace for a user
    question: How do I personalize a workspace so a user can start using it?
  - id: GetPersonalizationTask
    intent: Check a workspace's personalization task
    question: Has my workspace personalization finished?
  phrasing_ops: 2
  slug: webex-workspace-personalization-api
- description: The Activities API from Webex — 3 operation(s) for activities.
  name: Webex Activities API
  phrasing_intents:
  - id: listActivityDefinitions
    intent: List all activity types and schemas
    question: Which activity types are available in my contact center project?
  - id: describeActivity
    intent: Get one activity type's definition
    question: What inputs and outputs does a specific activity type have?
  - id: getActivityInputChoices
    intent: Get the values for an activity input
    question: Which queues can I pick for an activity input?
  phrasing_ops: 3
  slug: webex-activities-api
- description: <!-- feature-toggle-name:calling-air-transcript-api-CALL-205781 --> APIs for retrieving AI Receptionist sessions and conversational transcripts. Restricted to organization Full Administrators (CI role
  name: Webex AI Receptionist API
  phrasing_intents:
  - id: listAiReceptionists
    intent: List AI receptionists
    question: Which AI receptionists are set up in my organization?
  - id: validateAiReceptionistCountry
    intent: Check if a country supports AI receptionists
    question: Is AI receptionist available in a given country?
  - id: listAiReceptionistTemplates
    intent: List AI receptionist templates
    question: What AI receptionist templates are available?
  - id: getAiReceptionistTemplate
    intent: Get an AI receptionist template
    question: What are the goals and guidelines of a specific AI receptionist template?
  - id: validateAiReceptionist
    intent: Check an AI receptionist name is valid
    question: Is an AI receptionist name already taken at a location?
  - id: listAiReceptionistAvailableNumbers
    intent: List numbers available for an AI receptionist
    question: Which phone numbers can I assign to an AI receptionist?
  - id: createAiReceptionist
    intent: Create an AI receptionist
    question: How do I set up an AI receptionist that answers calls and routes them?
  - id: getAiReceptionist
    intent: Get an AI receptionist's details
    question: What are the settings of a specific AI receptionist?
  phrasing_ops: 28
  slug: webex-ai-receptionist-api
- description: APIs for managing AI Receptionists in Webex Calling.
  name: Webex AI Receptionist for Webex Calling API
  phrasing_intents:
  - id: listAiReceptionists
    intent: List AI receptionists
    question: Which AI receptionists are set up in my organization?
  - id: validateAiReceptionistCountry
    intent: Check if a country supports AI receptionists
    question: Is AI receptionist available in a given country?
  - id: listAiReceptionistTemplates
    intent: List AI receptionist templates
    question: What AI receptionist templates are available?
  - id: getAiReceptionistTemplate
    intent: Get an AI receptionist template
    question: What goals and messages does a specific AI receptionist template define?
  - id: validateAiReceptionist
    intent: Check an AI receptionist name is valid
    question: Is an AI receptionist name already taken at a location?
  - id: listAiReceptionistAvailableNumbers
    intent: List numbers available for an AI receptionist
    question: Which phone numbers can I assign to an AI receptionist?
  - id: createAiReceptionist
    intent: Create an AI receptionist
    question: How do I set up an AI receptionist that answers calls and routes them?
  - id: getAiReceptionist
    intent: Get an AI receptionist's details
    question: What are the settings of a specific AI receptionist?
  phrasing_ops: 28
  slug: webex-ai-receptionist-for-webex-calling-api
- description: The Call Settings Configurable Storage Region API from Webex — 3 operation(s) for call settings configurable storage region.
  name: Webex Call Settings Configurable Storage Region API
  phrasing_intents:
  - id: ReadDataPolicySettings
    intent: Get the organization's data storage policy
    question: Which storage region is set for my organization's data?
  - id: ModifyDataPolicySettings
    intent: Set the organization's data storage policy
    question: How do I change the storage region for all organization data?
  - id: GetAvailableDataPolicyRegions
    intent: List storage regions available for data policy
    question: Which countries can I choose for the organization's data storage region?
  - id: GetLocationDataPolicySettings
    intent: Get a location's data storage policy
    question: Which storage region is set for one of my locations?
  - id: ModifyLocationDataPolicySettings
    intent: Set a location's data storage policy
    question: How do I make one location use a different storage region?
  phrasing_ops: 5
  slug: webex-call-settings-configurable-storage-region-api
- description: Operations for retrieving campaigns associated with a campaign group
  name: Webex Campaign Group API
  phrasing_intents:
  - id: getCampaignsByCampaignGroup
    intent: List campaigns in a campaign group
    question: Which campaigns belong to a given campaign group?
  phrasing_ops: 1
  slug: webex-campaign-group-api
- description: 'The Features: Hot Desking Members API from Webex — 2 operation(s) for features: hot desking members.'
  name: 'Webex Features: Hot Desking Members API'
  phrasing_intents:
  - id: searchAvailableHotDeskingMembers
    intent: Find members available for hot desking
    question: Which people, workspaces or virtual lines can be added to a hot desking guest profile?
  - id: getHotDeskingMembers
    intent: List members on a hot desking profile
    question: Who is assigned as the primary and shared lines on a hot desking guest profile?
  - id: updateHotDeskingMembers
    intent: Replace the members on a hot desking profile
    question: How do I change who shares a hot desking guest profile?
  phrasing_ops: 3
  slug: webex-features-hot-desking-members-api
- description: The Flows API from Webex — 11 operation(s) for flows.
  name: Webex Flows API
  phrasing_intents:
  - id: findFlowsUsingGET
    intent: List flows and subflows
    question: Which telephony flows exist in my contact center project?
  - id: searchFlows
    intent: Search flows by keyword
    question: How do I find a flow by its name?
  - id: deleteFlowUsingDELETE
    intent: Delete a flow or subflow
    question: How do I permanently delete a flow I no longer use?
  - id: publishFlowVersionUsingPOST
    intent: Publish a flow version
    question: How do I publish a flow so it starts receiving live traffic?
  - id: lockFlowUsingPOST
    intent: Lock a flow to prevent editing
    question: How do I lock a flow so no one else edits it while I work?
  - id: unlockFlowUsingPOST
    intent: Unlock a locked flow
    question: How do I release a flow so others can edit it again?
  - id: validateFlowV2
    intent: Dry-run validate a flow definition
    question: Can I check a flow definition for errors before importing it?
  - id: importFlowV2
    intent: Import a flow definition
    question: How do I import a flow definition into my project?
  phrasing_ops: 13
  slug: webex-flows-api
- description: The Functions API from Webex — 7 operation(s) for functions.
  name: Webex Functions API
  phrasing_intents:
  - id: findAll
    intent: List custom functions in an organization
    question: Which custom functions are defined in my contact center organization?
  - id: create
    intent: Create a custom function
    question: How do I create a custom function to process contact center data?
  - id: findById
    intent: Get a custom function
    question: What is the source code of a custom function?
  - id: update
    intent: Update a custom function
    question: How do I change the source code of an existing custom function?
  - id: delete
    intent: Delete a custom function
    question: How do I delete a custom function I no longer use?
  - id: importFn
    intent: Import a custom function from a file
    question: How do I import a custom function I exported earlier?
  - id: unlockFnById
    intent: Release the edit lock on a custom function
    question: How do I unlock a custom function so others can edit it?
  - id: lockFnById
    intent: Acquire an edit lock on a custom function
    question: How do I lock a custom function so no one else edits it?
  phrasing_ops: 10
  slug: webex-functions-api
- description: The Hybrid Data Security API from Webex — 11 operation(s) for hybrid data security.
  name: Webex Hybrid Data Security API
  phrasing_intents:
  - id: getHDSOrganizationDetails
    intent: Get Hybrid Data Security organization details
    question: What type of organization is my Hybrid Data Security organization?
  - id: listHDSOrganizationClusters
    intent: List clusters in an HDS organization
    question: Which Hybrid Data Security clusters belong to my organization?
  - id: getHDSClusterDetails
    intent: Get a Hybrid Data Security cluster
    question: What is the status and upgrade schedule of one HDS cluster?
  - id: listHDSClusterNodes
    intent: List nodes in an HDS cluster
    question: Which nodes are in a Hybrid Data Security cluster?
  - id: getHDSNodeDetails
    intent: Get a Hybrid Data Security node
    question: What host name and release version does a Hybrid Data Security node have?
  - id: getHDSOrganizationDatabaseDetails
    intent: Get the HDS database for an organization
    question: What database type and version does my Hybrid Data Security organization use?
  - id: getHDSMultiTenantOrganizationDetails
    intent: Get details of a multi-tenant HDS organization
    question: What is the CMK state and tenant status for my multi-tenant Hybrid Data Security organization?
  - id: getHDSNodeAlarms
    intent: Get alarms for an HDS node
    question: What alarms have fired on a Hybrid Data Security node in the last 24 hours?
  phrasing_ops: 11
  slug: webex-hybrid-data-security-api
- description: The Legacy Flows API from Webex — 2 operation(s) for legacy flows.
  name: Webex Legacy Flows API
  phrasing_intents:
  - id: exportFlowVersionUsingGET
    intent: Export a flow or subflow (legacy)
    question: How do I export a Contact Center flow in the legacy format?
  - id: importFlowVersionUsingPOST
    intent: Import a flow or subflow (legacy)
    question: How do I import a flow into Contact Center using the legacy endpoint?
  phrasing_ops: 2
  slug: webex-legacy-flows-api
- description: The Person Call Settings API from Webex — 1 operation(s) for person call settings.
  name: Webex Person Call Settings API
  phrasing_intents:
  - id: getMonitoringSettingsPerson
    intent: Get a person's call monitoring settings
    question: Which people, places or call park extensions is a given user being monitored for?
  - id: modifyMonitoringSettingsPerson
    intent: Change a person's call monitoring settings
    question: How do I start monitoring a call park extension for a user?
  phrasing_ops: 2
  slug: webex-person-call-settings-api
- description: The Templates API from Webex — 2 operation(s) for templates.
  name: Webex Templates API
  phrasing_intents:
  - id: listFlowTemplates
    intent: List flow templates
    question: Which flow templates can I use to create new contact center flows?
  - id: getFlowTemplate
    intent: Get a flow template
    question: What does a specific flow template contain before I create a flow from it?
  phrasing_ops: 2
  slug: webex-templates-api
- description: The User Call Settings (3/3) API from Webex — 8 operation(s) for user call settings (3/3).
  name: Webex User Call Settings (3/3) API
  phrasing_intents:
  - id: getPersonAnonymousCallRejectSettings
    intent: Get a person's anonymous call rejection setting
    question: Is a given person's setting to reject anonymous callers enabled?
  - id: updatePersonAnonymousCallRejectSettings
    intent: Enable or disable anonymous call rejection for a person
    question: How do I make a user reject calls from people who hide their caller ID?
  - id: getPersonCallingServices
    intent: List calling services enabled for a person
    question: Which calling services are turned on for a particular person?
  - id: getPersonSimultaneousRingSettings
    intent: Get a person's simultaneous ring settings
    question: How do I see which phones ring at the same time for a person?
  - id: updatePersonSimultaneousRingSettings
    intent: Enable or disable simultaneous ring for a person
    question: How do I turn on simultaneous ring for a user so several phones ring at once?
  - id: createPersonSimultaneousRingCriteria
    intent: Create a simultaneous ring schedule for a person
    question: How do I make a person's phones ring together only during business hours?
  - id: getPersonSimultaneousRingCriteria
    intent: Get a simultaneous ring schedule for a person
    question: What are the settings of one simultaneous ring schedule for a person?
  - id: updatePersonSimultaneousRingCriteria
    intent: Modify a simultaneous ring schedule for a person
    question: How do I change the schedule type of an existing simultaneous ring schedule?
  phrasing_ops: 18
  slug: webex-user-call-settings-3-3-api
- description: The User Call Settings API from Webex — 2 operation(s) for user call settings.
  name: Webex User Call Settings API
  phrasing_intents:
  - id: getAvailableSpeedDialsForPersonMonitoring
    intent: List members available as speed dials for monitoring
    question: Which members can I add as speed dials to monitor a person?
  - id: getAvailableMembersForPersonMonitoring
    intent: List members available for person monitoring
    question: Who can I add to a person's monitoring list?
  phrasing_ops: 2
  slug: webex-user-call-settings-api
- description: The Workspace Call Settings API from Webex — 3 operation(s) for workspace call settings.
  name: Webex Workspace Call Settings API
  phrasing_intents:
  - id: getMonitoringSettingsWorkspace
    intent: Get a workspace's call monitoring settings
    question: Which people, places and call park extensions are being monitored in my workspace?
  - id: modifyMonitoringSettingsWorkspace
    intent: Change a workspace's call monitoring settings
    question: How do I start monitoring a new person or place in my workspace?
  - id: getAvailableSpeedDialsForWorkspaceMonitoring
    intent: List speed dials available for workspace monitoring
    question: Which speed dials can I add to workspace monitoring?
  - id: getAvailableMembersForWorkspaceMonitoring
    intent: List members available for workspace monitoring
    question: Which users can I add to workspace monitoring?
  phrasing_ops: 4
  slug: webex-workspace-call-settings-api
- description: The Call Controls Members API from Webex — 1 operation(s) for call controls members.
  name: Webex Call Controls Members API
  phrasing_intents:
  - id: setWrapupReasonsByMemberId
    intent: Set wrap-up reasons on a member's last call
    question: How do I set wrap-up reasons on a contact center agent's last completed call?
  phrasing_ops: 1
  slug: webex-call-controls-members-api
- description: The Call Controls Members Me API from Webex — 1 operation(s) for call controls members me.
  name: Webex Call Controls Members Me API
  phrasing_intents:
  - id: setWrapupReasons
    intent: Set wrap-up reasons for my last call
    question: How do I tag the wrap-up reasons on the call I just finished?
  phrasing_ops: 1
  slug: webex-call-controls-members-me-api
- description: Webex Calling call and media-quality metrics.
  name: Webex Calling Metrics API
  phrasing_intents:
  - id: getCallQualityStats
    intent: Get Webex Calling media quality statistics
    question: How has media quality been across my Webex Calling locations?
  phrasing_ops: 1
  slug: webex-calling-metrics-api
- description: The User Call Settings Members API from Webex — 6 operation(s) for user call settings members.
  name: Webex User Call Settings Members API
  phrasing_intents:
  - id: getMessageSummaryByMemberId
    intent: Get a user's voicemail summary
    question: How many voicemail messages does a user have?
  - id: listMessagesByMemberId
    intent: List a user's voicemail messages
    question: What are all the voicemail messages for a user?
  - id: deleteMessageByMemberId
    intent: Delete a user's voicemail message
    question: How do I delete one voicemail from a user?
  - id: markAsReadByMemberId
    intent: Mark a user's voicemail as read
    question: How do I mark a voicemail as read for a user?
  - id: markAsUnreadByMemberId
    intent: Mark a user's voicemail as unread
    question: How do I mark a voicemail as unread for a user?
  - id: listVoiceMessageMembershipsByMemberId
    intent: List shared voicemail memberships
    question: Which call queues, hunt groups or auto attendants share voicemail with a user?
  phrasing_ops: 6
  slug: webex-user-call-settings-members-api
- description: The User Call Settings Members Me API from Webex — 6 operation(s) for user call settings members me.
  name: Webex User Call Settings Members Me API
  phrasing_intents:
  - id: getMessageSummary
    intent: Summarize my voicemail messages
    question: How many voicemail messages do I have waiting?
  - id: listMessages
    intent: List my voicemail messages
    question: What voicemail messages have I received?
  - id: deleteMessage
    intent: Delete a voicemail message
    question: How do I delete a voicemail I no longer need?
  - id: markAsRead
    intent: Mark my voicemail messages as read
    question: How do I mark all my voicemail messages as read?
  - id: markAsUnread
    intent: Mark my voicemail messages as unread
    question: How do I mark a voicemail message back as unread?
  - id: listVoiceMessageMemberships
    intent: List my shared voicemail memberships
    question: Which call queues, hunt groups or auto attendants share a voicemail box with me?
  phrasing_ops: 6
  slug: webex-user-call-settings-members-me-api
- description: Operations for managing client registrations that enable organization-wide emission of Webex Calling webhook events that are not emitted by default.
  name: Webex Webhook Interest Registrations API
  phrasing_intents:
  - id: createWebhookInterestRegistration
    intent: Register webhook interests
    question: How do I register for webhook events like calls or devices?
  - id: getWebhookInterestRegistration
    intent: Get my webhook interest registration
    question: Which webhook interests have I registered for?
  - id: deleteWebhookInterestRegistration
    intent: Delete my webhook interest registration
    question: How do I stop receiving webhook events I registered for?
  phrasing_ops: 3
  slug: webex-webhook-interest-registrations-api
- description: The Beta Device Call Settings With Dynamic Device Settings API from Webex — 1 operation(s) for beta device call settings with dynamic device settings.
  name: Webex Beta Device Call Settings With Dynamic Device Settings API
  phrasing_intents:
  - id: getValidationSchema
    intent: Get the dynamic settings validation schema
    question: What tags and values are valid for a device model's dynamic settings?
  phrasing_ops: 1
  slug: webex-beta-device-call-settings-with-dynamic-device-settings-api
- description: The Data Sources API from Webex — 5 operation(s) for data sources.
  name: Webex Data Sources API
  phrasing_intents:
  - id: RegisterADataSource
    intent: Register a data source for BYODS
    question: How do I register my own data source with Webex for Bring-Your-Own-Data Sources?
  - id: RetrieveAllDataSources
    intent: List all data sources
    question: Which data sources has my service app registered?
  - id: RetrieveDataSourceSchemas
    intent: List data source schemas
    question: What data source schemas are available for BYODS?
  - id: RetrieveDetailsOfASpecificDataSourceSchema
    intent: Get one data source schema
    question: What does a specific data source schema expect?
  - id: DeleteADataSource
    intent: Delete a data source
    question: How do I remove a data source I no longer need?
  - id: RetrieveDataSourceDetails
    intent: Get a data source's details
    question: How do I check the URL and status of one data source?
  - id: UpdateADataSource
    intent: Update a data source
    question: How do I change the URL or token lifetime of an existing data source?
  phrasing_ops: 7
  slug: webex-data-sources-api
- description: The Device Call Settings API from Webex — 33 operation(s) for device call settings.
  name: Webex Device Call Settings API
  phrasing_intents:
  - id: getDeviceMembers
    intent: List the members of a device
    question: Who are the primary and secondary users on a device?
  - id: updateMembersOnDevice
    intent: Replace the members of a device
    question: How do I change who owns a device?
  - id: searchMembers
    intent: Search members assignable to a device
    question: Which users can be assigned to a device?
  - id: getCountOfMembers
    intent: Count members assignable to a device
    question: How many users can be assigned to a device?
  - id: getCountOfAvailableMembers
    intent: Count all assignable members in an organization
    question: How many users and workspaces can be assigned to devices in my org?
  - id: applyChangesForASpecificDevice
    intent: Apply pending device configuration changes
    question: How do I push pending changes to a device?
  - id: getDeviceSettings
    intent: Get a device's override settings
    question: What override settings are configured on a device?
  - id: updateDeviceSettings
    intent: Update a device's override settings
    question: How do I change a device's override settings?
  phrasing_ops: 47
  slug: webex-device-call-settings-api
- description: The Device Call Settings With Device Dynamic Settings API from Webex — 9 operation(s) for device call settings with device dynamic settings.
  name: Webex Device Call Settings With Device Dynamic Settings API
  phrasing_intents:
  - id: readTheListOfSupportedDevices
    intent: List devices supported for telephony config
    question: Which devices can I configure telephony settings for in my organization?
  - id: getSettingsGroups
    intent: List device dynamic settings groups
    question: What settings groups organize device dynamic settings tags?
  - id: getCustomerDeviceDynamicSettings
    intent: Get customer-level device dynamic settings
    question: What dynamic settings are configured at the customer level for a device model?
  - id: getLocationDeviceDynamicSettings
    intent: Get location-level device dynamic settings
    question: What dynamic settings are configured at a location for a device model?
  - id: getDeviceDynamicSettings
    intent: Get a device's dynamic settings
    question: What dynamic settings are configured on a specific device?
  - id: updateSpecifiedSettingsForTheDevice
    intent: Update a device's dynamic settings
    question: How do I change the dynamic settings on one device?
  - id: updatesDynamicDeviceSettingsAcrossOrganizationOrLocation
    intent: Update device settings across an org or location
    question: How do I push the same dynamic settings to every device in a location?
  - id: listDynamicDeviceSettingsJobs
    intent: List device dynamic settings jobs
    question: Which bulk device dynamic settings jobs have run in my organization?
  phrasing_ops: 10
  slug: webex-device-call-settings-with-device-dynamic-settings-api
- description: The Devices API from Webex — 3 operation(s) for devices.
  name: Webex Devices API
  phrasing_intents:
  - id: ListDevices
    intent: List personal and organization devices
    question: Which personal devices are activated on my account?
  - id: CreateADeviceByMACAddress
    intent: Add a device by MAC address
    question: How do I add a third-party phone to a workspace by its MAC address?
  - id: getDeviceDetails
    intent: Get a device's details
    question: What are the details of one of my devices?
  - id: DeleteADevice
    intent: Delete a device
    question: How do I remove a device from my account?
  - id: ModifyDeviceTags
    intent: Add, remove or replace a device's tags
    question: How do I tag a device for tracking?
  - id: CreateADeviceActivationCode
    intent: Generate an activation code for a device
    question: How do I generate an activation code for a device in a workspace?
  phrasing_ops: 6
  slug: webex-devices-api
- description: The Events API from Webex — 3 operation(s) for events.
  name: Webex Events API
  phrasing_intents:
  - id: ListEvents
    intent: List events in the organization
    question: Who in my organization created or deleted a room recently?
  - id: GetEventDetails
    intent: Get details of one event
    question: What exactly happened when a particular event was fired?
  - id: listEventSpecifications
    intent: List event types available for flows
    question: Which event types can I subscribe to in an event flow?
  phrasing_ops: 3
  slug: webex-events-api
- description: The Hot Desk API from Webex — 2 operation(s) for hot desk.
  name: Webex Hot Desk API
  phrasing_intents:
  - id: ListSessions
    intent: List hot desk sessions
    question: Which hot desk sessions are currently active?
  - id: DeleteSession
    intent: Delete a hot desk session
    question: How do I end a hot desk session?
  phrasing_ops: 2
  slug: webex-hot-desk-api
- description: The Locations API from Webex — 4 operation(s) for locations.
  name: Webex Locations API
  phrasing_intents:
  - id: listLocations
    intent: List locations in an organization
    question: Which offices or sites are set up in my organization?
  - id: createLocation
    intent: Create a location
    question: How do I add a new office location?
  - id: getLocationDetails
    intent: Get a location's details
    question: What details are stored for a location, like its address and timezone?
  - id: updateLocation
    intent: Update a location's details
    question: How do I change the address or time zone of an existing location?
  - id: deleteLocation
    intent: Delete a location
    question: How do I remove an office location?
  - id: listLocationFloors
    intent: List the floors of a location
    question: Which floors are set up in a location?
  - id: createLocationFloor
    intent: Add a floor to a location
    question: How do I add a new floor to an office location?
  - id: getLocationFloorDetails
    intent: Get a floor's details
    question: What floor number and display name does a floor have?
  phrasing_ops: 10
  slug: webex-locations-api
- description: The Meeting Qualities API from Webex — 1 operation(s) for meeting qualities.
  name: Webex Meeting Qualities API
  phrasing_intents:
  - id: getMeetingQualities
    intent: Get quality data for a meeting
    question: How do I get quality metrics for a specific meeting?
  phrasing_ops: 1
  slug: webex-meeting-qualities-api
- description: The Messages API from Webex — 4 operation(s) for messages.
  name: Webex Messages API
  phrasing_intents:
  - id: DeleteAMeetingMessage
    intent: Delete a message from a meeting chat
    question: How do I delete a message that was posted in a Webex meeting?
  - id: ListMessages
    intent: List messages in a room
    question: What messages have been posted in a room?
  - id: CreateAMessage
    intent: Send a message to a room
    question: How do I post a text message into a Webex Teams room?
  - id: ListDirectMessages
    intent: List messages in a 1:1 room
    question: What messages have been exchanged in a private 1:1 chat?
  - id: EditAMessage
    intent: Edit a message I posted
    question: How do I fix a typo in a message I already posted?
  - id: GetMessageDetails
    intent: Get a message's details
    question: What does a specific message contain?
  - id: DeleteAMessage
    intent: Delete a message from a room
    question: How do I delete a message from a room?
  phrasing_ops: 7
  slug: webex-messages-api
- description: The Partner Reports/Templates API from Webex — 3 operation(s) for partner reports/templates.
  name: Webex Partner Reports/Templates API
  phrasing_intents:
  - id: listReports
    intent: List partner-generated reports
    question: Which reports have been generated for a partner's region?
  - id: createAReport
    intent: Generate a partner report
    question: How do I generate a usage report for a partner?
  - id: getReportDetails
    intent: Get a partner report's details
    question: Where do I download a partner report?
  - id: deleteAReport
    intent: Delete a partner report
    question: Can I remove a partner report?
  - id: listReportTemplates
    intent: List partner report templates
    question: What report templates are available for partners?
  phrasing_ops: 5
  slug: webex-partner-reports-templates-api
- description: The People API from Webex — 3 operation(s) for people.
  name: Webex People API
  phrasing_intents:
  - id: ListPeople
    intent: List users in the organization
    question: How do I find the people in my organization?
  - id: CreateAPerson
    intent: Create a user account
    question: How do I add a new user to my organization?
  - id: GetPersonDetails
    intent: Get a user's profile details
    question: What are the details of a specific user?
  - id: UpdateAPerson
    intent: Update a user's profile
    question: How do I change a user's title or department?
  - id: DeleteAPerson
    intent: Delete a user from the organization
    question: How do I remove a user from my organization?
  - id: GetMyOwnDetails
    intent: Get my own profile
    question: What are my own profile details?
  phrasing_ops: 6
  slug: webex-people-api
- description: The Recording Report API from Webex — 4 operation(s) for recording report.
  name: Webex Recording Report API
  phrasing_intents:
  - id: ListOfRecordingAuditReportSummaries
    intent: List recording access audit summaries
    question: Which meetings did my team record and share, with an audit summary?
  - id: GetRecordingAuditReportDetails
    intent: Get details of a recording access audit
    question: Who accessed a specific recording and when?
  - id: ListMeetingArchiveSummaries
    intent: List meeting archive summaries
    question: Which meetings have been archived into a meeting archive?
  - id: GetMeetingArchiveDetails
    intent: Get details of a meeting archive
    question: What recording metadata is in a meeting archive?
  phrasing_ops: 4
  slug: webex-recording-report-api
- description: The Recordings API from Webex — 13 operation(s) for recordings.
  name: Webex Recordings API
  phrasing_intents:
  - id: listRecordings
    intent: List recordings for the current user
    question: How do I list recordings of meetings I hosted or shared?
  - id: queryRecordings
    intent: Query recordings with a request body
    question: Can I query recordings with filters in a JSON body instead of query parameters?
  - id: listRecordingsForAdminOrComplianceOfficer
    intent: List recordings for an admin or compliance officer
    question: How does an admin list recordings across the whole site?
  - id: queryRecordingsForAdminOrComplianceOfficer
    intent: Query recordings for an admin or compliance officer
    question: Can an admin query recordings across the site with a JSON body?
  - id: adminDeleteRecordingById
    intent: Delete a recording as an admin
    question: How does an admin permanently delete a recording?
  - id: getRecordByRecordId
    intent: Get details of one recording
    question: How do I get the details of a single recording?
  - id: deleteRecordingByRecordId
    intent: Delete a recording as a host
    question: How do I delete a recording I hosted?
  - id: bulkSoftDeleteRecordings
    intent: Move recordings to the recycle bin
    question: How do I move recordings to the recycle bin instead of deleting them permanently?
  phrasing_ops: 14
  slug: webex-recordings-api
- description: The Reports API from Webex — 2 operation(s) for reports.
  name: Webex Reports API
  phrasing_intents:
  - id: listReports
    intent: List reports
    question: Which reports have been generated in my organization?
  - id: createaReport
    intent: Create a report
    question: How do I generate a usage report for a date range?
  - id: getReportDetails
    intent: Get a report's details
    question: Has my report finished processing?
  - id: deleteAReport
    intent: Delete a report
    question: Can I remove a report I no longer need?
  phrasing_ops: 4
  slug: webex-reports-api
- description: The Site API from Webex — 8 operation(s) for site.
  name: Webex Site API
  phrasing_intents:
  - id: getAllConfigWithoutPagination_1
    intent: List contact center sites (legacy)
    question: What sites are configured in my contact center organization?
  - id: createConfig_7
    intent: Create a contact center site
    question: How do I add a new site to my contact center?
  - id: saveAllConfig_6
    intent: Create, update or delete sites in bulk
    question: Can I bulk create or update several sites at once?
  - id: bulkExport_7
    intent: Export all sites in bulk
    question: How do I export every site in my organization?
  - id: purgeInactiveConfig_4
    intent: Purge inactive sites
    question: How do I clean up sites older than the configured interval?
  - id: getConfig_8
    intent: Get a contact center site
    question: What multimedia profile and status does a specific site have?
  - id: updateConfig_8
    intent: Update a contact center site
    question: How do I deactivate a site or change its multimedia profile?
  - id: deleteConfig_7
    intent: Delete a contact center site
    question: How do I remove a site I no longer use?
  phrasing_ops: 12
  slug: webex-site-api
- description: The Webhooks API from Webex — 2 operation(s) for webhooks.
  name: Webex Webhooks API
  phrasing_intents:
  - id: ListWebhooks
    intent: List my webhooks
    question: Which webhooks have I registered?
  - id: CreateAWebhook
    intent: Create a webhook
    question: How do I get notified when a meeting is created?
  - id: GetWebhookDetails
    intent: Get a webhook's details
    question: What URL and events does a given webhook listen for?
  - id: UpdateAWebhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: DeleteAWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  phrasing_ops: 5
  slug: webex-webhooks-api
- description: The Workspace Locations API from Webex — 4 operation(s) for workspace locations.
  name: Webex Workspace Locations API
  phrasing_intents:
  - id: ListWorkspaceLocations
    intent: List workspace locations
    question: Which workspace locations are set up for my organization?
  - id: CreateAWorkspaceLocation
    intent: Create a workspace location
    question: How do I add a new workspace location with its address and coordinates?
  - id: GetAWorkspaceLocationDetails
    intent: Get a workspace location
    question: What address and coordinates are stored for a workspace location?
  - id: UpdateAWorkspaceLocation
    intent: Update a workspace location
    question: How do I change the address or coordinates of an existing workspace location?
  - id: DeleteAWorkspaceLocation
    intent: Delete a workspace location
    question: How do I remove a workspace location that is no longer used?
  - id: ListWorkspaceLocationFloors
    intent: List floors of a workspace location
    question: Which floors are defined for a workspace location?
  - id: CreateAWorkspaceLocationFloor
    intent: Create a floor in a workspace location
    question: How do I add a new floor to a workspace location?
  - id: GetAWorkspaceLocationFloorDetails
    intent: Get a workspace location floor
    question: What floor plan and details exist for a workspace location floor?
  phrasing_ops: 10
  slug: webex-workspace-locations-api
- description: The Workspace Metrics API from Webex — 2 operation(s) for workspace metrics.
  name: Webex Workspace Metrics API
  phrasing_intents:
  - id: WorkspaceMetrics
    intent: Get a workspace's metric data over time
    question: How much time has a workspace been booked versus free?
  - id: WorkspaceDurationMetrics
    intent: Get how long a workspace spent in a state
    question: How much time has a workspace been booked?
  phrasing_ops: 2
  slug: webex-workspace-metrics-api
- description: The Workspaces API from Webex — 3 operation(s) for workspaces.
  name: Webex Workspaces API
  phrasing_intents:
  - id: listWorkspaces
    intent: List meeting room workspaces
    question: Which meeting rooms are set up in my organization?
  - id: createWorkspace
    intent: Create a meeting room workspace
    question: How do I add a new meeting room workspace?
  - id: getWorkspaceDetails
    intent: Get a workspace's details
    question: What capacity and type is set on a workspace?
  - id: updateWorkspace
    intent: Update a workspace's details
    question: How do I change the capacity of an existing workspace?
  - id: deleteWorkspace
    intent: Delete a workspace and its devices
    question: What happens to the devices when I delete a workspace?
  - id: getWorkspaceCapabilities
    intent: Check a workspace's capabilities
    question: Is occupancy detection supported and configured on a workspace?
  phrasing_ops: 6
  slug: webex-workspaces-api
- description: The x API API from Webex — 3 operation(s) for x api.
  name: Webex x API
  phrasing_intents:
  - id: QueryStatus
    intent: Get a device's status
    question: Is my Webex RoomOS device registered and online?
  - id: QuerySchema
    intent: Get a device's status or command schema
    question: What status expressions can I query on a device?
  - id: ExecuteCommand
    intent: Run a command on a device
    question: How do I run an xAPI command on a Webex RoomOS device?
  phrasing_ops: 3
  slug: webex-x-api-api
artifact_total: 4931
asyncapis:
- description: ''
  name: Review
  slug: review
- description: ''
  name: Webex Webhooks
  slug: webex-webhooks
collections:
- collection_type: postman
  name: Webex Admin Address Book API
  slug: postman-webex-address-book-api
- collection_type: postman
  name: Webex Admin Address Book Admin Audit Events API
  slug: postman-webex-admin-audit-events-api
- collection_type: postman
  name: Webex Admin Address Book Agent Personal Greeting Files API
  slug: postman-webex-agent-personal-greeting-files-api
- collection_type: postman
  name: Webex Admin Address Book Agent Summaries API
  slug: postman-webex-agent-summaries-api
- collection_type: postman
  name: Webex Admin Address Book Agent Wellbeing API
  slug: postman-webex-agent-wellbeing-api
- collection_type: postman
  name: Webex Admin Address Book Agents API
  slug: postman-webex-agents-api
- collection_type: postman
  name: Webex Admin Address Book AI Feature API
  slug: postman-webex-ai-feature-api
- collection_type: postman
  name: Webex Admin Address Book API - Domain Management API
  slug: postman-webex-api-domain-management-api
- collection_type: postman
  name: Webex Admin Address Book Archive Users API
  slug: postman-webex-archive-users-api
- collection_type: postman
  name: Webex Admin Address Book Attachment Actions API
  slug: postman-webex-attachment-actions-api
- collection_type: postman
  name: Webex Admin Address Book Audio Files API
  slug: postman-webex-audio-files-api
- collection_type: postman
  name: Webex Admin Address Book Authorizations API
  slug: postman-webex-authorizations-api
- collection_type: postman
  name: Webex Admin Address Book Auto CSAT API
  slug: postman-webex-auto-csat-api
- collection_type: postman
  name: Webex Admin Address Book Auxiliary Code API
  slug: postman-webex-auxiliary-code-api
- collection_type: postman
  name: Webex Admin Address Book Beta Call Settings For Me With Userhub Phase1 API
  slug: postman-webex-beta-call-settings-for-me-with-userhub-phase1-api
- collection_type: postman
  name: Webex Admin Address Book Beta Device Call Settings With Dynamic Device Settings API
  slug: postman-webex-beta-device-call-settings-with-dynamic-device-settings-api
- collection_type: postman
  name: Webex Admin Address Book Beta Settings Features For Barge-In API
  slug: postman-webex-beta-settings-features-for-barge-in-api
- collection_type: postman
  name: Webex Admin Address Book BroadWorks Billing Reports API
  slug: postman-webex-broadworks-billing-reports-api
- collection_type: postman
  name: Webex Admin Address Book BroadWorks Enterprises API
  slug: postman-webex-broadworks-enterprises-api
- collection_type: postman
  name: Webex Admin Address Book BroadWorks Subscribers API
  slug: postman-webex-broadworks-subscribers-api
- collection_type: postman
  name: Webex Admin Address Book BroadWorks Workspaces API
  slug: postman-webex-broadworks-workspaces-api
- collection_type: postman
  name: Webex Admin Address Book Bulk Manage SCIM 2 Users and Groups API
  slug: postman-webex-bulk-manage-scim-2-users-and-groups-api
- collection_type: postman
  name: Webex Admin Address Book Business Hour API
  slug: postman-webex-business-hour-api
- collection_type: postman
  name: Webex Admin Address Book Call Controls API
  slug: postman-webex-call-controls-api
- collection_type: postman
  name: Webex Admin Address Book Call Monitoring API
  slug: postman-webex-call-monitoring-api
- collection_type: postman
  name: Webex Admin Address Book Call Queue Settings with Playlist Settings API
  slug: postman-webex-call-queue-settings-with-playlist-settings-api
- collection_type: postman
  name: Webex Admin Address Book Call Routing API
  slug: postman-webex-call-routing-api
- collection_type: postman
  name: Webex Admin Address Book Call Settings For Me API
  slug: postman-webex-call-settings-for-me-api
- collection_type: postman
  name: Webex Admin Address Book Call Settings For Me Phase 4 API
  slug: postman-webex-call-settings-for-me-phase-4-api
- collection_type: postman
  name: Webex Admin Address Book Call Settings For Me Phase 5 API
  slug: postman-webex-call-settings-for-me-phase-5-api
- collection_type: postman
  name: Webex Admin Address Book Call Settings For Me With UserHub Phase2 API
  slug: postman-webex-call-settings-for-me-with-userhub-phase2-api
- collection_type: postman
  name: Webex Admin Address Book Call Settings For Me With UserHub Phase3 API
  slug: postman-webex-call-settings-for-me-with-userhub-phase3-api
- collection_type: postman
  name: Webex Admin Address Book Callbacks API
  slug: postman-webex-callbacks-api
- collection_type: postman
  name: Webex Admin Address Book Caller Reputation Provider API
  slug: postman-webex-caller-reputation-provider-api
- collection_type: postman
  name: Webex Admin Address Book Calling Service Settings API
  slug: postman-webex-calling-service-settings-api
- collection_type: postman
  name: Webex Admin Address Book Campaign Manager API
  slug: postman-webex-campaign-manager-api
- collection_type: postman
  name: Webex Admin Address Book Captures API
  slug: postman-webex-captures-api
- collection_type: postman
  name: Webex Admin Address Book Chats API
  slug: postman-webex-chats-api
- collection_type: postman
  name: Webex Admin Address Book Classifications API
  slug: postman-webex-classifications-api
- collection_type: postman
  name: Webex Admin Address Book Client Call Settings API
  slug: postman-webex-client-call-settings-api
- collection_type: postman
  name: Webex Admin Address Book Closed Captions API
  slug: postman-webex-closed-captions-api
- collection_type: postman
  name: Webex Admin Address Book Conference Controls API
  slug: postman-webex-conference-controls-api
- collection_type: postman
  name: Webex Admin Address Book Contact List Management API
  slug: postman-webex-contact-list-management-api
- collection_type: postman
  name: Webex Admin Address Book Contact Number API
  slug: postman-webex-contact-number-api
- collection_type: postman
  name: Webex Admin Address Book Contact Service Queue API
  slug: postman-webex-contact-service-queue-api
- collection_type: postman
  name: Webex Admin Address Book Converged Recordings API
  slug: postman-webex-converged-recordings-api
- collection_type: postman
  name: Webex Admin Address Book Data Sources API
  slug: postman-webex-data-sources-api
- collection_type: postman
  name: Webex Admin Address Book DECT Devices Settings API
  slug: postman-webex-dect-devices-settings-api
- collection_type: postman
  name: Webex Admin Address Book Desktop Layout API
  slug: postman-webex-desktop-layout-api
- collection_type: postman
  name: Webex Admin Address Book Desktop Profile API
  slug: postman-webex-desktop-profile-api
- collection_type: postman
  name: Webex Admin Address Book Device Call Settings API
  slug: postman-webex-device-call-settings-api
- collection_type: postman
  name: Webex Admin Address Book Device Call Settings With Device Dynamic Settings API
  slug: postman-webex-device-call-settings-with-device-dynamic-settings-api
- collection_type: postman
  name: Webex Admin Address Book Device Configurations API
  slug: postman-webex-device-configurations-api
- collection_type: postman
  name: Webex Admin Address Book Devices API
  slug: postman-webex-devices-api
- collection_type: postman
  name: Webex Admin Address Book Dial Number API
  slug: postman-webex-dial-number-api
- collection_type: postman
  name: Webex Admin Address Book Dial Plan API
  slug: postman-webex-dial-plan-api
- collection_type: postman
  name: Webex Admin Address Book DNC Management API
  slug: postman-webex-dnc-management-api
- collection_type: postman
  name: Webex Admin Address Book ECM folder linking API
  slug: postman-webex-ecm-folder-linking-api
- collection_type: postman
  name: Webex Admin Address Book Emergency Services Settings API
  slug: postman-webex-emergency-services-settings-api
- collection_type: postman
  name: Webex Admin Address Book Entry Point API
  slug: postman-webex-entry-point-api
- collection_type: postman
  name: Webex Admin Address Book Estimated Wait Time API
  slug: postman-webex-estimated-wait-time-api
- collection_type: postman
  name: Webex Admin Address Book Events API
  slug: postman-webex-events-api
- collection_type: postman
  name: Webex Admin Address Book External Voicemail API
  slug: postman-webex-external-voicemail-api
- collection_type: postman
  name: 'Webex Admin Address Book Features: Announcement Playlist API'
  slug: postman-webex-features-announcement-playlist-api
- collection_type: postman
  name: 'Webex Admin Address Book Features: Announcement Repository API'
  slug: postman-webex-features-announcement-repository-api
- collection_type: postman
  name: 'Webex Admin Address Book Features:  Auto Attendant API'
  slug: postman-webex-features-auto-attendant-api
- collection_type: postman
  name: 'Webex Admin Address Book Features:  Call Park API'
  slug: postman-webex-features-call-park-api
- collection_type: postman
  name: 'Webex Admin Address Book Features:  Call Pickup API'
  slug: postman-webex-features-call-pickup-api
- collection_type: postman
  name: 'Webex Admin Address Book Features:  Call Queue API'
  slug: postman-webex-features-call-queue-api
- collection_type: postman
  name: 'Webex Admin Address Book Features: Call Recording API'
  slug: postman-webex-features-call-recording-api
- collection_type: postman
  name: 'Webex Admin Address Book Features: Customer Assist API'
  slug: postman-webex-features-customer-assist-api
- collection_type: postman
  name: 'Webex Admin Address Book Features: Hot Desking Sign-in via Voice Portal API'
  slug: postman-webex-features-hot-desking-sign-in-via-voice-portal-api
- collection_type: postman
  name: 'Webex Admin Address Book Features:  Hunt Group API'
  slug: postman-webex-features-hunt-group-api
- collection_type: postman
  name: 'Webex Admin Address Book Features: Operating Modes API'
  slug: postman-webex-features-operating-modes-api
- collection_type: postman
  name: 'Webex Admin Address Book Features:  Paging Group API'
  slug: postman-webex-features-paging-group-api
- collection_type: postman
  name: 'Webex Admin Address Book Features: Single Number Reach API'
  slug: postman-webex-features-single-number-reach-api
- collection_type: postman
  name: 'Webex Admin Address Book Features: Virtual Extensions API'
  slug: postman-webex-features-virtual-extensions-api
- collection_type: postman
  name: Webex Admin Address Book Flow API
  slug: postman-webex-flow-api
- collection_type: postman
  name: Webex Admin Address Book Generated Summaries API
  slug: postman-webex-generated-summaries-api
- collection_type: postman
  name: Webex Admin Address Book Global Variables API
  slug: postman-webex-global-variables-api
- collection_type: postman
  name: Webex Admin Address Book Groups API
  slug: postman-webex-groups-api
- collection_type: postman
  name: Webex Admin Address Book Guest Management API
  slug: postman-webex-guest-management-api
- collection_type: postman
  name: Webex Admin Address Book HDS API
  slug: postman-webex-hds-api
- collection_type: postman
  name: Webex Admin Address Book Historical Analytics APIs API
  slug: postman-webex-historical-analytics-apis-api
- collection_type: postman
  name: Webex Admin Address Book Holiday List API
  slug: postman-webex-holiday-list-api
- collection_type: postman
  name: Webex Admin Address Book Hot Desk API
  slug: postman-webex-hot-desk-api
- collection_type: postman
  name: Webex Admin Address Book Hybrid Clusters API
  slug: postman-webex-hybrid-clusters-api
- collection_type: postman
  name: Webex Admin Address Book Hybrid Connectors API
  slug: postman-webex-hybrid-connectors-api
- collection_type: postman
  name: Webex Admin Address Book Identity Organization API
  slug: postman-webex-identity-organization-api
- collection_type: postman
  name: Webex Admin Address Book Invitees API
  slug: postman-webex-invitees-api
- collection_type: postman
  name: Webex Admin Address Book Journey - Customer Identification API API
  slug: postman-webex-journey-customer-identification-api-api
- collection_type: postman
  name: Webex Admin Address Book Journey - Data Ingestion API API
  slug: postman-webex-journey-data-ingestion-api-api
- collection_type: postman
  name: Webex Admin Address Book Journey - Profile Creation & Insights API API
  slug: postman-webex-journey-profile-creation-insights-api-api
- collection_type: postman
  name: Webex Admin Address Book Journey - Subscription API API
  slug: postman-webex-journey-subscription-api-api
- collection_type: postman
  name: Webex Admin Address Book Journey - Trigger Actions API API
  slug: postman-webex-journey-trigger-actions-api-api
- collection_type: postman
  name: Webex Admin Address Book Journey - Workspace management API API
  slug: postman-webex-journey-workspace-management-api-api
- collection_type: postman
  name: Webex Admin Address Book Licenses API
  slug: postman-webex-licenses-api
- collection_type: postman
  name: Webex Admin Address Book Live Monitoring API
  slug: postman-webex-live-monitoring-api
- collection_type: postman
  name: Webex Admin Address Book Location Call Settings API
  slug: postman-webex-location-call-settings-api
- collection_type: postman
  name: 'Webex Admin Address Book Location Call Settings: Call Handling API'
  slug: postman-webex-location-call-settings-call-handling-api
- collection_type: postman
  name: 'Webex Admin Address Book Location Call Settings:  Schedules API'
  slug: postman-webex-location-call-settings-schedules-api
- collection_type: postman
  name: 'Webex Admin Address Book Location Call Settings:  Voicemail API'
  slug: postman-webex-location-call-settings-voicemail-api
- collection_type: postman
  name: Webex Admin Address Book Locations API
  slug: postman-webex-locations-api
- collection_type: postman
  name: Webex Admin Address Book Meeting Polls API
  slug: postman-webex-meeting-polls-api
- collection_type: postman
  name: Webex Admin Address Book Meeting Q and A API
  slug: postman-webex-meeting-q-and-a-api
- collection_type: postman
  name: Webex Admin Address Book Meeting Qualities API
  slug: postman-webex-meeting-qualities-api
- collection_type: postman
  name: Webex Admin Address Book Meetings API
  slug: postman-webex-meetings-api
- collection_type: postman
  name: Webex Admin Address Book Meetings Summary Report API
  slug: postman-webex-meetings-summary-report-api
- collection_type: postman
  name: Webex Admin Address Book Memberships API
  slug: postman-webex-memberships-api
- collection_type: postman
  name: Webex Admin Address Book Messages API
  slug: postman-webex-messages-api
- collection_type: postman
  name: Webex Admin Address Book Mode Management API
  slug: postman-webex-mode-management-api
- collection_type: postman
  name: Webex Admin Address Book Multimedia Profile API
  slug: postman-webex-multimedia-profile-api
- collection_type: postman
  name: Webex Admin Address Book Notification API
  slug: postman-webex-notification-api
- collection_type: postman
  name: Webex Admin Address Book Numbers API
  slug: postman-webex-numbers-api
- collection_type: postman
  name: Webex Admin Address Book Organization Contacts API
  slug: postman-webex-organization-contacts-api
- collection_type: postman
  name: Webex Admin Address Book Organizations API
  slug: postman-webex-organizations-api
- collection_type: postman
  name: Webex Admin Address Book Outdial ANI API
  slug: postman-webex-outdial-ani-api
- collection_type: postman
  name: Webex Admin Address Book Overrides API
  slug: postman-webex-overrides-api
- collection_type: postman
  name: Webex Admin Address Book Participants API
  slug: postman-webex-participants-api
- collection_type: postman
  name: Webex Admin Address Book Partner Administrators API
  slug: postman-webex-partner-administrators-api
- collection_type: postman
  name: Webex Admin Address Book Partner Reports/Templates API
  slug: postman-webex-partner-reports-templates-api
- collection_type: postman
  name: Webex Admin Address Book Partner Tags API
  slug: postman-webex-partner-tags-api
- collection_type: postman
  name: Webex Admin Address Book People API
  slug: postman-webex-people-api
- collection_type: postman
  name: Webex Admin Address Book Preferences API
  slug: postman-webex-preferences-api
- collection_type: postman
  name: Webex Admin Address Book PSTN API
  slug: postman-webex-pstn-api
- collection_type: postman
  name: Webex Admin Address Book Queues API
  slug: postman-webex-queues-api
- collection_type: postman
  name: Webex Admin Address Book Realtime API
  slug: postman-webex-realtime-api
- collection_type: postman
  name: Webex Admin Address Book Recording Report API
  slug: postman-webex-recording-report-api
- collection_type: postman
  name: Webex Admin Address Book Recordings API
  slug: postman-webex-recordings-api
- collection_type: postman
  name: Webex Admin Address Book Report Templates API
  slug: postman-webex-report-templates-api
- collection_type: postman
  name: Webex Admin Address Book Reports API
  slug: postman-webex-reports-api
- collection_type: postman
  name: 'Webex Admin Address Book Reports: Detailed Call History API'
  slug: postman-webex-reports-detailed-call-history-api
- collection_type: postman
  name: Webex Admin Address Book Resource Collection API
  slug: postman-webex-resource-collection-api
- collection_type: postman
  name: Webex Admin Address Book Resource Group Memberships API
  slug: postman-webex-resource-group-memberships-api
- collection_type: postman
  name: Webex Admin Address Book Resource Groups API
  slug: postman-webex-resource-groups-api
- collection_type: postman
  name: Webex Admin Address Book Roles API
  slug: postman-webex-roles-api
- collection_type: postman
  name: Webex Admin Address Book Room Tabs API
  slug: postman-webex-room-tabs-api
- collection_type: postman
  name: Webex Admin Address Book Rooms API
  slug: postman-webex-rooms-api
- collection_type: postman
  name: Webex Admin Address Book SCIM 2 Groups API
  slug: postman-webex-scim-2-groups-api
- collection_type: postman
  name: Webex Admin Address Book SCIM 2 Schemas API
  slug: postman-webex-scim-2-schemas-api
- collection_type: postman
  name: Webex Admin Address Book SCIM 2 Users API
  slug: postman-webex-scim-2-users-api
- collection_type: postman
  name: Webex Admin Address Book Search API
  slug: postman-webex-search-api
- collection_type: postman
  name: Webex Admin Address Book Security Audit Events API
  slug: postman-webex-security-audit-events-api
- collection_type: postman
  name: Webex Admin Address Book Send Activation Email API
  slug: postman-webex-send-activation-email-api
- collection_type: postman
  name: Webex Admin Address Book Service Apps API
  slug: postman-webex-service-apps-api
- collection_type: postman
  name: Webex Admin Address Book Session Types API
  slug: postman-webex-session-types-api
- collection_type: postman
  name: Webex Admin Address Book Settings API
  slug: postman-webex-settings-api
- collection_type: postman
  name: Webex Admin Address Book Site API
  slug: postman-webex-site-api
- collection_type: postman
  name: Webex Admin Address Book Skill API
  slug: postman-webex-skill-api
- collection_type: postman
  name: Webex Admin Address Book Skill Profile API
  slug: postman-webex-skill-profile-api
- collection_type: postman
  name: Webex Admin Address Book slidoSecurePremium API
  slug: postman-webex-slidosecurepremium-api
- collection_type: postman
  name: Webex Admin Address Book Subscriptions API
  slug: postman-webex-subscriptions-api
- collection_type: postman
  name: Webex Admin Address Book Summaries API
  slug: postman-webex-summaries-api
- collection_type: postman
  name: Webex Admin Address Book Tasks API
  slug: postman-webex-tasks-api
- collection_type: postman
  name: Webex Admin Address Book Team API
  slug: postman-webex-team-api
- collection_type: postman
  name: Webex Admin Address Book Team Memberships API
  slug: postman-webex-team-memberships-api
- collection_type: postman
  name: Webex Admin Address Book Teams API
  slug: postman-webex-teams-api
- collection_type: postman
  name: Webex Admin Address Book Telephony API
  slug: postman-webex-telephony-api
- collection_type: postman
  name: Webex Admin Address Book Tracking Codes API
  slug: postman-webex-tracking-codes-api
- collection_type: postman
  name: Webex Admin Address Book Transcripts API
  slug: postman-webex-transcripts-api
- collection_type: postman
  name: Webex Admin Address Book UCM Profile API
  slug: postman-webex-ucm-profile-api
- collection_type: postman
  name: Webex Admin Address Book User Call Settings (1/2) API
  slug: postman-webex-user-call-settings-1-2-api
- collection_type: postman
  name: Webex Admin Address Book User Call Settings (2/2) API
  slug: postman-webex-user-call-settings-2-2-api
- collection_type: postman
  name: Webex Admin Address Book User Profiles API
  slug: postman-webex-user-profiles-api
- collection_type: postman
  name: Webex Admin Address Book Users API
  slug: postman-webex-users-api
- collection_type: postman
  name: Webex Admin Address Book Video Mesh API
  slug: postman-webex-video-mesh-api
- collection_type: postman
  name: Webex Admin Address Book Virtual Line Call Settings API
  slug: postman-webex-virtual-line-call-settings-api
- collection_type: postman
  name: Webex Admin Address Book Webhooks API
  slug: postman-webex-webhooks-api
- collection_type: postman
  name: Webex Admin Address Book Wholesale Billing Reports API
  slug: postman-webex-wholesale-billing-reports-api
- collection_type: postman
  name: Webex Admin Address Book Wholesale Provisioning API
  slug: postman-webex-wholesale-provisioning-api
- collection_type: postman
  name: Webex Admin Address Book Work Types API
  slug: postman-webex-work-types-api
- collection_type: postman
  name: Webex Admin Address Book Workspace Call Settings (1/2) API
  slug: postman-webex-workspace-call-settings-1-2-api
- collection_type: postman
  name: Webex Admin Address Book Workspace Call Settings (2/2) API
  slug: postman-webex-workspace-call-settings-2-2-api
- collection_type: postman
  name: Webex Admin Address Book Workspace Locations API
  slug: postman-webex-workspace-locations-api
- collection_type: postman
  name: Webex Admin Address Book Workspace Metrics API
  slug: postman-webex-workspace-metrics-api
- collection_type: postman
  name: Webex Admin Address Book Workspace Personalization API
  slug: postman-webex-workspace-personalization-api
- collection_type: postman
  name: Webex Admin Address Book Workspaces API
  slug: postman-webex-workspaces-api
- collection_type: postman
  name: Webex Admin Address Book xAPI API
  slug: postman-webex-xapi-api
- collection_type: open
  name: Webex Admin Address Book API
  slug: open-webex-address-book-api
- collection_type: open
  name: Webex Admin Address Book Admin Audit Events API
  slug: open-webex-admin-audit-events-api
- collection_type: open
  name: Webex Admin
  slug: open-webex-admin
- collection_type: open
  name: Webex Admin Address Book Agent Personal Greeting Files API
  slug: open-webex-agent-personal-greeting-files-api
- collection_type: open
  name: Webex Admin Address Book Agent Summaries API
  slug: open-webex-agent-summaries-api
- collection_type: open
  name: Webex Admin Address Book Agent Wellbeing API
  slug: open-webex-agent-wellbeing-api
- collection_type: open
  name: Webex Admin Address Book Agents API
  slug: open-webex-agents-api
- collection_type: open
  name: Webex Admin Address Book AI Feature API
  slug: open-webex-ai-feature-api
- collection_type: open
  name: Webex Admin Address Book API - Domain Management API
  slug: open-webex-api-domain-management-api
- collection_type: open
  name: Webex Admin Address Book Archive Users API
  slug: open-webex-archive-users-api
- collection_type: open
  name: Webex Admin Address Book Attachment Actions API
  slug: open-webex-attachment-actions-api
- collection_type: open
  name: Webex Admin Address Book Audio Files API
  slug: open-webex-audio-files-api
- collection_type: open
  name: Webex Admin Address Book Authorizations API
  slug: open-webex-authorizations-api
- collection_type: open
  name: Webex Admin Address Book Auto CSAT API
  slug: open-webex-auto-csat-api
- collection_type: open
  name: Webex Admin Address Book Auxiliary Code API
  slug: open-webex-auxiliary-code-api
- collection_type: open
  name: Webex Admin Address Book Beta Call Settings For Me With Userhub Phase1 API
  slug: open-webex-beta-call-settings-for-me-with-userhub-phase1-api
- collection_type: open
  name: Webex Admin Address Book Beta Device Call Settings With Dynamic Device Settings API
  slug: open-webex-beta-device-call-settings-with-dynamic-device-settings-api
- collection_type: open
  name: Webex Admin Address Book Beta Settings Features For Barge-In API
  slug: open-webex-beta-settings-features-for-barge-in-api
- collection_type: open
  name: Webex Admin Address Book BroadWorks Billing Reports API
  slug: open-webex-broadworks-billing-reports-api
- collection_type: open
  name: Webex Admin Address Book BroadWorks Enterprises API
  slug: open-webex-broadworks-enterprises-api
- collection_type: open
  name: Webex Admin Address Book BroadWorks Subscribers API
  slug: open-webex-broadworks-subscribers-api
- collection_type: open
  name: Webex Admin Address Book BroadWorks Workspaces API
  slug: open-webex-broadworks-workspaces-api
- collection_type: open
  name: Webex Broadworks Calling
  slug: open-webex-broadworks
- collection_type: open
  name: Webex Admin Address Book Bulk Manage SCIM 2 Users and Groups API
  slug: open-webex-bulk-manage-scim-2-users-and-groups-api
- collection_type: open
  name: Webex Admin Address Book Business Hour API
  slug: open-webex-business-hour-api
- collection_type: open
  name: Webex Admin Address Book Call Controls API
  slug: open-webex-call-controls-api
- collection_type: open
  name: Webex Admin Address Book Call Monitoring API
  slug: open-webex-call-monitoring-api
- collection_type: open
  name: Webex Admin Address Book Call Queue Settings with Playlist Settings API
  slug: open-webex-call-queue-settings-with-playlist-settings-api
- collection_type: open
  name: Webex Admin Address Book Call Routing API
  slug: open-webex-call-routing-api
- collection_type: open
  name: Webex Admin Address Book Call Settings For Me API
  slug: open-webex-call-settings-for-me-api
- collection_type: open
  name: Webex Admin Address Book Call Settings For Me Phase 4 API
  slug: open-webex-call-settings-for-me-phase-4-api
- collection_type: open
  name: Webex Admin Address Book Call Settings For Me Phase 5 API
  slug: open-webex-call-settings-for-me-phase-5-api
- collection_type: open
  name: Webex Admin Address Book Call Settings For Me With UserHub Phase2 API
  slug: open-webex-call-settings-for-me-with-userhub-phase2-api
- collection_type: open
  name: Webex Admin Address Book Call Settings For Me With UserHub Phase3 API
  slug: open-webex-call-settings-for-me-with-userhub-phase3-api
- collection_type: open
  name: Webex Admin Address Book Callbacks API
  slug: open-webex-callbacks-api
- collection_type: open
  name: Webex Admin Address Book Caller Reputation Provider API
  slug: open-webex-caller-reputation-provider-api
- collection_type: open
  name: Webex Admin Address Book Calling Service Settings API
  slug: open-webex-calling-service-settings-api
- collection_type: open
  name: Webex Admin Address Book Campaign Manager API
  slug: open-webex-campaign-manager-api
- collection_type: open
  name: Webex Admin Address Book Captures API
  slug: open-webex-captures-api
- collection_type: open
  name: Webex Admin Address Book Chats API
  slug: open-webex-chats-api
- collection_type: open
  name: Webex Admin Address Book Classifications API
  slug: open-webex-classifications-api
- collection_type: open
  name: Webex Admin Address Book Client Call Settings API
  slug: open-webex-client-call-settings-api
- collection_type: open
  name: Webex Admin Address Book Closed Captions API
  slug: open-webex-closed-captions-api
- collection_type: open
  name: Webex Cloud Calling
  slug: open-webex-cloud-calling
- collection_type: open
  name: Webex Admin Address Book Conference Controls API
  slug: open-webex-conference-controls-api
- collection_type: open
  name: Webex Contact Center
  slug: open-webex-contact-center
- collection_type: open
  name: Webex Admin Address Book Contact List Management API
  slug: open-webex-contact-list-management-api
- collection_type: open
  name: Webex Admin Address Book Contact Number API
  slug: open-webex-contact-number-api
- collection_type: open
  name: Webex Admin Address Book Contact Service Queue API
  slug: open-webex-contact-service-queue-api
- collection_type: open
  name: Webex Admin Address Book Converged Recordings API
  slug: open-webex-converged-recordings-api
- collection_type: open
  name: Webex Admin Address Book Data Sources API
  slug: open-webex-data-sources-api
- collection_type: open
  name: Webex Admin Address Book DECT Devices Settings API
  slug: open-webex-dect-devices-settings-api
- collection_type: open
  name: Webex Admin Address Book Desktop Layout API
  slug: open-webex-desktop-layout-api
- collection_type: open
  name: Webex Admin Address Book Desktop Profile API
  slug: open-webex-desktop-profile-api
- collection_type: open
  name: Webex Admin Address Book Device Call Settings API
  slug: open-webex-device-call-settings-api
- collection_type: open
  name: Webex Admin Address Book Device Call Settings With Device Dynamic Settings API
  slug: open-webex-device-call-settings-with-device-dynamic-settings-api
- collection_type: open
  name: Webex Admin Address Book Device Configurations API
  slug: open-webex-device-configurations-api
- collection_type: open
  name: Webex Device
  slug: open-webex-device
- collection_type: open
  name: Webex Admin Address Book Devices API
  slug: open-webex-devices-api
- collection_type: open
  name: Webex Admin Address Book Dial Number API
  slug: open-webex-dial-number-api
- collection_type: open
  name: Webex Admin Address Book Dial Plan API
  slug: open-webex-dial-plan-api
- collection_type: open
  name: Webex Admin Address Book DNC Management API
  slug: open-webex-dnc-management-api
- collection_type: open
  name: Webex Admin Address Book ECM folder linking API
  slug: open-webex-ecm-folder-linking-api
- collection_type: open
  name: Webex Admin Address Book Emergency Services Settings API
  slug: open-webex-emergency-services-settings-api
- collection_type: open
  name: Webex Admin Address Book Entry Point API
  slug: open-webex-entry-point-api
- collection_type: open
  name: Webex Admin Address Book Estimated Wait Time API
  slug: open-webex-estimated-wait-time-api
- collection_type: open
  name: Webex Admin Address Book Events API
  slug: open-webex-events-api
- collection_type: open
  name: Webex Admin Address Book External Voicemail API
  slug: open-webex-external-voicemail-api
- collection_type: open
  name: 'Webex Admin Address Book Features: Announcement Playlist API'
  slug: open-webex-features-announcement-playlist-api
- collection_type: open
  name: 'Webex Admin Address Book Features: Announcement Repository API'
  slug: open-webex-features-announcement-repository-api
- collection_type: open
  name: 'Webex Admin Address Book Features:  Auto Attendant API'
  slug: open-webex-features-auto-attendant-api
- collection_type: open
  name: 'Webex Admin Address Book Features:  Call Park API'
  slug: open-webex-features-call-park-api
- collection_type: open
  name: 'Webex Admin Address Book Features:  Call Pickup API'
  slug: open-webex-features-call-pickup-api
- collection_type: open
  name: 'Webex Admin Address Book Features:  Call Queue API'
  slug: open-webex-features-call-queue-api
- collection_type: open
  name: 'Webex Admin Address Book Features: Call Recording API'
  slug: open-webex-features-call-recording-api
- collection_type: open
  name: 'Webex Admin Address Book Features: Customer Assist API'
  slug: open-webex-features-customer-assist-api
- collection_type: open
  name: 'Webex Admin Address Book Features: Hot Desking Sign-in via Voice Portal API'
  slug: open-webex-features-hot-desking-sign-in-via-voice-portal-api
- collection_type: open
  name: 'Webex Admin Address Book Features:  Hunt Group API'
  slug: open-webex-features-hunt-group-api
- collection_type: open
  name: 'Webex Admin Address Book Features: Operating Modes API'
  slug: open-webex-features-operating-modes-api
- collection_type: open
  name: 'Webex Admin Address Book Features:  Paging Group API'
  slug: open-webex-features-paging-group-api
- collection_type: open
  name: 'Webex Admin Address Book Features: Single Number Reach API'
  slug: open-webex-features-single-number-reach-api
- collection_type: open
  name: 'Webex Admin Address Book Features: Virtual Extensions API'
  slug: open-webex-features-virtual-extensions-api
- collection_type: open
  name: Webex Admin Address Book Flow API
  slug: open-webex-flow-api
- collection_type: open
  name: Webex Admin Address Book Generated Summaries API
  slug: open-webex-generated-summaries-api
- collection_type: open
  name: Webex Admin Address Book Global Variables API
  slug: open-webex-global-variables-api
- collection_type: open
  name: Webex Admin Address Book Groups API
  slug: open-webex-groups-api
- collection_type: open
  name: Webex Admin Address Book Guest Management API
  slug: open-webex-guest-management-api
- collection_type: open
  name: Webex Admin Address Book HDS API
  slug: open-webex-hds-api
- collection_type: open
  name: Webex Admin Address Book Historical Analytics APIs API
  slug: open-webex-historical-analytics-apis-api
- collection_type: open
  name: Webex Admin Address Book Holiday List API
  slug: open-webex-holiday-list-api
- collection_type: open
  name: Webex Admin Address Book Hot Desk API
  slug: open-webex-hot-desk-api
- collection_type: open
  name: Webex Admin Address Book Hybrid Clusters API
  slug: open-webex-hybrid-clusters-api
- collection_type: open
  name: Webex Admin Address Book Hybrid Connectors API
  slug: open-webex-hybrid-connectors-api
- collection_type: open
  name: Webex Admin Address Book Identity Organization API
  slug: open-webex-identity-organization-api
- collection_type: open
  name: Webex Admin Address Book Invitees API
  slug: open-webex-invitees-api
- collection_type: open
  name: Webex Admin Address Book Journey - Customer Identification API API
  slug: open-webex-journey-customer-identification-api-api
- collection_type: open
  name: Webex Admin Address Book Journey - Data Ingestion API API
  slug: open-webex-journey-data-ingestion-api-api
- collection_type: open
  name: Webex Admin Address Book Journey - Profile Creation & Insights API API
  slug: open-webex-journey-profile-creation-insights-api-api
- collection_type: open
  name: Webex Admin Address Book Journey - Subscription API API
  slug: open-webex-journey-subscription-api-api
- collection_type: open
  name: Webex Admin Address Book Journey - Trigger Actions API API
  slug: open-webex-journey-trigger-actions-api-api
- collection_type: open
  name: Webex Admin Address Book Journey - Workspace management API API
  slug: open-webex-journey-workspace-management-api-api
- collection_type: open
  name: Webex Admin Address Book Licenses API
  slug: open-webex-licenses-api
- collection_type: open
  name: Webex Admin Address Book Live Monitoring API
  slug: open-webex-live-monitoring-api
- collection_type: open
  name: Webex Admin Address Book Location Call Settings API
  slug: open-webex-location-call-settings-api
- collection_type: open
  name: 'Webex Admin Address Book Location Call Settings: Call Handling API'
  slug: open-webex-location-call-settings-call-handling-api
- collection_type: open
  name: 'Webex Admin Address Book Location Call Settings:  Schedules API'
  slug: open-webex-location-call-settings-schedules-api
- collection_type: open
  name: 'Webex Admin Address Book Location Call Settings:  Voicemail API'
  slug: open-webex-location-call-settings-voicemail-api
- collection_type: open
  name: Webex Admin Address Book Locations API
  slug: open-webex-locations-api
- collection_type: open
  name: Webex Admin Address Book Meeting Polls API
  slug: open-webex-meeting-polls-api
- collection_type: open
  name: Webex Admin Address Book Meeting Q and A API
  slug: open-webex-meeting-q-and-a-api
- collection_type: open
  name: Webex Admin Address Book Meeting Qualities API
  slug: open-webex-meeting-qualities-api
- collection_type: open
  name: Webex Meetings
  slug: open-webex-meeting
- collection_type: open
  name: Webex Admin Address Book Meetings API
  slug: open-webex-meetings-api
- collection_type: open
  name: Webex Admin Address Book Meetings Summary Report API
  slug: open-webex-meetings-summary-report-api
- collection_type: open
  name: Webex Admin Address Book Memberships API
  slug: open-webex-memberships-api
- collection_type: open
  name: Webex Admin Address Book Messages API
  slug: open-webex-messages-api
- collection_type: open
  name: Webex Messaging
  slug: open-webex-messaging
- collection_type: open
  name: Webex Admin Address Book Mode Management API
  slug: open-webex-mode-management-api
- collection_type: open
  name: Webex Admin Address Book Multimedia Profile API
  slug: open-webex-multimedia-profile-api
- collection_type: open
  name: Webex Admin Address Book Notification API
  slug: open-webex-notification-api
- collection_type: open
  name: Webex Admin Address Book Numbers API
  slug: open-webex-numbers-api
- collection_type: open
  name: Webex Admin Address Book Organization Contacts API
  slug: open-webex-organization-contacts-api
- collection_type: open
  name: Webex Admin Address Book Organizations API
  slug: open-webex-organizations-api
- collection_type: open
  name: Webex Admin Address Book Outdial ANI API
  slug: open-webex-outdial-ani-api
- collection_type: open
  name: Webex Admin Address Book Overrides API
  slug: open-webex-overrides-api
- collection_type: open
  name: Webex Admin Address Book Participants API
  slug: open-webex-participants-api
- collection_type: open
  name: Webex Admin Address Book Partner Administrators API
  slug: open-webex-partner-administrators-api
- collection_type: open
  name: Webex Admin Address Book Partner Reports/Templates API
  slug: open-webex-partner-reports-templates-api
- collection_type: open
  name: Webex Admin Address Book Partner Tags API
  slug: open-webex-partner-tags-api
- collection_type: open
  name: Webex Admin Address Book People API
  slug: open-webex-people-api
- collection_type: open
  name: Webex Admin Address Book Preferences API
  slug: open-webex-preferences-api
- collection_type: open
  name: Webex Admin Address Book PSTN API
  slug: open-webex-pstn-api
- collection_type: open
  name: Webex Admin Address Book Queues API
  slug: open-webex-queues-api
- collection_type: open
  name: Webex Admin Address Book Realtime API
  slug: open-webex-realtime-api
- collection_type: open
  name: Webex Admin Address Book Recording Report API
  slug: open-webex-recording-report-api
- collection_type: open
  name: Webex Admin Address Book Recordings API
  slug: open-webex-recordings-api
- collection_type: open
  name: Webex Admin Address Book Report Templates API
  slug: open-webex-report-templates-api
- collection_type: open
  name: Webex Admin Address Book Reports API
  slug: open-webex-reports-api
- collection_type: open
  name: 'Webex Admin Address Book Reports: Detailed Call History API'
  slug: open-webex-reports-detailed-call-history-api
- collection_type: open
  name: Webex Admin Address Book Resource Collection API
  slug: open-webex-resource-collection-api
- collection_type: open
  name: Webex Admin Address Book Resource Group Memberships API
  slug: open-webex-resource-group-memberships-api
- collection_type: open
  name: Webex Admin Address Book Resource Groups API
  slug: open-webex-resource-groups-api
- collection_type: open
  name: Webex Admin Address Book Roles API
  slug: open-webex-roles-api
- collection_type: open
  name: Webex Admin Address Book Room Tabs API
  slug: open-webex-room-tabs-api
- collection_type: open
  name: Webex Admin Address Book Rooms API
  slug: open-webex-rooms-api
- collection_type: open
  name: Webex Admin Address Book SCIM 2 Groups API
  slug: open-webex-scim-2-groups-api
- collection_type: open
  name: Webex Admin Address Book SCIM 2 Schemas API
  slug: open-webex-scim-2-schemas-api
- collection_type: open
  name: Webex Admin Address Book SCIM 2 Users API
  slug: open-webex-scim-2-users-api
- collection_type: open
  name: Webex Admin Address Book Search API
  slug: open-webex-search-api
- collection_type: open
  name: Webex Admin Address Book Security Audit Events API
  slug: open-webex-security-audit-events-api
- collection_type: open
  name: Webex Admin Address Book Send Activation Email API
  slug: open-webex-send-activation-email-api
- collection_type: open
  name: Webex Admin Address Book Service Apps API
  slug: open-webex-service-apps-api
- collection_type: open
  name: Webex Admin Address Book Session Types API
  slug: open-webex-session-types-api
- collection_type: open
  name: Webex Admin Address Book Settings API
  slug: open-webex-settings-api
- collection_type: open
  name: Webex Admin Address Book Site API
  slug: open-webex-site-api
- collection_type: open
  name: Webex Admin Address Book Skill API
  slug: open-webex-skill-api
- collection_type: open
  name: Webex Admin Address Book Skill Profile API
  slug: open-webex-skill-profile-api
- collection_type: open
  name: Webex Admin Address Book slidoSecurePremium API
  slug: open-webex-slidosecurepremium-api
- collection_type: open
  name: Webex Admin Address Book Subscriptions API
  slug: open-webex-subscriptions-api
- collection_type: open
  name: Webex Admin Address Book Summaries API
  slug: open-webex-summaries-api
- collection_type: open
  name: Webex Admin Address Book Tasks API
  slug: open-webex-tasks-api
- collection_type: open
  name: Webex Admin Address Book Team API
  slug: open-webex-team-api
- collection_type: open
  name: Webex Admin Address Book Team Memberships API
  slug: open-webex-team-memberships-api
- collection_type: open
  name: Webex Admin Address Book Teams API
  slug: open-webex-teams-api
- collection_type: open
  name: Webex Admin Address Book Telephony API
  slug: open-webex-telephony-api
- collection_type: open
  name: Webex Admin Address Book Tracking Codes API
  slug: open-webex-tracking-codes-api
- collection_type: open
  name: Webex Admin Address Book Transcripts API
  slug: open-webex-transcripts-api
- collection_type: open
  name: Webex Admin Address Book UCM Profile API
  slug: open-webex-ucm-profile-api
- collection_type: open
  name: Webex for UCM
  slug: open-webex-ucm
- collection_type: open
  name: Webex Admin Address Book User Call Settings (1/2) API
  slug: open-webex-user-call-settings-1-2-api
- collection_type: open
  name: Webex Admin Address Book User Call Settings (2/2) API
  slug: open-webex-user-call-settings-2-2-api
- collection_type: open
  name: Webex Admin Address Book User Profiles API
  slug: open-webex-user-profiles-api
- collection_type: open
  name: Webex Admin Address Book Users API
  slug: open-webex-users-api
- collection_type: open
  name: Webex Admin Address Book Video Mesh API
  slug: open-webex-video-mesh-api
- collection_type: open
  name: Webex Admin Address Book Virtual Line Call Settings API
  slug: open-webex-virtual-line-call-settings-api
- collection_type: open
  name: Webex Admin Address Book Webhooks API
  slug: open-webex-webhooks-api
- collection_type: open
  name: Webex Admin Address Book Wholesale Billing Reports API
  slug: open-webex-wholesale-billing-reports-api
- collection_type: open
  name: Webex Admin Address Book Wholesale Provisioning API
  slug: open-webex-wholesale-provisioning-api
- collection_type: open
  name: Webex Wholesale
  slug: open-webex-wholesale
- collection_type: open
  name: Webex Admin Address Book Work Types API
  slug: open-webex-work-types-api
- collection_type: open
  name: Webex Admin Address Book Workspace Call Settings (1/2) API
  slug: open-webex-workspace-call-settings-1-2-api
- collection_type: open
  name: Webex Admin Address Book Workspace Call Settings (2/2) API
  slug: open-webex-workspace-call-settings-2-2-api
- collection_type: open
  name: Webex Admin Address Book Workspace Locations API
  slug: open-webex-workspace-locations-api
- collection_type: open
  name: Webex Admin Address Book Workspace Metrics API
  slug: open-webex-workspace-metrics-api
- collection_type: open
  name: Webex Admin Address Book Workspace Personalization API
  slug: open-webex-workspace-personalization-api
- collection_type: open
  name: Webex Admin Address Book Workspaces API
  slug: open-webex-workspaces-api
- collection_type: open
  name: Webex Admin Address Book xAPI API
  slug: open-webex-xapi-api
common:
- group: other
  href: https://artifacts.apis.io/webex/overlays/webex-activities-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/webex-activities-api-phrasing-overlay.yaml
- group: build
  href: https://artifacts.apis.io/webex/packages/webex-packages.yml
  title: ''
  type: Packages
  url: packages/webex-packages.yml
- group: build
  href: https://artifacts.apis.io/webex/integrations/webex-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/webex-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/webex/finops/webex-finops.yml
  title: ''
  type: FinOps
  url: finops/webex-finops.yml
- group: operate
  href: https://artifacts.apis.io/webex/rate-limits/webex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/webex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/webex/plans/webex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webex-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/webex/rules/webex-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/webex-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/webex/rules/webex-rules.yml
  title: ''
  type: Spectral
  url: rules/webex-rules.yml
- group: design
  href: https://artifacts.apis.io/webex/rules/webex-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/webex-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/webex/json-ld/webex-wholesale-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webex-wholesale-context.jsonld
- group: design
  href: https://artifacts.apis.io/webex/json-ld/webex-ucm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webex-ucm-context.jsonld
- group: design
  href: https://artifacts.apis.io/webex/json-ld/webex-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webex-context.jsonld
- group: design
  href: https://artifacts.apis.io/webex/json-ld/webex-contact-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webex-contact-context.jsonld
- group: design
  href: https://artifacts.apis.io/webex/json-ld/webex-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webex-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/webex/json-ld/webex-broadworks-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webex-broadworks-context.jsonld
- group: agent
  href: https://artifacts.apis.io/webex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/webex/asyncapi/webex-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/webex-webhooks.yml
- group: design
  href: https://artifacts.apis.io/webex/data-model/webex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/webex-data-model.yml
- group: operate
  href: https://artifacts.apis.io/webex/changelog/webex-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/webex-changelog.yml
- group: design
  href: https://artifacts.apis.io/webex/conventions/webex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/webex-conventions.yml
- group: operate
  href: https://artifacts.apis.io/webex/lifecycle/webex-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/webex-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/webex/lifecycle/webex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/webex-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/webex/errors/webex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/webex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/webex/conformance/webex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webex-conformance.yml
- group: agent
  href: https://artifacts.apis.io/webex/llms/webex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webex-llms.txt
- group: auth
  href: https://artifacts.apis.io/webex/well-known/webex-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/webex-www-security.txt
- group: agent
  href: https://artifacts.apis.io/webex/well-known/webex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webex-well-known.yml
- group: other
  href: https://artifacts.apis.io/webex/hosts/webex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webex-hosts.yml
- group: other
  href: https://artifacts.apis.io/webex/vendors/webex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/webex-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://webex.com
- group: other
  href: https://artifacts.apis.io/webex/capabilities/webex-capability-edges.yml
  title: Webex Business Capability Map
  type: CapabilityMap
  url: capabilities/webex-capability-edges.yml
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/webex/overview
- group: agent
  href: https://artifacts.apis.io/webex/agentic-access/webex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/webex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/webex/security/webex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/webex/authentication/webex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/webex-authentication.yml
- group: auth
  href: https://artifacts.apis.io/webex/scopes/webex-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/webex-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/webex
- group: start
  title: Webex Developer Portal
  type: Portal
  url: https://developer.webex.com/
- group: start
  title: Getting Started with Webex APIs
  type: GettingStarted
  url: https://developer.webex.com/docs/getting-started
- group: auth
  title: Webex Authentication
  type: Authentication
  url: https://developer.webex.com/docs/authentication
- group: build
  title: JavaScript SDK
  type: SDKs
  url: https://github.com/webex/webex-js-sdk
- group: build
  title: iOS SDK
  type: SDKs
  url: https://github.com/webex/webex-ios-sdk
- group: build
  title: Android SDK
  type: SDKs
  url: https://github.com/webex/webex-android-sdk
- group: company
  title: Webex Developer Blog
  type: Blog
  url: https://developer.webex.com/blog
- group: operate
  title: Webex Status
  type: StatusPage
  url: https://status.webex.com
- group: operate
  title: Webex Developer Support
  type: Support
  url: https://developer.webex.com/support
- group: commercial
  title: Webex Terms of Service
  type: TermsOfService
  url: https://www.cisco.com/c/en/us/about/legal/terms-conditions.html
- group: commercial
  title: Webex Privacy Policy
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
- group: operate
  title: Webex Rate Limits
  type: RateLimits
  url: https://developer.webex.com/docs/rate-limiting
- group: build
  title: Webex GitHub Organization
  type: GitHubOrganization
  url: https://github.com/webex
- group: build
  title: Webex OpenAPI Specifications
  type: GitHubRepository
  url: https://github.com/webex/webex-openapi-specs
- group: design
  href: https://artifacts.apis.io/webex/rules/webex-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/webex-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/webex/vocabulary/webex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/webex-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/webex/json-ld/webex-messaging-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webex-messaging-context.jsonld
- group: design
  href: https://artifacts.apis.io/webex/json-ld/webex-meeting-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webex-meeting-context.jsonld
- group: design
  href: https://artifacts.apis.io/webex/json-ld/webex-admin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webex-admin-context.jsonld
- group: design
  href: https://artifacts.apis.io/webex/json-ld/webex-device-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webex-device-context.jsonld
- group: other
  title: Cisco Collaboration Hybrid Solutions
  type: Subsidiary
  url: https://apis.io/providers/cisco-collaboration-hybrid-solutions/
- group: other
  title: Cisco Control Hub
  type: Subsidiary
  url: https://apis.io/providers/cisco-control-hub/
- group: other
  title: Cisco Directory Connector
  type: Subsidiary
  url: https://apis.io/providers/cisco-directory-connector/
- group: other
  title: Cisco Expressway
  type: Subsidiary
  url: https://apis.io/providers/cisco-expressway/
- group: other
  title: Cisco Webex Meetings
  type: Subsidiary
  url: https://apis.io/providers/cisco-webex-meetings/
- group: commercial
  href: https://artifacts.apis.io/webex/terms/webex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/webex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/webex/eligibility/webex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/webex-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/webex/ai-preferences/webex-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/webex-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/webex/data-license/webex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/webex-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/webex/webex-skills
created: '2025-02-06'
description: Cisco Webex is a comprehensive collaboration platform offering APIs for messaging, meetings, calling, devices, and contact center workflows. The Webex Developer Platform enables developers to build integrations, bots, embedded apps, and automations using REST APIs, SDKs, and webhooks. Webex supports OAuth 2.0 authentication and provides separate API surfaces for messaging, video conferencing, cloud calling, admin management, and more.
examples:
- key_count: 2
  name: Admin Acd Object Device Example
  slug: admin-acd-object-device-example
- key_count: 2
  name: Admin Acd Object Example
  slug: admin-acd-object-example
- key_count: 3
  name: Admin Admin Batch Start Job Object Location Customizations Example
  slug: admin-admin-batch-start-job-object-location-customizations-example
- key_count: 4
  name: Admin Audio Codec Priority Object Device Example
  slug: admin-audio-codec-priority-object-device-example
- key_count: 4
  name: Admin Audio Codec Priority Object Example
  slug: admin-audio-codec-priority-object-example
- key_count: 2
  name: Admin Bluetooth Object Device Example
  slug: admin-bluetooth-object-device-example
- key_count: 5
  name: Admin Bluetooth Object Example
  slug: admin-bluetooth-object-example
- key_count: 2
  name: Broadworks Acd Object Device Example
  slug: broadworks-acd-object-device-example
- key_count: 2
  name: Broadworks Acd Object Example
  slug: broadworks-acd-object-example
- key_count: 3
  name: Broadworks Admin Batch Start Job Object Location Customizations Example
  slug: broadworks-admin-batch-start-job-object-location-customizations-example
- key_count: 4
  name: Broadworks Audio Codec Priority Object Device Example
  slug: broadworks-audio-codec-priority-object-device-example
- key_count: 4
  name: Broadworks Audio Codec Priority Object Example
  slug: broadworks-audio-codec-priority-object-example
- key_count: 2
  name: Broadworks Bluetooth Object Device Example
  slug: broadworks-bluetooth-object-device-example
- key_count: 5
  name: Broadworks Bluetooth Object Example
  slug: broadworks-bluetooth-object-example
- key_count: 2
  name: Cloud Calling Acd Object Device Example
  slug: cloud-calling-acd-object-device-example
- key_count: 2
  name: Cloud Calling Acd Object Example
  slug: cloud-calling-acd-object-example
- key_count: 3
  name: Cloud Calling Admin Batch Start Job Object Location Customizations Example
  slug: cloud-calling-admin-batch-start-job-object-location-customizations-example
- key_count: 4
  name: Cloud Calling Audio Codec Priority Object Device Example
  slug: cloud-calling-audio-codec-priority-object-device-example
- key_count: 4
  name: Cloud Calling Audio Codec Priority Object Example
  slug: cloud-calling-audio-codec-priority-object-example
- key_count: 2
  name: Cloud Calling Bluetooth Object Device Example
  slug: cloud-calling-bluetooth-object-device-example
- key_count: 5
  name: Cloud Calling Bluetooth Object Example
  slug: cloud-calling-bluetooth-object-example
- key_count: 2
  name: Contact Center Acd Object Device Example
  slug: contact-center-acd-object-device-example
- key_count: 2
  name: Contact Center Acd Object Example
  slug: contact-center-acd-object-example
- key_count: 3
  name: Contact Center Admin Batch Start Job Object Location Customizations Example
  slug: contact-center-admin-batch-start-job-object-location-customizations-example
- key_count: 4
  name: Contact Center Audio Codec Priority Object Device Example
  slug: contact-center-audio-codec-priority-object-device-example
- key_count: 4
  name: Contact Center Audio Codec Priority Object Example
  slug: contact-center-audio-codec-priority-object-example
- key_count: 2
  name: Contact Center Bluetooth Object Device Example
  slug: contact-center-bluetooth-object-device-example
- key_count: 5
  name: Contact Center Bluetooth Object Example
  slug: contact-center-bluetooth-object-example
- key_count: 2
  name: Device Acd Object Device Example
  slug: device-acd-object-device-example
- key_count: 2
  name: Device Acd Object Example
  slug: device-acd-object-example
- key_count: 3
  name: Device Admin Batch Start Job Object Location Customizations Example
  slug: device-admin-batch-start-job-object-location-customizations-example
- key_count: 4
  name: Device Audio Codec Priority Object Device Example
  slug: device-audio-codec-priority-object-device-example
- key_count: 4
  name: Device Audio Codec Priority Object Example
  slug: device-audio-codec-priority-object-example
- key_count: 2
  name: Device Bluetooth Object Device Example
  slug: device-bluetooth-object-device-example
- key_count: 5
  name: Device Bluetooth Object Example
  slug: device-bluetooth-object-example
- key_count: 2
  name: Meeting Acd Object Device Example
  slug: meeting-acd-object-device-example
- key_count: 2
  name: Meeting Acd Object Example
  slug: meeting-acd-object-example
- key_count: 3
  name: Meeting Admin Batch Start Job Object Location Customizations Example
  slug: meeting-admin-batch-start-job-object-location-customizations-example
- key_count: 4
  name: Meeting Audio Codec Priority Object Device Example
  slug: meeting-audio-codec-priority-object-device-example
- key_count: 4
  name: Meeting Audio Codec Priority Object Example
  slug: meeting-audio-codec-priority-object-example
- key_count: 2
  name: Meeting Bluetooth Object Device Example
  slug: meeting-bluetooth-object-device-example
- key_count: 5
  name: Meeting Bluetooth Object Example
  slug: meeting-bluetooth-object-example
- key_count: 2
  name: Messaging Acd Object Device Example
  slug: messaging-acd-object-device-example
- key_count: 2
  name: Messaging Acd Object Example
  slug: messaging-acd-object-example
- key_count: 3
  name: Messaging Admin Batch Start Job Object Location Customizations Example
  slug: messaging-admin-batch-start-job-object-location-customizations-example
- key_count: 4
  name: Messaging Audio Codec Priority Object Device Example
  slug: messaging-audio-codec-priority-object-device-example
- key_count: 4
  name: Messaging Audio Codec Priority Object Example
  slug: messaging-audio-codec-priority-object-example
- key_count: 2
  name: Messaging Bluetooth Object Device Example
  slug: messaging-bluetooth-object-device-example
- key_count: 5
  name: Messaging Bluetooth Object Example
  slug: messaging-bluetooth-object-example
- key_count: 2
  name: Ucm Acd Object Device Example
  slug: ucm-acd-object-device-example
- key_count: 2
  name: Ucm Acd Object Example
  slug: ucm-acd-object-example
- key_count: 3
  name: Ucm Admin Batch Start Job Object Location Customizations Example
  slug: ucm-admin-batch-start-job-object-location-customizations-example
- key_count: 4
  name: Ucm Audio Codec Priority Object Device Example
  slug: ucm-audio-codec-priority-object-device-example
- key_count: 4
  name: Ucm Audio Codec Priority Object Example
  slug: ucm-audio-codec-priority-object-example
- key_count: 2
  name: Ucm Bluetooth Object Device Example
  slug: ucm-bluetooth-object-device-example
- key_count: 5
  name: Ucm Bluetooth Object Example
  slug: ucm-bluetooth-object-example
- key_count: 6
  name: Webex Add A Handset To A Dect Network Example
  slug: webex-add-a-handset-to-a-dect-network-example
- key_count: 6
  name: Webex Add A List Of Handsets To A Dect Network Example
  slug: webex-add-a-list-of-handsets-to-a-dect-network-example
- key_count: 6
  name: Webex Add A New Event For Persons Schedule Example
  slug: webex-add-a-new-event-for-persons-schedule-example
- key_count: 6
  name: Webex Add Participant Example
  slug: webex-add-participant-example
- key_count: 6
  name: Webex Add Phone Numbers To A Location Example
  slug: webex-add-phone-numbers-to-a-location-example
- key_count: 6
  name: Webex Addemergencyaddresstolocation Example
  slug: webex-addemergencyaddresstolocation-example
- key_count: 6
  name: Webex Addphonenumberassinglenumberreach Example
  slug: webex-addphonenumberassinglenumberreach-example
- key_count: 6
  name: Webex Addphonenumbertodnclist Example
  slug: webex-addphonenumbertodnclist-example
- key_count: 6
  name: Webex Addphonenumbertomycallblocklist Example
  slug: webex-addphonenumbertomycallblocklist-example
- key_count: 6
  name: Webex Admingetmeetingbyid Example
  slug: webex-admingetmeetingbyid-example
- key_count: 6
  name: Webex Adminlistmeetings Example
  slug: webex-adminlistmeetings-example
- key_count: 6
  name: Webex Admit Participants Example
  slug: webex-admit-participants-example
- key_count: 6
  name: Webex Answer Example
  slug: webex-answer-example
- key_count: 6
  name: Webex Answerbymemberid Example
  slug: webex-answerbymemberid-example
- key_count: 6
  name: Webex Applylinekeytemplate Example
  slug: webex-applylinekeytemplate-example
- key_count: 6
  name: Webex Assign Licenses To Users Example
  slug: webex-assign-licenses-to-users-example
- key_count: 6
  name: Webex Assignlistoffeaturestoausermodemanagement Example
  slug: webex-assignlistoffeaturestoausermodemanagement-example
- key_count: 6
  name: Webex Assignorunassignnumberstoaperson Example
  slug: webex-assignorunassignnumberstoaperson-example
- key_count: 6
  name: Webex Bargein Example
  slug: webex-bargein-example
- key_count: 6
  name: Webex Batch Refresh Personal Meeting Room Id Example
  slug: webex-batch-refresh-personal-meeting-room-id-example
- key_count: 6
  name: Webex Batchapprovemeetingregistrants Example
  slug: webex-batchapprovemeetingregistrants-example
- key_count: 6
  name: Webex Batchcancelmeetingregistrants Example
  slug: webex-batchcancelmeetingregistrants-example
- key_count: 6
  name: Webex Batchdeletemeetingregistrants Example
  slug: webex-batchdeletemeetingregistrants-example
- key_count: 6
  name: Webex Batchrejectmeetingregistrants Example
  slug: webex-batchrejectmeetingregistrants-example
- key_count: 6
  name: Webex Bulk Create Or Update Contacts Example
  slug: webex-bulk-create-or-update-contacts-example
- key_count: 6
  name: Webex Bulk Delete Contacts Example
  slug: webex-bulk-delete-contacts-example
- key_count: 6
  name: Webex Bulkexport 12 Example
  slug: webex-bulkexport-12-example
- key_count: 6
  name: Webex Bulkexport 13 Example
  slug: webex-bulkexport-13-example
- key_count: 6
  name: Webex Bulkexport 14 Example
  slug: webex-bulkexport-14-example
- key_count: 6
  name: Webex Bulkexport 7 Example
  slug: webex-bulkexport-7-example
- key_count: 6
  name: Webex Bulkpatchresourcecollections Example
  slug: webex-bulkpatchresourcecollections-example
- key_count: 6
  name: Webex Bulkpurgerecordings Example
  slug: webex-bulkpurgerecordings-example
- key_count: 6
  name: Webex Bulkrestorerecordings Example
  slug: webex-bulkrestorerecordings-example
- key_count: 6
  name: Webex Bulksoftdeleterecordings Example
  slug: webex-bulksoftdeleterecordings-example
- key_count: 6
  name: Webex Call Out A Sip Participant Example
  slug: webex-call-out-a-sip-participant-example
- key_count: 6
  name: Webex Cancel Calling Out A Sip Participant Example
  slug: webex-cancel-calling-out-a-sip-participant-example
- key_count: 6
  name: Webex Change Announcement Language Example
  slug: webex-change-announcement-language-example
- key_count: 6
  name: Webex Changedevicesettingsacrossorganizationorlocationjob Example
  slug: webex-changedevicesettingsacrossorganizationorlocationjob-example
- key_count: 6
  name: Webex Claim Domain Example
  slug: webex-claim-domain-example
- key_count: 6
  name: Webex Configure A Persons Calling Behavior Example
  slug: webex-configure-a-persons-calling-behavior-example
- key_count: 6
  name: Webex Configure Barge In Settings For A Person Example
  slug: webex-configure-barge-in-settings-for-a-person-example
- key_count: 6
  name: Webex Configure Barge In Settings For A Virtual Line Example
  slug: webex-configure-barge-in-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Configure Call Bridge Settings For A Virtual Line Example
  slug: webex-configure-call-bridge-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Configure Call Forwarding Settings For A Person Example
  slug: webex-configure-call-forwarding-settings-for-a-person-example
- key_count: 6
  name: Webex Configure Call Forwarding Settings For A Virtual Line Example
  slug: webex-configure-call-forwarding-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Configure Call Intercept Settings For A Person Example
  slug: webex-configure-call-intercept-settings-for-a-person-example
- key_count: 6
  name: Webex Configure Call Intercept Settings For A Virtual Line Example
  slug: webex-configure-call-intercept-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Configure Call Intercept Settings For A Workspace Example
  slug: webex-configure-call-intercept-settings-for-a-workspace-example
- key_count: 6
  name: Webex Configure Call Policy Settings For A Workspace Example
  slug: webex-configure-call-policy-settings-for-a-workspace-example
- key_count: 6
  name: Webex Configure Call Recording Settings For A Person Example
  slug: webex-configure-call-recording-settings-for-a-person-example
- key_count: 6
  name: Webex Configure Call Recording Settings For A Virtual Line Example
  slug: webex-configure-call-recording-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Configure Call Waiting Settings For A Person Example
  slug: webex-configure-call-waiting-settings-for-a-person-example
- key_count: 6
  name: Webex Configure Call Waiting Settings For A Virtual Line Example
  slug: webex-configure-call-waiting-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Configure Caller Id Settings For A Person Example
  slug: webex-configure-caller-id-settings-for-a-person-example
- key_count: 6
  name: Webex Configure Caller Id Settings For A Virtual Line Example
  slug: webex-configure-caller-id-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Configure Caller Id Settings For A Workspace Example
  slug: webex-configure-caller-id-settings-for-a-workspace-example
- key_count: 6
  name: Webex Configure Do Not Disturb Settings For A Person Example
  slug: webex-configure-do-not-disturb-settings-for-a-person-example
- key_count: 6
  name: Webex Configure Hoteling Settings For A Person Example
  slug: webex-configure-hoteling-settings-for-a-person-example
- key_count: 6
  name: Webex Configure Incoming Permission Settings For A Person Example
  slug: webex-configure-incoming-permission-settings-for-a-person-example
- key_count: 6
  name: Webex Configure Incoming Permission Settings For A Virtual Line Example
  slug: webex-configure-incoming-permission-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Configure Music On Hold Settings For A Virtual Line Example
  slug: webex-configure-music-on-hold-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Configure Priority Alert Settings For A Workspace Example
  slug: webex-configure-priority-alert-settings-for-a-workspace-example
- key_count: 6
  name: Webex Configure Push To Talk Settings For A Person Example
  slug: webex-configure-push-to-talk-settings-for-a-person-example
- key_count: 6
  name: Webex Configure Push To Talk Settings For A Virtual Line Example
  slug: webex-configure-push-to-talk-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Configure Push To Talk Settings For A Workspace Example
  slug: webex-configure-push-to-talk-settings-for-a-workspace-example
- key_count: 6
  name: Webex Configure Receptionist Client Settings For A Person Example
  slug: webex-configure-receptionist-client-settings-for-a-person-example
- key_count: 6
  name: Webex Configure Voicemail Settings For A Person Example
  slug: webex-configure-voicemail-settings-for-a-person-example
- key_count: 6
  name: Webex Configure Voicemail Settings For A Virtual Line Example
  slug: webex-configure-voicemail-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Configure Voicemail Settings For A Workspace Example
  slug: webex-configure-voicemail-settings-for-a-workspace-example
- key_count: 6
  name: Webex Configurebargeinsettings Example
  slug: webex-configurebargeinsettings-example
- key_count: 6
  name: Webex Configurecallbridgesettingsperson Example
  slug: webex-configurecallbridgesettingsperson-example
- key_count: 6
  name: Webex Configuremusiconholdsettingsforperson Example
  slug: webex-configuremusiconholdsettingsforperson-example
- key_count: 6
  name: Webex Configurepersonmsteamssetting Example
  slug: webex-configurepersonmsteamssetting-example
- key_count: 6
  name: Webex Create A Broadworks Billing Report Example
  slug: webex-create-a-broadworks-billing-report-example
- key_count: 6
  name: Webex Create A Call Park Example
  slug: webex-create-a-call-park-example
- key_count: 6
  name: Webex Create A Call Park Extension Example
  slug: webex-create-a-call-park-extension-example
- key_count: 6
  name: Webex Create A Call Pickup Example
  slug: webex-create-a-call-pickup-example
- key_count: 6
  name: Webex Create A Contact Example
  slug: webex-create-a-contact-example
- key_count: 6
  name: Webex Create A Dect Network Example
  slug: webex-create-a-dect-network-example
- key_count: 6
  name: Webex Create A Device Activation Code Example
  slug: webex-create-a-device-activation-code-example
- key_count: 6
  name: Webex Create A Device By Mac Address Example
  slug: webex-create-a-device-by-mac-address-example
- key_count: 6
  name: Webex Create A Dial Plan Example
  slug: webex-create-a-dial-plan-example
- key_count: 6
  name: Webex Create A Group Example
  slug: webex-create-a-group-example
- key_count: 6
  name: Webex Create A Guest Example
  slug: webex-create-a-guest-example
- key_count: 6
  name: Webex Create A Meeting Invitee Example
  slug: webex-create-a-meeting-invitee-example
- key_count: 6
  name: Webex Create A Membership Example
  slug: webex-create-a-membership-example
- key_count: 6
  name: Webex Create A Message Example
  slug: webex-create-a-message-example
- key_count: 6
  name: Webex Create A New Paging Group Example
  slug: webex-create-a-new-paging-group-example
- key_count: 6
  name: Webex Create A New Voicemail Group For A Location Example
  slug: webex-create-a-new-voicemail-group-for-a-location-example
- key_count: 6
  name: Webex Create A Person Example
  slug: webex-create-a-person-example
- key_count: 6
  name: Webex Create A Receptionist Contact Directory Example
  slug: webex-create-a-receptionist-contact-directory-example
- key_count: 6
  name: Webex Create A Redsky Building Address And Alert Email For A Locat Example
  slug: webex-create-a-redsky-building-address-and-alert-email-for-a-locat-example
- key_count: 6
  name: Webex Create A Room Example
  slug: webex-create-a-room-example
- key_count: 6
  name: Webex Create A Room Tab Example
  slug: webex-create-a-room-tab-example
- key_count: 6
  name: Webex Create A Route List Example
  slug: webex-create-a-route-list-example
- key_count: 6
  name: Webex Create A Schedule Event Example
  slug: webex-create-a-schedule-event-example
- key_count: 6
  name: Webex Create A Schedule Example
  slug: webex-create-a-schedule-example
- key_count: 6
  name: Webex Create A Team Example
  slug: webex-create-a-team-example
- key_count: 6
  name: Webex Create A Tracking Code Example
  slug: webex-create-a-tracking-code-example
- key_count: 6
  name: Webex Create A Translation Pattern For A Location Example
  slug: webex-create-a-translation-pattern-for-a-location-example
- key_count: 6
  name: Webex Create A Translation Pattern For An Organization Example
  slug: webex-create-a-translation-pattern-for-an-organization-example
- key_count: 6
  name: Webex Create A Trunk Example
  slug: webex-create-a-trunk-example
- key_count: 6
  name: Webex Create A User Example
  slug: webex-create-a-user-example
- key_count: 6
  name: Webex Create A Virtual Extension Example
  slug: webex-create-a-virtual-extension-example
- key_count: 6
  name: Webex Create A Virtual Extension Range Example
  slug: webex-create-a-virtual-extension-range-example
- key_count: 6
  name: Webex Create A Virtual Line Example
  slug: webex-create-a-virtual-line-example
- key_count: 6
  name: Webex Create A Webhook Example
  slug: webex-create-a-webhook-example
- key_count: 6
  name: Webex Create A Wholesale Billing Report Example
  slug: webex-create-a-wholesale-billing-report-example
- key_count: 6
  name: Webex Create A Workspace Location Example
  slug: webex-create-a-workspace-location-example
- key_count: 6
  name: Webex Create A Workspace Location Floor Example
  slug: webex-create-a-workspace-location-floor-example
- key_count: 6
  name: Webex Create Access Codes For A Virtual Line Example
  slug: webex-create-access-codes-for-a-virtual-line-example
- key_count: 6
  name: Webex Create Access Codes For A Workspace Example
  slug: webex-create-access-codes-for-a-workspace-example
- key_count: 6
  name: Webex Create An Attachment Action Example
  slug: webex-create-an-attachment-action-example
- key_count: 6
  name: Webex Create An Ecm Folder Configuration Example
  slug: webex-create-an-ecm-folder-configuration-example
- key_count: 6
  name: Webex Create An Operating Mode Example
  slug: webex-create-an-operating-mode-example
- key_count: 6
  name: Webex Create An Operating Mode Holiday Example
  slug: webex-create-an-operating-mode-holiday-example
- key_count: 6
  name: Webex Create Digit Pattern For A Virtual Profile Example
  slug: webex-create-digit-pattern-for-a-virtual-profile-example
- key_count: 6
  name: Webex Create Digit Pattern For A Workspace Example
  slug: webex-create-digit-pattern-for-a-workspace-example
- key_count: 6
  name: Webex Create Meeting Invitees Example
  slug: webex-create-meeting-invitees-example
- key_count: 6
  name: Webex Create Multiple Base Stations Example
  slug: webex-create-multiple-base-stations-example
- key_count: 6
  name: Webex Create Or Replace Existing Customer Tags With The Provided O Example
  slug: webex-create-or-replace-existing-customer-tags-with-the-provided-o-example
- key_count: 6
  name: Webex Create Or Replace Existing Subscription Tags With The Provid Example
  slug: webex-create-or-replace-existing-subscription-tags-with-the-provid-example
- key_count: 6
  name: Webex Create Or Update An Organization Setting Example
  slug: webex-create-or-update-an-organization-setting-example
- key_count: 6
  name: Webex Create Outgoing Permission A New Access Code For A Customer  Example
  slug: webex-create-outgoing-permission-a-new-access-code-for-a-customer--example
- key_count: 6
  name: Webex Create Outgoing Permission A New Digit Pattern For A Locatio Example
  slug: webex-create-outgoing-permission-a-new-digit-pattern-for-a-locatio-example
- key_count: 6
  name: Webex Create Priority Alert Criteria For A Workspace Example
  slug: webex-create-priority-alert-criteria-for-a-workspace-example
- key_count: 6
  name: Webex Create Route Group For A Organization Example
  slug: webex-create-route-group-for-a-organization-example
- key_count: 6
  name: Webex Create Schedule For A Person Example
  slug: webex-create-schedule-for-a-person-example
- key_count: 6
  name: Webex Create Selective Accept Criteria For A Workspace Example
  slug: webex-create-selective-accept-criteria-for-a-workspace-example
- key_count: 6
  name: Webex Create Selective Forward Criteria For A Workspace Example
  slug: webex-create-selective-forward-criteria-for-a-workspace-example
- key_count: 6
  name: Webex Create Selective Reject Criteria For A Workspace Example
  slug: webex-create-selective-reject-criteria-for-a-workspace-example
- key_count: 6
  name: Webex Create Sequential Ring Criteria For A Workspace Example
  slug: webex-create-sequential-ring-criteria-for-a-workspace-example
- key_count: 6
  name: Webex Create Simultaneous Ring Criteria For A Workspace Example
  slug: webex-create-simultaneous-ring-criteria-for-a-workspace-example
- key_count: 6
  name: Webex Create Single Number Reach For A Person Example
  slug: webex-create-single-number-reach-for-a-person-example
- key_count: 6
  name: Webex Create Wrap Up Reason Example
  slug: webex-create-wrap-up-reason-example
- key_count: 6
  name: Webex Createaccesscodesforperson Example
  slug: webex-createaccesscodesforperson-example
- key_count: 6
  name: Webex Createannouncementplaylist Example
  slug: webex-createannouncementplaylist-example
- key_count: 6
  name: Webex Createareport Example
  slug: webex-createareport-example
- key_count: 6
  name: Webex Createautoattendant Example
  slug: webex-createautoattendant-example
- key_count: 6
  name: Webex Createautoattendantselectivecallforwardingrule Example
  slug: webex-createautoattendantselectivecallforwardingrule-example
- key_count: 6
  name: Webex Createcallqueue Example
  slug: webex-createcallqueue-example
- key_count: 6
  name: Webex Createcallqueueselectivecallforwardingrule Example
  slug: webex-createcallqueueselectivecallforwardingrule-example
- key_count: 6
  name: Webex Createcallqueuesupervisor Example
  slug: webex-createcallqueuesupervisor-example
- key_count: 6
  name: Webex Createconfig 10 Example
  slug: webex-createconfig-10-example
- key_count: 6
  name: Webex Createconfig 14 Example
  slug: webex-createconfig-14-example
- key_count: 6
  name: Webex Createconfig 15 Example
  slug: webex-createconfig-15-example
- key_count: 6
  name: Webex Createconfig 16 Example
  slug: webex-createconfig-16-example
- key_count: 6
  name: Webex Createconfig 17 Example
  slug: webex-createconfig-17-example
- key_count: 6
  name: Webex Createconfig 20 Example
  slug: webex-createconfig-20-example
- key_count: 6
  name: Webex Createconfig 28 Example
  slug: webex-createconfig-28-example
- key_count: 6
  name: Webex Createconfig 3 Example
  slug: webex-createconfig-3-example
- key_count: 6
  name: Webex Createconfig 4 Example
  slug: webex-createconfig-4-example
- key_count: 6
  name: Webex Createconfig 6 Example
  slug: webex-createconfig-6-example
- key_count: 6
  name: Webex Createconfig 8 Example
  slug: webex-createconfig-8-example
- key_count: 6
  name: Webex Createconfig 9 Example
  slug: webex-createconfig-9-example
- key_count: 6
  name: Webex Createconfigautocsatquestion1 Example
  slug: webex-createconfigautocsatquestion1-example
- key_count: 6
  name: Webex Createconfigautocsatquestion2 Example
  slug: webex-createconfigautocsatquestion2-example
- key_count: 6
  name: Webex Createconfiguserprofilegranularaccess Example
  slug: webex-createconfiguserprofilegranularaccess-example
- key_count: 6
  name: Webex Createcontactlist Example
  slug: webex-createcontactlist-example
- key_count: 6
  name: Webex Createcontactsincontactlist Example
  slug: webex-createcontactsincontactlist-example
- key_count: 6
  name: Webex Createcriteriatouserselectivecallacceptservice Example
  slug: webex-createcriteriatouserselectivecallacceptservice-example
- key_count: 6
  name: Webex Createcriteriatouserselectivecallforwardingservice Example
  slug: webex-createcriteriatouserselectivecallforwardingservice-example
- key_count: 6
  name: Webex Createcriteriatouserselectivecallrejectionservice Example
  slug: webex-createcriteriatouserselectivecallrejectionservice-example
- key_count: 6
  name: Webex Createdigitpatternsforperson Example
  slug: webex-createdigitpatternsforperson-example
- key_count: 6
  name: Webex Createhuntgroup Example
  slug: webex-createhuntgroup-example
- key_count: 6
  name: Webex Createhuntgroupselectivecallforwardingrule Example
  slug: webex-createhuntgroupselectivecallforwardingrule-example
- key_count: 6
  name: Webex Createinterpreter Example
  slug: webex-createinterpreter-example
- key_count: 6
  name: Webex Createinvitationsources Example
  slug: webex-createinvitationsources-example
- key_count: 6
  name: Webex Createlinekeytemplate Example
  slug: webex-createlinekeytemplate-example
- key_count: 6
  name: Webex Createlocation Example
  slug: webex-createlocation-example
- key_count: 6
  name: Webex Createlocationfloor Example
  slug: webex-createlocationfloor-example
- key_count: 6
  name: Webex Createmeeting Example
  slug: webex-createmeeting-example
- key_count: 6
  name: Webex Createmycallnotifycriteria Example
  slug: webex-createmycallnotifycriteria-example
- key_count: 6
  name: Webex Createmyexecutivecallfilteringcriteria Example
  slug: webex-createmyexecutivecallfilteringcriteria-example
- key_count: 6
  name: Webex Createmypriorityalertcriteria Example
  slug: webex-createmypriorityalertcriteria-example
- key_count: 6
  name: Webex Createmyschedule Example
  slug: webex-createmyschedule-example
- key_count: 6
  name: Webex Createmyscheduleevent Example
  slug: webex-createmyscheduleevent-example
- key_count: 6
  name: Webex Createmyselectiveacceptcriteria Example
  slug: webex-createmyselectiveacceptcriteria-example
- key_count: 6
  name: Webex Createmyselectivecallforwardcriteria Example
  slug: webex-createmyselectivecallforwardcriteria-example
- key_count: 6
  name: Webex Createmyselectiverejectcriteria Example
  slug: webex-createmyselectiverejectcriteria-example
- key_count: 6
  name: Webex Createmysequentialringcriteria Example
  slug: webex-createmysequentialringcriteria-example
- key_count: 6
  name: Webex Createmysimultaneousringcriteria Example
  slug: webex-createmysimultaneousringcriteria-example
- key_count: 6
  name: Webex Createpersonexecutivecallfilteringcriteria Example
  slug: webex-createpersonexecutivecallfilteringcriteria-example
- key_count: 6
  name: Webex Createregistrant Example
  slug: webex-createregistrant-example
- key_count: 6
  name: Webex Createregistrants Example
  slug: webex-createregistrants-example
- key_count: 6
  name: Webex Createresourcecollection Example
  slug: webex-createresourcecollection-example
- key_count: 6
  name: Webex Createserviceappaccesstoken Example
  slug: webex-createserviceappaccesstoken-example
- key_count: 6
  name: Webex Createteammembership Example
  slug: webex-createteammembership-example
- key_count: 6
  name: Webex Createv2Config Example
  slug: webex-createv2config-example
- key_count: 6
  name: Webex Createworkspace Example
  slug: webex-createworkspace-example
- key_count: 6
  name: Webex Deafen Participant Example
  slug: webex-deafen-participant-example
- key_count: 6
  name: Webex Delete A Recording Example
  slug: webex-delete-a-recording-example
- key_count: 6
  name: Webex Delete A Transcript Example
  slug: webex-delete-a-transcript-example
- key_count: 6
  name: Webex Delete Delegate Emails Example
  slug: webex-delete-delegate-emails-example
- key_count: 6
  name: Webex Delete Multiple Handsets Example
  slug: webex-delete-multiple-handsets-example
- key_count: 6
  name: Webex Delete Outgoing Permission Access Code Location Example
  slug: webex-delete-outgoing-permission-access-code-location-example
- key_count: 6
  name: Webex Deleteallconfig Example
  slug: webex-deleteallconfig-example
- key_count: 6
  name: Webex Deletebulkcallqueuesupervisors Example
  slug: webex-deletebulkcallqueuesupervisors-example
- key_count: 6
  name: Webex Deleteconfig 10 Example
  slug: webex-deleteconfig-10-example
- key_count: 6
  name: Webex Deleteconfig 14 Example
  slug: webex-deleteconfig-14-example
- key_count: 6
  name: Webex Deleteconfig 15 Example
  slug: webex-deleteconfig-15-example
- key_count: 6
  name: Webex Deleteconfig 16 Example
  slug: webex-deleteconfig-16-example
- key_count: 6
  name: Webex Deleteconfig 19 Example
  slug: webex-deleteconfig-19-example
- key_count: 6
  name: Webex Deleteconfig 24 Example
  slug: webex-deleteconfig-24-example
- key_count: 6
  name: Webex Deleteconfig 3 Example
  slug: webex-deleteconfig-3-example
- key_count: 6
  name: Webex Deleteconfig 4 Example
  slug: webex-deleteconfig-4-example
- key_count: 6
  name: Webex Deleteconfig 6 Example
  slug: webex-deleteconfig-6-example
- key_count: 6
  name: Webex Deleteconfig 8 Example
  slug: webex-deleteconfig-8-example
- key_count: 6
  name: Webex Deleteconfig 9 Example
  slug: webex-deleteconfig-9-example
- key_count: 6
  name: Webex Deleteconfigautocsatquestion1 Example
  slug: webex-deleteconfigautocsatquestion1-example
- key_count: 6
  name: Webex Deleteconfigautocsatquestion2 Example
  slug: webex-deleteconfigautocsatquestion2-example
- key_count: 6
  name: Webex Deleteconfiguserprofilegranularaccess Example
  slug: webex-deleteconfiguserprofilegranularaccess-example
- key_count: 6
  name: Webex Deletedevicebackgroundimages Example
  slug: webex-deletedevicebackgroundimages-example
- key_count: 6
  name: Webex Deleterecordingbyrecordid Example
  slug: webex-deleterecordingbyrecordid-example
- key_count: 6
  name: Webex Deletereferences 1 Example
  slug: webex-deletereferences-1-example
- key_count: 6
  name: Webex Deletereferences Example
  slug: webex-deletereferences-example
- key_count: 6
  name: Webex Deleteresourcecollection Example
  slug: webex-deleteresourcecollection-example
- key_count: 6
  name: Webex Deletev2Config Example
  slug: webex-deletev2config-example
- key_count: 6
  name: Webex Dial Example
  slug: webex-dial-example
- key_count: 6
  name: Webex Dialbymemberid Example
  slug: webex-dialbymemberid-example
- key_count: 6
  name: Webex Disable Location For Webex Calling Example
  slug: webex-disable-location-for-webex-calling-example
- key_count: 6
  name: Webex Divert Example
  slug: webex-divert-example
- key_count: 6
  name: Webex Download A Meeting Transcript Example
  slug: webex-download-a-meeting-transcript-example
- key_count: 6
  name: Webex Downloadtranscript Example
  slug: webex-downloadtranscript-example
- key_count: 6
  name: Webex Edit A Message Example
  slug: webex-edit-a-message-example
- key_count: 6
  name: Webex Emergencyaddresslookup Example
  slug: webex-emergencyaddresslookup-example
- key_count: 6
  name: Webex Enable A Location For Webex Calling Example
  slug: webex-enable-a-location-for-webex-calling-example
- key_count: 6
  name: Webex Endmeeting Example
  slug: webex-endmeeting-example
- key_count: 6
  name: Webex Execute Command Example
  slug: webex-execute-command-example
- key_count: 6
  name: Webex Fetch A Subscription Example
  slug: webex-fetch-a-subscription-example
- key_count: 6
  name: Webex Fetch All Customers For A Given Set Of Tags Example
  slug: webex-fetch-all-customers-for-a-given-set-of-tags-example
- key_count: 6
  name: Webex Fetch Details Of A Binary Announcement Greeting At Location  Example
  slug: webex-fetch-details-of-a-binary-announcement-greeting-at-location--example
- key_count: 6
  name: Webex Fetch Details Of A Binary Announcement Greeting At The Organ Example
  slug: webex-fetch-details-of-a-binary-announcement-greeting-at-the-organ-example
- key_count: 6
  name: Webex Fetch Event For A Persons Schedule Example
  slug: webex-fetch-event-for-a-persons-schedule-example
- key_count: 6
  name: Webex Fetch List Of Announcement Greetings On Location And Organiz Example
  slug: webex-fetch-list-of-announcement-greetings-on-location-and-organiz-example
- key_count: 6
  name: Webex Fetch Repository Usage For Announcements For An Organization Example
  slug: webex-fetch-repository-usage-for-announcements-for-an-organization-example
- key_count: 6
  name: Webex Fetch Repository Usage For Announcements In A Location Example
  slug: webex-fetch-repository-usage-for-announcements-in-a-location-example
- key_count: 6
  name: Webex Generate And Enable Dect Serviceability Password Example
  slug: webex-generate-and-enable-dect-serviceability-password-example
- key_count: 6
  name: Webex Generate Example Password For Location Example
  slug: webex-generate-example-password-for-location-example
- key_count: 6
  name: Webex Generate Otp Example
  slug: webex-generate-otp-example
- key_count: 6
  name: Webex Generatesurveylink Example
  slug: webex-generatesurveylink-example
- key_count: 6
  name: Webex Generatetexttospeech Example
  slug: webex-generatetexttospeech-example
- key_count: 6
  name: Webex Get A Broadworks Billing Report Example
  slug: webex-get-a-broadworks-billing-report-example
- key_count: 6
  name: Webex Get A Broadworks Subscriber Example
  slug: webex-get-a-broadworks-subscriber-example
- key_count: 6
  name: Webex Get A Contact Example
  slug: webex-get-a-contact-example
- key_count: 6
  name: Webex Get A Dial Plan Example
  slug: webex-get-a-dial-plan-example
- key_count: 6
  name: Webex Get A Group Example
  slug: webex-get-a-group-example
- key_count: 6
  name: Webex Get A List Of A Virtual Extension Range Example
  slug: webex-get-a-list-of-a-virtual-extension-range-example
- key_count: 6
  name: Webex Get A List Of Dect Network Base Stations Example
  slug: webex-get-a-list-of-dect-network-base-stations-example
- key_count: 6
  name: Webex Get A List Of Phone Numbers For A Person Example
  slug: webex-get-a-list-of-phone-numbers-for-a-person-example
- key_count: 6
  name: Webex Get A List Of Update Routing Prefix Jobs Example
  slug: webex-get-a-list-of-update-routing-prefix-jobs-example
- key_count: 6
  name: Webex Get A Location Emergency Call Notification Example
  slug: webex-get-a-location-emergency-call-notification-example
- key_count: 6
  name: Webex Get A Location Emergency Callback Number Example
  slug: webex-get-a-location-emergency-callback-number-example
- key_count: 6
  name: Webex Get A Locations Redsky Compliance Status Example
  slug: webex-get-a-locations-redsky-compliance-status-example
- key_count: 6
  name: Webex Get A Locations Redsky Emergency Calling Parameters Example
  slug: webex-get-a-locations-redsky-emergency-calling-parameters-example
- key_count: 6
  name: Webex Get A Meeting Invitee Example
  slug: webex-get-a-meeting-invitee-example
- key_count: 6
  name: Webex Get A Persons Emergency Callback Number Example
  slug: webex-get-a-persons-emergency-callback-number-example
- key_count: 6
  name: Webex Get A Persons Privacy Settings Example
  slug: webex-get-a-persons-privacy-settings-example
- key_count: 6
  name: Webex Get A Route List Example
  slug: webex-get-a-route-list-example
- key_count: 6
  name: Webex Get A Schedule Details Example
  slug: webex-get-a-schedule-details-example
- key_count: 6
  name: Webex Get A Tracking Code Example
  slug: webex-get-a-tracking-code-example
- key_count: 6
  name: Webex Get A Transcript Snippet Example
  slug: webex-get-a-transcript-snippet-example
- key_count: 6
  name: Webex Get A Trunk Example
  slug: webex-get-a-trunk-example
- key_count: 6
  name: Webex Get A Virtual Extension Example
  slug: webex-get-a-virtual-extension-example
- key_count: 6
  name: Webex Get A Virtual Lines Privacy Settings Example
  slug: webex-get-a-virtual-lines-privacy-settings-example
- key_count: 6
  name: Webex Get A Wholesale Billing Report Example
  slug: webex-get-a-wholesale-billing-report-example
- key_count: 6
  name: Webex Get A Wholesale Customer Example
  slug: webex-get-a-wholesale-customer-example
- key_count: 6
  name: Webex Get A Wholesale Subscriber Example
  slug: webex-get-a-wholesale-subscriber-example
- key_count: 6
  name: Webex Get A Workspace Emergency Callback Number Example
  slug: webex-get-a-workspace-emergency-callback-number-example
- key_count: 6
  name: Webex Get A Workspace Location Details Example
  slug: webex-get-a-workspace-location-details-example
- key_count: 6
  name: Webex Get A Workspace Location Floor Details Example
  slug: webex-get-a-workspace-location-floor-details-example
- key_count: 6
  name: Webex Get All Customers Managed By A Partner Admin Example
  slug: webex-get-all-customers-managed-by-a-partner-admin-example
- key_count: 6
  name: Webex Get All Partner Admins Assigned To A Customer Example
  slug: webex-get-all-partner-admins-assigned-to-a-customer-example
- key_count: 6
  name: Webex Get An Organization Emergency Call Notification Example
  slug: webex-get-an-organization-emergency-call-notification-example
- key_count: 6
  name: Webex Get An Organization Example
  slug: webex-get-an-organization-example
- key_count: 6
  name: Webex Get An Organization Setting Example
  slug: webex-get-an-organization-setting-example
- key_count: 6
  name: Webex Get An Organizations Ms Teams Settings Example
  slug: webex-get-an-organizations-ms-teams-settings-example
- key_count: 6
  name: Webex Get Attachment Action Details Example
  slug: webex-get-attachment-action-details-example
- key_count: 6
  name: Webex Get Audio Options Example
  slug: webex-get-audio-options-example
- key_count: 6
  name: Webex Get Available Agents From Call Parks Example
  slug: webex-get-available-agents-from-call-parks-example
- key_count: 6
  name: Webex Get Available Agents From Call Pickups Example
  slug: webex-get-available-agents-from-call-pickups-example
- key_count: 6
  name: Webex Get Available Phone Numbers For A Location With Given Criter Example
  slug: webex-get-available-phone-numbers-for-a-location-with-given-criter-example
- key_count: 6
  name: Webex Get Available Recall Hunt Groups From Call Parks Example
  slug: webex-get-available-recall-hunt-groups-from-call-parks-example
- key_count: 6
  name: Webex Get Bulk Activation Email Resend Job Errors Example
  slug: webex-get-bulk-activation-email-resend-job-errors-example
- key_count: 6
  name: Webex Get Bulk Activation Email Resend Job Status Example
  slug: webex-get-bulk-activation-email-resend-job-status-example
- key_count: 6
  name: Webex Get Call Park Settings Example
  slug: webex-get-call-park-settings-example
- key_count: 6
  name: Webex Get Call Recording Regions Example
  slug: webex-get-call-recording-regions-example
- key_count: 6
  name: Webex Get Call Recording Settings Example
  slug: webex-get-call-recording-settings-example
- key_count: 6
  name: Webex Get Call Recording Terms Of Service Settings Example
  slug: webex-get-call-recording-terms-of-service-settings-example
- key_count: 6
  name: Webex Get Call Recording Vendor Users Example
  slug: webex-get-call-recording-vendor-users-example
- key_count: 6
  name: Webex Get Call Recording Vendor Users For A Location Example
  slug: webex-get-call-recording-vendor-users-for-a-location-example
- key_count: 6
  name: Webex Get Cluster Availability Example
  slug: webex-get-cluster-availability-example
- key_count: 6
  name: Webex Get Cluster Client Type Distribution Details Example
  slug: webex-get-cluster-client-type-distribution-details-example
- key_count: 6
  name: Webex Get Cluster Details Example
  slug: webex-get-cluster-details-example
- key_count: 6
  name: Webex Get Cluster Redirect Details Example
  slug: webex-get-cluster-redirect-details-example
- key_count: 6
  name: Webex Get Cluster Utilization Details Example
  slug: webex-get-cluster-utilization-details-example
- key_count: 6
  name: Webex Get Conference Details Example
  slug: webex-get-conference-details-example
- key_count: 6
  name: Webex Get Customer Organizations Tags Example
  slug: webex-get-customer-organizations-tags-example
- key_count: 6
  name: Webex Get Dect Network Details Example
  slug: webex-get-dect-network-details-example
- key_count: 6
  name: Webex Get Dect Serviceability Password Status Example
  slug: webex-get-dect-serviceability-password-status-example
- key_count: 6
  name: Webex Get Dependencies For A Hunt Group Emergency Callback Number Example
  slug: webex-get-dependencies-for-a-hunt-group-emergency-callback-number-example
- key_count: 6
  name: Webex Get Dependencies For A Virtual Line Emergency Callback Numbe Example
  slug: webex-get-dependencies-for-a-virtual-line-emergency-callback-numbe-example
- key_count: 6
  name: Webex Get Details For A Call Park Example
  slug: webex-get-details-for-a-call-park-example
- key_count: 6
  name: Webex Get Details For A Call Park Extension Example
  slug: webex-get-details-for-a-call-park-extension-example
- key_count: 6
  name: Webex Get Details For A Call Pickup Example
  slug: webex-get-details-for-a-call-pickup-example
- key_count: 6
  name: Webex Get Details For A Outgoing Permission Digit Pattern For A Lo Example
  slug: webex-get-details-for-a-outgoing-permission-digit-pattern-for-a-lo-example
- key_count: 6
  name: Webex Get Details For A Paging Group Example
  slug: webex-get-details-for-a-paging-group-example
- key_count: 6
  name: Webex Get Details For A Receptionist Contact Directory Example
  slug: webex-get-details-for-a-receptionist-contact-directory-example
- key_count: 6
  name: Webex Get Details For A Schedule Event Example
  slug: webex-get-details-for-a-schedule-event-example
- key_count: 6
  name: Webex Get Details For A Schedule Example
  slug: webex-get-details-for-a-schedule-example
- key_count: 6
  name: Webex Get Details For A Virtual Line Example
  slug: webex-get-details-for-a-virtual-line-example
- key_count: 6
  name: Webex Get Details For An Operating Mode Example
  slug: webex-get-details-for-an-operating-mode-example
- key_count: 6
  name: Webex Get Details For An Operating Mode Holiday Example
  slug: webex-get-details-for-an-operating-mode-holiday-example
- key_count: 6
  name: Webex Get Details For The Location Compliance Announcement Setting Example
  slug: webex-get-details-for-the-location-compliance-announcement-setting-example
- key_count: 6
  name: Webex Get Details For The Organization Compliance Announcement Set Example
  slug: webex-get-details-for-the-organization-compliance-announcement-set-example
- key_count: 6
  name: Webex Get Details Of A Virtual Extension Range Example
  slug: webex-get-details-of-a-virtual-extension-range-example
- key_count: 6
  name: Webex Get Directory Sync Status For An Enterprise Example
  slug: webex-get-directory-sync-status-for-an-enterprise-example
- key_count: 6
  name: Webex Get Disable Calling Location Job Status Example
  slug: webex-get-disable-calling-location-job-status-example
- key_count: 6
  name: Webex Get Domain Verification Token Example
  slug: webex-get-domain-verification-token-example
- key_count: 6
  name: Webex Get Ecm Folder Details Example
  slug: webex-get-ecm-folder-details-example
- key_count: 6
  name: Webex Get Event Details Example
  slug: webex-get-event-details-example
- key_count: 6
  name: Webex Get Event Threshold Configuration Example
  slug: webex-get-event-threshold-configuration-example
- key_count: 6
  name: Webex Get Group Details Example
  slug: webex-get-group-details-example
- key_count: 6
  name: Webex Get Group Members Example
  slug: webex-get-group-members-example
- key_count: 6
  name: Webex Get Group Schema Example
  slug: webex-get-group-schema-example
- key_count: 6
  name: Webex Get Hybrid Cluster Details Example
  slug: webex-get-hybrid-cluster-details-example
- key_count: 6
  name: Webex Get Hybrid Connector Details Example
  slug: webex-get-hybrid-connector-details-example
- key_count: 6
  name: Webex Get Job Errors For A Call Recording Job Example
  slug: webex-get-job-errors-for-a-call-recording-job-example
- key_count: 6
  name: Webex Get Job Errors For Update Routing Prefix Job Example
  slug: webex-get-job-errors-for-update-routing-prefix-job-example
- key_count: 6
  name: Webex Get License Details Example
  slug: webex-get-license-details-example
- key_count: 6
  name: Webex Get List Of Dect Networks Associated With A Person Example
  slug: webex-get-list-of-dect-networks-associated-with-a-person-example
- key_count: 6
  name: Webex Get List Of Dect Networks Associated With A Workspace Example
  slug: webex-get-list-of-dect-networks-associated-with-a-workspace-example
- key_count: 6
  name: Webex Get List Of Dect Networks Handsets For A Virtual Line Example
  slug: webex-get-list-of-dect-networks-handsets-for-a-virtual-line-example
- key_count: 6
  name: Webex Get List Of Devices Assigned For A Virtual Line Example
  slug: webex-get-list-of-devices-assigned-for-a-virtual-line-example
- key_count: 6
  name: Webex Get List Of Disable Calling Location Jobs Example
  slug: webex-get-list-of-disable-calling-location-jobs-example
- key_count: 6
  name: Webex Get List Of Handsets For A Dect Network Id Example
  slug: webex-get-list-of-handsets-for-a-dect-network-id-example
- key_count: 6
  name: Webex Get Local Gateway Call To On Premises Extension Usage For A  Example
  slug: webex-get-local-gateway-call-to-on-premises-extension-usage-for-a--example
- key_count: 6
  name: Webex Get Local Gateway Dial Plan Usage For A Trunk Example
  slug: webex-get-local-gateway-dial-plan-usage-for-a-trunk-example
- key_count: 6
  name: Webex Get Local Gateway Usage Count Example
  slug: webex-get-local-gateway-usage-count-example
- key_count: 6
  name: Webex Get Location Call Intercept Available Phone Numbers Example
  slug: webex-get-location-call-intercept-available-phone-numbers-example
- key_count: 6
  name: Webex Get Location Call Recording Vendors Example
  slug: webex-get-location-call-recording-vendors-example
- key_count: 6
  name: Webex Get Location Ecbn Available Phone Numbers Example
  slug: webex-get-location-ecbn-available-phone-numbers-example
- key_count: 6
  name: Webex Get Location Intercept Example
  slug: webex-get-location-intercept-example
- key_count: 6
  name: Webex Get Location Outgoing Permission Example
  slug: webex-get-location-outgoing-permission-example
- key_count: 6
  name: Webex Get Location Voicemail Example
  slug: webex-get-location-voicemail-example
- key_count: 6
  name: Webex Get Location Voicemail Group Example
  slug: webex-get-location-voicemail-group-example
- key_count: 6
  name: Webex Get Location Webex Calling Details Example
  slug: webex-get-location-webex-calling-details-example
- key_count: 6
  name: Webex Get Locations Using The Local Gateway As Pstn Connection Rou Example
  slug: webex-get-locations-using-the-local-gateway-as-pstn-connection-rou-example
- key_count: 6
  name: Webex Get Manage Numbers Job Status Example
  slug: webex-get-manage-numbers-job-status-example
- key_count: 6
  name: Webex Get Media Health Monitoring Tool Test Results For Clusters V Example
  slug: webex-get-media-health-monitoring-tool-test-results-for-clusters-v-example
- key_count: 6
  name: Webex Get Media Health Monitoring Tool Test Results For Node V2 Example
  slug: webex-get-media-health-monitoring-tool-test-results-for-node-v2-example
- key_count: 6
  name: Webex Get Meeting Archive Details Example
  slug: webex-get-meeting-archive-details-example
- key_count: 6
  name: Webex Get Meeting Participant Details Example
  slug: webex-get-meeting-participant-details-example
- key_count: 6
  name: Webex Get Meeting Pollresults Example
  slug: webex-get-meeting-pollresults-example
- key_count: 6
  name: Webex Get Meeting Preference Details Example
  slug: webex-get-meeting-preference-details-example
- key_count: 6
  name: Webex Get Membership Details Example
  slug: webex-get-membership-details-example
- key_count: 6
  name: Webex Get Message Details Example
  slug: webex-get-message-details-example
- key_count: 6
  name: Webex Get Music On Hold Example
  slug: webex-get-music-on-hold-example
- key_count: 6
  name: Webex Get My Own Details Example
  slug: webex-get-my-own-details-example
- key_count: 6
  name: Webex Get Network Test Results For Cluster Example
  slug: webex-get-network-test-results-for-cluster-example
- key_count: 6
  name: Webex Get Network Test Results For Node Example
  slug: webex-get-network-test-results-for-node-example
- key_count: 6
  name: Webex Get Node Availability Example
  slug: webex-get-node-availability-example
- key_count: 6
  name: Webex Get Numbers Assigned To A Route List Example
  slug: webex-get-numbers-assigned-to-a-route-list-example
- key_count: 6
  name: Webex Get Operating Mode Call Forward Available Phone Numbers Example
  slug: webex-get-operating-mode-call-forward-available-phone-numbers-example
- key_count: 6
  name: Webex Get Organization Call Recording Vendors Example
  slug: webex-get-organization-call-recording-vendors-example
- key_count: 6
  name: Webex Get Organization Details Example
  slug: webex-get-organization-details-example
- key_count: 6
  name: Webex Get Outgoing Permission Auto Transfer Number Example
  slug: webex-get-outgoing-permission-auto-transfer-number-example
- key_count: 6
  name: Webex Get Outgoing Permission Digit Pattern For A Location Example
  slug: webex-get-outgoing-permission-digit-pattern-for-a-location-example
- key_count: 6
  name: Webex Get Outgoing Permission Location Access Code Example
  slug: webex-get-outgoing-permission-location-access-code-example
- key_count: 6
  name: Webex Get Paging Group Primary Available Phone Numbers Example
  slug: webex-get-paging-group-primary-available-phone-numbers-example
- key_count: 6
  name: Webex Get Person Details Example
  slug: webex-get-person-details-example
- key_count: 6
  name: Webex Get Personal Meeting Room Options Example
  slug: webex-get-personal-meeting-room-options-example
- key_count: 6
  name: Webex Get Personalization Task Example
  slug: webex-get-personalization-task-example
- key_count: 6
  name: Webex Get Phone Number Assigned For A Virtual Line Example
  slug: webex-get-phone-number-assigned-for-a-virtual-line-example
- key_count: 6
  name: Webex Get Phone Numbers For An Organization With Given Criteria Example
  slug: webex-get-phone-numbers-for-an-organization-with-given-criteria-example
- key_count: 6
  name: Webex Get Private Network Connect Example
  slug: webex-get-private-network-connect-example
- key_count: 6
  name: Webex Get Reachability Test Results For Cluster V2 Example
  slug: webex-get-reachability-test-results-for-cluster-v2-example
- key_count: 6
  name: Webex Get Reachability Test Results For Node V2 Example
  slug: webex-get-reachability-test-results-for-node-v2-example
- key_count: 6
  name: Webex Get Recording Audit Report Details Example
  slug: webex-get-recording-audit-report-details-example
- key_count: 6
  name: Webex Get Recording Details Example
  slug: webex-get-recording-details-example
- key_count: 6
  name: Webex Get Recording Metadata Example
  slug: webex-get-recording-metadata-example
- key_count: 6
  name: Webex Get Resource Group Details Example
  slug: webex-get-resource-group-details-example
- key_count: 6
  name: Webex Get Resource Group Membership Details Example
  slug: webex-get-resource-group-membership-details-example
- key_count: 6
  name: Webex Get Role Details Example
  slug: webex-get-role-details-example
- key_count: 6
  name: Webex Get Room Details Example
  slug: webex-get-room-details-example
- key_count: 6
  name: Webex Get Room Meeting Details Example
  slug: webex-get-room-meeting-details-example
- key_count: 6
  name: Webex Get Room Tab Details Example
  slug: webex-get-room-tab-details-example
- key_count: 6
  name: Webex Get Route Groups Using The Local Gateway Example
  slug: webex-get-route-groups-using-the-local-gateway-example
- key_count: 6
  name: Webex Get Scheduling Options Example
  slug: webex-get-scheduling-options-example
- key_count: 6
  name: Webex Get Schema Using Group Schema Id Example
  slug: webex-get-schema-using-group-schema-id-example
- key_count: 6
  name: Webex Get Single Number Reach Primary Available Phone Numbers Example
  slug: webex-get-single-number-reach-primary-available-phone-numbers-example
- key_count: 6
  name: Webex Get Single Number Reach Settings For A Person Example
  slug: webex-get-single-number-reach-settings-for-a-person-example
- key_count: 6
  name: Webex Get Site List Example
  slug: webex-get-site-list-example
- key_count: 6
  name: Webex Get Specific Dect Network Handset Details Example
  slug: webex-get-specific-dect-network-handset-details-example
- key_count: 6
  name: Webex Get Team Details Example
  slug: webex-get-team-details-example
- key_count: 6
  name: Webex Get Team Membership Details Example
  slug: webex-get-team-membership-details-example
- key_count: 6
  name: Webex Get The Details Of A Specific Dect Network Base Station Example
  slug: webex-get-the-details-of-a-specific-dect-network-base-station-example
- key_count: 6
  name: Webex Get The Job Status Of A Call Recording Job Example
  slug: webex-get-the-job-status-of-a-call-recording-job-example
- key_count: 6
  name: Webex Get The Job Status Of Update Routing Prefix Job Example
  slug: webex-get-the-job-status-of-update-routing-prefix-job-example
- key_count: 6
  name: Webex Get The List Of Dect Networks For An Organization Example
  slug: webex-get-the-list-of-dect-networks-for-an-organization-example
- key_count: 6
  name: Webex Get The List Of Phone Numbers Available For External Caller  Example
  slug: webex-get-the-list-of-phone-numbers-available-for-external-caller--example
- key_count: 6
  name: Webex Get The Location Call Captions Settings Example
  slug: webex-get-the-location-call-captions-settings-example
- key_count: 6
  name: Webex Get The Organization Call Captions Settings Example
  slug: webex-get-the-organization-call-captions-settings-example
- key_count: 6
  name: Webex Get The Organization Compliance Status And The Location Stat Example
  slug: webex-get-the-organization-compliance-status-and-the-location-stat-example
- key_count: 6
  name: Webex Get The Organization Compliance Status For A Redsky Account Example
  slug: webex-get-the-organization-compliance-status-for-a-redsky-account-example
- key_count: 6
  name: Webex Get The Organization Music On Hold Configuration Example
  slug: webex-get-the-organization-music-on-hold-configuration-example
- key_count: 6
  name: Webex Get The Virtual Lines Emergency Callback Settings Example
  slug: webex-get-the-virtual-lines-emergency-callback-settings-example
- key_count: 6
  name: Webex Get Triggered Test Results Example
  slug: webex-get-triggered-test-results-example
- key_count: 6
  name: Webex Get Triggered Test Status Example
  slug: webex-get-triggered-test-status-example
- key_count: 6
  name: Webex Get User Schema Example
  slug: webex-get-user-schema-example
- key_count: 6
  name: Webex Get User Tracking Codes Example
  slug: webex-get-user-tracking-codes-example
- key_count: 6
  name: Webex Get Video Options Example
  slug: webex-get-video-options-example
- key_count: 6
  name: Webex Get Virtual Extension Settings Example
  slug: webex-get-virtual-extension-settings-example
- key_count: 6
  name: Webex Get Virtual Line Available Phone Numbers Example
  slug: webex-get-virtual-line-available-phone-numbers-example
- key_count: 6
  name: Webex Get Virtual Line Call Forward Available Phone Numbers Example
  slug: webex-get-virtual-line-call-forward-available-phone-numbers-example
- key_count: 6
  name: Webex Get Virtual Line Call Intercept Available Phone Numbers Example
  slug: webex-get-virtual-line-call-intercept-available-phone-numbers-example
- key_count: 6
  name: Webex Get Virtual Line Donotdisturb Example
  slug: webex-get-virtual-line-donotdisturb-example
- key_count: 6
  name: Webex Get Virtual Line Ecbn Available Phone Numbers Example
  slug: webex-get-virtual-line-ecbn-available-phone-numbers-example
- key_count: 6
  name: Webex Get Virtual Line Fax Message Available Phone Numbers Example
  slug: webex-get-virtual-line-fax-message-available-phone-numbers-example
- key_count: 6
  name: Webex Get Voicemail Group Available Phone Numbers Example
  slug: webex-get-voicemail-group-available-phone-numbers-example
- key_count: 6
  name: Webex Get Voicemail Group Fax Message Available Phone Numbers Example
  slug: webex-get-voicemail-group-fax-message-available-phone-numbers-example
- key_count: 6
  name: Webex Get Voicemail Rules Example
  slug: webex-get-voicemail-rules-example
- key_count: 6
  name: Webex Get Voicemail Settings Example
  slug: webex-get-voicemail-settings-example
- key_count: 6
  name: Webex Get Voiceportal Available Phone Numbers Example
  slug: webex-get-voiceportal-available-phone-numbers-example
- key_count: 6
  name: Webex Get Voiceportal Example
  slug: webex-get-voiceportal-example
- key_count: 6
  name: Webex Get Voiceportal Passcode Rule Example
  slug: webex-get-voiceportal-passcode-rule-example
- key_count: 6
  name: Webex Get Webex Go Available Phone Numbers Example
  slug: webex-get-webex-go-available-phone-numbers-example
- key_count: 6
  name: Webex Get Webhook Details Example
  slug: webex-get-webhook-details-example
- key_count: 6
  name: Webex Get Workspace Available Phone Numbers Example
  slug: webex-get-workspace-available-phone-numbers-example
- key_count: 6
  name: Webex Get Workspace Call Forward Available Phone Numbers Example
  slug: webex-get-workspace-call-forward-available-phone-numbers-example
- key_count: 6
  name: Webex Get Workspace Call Intercept Available Phone Numbers Example
  slug: webex-get-workspace-call-intercept-available-phone-numbers-example
- key_count: 6
  name: Webex Get Workspace Ecbn Available Phone Numbers Example
  slug: webex-get-workspace-ecbn-available-phone-numbers-example
- key_count: 6
  name: Webex Get Workspace Fax Message Available Phone Numbers Example
  slug: webex-get-workspace-fax-message-available-phone-numbers-example
- key_count: 6
  name: Webex Get Workspace Secondary Available Phone Numbers Example
  slug: webex-get-workspace-secondary-available-phone-numbers-example
- key_count: 6
  name: Webex Getaclbyuserprofileuserprofilegranularaccess Example
  slug: webex-getaclbyuserprofileuserprofilegranularaccess-example
- key_count: 6
  name: Webex Getagentbasedcsqsbyciuserid Example
  slug: webex-getagentbasedcsqsbyciuserid-example
- key_count: 6
  name: Webex Getallconfig 1 Example
  slug: webex-getallconfig-1-example
- key_count: 6
  name: Webex Getallconfig 11 Example
  slug: webex-getallconfig-11-example
- key_count: 6
  name: Webex Getallconfig 16 Example
  slug: webex-getallconfig-16-example
- key_count: 6
  name: Webex Getallconfig 2 Example
  slug: webex-getallconfig-2-example
- key_count: 6
  name: Webex Getallconfig 3 Example
  slug: webex-getallconfig-3-example
- key_count: 6
  name: Webex Getallconfig 4 Example
  slug: webex-getallconfig-4-example
- key_count: 6
  name: Webex Getallconfig 5 Example
  slug: webex-getallconfig-5-example
- key_count: 6
  name: Webex Getallconfig 7 Example
  slug: webex-getallconfig-7-example
- key_count: 6
  name: Webex Getallconfig 9 Example
  slug: webex-getallconfig-9-example
- key_count: 6
  name: Webex Getallconfigwithmetadata 10 Example
  slug: webex-getallconfigwithmetadata-10-example
- key_count: 6
  name: Webex Getallconfigwithmetadata 11 Example
  slug: webex-getallconfigwithmetadata-11-example
- key_count: 6
  name: Webex Getallconfigwithmetadata 15 Example
  slug: webex-getallconfigwithmetadata-15-example
- key_count: 6
  name: Webex Getallconfigwithmetadata 16 Example
  slug: webex-getallconfigwithmetadata-16-example
- key_count: 6
  name: Webex Getallconfigwithmetadata 18 Example
  slug: webex-getallconfigwithmetadata-18-example
- key_count: 6
  name: Webex Getallconfigwithmetadata 26 Example
  slug: webex-getallconfigwithmetadata-26-example
- key_count: 6
  name: Webex Getallconfigwithmetadata 4 Example
  slug: webex-getallconfigwithmetadata-4-example
- key_count: 6
  name: Webex Getallconfigwithmetadata 5 Example
  slug: webex-getallconfigwithmetadata-5-example
- key_count: 6
  name: Webex Getallconfigwithmetadata 7 Example
  slug: webex-getallconfigwithmetadata-7-example
- key_count: 6
  name: Webex Getallconfigwithmetadata 9 Example
  slug: webex-getallconfigwithmetadata-9-example
- key_count: 6
  name: Webex Getallconfigwithmetadata Example
  slug: webex-getallconfigwithmetadata-example
- key_count: 6
  name: Webex Getallconfigwithmetadataagentburnout Example
  slug: webex-getallconfigwithmetadataagentburnout-example
- key_count: 6
  name: Webex Getallconfigwithmetadataautocsat Example
  slug: webex-getallconfigwithmetadataautocsat-example
- key_count: 6
  name: Webex Getallconfigwithmetadataautocsatquestion1 Example
  slug: webex-getallconfigwithmetadataautocsatquestion1-example
- key_count: 6
  name: Webex Getallconfigwithmetadataautocsatquestion2 Example
  slug: webex-getallconfigwithmetadataautocsatquestion2-example
- key_count: 6
  name: Webex Getallconfigwithmetadatageneratedsummaries Example
  slug: webex-getallconfigwithmetadatageneratedsummaries-example
- key_count: 6
  name: Webex Getallconfigwithmetadatauserprofilegranularaccess Example
  slug: webex-getallconfigwithmetadatauserprofilegranularaccess-example
- key_count: 6
  name: Webex Getallconfigwithmetadatav3 Example
  slug: webex-getallconfigwithmetadatav3-example
- key_count: 6
  name: Webex Getallconfigwithpagedmetadata 1 Example
  slug: webex-getallconfigwithpagedmetadata-1-example
- key_count: 6
  name: Webex Getallconfigwithpagedmetadataaifeature Example
  slug: webex-getallconfigwithpagedmetadataaifeature-example
- key_count: 6
  name: Webex Getallcsqgroupedassistantskill Example
  slug: webex-getallcsqgroupedassistantskill-example
- key_count: 6
  name: Webex Getallfilteredconfig 1 Example
  slug: webex-getallfilteredconfig-1-example
- key_count: 6
  name: Webex Getallfilteredconfigwithmetadatav3 Example
  slug: webex-getallfilteredconfigwithmetadatav3-example
- key_count: 6
  name: Webex Getallfilteredconfigwithpagedmetadata Example
  slug: webex-getallfilteredconfigwithpagedmetadata-example
- key_count: 6
  name: Webex Getallresourcecollections Example
  slug: webex-getallresourcecollections-example
- key_count: 6
  name: Webex Getalluserswithuserprofile Example
  slug: webex-getalluserswithuserprofile-example
- key_count: 6
  name: Webex Getallv2Configwithmetadata Example
  slug: webex-getallv2configwithmetadata-example
- key_count: 6
  name: Webex Getannouncementlanguagesforme Example
  slug: webex-getannouncementlanguagesforme-example
- key_count: 6
  name: Webex Getannouncementplaylist Example
  slug: webex-getannouncementplaylist-example
- key_count: 6
  name: Webex Getarchiveuser Example
  slug: webex-getarchiveuser-example
- key_count: 6
  name: Webex Getautoattendant Example
  slug: webex-getautoattendant-example
- key_count: 6
  name: Webex Getautoattendantalternateavailablephonenumbers Example
  slug: webex-getautoattendantalternateavailablephonenumbers-example
- key_count: 6
  name: Webex Getautoattendantcallforwardavailablephonenumbers Example
  slug: webex-getautoattendantcallforwardavailablephonenumbers-example
- key_count: 6
  name: Webex Getautoattendantprimaryavailablephonenumbers Example
  slug: webex-getautoattendantprimaryavailablephonenumbers-example
- key_count: 6
  name: Webex Getautoattendantselectivecallforwardingrule Example
  slug: webex-getautoattendantselectivecallforwardingrule-example
- key_count: 6
  name: Webex Getavailablechargenumberslist Example
  slug: webex-getavailablechargenumberslist-example
- key_count: 6
  name: Webex Getavailablenumbersformylocation Example
  slug: webex-getavailablenumbersformylocation-example
- key_count: 6
  name: Webex Getbargeinsettings Example
  slug: webex-getbargeinsettings-example
- key_count: 6
  name: Webex Getcalldetails Example
  slug: webex-getcalldetails-example
- key_count: 6
  name: Webex Getcalldetailsbymemberid Example
  slug: webex-getcalldetailsbymemberid-example
- key_count: 6
  name: Webex Getcallerreputationproviderproviders Example
  slug: webex-getcallerreputationproviderproviders-example
- key_count: 6
  name: Webex Getcallerreputationprovidersettings Example
  slug: webex-getcallerreputationprovidersettings-example
- key_count: 6
  name: Webex Getcallerreputationproviderstatus Example
  slug: webex-getcallerreputationproviderstatus-example
- key_count: 6
  name: Webex Getcallqueueagent Example
  slug: webex-getcallqueueagent-example
- key_count: 6
  name: Webex Getcallqueuealternateavailablephonenumbers Example
  slug: webex-getcallqueuealternateavailablephonenumbers-example
- key_count: 6
  name: Webex Getcallqueueavailableagents Example
  slug: webex-getcallqueueavailableagents-example
- key_count: 6
  name: Webex Getcallqueuecallforwardavailablephonenumbers Example
  slug: webex-getcallqueuecallforwardavailablephonenumbers-example
- key_count: 6
  name: Webex Getcallqueueforcedforward Example
  slug: webex-getcallqueueforcedforward-example
- key_count: 6
  name: Webex Getcallqueueholidayservice Example
  slug: webex-getcallqueueholidayservice-example
- key_count: 6
  name: Webex Getcallqueuenightservice Example
  slug: webex-getcallqueuenightservice-example
- key_count: 6
  name: Webex Getcallqueueprimaryavailablephonenumbers Example
  slug: webex-getcallqueueprimaryavailablephonenumbers-example
- key_count: 6
  name: Webex Getcallqueueselectivecallforwardingrule Example
  slug: webex-getcallqueueselectivecallforwardingrule-example
- key_count: 6
  name: Webex Getcallqueuestrandedcalls Example
  slug: webex-getcallqueuestrandedcalls-example
- key_count: 6
  name: Webex Getcallqueuesupervisor Example
  slug: webex-getcallqueuesupervisor-example
- key_count: 6
  name: Webex Getcallqueuewithcustomerassist Example
  slug: webex-getcallqueuewithcustomerassist-example
- key_count: 6
  name: Webex Getchangedevicesettingsjobstatus Example
  slug: webex-getchangedevicesettingsjobstatus-example
- key_count: 6
  name: Webex Getconfig 10 Example
  slug: webex-getconfig-10-example
- key_count: 6
  name: Webex Getconfig 16 Example
  slug: webex-getconfig-16-example
- key_count: 6
  name: Webex Getconfig 17 Example
  slug: webex-getconfig-17-example
- key_count: 6
  name: Webex Getconfig 18 Example
  slug: webex-getconfig-18-example
- key_count: 6
  name: Webex Getconfig 19 Example
  slug: webex-getconfig-19-example
- key_count: 6
  name: Webex Getconfig 2 Example
  slug: webex-getconfig-2-example
- key_count: 6
  name: Webex Getconfig 22 Example
  slug: webex-getconfig-22-example
- key_count: 6
  name: Webex Getconfig 28 Example
  slug: webex-getconfig-28-example
- key_count: 6
  name: Webex Getconfig 3 Example
  slug: webex-getconfig-3-example
- key_count: 6
  name: Webex Getconfig 4 Example
  slug: webex-getconfig-4-example
- key_count: 6
  name: Webex Getconfig 6 Example
  slug: webex-getconfig-6-example
- key_count: 6
  name: Webex Getconfig 9 Example
  slug: webex-getconfig-9-example
- key_count: 6
  name: Webex Getconfigagentburnout Example
  slug: webex-getconfigagentburnout-example
- key_count: 6
  name: Webex Getconfigaifeature Example
  slug: webex-getconfigaifeature-example
- key_count: 6
  name: Webex Getconfigautocsat Example
  slug: webex-getconfigautocsat-example
- key_count: 6
  name: Webex Getconfigautocsatquestion1 Example
  slug: webex-getconfigautocsatquestion1-example
- key_count: 6
  name: Webex Getconfigautocsatquestion2 Example
  slug: webex-getconfigautocsatquestion2-example
- key_count: 6
  name: Webex Getconfiggeneratedsummaries Example
  slug: webex-getconfiggeneratedsummaries-example
- key_count: 6
  name: Webex Getconfiguserprofilegranularaccess Example
  slug: webex-getconfiguserprofilegranularaccess-example
- key_count: 6
  name: Webex Getcontactlistsincampaign Example
  slug: webex-getcontactlistsincampaign-example
- key_count: 6
  name: Webex Getcountofavailablemembers Example
  slug: webex-getcountofavailablemembers-example
- key_count: 6
  name: Webex Getcountofmembers Example
  slug: webex-getcountofmembers-example
- key_count: 6
  name: Webex Getcountofsharedlineappearancemembersnew Example
  slug: webex-getcountofsharedlineappearancemembersnew-example
- key_count: 6
  name: Webex Getcountryconfiguration Example
  slug: webex-getcountryconfiguration-example
- key_count: 6
  name: Webex Getcriteriaforuserselectivecallacceptservice Example
  slug: webex-getcriteriaforuserselectivecallacceptservice-example
- key_count: 6
  name: Webex Getcriteriaforuserselectivecallrejectionservice Example
  slug: webex-getcriteriaforuserselectivecallrejectionservice-example
- key_count: 6
  name: Webex Getcsqbyuseridforagentbasedqueue Example
  slug: webex-getcsqbyuseridforagentbasedqueue-example
- key_count: 6
  name: Webex Getcsqbyuseridforteambasedqueue Example
  slug: webex-getcsqbyuseridforteambasedqueue-example
- key_count: 6
  name: Webex Getcustomerdevicedynamicsettings Example
  slug: webex-getcustomerdevicedynamicsettings-example
- key_count: 6
  name: Webex Getdetailedcallhistory Example
  slug: webex-getdetailedcallhistory-example
- key_count: 6
  name: Webex Getdetailsoflinekeytemplate Example
  slug: webex-getdetailsoflinekeytemplate-example
- key_count: 6
  name: Webex Getdevicedetails Example
  slug: webex-getdevicedetails-example
- key_count: 6
  name: Webex Getdevicedynamicsettings Example
  slug: webex-getdevicedynamicsettings-example
- key_count: 6
  name: Webex Getdevicedynamicsettingsjobstatus Example
  slug: webex-getdevicedynamicsettingsjobstatus-example
- key_count: 6
  name: Webex Getdevicelayoutbydeviceid Example
  slug: webex-getdevicelayoutbydeviceid-example
- key_count: 6
  name: Webex Getdevicemembers Example
  slug: webex-getdevicemembers-example
- key_count: 6
  name: Webex Getdevicesettings Example
  slug: webex-getdevicesettings-example
- key_count: 6
  name: Webex Getdevicesettingsforaperson Example
  slug: webex-getdevicesettingsforaperson-example
- key_count: 6
  name: Webex Getdevicesettingsforaworkspace Example
  slug: webex-getdevicesettingsforaworkspace-example
- key_count: 6
  name: Webex Getdnsbyorgid Example
  slug: webex-getdnsbyorgid-example
- key_count: 6
  name: Webex Getgrouprecordingbyid Example
  slug: webex-getgrouprecordingbyid-example
- key_count: 6
  name: Webex Gethdsclusteravailabilitydetails Example
  slug: webex-gethdsclusteravailabilitydetails-example
- key_count: 6
  name: Webex Gethdsclusterdetails Example
  slug: webex-gethdsclusterdetails-example
- key_count: 6
  name: Webex Gethdsmultitenantorganizationdetails Example
  slug: webex-gethdsmultitenantorganizationdetails-example
- key_count: 6
  name: Webex Gethdsnodedetails Example
  slug: webex-gethdsnodedetails-example
- key_count: 6
  name: Webex Gethdsorganizationdatabasedetails Example
  slug: webex-gethdsorganizationdatabasedetails-example
- key_count: 6
  name: Webex Gethdsorganizationdetails Example
  slug: webex-gethdsorganizationdetails-example
- key_count: 6
  name: Webex Gethuntgroup Example
  slug: webex-gethuntgroup-example
- key_count: 6
  name: Webex Gethuntgroupalternateavailablephonenumbers Example
  slug: webex-gethuntgroupalternateavailablephonenumbers-example
- key_count: 6
  name: Webex Gethuntgroupcallforwardavailablephonenumbers Example
  slug: webex-gethuntgroupcallforwardavailablephonenumbers-example
- key_count: 6
  name: Webex Gethuntgroupprimaryavailablephonenumbers Example
  slug: webex-gethuntgroupprimaryavailablephonenumbers-example
- key_count: 6
  name: Webex Gethuntgroupselectivecallforwardingrule Example
  slug: webex-gethuntgroupselectivecallforwardingrule-example
- key_count: 6
  name: Webex Getincomingreferences 1 Example
  slug: webex-getincomingreferences-1-example
- key_count: 6
  name: Webex Getincomingreferences 12 Example
  slug: webex-getincomingreferences-12-example
- key_count: 6
  name: Webex Getincomingreferences 13 Example
  slug: webex-getincomingreferences-13-example
- key_count: 6
  name: Webex Getincomingreferences 14 Example
  slug: webex-getincomingreferences-14-example
- key_count: 6
  name: Webex Getincomingreferences 16 Example
  slug: webex-getincomingreferences-16-example
- key_count: 6
  name: Webex Getincomingreferences 2 Example
  slug: webex-getincomingreferences-2-example
- key_count: 6
  name: Webex Getincomingreferences 3 Example
  slug: webex-getincomingreferences-3-example
- key_count: 6
  name: Webex Getincomingreferences 5 Example
  slug: webex-getincomingreferences-5-example
- key_count: 6
  name: Webex Getincomingreferences 7 Example
  slug: webex-getincomingreferences-7-example
- key_count: 6
  name: Webex Getincomingreferences 8 Example
  slug: webex-getincomingreferences-8-example
- key_count: 6
  name: Webex Getincomingreferencesforresourcecollection Example
  slug: webex-getincomingreferencesforresourcecollection-example
- key_count: 6
  name: Webex Getincomingreferencesuserprofile Example
  slug: webex-getincomingreferencesuserprofile-example
- key_count: 6
  name: Webex Getinterpreterbyid Example
  slug: webex-getinterpreterbyid-example
- key_count: 6
  name: Webex Getjoberrorsforapplylinekeytemplatejob Example
  slug: webex-getjoberrorsforapplylinekeytemplatejob-example
- key_count: 6
  name: Webex Getjoberrorsforarebuildphonesjob Example
  slug: webex-getjoberrorsforarebuildphonesjob-example
- key_count: 6
  name: Webex Getlargeorganizationstatus Example
  slug: webex-getlargeorganizationstatus-example
- key_count: 6
  name: Webex Getlistavailablepreferredanswerendpoints Example
  slug: webex-getlistavailablepreferredanswerendpoints-example
- key_count: 6
  name: Webex Getlistofapplylinekeytemplatesjobs Example
  slug: webex-getlistofapplylinekeytemplatesjobs-example
- key_count: 6
  name: Webex Getlistofavailablefeatures Example
  slug: webex-getlistofavailablefeatures-example
- key_count: 6
  name: Webex Getlistoffeaturesassignedtoausermodemanagement Example
  slug: webex-getlistoffeaturesassignedtoausermodemanagement-example
- key_count: 6
  name: Webex Getlivemeetingmetricsbycountry Example
  slug: webex-getlivemeetingmetricsbycountry-example
- key_count: 6
  name: Webex Getlivestreamdetailedcallhistory Example
  slug: webex-getlivestreamdetailedcallhistory-example
- key_count: 6
  name: Webex Getlocationdetails Example
  slug: webex-getlocationdetails-example
- key_count: 6
  name: Webex Getlocationdevicedynamicsettings Example
  slug: webex-getlocationdevicedynamicsettings-example
- key_count: 6
  name: Webex Getlocationdevicesettings Example
  slug: webex-getlocationdevicesettings-example
- key_count: 6
  name: Webex Getlocationfloordetails Example
  slug: webex-getlocationfloordetails-example
- key_count: 6
  name: Webex Getmanuallyassignablecsqs Example
  slug: webex-getmanuallyassignablecsqs-example
- key_count: 6
  name: Webex Getmeetingbyid Example
  slug: webex-getmeetingbyid-example
- key_count: 6
  name: Webex Getmeetingclosedcaptions Example
  slug: webex-getmeetingclosedcaptions-example
- key_count: 6
  name: Webex Getmeetingclosedcaptionssnippets Example
  slug: webex-getmeetingclosedcaptionssnippets-example
- key_count: 6
  name: Webex Getmeetingcommonsettingsconfiguration Example
  slug: webex-getmeetingcommonsettingsconfiguration-example
- key_count: 6
  name: Webex Getmeetingcontrol Example
  slug: webex-getmeetingcontrol-example
- key_count: 6
  name: Webex Getmeetinghosttrackingcodes Example
  slug: webex-getmeetinghosttrackingcodes-example
- key_count: 6
  name: Webex Getmeetingqualities Example
  slug: webex-getmeetingqualities-example
- key_count: 6
  name: Webex Getmeetingregistration Example
  slug: webex-getmeetingregistration-example
- key_count: 6
  name: Webex Getmeetingsessiontypebyid Example
  slug: webex-getmeetingsessiontypebyid-example
- key_count: 6
  name: Webex Getmessagesummary Example
  slug: webex-getmessagesummary-example
- key_count: 6
  name: Webex Getmoveusersjobstatus Example
  slug: webex-getmoveusersjobstatus-example
- key_count: 6
  name: Webex Getmyanonymouscallrejectsettings Example
  slug: webex-getmyanonymouscallrejectsettings-example
- key_count: 6
  name: Webex Getmyavailablecalleridlist Example
  slug: webex-getmyavailablecalleridlist-example
- key_count: 6
  name: Webex Getmycallblocksettings Example
  slug: webex-getmycallblocksettings-example
- key_count: 6
  name: Webex Getmycallblockstateforaspecificnumber Example
  slug: webex-getmycallblockstateforaspecificnumber-example
- key_count: 6
  name: Webex Getmycallcaptionssettings Example
  slug: webex-getmycallcaptionssettings-example
- key_count: 6
  name: Webex Getmycallcentersettings Example
  slug: webex-getmycallcentersettings-example
- key_count: 6
  name: Webex Getmycalleridsettings Example
  slug: webex-getmycalleridsettings-example
- key_count: 6
  name: Webex Getmycallforwardingsettings Example
  slug: webex-getmycallforwardingsettings-example
- key_count: 6
  name: Webex Getmycallingserviceslist Example
  slug: webex-getmycallingserviceslist-example
- key_count: 6
  name: Webex Getmycallnotifycriteriasettings Example
  slug: webex-getmycallnotifycriteriasettings-example
- key_count: 6
  name: Webex Getmycallnotifysettings Example
  slug: webex-getmycallnotifysettings-example
- key_count: 6
  name: Webex Getmycallparksettings Example
  slug: webex-getmycallparksettings-example
- key_count: 6
  name: Webex Getmycallpickupgroupsettings Example
  slug: webex-getmycallpickupgroupsettings-example
- key_count: 6
  name: Webex Getmycallpoliciessettings Example
  slug: webex-getmycallpoliciessettings-example
- key_count: 6
  name: Webex Getmycallrecordingsettings Example
  slug: webex-getmycallrecordingsettings-example
- key_count: 6
  name: Webex Getmycallwaitingsettings Example
  slug: webex-getmycallwaitingsettings-example
- key_count: 6
  name: Webex Getmydonotdisturbsettings Example
  slug: webex-getmydonotdisturbsettings-example
- key_count: 6
  name: Webex Getmyendpointdetails Example
  slug: webex-getmyendpointdetails-example
- key_count: 6
  name: Webex Getmyendpointslist Example
  slug: webex-getmyendpointslist-example
- key_count: 6
  name: Webex Getmyexecutivealertsettings Example
  slug: webex-getmyexecutivealertsettings-example
- key_count: 6
  name: Webex Getmyexecutiveassignedassistants Example
  slug: webex-getmyexecutiveassignedassistants-example
- key_count: 6
  name: Webex Getmyexecutiveassistantsettings Example
  slug: webex-getmyexecutiveassistantsettings-example
- key_count: 6
  name: Webex Getmyexecutiveavailableassistants Example
  slug: webex-getmyexecutiveavailableassistants-example
- key_count: 6
  name: Webex Getmyexecutivecallfilteringcriteria Example
  slug: webex-getmyexecutivecallfilteringcriteria-example
- key_count: 6
  name: Webex Getmyexecutivecallfilteringsettings Example
  slug: webex-getmyexecutivecallfilteringsettings-example
- key_count: 6
  name: Webex Getmyexecutivescreeningsettings Example
  slug: webex-getmyexecutivescreeningsettings-example
- key_count: 6
  name: Webex Getmyfeatureaccesscodes Example
  slug: webex-getmyfeatureaccesscodes-example
- key_count: 6
  name: Webex Getmyguestcallingnumbers Example
  slug: webex-getmyguestcallingnumbers-example
- key_count: 6
  name: Webex Getmylocationschedule Example
  slug: webex-getmylocationschedule-example
- key_count: 6
  name: Webex Getmymonitoringsettings Example
  slug: webex-getmymonitoringsettings-example
- key_count: 6
  name: Webex Getmyowndetails Example
  slug: webex-getmyowndetails-example
- key_count: 6
  name: Webex Getmypreferredanswerendpoint Example
  slug: webex-getmypreferredanswerendpoint-example
- key_count: 6
  name: Webex Getmypriorityalertcriteriasettings Example
  slug: webex-getmypriorityalertcriteriasettings-example
- key_count: 6
  name: Webex Getmypriorityalertsettings Example
  slug: webex-getmypriorityalertsettings-example
- key_count: 6
  name: Webex Getmyschedule Example
  slug: webex-getmyschedule-example
- key_count: 6
  name: Webex Getmyscheduleevent Example
  slug: webex-getmyscheduleevent-example
- key_count: 6
  name: Webex Getmyschedules Example
  slug: webex-getmyschedules-example
- key_count: 6
  name: Webex Getmysecondarylinesavailablecalleridlist Example
  slug: webex-getmysecondarylinesavailablecalleridlist-example
- key_count: 6
  name: Webex Getmysecondarylinescallcentersettings Example
  slug: webex-getmysecondarylinescallcentersettings-example
- key_count: 6
  name: Webex Getmysecondarylinescalleridsettings Example
  slug: webex-getmysecondarylinescalleridsettings-example
- key_count: 6
  name: Webex Getmysecondarylinescallforwardingsettings Example
  slug: webex-getmysecondarylinescallforwardingsettings-example
- key_count: 6
  name: Webex Getmysecondarylinescallingserviceslist Example
  slug: webex-getmysecondarylinescallingserviceslist-example
- key_count: 6
  name: Webex Getmysecondarylinescallparksettings Example
  slug: webex-getmysecondarylinescallparksettings-example
- key_count: 6
  name: Webex Getmysecondarylinescallpickupgroupsettings Example
  slug: webex-getmysecondarylinescallpickupgroupsettings-example
- key_count: 6
  name: Webex Getmysecondarylinescallrecordingsettings Example
  slug: webex-getmysecondarylinescallrecordingsettings-example
- key_count: 6
  name: Webex Getmysecondarylinesfeatureaccesscodes Example
  slug: webex-getmysecondarylinesfeatureaccesscodes-example
- key_count: 6
  name: Webex Getmysecondarylinespreferredanswerendpoint Example
  slug: webex-getmysecondarylinespreferredanswerendpoint-example
- key_count: 6
  name: Webex Getmysecondarylinesselectedcalleridsettings Example
  slug: webex-getmysecondarylinesselectedcalleridsettings-example
- key_count: 6
  name: Webex Getmysecondarylinesvoicemailsettings Example
  slug: webex-getmysecondarylinesvoicemailsettings-example
- key_count: 6
  name: Webex Getmyselectedcalleridsettings Example
  slug: webex-getmyselectedcalleridsettings-example
- key_count: 6
  name: Webex Getmyselectiveacceptcriteriasettings Example
  slug: webex-getmyselectiveacceptcriteriasettings-example
- key_count: 6
  name: Webex Getmyselectiveacceptsettings Example
  slug: webex-getmyselectiveacceptsettings-example
- key_count: 6
  name: Webex Getmyselectivecallforwardcriteria Example
  slug: webex-getmyselectivecallforwardcriteria-example
- key_count: 6
  name: Webex Getmyselectiveforwardsettings Example
  slug: webex-getmyselectiveforwardsettings-example
- key_count: 6
  name: Webex Getmyselectiverejectcriteriasettings Example
  slug: webex-getmyselectiverejectcriteriasettings-example
- key_count: 6
  name: Webex Getmyselectiverejectsettings Example
  slug: webex-getmyselectiverejectsettings-example
- key_count: 6
  name: Webex Getmysequentialringcriteriasettings Example
  slug: webex-getmysequentialringcriteriasettings-example
- key_count: 6
  name: Webex Getmysequentialringsettings Example
  slug: webex-getmysequentialringsettings-example
- key_count: 6
  name: Webex Getmysimultaneousringcriteria Example
  slug: webex-getmysimultaneousringcriteria-example
- key_count: 6
  name: Webex Getmysimultaneousringsettings Example
  slug: webex-getmysimultaneousringsettings-example
- key_count: 6
  name: Webex Getmysinglenumberreachsettings Example
  slug: webex-getmysinglenumberreachsettings-example
- key_count: 6
  name: Webex Getmyvoicemailsettings Example
  slug: webex-getmyvoicemailsettings-example
- key_count: 6
  name: Webex Getmywebexgooverridesettings Example
  slug: webex-getmywebexgooverridesettings-example
- key_count: 6
  name: Webex Getnetworktestresultsforhdsnode Example
  slug: webex-getnetworktestresultsforhdsnode-example
- key_count: 6
  name: Webex Getpersonalassistant Example
  slug: webex-getpersonalassistant-example
- key_count: 6
  name: Webex Getpersoncallforwardavailablephonenumbers Example
  slug: webex-getpersoncallforwardavailablephonenumbers-example
- key_count: 6
  name: Webex Getpersoncallinterceptavailablephonenumbers Example
  slug: webex-getpersoncallinterceptavailablephonenumbers-example
- key_count: 6
  name: Webex Getpersondevices Example
  slug: webex-getpersondevices-example
- key_count: 6
  name: Webex Getpersonecbnavailablephonenumbers Example
  slug: webex-getpersonecbnavailablephonenumbers-example
- key_count: 6
  name: Webex Getpersonexecutivealertsettings Example
  slug: webex-getpersonexecutivealertsettings-example
- key_count: 6
  name: Webex Getpersonexecutiveassignedassistants Example
  slug: webex-getpersonexecutiveassignedassistants-example
- key_count: 6
  name: Webex Getpersonexecutiveassistantsettings Example
  slug: webex-getpersonexecutiveassistantsettings-example
- key_count: 6
  name: Webex Getpersonexecutiveavailableassistants Example
  slug: webex-getpersonexecutiveavailableassistants-example
- key_count: 6
  name: Webex Getpersonexecutivecallfilteringcriteria Example
  slug: webex-getpersonexecutivecallfilteringcriteria-example
- key_count: 6
  name: Webex Getpersonexecutivecallfilteringsettings Example
  slug: webex-getpersonexecutivecallfilteringsettings-example
- key_count: 6
  name: Webex Getpersonexecutivescreeningsettings Example
  slug: webex-getpersonexecutivescreeningsettings-example
- key_count: 6
  name: Webex Getpersonfaxmessageavailablephonenumbers Example
  slug: webex-getpersonfaxmessageavailablephonenumbers-example
- key_count: 6
  name: Webex Getpersonmsteamssettings Example
  slug: webex-getpersonmsteamssettings-example
- key_count: 6
  name: Webex Getpersonprimaryavailablephonenumbers Example
  slug: webex-getpersonprimaryavailablephonenumbers-example
- key_count: 6
  name: Webex Getpersonsappservicessettingsnew Example
  slug: webex-getpersonsappservicessettingsnew-example
- key_count: 6
  name: Webex Getpersonsecondaryavailablephonenumbers Example
  slug: webex-getpersonsecondaryavailablephonenumbers-example
- key_count: 6
  name: Webex Getphonenumberfromdnclist Example
  slug: webex-getphonenumberfromdnclist-example
- key_count: 6
  name: Webex Getplaylistusage Example
  slug: webex-getplaylistusage-example
- key_count: 6
  name: Webex Getpreferredanswerendpoint Example
  slug: webex-getpreferredanswerendpoint-example
- key_count: 6
  name: Webex Getrecordbyrecordid Example
  slug: webex-getrecordbyrecordid-example
- key_count: 6
  name: Webex Getregistrant Example
  slug: webex-getregistrant-example
- key_count: 6
  name: Webex Getreportdetails Example
  slug: webex-getreportdetails-example
- key_count: 6
  name: Webex Getresourcecollectionbyid Example
  slug: webex-getresourcecollectionbyid-example
- key_count: 6
  name: Webex Getsecondarylinesavailablepreferredanswerendpointlist Example
  slug: webex-getsecondarylinesavailablepreferredanswerendpointlist-example
- key_count: 6
  name: Webex Getsettingsgroups Example
  slug: webex-getsettingsgroups-example
- key_count: 6
  name: Webex Getsharedlineappearancemembers Example
  slug: webex-getsharedlineappearancemembers-example
- key_count: 6
  name: Webex Getsharedlineappearancemembersnew Example
  slug: webex-getsharedlineappearancemembersnew-example
- key_count: 6
  name: Webex Getskillbasedcsqsbyciuserid Example
  slug: webex-getskillbasedcsqsbyciuserid-example
- key_count: 6
  name: Webex Getskillbasedcsqsbydynamicskillsandskillprofile Example
  slug: webex-getskillbasedcsqsbydynamicskillsandskillprofile-example
- key_count: 6
  name: Webex Getskillbasedcsqsbyskillprofileid Example
  slug: webex-getskillbasedcsqsbyskillprofileid-example
- key_count: 6
  name: Webex Getskillbasedcsqsbyskillprofileidanduserid Example
  slug: webex-getskillbasedcsqsbyskillprofileidanduserid-example
- key_count: 6
  name: Webex Getskillbasedcsqsbyskillprofileidpublic Example
  slug: webex-getskillbasedcsqsbyskillprofileidpublic-example
- key_count: 6
  name: Webex Getskillbasedqueuesbyuserid Example
  slug: webex-getskillbasedqueuesbyuserid-example
- key_count: 6
  name: Webex Getsurveybymeetingid Example
  slug: webex-getsurveybymeetingid-example
- key_count: 6
  name: Webex Getteambasedcsqbyteamid Example
  slug: webex-getteambasedcsqbyteamid-example
- key_count: 6
  name: Webex Gettemplatebyid Example
  slug: webex-gettemplatebyid-example
- key_count: 6
  name: Webex Gettexttospeechgenerationstatus Example
  slug: webex-gettexttospeechgenerationstatus-example
- key_count: 6
  name: Webex Gettexttospeechusage Example
  slug: webex-gettexttospeechusage-example
- key_count: 6
  name: Webex Getthejobstatusofanapplylinekeytemplatejob Example
  slug: webex-getthejobstatusofanapplylinekeytemplatejob-example
- key_count: 6
  name: Webex Getthejobstatusofarebuildphonesjob Example
  slug: webex-getthejobstatusofarebuildphonesjob-example
- key_count: 6
  name: Webex Gettimezoneannouncementlanguagesettingsofaperson Example
  slug: webex-gettimezoneannouncementlanguagesettingsofaperson-example
- key_count: 6
  name: Webex Gettokenexpirationstatus Example
  slug: webex-gettokenexpirationstatus-example
- key_count: 6
  name: Webex Getuserbyciuserid Example
  slug: webex-getuserbyciuserid-example
- key_count: 6
  name: Webex Getuserbyciuseridwithuserprofilegranularaccess Example
  slug: webex-getuserbyciuseridwithuserprofilegranularaccess-example
- key_count: 6
  name: Webex Getusercallcaptionssettings Example
  slug: webex-getusercallcaptionssettings-example
- key_count: 6
  name: Webex Getuserdatabyids Example
  slug: webex-getuserdatabyids-example
- key_count: 6
  name: Webex Getuserdevicescount Example
  slug: webex-getuserdevicescount-example
- key_count: 6
  name: Webex Getusersbydynamicskillid Example
  slug: webex-getusersbydynamicskillid-example
- key_count: 6
  name: Webex Getusersbyskillrequirements Example
  slug: webex-getusersbyskillrequirements-example
- key_count: 6
  name: Webex Getuserselectivecallacceptcriterialist Example
  slug: webex-getuserselectivecallacceptcriterialist-example
- key_count: 6
  name: Webex Getuserselectivecallforwarding Example
  slug: webex-getuserselectivecallforwarding-example
- key_count: 6
  name: Webex Getuserselectivecallrejectioncriterialisting Example
  slug: webex-getuserselectivecallrejectioncriterialisting-example
- key_count: 6
  name: Webex Getuserwithuserprofile Example
  slug: webex-getuserwithuserprofile-example
- key_count: 6
  name: Webex Getv2Config Example
  slug: webex-getv2config-example
- key_count: 6
  name: Webex Getvalidationschema Example
  slug: webex-getvalidationschema-example
- key_count: 6
  name: Webex Getwebexcallingdevicedetails Example
  slug: webex-getwebexcallingdevicedetails-example
- key_count: 6
  name: Webex Getworkspacecapabilities Example
  slug: webex-getworkspacecapabilities-example
- key_count: 6
  name: Webex Getworkspacedetails Example
  slug: webex-getworkspacedetails-example
- key_count: 6
  name: Webex Getworkspacedevices Example
  slug: webex-getworkspacedevices-example
- key_count: 6
  name: Webex Hangup Example
  slug: webex-hangup-example
- key_count: 6
  name: Webex Hangupbymemberid Example
  slug: webex-hangupbymemberid-example
- key_count: 6
  name: Webex Historical Data Related To Meetings Example
  slug: webex-historical-data-related-to-meetings-example
- key_count: 6
  name: Webex Historical Data Related To Messaging Example
  slug: webex-historical-data-related-to-messaging-example
- key_count: 6
  name: Webex Historical Data Related To Room Devices Example
  slug: webex-historical-data-related-to-room-devices-example
- key_count: 6
  name: Webex Hold Example
  slug: webex-hold-example
- key_count: 6
  name: Webex Initiate Bulk Activation Email Resend Job Example
  slug: webex-initiate-bulk-activation-email-resend-job-example
- key_count: 6
  name: Webex Initiate Number Jobs Example
  slug: webex-initiate-number-jobs-example
- key_count: 6
  name: Webex Insert Delegate Emails Example
  slug: webex-insert-delegate-emails-example
- key_count: 6
  name: Webex List Admin Audit Event Categories Example
  slug: webex-list-admin-audit-event-categories-example
- key_count: 6
  name: Webex List Admin Audit Events Example
  slug: webex-list-admin-audit-events-example
- key_count: 6
  name: Webex List And Search Groups Example
  slug: webex-list-and-search-groups-example
- key_count: 6
  name: Webex List Answers Of A Question Example
  slug: webex-list-answers-of-a-question-example
- key_count: 6
  name: Webex List Available Agents Example
  slug: webex-list-available-agents-example
- key_count: 6
  name: Webex List Broadworks Billing Reports Example
  slug: webex-list-broadworks-billing-reports-example
- key_count: 6
  name: Webex List Broadworks Enterprises Example
  slug: webex-list-broadworks-enterprises-example
- key_count: 6
  name: Webex List Broadworks Subscribers Example
  slug: webex-list-broadworks-subscribers-example
- key_count: 6
  name: Webex List Call Recording Jobs Example
  slug: webex-list-call-recording-jobs-example
- key_count: 6
  name: Webex List Classifications Example
  slug: webex-list-classifications-example
- key_count: 6
  name: Webex List Cluster Client Type Distribution Details Example
  slug: webex-list-cluster-client-type-distribution-details-example
- key_count: 6
  name: Webex List Cluster Details Example
  slug: webex-list-cluster-details-example
- key_count: 6
  name: Webex List Cluster Redirect Details Example
  slug: webex-list-cluster-redirect-details-example
- key_count: 6
  name: Webex List Clusters Availability Example
  slug: webex-list-clusters-availability-example
- key_count: 6
  name: Webex List Clusters Utilization Example
  slug: webex-list-clusters-utilization-example
- key_count: 6
  name: Webex List Contacts Example
  slug: webex-list-contacts-example
- key_count: 6
  name: Webex List Device Configurations For Device Example
  slug: webex-list-device-configurations-for-device-example
- key_count: 6
  name: Webex List Devices Example
  slug: webex-list-devices-example
- key_count: 6
  name: Webex List Direct Messages Example
  slug: webex-list-direct-messages-example
- key_count: 6
  name: Webex List Ecm Folder Example
  slug: webex-list-ecm-folder-example
- key_count: 6
  name: Webex List Event Threshold Configuration Example
  slug: webex-list-event-threshold-configuration-example
- key_count: 6
  name: Webex List Events Example
  slug: webex-list-events-example
- key_count: 6
  name: Webex List Hybrid Clusters Example
  slug: webex-list-hybrid-clusters-example
- key_count: 6
  name: Webex List Hybrid Connectors Example
  slug: webex-list-hybrid-connectors-example
- key_count: 6
  name: Webex List Licenses Example
  slug: webex-list-licenses-example
- key_count: 6
  name: Webex List Locations Webex Calling Details Example
  slug: webex-list-locations-webex-calling-details-example
- key_count: 6
  name: Webex List Manage Numbers Job Errors Example
  slug: webex-list-manage-numbers-job-errors-example
- key_count: 6
  name: Webex List Manage Numbers Jobs Example
  slug: webex-list-manage-numbers-jobs-example
- key_count: 6
  name: Webex List Media Health Monitoring Tool Test Results V2 Example
  slug: webex-list-media-health-monitoring-tool-test-results-v2-example
- key_count: 6
  name: Webex List Meeting Archive Summaries Example
  slug: webex-list-meeting-archive-summaries-example
- key_count: 6
  name: Webex List Meeting Attendee Reports Example
  slug: webex-list-meeting-attendee-reports-example
- key_count: 6
  name: Webex List Meeting Chats Example
  slug: webex-list-meeting-chats-example
- key_count: 6
  name: Webex List Meeting Invitees Example
  slug: webex-list-meeting-invitees-example
- key_count: 6
  name: Webex List Meeting Participants Example
  slug: webex-list-meeting-participants-example
- key_count: 6
  name: Webex List Meeting Polls Example
  slug: webex-list-meeting-polls-example
- key_count: 6
  name: Webex List Meeting Q And A Example
  slug: webex-list-meeting-q-and-a-example
- key_count: 6
  name: Webex List Meeting Transcripts Example
  slug: webex-list-meeting-transcripts-example
- key_count: 6
  name: Webex List Meeting Transcripts For Compliance Officer Example
  slug: webex-list-meeting-transcripts-for-compliance-officer-example
- key_count: 6
  name: Webex List Meeting Usage Reports Example
  slug: webex-list-meeting-usage-reports-example
- key_count: 6
  name: Webex List Memberships Example
  slug: webex-list-memberships-example
- key_count: 6
  name: Webex List Messages Example
  slug: webex-list-messages-example
- key_count: 6
  name: Webex List Network Test Results Example
  slug: webex-list-network-test-results-example
- key_count: 6
  name: Webex List Node Availability Example
  slug: webex-list-node-availability-example
- key_count: 6
  name: Webex List Numbers Associated With A Specific Workspace Example
  slug: webex-list-numbers-associated-with-a-specific-workspace-example
- key_count: 6
  name: Webex List Of Recording Audit Report Summaries Example
  slug: webex-list-of-recording-audit-report-summaries-example
- key_count: 6
  name: Webex List Of Schedules For A Person Example
  slug: webex-list-of-schedules-for-a-person-example
- key_count: 6
  name: Webex List Organizations Example
  slug: webex-list-organizations-example
- key_count: 6
  name: Webex List Overflow To Cloud Details Example
  slug: webex-list-overflow-to-cloud-details-example
- key_count: 6
  name: Webex List People Example
  slug: webex-list-people-example
- key_count: 6
  name: Webex List Reachability Test Results V2 Example
  slug: webex-list-reachability-test-results-v2-example
- key_count: 6
  name: Webex List Recordings Example
  slug: webex-list-recordings-example
- key_count: 6
  name: Webex List Recordings For Admin Or Compliance Officer Example
  slug: webex-list-recordings-for-admin-or-compliance-officer-example
- key_count: 6
  name: Webex List Report Templates Example
  slug: webex-list-report-templates-example
- key_count: 6
  name: Webex List Resource Group Memberships Example
  slug: webex-list-resource-group-memberships-example
- key_count: 6
  name: Webex List Resource Groups Example
  slug: webex-list-resource-groups-example
- key_count: 6
  name: Webex List Respondents Of A Question Example
  slug: webex-list-respondents-of-a-question-example
- key_count: 6
  name: Webex List Roles Example
  slug: webex-list-roles-example
- key_count: 6
  name: Webex List Room Tabs Example
  slug: webex-list-room-tabs-example
- key_count: 6
  name: Webex List Rooms Example
  slug: webex-list-rooms-example
- key_count: 6
  name: Webex List Security Audit Events Example
  slug: webex-list-security-audit-events-example
- key_count: 6
  name: Webex List Sessions Example
  slug: webex-list-sessions-example
- key_count: 6
  name: Webex List Site Session Types Example
  slug: webex-list-site-session-types-example
- key_count: 6
  name: Webex List Snippets Of A Meeting Transcript Example
  slug: webex-list-snippets-of-a-meeting-transcript-example
- key_count: 6
  name: Webex List Teams Example
  slug: webex-list-teams-example
- key_count: 6
  name: Webex List Tracking Codes Example
  slug: webex-list-tracking-codes-example
- key_count: 6
  name: Webex List User Session Type Example
  slug: webex-list-user-session-type-example
- key_count: 6
  name: Webex List Voicemailgroup Example
  slug: webex-list-voicemailgroup-example
- key_count: 6
  name: Webex List Webhooks Example
  slug: webex-list-webhooks-example
- key_count: 6
  name: Webex List Wholesale Billing Reports Example
  slug: webex-list-wholesale-billing-reports-example
- key_count: 6
  name: Webex List Wholesale Customers Example
  slug: webex-list-wholesale-customers-example
- key_count: 6
  name: Webex List Wholesale Sub Partners Example
  slug: webex-list-wholesale-sub-partners-example
- key_count: 6
  name: Webex List Wholesale Subscribers Example
  slug: webex-list-wholesale-subscribers-example
- key_count: 6
  name: Webex List Workspace Location Floors Example
  slug: webex-list-workspace-location-floors-example
- key_count: 6
  name: Webex List Workspace Locations Example
  slug: webex-list-workspace-locations-example
- key_count: 6
  name: Webex List Wrap Up Reasons Example
  slug: webex-list-wrap-up-reasons-example
- key_count: 6
  name: Webex Listannouncementplaylists Example
  slug: webex-listannouncementplaylists-example
- key_count: 6
  name: Webex Listauthorizationsforuser Example
  slug: webex-listauthorizationsforuser-example
- key_count: 6
  name: Webex Listautoattendantannouncementfiles Example
  slug: webex-listautoattendantannouncementfiles-example
- key_count: 6
  name: Webex Listautoattendants Example
  slug: webex-listautoattendants-example
- key_count: 6
  name: Webex Listavailablecallqueueagents Example
  slug: webex-listavailablecallqueueagents-example
- key_count: 6
  name: Webex Listavailablecallqueuesupervisors Example
  slug: webex-listavailablecallqueuesupervisors-example
- key_count: 6
  name: Webex Listbreakoutsessions Example
  slug: webex-listbreakoutsessions-example
- key_count: 6
  name: Webex Listcallhistory Example
  slug: webex-listcallhistory-example
- key_count: 6
  name: Webex Listcallqueueagents Example
  slug: webex-listcallqueueagents-example
- key_count: 6
  name: Webex Listcallqueueannouncementfiles Example
  slug: webex-listcallqueueannouncementfiles-example
- key_count: 6
  name: Webex Listcallqueues Example
  slug: webex-listcallqueues-example
- key_count: 6
  name: Webex Listcallqueuesupervisors Example
  slug: webex-listcallqueuesupervisors-example
- key_count: 6
  name: Webex Listcalls Example
  slug: webex-listcalls-example
- key_count: 6
  name: Webex Listcallsbymemberid Example
  slug: webex-listcallsbymemberid-example
- key_count: 6
  name: Webex Listchangedevicesettingsjoberrors Example
  slug: webex-listchangedevicesettingsjoberrors-example
- key_count: 6
  name: Webex Listchangedevicesettingsjobs Example
  slug: webex-listchangedevicesettingsjobs-example
- key_count: 6
  name: Webex Listdynamicdevicesettingsjoberrors Example
  slug: webex-listdynamicdevicesettingsjoberrors-example
- key_count: 6
  name: Webex Listdynamicdevicesettingsjobs Example
  slug: webex-listdynamicdevicesettingsjobs-example
- key_count: 6
  name: Webex Listgrouprecordings Example
  slug: webex-listgrouprecordings-example
- key_count: 6
  name: Webex Listhuntgroups Example
  slug: webex-listhuntgroups-example
- key_count: 6
  name: Webex Listinterpreters Example
  slug: webex-listinterpreters-example
- key_count: 6
  name: Webex Listinvitationsources Example
  slug: webex-listinvitationsources-example
- key_count: 6
  name: Webex Listlocationfloors Example
  slug: webex-listlocationfloors-example
- key_count: 6
  name: Webex Listlocations Example
  slug: webex-listlocations-example
- key_count: 6
  name: Webex Listmeetingregistrants Example
  slug: webex-listmeetingregistrants-example
- key_count: 6
  name: Webex Listmeetings Example
  slug: webex-listmeetings-example
- key_count: 6
  name: Webex Listmeetingsessiontypes Example
  slug: webex-listmeetingsessiontypes-example
- key_count: 6
  name: Webex Listmessages Example
  slug: webex-listmessages-example
- key_count: 6
  name: Webex Listmoveusersjoberrors Example
  slug: webex-listmoveusersjoberrors-example
- key_count: 6
  name: Webex Listmoveusersjobs Example
  slug: webex-listmoveusersjobs-example
- key_count: 6
  name: Webex Listplaylistlocations Example
  slug: webex-listplaylistlocations-example
- key_count: 6
  name: Webex Listrebuildphonesjobs Example
  slug: webex-listrebuildphonesjobs-example
- key_count: 6
  name: Webex Listrecordings Example
  slug: webex-listrecordings-example
- key_count: 6
  name: Webex Listrecordingsforadminorcomplianceofficer Example
  slug: webex-listrecordingsforadminorcomplianceofficer-example
- key_count: 6
  name: Webex Listreports Example
  slug: webex-listreports-example
- key_count: 6
  name: Webex Listreporttemplates Example
  slug: webex-listreporttemplates-example
- key_count: 6
  name: Webex Listresourcegroupmembershipsv2 Example
  slug: webex-listresourcegroupmembershipsv2-example
- key_count: 6
  name: Webex Listsummaries Example
  slug: webex-listsummaries-example
- key_count: 6
  name: Webex Listsurveyresultsbymeetingid Example
  slug: webex-listsurveyresultsbymeetingid-example
- key_count: 6
  name: Webex Listteammemberships Example
  slug: webex-listteammemberships-example
- key_count: 6
  name: Webex Listtemplates Example
  slug: webex-listtemplates-example
- key_count: 6
  name: Webex Listtexttospeechvoices Example
  slug: webex-listtexttospeechvoices-example
- key_count: 6
  name: Webex Listworkspaces Example
  slug: webex-listworkspaces-example
- key_count: 6
  name: Webex Login To A Redsky Admin Account Example
  slug: webex-login-to-a-redsky-admin-account-example
- key_count: 6
  name: Webex Manage Number State In A Location Example
  slug: webex-manage-number-state-in-a-location-example
- key_count: 6
  name: Webex Markasread Example
  slug: webex-markasread-example
- key_count: 6
  name: Webex Markasunread Example
  slug: webex-markasunread-example
- key_count: 6
  name: Webex Meetingjoin Example
  slug: webex-meetingjoin-example
- key_count: 6
  name: Webex Modefyhotelingsettingsforpersonsprimarydevices Example
  slug: webex-modefyhotelingsettingsforpersonsprimarydevices-example
- key_count: 6
  name: Webex Modify A Binary Announcement Greeting At Location Level Example
  slug: webex-modify-a-binary-announcement-greeting-at-location-level-example
- key_count: 6
  name: Webex Modify A Binary Announcement Greeting At Organization Level Example
  slug: webex-modify-a-binary-announcement-greeting-at-organization-level-example
- key_count: 6
  name: Webex Modify A Digit Pattern For A Virtual Profile Example
  slug: webex-modify-a-digit-pattern-for-a-virtual-profile-example
- key_count: 6
  name: Webex Modify A Digit Pattern For The Workspace Example
  slug: webex-modify-a-digit-pattern-for-the-workspace-example
- key_count: 6
  name: Webex Modify A Persons Monitoring Settings Example
  slug: webex-modify-a-persons-monitoring-settings-example
- key_count: 6
  name: Webex Modify A Persons Outgoing Calling Permissions Settings Example
  slug: webex-modify-a-persons-outgoing-calling-permissions-settings-example
- key_count: 6
  name: Webex Modify A Receptionist Contact Directory Example
  slug: webex-modify-a-receptionist-contact-directory-example
- key_count: 6
  name: Webex Modify A Route Group For A Organization Example
  slug: webex-modify-a-route-group-for-a-organization-example
- key_count: 6
  name: Webex Modify A Specific Translation Pattern For A Location Example
  slug: webex-modify-a-specific-translation-pattern-for-a-location-example
- key_count: 6
  name: Webex Modify A Specific Translation Pattern For An Organization Example
  slug: webex-modify-a-specific-translation-pattern-for-an-organization-example
- key_count: 6
  name: Webex Modify A Virtual Lines Outgoing Calling Permissions Settings Example
  slug: webex-modify-a-virtual-lines-outgoing-calling-permissions-settings-example
- key_count: 6
  name: Webex Modify A Virtual Lines Voicemail Passcode Example
  slug: webex-modify-a-virtual-lines-voicemail-passcode-example
- key_count: 6
  name: Webex Modify Access Codes For A Virtual Line Example
  slug: webex-modify-access-codes-for-a-virtual-line-example
- key_count: 6
  name: Webex Modify Access Codes For A Workspace Example
  slug: webex-modify-access-codes-for-a-workspace-example
- key_count: 6
  name: Webex Modify Agents Caller Id Information Example
  slug: webex-modify-agents-caller-id-information-example
- key_count: 6
  name: Webex Modify An Operating Mode Example
  slug: webex-modify-an-operating-mode-example
- key_count: 6
  name: Webex Modify An Operating Mode Holiday Example
  slug: webex-modify-an-operating-mode-holiday-example
- key_count: 6
  name: Webex Modify Anonymous Call Settings For A Workspace Example
  slug: webex-modify-anonymous-call-settings-for-a-workspace-example
- key_count: 6
  name: Webex Modify Barge In Call Settings For A Workspace Example
  slug: webex-modify-barge-in-call-settings-for-a-workspace-example
- key_count: 6
  name: Webex Modify Call Bridge Warning Tone Settings For A Workspace Example
  slug: webex-modify-call-bridge-warning-tone-settings-for-a-workspace-example
- key_count: 6
  name: Webex Modify Call Forwarding Settings For A Workspace Example
  slug: webex-modify-call-forwarding-settings-for-a-workspace-example
- key_count: 6
  name: Webex Modify Call Recording Settings For A Workspace Example
  slug: webex-modify-call-recording-settings-for-a-workspace-example
- key_count: 6
  name: Webex Modify Call Waiting Settings For A Workspace Example
  slug: webex-modify-call-waiting-settings-for-a-workspace-example
- key_count: 6
  name: Webex Modify Device Tags Example
  slug: webex-modify-device-tags-example
- key_count: 6
  name: Webex Modify Donotdisturb Settings For A Workspace Example
  slug: webex-modify-donotdisturb-settings-for-a-workspace-example
- key_count: 6
  name: Webex Modify Incoming Permission Settings For A Workspace Example
  slug: webex-modify-incoming-permission-settings-for-a-workspace-example
- key_count: 6
  name: Webex Modify Location Voicemail Group Example
  slug: webex-modify-location-voicemail-group-example
- key_count: 6
  name: Webex Modify Monitoring Settings For A Workspace Example
  slug: webex-modify-monitoring-settings-for-a-workspace-example
- key_count: 6
  name: Webex Modify Music On Hold Settings For A Workspace Example
  slug: webex-modify-music-on-hold-settings-for-a-workspace-example
- key_count: 6
  name: Webex Modify Numbers For Route List Example
  slug: webex-modify-numbers-for-route-list-example
- key_count: 6
  name: Webex Modify Outgoing Permission Settings For A Workspace Example
  slug: webex-modify-outgoing-permission-settings-for-a-workspace-example
- key_count: 6
  name: Webex Modify Priority Alert Criteria For A Workspace Example
  slug: webex-modify-priority-alert-criteria-for-a-workspace-example
- key_count: 6
  name: Webex Modify Privacy Settings For A Workspace Example
  slug: webex-modify-privacy-settings-for-a-workspace-example
- key_count: 6
  name: Webex Modify Selective Accept Criteria For A Workspace Example
  slug: webex-modify-selective-accept-criteria-for-a-workspace-example
- key_count: 6
  name: Webex Modify Selective Accept Settings For A Workspace Example
  slug: webex-modify-selective-accept-settings-for-a-workspace-example
- key_count: 6
  name: Webex Modify Selective Forward Criteria For A Workspace Example
  slug: webex-modify-selective-forward-criteria-for-a-workspace-example
- key_count: 6
  name: Webex Modify Selective Forward Settings For A Workspace Example
  slug: webex-modify-selective-forward-settings-for-a-workspace-example
- key_count: 6
  name: Webex Modify Selective Reject Criteria For A Workspace Example
  slug: webex-modify-selective-reject-criteria-for-a-workspace-example
- key_count: 6
  name: Webex Modify Selective Reject Settings For A Workspace Example
  slug: webex-modify-selective-reject-settings-for-a-workspace-example
- key_count: 6
  name: Webex Modify Sequential Ring Criteria For A Workspace Example
  slug: webex-modify-sequential-ring-criteria-for-a-workspace-example
- key_count: 6
  name: Webex Modify Sequential Ring Settings For A Workspace Example
  slug: webex-modify-sequential-ring-settings-for-a-workspace-example
- key_count: 6
  name: Webex Modify Simultaneous Ring Criteria For A Workspace Example
  slug: webex-modify-simultaneous-ring-criteria-for-a-workspace-example
- key_count: 6
  name: Webex Modify Simultaneous Ring Settings For A Workspace Example
  slug: webex-modify-simultaneous-ring-settings-for-a-workspace-example
- key_count: 6
  name: Webex Modify The Digit Pattern Category Control Settings For A Vir Example
  slug: webex-modify-the-digit-pattern-category-control-settings-for-a-vir-example
- key_count: 6
  name: Webex Modify The Digit Pattern Category Control Settings For The W Example
  slug: webex-modify-the-digit-pattern-category-control-settings-for-the-w-example
- key_count: 6
  name: Webex Modify Transfer Numbers For A Virtual Line Example
  slug: webex-modify-transfer-numbers-for-a-virtual-line-example
- key_count: 6
  name: Webex Modify Transfer Numbers Settings For A Workspace Example
  slug: webex-modify-transfer-numbers-settings-for-a-workspace-example
- key_count: 6
  name: Webex Modify Virtual Extension Range Example
  slug: webex-modify-virtual-extension-range-example
- key_count: 6
  name: Webex Modify Virtual Extension Settings Example
  slug: webex-modify-virtual-extension-settings-example
- key_count: 6
  name: Webex Modify Voicemail Passcode For A Workspace Example
  slug: webex-modify-voicemail-passcode-for-a-workspace-example
- key_count: 6
  name: Webex Modifyaccesscodesforperson Example
  slug: webex-modifyaccesscodesforperson-example
- key_count: 6
  name: Webex Modifyagentcalleridinformation Example
  slug: webex-modifyagentcalleridinformation-example
- key_count: 6
  name: Webex Modifycriteriaforuserselectivecallforwardingservice Example
  slug: webex-modifycriteriaforuserselectivecallforwardingservice-example
- key_count: 6
  name: Webex Modifycriteriaforuserselectivecallrejectionservice Example
  slug: webex-modifycriteriaforuserselectivecallrejectionservice-example
- key_count: 6
  name: Webex Modifycriteriafromuserselectivecallacceptservice Example
  slug: webex-modifycriteriafromuserselectivecallacceptservice-example
- key_count: 6
  name: Webex Modifydevicelayoutbydeviceid Example
  slug: webex-modifydevicelayoutbydeviceid-example
- key_count: 6
  name: Webex Modifydigitpatterncategorycontrolsettingsforperson Example
  slug: webex-modifydigitpatterncategorycontrolsettingsforperson-example
- key_count: 6
  name: Webex Modifydigitpatternforperson Example
  slug: webex-modifydigitpatternforperson-example
- key_count: 6
  name: Webex Modifylinekeytemplate Example
  slug: webex-modifylinekeytemplate-example
- key_count: 6
  name: Webex Modifymycallcentersettings Example
  slug: webex-modifymycallcentersettings-example
- key_count: 6
  name: Webex Modifymycalleridsettings Example
  slug: webex-modifymycalleridsettings-example
- key_count: 6
  name: Webex Modifymycallforwardingsettings Example
  slug: webex-modifymycallforwardingsettings-example
- key_count: 6
  name: Webex Modifymyendpointdetails Example
  slug: webex-modifymyendpointdetails-example
- key_count: 6
  name: Webex Modifymyexecutiveassignedassistants Example
  slug: webex-modifymyexecutiveassignedassistants-example
- key_count: 6
  name: Webex Modifymyexecutiveassistantsettings Example
  slug: webex-modifymyexecutiveassistantsettings-example
- key_count: 6
  name: Webex Modifymypreferredanswerendpoint Example
  slug: webex-modifymypreferredanswerendpoint-example
- key_count: 6
  name: Webex Modifymysecondarylinescallcentersettings Example
  slug: webex-modifymysecondarylinescallcentersettings-example
- key_count: 6
  name: Webex Modifymysecondarylinescalleridsettings Example
  slug: webex-modifymysecondarylinescalleridsettings-example
- key_count: 6
  name: Webex Modifymysecondarylinescallforwardingsettings Example
  slug: webex-modifymysecondarylinescallforwardingsettings-example
- key_count: 6
  name: Webex Modifymysecondarylinespreferredanswerendpoint Example
  slug: webex-modifymysecondarylinespreferredanswerendpoint-example
- key_count: 6
  name: Webex Modifymysecondarylinesselectedcalleridsettings Example
  slug: webex-modifymysecondarylinesselectedcalleridsettings-example
- key_count: 6
  name: Webex Modifymysecondarylinesvoicemailsettings Example
  slug: webex-modifymysecondarylinesvoicemailsettings-example
- key_count: 6
  name: Webex Modifymyselectedcalleridsettings Example
  slug: webex-modifymyselectedcalleridsettings-example
- key_count: 6
  name: Webex Modifymysinglenumberreachcontactsettings Example
  slug: webex-modifymysinglenumberreachcontactsettings-example
- key_count: 6
  name: Webex Modifymysinglenumberreachsettings Example
  slug: webex-modifymysinglenumberreachsettings-example
- key_count: 6
  name: Webex Modifymyvoicemailsettings Example
  slug: webex-modifymyvoicemailsettings-example
- key_count: 6
  name: Webex Modifymywebexgooverridesettings Example
  slug: webex-modifymywebexgooverridesettings-example
- key_count: 6
  name: Webex Modifypersonalassistant Example
  slug: webex-modifypersonalassistant-example
- key_count: 6
  name: Webex Modifypersonexecutiveassignedassistants Example
  slug: webex-modifypersonexecutiveassignedassistants-example
- key_count: 6
  name: Webex Modifypersonexecutiveassistantsettings Example
  slug: webex-modifypersonexecutiveassistantsettings-example
- key_count: 6
  name: Webex Modifypersonvoicemailpasscode Example
  slug: webex-modifypersonvoicemailpasscode-example
- key_count: 6
  name: Webex Modifypreferredanswerendpoint Example
  slug: webex-modifypreferredanswerendpoint-example
- key_count: 6
  name: Webex Modifytimezoneannouncementlanguagesettingsofaperson Example
  slug: webex-modifytimezoneannouncementlanguagesettingsofaperson-example
- key_count: 6
  name: Webex Modifytransfernumbersforperson Example
  slug: webex-modifytransfernumbersforperson-example
- key_count: 6
  name: Webex Modifyusercallcaptionssettings Example
  slug: webex-modifyusercallcaptionssettings-example
- key_count: 6
  name: Webex Modifyworkspacedevices Example
  slug: webex-modifyworkspacedevices-example
- key_count: 6
  name: Webex Move Recordings Into The Recycle Bin Example
  slug: webex-move-recordings-into-the-recycle-bin-example
- key_count: 6
  name: Webex Mute Example
  slug: webex-mute-example
- key_count: 6
  name: Webex Park Example
  slug: webex-park-example
- key_count: 6
  name: Webex Patchallconfig 1 Example
  slug: webex-patchallconfig-1-example
- key_count: 6
  name: Webex Patchallconfig 2 Example
  slug: webex-patchallconfig-2-example
- key_count: 6
  name: Webex Patchallconfig Example
  slug: webex-patchallconfig-example
- key_count: 6
  name: Webex Patchconfig 4 Example
  slug: webex-patchconfig-4-example
- key_count: 6
  name: Webex Patchconfig Example
  slug: webex-patchconfig-example
- key_count: 6
  name: Webex Patchconfigaifeature Example
  slug: webex-patchconfigaifeature-example
- key_count: 6
  name: Webex Patchdynamicskills Example
  slug: webex-patchdynamicskills-example
- key_count: 6
  name: Webex Patchmeeting Example
  slug: webex-patchmeeting-example
- key_count: 6
  name: Webex Patchv2Config Example
  slug: webex-patchv2config-example
- key_count: 6
  name: Webex Pauserecording Example
  slug: webex-pauserecording-example
- key_count: 6
  name: Webex Pickup Example
  slug: webex-pickup-example
- key_count: 6
  name: Webex Populatejsonattributesbyorgidandskillid Example
  slug: webex-populatejsonattributesbyorgidandskillid-example
- key_count: 6
  name: Webex Postexternalvoicemailmwi Example
  slug: webex-postexternalvoicemailmwi-example
- key_count: 6
  name: Webex Precheck A Broadworks Subscriber Provisioning Example
  slug: webex-precheck-a-broadworks-subscriber-provisioning-example
- key_count: 6
  name: Webex Precheck A Wholesale Customer Provisioning Example
  slug: webex-precheck-a-wholesale-customer-provisioning-example
- key_count: 6
  name: Webex Precheck A Wholesale Subscriber Provisioning Example
  slug: webex-precheck-a-wholesale-subscriber-provisioning-example
- key_count: 6
  name: Webex Previewapplylinekeytemplate Example
  slug: webex-previewapplylinekeytemplate-example
- key_count: 6
  name: Webex Provision A Broadworks Subscriber Example
  slug: webex-provision-a-broadworks-subscriber-example
- key_count: 6
  name: Webex Provision A Wholesale Customer Example
  slug: webex-provision-a-wholesale-customer-example
- key_count: 6
  name: Webex Provision A Wholesale Subscriber Example
  slug: webex-provision-a-wholesale-subscriber-example
- key_count: 6
  name: Webex Provisionbroadworksworkspace Example
  slug: webex-provisionbroadworksworkspace-example
- key_count: 6
  name: Webex Pull Example
  slug: webex-pull-example
- key_count: 6
  name: Webex Purge Recordings From Recycle Bin Example
  slug: webex-purge-recordings-from-recycle-bin-example
- key_count: 6
  name: Webex Purgeinactiveconfig 2 Example
  slug: webex-purgeinactiveconfig-2-example
- key_count: 6
  name: Webex Purgeinactiveconfig 7 Example
  slug: webex-purgeinactiveconfig-7-example
- key_count: 6
  name: Webex Purgeinactiveconfig 8 Example
  slug: webex-purgeinactiveconfig-8-example
- key_count: 6
  name: Webex Push Example
  slug: webex-push-example
- key_count: 6
  name: Webex Put Location Intercept Example
  slug: webex-put-location-intercept-example
- key_count: 6
  name: Webex Put Outgoing Permission Auto Transfer Number Example
  slug: webex-put-outgoing-permission-auto-transfer-number-example
- key_count: 6
  name: Webex Put Virtualline Donotdisturb Example
  slug: webex-put-virtualline-donotdisturb-example
- key_count: 6
  name: Webex Query Meeting Participants With Email Example
  slug: webex-query-meeting-participants-with-email-example
- key_count: 6
  name: Webex Query Schema Example
  slug: webex-query-schema-example
- key_count: 6
  name: Webex Query Status Example
  slug: webex-query-status-example
- key_count: 6
  name: Webex Querymeetingregistrants Example
  slug: webex-querymeetingregistrants-example
- key_count: 6
  name: Webex Read A Route Group For A Organization Example
  slug: webex-read-a-route-group-for-a-organization-example
- key_count: 6
  name: Webex Read Available Queues Example
  slug: webex-read-available-queues-example
- key_count: 6
  name: Webex Read Barge In Settings For A Person Example
  slug: webex-read-barge-in-settings-for-a-person-example
- key_count: 6
  name: Webex Read Barge In Settings For A Virtual Line Example
  slug: webex-read-barge-in-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Read Call Bridge Settings For A Virtual Line Example
  slug: webex-read-call-bridge-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Read Call Forwarding Settings For A Virtual Line Example
  slug: webex-read-call-forwarding-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Read Call Intercept Settings For A Person Example
  slug: webex-read-call-intercept-settings-for-a-person-example
- key_count: 6
  name: Webex Read Call Intercept Settings For A Virtual Line Example
  slug: webex-read-call-intercept-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Read Call Intercept Settings For A Workspace Example
  slug: webex-read-call-intercept-settings-for-a-workspace-example
- key_count: 6
  name: Webex Read Call Policy Settings For A Workspace Example
  slug: webex-read-call-policy-settings-for-a-workspace-example
- key_count: 6
  name: Webex Read Call Recording Settings For A Person Example
  slug: webex-read-call-recording-settings-for-a-person-example
- key_count: 6
  name: Webex Read Call Recording Settings For A Virtual Line Example
  slug: webex-read-call-recording-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Read Call Waiting Settings For A Person Example
  slug: webex-read-call-waiting-settings-for-a-person-example
- key_count: 6
  name: Webex Read Call Waiting Settings For A Virtual Line Example
  slug: webex-read-call-waiting-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Read Caller Id Settings For A Person Example
  slug: webex-read-caller-id-settings-for-a-person-example
- key_count: 6
  name: Webex Read Caller Id Settings For A Virtual Line Example
  slug: webex-read-caller-id-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Read Caller Id Settings For A Workspace Example
  slug: webex-read-caller-id-settings-for-a-workspace-example
- key_count: 6
  name: Webex Read Do Not Disturb Settings For A Person Example
  slug: webex-read-do-not-disturb-settings-for-a-person-example
- key_count: 6
  name: Webex Read Forwarding Settings For A Person Example
  slug: webex-read-forwarding-settings-for-a-person-example
- key_count: 6
  name: Webex Read Hoteling Settings For A Person Example
  slug: webex-read-hoteling-settings-for-a-person-example
- key_count: 6
  name: Webex Read Incoming Permission Settings For A Person Example
  slug: webex-read-incoming-permission-settings-for-a-person-example
- key_count: 6
  name: Webex Read Incoming Permission Settings For A Virtual Line Example
  slug: webex-read-incoming-permission-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Read List Of Receptionist Contact Directories Example
  slug: webex-read-list-of-receptionist-contact-directories-example
- key_count: 6
  name: Webex Read Persons Calling Behavior Example
  slug: webex-read-persons-calling-behavior-example
- key_count: 6
  name: Webex Read Push To Talk Settings For A Person Example
  slug: webex-read-push-to-talk-settings-for-a-person-example
- key_count: 6
  name: Webex Read Push To Talk Settings For A Virtual Line Example
  slug: webex-read-push-to-talk-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Read Push To Talk Settings For A Workspace Example
  slug: webex-read-push-to-talk-settings-for-a-workspace-example
- key_count: 6
  name: Webex Read Receptionist Client Settings For A Person Example
  slug: webex-read-receptionist-client-settings-for-a-person-example
- key_count: 6
  name: Webex Read Screen Pop Configuration Example
  slug: webex-read-screen-pop-configuration-example
- key_count: 6
  name: Webex Read The Call To Extension Locations Of A Routing Group Example
  slug: webex-read-the-call-to-extension-locations-of-a-routing-group-example
- key_count: 6
  name: Webex Read The Contact Center Extensions Example
  slug: webex-read-the-contact-center-extensions-example
- key_count: 6
  name: Webex Read The Dial Plan Locations Of A Routing Group Example
  slug: webex-read-the-dial-plan-locations-of-a-routing-group-example
- key_count: 6
  name: Webex Read The Internal Dialing Configuration For A Location Example
  slug: webex-read-the-internal-dialing-configuration-for-a-location-example
- key_count: 6
  name: Webex Read The List Of Announcement Languages Example
  slug: webex-read-the-list-of-announcement-languages-example
- key_count: 6
  name: Webex Read The List Of Call Park Extensions Example
  slug: webex-read-the-list-of-call-park-extensions-example
- key_count: 6
  name: Webex Read The List Of Call Parks Example
  slug: webex-read-the-list-of-call-parks-example
- key_count: 6
  name: Webex Read The List Of Call Pickups Example
  slug: webex-read-the-list-of-call-pickups-example
- key_count: 6
  name: Webex Read The List Of Dial Patterns Example
  slug: webex-read-the-list-of-dial-patterns-example
- key_count: 6
  name: Webex Read The List Of Dial Plans Example
  slug: webex-read-the-list-of-dial-plans-example
- key_count: 6
  name: Webex Read The List Of Operating Modes Example
  slug: webex-read-the-list-of-operating-modes-example
- key_count: 6
  name: Webex Read The List Of Paging Groups Example
  slug: webex-read-the-list-of-paging-groups-example
- key_count: 6
  name: Webex Read The List Of Route Lists Example
  slug: webex-read-the-list-of-route-lists-example
- key_count: 6
  name: Webex Read The List Of Routing Choices Example
  slug: webex-read-the-list-of-routing-choices-example
- key_count: 6
  name: Webex Read The List Of Routing Groups Example
  slug: webex-read-the-list-of-routing-groups-example
- key_count: 6
  name: Webex Read The List Of Schedules Example
  slug: webex-read-the-list-of-schedules-example
- key_count: 6
  name: Webex Read The List Of Trunk Types Example
  slug: webex-read-the-list-of-trunk-types-example
- key_count: 6
  name: Webex Read The List Of Trunks Example
  slug: webex-read-the-list-of-trunks-example
- key_count: 6
  name: Webex Read The List Of Uc Manager Profiles Example
  slug: webex-read-the-list-of-uc-manager-profiles-example
- key_count: 6
  name: Webex Read The List Of Virtual Extensions Example
  slug: webex-read-the-list-of-virtual-extensions-example
- key_count: 6
  name: Webex Read The List Of Virtual Lines Example
  slug: webex-read-the-list-of-virtual-lines-example
- key_count: 6
  name: Webex Read The Pstn Connection Locations Of A Routing Group Example
  slug: webex-read-the-pstn-connection-locations-of-a-routing-group-example
- key_count: 6
  name: Webex Read The Route Lists Of A Routing Group Example
  slug: webex-read-the-route-lists-of-a-routing-group-example
- key_count: 6
  name: Webex Read The Usage Of A Routing Group Example
  slug: webex-read-the-usage-of-a-routing-group-example
- key_count: 6
  name: Webex Read Voicemail Settings For A Person Example
  slug: webex-read-voicemail-settings-for-a-person-example
- key_count: 6
  name: Webex Read Voicemail Settings For A Virtual Line Example
  slug: webex-read-voicemail-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Read Voicemail Settings For A Workspace Example
  slug: webex-read-voicemail-settings-for-a-workspace-example
- key_count: 6
  name: Webex Read Wrap Up Reason Example
  slug: webex-read-wrap-up-reason-example
- key_count: 6
  name: Webex Read Wrap Up Reason Settings Example
  slug: webex-read-wrap-up-reason-settings-example
- key_count: 6
  name: Webex Readcallbridgesettingsperson Example
  slug: webex-readcallbridgesettingsperson-example
- key_count: 6
  name: Webex Readdeviceoverridesettingsfororganization Example
  slug: webex-readdeviceoverridesettingsfororganization-example
- key_count: 6
  name: Webex Readlistoflinekeytemplates Example
  slug: webex-readlistoflinekeytemplates-example
- key_count: 6
  name: Webex Readthedectdevicetypelist Example
  slug: webex-readthedectdevicetypelist-example
- key_count: 6
  name: Webex Readthedectdevicetypelistdeprecated Example
  slug: webex-readthedectdevicetypelistdeprecated-example
- key_count: 6
  name: Webex Readthelistofbackgroundimages Example
  slug: webex-readthelistofbackgroundimages-example
- key_count: 6
  name: Webex Readthelistofsupporteddevices Example
  slug: webex-readthelistofsupporteddevices-example
- key_count: 6
  name: Webex Reassign Recordings Example
  slug: webex-reassign-recordings-example
- key_count: 6
  name: Webex Reassignagents Example
  slug: webex-reassignagents-example
- key_count: 6
  name: Webex Reassignhost Example
  slug: webex-reassignhost-example
- key_count: 6
  name: Webex Rebuildphonesconfiguration Example
  slug: webex-rebuildphonesconfiguration-example
- key_count: 6
  name: Webex Register A Data Source Example
  slug: webex-register-a-data-source-example
- key_count: 6
  name: Webex Reject Example
  slug: webex-reject-example
- key_count: 6
  name: Webex Remove Phone Numbers From A Location Example
  slug: webex-remove-phone-numbers-from-a-location-example
- key_count: 6
  name: Webex Removeidentitiesfromperson Example
  slug: webex-removeidentitiesfromperson-example
- key_count: 6
  name: Webex Removephonenumberfromdnclist Example
  slug: webex-removephonenumberfromdnclist-example
- key_count: 6
  name: Webex Reset Event Threshold Configuration Example
  slug: webex-reset-event-threshold-configuration-example
- key_count: 6
  name: Webex Reset Voicemail Pin Example
  slug: webex-reset-voicemail-pin-example
- key_count: 6
  name: Webex Reset Voicemail Pin For A Virtual Line Example
  slug: webex-reset-voicemail-pin-for-a-virtual-line-example
- key_count: 6
  name: Webex Reskillagent Example
  slug: webex-reskillagent-example
- key_count: 6
  name: Webex Restore Recordings From Recycle Bin Example
  slug: webex-restore-recordings-from-recycle-bin-example
- key_count: 6
  name: Webex Resume Example
  slug: webex-resume-example
- key_count: 6
  name: Webex Resumerecording Example
  slug: webex-resumerecording-example
- key_count: 6
  name: Webex Retrieve A Digit Pattern Details For The Workspace Example
  slug: webex-retrieve-a-digit-pattern-details-for-the-workspace-example
- key_count: 6
  name: Webex Retrieve A Persons Emergency Callback Number Dependencies Example
  slug: webex-retrieve-a-persons-emergency-callback-number-dependencies-example
- key_count: 6
  name: Webex Retrieve A Persons Monitoring Settings Example
  slug: webex-retrieve-a-persons-monitoring-settings-example
- key_count: 6
  name: Webex Retrieve A Persons Outgoing Calling Permissions Settings Example
  slug: webex-retrieve-a-persons-outgoing-calling-permissions-settings-example
- key_count: 6
  name: Webex Retrieve A Specific Translation Pattern For An Organization Example
  slug: webex-retrieve-a-specific-translation-pattern-for-an-organization-example
- key_count: 6
  name: Webex Retrieve A Virtual Lines Outgoing Calling Permissions Settin Example
  slug: webex-retrieve-a-virtual-lines-outgoing-calling-permissions-settin-example
- key_count: 6
  name: Webex Retrieve Access Codes For A Virtual Line Example
  slug: webex-retrieve-access-codes-for-a-virtual-line-example
- key_count: 6
  name: Webex Retrieve Access Codes For A Workspace Example
  slug: webex-retrieve-access-codes-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Agents Caller Id Information Example
  slug: webex-retrieve-agents-caller-id-information-example
- key_count: 6
  name: Webex Retrieve Agents List Of Available Caller Ids Example
  slug: webex-retrieve-agents-list-of-available-caller-ids-example
- key_count: 6
  name: Webex Retrieve All Customer Tags Example
  slug: webex-retrieve-all-customer-tags-example
- key_count: 6
  name: Webex Retrieve All Data Sources Example
  slug: webex-retrieve-all-data-sources-example
- key_count: 6
  name: Webex Retrieve All Digit Patterns For A Workspace Example
  slug: webex-retrieve-all-digit-patterns-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Anonymous Call Settings For A Workspace Example
  slug: webex-retrieve-anonymous-call-settings-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Barge In Call Settings For A Workspace Example
  slug: webex-retrieve-barge-in-call-settings-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Call Bridge Warning Tone Settings For A Workspace Example
  slug: webex-retrieve-call-bridge-warning-tone-settings-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Call Forwarding Settings For A Workspace Example
  slug: webex-retrieve-call-forwarding-settings-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Call Recording Settings For A Workspace Example
  slug: webex-retrieve-call-recording-settings-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Call Waiting Settings For A Workspace Example
  slug: webex-retrieve-call-waiting-settings-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Data Source Details Example
  slug: webex-retrieve-data-source-details-example
- key_count: 6
  name: Webex Retrieve Data Source Schemas Example
  slug: webex-retrieve-data-source-schemas-example
- key_count: 6
  name: Webex Retrieve Details Of A Specific Data Source Schema Example
  slug: webex-retrieve-details-of-a-specific-data-source-schema-example
- key_count: 6
  name: Webex Retrieve Digit Patterns For A Virtual Profile Example
  slug: webex-retrieve-digit-patterns-for-a-virtual-profile-example
- key_count: 6
  name: Webex Retrieve Donotdisturb Settings For A Workspace Example
  slug: webex-retrieve-donotdisturb-settings-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Errors For Disable Calling Location Job Example
  slug: webex-retrieve-errors-for-disable-calling-location-job-example
- key_count: 6
  name: Webex Retrieve Example
  slug: webex-retrieve-example
- key_count: 6
  name: Webex Retrieve Executive Assistant Settings For A Person Example
  slug: webex-retrieve-executive-assistant-settings-for-a-person-example
- key_count: 6
  name: Webex Retrieve Incoming Permission Settings For A Workspace Example
  slug: webex-retrieve-incoming-permission-settings-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Monitoring Settings For A Workspace Example
  slug: webex-retrieve-monitoring-settings-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Music On Hold Settings For A Virtual Line Example
  slug: webex-retrieve-music-on-hold-settings-for-a-virtual-line-example
- key_count: 6
  name: Webex Retrieve Music On Hold Settings For A Workspace Example
  slug: webex-retrieve-music-on-hold-settings-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Outgoing Permission Settings For A Workspace Example
  slug: webex-retrieve-outgoing-permission-settings-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Priority Alert Criteria For A Workspace Example
  slug: webex-retrieve-priority-alert-criteria-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Priority Alert Settings For A Workspace Example
  slug: webex-retrieve-priority-alert-settings-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Privacy Settings For A Workspace Example
  slug: webex-retrieve-privacy-settings-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Pstn Connection For A Location Example
  slug: webex-retrieve-pstn-connection-for-a-location-example
- key_count: 6
  name: Webex Retrieve Pstn Connection Options For A Location Example
  slug: webex-retrieve-pstn-connection-options-for-a-location-example
- key_count: 6
  name: Webex Retrieve Redsky Account Details For An Organization Example
  slug: webex-retrieve-redsky-account-details-for-an-organization-example
- key_count: 6
  name: Webex Retrieve Selective Accept Criteria For A Workspace Example
  slug: webex-retrieve-selective-accept-criteria-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Selective Accept Settings For A Workspace Example
  slug: webex-retrieve-selective-accept-settings-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Selective Forward Criteria For A Workspace Example
  slug: webex-retrieve-selective-forward-criteria-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Selective Forward Settings For A Workspace Example
  slug: webex-retrieve-selective-forward-settings-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Selective Reject Criteria For A Workspace Example
  slug: webex-retrieve-selective-reject-criteria-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Selective Reject Settings For A Workspace Example
  slug: webex-retrieve-selective-reject-settings-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Sequential Ring Criteria For A Workspace Example
  slug: webex-retrieve-sequential-ring-criteria-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Sequential Ring Settings For A Workspace Example
  slug: webex-retrieve-sequential-ring-settings-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Simultaneous Ring Criteria For A Workspace Example
  slug: webex-retrieve-simultaneous-ring-criteria-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Simultaneous Ring Settings For A Workspace Example
  slug: webex-retrieve-simultaneous-ring-settings-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Specified Digit Pattern Details For A Virtual Profi Example
  slug: webex-retrieve-specified-digit-pattern-details-for-a-virtual-profi-example
- key_count: 6
  name: Webex Retrieve The List Of Available Operating Modes In A Location Example
  slug: webex-retrieve-the-list-of-available-operating-modes-in-a-location-example
- key_count: 6
  name: Webex Retrieve The List Of Translation Patterns Example
  slug: webex-retrieve-the-list-of-translation-patterns-example
- key_count: 6
  name: Webex Retrieve Transfer Numbers For A Virtual Line Example
  slug: webex-retrieve-transfer-numbers-for-a-virtual-line-example
- key_count: 6
  name: Webex Retrieve Transfer Numbers Settings For A Workspace Example
  slug: webex-retrieve-transfer-numbers-settings-for-a-workspace-example
- key_count: 6
  name: Webex Retrieve Workspace Emergency Callback Number Dependencies Example
  slug: webex-retrieve-workspace-emergency-callback-number-dependencies-example
- key_count: 6
  name: Webex Retrieveaccesscodesforperson Example
  slug: webex-retrieveaccesscodesforperson-example
- key_count: 6
  name: Webex Retrieveagentscalleridinformation Example
  slug: webex-retrieveagentscalleridinformation-example
- key_count: 6
  name: Webex Retrieveagentslistofavailablecallerids Example
  slug: webex-retrieveagentslistofavailablecallerids-example
- key_count: 6
  name: Webex Retrievedigitpatterndetailsperson Example
  slug: webex-retrievedigitpatterndetailsperson-example
- key_count: 6
  name: Webex Retrievedigitpatternsforperson Example
  slug: webex-retrievedigitpatternsforperson-example
- key_count: 6
  name: Webex Retrievemusiconholdsettingsforperson Example
  slug: webex-retrievemusiconholdsettingsforperson-example
- key_count: 6
  name: Webex Retrievetransfernumbersforperson Example
  slug: webex-retrievetransfernumbersforperson-example
- key_count: 6
  name: Webex Safe Delete Check Before Disabling Calling Location Example
  slug: webex-safe-delete-check-before-disabling-calling-location-example
- key_count: 6
  name: Webex Saveallconfig 14 Example
  slug: webex-saveallconfig-14-example
- key_count: 6
  name: Webex Saveallconfig 15 Example
  slug: webex-saveallconfig-15-example
- key_count: 6
  name: Webex Saveallconfig 16 Example
  slug: webex-saveallconfig-16-example
- key_count: 6
  name: Webex Saveallconfig 19 Example
  slug: webex-saveallconfig-19-example
- key_count: 6
  name: Webex Saveallconfig 2 Example
  slug: webex-saveallconfig-2-example
- key_count: 6
  name: Webex Saveallconfig 3 Example
  slug: webex-saveallconfig-3-example
- key_count: 6
  name: Webex Saveallconfig 5 Example
  slug: webex-saveallconfig-5-example
- key_count: 6
  name: Webex Saveallconfig 8 Example
  slug: webex-saveallconfig-8-example
- key_count: 6
  name: Webex Saveallconfig 9 Example
  slug: webex-saveallconfig-9-example
- key_count: 6
  name: Webex Saveallconfigautocsatquestion1 Example
  slug: webex-saveallconfigautocsatquestion1-example
- key_count: 6
  name: Webex Saveallconfigautocsatquestion2 Example
  slug: webex-saveallconfigautocsatquestion2-example
- key_count: 6
  name: Webex Saveallconfiguserprofilegranularaccess Example
  slug: webex-saveallconfiguserprofilegranularaccess-example
- key_count: 6
  name: Webex Saveallconfigv2 Example
  slug: webex-saveallconfigv2-example
- key_count: 6
  name: Webex Search Available Members Example
  slug: webex-search-available-members-example
- key_count: 6
  name: Webex Search Groups Example
  slug: webex-search-groups-example
- key_count: 6
  name: Webex Searchmembers Example
  slug: webex-searchmembers-example
- key_count: 6
  name: Webex Searchsharedlineappearancemembers Example
  slug: webex-searchsharedlineappearancemembers-example
- key_count: 6
  name: Webex Searchsharedlineappearancemembersnew Example
  slug: webex-searchsharedlineappearancemembersnew-example
- key_count: 6
  name: Webex Set Call Recording Vendor For A Location Example
  slug: webex-set-call-recording-vendor-for-a-location-example
- key_count: 6
  name: Webex Set Organization Call Recording Vendor Example
  slug: webex-set-organization-call-recording-vendor-example
- key_count: 6
  name: Webex Setup Pstn Connection For A Location Example
  slug: webex-setup-pstn-connection-for-a-location-example
- key_count: 6
  name: Webex Start Conference Example
  slug: webex-start-conference-example
- key_count: 6
  name: Webex Startrecording Example
  slug: webex-startrecording-example
- key_count: 6
  name: Webex Stoprecording Example
  slug: webex-stoprecording-example
- key_count: 6
  name: Webex Subscription List On A Given Tag Name Or A Set Of Tags Example
  slug: webex-subscription-list-on-a-given-tag-name-or-a-set-of-tags-example
- key_count: 6
  name: Webex Switchautoattendantcallforwardingmode Example
  slug: webex-switchautoattendantcallforwardingmode-example
- key_count: 6
  name: Webex Switchcallqueuecallforwardingmode Example
  slug: webex-switchcallqueuecallforwardingmode-example
- key_count: 6
  name: Webex Switchhuntgroupcallforwardingmode Example
  slug: webex-switchhuntgroupcallforwardingmode-example
- key_count: 6
  name: Webex Test Call Routing Example
  slug: webex-test-call-routing-example
- key_count: 6
  name: Webex Transfer Example
  slug: webex-transfer-example
- key_count: 6
  name: Webex Transmitdtmf Example
  slug: webex-transmitdtmf-example
- key_count: 6
  name: Webex Trigger Directory Sync For A User Example
  slug: webex-trigger-directory-sync-for-a-user-example
- key_count: 6
  name: Webex Trigger Directory Sync For An Enterprise Example
  slug: webex-trigger-directory-sync-for-an-enterprise-example
- key_count: 6
  name: Webex Trigger On Demand Test For Cluster Example
  slug: webex-trigger-on-demand-test-for-cluster-example
- key_count: 6
  name: Webex Trigger On Demand Test For Node Example
  slug: webex-trigger-on-demand-test-for-node-example
- key_count: 6
  name: Webex Unclaim Domain Example
  slug: webex-unclaim-domain-example
- key_count: 6
  name: Webex Undeafen Participant Example
  slug: webex-undeafen-participant-example
- key_count: 6
  name: Webex Unlockcallerreputationprovider Example
  slug: webex-unlockcallerreputationprovider-example
- key_count: 6
  name: Webex Unmute Example
  slug: webex-unmute-example
- key_count: 6
  name: Webex Unverify Domain Example
  slug: webex-unverify-domain-example
- key_count: 6
  name: Webex Update A Broadworks Subscriber Example
  slug: webex-update-a-broadworks-subscriber-example
- key_count: 6
  name: Webex Update A Call Park Example
  slug: webex-update-a-call-park-example
- key_count: 6
  name: Webex Update A Call Park Extension Example
  slug: webex-update-a-call-park-extension-example
- key_count: 6
  name: Webex Update A Call Pickup Example
  slug: webex-update-a-call-pickup-example
- key_count: 6
  name: Webex Update A Contact Example
  slug: webex-update-a-contact-example
- key_count: 6
  name: Webex Update A Data Source Example
  slug: webex-update-a-data-source-example
- key_count: 6
  name: Webex Update A Group Example
  slug: webex-update-a-group-example
- key_count: 6
  name: Webex Update A Group With Patch Example
  slug: webex-update-a-group-with-patch-example
- key_count: 6
  name: Webex Update A Group With Put Example
  slug: webex-update-a-group-with-put-example
- key_count: 6
  name: Webex Update A Location Emergency Call Notification Example
  slug: webex-update-a-location-emergency-call-notification-example
- key_count: 6
  name: Webex Update A Location Emergency Callback Number Example
  slug: webex-update-a-location-emergency-callback-number-example
- key_count: 6
  name: Webex Update A Locations Redsky Compliance Status Example
  slug: webex-update-a-locations-redsky-compliance-status-example
- key_count: 6
  name: Webex Update A Meeting Invitee Example
  slug: webex-update-a-meeting-invitee-example
- key_count: 6
  name: Webex Update A Membership Example
  slug: webex-update-a-membership-example
- key_count: 6
  name: Webex Update A Outgoing Permission Digit Pattern For A Location Example
  slug: webex-update-a-outgoing-permission-digit-pattern-for-a-location-example
- key_count: 6
  name: Webex Update A Paging Group Example
  slug: webex-update-a-paging-group-example
- key_count: 6
  name: Webex Update A Participant Example
  slug: webex-update-a-participant-example
- key_count: 6
  name: Webex Update A Person Example
  slug: webex-update-a-person-example
- key_count: 6
  name: Webex Update A Persons Emergency Callback Number Example
  slug: webex-update-a-persons-emergency-callback-number-example
- key_count: 6
  name: Webex Update A Redsky Building Address For A Location Example
  slug: webex-update-a-redsky-building-address-for-a-location-example
- key_count: 6
  name: Webex Update A Resource Group Membership Example
  slug: webex-update-a-resource-group-membership-example
- key_count: 6
  name: Webex Update A Room Example
  slug: webex-update-a-room-example
- key_count: 6
  name: Webex Update A Room Tab Example
  slug: webex-update-a-room-tab-example
- key_count: 6
  name: Webex Update A Schedule Event Example
  slug: webex-update-a-schedule-event-example
- key_count: 6
  name: Webex Update A Schedule Example
  slug: webex-update-a-schedule-example
- key_count: 6
  name: Webex Update A Team Example
  slug: webex-update-a-team-example
- key_count: 6
  name: Webex Update A Team Membership Example
  slug: webex-update-a-team-membership-example
- key_count: 6
  name: Webex Update A Tracking Code Example
  slug: webex-update-a-tracking-code-example
- key_count: 6
  name: Webex Update A Transcript Snippet Example
  slug: webex-update-a-transcript-snippet-example
- key_count: 6
  name: Webex Update A User With Patch Example
  slug: webex-update-a-user-with-patch-example
- key_count: 6
  name: Webex Update A User With Put Example
  slug: webex-update-a-user-with-put-example
- key_count: 6
  name: Webex Update A Virtual Extension Example
  slug: webex-update-a-virtual-extension-example
- key_count: 6
  name: Webex Update A Virtual Line Example
  slug: webex-update-a-virtual-line-example
- key_count: 6
  name: Webex Update A Virtual Lines Emergency Callback Settings Example
  slug: webex-update-a-virtual-lines-emergency-callback-settings-example
- key_count: 6
  name: Webex Update A Webhook Example
  slug: webex-update-a-webhook-example
- key_count: 6
  name: Webex Update A Wholesale Customer Example
  slug: webex-update-a-wholesale-customer-example
- key_count: 6
  name: Webex Update A Wholesale Subscriber Example
  slug: webex-update-a-wholesale-subscriber-example
- key_count: 6
  name: Webex Update A Workspace Emergency Callback Number Example
  slug: webex-update-a-workspace-emergency-callback-number-example
- key_count: 6
  name: Webex Update A Workspace Location Example
  slug: webex-update-a-workspace-location-example
- key_count: 6
  name: Webex Update A Workspace Location Floor Example
  slug: webex-update-a-workspace-location-floor-example
- key_count: 6
  name: Webex Update An Ecm Linked Folder Example
  slug: webex-update-an-ecm-linked-folder-example
- key_count: 6
  name: Webex Update An Event For A Persons Schedule Example
  slug: webex-update-an-event-for-a-persons-schedule-example
- key_count: 6
  name: Webex Update An Organization Emergency Call Notification Example
  slug: webex-update-an-organization-emergency-call-notification-example
- key_count: 6
  name: Webex Update An Organization Example
  slug: webex-update-an-organization-example
- key_count: 6
  name: Webex Update An Organizations Ms Teams Setting Example
  slug: webex-update-an-organizations-ms-teams-setting-example
- key_count: 6
  name: Webex Update Audio Options Example
  slug: webex-update-audio-options-example
- key_count: 6
  name: Webex Update Call Park Settings Example
  slug: webex-update-call-park-settings-example
- key_count: 6
  name: Webex Update Call Recording Settings Example
  slug: webex-update-call-recording-settings-example
- key_count: 6
  name: Webex Update Call Recording Terms Of Service Settings Example
  slug: webex-update-call-recording-terms-of-service-settings-example
- key_count: 6
  name: Webex Update Dect Network Example
  slug: webex-update-dect-network-example
- key_count: 6
  name: Webex Update Dect Network Handset Example
  slug: webex-update-dect-network-handset-example
- key_count: 6
  name: Webex Update Dect Serviceability Password Status Example
  slug: webex-update-dect-serviceability-password-status-example
- key_count: 6
  name: Webex Update Default Site Example
  slug: webex-update-default-site-example
- key_count: 6
  name: Webex Update Device Configurations Example
  slug: webex-update-device-configurations-example
- key_count: 6
  name: Webex Update Directory Search For A Virtual Line Example
  slug: webex-update-directory-search-for-a-virtual-line-example
- key_count: 6
  name: Webex Update Directory Sync For A Broadworks Enterprise Example
  slug: webex-update-directory-sync-for-a-broadworks-enterprise-example
- key_count: 6
  name: Webex Update Event Threshold Configuration Example
  slug: webex-update-event-threshold-configuration-example
- key_count: 6
  name: Webex Update Location Outgoing Permission Example
  slug: webex-update-location-outgoing-permission-example
- key_count: 6
  name: Webex Update Location Voicemail Example
  slug: webex-update-location-voicemail-example
- key_count: 6
  name: Webex Update Location Webex Calling Details Example
  slug: webex-update-location-webex-calling-details-example
- key_count: 6
  name: Webex Update Meeting Common Settings Configuration Example
  slug: webex-update-meeting-common-settings-configuration-example
- key_count: 6
  name: Webex Update Music On Hold Example
  slug: webex-update-music-on-hold-example
- key_count: 6
  name: Webex Update Personal Meeting Room Options Example
  slug: webex-update-personal-meeting-room-options-example
- key_count: 6
  name: Webex Update Private Network Connect Example
  slug: webex-update-private-network-connect-example
- key_count: 6
  name: Webex Update Redsky Service Settings Example
  slug: webex-update-redsky-service-settings-example
- key_count: 6
  name: Webex Update Scheduling Options Example
  slug: webex-update-scheduling-options-example
- key_count: 6
  name: Webex Update Screen Pop Configuration Example
  slug: webex-update-screen-pop-configuration-example
- key_count: 6
  name: Webex Update Single Number Reach Settings For A Number Example
  slug: webex-update-single-number-reach-settings-for-a-number-example
- key_count: 6
  name: Webex Update Single Number Reach Settings For A Person Example
  slug: webex-update-single-number-reach-settings-for-a-person-example
- key_count: 6
  name: Webex Update The Location Call Captions Settings Example
  slug: webex-update-the-location-call-captions-settings-example
- key_count: 6
  name: Webex Update The Location Compliance Announcement Example
  slug: webex-update-the-location-compliance-announcement-example
- key_count: 6
  name: Webex Update The Organization Call Captions Settings Example
  slug: webex-update-the-organization-call-captions-settings-example
- key_count: 6
  name: Webex Update The Organization Compliance Announcement Example
  slug: webex-update-the-organization-compliance-announcement-example
- key_count: 6
  name: Webex Update The Organization Music On Hold Configuration Example
  slug: webex-update-the-organization-music-on-hold-configuration-example
- key_count: 6
  name: Webex Update The Organization Redsky Accounts Compliance Status Example
  slug: webex-update-the-organization-redsky-accounts-compliance-status-example
- key_count: 6
  name: Webex Update User Session Types Example
  slug: webex-update-user-session-types-example
- key_count: 6
  name: Webex Update User Tracking Codes Example
  slug: webex-update-user-tracking-codes-example
- key_count: 6
  name: Webex Update Video Options Example
  slug: webex-update-video-options-example
- key_count: 6
  name: Webex Update Voice Portal Hot Desking Sign In Details For A Locati Example
  slug: webex-update-voice-portal-hot-desking-sign-in-details-for-a-locati-example
- key_count: 6
  name: Webex Update Voice Portal Hot Desking Sign In Details For A User Example
  slug: webex-update-voice-portal-hot-desking-sign-in-details-for-a-user-example
- key_count: 6
  name: Webex Update Voicemail Rules Example
  slug: webex-update-voicemail-rules-example
- key_count: 6
  name: Webex Update Voicemail Settings Example
  slug: webex-update-voicemail-settings-example
- key_count: 6
  name: Webex Update Voiceportal Example
  slug: webex-update-voiceportal-example
- key_count: 6
  name: Webex Update Wrap Up Reason Example
  slug: webex-update-wrap-up-reason-example
- key_count: 6
  name: Webex Update Wrap Up Reason Settings Example
  slug: webex-update-wrap-up-reason-settings-example
- key_count: 6
  name: Webex Updateagentcallqueuesettings Example
  slug: webex-updateagentcallqueuesettings-example
- key_count: 6
  name: Webex Updateannouncementplaylist Example
  slug: webex-updateannouncementplaylist-example
- key_count: 6
  name: Webex Updateautoattendant Example
  slug: webex-updateautoattendant-example
- key_count: 6
  name: Webex Updateautoattendantcallforwardingsettings Example
  slug: webex-updateautoattendantcallforwardingsettings-example
- key_count: 6
  name: Webex Updateautoattendantselectivecallforwardingrule Example
  slug: webex-updateautoattendantselectivecallforwardingrule-example
- key_count: 6
  name: Webex Updatebreakoutsessions Example
  slug: webex-updatebreakoutsessions-example
- key_count: 6
  name: Webex Updatebroadworksworkspace Example
  slug: webex-updatebroadworksworkspace-example
- key_count: 6
  name: Webex Updatecallerreputationprovidersettings Example
  slug: webex-updatecallerreputationprovidersettings-example
- key_count: 6
  name: Webex Updatecallqueuecallforwardingsettings Example
  slug: webex-updatecallqueuecallforwardingsettings-example
- key_count: 6
  name: Webex Updatecallqueueforcedforward Example
  slug: webex-updatecallqueueforcedforward-example
- key_count: 6
  name: Webex Updatecallqueueholidayservice Example
  slug: webex-updatecallqueueholidayservice-example
- key_count: 6
  name: Webex Updatecallqueuenightservice Example
  slug: webex-updatecallqueuenightservice-example
- key_count: 6
  name: Webex Updatecallqueueselectivecallforwardingrule Example
  slug: webex-updatecallqueueselectivecallforwardingrule-example
- key_count: 6
  name: Webex Updatecallqueuestrandedcalls Example
  slug: webex-updatecallqueuestrandedcalls-example
- key_count: 6
  name: Webex Updatecallqueuesupervisoragents Example
  slug: webex-updatecallqueuesupervisoragents-example
- key_count: 6
  name: Webex Updateconfig 10 Example
  slug: webex-updateconfig-10-example
- key_count: 6
  name: Webex Updateconfig 16 Example
  slug: webex-updateconfig-16-example
- key_count: 6
  name: Webex Updateconfig 17 Example
  slug: webex-updateconfig-17-example
- key_count: 6
  name: Webex Updateconfig 18 Example
  slug: webex-updateconfig-18-example
- key_count: 6
  name: Webex Updateconfig 19 Example
  slug: webex-updateconfig-19-example
- key_count: 6
  name: Webex Updateconfig 2 Example
  slug: webex-updateconfig-2-example
- key_count: 6
  name: Webex Updateconfig 22 Example
  slug: webex-updateconfig-22-example
- key_count: 6
  name: Webex Updateconfig 28 Example
  slug: webex-updateconfig-28-example
- key_count: 6
  name: Webex Updateconfig 3 Example
  slug: webex-updateconfig-3-example
- key_count: 6
  name: Webex Updateconfig 4 Example
  slug: webex-updateconfig-4-example
- key_count: 6
  name: Webex Updateconfig 6 Example
  slug: webex-updateconfig-6-example
- key_count: 6
  name: Webex Updateconfig 9 Example
  slug: webex-updateconfig-9-example
- key_count: 6
  name: Webex Updateconfigagentburnout Example
  slug: webex-updateconfigagentburnout-example
- key_count: 6
  name: Webex Updateconfigautocsat Example
  slug: webex-updateconfigautocsat-example
- key_count: 6
  name: Webex Updateconfiggeneratedsummaries Example
  slug: webex-updateconfiggeneratedsummaries-example
- key_count: 6
  name: Webex Updateconfiguserprofilegranularaccess Example
  slug: webex-updateconfiguserprofilegranularaccess-example
- key_count: 6
  name: Webex Updatecontactliststatus Example
  slug: webex-updatecontactliststatus-example
- key_count: 6
  name: Webex Updatecontactstatusincontactlist Example
  slug: webex-updatecontactstatusincontactlist-example
- key_count: 6
  name: Webex Updatedevicesettings Example
  slug: webex-updatedevicesettings-example
- key_count: 6
  name: Webex Updatedevicesettingsforaperson Example
  slug: webex-updatedevicesettingsforaperson-example
- key_count: 6
  name: Webex Updatedevicesettingsforaworkspace Example
  slug: webex-updatedevicesettingsforaworkspace-example
- key_count: 6
  name: Webex Updateemergencyaddressforphonenumber Example
  slug: webex-updateemergencyaddressforphonenumber-example
- key_count: 6
  name: Webex Updateemergencyaddressoflocation Example
  slug: webex-updateemergencyaddressoflocation-example
- key_count: 6
  name: Webex Updatehuntgroup Example
  slug: webex-updatehuntgroup-example
- key_count: 6
  name: Webex Updatehuntgroupcallforwardingsettings Example
  slug: webex-updatehuntgroupcallforwardingsettings-example
- key_count: 6
  name: Webex Updatehuntgroupselectivecallforwardingrule Example
  slug: webex-updatehuntgroupselectivecallforwardingrule-example
- key_count: 6
  name: Webex Updateinterpreterbyid Example
  slug: webex-updateinterpreterbyid-example
- key_count: 6
  name: Webex Updatelocation Example
  slug: webex-updatelocation-example
- key_count: 6
  name: Webex Updatelocationfloor Example
  slug: webex-updatelocationfloor-example
- key_count: 6
  name: Webex Updatemeeting Example
  slug: webex-updatemeeting-example
- key_count: 6
  name: Webex Updatemeetingcontrol Example
  slug: webex-updatemeetingcontrol-example
- key_count: 6
  name: Webex Updatemeetingregistration Example
  slug: webex-updatemeetingregistration-example
- key_count: 6
  name: Webex Updatemeetingsimultaneousinterpretation Example
  slug: webex-updatemeetingsimultaneousinterpretation-example
- key_count: 6
  name: Webex Updatemembersondevice Example
  slug: webex-updatemembersondevice-example
- key_count: 6
  name: Webex Updatemyanonymouscallrejectsettings Example
  slug: webex-updatemyanonymouscallrejectsettings-example
- key_count: 6
  name: Webex Updatemycallnotifycriteriasettings Example
  slug: webex-updatemycallnotifycriteriasettings-example
- key_count: 6
  name: Webex Updatemycallnotifysettings Example
  slug: webex-updatemycallnotifysettings-example
- key_count: 6
  name: Webex Updatemycallpoliciessettings Example
  slug: webex-updatemycallpoliciessettings-example
- key_count: 6
  name: Webex Updatemycallwaitingsettings Example
  slug: webex-updatemycallwaitingsettings-example
- key_count: 6
  name: Webex Updatemydonotdisturbsettings Example
  slug: webex-updatemydonotdisturbsettings-example
- key_count: 6
  name: Webex Updatemyexecutivealertsettings Example
  slug: webex-updatemyexecutivealertsettings-example
- key_count: 6
  name: Webex Updatemyexecutivecallfilteringcriteria Example
  slug: webex-updatemyexecutivecallfilteringcriteria-example
- key_count: 6
  name: Webex Updatemyexecutivecallfilteringsettings Example
  slug: webex-updatemyexecutivecallfilteringsettings-example
- key_count: 6
  name: Webex Updatemyexecutivescreeningsettings Example
  slug: webex-updatemyexecutivescreeningsettings-example
- key_count: 6
  name: Webex Updatemypriorityalertcriteriasettings Example
  slug: webex-updatemypriorityalertcriteriasettings-example
- key_count: 6
  name: Webex Updatemypriorityalertsettings Example
  slug: webex-updatemypriorityalertsettings-example
- key_count: 6
  name: Webex Updatemyschedule Example
  slug: webex-updatemyschedule-example
- key_count: 6
  name: Webex Updatemyscheduleevent Example
  slug: webex-updatemyscheduleevent-example
- key_count: 6
  name: Webex Updatemyselectiveacceptsettings Example
  slug: webex-updatemyselectiveacceptsettings-example
- key_count: 6
  name: Webex Updatemyselectivecallacceptcriteriasettings Example
  slug: webex-updatemyselectivecallacceptcriteriasettings-example
- key_count: 6
  name: Webex Updatemyselectivecallforwardingcriteriasettings Example
  slug: webex-updatemyselectivecallforwardingcriteriasettings-example
- key_count: 6
  name: Webex Updatemyselectivecallrejectcriteriasettings Example
  slug: webex-updatemyselectivecallrejectcriteriasettings-example
- key_count: 6
  name: Webex Updatemyselectiveforwardsettings Example
  slug: webex-updatemyselectiveforwardsettings-example
- key_count: 6
  name: Webex Updatemyselectiverejectsettings Example
  slug: webex-updatemyselectiverejectsettings-example
- key_count: 6
  name: Webex Updatemysequentialringcriteriasettings Example
  slug: webex-updatemysequentialringcriteriasettings-example
- key_count: 6
  name: Webex Updatemysequentialringsettings Example
  slug: webex-updatemysequentialringsettings-example
- key_count: 6
  name: Webex Updatemysimultaneousringcriteria Example
  slug: webex-updatemysimultaneousringcriteria-example
- key_count: 6
  name: Webex Updatemysimultaneousringsettings Example
  slug: webex-updatemysimultaneousringsettings-example
- key_count: 6
  name: Webex Updatepersonexecutivealertsettings Example
  slug: webex-updatepersonexecutivealertsettings-example
- key_count: 6
  name: Webex Updatepersonexecutivecallfilteringcriteria Example
  slug: webex-updatepersonexecutivecallfilteringcriteria-example
- key_count: 6
  name: Webex Updatepersonexecutivecallfilteringsettings Example
  slug: webex-updatepersonexecutivecallfilteringsettings-example
- key_count: 6
  name: Webex Updatepersonexecutivescreeningsettings Example
  slug: webex-updatepersonexecutivescreeningsettings-example
- key_count: 6
  name: Webex Updateplaylistlocations Example
  slug: webex-updateplaylistlocations-example
- key_count: 6
  name: Webex Updaterecordingsharebyid Example
  slug: webex-updaterecordingsharebyid-example
- key_count: 6
  name: Webex Updaterecordingsharebylink Example
  slug: webex-updaterecordingsharebylink-example
- key_count: 6
  name: Webex Updateresourcecollection Example
  slug: webex-updateresourcecollection-example
- key_count: 6
  name: Webex Updateresourcetoresourcecollection Example
  slug: webex-updateresourcetoresourcecollection-example
- key_count: 6
  name: Webex Updatesdynamicdevicesettingsacrossorganizationorlocation Example
  slug: webex-updatesdynamicdevicesettingsacrossorganizationorlocation-example
- key_count: 6
  name: Webex Updatespecifiedsettingsforthedevice Example
  slug: webex-updatespecifiedsettingsforthedevice-example
- key_count: 6
  name: Webex Updatethirdpartydevice Example
  slug: webex-updatethirdpartydevice-example
- key_count: 6
  name: Webex Updateuserselectivecallacceptcriteria Example
  slug: webex-updateuserselectivecallacceptcriteria-example
- key_count: 6
  name: Webex Updateuserselectivecallforwardingcriterialist Example
  slug: webex-updateuserselectivecallforwardingcriterialist-example
- key_count: 6
  name: Webex Updateuserselectivecallrejectioncriterialist Example
  slug: webex-updateuserselectivecallrejectioncriterialist-example
- key_count: 6
  name: Webex Updatev2Config Example
  slug: webex-updatev2config-example
- key_count: 6
  name: Webex Updateworkspace Example
  slug: webex-updateworkspace-example
- key_count: 6
  name: Webex Upload A Binary Announcement Greeting At Organization Level Example
  slug: webex-upload-a-binary-announcement-greeting-at-organization-level-example
- key_count: 6
  name: Webex Upload A Binary Announcement Greeting At The Location Level Example
  slug: webex-upload-a-binary-announcement-greeting-at-the-location-level-example
- key_count: 6
  name: Webex Uploadadevicebackgroundimage Example
  slug: webex-uploadadevicebackgroundimage-example
- key_count: 6
  name: Webex User Bulk Api Example
  slug: webex-user-bulk-api-example
- key_count: 6
  name: Webex Validate A Dial Pattern Example
  slug: webex-validate-a-dial-pattern-example
- key_count: 6
  name: Webex Validate An External Phone Number Example
  slug: webex-validate-an-external-phone-number-example
- key_count: 6
  name: Webex Validate Extensions Example
  slug: webex-validate-extensions-example
- key_count: 6
  name: Webex Validate Phone Numbers Example
  slug: webex-validate-phone-numbers-example
- key_count: 6
  name: Webex Validate The List Of Extensions Example
  slug: webex-validate-the-list-of-extensions-example
- key_count: 6
  name: Webex Validate The Prefix And Extension Pattern For A Virtual Exte Example
  slug: webex-validate-the-prefix-and-extension-pattern-for-a-virtual-exte-example
- key_count: 6
  name: Webex Validate Wrap Up Reason Example
  slug: webex-validate-wrap-up-reason-example
- key_count: 6
  name: Webex Validatealistofmacaddress Example
  slug: webex-validatealistofmacaddress-example
- key_count: 6
  name: Webex Validateorinitiatemoveusersjob Example
  slug: webex-validateorinitiatemoveusersjob-example
- key_count: 6
  name: Webex Verify Domain Example
  slug: webex-verify-domain-example
- key_count: 6
  name: Webex Voice Portal Hot Desking Sign In Details For A Location Example
  slug: webex-voice-portal-hot-desking-sign-in-details-for-a-location-example
- key_count: 6
  name: Webex Voice Portal Hot Desking Sign In Details For A User Example
  slug: webex-voice-portal-hot-desking-sign-in-details-for-a-user-example
- key_count: 6
  name: Webex Workspace Duration Metrics Example
  slug: webex-workspace-duration-metrics-example
- key_count: 6
  name: Webex Workspace Metrics Example
  slug: webex-workspace-metrics-example
- key_count: 2
  name: Wholesale Acd Object Device Example
  slug: wholesale-acd-object-device-example
- key_count: 2
  name: Wholesale Acd Object Example
  slug: wholesale-acd-object-example
- key_count: 3
  name: Wholesale Admin Batch Start Job Object Location Customizations Example
  slug: wholesale-admin-batch-start-job-object-location-customizations-example
- key_count: 4
  name: Wholesale Audio Codec Priority Object Device Example
  slug: wholesale-audio-codec-priority-object-device-example
- key_count: 4
  name: Wholesale Audio Codec Priority Object Example
  slug: wholesale-audio-codec-priority-object-example
- key_count: 2
  name: Wholesale Bluetooth Object Device Example
  slug: wholesale-bluetooth-object-device-example
- key_count: 5
  name: Wholesale Bluetooth Object Example
  slug: wholesale-bluetooth-object-example
features:
- 'Cisco Webex: hundreds of services across Collaboration'
- 'Detailed pricing: see https://www.webex.com/pricing/index.html'
- 'Service: Webex Meetings'
- 'Service: Webex Calling'
- 'Service: Webex Messaging'
- 'Service: Webex Events'
- 'Service: Webex Webinars'
- 'Service: Webex Contact Center'
- 'Service: Webex Connect (CPaaS)'
- 'Service: Free / Webex Plus / Webex Suite / Enterprise tiers'
finops:
- has_sources: true
  method: generated
  name: Webex Finops
  primary_unit: ''
  service_category: Collaboration
  slug: webex-finops
  template: false
image: https://developer.webex.com/images/webex-logo.png
integrations:
- description: Webex for Salesforce integration for CRM-embedded collaboration.
  name: Salesforce
- description: Interoperability integration between Webex and Microsoft Teams.
  name: Microsoft Teams
- description: Webex integration with Slack for cross-platform notifications and workflows.
  name: Slack
- description: Webex App Hub integration with Atlassian Jira for project tracking.
  name: Jira
- description: Webex integration with ServiceNow for IT service management workflows.
  name: ServiceNow
- description: Webex integration with Google Calendar and Gmail.
  name: Google Workspace
json_schemas:
- name: AcdObjectDevice
  property_count: 2
  slug: admin-acd-object-device
- name: AcdObject
  property_count: 2
  slug: admin-acd-object
- name: ActivationStates
  property_count: 0
  slug: admin-activation-states
- name: AdminBatchStartJobObjectLocationCustomizations
  property_count: 3
  slug: admin-admin-batch-start-job-object-location-customizations
- name: AtaDtmfMethodObject
  property_count: 0
  slug: admin-ata-dtmf-method-object
- name: AtaDtmfModeObject
  property_count: 0
  slug: admin-ata-dtmf-mode-object
- name: AudioCodecPriorityObjectDevice
  property_count: 4
  slug: admin-audio-codec-priority-object-device
- name: AudioCodecPriorityObject
  property_count: 4
  slug: admin-audio-codec-priority-object
- name: AuthenticationMethodObject
  property_count: 0
  slug: admin-authentication-method-object
- name: BackgroundImageColor
  property_count: 0
  slug: admin-background-image-color
- name: BackgroundImage
  property_count: 0
  slug: admin-background-image
- name: BacklightTimerObjectDevice
  property_count: 0
  slug: admin-backlight-timer-object-device
- name: BacklightTimerObject
  property_count: 0
  slug: admin-backlight-timer-object
- name: BacklightTimer68XXDevice
  property_count: 0
  slug: admin-backlight-timer68-xx-device
- name: BacklightTimer68XX
  property_count: 0
  slug: admin-backlight-timer68-xx
- name: BluetoothObjectDevice
  property_count: 2
  slug: admin-bluetooth-object-device
- name: BluetoothObject
  property_count: 5
  slug: admin-bluetooth-object
- name: CallForwardExpandedSoftKey
  property_count: 0
  slug: admin-call-forward-expanded-soft-key
- name: CallHistoryMethod
  property_count: 0
  slug: admin-call-history-method
- name: CommSecurityType
  property_count: 0
  slug: admin-comm-security-type
- name: AcdObjectDevice
  property_count: 2
  slug: broadworks-acd-object-device
- name: AcdObject
  property_count: 2
  slug: broadworks-acd-object
- name: ActivationStates
  property_count: 0
  slug: broadworks-activation-states
- name: AdminBatchStartJobObjectLocationCustomizations
  property_count: 3
  slug: broadworks-admin-batch-start-job-object-location-customizations
- name: AtaDtmfMethodObject
  property_count: 0
  slug: broadworks-ata-dtmf-method-object
- name: AtaDtmfModeObject
  property_count: 0
  slug: broadworks-ata-dtmf-mode-object
- name: AudioCodecPriorityObjectDevice
  property_count: 4
  slug: broadworks-audio-codec-priority-object-device
- name: AudioCodecPriorityObject
  property_count: 4
  slug: broadworks-audio-codec-priority-object
- name: AuthenticationMethodObject
  property_count: 0
  slug: broadworks-authentication-method-object
- name: BackgroundImageColor
  property_count: 0
  slug: broadworks-background-image-color
- name: BackgroundImage
  property_count: 0
  slug: broadworks-background-image
- name: BacklightTimerObjectDevice
  property_count: 0
  slug: broadworks-backlight-timer-object-device
- name: BacklightTimerObject
  property_count: 0
  slug: broadworks-backlight-timer-object
- name: BacklightTimer68XXDevice
  property_count: 0
  slug: broadworks-backlight-timer68-xx-device
- name: BacklightTimer68XX
  property_count: 0
  slug: broadworks-backlight-timer68-xx
- name: BluetoothObjectDevice
  property_count: 2
  slug: broadworks-bluetooth-object-device
- name: BluetoothObject
  property_count: 5
  slug: broadworks-bluetooth-object
- name: CallForwardExpandedSoftKey
  property_count: 0
  slug: broadworks-call-forward-expanded-soft-key
- name: CallHistoryMethod
  property_count: 0
  slug: broadworks-call-history-method
- name: CommSecurityType
  property_count: 0
  slug: broadworks-comm-security-type
- name: AcdObjectDevice
  property_count: 2
  slug: cloud-calling-acd-object-device
- name: AcdObject
  property_count: 2
  slug: cloud-calling-acd-object
- name: ActivationStates
  property_count: 0
  slug: cloud-calling-activation-states
- name: AdminBatchStartJobObjectLocationCustomizations
  property_count: 3
  slug: cloud-calling-admin-batch-start-job-object-location-customizations
- name: AtaDtmfMethodObject
  property_count: 0
  slug: cloud-calling-ata-dtmf-method-object
- name: AtaDtmfModeObject
  property_count: 0
  slug: cloud-calling-ata-dtmf-mode-object
- name: AudioCodecPriorityObjectDevice
  property_count: 4
  slug: cloud-calling-audio-codec-priority-object-device
- name: AudioCodecPriorityObject
  property_count: 4
  slug: cloud-calling-audio-codec-priority-object
- name: AuthenticationMethodObject
  property_count: 0
  slug: cloud-calling-authentication-method-object
- name: BackgroundImageColor
  property_count: 0
  slug: cloud-calling-background-image-color
- name: BackgroundImage
  property_count: 0
  slug: cloud-calling-background-image
- name: BacklightTimerObjectDevice
  property_count: 0
  slug: cloud-calling-backlight-timer-object-device
- name: BacklightTimerObject
  property_count: 0
  slug: cloud-calling-backlight-timer-object
- name: BacklightTimer68XXDevice
  property_count: 0
  slug: cloud-calling-backlight-timer68-xx-device
- name: BacklightTimer68XX
  property_count: 0
  slug: cloud-calling-backlight-timer68-xx
- name: BluetoothObjectDevice
  property_count: 2
  slug: cloud-calling-bluetooth-object-device
- name: BluetoothObject
  property_count: 5
  slug: cloud-calling-bluetooth-object
- name: CallForwardExpandedSoftKey
  property_count: 0
  slug: cloud-calling-call-forward-expanded-soft-key
- name: CallHistoryMethod
  property_count: 0
  slug: cloud-calling-call-history-method
- name: CommSecurityType
  property_count: 0
  slug: cloud-calling-comm-security-type
- name: AcdObjectDevice
  property_count: 2
  slug: contact-center-acd-object-device
- name: AcdObject
  property_count: 2
  slug: contact-center-acd-object
- name: ActivationStates
  property_count: 0
  slug: contact-center-activation-states
- name: AdminBatchStartJobObjectLocationCustomizations
  property_count: 3
  slug: contact-center-admin-batch-start-job-object-location-customizations
- name: AtaDtmfMethodObject
  property_count: 0
  slug: contact-center-ata-dtmf-method-object
- name: AtaDtmfModeObject
  property_count: 0
  slug: contact-center-ata-dtmf-mode-object
- name: AudioCodecPriorityObjectDevice
  property_count: 4
  slug: contact-center-audio-codec-priority-object-device
- name: AudioCodecPriorityObject
  property_count: 4
  slug: contact-center-audio-codec-priority-object
- name: AuthenticationMethodObject
  property_count: 0
  slug: contact-center-authentication-method-object
- name: BackgroundImageColor
  property_count: 0
  slug: contact-center-background-image-color
- name: BackgroundImage
  property_count: 0
  slug: contact-center-background-image
- name: BacklightTimerObjectDevice
  property_count: 0
  slug: contact-center-backlight-timer-object-device
- name: BacklightTimerObject
  property_count: 0
  slug: contact-center-backlight-timer-object
- name: BacklightTimer68XXDevice
  property_count: 0
  slug: contact-center-backlight-timer68-xx-device
- name: BacklightTimer68XX
  property_count: 0
  slug: contact-center-backlight-timer68-xx
- name: BluetoothObjectDevice
  property_count: 2
  slug: contact-center-bluetooth-object-device
- name: BluetoothObject
  property_count: 5
  slug: contact-center-bluetooth-object
- name: CallForwardExpandedSoftKey
  property_count: 0
  slug: contact-center-call-forward-expanded-soft-key
- name: CallHistoryMethod
  property_count: 0
  slug: contact-center-call-history-method
- name: CommSecurityType
  property_count: 0
  slug: contact-center-comm-security-type
- name: AcdObjectDevice
  property_count: 2
  slug: device-acd-object-device
- name: AcdObject
  property_count: 2
  slug: device-acd-object
- name: ActivationStates
  property_count: 0
  slug: device-activation-states
- name: AdminBatchStartJobObjectLocationCustomizations
  property_count: 3
  slug: device-admin-batch-start-job-object-location-customizations
- name: AtaDtmfMethodObject
  property_count: 0
  slug: device-ata-dtmf-method-object
- name: AtaDtmfModeObject
  property_count: 0
  slug: device-ata-dtmf-mode-object
- name: AudioCodecPriorityObjectDevice
  property_count: 4
  slug: device-audio-codec-priority-object-device
- name: AudioCodecPriorityObject
  property_count: 4
  slug: device-audio-codec-priority-object
- name: AuthenticationMethodObject
  property_count: 0
  slug: device-authentication-method-object
- name: BackgroundImageColor
  property_count: 0
  slug: device-background-image-color
- name: BackgroundImage
  property_count: 0
  slug: device-background-image
- name: BacklightTimerObjectDevice
  property_count: 0
  slug: device-backlight-timer-object-device
- name: BacklightTimerObject
  property_count: 0
  slug: device-backlight-timer-object
- name: BacklightTimer68XXDevice
  property_count: 0
  slug: device-backlight-timer68-xx-device
- name: BacklightTimer68XX
  property_count: 0
  slug: device-backlight-timer68-xx
- name: BluetoothObjectDevice
  property_count: 2
  slug: device-bluetooth-object-device
- name: BluetoothObject
  property_count: 5
  slug: device-bluetooth-object
- name: CallForwardExpandedSoftKey
  property_count: 0
  slug: device-call-forward-expanded-soft-key
- name: CallHistoryMethod
  property_count: 0
  slug: device-call-history-method
- name: CommSecurityType
  property_count: 0
  slug: device-comm-security-type
- name: AcdObjectDevice
  property_count: 2
  slug: meeting-acd-object-device
- name: AcdObject
  property_count: 2
  slug: meeting-acd-object
- name: ActivationStates
  property_count: 0
  slug: meeting-activation-states
- name: AdminBatchStartJobObjectLocationCustomizations
  property_count: 3
  slug: meeting-admin-batch-start-job-object-location-customizations
- name: AtaDtmfMethodObject
  property_count: 0
  slug: meeting-ata-dtmf-method-object
- name: AtaDtmfModeObject
  property_count: 0
  slug: meeting-ata-dtmf-mode-object
- name: AudioCodecPriorityObjectDevice
  property_count: 4
  slug: meeting-audio-codec-priority-object-device
- name: AudioCodecPriorityObject
  property_count: 4
  slug: meeting-audio-codec-priority-object
- name: AuthenticationMethodObject
  property_count: 0
  slug: meeting-authentication-method-object
- name: BackgroundImageColor
  property_count: 0
  slug: meeting-background-image-color
- name: BackgroundImage
  property_count: 0
  slug: meeting-background-image
- name: BacklightTimerObjectDevice
  property_count: 0
  slug: meeting-backlight-timer-object-device
- name: BacklightTimerObject
  property_count: 0
  slug: meeting-backlight-timer-object
- name: BacklightTimer68XXDevice
  property_count: 0
  slug: meeting-backlight-timer68-xx-device
- name: BacklightTimer68XX
  property_count: 0
  slug: meeting-backlight-timer68-xx
- name: BluetoothObjectDevice
  property_count: 2
  slug: meeting-bluetooth-object-device
- name: BluetoothObject
  property_count: 5
  slug: meeting-bluetooth-object
- name: CallForwardExpandedSoftKey
  property_count: 0
  slug: meeting-call-forward-expanded-soft-key
- name: CallHistoryMethod
  property_count: 0
  slug: meeting-call-history-method
- name: CommSecurityType
  property_count: 0
  slug: meeting-comm-security-type
- name: AcdObjectDevice
  property_count: 2
  slug: messaging-acd-object-device
- name: AcdObject
  property_count: 2
  slug: messaging-acd-object
- name: ActivationStates
  property_count: 0
  slug: messaging-activation-states
- name: AdminBatchStartJobObjectLocationCustomizations
  property_count: 3
  slug: messaging-admin-batch-start-job-object-location-customizations
- name: AtaDtmfMethodObject
  property_count: 0
  slug: messaging-ata-dtmf-method-object
- name: AtaDtmfModeObject
  property_count: 0
  slug: messaging-ata-dtmf-mode-object
- name: AudioCodecPriorityObjectDevice
  property_count: 4
  slug: messaging-audio-codec-priority-object-device
- name: AudioCodecPriorityObject
  property_count: 4
  slug: messaging-audio-codec-priority-object
- name: AuthenticationMethodObject
  property_count: 0
  slug: messaging-authentication-method-object
- name: BackgroundImageColor
  property_count: 0
  slug: messaging-background-image-color
- name: BackgroundImage
  property_count: 0
  slug: messaging-background-image
- name: BacklightTimerObjectDevice
  property_count: 0
  slug: messaging-backlight-timer-object-device
- name: BacklightTimerObject
  property_count: 0
  slug: messaging-backlight-timer-object
- name: BacklightTimer68XXDevice
  property_count: 0
  slug: messaging-backlight-timer68-xx-device
- name: BacklightTimer68XX
  property_count: 0
  slug: messaging-backlight-timer68-xx
- name: BluetoothObjectDevice
  property_count: 2
  slug: messaging-bluetooth-object-device
- name: BluetoothObject
  property_count: 5
  slug: messaging-bluetooth-object
- name: CallForwardExpandedSoftKey
  property_count: 0
  slug: messaging-call-forward-expanded-soft-key
- name: CallHistoryMethod
  property_count: 0
  slug: messaging-call-history-method
- name: CommSecurityType
  property_count: 0
  slug: messaging-comm-security-type
- name: AcdObjectDevice
  property_count: 2
  slug: ucm-acd-object-device
- name: AcdObject
  property_count: 2
  slug: ucm-acd-object
- name: ActivationStates
  property_count: 0
  slug: ucm-activation-states
- name: AdminBatchStartJobObjectLocationCustomizations
  property_count: 3
  slug: ucm-admin-batch-start-job-object-location-customizations
- name: AtaDtmfMethodObject
  property_count: 0
  slug: ucm-ata-dtmf-method-object
- name: AtaDtmfModeObject
  property_count: 0
  slug: ucm-ata-dtmf-mode-object
- name: AudioCodecPriorityObjectDevice
  property_count: 4
  slug: ucm-audio-codec-priority-object-device
- name: AudioCodecPriorityObject
  property_count: 4
  slug: ucm-audio-codec-priority-object
- name: AuthenticationMethodObject
  property_count: 0
  slug: ucm-authentication-method-object
- name: BackgroundImageColor
  property_count: 0
  slug: ucm-background-image-color
- name: BackgroundImage
  property_count: 0
  slug: ucm-background-image
- name: BacklightTimerObjectDevice
  property_count: 0
  slug: ucm-backlight-timer-object-device
- name: BacklightTimerObject
  property_count: 0
  slug: ucm-backlight-timer-object
- name: BacklightTimer68XXDevice
  property_count: 0
  slug: ucm-backlight-timer68-xx-device
- name: BacklightTimer68XX
  property_count: 0
  slug: ucm-backlight-timer68-xx
- name: BluetoothObjectDevice
  property_count: 2
  slug: ucm-bluetooth-object-device
- name: BluetoothObject
  property_count: 5
  slug: ucm-bluetooth-object
- name: CallForwardExpandedSoftKey
  property_count: 0
  slug: ucm-call-forward-expanded-soft-key
- name: CallHistoryMethod
  property_count: 0
  slug: ucm-call-history-method
- name: CommSecurityType
  property_count: 0
  slug: ucm-comm-security-type
- name: AccessControlListDTO
  property_count: 18
  slug: webex-accesscontrollistdto
- name: AccessLevel
  property_count: 0
  slug: webex-accesslevel
- name: AccountStatusObject
  property_count: 0
  slug: webex-accountstatusobject
- name: AcdObject
  property_count: 2
  slug: webex-acdobject
- name: AcdObjectDevice
  property_count: 2
  slug: webex-acdobjectdevice
- name: ActionRequest
  property_count: 5
  slug: webex-action-request
- name: ActionResponse
  property_count: 2
  slug: webex-action-response
- name: Action
  property_count: 0
  slug: webex-action
- name: ActionOnRouteList
  property_count: 0
  slug: webex-actiononroutelist
- name: ActionRequest
  property_count: 5
  slug: webex-actionrequest
- name: ActionResponse
  property_count: 2
  slug: webex-actionresponse
- name: ActionToBePerformedObject
  property_count: 4
  slug: webex-actiontobeperformedobject
- name: ActivationCode
  property_count: 2
  slug: webex-activation-code
- name: ActivationCode
  property_count: 2
  slug: webex-activationcode
- name: ActivationStates
  property_count: 0
  slug: webex-activationstates
- name: ActiveEnumSkillDTO
  property_count: 9
  slug: webex-activeenumskilldto
- name: ActiveSkillDTO
  property_count: 10
  slug: webex-activeskilldto
- name: ActivityRes
  property_count: 4
  slug: webex-activityres
- name: AdaptiveCard
  property_count: 4
  slug: webex-adaptivecard
- name: AddDECTHandsetBulkPartialResponse
  property_count: 2
  slug: webex-add-decthandset-bulk-partial-response
- name: AddDECTHandset
  property_count: 3
  slug: webex-add-decthandset
- name: AddDECTHandset
  property_count: 3
  slug: webex-adddecthandset
- name: AddDECTHandsetBulkPartialResponse
  property_count: 2
  slug: webex-adddecthandsetbulkpartialresponse
- name: AddDECTHandsetBulkRequest
  property_count: 1
  slug: webex-adddecthandsetbulkrequest
- name: AddDECTHandsetBulkSuccessResponse
  property_count: 2
  slug: webex-adddecthandsetbulksuccessresponse
- name: AddIdentitiesToPersonRequestModel
  property_count: 4
  slug: webex-addidentitiestopersonrequestmodel
- name: AddManagedBy
  property_count: 5
  slug: webex-addmanagedby
- name: AddMember
  property_count: 1
  slug: webex-addmember
- name: AddressBookDTO
  property_count: 9
  slug: webex-address-book-dto
- name: AddressBookEntryDTO
  property_count: 7
  slug: webex-address-book-entry-dto
- name: AddressBookWithEntriesDTO
  property_count: 10
  slug: webex-address-book-with-entries-dto
- name: Address
  property_count: 6
  slug: webex-address
- name: AddressBookBulkExportDTO
  property_count: 5
  slug: webex-addressbookbulkexportdto
- name: AddressBookDTO
  property_count: 9
  slug: webex-addressbookdto
- name: AddressBookEntryDetailsDTO
  property_count: 2
  slug: webex-addressbookentrydetailsdto
- name: AddressBookEntryDTO
  property_count: 7
  slug: webex-addressbookentrydto
- name: AddressBookWithEntriesDTO
  property_count: 10
  slug: webex-addressbookwithentriesdto
- name: AddressLookupErrorObject
  property_count: 3
  slug: webex-addresslookuperrorobject
- name: AddressObject
  property_count: 6
  slug: webex-addressobject
- name: AdminBatchStartJobObject
  property_count: 4
  slug: webex-adminbatchstartjobobject
- name: AdminBatchStartJobObjectLocationCustomizations
  property_count: 3
  slug: webex-adminbatchstartjobobjectlocationcustomizations
- name: AdminRolesEnum
  property_count: 0
  slug: webex-adminrolesenum
- name: AdmitParticipant
  property_count: 2
  slug: webex-admitparticipant
- name: AdmitParticipantsObject
  property_count: 1
  slug: webex-admitparticipantsobject
- name: AgentApiResponse
  property_count: 2
  slug: webex-agent-api-response
- name: AgentBurnoutDTO
  property_count: 8
  slug: webex-agent-burnout-dto
- name: AgentChannelStateChangeResourceRequest
  property_count: 5
  slug: webex-agent-channel-state-change-resource-request
- name: AgentPersonalGreetingDTO_AgentPersonalGreetingsWithAttributeTag
  property_count: 17
  slug: webex-agent-personal-greeting-dto-agent-personal-greetings-with-attribute-tag
- name: AgentPersonalGreetingDTO_AgentPersonalGreetingsWithGreetingPurpose
  property_count: 18
  slug: webex-agent-personal-greeting-dto-agent-personal-greetings-with-greeting-purpose
- name: AgentPersonalGreetingPatchDTO_AgentPersonalGreetingsWithAttributeTag
  property_count: 2
  slug: webex-agent-personal-greeting-patch-dto-agent-personal-greetings-with-attribute-tag
- name: AgentPersonalGreetingPatchDTO_AgentPersonalGreetingsWithGreetingPurpose
  property_count: 2
  slug: webex-agent-personal-greeting-patch-dto-agent-personal-greetings-with-greeting-purpose
- name: AgentProfileResponseDTO
  property_count: 51
  slug: webex-agent-profile-response-dto
- name: AgentProfileResponseDTOList
  property_count: 47
  slug: webex-agent-profile-response-dtolist
- name: AgentACDStateType
  property_count: 0
  slug: webex-agentacdstatetype
- name: AgentAction
  property_count: 0
  slug: webex-agentaction
- name: AgentActivitiesApiResponse
  property_count: 2
  slug: webex-agentactivitiesapiresponse
- name: AgentActivity
  property_count: 25
  slug: webex-agentactivity
- name: AgentApiResponse
  property_count: 2
  slug: webex-agentapiresponse
- name: AgentBurnoutDTO
  property_count: 8
  slug: webex-agentburnoutdto
- name: AgentCallerId
  property_count: 1
  slug: webex-agentcallerid
- name: AgentCallerIdType
  property_count: 0
  slug: webex-agentcalleridtype
- name: AgentChannelStateChangeResourceRequest
  property_count: 5
  slug: webex-agentchannelstatechangeresourcerequest
- name: AgentGroupDTO
  property_count: 1
  slug: webex-agentgroupdto
- name: AgentGroupsBulkExportDTO
  property_count: 2
  slug: webex-agentgroupsbulkexportdto
- name: AgentPersonalGreetingDTO_AgentPersonalGreetingsWithAttributeTag
  property_count: 17
  slug: webex-agentpersonalgreetingdto-agentpersonalgreetingswithattribute
- name: AgentPersonalGreetingDTO_AgentPersonalGreetingsWithGreetingPurpose
  property_count: 18
  slug: webex-agentpersonalgreetingdto-agentpersonalgreetingswithgreetingp
- name: AgentPersonalGreetingPatchDTO_AgentPersonalGreetingsWithAttributeTag
  property_count: 2
  slug: webex-agentpersonalgreetingpatchdto-agentpersonalgreetingswithattr
- name: AgentPersonalGreetingPatchDTO_AgentPersonalGreetingsWithGreetingPurpose
  property_count: 2
  slug: webex-agentpersonalgreetingpatchdto-agentpersonalgreetingswithgree
- name: AgentProfileBulkExportDTO
  property_count: 43
  slug: webex-agentprofilebulkexportdto
- name: AgentProfileDTO
  property_count: 47
  slug: webex-agentprofiledto
- name: AgentProfileResponseDTO
  property_count: 47
  slug: webex-agentprofileresponsedto
- name: AgentWellbeingDTO
  property_count: 3
  slug: webex-agentwellbeingdto
- name: AiFeatureDTO
  property_count: 15
  slug: webex-ai-feature-dto
- name: AiAutoCSATDTO
  property_count: 4
  slug: webex-aiautocsatdto
- name: AiFeatureDTO
  property_count: 15
  slug: webex-aifeaturedto
- name: AiGeneratedSummariesDTO
  property_count: 5
  slug: webex-aigeneratedsummariesdto
- name: Alarm
  property_count: 6
  slug: webex-alarm
- name: AlarmCollection
  property_count: 1
  slug: webex-alarmcollection
- name: AlarmSeverity
  property_count: 0
  slug: webex-alarmseverity
- name: AllowedServiceTypesFromHydra
  property_count: 0
  slug: webex-allowedservicetypesfromhydra
- name: AlternateNumbersObject
  property_count: 3
  slug: webex-alternatenumbersobject
- name: AlternateNumbersWithPattern
  property_count: 2
  slug: webex-alternatenumberswithpattern
- name: AnnouncementPlaylistGetResponse
  property_count: 6
  slug: webex-announcement-playlist-get-response
- name: AnnouncementResponse
  property_count: 12
  slug: webex-announcement-response
- name: AnnouncementResponseWithPlaylist
  property_count: 13
  slug: webex-announcement-response-with-playlist
- name: AnnouncementAudioFile
  property_count: 4
  slug: webex-announcementaudiofile
- name: AnnouncementAudioFileGet
  property_count: 5
  slug: webex-announcementaudiofileget
- name: AnnouncementObject
  property_count: 7
  slug: webex-announcementobject
- name: AnnouncementPlaylistGetResponse
  property_count: 6
  slug: webex-announcementplaylistgetresponse
- name: AnnouncementPlaylistResponse
  property_count: 1
  slug: webex-announcementplaylistresponse
- name: AnnouncementPlaylistResponseWithId
  property_count: 1
  slug: webex-announcementplaylistresponsewithid
- name: AnnouncementRequestBody
  property_count: 4
  slug: webex-announcementrequestbody
- name: AnnouncementResponse
  property_count: 12
  slug: webex-announcementresponse
- name: AnnouncementResponseWithId
  property_count: 1
  slug: webex-announcementresponsewithid
- name: AnnouncementResponseWithPlaylist
  property_count: 13
  slug: webex-announcementresponsewithplaylist
- name: AnnouncementsListResponse
  property_count: 9
  slug: webex-announcements-list-response
- name: AnnouncementsListResponse
  property_count: 9
  slug: webex-announcementslistresponse
- name: AnnouncementUsageResponse
  property_count: 4
  slug: webex-announcementusageresponse
- name: AnonymousCallRejectionGet
  property_count: 1
  slug: webex-anonymouscallrejectionget
- name: AnonymousCallRejectionPatch
  property_count: 1
  slug: webex-anonymouscallrejectionpatch
- name: AnonymousCallRejectSettingsGet
  property_count: 1
  slug: webex-anonymouscallrejectsettingsget
- name: AnonymousCallRejectSettingsPatch
  property_count: 1
  slug: webex-anonymouscallrejectsettingspatch
- name: AnswerForCustomizedQuestion
  property_count: 2
  slug: webex-answerforcustomizedquestion
- name: AnswerObject
  property_count: 5
  slug: webex-answerobject
- name: AnswerSummaryItem
  property_count: 4
  slug: webex-answersummaryitem
- name: ApiError400
  property_count: 5
  slug: webex-apierror400
- name: ApiError401
  property_count: 5
  slug: webex-apierror401
- name: ApiError404
  property_count: 5
  slug: webex-apierror404
- name: ApiError409
  property_count: 5
  slug: webex-apierror409
- name: ApiError429
  property_count: 5
  slug: webex-apierror429
- name: ApiError500
  property_count: 5
  slug: webex-apierror500
- name: ApiErrorResponse
  property_count: 2
  slug: webex-apierrorresponse
- name: ApplicationAvailableSharedLineMemberItem
  property_count: 9
  slug: webex-applicationavailablesharedlinememberitem
- name: ApplicationAvailableSharedLineMemberList
  property_count: 1
  slug: webex-applicationavailablesharedlinememberlist
- name: ApplicationPutSharedLineMemberItem
  property_count: 7
  slug: webex-applicationputsharedlinememberitem
- name: ApplicationPutSharedLineMemberList
  property_count: 1
  slug: webex-applicationputsharedlinememberlist
- name: ApplicationsSetting
  property_count: 12
  slug: webex-applicationssetting
- name: ApplicationsSettingPut
  property_count: 7
  slug: webex-applicationssettingput
- name: AppliedServices
  property_count: 4
  slug: webex-appliedservices
- name: ApplyLineKeyTemplateJobDetails
  property_count: 13
  slug: webex-apply-line-key-template-job-details
- name: ApplyLineKeyTemplateJobDetails
  property_count: 13
  slug: webex-applylinekeytemplatejobdetails
- name: ApplyLineKeyTemplateJobErrors
  property_count: 2
  slug: webex-applylinekeytemplatejoberrors
- name: ApplyLineKeyTemplateJobList
  property_count: 1
  slug: webex-applylinekeytemplatejoblist
- name: ArchiveUser_2
  property_count: 8
  slug: webex-archive-user-2
- name: ArchiveUserQueryResponse
  property_count: 3
  slug: webex-archive-user-query-response
- name: ArchiveUser
  property_count: 8
  slug: webex-archiveuser
- name: ArrayOfExtensionsObject
  property_count: 1
  slug: webex-arrayofextensionsobject
- name: ArrayOfFeatureIdsObject
  property_count: 1
  slug: webex-arrayoffeatureidsobject
- name: AssignedDynamicSkillsDTO
  property_count: 11
  slug: webex-assigneddynamicskillsdto
- name: AssignedDynamicSkillsDTO_UserResponseWithUserProfile
  property_count: 11
  slug: webex-assigneddynamicskillsdto-userresponsewithuserprofile
- name: AssignedDynamicSkillsDTO_UserResponseWithUserProfileGranularAccess
  property_count: 11
  slug: webex-assigneddynamicskillsdto-userresponsewithuserprofilegranular
- name: Assistant
  property_count: 7
  slug: webex-assistant
- name: AssistantSkillMappingDTO
  property_count: 2
  slug: webex-assistantskillmappingdto
- name: AtaDtmfMethodObject
  property_count: 0
  slug: webex-atadtmfmethodobject
- name: AtaDtmfModeObject
  property_count: 0
  slug: webex-atadtmfmodeobject
- name: ataObject
  property_count: 10
  slug: webex-ataobject
- name: ataObjectDevice
  property_count: 10
  slug: webex-ataobjectdevice
- name: AttachmentActivity
  property_count: 7
  slug: webex-attachment-activity
- name: Attachment
  property_count: 1
  slug: webex-attachment
- name: AttachmentActionType
  property_count: 0
  slug: webex-attachmentactiontype
- name: AttachmentActivity
  property_count: 7
  slug: webex-attachmentactivity
- name: AttributesObject
  property_count: 13
  slug: webex-attributesobject
- name: AudioFileInfoDTO
  property_count: 12
  slug: webex-audio-file-info-dto
- name: AudioFileInfoPatchDTO
  property_count: 1
  slug: webex-audio-file-info-patch-dto
- name: AudioAnnouncementFileFeatureGetObject
  property_count: 5
  slug: webex-audioannouncementfilefeaturegetobject
- name: AudioAnnouncementFileFeatureObject
  property_count: 4
  slug: webex-audioannouncementfilefeatureobject
- name: AudioAnnouncementFileGetObject
  property_count: 4
  slug: webex-audioannouncementfilegetobject
- name: AudioAnnouncementFileObject
  property_count: 4
  slug: webex-audioannouncementfileobject
- name: AudioCodecPriorityObject
  property_count: 4
  slug: webex-audiocodecpriorityobject
- name: AudioCodecPriorityObjectDevice
  property_count: 4
  slug: webex-audiocodecpriorityobjectdevice
- name: AudioFileInfoDTO
  property_count: 12
  slug: webex-audiofileinfodto
- name: AudioFileInfoPatchDTO
  property_count: 1
  slug: webex-audiofileinfopatchdto
- name: AudioFileObject
  property_count: 2
  slug: webex-audiofileobject
- name: AudioIn
  property_count: 11
  slug: webex-audioin
- name: AudioObject
  property_count: 8
  slug: webex-audioobject
- name: AudioOut
  property_count: 11
  slug: webex-audioout
- name: AuditEventCategoryCollectionResponse
  property_count: 1
  slug: webex-audit-event-category-collection-response
- name: AuditEventCollectionResponse
  property_count: 1
  slug: webex-audit-event-collection-response
- name: AuditEvent
  property_count: 5
  slug: webex-auditevent
- name: AuditEventCategoryCollectionResponse
  property_count: 1
  slug: webex-auditeventcategorycollectionresponse
- name: AuditEventCollectionResponse
  property_count: 1
  slug: webex-auditeventcollectionresponse
- name: AuthenticationConfigPatchObject
  property_count: 3
  slug: webex-authenticationconfigpatchobject
- name: AuthenticationConfigResponse
  property_count: 7
  slug: webex-authenticationconfigresponse
- name: AuthenticationMethodObject
  property_count: 0
  slug: webex-authenticationmethodobject
- name: Authorization
  property_count: 7
  slug: webex-authorization
- name: AuthorizationCode
  property_count: 2
  slug: webex-authorizationcode
- name: Authorizations Collection Response
  property_count: 1
  slug: webex-authorizations-collection-response
- name: AutoCSATDTO
  property_count: 9
  slug: webex-auto-csatdto
- name: AutoCSATQuestionDTO
  property_count: 7
  slug: webex-auto-csatquestion-dto
- name: AutoAttendantAlternateAvailableNumberListGetObject
  property_count: 1
  slug: webex-autoattendantalternateavailablenumberlistgetobject
- name: AutoAttendantAlternateAvailableNumberObject
  property_count: 6
  slug: webex-autoattendantalternateavailablenumberobject
- name: AutoAttendantCallForwardAvailableNumberListGetObject
  property_count: 1
  slug: webex-autoattendantcallforwardavailablenumberlistgetobject
- name: AutoAttendantCallForwardAvailableNumberObject
  property_count: 8
  slug: webex-autoattendantcallforwardavailablenumberobject
- name: AutoAttendantCallForwardSettingsDetailsObject
  property_count: 4
  slug: webex-autoattendantcallforwardsettingsdetailsobject
- name: AutoAttendantCallForwardSettingsModifyDetailsObject
  property_count: 4
  slug: webex-autoattendantcallforwardsettingsmodifydetailsobject
- name: AutoAttendantPrimaryAvailableNumberListGetObject
  property_count: 1
  slug: webex-autoattendantprimaryavailablenumberlistgetobject
- name: AutoAttendantPrimaryAvailableNumberObject
  property_count: 6
  slug: webex-autoattendantprimaryavailablenumberobject
- name: AutoCSATDTO
  property_count: 9
  slug: webex-autocsatdto
- name: AutoCSATQuestionDTO
  property_count: 7
  slug: webex-autocsatquestiondto
- name: AuxCodeBulkExportDTO
  property_count: 4
  slug: webex-auxcodebulkexportdto
- name: AuxiliaryCodeDTO
  property_count: 14
  slug: webex-auxiliary-code-dto
- name: AuxiliaryCodeDTO
  property_count: 14
  slug: webex-auxiliarycodedto
- name: availabilitySegment
  property_count: 5
  slug: webex-availabilitysegment
- name: AvailableHotelingHosts
  property_count: 1
  slug: webex-available-hoteling-hosts
- name: AvailableAgentListGetObject
  property_count: 1
  slug: webex-availableagentlistgetobject
- name: AvailableAgentListObject
  property_count: 9
  slug: webex-availableagentlistobject
- name: AvailableAgentObject
  property_count: 8
  slug: webex-availableagentobject
- name: AvailableAssistant
  property_count: 5
  slug: webex-availableassistant
- name: AvailableCallerIdList
  property_count: 1
  slug: webex-availablecalleridlist
- name: AvailableCallerIdObject
  property_count: 5
  slug: webex-availablecalleridobject
- name: availableCallerIds
  property_count: 5
  slug: webex-availablecallerids
- name: AvailableCallerIdSettingsGet
  property_count: 1
  slug: webex-availablecalleridsettingsget
- name: AvailableHotelingHost
  property_count: 6
  slug: webex-availablehotelinghost
- name: AvailableHotelingHosts
  property_count: 1
  slug: webex-availablehotelinghosts
- name: AvailableMember
  property_count: 8
  slug: webex-availablemember
- name: AvailableMembersResponse
  property_count: 1
  slug: webex-availablemembersresponse
- name: AvailableOperatingModesObject
  property_count: 2
  slug: webex-availableoperatingmodesobject
- name: AvailableSharedLineMemberItem
  property_count: 9
  slug: webex-availablesharedlinememberitem
- name: AvailableSharedLineMemberList
  property_count: 1
  slug: webex-availablesharedlinememberlist
- name: AvailableSupervisorsListObject
  property_count: 8
  slug: webex-availablesupervisorslistobject
- name: BackgroundImage
  property_count: 0
  slug: webex-backgroundimage
- name: BackgroundImageColor
  property_count: 0
  slug: webex-backgroundimagecolor
- name: BacklightTimer68XX
  property_count: 0
  slug: webex-backlighttimer68xx
- name: BacklightTimer68XXDevice
  property_count: 0
  slug: webex-backlighttimer68xxdevice
- name: BacklightTimerObject
  property_count: 0
  slug: webex-backlighttimerobject
- name: BacklightTimerObjectDevice
  property_count: 0
  slug: webex-backlighttimerobjectdevice
- name: BadGatewayError
  property_count: 4
  slug: webex-badgatewayerror
- name: BadRequestError
  property_count: 3
  slug: webex-badrequesterror
- name: BandwidthTest
  property_count: 2
  slug: webex-bandwidthtest
- name: BargeInInfo
  property_count: 2
  slug: webex-barge-in-info
- name: BargeInPut
  property_count: 2
  slug: webex-barge-in-put
- name: BargeInInfo
  property_count: 2
  slug: webex-bargeininfo
- name: BargeInPut
  property_count: 2
  slug: webex-bargeinput
- name: BaseDataMessageResponseEnvelope
  property_count: 1
  slug: webex-basedatamessageresponseenvelope
- name: BaseDTO
  property_count: 5
  slug: webex-basedto
- name: BaseMetaResponseEnvelope
  property_count: 1
  slug: webex-basemetaresponseenvelope
- name: BaseMetaWithWorkspaceResponseEnvelope
  property_count: 2
  slug: webex-basemetawithworkspaceresponseenvelope
- name: BaseStationDetailResponse
  property_count: 3
  slug: webex-basestationdetailresponse
- name: BaseStationPostResult
  property_count: 2
  slug: webex-basestationpostresult
- name: BaseStationResponse
  property_count: 2
  slug: webex-basestationresponse
- name: BaseStationsListResponse
  property_count: 1
  slug: webex-basestationslistresponse
- name: BaseStationsPostResponse
  property_count: 1
  slug: webex-basestationspostresponse
- name: BaseStationsResponse
  property_count: 3
  slug: webex-basestationsresponse
- name: BaseStationType
  property_count: 0
  slug: webex-basestationtype
- name: BasicFlowDTO
  property_count: 16
  slug: webex-basicflowdto
- name: BatchJobError
  property_count: 3
  slug: webex-batchjoberror
- name: BatchRefreshPMRIDObject
  property_count: 2
  slug: webex-batchrefreshpmridobject
- name: BatchRefreshPMRIDResponseObject
  property_count: 2
  slug: webex-batchrefreshpmridresponseobject
- name: BatchResponse
  property_count: 11
  slug: webex-batchresponse
- name: BillingReportsListResponse
  property_count: 1
  slug: webex-billing-reports-list-response
- name: BillingReportsListResponse
  property_count: 1
  slug: webex-billingreportslistresponse
- name: BlockContiguousSequences
  property_count: 3
  slug: webex-blockcontiguoussequences
- name: BlockingDisableCallingLocation
  property_count: 6
  slug: webex-blockingdisablecallinglocation
- name: BlockingUnlessForcedDisableCallingLocation
  property_count: 2
  slug: webex-blockingunlessforceddisablecallinglocation
- name: BlockPreviousPasscodes
  property_count: 2
  slug: webex-blockpreviouspasscodes
- name: BlockRepeatedDigits
  property_count: 2
  slug: webex-blockrepeateddigits
- name: BlrClusterDetails
  property_count: 5
  slug: webex-blrclusterdetails
- name: BlrNode1
  property_count: 4
  slug: webex-blrnode1
- name: BlrNode2
  property_count: 4
  slug: webex-blrnode2
- name: BlrNodeLocation
  property_count: 3
  slug: webex-blrnodelocation
- name: BluetoothObject
  property_count: 5
  slug: webex-bluetoothobject
- name: BluetoothObjectDevice
  property_count: 2
  slug: webex-bluetoothobjectdevice
- name: BreakoutSessionAttended
  property_count: 4
  slug: webex-breakoutsessionattended
- name: BuddyAgentRequest
  property_count: 3
  slug: webex-buddy-agent-request
- name: BuddyAgentRequest
  property_count: 3
  slug: webex-buddyagentrequest
- name: BulkExportDTOAddressBookBulkExportDTO
  property_count: 5
  slug: webex-bulk-export-dtoaddress-book-bulk-export-dto
- name: BulkExportDTOAgentProfileBulkExportDTO
  property_count: 5
  slug: webex-bulk-export-dtoagent-profile-bulk-export-dto
- name: BulkExportDTOAuxCodeBulkExportDTO
  property_count: 5
  slug: webex-bulk-export-dtoaux-code-bulk-export-dto
- name: BulkExportDTOBusinessHoursBulkExportDTO
  property_count: 5
  slug: webex-bulk-export-dtobusiness-hours-bulk-export-dto
- name: BulkExportDTOContactNumberBulkExportDTO
  property_count: 5
  slug: webex-bulk-export-dtocontact-number-bulk-export-dto
- name: BulkExportDTODesktopLayoutBulkExportDTO
  property_count: 5
  slug: webex-bulk-export-dtodesktop-layout-bulk-export-dto
- name: BulkExportDTODialPlanBulkExportDTO
  property_count: 5
  slug: webex-bulk-export-dtodial-plan-bulk-export-dto
- name: BulkExportDTODialledNumberEntryPointExportDTO
  property_count: 5
  slug: webex-bulk-export-dtodialled-number-entry-point-export-dto
- name: BulkExportDTOEntryPointBulkExportDTO
  property_count: 5
  slug: webex-bulk-export-dtoentry-point-bulk-export-dto
- name: BulkPurgeRecordingObject
  property_count: 3
  slug: webex-bulk-purge-recording-object
- name: BulkRequestDTOAgentProfileDTO
  property_count: 1
  slug: webex-bulk-request-dtoagent-profile-dto
- name: BulkRequestDTOAutoCSATQuestionDTO
  property_count: 1
  slug: webex-bulk-request-dtoauto-csatquestion-dto
- name: BulkRequestDTOAuxiliaryCodeDTO
  property_count: 1
  slug: webex-bulk-request-dtoauxiliary-code-dto
- name: BulkRequestDTOBusinessHoursDTO
  property_count: 1
  slug: webex-bulk-request-dtobusiness-hours-dto
- name: BulkRequestDTOContactNumberDTO
  property_count: 1
  slug: webex-bulk-request-dtocontact-number-dto
- name: BulkRequestDTODialPlanDTO
  property_count: 1
  slug: webex-bulk-request-dtodial-plan-dto
- name: BulkRequestDTODialledNumberEntryPointDTO
  property_count: 1
  slug: webex-bulk-request-dtodialled-number-entry-point-dto
- name: BulkRequestDTOEntryPointDTO
  property_count: 1
  slug: webex-bulk-request-dtoentry-point-dto
- name: BulkResponseDTO
  property_count: 1
  slug: webex-bulk-response-dto
- name: BulkRestoreRecordingObject
  property_count: 3
  slug: webex-bulk-restore-recording-object
- name: BulkSoftDeleteRecordingObject
  property_count: 3
  slug: webex-bulk-soft-delete-recording-object
- name: BulkUser
  property_count: 3
  slug: webex-bulk-user
- name: BulkActivationEmailResendJobCounts
  property_count: 4
  slug: webex-bulkactivationemailresendjobcounts
- name: BulkActivationEmailResendJobDetails
  property_count: 12
  slug: webex-bulkactivationemailresendjobdetails
- name: BulkCreate
  property_count: 2
  slug: webex-bulkcreate
- name: BulkCreateResponse
  property_count: 3
  slug: webex-bulkcreateresponse
- name: BulkDelete
  property_count: 2
  slug: webex-bulkdelete
- name: BulkExportDTOAddressBookBulkExportDTO
  property_count: 5
  slug: webex-bulkexportdtoaddressbookbulkexportdto
- name: BulkExportDTOAgentProfileBulkExportDTO
  property_count: 5
  slug: webex-bulkexportdtoagentprofilebulkexportdto
- name: BulkExportDTOAuxCodeBulkExportDTO
  property_count: 5
  slug: webex-bulkexportdtoauxcodebulkexportdto
- name: BulkExportDTOBusinessHoursBulkExportDTO
  property_count: 5
  slug: webex-bulkexportdtobusinesshoursbulkexportdto
- name: BulkExportDTOCadVariableBulkExportDTO
  property_count: 5
  slug: webex-bulkexportdtocadvariablebulkexportdto
- name: BulkExportDTOContactNumberBulkExportDTO
  property_count: 5
  slug: webex-bulkexportdtocontactnumberbulkexportdto
- name: BulkExportDTOContactServiceQueueBulkExportDTO
  property_count: 5
  slug: webex-bulkexportdtocontactservicequeuebulkexportdto
- name: BulkExportDTODesktopLayoutBulkExportDTO
  property_count: 5
  slug: webex-bulkexportdtodesktoplayoutbulkexportdto
- name: BulkExportDTODialledNumberEntryPointExportDTO
  property_count: 5
  slug: webex-bulkexportdtodiallednumberentrypointexportdto
- name: BulkExportDTODialPlanBulkExportDTO
  property_count: 5
  slug: webex-bulkexportdtodialplanbulkexportdto
- name: BulkExportDTOEntryPointBulkExportDTO
  property_count: 5
  slug: webex-bulkexportdtoentrypointbulkexportdto
- name: BulkExportDTOMultimediaProfileExportDTO
  property_count: 5
  slug: webex-bulkexportdtomultimediaprofileexportdto
- name: BulkExportDTOOutdialANIBulkExportDTO
  property_count: 5
  slug: webex-bulkexportdtooutdialanibulkexportdto
- name: BulkExportDTOSiteBulkExportDTO
  property_count: 5
  slug: webex-bulkexportdtositebulkexportdto
- name: BulkExportDTOWorkTypeBulkExportDTO
  property_count: 5
  slug: webex-bulkexportdtoworktypebulkexportdto
- name: BulkPurgeRecordingObject
  property_count: 3
  slug: webex-bulkpurgerecordingobject
- name: BulkRequestDTO
  property_count: 1
  slug: webex-bulkrequestdto
- name: BulkRequestDTOAddressBookEntryDTO
  property_count: 1
  slug: webex-bulkrequestdtoaddressbookentrydto
- name: BulkRequestDTOAgentProfileDTO
  property_count: 1
  slug: webex-bulkrequestdtoagentprofiledto
- name: BulkRequestDTOAutoCSATQuestionDTO
  property_count: 1
  slug: webex-bulkrequestdtoautocsatquestiondto
- name: BulkRequestDTOAuxiliaryCodeDTO
  property_count: 1
  slug: webex-bulkrequestdtoauxiliarycodedto
- name: BulkRequestDTOBusinessHoursDTO
  property_count: 1
  slug: webex-bulkrequestdtobusinesshoursdto
- name: BulkRequestDTOCadVariableDTO
  property_count: 1
  slug: webex-bulkrequestdtocadvariabledto
- name: BulkRequestDTOContactNumberDTO
  property_count: 1
  slug: webex-bulkrequestdtocontactnumberdto
- name: BulkRequestDTOContactServiceQueueDTO
  property_count: 1
  slug: webex-bulkrequestdtocontactservicequeuedto
- name: BulkRequestDTODesktopLayoutDTO
  property_count: 1
  slug: webex-bulkrequestdtodesktoplayoutdto
- name: BulkRequestDTODialledNumberEntryPointDTO
  property_count: 1
  slug: webex-bulkrequestdtodiallednumberentrypointdto
- name: BulkRequestDTODialPlanDTO
  property_count: 1
  slug: webex-bulkrequestdtodialplandto
- name: BulkRequestDTOEntryPointDTO
  property_count: 1
  slug: webex-bulkrequestdtoentrypointdto
- name: BulkRequestDTOHolidayListDTO
  property_count: 1
  slug: webex-bulkrequestdtoholidaylistdto
- name: BulkRequestDTOMultimediaProfileDTO
  property_count: 1
  slug: webex-bulkrequestdtomultimediaprofiledto
- name: BulkRequestDTOOutdialANIDTO
  property_count: 1
  slug: webex-bulkrequestdtooutdialanidto
- name: BulkRequestDTOOutdialANIEntryDTO
  property_count: 1
  slug: webex-bulkrequestdtooutdialanientrydto
- name: BulkRequestDTOOverridesDTO
  property_count: 1
  slug: webex-bulkrequestdtooverridesdto
- name: BulkRequestDTOSiteDTO
  property_count: 1
  slug: webex-bulkrequestdtositedto
- name: BulkRequestDTOSkillDTO
  property_count: 1
  slug: webex-bulkrequestdtoskilldto
- name: BulkRequestDTOSkillProfileDTO
  property_count: 1
  slug: webex-bulkrequestdtoskillprofiledto
- name: BulkRequestDTOTeamDTO
  property_count: 1
  slug: webex-bulkrequestdtoteamdto
- name: BulkRequestDTOUpdateDynamicSkillsDTO
  property_count: 1
  slug: webex-bulkrequestdtoupdatedynamicskillsdto
- name: BulkRequestDTOUserDTO
  property_count: 1
  slug: webex-bulkrequestdtouserdto
- name: BulkRequestDTOUserProfileGranularAccessDTO
  property_count: 1
  slug: webex-bulkrequestdtouserprofilegranularaccessdto
- name: BulkRequestDTOWorkTypeDTO
  property_count: 1
  slug: webex-bulkrequestdtoworktypedto
- name: BulkRequestItemDTOAddressBookEntryDTO
  property_count: 3
  slug: webex-bulkrequestitemdtoaddressbookentrydto
- name: BulkRequestItemDTOAgentProfileDTO
  property_count: 3
  slug: webex-bulkrequestitemdtoagentprofiledto
- name: BulkRequestItemDTOAutoCSATQuestionDTO
  property_count: 3
  slug: webex-bulkrequestitemdtoautocsatquestiondto
- name: BulkRequestItemDTOAuxiliaryCodeDTO
  property_count: 3
  slug: webex-bulkrequestitemdtoauxiliarycodedto
- name: BulkRequestItemDTOBaseDTO
  property_count: 3
  slug: webex-bulkrequestitemdtobasedto
- name: BulkRequestItemDTOBusinessHoursDTO
  property_count: 3
  slug: webex-bulkrequestitemdtobusinesshoursdto
- name: BulkRequestItemDTOCadVariableDTO
  property_count: 3
  slug: webex-bulkrequestitemdtocadvariabledto
- name: BulkRequestItemDTOContactNumberDTO
  property_count: 3
  slug: webex-bulkrequestitemdtocontactnumberdto
- name: BulkRequestItemDTOContactServiceQueueDTO
  property_count: 3
  slug: webex-bulkrequestitemdtocontactservicequeuedto
- name: BulkRequestItemDTODesktopLayoutDTO
  property_count: 3
  slug: webex-bulkrequestitemdtodesktoplayoutdto
- name: BulkRequestItemDTODialledNumberEntryPointDTO
  property_count: 3
  slug: webex-bulkrequestitemdtodiallednumberentrypointdto
- name: BulkRequestItemDTODialPlanDTO
  property_count: 3
  slug: webex-bulkrequestitemdtodialplandto
- name: BulkRequestItemDTOEntryPointDTO
  property_count: 3
  slug: webex-bulkrequestitemdtoentrypointdto
- name: BulkRequestItemDTOHolidayListDTO
  property_count: 3
  slug: webex-bulkrequestitemdtoholidaylistdto
- name: BulkRequestItemDTOMultimediaProfileDTO
  property_count: 3
  slug: webex-bulkrequestitemdtomultimediaprofiledto
- name: BulkRequestItemDTOOutdialANIDTO
  property_count: 3
  slug: webex-bulkrequestitemdtooutdialanidto
- name: BulkRequestItemDTOOutdialANIEntryDTO
  property_count: 3
  slug: webex-bulkrequestitemdtooutdialanientrydto
- name: BulkRequestItemDTOOverridesDTO
  property_count: 3
  slug: webex-bulkrequestitemdtooverridesdto
- name: BulkRequestItemDTOSiteDTO
  property_count: 3
  slug: webex-bulkrequestitemdtositedto
- name: BulkRequestItemDTOSkillDTO
  property_count: 3
  slug: webex-bulkrequestitemdtoskilldto
- name: BulkRequestItemDTOSkillProfileDTO
  property_count: 3
  slug: webex-bulkrequestitemdtoskillprofiledto
- name: BulkRequestItemDTOTeamDTO
  property_count: 3
  slug: webex-bulkrequestitemdtoteamdto
- name: BulkRequestItemDTOUpdateDynamicSkillsDTO
  property_count: 3
  slug: webex-bulkrequestitemdtoupdatedynamicskillsdto
- name: BulkRequestItemDTOUserDTO
  property_count: 3
  slug: webex-bulkrequestitemdtouserdto
- name: BulkRequestItemDTOUserProfileGranularAccessDTO
  property_count: 3
  slug: webex-bulkrequestitemdtouserprofilegranularaccessdto
- name: BulkRequestItemDTOWorkTypeDTO
  property_count: 3
  slug: webex-bulkrequestitemdtoworktypedto
- name: BulkResponseDTO
  property_count: 1
  slug: webex-bulkresponsedto
- name: BulkResponseItemDTO
  property_count: 5
  slug: webex-bulkresponseitemdto
- name: BulkRestoreRecordingObject
  property_count: 3
  slug: webex-bulkrestorerecordingobject
- name: BulkSoftDeleteRecordingObject
  property_count: 2
  slug: webex-bulksoftdeleterecordingobject
- name: BulkSupervisorsDelete
  property_count: 2
  slug: webex-bulksupervisorsdelete
- name: BulkUpdateEventThresholdResponse
  property_count: 3
  slug: webex-bulkupdateeventthresholdresponse
- name: BulkUser
  property_count: 3
  slug: webex-bulkuser
- name: BusinessHoursDTO
  property_count: 12
  slug: webex-business-hours-dto
- name: BusinessHoursDTOList
  property_count: 11
  slug: webex-business-hours-dtolist
- name: BusinessContinuityGet
  property_count: 3
  slug: webex-businesscontinuityget
- name: BusinessContinuityPatch
  property_count: 3
  slug: webex-businesscontinuitypatch
- name: BusinessHoursBulkExportDTO
  property_count: 6
  slug: webex-businesshoursbulkexportdto
- name: BusinessHoursDTO
  property_count: 12
  slug: webex-businesshoursdto
- name: BusinessHoursDTOList
  property_count: 11
  slug: webex-businesshoursdtolist
- name: CadVariableBulkExportDTO
  property_count: 9
  slug: webex-cadvariablebulkexportdto
- name: CadVariableDTO
  property_count: 16
  slug: webex-cadvariabledto
- name: CallForwardSettingsGet
  property_count: 1
  slug: webex-call-forward-settings-get
- name: CallForwardingInfo
  property_count: 2
  slug: webex-call-forwarding-info
- name: CallForwardingPut
  property_count: 2
  slug: webex-call-forwarding-put
- name: CallHistoryRecord
  property_count: 5
  slug: webex-call-history-record
- name: CallMonitoringRequest
  property_count: 9
  slug: webex-call-monitoring-request
- name: CallNotifyCriteriaGet
  property_count: 9
  slug: webex-call-notify-criteria-get
- name: CallNotifyCriteriaPatch
  property_count: 8
  slug: webex-call-notify-criteria-patch
- name: CallQueueCall
  property_count: 17
  slug: webex-call-queue-call
- name: CallRecordingJobStatus
  property_count: 12
  slug: webex-call-recording-job-status
- name: Call
  property_count: 13
  slug: webex-call
- name: CallbackScheduleUpdateRequest
  property_count: 11
  slug: webex-callback-schedule-update-request
- name: CallbackSchedulesResponse
  property_count: 2
  slug: webex-callback-schedules-response
- name: CallbackDetails
  property_count: 2
  slug: webex-callbackdetails
- name: CallBackEffectiveLevel
  property_count: 0
  slug: webex-callbackeffectivelevel
- name: CallBackMemberType
  property_count: 0
  slug: webex-callbackmembertype
- name: CallbackParams
  property_count: 3
  slug: webex-callbackparams
- name: CallBackQuality
  property_count: 0
  slug: webex-callbackquality
- name: CallbackSchedule
  property_count: 16
  slug: webex-callbackschedule
- name: CallbackScheduleMetadata
  property_count: 6
  slug: webex-callbackschedulemetadata
- name: CallbackSchedulesResponse
  property_count: 2
  slug: webex-callbackschedulesresponse
- name: CallbackScheduleUpdateRequest
  property_count: 1
  slug: webex-callbackscheduleupdaterequest
- name: CallBackSelected
  property_count: 0
  slug: webex-callbackselected
- name: CallBackSelectedPatch
  property_count: 0
  slug: webex-callbackselectedpatch
- name: CallBlockNumberPost
  property_count: 1
  slug: webex-callblocknumberpost
- name: CallBridgeGet
  property_count: 1
  slug: webex-callbridgeget
- name: CallBridgeInfo
  property_count: 1
  slug: webex-callbridgeinfo
- name: CallBridgePatch
  property_count: 1
  slug: webex-callbridgepatch
- name: CallBridgePut
  property_count: 1
  slug: webex-callbridgeput
- name: CallDestinationType
  property_count: 0
  slug: webex-calldestinationtype
- name: CallDistributionGroupBulkExportDTO
  property_count: 3
  slug: webex-calldistributiongroupbulkexportdto
- name: CallDistributionGroupDTO
  property_count: 3
  slug: webex-calldistributiongroupdto
- name: CallerReputationProviderProvidersResponse
  property_count: 1
  slug: webex-caller-reputation-provider-providers-response
- name: CallerReputationProviderSettings
  property_count: 6
  slug: webex-caller-reputation-provider-settings
- name: CallerReputationProviderSettingsUpdate
  property_count: 7
  slug: webex-caller-reputation-provider-settings-update
- name: CallerReputationProviderStatus
  property_count: 2
  slug: webex-caller-reputation-provider-status
- name: CallerReputationProviderUnlockRequest
  property_count: 1
  slug: webex-caller-reputation-provider-unlock-request
- name: CallerIdInfo
  property_count: 19
  slug: webex-calleridinfo
- name: CallerIdPut
  property_count: 13
  slug: webex-calleridput
- name: CallerIdSelectedType
  property_count: 0
  slug: webex-calleridselectedtype
- name: CallerIdSettingsGet
  property_count: 2
  slug: webex-calleridsettingsget
- name: CallerIdSettingsPut
  property_count: 2
  slug: webex-calleridsettingsput
- name: CallerIdType
  property_count: 0
  slug: webex-calleridtype
- name: CallerReputationProviderProvider
  property_count: 4
  slug: webex-callerreputationproviderprovider
- name: CallerReputationProviderProvidersResponse
  property_count: 1
  slug: webex-callerreputationproviderprovidersresponse
- name: CallerReputationProviderRegion
  property_count: 5
  slug: webex-callerreputationproviderregion
- name: CallerReputationProviderSettings
  property_count: 6
  slug: webex-callerreputationprovidersettings
- name: CallerReputationProviderSettingsUpdate
  property_count: 7
  slug: webex-callerreputationprovidersettingsupdate
- name: CallerReputationProviderStatus
  property_count: 2
  slug: webex-callerreputationproviderstatus
- name: CallerReputationProviderStatusEnum
  property_count: 0
  slug: webex-callerreputationproviderstatusenum
- name: CallerReputationProviderUnlockRequest
  property_count: 1
  slug: webex-callerreputationproviderunlockrequest
- name: CallForwardExpandedSoftKey
  property_count: 0
  slug: webex-callforwardexpandedsoftkey
- name: CallForwardingAlwaysGet
  property_count: 4
  slug: webex-callforwardingalwaysget
- name: CallForwardingBusyGet
  property_count: 3
  slug: webex-callforwardingbusyget
- name: CallForwardingInfo
  property_count: 2
  slug: webex-callforwardinginfo
- name: CallForwardingNoAnswerGet
  property_count: 5
  slug: webex-callforwardingnoanswerget
- name: CallForwardingNumbers
  property_count: 3
  slug: webex-callforwardingnumbers
- name: CallForwardingPlaceSettingGet
  property_count: 3
  slug: webex-callforwardingplacesettingget
- name: CallForwardingPlaceSettingPatch
  property_count: 3
  slug: webex-callforwardingplacesettingpatch
- name: CallForwardingPut
  property_count: 2
  slug: webex-callforwardingput
- name: CallForwardRulesGet
  property_count: 6
  slug: webex-callforwardrulesget
- name: CallForwardRulesModifyObject
  property_count: 2
  slug: webex-callforwardrulesmodifyobject
- name: CallForwardRulesObject
  property_count: 6
  slug: webex-callforwardrulesobject
- name: CallForwardRulesSet
  property_count: 2
  slug: webex-callforwardrulesset
- name: CallForwardSelectiveCallsFromCustomNumbersObject
  property_count: 3
  slug: webex-callforwardselectivecallsfromcustomnumbersobject
- name: CallForwardSelectiveCallsFromObject
  property_count: 2
  slug: webex-callforwardselectivecallsfromobject
- name: CallForwardSelectiveCallsToNumbersObject
  property_count: 3
  slug: webex-callforwardselectivecallstonumbersobject
- name: CallForwardSelectiveCallsToObject
  property_count: 1
  slug: webex-callforwardselectivecallstoobject
- name: CallForwardSelectiveForwardToObject
  property_count: 2
  slug: webex-callforwardselectiveforwardtoobject
- name: CallForwardSettingsGet
  property_count: 1
  slug: webex-callforwardsettingsget
- name: CallHistoryMethod
  property_count: 0
  slug: webex-callhistorymethod
- name: CallHistoryRecord
  property_count: 5
  slug: webex-callhistoryrecord
- name: CallHistoryRecordTypeEnum
  property_count: 0
  slug: webex-callhistoryrecordtypeenum
- name: CallingPermission
  property_count: 4
  slug: webex-callingpermission
- name: CallingPermissionAction
  property_count: 0
  slug: webex-callingpermissionaction
- name: CallingPermissionObject
  property_count: 4
  slug: webex-callingpermissionobject
- name: CallingPermissionPatchObject
  property_count: 3
  slug: webex-callingpermissionpatchobject
- name: CallingPlanReason
  property_count: 0
  slug: webex-callingplanreason
- name: CallInterceptDetails
  property_count: 3
  slug: webex-callinterceptdetails
- name: CallInterceptInfo
  property_count: 3
  slug: webex-callinterceptinfo
- name: CallInterceptPut
  property_count: 3
  slug: webex-callinterceptput
- name: CallMonitoringRequest
  property_count: 9
  slug: webex-callmonitoringrequest
- name: CallNotifyCriteriaGet
  property_count: 9
  slug: webex-callnotifycriteriaget
- name: CallNotifyCriteriaListGet
  property_count: 4
  slug: webex-callnotifycriterialistget
- name: CallNotifyCriteriaPatch
  property_count: 8
  slug: webex-callnotifycriteriapatch
- name: CallNotifyGet
  property_count: 3
  slug: webex-callnotifyget
- name: CallNotifyPatch
  property_count: 2
  slug: webex-callnotifypatch
- name: CalloutRequest
  property_count: 6
  slug: webex-calloutrequest
- name: CalloutResponse
  property_count: 8
  slug: webex-calloutresponse
- name: CallParkMember
  property_count: 5
  slug: webex-callparkmember
- name: CallParkSettingsObject
  property_count: 3
  slug: webex-callparksettingsobject
- name: CallPersonalityEnum
  property_count: 0
  slug: webex-callpersonalityenum
- name: CallPickupGroupMember
  property_count: 8
  slug: webex-callpickupgroupmember
- name: CallPickupGroupSettingsGet
  property_count: 2
  slug: webex-callpickupgroupsettingsget
- name: CallProgressAnalysisParamsRequest
  property_count: 8
  slug: webex-callprogressanalysisparamsrequest
- name: CallQueueAlternateAvailableNumberListGetObject
  property_count: 1
  slug: webex-callqueuealternateavailablenumberlistgetobject
- name: CallQueueAlternateAvailableNumberObject
  property_count: 6
  slug: webex-callqueuealternateavailablenumberobject
- name: CallQueueAudioFilesObject
  property_count: 2
  slug: webex-callqueueaudiofilesobject
- name: CallQueueCallForwardAvailableNumberListGetObject
  property_count: 1
  slug: webex-callqueuecallforwardavailablenumberlistgetobject
- name: CallQueueCallForwardAvailableNumberObject
  property_count: 8
  slug: webex-callqueuecallforwardavailablenumberobject
- name: CallQueueGet
  property_count: 7
  slug: webex-callqueueget
- name: CallQueueHolidaySchedulesObject
  property_count: 2
  slug: webex-callqueueholidayschedulesobject
- name: CallQueueNightSchedulesObject
  property_count: 2
  slug: webex-callqueuenightschedulesobject
- name: CallQueuePrimaryAvailableNumberListGetObject
  property_count: 1
  slug: webex-callqueueprimaryavailablenumberlistgetobject
- name: CallQueuePrimaryAvailableNumberObject
  property_count: 6
  slug: webex-callqueueprimaryavailablenumberobject
- name: CallQueuePut
  property_count: 2
  slug: webex-callqueueput
- name: CallQueueQueueEssentialsSettingsObject
  property_count: 4
  slug: webex-callqueuequeueessentialssettingsobject
- name: CallQueueQueueSettingsGetObject
  property_count: 10
  slug: webex-callqueuequeuesettingsgetobject
- name: CallQueueQueueSettingsObject
  property_count: 10
  slug: webex-callqueuequeuesettingsobject
- name: CallQueueSettingsGetResponseObject
  property_count: 2
  slug: webex-callqueuesettingsgetresponseobject
- name: CallQueueSettingsPut
  property_count: 2
  slug: webex-callqueuesettingsput
- name: CallRecordingInfo
  property_count: 9
  slug: webex-callrecordinginfo
- name: CallRecordingJobList
  property_count: 1
  slug: webex-callrecordingjoblist
- name: CallRecordingJobStatus
  property_count: 12
  slug: webex-callrecordingjobstatus
- name: CallRecordingLocationVendorsResponse
  property_count: 12
  slug: webex-callrecordinglocationvendorsresponse
- name: CallRecordingPut
  property_count: 6
  slug: webex-callrecordingput
- name: CallRecordingRegionsResponse
  property_count: 1
  slug: webex-callrecordingregionsresponse
- name: callRecordingResponse
  property_count: 3
  slug: webex-callrecordingresponse
- name: CallRecordingVendor
  property_count: 6
  slug: webex-callrecordingvendor
- name: CallRecordingVendorPatch
  property_count: 3
  slug: webex-callrecordingvendorpatch
- name: CallRecordingVendorPatchResponse
  property_count: 1
  slug: webex-callrecordingvendorpatchresponse
- name: CallRecordingVendors
  property_count: 1
  slug: webex-callrecordingvendors
- name: CallRecordingVendorsList
  property_count: 5
  slug: webex-callrecordingvendorslist
- name: CallRecordingVendorsPatchRequest
  property_count: 6
  slug: webex-callrecordingvendorspatchrequest
- name: CallRecordingVendorUsersResponse
  property_count: 2
  slug: webex-callrecordingvendorusersresponse
- name: CallsFrom
  property_count: 0
  slug: webex-callsfrom
- name: CallsFromSelectiveAccept
  property_count: 0
  slug: webex-callsfromselectiveaccept
- name: CallsFromSelectiveReject
  property_count: 0
  slug: webex-callsfromselectivereject
- name: CallsFromType
  property_count: 0
  slug: webex-callsfromtype
- name: CallsFromTypeForSelectiveForward
  property_count: 0
  slug: webex-callsfromtypeforselectiveforward
- name: CallSourceInfo
  property_count: 6
  slug: webex-callsourceinfo
- name: CallSourceType
  property_count: 0
  slug: webex-callsourcetype
- name: CallStateEnum
  property_count: 0
  slug: webex-callstateenum
- name: CallTreatmentObject
  property_count: 3
  slug: webex-calltreatmentobject
- name: CallTypeEnum
  property_count: 0
  slug: webex-calltypeenum
- name: CallWaiting
  property_count: 1
  slug: webex-callwaiting
- name: CallWaitingInfo
  property_count: 1
  slug: webex-callwaitinginfo
- name: CallWaitingPut
  property_count: 1
  slug: webex-callwaitingput
- name: CampaignListResponse
  property_count: 2
  slug: webex-campaign-list-response
- name: CampaignListResponse
  property_count: 2
  slug: webex-campaignlistresponse
- name: CampaignURLResponse
  property_count: 1
  slug: webex-campaignurlresponse
- name: CancelCalloutRequest
  property_count: 1
  slug: webex-cancelcalloutrequest
- name: CanonicalValuesObject
  property_count: 0
  slug: webex-canonicalvaluesobject
- name: CapabilityMap
  property_count: 7
  slug: webex-capabilitymap
- name: CapabilityResponse
  property_count: 1
  slug: webex-capabilityresponse
- name: CDR
  property_count: 83
  slug: webex-cdr
- name: CDRResponse
  property_count: 1
  slug: webex-cdrresponse
- name: ChannelResponse
  property_count: 12
  slug: webex-channelresponse
- name: ChatObject
  property_count: 7
  slug: webex-chat-object
- name: ChatObject
  property_count: 7
  slug: webex-chatobject
- name: ClaimDomain
  property_count: 2
  slug: webex-claim-domain
- name: ClaimDomain
  property_count: 2
  slug: webex-claimdomain
- name: CLIDPolicySelection
  property_count: 0
  slug: webex-clidpolicyselection
- name: ClientTypeDistributionCollectionForCluster
  property_count: 5
  slug: webex-clienttypedistributioncollectionforcluster
- name: ClienttypedistributionCollectionforOrg
  property_count: 5
  slug: webex-clienttypedistributioncollectionfororg
- name: ClientTypeDistributionForCluster
  property_count: 1
  slug: webex-clienttypedistributionforcluster
- name: ClienttypedistributionforOrg
  property_count: 1
  slug: webex-clienttypedistributionfororg
- name: ClientTypeDistributionTrend1
  property_count: 2
  slug: webex-clienttypedistributiontrend1
- name: ClientTypeDistributionTrend2
  property_count: 2
  slug: webex-clienttypedistributiontrend2
- name: ClientTypeDistributionTrendForCluster1
  property_count: 2
  slug: webex-clienttypedistributiontrendforcluster1
- name: ClientTypeDistributionTrendForCluster2
  property_count: 2
  slug: webex-clienttypedistributiontrendforcluster2
- name: ClosedCaptionObject
  property_count: 5
  slug: webex-closed-caption-object
- name: ClosedCaptionObject
  property_count: 5
  slug: webex-closedcaptionobject
- name: CloudOverflowTrend1
  property_count: 2
  slug: webex-cloudoverflowtrend1
- name: CloudOverflowTrend2
  property_count: 2
  slug: webex-cloudoverflowtrend2
- name: Cluster
  property_count: 4
  slug: webex-cluster
- name: ClusterAvailability
  property_count: 3
  slug: webex-clusteravailability
- name: ClusterAvailabilityCollection
  property_count: 4
  slug: webex-clusteravailabilitycollection
- name: ClusterAvailableTimeline
  property_count: 6
  slug: webex-clusteravailabletimeline
- name: ClusterClientTypeDistributionBlr1
  property_count: 3
  slug: webex-clusterclienttypedistributionblr1
- name: ClusterClientTypeDistributionBlr2
  property_count: 3
  slug: webex-clusterclienttypedistributionblr2
- name: ClusterClientTypeDistributionDetailsBlr1a
  property_count: 3
  slug: webex-clusterclienttypedistributiondetailsblr1a
- name: ClusterClientTypeDistributionDetailsBlr1b
  property_count: 3
  slug: webex-clusterclienttypedistributiondetailsblr1b
- name: ClusterClientTypeDistributionDetailsBlr2
  property_count: 3
  slug: webex-clusterclienttypedistributiondetailsblr2
- name: ClusterClientTypeDistributionDetailsSJ1
  property_count: 3
  slug: webex-clusterclienttypedistributiondetailssj1
- name: ClusterClientTypeDistributionDetailsSJ2
  property_count: 3
  slug: webex-clusterclienttypedistributiondetailssj2
- name: ClusterClientTypeDistributionSJ1
  property_count: 3
  slug: webex-clusterclienttypedistributionsj1
- name: ClusterClientTypeDistributionSJ2
  property_count: 3
  slug: webex-clusterclienttypedistributionsj2
- name: ClusterCollection
  property_count: 1
  slug: webex-clustercollection
- name: ClusterDetails
  property_count: 1
  slug: webex-clusterdetails
- name: ClusterDetailsCollection
  property_count: 2
  slug: webex-clusterdetailscollection
- name: clusterDetailsResponse
  property_count: 1
  slug: webex-clusterdetailsresponse
- name: clusterDetailsResponseOrgLevel
  property_count: 2
  slug: webex-clusterdetailsresponseorglevel
- name: clusterDetailsWithAvailabilitySegments
  property_count: 3
  slug: webex-clusterdetailswithavailabilitysegments
- name: clusterNodeDetails
  property_count: 2
  slug: webex-clusternodedetails
- name: ClusterRedirectBlr1
  property_count: 3
  slug: webex-clusterredirectblr1
- name: ClusterRedirectBlr2
  property_count: 3
  slug: webex-clusterredirectblr2
- name: ClusterRedirectDetailsBlr1a
  property_count: 3
  slug: webex-clusterredirectdetailsblr1a
- name: ClusterRedirectDetailsBlr1b
  property_count: 3
  slug: webex-clusterredirectdetailsblr1b
- name: ClusterRedirectDetailsBlr2
  property_count: 3
  slug: webex-clusterredirectdetailsblr2
- name: ClusterRedirectDetailsSJ1
  property_count: 3
  slug: webex-clusterredirectdetailssj1
- name: ClusterRedirectDetailsSJ2
  property_count: 3
  slug: webex-clusterredirectdetailssj2
- name: ClusterRedirectSJ1
  property_count: 3
  slug: webex-clusterredirectsj1
- name: ClusterRedirectSJ2
  property_count: 3
  slug: webex-clusterredirectsj2
- name: ClustersAvailability
  property_count: 1
  slug: webex-clustersavailability
- name: clustersAvailabilityDetailsItems
  property_count: 2
  slug: webex-clustersavailabilitydetailsitems
- name: clustersAvailabilityDetailsResponse
  property_count: 1
  slug: webex-clustersavailabilitydetailsresponse
- name: clusterSummary
  property_count: 2
  slug: webex-clustersummary
- name: ClustersUtilization
  property_count: 1
  slug: webex-clustersutilization
- name: ClusterUnAvailableTimeline
  property_count: 6
  slug: webex-clusterunavailabletimeline
- name: ClusterUpgradeScheduleBlr
  property_count: 5
  slug: webex-clusterupgradescheduleblr
- name: ClusterUpgradeScheduleSJ
  property_count: 5
  slug: webex-clusterupgradeschedulesj
- name: ClusterUtilizationCollection
  property_count: 5
  slug: webex-clusterutilizationcollection
- name: ClusterUtilizationT1Blr
  property_count: 3
  slug: webex-clusterutilizationt1blr
- name: ClusterUtilizationT1SJ
  property_count: 3
  slug: webex-clusterutilizationt1sj
- name: ClusterUtilizationT2Blr
  property_count: 3
  slug: webex-clusterutilizationt2blr
- name: ClusterUtilizationT2SJ
  property_count: 3
  slug: webex-clusterutilizationt2sj
- name: ClusterUtilizationTrend1
  property_count: 2
  slug: webex-clusterutilizationtrend1
- name: ClusterUtilizationTrend2
  property_count: 2
  slug: webex-clusterutilizationtrend2
- name: CoachingInsightsDTO
  property_count: 1
  slug: webex-coachinginsightsdto
- name: CoHostObject
  property_count: 2
  slug: webex-cohostobject
- name: CommonModesResponse
  property_count: 1
  slug: webex-commonmodesresponse
- name: CommSecurityType
  property_count: 0
  slug: webex-commsecuritytype
- name: ComplianceStatusResponse
  property_count: 6
  slug: webex-compliance-status-response
- name: ComplianceStatusLocationStatusObject
  property_count: 3
  slug: webex-compliancestatuslocationstatusobject
- name: ComplianceStatusRequestEnum
  property_count: 0
  slug: webex-compliancestatusrequestenum
- name: ComplianceStatusResponse
  property_count: 6
  slug: webex-compliancestatusresponse
- name: ComplianceStatusResponseEnum
  property_count: 0
  slug: webex-compliancestatusresponseenum
- name: ComplianceStatusResponseLocationStatusObject
  property_count: 3
  slug: webex-compliancestatusresponselocationstatusobject
- name: ComplianceStatusResponseRedSkyClientLocation
  property_count: 2
  slug: webex-compliancestatusresponseredskyclientlocation
- name: Compression
  property_count: 0
  slug: webex-compression
- name: ConferenceDetails
  property_count: 6
  slug: webex-conference-details
- name: ConferenceDetails
  property_count: 6
  slug: webex-conferencedetails
- name: ConferenceParticipant
  property_count: 3
  slug: webex-conferenceparticipant
- name: ConferenceResourceRequest
  property_count: 3
  slug: webex-conferenceresourcerequest
- name: ConferenceStateEnum
  property_count: 0
  slug: webex-conferencestateenum
- name: ConferenceTypeEnum
  property_count: 0
  slug: webex-conferencetypeenum
- name: ConfigurationLevelType
  property_count: 0
  slug: webex-configurationleveltype
- name: ConflictError
  property_count: 3
  slug: webex-conflicterror
- name: ConnectionOptionsListResponse
  property_count: 1
  slug: webex-connectionoptionslistresponse
- name: ConnectionOptionsResponse
  property_count: 3
  slug: webex-connectionoptionsresponse
- name: ConnectionResponse
  property_count: 6
  slug: webex-connectionresponse
- name: ConnectivityTestResultsClustersObject
  property_count: 4
  slug: webex-connectivitytestresultsclustersobject
- name: ConnectivityTestResultsClustersObject1
  property_count: 1
  slug: webex-connectivitytestresultsclustersobject1
- name: ConnectivityTestResultsClustersObject2
  property_count: 1
  slug: webex-connectivitytestresultsclustersobject2
- name: ConnectivityTestResultsClustersObject3
  property_count: 1
  slug: webex-connectivitytestresultsclustersobject3
- name: ConnectivityTestResultsForNode
  property_count: 4
  slug: webex-connectivitytestresultsfornode
- name: ConnectivityTestResultsNodesObject
  property_count: 4
  slug: webex-connectivitytestresultsnodesobject
- name: ConnectivityTestResultsObject
  property_count: 4
  slug: webex-connectivitytestresultsobject
- name: Connector
  property_count: 9
  slug: webex-connector
- name: ConnectorCollection
  property_count: 1
  slug: webex-connectorcollection
- name: ConnectorStatus
  property_count: 0
  slug: webex-connectorstatus
- name: ConnectorType
  property_count: 0
  slug: webex-connectortype
- name: ConsultResourceRequest
  property_count: 3
  slug: webex-consultresourcerequest
- name: ConsultTransferResourceRequest
  property_count: 2
  slug: webex-consulttransferresourcerequest
- name: ContactNumberDTO
  property_count: 6
  slug: webex-contact-number-dto
- name: Contact
  property_count: 15
  slug: webex-contact
- name: ContactServiceQueueDTO_2
  property_count: 48
  slug: webex-contact-service-queue-dto-2
- name: ContactServiceQueueDTO
  property_count: 49
  slug: webex-contact-service-queue-dto
- name: ContactServiceQueueDTOList
  property_count: 46
  slug: webex-contact-service-queue-dtolist
- name: ContactCenterExtensionsGetObject
  property_count: 2
  slug: webex-contactcenterextensionsgetobject
- name: ContactDetails
  property_count: 8
  slug: webex-contactdetails
- name: ContactNumberBulkExportDTO
  property_count: 1
  slug: webex-contactnumberbulkexportdto
- name: ContactNumberDTO
  property_count: 6
  slug: webex-contactnumberdto
- name: ContactPayload
  property_count: 2
  slug: webex-contactpayload
- name: ContactPayloadForModify
  property_count: 2
  slug: webex-contactpayloadformodify
- name: ContactResponse
  property_count: 20
  slug: webex-contactresponse
- name: ContactServiceQueueBulkExportDTO
  property_count: 29
  slug: webex-contactservicequeuebulkexportdto
- name: ContactServiceQueueDTO
  property_count: 48
  slug: webex-contactservicequeuedto
- name: ContactServiceQueueDTOList
  property_count: 45
  slug: webex-contactservicequeuedtolist
- name: Control
  property_count: 3
  slug: webex-control
- name: ControlsRequestObject
  property_count: 4
  slug: webex-controlsrequestobject
- name: ControlsResponseObject
  property_count: 4
  slug: webex-controlsresponseobject
- name: CountObject
  property_count: 4
  slug: webex-countobject
- name: CountryConfigGet
  property_count: 4
  slug: webex-countryconfigget
- name: Counts
  property_count: 2
  slug: webex-counts
- name: CreateCallQueueEssentialsObject
  property_count: 17
  slug: webex-create-call-queue-essentials-object
- name: CreateContactListRequest
  property_count: 3
  slug: webex-create-contact-list-request
- name: CreateContactListResponse
  property_count: 3
  slug: webex-create-contact-list-response
- name: CreateContactRequest
  property_count: 1
  slug: webex-create-contact-request
- name: CreateDECTNetwork
  property_count: 5
  slug: webex-create-dectnetwork
- name: CreateForwardingRuleObject
  property_count: 7
  slug: webex-create-forwarding-rule-object
- name: CreateAgentObject
  property_count: 1
  slug: webex-createagentobject
- name: CreateBuildingRequest
  property_count: 2
  slug: webex-createbuildingrequest
- name: CreateCallQueueEssentialsObject
  property_count: 16
  slug: webex-createcallqueueessentialsobject
- name: CreateCallQueueObject
  property_count: 15
  slug: webex-createcallqueueobject
- name: CreateContactListRequest
  property_count: 3
  slug: webex-createcontactlistrequest
- name: CreateContactListResponse
  property_count: 3
  slug: webex-createcontactlistresponse
- name: CreateContactRequest
  property_count: 1
  slug: webex-createcontactrequest
- name: CreateContactResponse
  property_count: 3
  slug: webex-createcontactresponse
- name: CreateDECTNetwork
  property_count: 5
  slug: webex-createdectnetwork
- name: CreateForwardingRuleObject
  property_count: 7
  slug: webex-createforwardingruleobject
- name: CreateHuntGroupObject
  property_count: 13
  slug: webex-createhuntgroupobject
- name: CreateInterpreterObject
  property_count: 6
  slug: webex-createinterpreterobject
- name: CreateInviteeObject
  property_count: 7
  slug: webex-createinviteeobject
- name: CreateInviteesItemObject
  property_count: 5
  slug: webex-createinviteesitemobject
- name: CreateInviteesItemResponseObject
  property_count: 6
  slug: webex-createinviteesitemresponseobject
- name: CreateInviteesObject
  property_count: 3
  slug: webex-createinviteesobject
- name: CreateInviteesResponse
  property_count: 1
  slug: webex-createinviteesresponse
- name: CreateMeetingObject
  property_count: 47
  slug: webex-createmeetingobject
- name: CreateOrUpdatePersonRequestModel
  property_count: 6
  slug: webex-createorupdatepersonrequestmodel
- name: CreateOrUpdateTemplateModel
  property_count: 2
  slug: webex-createorupdatetemplatemodel
- name: CreateOrUpdateTrackingCodeObject
  property_count: 6
  slug: webex-createorupdatetrackingcodeobject
- name: CreateSupervisorObject
  property_count: 2
  slug: webex-createsupervisorobject
- name: CreateTaskRequest
  property_count: 8
  slug: webex-createtaskrequest
- name: CreateTaskRequestV2
  property_count: 0
  slug: webex-createtaskrequestv2
- name: CreateTaskResponse
  property_count: 2
  slug: webex-createtaskresponse
- name: CreateWrapUpReasonPayload
  property_count: 4
  slug: webex-createwrapupreasonpayload
- name: Criteria
  property_count: 4
  slug: webex-criteria
- name: CriteriaAccept
  property_count: 4
  slug: webex-criteriaaccept
- name: CriteriaForward
  property_count: 4
  slug: webex-criteriaforward
- name: CSQGroupedAssistantSkillRequestDTO
  property_count: 1
  slug: webex-csqgroupedassistantskillrequestdto
- name: CSQGroupedAssistantSkillResponseDTO
  property_count: 3
  slug: webex-csqgroupedassistantskillresponsedto
- name: CustomerDeviceDynamicSettingsListPostResponse
  property_count: 3
  slug: webex-customer-device-dynamic-settings-list-post-response
- name: Customer
  property_count: 2
  slug: webex-customer
- name: CustomerDeviceDynamicSettingsListPostRequest
  property_count: 1
  slug: webex-customerdevicedynamicsettingslistpostrequest
- name: CustomerDeviceDynamicSettingsListPostResponse
  property_count: 3
  slug: webex-customerdevicedynamicsettingslistpostresponse
- name: CustomerDevicePostTag
  property_count: 5
  slug: webex-customerdeviceposttag
- name: CustomerGroupPatchRequest
  property_count: 5
  slug: webex-customergrouppatchrequest
- name: CustomerGroupPostPatchResponse
  property_count: 9
  slug: webex-customergrouppostpatchresponse
- name: CustomerGroupRequest
  property_count: 5
  slug: webex-customergrouprequest
- name: CustomerGroupResponse
  property_count: 9
  slug: webex-customergroupresponse
- name: CustomerGroupsQueryResponse
  property_count: 5
  slug: webex-customergroupsqueryresponse
- name: CustomerListResponse
  property_count: 1
  slug: webex-customerlistresponse
- name: CustomerProvisioningPrecheckResponse
  property_count: 2
  slug: webex-customerprovisioningprecheckresponse
- name: CustomerQueryGroupResponse
  property_count: 8
  slug: webex-customerquerygroupresponse
- name: CustomerTagsResponse
  property_count: 3
  slug: webex-customertagsresponse
- name: CustomizationDeviceLevelObject
  property_count: 3
  slug: webex-customizationdevicelevelobject
- name: CustomizationDeviceLevelObjectDevice
  property_count: 3
  slug: webex-customizationdevicelevelobjectdevice
- name: CustomizationObject
  property_count: 4
  slug: webex-customizationobject
- name: CustomizedQuestionForCreateMeeting
  property_count: 6
  slug: webex-customizedquestionforcreatemeeting
- name: CustomizedQuestionForGetMeeting
  property_count: 7
  slug: webex-customizedquestionforgetmeeting
- name: CustomizedRegistrant
  property_count: 2
  slug: webex-customizedregistrant
- name: databaseDetailsResponse
  property_count: 3
  slug: webex-databasedetailsresponse
- name: DectAudioCodecPriorityObject
  property_count: 4
  slug: webex-dectaudiocodecpriorityobject
- name: DectDeviceList
  property_count: 5
  slug: webex-dectdevicelist
- name: DECTHandsetGet
  property_count: 8
  slug: webex-decthandset-get
- name: DECTHandsetGet
  property_count: 8
  slug: webex-decthandsetget
- name: DECTHandsetItem
  property_count: 7
  slug: webex-decthandsetitem
- name: DECTHandsetLineResponse
  property_count: 7
  slug: webex-decthandsetlineresponse
- name: DECTHandsetList
  property_count: 3
  slug: webex-decthandsetlist
- name: DECTNetworkDetail
  property_count: 11
  slug: webex-dectnetwork-detail
- name: DECTNetworkPatch
  property_count: 4
  slug: webex-dectnetwork-patch
- name: DectNetwork
  property_count: 5
  slug: webex-dectnetwork
- name: DECTNetworkDetail
  property_count: 11
  slug: webex-dectnetworkdetail
- name: DECTNetworkHandsetPatch
  property_count: 3
  slug: webex-dectnetworkhandsetpatch
- name: DECTNetworkHandsetsDeleteItem
  property_count: 2
  slug: webex-dectnetworkhandsetsdeleteitem
- name: DECTNetworkItem
  property_count: 3
  slug: webex-dectnetworkitem
- name: DECTNetworkList
  property_count: 1
  slug: webex-dectnetworklist
- name: DECTNetworkListPerson
  property_count: 1
  slug: webex-dectnetworklistperson
- name: DECTNetworkListWorkspace
  property_count: 1
  slug: webex-dectnetworklistworkspace
- name: DECTNetworkPatch
  property_count: 4
  slug: webex-dectnetworkpatch
- name: dectObject
  property_count: 9
  slug: webex-dectobject
- name: DECTServiceabilityPassword
  property_count: 1
  slug: webex-dectserviceabilitypassword
- name: DectVlanObject
  property_count: 2
  slug: webex-dectvlanobject
- name: DefaultLoggingLevelObject
  property_count: 0
  slug: webex-defaultlogginglevelobject
- name: DefaultSiteObject
  property_count: 1
  slug: webex-defaultsiteobject
- name: deleteImageRequestObject
  property_count: 2
  slug: webex-deleteimagerequestobject
- name: deleteImageResponseObject
  property_count: 2
  slug: webex-deleteimageresponseobject
- name: deleteImageResponseSuccessObject
  property_count: 2
  slug: webex-deleteimageresponsesuccessobject
- name: DeleteManagedBy
  property_count: 6
  slug: webex-deletemanagedby
- name: DeleteMember
  property_count: 2
  slug: webex-deletemember
- name: DeleteRecordingObject
  property_count: 2
  slug: webex-deleterecordingobject
- name: DeleteTranscriptObject
  property_count: 2
  slug: webex-deletetranscriptobject
- name: DesktopLayoutDTO
  property_count: 19
  slug: webex-desktop-layout-dto
- name: DesktopLayoutBulkExportDTO
  property_count: 5
  slug: webex-desktoplayoutbulkexportdto
- name: DesktopLayoutDTO
  property_count: 19
  slug: webex-desktoplayoutdto
- name: Destination
  property_count: 2
  slug: webex-destination
- name: DetailedTemplateObject
  property_count: 8
  slug: webex-detailedtemplateobject
- name: DeviceCollectionResponse
  property_count: 1
  slug: webex-device-collection-response
- name: DeviceConfigurationCollectionResponse
  property_count: 2
  slug: webex-device-configuration-collection-response
- name: DeviceDynamicSettingsValidationSchemaGet
  property_count: 1
  slug: webex-device-dynamic-settings-validation-schema-get
- name: Device
  property_count: 29
  slug: webex-device
- name: DeviceActivationState
  property_count: 0
  slug: webex-deviceactivationstate
- name: DeviceActivationStates
  property_count: 0
  slug: webex-deviceactivationstates
- name: DeviceCapabilities
  property_count: 0
  slug: webex-devicecapabilities
- name: DeviceCollectionResponse
  property_count: 1
  slug: webex-devicecollectionresponse
- name: DeviceConfiguration
  property_count: 1
  slug: webex-deviceconfiguration
- name: DeviceConfigurationCollectionResponse
  property_count: 2
  slug: webex-deviceconfigurationcollectionresponse
- name: DeviceConnectionStatus
  property_count: 0
  slug: webex-deviceconnectionstatus
- name: DeviceDynamicSettingsListPostRequest
  property_count: 1
  slug: webex-devicedynamicsettingslistpostrequest
- name: DeviceDynamicSettingsListPostResponse
  property_count: 2
  slug: webex-devicedynamicsettingslistpostresponse
- name: DeviceDynamicSettingsPutRequest
  property_count: 1
  slug: webex-devicedynamicsettingsputrequest
- name: DeviceDynamicSettingsSettingsGroupsGet
  property_count: 2
  slug: webex-devicedynamicsettingssettingsgroupsget
- name: DeviceDynamicSettingsValidationSchemaGet
  property_count: 1
  slug: webex-devicedynamicsettingsvalidationschemaget
- name: DeviceLayout
  property_count: 5
  slug: webex-devicelayout
- name: DeviceLineType
  property_count: 0
  slug: webex-devicelinetype
- name: deviceList
  property_count: 3
  slug: webex-devicelist
- name: DeviceObject
  property_count: 35
  slug: webex-deviceobject
- name: deviceOwner
  property_count: 4
  slug: webex-deviceowner
- name: DeviceParentLevel
  property_count: 0
  slug: webex-deviceparentlevel
- name: DevicePermissions
  property_count: 0
  slug: webex-devicepermissions
- name: DevicePlatform
  property_count: 0
  slug: webex-deviceplatform
- name: DevicePostResponseTag
  property_count: 5
  slug: webex-devicepostresponsetag
- name: DevicePutItem
  property_count: 3
  slug: webex-deviceputitem
- name: devices
  property_count: 11
  slug: webex-devices
- name: DeviceSettingsConfigurationObject
  property_count: 0
  slug: webex-devicesettingsconfigurationobject
- name: DeviceSettingsGroup
  property_count: 5
  slug: webex-devicesettingsgroup
- name: DeviceSettingsGroupTag
  property_count: 1
  slug: webex-devicesettingsgrouptag
- name: DeviceSettingsObject
  property_count: 5
  slug: webex-devicesettingsobject
- name: DeviceSettingsObjectForDeviceLevel
  property_count: 5
  slug: webex-devicesettingsobjectfordevicelevel
- name: DevicesObject
  property_count: 8
  slug: webex-devicesobject
- name: DeviceStatus
  property_count: 0
  slug: webex-devicestatus
- name: DeviceTag
  property_count: 7
  slug: webex-devicetag
- name: DeviceType
  property_count: 0
  slug: webex-devicetype
- name: DeviceTypeObject
  property_count: 0
  slug: webex-devicetypeobject
- name: DiagramRes
  property_count: 2
  slug: webex-diagramres
- name: DialPlanDTO
  property_count: 12
  slug: webex-dial-plan-dto
- name: DialPlanGet
  property_count: 6
  slug: webex-dial-plan-get
- name: DialPlan
  property_count: 5
  slug: webex-dial-plan
- name: DialledNumberEntryPointDTO
  property_count: 16
  slug: webex-dialled-number-entry-point-dto
- name: DialledNumberEntryPointDTO
  property_count: 16
  slug: webex-diallednumberentrypointdto
- name: DialledNumberEntryPointExportDTO
  property_count: 5
  slug: webex-diallednumberentrypointexportdto
- name: DialPattern
  property_count: 2
  slug: webex-dialpattern
- name: DialPatternAction
  property_count: 0
  slug: webex-dialpatternaction
- name: DialPatternPut
  property_count: 2
  slug: webex-dialpatternput
- name: DialPatternStatus
  property_count: 0
  slug: webex-dialpatternstatus
- name: DialPatternValidate
  property_count: 3
  slug: webex-dialpatternvalidate
- name: DialPatternValidateResult
  property_count: 2
  slug: webex-dialpatternvalidateresult
- name: DialPatternValidationStatus
  property_count: 0
  slug: webex-dialpatternvalidationstatus
- name: DialPlan
  property_count: 5
  slug: webex-dialplan
- name: DialPlanBulkExportDTO
  property_count: 4
  slug: webex-dialplanbulkexportdto
- name: DialPlanDTO
  property_count: 12
  slug: webex-dialplandto
- name: DialPlanGet
  property_count: 6
  slug: webex-dialplanget
- name: DialPlanPost
  property_count: 4
  slug: webex-dialplanpost
- name: DialPlanPut
  property_count: 3
  slug: webex-dialplanput
- name: DialPlanUsageGetResponse
  property_count: 2
  slug: webex-dialplanusagegetresponse
- name: DirectLineCallerIdNameObject
  property_count: 2
  slug: webex-directlinecalleridnameobject
- name: DirectLineCallerIdNameObjectForPut
  property_count: 2
  slug: webex-directlinecalleridnameobjectforput
- name: DirectMessage
  property_count: 9
  slug: webex-directmessage
- name: DirectMessageCollectionResponse
  property_count: 1
  slug: webex-directmessagecollectionresponse
- name: Directory
  property_count: 2
  slug: webex-directory
- name: DirectoryMethod
  property_count: 0
  slug: webex-directorymethod
- name: DirectorySearchObject
  property_count: 1
  slug: webex-directorysearchobject
- name: DisableCallingLocationCounts
  property_count: 6
  slug: webex-disablecallinglocationcounts
- name: DisableCallingLocationJobStatus
  property_count: 11
  slug: webex-disablecallinglocationjobstatus
- name: DisableCallingLocationPostRequest
  property_count: 3
  slug: webex-disablecallinglocationpostrequest
- name: DisplayCallqueueAgentSoftkeysObject
  property_count: 0
  slug: webex-displaycallqueueagentsoftkeysobject
- name: DisplayNameSelection
  property_count: 0
  slug: webex-displaynameselection
- name: DncEntryRequest
  property_count: 3
  slug: webex-dnc-entry-request
- name: DncEntryResponse
  property_count: 6
  slug: webex-dnc-entry-response
- name: DncEntryRequest
  property_count: 3
  slug: webex-dncentryrequest
- name: DncEntryResponse
  property_count: 6
  slug: webex-dncentryresponse
- name: DnisAnnouncementsGet
  property_count: 7
  slug: webex-dnis-announcements-get
- name: DnisAnnouncementsModify
  property_count: 7
  slug: webex-dnis-announcements-modify
- name: DNSResolutionTest
  property_count: 2
  slug: webex-dnsresolutiontest
- name: Domain
  property_count: 1
  slug: webex-domain
- name: DomainUnverification
  property_count: 3
  slug: webex-domain-unverification
- name: DomainVerification
  property_count: 3
  slug: webex-domain-verification
- name: DomainVerificationToken
  property_count: 4
  slug: webex-domain-verification-token
- name: DomainUnverification
  property_count: 3
  slug: webex-domainunverification
- name: DomainVerification
  property_count: 3
  slug: webex-domainverification
- name: DomainVerificationToken
  property_count: 4
  slug: webex-domainverificationtoken
- name: DoNotDisturbGet
  property_count: 3
  slug: webex-donotdisturbget
- name: DoNotDisturbInfo
  property_count: 3
  slug: webex-donotdisturbinfo
- name: DoNotDisturbPut
  property_count: 3
  slug: webex-donotdisturbput
- name: DownloadMultipleInteractionsResponse
  property_count: 2
  slug: webex-download-multiple-interactions-response
- name: DownloadMultipleInteractionsResponse
  property_count: 2
  slug: webex-downloadmultipleinteractionsresponse
- name: DurationMetric
  property_count: 3
  slug: webex-durationmetric
- name: DynamicDeviceSettingsJobListResponse
  property_count: 1
  slug: webex-dynamic-device-settings-job-list-response
- name: DynamicDeviceSettingsCustomerParentLevel
  property_count: 0
  slug: webex-dynamicdevicesettingscustomerparentlevel
- name: DynamicDeviceSettingsJobListResponse
  property_count: 1
  slug: webex-dynamicdevicesettingsjoblistresponse
- name: DynamicSettingsUpdateJobDevicePostItem
  property_count: 4
  slug: webex-dynamicsettingsupdatejobdevicepostitem
- name: DynamicSkillDTO
  property_count: 5
  slug: webex-dynamicskilldto
- name: DynamicSkills
  property_count: 2
  slug: webex-dynamicskills
- name: ECBNDirectLineEffectiveLevelType
  property_count: 0
  slug: webex-ecbndirectlineeffectiveleveltype
- name: ECBNQualityType
  property_count: 0
  slug: webex-ecbnqualitytype
- name: ECBNSelectionType
  property_count: 0
  slug: webex-ecbnselectiontype
- name: ECMFolderCollectionResponse
  property_count: 1
  slug: webex-ecmfolder-collection-response
- name: ECMFolder
  property_count: 10
  slug: webex-ecmfolder
- name: ECMFolderCollectionResponse
  property_count: 1
  slug: webex-ecmfoldercollectionresponse
- name: EmailObject
  property_count: 4
  slug: webex-emailobject
- name: Emergency
  property_count: 7
  slug: webex-emergency
- name: EmergencyAddressObject
  property_count: 6
  slug: webex-emergencyaddressobject
- name: EndConsultRequest
  property_count: 1
  slug: webex-endconsultrequest
- name: EndMeetingRequestObject
  property_count: 1
  slug: webex-endmeetingrequestobject
- name: Endpoint
  property_count: 9
  slug: webex-endpoint
- name: EndpointIdType
  property_count: 1
  slug: webex-endpointidtype
- name: endpointInformation
  property_count: 2
  slug: webex-endpointinformation
- name: EndpointListGetObject
  property_count: 1
  slug: webex-endpointlistgetobject
- name: endpoints
  property_count: 3
  slug: webex-endpoints
- name: EndpointStatus
  property_count: 0
  slug: webex-endpointstatus
- name: EndpointType
  property_count: 0
  slug: webex-endpointtype
- name: EnhancedMulticastObject
  property_count: 2
  slug: webex-enhancedmulticastobject
- name: EnterpriseListResponse
  property_count: 5
  slug: webex-enterprise-list-response
- name: EnterpriseListResponse
  property_count: 5
  slug: webex-enterpriselistresponse
- name: EntityReferenceInfoDTO
  property_count: 3
  slug: webex-entity-reference-info-dto
- name: EntityInfo
  property_count: 6
  slug: webex-entityinfo
- name: EntityReferenceInfoDTO
  property_count: 3
  slug: webex-entityreferenceinfodto
- name: EntryPointDTO
  property_count: 30
  slug: webex-entry-point-dto
- name: EntryPointBulkExportDTO
  property_count: 13
  slug: webex-entrypointbulkexportdto
- name: EntryPointDTO
  property_count: 30
  slug: webex-entrypointdto
- name: EnumSkillValueDTO
  property_count: 8
  slug: webex-enumskillvaluedto
- name: Error
  property_count: 3
  slug: webex-error
- name: ErrorBean
  property_count: 5
  slug: webex-errorbean
- name: ErrorDetail
  property_count: 2
  slug: webex-errordetail
- name: ErrorDetails
  property_count: 2
  slug: webex-errordetails
- name: ErrorMessage
  property_count: 3
  slug: webex-errormessage
- name: ErrorMessageObject
  property_count: 3
  slug: webex-errormessageobject
- name: ErrorObject
  property_count: 2
  slug: webex-errorobject
- name: ErrorOrImpactItem
  property_count: 2
  slug: webex-errororimpactitem
- name: ErrorResponse
  property_count: 3
  slug: webex-errorresponse
- name: ErrorResponseObject
  property_count: 1
  slug: webex-errorresponseobject
- name: ErrorResult
  property_count: 2
  slug: webex-errorresult
- name: ErrorType
  property_count: 0
  slug: webex-errortype
- name: EvaluationsAnalyticsDTO
  property_count: 1
  slug: webex-evaluationsanalyticsdto
- name: EventCollectionResponse
  property_count: 1
  slug: webex-event-collection-response
- name: Event
  property_count: 8
  slug: webex-event
- name: EventSpecificationsResponse
  property_count: 2
  slug: webex-event-specifications-response
- name: EventCollectionResponse
  property_count: 1
  slug: webex-eventcollectionresponse
- name: eventData
  property_count: 6
  slug: webex-eventdata
- name: EventDiagramRes
  property_count: 2
  slug: webex-eventdiagramres
- name: EventFlowRes
  property_count: 6
  slug: webex-eventflowres
- name: EventLongDetails
  property_count: 7
  slug: webex-eventlongdetails
- name: EventPutResponseWithId
  property_count: 1
  slug: webex-eventputresponsewithid
- name: EventResourceEnum
  property_count: 0
  slug: webex-eventresourceenum
- name: EventResponseWithId
  property_count: 1
  slug: webex-eventresponsewithid
- name: EventThresholdBody
  property_count: 1
  slug: webex-eventthresholdbody
- name: EventThresholdConfig1
  property_count: 2
  slug: webex-eventthresholdconfig1
- name: EventThresholdConfig2
  property_count: 2
  slug: webex-eventthresholdconfig2
- name: EventTypeEnum
  property_count: 0
  slug: webex-eventtypeenum
- name: EventTypesApiListResponse
  property_count: 2
  slug: webex-eventtypesapilistresponse
- name: EventTypesApiListResponseEnhanced
  property_count: 2
  slug: webex-eventtypesapilistresponseenhanced
- name: EventTypesResponse
  property_count: 3
  slug: webex-eventtypesresponse
- name: EWTApiResponse
  property_count: 1
  slug: webex-ewtapi-response
- name: EWTApiResponse
  property_count: 1
  slug: webex-ewtapiresponse
- name: ExceptionTypeObject
  property_count: 0
  slug: webex-exceptiontypeobject
- name: ExecutionStatus
  property_count: 0
  slug: webex-executionstatus
- name: ExecutiveAlertGet
  property_count: 11
  slug: webex-executive-alert-get
- name: ExecutiveAlertPut
  property_count: 11
  slug: webex-executive-alert-put
- name: ExecutiveCallFilteringCriteriaGet
  property_count: 11
  slug: webex-executive-call-filtering-criteria-get
- name: ExecutiveCallFilteringCriteriaPatch
  property_count: 9
  slug: webex-executive-call-filtering-criteria-patch
- name: ExecutiveCallFilteringGet
  property_count: 3
  slug: webex-executive-call-filtering-get
- name: ExecutiveCallFilteringPatch
  property_count: 3
  slug: webex-executive-call-filtering-patch
- name: executive
  property_count: 6
  slug: webex-executive
- name: ExecutiveAlertGet
  property_count: 11
  slug: webex-executivealertget
- name: ExecutiveAlertPut
  property_count: 11
  slug: webex-executivealertput
- name: ExecutiveAssignedAssistantsGet
  property_count: 1
  slug: webex-executiveassignedassistantsget
- name: ExecutiveAssignedAssistantsPatchRequestObject
  property_count: 2
  slug: webex-executiveassignedassistantspatchrequestobject
- name: ExecutiveAssignedAssistantsPutRequestObject
  property_count: 1
  slug: webex-executiveassignedassistantsputrequestobject
- name: ExecutiveAssistantSettingsGet
  property_count: 3
  slug: webex-executiveassistantsettingsget
- name: ExecutiveAssistantSettingsPut
  property_count: 3
  slug: webex-executiveassistantsettingsput
- name: ExecutiveAvailableAssistantsGet
  property_count: 1
  slug: webex-executiveavailableassistantsget
- name: ExecutiveCallFilteringCriteriaGet
  property_count: 11
  slug: webex-executivecallfilteringcriteriaget
- name: ExecutiveCallFilteringCriteriaPatch
  property_count: 9
  slug: webex-executivecallfilteringcriteriapatch
- name: ExecutiveCallFilteringCriteriaPost
  property_count: 10
  slug: webex-executivecallfilteringcriteriapost
- name: ExecutiveCallFilteringGet
  property_count: 3
  slug: webex-executivecallfilteringget
- name: ExecutiveCallFilteringPatch
  property_count: 3
  slug: webex-executivecallfilteringpatch
- name: ExecutivePut
  property_count: 2
  slug: webex-executiveput
- name: ExecutiveScreeningGet
  property_count: 5
  slug: webex-executivescreeningget
- name: ExecutiveScreeningPut
  property_count: 5
  slug: webex-executivescreeningput
- name: ExtendModeRequest
  property_count: 2
  slug: webex-extendmoderequest
- name: ExtensionStatusObject
  property_count: 4
  slug: webex-extensionstatusobject
- name: ExtensionType
  property_count: 0
  slug: webex-extensiontype
- name: extentionStatusObject
  property_count: 4
  slug: webex-extentionstatusobject
- name: ExternalVoicemailMwiRequest
  property_count: 1
  slug: webex-external-voicemail-mwi-request
- name: ExternalAttributeObject
  property_count: 2
  slug: webex-externalattributeobject
- name: ExternalCallerIdNumberListGet
  property_count: 1
  slug: webex-externalcalleridnumberlistget
- name: ExternalVoicemailMwiRequest
  property_count: 1
  slug: webex-externalvoicemailmwirequest
- name: FailureBehavior
  property_count: 0
  slug: webex-failurebehavior
- name: FailureDetails1
  property_count: 2
  slug: webex-failuredetails1
- name: FailureDetails2
  property_count: 2
  slug: webex-failuredetails2
- name: FailureDetails3
  property_count: 2
  slug: webex-failuredetails3
- name: FeatureAccessCode
  property_count: 3
  slug: webex-featureaccesscode
- name: FeatureAccessCodeListGetObject
  property_count: 1
  slug: webex-featureaccesscodelistgetobject
- name: FeatureReferenceObject
  property_count: 5
  slug: webex-featurereferenceobject
- name: FieldRequestBody
  property_count: 1
  slug: webex-field-request-body
- name: FieldRequestBody
  property_count: 1
  slug: webex-fieldrequestbody
- name: FieldValidationError
  property_count: 1
  slug: webex-fieldvalidationerror
- name: File
  property_count: 3
  slug: webex-file
- name: Floor
  property_count: 4
  slug: webex-floor
- name: FloorCollectionResponse
  property_count: 1
  slug: webex-floorcollectionresponse
- name: FloorCreationRequest
  property_count: 2
  slug: webex-floorcreationrequest
- name: FloorUpdated
  property_count: 4
  slug: webex-floorupdated
- name: FloorUpdateRequest
  property_count: 2
  slug: webex-floorupdaterequest
- name: FlowOverrideSettingDTO
  property_count: 5
  slug: webex-flowoverridesettingdto
- name: FlowPreferenceRes
  property_count: 3
  slug: webex-flowpreferenceres
- name: FlowProgressionRes
  property_count: 3
  slug: webex-flowprogressionres
- name: FlowRes
  property_count: 20
  slug: webex-flowres
- name: FlowSettings
  property_count: 0
  slug: webex-flowsettings
- name: FlowTagRes
  property_count: 5
  slug: webex-flowtagres
- name: FlowVariablesRes
  property_count: 12
  slug: webex-flowvariablesres
- name: FlowVersionRes
  property_count: 22
  slug: webex-flowversionres
- name: FlowVersionSettingRes
  property_count: 4
  slug: webex-flowversionsettingres
- name: ForbiddenError
  property_count: 3
  slug: webex-forbiddenerror
- name: GatewayTimeoutError
  property_count: 4
  slug: webex-gatewaytimeouterror
- name: GeneralSettingsModel
  property_count: 1
  slug: webex-generalsettingsmodel
- name: GenerateUploadUrlResponse
  property_count: 3
  slug: webex-generate-upload-url-response
- name: GeneratedSummariesDTO
  property_count: 9
  slug: webex-generatedsummariesdto
- name: GenerateOtp
  property_count: 2
  slug: webex-generateotp
- name: GeneratePasswordPostResponse
  property_count: 1
  slug: webex-generatepasswordpostresponse
- name: GenerateTtsRequest
  property_count: 3
  slug: webex-generatettsrequest
- name: GenerateTtsResponse
  property_count: 1
  slug: webex-generatettsresponse
- name: GetAutoAttendantCallForwardSelectiveRuleObject
  property_count: 8
  slug: webex-get-auto-attendant-call-forward-selective-rule-object
- name: GetAutoAttendantObject
  property_count: 22
  slug: webex-get-auto-attendant-object
- name: GetAvailableAgentsCallQueueObject
  property_count: 8
  slug: webex-get-available-agents-call-queue-object
- name: GetCallParkObject
  property_count: 6
  slug: webex-get-call-park-object
- name: GetCallPickupObject
  property_count: 5
  slug: webex-get-call-pickup-object
- name: GetCallQueueEssentialsObject
  property_count: 22
  slug: webex-get-call-queue-essentials-object
- name: GetComplianceAnnouncementObject
  property_count: 7
  slug: webex-get-compliance-announcement-object
- name: GetComplianceStatusResponse
  property_count: 6
  slug: webex-get-compliance-status-response
- name: GetContactListsResponse
  property_count: 3
  slug: webex-get-contact-lists-response
- name: GetCustomerMSTeamsSettingsObject
  property_count: 3
  slug: webex-get-customer-msteams-settings-object
- name: GetDirectorySyncStatusResponse
  property_count: 2
  slug: webex-get-directory-sync-status-response
- name: GetForwardingRuleObject
  property_count: 8
  slug: webex-get-forwarding-rule-object
- name: GetHuntGroupObject
  property_count: 17
  slug: webex-get-hunt-group-object
- name: GetLocationCallNotificationObject
  property_count: 3
  slug: webex-get-location-call-notification-object
- name: GetLocationCallRecordingAnnouncementObject
  property_count: 7
  slug: webex-get-location-call-recording-announcement-object
- name: GetMediaUrlResponse
  property_count: 2
  slug: webex-get-media-url-response
- name: GetMusicOnHoldObject
  property_count: 4
  slug: webex-get-music-on-hold-object
- name: GetOrgCallRecordingAnnouncementObject
  property_count: 6
  slug: webex-get-org-call-recording-announcement-object
- name: GetPagingGroupObject
  property_count: 15
  slug: webex-get-paging-group-object
- name: GetPersonCallbackNumberObject
  property_count: 7
  slug: webex-get-person-callback-number-object
- name: GetPersonPlaceVirtualLineCallParksObject
  property_count: 7
  slug: webex-get-person-place-virtual-line-call-parks-object
- name: GetPersonPlaceVirtualLineCallPickupObject
  property_count: 7
  slug: webex-get-person-place-virtual-line-call-pickup-object
- name: GetScreenPopConfigurationObject
  property_count: 4
  slug: webex-get-screen-pop-configuration-object
- name: GetSingleNumberReachObject
  property_count: 3
  slug: webex-get-single-number-reach-object
- name: GetThirdPartyDeviceObject
  property_count: 11
  slug: webex-get-third-party-device-object
- name: GetVoicemailRulesObject
  property_count: 4
  slug: webex-get-voicemail-rules-object
- name: GetVoicemailSettingsObject
  property_count: 4
  slug: webex-get-voicemail-settings-object
- name: GetWorkspaceCallbackNumberObject
  property_count: 6
  slug: webex-get-workspace-callback-number-object
- name: GetAnnouncementFileInfo
  property_count: 6
  slug: webex-getannouncementfileinfo
- name: GetAutoAttendantCallForwardSelectiveRuleObject
  property_count: 8
  slug: webex-getautoattendantcallforwardselectiveruleobject
- name: GetAutoAttendantCallForwardSettingsObject
  property_count: 1
  slug: webex-getautoattendantcallforwardsettingsobject
- name: GetAutoAttendantObject
  property_count: 22
  slug: webex-getautoattendantobject
- name: GetAutoTransferNumberObject
  property_count: 3
  slug: webex-getautotransfernumberobject
- name: GetAvailableAgentsCallQueueObject
  property_count: 8
  slug: webex-getavailableagentscallqueueobject
- name: GetAvailableRecallHuntGroupsObject
  property_count: 2
  slug: webex-getavailablerecallhuntgroupsobject
- name: GetCallCaptionsObject
  property_count: 2
  slug: webex-getcallcaptionsobject
- name: GetCallForwardAlwaysSettingObject
  property_count: 4
  slug: webex-getcallforwardalwayssettingobject
- name: GetCallForwardSelectiveSettingObject
  property_count: 4
  slug: webex-getcallforwardselectivesettingobject
- name: GetCallingBehaviorObject
  property_count: 3
  slug: webex-getcallingbehaviorobject
- name: GetCallParkExtensionObject
  property_count: 4
  slug: webex-getcallparkextensionobject
- name: GetCallParkObject
  property_count: 6
  slug: webex-getcallparkobject
- name: GetCallParkSettingsObject
  property_count: 2
  slug: webex-getcallparksettingsobject
- name: GetCallPickupObject
  property_count: 5
  slug: webex-getcallpickupobject
- name: GetCallQueueAgentObject
  property_count: 2
  slug: webex-getcallqueueagentobject
- name: GetCallQueueCallPolicyObject
  property_count: 4
  slug: webex-getcallqueuecallpolicyobject
- name: GetCallQueueEssentialsCallPolicyObject
  property_count: 3
  slug: webex-getcallqueueessentialscallpolicyobject
- name: GetCallQueueEssentialsObject
  property_count: 19
  slug: webex-getcallqueueessentialsobject
- name: GetCallQueueForcedForwardObject
  property_count: 5
  slug: webex-getcallqueueforcedforwardobject
- name: GetCallQueueHolidayObject
  property_count: 9
  slug: webex-getcallqueueholidayobject
- name: GetCallQueueNightServiceObject
  property_count: 13
  slug: webex-getcallqueuenightserviceobject
- name: GetCallQueueObject
  property_count: 22
  slug: webex-getcallqueueobject
- name: GetCallQueueStrandedCallsObject
  property_count: 4
  slug: webex-getcallqueuestrandedcallsobject
- name: GetCallRecordingObject
  property_count: 5
  slug: webex-getcallrecordingobject
- name: GetCallRecordingTermsOfServiceObject
  property_count: 4
  slug: webex-getcallrecordingtermsofserviceobject
- name: GetComplianceAnnouncementObject
  property_count: 5
  slug: webex-getcomplianceannouncementobject
- name: GetComplianceStatusResponse
  property_count: 6
  slug: webex-getcompliancestatusresponse
- name: GetComplianceStatusResponseLocationStateEnum
  property_count: 0
  slug: webex-getcompliancestatusresponselocationstateenum
- name: GetComplianceStatusResponseLocationStatusObject
  property_count: 2
  slug: webex-getcompliancestatusresponselocationstatusobject
- name: GetComplianceStatusResponseRedSkyClientLocation
  property_count: 3
  slug: webex-getcompliancestatusresponseredskyclientlocation
- name: GetContactListsResponse
  property_count: 3
  slug: webex-getcontactlistsresponse
- name: GetCustomerMSTeamsSettingsObject
  property_count: 3
  slug: webex-getcustomermsteamssettingsobject
- name: GetDirectorySyncStatusResponse
  property_count: 2
  slug: webex-getdirectorysyncstatusresponse
- name: GetEntityThresholdConfig1
  property_count: 5
  slug: webex-getentitythresholdconfig1
- name: GetEntityThresholdConfig2
  property_count: 5
  slug: webex-getentitythresholdconfig2
- name: GetEvent
  property_count: 8
  slug: webex-getevent
- name: GetEventThresholdResponse
  property_count: 2
  slug: webex-geteventthresholdresponse
- name: GetForwardingRuleObject
  property_count: 8
  slug: webex-getforwardingruleobject
- name: GetGroupResponse
  property_count: 7
  slug: webex-getgroupresponse
- name: GetGroupResponseBySchemaId
  property_count: 1
  slug: webex-getgroupresponsebyschemaid
- name: GetGroupSchemaResponse
  property_count: 2
  slug: webex-getgroupschemaresponse
- name: GetHuntGroupCallbackNumberDependenciesObject
  property_count: 3
  slug: webex-gethuntgroupcallbacknumberdependenciesobject
- name: GetHuntGroupCallPolicyObject
  property_count: 7
  slug: webex-gethuntgroupcallpolicyobject
- name: GetHuntGroupObject
  property_count: 17
  slug: webex-gethuntgroupobject
- name: GetInterpreterObject
  property_count: 5
  slug: webex-getinterpreterobject
- name: GetInviteeObject
  property_count: 6
  slug: webex-getinviteeobject
- name: GetLineKeyTemplateResponse
  property_count: 6
  slug: webex-getlinekeytemplateresponse
- name: GetLocationAccessCodeObject
  property_count: 1
  slug: webex-getlocationaccesscodeobject
- name: GetLocationCallBackNumberObject
  property_count: 4
  slug: webex-getlocationcallbacknumberobject
- name: GetLocationCallCaptionsObject
  property_count: 5
  slug: webex-getlocationcallcaptionsobject
- name: GetLocationCallingParamtersResponse
  property_count: 2
  slug: webex-getlocationcallingparamtersresponse
- name: GetLocationCallNotificationObject
  property_count: 3
  slug: webex-getlocationcallnotificationobject
- name: GetLocationComplianceStatusResponse
  property_count: 6
  slug: webex-getlocationcompliancestatusresponse
- name: GetLocationInterceptObject
  property_count: 3
  slug: webex-getlocationinterceptobject
- name: GetLocationVoicemailGroupObject
  property_count: 22
  slug: webex-getlocationvoicemailgroupobject
- name: GetLocationVoicemailObject
  property_count: 1
  slug: webex-getlocationvoicemailobject
- name: GetManagerProfileObject
  property_count: 2
  slug: webex-getmanagerprofileobject
- name: GetMeetingConfigurationCommonSettingObject
  property_count: 5
  slug: webex-getmeetingconfigurationcommonsettingobject
- name: GetMeetingSimultaneousInterpretationObject
  property_count: 2
  slug: webex-getmeetingsimultaneousinterpretationobject
- name: GetMemberResponse
  property_count: 3
  slug: webex-getmemberresponse
- name: GetMonitoredElementsObject
  property_count: 2
  slug: webex-getmonitoredelementsobject
- name: GetMusicOnHoldObject
  property_count: 4
  slug: webex-getmusiconholdobject
- name: GetNumbers
  property_count: 2
  slug: webex-getnumbers
- name: GetOrgComplianceAnnouncementObject
  property_count: 4
  slug: webex-getorgcomplianceannouncementobject
- name: GetOrgResponse
  property_count: 5
  slug: webex-getorgresponse
- name: getOrgSettingResponse
  property_count: 3
  slug: webex-getorgsettingresponse
- name: GetPagingGroupAgentObject
  property_count: 8
  slug: webex-getpaginggroupagentobject
- name: GetPagingGroupObject
  property_count: 15
  slug: webex-getpaginggroupobject
- name: GetPartnerRolesResponse
  property_count: 3
  slug: webex-getpartnerrolesresponse
- name: GetPersonCallbackNumberDependenciesObject
  property_count: 3
  slug: webex-getpersoncallbacknumberdependenciesobject
- name: GetPersonCallbackNumberObject
  property_count: 7
  slug: webex-getpersoncallbacknumberobject
- name: GetPersonDetailsObject
  property_count: 2
  slug: webex-getpersondetailsobject
- name: GetPersonPlaceObject
  property_count: 6
  slug: webex-getpersonplaceobject
- name: GetPersonPlaceVirtualLineCallParksObject
  property_count: 7
  slug: webex-getpersonplacevirtuallinecallparksobject
- name: GetPersonPlaceVirtualLineCallPickupObject
  property_count: 7
  slug: webex-getpersonplacevirtuallinecallpickupobject
- name: GetPersonPlaceVirtualLineCallQueueObject
  property_count: 10
  slug: webex-getpersonplacevirtuallinecallqueueobject
- name: GetPersonPlaceVirtualLineHuntGroupObject
  property_count: 8
  slug: webex-getpersonplacevirtuallinehuntgroupobject
- name: GetPrivateNetworkConnectObject
  property_count: 1
  slug: webex-getprivatenetworkconnectobject
- name: GetRecallHuntGroupObject
  property_count: 3
  slug: webex-getrecallhuntgroupobject
- name: GetRolesResponse
  property_count: 3
  slug: webex-getrolesresponse
- name: GetScheduleEventObject
  property_count: 8
  slug: webex-getscheduleeventobject
- name: GetScheduleObject
  property_count: 4
  slug: webex-getscheduleobject
- name: GetScreenPopConfigurationObject
  property_count: 4
  slug: webex-getscreenpopconfigurationobject
- name: GetSharedLineMemberItem
  property_count: 20
  slug: webex-getsharedlinememberitem
- name: GetSharedLineMemberList
  property_count: 3
  slug: webex-getsharedlinememberlist
- name: GetSingleNumberReachObject
  property_count: 3
  slug: webex-getsinglenumberreachobject
- name: GetTelephonyLocationObject
  property_count: 15
  slug: webex-gettelephonylocationobject
- name: GetThirdPartyDeviceObject
  property_count: 11
  slug: webex-getthirdpartydeviceobject
- name: GetTrackingCodeForUserObject
  property_count: 4
  slug: webex-gettrackingcodeforuserobject
- name: GetTrackingCodeItemForUserObject
  property_count: 3
  slug: webex-gettrackingcodeitemforuserobject
- name: GetTrackingCodeObject
  property_count: 7
  slug: webex-gettrackingcodeobject
- name: GetTrackingCodesObject
  property_count: 1
  slug: webex-gettrackingcodesobject
- name: GetUserCallCaptionsObject
  property_count: 5
  slug: webex-getusercallcaptionsobject
- name: GetUserMSTeamsSettingsObject
  property_count: 3
  slug: webex-getusermsteamssettingsobject
- name: GetUserNumberItemObject
  property_count: 2
  slug: webex-getusernumberitemobject
- name: GetUserResponse
  property_count: 22
  slug: webex-getuserresponse
- name: GetUserSchemaResponse
  property_count: 3
  slug: webex-getuserschemaresponse
- name: GetVideoObject
  property_count: 1
  slug: webex-getvideoobject
- name: GetVirtualExtensionListObject
  property_count: 1
  slug: webex-getvirtualextensionlistobject
- name: GetVirtualExtensionObject
  property_count: 11
  slug: webex-getvirtualextensionobject
- name: GetVirtualExtensionRangeDetailsObject
  property_count: 5
  slug: webex-getvirtualextensionrangedetailsobject
- name: GetVirtualExtensionRangeListObject
  property_count: 6
  slug: webex-getvirtualextensionrangelistobject
- name: GetVirtualExtensionSettingsObject
  property_count: 1
  slug: webex-getvirtualextensionsettingsobject
- name: GetVirtualLineDectNetworkObject
  property_count: 1
  slug: webex-getvirtuallinedectnetworkobject
- name: GetVirtualLineDevicesObject
  property_count: 3
  slug: webex-getvirtuallinedevicesobject
- name: GetVirtualLineNumberObject
  property_count: 1
  slug: webex-getvirtuallinenumberobject
- name: GetVirtualLineObject
  property_count: 10
  slug: webex-getvirtuallineobject
- name: GetVoicemailGroupObject
  property_count: 10
  slug: webex-getvoicemailgroupobject
- name: GetVoicemailRulesObject
  property_count: 4
  slug: webex-getvoicemailrulesobject
- name: GetVoicemailSettingsObject
  property_count: 4
  slug: webex-getvoicemailsettingsobject
- name: GetVoicePortalObject
  property_count: 10
  slug: webex-getvoiceportalobject
- name: GetVoicePortalPasscodeRuleObject
  property_count: 10
  slug: webex-getvoiceportalpasscoderuleobject
- name: GetWorkspaceCallbackNumberDependenciesObject
  property_count: 3
  slug: webex-getworkspacecallbacknumberdependenciesobject
- name: GetWorkspaceCallbackNumberObject
  property_count: 6
  slug: webex-getworkspacecallbacknumberobject
- name: GlobalVariables
  property_count: 0
  slug: webex-globalvariables
- name: GroupInheritancesObject
  property_count: 4
  slug: webex-groupinheritancesobject
- name: GroupMemberObject
  property_count: 2
  slug: webex-groupmemberobject
- name: GroupMemberResponse
  property_count: 6
  slug: webex-groupmemberresponse
- name: GroupMembers
  property_count: 2
  slug: webex-groupmembers
- name: GroupMeta
  property_count: 5
  slug: webex-groupmeta
- name: GroupObject
  property_count: 3
  slug: webex-groupobject
- name: GroupResponse
  property_count: 7
  slug: webex-groupresponse
- name: Groups
  property_count: 1
  slug: webex-groups
- name: GroupsCollectionResponse
  property_count: 4
  slug: webex-groupscollectionresponse
- name: GuestCallingNumbersGet
  property_count: 1
  slug: webex-guest-calling-numbers-get
- name: Guest
  property_count: 6
  slug: webex-guest
- name: GuestCallingNumber
  property_count: 3
  slug: webex-guestcallingnumber
- name: GuestCallingNumbersGet
  property_count: 1
  slug: webex-guestcallingnumbersget
- name: HandsetsResponse
  property_count: 4
  slug: webex-handsetsresponse
- name: HolidayListDTO
  property_count: 9
  slug: webex-holidaylistdto
- name: HolidayListDTOList
  property_count: 8
  slug: webex-holidaylistdtolist
- name: HolidaysDTO
  property_count: 8
  slug: webex-holidaysdto
- name: HostedAgent
  property_count: 8
  slug: webex-hostedagent
- name: HostedAgentType
  property_count: 0
  slug: webex-hostedagenttype
- name: HostedFeature
  property_count: 7
  slug: webex-hostedfeature
- name: HostObject
  property_count: 7
  slug: webex-hostobject
- name: HotDesk
  property_count: 5
  slug: webex-hotdesk
- name: HotDeskSessionsResponse
  property_count: 1
  slug: webex-hotdesksessionsresponse
- name: HotelingGuestSettings
  property_count: 11
  slug: webex-hoteling-guest-settings
- name: HotelingGuestSettingsUpdate
  property_count: 4
  slug: webex-hoteling-guest-settings-update
- name: Hoteling
  property_count: 3
  slug: webex-hoteling
- name: HotelingGuestSettings
  property_count: 11
  slug: webex-hotelingguestsettings
- name: HotelingGuestSettingsUpdate
  property_count: 4
  slug: webex-hotelingguestsettingsupdate
- name: HotelingHostLocation
  property_count: 2
  slug: webex-hotelinghostlocation
- name: HotelingInfo
  property_count: 1
  slug: webex-hotelinginfo
- name: HotelingRequest
  property_count: 3
  slug: webex-hotelingrequest
- name: HoursMenuGetObject
  property_count: 5
  slug: webex-hoursmenugetobject
- name: HoursMenuObject
  property_count: 5
  slug: webex-hoursmenuobject
- name: HTTPConnectivityTest
  property_count: 2
  slug: webex-httpconnectivitytest
- name: HttpProxyObject
  property_count: 8
  slug: webex-httpproxyobject
- name: HttpProxyObjectDevice
  property_count: 8
  slug: webex-httpproxyobjectdevice
- name: HuntGroupAlternateAvailableNumberListGetObject
  property_count: 1
  slug: webex-huntgroupalternateavailablenumberlistgetobject
- name: HuntGroupAlternateAvailableNumberObject
  property_count: 6
  slug: webex-huntgroupalternateavailablenumberobject
- name: HuntGroupCallForwardAvailableNumberListGetObject
  property_count: 1
  slug: webex-huntgroupcallforwardavailablenumberlistgetobject
- name: HuntGroupCallForwardAvailableNumberObject
  property_count: 8
  slug: webex-huntgroupcallforwardavailablenumberobject
- name: HuntGroupPrimaryAvailableNumberListGetObject
  property_count: 1
  slug: webex-huntgroupprimaryavailablenumberlistgetobject
- name: HuntGroupPrimaryAvailableNumberObject
  property_count: 6
  slug: webex-huntgroupprimaryavailablenumberobject
- name: HuntPolicyEssentialSelection
  property_count: 0
  slug: webex-huntpolicyessentialselection
- name: HuntPolicySelection
  property_count: 0
  slug: webex-huntpolicyselection
- name: HuntRoutingTypeSelection
  property_count: 0
  slug: webex-huntroutingtypeselection
- name: HydraClassification
  property_count: 7
  slug: webex-hydraclassification
- name: IdentityManagedOrg
  property_count: 2
  slug: webex-identitymanagedorg
- name: IncomingPermissionSetting
  property_count: 4
  slug: webex-incomingpermissionsetting
- name: InProgressDevice
  property_count: 5
  slug: webex-inprogressdevice
- name: InProgressParticipant
  property_count: 15
  slug: webex-inprogressparticipant
- name: InterceptAnnouncementsGet
  property_count: 4
  slug: webex-interceptannouncementsget
- name: InterceptAnnouncementsPatch
  property_count: 3
  slug: webex-interceptannouncementspatch
- name: InterceptGet
  property_count: 3
  slug: webex-interceptget
- name: InterceptIncomingGet
  property_count: 3
  slug: webex-interceptincomingget
- name: InterceptIncomingPatch
  property_count: 3
  slug: webex-interceptincomingpatch
- name: InterceptNumberGet
  property_count: 2
  slug: webex-interceptnumberget
- name: InterceptNumberPatch
  property_count: 2
  slug: webex-interceptnumberpatch
- name: InterceptOutGoingGet
  property_count: 3
  slug: webex-interceptoutgoingget
- name: InterceptOutGoingPatch
  property_count: 3
  slug: webex-interceptoutgoingpatch
- name: InterceptPatch
  property_count: 3
  slug: webex-interceptpatch
- name: InternalDialingGet
  property_count: 2
  slug: webex-internaldialingget
- name: InternalDialingPut
  property_count: 2
  slug: webex-internaldialingput
- name: InternalServerError
  property_count: 3
  slug: webex-internalservererror
- name: InterpreterObjectForSimultaneousInterpretationOfCreateOrUpdateMeeting
  property_count: 4
  slug: webex-interpreterobjectforsimultaneousinterpretationofcreateorupda
- name: InterpreterObjectForSimultaneousInterpretationOfGetOrListMeeting
  property_count: 5
  slug: webex-interpreterobjectforsimultaneousinterpretationofgetorlistmee
- name: InvitationSourceCreateObject
  property_count: 2
  slug: webex-invitationsourcecreateobject
- name: InvitationSourceObject
  property_count: 5
  slug: webex-invitationsourceobject
- name: InviteeObjectForCreateMeeting
  property_count: 4
  slug: webex-inviteeobjectforcreatemeeting
- name: ItemObject
  property_count: 3
  slug: webex-itemobject
- name: jobIdResponseObject
  property_count: 15
  slug: webex-job-id-response-object
- name: JobDetailsResponse
  property_count: 13
  slug: webex-jobdetailsresponse
- name: JobDetailsResponseById
  property_count: 15
  slug: webex-jobdetailsresponsebyid
- name: JobExecutionStatus
  property_count: 9
  slug: webex-jobexecutionstatus
- name: JobExecutionStatusObject
  property_count: 9
  slug: webex-jobexecutionstatusobject
- name: JobExecutionStatusObject1
  property_count: 6
  slug: webex-jobexecutionstatusobject1
- name: jobIdResponseObject
  property_count: 17
  slug: webex-jobidresponseobject
- name: JobListResponse
  property_count: 1
  slug: webex-joblistresponse
- name: jobListResponseObject
  property_count: 14
  slug: webex-joblistresponseobject
- name: JoinMeetingLinkObject
  property_count: 3
  slug: webex-joinmeetinglinkobject
- name: JoinMeetingObject
  property_count: 12
  slug: webex-joinmeetingobject
- name: JourneyActionConfigResponseModel
  property_count: 13
  slug: webex-journeyactionconfigresponsemodel
- name: JourneyActionConfigurationUpsertRequestModel
  property_count: 5
  slug: webex-journeyactionconfigurationupsertrequestmodel
- name: JourneyActionGetResponse
  property_count: 2
  slug: webex-journeyactiongetresponse
- name: JourneyActionResponse
  property_count: 2
  slug: webex-journeyactionresponse
- name: JourneyActionTriggerConfig
  property_count: 1
  slug: webex-journeyactiontriggerconfig
- name: JourneyActionTriggerHistory
  property_count: 3
  slug: webex-journeyactiontriggerhistory
- name: JourneyCloudEventModel
  property_count: 10
  slug: webex-journeycloudeventmodel
- name: JourneyEventPostingResponse
  property_count: 2
  slug: webex-journeyeventpostingresponse
- name: JourneyEventStreamMetaDataModel
  property_count: 4
  slug: webex-journeyeventstreammetadatamodel
- name: JourneyEventStreamModel
  property_count: 2
  slug: webex-journeyeventstreammodel
- name: JsonValue
  property_count: 1
  slug: webex-jsonvalue
- name: KEMKeys
  property_count: 6
  slug: webex-kemkeys
- name: KemModuleType
  property_count: 0
  slug: webex-kemmoduletype
- name: KeyConfigurationsGetObject
  property_count: 5
  slug: webex-keyconfigurationsgetobject
- name: KeyConfigurationsObject
  property_count: 5
  slug: webex-keyconfigurationsobject
- name: Language
  property_count: 2
  slug: webex-language
- name: LatestExecutionStatus
  property_count: 0
  slug: webex-latestexecutionstatus
- name: LayoutMode
  property_count: 0
  slug: webex-layoutmode
- name: LdapObject
  property_count: 9
  slug: webex-ldapobject
- name: LdapObjectDevice
  property_count: 9
  slug: webex-ldapobjectdevice
- name: level
  property_count: 0
  slug: webex-level
- name: License
  property_count: 9
  slug: webex-license
- name: LicenseCollectionResponse
  property_count: 1
  slug: webex-licensecollectionresponse
- name: LicenseError
  property_count: 0
  slug: webex-licenseerror
- name: LicenseProperties
  property_count: 3
  slug: webex-licenseproperties
- name: LicenseRequest
  property_count: 3
  slug: webex-licenserequest
- name: LicensewithUsers
  property_count: 10
  slug: webex-licensewithusers
- name: LineKeyLabelSelection
  property_count: 0
  slug: webex-linekeylabelselection
- name: LineKeyLEDPattern
  property_count: 0
  slug: webex-linekeyledpattern
- name: LineKeyTemplateAdvisoryTypes
  property_count: 5
  slug: webex-linekeytemplateadvisorytypes
- name: lineKeyTemplatesResponse
  property_count: 4
  slug: webex-linekeytemplatesresponse
- name: LineKeyType
  property_count: 0
  slug: webex-linekeytype
- name: LineOwnerType
  property_count: 0
  slug: webex-lineownertype
- name: lines
  property_count: 10
  slug: webex-lines
- name: LineType
  property_count: 0
  slug: webex-linetype
- name: Link
  property_count: 8
  slug: webex-link
- name: LinkRes
  property_count: 5
  slug: webex-linkres
- name: LinksObjectForBreakoutSessions
  property_count: 3
  slug: webex-linksobjectforbreakoutsessions
- name: LinksObjectForTelephony
  property_count: 3
  slug: webex-linksobjectfortelephony
- name: ListAuthorizations
  property_count: 1
  slug: webex-list-authorizations
- name: ListAutoAttendantObject
  property_count: 9
  slug: webex-list-auto-attendant-object
- name: ListCallParkExtensionObject
  property_count: 7
  slug: webex-list-call-park-extension-object
- name: ListCallParkObject
  property_count: 4
  slug: webex-list-call-park-object
- name: ListCallPickupObject
  property_count: 4
  slug: webex-list-call-pickup-object
- name: ListPagingGroupObject
  property_count: 9
  slug: webex-list-paging-group-object
- name: ListAuthorizations
  property_count: 1
  slug: webex-listauthorizations
- name: ListAutoAttendantObject
  property_count: 9
  slug: webex-listautoattendantobject
- name: listBackgroundImagesObject
  property_count: 2
  slug: webex-listbackgroundimagesobject
- name: ListCallParkExtensionObject
  property_count: 7
  slug: webex-listcallparkextensionobject
- name: ListCallParkObject
  property_count: 4
  slug: webex-listcallparkobject
- name: ListCallPickupObject
  property_count: 4
  slug: webex-listcallpickupobject
- name: ListCallQueueAgentObject
  property_count: 13
  slug: webex-listcallqueueagentobject
- name: ListCallQueueEssentialsObject
  property_count: 9
  slug: webex-listcallqueueessentialsobject
- name: ListCallQueueObject
  property_count: 9
  slug: webex-listcallqueueobject
- name: ListCPCallParkExtensionObject
  property_count: 3
  slug: webex-listcpcallparkextensionobject
- name: ListDectDeviceType
  property_count: 1
  slug: webex-listdectdevicetype
- name: ListDeviceSettingsObject
  property_count: 4
  slug: webex-listdevicesettingsobject
- name: ListEventThresholdResponse
  property_count: 2
  slug: webex-listeventthresholdresponse
- name: ListHuntGroupObject
  property_count: 9
  slug: webex-listhuntgroupobject
- name: ListLocationObject
  property_count: 7
  slug: webex-listlocationobject
- name: ListMessage
  property_count: 16
  slug: webex-listmessage
- name: ListMessageCollectionResponse
  property_count: 1
  slug: webex-listmessagecollectionresponse
- name: ListPagingGroupObject
  property_count: 9
  slug: webex-listpaginggroupobject
- name: ListReport
  property_count: 3
  slug: webex-listreport
- name: ListScheduleObject
  property_count: 5
  slug: webex-listscheduleobject
- name: ListSupervisorAgentObject
  property_count: 6
  slug: webex-listsupervisoragentobject
- name: ListSupervisorAgentStatusObject
  property_count: 3
  slug: webex-listsupervisoragentstatusobject
- name: ListSupervisorObject
  property_count: 8
  slug: webex-listsupervisorobject
- name: ListVirtualLineObject
  property_count: 12
  slug: webex-listvirtuallineobject
- name: LivemeetingByCountryRequestBody
  property_count: 2
  slug: webex-livemeetingbycountryrequestbody
- name: LivemeetingByCountryResponse
  property_count: 8
  slug: webex-livemeetingbycountryresponse
- name: LiveStreamObject
  property_count: 8
  slug: webex-livestreamobject
- name: LocalGateways
  property_count: 4
  slug: webex-localgateways
- name: LocalGatewayUsageCount
  property_count: 4
  slug: webex-localgatewayusagecount
- name: LocationDeviceDynamicSettingsListPostResponse
  property_count: 3
  slug: webex-location-device-dynamic-settings-list-post-response
- name: location
  property_count: 2
  slug: webex-location
- name: LocationAssignedNumber
  property_count: 6
  slug: webex-locationassignednumber
- name: LocationAssignedNumbersGet
  property_count: 1
  slug: webex-locationassignednumbersget
- name: LocationAvailableChargeNumberListGetObject
  property_count: 1
  slug: webex-locationavailablechargenumberlistgetobject
- name: LocationAvailableChargeNumberObject
  property_count: 6
  slug: webex-locationavailablechargenumberobject
- name: LocationAvailableNumberListGetObject
  property_count: 1
  slug: webex-locationavailablenumberlistgetobject
- name: LocationAvailableNumberObject
  property_count: 7
  slug: webex-locationavailablenumberobject
- name: LocationCallingResponseWithId
  property_count: 1
  slug: webex-locationcallingresponsewithid
- name: LocationCallInterceptAvailableNumberListGetObject
  property_count: 1
  slug: webex-locationcallinterceptavailablenumberlistgetobject
- name: LocationCallInterceptAvailableNumberObject
  property_count: 8
  slug: webex-locationcallinterceptavailablenumberobject
- name: LocationDeleteStatus
  property_count: 0
  slug: webex-locationdeletestatus
- name: LocationDeviceDynamicSettingsListPostRequest
  property_count: 1
  slug: webex-locationdevicedynamicsettingslistpostrequest
- name: LocationDeviceDynamicSettingsListPostResponse
  property_count: 3
  slug: webex-locationdevicedynamicsettingslistpostresponse
- name: LocationDevicePostResponseTag
  property_count: 5
  slug: webex-locationdevicepostresponsetag
- name: LocationDigitPatternObject
  property_count: 5
  slug: webex-locationdigitpatternobject
- name: LocationECBNAvailableNumberListGetObject
  property_count: 1
  slug: webex-locationecbnavailablenumberlistgetobject
- name: LocationECBNAvailableNumberObject
  property_count: 7
  slug: webex-locationecbnavailablenumberobject
- name: LocationMemberInfoEffectiveLevelType
  property_count: 0
  slug: webex-locationmemberinfoeffectiveleveltype
- name: LocationObject
  property_count: 2
  slug: webex-locationobject
- name: LocationOutgoingPermissionDigitPatternGetListObject
  property_count: 1
  slug: webex-locationoutgoingpermissiondigitpatterngetlistobject
- name: LocationOutgoingPermissionDigitPatternPatchObject
  property_count: 4
  slug: webex-locationoutgoingpermissiondigitpatternpatchobject
- name: LocationOutgoingPermissionDigitPatternPostObject
  property_count: 4
  slug: webex-locationoutgoingpermissiondigitpatternpostobject
- name: LocationParentLevel
  property_count: 0
  slug: webex-locationparentlevel
- name: LocationPUTResponse
  property_count: 2
  slug: webex-locationputresponse
- name: LocationsCollectionResponse
  property_count: 1
  slug: webex-locationscollectionresponse
- name: LocationTranslationPatternCreateRequest
  property_count: 3
  slug: webex-locationtranslationpatterncreaterequest
- name: LocationTranslationPatternGet
  property_count: 4
  slug: webex-locationtranslationpatternget
- name: LocationTranslationPatternModifyRequest
  property_count: 3
  slug: webex-locationtranslationpatternmodifyrequest
- name: LogInResourceRequest
  property_count: 6
  slug: webex-log-in-resource-request
- name: LogOutResourceRequest
  property_count: 2
  slug: webex-log-out-resource-request
- name: LoginRequest
  property_count: 3
  slug: webex-loginrequest
- name: LogInResourceRequest
  property_count: 6
  slug: webex-loginresourcerequest
- name: LoginResponse
  property_count: 3
  slug: webex-loginresponse
- name: LogOutResourceRequest
  property_count: 2
  slug: webex-logoutresourcerequest
- name: MACAddressResponse
  property_count: 2
  slug: webex-macaddressresponse
- name: MacStatusObject
  property_count: 4
  slug: webex-macstatusobject
- name: MaintenanceMode
  property_count: 0
  slug: webex-maintenancemode
- name: ManagedBy
  property_count: 5
  slug: webex-managedby
- name: ManagedByObject
  property_count: 4
  slug: webex-managedbyobject
- name: ManagedByResponse
  property_count: 4
  slug: webex-managedbyresponse
- name: ManagedGroupObject
  property_count: 3
  slug: webex-managedgroupobject
- name: ManagedGroupsObject
  property_count: 3
  slug: webex-managedgroupsobject
- name: ManagedOrgsObject
  property_count: 2
  slug: webex-managedorgsobject
- name: ManagedOrgsResponse
  property_count: 1
  slug: webex-managedorgsresponse
- name: ManagedSitesObject
  property_count: 2
  slug: webex-managedsitesobject
- name: ManagerResponseObject
  property_count: 3
  slug: webex-managerresponseobject
- name: ManuallyAssignableQueuesRequest
  property_count: 2
  slug: webex-manuallyassignablequeuesrequest
- name: ManufacturerObject
  property_count: 0
  slug: webex-manufacturerobject
- name: MappedCSQDTO
  property_count: 7
  slug: webex-mapped-csqdto
- name: MappedCSQDTO
  property_count: 7
  slug: webex-mappedcsqdto
- name: MediaCascadetestResultFailure
  property_count: 3
  slug: webex-mediacascadetestresultfailure
- name: MediaCascadetestResultSuccess
  property_count: 2
  slug: webex-mediacascadetestresultsuccess
- name: MediaHealthMonitoringclusters
  property_count: 1
  slug: webex-mediahealthmonitoringclusters
- name: MediaHealthMonitoringfirstnode
  property_count: 3
  slug: webex-mediahealthmonitoringfirstnode
- name: MediaHealthMonitoringforfirstcluster
  property_count: 3
  slug: webex-mediahealthmonitoringforfirstcluster
- name: MediaHealthMonitoringforsecondcluster
  property_count: 3
  slug: webex-mediahealthmonitoringforsecondcluster
- name: MediaHealthMonitoringResultsCollectionforcluster
  property_count: 4
  slug: webex-mediahealthmonitoringresultscollectionforcluster
- name: MediaHealthMonitoringResultsCollectionfornode
  property_count: 4
  slug: webex-mediahealthmonitoringresultscollectionfornode
- name: MediaHealthMonitoringResultsCollectionfororganization
  property_count: 4
  slug: webex-mediahealthmonitoringresultscollectionfororganization
- name: MediaHealthMonitoringResultsforcluster
  property_count: 1
  slug: webex-mediahealthmonitoringresultsforcluster
- name: MediaHealthMonitoringResultsfornode
  property_count: 1
  slug: webex-mediahealthmonitoringresultsfornode
- name: MediaHealthMonitoringResultsforOrganization
  property_count: 1
  slug: webex-mediahealthmonitoringresultsfororganization
- name: MediaHealthMonitoringsecondnode
  property_count: 3
  slug: webex-mediahealthmonitoringsecondnode
- name: MediaHealthMonitoringTestResultsFailure
  property_count: 3
  slug: webex-mediahealthmonitoringtestresultsfailure
- name: MediaHealthMonitoringTestResultsSuccess
  property_count: 3
  slug: webex-mediahealthmonitoringtestresultssuccess
- name: MediaResourceRequest
  property_count: 1
  slug: webex-mediaresourcerequest
- name: MediaSessionQuality
  property_count: 31
  slug: webex-mediasessionquality
- name: MediaSignallingtestResultFailure
  property_count: 3
  slug: webex-mediasignallingtestresultfailure
- name: MediaSignallingtestResultSuccess
  property_count: 2
  slug: webex-mediasignallingtestresultsuccess
- name: mediaType
  property_count: 0
  slug: webex-mediatype
- name: MeetingAttendeeReportObject
  property_count: 21
  slug: webex-meetingattendeereportobject
- name: MeetingObjectForAdminListMeeting
  property_count: 61
  slug: webex-meetingobjectforadminlistmeeting
- name: MeetingObjectForListMeeting
  property_count: 71
  slug: webex-meetingobjectforlistmeeting
- name: MeetingPreferenceObject
  property_count: 5
  slug: webex-meetingpreferenceobject
- name: MeetingQualitiesResponse
  property_count: 1
  slug: webex-meetingqualitiesresponse
- name: MeetingRecordingArchiveChat
  property_count: 5
  slug: webex-meetingrecordingarchivechat
- name: MeetingRecordingArchiveParticipant
  property_count: 5
  slug: webex-meetingrecordingarchiveparticipant
- name: MeetingRecordingArchivePoll
  property_count: 4
  slug: webex-meetingrecordingarchivepoll
- name: MeetingRecordingArchivePollAnswerSummary
  property_count: 4
  slug: webex-meetingrecordingarchivepollanswersummary
- name: MeetingRecordingArchivePollQuestion
  property_count: 4
  slug: webex-meetingrecordingarchivepollquestion
- name: MeetingRecordingArchivePollRespondent
  property_count: 4
  slug: webex-meetingrecordingarchivepollrespondent
- name: MeetingRecordingArchiveQA
  property_count: 7
  slug: webex-meetingrecordingarchiveqa
- name: MeetingRecordingArchiveQAAnswer
  property_count: 6
  slug: webex-meetingrecordingarchiveqaanswer
- name: MeetingRecordingArchiveSystemInfo
  property_count: 2
  slug: webex-meetingrecordingarchivesysteminfo
- name: MeetingRecordingArchiveUser
  property_count: 3
  slug: webex-meetingrecordingarchiveuser
- name: MeetingSeriesObject
  property_count: 59
  slug: webex-meetingseriesobject
- name: MeetingSeriesObjectWithAdhoc
  property_count: 67
  slug: webex-meetingseriesobjectwithadhoc
- name: MeetingSessionTypeObject
  property_count: 4
  slug: webex-meetingsessiontypeobject
- name: MeetingTrackingCodesObject
  property_count: 7
  slug: webex-meetingtrackingcodesobject
- name: MeetingUsageReportObject
  property_count: 24
  slug: webex-meetingusagereportobject
- name: MeetingUsageReportTrackingCodeObject
  property_count: 2
  slug: webex-meetingusagereporttrackingcodeobject
- name: Member
  property_count: 3
  slug: webex-member
- name: MemberObject
  property_count: 21
  slug: webex-memberobject
- name: MemberResponse
  property_count: 1
  slug: webex-memberresponse
- name: Members
  property_count: 5
  slug: webex-members
- name: Membership
  property_count: 11
  slug: webex-membership
- name: MembershipCollectionResponse
  property_count: 1
  slug: webex-membershipcollectionresponse
- name: MemberType
  property_count: 0
  slug: webex-membertype
- name: MergePersonRequestModel
  property_count: 8
  slug: webex-mergepersonrequestmodel
- name: MergePersonsRequest
  property_count: 1
  slug: webex-mergepersonsrequest
- name: Message
  property_count: 14
  slug: webex-message
- name: MessageCollectionResponse
  property_count: 1
  slug: webex-messagecollectionresponse
- name: MetaDataPagedCSQ
  property_count: 7
  slug: webex-meta-data-paged-csq
- name: MetaDataWithPagingInfo
  property_count: 6
  slug: webex-meta-data-with-paging-info
- name: Meta
  property_count: 2
  slug: webex-meta
- name: MetaDataPagedCSQ
  property_count: 7
  slug: webex-metadatapagedcsq
- name: MetaDataPagedInfo
  property_count: 6
  slug: webex-metadatapagedinfo
- name: MetaDataPagedUser
  property_count: 9
  slug: webex-metadatapageduser
- name: MetaDataReferencesPagingInfo
  property_count: 8
  slug: webex-metadatareferencespaginginfo
- name: MetaDataWithPagingInfo
  property_count: 6
  slug: webex-metadatawithpaginginfo
- name: MetaObject
  property_count: 6
  slug: webex-metaobject
- name: MetaResourceVersionInfo
  property_count: 2
  slug: webex-metaresourceversioninfo
- name: MetaSubInfo
  property_count: 1
  slug: webex-metasubinfo
- name: MHMTestResult1
  property_count: 3
  slug: webex-mhmtestresult1
- name: MHMTestResult2
  property_count: 3
  slug: webex-mhmtestresult2
- name: MHMTestResult3
  property_count: 2
  slug: webex-mhmtestresult3
- name: MHMTestResults
  property_count: 3
  slug: webex-mhmtestresults
- name: MidCallSummary
  property_count: 3
  slug: webex-midcallsummary
- name: ModeManagementFeatureResponse
  property_count: 9
  slug: webex-modemanagementfeatureresponse
- name: ModeManagementFeaturesResponse
  property_count: 1
  slug: webex-modemanagementfeaturesresponse
- name: ModeManagementFeatureTypeObject
  property_count: 0
  slug: webex-modemanagementfeaturetypeobject
- name: ModesGet
  property_count: 6
  slug: webex-modesget
- name: ModesPatch
  property_count: 3
  slug: webex-modespatch
- name: ModifyAutoAttendantObject
  property_count: 16
  slug: webex-modify-auto-attendant-object
- name: ModifyCallParkObject
  property_count: 5
  slug: webex-modify-call-park-object
- name: ModifyCallPickupObject
  property_count: 4
  slug: webex-modify-call-pickup-object
- name: ModifyCallQueueObject
  property_count: 20
  slug: webex-modify-call-queue-object
- name: ModifyCustomerMSTeamsSettingsObject
  property_count: 2
  slug: webex-modify-customer-msteams-settings-object
- name: ModifyForwardingRuleObject
  property_count: 7
  slug: webex-modify-forwarding-rule-object
- name: ModifyHuntGroupObject
  property_count: 15
  slug: webex-modify-hunt-group-object
- name: ModifyLocationCallRecordingAnnouncementObject
  property_count: 7
  slug: webex-modify-location-call-recording-announcement-object
- name: ModifyOrgCallRecordingAnnouncementObject
  property_count: 6
  slug: webex-modify-org-call-recording-announcement-object
- name: ModifyScreenPopConfigurationPayload
  property_count: 4
  slug: webex-modify-screen-pop-configuration-payload
- name: ModifyAgentsForCallQueueObject
  property_count: 1
  slug: webex-modifyagentsforcallqueueobject
- name: ModifyAutoAttendantCallForwardSelectiveRuleObject
  property_count: 7
  slug: webex-modifyautoattendantcallforwardselectiveruleobject
- name: ModifyAutoAttendantCallForwardSettingsObject
  property_count: 1
  slug: webex-modifyautoattendantcallforwardsettingsobject
- name: ModifyAutoAttendantObject
  property_count: 16
  slug: webex-modifyautoattendantobject
- name: ModifyCallExtensionParkObject
  property_count: 2
  slug: webex-modifycallextensionparkobject
- name: ModifyCallForwardAlwaysSettingObject
  property_count: 4
  slug: webex-modifycallforwardalwayssettingobject
- name: ModifyCallForwardingNoAnswer
  property_count: 5
  slug: webex-modifycallforwardingnoanswer
- name: ModifyCallForwardingObject
  property_count: 1
  slug: webex-modifycallforwardingobject
- name: ModifyCallForwardSelectiveSettingObject
  property_count: 4
  slug: webex-modifycallforwardselectivesettingobject
- name: ModifyCallingPermission
  property_count: 3
  slug: webex-modifycallingpermission
- name: ModifyCallParkObject
  property_count: 5
  slug: webex-modifycallparkobject
- name: ModifyCallParkSettingsObject
  property_count: 2
  slug: webex-modifycallparksettingsobject
- name: ModifyCallPickupObject
  property_count: 4
  slug: webex-modifycallpickupobject
- name: ModifyCallQueueCallPolicyObject
  property_count: 4
  slug: webex-modifycallqueuecallpolicyobject
- name: ModifyCallQueueForcedForwardObject
  property_count: 5
  slug: webex-modifycallqueueforcedforwardobject
- name: ModifyCallQueueHolidayObject
  property_count: 8
  slug: webex-modifycallqueueholidayobject
- name: ModifyCallQueueObject
  property_count: 19
  slug: webex-modifycallqueueobject
- name: ModifyCallQueueStrandedCallsObject
  property_count: 4
  slug: webex-modifycallqueuestrandedcallsobject
- name: ModifyCallRecordingSettingsObject
  property_count: 1
  slug: webex-modifycallrecordingsettingsobject
- name: ModifyCallRecordingTermsOfServiceObject
  property_count: 1
  slug: webex-modifycallrecordingtermsofserviceobject
- name: ModifyCallWaiting
  property_count: 1
  slug: webex-modifycallwaiting
- name: ModifyComplianceAnnouncementObject
  property_count: 5
  slug: webex-modifycomplianceannouncementobject
- name: ModifyCustomerMSTeamsSettingsObject
  property_count: 2
  slug: webex-modifycustomermsteamssettingsobject
- name: ModifyEndpointObject
  property_count: 1
  slug: webex-modifyendpointobject
- name: ModifyForwardingRuleObject
  property_count: 7
  slug: webex-modifyforwardingruleobject
- name: ModifyHuntGroupObject
  property_count: 15
  slug: webex-modifyhuntgroupobject
- name: ModifyOrgComplianceAnnouncementObject
  property_count: 4
  slug: webex-modifyorgcomplianceannouncementobject
- name: ModifyPersonPlaceVirtualLineCallQueueObject
  property_count: 4
  slug: webex-modifypersonplacevirtuallinecallqueueobject
- name: ModifyPlaceCallerIdGet
  property_count: 10
  slug: webex-modifyplacecalleridget
- name: ModifyPlaceCallForwardSettings
  property_count: 2
  slug: webex-modifyplacecallforwardsettings
- name: ModifyScheduleEventListObject
  property_count: 8
  slug: webex-modifyscheduleeventlistobject
- name: ModifyScheduleEventObject
  property_count: 7
  slug: webex-modifyscheduleeventobject
- name: ModifyScheduleObject
  property_count: 2
  slug: webex-modifyscheduleobject
- name: ModifyScreenPopConfigurationPayload
  property_count: 4
  slug: webex-modifyscreenpopconfigurationpayload
- name: ModifyUserMSTeamsSettingsObject
  property_count: 2
  slug: webex-modifyusermsteamssettingsobject
- name: ModifyVirtualLineObject
  property_count: 10
  slug: webex-modifyvirtuallineobject
- name: ModifyVoicemailPasscode
  property_count: 1
  slug: webex-modifyvoicemailpasscode
- name: MonitoredElementCallParkExtension
  property_count: 7
  slug: webex-monitoredelementcallparkextension
- name: MonitoredElementItem
  property_count: 2
  slug: webex-monitoredelementitem
- name: MonitoredElementUser
  property_count: 9
  slug: webex-monitoredelementuser
- name: MonitoredMemberObject
  property_count: 7
  slug: webex-monitoredmemberobject
- name: MonitoredNumberObject
  property_count: 5
  slug: webex-monitorednumberobject
- name: MonitoredPersonObject
  property_count: 7
  slug: webex-monitoredpersonobject
- name: MonitoringSettings
  property_count: 2
  slug: webex-monitoringsettings
- name: MonitoringSettingsGetResponseObject
  property_count: 2
  slug: webex-monitoringsettingsgetresponseobject
- name: MonitoringSettingsPut
  property_count: 2
  slug: webex-monitoringsettingsput
- name: MonthObject
  property_count: 0
  slug: webex-monthobject
- name: MoveNumberValidationError
  property_count: 2
  slug: webex-movenumbervalidationerror
- name: MoveUsersErrorResponse
  property_count: 1
  slug: webex-moveuserserrorresponse
- name: MoveUsersStartJobObject
  property_count: 1
  slug: webex-moveusersstartjobobject
- name: MoveUsersStartJobResponse
  property_count: 1
  slug: webex-moveusersstartjobresponse
- name: MoveUsersValidationResponse
  property_count: 1
  slug: webex-moveusersvalidationresponse
- name: MppAudioCodecPriorityObject
  property_count: 4
  slug: webex-mppaudiocodecpriorityobject
- name: MppAudioCodecPriorityObjectDevice
  property_count: 4
  slug: webex-mppaudiocodecpriorityobjectdevice
- name: mppObject
  property_count: 47
  slug: webex-mppobject
- name: mppObjectDevice
  property_count: 48
  slug: webex-mppobjectdevice
- name: MppVlanObject
  property_count: 3
  slug: webex-mppvlanobject
- name: MppVlanObjectDevice
  property_count: 3
  slug: webex-mppvlanobjectdevice
- name: MulticastObject
  property_count: 3
  slug: webex-multicastobject
- name: MultimediaProfileChannelDTO
  property_count: 9
  slug: webex-multimediaprofilechanneldto
- name: MultimediaProfileDTO
  property_count: 16
  slug: webex-multimediaprofiledto
- name: MultimediaProfileExportDTO
  property_count: 13
  slug: webex-multimediaprofileexportdto
- name: MultipleInteractionsRecording
  property_count: 3
  slug: webex-multipleinteractionsrecording
- name: multiTenantHDSOrgDetailsResponse
  property_count: 2
  slug: webex-multitenanthdsorgdetailsresponse
- name: NameObject
  property_count: 5
  slug: webex-nameobject
- name: NestedRuleDocument
  property_count: 0
  slug: webex-nestedruledocument
- name: NetworkConnectivityType
  property_count: 0
  slug: webex-networkconnectivitytype
- name: networkTestResults
  property_count: 2
  slug: webex-networktestresults
- name: networkTestResultsForCluster
  property_count: 1
  slug: webex-networktestresultsforcluster
- name: networkTestResultsForNode
  property_count: 4
  slug: webex-networktestresultsfornode
- name: networkTestsResultsResponse
  property_count: 2
  slug: webex-networktestsresultsresponse
- name: NodeAvailability
  property_count: 5
  slug: webex-nodeavailability
- name: NodeAvailabilityCollection
  property_count: 4
  slug: webex-nodeavailabilitycollection
- name: NodeAvailableTimeline
  property_count: 7
  slug: webex-nodeavailabletimeline
- name: nodeDetails
  property_count: 10
  slug: webex-nodedetails
- name: nodeDetailsCluster
  property_count: 3
  slug: webex-nodedetailscluster
- name: nodeDetailsItems
  property_count: 2
  slug: webex-nodedetailsitems
- name: nodeDetailsResponse
  property_count: 1
  slug: webex-nodedetailsresponse
- name: NodesAvailability
  property_count: 1
  slug: webex-nodesavailability
- name: NodesResult
  property_count: 3
  slug: webex-nodesresult
- name: NodeStatusList1
  property_count: 2
  slug: webex-nodestatuslist1
- name: NodeStatusList2
  property_count: 2
  slug: webex-nodestatuslist2
- name: NodeUnAvailableTimeline
  property_count: 7
  slug: webex-nodeunavailabletimeline
- name: NoiseCancellationObject
  property_count: 2
  slug: webex-noisecancellationobject
- name: NonBlockingDisableCallingLocation
  property_count: 1
  slug: webex-nonblockingdisablecallinglocation
- name: NormalOperationModeResponse
  property_count: 1
  slug: webex-normaloperationmoderesponse
- name: NotFoundError
  property_count: 3
  slug: webex-notfounderror
- name: NotificationRequest
  property_count: 4
  slug: webex-notificationrequest
- name: NotificationRequestObject
  property_count: 4
  slug: webex-notificationrequestobject
- name: NotificationResponse
  property_count: 2
  slug: webex-notificationresponse
- name: Number
  property_count: 4
  slug: webex-number
- name: NumberCount
  property_count: 8
  slug: webex-numbercount
- name: numberItem
  property_count: 2
  slug: webex-numberitem
- name: NumberListGetObject
  property_count: 2
  slug: webex-numberlistgetobject
- name: NumberObject
  property_count: 14
  slug: webex-numberobject
- name: NumberOwnerObject
  property_count: 5
  slug: webex-numberownerobject
- name: NumberOwnerType
  property_count: 0
  slug: webex-numberownertype
- name: Numbers
  property_count: 2
  slug: webex-numbers
- name: NumbersDelete
  property_count: 1
  slug: webex-numbersdelete
- name: NumbersPost
  property_count: 6
  slug: webex-numberspost
- name: NumbersRequest
  property_count: 2
  slug: webex-numbersrequest
- name: NumberState
  property_count: 0
  slug: webex-numberstate
- name: NumberStateOptions
  property_count: 0
  slug: webex-numberstateoptions
- name: NumberStatus
  property_count: 0
  slug: webex-numberstatus
- name: NumberTypeOptions
  property_count: 0
  slug: webex-numbertypeoptions
- name: NumberUsageTypeOptions
  property_count: 0
  slug: webex-numberusagetypeoptions
- name: OnboardingMethodObject
  property_count: 0
  slug: webex-onboardingmethodobject
- name: OperatingModeGetObject
  property_count: 9
  slug: webex-operating-mode-get-object
- name: OperatingModeHolidayGetObject
  property_count: 8
  slug: webex-operating-mode-holiday-get-object
- name: OperatingModeHolidayPatchObject
  property_count: 7
  slug: webex-operating-mode-holiday-patch-object
- name: OperatingModeHolidayPostRequestObject
  property_count: 7
  slug: webex-operating-mode-holiday-post-request-object
- name: OperatingModeListGetObject
  property_count: 6
  slug: webex-operating-mode-list-get-object
- name: OperatingModePostObject
  property_count: 8
  slug: webex-operating-mode-post-object
- name: OperatingModeCallForwardAvailableNumberListGetObject
  property_count: 1
  slug: webex-operatingmodecallforwardavailablenumberlistgetobject
- name: OperatingModeCallForwardAvailableNumberObject
  property_count: 8
  slug: webex-operatingmodecallforwardavailablenumberobject
- name: OperatingModeCallForwarding
  property_count: 3
  slug: webex-operatingmodecallforwarding
- name: OperatingModeDayScheduleObject
  property_count: 4
  slug: webex-operatingmodedayscheduleobject
- name: OperatingModeDifferentHoursDailyScheduleObject
  property_count: 7
  slug: webex-operatingmodedifferenthoursdailyscheduleobject
- name: OperatingModeGetObject
  property_count: 9
  slug: webex-operatingmodegetobject
- name: OperatingModeHolidayGetObject
  property_count: 8
  slug: webex-operatingmodeholidaygetobject
- name: OperatingModeHolidayObject
  property_count: 7
  slug: webex-operatingmodeholidayobject
- name: OperatingModeHolidayPatchObject
  property_count: 7
  slug: webex-operatingmodeholidaypatchobject
- name: OperatingModeHolidayPostRequestObject
  property_count: 7
  slug: webex-operatingmodeholidaypostrequestobject
- name: OperatingModeListGetObject
  property_count: 6
  slug: webex-operatingmodelistgetobject
- name: OperatingModePatchObject
  property_count: 5
  slug: webex-operatingmodepatchobject
- name: OperatingModePostObject
  property_count: 8
  slug: webex-operatingmodepostobject
- name: OperatingModeRecurrenceObject
  property_count: 2
  slug: webex-operatingmoderecurrenceobject
- name: OperatingModeResponse
  property_count: 9
  slug: webex-operatingmoderesponse
- name: OperatingModeSameHoursDailyScheduleObject
  property_count: 2
  slug: webex-operatingmodesamehoursdailyscheduleobject
- name: OperatingModeScheduleTypeObject
  property_count: 0
  slug: webex-operatingmodescheduletypeobject
- name: OperationError
  property_count: 1
  slug: webex-operationerror
- name: Option
  property_count: 3
  slug: webex-option
- name: OptionsForCreateOrUpdateTrackingCodeObject
  property_count: 2
  slug: webex-optionsforcreateorupdatetrackingcodeobject
- name: OptionsForTrackingCodeObject
  property_count: 2
  slug: webex-optionsfortrackingcodeobject
- name: Organization
  property_count: 3
  slug: webex-organization
- name: OrganizationStatusGetObject
  property_count: 2
  slug: webex-organization-status-get-object
- name: OrganizationCollectionResponse
  property_count: 1
  slug: webex-organizationcollectionresponse
- name: OrganizationResponse
  property_count: 2
  slug: webex-organizationresponse
- name: OrganizationResponseModel
  property_count: 10
  slug: webex-organizationresponsemodel
- name: OrganizationsSpaceClassificationCollectionResponse
  property_count: 1
  slug: webex-organizations-space-classification-collection-response
- name: OrganizationSettingsModel
  property_count: 2
  slug: webex-organizationsettingsmodel
- name: OrganizationsSpaceClassificationCollectionResponse
  property_count: 1
  slug: webex-organizationsspaceclassificationcollectionresponse
- name: OrganizationStatusGetObject
  property_count: 2
  slug: webex-organizationstatusgetobject
- name: OrgCallNotificationObject
  property_count: 3
  slug: webex-orgcallnotificationobject
- name: orgDetailsItems
  property_count: 5
  slug: webex-orgdetailsitems
- name: orgDetailsResponse
  property_count: 1
  slug: webex-orgdetailsresponse
- name: OrgLocLevelObject
  property_count: 0
  slug: webex-orgloclevelobject
- name: orgPrefixObject
  property_count: 0
  slug: webex-orgprefixobject
- name: OrgStatusEnum
  property_count: 0
  slug: webex-orgstatusenum
- name: Origin
  property_count: 2
  slug: webex-origin
- name: OriginatorType
  property_count: 0
  slug: webex-originatortype
- name: OutAgentStatistics
  property_count: 6
  slug: webex-outagentstatistics
- name: OutdialANIBulkExportDTO
  property_count: 3
  slug: webex-outdialanibulkexportdto
- name: OutdialANIDTO
  property_count: 8
  slug: webex-outdialanidto
- name: OutdialANIDTOList
  property_count: 7
  slug: webex-outdialanidtolist
- name: OutdialANIEntryDetailsDTO
  property_count: 2
  slug: webex-outdialanientrydetailsdto
- name: OutdialANIEntryDTO
  property_count: 8
  slug: webex-outdialanientrydto
- name: OutgoingCallingPermissionsSettingGet
  property_count: 3
  slug: webex-outgoingcallingpermissionssettingget
- name: OutgoingCallingPermissionsSettingPut
  property_count: 3
  slug: webex-outgoingcallingpermissionssettingput
- name: OutgoingCallingPlanPermissionsByDigitPattern
  property_count: 7
  slug: webex-outgoingcallingplanpermissionsbydigitpattern
- name: OutgoingCallingPlanPermissionsByType
  property_count: 6
  slug: webex-outgoingcallingplanpermissionsbytype
- name: OutQueueStatistics
  property_count: 13
  slug: webex-outqueuestatistics
- name: OverflowDetails1
  property_count: 3
  slug: webex-overflowdetails1
- name: OverflowDetails2
  property_count: 3
  slug: webex-overflowdetails2
- name: OverflowDetails3
  property_count: 3
  slug: webex-overflowdetails3
- name: OverflowtoCloud
  property_count: 1
  slug: webex-overflowtocloud
- name: OverflowtoCloudCollection
  property_count: 5
  slug: webex-overflowtocloudcollection
- name: OverrideDTO
  property_count: 6
  slug: webex-overridedto
- name: OverridesDTO
  property_count: 11
  slug: webex-overridesdto
- name: OverridesDTOList
  property_count: 10
  slug: webex-overridesdtolist
- name: OwnerObject
  property_count: 3
  slug: webex-ownerobject
- name: Package
  property_count: 5
  slug: webex-package
- name: PaginatedResult
  property_count: 1
  slug: webex-paginatedresult
- name: PaginationLinks
  property_count: 5
  slug: webex-paginationlinks
- name: PagingGroupPrimaryAvailableNumberListGetObject
  property_count: 1
  slug: webex-paging-group-primary-available-number-list-get-object
- name: PagingGroupPrimaryAvailableNumberListGetObject
  property_count: 1
  slug: webex-paginggroupprimaryavailablenumberlistgetobject
- name: PagingGroupPrimaryAvailableNumberObject
  property_count: 6
  slug: webex-paginggroupprimaryavailablenumberobject
- name: Participant
  property_count: 21
  slug: webex-participant
- name: ParticipantID
  property_count: 1
  slug: webex-participantid
- name: PartneradminsfororgResponse
  property_count: 1
  slug: webex-partneradminsfororgresponse
- name: PartnerAdminUser
  property_count: 6
  slug: webex-partneradminuser
- name: PartyInformation
  property_count: 6
  slug: webex-party-information
- name: PartyInformation
  property_count: 6
  slug: webex-partyinformation
- name: PasscodeLength
  property_count: 2
  slug: webex-passcodelength
- name: PasswordGenerate
  property_count: 0
  slug: webex-passwordgenerate
- name: PasswordPolicyObject
  property_count: 9
  slug: webex-passwordpolicyobject
- name: PasswordPolicyResponse
  property_count: 8
  slug: webex-passwordpolicyresponse
- name: PatchCallingBehaviorObject
  property_count: 2
  slug: webex-patchcallingbehaviorobject
- name: PatchCallQueueNightServiceObject
  property_count: 12
  slug: webex-patchcallqueuenightserviceobject
- name: PatchDocument
  property_count: 3
  slug: webex-patchdocument
- name: PatchGroup
  property_count: 2
  slug: webex-patchgroup
- name: PatchGroupMeetingObject
  property_count: 37
  slug: webex-patchgroupmeetingobject
- name: PatchManagedBy
  property_count: 0
  slug: webex-patchmanagedby
- name: PatchMeetingObject
  property_count: 38
  slug: webex-patchmeetingobject
- name: PatchMember
  property_count: 0
  slug: webex-patchmember
- name: PatchMemberWithOperation
  property_count: 2
  slug: webex-patchmemberwithoperation
- name: PatchRequest
  property_count: 0
  slug: webex-patchrequest
- name: PatchTaskRequest
  property_count: 1
  slug: webex-patchtaskrequest
- name: PatchUser
  property_count: 2
  slug: webex-patchuser
- name: PatchUserLicenses
  property_count: 5
  slug: webex-patchuserlicenses
- name: PauseResumeNotifyMethodType
  property_count: 0
  slug: webex-pauseresumenotifymethodtype
- name: PbxUser
  property_count: 9
  slug: webex-pbxuser
- name: PChargeInfoSupportPolicyType
  property_count: 0
  slug: webex-pchargeinfosupportpolicytype
- name: PeopleOrPlaceOrVirtualLineType
  property_count: 0
  slug: webex-peopleorplaceorvirtuallinetype
- name: PerClusterConnectivityResult1
  property_count: 3
  slug: webex-perclusterconnectivityresult1
- name: PerClusterConnectivityResult2
  property_count: 3
  slug: webex-perclusterconnectivityresult2
- name: PerClusterConnectivityResult3
  property_count: 3
  slug: webex-perclusterconnectivityresult3
- name: PerclusterMediaHealthMonitoringclusters
  property_count: 1
  slug: webex-perclustermediahealthmonitoringclusters
- name: PerclusterMediaHealthMonitoringresult
  property_count: 3
  slug: webex-perclustermediahealthmonitoringresult
- name: PerNodeConnectivityResult1
  property_count: 3
  slug: webex-pernodeconnectivityresult1
- name: PerNodeConnectivityResult2
  property_count: 3
  slug: webex-pernodeconnectivityresult2
- name: PerNodeConnectivityResult3
  property_count: 3
  slug: webex-pernodeconnectivityresult3
- name: PernodeMediaHealthMonitoringclusters
  property_count: 1
  slug: webex-pernodemediahealthmonitoringclusters
- name: PernodeMediaHealthMonitoringresult
  property_count: 3
  slug: webex-pernodemediahealthmonitoringresult
- name: Person
  property_count: 29
  slug: webex-person
- name: PersonalAssistantSettings
  property_count: 7
  slug: webex-personal-assistant-settings
- name: PersonalAssistantSettingsUpdate
  property_count: 7
  slug: webex-personal-assistant-settings-update
- name: PersonalAssistantGet
  property_count: 7
  slug: webex-personalassistantget
- name: PersonalAssistantPatch
  property_count: 7
  slug: webex-personalassistantpatch
- name: PersonalAssistantSettings
  property_count: 7
  slug: webex-personalassistantsettings
- name: PersonalAssistantSettingsUpdate
  property_count: 7
  slug: webex-personalassistantsettingsupdate
- name: PersonalizedAIRoutingDTO
  property_count: 3
  slug: webex-personalizedairoutingdto
- name: PersonCallForwardAvailableNumberListGetObject
  property_count: 1
  slug: webex-personcallforwardavailablenumberlistgetobject
- name: PersonCallForwardAvailableNumberObject
  property_count: 8
  slug: webex-personcallforwardavailablenumberobject
- name: PersonCallInterceptAvailableNumberListGetObject
  property_count: 1
  slug: webex-personcallinterceptavailablenumberlistgetobject
- name: PersonCallInterceptAvailableNumberObject
  property_count: 8
  slug: webex-personcallinterceptavailablenumberobject
- name: PersonCollectionResponse
  property_count: 2
  slug: webex-personcollectionresponse
- name: PersonECBNAvailableNumberListGetObject
  property_count: 1
  slug: webex-personecbnavailablenumberlistgetobject
- name: PersonECBNAvailableNumberObject
  property_count: 7
  slug: webex-personecbnavailablenumberobject
- name: PersonFaxMessageAvailableNumberListGetObject
  property_count: 1
  slug: webex-personfaxmessageavailablenumberlistgetobject
- name: PersonFaxMessageAvailableNumberObject
  property_count: 5
  slug: webex-personfaxmessageavailablenumberobject
- name: PersonGetResponse
  property_count: 2
  slug: webex-persongetresponse
- name: PersonId
  property_count: 3
  slug: webex-personid
- name: PersonPrimaryAvailableNumberListGetObject
  property_count: 1
  slug: webex-personprimaryavailablenumberlistgetobject
- name: PersonPrimaryAvailableNumberObject
  property_count: 7
  slug: webex-personprimaryavailablenumberobject
- name: PersonResponse
  property_count: 2
  slug: webex-personresponse
- name: PersonResponseModel
  property_count: 8
  slug: webex-personresponsemodel
- name: PersonSecondaryAvailableNumberListGetObject
  property_count: 1
  slug: webex-personsecondaryavailablenumberlistgetobject
- name: PersonSecondaryAvailableNumberObject
  property_count: 5
  slug: webex-personsecondaryavailablenumberobject
- name: PhoneLanguage
  property_count: 0
  slug: webex-phonelanguage
- name: PhoneNumber
  property_count: 5
  slug: webex-phonenumber
- name: PhoneNumberObject
  property_count: 4
  slug: webex-phonenumberobject
- name: PhotoObject
  property_count: 4
  slug: webex-photoobject
- name: PlaceCallerIdGet
  property_count: 14
  slug: webex-placecalleridget
- name: PlaceCallForwardingGet
  property_count: 2
  slug: webex-placecallforwardingget
- name: placeDeviceList
  property_count: 3
  slug: webex-placedevicelist
- name: placeDevices
  property_count: 10
  slug: webex-placedevices
- name: PlaceDoNotDisturbGet
  property_count: 2
  slug: webex-placedonotdisturbget
- name: PlaceDoNotDisturbPatch
  property_count: 2
  slug: webex-placedonotdisturbpatch
- name: PlaceGetNumbersResponse
  property_count: 2
  slug: webex-placegetnumbersresponse
- name: PlacePriorityAlertCriteriaGet
  property_count: 9
  slug: webex-placepriorityalertcriteriaget
- name: PlacePriorityAlertCriteriaPatch
  property_count: 8
  slug: webex-placepriorityalertcriteriapatch
- name: PlacePriorityAlertCriteriaPost
  property_count: 8
  slug: webex-placepriorityalertcriteriapost
- name: PlaceScheduleLevel
  property_count: 0
  slug: webex-placeschedulelevel
- name: PlaceSelectiveAcceptCallCriteriaGet
  property_count: 9
  slug: webex-placeselectiveacceptcallcriteriaget
- name: PlaceSelectiveAcceptCallCriteriaPatch
  property_count: 8
  slug: webex-placeselectiveacceptcallcriteriapatch
- name: PlaceSelectiveAcceptCallCriteriaPost
  property_count: 8
  slug: webex-placeselectiveacceptcallcriteriapost
- name: PlaceSelectiveForwardCallCriteriaGet
  property_count: 11
  slug: webex-placeselectiveforwardcallcriteriaget
- name: PlaceSelectiveForwardCallCriteriaPatch
  property_count: 10
  slug: webex-placeselectiveforwardcallcriteriapatch
- name: PlaceSelectiveForwardCallCriteriaPost
  property_count: 10
  slug: webex-placeselectiveforwardcallcriteriapost
- name: PlaceSelectiveRejectCallCriteriaGet
  property_count: 9
  slug: webex-placeselectiverejectcallcriteriaget
- name: PlaceSelectiveRejectCallCriteriaPatch
  property_count: 8
  slug: webex-placeselectiverejectcallcriteriapatch
- name: PlaceSelectiveRejectCallCriteriaPost
  property_count: 8
  slug: webex-placeselectiverejectcallcriteriapost
- name: PlaceSimultaneousRingCriteriaGet
  property_count: 9
  slug: webex-placesimultaneousringcriteriaget
- name: PlaceSimultaneousRingCriteriaPatch
  property_count: 8
  slug: webex-placesimultaneousringcriteriapatch
- name: PlaceSimultaneousRingCriteriaPost
  property_count: 8
  slug: webex-placesimultaneousringcriteriapost
- name: PlaylistObject
  property_count: 2
  slug: webex-playlist-object
- name: PlaylistUsage
  property_count: 2
  slug: webex-playlist-usage
- name: PlaylistAssignedLocationResponse
  property_count: 2
  slug: webex-playlistassignedlocationresponse
- name: PlaylistObject
  property_count: 2
  slug: webex-playlistobject
- name: PlaylistUsage
  property_count: 2
  slug: webex-playlistusage
- name: PMRIDObject
  property_count: 4
  slug: webex-pmridobject
- name: PMRIDResponseObject
  property_count: 3
  slug: webex-pmridresponseobject
- name: PMRObject
  property_count: 14
  slug: webex-pmrobject
- name: PoeMode
  property_count: 0
  slug: webex-poemode
- name: Policy
  property_count: 8
  slug: webex-policy
- name: PolicyCollectionResponse
  property_count: 1
  slug: webex-policycollectionresponse
- name: Poll
  property_count: 9
  slug: webex-poll
- name: PollCollectionResponse
  property_count: 1
  slug: webex-pollcollectionresponse
- name: PollResult
  property_count: 11
  slug: webex-pollresult
- name: PollResultCollectionResponse
  property_count: 1
  slug: webex-pollresultcollectionresponse
- name: PostAnnouncementPlaylistObject
  property_count: 2
  slug: webex-post-announcement-playlist-object
- name: PostApplyLineKeyTemplateRequest
  property_count: 7
  slug: webex-post-apply-line-key-template-request
- name: PostAutoAttendantCallForwardSelectiveRuleObject
  property_count: 7
  slug: webex-post-auto-attendant-call-forward-selective-rule-object
- name: PostAutoAttendantObject
  property_count: 16
  slug: webex-post-auto-attendant-object
- name: PostCallParkObject
  property_count: 5
  slug: webex-post-call-park-object
- name: PostCallPickupObject
  property_count: 4
  slug: webex-post-call-pickup-object
- name: PostClaimDomain
  property_count: 3
  slug: webex-post-claim-domain
- name: PostDomainVerification
  property_count: 3
  slug: webex-post-domain-verification
- name: PostDynamicDeviceSettingsJobResponse
  property_count: 14
  slug: webex-post-dynamic-device-settings-job-response
- name: PostDynamicSettingsUpdateStartJobRequest
  property_count: 2
  slug: webex-post-dynamic-settings-update-start-job-request
- name: PostPagingGroupObject
  property_count: 11
  slug: webex-post-paging-group-object
- name: PostSingleNumberReachObject
  property_count: 5
  slug: webex-post-single-number-reach-object
- name: PostAnnouncementPlaylistObject
  property_count: 2
  slug: webex-postannouncementplaylistobject
- name: PostApplyLineKeyTemplateRequest
  property_count: 7
  slug: webex-postapplylinekeytemplaterequest
- name: PostAutoAttendantCallForwardSelectiveRuleObject
  property_count: 7
  slug: webex-postautoattendantcallforwardselectiveruleobject
- name: PostAutoAttendantObject
  property_count: 16
  slug: webex-postautoattendantobject
- name: PostCallParkExtensionObject
  property_count: 2
  slug: webex-postcallparkextensionobject
- name: PostCallParkObject
  property_count: 5
  slug: webex-postcallparkobject
- name: PostCallPickupObject
  property_count: 4
  slug: webex-postcallpickupobject
- name: PostCallQueueCallPolicyObject
  property_count: 4
  slug: webex-postcallqueuecallpolicyobject
- name: PostCallQueueEssentialCallPolicyObject
  property_count: 4
  slug: webex-postcallqueueessentialcallpolicyobject
- name: PostCallSummary
  property_count: 7
  slug: webex-postcallsummary
- name: PostClaimDomain
  property_count: 3
  slug: webex-postclaimdomain
- name: PostCommonLocationObject
  property_count: 8
  slug: webex-postcommonlocationobject
- name: PostDECTServiceabilityPasswordResponse
  property_count: 1
  slug: webex-postdectserviceabilitypasswordresponse
- name: PostDomainUnverification
  property_count: 2
  slug: webex-postdomainunverification
- name: PostDomainVerification
  property_count: 3
  slug: webex-postdomainverification
- name: PostDomainVerificationToken
  property_count: 1
  slug: webex-postdomainverificationtoken
- name: PostDynamicDeviceSettingsJobResponse
  property_count: 14
  slug: webex-postdynamicdevicesettingsjobresponse
- name: PostDynamicSettingsUpdateStartJobRequest
  property_count: 2
  slug: webex-postdynamicsettingsupdatestartjobrequest
- name: PostGroup
  property_count: 5
  slug: webex-postgroup
- name: PostHoursMenuObject
  property_count: 5
  slug: webex-posthoursmenuobject
- name: PostHuntGroupCallPolicyObject
  property_count: 7
  slug: webex-posthuntgroupcallpolicyobject
- name: PostLineKeyTemplateRequest
  property_count: 4
  slug: webex-postlinekeytemplaterequest
- name: PostLocationAccessCodeObject
  property_count: 1
  slug: webex-postlocationaccesscodeobject
- name: PostLocationAnnouncementLanguageObject
  property_count: 3
  slug: webex-postlocationannouncementlanguageobject
- name: PostLocationCallingRequest
  property_count: 6
  slug: webex-postlocationcallingrequest
- name: PostLocationVoicemailGroupObject
  property_count: 14
  slug: webex-postlocationvoicemailgroupobject
- name: PostMember
  property_count: 1
  slug: webex-postmember
- name: PostNumberForSingleReachNumber
  property_count: 5
  slug: webex-postnumberforsinglereachnumber
- name: PostPagingGroupObject
  property_count: 11
  slug: webex-postpaginggroupobject
- name: PostPersonPlaceVirtualLineCallQueueObject
  property_count: 3
  slug: webex-postpersonplacevirtuallinecallqueueobject
- name: PostPersonPlaceVirtualLineHuntGroupObject
  property_count: 2
  slug: webex-postpersonplacevirtuallinehuntgroupobject
- name: PostPersonPlaceVirtualLineSupervisorObject
  property_count: 1
  slug: webex-postpersonplacevirtuallinesupervisorobject
- name: PostResponse
  property_count: 1
  slug: webex-postresponse
- name: PostScheduleEventObject
  property_count: 7
  slug: webex-postscheduleeventobject
- name: PostScheduleObject
  property_count: 3
  slug: webex-postscheduleobject
- name: PostSingleNumberReachObject
  property_count: 5
  slug: webex-postsinglenumberreachobject
- name: PostUser
  property_count: 20
  slug: webex-postuser
- name: PostValidateExtension
  property_count: 1
  slug: webex-postvalidateextension
- name: PostValidateExtensionResponse
  property_count: 2
  slug: webex-postvalidateextensionresponse
- name: PostValidateExternalPhoneNumberObject
  property_count: 1
  slug: webex-postvalidateexternalphonenumberobject
- name: PostVirtualExtensionObject
  property_count: 6
  slug: webex-postvirtualextensionobject
- name: PostVirtualExtensionRangeObject
  property_count: 4
  slug: webex-postvirtualextensionrangeobject
- name: PostVirtualLineObject
  property_count: 9
  slug: webex-postvirtuallineobject
- name: PredictedWaitTimeDTO
  property_count: 2
  slug: webex-predictedwaittimedto
- name: preferredAnswerEndpoint
  property_count: 3
  slug: webex-preferredanswerendpoint
- name: preferredAnswerEndpointInformation
  property_count: 1
  slug: webex-preferredanswerendpointinformation
- name: PreMeetingBreakoutSessionObject
  property_count: 3
  slug: webex-premeetingbreakoutsessionobject
- name: PreMeetingBreakoutSessionsObject
  property_count: 1
  slug: webex-premeetingbreakoutsessionsobject
- name: PreMeetingBreakoutSessionWithoutIdObject
  property_count: 2
  slug: webex-premeetingbreakoutsessionwithoutidobject
- name: PremiseRouteType
  property_count: 0
  slug: webex-premiseroutetype
- name: PrePostMeetingBreakoutSessionObject
  property_count: 5
  slug: webex-prepostmeetingbreakoutsessionobject
- name: PrePostMeetingBreakoutSessionsObject
  property_count: 1
  slug: webex-prepostmeetingbreakoutsessionsobject
- name: PriorityAlertCriteriaGet
  property_count: 9
  slug: webex-priority-alert-criteria-get
- name: PriorityAlertCriteriaPatch
  property_count: 8
  slug: webex-priority-alert-criteria-patch
- name: PriorityAlertCriteria
  property_count: 4
  slug: webex-priorityalertcriteria
- name: PriorityAlertCriteriaGet
  property_count: 9
  slug: webex-priorityalertcriteriaget
- name: PriorityAlertCriteriaPatch
  property_count: 8
  slug: webex-priorityalertcriteriapatch
- name: PriorityAlertGet
  property_count: 2
  slug: webex-priorityalertget
- name: PriorityAlertGetCriteriaObject
  property_count: 4
  slug: webex-priorityalertgetcriteriaobject
- name: PriorityAlertPatch
  property_count: 1
  slug: webex-priorityalertpatch
- name: PrivacyGet
  property_count: 5
  slug: webex-privacyget
- name: PrivacyPatch
  property_count: 5
  slug: webex-privacypatch
- name: ProcRes
  property_count: 2
  slug: webex-procres
- name: ProfileGetResponse
  property_count: 2
  slug: webex-profilegetresponse
- name: ProfileResponse
  property_count: 2
  slug: webex-profileresponse
- name: ProfileViewAttributeRequestModel
  property_count: 12
  slug: webex-profileviewattributerequestmodel
- name: ProfileViewAttributeResponseModel
  property_count: 12
  slug: webex-profileviewattributeresponsemodel
- name: ProfileViewSystemMetadata
  property_count: 1
  slug: webex-profileviewsystemmetadata
- name: ProgrammableLineKeys
  property_count: 5
  slug: webex-programmablelinekeys
- name: ProgressiveProfileViewAttributes
  property_count: 4
  slug: webex-progressiveprofileviewattributes
- name: ProgressiveProfileViewMetaDataModel
  property_count: 4
  slug: webex-progressiveprofileviewmetadatamodel
- name: ProgressiveProfileViewModel
  property_count: 8
  slug: webex-progressiveprofileviewmodel
- name: ProgressiveProfileViewStreamModel
  property_count: 2
  slug: webex-progressiveprofileviewstreammodel
- name: ProposedWrapUpCode
  property_count: 1
  slug: webex-proposedwrapupcode
- name: PskObject
  property_count: 16
  slug: webex-pskobject
- name: PstnNumber
  property_count: 6
  slug: webex-pstnnumber
- name: PSTNServiceType
  property_count: 0
  slug: webex-pstnservicetype
- name: PSTNType
  property_count: 0
  slug: webex-pstntype
- name: PublishParameters
  property_count: 2
  slug: webex-publishparameters
- name: PushToTalkAccessType
  property_count: 0
  slug: webex-pushtotalkaccesstype
- name: PushToTalkConnectionType
  property_count: 0
  slug: webex-pushtotalkconnectiontype
- name: PushToTalkInfo
  property_count: 4
  slug: webex-pushtotalkinfo
- name: PushToTalkNumberObject
  property_count: 5
  slug: webex-pushtotalknumberobject
- name: PushToTalkPut
  property_count: 4
  slug: webex-pushtotalkput
- name: PutAnnouncementPlaylistObject
  property_count: 2
  slug: webex-put-announcement-playlist-object
- name: PutVoicemailRulesObject
  property_count: 5
  slug: webex-put-voicemail-rules-object
- name: PutVoicemailSettingsObject
  property_count: 4
  slug: webex-put-voicemail-settings-object
- name: PutAccessCodeLocationObject
  property_count: 1
  slug: webex-putaccesscodelocationobject
- name: PutAgentCallCallerId
  property_count: 1
  slug: webex-putagentcallcallerid
- name: PutAnnouncementPlaylistObject
  property_count: 2
  slug: webex-putannouncementplaylistobject
- name: PutAutoTransferNumberObject
  property_count: 3
  slug: webex-putautotransfernumberobject
- name: PutCommonLocationObject
  property_count: 4
  slug: webex-putcommonlocationobject
- name: PutDeviceSettingsRequest
  property_count: 2
  slug: webex-putdevicesettingsrequest
- name: PutECBNObject
  property_count: 2
  slug: webex-putecbnobject
- name: PutEvent
  property_count: 8
  slug: webex-putevent
- name: PutGroup
  property_count: 5
  slug: webex-putgroup
- name: PutLineKeyTemplateRequest
  property_count: 2
  slug: webex-putlinekeytemplaterequest
- name: PutLocationCallBackNumberObject
  property_count: 3
  slug: webex-putlocationcallbacknumberobject
- name: PutLocationCallNotificationObject
  property_count: 2
  slug: webex-putlocationcallnotificationobject
- name: PutLocationInterceptObject
  property_count: 3
  slug: webex-putlocationinterceptobject
- name: PutLocationVoicemailGroupObject
  property_count: 17
  slug: webex-putlocationvoicemailgroupobject
- name: PutLocationVoicemailObject
  property_count: 1
  slug: webex-putlocationvoicemailobject
- name: PutMemberObject
  property_count: 10
  slug: webex-putmemberobject
- name: PutMembersRequest
  property_count: 1
  slug: webex-putmembersrequest
- name: PutMusicOnHoldObject
  property_count: 3
  slug: webex-putmusiconholdobject
- name: PutPersonDetailsObject
  property_count: 2
  slug: webex-putpersondetailsobject
- name: PutPersonECBNObject
  property_count: 4
  slug: webex-putpersonecbnobject
- name: PutPersonPlaceVirtualLineAgentObject
  property_count: 2
  slug: webex-putpersonplacevirtuallineagentobject
- name: PutPlaylistAssignedLocation
  property_count: 1
  slug: webex-putplaylistassignedlocation
- name: PutPrivateNetworkConnectObject
  property_count: 1
  slug: webex-putprivatenetworkconnectobject
- name: PutRecallHuntGroupObject
  property_count: 2
  slug: webex-putrecallhuntgroupobject
- name: PutSharedLineMemberItem
  property_count: 10
  slug: webex-putsharedlinememberitem
- name: PutSharedLineMemberList
  property_count: 1
  slug: webex-putsharedlinememberlist
- name: PutTelephonyLocationObject
  property_count: 9
  slug: webex-puttelephonylocationobject
- name: PutThirdPartyDevice
  property_count: 1
  slug: webex-putthirdpartydevice
- name: PutUser
  property_count: 19
  slug: webex-putuser
- name: PutVirtualExtensionRangeObject
  property_count: 4
  slug: webex-putvirtualextensionrangeobject
- name: PutVoicemailRulesObject
  property_count: 5
  slug: webex-putvoicemailrulesobject
- name: PutVoicemailSettingsObject
  property_count: 4
  slug: webex-putvoicemailsettingsobject
- name: PutVoicePortalObject
  property_count: 9
  slug: webex-putvoiceportalobject
- name: PutWorkspaceECBNObject
  property_count: 3
  slug: webex-putworkspaceecbnobject
- name: QAObject
  property_count: 8
  slug: webex-qaobject
- name: QueryParamsObject
  property_count: 3
  slug: webex-queryparamsobject
- name: queryRegistrants
  property_count: 4
  slug: webex-queryregistrants
- name: Question
  property_count: 5
  slug: webex-question
- name: QuestionAnswerObject
  property_count: 2
  slug: webex-questionanswerobject
- name: QuestionObject
  property_count: 8
  slug: webex-questionobject
- name: QuestionOptionObject
  property_count: 2
  slug: webex-questionoptionobject
- name: QuestionResult
  property_count: 6
  slug: webex-questionresult
- name: QuestionWithAnswersObject
  property_count: 4
  slug: webex-questionwithanswersobject
- name: QueueObject
  property_count: 6
  slug: webex-queue-object
- name: QueueAgentsDTO
  property_count: 2
  slug: webex-queueagentsdto
- name: QueueApiResponse
  property_count: 2
  slug: webex-queueapiresponse
- name: QueueObject
  property_count: 6
  slug: webex-queueobject
- name: QueueObjectWithDefaultEnabled
  property_count: 7
  slug: webex-queueobjectwithdefaultenabled
- name: QueuePersonalizedAIRoutingDTO
  property_count: 3
  slug: webex-queuepersonalizedairoutingdto
- name: QueueRankingBulkExportDTO
  property_count: 2
  slug: webex-queuerankingbulkexportdto
- name: QueueRankingDTO
  property_count: 7
  slug: webex-queuerankingdto
- name: QueuesCountDTO
  property_count: 3
  slug: webex-queuescountdto
- name: QueuesCountDTO_UserResponseWithUserProfile
  property_count: 3
  slug: webex-queuescountdto-userresponsewithuserprofile
- name: QueuesCountDTO_UserResponseWithUserProfileGranularAccess
  property_count: 3
  slug: webex-queuescountdto-userresponsewithuserprofilegranularaccess
- name: QueueSkillRequirementDTO
  property_count: 12
  slug: webex-queueskillrequirementdto
- name: QueueWrapUpReasonObject
  property_count: 4
  slug: webex-queuewrapupreasonobject
- name: ReachabilityTestResults
  property_count: 1
  slug: webex-reachabilitytestresults
- name: ReachabilityTestResultsCluster
  property_count: 1
  slug: webex-reachabilitytestresultscluster
- name: ReachabilityTestresultsdestinationcluster
  property_count: 2
  slug: webex-reachabilitytestresultsdestinationcluster
- name: ReachabilityTestresultsFailure
  property_count: 3
  slug: webex-reachabilitytestresultsfailure
- name: ReachabilityTestresultsfirstnode
  property_count: 3
  slug: webex-reachabilitytestresultsfirstnode
- name: ReachabilityTestresultsforcluster
  property_count: 4
  slug: webex-reachabilitytestresultsforcluster
- name: ReachabilityTestResultsforfirstcluster
  property_count: 3
  slug: webex-reachabilitytestresultsforfirstcluster
- name: ReachabilityTestresultsfornode
  property_count: 4
  slug: webex-reachabilitytestresultsfornode
- name: ReachabilityTestResultsforonecluster
  property_count: 3
  slug: webex-reachabilitytestresultsforonecluster
- name: ReachabilityTestResultsforoneclusteronenode
  property_count: 1
  slug: webex-reachabilitytestresultsforoneclusteronenode
- name: ReachabilityTestresultsfororganization
  property_count: 4
  slug: webex-reachabilitytestresultsfororganization
- name: ReachabilityTestResultsforsecondcluster
  property_count: 3
  slug: webex-reachabilitytestresultsforsecondcluster
- name: ReachabilityTestResultsforsinglecluster
  property_count: 1
  slug: webex-reachabilitytestresultsforsinglecluster
- name: ReachabilityTestResultsNode
  property_count: 1
  slug: webex-reachabilitytestresultsnode
- name: ReachabilityTestresultssecondnode
  property_count: 3
  slug: webex-reachabilitytestresultssecondnode
- name: ReachabilityTestResultsStunresults1
  property_count: 5
  slug: webex-reachabilitytestresultsstunresults1
- name: ReachabilityTestResultsStunresults2
  property_count: 5
  slug: webex-reachabilitytestresultsstunresults2
- name: ReachabilityTestresultsSuccess
  property_count: 3
  slug: webex-reachabilitytestresultssuccess
- name: RealtimeRequest
  property_count: 4
  slug: webex-realtimerequest
- name: RealtimeResponse
  property_count: 2
  slug: webex-realtimeresponse
- name: RealtimeTranscriptsDTO
  property_count: 3
  slug: webex-realtimetranscriptsdto
- name: ReassignRecordingObject
  property_count: 4
  slug: webex-reassign-recording-object
- name: ReassignAgentsRequestDTO
  property_count: 2
  slug: webex-reassignagentsrequestdto
- name: ReassignMeetingErrorDescriptionObject
  property_count: 1
  slug: webex-reassignmeetingerrordescriptionobject
- name: ReassignMeetingRequestObject
  property_count: 2
  slug: webex-reassignmeetingrequestobject
- name: ReassignMeetingResponseObject
  property_count: 4
  slug: webex-reassignmeetingresponseobject
- name: ReassignRecordingObject
  property_count: 4
  slug: webex-reassignrecordingobject
- name: RebuildPhonesJob
  property_count: 14
  slug: webex-rebuild-phones-job
- name: RebuildPhonesJob
  property_count: 14
  slug: webex-rebuildphonesjob
- name: RebuildPhonesList
  property_count: 1
  slug: webex-rebuildphoneslist
- name: RebuildPhonesPostRequest
  property_count: 1
  slug: webex-rebuildphonespostrequest
- name: RecallInformation
  property_count: 2
  slug: webex-recallinformation
- name: RecallTypeEnum
  property_count: 0
  slug: webex-recalltypeenum
- name: ReceptionInfo
  property_count: 2
  slug: webex-receptioninfo
- name: ReceptionPut
  property_count: 2
  slug: webex-receptionput
- name: Recipient
  property_count: 4
  slug: webex-recipient
- name: RecordingBodyParams
  property_count: 1
  slug: webex-recording-body-params
- name: RecordingObject
  property_count: 14
  slug: webex-recording-object
- name: RecordingObjectWithDirectDownloadLinks
  property_count: 15
  slug: webex-recording-object-with-direct-download-links
- name: RecordingAchriveSummaryObject
  property_count: 4
  slug: webex-recordingachrivesummaryobject
- name: RecordingArchiveReportObject
  property_count: 12
  slug: webex-recordingarchivereportobject
- name: RecordingAttributes
  property_count: 9
  slug: webex-recordingattributes
- name: RecordingBodyParams
  property_count: 1
  slug: webex-recordingbodyparams
- name: RecordingMetaData
  property_count: 2
  slug: webex-recordingmetadata
- name: RecordingModeType
  property_count: 0
  slug: webex-recordingmodetype
- name: RecordingMulti
  property_count: 3
  slug: webex-recordingmulti
- name: RecordingObject
  property_count: 18
  slug: webex-recordingobject
- name: RecordingObjectForAdminAndCO
  property_count: 18
  slug: webex-recordingobjectforadminandco
- name: RecordingObjectWithDirectDownloadLinks
  property_count: 19
  slug: webex-recordingobjectwithdirectdownloadlinks
- name: RecordingQuery
  property_count: 5
  slug: webex-recordingquery
- name: RecordingReportObject
  property_count: 7
  slug: webex-recordingreportobject
- name: RecordingReportSummaryObject
  property_count: 7
  slug: webex-recordingreportsummaryobject
- name: RecordingStateEnum
  property_count: 0
  slug: webex-recordingstateenum
- name: RecurrenceDTO
  property_count: 6
  slug: webex-recurrencedto
- name: RecurrenceObject
  property_count: 5
  slug: webex-recurrenceobject
- name: RecurWeeklyObject
  property_count: 7
  slug: webex-recurweeklyobject
- name: RecurYearlyByDateObject
  property_count: 2
  slug: webex-recuryearlybydateobject
- name: RecurYearlyByDayObject
  property_count: 3
  slug: webex-recuryearlybydayobject
- name: RedirectCollectionForCluster
  property_count: 5
  slug: webex-redirectcollectionforcluster
- name: RedirectCollectionForOrg
  property_count: 5
  slug: webex-redirectcollectionfororg
- name: RedirectForCluster
  property_count: 1
  slug: webex-redirectforcluster
- name: RedirectforOrg
  property_count: 1
  slug: webex-redirectfororg
- name: RedirectionInformation
  property_count: 2
  slug: webex-redirectioninformation
- name: RedirectionReasonEnum
  property_count: 0
  slug: webex-redirectionreasonenum
- name: RedirectTrend1
  property_count: 2
  slug: webex-redirecttrend1
- name: RedirectTrend2
  property_count: 2
  slug: webex-redirecttrend2
- name: RedirectTrendForCluster1
  property_count: 2
  slug: webex-redirecttrendforcluster1
- name: RedirectTrendForCluster2
  property_count: 2
  slug: webex-redirecttrendforcluster2
- name: RedSkyComplianceStatusRequestObject
  property_count: 1
  slug: webex-redskycompliancestatusrequestobject
- name: RedSkyCreateObject
  property_count: 3
  slug: webex-redskycreateobject
- name: RedSkyGetObject
  property_count: 4
  slug: webex-redskygetobject
- name: RedSkyServiceSettingsObject
  property_count: 6
  slug: webex-redskyservicesettingsobject
- name: ReferenceTypesObject
  property_count: 0
  slug: webex-referencetypesobject
- name: Regions
  property_count: 3
  slug: webex-regions
- name: Registrant
  property_count: 19
  slug: webex-registrant
- name: RegistrantCreateResponse
  property_count: 17
  slug: webex-registrantcreateresponse
- name: RegistrantFormObject
  property_count: 15
  slug: webex-registrantformobject
- name: Registrants
  property_count: 1
  slug: webex-registrants
- name: Registration
  property_count: 16
  slug: webex-registration
- name: RegistrationForUpdate
  property_count: 18
  slug: webex-registrationforupdate
- name: RejectActionEnum
  property_count: 0
  slug: webex-reject-action-enum
- name: RejectActionEnum
  property_count: 0
  slug: webex-rejectactionenum
- name: Repair
  property_count: 6
  slug: webex-repair
- name: ReportId
  property_count: 1
  slug: webex-report-id
- name: Report
  property_count: 11
  slug: webex-report
- name: ReportCollectionResponse
  property_count: 1
  slug: webex-reportcollectionresponse
- name: ReportError
  property_count: 2
  slug: webex-reporterror
- name: ReportId
  property_count: 1
  slug: webex-reportid
- name: ResetEventThresholdResponse
  property_count: 3
  slug: webex-reseteventthresholdresponse
- name: ReSkillAgentRequestDTO
  property_count: 7
  slug: webex-reskillagentrequestdto
- name: Resource
  property_count: 4
  slug: webex-resource
- name: ResourceCollectionDetails
  property_count: 1
  slug: webex-resourcecollectiondetails
- name: ResourceCollectionDTO
  property_count: 9
  slug: webex-resourcecollectiondto
- name: ResourceCollectionDTO_UserResponseWithUserProfileGranularAccess
  property_count: 9
  slug: webex-resourcecollectiondto-userresponsewithuserprofilegranularacc
- name: ResourceDetails
  property_count: 1
  slug: webex-resourcedetails
- name: ResourceGroup
  property_count: 3
  slug: webex-resourcegroup
- name: ResourceGroupCollectionResponse
  property_count: 1
  slug: webex-resourcegroupcollectionresponse
- name: ResourceGroupMembership
  property_count: 6
  slug: webex-resourcegroupmembership
- name: ResourceGroupMembershipCollectionResponse
  property_count: 1
  slug: webex-resourcegroupmembershipcollectionresponse
- name: Resources
  property_count: 4
  slug: webex-resources
- name: ResourceTypesDTO
  property_count: 3
  slug: webex-resourcetypesdto
- name: ResourceTypesDTO_UserResponseWithUserProfileGranularAccess
  property_count: 3
  slug: webex-resourcetypesdto-userresponsewithuserprofilegranularaccess
- name: ResourceURL
  property_count: 1
  slug: webex-resourceurl
- name: ResourceVersion
  property_count: 2
  slug: webex-resourceversion
- name: Respondent
  property_count: 3
  slug: webex-respondent
- name: RespondentCollectionResponse
  property_count: 1
  slug: webex-respondentcollectionresponse
- name: RespondentsReferenceLinks
  property_count: 2
  slug: webex-respondentsreferencelinks
- name: ResponseEnvelopeAudioFileInfoDTO
  property_count: 2
  slug: webex-response-envelope-audio-file-info-dto
- name: ResponseEnvelopeAutoCSATDTO
  property_count: 2
  slug: webex-response-envelope-auto-csatdto
- name: ResponseEnvelopeAutoCSATQuestionDTO
  property_count: 2
  slug: webex-response-envelope-auto-csatquestion-dto
- name: ResponseEnvelopeBusinessHoursDTO
  property_count: 2
  slug: webex-response-envelope-business-hours-dto
- name: ResponseEnvelopeContactNumberDTO
  property_count: 2
  slug: webex-response-envelope-contact-number-dto
- name: ResponseEnvelopeDialPlanDTO
  property_count: 2
  slug: webex-response-envelope-dial-plan-dto
- name: ResponseEnvelopeDialledNumberEntryPointDTO
  property_count: 2
  slug: webex-response-envelope-dialled-number-entry-point-dto
- name: ResponseEnvelopeEntryPointDTO
  property_count: 2
  slug: webex-response-envelope-entry-point-dto
- name: Response
  property_count: 3
  slug: webex-response
- name: ResponseEnvelopeAddressBookDTO
  property_count: 2
  slug: webex-responseenvelopeaddressbookdto
- name: ResponseEnvelopeAddressBookWithEntriesDTO
  property_count: 2
  slug: webex-responseenvelopeaddressbookwithentriesdto
- name: ResponseEnvelopeAudioFileInfoDTO
  property_count: 2
  slug: webex-responseenvelopeaudiofileinfodto
- name: ResponseEnvelopeAutoCSATDTO
  property_count: 2
  slug: webex-responseenvelopeautocsatdto
- name: ResponseEnvelopeAutoCSATQuestionDTO
  property_count: 2
  slug: webex-responseenvelopeautocsatquestiondto
- name: ResponseEnvelopeBusinessHoursDTO
  property_count: 2
  slug: webex-responseenvelopebusinesshoursdto
- name: ResponseEnvelopeCadVariableDTO
  property_count: 2
  slug: webex-responseenvelopecadvariabledto
- name: ResponseEnvelopeContactNumberDTO
  property_count: 2
  slug: webex-responseenvelopecontactnumberdto
- name: ResponseEnvelopeCSQGroupedAssistantSkillResponseDTO
  property_count: 2
  slug: webex-responseenvelopecsqgroupedassistantskillresponsedto
- name: ResponseEnvelopeDesktopLayoutDTO
  property_count: 2
  slug: webex-responseenvelopedesktoplayoutdto
- name: ResponseEnvelopeDialledNumberEntryPointDTO
  property_count: 2
  slug: webex-responseenvelopediallednumberentrypointdto
- name: ResponseEnvelopeDialPlanDTO
  property_count: 2
  slug: webex-responseenvelopedialplandto
- name: ResponseEnvelopeEntryPointDTO
  property_count: 2
  slug: webex-responseenvelopeentrypointdto
- name: ResponseEnvelopeHolidayListDTO
  property_count: 2
  slug: webex-responseenvelopeholidaylistdto
- name: ResponseEnvelopeMappedCSQDTO
  property_count: 2
  slug: webex-responseenvelopemappedcsqdto
- name: ResponseEnvelopeMultimediaProfileDTO
  property_count: 2
  slug: webex-responseenvelopemultimediaprofiledto
- name: ResponseEnvelopeOutdialANIDTO
  property_count: 2
  slug: webex-responseenvelopeoutdialanidto
- name: ResponseEnvelopeOutdialANIEntryDTO
  property_count: 2
  slug: webex-responseenvelopeoutdialanientrydto
- name: ResponseEnvelopeOverridesDTO
  property_count: 2
  slug: webex-responseenvelopeoverridesdto
- name: ResponseEnvelopeRoutingBasedQueueDTO
  property_count: 2
  slug: webex-responseenveloperoutingbasedqueuedto
- name: ResponseEnvelopeSiteDTO
  property_count: 2
  slug: webex-responseenvelopesitedto
- name: ResponseEnvelopeSkillBasedCSQDTO
  property_count: 2
  slug: webex-responseenvelopeskillbasedcsqdto
- name: ResponseEnvelopeSkillDTO
  property_count: 2
  slug: webex-responseenvelopeskilldto
- name: ResponseEnvelopeSkillProfileDTO
  property_count: 2
  slug: webex-responseenvelopeskillprofiledto
- name: ResponseEnvelopeTeamResponseDTO
  property_count: 2
  slug: webex-responseenvelopeteamresponsedto
- name: ResponseEnvelopeUserDynamicSkillResponseDTO
  property_count: 2
  slug: webex-responseenvelopeuserdynamicskillresponsedto
- name: ResponseEnvelopeWorkTypeDTO
  property_count: 2
  slug: webex-responseenvelopeworktypedto
- name: ResponseId
  property_count: 1
  slug: webex-responseid
- name: ResponseMetaEnvelopeContactServiceQueueDTOMetaDataPagedInfo
  property_count: 2
  slug: webex-responsemetaenvelopecontactservicequeuedtometadatapagedinfo
- name: ResponseMetaEnvelopeGeneratedSummariesDTOMetaDataPagedInfo
  property_count: 2
  slug: webex-responsemetaenvelopegeneratedsummariesdtometadatapagedinfo
- name: ResponseStatus
  property_count: 5
  slug: webex-responsestatus
- name: ResponseStatusType
  property_count: 0
  slug: webex-responsestatustype
- name: Results
  property_count: 3
  slug: webex-results
- name: ResumeRecordingResourceRequest
  property_count: 1
  slug: webex-resumerecordingresourcerequest
- name: RingPattern
  property_count: 0
  slug: webex-ringpattern
- name: RingPatternObject
  property_count: 0
  slug: webex-ringpatternobject
- name: Role
  property_count: 2
  slug: webex-role
- name: RoleCollectionResponse
  property_count: 1
  slug: webex-rolecollectionresponse
- name: RoleObject
  property_count: 3
  slug: webex-roleobject
- name: Room
  property_count: 15
  slug: webex-room
- name: RoomCollectionResponse
  property_count: 1
  slug: webex-roomcollectionresponse
- name: RoomMeetingDetails
  property_count: 7
  slug: webex-roommeetingdetails
- name: RoomTab
  property_count: 7
  slug: webex-roomtab
- name: RoomTabsCollectionResponse
  property_count: 1
  slug: webex-roomtabscollectionresponse
- name: RouteListListGet
  property_count: 6
  slug: webex-route-list-list-get
- name: RouteGroup
  property_count: 3
  slug: webex-routegroup
- name: RouteGroupGet
  property_count: 3
  slug: webex-routegroupget
- name: RouteGroupPatch
  property_count: 2
  slug: webex-routegrouppatch
- name: RouteGroupPost
  property_count: 2
  slug: webex-routegrouppost
- name: RouteGroupUsageGetResponse
  property_count: 3
  slug: webex-routegroupusagegetresponse
- name: RouteGroupUsageRouteListGet
  property_count: 1
  slug: webex-routegroupusageroutelistget
- name: RouteGroupUsageRouteListItem
  property_count: 4
  slug: webex-routegroupusageroutelistitem
- name: RouteIdentity
  property_count: 3
  slug: webex-routeidentity
- name: RouteList
  property_count: 6
  slug: webex-routelist
- name: RouteListGet
  property_count: 3
  slug: webex-routelistget
- name: RouteListListGet
  property_count: 6
  slug: webex-routelistlistget
- name: RouteListNumberListGet
  property_count: 1
  slug: webex-routelistnumberlistget
- name: RouteListNumberPatch
  property_count: 2
  slug: webex-routelistnumberpatch
- name: RouteListNumberPatchResponse
  property_count: 3
  slug: webex-routelistnumberpatchresponse
- name: RouteListPatch
  property_count: 2
  slug: webex-routelistpatch
- name: RouteListPost
  property_count: 3
  slug: webex-routelistpost
- name: RouteType
  property_count: 0
  slug: webex-routetype
- name: RoutingBasedQueueDTO
  property_count: 7
  slug: webex-routingbasedqueuedto
- name: Rules
  property_count: 2
  slug: webex-rules
- name: RulesDocument
  property_count: 2
  slug: webex-rulesdocument
- name: SafeDeleteCheckForDisableCallingLocationResponse
  property_count: 4
  slug: webex-safedeletecheckfordisablecallinglocationresponse
- name: ScheduleCallbackRequest
  property_count: 10
  slug: webex-schedule-callback-request
- name: ScheduleCallbackResponse
  property_count: 16
  slug: webex-schedule-callback-response
- name: ScheduleCallbackRequest
  property_count: 10
  slug: webex-schedulecallbackrequest
- name: ScheduleCallbackResponse
  property_count: 0
  slug: webex-schedulecallbackresponse
- name: ScheduleCollectionRequest
  property_count: 3
  slug: webex-schedulecollectionrequest
- name: ScheduleCollectionResponse
  property_count: 1
  slug: webex-schedulecollectionresponse
- name: ScheduleDays
  property_count: 0
  slug: webex-scheduledays
- name: ScheduleEventObject
  property_count: 7
  slug: webex-scheduleeventobject
- name: ScheduleLevel
  property_count: 0
  slug: webex-schedulelevel
- name: ScheduleLongDetails
  property_count: 4
  slug: webex-schedulelongdetails
- name: SchedulePutResponseWithId
  property_count: 1
  slug: webex-scheduleputresponsewithid
- name: ScheduleResponseWithId
  property_count: 1
  slug: webex-scheduleresponsewithid
- name: ScheduleShortDetails
  property_count: 4
  slug: webex-scheduleshortdetails
- name: ScheduleStartCodeObject
  property_count: 2
  slug: webex-schedulestartcodeobject
- name: ScheduleType
  property_count: 0
  slug: webex-scheduletype
- name: ScheduleTypeSelection
  property_count: 0
  slug: webex-scheduletypeselection
- name: ScheduleUpdateRequest
  property_count: 4
  slug: webex-scheduleupdaterequest
- name: SchedulingOptionsDelegateEmailsObject
  property_count: 1
  slug: webex-schedulingoptionsdelegateemailsobject
- name: SchedulingOptionsObject
  property_count: 5
  slug: webex-schedulingoptionsobject
- name: ScreenTimeoutObject
  property_count: 2
  slug: webex-screentimeoutobject
- name: SearchGetUserResponse
  property_count: 23
  slug: webex-searchgetuserresponse
- name: SearchGroupResponse
  property_count: 5
  slug: webex-searchgroupresponse
- name: SearchMemberObject
  property_count: 9
  slug: webex-searchmemberobject
- name: SearchMemberResponse
  property_count: 1
  slug: webex-searchmemberresponse
- name: SearchRequest
  property_count: 2
  slug: webex-searchrequest
- name: SearchResponse
  property_count: 4
  slug: webex-searchresponse
- name: SearchType
  property_count: 0
  slug: webex-searchtype
- name: SearchUserResponse
  property_count: 5
  slug: webex-searchuserresponse
- name: SecondaryLine
  property_count: 2
  slug: webex-secondaryline
- name: SecurityAuditEvent
  property_count: 5
  slug: webex-securityauditevent
- name: SecurityAuditEventCollectionResponse
  property_count: 1
  slug: webex-securityauditeventcollectionresponse
- name: SelectedCallerIdObject
  property_count: 5
  slug: webex-selectedcalleridobject
- name: SelectedCallerIdSettingsGet
  property_count: 1
  slug: webex-selectedcalleridsettingsget
- name: SelectedCallerIdSettingsPut
  property_count: 1
  slug: webex-selectedcalleridsettingsput
- name: SelectionObject
  property_count: 0
  slug: webex-selectionobject
- name: SelectionType
  property_count: 0
  slug: webex-selectiontype
- name: SelectiveCallForwardCriteriaGet
  property_count: 11
  slug: webex-selective-call-forward-criteria-get
- name: SelectiveCallForwardCriteriaPatch
  property_count: 10
  slug: webex-selective-call-forward-criteria-patch
- name: SelectiveRejectCallCriteriaGet
  property_count: 9
  slug: webex-selective-reject-call-criteria-get
- name: SelectiveAcceptCallCallsFromType
  property_count: 0
  slug: webex-selectiveacceptcallcallsfromtype
- name: SelectiveAcceptCallCriteria
  property_count: 4
  slug: webex-selectiveacceptcallcriteria
- name: SelectiveAcceptCallCriteriaGet
  property_count: 9
  slug: webex-selectiveacceptcallcriteriaget
- name: SelectiveAcceptCallCriteriaPatch
  property_count: 8
  slug: webex-selectiveacceptcallcriteriapatch
- name: SelectiveAcceptCallCriteriaPost
  property_count: 8
  slug: webex-selectiveacceptcallcriteriapost
- name: SelectiveAcceptCallGet
  property_count: 2
  slug: webex-selectiveacceptcallget
- name: SelectiveAcceptCallSettingPatch
  property_count: 1
  slug: webex-selectiveacceptcallsettingpatch
- name: SelectiveAcceptCallSettingsGet
  property_count: 2
  slug: webex-selectiveacceptcallsettingsget
- name: SelectiveAcceptCallSource
  property_count: 0
  slug: webex-selectiveacceptcallsource
- name: SelectiveCallForwardCriteriaGet
  property_count: 11
  slug: webex-selectivecallforwardcriteriaget
- name: SelectiveCallForwardCriteriaPatch
  property_count: 10
  slug: webex-selectivecallforwardcriteriapatch
- name: SelectiveForwardCallCriteria
  property_count: 4
  slug: webex-selectiveforwardcallcriteria
- name: SelectiveForwardCallCriteriaGet
  property_count: 11
  slug: webex-selectiveforwardcallcriteriaget
- name: SelectiveForwardCallCriteriaPatch
  property_count: 10
  slug: webex-selectiveforwardcallcriteriapatch
- name: SelectiveForwardCallCriteriaPost
  property_count: 10
  slug: webex-selectiveforwardcallcriteriapost
- name: SelectiveForwardCallGet
  property_count: 5
  slug: webex-selectiveforwardcallget
- name: SelectiveForwardCallSettingPatch
  property_count: 4
  slug: webex-selectiveforwardcallsettingpatch
- name: SelectiveForwardCallSettingsGet
  property_count: 5
  slug: webex-selectiveforwardcallsettingsget
- name: SelectiveRejectCallCallsFromType
  property_count: 0
  slug: webex-selectiverejectcallcallsfromtype
- name: SelectiveRejectCallCriteria
  property_count: 4
  slug: webex-selectiverejectcallcriteria
- name: SelectiveRejectCallCriteriaGet
  property_count: 9
  slug: webex-selectiverejectcallcriteriaget
- name: SelectiveRejectCallCriteriaPatch
  property_count: 8
  slug: webex-selectiverejectcallcriteriapatch
- name: SelectiveRejectCallCriteriaPost
  property_count: 8
  slug: webex-selectiverejectcallcriteriapost
- name: SelectiveRejectCallGet
  property_count: 2
  slug: webex-selectiverejectcallget
- name: SelectiveRejectCallSettingPatch
  property_count: 1
  slug: webex-selectiverejectcallsettingpatch
- name: SelectiveRejectCallSettingsGet
  property_count: 2
  slug: webex-selectiverejectcallsettingsget
- name: SelectiveRejectCallSource
  property_count: 0
  slug: webex-selectiverejectcallsource
- name: SelectiveRejectCriteria
  property_count: 4
  slug: webex-selectiverejectcriteria
- name: SentimentAnalysisDTO
  property_count: 2
  slug: webex-sentimentanalysisdto
- name: SequentialRingCriteriaGet
  property_count: 9
  slug: webex-sequential-ring-criteria-get
- name: SequentialRingCriteriaPost
  property_count: 8
  slug: webex-sequential-ring-criteria-post
- name: SequentialRingCriteriaPut
  property_count: 8
  slug: webex-sequential-ring-criteria-put
- name: SequentialRingSettingsGet
  property_count: 7
  slug: webex-sequential-ring-settings-get
- name: SequentialRingCriteria
  property_count: 4
  slug: webex-sequentialringcriteria
- name: SequentialRingCriteriaGet
  property_count: 9
  slug: webex-sequentialringcriteriaget
- name: SequentialRingCriteriaPatch
  property_count: 8
  slug: webex-sequentialringcriteriapatch
- name: SequentialRingCriteriaPost
  property_count: 8
  slug: webex-sequentialringcriteriapost
- name: SequentialRingCriteriaPut
  property_count: 8
  slug: webex-sequentialringcriteriaput
- name: SequentialRingCriteriaSummary
  property_count: 4
  slug: webex-sequentialringcriteriasummary
- name: SequentialRingGet
  property_count: 7
  slug: webex-sequentialringget
- name: SequentialRingNumber
  property_count: 3
  slug: webex-sequentialringnumber
- name: SequentialRingNumberPatch
  property_count: 3
  slug: webex-sequentialringnumberpatch
- name: SequentialRingPatch
  property_count: 6
  slug: webex-sequentialringpatch
- name: SequentialRingSettingsGet
  property_count: 7
  slug: webex-sequentialringsettingsget
- name: SequentialRingSettingsPut
  property_count: 6
  slug: webex-sequentialringsettingsput
- name: ServiceObject
  property_count: 1
  slug: webex-serviceobject
- name: ServicesEnum
  property_count: 0
  slug: webex-servicesenum
- name: serviceTestResults
  property_count: 2
  slug: webex-servicetestresults
- name: ServiceType
  property_count: 0
  slug: webex-servicetype
- name: ServiceTypeResult1
  property_count: 3
  slug: webex-servicetyperesult1
- name: ServiceTypeResult2
  property_count: 2
  slug: webex-servicetyperesult2
- name: ServiceTypeResult3
  property_count: 3
  slug: webex-servicetyperesult3
- name: ServiceTypeResult4
  property_count: 3
  slug: webex-servicetyperesult4
- name: ServiceTypeResult5
  property_count: 2
  slug: webex-servicetyperesult5
- name: ServiceUnavailableError
  property_count: 4
  slug: webex-serviceunavailableerror
- name: SessionType
  property_count: 4
  slug: webex-sessiontype
- name: SettingsObject
  property_count: 4
  slug: webex-settingsobject
- name: SetUpPSTNLocationConnectionObject
  property_count: 3
  slug: webex-setuppstnlocationconnectionobject
- name: ShareIn
  property_count: 11
  slug: webex-sharein
- name: ShareOut
  property_count: 11
  slug: webex-shareout
- name: ShareRecordingByIdObject
  property_count: 4
  slug: webex-sharerecordingbyidobject
- name: ShareRecordingByLinkObject
  property_count: 5
  slug: webex-sharerecordingbylinkobject
- name: SimultaneousRingCriteriaGet
  property_count: 9
  slug: webex-simultaneous-ring-criteria-get
- name: SimultaneousRingCriteriaPost
  property_count: 8
  slug: webex-simultaneous-ring-criteria-post
- name: SimultaneousRingCriteriaPut
  property_count: 8
  slug: webex-simultaneous-ring-criteria-put
- name: SimultaneousRingGet
  property_count: 5
  slug: webex-simultaneous-ring-get
- name: SimultaneousRingPut
  property_count: 4
  slug: webex-simultaneous-ring-put
- name: SimultaneousRingCriteria
  property_count: 4
  slug: webex-simultaneousringcriteria
- name: SimultaneousRingCriteriaGet
  property_count: 9
  slug: webex-simultaneousringcriteriaget
- name: SimultaneousRingCriteriaPost
  property_count: 8
  slug: webex-simultaneousringcriteriapost
- name: SimultaneousRingCriteriaPut
  property_count: 8
  slug: webex-simultaneousringcriteriaput
- name: SimultaneousRingCriteriaSummary
  property_count: 4
  slug: webex-simultaneousringcriteriasummary
- name: SimultaneousRingGet
  property_count: 5
  slug: webex-simultaneousringget
- name: SimultaneousRingNumber
  property_count: 2
  slug: webex-simultaneousringnumber
- name: SimultaneousRingNumberGet
  property_count: 2
  slug: webex-simultaneousringnumberget
- name: SimultaneousRingNumberPut
  property_count: 2
  slug: webex-simultaneousringnumberput
- name: SimultaneousRingPatch
  property_count: 4
  slug: webex-simultaneousringpatch
- name: SimultaneousRingPut
  property_count: 4
  slug: webex-simultaneousringput
- name: SingleNumberReachNumberPatchRequestObject
  property_count: 5
  slug: webex-single-number-reach-number-patch-request-object
- name: singleNetworkTestResult
  property_count: 3
  slug: webex-singlenetworktestresult
- name: SingleNodeAvailability
  property_count: 1
  slug: webex-singlenodeavailability
- name: SingleNodeAvailabilityCollection
  property_count: 4
  slug: webex-singlenodeavailabilitycollection
- name: SingleNodeAvailabilityObject
  property_count: 5
  slug: webex-singlenodeavailabilityobject
- name: SingleNodeAvailableTimeline
  property_count: 4
  slug: webex-singlenodeavailabletimeline
- name: SingleNodeUnAvailableTimeline
  property_count: 4
  slug: webex-singlenodeunavailabletimeline
- name: SingleNumberReachNumber
  property_count: 5
  slug: webex-singlenumberreachnumber
- name: SingleNumberReachNumberPatchRequestObject
  property_count: 5
  slug: webex-singlenumberreachnumberpatchrequestobject
- name: SingleNumberReachPatchRequestObject
  property_count: 1
  slug: webex-singlenumberreachpatchrequestobject
- name: SingleNumberReachPrimaryAvailableNumberListGetObject
  property_count: 1
  slug: webex-singlenumberreachprimaryavailablenumberlistgetobject
- name: SingleNumberReachPrimaryAvailableNumberObject
  property_count: 6
  slug: webex-singlenumberreachprimaryavailablenumberobject
- name: SingleRuleDocument
  property_count: 0
  slug: webex-singleruledocument
- name: singleServiceTestResult
  property_count: 2
  slug: webex-singleservicetestresult
- name: SipAddressObject
  property_count: 4
  slug: webex-sipaddressobject
- name: SIPSignallingtestResultFailure
  property_count: 3
  slug: webex-sipsignallingtestresultfailure
- name: SIPSignallingtestResultSuccess
  property_count: 2
  slug: webex-sipsignallingtestresultsuccess
- name: SiteBulkExportDTO
  property_count: 2
  slug: webex-sitebulkexportdto
- name: SiteDTO
  property_count: 10
  slug: webex-sitedto
- name: SiteObject
  property_count: 2
  slug: webex-siteobject
- name: SiteResponse
  property_count: 2
  slug: webex-siteresponse
- name: SiteSessionType
  property_count: 5
  slug: webex-sitesessiontype
- name: SitesObject
  property_count: 1
  slug: webex-sitesobject
- name: SiteTeamPairDTO
  property_count: 2
  slug: webex-siteteampairdto
- name: SiteUrlsRequest
  property_count: 3
  slug: webex-siteurlsrequest
- name: SJClusterDetails
  property_count: 5
  slug: webex-sjclusterdetails
- name: SJNode1
  property_count: 4
  slug: webex-sjnode1
- name: SJNode2
  property_count: 4
  slug: webex-sjnode2
- name: SJNodeLocation
  property_count: 3
  slug: webex-sjnodelocation
- name: SkillBasedQueueRequestDTO
  property_count: 3
  slug: webex-skill-based-queue-request-dto
- name: SkillBasedCSQDTO
  property_count: 12
  slug: webex-skillbasedcsqdto
- name: SkillBasedQueueRequestDTO
  property_count: 3
  slug: webex-skillbasedqueuerequestdto
- name: SkillDTO
  property_count: 12
  slug: webex-skilldto
- name: SkillProfileDTO
  property_count: 9
  slug: webex-skillprofiledto
- name: SkillProfileDTOList
  property_count: 7
  slug: webex-skillprofiledtolist
- name: SnippetObject
  property_count: 6
  slug: webex-snippet-object
- name: SnippetObject
  property_count: 6
  slug: webex-snippetobject
- name: SnmpObject
  property_count: 5
  slug: webex-snmpobject
- name: SoftKeyLayoutObject
  property_count: 4
  slug: webex-softkeylayoutobject
- name: SoftKeyMenuObject
  property_count: 14
  slug: webex-softkeymenuobject
- name: Source
  property_count: 0
  slug: webex-source
- name: SourceForSelectiveForward
  property_count: 0
  slug: webex-sourceforselectiveforward
- name: SourceSelectiveAccept
  property_count: 0
  slug: webex-sourceselectiveaccept
- name: SpecificClusterDetails
  property_count: 1
  slug: webex-specificclusterdetails
- name: SpecificClusterDetailsCollection
  property_count: 2
  slug: webex-specificclusterdetailscollection
- name: StandardRegistrationApproveRule
  property_count: 6
  slug: webex-standardregistrationapproverule
- name: StartCampaignRequest
  property_count: 22
  slug: webex-start-campaign-request
- name: StartJobResponse
  property_count: 15
  slug: webex-start-job-response
- name: StartCampaignRequest
  property_count: 21
  slug: webex-startcampaignrequest
- name: StartJobExecutionStatusObject
  property_count: 7
  slug: webex-startjobexecutionstatusobject
- name: StartJobResponse
  property_count: 15
  slug: webex-startjobresponse
- name: StartJobResponseObject
  property_count: 11
  slug: webex-startjobresponseobject
- name: StateResourceRequest
  property_count: 4
  slug: webex-state-resource-request
- name: STATE
  property_count: 0
  slug: webex-state
- name: StateGet
  property_count: 2
  slug: webex-stateget
- name: StateResourceRequest
  property_count: 4
  slug: webex-stateresourcerequest
- name: Status
  property_count: 0
  slug: webex-status
- name: StatusOfExtensionsObject
  property_count: 2
  slug: webex-statusofextensionsobject
- name: StepExecutionStatus
  property_count: 8
  slug: webex-stepexecutionstatus
- name: StepExecutionStatuses
  property_count: 8
  slug: webex-stepexecutionstatuses
- name: stepExecutionStatusesObject
  property_count: 8
  slug: webex-stepexecutionstatusesobject
- name: SubAttributesObject
  property_count: 11
  slug: webex-subattributesobject
- name: SubmitCardAction
  property_count: 3
  slug: webex-submit-card-action
- name: SubmitCardAction
  property_count: 3
  slug: webex-submitcardaction
- name: SubmitCardActionResponse
  property_count: 4
  slug: webex-submitcardactionresponse
- name: SubPartner
  property_count: 5
  slug: webex-subpartner
- name: SubPartnersListResponse
  property_count: 1
  slug: webex-subpartnerslistresponse
- name: SubscriberListResponse
  property_count: 1
  slug: webex-subscriber-list-response
- name: SubscriberProvisioningPrecheckResponse
  property_count: 2
  slug: webex-subscriber-provisioning-precheck-response
- name: Subscriber
  property_count: 17
  slug: webex-subscriber
- name: SubscriberListResponse
  property_count: 1
  slug: webex-subscriberlistresponse
- name: SubscriberProvisioningPrecheckResponse
  property_count: 2
  slug: webex-subscriberprovisioningprecheckresponse
- name: SubscriptionRequest
  property_count: 6
  slug: webex-subscription-request
- name: SubscriptionResponse
  property_count: 10
  slug: webex-subscription-response
- name: SubscriptionApiListResponse
  property_count: 2
  slug: webex-subscriptionapilistresponse
- name: SubscriptionApiListResponseEnhanced
  property_count: 2
  slug: webex-subscriptionapilistresponseenhanced
- name: SubscriptionApiResponse
  property_count: 2
  slug: webex-subscriptionapiresponse
- name: SubscriptionApiResponseEnhanced
  property_count: 2
  slug: webex-subscriptionapiresponseenhanced
- name: SubscriptionCreateApiResponse
  property_count: 2
  slug: webex-subscriptioncreateapiresponse
- name: SubscriptionCreateApiResponseEnhanced
  property_count: 2
  slug: webex-subscriptioncreateapiresponseenhanced
- name: SubscriptionRequest
  property_count: 6
  slug: webex-subscriptionrequest
- name: SubscriptionRequestEnhanced
  property_count: 7
  slug: webex-subscriptionrequestenhanced
- name: SubscriptionRequestUpdate
  property_count: 6
  slug: webex-subscriptionrequestupdate
- name: SubscriptionRequestUpdateEnhanced
  property_count: 7
  slug: webex-subscriptionrequestupdateenhanced
- name: SubscriptionResponse
  property_count: 10
  slug: webex-subscriptionresponse
- name: SubscriptionResponseEnhanced
  property_count: 11
  slug: webex-subscriptionresponseenhanced
- name: SubscriptionTagsResponse
  property_count: 5
  slug: webex-subscriptiontagsresponse
- name: SuggestedEmergencyAddressObject
  property_count: 8
  slug: webex-suggestedemergencyaddressobject
- name: SuggestedResponsesDTO
  property_count: 1
  slug: webex-suggestedresponsesdto
- name: SummaryListRequest
  property_count: 0
  slug: webex-summary-list-request
- name: SummaryListResponse
  property_count: 6
  slug: webex-summary-list-response
- name: SummaryListByAgentRequest
  property_count: 3
  slug: webex-summarylistbyagentrequest
- name: SummaryListByInteractionRequest
  property_count: 3
  slug: webex-summarylistbyinteractionrequest
- name: SummaryListByOrganizationRequest
  property_count: 2
  slug: webex-summarylistbyorganizationrequest
- name: SummaryListRequest
  property_count: 0
  slug: webex-summarylistrequest
- name: SummaryListResponse
  property_count: 6
  slug: webex-summarylistresponse
- name: SummaryObject
  property_count: 5
  slug: webex-summaryobject
- name: SupportAndConfiguredInfo
  property_count: 2
  slug: webex-supportandconfiguredinfo
- name: supportedDevicesObject
  property_count: 2
  slug: webex-supported-devices-object
- name: supportedDevicesObject
  property_count: 2
  slug: webex-supporteddevicesobject
- name: SupportedForObject
  property_count: 0
  slug: webex-supportedforobject
- name: SupportsLogCollectionObject
  property_count: 0
  slug: webex-supportslogcollectionobject
- name: SurveyLinkObject
  property_count: 2
  slug: webex-surveylinkobject
- name: SurveyLinkRequestObject
  property_count: 4
  slug: webex-surveylinkrequestobject
- name: SurveyObject
  property_count: 6
  slug: webex-surveyobject
- name: SurveyResultObject
  property_count: 7
  slug: webex-surveyresultobject
- name: SwitchModeMultipleFeaturesRequest
  property_count: 2
  slug: webex-switchmodemultiplefeaturesrequest
- name: SwitchModeRequest
  property_count: 2
  slug: webex-switchmoderequest
- name: SystemInfoCatalog
  property_count: 19
  slug: webex-systeminfocatalog
- name: TagsObj
  property_count: 2
  slug: webex-tagsobj
- name: TagsRequest
  property_count: 1
  slug: webex-tagsrequest
- name: Task
  property_count: 2
  slug: webex-task
- name: TaskApiResponse
  property_count: 2
  slug: webex-taskapiresponse
- name: TaskAttributes
  property_count: 11
  slug: webex-taskattributes
- name: TaskOwner
  property_count: 2
  slug: webex-taskowner
- name: TaskQueue
  property_count: 2
  slug: webex-taskqueue
- name: Team
  property_count: 4
  slug: webex-team
- name: TeamCollectionResponse
  property_count: 1
  slug: webex-teamcollectionresponse
- name: TeamDTO
  property_count: 20
  slug: webex-teamdto
- name: TeamMembership
  property_count: 8
  slug: webex-teammembership
- name: TeamMembershipCollectionResponse
  property_count: 1
  slug: webex-teammembershipcollectionresponse
- name: TeamResponseDTO
  property_count: 21
  slug: webex-teamresponsedto
- name: Telephony
  property_count: 7
  slug: webex-telephony
- name: TelephonyParams
  property_count: 5
  slug: webex-telephonyparams
- name: TelephonyType
  property_count: 0
  slug: webex-telephonytype
- name: Template
  property_count: 6
  slug: webex-template
- name: TemplateCollectionResponse
  property_count: 1
  slug: webex-templatecollectionresponse
- name: TemplateObject
  property_count: 7
  slug: webex-templateobject
- name: TemplateResponseModel
  property_count: 9
  slug: webex-templateresponsemodel
- name: tenantDetails
  property_count: 4
  slug: webex-tenantdetails
- name: TestCallRoutingPostResponse
  property_count: 18
  slug: webex-test-call-routing-post-response
- name: TestCallRoutingPostResponse
  property_count: 18
  slug: webex-testcallroutingpostresponse
- name: TestClustersResult
  property_count: 1
  slug: webex-testclustersresult
- name: TooManyRequestsError
  property_count: 3
  slug: webex-toomanyrequestserror
- name: TrackingCodeItemForCreateMeetingObject
  property_count: 2
  slug: webex-trackingcodeitemforcreatemeetingobject
- name: TrackingCodeItemForGetMeetingObject
  property_count: 2
  slug: webex-trackingcodeitemforgetmeetingobject
- name: TranscriptMulti
  property_count: 8
  slug: webex-transcriptmulti
- name: TranscriptObject
  property_count: 11
  slug: webex-transcriptobject
- name: TransferNumberGet
  property_count: 4
  slug: webex-transfernumberget
- name: TransferNumberPatch
  property_count: 4
  slug: webex-transfernumberpatch
- name: TransferResourceRequest
  property_count: 2
  slug: webex-transferresourcerequest
- name: TranslationPattern
  property_count: 6
  slug: webex-translationpattern
- name: TranslationPatternCreateRequest
  property_count: 3
  slug: webex-translationpatterncreaterequest
- name: TranslationPatternGet
  property_count: 4
  slug: webex-translationpatternget
- name: TranslationPatternGetList
  property_count: 1
  slug: webex-translationpatterngetlist
- name: TranslationPatternItem
  property_count: 6
  slug: webex-translationpatternitem
- name: TranslationPatternModifyRequest
  property_count: 3
  slug: webex-translationpatternmodifyrequest
- name: TriggerDirectorySyncResponse
  property_count: 2
  slug: webex-trigger-directory-sync-response
- name: TriggerUserDirectorySyncResponse
  property_count: 2
  slug: webex-trigger-user-directory-sync-response
- name: TriggerDirectorySyncResponse
  property_count: 2
  slug: webex-triggerdirectorysyncresponse
- name: TriggeredTestResult
  property_count: 4
  slug: webex-triggeredtestresult
- name: TriggeredTestStatus1
  property_count: 4
  slug: webex-triggeredteststatus1
- name: TriggeredTestStatus2
  property_count: 4
  slug: webex-triggeredteststatus2
- name: TriggerOn-DemandBodyCluster
  property_count: 2
  slug: webex-triggeron-demandbodycluster
- name: TriggerOnDemandBody
  property_count: 1
  slug: webex-triggerondemandbody
- name: TriggerUserDirectorySyncResponse
  property_count: 2
  slug: webex-triggeruserdirectorysyncresponse
- name: TrunkGet
  property_count: 21
  slug: webex-trunk-get
- name: TrunkPost
  property_count: 11
  slug: webex-trunk-post
- name: Trunk
  property_count: 6
  slug: webex-trunk
- name: TrunkFQDNValidatePost
  property_count: 3
  slug: webex-trunkfqdnvalidatepost
- name: TrunkGet
  property_count: 21
  slug: webex-trunkget
- name: TrunkPost
  property_count: 11
  slug: webex-trunkpost
- name: TrunkPut
  property_count: 5
  slug: webex-trunkput
- name: TrunkType
  property_count: 0
  slug: webex-trunktype
- name: TrunkTypeGetList
  property_count: 1
  slug: webex-trunktypegetlist
- name: TrunkTypeWithDeviceType
  property_count: 2
  slug: webex-trunktypewithdevicetype
- name: TtsStatusResponse
  property_count: 9
  slug: webex-tts-status-response
- name: TtsStatusResponse
  property_count: 9
  slug: webex-ttsstatusresponse
- name: TtsUsageResponse
  property_count: 3
  slug: webex-ttsusageresponse
- name: TtsVoice
  property_count: 2
  slug: webex-ttsvoice
- name: TtsVoicesResponse
  property_count: 1
  slug: webex-ttsvoicesresponse
- name: TypeObject
  property_count: 0
  slug: webex-typeobject
- name: UiRuntimeVariableRes
  property_count: 9
  slug: webex-uiruntimevariableres
- name: UnauthorizedError
  property_count: 3
  slug: webex-unauthorizederror
- name: UnclaimDomain
  property_count: 1
  slug: webex-unclaimdomain
- name: UnknownExtension
  property_count: 6
  slug: webex-unknownextension
- name: UnknownExtensionRouteIdentity
  property_count: 2
  slug: webex-unknownextensionrouteidentity
- name: UnknownNumber
  property_count: 6
  slug: webex-unknownnumber
- name: UpdateCampaignRequest
  property_count: 12
  slug: webex-update-campaign-request
- name: UpdateContactListStatusResponse
  property_count: 3
  slug: webex-update-contact-list-status-response
- name: UpdateContactStatusResponse
  property_count: 3
  slug: webex-update-contact-status-response
- name: UpdateDirectorySyncResponse
  property_count: 2
  slug: webex-update-directory-sync-response
- name: UpdatePagingGroupObject
  property_count: 12
  slug: webex-update-paging-group-object
- name: UpdateWrapUpReasonByLocationQueuePayload
  property_count: 4
  slug: webex-update-wrap-up-reason-by-location-queue-payload
- name: UpdateWrapUpReasonPayload
  property_count: 6
  slug: webex-update-wrap-up-reason-payload
- name: UpdateBuildingRequest
  property_count: 1
  slug: webex-updatebuildingrequest
- name: UpdateCallCaptionsObject
  property_count: 2
  slug: webex-updatecallcaptionsobject
- name: UpdateCampaignRequest
  property_count: 11
  slug: webex-updatecampaignrequest
- name: UpdateComplianceStatusResponseLocationStateEnum
  property_count: 0
  slug: webex-updatecompliancestatusresponselocationstateenum
- name: UpdateContact
  property_count: 15
  slug: webex-updatecontact
- name: UpdateContactListStatusRequest
  property_count: 1
  slug: webex-updatecontactliststatusrequest
- name: UpdateContactListStatusResponse
  property_count: 3
  slug: webex-updatecontactliststatusresponse
- name: UpdateContactRequest
  property_count: 1
  slug: webex-updatecontactrequest
- name: UpdateContactResponse
  property_count: 3
  slug: webex-updatecontactresponse
- name: UpdateDirectorySyncResponse
  property_count: 2
  slug: webex-updatedirectorysyncresponse
- name: UpdateDynamicSkillsDTO
  property_count: 11
  slug: webex-updatedynamicskillsdto
- name: UpdateEventThresholdConfig1
  property_count: 2
  slug: webex-updateeventthresholdconfig1
- name: UpdateEventThresholdConfig2
  property_count: 2
  slug: webex-updateeventthresholdconfig2
- name: UpdateEventThresholdResponse1
  property_count: 5
  slug: webex-updateeventthresholdresponse1
- name: UpdateEventThresholdResponse2
  property_count: 5
  slug: webex-updateeventthresholdresponse2
- name: UpdateInterpreterObject
  property_count: 6
  slug: webex-updateinterpreterobject
- name: UpdateInviteeObject
  property_count: 6
  slug: webex-updateinviteeobject
- name: UpdateLocationCallCaptionsObject
  property_count: 3
  slug: webex-updatelocationcallcaptionsobject
- name: UpdateLocationComplianceStatusResponse
  property_count: 1
  slug: webex-updatelocationcompliancestatusresponse
- name: UpdateMeetingBreakoutSessionsObject
  property_count: 3
  slug: webex-updatemeetingbreakoutsessionsobject
- name: UpdateMeetingConfigurationCommonSettingObject
  property_count: 4
  slug: webex-updatemeetingconfigurationcommonsettingobject
- name: UpdateMeetingObject
  property_count: 38
  slug: webex-updatemeetingobject
- name: UpdateMeetingSimultaneousInterpretationObject
  property_count: 2
  slug: webex-updatemeetingsimultaneousinterpretationobject
- name: UpdateMusicOnHoldObject
  property_count: 1
  slug: webex-updatemusiconholdobject
- name: updateOrgObject
  property_count: 3
  slug: webex-updateorgobject
- name: updateOrgSettingObject
  property_count: 2
  slug: webex-updateorgsettingobject
- name: UpdatePagingGroupObject
  property_count: 12
  slug: webex-updatepaginggroupobject
- name: UpdatePMRObject
  property_count: 10
  slug: webex-updatepmrobject
- name: UpdateResourceDTO
  property_count: 4
  slug: webex-updateresourcedto
- name: UpdateResourceRequestDTO
  property_count: 3
  slug: webex-updateresourcerequestdto
- name: UpdateResourceResponseDTO
  property_count: 1
  slug: webex-updateresourceresponsedto
- name: UpdateSnippetObject
  property_count: 2
  slug: webex-updatesnippetobject
- name: UpdateTrackingCodeForUserObject
  property_count: 4
  slug: webex-updatetrackingcodeforuserobject
- name: UpdateTrackingCodeItemForUserObject
  property_count: 2
  slug: webex-updatetrackingcodeitemforuserobject
- name: UpdateUserCallCaptionsObject
  property_count: 3
  slug: webex-updateusercallcaptionsobject
- name: UpdateUserSessionType
  property_count: 4
  slug: webex-updateusersessiontype
- name: UpdateVideoObject
  property_count: 1
  slug: webex-updatevideoobject
- name: UpdateWrapUpReasonByLocationQueuePayload
  property_count: 4
  slug: webex-updatewrapupreasonbylocationqueuepayload
- name: UpdateWrapUpReasonPayload
  property_count: 6
  slug: webex-updatewrapupreasonpayload
- name: UpgradeChannelObject
  property_count: 0
  slug: webex-upgradechannelobject
- name: UsbPortsObject
  property_count: 3
  slug: webex-usbportsobject
- name: UserProfileGetResponseObject
  property_count: 14
  slug: webex-user-profile-get-response-object
- name: UserAttributesObject
  property_count: 14
  slug: webex-userattributesobject
- name: UserBargeInGet
  property_count: 2
  slug: webex-userbargeinget
- name: UserBargeInPatch
  property_count: 2
  slug: webex-userbargeinpatch
- name: UserBlockGetResponseObject
  property_count: 1
  slug: webex-userblockgetresponseobject
- name: UserBlockStateGetResponseObject
  property_count: 1
  slug: webex-userblockstategetresponseobject
- name: UserCallParkSettingsGetResponseObject
  property_count: 2
  slug: webex-usercallparksettingsgetresponseobject
- name: UserCallPoliciesGet
  property_count: 1
  slug: webex-usercallpoliciesget
- name: UserCallPoliciesPatch
  property_count: 1
  slug: webex-usercallpoliciespatch
- name: UserCallPoliciesPut
  property_count: 1
  slug: webex-usercallpoliciesput
- name: UserCallRecordingGetResponseObject
  property_count: 7
  slug: webex-usercallrecordinggetresponseobject
- name: UserDetailsRequestDTO
  property_count: 3
  slug: webex-userdetailsrequestdto
- name: UserDetailsResponseDTO
  property_count: 4
  slug: webex-userdetailsresponsedto
- name: UserDetailsResponseEnvelopeDTO
  property_count: 2
  slug: webex-userdetailsresponseenvelopedto
- name: UserDevice
  property_count: 7
  slug: webex-userdevice
- name: userDeviceCount
  property_count: 2
  slug: webex-userdevicecount
- name: UserDigitPatternObject
  property_count: 5
  slug: webex-userdigitpatternobject
- name: UserDirectLineCallerIdNameObject
  property_count: 2
  slug: webex-userdirectlinecalleridnameobject
- name: UserDNDWebexGoOverrideGet
  property_count: 1
  slug: webex-userdndwebexgooverrideget
- name: UserDNDWebexGoOverridePatch
  property_count: 1
  slug: webex-userdndwebexgooverridepatch
- name: UserDTO
  property_count: 32
  slug: webex-userdto
- name: UserDynamicSkillResponseDTO
  property_count: 6
  slug: webex-userdynamicskillresponsedto
- name: UserEndpoints
  property_count: 4
  slug: webex-userendpoints
- name: UserEndpointType
  property_count: 2
  slug: webex-userendpointtype
- name: UserExtensions
  property_count: 7
  slug: webex-userextensions
- name: UserHotelingRequestPatch
  property_count: 1
  slug: webex-userhotelingrequestpatch
- name: UserInboundPermissionGet
  property_count: 4
  slug: webex-userinboundpermissionget
- name: UserInboundPermissionPatch
  property_count: 4
  slug: webex-userinboundpermissionpatch
- name: UserItem
  property_count: 3
  slug: webex-useritem
- name: UserLicensesResponse
  property_count: 7
  slug: webex-userlicensesresponse
- name: UserLicenseType
  property_count: 0
  slug: webex-userlicensetype
- name: UserListItem
  property_count: 3
  slug: webex-userlistitem
- name: UserLocationScheduleEvent
  property_count: 8
  slug: webex-userlocationscheduleevent
- name: UserLocationScheduleGetResponse
  property_count: 4
  slug: webex-userlocationschedulegetresponse
- name: UserModeManagementAvailableFeaturesObject
  property_count: 5
  slug: webex-usermodemanagementavailablefeaturesobject
- name: UserModeManagementFeatureObject
  property_count: 11
  slug: webex-usermodemanagementfeatureobject
- name: UserMonitoringGet
  property_count: 2
  slug: webex-usermonitoringget
- name: UserMonitoringPatch
  property_count: 2
  slug: webex-usermonitoringpatch
- name: UserNumber
  property_count: 6
  slug: webex-usernumber
- name: UserNumberItem
  property_count: 6
  slug: webex-usernumberitem
- name: UserNumbersPatch
  property_count: 2
  slug: webex-usernumberspatch
- name: UserOutgoingPermissionDigitPatternCategoryControlPatchObject
  property_count: 1
  slug: webex-useroutgoingpermissiondigitpatterncategorycontrolpatchobject
- name: UserOutgoingPermissionDigitPatternGetListObject
  property_count: 2
  slug: webex-useroutgoingpermissiondigitpatterngetlistobject
- name: UserOutgoingPermissionDigitPatternPatchObject
  property_count: 4
  slug: webex-useroutgoingpermissiondigitpatternpatchobject
- name: UserOutgoingPermissionDigitPatternPostObject
  property_count: 4
  slug: webex-useroutgoingpermissiondigitpatternpostobject
- name: UserOutgoingPermissionGet
  property_count: 3
  slug: webex-useroutgoingpermissionget
- name: UserOutgoingPermissionPatch
  property_count: 3
  slug: webex-useroutgoingpermissionpatch
- name: UserPlaceAuthorizationCodeAdd
  property_count: 2
  slug: webex-userplaceauthorizationcodeadd
- name: UserPlaceAuthorizationCodeListGet
  property_count: 1
  slug: webex-userplaceauthorizationcodelistget
- name: UserPlaceAuthorizationCodeListPatch
  property_count: 1
  slug: webex-userplaceauthorizationcodelistpatch
- name: UserProfileAppFeatureDTO
  property_count: 8
  slug: webex-userprofileappfeaturedto
- name: UserProfileAppFeatureDTO_UserResponseWithUserProfile
  property_count: 8
  slug: webex-userprofileappfeaturedto-userresponsewithuserprofile
- name: UserProfileAppModuleDTO
  property_count: 8
  slug: webex-userprofileappmoduledto
- name: UserProfileAppModuleDTO_UserResponseWithUserProfile
  property_count: 8
  slug: webex-userprofileappmoduledto-userresponsewithuserprofile
- name: UserProfileDTO
  property_count: 23
  slug: webex-userprofiledto
- name: UserProfileDTO_UserResponseWithUserProfile
  property_count: 23
  slug: webex-userprofiledto-userresponsewithuserprofile
- name: UserProfileGetResponseObject
  property_count: 14
  slug: webex-userprofilegetresponseobject
- name: UserProfileGranularAccessDTO
  property_count: 18
  slug: webex-userprofilegranularaccessdto
- name: UserProfileGranularAccessDTO_UserResponseWithUserProfileGranularAccess
  property_count: 18
  slug: webex-userprofilegranularaccessdto-userresponsewithuserprofilegran
- name: UserProfilePermissionsDTO
  property_count: 3
  slug: webex-userprofilepermissionsdto
- name: UserProfilePermissionsDTO_UserResponseWithUserProfileGranularAccess
  property_count: 3
  slug: webex-userprofilepermissionsdto-userresponsewithuserprofilegranula
- name: UserResponseDTO
  property_count: 45
  slug: webex-userresponsedto
- name: UserResponseDTO_UserResponseWithUserProfile
  property_count: 44
  slug: webex-userresponsedto-userresponsewithuserprofile
- name: UserResponseDTO_UserResponseWithUserProfileGranularAccess
  property_count: 44
  slug: webex-userresponsedto-userresponsewithuserprofilegranularaccess
- name: Users
  property_count: 4
  slug: webex-users
- name: UserSchedule
  property_count: 4
  slug: webex-userschedule
- name: UserScheduleEvent
  property_count: 8
  slug: webex-userscheduleevent
- name: UserScheduleEventPatch
  property_count: 8
  slug: webex-userscheduleeventpatch
- name: UserScheduleEventPostRequest
  property_count: 7
  slug: webex-userscheduleeventpostrequest
- name: UserScheduleGetResponse
  property_count: 4
  slug: webex-userschedulegetresponse
- name: UserScheduleListGetResponse
  property_count: 1
  slug: webex-userschedulelistgetresponse
- name: UserSchedulePatchRequest
  property_count: 2
  slug: webex-userschedulepatchrequest
- name: UserSchedulePostRequest
  property_count: 3
  slug: webex-userschedulepostrequest
- name: UserScheduleRecurrenceObject
  property_count: 5
  slug: webex-userschedulerecurrenceobject
- name: UserSelectionObject
  property_count: 0
  slug: webex-userselectionobject
- name: UserSessionTypes
  property_count: 4
  slug: webex-usersessiontypes
- name: UserSettingsPermissionsGet
  property_count: 2
  slug: webex-usersettingspermissionsget
- name: UserSettingsPermissionsGetDefault
  property_count: 25
  slug: webex-usersettingspermissionsgetdefault
- name: UserSettingsPermissionsPut
  property_count: 25
  slug: webex-usersettingspermissionsput
- name: UserSettingsPermissionsPutDefault
  property_count: 25
  slug: webex-usersettingspermissionsputdefault
- name: UserSingleNumberReachPatchRequestObject
  property_count: 1
  slug: webex-usersinglenumberreachpatchrequestobject
- name: UsersListItem
  property_count: 3
  slug: webex-userslistitem
- name: UserType
  property_count: 0
  slug: webex-usertype
- name: UserTypeObject
  property_count: 0
  slug: webex-usertypeobject
- name: UserWithSkillDetailsDTO
  property_count: 9
  slug: webex-userwithskilldetailsdto
- name: UtilizationForCluster
  property_count: 1
  slug: webex-utilizationforcluster
- name: UtilizationForClusterCollection
  property_count: 5
  slug: webex-utilizationforclustercollection
- name: UtilizationForClusterTrend1
  property_count: 2
  slug: webex-utilizationforclustertrend1
- name: UtilizationForClusterTrend2
  property_count: 2
  slug: webex-utilizationforclustertrend2
- name: UtilizationMetricsT1Blr
  property_count: 4
  slug: webex-utilizationmetricst1blr
- name: UtilizationMetricsT1SJ
  property_count: 4
  slug: webex-utilizationmetricst1sj
- name: UtilizationMetricsT2Blr
  property_count: 4
  slug: webex-utilizationmetricst2blr
- name: UtilizationMetricsT2SJ
  property_count: 4
  slug: webex-utilizationmetricst2sj
- name: ValidateMACRequest
  property_count: 1
  slug: webex-validatemacrequest
- name: ValidateNumbersPostRequest
  property_count: 1
  slug: webex-validatenumberspostrequest
- name: ValidateNumbersResponse
  property_count: 2
  slug: webex-validatenumbersresponse
- name: ValidateVirtualExtensionRangeRequestObject
  property_count: 5
  slug: webex-validatevirtualextensionrangerequestobject
- name: ValidateVirtualExtensionRangeResponseObject
  property_count: 2
  slug: webex-validatevirtualextensionrangeresponseobject
- name: ValidateWrapUpReasonPayload
  property_count: 1
  slug: webex-validatewrapupreasonpayload
- name: ValidationResultRes
  property_count: 6
  slug: webex-validationresultres
- name: ValidationRule
  property_count: 8
  slug: webex-validationrule
- name: ValidationRules
  property_count: 2
  slug: webex-validationrules
- name: ValidationRulesCollection
  property_count: 1
  slug: webex-validationrulescollection
- name: VariableOrderRes
  property_count: 2
  slug: webex-variableorderres
- name: Vendor
  property_count: 6
  slug: webex-vendor
- name: VideoDeviceObject
  property_count: 3
  slug: webex-videodeviceobject
- name: VideoIn
  property_count: 11
  slug: webex-videoin
- name: VideoOut
  property_count: 11
  slug: webex-videoout
- name: viewableStatistics
  property_count: 11
  slug: webex-viewablestatistics
- name: ViewableStatisticsDTO
  property_count: 11
  slug: webex-viewablestatisticsdto
- name: VirtualLinesECBNObject
  property_count: 5
  slug: webex-virtual-lines-ecbnobject
- name: VirtualExtension
  property_count: 14
  slug: webex-virtualextension
- name: VirtualExtensionPatchRequestObject
  property_count: 5
  slug: webex-virtualextensionpatchrequestobject
- name: VirtualExtensionRange
  property_count: 12
  slug: webex-virtualextensionrange
- name: VirtualExtensionRangeValidationStatusEnum
  property_count: 0
  slug: webex-virtualextensionrangevalidationstatusenum
- name: virtualExtensionRangeValidationStatusObject
  property_count: 6
  slug: webex-virtualextensionrangevalidationstatusobject
- name: VirtualExtensionSettingsPatchRequestObject
  property_count: 1
  slug: webex-virtualextensionsettingspatchrequestobject
- name: VirtualLineAvailableNumberListGetObject
  property_count: 1
  slug: webex-virtuallineavailablenumberlistgetobject
- name: VirtualLineAvailableNumberObject
  property_count: 5
  slug: webex-virtuallineavailablenumberobject
- name: VirtualLineCallForwardAvailableNumberListGetObject
  property_count: 1
  slug: webex-virtuallinecallforwardavailablenumberlistgetobject
- name: VirtualLineCallForwardAvailableNumberObject
  property_count: 8
  slug: webex-virtuallinecallforwardavailablenumberobject
- name: VirtualLineCallInterceptAvailableNumberListGetObject
  property_count: 1
  slug: webex-virtuallinecallinterceptavailablenumberlistgetobject
- name: VirtualLineCallInterceptAvailableNumberObject
  property_count: 8
  slug: webex-virtuallinecallinterceptavailablenumberobject
- name: VirtualLineDoNotDisturbGet
  property_count: 2
  slug: webex-virtuallinedonotdisturbget
- name: VirtualLineDoNotDisturbPatch
  property_count: 2
  slug: webex-virtuallinedonotdisturbpatch
- name: VirtualLineECBNAvailableNumberListGetObject
  property_count: 1
  slug: webex-virtuallineecbnavailablenumberlistgetobject
- name: VirtualLineECBNAvailableNumberObject
  property_count: 7
  slug: webex-virtuallineecbnavailablenumberobject
- name: VirtualLineFaxMessageAvailableNumberListGetObject
  property_count: 1
  slug: webex-virtuallinefaxmessageavailablenumberlistgetobject
- name: VirtualLineFaxMessageAvailableNumberObject
  property_count: 5
  slug: webex-virtuallinefaxmessageavailablenumberobject
- name: VirtualLinesECBNDependenciesObject
  property_count: 3
  slug: webex-virtuallinesecbndependenciesobject
- name: VirtualLinesECBNObject
  property_count: 5
  slug: webex-virtuallinesecbnobject
- name: VlanObject
  property_count: 2
  slug: webex-vlanobject
- name: VlanObjectDevice
  property_count: 2
  slug: webex-vlanobjectdevice
- name: VoicemailInfo
  property_count: 9
  slug: webex-voicemail-info
- name: VoicemailPut
  property_count: 9
  slug: webex-voicemail-put
- name: VoicemailRules
  property_count: 8
  slug: webex-voicemail-rules
- name: VoicemailGroupAvailableNumberListGetObject
  property_count: 1
  slug: webex-voicemailgroupavailablenumberlistgetobject
- name: VoicemailGroupAvailableNumberObject
  property_count: 6
  slug: webex-voicemailgroupavailablenumberobject
- name: VoicemailGroupFaxMessageAvailableNumberListGetObject
  property_count: 1
  slug: webex-voicemailgroupfaxmessageavailablenumberlistgetobject
- name: VoicemailGroupFaxMessageAvailableNumberObject
  property_count: 6
  slug: webex-voicemailgroupfaxmessageavailablenumberobject
- name: VoicemailInfo
  property_count: 9
  slug: webex-voicemailinfo
- name: VoiceMailPartyInformation
  property_count: 5
  slug: webex-voicemailpartyinformation
- name: VoicemailPin
  property_count: 1
  slug: webex-voicemailpin
- name: VoicemailPut
  property_count: 9
  slug: webex-voicemailput
- name: VoicemailRules
  property_count: 8
  slug: webex-voicemailrules
- name: VoiceMessageDetails
  property_count: 8
  slug: webex-voicemessagedetails
- name: VoicePortalAvailableNumberListGetObject
  property_count: 1
  slug: webex-voiceportalavailablenumberlistgetobject
- name: VoicePortalAvailableNumberObject
  property_count: 6
  slug: webex-voiceportalavailablenumberobject
- name: VolumeSettingsObject
  property_count: 6
  slug: webex-volumesettingsobject
- name: WebAccessObject
  property_count: 2
  slug: webex-webaccessobject
- name: WebexGoAvailableNumberListGetObject
  property_count: 1
  slug: webex-webexgoavailablenumberlistgetobject
- name: WebexGoAvailableNumberObject
  property_count: 5
  slug: webex-webexgoavailablenumberobject
- name: WebexSettingsModel
  property_count: 1
  slug: webex-webexsettingsmodel
- name: Webhook
  property_count: 10
  slug: webex-webhook
- name: WebhookCollectionResponse
  property_count: 1
  slug: webex-webhookcollectionresponse
- name: WebSocketConnectionObject
  property_count: 4
  slug: webex-websocketconnectionobject
- name: WebSocketConnectivityTest
  property_count: 2
  slug: webex-websocketconnectivitytest
- name: WholesaleBillingReportsListResponse
  property_count: 1
  slug: webex-wholesalebillingreportslistresponse
- name: WholesalePackagesCustomer
  property_count: 0
  slug: webex-wholesalepackagescustomer
- name: WholesalePackagesSubscriber
  property_count: 0
  slug: webex-wholesalepackagessubscriber
- name: Widget
  property_count: 4
  slug: webex-widget
- name: WidgetAttributesRequestModel
  property_count: 1
  slug: webex-widgetattributesrequestmodel
- name: WidgetAttributesResponseModel
  property_count: 1
  slug: webex-widgetattributesresponsemodel
- name: WifiAudioCodecPriorityObject
  property_count: 4
  slug: webex-wifiaudiocodecpriorityobject
- name: WifiAudioCodecPriorityObjectDevice
  property_count: 4
  slug: webex-wifiaudiocodecpriorityobjectdevice
- name: WifiNetworkObject
  property_count: 4
  slug: webex-wifinetworkobject
- name: WifiNetworkObjectDevice
  property_count: 4
  slug: webex-wifinetworkobjectdevice
- name: wifiObject
  property_count: 4
  slug: webex-wifiobject
- name: wifiObjectDevice
  property_count: 4
  slug: webex-wifiobjectdevice
- name: WorkingHoursBulkExportDTO
  property_count: 4
  slug: webex-workinghoursbulkexportdto
- name: WorkingHoursDTO
  property_count: 4
  slug: webex-workinghoursdto
- name: WorkItem
  property_count: 7
  slug: webex-workitem
- name: WorkItemForm
  property_count: 3
  slug: webex-workitemform
- name: WorkItemParams
  property_count: 2
  slug: webex-workitemparams
- name: WorkspaceResponse
  property_count: 8
  slug: webex-workspace-response
- name: Workspace
  property_count: 22
  slug: webex-workspace
- name: WorkspaceAvailableNumberListGetObject
  property_count: 1
  slug: webex-workspaceavailablenumberlistgetobject
- name: WorkspaceAvailableNumberObject
  property_count: 5
  slug: webex-workspaceavailablenumberobject
- name: WorkspaceCallForwardAvailableNumberListGetObject
  property_count: 1
  slug: webex-workspacecallforwardavailablenumberlistgetobject
- name: WorkspaceCallForwardAvailableNumberObject
  property_count: 8
  slug: webex-workspacecallforwardavailablenumberobject
- name: WorkspaceCallInterceptAvailableNumberListGetObject
  property_count: 1
  slug: webex-workspacecallinterceptavailablenumberlistgetobject
- name: WorkspaceCallInterceptAvailableNumberObject
  property_count: 8
  slug: webex-workspacecallinterceptavailablenumberobject
- name: WorkspaceCollectionResponse
  property_count: 1
  slug: webex-workspacecollectionresponse
- name: WorkspaceCreationRequest
  property_count: 15
  slug: webex-workspacecreationrequest
- name: WorkspaceDigitPatternObject
  property_count: 5
  slug: webex-workspacedigitpatternobject
- name: WorkspaceDurationMetricsResponse
  property_count: 7
  slug: webex-workspacedurationmetricsresponse
- name: WorkspaceECBNAvailableNumberListGetObject
  property_count: 1
  slug: webex-workspaceecbnavailablenumberlistgetobject
- name: WorkspaceECBNAvailableNumberObject
  property_count: 7
  slug: webex-workspaceecbnavailablenumberobject
- name: WorkspaceFaxMessageAvailableNumberListGetObject
  property_count: 1
  slug: webex-workspacefaxmessageavailablenumberlistgetobject
- name: WorkspaceFaxMessageAvailableNumberObject
  property_count: 5
  slug: webex-workspacefaxmessageavailablenumberobject
- name: WorkspaceIssue
  property_count: 6
  slug: webex-workspaceissue
- name: WorkspaceLocationFloorsCollectionResponse
  property_count: 1
  slug: webex-workspacelocationfloorscollectionresponse
- name: WorkspaceLocationFloorsCreationRequest
  property_count: 2
  slug: webex-workspacelocationfloorscreationrequest
- name: WorkspaceLocationFloorsUpdateRequest
  property_count: 2
  slug: webex-workspacelocationfloorsupdaterequest
- name: WorkspaceLocationsCollectionResponse
  property_count: 1
  slug: webex-workspacelocationscollectionresponse
- name: WorkspaceLocationsCreationRequest
  property_count: 7
  slug: webex-workspacelocationscreationrequest
- name: WorkspaceLocationsUpdateRequest
  property_count: 8
  slug: webex-workspacelocationsupdaterequest
- name: WorkspaceMetricsResponse
  property_count: 8
  slug: webex-workspacemetricsresponse
- name: WorkspaceOutgoingPermissionDigitPatternCategoryControlPatchObject
  property_count: 1
  slug: webex-workspaceoutgoingpermissiondigitpatterncategorycontrolpatcho
- name: WorkspaceOutgoingPermissionDigitPatternGetListObject
  property_count: 2
  slug: webex-workspaceoutgoingpermissiondigitpatterngetlistobject
- name: WorkspaceOutgoingPermissionDigitPatternPatchObject
  property_count: 4
  slug: webex-workspaceoutgoingpermissiondigitpatternpatchobject
- name: WorkspaceOutgoingPermissionDigitPatternPostObject
  property_count: 4
  slug: webex-workspaceoutgoingpermissiondigitpatternpostobject
- name: WorkspacePersonalizationRequest
  property_count: 1
  slug: webex-workspacepersonalizationrequest
- name: WorkspacePersonalizationTaskResponse
  property_count: 2
  slug: webex-workspacepersonalizationtaskresponse
- name: WorkspaceRequestModel
  property_count: 2
  slug: webex-workspacerequestmodel
- name: WorkspaceResponse
  property_count: 8
  slug: webex-workspaceresponse
- name: WorkspaceResponseList
  property_count: 2
  slug: webex-workspaceresponselist
- name: WorkspaceResponseModel
  property_count: 4
  slug: webex-workspaceresponsemodel
- name: WorkspaceSecondaryAvailableNumberListGetObject
  property_count: 1
  slug: webex-workspacesecondaryavailablenumberlistgetobject
- name: WorkspaceSecondaryAvailableNumberObject
  property_count: 5
  slug: webex-workspacesecondaryavailablenumberobject
- name: WorkspaceUpdateRequest
  property_count: 13
  slug: webex-workspaceupdaterequest
- name: WorkTypeBulkExportDTO
  property_count: 3
  slug: webex-worktypebulkexportdto
- name: WorkTypeDTO
  property_count: 10
  slug: webex-worktypedto
- name: WrapUpReasonDetailsObject
  property_count: 4
  slug: webex-wrapupreasondetailsobject
- name: WrapUpReasonObject
  property_count: 4
  slug: webex-wrapupreasonobject
- name: WrapUpResourceRequest
  property_count: 2
  slug: webex-wrapupresourcerequest
- name: WXCCSubscriptionResponseList
  property_count: 2
  slug: webex-wxccsubscriptionresponselist
- name: WXCCSubscriptionResponseModel
  property_count: 8
  slug: webex-wxccsubscriptionresponsemodel
- name: AcdObjectDevice
  property_count: 2
  slug: wholesale-acd-object-device
- name: AcdObject
  property_count: 2
  slug: wholesale-acd-object
- name: ActivationStates
  property_count: 0
  slug: wholesale-activation-states
- name: AdminBatchStartJobObjectLocationCustomizations
  property_count: 3
  slug: wholesale-admin-batch-start-job-object-location-customizations
- name: AtaDtmfMethodObject
  property_count: 0
  slug: wholesale-ata-dtmf-method-object
- name: AtaDtmfModeObject
  property_count: 0
  slug: wholesale-ata-dtmf-mode-object
- name: AudioCodecPriorityObjectDevice
  property_count: 4
  slug: wholesale-audio-codec-priority-object-device
- name: AudioCodecPriorityObject
  property_count: 4
  slug: wholesale-audio-codec-priority-object
- name: AuthenticationMethodObject
  property_count: 0
  slug: wholesale-authentication-method-object
- name: BackgroundImageColor
  property_count: 0
  slug: wholesale-background-image-color
- name: BackgroundImage
  property_count: 0
  slug: wholesale-background-image
- name: BacklightTimerObjectDevice
  property_count: 0
  slug: wholesale-backlight-timer-object-device
- name: BacklightTimerObject
  property_count: 0
  slug: wholesale-backlight-timer-object
- name: BacklightTimer68XXDevice
  property_count: 0
  slug: wholesale-backlight-timer68-xx-device
- name: BacklightTimer68XX
  property_count: 0
  slug: wholesale-backlight-timer68-xx
- name: BluetoothObjectDevice
  property_count: 2
  slug: wholesale-bluetooth-object-device
- name: BluetoothObject
  property_count: 5
  slug: wholesale-bluetooth-object
- name: CallForwardExpandedSoftKey
  property_count: 0
  slug: wholesale-call-forward-expanded-soft-key
- name: CallHistoryMethod
  property_count: 0
  slug: wholesale-call-history-method
- name: CommSecurityType
  property_count: 0
  slug: wholesale-comm-security-type
json_structures:
- name: Admin Acd Object Device Structure
  property_count: 2
  slug: admin-acd-object-device-structure
- name: Admin Acd Object Structure
  property_count: 2
  slug: admin-acd-object-structure
- name: Admin Activation States Structure
  property_count: 0
  slug: admin-activation-states-structure
- name: Admin Admin Batch Start Job Object Location Customizations Structure
  property_count: 3
  slug: admin-admin-batch-start-job-object-location-customizations-structure
- name: Admin Ata Dtmf Method Object Structure
  property_count: 0
  slug: admin-ata-dtmf-method-object-structure
- name: Admin Ata Dtmf Mode Object Structure
  property_count: 0
  slug: admin-ata-dtmf-mode-object-structure
- name: Admin Audio Codec Priority Object Device Structure
  property_count: 4
  slug: admin-audio-codec-priority-object-device-structure
- name: Admin Audio Codec Priority Object Structure
  property_count: 4
  slug: admin-audio-codec-priority-object-structure
- name: Admin Authentication Method Object Structure
  property_count: 0
  slug: admin-authentication-method-object-structure
- name: Admin Background Image Color Structure
  property_count: 0
  slug: admin-background-image-color-structure
- name: Admin Background Image Structure
  property_count: 0
  slug: admin-background-image-structure
- name: Admin Backlight Timer Object Device Structure
  property_count: 0
  slug: admin-backlight-timer-object-device-structure
- name: Admin Backlight Timer Object Structure
  property_count: 0
  slug: admin-backlight-timer-object-structure
- name: Admin Backlight Timer68 Xx Device Structure
  property_count: 0
  slug: admin-backlight-timer68-xx-device-structure
- name: Admin Backlight Timer68 Xx Structure
  property_count: 0
  slug: admin-backlight-timer68-xx-structure
- name: Admin Bluetooth Object Device Structure
  property_count: 2
  slug: admin-bluetooth-object-device-structure
- name: Admin Bluetooth Object Structure
  property_count: 5
  slug: admin-bluetooth-object-structure
- name: Admin Call Forward Expanded Soft Key Structure
  property_count: 0
  slug: admin-call-forward-expanded-soft-key-structure
- name: Admin Call History Method Structure
  property_count: 0
  slug: admin-call-history-method-structure
- name: Admin Comm Security Type Structure
  property_count: 0
  slug: admin-comm-security-type-structure
- name: Broadworks Acd Object Device Structure
  property_count: 2
  slug: broadworks-acd-object-device-structure
- name: Broadworks Acd Object Structure
  property_count: 2
  slug: broadworks-acd-object-structure
- name: Broadworks Activation States Structure
  property_count: 0
  slug: broadworks-activation-states-structure
- name: Broadworks Admin Batch Start Job Object Location Customizations Structure
  property_count: 3
  slug: broadworks-admin-batch-start-job-object-location-customizations-structure
- name: Broadworks Ata Dtmf Method Object Structure
  property_count: 0
  slug: broadworks-ata-dtmf-method-object-structure
- name: Broadworks Ata Dtmf Mode Object Structure
  property_count: 0
  slug: broadworks-ata-dtmf-mode-object-structure
- name: Broadworks Audio Codec Priority Object Device Structure
  property_count: 4
  slug: broadworks-audio-codec-priority-object-device-structure
- name: Broadworks Audio Codec Priority Object Structure
  property_count: 4
  slug: broadworks-audio-codec-priority-object-structure
- name: Broadworks Authentication Method Object Structure
  property_count: 0
  slug: broadworks-authentication-method-object-structure
- name: Broadworks Background Image Color Structure
  property_count: 0
  slug: broadworks-background-image-color-structure
- name: Broadworks Background Image Structure
  property_count: 0
  slug: broadworks-background-image-structure
- name: Broadworks Backlight Timer Object Device Structure
  property_count: 0
  slug: broadworks-backlight-timer-object-device-structure
- name: Broadworks Backlight Timer Object Structure
  property_count: 0
  slug: broadworks-backlight-timer-object-structure
- name: Broadworks Backlight Timer68 Xx Device Structure
  property_count: 0
  slug: broadworks-backlight-timer68-xx-device-structure
- name: Broadworks Backlight Timer68 Xx Structure
  property_count: 0
  slug: broadworks-backlight-timer68-xx-structure
- name: Broadworks Bluetooth Object Device Structure
  property_count: 2
  slug: broadworks-bluetooth-object-device-structure
- name: Broadworks Bluetooth Object Structure
  property_count: 5
  slug: broadworks-bluetooth-object-structure
- name: Broadworks Call Forward Expanded Soft Key Structure
  property_count: 0
  slug: broadworks-call-forward-expanded-soft-key-structure
- name: Broadworks Call History Method Structure
  property_count: 0
  slug: broadworks-call-history-method-structure
- name: Broadworks Comm Security Type Structure
  property_count: 0
  slug: broadworks-comm-security-type-structure
- name: Cloud Calling Acd Object Device Structure
  property_count: 2
  slug: cloud-calling-acd-object-device-structure
- name: Cloud Calling Acd Object Structure
  property_count: 2
  slug: cloud-calling-acd-object-structure
- name: Cloud Calling Activation States Structure
  property_count: 0
  slug: cloud-calling-activation-states-structure
- name: Cloud Calling Admin Batch Start Job Object Location Customizations Structure
  property_count: 3
  slug: cloud-calling-admin-batch-start-job-object-location-customizations-structure
- name: Cloud Calling Ata Dtmf Method Object Structure
  property_count: 0
  slug: cloud-calling-ata-dtmf-method-object-structure
- name: Cloud Calling Ata Dtmf Mode Object Structure
  property_count: 0
  slug: cloud-calling-ata-dtmf-mode-object-structure
- name: Cloud Calling Audio Codec Priority Object Device Structure
  property_count: 4
  slug: cloud-calling-audio-codec-priority-object-device-structure
- name: Cloud Calling Audio Codec Priority Object Structure
  property_count: 4
  slug: cloud-calling-audio-codec-priority-object-structure
- name: Cloud Calling Authentication Method Object Structure
  property_count: 0
  slug: cloud-calling-authentication-method-object-structure
- name: Cloud Calling Background Image Color Structure
  property_count: 0
  slug: cloud-calling-background-image-color-structure
- name: Cloud Calling Background Image Structure
  property_count: 0
  slug: cloud-calling-background-image-structure
- name: Cloud Calling Backlight Timer Object Device Structure
  property_count: 0
  slug: cloud-calling-backlight-timer-object-device-structure
- name: Cloud Calling Backlight Timer Object Structure
  property_count: 0
  slug: cloud-calling-backlight-timer-object-structure
- name: Cloud Calling Backlight Timer68 Xx Device Structure
  property_count: 0
  slug: cloud-calling-backlight-timer68-xx-device-structure
- name: Cloud Calling Backlight Timer68 Xx Structure
  property_count: 0
  slug: cloud-calling-backlight-timer68-xx-structure
- name: Cloud Calling Bluetooth Object Device Structure
  property_count: 2
  slug: cloud-calling-bluetooth-object-device-structure
- name: Cloud Calling Bluetooth Object Structure
  property_count: 5
  slug: cloud-calling-bluetooth-object-structure
- name: Cloud Calling Call Forward Expanded Soft Key Structure
  property_count: 0
  slug: cloud-calling-call-forward-expanded-soft-key-structure
- name: Cloud Calling Call History Method Structure
  property_count: 0
  slug: cloud-calling-call-history-method-structure
- name: Cloud Calling Comm Security Type Structure
  property_count: 0
  slug: cloud-calling-comm-security-type-structure
- name: Contact Center Acd Object Device Structure
  property_count: 2
  slug: contact-center-acd-object-device-structure
- name: Contact Center Acd Object Structure
  property_count: 2
  slug: contact-center-acd-object-structure
- name: Contact Center Activation States Structure
  property_count: 0
  slug: contact-center-activation-states-structure
- name: Contact Center Admin Batch Start Job Object Location Customizations Structure
  property_count: 3
  slug: contact-center-admin-batch-start-job-object-location-customizations-structure
- name: Contact Center Ata Dtmf Method Object Structure
  property_count: 0
  slug: contact-center-ata-dtmf-method-object-structure
- name: Contact Center Ata Dtmf Mode Object Structure
  property_count: 0
  slug: contact-center-ata-dtmf-mode-object-structure
- name: Contact Center Audio Codec Priority Object Device Structure
  property_count: 4
  slug: contact-center-audio-codec-priority-object-device-structure
- name: Contact Center Audio Codec Priority Object Structure
  property_count: 4
  slug: contact-center-audio-codec-priority-object-structure
- name: Contact Center Authentication Method Object Structure
  property_count: 0
  slug: contact-center-authentication-method-object-structure
- name: Contact Center Background Image Color Structure
  property_count: 0
  slug: contact-center-background-image-color-structure
- name: Contact Center Background Image Structure
  property_count: 0
  slug: contact-center-background-image-structure
- name: Contact Center Backlight Timer Object Device Structure
  property_count: 0
  slug: contact-center-backlight-timer-object-device-structure
- name: Contact Center Backlight Timer Object Structure
  property_count: 0
  slug: contact-center-backlight-timer-object-structure
- name: Contact Center Backlight Timer68 Xx Device Structure
  property_count: 0
  slug: contact-center-backlight-timer68-xx-device-structure
- name: Contact Center Backlight Timer68 Xx Structure
  property_count: 0
  slug: contact-center-backlight-timer68-xx-structure
- name: Contact Center Bluetooth Object Device Structure
  property_count: 2
  slug: contact-center-bluetooth-object-device-structure
- name: Contact Center Bluetooth Object Structure
  property_count: 5
  slug: contact-center-bluetooth-object-structure
- name: Contact Center Call Forward Expanded Soft Key Structure
  property_count: 0
  slug: contact-center-call-forward-expanded-soft-key-structure
- name: Contact Center Call History Method Structure
  property_count: 0
  slug: contact-center-call-history-method-structure
- name: Contact Center Comm Security Type Structure
  property_count: 0
  slug: contact-center-comm-security-type-structure
- name: Device Acd Object Device Structure
  property_count: 2
  slug: device-acd-object-device-structure
- name: Device Acd Object Structure
  property_count: 2
  slug: device-acd-object-structure
- name: Device Activation States Structure
  property_count: 0
  slug: device-activation-states-structure
- name: Device Admin Batch Start Job Object Location Customizations Structure
  property_count: 3
  slug: device-admin-batch-start-job-object-location-customizations-structure
- name: Device Ata Dtmf Method Object Structure
  property_count: 0
  slug: device-ata-dtmf-method-object-structure
- name: Device Ata Dtmf Mode Object Structure
  property_count: 0
  slug: device-ata-dtmf-mode-object-structure
- name: Device Audio Codec Priority Object Device Structure
  property_count: 4
  slug: device-audio-codec-priority-object-device-structure
- name: Device Audio Codec Priority Object Structure
  property_count: 4
  slug: device-audio-codec-priority-object-structure
- name: Device Authentication Method Object Structure
  property_count: 0
  slug: device-authentication-method-object-structure
- name: Device Background Image Color Structure
  property_count: 0
  slug: device-background-image-color-structure
- name: Device Background Image Structure
  property_count: 0
  slug: device-background-image-structure
- name: Device Backlight Timer Object Device Structure
  property_count: 0
  slug: device-backlight-timer-object-device-structure
- name: Device Backlight Timer Object Structure
  property_count: 0
  slug: device-backlight-timer-object-structure
- name: Device Backlight Timer68 Xx Device Structure
  property_count: 0
  slug: device-backlight-timer68-xx-device-structure
- name: Device Backlight Timer68 Xx Structure
  property_count: 0
  slug: device-backlight-timer68-xx-structure
- name: Device Bluetooth Object Device Structure
  property_count: 2
  slug: device-bluetooth-object-device-structure
- name: Device Bluetooth Object Structure
  property_count: 5
  slug: device-bluetooth-object-structure
- name: Device Call Forward Expanded Soft Key Structure
  property_count: 0
  slug: device-call-forward-expanded-soft-key-structure
- name: Device Call History Method Structure
  property_count: 0
  slug: device-call-history-method-structure
- name: Device Comm Security Type Structure
  property_count: 0
  slug: device-comm-security-type-structure
- name: Meeting Acd Object Device Structure
  property_count: 2
  slug: meeting-acd-object-device-structure
- name: Meeting Acd Object Structure
  property_count: 2
  slug: meeting-acd-object-structure
- name: Meeting Activation States Structure
  property_count: 0
  slug: meeting-activation-states-structure
- name: Meeting Admin Batch Start Job Object Location Customizations Structure
  property_count: 3
  slug: meeting-admin-batch-start-job-object-location-customizations-structure
- name: Meeting Ata Dtmf Method Object Structure
  property_count: 0
  slug: meeting-ata-dtmf-method-object-structure
- name: Meeting Ata Dtmf Mode Object Structure
  property_count: 0
  slug: meeting-ata-dtmf-mode-object-structure
- name: Meeting Audio Codec Priority Object Device Structure
  property_count: 4
  slug: meeting-audio-codec-priority-object-device-structure
- name: Meeting Audio Codec Priority Object Structure
  property_count: 4
  slug: meeting-audio-codec-priority-object-structure
- name: Meeting Authentication Method Object Structure
  property_count: 0
  slug: meeting-authentication-method-object-structure
- name: Meeting Background Image Color Structure
  property_count: 0
  slug: meeting-background-image-color-structure
- name: Meeting Background Image Structure
  property_count: 0
  slug: meeting-background-image-structure
- name: Meeting Backlight Timer Object Device Structure
  property_count: 0
  slug: meeting-backlight-timer-object-device-structure
- name: Meeting Backlight Timer Object Structure
  property_count: 0
  slug: meeting-backlight-timer-object-structure
- name: Meeting Backlight Timer68 Xx Device Structure
  property_count: 0
  slug: meeting-backlight-timer68-xx-device-structure
- name: Meeting Backlight Timer68 Xx Structure
  property_count: 0
  slug: meeting-backlight-timer68-xx-structure
- name: Meeting Bluetooth Object Device Structure
  property_count: 2
  slug: meeting-bluetooth-object-device-structure
- name: Meeting Bluetooth Object Structure
  property_count: 5
  slug: meeting-bluetooth-object-structure
- name: Meeting Call Forward Expanded Soft Key Structure
  property_count: 0
  slug: meeting-call-forward-expanded-soft-key-structure
- name: Meeting Call History Method Structure
  property_count: 0
  slug: meeting-call-history-method-structure
- name: Meeting Comm Security Type Structure
  property_count: 0
  slug: meeting-comm-security-type-structure
- name: Messaging Acd Object Device Structure
  property_count: 2
  slug: messaging-acd-object-device-structure
- name: Messaging Acd Object Structure
  property_count: 2
  slug: messaging-acd-object-structure
- name: Messaging Activation States Structure
  property_count: 0
  slug: messaging-activation-states-structure
- name: Messaging Admin Batch Start Job Object Location Customizations Structure
  property_count: 3
  slug: messaging-admin-batch-start-job-object-location-customizations-structure
- name: Messaging Ata Dtmf Method Object Structure
  property_count: 0
  slug: messaging-ata-dtmf-method-object-structure
- name: Messaging Ata Dtmf Mode Object Structure
  property_count: 0
  slug: messaging-ata-dtmf-mode-object-structure
- name: Messaging Audio Codec Priority Object Device Structure
  property_count: 4
  slug: messaging-audio-codec-priority-object-device-structure
- name: Messaging Audio Codec Priority Object Structure
  property_count: 4
  slug: messaging-audio-codec-priority-object-structure
- name: Messaging Authentication Method Object Structure
  property_count: 0
  slug: messaging-authentication-method-object-structure
- name: Messaging Background Image Color Structure
  property_count: 0
  slug: messaging-background-image-color-structure
- name: Messaging Background Image Structure
  property_count: 0
  slug: messaging-background-image-structure
- name: Messaging Backlight Timer Object Device Structure
  property_count: 0
  slug: messaging-backlight-timer-object-device-structure
- name: Messaging Backlight Timer Object Structure
  property_count: 0
  slug: messaging-backlight-timer-object-structure
- name: Messaging Backlight Timer68 Xx Device Structure
  property_count: 0
  slug: messaging-backlight-timer68-xx-device-structure
- name: Messaging Backlight Timer68 Xx Structure
  property_count: 0
  slug: messaging-backlight-timer68-xx-structure
- name: Messaging Bluetooth Object Device Structure
  property_count: 2
  slug: messaging-bluetooth-object-device-structure
- name: Messaging Bluetooth Object Structure
  property_count: 5
  slug: messaging-bluetooth-object-structure
- name: Messaging Call Forward Expanded Soft Key Structure
  property_count: 0
  slug: messaging-call-forward-expanded-soft-key-structure
- name: Messaging Call History Method Structure
  property_count: 0
  slug: messaging-call-history-method-structure
- name: Messaging Comm Security Type Structure
  property_count: 0
  slug: messaging-comm-security-type-structure
- name: Ucm Acd Object Device Structure
  property_count: 2
  slug: ucm-acd-object-device-structure
- name: Ucm Acd Object Structure
  property_count: 2
  slug: ucm-acd-object-structure
- name: Ucm Activation States Structure
  property_count: 0
  slug: ucm-activation-states-structure
- name: Ucm Admin Batch Start Job Object Location Customizations Structure
  property_count: 3
  slug: ucm-admin-batch-start-job-object-location-customizations-structure
- name: Ucm Ata Dtmf Method Object Structure
  property_count: 0
  slug: ucm-ata-dtmf-method-object-structure
- name: Ucm Ata Dtmf Mode Object Structure
  property_count: 0
  slug: ucm-ata-dtmf-mode-object-structure
- name: Ucm Audio Codec Priority Object Device Structure
  property_count: 4
  slug: ucm-audio-codec-priority-object-device-structure
- name: Ucm Audio Codec Priority Object Structure
  property_count: 4
  slug: ucm-audio-codec-priority-object-structure
- name: Ucm Authentication Method Object Structure
  property_count: 0
  slug: ucm-authentication-method-object-structure
- name: Ucm Background Image Color Structure
  property_count: 0
  slug: ucm-background-image-color-structure
- name: Ucm Background Image Structure
  property_count: 0
  slug: ucm-background-image-structure
- name: Ucm Backlight Timer Object Device Structure
  property_count: 0
  slug: ucm-backlight-timer-object-device-structure
- name: Ucm Backlight Timer Object Structure
  property_count: 0
  slug: ucm-backlight-timer-object-structure
- name: Ucm Backlight Timer68 Xx Device Structure
  property_count: 0
  slug: ucm-backlight-timer68-xx-device-structure
- name: Ucm Backlight Timer68 Xx Structure
  property_count: 0
  slug: ucm-backlight-timer68-xx-structure
- name: Ucm Bluetooth Object Device Structure
  property_count: 2
  slug: ucm-bluetooth-object-device-structure
- name: Ucm Bluetooth Object Structure
  property_count: 5
  slug: ucm-bluetooth-object-structure
- name: Ucm Call Forward Expanded Soft Key Structure
  property_count: 0
  slug: ucm-call-forward-expanded-soft-key-structure
- name: Ucm Call History Method Structure
  property_count: 0
  slug: ucm-call-history-method-structure
- name: Ucm Comm Security Type Structure
  property_count: 0
  slug: ucm-comm-security-type-structure
- name: Webex Structure
  property_count: 0
  slug: webex-structure
- name: Wholesale Acd Object Device Structure
  property_count: 2
  slug: wholesale-acd-object-device-structure
- name: Wholesale Acd Object Structure
  property_count: 2
  slug: wholesale-acd-object-structure
- name: Wholesale Activation States Structure
  property_count: 0
  slug: wholesale-activation-states-structure
- name: Wholesale Admin Batch Start Job Object Location Customizations Structure
  property_count: 3
  slug: wholesale-admin-batch-start-job-object-location-customizations-structure
- name: Wholesale Ata Dtmf Method Object Structure
  property_count: 0
  slug: wholesale-ata-dtmf-method-object-structure
- name: Wholesale Ata Dtmf Mode Object Structure
  property_count: 0
  slug: wholesale-ata-dtmf-mode-object-structure
- name: Wholesale Audio Codec Priority Object Device Structure
  property_count: 4
  slug: wholesale-audio-codec-priority-object-device-structure
- name: Wholesale Audio Codec Priority Object Structure
  property_count: 4
  slug: wholesale-audio-codec-priority-object-structure
- name: Wholesale Authentication Method Object Structure
  property_count: 0
  slug: wholesale-authentication-method-object-structure
- name: Wholesale Background Image Color Structure
  property_count: 0
  slug: wholesale-background-image-color-structure
- name: Wholesale Background Image Structure
  property_count: 0
  slug: wholesale-background-image-structure
- name: Wholesale Backlight Timer Object Device Structure
  property_count: 0
  slug: wholesale-backlight-timer-object-device-structure
- name: Wholesale Backlight Timer Object Structure
  property_count: 0
  slug: wholesale-backlight-timer-object-structure
- name: Wholesale Backlight Timer68 Xx Device Structure
  property_count: 0
  slug: wholesale-backlight-timer68-xx-device-structure
- name: Wholesale Backlight Timer68 Xx Structure
  property_count: 0
  slug: wholesale-backlight-timer68-xx-structure
- name: Wholesale Bluetooth Object Device Structure
  property_count: 2
  slug: wholesale-bluetooth-object-device-structure
- name: Wholesale Bluetooth Object Structure
  property_count: 5
  slug: wholesale-bluetooth-object-structure
- name: Wholesale Call Forward Expanded Soft Key Structure
  property_count: 0
  slug: wholesale-call-forward-expanded-soft-key-structure
- name: Wholesale Call History Method Structure
  property_count: 0
  slug: wholesale-call-history-method-structure
- name: Wholesale Comm Security Type Structure
  property_count: 0
  slug: wholesale-comm-security-type-structure
jsonld:
- class_count: 5
  name: Webex Admin Context
  property_count: 9
  slug: webex-admin-context
- class_count: 5
  name: Webex Broadworks Context
  property_count: 9
  slug: webex-broadworks-context
- class_count: 5
  name: Webex Cloud Context
  property_count: 9
  slug: webex-cloud-context
- class_count: 5
  name: Webex Contact Context
  property_count: 9
  slug: webex-contact-context
- class_count: 120
  name: Webex Context
  property_count: 246
  slug: webex-context
- class_count: 5
  name: Webex Device Context
  property_count: 9
  slug: webex-device-context
- class_count: 5
  name: Webex Meeting Context
  property_count: 9
  slug: webex-meeting-context
- class_count: 5
  name: Webex Messaging Context
  property_count: 9
  slug: webex-messaging-context
- class_count: 5
  name: Webex Ucm Context
  property_count: 9
  slug: webex-ucm-context
- class_count: 5
  name: Webex Wholesale Context
  property_count: 9
  slug: webex-wholesale-context
layout: provider
modified: '2026-09-16'
name: Webex
nav: Providers
network: true
overview: 'Webex publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 198 APIs, including Address Book API, Admin Audit Events API, Agent Personal Greeting Files API, and 195 more. Tagged areas include Calling, Collaboration, Communications, Enterprise, and Messaging.


  The Webex catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 10 JSON-LD contexts, and 3 Spectral governance rulesets.


  Webex''s developer surface includes changelog, authentication, developer portal, getting-started guide, engineering blog, support, and 62 more developer resources.'
plans:
- name: Webex Plans Pricing
  plan_count: 3
  slug: webex-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: Webex Rate Limits
  slug: webex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Webex — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: webex-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Webex API Rules
  rule_count: 56
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 20
  slug: webex-rules
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Webex API Rules
  rule_count: 40
  severity_counts:
    error: 9
    hint: 0
    info: 7
    warn: 24
  slug: webex-spectral-rules
scopes:
- name: Webex Scopes
  scope_count: 1
  slug: webex-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 59.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.95
  coverage:
    artifact_dirs: 49
    catalog_earned: 71.8
    catalog_earned_first_party: 8.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 73.0
    developer_ergonomics: 68.0
    discoverability: 80.4
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 65.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 7
      marker_coverage: 99.5
      total: 198
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/webex/webex-2026-06-20T201328.png
security:
- kind: authentication
  name: Webex Authentication
  slug: webex-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Webex Domain Security
  slug: webex-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 4
skills:
- name: webex-create-and-manage-report
  slug: webex-create-and-manage-report
  url: https://artifacts.apis.io/webex/skills/webex-create-and-manage-report.md
- name: webex-create-device-and-fetch-details
  slug: webex-create-device-and-fetch-details
  url: https://artifacts.apis.io/webex/skills/webex-create-device-and-fetch-details.md
- name: webex-list-and-get-user
  slug: webex-list-and-get-user
  url: https://artifacts.apis.io/webex/skills/webex-list-and-get-user.md
- name: webex-manage-person
  slug: webex-manage-person
  url: https://artifacts.apis.io/webex/skills/webex-manage-person.md
slug: webex
tags:
- Calling
- Collaboration
- Communications
- Enterprise
- Messaging
- Video Conferencing
use_cases:
- description: Automate room creation, messaging workflows, and team management using the Messaging API.
  name: Collaboration Automation
- description: Integrate Webex meeting scheduling into CRM, calendar, or project management applications.
  name: Meeting Scheduling Integration
- description: Build intelligent chatbots that respond to user commands and integrate with business systems.
  name: Custom Bot Development
- description: Programmatically configure contact center queues, routing strategies, and agent assignments.
  name: Contact Center Automation
- description: Automate user provisioning, license assignment, and calling configuration at scale.
  name: Unified Communications Administration
- description: Use webhooks to trigger business workflows when messages are sent, meetings start, or rooms change.
  name: Event-Driven Workflows
website: https://webex.com
---
