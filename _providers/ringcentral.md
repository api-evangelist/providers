---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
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
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 245
  human_in_the_loop: 45
  name: RingCentral Agentic Access
  operation_count: 487
  slug: ringcentral-agentic-access
  summary_line: 487 operations · 245 acting · 45 human-in-the-loop
api_count: 2
apis:
- description: The RingCentral Team Messaging API enables developers to build chatbots, send notifications, and create add-ins within RingCentral Team Messaging (formerly Glip). It supports posting messages, managin
  name: RingCentral Team Messaging API
  slug: ringcentral-team-messaging-api
- description: 'The RingCentral Video API powers high-quality, secure video meetings in the browser without requiring a downloaded app. It exposes endpoints for scheduling meetings, joining/embedding video sessions, '
  name: RingCentral Video API
  slug: ringcentral-video-api
- description: The RingCentral Data API helps customers manage and ensure regulatory compliance with call data, message data, and video recordings, supporting bulk export, archival, and supervisory retrieval workflo
  name: RingCentral Data API
  slug: ringcentral-data-api
- description: The RingCentral Audio and Video AI API exposes speech-to-text, summarization, and conversational analytics on call and meeting media, enabling developers to extract transcripts, action items, and insi
  name: RingCentral Audio and Video AI API
  slug: ringcentral-ai-api
- description: The RingCentral Call Analytics API exposes aggregated metrics, KPIs, and reporting endpoints for inbound and outbound calling activity at the user, queue, department, and account levels.
  name: RingCentral Call Analytics API
  slug: ringcentral-call-analytics-api
- description: The RingCentral Voicemail API enables retrieval, playback, and management of voicemail messages, including transcripts, attachments, and read/unread state.
  name: RingCentral Voicemail API
  slug: ringcentral-voicemail-api
- description: The RingCentral Provisioning API supports account, extension, user, phone-number, device, and role lifecycle operations needed to programmatically onboard, configure, and manage RingCentral tenants.
  name: RingCentral Provisioning API
  slug: ringcentral-provisioning-api
- description: The RingCentral Webhooks and Subscriptions API delivers event notifications (telephony, messaging, presence, account, etc.) to subscriber endpoints via webhooks or PubNub channels.
  name: RingCentral Webhooks and Subscriptions API
  slug: ringcentral-webhooks-api
- description: The RingCentral Contact Center (RingCX) API provides programmatic access to omnichannel contact-center capabilities including agent state, queues, routing, real-time and historical reporting, and skil
  name: RingCentral Contact Center API
  slug: ringcentral-contact-center-api
- description: The RingCentral Events API supports the lifecycle of large-scale virtual and hybrid events including event creation, registration, sessions, sponsors, attendees, and reporting.
  name: RingCentral Events API
  slug: ringcentral-events-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Adaptive Cards API from RingCentral — 2 operation(s) for adaptive cards.
  name: RingCentral Adaptive Cards API
  phrasing_intents:
  - id: createGlipAdaptiveCardNew
    intent: Post an adaptive card to a chat
    question: How do I post a rich adaptive card into a team chat?
  - id: getGlipAdaptiveCardNew
    intent: Get an adaptive card
    question: How do I fetch an adaptive card by its ID?
  - id: updateGlipAdaptiveCardNew
    intent: Update an adaptive card
    question: How do I change the text or actions on an existing adaptive card?
  - id: deleteGlipAdaptiveCardNew
    intent: Delete an adaptive card
    question: How do I remove an adaptive card from a chat?
  phrasing_ops: 4
  slug: ringcentral-adaptive-cards-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  conformant_ops: 1
  description: The API Info API from RingCentral — 2 operation(s) for api info.
  name: RingCentral API Info API
  phrasing_intents:
  - id: readAPIVersions
    intent: Get the current API versions
    question: Which API versions are currently available?
  - id: readAPIVersion
    intent: Get info for a specific API version
    question: What does the server report for a particular API version?
  phrasing_ops: 2
  slug: ringcentral-api-info-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: Conversational AI audio processing APIs
  name: RingCentral Audio API
  phrasing_intents:
  - id: caiEnrollmentsList
    intent: List enrolled speakers
    question: Which speakers have been enrolled for speaker identification?
  - id: caiEnrollmentsCreate
    intent: Enroll a speaker's voice
    question: How do I enroll a new speaker's voice for identification?
  - id: caiEnrollmentsGet
    intent: Check a speaker enrollment
    question: Has a speaker's enrollment finished?
  - id: caiEnrollmentsDelete
    intent: Delete a speaker enrollment
    question: How do I remove a speaker's enrollment?
  - id: caiEnrollmentsUpdate
    intent: Add audio to an existing enrollment
    question: Can I improve an existing speaker enrollment with more audio?
  - id: caiSpeechToText
    intent: Transcribe speech to text
    question: How do I transcribe an audio file to text?
  - id: caiSpeakerDiarize
    intent: Identify who spoke when
    question: Who said what in a call recording?
  - id: caiSpeakerIdentify
    intent: Identify speakers in an audio file
    question: How do I find out who spoke in an audio recording?
  phrasing_ops: 8
  slug: ringcentral-audio-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Audit Trail API from RingCentral — 1 operation(s) for audit trail.
  name: RingCentral Audit Trail API
  phrasing_intents:
  - id: auditTrailSearch
    intent: Search the account audit trail
    question: Who changed what in my account recently?
  phrasing_ops: 1
  slug: ringcentral-audit-trail-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Automatic Location Updates API from RingCentral — 21 operation(s) for automatic location updates.
  name: RingCentral Automatic Location Updates API
  phrasing_intents:
  - id: listEmergencyLocations
    intent: List company emergency response locations
    question: Which emergency response locations are set up for my company?
  - id: createEmergencyLocation
    intent: Add a company emergency response location
    question: How do I add a new emergency response location for the whole company?
  - id: readEmergencyLocation
    intent: Get a company emergency response location
    question: What address and status does a company emergency location have?
  - id: updateEmergencyLocation
    intent: Update a company emergency response location
    question: How do I change the address of a company emergency location?
  - id: deleteEmergencyLocation
    intent: Delete a company emergency response location
    question: How do I delete a company emergency response location?
  - id: getExtensionEmergencyLocations
    intent: List an extension's emergency locations
    question: Which emergency locations can a user choose from on their phone?
  - id: createExtensionEmergencyLocation
    intent: Add a personal emergency location for a user
    question: How do I add a personal emergency location for myself?
  - id: updateExtensionEmergencyLocation
    intent: Update a user's personal emergency location
    question: How do I change the address on a personal emergency location?
  phrasing_ops: 36
  slug: ringcentral-automatic-location-updates-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Bridge Management API from RingCentral — 5 operation(s) for bridge management.
  name: RingCentral Bridge Management API
  phrasing_intents:
  - id: createBridge
    intent: Create a video bridge
    question: How do I create a video bridge for a user?
  - id: getDefaultBridge
    intent: Get a user's default bridge
    question: What is the default bridge (PMI) for a user?
  - id: getBridgeByPstnPin
    intent: Find a bridge by PSTN PIN
    question: Can I find a bridge from the PSTN dial-in PIN?
  - id: getBridgeByWebPin
    intent: Find a bridge by web PIN or alias
    question: Can I find a bridge from its web PIN?
  - id: getBridge
    intent: Get a bridge
    question: How do I look up a bridge by its ID?
  - id: updateBridge
    intent: Update a bridge
    question: Can I rename a bridge or change its PIN?
  - id: deleteBridge
    intent: Delete a bridge
    question: How do I delete a video bridge?
  phrasing_ops: 7
  slug: ringcentral-bridge-management-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Business Analytics API from RingCentral — 2 operation(s) for business analytics.
  name: RingCentral Business Analytics API
  phrasing_intents:
  - id: analyticsCallsAggregationFetch
    intent: Get aggregated call counts for a time range
    question: How many calls did my account make in a given period?
  - id: analyticsCallsTimelineFetch
    intent: Get call counts over time intervals
    question: Can I see call volume as a time series?
  phrasing_ops: 2
  slug: ringcentral-business-analytics-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Business Hours API from RingCentral — 2 operation(s) for business hours.
  name: RingCentral Business Hours API
  phrasing_intents:
  - id: readCompanyBusinessHours
    intent: Get the company's business hours
    question: What are the company's business hours and after-hours schedule?
  - id: updateCompanyBusinessHours
    intent: Update the company's business hours
    question: How do I change the company's business hours?
  - id: readUserBusinessHours
    intent: Get a user's business hours
    question: What hours are set for a specific user?
  - id: updateUserBusinessHours
    intent: Update a user's business hours
    question: How do I set custom business hours for one user?
  phrasing_ops: 4
  slug: ringcentral-business-hours-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Calendar Events API from RingCentral — 3 operation(s) for calendar events.
  name: RingCentral Calendar Events API
  phrasing_intents:
  - id: readGlipEventsNew
    intent: List my calendar events
    question: What calendar events have I created?
  - id: createEventNew
    intent: Create a calendar event
    question: How do I schedule a new calendar event?
  - id: readEventNew
    intent: Get a calendar event
    question: How do I look up one calendar event by ID?
  - id: updateEventNew
    intent: Update a calendar event
    question: How do I change the time of an existing calendar event?
  - id: deleteEventNew
    intent: Delete a calendar event
    question: How do I remove a calendar event I no longer need?
  - id: listGroupEventsNew
    intent: List a group's calendar events
    question: What events are scheduled in a team group?
  - id: createEventByGroupIdNew
    intent: Create a group calendar event
    question: How do I schedule an event in a team group?
  phrasing_ops: 7
  slug: ringcentral-calendar-events-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Call Blocking API from RingCentral — 3 operation(s) for call blocking.
  name: RingCentral Call Blocking API
  phrasing_intents:
  - id: readCallerBlockingSettings
    intent: Get a user's caller blocking settings
    question: Which callers and faxes are currently blocked on my account?
  - id: updateCallerBlockingSettings
    intent: Update caller blocking settings
    question: How do I block all calls and faxes from a specific caller?
  - id: listBlockedAllowedNumbers
    intent: List blocked and allowed phone numbers
    question: Which phone numbers are on my blocked list?
  - id: createBlockedAllowedNumber
    intent: Add a blocked or allowed phone number
    question: How do I block a specific phone number?
  - id: readBlockedAllowedNumber
    intent: Get a blocked or allowed number
    question: What number and label does a blocked number entry have?
  - id: updateBlockedAllowedNumber
    intent: Update a blocked or allowed number
    question: How do I change the label on a blocked number?
  - id: deleteBlockedAllowedNumber
    intent: Remove a blocked or allowed number
    question: How do I unblock a number I added by mistake?
  phrasing_ops: 7
  slug: ringcentral-call-blocking-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Call Control API from RingCentral — 21 operation(s) for call control.
  name: RingCentral Call Control API
  phrasing_intents:
  - id: createCallOutCallSession
    intent: Make an outbound call
    question: How do I dial a number from my RingCentral account programmatically?
  - id: createConferenceCallSession
    intent: Start a conference call
    question: How do I start a conference call session for my account?
  - id: readCallSessionStatus
    intent: Get a call session's status
    question: Is a call session still active or has it ended?
  - id: deleteCallSession
    intent: Drop a call session
    question: How do I hang up a call session I no longer need?
  - id: createCallPartyWithBringIn
    intent: Bring in an established SIP call
    question: How do I add an existing SIP call to a conference?
  - id: readCallPartyStatus
    intent: Get a party's status in a call
    question: Is a specific participant on a call still active?
  - id: deleteCallParty
    intent: Remove a party from a call
    question: How do I remove a participant from a call session?
  - id: updateCallParty
    intent: Mute or update a call party
    question: How do I mute a participant on a call?
  phrasing_ops: 24
  slug: ringcentral-call-control-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Call Forwarding API from RingCentral — 2 operation(s) for call forwarding.
  name: RingCentral Call Forwarding API
  phrasing_intents:
  - id: listForwardingNumbers
    intent: List call forwarding numbers
    question: Which phone numbers are set up for call forwarding on my extension?
  - id: createForwardingNumber
    intent: Add a call forwarding number
    question: How do I forward calls to a new phone number?
  - id: deleteForwardingNumbers
    intent: Delete several forwarding numbers at once
    question: Can I remove multiple forwarding numbers in one request?
  - id: readForwardingNumber
    intent: Get one forwarding number
    question: What phone number and label is a specific forwarding number?
  - id: updateForwardingNumber
    intent: Update a forwarding number
    question: How do I change the phone number a forwarding number points to?
  - id: deleteForwardingNumber
    intent: Delete one forwarding number
    question: How do I stop forwarding calls to a single number?
  phrasing_ops: 6
  slug: ringcentral-call-forwarding-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Call Handling Rules API from RingCentral — 5 operation(s) for call handling rules.
  name: RingCentral Call Handling Rules API
  phrasing_intents:
  - id: listCompanyAnsweringRules
    intent: List company answering rules
    question: What call handling rules are set up at the company level?
  - id: createCompanyAnsweringRule
    intent: Create a company answering rule
    question: How do I forward calls to an operator during business hours for the whole company?
  - id: readCompanyAnsweringRule
    intent: Get a company answering rule
    question: What does a specific company answering rule do?
  - id: updateCompanyAnsweringRule
    intent: Update a company answering rule
    question: Can I change the schedule of an existing company answering rule?
  - id: deleteCompanyAnsweringRule
    intent: Delete a company answering rule
    question: How do I remove a custom company answering rule?
  - id: getForwardAllCompanyCalls
    intent: Check forward-all-company-calls setting
    question: Is forward-all-company-calls enabled for the account?
  - id: updateForwardAllCompanyCalls
    intent: Turn forward-all-company-calls on or off
    question: How do I turn on forward-all-company-calls for the whole account?
  - id: listAnsweringRules
    intent: List an extension's answering rules
    question: What call handling rules does a particular extension have?
  phrasing_ops: 12
  slug: ringcentral-call-handling-rules-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The RingCentral Call Log API provides historical call data, recordings, and synchronization endpoints used to power analytics, billing, and compliance retention systems.
  name: RingCentral Call Log API
  phrasing_intents:
  - id: readCompanyCallLog
    intent: List company call records
    question: Can I pull the company's call history for a date range?
  - id: readCompanyCallRecord
    intent: Get a company call record
    question: How do I look up one company call record by ID?
  - id: syncAccountCallLog
    intent: Sync company call log
    question: How do I sync the company's call log with a sync token?
  - id: listCompanyActiveCalls
    intent: List active company calls
    question: Which calls are still in progress company-wide?
  - id: readUserCallLog
    intent: List a user's call records
    question: Can I see one user's call history?
  - id: deleteUserCallLog
    intent: Delete a user's call records
    question: How do I clear a user's call history?
  - id: readUserCallRecord
    intent: Get a user's call record
    question: How do I fetch one call record for a user?
  - id: syncUserCallLog
    intent: Sync a user's call log
    question: How do I sync one user's call log with a sync token?
  phrasing_ops: 9
  slug: ringcentral-call-log-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Call Monitoring Groups API from RingCentral — 4 operation(s) for call monitoring groups.
  name: RingCentral Call Monitoring Groups API
  phrasing_intents:
  - id: listCallMonitoringGroups
    intent: List call monitoring groups
    question: Which call monitoring groups exist in my account?
  - id: createCallMonitoringGroup
    intent: Create a call monitoring group
    question: How do I create a new group for call monitoring?
  - id: updateCallMonitoringGroup
    intent: Rename a call monitoring group
    question: Can I rename an existing call monitoring group?
  - id: deleteCallMonitoringGroup
    intent: Delete a call monitoring group
    question: How do I remove a call monitoring group?
  - id: updateCallMonitoringGroupList
    intent: Add, update or remove members of a call monitoring group
    question: How do I add several extensions to a call monitoring group at once?
  - id: listCallMonitoringGroupMembers
    intent: List members of a call monitoring group
    question: Who are the members of a call monitoring group?
  phrasing_ops: 6
  slug: ringcentral-call-monitoring-groups-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Call Queues API from RingCentral — 8 operation(s) for call queues.
  name: RingCentral Call Queues API
  phrasing_intents:
  - id: listCallQueues
    intent: List call queues
    question: Which call queues exist in my account?
  - id: readCallQueueInfo
    intent: Get a call queue's details
    question: What are the basic details of a call queue?
  - id: updateCallQueueInfo
    intent: Update a call queue's details
    question: Can I rename a call queue or change its status?
  - id: assignMultipleCallQueueMembers
    intent: Add or remove several members from a call queue
    question: How do I add a batch of agents to a call queue?
  - id: listCallQueueMembers
    intent: List members of a call queue
    question: Who are the agents in a call queue?
  - id: listDepartmentMembers
    intent: List members of a legacy department (call queue)
    question: How do I see who is in a department, using the deprecated department endpoint?
  - id: assignMultipleDepartmentMembers
    intent: Add or remove several department members at once
    question: How do I bulk add or remove members using the deprecated department endpoint?
  - id: updateUserCallQueues
    intent: Replace the call queues a user is an agent in
    question: Is a call queue removed from a user's agent list if I leave it out of the update?
  phrasing_ops: 10
  slug: ringcentral-call-queues-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Call Recording Settings API from RingCentral — 5 operation(s) for call recording settings.
  name: RingCentral Call Recording Settings API
  phrasing_intents:
  - id: readCallRecordingSettings
    intent: Get call recording settings
    question: Which extensions are set to be recorded in my account?
  - id: updateCallRecordingSettings
    intent: Update call recording settings
    question: How do I turn on automatic call recording for my account?
  - id: listCallRecordingCustomGreetings
    intent: List custom call recording greetings
    question: What custom greetings are available for call recording?
  - id: deleteCallRecordingCustomGreetingList
    intent: Delete all custom call recording greetings
    question: How do I clear every custom greeting from call recording?
  - id: deleteCallRecordingCustomGreeting
    intent: Delete one custom call recording greeting
    question: How do I remove a single custom greeting from call recording?
  - id: updateCallRecordingExtensionList
    intent: Set which extensions are recorded
    question: How do I make sure only certain extensions are recorded?
  - id: listCallRecordingExtensions
    intent: List extensions set for call recording
    question: Which extensions are currently set to be recorded?
  phrasing_ops: 7
  slug: ringcentral-call-recording-settings-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Call Recordings API from RingCentral — 3 operation(s) for call recordings.
  name: RingCentral Call Recordings API
  phrasing_intents:
  - id: readCallRecordingContent
    intent: Download a call recording file
    question: How do I download the actual audio file of a recorded call?
  - id: deleteCompanyCallRecordings
    intent: Delete company call recordings
    question: How do I permanently remove several recorded calls from my company account?
  - id: readCallRecording
    intent: Get a call recording
    question: What details are stored for one recorded call?
  phrasing_ops: 3
  slug: ringcentral-call-recordings-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Chats API from RingCentral — 6 operation(s) for chats.
  name: RingCentral Chats API
  phrasing_intents:
  - id: listRecentChatsNew
    intent: List recent chats the user is in
    question: Which chats has the user been in recently?
  - id: listGlipChatsNew
    intent: List all chats the user is in
    question: What chats am I a member of?
  - id: readGlipChatNew
    intent: Get a chat by ID
    question: How do I look up a chat's details from its ID?
  - id: unfavoriteGlipChatNew
    intent: Remove a chat from favorites
    question: How do I unfavorite a chat I no longer need?
  - id: favoriteGlipChatNew
    intent: Add a chat to favorites
    question: How do I star a chat so it stays at the top?
  - id: listFavoriteChatsNew
    intent: List favorite chats
    question: Which chats have I marked as favorites?
  phrasing_ops: 6
  slug: ringcentral-chats-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Company API from RingCentral — 8 operation(s) for company.
  name: RingCentral Company API
  phrasing_intents:
  - id: getAccountInfoV2
    intent: Get account info (v2)
    question: What basic info does the v2 account endpoint return?
  - id: sendWelcomeEmailV2
    intent: Send a welcome email to a user
    question: How do I resend the welcome email to a confirmed account user?
  - id: sendActivationEmailV2
    intent: Send an activation email to a user
    question: How do I resend the activation email to an unconfirmed account user?
  - id: readAccountInfo
    intent: Get account info (v1)
    question: What does the v1 account endpoint return?
  - id: readAccountServiceInfo
    intent: Get an account's service plan and features
    question: Which service plan and features does an account have?
  - id: readAccountBusinessAddress
    intent: Get an account's business address
    question: Where is a company's business address on file?
  - id: updateAccountBusinessAddress
    intent: Update an account's business address
    question: How do I change a company's business address?
  - id: listContractedCountries
    intent: List countries a brand is contracted in
    question: In which countries is a given brand contracted?
  phrasing_ops: 9
  slug: ringcentral-company-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Compliance Exports API from RingCentral — 2 operation(s) for compliance exports.
  name: RingCentral Compliance Exports API
  phrasing_intents:
  - id: listDataExportTasksNew
    intent: List Glip data export tasks
    question: Which Glip data export tasks have been run for our company?
  - id: createDataExportTaskNew
    intent: Export Glip data for a time range
    question: How do I export all Glip messages posted between two dates?
  - id: readDataExportTaskNew
    intent: Get links to a Glip data export
    question: Where do I download the data from a Glip export task?
  phrasing_ops: 3
  slug: ringcentral-compliance-exports-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Contents API from RingCentral — 2 operation(s) for contents.
  name: RingCentral Contents API
  phrasing_intents:
  - id: socMsgListContents
    intent: List social messaging content
    question: How do I find social messages posted on a channel?
  - id: socMsgCreateContent
    intent: Post content to a social channel
    question: How do I reply to a social message on a channel?
  - id: socMsgGetContent
    intent: Get a social message
    question: How do I read the text of one social message?
  phrasing_ops: 3
  slug: ringcentral-contents-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Conversations API from RingCentral — 2 operation(s) for conversations.
  name: RingCentral Conversations API
  phrasing_intents:
  - id: listGlipConversationsNew
    intent: List team messaging conversations
    question: Which team messaging conversations am I a member of?
  - id: createGlipConversationNew
    intent: Create or open a team messaging conversation
    question: How do I start a group chat with a set of people?
  - id: readGlipConversationNew
    intent: Get a team messaging conversation
    question: Who are the members of a team messaging conversation?
  phrasing_ops: 3
  slug: ringcentral-conversations-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Custom Fields API from RingCentral — 2 operation(s) for custom fields.
  name: RingCentral Custom Fields API
  phrasing_intents:
  - id: listCustomFields
    intent: List custom fields on an account
    question: What custom fields have been created on my account?
  - id: createCustomField
    intent: Create a custom field
    question: How do I add a custom field to an account?
  - id: updateCustomField
    intent: Edit a custom contact field
    question: How do I rename a custom field on contacts?
  - id: deleteCustomField
    intent: Delete a custom field
    question: How do I remove a custom field from an account?
  phrasing_ops: 4
  slug: ringcentral-custom-fields-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Delegation Management API from RingCentral — 1 operation(s) for delegation management.
  name: RingCentral Delegation Management API
  phrasing_intents:
  - id: rcvListDelegators
    intent: List who can delegate meetings to a user
    question: Which users are allowed to create video meetings on behalf of this user?
  phrasing_ops: 1
  slug: ringcentral-delegation-management-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Device SIP Registration API from RingCentral — 1 operation(s) for device sip registration.
  name: RingCentral Device SIP Registration API
  phrasing_intents:
  - id: createSIPRegistration
    intent: Register a SIP device
    question: How do I register a softphone or WebPhone with SIP settings?
  phrasing_ops: 1
  slug: ringcentral-device-sip-registration-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Devices API from RingCentral — 8 operation(s) for devices.
  name: RingCentral Devices API
  phrasing_intents:
  - id: addDeviceToInventory
    intent: Add a customer-provided phone to inventory
    question: How do I add a BYOD phone to my account inventory?
  - id: deleteDeviceFromInventory
    intent: Delete unassigned devices from inventory
    question: How do I remove an unassigned phone from inventory?
  - id: removeLineJWSPublic
    intent: Remove a phone line from an extension
    question: How do I disconnect a phone line from an extension?
  - id: bulkAddDevicesV2
    intent: Add multiple BYOD devices
    question: How do I add many customer-provided phones to an account?
  - id: replaceDevicesJWSPublic
    intent: Swap a user's phone with another
    question: How do I swap a user's phone for a different device?
  - id: readDevice
    intent: Get a device's details
    question: What type and name is a particular device?
  - id: updateDevice
    intent: Update a device's details
    question: How do I rename a device or change its emergency address?
  - id: readDeviceSipInfo
    intent: Get a device's SIP information
    question: What SIP settings does a device use?
  phrasing_ops: 10
  slug: ringcentral-devices-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Extensions API from RingCentral — 5 operation(s) for extensions.
  name: RingCentral Extensions API
  phrasing_intents:
  - id: extensionBulkUpdate
    intent: Update many extensions at once
    question: How do I change settings on a batch of extensions in one request?
  - id: getExtensionBulkUpdateTask
    intent: Check a bulk extension update task
    question: Has my bulk extension update finished yet?
  - id: listUserTemplates
    intent: List user templates
    question: What user templates are available for my account?
  - id: readUserTemplate
    intent: Get a user template
    question: What settings does a particular user template contain?
  - id: listExtensions
    intent: List extensions
    question: Which extensions exist in my account?
  - id: createExtension
    intent: Create an extension
    question: How do I add a new user extension to my account?
  phrasing_ops: 6
  slug: ringcentral-extensions-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The External Contacts API from RingCentral — 6 operation(s) for external contacts.
  name: RingCentral External Contacts API
  phrasing_intents:
  - id: addressBookBulkUpload
    intent: Bulk upload contacts to multiple extensions
    question: Can I add hundreds of contacts to different extensions in one request?
  - id: getAddressBookBulkUploadTask
    intent: Check a bulk contact upload task
    question: Has my bulk contact upload finished?
  - id: listFavoriteContacts
    intent: List an extension's favorite contacts
    question: Which contacts has an extension flagged as favorite?
  - id: updateFavoriteContactList
    intent: Set an extension's favorite contacts
    question: How do I replace an extension's favorite contacts in one call?
  - id: listContacts
    intent: List a user's personal contacts
    question: What personal contacts are in a user's address book?
  - id: createContact
    intent: Add a personal contact to an extension
    question: How do I add a new contact to a user's personal address book?
  - id: readContact
    intent: Get personal contacts
    question: How do I look up my personal contacts by ID?
  - id: updateContact
    intent: Replace a personal contact's full record
    question: Can I overwrite a personal contact's whole record with a full update?
  phrasing_ops: 11
  slug: ringcentral-external-contacts-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The RingCentral Fax API enables developers to add programmable and customizable fax sending and receiving capabilities to applications, including multi-attachment support, scheduled delivery, and inbo
  name: RingCentral Fax API
  phrasing_intents:
  - id: createFaxMessage
    intent: Send a fax
    question: How do I send a fax to a phone number through RingCentral?
  - id: listFaxCoverPages
    intent: List fax cover pages
    question: Which fax cover pages are available for my extension?
  phrasing_ops: 2
  slug: ringcentral-fax-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Features API from RingCentral — 1 operation(s) for features.
  name: RingCentral Features API
  phrasing_intents:
  - id: readExtensionFeatures
    intent: Check which features an extension has access to
    question: Which features are available to a user on my account?
  phrasing_ops: 1
  slug: ringcentral-features-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Greetings API from RingCentral — 7 operation(s) for greetings.
  name: RingCentral Greetings API
  phrasing_intents:
  - id: readAccountGreetingContent
    intent: Get an account-level greeting file
    question: How do I download the recorded company greeting from RingCentral?
  - id: readGreetingContent
    intent: Get an extension-level greeting file
    question: How do I download the voicemail greeting of a specific user?
  - id: createCompanyGreeting
    intent: Create a company greeting
    question: Can I set a custom greeting for my whole company?
  - id: createCustomUserGreeting
    intent: Create a custom greeting for a user
    question: How do I record a personalized greeting for one extension user?
  - id: readCustomGreeting
    intent: Get one custom user greeting
    question: What language and answering rule does a particular user greeting use?
  - id: listStandardGreetings
    intent: List predefined standard greetings
    question: What standard greetings are available for a company greeting?
  - id: readStandardGreeting
    intent: Get a standard greeting
    question: How do I read the text of a predefined standard greeting?
  phrasing_ops: 7
  slug: ringcentral-greetings-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The High Volume SMS API from RingCentral — 7 operation(s) for high volume sms.
  name: RingCentral High Volume SMS API
  phrasing_intents:
  - id: aggregateA2PSMSStatuses
    intent: Count A2P SMS messages by status
    question: How many A2P text messages were sent or failed in a date range?
  - id: listA2PSMS
    intent: List A2P SMS messages
    question: Which text messages were sent to or from my A2P phone numbers last month?
  - id: readA2PSMS
    intent: Get an A2P SMS message
    question: What exactly did a single A2P text message say?
  - id: readA2PSMSOptOuts
    intent: List numbers opted out of A2P SMS
    question: Which phone numbers have opted out of receiving A2P texts?
  - id: addA2PSMSOptOuts
    intent: Opt numbers in or out of A2P SMS
    question: How do I stop A2P texts going to certain numbers?
  - id: createA2PSMS
    intent: Send A2P SMS in a batch
    question: How do I send a large batch of A2P text messages?
  - id: listA2PBatches
    intent: List A2P SMS message batches
    question: Which A2P text message batches have been sent?
  - id: readA2PBatch
    intent: Get an A2P SMS batch
    question: What is the status of a particular A2P SMS batch?
  phrasing_ops: 8
  slug: ringcentral-high-volume-sms-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: Historical webinar recordings management (host and admin interfaces)
  name: RingCentral Historical Recordings API
  phrasing_intents:
  - id: rcwHistoryAdminListRecordings
    intent: List a company's webinar recordings (admin)
    question: Which webinar recordings has my company created?
  - id: rcwHistoryAdminGetRecording
    intent: Get a webinar recording (admin)
    question: Can an admin fetch a webinar recording by ID?
  - id: rcwHistoryListRecordings
    intent: List my webinar recordings
    question: Which of my own webinar recordings exist?
  - id: rcwHistoryGetRecording
    intent: Get a webinar recording (host)
    question: Can I get the download link for a recording I hosted?
  - id: rcwHistoryGetRecordingDownload
    intent: Get a webinar recording download link
    question: How do I download a webinar recording?
  phrasing_ops: 5
  slug: ringcentral-historical-recordings-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: Historical webinars and sessions information
  name: RingCentral Historical Webinars API
  phrasing_intents:
  - id: rcwHistoryGetWebinar
    intent: Get a historical webinar
    question: How do I look up a past webinar by its ID?
  - id: rcwHistoryGetSession
    intent: Get a session of a historical webinar
    question: Can I fetch one session of a past webinar?
  - id: rcwHistoryListParticipants
    intent: List participants of a historical webinar session
    question: Who attended a past webinar session?
  - id: rcwHistoryGetParticipantInfo
    intent: Get my own historical webinar session info
    question: How do I see my own attendance record in a past webinar?
  - id: rcwHistoryListInvitees
    intent: List invitees of a historical webinar session
    question: Who were the co-hosts and panelists of a past webinar session?
  - id: rcwHistoryGetInvitee
    intent: Get one historical webinar session invitee
    question: How do I look up a single co-host or panelist from a past webinar?
  - id: rcwHistoryListAllCompanySessions
    intent: List historical webinar sessions across the company
    question: Which webinars did my whole company host last quarter?
  - id: rcwHistoryListAllSessions
    intent: List my historical webinar sessions
    question: What webinars has the current user hosted in the past?
  phrasing_ops: 8
  slug: ringcentral-historical-webinars-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Identities API from RingCentral — 2 operation(s) for identities.
  name: RingCentral Identities API
  phrasing_intents:
  - id: socMsgListIdentities
    intent: List social messaging identities
    question: Which social messaging identities are connected to my RingCentral account?
  - id: socMsgGetIdentity
    intent: Get a social messaging identity
    question: What are the details of one social messaging identity?
  phrasing_ops: 2
  slug: ringcentral-identities-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Incoming Webhooks API from RingCentral — 5 operation(s) for incoming webhooks.
  name: RingCentral Incoming Webhooks API
  phrasing_intents:
  - id: listGlipWebhooksNew
    intent: List team messaging webhooks
    question: Which webhooks are registered on my account for team messaging?
  - id: readGlipWebhookNew
    intent: Get a team messaging webhook
    question: What events does a specific team messaging webhook listen for?
  - id: deleteGlipWebhookNew
    intent: Delete a team messaging webhook
    question: How do I remove a team messaging webhook I no longer need?
  - id: activateGlipWebhookNew
    intent: Activate a team messaging webhook
    question: How do I turn a suspended team messaging webhook back on?
  - id: suspendGlipWebhookNew
    intent: Suspend a team messaging webhook
    question: How do I pause a team messaging webhook temporarily?
  - id: listGlipGroupWebhooksNew
    intent: List webhooks in a team messaging group
    question: Which webhooks are available to the current user in a group?
  - id: createGlipGroupWebhookNew
    intent: Create a team messaging webhook in a group
    question: How do I create a webhook that posts to a team messaging group?
  phrasing_ops: 7
  slug: ringcentral-incoming-webhooks-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: Conversational AI insight APIs
  name: RingCentral Insights API
  phrasing_intents:
  - id: caiAnalyzeInteraction
    intent: Get AI insights from a call or meeting
    question: How do I get a summary and emotion analysis of a recorded call?
  phrasing_ops: 1
  slug: ringcentral-insights-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Internal Contacts API from RingCentral — 4 operation(s) for internal contacts.
  name: RingCentral Internal Contacts API
  phrasing_intents:
  - id: listDirectoryEntries
    intent: List internal company directory contacts
    question: How do I list all internal company users across my federation?
  - id: readDirectoryEntry
    intent: Get one company directory contact
    question: What contact details are stored for a specific employee in the directory?
  - id: searchDirectoryEntries
    intent: Search company directory contacts
    question: How do I find employees by name or extension number?
  - id: readDirectoryFederation
    intent: Get company federation details
    question: Which accounts are in my company federation?
  phrasing_ops: 4
  slug: ringcentral-internal-contacts-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: External APIs to manage webinar invitees and invitations
  name: RingCentral Invitees API
  phrasing_intents:
  - id: rcwConfigUpdateInvitees
    intent: Add, update or delete session invitees in bulk
    question: How do I add co-hosts and panelists to a webinar session at once?
  - id: rcwConfigListInvitees
    intent: List invitees of a webinar session
    question: Who are the co-hosts and panelists on a webinar session?
  - id: rcwConfigGetInvitee
    intent: Get one session invitee
    question: What role does a specific invitee have on a webinar session?
  - id: rcwConfigUpdateInvitee
    intent: Change an invitee's role on a session
    question: How do I make a panelist a co-host on a webinar session?
  - id: rcwConfigDeleteInvitee
    intent: Remove an invitee from a webinar session
    question: How do I remove a co-host from a webinar session?
  phrasing_ops: 5
  slug: ringcentral-invitees-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The IVR API from RingCentral — 5 operation(s) for ivr.
  name: RingCentral IVR API
  phrasing_intents:
  - id: readIVRPromptContent
    intent: Download an IVR prompt's audio
    question: How do I download the audio file behind an IVR prompt?
  - id: listIvrPrompts
    intent: List IVR prompts in an account
    question: What IVR prompts are set up in my account?
  - id: createIVRPrompt
    intent: Upload an audio file as an IVR prompt
    question: How do I add a new IVR prompt with my own audio recording?
  - id: readIVRPrompt
    intent: Get an IVR prompt
    question: What are the details of one IVR prompt?
  - id: updateIVRPrompt
    intent: Rename or replace an IVR prompt
    question: Can I change the name of an IVR prompt?
  - id: deleteIVRPrompt
    intent: Delete an IVR prompt
    question: How do I remove an IVR prompt I no longer use?
  - id: readIVRMenuList
    intent: List IVR menus
    question: Which IVR menus are set up for my company?
  - id: createIVRMenu
    intent: Create an IVR menu
    question: How do I set up a new IVR menu with a prompt and actions?
  phrasing_ops: 10
  slug: ringcentral-ivr-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Meeting Recordings API from RingCentral — 2 operation(s) for meeting recordings.
  name: RingCentral Meeting Recordings API
  phrasing_intents:
  - id: getAccountRecordings
    intent: List all video recordings in an account
    question: How do I get every recorded meeting for an account?
  - id: getExtensionRecordings
    intent: List recordings for a user
    question: Which recordings are available to a specific user?
  phrasing_ops: 2
  slug: ringcentral-meeting-recordings-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Meetings History API from RingCentral — 2 operation(s) for meetings history.
  name: RingCentral Meetings History API
  phrasing_intents:
  - id: listVideoMeetings
    intent: List past video meetings
    question: How do I see the video meetings I've had?
  - id: getVideoMeeting
    intent: Get a past video meeting
    question: How do I look up one video meeting by its ID?
  phrasing_ops: 2
  slug: ringcentral-meetings-history-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: External interface to export user's messages
  name: RingCentral Message Exports API
  phrasing_intents:
  - id: createMessageStoreReport
    intent: Export all account messages for a time range
    question: How do I export every message in my account from the last 24 hours?
  - id: readMessageStoreReportTask
    intent: Check a message export task's status
    question: Has my message export finished yet?
  - id: readMessageStoreReportArchive
    intent: Download a finished message export
    question: Where do I download the message records after an export finishes?
  phrasing_ops: 3
  slug: ringcentral-message-exports-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Message Store API from RingCentral — 5 operation(s) for message store.
  name: RingCentral Message Store API
  phrasing_intents:
  - id: readMessageContent
    intent: Download a voicemail or fax attachment
    question: How do I download the audio of a voicemail attachment?
  - id: readMessageStoreConfiguration
    intent: Get the message store retention settings
    question: How long are voicemails and faxes kept in the message store?
  - id: updateMessageStoreConfiguration
    intent: Change the message store retention period
    question: Can I keep voicemails for longer than 30 days?
  - id: syncMessages
    intent: Sync messages from the message store
    question: How do I sync all my voicemails and faxes from the message store?
  - id: listMessages
    intent: List messages in an extension's mailbox
    question: Which voicemails and faxes are in my extension's mailbox?
  - id: deleteMessageByFilter
    intent: Delete messages by conversation ID or type
    question: How do I delete all voicemails from a conversation?
  - id: readMessage
    intent: Get a message by ID
    question: What are the details of one message in my mailbox?
  - id: updateMessage
    intent: Mark messages as read or unread
    question: How do I mark a voicemail as read?
  phrasing_ops: 10
  slug: ringcentral-message-store-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Multi-Site API from RingCentral — 5 operation(s) for multi-site.
  name: RingCentral Multi-Site API
  phrasing_intents:
  - id: listSites
    intent: List sites in an account
    question: Which sites are configured in my RingCentral account?
  - id: createSite
    intent: Create a site
    question: How do I add a new site to an account?
  - id: readSite
    intent: Get a site
    question: What are the details of one site in my account?
  - id: updateSite
    intent: Update a site's details
    question: How do I change the name or email of an existing site?
  - id: deleteSite
    intent: Delete a site
    question: How do I remove a site from an account?
  - id: assignMultipleSites
    intent: Assign several sites to an account
    question: How do I add or remove multiple sites from an account at once?
  - id: listSiteMembers
    intent: List members of a site
    question: Who are the members of a particular site?
  - id: readSiteIvrSettings
    intent: Get a site's IVR settings
    question: What IVR settings does a site have?
  phrasing_ops: 9
  slug: ringcentral-multi-site-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Notes API from RingCentral — 5 operation(s) for notes.
  name: RingCentral Notes API
  phrasing_intents:
  - id: listChatNotesNew
    intent: List notes in a chat
    question: What notes have been added to a team chat recently?
  - id: createChatNoteNew
    intent: Add a note to a chat
    question: How do I add a note to a team chat?
  - id: readUserNoteNew
    intent: Get a chat note
    question: Can I read a single note from a chat?
  - id: deleteNoteNew
    intent: Delete a chat note
    question: How do I delete a note from a team chat?
  - id: patchNoteNew
    intent: Edit a chat note
    question: Can I edit a note that was posted in a chat?
  - id: lockNoteNew
    intent: Lock a chat note for exclusive editing
    question: How do I lock a note so only one person edits it?
  - id: publishNoteNew
    intent: Publish a chat note to others
    question: How do I make a chat note visible to everyone?
  - id: unlockNoteNew
    intent: Unlock a chat note
    question: How do I unlock a note so others can edit it?
  phrasing_ops: 8
  slug: ringcentral-notes-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: Public OAuth 2.0 and OpenID Connect Resources
  name: RingCentral OAuth 2.0 / OpenID Connect API
  phrasing_intents:
  - id: getToken
    intent: Exchange an authorization code for tokens
    question: How do I get an access token after the user authorizes my app?
  - id: authorize
    intent: Start the OAuth authorization flow (GET)
    question: What URL do I send the user to for OAuth login?
  - id: authorize2
    intent: Start the OAuth authorization flow (POST)
    question: Can I send the OAuth authorization request body instead of a GET URL?
  - id: revokeToken
    intent: Revoke an access or refresh token
    question: How do I log a user out by revoking their refresh token?
  phrasing_ops: 4
  slug: ringcentral-oauth-2-0-openid-connect-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Pager Messages API from RingCentral — 1 operation(s) for pager messages.
  name: RingCentral Pager Messages API
  phrasing_intents:
  - id: createInternalTextMessage
    intent: Send an internal pager text message
    question: How do I send a text message to a colleague's pager?
  phrasing_ops: 1
  slug: ringcentral-pager-messages-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Paging Only Groups API from RingCentral — 3 operation(s) for paging only groups.
  name: RingCentral Paging Only Groups API
  phrasing_intents:
  - id: listPagingGroupUsers
    intent: List users allowed to page a group
    question: Who are the users allowed to page a paging-only group?
  - id: assignMultiplePagingGroupUsersDevices
    intent: Add or remove users and devices from a paging group
    question: How do I give paging access to new users on a group?
  - id: listPagingGroupDevices
    intent: List devices assigned to a paging group
    question: Which paging devices are assigned to a group?
  phrasing_ops: 3
  slug: ringcentral-paging-only-groups-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Phone Numbers API from RingCentral — 9 operation(s) for phone numbers.
  name: RingCentral Phone Numbers API
  phrasing_intents:
  - id: listAccountPhoneNumbersV2
    intent: List account phone numbers (v2)
    question: Which phone numbers are assigned to my account in the v2 API?
  - id: deleteNumbersFromInventoryV2
    intent: Delete numbers from inventory (v2)
    question: Can I remove numbers from inventory that are still in use on my account?
  - id: assignPhoneNumberV2
    intent: Assign a phone number (v2)
    question: How do I assign an inventory number as a company number in v2?
  - id: replacePhoneNumberV2
    intent: Replace a phone number (v2)
    question: How do I swap a temporary number for my main number when porting is done?
  - id: addNumbersToInventoryV2
    intent: Add numbers to inventory (v2)
    question: How do I add new numbers to inventory as unassigned?
  - id: getBulkAddTaskResultsV2
    intent: Get bulk add task results (v2)
    question: Did my bulk add of numbers to inventory succeed?
  - id: listExtensionPhoneNumbers
    intent: List an extension's phone numbers
    question: Which numbers does a specific extension use?
  - id: listAccountPhoneNumbers
    intent: List company phone numbers (v1)
    question: What company and extension numbers does my account have in the v1 API?
  phrasing_ops: 10
  slug: ringcentral-phone-numbers-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Posts API from RingCentral — 3 operation(s) for posts.
  name: RingCentral Posts API
  phrasing_intents:
  - id: createGlipFileNew
    intent: Post a file in team messaging
    question: How do I upload a file into a team chat group?
  - id: readGlipPostsNew
    intent: List posts in a chat
    question: What messages are in a chat?
  - id: createGlipPostNew
    intent: Post a message to a chat
    question: How do I send a message to a chat?
  - id: readGlipPostNew
    intent: Get a chat post
    question: What does a specific chat post say?
  - id: deleteGlipPostNew
    intent: Delete a chat post
    question: How do I delete a message from a chat?
  - id: patchGlipPostNew
    intent: Edit a chat post
    question: Can I edit a message I already posted in a chat?
  phrasing_ops: 6
  slug: ringcentral-posts-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: 'The RingCentral Presence API exposes real-time and historical presence/availability state for users and call queues, including DND, telephony state, and meeting status, with subscription-based change '
  name: RingCentral Presence API
  phrasing_intents:
  - id: readCallQueuePresence
    intent: Get presence of call queue members
    question: Which agents on a call queue are available right now?
  - id: updateCallQueuePresence
    intent: Update presence of call queue members
    question: How do I change the presence of several agents on a call queue at once?
  - id: readAccountPresence
    intent: Get presence of all extensions in an account
    question: What is the presence status of every extension in my account?
  - id: readExtensionCallQueuePresence
    intent: Get an agent's presence in their call queues
    question: Which call queues is a particular agent a member of, and what is their status in each?
  - id: updateExtensionCallQueuePresence
    intent: Update an agent's presence in call queues
    question: How do I make an agent available or unavailable in their call queues?
  - id: readUserPresenceStatus
    intent: Get presence status of one or more extensions
    question: Is a specific user on the phone, away or offline?
  - id: updateUserPresenceStatus
    intent: Update a user's presence status
    question: How do I set a user's presence status and status message?
  - id: readUnifiedPresence
    intent: Get unified presence for a user
    question: What is the unified presence status of a user?
  phrasing_ops: 9
  slug: ringcentral-presence-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Profile API from RingCentral — 2 operation(s) for profile.
  name: RingCentral Profile API
  phrasing_intents:
  - id: readTMCompanyInfoNew
    intent: Get a company's team messaging info
    question: What does the company record look like for team messaging?
  - id: readGlipPersonNew
    intent: Get a person's team messaging profile
    question: What does the user record look like for team messaging?
  phrasing_ops: 2
  slug: ringcentral-profile-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The RCM Meetings (Legacy) API from RingCentral — 13 operation(s) for rcm meetings (legacy).
  name: RingCentral RCM Meetings (Legacy) API
  phrasing_intents:
  - id: getAccountLockedSetting
    intent: See which meeting settings are locked on my account
    question: Which meeting settings on my account cannot be changed by users?
  - id: readAccountMeeting
    intent: Get details of an account-level meeting
    question: What are the details of a meeting scheduled at the account level?
  - id: listAccountMeetingRecordings
    intent: List recordings of meetings in my account
    question: Which meetings in my account have recordings?
  - id: createUserMeetingProfileImage
    intent: Upload a profile picture for user meetings
    question: How do I upload a profile photo for my user meetings?
  - id: listMeetings
    intent: List scheduled meetings for a user
    question: Which meetings are scheduled for a user in the future?
  - id: createMeeting
    intent: Schedule a new meeting
    question: How do I schedule a new meeting for a user?
  - id: getUserSetting
    intent: Get a user's meeting settings
    question: What meeting settings does a user have?
  - id: readMeeting
    intent: Get details of a user's meeting
    question: What are the details of a meeting a user scheduled?
  phrasing_ops: 18
  slug: ringcentral-rcm-meetings-legacy-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Regional Settings API from RingCentral — 9 operation(s) for regional settings.
  name: RingCentral Regional Settings API
  phrasing_intents:
  - id: listStates
    intent: List states of a country
    question: What states are available in a given country?
  - id: readState
    intent: Get a state by ID
    question: What are the details of a specific state?
  - id: listLocations
    intent: List phone locations in a state
    question: Which phone numbers are available in a state?
  - id: listLanguages
    intent: List supported languages
    question: Which languages does RingCentral support?
  - id: readLanguage
    intent: Get a language by ID
    question: What are the details of a specific language?
  - id: listTimezones
    intent: List timezones
    question: What timezones are available?
  - id: readTimezone
    intent: Get a timezone by ID
    question: What are the details of a specific timezone?
  - id: listCountries
    intent: List countries for calling
    question: Which countries can I call from?
  phrasing_ops: 9
  slug: ringcentral-regional-settings-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: External APIs for registrants management
  name: RingCentral Registrants API
  phrasing_intents:
  - id: rcwRegListRegistrants
    intent: List registrants of a webinar session
    question: Who has registered for my webinar session?
  - id: rcwRegCreateRegistrant
    intent: Register someone for a webinar session
    question: How do I register a new attendee for a webinar?
  - id: rcwRegGetRegistrant
    intent: Get one webinar registrant
    question: What are the details of a single webinar registrant?
  - id: rcwRegDeleteRegistrant
    intent: Cancel a webinar registrant
    question: How do I remove an attendee from a webinar?
  phrasing_ops: 4
  slug: ringcentral-registrants-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: External APIs for registration flow management
  name: RingCentral Registration Management API
  phrasing_intents:
  - id: rcwRegGetSession
    intent: Get a webinar registration session
    question: What are the details of a webinar registration session?
  - id: rcwRegUpdateSession
    intent: Update a webinar registration session
    question: How do I change the registration status of a webinar session?
  phrasing_ops: 2
  slug: ringcentral-registration-management-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The RingOut API from RingCentral — 2 operation(s) for ringout.
  name: RingCentral RingOut API
  phrasing_intents:
  - id: createRingOutCall
    intent: Call a number through a RingOut
    question: How do I make a RingOut call from my extension?
  - id: readRingOutCallStatus
    intent: Check a RingOut call's status
    question: Has my RingOut call connected yet?
  - id: deleteRingOutCall
    intent: Cancel a RingOut call
    question: Can I cancel a RingOut call before it connects?
  phrasing_ops: 3
  slug: ringcentral-ringout-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Role Management API from RingCentral — 10 operation(s) for role management.
  name: RingCentral Role Management API
  phrasing_intents:
  - id: listAssignedRoles
    intent: List roles assigned to the account
    question: Which roles have been assigned to my account?
  - id: listUserRoles
    intent: List user roles in the account
    question: What user roles exist in my account?
  - id: createCustomRole
    intent: Create a custom user role
    question: How do I create a custom role with its own permissions?
  - id: readDefaultRole
    intent: Get the account's default user role
    question: What is the default user role for my account?
  - id: updateDefaultUserRole
    intent: Set the account's default user role
    question: How do I change which role is the account default?
  - id: readUserRole
    intent: Get a user role
    question: What permissions does a particular user role grant?
  - id: updateUserRole
    intent: Update a user role
    question: How do I change the permissions on an existing user role?
  - id: deleteCustomRole
    intent: Delete a custom user role
    question: How do I remove a custom role I no longer use?
  phrasing_ops: 15
  slug: ringcentral-role-management-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The SCIM API from RingCentral — 8 operation(s) for scim.
  name: RingCentral SCIM API
  phrasing_intents:
  - id: scimListSchemas2
    intent: List SCIM schemas
    question: What SCIM schemas are supported by the provisioning service?
  - id: scimGetSchema2
    intent: Get a SCIM schema by URI
    question: How do I fetch the schema definition for a given URI?
  - id: scimSearchViaGet2
    intent: Search users via GET
    question: How do I find users by email with a GET request?
  - id: scimCreateUser2
    intent: Create a SCIM user
    question: How do I provision a new user through SCIM?
  - id: scimSearchViaPost2
    intent: Search users via POST
    question: How do I search users with a POST body filter?
  - id: scimGetUser2
    intent: Get a SCIM user
    question: How do I fetch one user by SCIM ID?
  - id: scimUpdateUser2
    intent: Replace a SCIM user
    question: How do I fully replace a user's details in SCIM?
  - id: scimDeleteUser2
    intent: Delete a SCIM user
    question: How do I remove a user from SCIM?
  phrasing_ops: 12
  slug: ringcentral-scim-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Site Administration API from RingCentral — 1 operation(s) for site administration.
  name: RingCentral Site Administration API
  phrasing_intents:
  - id: listAdministeredSites
    intent: List sites administered by a user
    question: Which sites is a given user an administrator of?
  - id: updateUserAdministeredSites
    intent: Update which sites a user administers
    question: How do I change which sites a user administers?
  phrasing_ops: 2
  slug: ringcentral-site-administration-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The RingCentral SMS API supports targeted and bulk SMS and MMS with deep insights and regulatory compliance built in. It supports sending and receiving messages, A2P 10DLC registration, message status
  name: RingCentral SMS API
  phrasing_intents:
  - id: createSMSMessage
    intent: Send an SMS text message
    question: How do I send a text message from my RingCentral number?
  - id: createMMS
    intent: Send an MMS with attachments
    question: How do I send a picture or video as a text message?
  phrasing_ops: 2
  slug: ringcentral-sms-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The SMS Templates API from RingCentral — 4 operation(s) for sms templates.
  name: RingCentral SMS Templates API
  phrasing_intents:
  - id: createCompanyMessageTemplate
    intent: Create a company text message template
    question: How do I add a company-wide text message template?
  - id: listCompanyMessageTemplates
    intent: List company text message templates
    question: Which company-wide text message templates are available?
  - id: updateCompanyMessageTemplate
    intent: Update a company text message template
    question: Can I change the text of an existing company template?
  - id: readCompanyMessageTemplate
    intent: Get a company text message template
    question: What does a specific company text message template contain?
  - id: deleteCompanyMessageTemplate
    intent: Delete a company text message template
    question: How do I remove a company-wide text message template?
  - id: createUserMessageTemplate
    intent: Create a personal text message template
    question: How do I save a personal text message template for myself?
  - id: listUserMessageTemplates
    intent: List a user's personal text message templates
    question: What personal text message templates does a user have?
  - id: updateUserMessageTemplate
    intent: Update a user's personal text message template
    question: Can I edit the text of a personal template I already made?
  phrasing_ops: 10
  slug: ringcentral-sms-templates-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: Conversational AI async job status
  name: RingCentral Status API
  phrasing_intents:
  - id: caiJobStatusGet
    intent: Check an asynchronous task's status
    question: Has my asynchronous AI task finished?
  phrasing_ops: 1
  slug: ringcentral-status-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: General interface to manage subscriptions
  name: RingCentral Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List my event subscriptions
    question: Which event subscriptions have I registered for my app?
  - id: createSubscription
    intent: Subscribe to platform events
    question: How do I get notified when events happen on the platform?
  - id: readSubscription
    intent: Get an event subscription
    question: What events and delivery mode does a specific subscription use?
  - id: updateSubscription
    intent: Change an event subscription
    question: Can I add more events to an existing subscription?
  - id: deleteSubscription
    intent: Cancel an event subscription
    question: How do I stop receiving event notifications for a subscription?
  - id: renewSubscription
    intent: Renew an event subscription
    question: Can I renew a subscription without resending the event filters?
  phrasing_ops: 6
  slug: ringcentral-subscriptions-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Tasks API from RingCentral — 3 operation(s) for tasks.
  name: RingCentral Tasks API
  phrasing_intents:
  - id: readTaskNew
    intent: Get a task by ID
    question: How do I look up a task's details when I know its ID?
  - id: deleteTaskNew
    intent: Delete a task
    question: How do I delete a task from a chat?
  - id: patchTaskNew
    intent: Update a task
    question: How do I change a task's due date or assignees?
  - id: completeTaskNew
    intent: Mark a task as complete
    question: How do I mark a task as completed in a chat?
  - id: listChatTasksNew
    intent: List tasks in a chat
    question: What tasks are assigned to a particular person in a chat?
  - id: createTaskNew
    intent: Create a task in a chat
    question: How do I assign a new task to several people in a chat?
  phrasing_ops: 6
  slug: ringcentral-tasks-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Teams API from RingCentral — 9 operation(s) for teams.
  name: RingCentral Teams API
  phrasing_intents:
  - id: readGlipEveryoneNew
    intent: Get the Everyone chat
    question: What does the Everyone chat include?
  - id: patchGlipEveryoneNew
    intent: Rename or redescribe the Everyone chat
    question: Can I rename the Everyone chat?
  - id: listGlipTeamsNew
    intent: List my Teams
    question: Which Teams am I a member of?
  - id: createGlipTeamNew
    intent: Create a Team
    question: How do I create a Team?
  - id: readGlipTeamNew
    intent: Get a Team
    question: What are the details of a Team?
  - id: deleteGlipTeamNew
    intent: Delete a Team
    question: How do I delete a Team?
  - id: patchGlipTeamNew
    intent: Rename or redescribe a Team
    question: Can I rename a Team?
  - id: removeGlipTeamMembersNew
    intent: Remove members from a Team
    question: How do I remove people from a Team?
  phrasing_ops: 13
  slug: ringcentral-teams-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: Conversational AI text processing APIs
  name: RingCentral Text API
  phrasing_intents:
  - id: caiSummarize
    intent: Summarize a segmented audio transcript
    question: How do I get a summary of a segmented audio transcript?
  - id: caiPunctuate
    intent: Add punctuation to plain text segments
    question: How do I add punctuation to a plain text transcript?
  phrasing_ops: 2
  slug: ringcentral-text-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The User Permissions API from RingCentral — 6 operation(s) for user permissions.
  name: RingCentral User Permissions API
  phrasing_intents:
  - id: readAuthorizationProfile
    intent: List a user's granted permissions
    question: Which permissions has a particular user been granted?
  - id: checkUserPermission
    intent: Check whether a permission is granted to a user
    question: Is a specific permission activated for a user?
  - id: listPermissions
    intent: List user permissions
    question: What user permissions can be assigned to extensions?
  - id: readPermission
    intent: Get a user permission by ID
    question: What does a particular user permission allow?
  - id: listPermissionCategories
    intent: List permission categories
    question: What categories group user permissions?
  - id: readPermissionCategory
    intent: Get a permission category by ID
    question: What permissions belong to a given category?
  phrasing_ops: 6
  slug: ringcentral-user-permissions-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The User Settings API from RingCentral — 9 operation(s) for user settings.
  name: RingCentral User Settings API
  phrasing_intents:
  - id: readScaledProfileImage
    intent: Get a scaled profile image
    question: Can I get a profile image at a specific size for an extension?
  - id: postBatchProvisionUsers
    intent: Create multiple user extensions
    question: Can I bulk-create user extensions with BYOD devices?
  - id: bulkDeleteUsersV2
    intent: Delete user extensions
    question: Can I delete several user extensions in one call?
  - id: readExtension
    intent: Get an extension's basic info
    question: What basic information is stored for a user extension?
  - id: updateExtension
    intent: Update a user extension's settings
    question: Can I change an extension's password or regional settings?
  - id: deleteExtension
    intent: Delete a user extension
    question: Can I delete a single user extension?
  - id: listExtensionGrants
    intent: List what an extension is granted to do
    question: Which extensions can I pick up calls on behalf of?
  - id: readConferencingSettings
    intent: Get an extension's conferencing settings
    question: Which conferencing number does an extension use by default?
  phrasing_ops: 17
  slug: ringcentral-user-settings-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: The Video Configuration API from RingCentral — 1 operation(s) for video configuration.
  name: RingCentral Video Configuration API
  phrasing_intents:
  - id: readUserVideoConfiguration
    intent: Get a user's video configuration
    question: What video settings does a user have configured?
  phrasing_ops: 1
  slug: ringcentral-video-configuration-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: General interface to manage webinar subscriptions
  name: RingCentral Webinar Subscriptions API
  phrasing_intents:
  - id: rcwN11sListSubscriptions
    intent: List webinar subscriptions
    question: Which webinar notifications am I subscribed to?
  - id: rcwN11sCreateSubscription
    intent: Subscribe to webinar notifications
    question: How do I get notified when a webinar starts or ends?
  - id: rcwN11sGetSubscription
    intent: Get a webinar subscription
    question: What events is a specific webinar subscription watching?
  - id: rcwN11sUpdateSubscription
    intent: Change a webinar subscription
    question: Can I narrow which webinar events a subscription receives?
  - id: rcwN11sDeleteSubscription
    intent: Cancel a webinar subscription
    question: How do I stop receiving webinar notifications?
  - id: rcwN11sRenewSubscription
    intent: Renew a webinar subscription
    question: Can I keep an existing webinar subscription active without resubscribing?
  phrasing_ops: 6
  slug: ringcentral-webinar-subscriptions-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: spec
  description: External APIs for webinar and session management
  name: RingCentral Webinars and Sessions API
  phrasing_intents:
  - id: rcwConfigCreateWebinar
    intent: Create a webinar
    question: How do I schedule a new webinar?
  - id: rcwConfigListWebinars
    intent: List my hosted webinars
    question: Which webinars have I hosted recently?
  - id: rcwConfigGetWebinar
    intent: Get a webinar
    question: What are the settings of one of my webinars?
  - id: rcwConfigUpdateWebinar
    intent: Update a webinar
    question: Can I rename a webinar or change its description?
  - id: rcwConfigDeleteWebinar
    intent: Delete a webinar
    question: Can I delete a webinar I no longer need?
  - id: rcwConfigCreateSession
    intent: Add a session to a webinar
    question: How do I schedule a session inside an existing webinar?
  - id: rcwConfigUpdateSession
    intent: Update a webinar session
    question: Can I reschedule a session or change its time zone?
  - id: rcwConfigGetSession
    intent: Get a webinar session
    question: What are the details of one session in a webinar?
  phrasing_ops: 11
  slug: ringcentral-webinars-and-sessions-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: declared
  description: The AI Conversation Expert API from RingCentral, for ai conversation expert.
  name: RingCentral AI Conversation Expert API
  slug: ringcentral-ai-conversation-expert-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: declared
  description: The Call Flip API from RingCentral, for call flip.
  name: RingCentral Call Flip API
  slug: ringcentral-call-flip-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: declared
  description: The Cost Centers API from RingCentral, for cost centers.
  name: RingCentral Cost Centers API
  slug: ringcentral-cost-centers-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: declared
  description: The Forwarding Targets API from RingCentral, for forwarding targets.
  name: RingCentral Forwarding Targets API
  slug: ringcentral-forwarding-targets-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: declared
  description: The Interaction Rules API from RingCentral, for interaction rules.
  name: RingCentral Interaction Rules API
  slug: ringcentral-interaction-rules-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: declared
  description: The Message Threads API from RingCentral, for message threads.
  name: RingCentral Message Threads API
  slug: ringcentral-message-threads-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: declared
  description: The MS Teams Direct Routing API from RingCentral, for ms teams direct routing.
  name: RingCentral MS Teams Direct Routing API
  slug: ringcentral-ms-teams-direct-routing-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: declared
  description: The OAuth and OIDC API from RingCentral, for oauth and oidc.
  name: RingCentral OAuth and OIDC API
  slug: ringcentral-oauth-and-oidc-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: declared
  description: The SMS Brands/Campaigns API from RingCentral, for sms brands/campaigns.
  name: RingCentral SMS Brands/Campaigns API
  slug: ringcentral-sms-brands-campaigns-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: declared
  description: The SMS Consents API from RingCentral, for sms consents.
  name: RingCentral SMS Consents API
  slug: ringcentral-sms-consents-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: declared
  description: The State-based Rules API from RingCentral, for state-based rules.
  name: RingCentral State-based Rules API
  slug: ringcentral-state-based-rules-api
- baseURL: https://platform.ringcentral.com
  baseurl_source: declared
  description: The States API from RingCentral, for states.
  name: RingCentral States API
  slug: ringcentral-states-api
arazzos:
- description: Send a high-volume A2P 10DLC SMS batch, poll it to completion, and aggregate delivery status counts.
  name: RingCentral Send an A2P SMS Batch and Reconcile Statuses
  slug: ringcentral-a2p-sms-batch-workflow
- description: Full-sync a user's recorded calls, keep the sync token for incremental runs, and download a call recording.
  name: RingCentral Sync the Call Log and Retrieve Recordings
  slug: ringcentral-call-log-recording-retrieval-workflow
- description: Run speech-to-text with speaker diarization on a recording, poll the async job, then summarize the resulting utterances.
  name: RingCentral Transcribe and Summarize a Call Recording
  slug: ringcentral-call-recording-intelligence-workflow
- description: Create a user extension, read it back to confirm provisioning state, and trigger the activation welcome email.
  name: RingCentral Provision a User Extension and Send the Welcome Email
  slug: ringcentral-extension-provisioning-workflow
- description: Request a bulk message store export for a date range, poll the async task to completion, and download the archive.
  name: RingCentral Export the Message Store for Compliance
  slug: ringcentral-message-store-export-workflow
- description: Read an extension's current presence and telephony state, then set the user status and do-not-disturb policy.
  name: RingCentral Read and Update User Presence
  slug: ringcentral-presence-update-workflow
- description: Place a two-legged RingOut call, poll both call legs to connected, and cancel the call if a leg never answers.
  name: RingCentral RingOut Click-to-Call with Status Tracking
  slug: ringcentral-ringout-click-to-call-workflow
- description: Send a fax with an attachment, poll the message store until it is delivered, and download the transmitted document.
  name: RingCentral Send a Fax and Retrieve the Sent Document
  slug: ringcentral-send-fax-confirm-delivery-workflow
- description: Send an SMS from an extension and poll the message store until it reaches a terminal delivery state.
  name: RingCentral Send an SMS and Track Its Delivery
  slug: ringcentral-send-sms-track-delivery-workflow
- description: Stand up a Team Messaging team, add people to it, post a message into the chat, and read the post back.
  name: RingCentral Create a Team, Add Members, and Post a Message
  slug: ringcentral-team-messaging-post-workflow
- description: Create an incoming webhook for a team, read its address, suspend and reactivate it, and delete it when retired.
  name: RingCentral Team Messaging Incoming Webhook Lifecycle
  slug: ringcentral-team-messaging-webhook-lifecycle-workflow
- description: Create a RingCentral Video bridge, read its join URI and Web PIN, resolve it by PIN, update its security, and delete it.
  name: RingCentral Create a Video Bridge and Manage Its Lifecycle
  slug: ringcentral-video-meeting-lifecycle-workflow
- description: List unread voicemail for an extension, read the message detail and transcript, download the audio, and mark it read.
  name: RingCentral Triage Unread Voicemail
  slug: ringcentral-voicemail-triage-workflow
- description: Create a webhook subscription for platform events, verify it, renew it before expiry, and tear it down.
  name: RingCentral Webhook Subscription Lifecycle
  slug: ringcentral-webhook-subscription-lifecycle-workflow
- description: Create a webinar, add a scheduled session to it, register an attendee, and read the registrant back for their join link.
  name: RingCentral Create a Webinar, Schedule a Session, and Register an Attendee
  slug: ringcentral-webinar-registration-workflow
artifact_total: 457
asyncapis:
- description: AsyncAPI 2.6 description of the asynchronous event surface exposed by the RingCentral Subscription API. RingCentral delivers events from the RingCentral platform to subscribers via two documented tran
  name: RingCentral Subscriptions and Event Notifications
  slug: ringcentral-subscriptions-asyncapi
collections:
- collection_type: postman
  name: RingCentral Adaptive Cards API
  slug: postman-ringcentral-adaptive-cards-api
- collection_type: postman
  name: RingCentral Adaptive Cards API Info API
  slug: postman-ringcentral-api-info-api
- collection_type: postman
  name: RingCentral Adaptive Cards Audio API
  slug: postman-ringcentral-audio-api
- collection_type: postman
  name: RingCentral Adaptive Cards Audit Trail API
  slug: postman-ringcentral-audit-trail-api
- collection_type: postman
  name: RingCentral Adaptive Cards Automatic Location Updates API
  slug: postman-ringcentral-automatic-location-updates-api
- collection_type: postman
  name: RingCentral Adaptive Cards Bridge Management API
  slug: postman-ringcentral-bridge-management-api
- collection_type: postman
  name: RingCentral Adaptive Cards Business Analytics API
  slug: postman-ringcentral-business-analytics-api
- collection_type: postman
  name: RingCentral Adaptive Cards Business Hours API
  slug: postman-ringcentral-business-hours-api
- collection_type: postman
  name: RingCentral Adaptive Cards Calendar Events API
  slug: postman-ringcentral-calendar-events-api
- collection_type: postman
  name: RingCentral Adaptive Cards Call Blocking API
  slug: postman-ringcentral-call-blocking-api
- collection_type: postman
  name: RingCentral Adaptive Cards Call Control API
  slug: postman-ringcentral-call-control-api
- collection_type: postman
  name: RingCentral Adaptive Cards Call Forwarding API
  slug: postman-ringcentral-call-forwarding-api
- collection_type: postman
  name: RingCentral Adaptive Cards Call Handling Rules API
  slug: postman-ringcentral-call-handling-rules-api
- collection_type: postman
  name: RingCentral Adaptive Cards Call Log API
  slug: postman-ringcentral-call-log-api
- collection_type: postman
  name: RingCentral Adaptive Cards Call Monitoring Groups API
  slug: postman-ringcentral-call-monitoring-groups-api
- collection_type: postman
  name: RingCentral Adaptive Cards Call Queues API
  slug: postman-ringcentral-call-queues-api
- collection_type: postman
  name: RingCentral Adaptive Cards Call Recording Settings API
  slug: postman-ringcentral-call-recording-settings-api
- collection_type: postman
  name: RingCentral Adaptive Cards Call Recordings API
  slug: postman-ringcentral-call-recordings-api
- collection_type: postman
  name: RingCentral Adaptive Cards Chats API
  slug: postman-ringcentral-chats-api
- collection_type: postman
  name: RingCentral Adaptive Cards Company API
  slug: postman-ringcentral-company-api
- collection_type: postman
  name: RingCentral Adaptive Cards Compliance Exports API
  slug: postman-ringcentral-compliance-exports-api
- collection_type: postman
  name: RingCentral Adaptive Cards Contents API
  slug: postman-ringcentral-contents-api
- collection_type: postman
  name: RingCentral Adaptive Cards Conversations API
  slug: postman-ringcentral-conversations-api
- collection_type: postman
  name: RingCentral Adaptive Cards Custom Fields API
  slug: postman-ringcentral-custom-fields-api
- collection_type: postman
  name: RingCentral Adaptive Cards Delegation Management API
  slug: postman-ringcentral-delegation-management-api
- collection_type: postman
  name: RingCentral Adaptive Cards Device SIP Registration API
  slug: postman-ringcentral-device-sip-registration-api
- collection_type: postman
  name: RingCentral Adaptive Cards Devices API
  slug: postman-ringcentral-devices-api
- collection_type: postman
  name: RingCentral Adaptive Cards Extensions API
  slug: postman-ringcentral-extensions-api
- collection_type: postman
  name: RingCentral Adaptive Cards External Contacts API
  slug: postman-ringcentral-external-contacts-api
- collection_type: postman
  name: RingCentral Adaptive Cards Fax API
  slug: postman-ringcentral-fax-api
- collection_type: postman
  name: RingCentral Adaptive Cards Features API
  slug: postman-ringcentral-features-api
- collection_type: postman
  name: RingCentral Adaptive Cards Greetings API
  slug: postman-ringcentral-greetings-api
- collection_type: postman
  name: RingCentral Adaptive Cards High Volume SMS API
  slug: postman-ringcentral-high-volume-sms-api
- collection_type: postman
  name: RingCentral Adaptive Cards Historical Recordings API
  slug: postman-ringcentral-historical-recordings-api
- collection_type: postman
  name: RingCentral Adaptive Cards Historical Webinars API
  slug: postman-ringcentral-historical-webinars-api
- collection_type: postman
  name: RingCentral Adaptive Cards Identities API
  slug: postman-ringcentral-identities-api
- collection_type: postman
  name: RingCentral Adaptive Cards Incoming Webhooks API
  slug: postman-ringcentral-incoming-webhooks-api
- collection_type: postman
  name: RingCentral Adaptive Cards Insights API
  slug: postman-ringcentral-insights-api
- collection_type: postman
  name: RingCentral Adaptive Cards Internal Contacts API
  slug: postman-ringcentral-internal-contacts-api
- collection_type: postman
  name: RingCentral Adaptive Cards Invitees API
  slug: postman-ringcentral-invitees-api
- collection_type: postman
  name: RingCentral Adaptive Cards IVR API
  slug: postman-ringcentral-ivr-api
- collection_type: postman
  name: RingCentral Adaptive Cards Meeting Recordings API
  slug: postman-ringcentral-meeting-recordings-api
- collection_type: postman
  name: RingCentral Adaptive Cards Meetings History API
  slug: postman-ringcentral-meetings-history-api
- collection_type: postman
  name: RingCentral Adaptive Cards Message Exports API
  slug: postman-ringcentral-message-exports-api
- collection_type: postman
  name: RingCentral Adaptive Cards Message Store API
  slug: postman-ringcentral-message-store-api
- collection_type: postman
  name: RingCentral Adaptive Cards Multi-Site API
  slug: postman-ringcentral-multi-site-api
- collection_type: postman
  name: RingCentral Adaptive Cards Notes API
  slug: postman-ringcentral-notes-api
- collection_type: postman
  name: RingCentral Adaptive Cards OAuth 2.0 / OpenID Connect API
  slug: postman-ringcentral-oauth-2-0-openid-connect-api
- collection_type: postman
  name: RingCentral Adaptive Cards Pager Messages API
  slug: postman-ringcentral-pager-messages-api
- collection_type: postman
  name: RingCentral Adaptive Cards Paging Only Groups API
  slug: postman-ringcentral-paging-only-groups-api
- collection_type: postman
  name: RingCentral Adaptive Cards Phone Numbers API
  slug: postman-ringcentral-phone-numbers-api
- collection_type: postman
  name: RingCentral Adaptive Cards Posts API
  slug: postman-ringcentral-posts-api
- collection_type: postman
  name: RingCentral Adaptive Cards Presence API
  slug: postman-ringcentral-presence-api
- collection_type: postman
  name: RingCentral Adaptive Cards Profile API
  slug: postman-ringcentral-profile-api
- collection_type: postman
  name: RingCentral Adaptive Cards RCM Meetings (Legacy) API
  slug: postman-ringcentral-rcm-meetings-legacy-api
- collection_type: postman
  name: RingCentral Adaptive Cards Regional Settings API
  slug: postman-ringcentral-regional-settings-api
- collection_type: postman
  name: RingCentral Adaptive Cards Registrants API
  slug: postman-ringcentral-registrants-api
- collection_type: postman
  name: RingCentral Adaptive Cards Registration Management API
  slug: postman-ringcentral-registration-management-api
- collection_type: postman
  name: RingCentral Adaptive Cards RingOut API
  slug: postman-ringcentral-ringout-api
- collection_type: postman
  name: RingCentral Adaptive Cards Role Management API
  slug: postman-ringcentral-role-management-api
- collection_type: postman
  name: RingCentral Adaptive Cards SCIM API
  slug: postman-ringcentral-scim-api
- collection_type: postman
  name: RingCentral Adaptive Cards Site Administration API
  slug: postman-ringcentral-site-administration-api
- collection_type: postman
  name: RingCentral Adaptive Cards SMS API
  slug: postman-ringcentral-sms-api
- collection_type: postman
  name: RingCentral Adaptive Cards SMS Templates API
  slug: postman-ringcentral-sms-templates-api
- collection_type: postman
  name: RingCentral Adaptive Cards Status API
  slug: postman-ringcentral-status-api
- collection_type: postman
  name: RingCentral Adaptive Cards Subscriptions API
  slug: postman-ringcentral-subscriptions-api
- collection_type: postman
  name: RingCentral Adaptive Cards Tasks API
  slug: postman-ringcentral-tasks-api
- collection_type: postman
  name: RingCentral Adaptive Cards Teams API
  slug: postman-ringcentral-teams-api
- collection_type: postman
  name: RingCentral Adaptive Cards Text API
  slug: postman-ringcentral-text-api
- collection_type: postman
  name: RingCentral Adaptive Cards User Permissions API
  slug: postman-ringcentral-user-permissions-api
- collection_type: postman
  name: RingCentral Adaptive Cards User Settings API
  slug: postman-ringcentral-user-settings-api
- collection_type: postman
  name: RingCentral Adaptive Cards Video Configuration API
  slug: postman-ringcentral-video-configuration-api
- collection_type: postman
  name: RingCentral Adaptive Cards Webinar Subscriptions API
  slug: postman-ringcentral-webinar-subscriptions-api
- collection_type: postman
  name: RingCentral Adaptive Cards Webinars and Sessions API
  slug: postman-ringcentral-webinars-and-sessions-api
- collection_type: open
  name: RingCentral Adaptive Cards API
  slug: open-ringcentral-adaptive-cards-api
- collection_type: open
  name: RingCentral Adaptive Cards API Info API
  slug: open-ringcentral-api-info-api
- collection_type: open
  name: RingCentral Adaptive Cards Audio API
  slug: open-ringcentral-audio-api
- collection_type: open
  name: RingCentral Adaptive Cards Audit Trail API
  slug: open-ringcentral-audit-trail-api
- collection_type: open
  name: RingCentral Adaptive Cards Automatic Location Updates API
  slug: open-ringcentral-automatic-location-updates-api
- collection_type: open
  name: RingCentral Adaptive Cards Bridge Management API
  slug: open-ringcentral-bridge-management-api
- collection_type: open
  name: RingCentral Adaptive Cards Business Analytics API
  slug: open-ringcentral-business-analytics-api
- collection_type: open
  name: RingCentral Adaptive Cards Business Hours API
  slug: open-ringcentral-business-hours-api
- collection_type: open
  name: RingCentral Adaptive Cards Calendar Events API
  slug: open-ringcentral-calendar-events-api
- collection_type: open
  name: RingCentral Adaptive Cards Call Blocking API
  slug: open-ringcentral-call-blocking-api
- collection_type: open
  name: RingCentral Adaptive Cards Call Control API
  slug: open-ringcentral-call-control-api
- collection_type: open
  name: RingCentral Adaptive Cards Call Forwarding API
  slug: open-ringcentral-call-forwarding-api
- collection_type: open
  name: RingCentral Adaptive Cards Call Handling Rules API
  slug: open-ringcentral-call-handling-rules-api
- collection_type: open
  name: RingCentral Adaptive Cards Call Log API
  slug: open-ringcentral-call-log-api
- collection_type: open
  name: RingCentral Adaptive Cards Call Monitoring Groups API
  slug: open-ringcentral-call-monitoring-groups-api
- collection_type: open
  name: RingCentral Adaptive Cards Call Queues API
  slug: open-ringcentral-call-queues-api
- collection_type: open
  name: RingCentral Adaptive Cards Call Recording Settings API
  slug: open-ringcentral-call-recording-settings-api
- collection_type: open
  name: RingCentral Adaptive Cards Call Recordings API
  slug: open-ringcentral-call-recordings-api
- collection_type: open
  name: RingCentral Adaptive Cards Chats API
  slug: open-ringcentral-chats-api
- collection_type: open
  name: RingCentral Adaptive Cards Company API
  slug: open-ringcentral-company-api
- collection_type: open
  name: RingCentral Adaptive Cards Compliance Exports API
  slug: open-ringcentral-compliance-exports-api
- collection_type: open
  name: RingCentral Adaptive Cards Contents API
  slug: open-ringcentral-contents-api
- collection_type: open
  name: RingCentral Adaptive Cards Conversations API
  slug: open-ringcentral-conversations-api
- collection_type: open
  name: RingCentral Adaptive Cards Custom Fields API
  slug: open-ringcentral-custom-fields-api
- collection_type: open
  name: RingCentral Adaptive Cards Delegation Management API
  slug: open-ringcentral-delegation-management-api
- collection_type: open
  name: RingCentral Adaptive Cards Device SIP Registration API
  slug: open-ringcentral-device-sip-registration-api
- collection_type: open
  name: RingCentral Adaptive Cards Devices API
  slug: open-ringcentral-devices-api
- collection_type: open
  name: RingCentral Adaptive Cards Extensions API
  slug: open-ringcentral-extensions-api
- collection_type: open
  name: RingCentral Adaptive Cards External Contacts API
  slug: open-ringcentral-external-contacts-api
- collection_type: open
  name: RingCentral Adaptive Cards Fax API
  slug: open-ringcentral-fax-api
- collection_type: open
  name: RingCentral Adaptive Cards Features API
  slug: open-ringcentral-features-api
- collection_type: open
  name: RingCentral Adaptive Cards Greetings API
  slug: open-ringcentral-greetings-api
- collection_type: open
  name: RingCentral Adaptive Cards High Volume SMS API
  slug: open-ringcentral-high-volume-sms-api
- collection_type: open
  name: RingCentral Adaptive Cards Historical Recordings API
  slug: open-ringcentral-historical-recordings-api
- collection_type: open
  name: RingCentral Adaptive Cards Historical Webinars API
  slug: open-ringcentral-historical-webinars-api
- collection_type: open
  name: RingCentral Adaptive Cards Identities API
  slug: open-ringcentral-identities-api
- collection_type: open
  name: RingCentral Adaptive Cards Incoming Webhooks API
  slug: open-ringcentral-incoming-webhooks-api
- collection_type: open
  name: RingCentral Adaptive Cards Insights API
  slug: open-ringcentral-insights-api
- collection_type: open
  name: RingCentral Adaptive Cards Internal Contacts API
  slug: open-ringcentral-internal-contacts-api
- collection_type: open
  name: RingCentral Adaptive Cards Invitees API
  slug: open-ringcentral-invitees-api
- collection_type: open
  name: RingCentral Adaptive Cards IVR API
  slug: open-ringcentral-ivr-api
- collection_type: open
  name: RingCentral Adaptive Cards Meeting Recordings API
  slug: open-ringcentral-meeting-recordings-api
- collection_type: open
  name: RingCentral Adaptive Cards Meetings History API
  slug: open-ringcentral-meetings-history-api
- collection_type: open
  name: RingCentral Adaptive Cards Message Exports API
  slug: open-ringcentral-message-exports-api
- collection_type: open
  name: RingCentral Adaptive Cards Message Store API
  slug: open-ringcentral-message-store-api
- collection_type: open
  name: RingCentral Adaptive Cards Multi-Site API
  slug: open-ringcentral-multi-site-api
- collection_type: open
  name: RingCentral Adaptive Cards Notes API
  slug: open-ringcentral-notes-api
- collection_type: open
  name: RingCentral Adaptive Cards OAuth 2.0 / OpenID Connect API
  slug: open-ringcentral-oauth-2-0-openid-connect-api
- collection_type: open
  name: RingCentral Adaptive Cards Pager Messages API
  slug: open-ringcentral-pager-messages-api
- collection_type: open
  name: RingCentral Adaptive Cards Paging Only Groups API
  slug: open-ringcentral-paging-only-groups-api
- collection_type: open
  name: RingCentral Adaptive Cards Phone Numbers API
  slug: open-ringcentral-phone-numbers-api
- collection_type: open
  name: RingCentral API
  slug: open-ringcentral-platform
- collection_type: open
  name: RingCentral Adaptive Cards Posts API
  slug: open-ringcentral-posts-api
- collection_type: open
  name: RingCentral Adaptive Cards Presence API
  slug: open-ringcentral-presence-api
- collection_type: open
  name: RingCentral Adaptive Cards Profile API
  slug: open-ringcentral-profile-api
- collection_type: open
  name: RingCentral Adaptive Cards RCM Meetings (Legacy) API
  slug: open-ringcentral-rcm-meetings-legacy-api
- collection_type: open
  name: RingCentral Adaptive Cards Regional Settings API
  slug: open-ringcentral-regional-settings-api
- collection_type: open
  name: RingCentral Adaptive Cards Registrants API
  slug: open-ringcentral-registrants-api
- collection_type: open
  name: RingCentral Adaptive Cards Registration Management API
  slug: open-ringcentral-registration-management-api
- collection_type: open
  name: RingCentral Adaptive Cards RingOut API
  slug: open-ringcentral-ringout-api
- collection_type: open
  name: RingCentral Adaptive Cards Role Management API
  slug: open-ringcentral-role-management-api
- collection_type: open
  name: RingCentral Adaptive Cards SCIM API
  slug: open-ringcentral-scim-api
- collection_type: open
  name: RingCentral Adaptive Cards Site Administration API
  slug: open-ringcentral-site-administration-api
- collection_type: open
  name: RingCentral Adaptive Cards SMS API
  slug: open-ringcentral-sms-api
- collection_type: open
  name: RingCentral Adaptive Cards SMS Templates API
  slug: open-ringcentral-sms-templates-api
- collection_type: open
  name: RingCentral Adaptive Cards Status API
  slug: open-ringcentral-status-api
- collection_type: open
  name: RingCentral Adaptive Cards Subscriptions API
  slug: open-ringcentral-subscriptions-api
- collection_type: open
  name: RingCentral Adaptive Cards Tasks API
  slug: open-ringcentral-tasks-api
- collection_type: open
  name: RingCentral Adaptive Cards Teams API
  slug: open-ringcentral-teams-api
- collection_type: open
  name: RingCentral Adaptive Cards Text API
  slug: open-ringcentral-text-api
- collection_type: open
  name: RingCentral Adaptive Cards User Permissions API
  slug: open-ringcentral-user-permissions-api
- collection_type: open
  name: RingCentral Adaptive Cards User Settings API
  slug: open-ringcentral-user-settings-api
- collection_type: open
  name: RingCentral Adaptive Cards Video Configuration API
  slug: open-ringcentral-video-configuration-api
- collection_type: open
  name: RingCentral Adaptive Cards Webinar Subscriptions API
  slug: open-ringcentral-webinar-subscriptions-api
- collection_type: open
  name: RingCentral Adaptive Cards Webinars and Sessions API
  slug: open-ringcentral-webinars-and-sessions-api
common:
- group: design
  href: https://artifacts.apis.io/ringcentral/rules/ringcentral-vscode-openapi-linter-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ringcentral-vscode-openapi-linter-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/rules/ringcentral-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ringcentral-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/json-ld/ringcentral-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ringcentral-context.jsonld
- group: design
  href: https://artifacts.apis.io/ringcentral/vocabulary/ringcentral-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ringcentral-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ringcentral/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.ringcentral.com/
- group: operate
  href: https://artifacts.apis.io/ringcentral/lifecycle/ringcentral-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ringcentral-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/errors/ringcentral-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ringcentral-problem-types.yml
- group: other
  href: https://artifacts.apis.io/ringcentral/hosts/ringcentral-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ringcentral-hosts.yml
- group: build
  href: https://artifacts.apis.io/ringcentral/integrations/ringcentral-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ringcentral-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ringcentral/vendors/ringcentral-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ringcentral-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.ringcentral.com
- group: company
  title: ''
  type: Newsroom
  url: https://www.ringcentral.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.ringcentral.com/company/leadership
- group: other
  href: https://artifacts.apis.io/ringcentral/capabilities/ringcentral-capability-edges.yml
  title: RingCentral Business Capability Map
  type: CapabilityMap
  url: capabilities/ringcentral-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/ringcentral/scopes/ringcentral-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ringcentral-scopes.yml
- group: build
  href: https://artifacts.apis.io/ringcentral/packages/ringcentral-packages.yml
  title: ''
  type: Packages
  url: packages/ringcentral-packages.yml
- group: agent
  href: https://artifacts.apis.io/ringcentral/well-known/ringcentral-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ringcentral-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ringcentral/mcp/ringcentral-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ringcentral-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ringcentral/llms/ringcentral-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ringcentral-llms.txt
- group: other
  href: https://artifacts.apis.io/ringcentral/overlays/ringcentral-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ringcentral-platform-overlay.yaml
- group: design
  href: https://artifacts.apis.io/ringcentral/conformance/ringcentral-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ringcentral-conformance.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/errors/ringcentral-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ringcentral-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/lifecycle/ringcentral-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ringcentral-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/conventions/ringcentral-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ringcentral-conventions.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/components/ringcentral-components.yml
  title: ''
  type: Components
  url: components/ringcentral-components.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/data-model/ringcentral-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ringcentral-data-model.yml
- group: start
  href: https://artifacts.apis.io/ringcentral/sandbox/ringcentral-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ringcentral-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/ringcentral/agentic-access/ringcentral-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ringcentral-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ringcentral/security/ringcentral-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ringcentral-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ringcentral/security/ringcentral-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ringcentral-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ringcentral/authentication/ringcentral-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ringcentral-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ringcentral
- group: company
  title: ''
  type: Website
  url: https://www.ringcentral.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ringcentral.com/legal/online-tos.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ringcentral.com/legal/privacy.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.ringcentral.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.ringcentral.com/api-products
- group: docs
  title: ''
  type: APIReference
  url: https://developers.ringcentral.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.ringcentral.com/guide/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://developers.ringcentral.com/guide/authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://developers.ringcentral.com/guide/basics/rate-limits
- group: design
  title: ''
  type: ErrorCodes
  url: https://developers.ringcentral.com/guide/basics/errors
- group: build
  title: ''
  type: SDKs
  url: https://developers.ringcentral.com/sdks-tools
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ringcentral.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ringcentral.com/office/plansandpricing.html
- group: start
  title: ''
  type: Signup
  url: https://developers.ringcentral.com/login.html#/register
- group: start
  title: ''
  type: Login
  url: https://developers.ringcentral.com/login.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ringcentral
- group: company
  title: ''
  type: Blog
  url: https://www.ringcentral.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.ringcentral.com/api-reference/release-notes
- group: design
  title: ''
  type: Webhooks
  url: https://developers.ringcentral.com/api-reference/Subscriptions
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ringcentral/overview
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/RingCentralDevs
- group: commercial
  href: https://artifacts.apis.io/ringcentral/plans/ringcentral-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ringcentral-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ringcentral/rate-limits/ringcentral-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ringcentral-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ringcentral/finops/ringcentral-finops.yml
  title: ''
  type: FinOps
  url: finops/ringcentral-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.ringcentral.com/apps/
- group: design
  href: https://artifacts.apis.io/ringcentral/arazzo/ringcentral-a2p-sms-batch-workflow.yml
  title: RingCentral Send an A2P SMS Batch and Reconcile Statuses
  type: Arazzo
  url: arazzo/ringcentral-a2p-sms-batch-workflow.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/arazzo/ringcentral-call-log-recording-retrieval-workflow.yml
  title: RingCentral Sync the Call Log and Retrieve Recordings
  type: Arazzo
  url: arazzo/ringcentral-call-log-recording-retrieval-workflow.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/arazzo/ringcentral-call-recording-intelligence-workflow.yml
  title: RingCentral Transcribe and Summarize a Call Recording
  type: Arazzo
  url: arazzo/ringcentral-call-recording-intelligence-workflow.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/arazzo/ringcentral-extension-provisioning-workflow.yml
  title: RingCentral Provision a User Extension and Send the Welcome Email
  type: Arazzo
  url: arazzo/ringcentral-extension-provisioning-workflow.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/arazzo/ringcentral-message-store-export-workflow.yml
  title: RingCentral Export the Message Store for Compliance
  type: Arazzo
  url: arazzo/ringcentral-message-store-export-workflow.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/arazzo/ringcentral-presence-update-workflow.yml
  title: RingCentral Read and Update User Presence
  type: Arazzo
  url: arazzo/ringcentral-presence-update-workflow.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/arazzo/ringcentral-ringout-click-to-call-workflow.yml
  title: RingCentral RingOut Click-to-Call with Status Tracking
  type: Arazzo
  url: arazzo/ringcentral-ringout-click-to-call-workflow.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/arazzo/ringcentral-send-fax-confirm-delivery-workflow.yml
  title: RingCentral Send a Fax and Retrieve the Sent Document
  type: Arazzo
  url: arazzo/ringcentral-send-fax-confirm-delivery-workflow.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/arazzo/ringcentral-send-sms-track-delivery-workflow.yml
  title: RingCentral Send an SMS and Track Its Delivery
  type: Arazzo
  url: arazzo/ringcentral-send-sms-track-delivery-workflow.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/arazzo/ringcentral-team-messaging-post-workflow.yml
  title: RingCentral Create a Team, Add Members, and Post a Message
  type: Arazzo
  url: arazzo/ringcentral-team-messaging-post-workflow.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/arazzo/ringcentral-team-messaging-webhook-lifecycle-workflow.yml
  title: RingCentral Team Messaging Incoming Webhook Lifecycle
  type: Arazzo
  url: arazzo/ringcentral-team-messaging-webhook-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/arazzo/ringcentral-video-meeting-lifecycle-workflow.yml
  title: RingCentral Create a Video Bridge and Manage Its Lifecycle
  type: Arazzo
  url: arazzo/ringcentral-video-meeting-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/arazzo/ringcentral-voicemail-triage-workflow.yml
  title: RingCentral Triage Unread Voicemail
  type: Arazzo
  url: arazzo/ringcentral-voicemail-triage-workflow.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/arazzo/ringcentral-webhook-subscription-lifecycle-workflow.yml
  title: RingCentral Webhook Subscription Lifecycle
  type: Arazzo
  url: arazzo/ringcentral-webhook-subscription-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/ringcentral/arazzo/ringcentral-webinar-registration-workflow.yml
  title: RingCentral Create a Webinar, Schedule a Session, and Register an Attendee
  type: Arazzo
  url: arazzo/ringcentral-webinar-registration-workflow.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/ringcentral/vscode-openapi-linter/blob/687a00992fd6f8e1390d58fe05607637437e5767/server/src/.spectral.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ringcentral/appconnect-connector-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ringcentral/ringex-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ringcentral/ringcentral-mcp-docs
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ringcentral/ringcentral-ace-conversation-intelligence
created: '2026-05-08'
description: RingCentral provides unified cloud communications for businesses including voice, video, messaging, contact center, and events. The RingCentral API exposes call control, SMS, faxing, voicemail, presence, team messaging, video, and analytics.
finops:
- has_sources: true
  method: derived
  name: RingCentral Finops
  primary_unit: subscription
  service_category: ''
  slug: ringcentral-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ringcentral.png
json_schemas:
- name: AccountBusinessAddressResource
  property_count: 5
  slug: ringcentral-account-business-address-resource
- name: AccountDeviceUpdate
  property_count: 6
  slug: ringcentral-account-device-update
- name: AccountHistorySearchPublicRequest
  property_count: 10
  slug: ringcentral-account-history-search-public-request
- name: AccountHistorySearchPublicResponse
  property_count: 2
  slug: ringcentral-account-history-search-public-response
- name: AccountInfo
  property_count: 10
  slug: ringcentral-account-info
- name: AdaptiveCardInfo
  property_count: 17
  slug: ringcentral-adaptive-card-info
- name: AdaptiveCardRequest
  property_count: 11
  slug: ringcentral-adaptive-card-request
- name: AdaptiveCardShortInfo
  property_count: 8
  slug: ringcentral-adaptive-card-short-info
- name: AddBlockedAllowedPhoneNumber
  property_count: 3
  slug: ringcentral-add-blocked-allowed-phone-number
- name: AddDeviceToInventoryRequest
  property_count: 3
  slug: ringcentral-add-device-to-inventory-request
- name: AddressBookBulkUploadRequest
  property_count: 1
  slug: ringcentral-address-book-bulk-upload-request
- name: AddressBookBulkUploadResponse
  property_count: 6
  slug: ringcentral-address-book-bulk-upload-response
- name: AddressBookSync
  property_count: 5
  slug: ringcentral-address-book-sync
- name: AggregationRequest
  property_count: 4
  slug: ringcentral-aggregation-request
- name: AggregationResponse
  property_count: 2
  slug: ringcentral-aggregation-response
- name: AnsweringRuleInfo
  property_count: 18
  slug: ringcentral-answering-rule-info
- name: ApiVersionInfo
  property_count: 4
  slug: ringcentral-api-version-info
- name: ApiVersionsList
  property_count: 4
  slug: ringcentral-api-versions-list
- name: AuthorizeRequest
  property_count: 15
  slug: ringcentral-authorize-request
- name: AutomaticLocationUpdatesTaskInfo
  property_count: 6
  slug: ringcentral-automatic-location-updates-task-info
- name: BlockedAllowedPhoneNumberInfo
  property_count: 5
  slug: ringcentral-blocked-allowed-phone-number-info
- name: BlockedAllowedPhoneNumbersList
  property_count: 4
  slug: ringcentral-blocked-allowed-phone-numbers-list
- name: BridgeResponse
  property_count: 8
  slug: ringcentral-bridge-response
- name: BulkAccountCallRecordingsResource
  property_count: 3
  slug: ringcentral-bulk-account-call-recordings-resource
- name: BulkUpdateInviteesRequest
  property_count: 3
  slug: ringcentral-bulk-update-invitees-request
- name: BulkUpdateInviteesResponse
  property_count: 3
  slug: ringcentral-bulk-update-invitees-response
- name: CaiAsyncApiResponse
  property_count: 1
  slug: ringcentral-cai-async-api-response
- name: CallLogRecord
  property_count: 31
  slug: ringcentral-call-log-record
- name: CallLogResponse
  property_count: 4
  slug: ringcentral-call-log-response
- name: CallLogSyncResponse
  property_count: 3
  slug: ringcentral-call-log-sync-response
- name: CallMonitoringBulkAssign
  property_count: 3
  slug: ringcentral-call-monitoring-bulk-assign
- name: CallMonitoringGroupMemberList
  property_count: 4
  slug: ringcentral-call-monitoring-group-member-list
- name: CallMonitoringGroups
  property_count: 4
  slug: ringcentral-call-monitoring-groups
- name: CallParty
  property_count: 13
  slug: ringcentral-call-party
- name: CallQueueDetails
  property_count: 9
  slug: ringcentral-call-queue-details
- name: CallQueueMembers
  property_count: 4
  slug: ringcentral-call-queue-members
- name: CallQueueOverflowSettingsRequestResource
  property_count: 2
  slug: ringcentral-call-queue-overflow-settings-request-resource
- name: CallQueues
  property_count: 4
  slug: ringcentral-call-queues
- name: CallRecordingCustomGreetings
  property_count: 1
  slug: ringcentral-call-recording-custom-greetings
- name: CallRecordingExtensions
  property_count: 4
  slug: ringcentral-call-recording-extensions
- name: CallRecordingIds
  property_count: 1
  slug: ringcentral-call-recording-ids
- name: CallRecordingSettingsResource
  property_count: 3
  slug: ringcentral-call-recording-settings-resource
- name: CallerBlockingSettings
  property_count: 4
  slug: ringcentral-caller-blocking-settings
- name: CallerBlockingSettingsUpdate
  property_count: 4
  slug: ringcentral-caller-blocking-settings-update
- name: CloudRecordings
  property_count: 2
  slug: ringcentral-cloud-recordings
- name: CommonEmergencyLocationResource
  property_count: 11
  slug: ringcentral-common-emergency-location-resource
- name: CompanyAnsweringRuleInfo
  property_count: 11
  slug: ringcentral-company-answering-rule-info
- name: CompanyAnsweringRuleRequest
  property_count: 9
  slug: ringcentral-company-answering-rule-request
- name: CompanyBusinessHours
  property_count: 2
  slug: ringcentral-company-business-hours
- name: CompanyBusinessHoursUpdateRequest
  property_count: 1
  slug: ringcentral-company-business-hours-update-request
- name: ContactList
  property_count: 5
  slug: ringcentral-contact-list
- name: ContactResource
  property_count: 22
  slug: ringcentral-contact-resource
- name: ContractedCountryListResponse
  property_count: 1
  slug: ringcentral-contracted-country-list-response
- name: CountryListDictionaryModel
  property_count: 4
  slug: ringcentral-country-list-dictionary-model
- name: CreateAnsweringRuleRequest
  property_count: 15
  slug: ringcentral-create-answering-rule-request
- name: CreateBridgeRequest
  property_count: 5
  slug: ringcentral-create-bridge-request
- name: CreateContentRequest
  property_count: 15
  slug: ringcentral-create-content-request
- name: CreateConversationRequest
  property_count: 1
  slug: ringcentral-create-conversation-request
- name: CreateDataExportTaskRequest
  property_count: 4
  slug: ringcentral-create-data-export-task-request
- name: CreateForwardingNumberRequest
  property_count: 5
  slug: ringcentral-create-forwarding-number-request
- name: CreateMessageStoreReportRequest
  property_count: 3
  slug: ringcentral-create-message-store-report-request
- name: CreateSipRegistrationRequest
  property_count: 3
  slug: ringcentral-create-sip-registration-request
- name: CreateSipRegistrationResponse
  property_count: 6
  slug: ringcentral-create-sip-registration-response
- name: CreateSiteRequest
  property_count: 8
  slug: ringcentral-create-site-request
- name: CreateSwitchInfo
  property_count: 6
  slug: ringcentral-create-switch-info
- name: CustomAnsweringRuleInfo
  property_count: 17
  slug: ringcentral-custom-answering-rule-info
- name: CustomFieldCreateRequest
  property_count: 2
  slug: ringcentral-custom-field-create-request
- name: CustomFieldList
  property_count: 1
  slug: ringcentral-custom-field-list
- name: CustomFieldModel
  property_count: 3
  slug: ringcentral-custom-field-model
- name: CustomFieldUpdateRequest
  property_count: 1
  slug: ringcentral-custom-field-update-request
- name: CustomUserGreetingInfo
  property_count: 6
  slug: ringcentral-custom-user-greeting-info
- name: DataExportTaskList
  property_count: 3
  slug: ringcentral-data-export-task-list
- name: DataExportTask
  property_count: 8
  slug: ringcentral-data-export-task
- name: DelegatorsListResult
  property_count: 1
  slug: ringcentral-delegators-list-result
- name: DeleteDeviceFromInventoryResponse
  property_count: 1
  slug: ringcentral-delete-device-from-inventory-response
- name: DeleteForwardingNumbersRequest
  property_count: 1
  slug: ringcentral-delete-forwarding-numbers-request
- name: DepartmentBulkAssignResource
  property_count: 1
  slug: ringcentral-department-bulk-assign-resource
- name: DepartmentMemberList
  property_count: 4
  slug: ringcentral-department-member-list
- name: DeviceResource
  property_count: 22
  slug: ringcentral-device-resource
- name: DictionaryGreetingInfo
  property_count: 10
  slug: ringcentral-dictionary-greeting-info
- name: DirectoryResource
  property_count: 2
  slug: ringcentral-directory-resource
- name: EnrollmentStatus
  property_count: 5
  slug: ringcentral-enrollment-status
- name: ExtensionBulkUpdateTaskResource
  property_count: 6
  slug: ringcentral-extension-bulk-update-task-resource
- name: ExtensionCreationRequest
  property_count: 15
  slug: ringcentral-extension-creation-request
- name: ExtensionCreationResponse
  property_count: 20
  slug: ringcentral-extension-creation-response
- name: FaxRequestTo
  property_count: 2
  slug: ringcentral-fax-request-to
- name: FaxResolutionEnum
  property_count: 0
  slug: ringcentral-fax-resolution-enum
- name: FaxResponse
  property_count: 17
  slug: ringcentral-fax-response
- name: FeatureList
  property_count: 1
  slug: ringcentral-feature-list
- name: FederationResource
  property_count: 6
  slug: ringcentral-federation-resource
- name: ForwardCallPartyResponse
  property_count: 13
  slug: ringcentral-forward-call-party-response
- name: ForwardingNumberInfo
  property_count: 9
  slug: ringcentral-forwarding-number-info
- name: ForwardingNumberResource
  property_count: 7
  slug: ringcentral-forwarding-number-resource
- name: GetAccountInfoResponse
  property_count: 16
  slug: ringcentral-get-account-info-response
- name: GetCallRecordingResponse
  property_count: 4
  slug: ringcentral-get-call-recording-response
- name: GetExtensionForwardingNumberListResponse
  property_count: 4
  slug: ringcentral-get-extension-forwarding-number-list-response
- name: GetExtensionListResponse
  property_count: 4
  slug: ringcentral-get-extension-list-response
- name: GetMessageInfoResponse
  property_count: 26
  slug: ringcentral-get-message-info-response
- name: GetMessageList
  property_count: 4
  slug: ringcentral-get-message-list
- name: GetMessageSyncResponse
  property_count: 3
  slug: ringcentral-get-message-sync-response
- name: GetTokenRequest
  property_count: 8
  slug: ringcentral-get-token-request
- name: GetUserBusinessHoursResponse
  property_count: 2
  slug: ringcentral-get-user-business-hours-response
- name: InviteeModel
  property_count: 12
  slug: ringcentral-invitee-model
- name: InviteeResource
  property_count: 13
  slug: ringcentral-invitee-resource
- name: IvrPrompts
  property_count: 4
  slug: ringcentral-ivr-prompts
- name: IVRMenuInfo
  property_count: 7
  slug: ringcentral-ivrmenu-info
- name: IVRMenuList
  property_count: 2
  slug: ringcentral-ivrmenu-list
- name: ListEnrolledSpeakers
  property_count: 2
  slug: ringcentral-list-enrolled-speakers
- name: ListFaxCoverPagesResponse
  property_count: 4
  slug: ringcentral-list-fax-cover-pages-response
- name: MeetingPage
  property_count: 2
  slug: ringcentral-meeting-page
- name: Meeting
  property_count: 16
  slug: ringcentral-meeting
- name: MessageBatchCreateRequest
  property_count: 3
  slug: ringcentral-message-batch-create-request
- name: MessageBatchResponse
  property_count: 9
  slug: ringcentral-message-batch-response
- name: MessageDetailsResponse
  property_count: 12
  slug: ringcentral-message-details-response
- name: MessageStatusesResponse
  property_count: 5
  slug: ringcentral-message-statuses-response
- name: MessageStoreConfiguration
  property_count: 1
  slug: ringcentral-message-store-configuration
- name: MessageStoreReportArchive
  property_count: 1
  slug: ringcentral-message-store-report-archive
- name: MessageStoreReport
  property_count: 10
  slug: ringcentral-message-store-report
- name: ModifyAccountBusinessAddressRequest
  property_count: 4
  slug: ringcentral-modify-account-business-address-request
- name: OptOutBulkAssignRequest
  property_count: 3
  slug: ringcentral-opt-out-bulk-assign-request
- name: OptOutBulkAssignResponse
  property_count: 2
  slug: ringcentral-opt-out-bulk-assign-response
- name: ParticipantListResource
  property_count: 2
  slug: ringcentral-participant-list-resource
- name: ParticipantReducedModel
  property_count: 8
  slug: ringcentral-participant-reduced-model
- name: PartySuperviseRequest
  property_count: 5
  slug: ringcentral-party-supervise-request
- name: PatchMessageRequest
  property_count: 2
  slug: ringcentral-patch-message-request
- name: PersonalContactRequest
  property_count: 28
  slug: ringcentral-personal-contact-request
- name: PersonalContactResource
  property_count: 31
  slug: ringcentral-personal-contact-resource
- name: PromptInfo
  property_count: 5
  slug: ringcentral-prompt-info
- name: RecordingAdminExtendedItemModel
  property_count: 10
  slug: ringcentral-recording-admin-extended-item-model
- name: RecordingAdminListResource
  property_count: 2
  slug: ringcentral-recording-admin-list-resource
- name: RecordingDownloadModel
  property_count: 3
  slug: ringcentral-recording-download-model
- name: RecordingItemExtendedModel
  property_count: 10
  slug: ringcentral-recording-item-extended-model
- name: RecordingListResource
  property_count: 2
  slug: ringcentral-recording-list-resource
- name: RemoveLineRequest
  property_count: 1
  slug: ringcentral-remove-line-request
- name: RemoveLineResponse
  property_count: 4
  slug: ringcentral-remove-line-response
- name: ReplyParty
  property_count: 9
  slug: ringcentral-reply-party
- name: RevokeTokenRequest
  property_count: 3
  slug: ringcentral-revoke-token-request
- name: SearchDirectoryEntriesRequest
  property_count: 15
  slug: ringcentral-search-directory-entries-request
- name: SessionGlobalListResource
  property_count: 2
  slug: ringcentral-session-global-list-resource
- name: SessionResource
  property_count: 24
  slug: ringcentral-session-resource
- name: SiteInfo
  property_count: 10
  slug: ringcentral-site-info
- name: SiteMembersBulkUpdate
  property_count: 2
  slug: ringcentral-site-members-bulk-update
- name: SiteMembersList
  property_count: 4
  slug: ringcentral-site-members-list
- name: SiteUpdateRequest
  property_count: 7
  slug: ringcentral-site-update-request
- name: SitesList
  property_count: 4
  slug: ringcentral-sites-list
- name: SuperviseCallSessionRequest
  property_count: 5
  slug: ringcentral-supervise-call-session-request
- name: SuperviseCallSessionResponse
  property_count: 10
  slug: ringcentral-supervise-call-session-response
- name: SwitchInfo
  property_count: 8
  slug: ringcentral-switch-info
- name: TemplateInfo
  property_count: 1
  slug: ringcentral-template-info
- name: TimelineRequest
  property_count: 4
  slug: ringcentral-timeline-request
- name: TimelineResponse
  property_count: 2
  slug: ringcentral-timeline-response
- name: TMChatInfo
  property_count: 9
  slug: ringcentral-tmchat-info
- name: TMChatList
  property_count: 2
  slug: ringcentral-tmchat-list
- name: TMChatListWithoutNavigation
  property_count: 1
  slug: ringcentral-tmchat-list-without-navigation
- name: TMConversationInfo
  property_count: 5
  slug: ringcentral-tmconversation-info
- name: TMConversationList
  property_count: 2
  slug: ringcentral-tmconversation-list
- name: TMCreateEventRequest
  property_count: 10
  slug: ringcentral-tmcreate-event-request
- name: TMCreateNoteRequest
  property_count: 2
  slug: ringcentral-tmcreate-note-request
- name: TMEventInfo
  property_count: 10
  slug: ringcentral-tmevent-info
- name: TMEventList
  property_count: 2
  slug: ringcentral-tmevent-list
- name: TMNoteInfo
  property_count: 11
  slug: ringcentral-tmnote-info
- name: TMNoteList
  property_count: 2
  slug: ringcentral-tmnote-list
- name: TMNoteWithBodyInfo
  property_count: 12
  slug: ringcentral-tmnote-with-body-info
- name: TMWebhookInfo
  property_count: 7
  slug: ringcentral-tmwebhook-info
- name: TMWebhookList
  property_count: 1
  slug: ringcentral-tmwebhook-list
- name: TokenInfo
  property_count: 13
  slug: ringcentral-token-info
- name: UpdateAnsweringRuleRequest
  property_count: 17
  slug: ringcentral-update-answering-rule-request
- name: UpdateBridgeRequest
  property_count: 4
  slug: ringcentral-update-bridge-request
- name: UpdateForwardingNumberRequest
  property_count: 4
  slug: ringcentral-update-forwarding-number-request
- name: UpdateInviteeRequest
  property_count: 7
  slug: ringcentral-update-invitee-request
- name: UpdateIVRPromptRequest
  property_count: 1
  slug: ringcentral-update-ivrprompt-request
- name: UpdateMessageBulkRequest
  property_count: 0
  slug: ringcentral-update-message-bulk-request
- name: UpdateSwitchInfo
  property_count: 6
  slug: ringcentral-update-switch-info
- name: UserBusinessHoursUpdateRequest
  property_count: 1
  slug: ringcentral-user-business-hours-update-request
- name: UserBusinessHoursUpdateResponse
  property_count: 2
  slug: ringcentral-user-business-hours-update-response
- name: UserTemplates
  property_count: 4
  slug: ringcentral-user-templates
- name: WcsInviteeListResource
  property_count: 2
  slug: ringcentral-wcs-invitee-list-resource
- name: WebinarResource
  property_count: 7
  slug: ringcentral-webinar-resource
- name: WirelessPointInfo
  property_count: 8
  slug: ringcentral-wireless-point-info
jsonld:
- class_count: 120
  name: Ringcentral Context
  property_count: 167
  slug: ringcentral-context
layout: provider
mcp_servers:
- description: Remote MCP server at appconnect.labs.ringcentral.com over HTTP.
  name: RingCentral App Connect MCP
  slug: ringcentral-app-connect-mcp
modified: '2026-06-20'
name: RingCentral
nav: Providers
network: true
overview: 'RingCentral publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 96 APIs, including Webhooks and Subscriptions API, Adaptive Cards API, API Info API, and 93 more. Tagged areas include Communications, UCaaS, Voice, Video, and Contact Center.


  The RingCentral catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  RingCentral''s developer surface includes support, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 71 more developer resources.'
plans:
- name: RingCentral Plans Pricing
  plan_count: 4
  slug: ringcentral-plans-pricing
- name: RingCentral Price Estimates
  plan_count: 0
  slug: ringcentral-price-estimates
random_paper: 17
rate_limits:
- limit_count: 4
  name: RingCentral Rate Limits
  slug: ringcentral-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: RingCentral — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: ringcentral-asyncapi-spectral-rules
- authorship: provider
  effective_rule_count: 69
  extends:
  - spectral:oas
  - spectral:asyncapi
  name: RingCentral — vscode openapi linter rules
  rule_count: 1
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 0
  slug: ringcentral-vscode-openapi-linter-spectral-rules
scopes:
- name: RingCentral Scopes
  scope_count: 38
  slug: ringcentral-scopes
  summary_line: 38 scopes · authorizationCode
score:
  band: exemplar
  composite: 67.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 20.4
      score: 29.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.7
  coverage:
    artifact_dirs: 47
    catalog_earned: 79.8
    catalog_earned_first_party: 24.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 72.7
    discoverability: 58.9
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 67.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 86
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ringcentral/ringcentral-2026-06-20T193124.png
security:
- kind: authentication
  name: RingCentral Authentication
  slug: ringcentral-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: RingCentral Domain Security
  slug: ringcentral-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: RingCentral Trust Center
  slug: ringcentral-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, GDPR
skill_count: 4
skills:
- name: ringcentral-create-activate-list-webhooks
  slug: ringcentral-create-activate-list-webhooks
  url: https://artifacts.apis.io/ringcentral/skills/ringcentral-create-activate-list-webhooks.md
- name: ringcentral-get-internal-contacts
  slug: ringcentral-get-internal-contacts
  url: https://artifacts.apis.io/ringcentral/skills/ringcentral-get-internal-contacts.md
- name: ringcentral-setup-company
  slug: ringcentral-setup-company
  url: https://artifacts.apis.io/ringcentral/skills/ringcentral-setup-company.md
- name: ringcentral-upload-external-contacts
  slug: ringcentral-upload-external-contacts
  url: https://artifacts.apis.io/ringcentral/skills/ringcentral-upload-external-contacts.md
slug: ringcentral
tags:
- Communications
- UCaaS
- Voice
- Video
- Contact Center
- SMS
- Messaging
- Fax
- Telecommunications
- Real-Time
website: https://www.ringcentral.com/
---
