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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 103
  human_in_the_loop: 2
  name: Ringover Agentic Access
  operation_count: 176
  slug: ringover-agentic-access
  summary_line: 176 operations · 103 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: 'Manage blacklisted phone numbers. There are two levels of blacklist: - **Team blacklist** (`/blacklists/numbers`): Blocks numbers for the entire team. Requires `Numbers R/W` + Monitoring ON. - **User '
  name: Ringover Blacklist API
  phrasing_intents:
  - id: getBlacklistsNumbers
    intent: List numbers on the team blacklist
    question: Which phone numbers are on our team's shared blacklist?
  - id: postBlacklistsNumbers
    intent: Add a number to the team blacklist
    question: How do I block a spam caller for everyone on my team?
  - id: getBlacklistsNumbersPhonenumber
    intent: Check if a number is on the team blacklist
    question: Is a particular number already on our team blacklist?
  - id: deleteBlacklistsNumbersPhonenumber
    intent: Remove a number from the team blacklist
    question: How do I unblock a number for everyone on my team?
  - id: patchBlacklistsNumbersPhonenumberCommentNewcomment
    intent: Change the comment on a team blacklisted number
    question: Can I change the reason on a team blacklist entry?
  - id: getUsersUseridBlacklistsNumbers
    intent: List a user's personal blacklist
    question: Which numbers has a specific user blocked on their own?
  - id: postUsersUseridBlacklistsNumbers
    intent: Add a number to a user's personal blacklist
    question: How do I block a number for one user only?
  - id: getUsersUseridBlacklistsNumbersPhonenumber
    intent: Check if a number is in a user's blacklist
    question: Is a number already blocked on a specific user's personal blacklist?
  phrasing_ops: 10
  slug: ringover-blacklist-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: Initiate phone calls between a Ringover user and an external recipient. The system calls the user first on their chosen device, then connects them to the recipient. **Permissions required:** `Calls Wr
  name: Ringover Callbacks API
  phrasing_intents:
  - id: postCallback
    intent: Call a number and ring a device
    question: How do I make a callback where my user picks up and the system calls another number?
  - id: postIvrsIvridCallback
    intent: Call a number through an IVR queue
    question: How do I route a callback through an IVR queue?
  phrasing_ops: 2
  slug: ringover-callbacks-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: Manage your Ringover call history. Retrieve terminated and current calls, apply filters (by date, type, tags, users, IVRs…), archive calls, and access survey results. **Permissions required:** - **Rea
  name: Ringover Calls API
  phrasing_intents:
  - id: getCalls
    intent: List terminated calls
    question: How do I list all the calls my team made or received over the last 15 days?
  - id: postCalls
    intent: List terminated calls with advanced filters
    question: Can I filter past calls by contact, tag or IVR scenario?
  - id: getCallsCallid
    intent: Get a terminated call by ID
    question: How do I see the full details of one call?
  - id: deleteCallsCallid
    intent: Archive a terminated call
    question: How do I archive a call so it leaves the default call list?
  - id: getCallsCallidChannelsChannelid
    intent: Get a call recording for one channel
    question: How do I download the recording of a specific call leg?
  - id: deleteCallsCallidChannelsChannelid
    intent: Archive one call channel
    question: How do I archive just one leg of a transferred call?
  - id: getCallsCallidSurveys
    intent: Get survey answers for a call
    question: Did the caller fill in the satisfaction survey after a call?
  - id: postCallsCurrent
    intent: List live calls
    question: Which calls are still ringing or in progress right now?
  phrasing_ops: 9
  slug: ringover-calls-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: 'Manage your outbound call campaigns (Call Lists). This section provides a comprehensive overview of how to manage your campaign workflows: - Retrieve the list of campaigns, filterable by various param'
  name: Ringover Campaigns API
  phrasing_intents:
  - id: getCampaignsCall
    intent: List all outbound call campaigns
    question: Which outbound call campaigns are configured for my team?
  - id: getCampaignsCallUser
    intent: List call campaigns assigned to me
    question: Which outbound call campaigns are assigned to the user behind my API key?
  - id: getCampaignsCallCampaignscalllistuuid
    intent: Get an outbound call campaign
    question: What are the full settings of a specific outbound call campaign?
  - id: patchCampaignsCallCampaignscalllistuuidStart
    intent: Start an outbound call campaign
    question: How do I start an outbound call campaign so it begins calling contacts?
  - id: patchCampaignsCallCampaignscalllistuuidStartEdit
    intent: Reschedule a campaign's start date
    question: Can I change the scheduled start time of a campaign that hasn't started yet?
  - id: patchCampaignsCallCampaignscalllistuuidStop
    intent: Stop a running call campaign
    question: How do I stop an outbound call campaign that is still running?
  - id: postCampaignsCallCampaignscalllistuuidReset
    intent: Reset a call campaign to its initial state
    question: Can I clear all call statistics on a campaign and start over from scratch?
  - id: getCampaignsCallCampaignscalllistuuidNumbers
    intent: List contacts in a call campaign's queue
    question: Which phone numbers are still in the queue of a call campaign?
  phrasing_ops: 28
  slug: ringover-campaigns-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: Private CDN URLs (`transcription_url`, `recap_url`, `audio_url`, `video_url`, and other Ringover CDN download links) cannot be opened with a public API token. Use `POST /cdn/download` to proxy the fil
  name: Ringover Cdn API
  phrasing_intents:
  - id: downloadCDNFile
    intent: Download a private CDN file
    question: How do I download a transcription from the Ringover CDN?
  phrasing_ops: 1
  slug: ringover-cdn-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: Control live calls in real time. A channel represents an audio stream during a call. You can mute, hold, record, hangup, transfer, or send DTMF tones on active channels. **Permissions required:** `Cal
  name: Ringover Channels API
  phrasing_intents:
  - id: postChannelsChannelidEventsMuteToggle
    intent: Mute or unmute a live call participant
    question: How do I mute a participant on a live call?
  - id: postChannelsChannelidEventsHoldToggle
    intent: Put a live call participant on hold
    question: How do I put a caller on hold during a live call?
  - id: postChannelsChannelidEventsRecordToggle
    intent: Start or stop recording a live call
    question: How do I start recording a live call?
  - id: postChannelsChannelidEventsHangup
    intent: Hang up a live call participant
    question: How do I hang up a participant on a live call?
  - id: postChannelsChannelidEventsTransfer
    intent: Transfer a live call to a number or user
    question: How do I transfer a live call to another phone number?
  - id: postChannelsChannelidEventsDtmf
    intent: Send DTMF tones during a live call
    question: How do I dial digits into an IVR menu during a live call?
  phrasing_ops: 6
  slug: ringover-channels-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: Manage conference rooms. List conferences and update access PIN codes. **Permissions required:** No specific permission category, but **Monitoring must be ON** for all conference routes. Returns `401`
  name: Ringover Conferences API
  phrasing_intents:
  - id: getConferences
    intent: List conference rooms
    question: Which conference rooms have been set up for my team?
  - id: getConferencesConferenceid
    intent: Get a conference room
    question: What are the participant and admin PINs for a specific conference room?
  - id: patchConferencesConferenceidPincodePincodeid
    intent: Change a conference participant PIN
    question: How do I rotate the participant PIN on a conference room?
  phrasing_ops: 3
  slug: ringover-conferences-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: 'Manage your Ringover contacts. Full CRUD operations on contacts and their phone numbers. **Permissions required:** - **Read** (`Contacts R`): List and get contacts. - **Write** (`Contacts W`): Create,'
  name: Ringover Contacts API
  phrasing_intents:
  - id: getContacts
    intent: List contacts
    question: How do I list all my contacts and the ones shared with me?
  - id: postContacts
    intent: Retrieve or create contacts
    question: How do I create new contacts in one request?
  - id: getContactsContactid
    intent: Get a contact
    question: How do I look up one contact's full details and phone numbers?
  - id: putContactsContactid
    intent: Update a contact
    question: How do I change a contact's first name or company?
  - id: deleteContactsContactid
    intent: Delete a contact
    question: How do I permanently delete a contact?
  - id: patchContactsContactidSharedToggle
    intent: Share or unshare a contact
    question: How do I make a contact visible to my team?
  - id: patchContactsContactidFirstnameFirstname
    intent: Rename a contact's first name
    question: How do I change just a contact's first name?
  - id: patchContactsContactidLastnameLastname
    intent: Rename a contact's last name
    question: How do I change a contact's last name?
  phrasing_ops: 13
  slug: ringover-contacts-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: 'Manage SMS and Chat conversations. List conversations and their messages, archive/unarchive, rename, and manage conversation metadata. **Permissions required:** - **Read** (`Conversations R`): List co'
  name: Ringover Conversations API
  phrasing_intents:
  - id: getConversations
    intent: List conversations
    question: Which conversations are in my Ringover account?
  - id: getConversationsConvid
    intent: Get a conversation
    question: What are the details of one conversation?
  - id: conversationPostArchive
    intent: Soft archive a conversation
    question: How do I archive a conversation without deleting it?
  - id: conversationDeleteArchive
    intent: Permanently archive a conversation
    question: How do I permanently delete a conversation?
  - id: postConversationsConvidUnarchive
    intent: Restore a soft-archived conversation
    question: Can I undo a soft archive of a conversation?
  - id: postConversationsConvidRenameNewname
    intent: Rename a conversation
    question: How do I change the display name of a conversation?
  - id: conversationSetPurpose
    intent: Set a conversation's purpose
    question: How do I add a topic or description to a conversation?
  - id: getConversationsConvidMembers
    intent: List a conversation's members
    question: Who are the members of a conversation?
  phrasing_ops: 8
  slug: ringover-conversations-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: 'Access Ringover [Empower](https://www.ringover.com/sales-enablement-tool) AI features: call transcriptions, AI-generated summaries, key moments detection, mood analysis, and analytics. CDN URLs on a c'
  name: Ringover Empower API
  phrasing_intents:
  - id: getEmpowerCalls
    intent: List calls analyzed by Empower
    question: Which calls has Empower analyzed for a given date range?
  - id: deleteEmpowerCalls
    intent: Delete Empower-analyzed calls or their media
    question: Can I remove only the audio from Empower-analyzed calls and keep the call records?
  - id: postEmpowerLogsCalls
    intent: Get Empower call logs
    question: Can I get the call detail records (CDR) for a date range?
  - id: getEmpowerPlatformPlatformnameChannelChannelid
    intent: Get an Empower call UUID from a platform channel
    question: How do I find the Empower call UUID for a call on a specific platform channel?
  - id: postEmpowerChat
    intent: Ask Empower AI a question about a call
    question: Can I ask Empower AI to summarize a call's conversation history?
  - id: getEmpowerCallCalluuid
    intent: Get full details of an Empower-analyzed call
    question: What scores and metadata does Empower give a specific call?
  - id: getEmpowerCallCalluuidMoments
    intent: Get key moments detected in a call
    question: Which objections, commitments or questions did Empower detect in a call?
  - id: getEmpowerCallCalluuidSummary
    intent: Get the AI-generated summary of a call
    question: What does Empower's AI summary say about a call?
  phrasing_ops: 14
  slug: ringover-empower-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: 'Manage your Ringover groups. Groups organize users for call distribution (ring groups). You can list groups, manage members, configure ring duration, and toggle free access. **Permissions required:** '
  name: Ringover Groups API
  phrasing_intents:
  - id: getGroups
    intent: List call groups
    question: Which ring groups are set up for my team?
  - id: getGroupsGroupid
    intent: Get a call group's details
    question: How are calls distributed in a specific ring group?
  - id: patchGroupsGroupidIsjumperToggle
    intent: Toggle free access on a group
    question: How do I let users join and leave a group freely without an administrator?
  - id: postGroupsGroupidUsers
    intent: Add a user to a group
    question: How do I add a new person to a ring group?
  - id: deleteGroupsGroupidUsers
    intent: Remove users from a group
    question: How do I take someone off a ring group?
  - id: patchGroupsGroupidUsersUseridRing_durationRingduration
    intent: Change a user's ring duration in a group
    question: How long does a specific user's phone ring in a group?
  phrasing_ops: 6
  slug: ringover-groups-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: 'Retrieve your IVRs (Interactive Voice Response) and their scenarios. IVRs are the automated call routing systems configured on your Ringover account. **Permissions required:** - **Read** (`IVRs R`): L'
  name: Ringover Ivrs API
  phrasing_intents:
  - id: getIvrs
    intent: List IVR call flows
    question: Which IVR configurations exist for my team?
  - id: getIvrsIvrid
    intent: Get an IVR configuration
    question: What numbers and scenarios are attached to a specific IVR?
  - id: getIvrsIvridScenarios
    intent: List scenarios for an IVR
    question: What call flow variants does an IVR have?
  - id: getIvrsIvridScenariosScenarioid
    intent: Get one scenario of an IVR
    question: What does a specific scenario in an IVR do?
  - id: getScenarios
    intent: List all scenarios across IVRs
    question: Can I get every call flow in the team in one request?
  - id: getScenariosScenarioid
    intent: Get a scenario by ID
    question: Can I fetch a scenario without knowing which IVR it belongs to?
  - id: postIvrsIvridCallback
    intent: Call a number through an IVR
    question: How do I call a customer back through an IVR queue?
  phrasing_ops: 7
  slug: ringover-ivrs-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: '## Model Context Protocol The MCP endpoint exposes a **curated** set of Ringover operations to AI assistants (Claude, ChatGPT, Cursor, etc.) via the [Model Context Protocol](https://modelcontextprotoc'
  name: Ringover MCP API
  phrasing_intents:
  - id: mcpEndpoint
    intent: Call the Model Context Protocol endpoint
    question: How do I call Ringover tools through the MCP JSON-RPC endpoint?
  - id: mcpEndpointWithToken
    intent: Call MCP with token in the path
    question: Can an MCP client call the endpoint when it can't set headers or query strings?
  phrasing_ops: 2
  slug: ringover-mcp-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: 'Manage messages within conversations. List messages, archive and unarchive individual messages. **Permissions required:** - **Read** (`Conversations R`): List messages in a conversation. - **Write** ('
  name: Ringover Messages API
  phrasing_intents:
  - id: getConversationsConvidMessages
    intent: List messages in a conversation
    question: Can I read the first 100 messages of a conversation?
  - id: conversationPostMessageArchive
    intent: Soft archive a conversation message
    question: Can I soft archive a single message in a conversation?
  - id: conversationDeleteMessageArchive
    intent: Permanently archive a conversation message
    question: Can I permanently delete a message from a conversation?
  - id: conversationMessageUnarchive
    intent: Restore a soft-archived message
    question: Can I restore a message I soft-archived?
  phrasing_ops: 4
  slug: ringover-messages-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: 'Retrieve information about phone numbers assigned to your Ringover account. **Permissions required:** - **Read** (`Numbers R`): List and get number details. - **Write** (`Numbers W`): Manage team blac'
  name: Ringover Numbers API
  phrasing_intents:
  - id: getNumbers
    intent: List team phone numbers
    question: Which phone numbers are provisioned for my team?
  - id: getNumbersNumber
    intent: Get a phone number's details
    question: What is the country and configuration of a specific number?
  - id: patchNumbersNumber
    intent: Assign a phone number to a user, IVR or conference
    question: How do I assign a number to a user?
  phrasing_ops: 3
  slug: ringover-numbers-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: 'Retrieve real-time presence information about users: planning status, snooze status, connected device, and whether they are currently in a call. **Permissions required:** - `Users Read` for individual'
  name: Ringover Presences API
  phrasing_intents:
  - id: getUsersUseridPresences
    intent: Get one user's presence status
    question: Is a specific Ringover user available or on a call right now?
  - id: getPresences
    intent: List presence for all team members
    question: Can I see the presence status of every user on my team at once?
  phrasing_ops: 2
  slug: ringover-presences-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: Retrieve user profiles defined on your Ringover account. Each profile has an ID and a name. **Permissions required:** `Users Read` required. **Monitoring impact:** None — profiles are team-wide and al
  name: Ringover Profiles API
  phrasing_intents:
  - id: getProfiles
    intent: List team permission profiles
    question: Which permission profiles are defined for my team?
  - id: getProfilesProfileid
    intent: Get a team profile by ID
    question: How do I see the features and configuration of one team profile?
  phrasing_ops: 2
  slug: ringover-profiles-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: Ringover exposes a **SCIM 2.0** server (RFC 7643 / RFC 7644) so your identity provider (Okta, Microsoft Entra ID, OneLogin, …) can automatically provision, update and deprovision Ringover users and gr
  name: Ringover SCIM API
  phrasing_intents:
  - id: scimCreateUser
    intent: Provision a new SCIM user
    question: How do I onboard a new Ringover user over SCIM?
  - id: scimListUsers
    intent: List SCIM users
    question: Which team members are provisioned in Ringover?
  - id: scimSearchUsers
    intent: Search SCIM users with a body filter
    question: Can I search SCIM users using a filter in the request body?
  - id: scimGetUser
    intent: Get a SCIM user
    question: How do I look up one SCIM user by id?
  - id: scimReplaceUser
    intent: Replace a SCIM user's attributes
    question: Can I rename a SCIM user's email address?
  - id: scimPatchUser
    intent: Patch a SCIM user
    question: Can I change a SCIM user's roles without replacing them?
  - id: scimDeleteUser
    intent: Delete a SCIM user
    question: How do I deprovision a SCIM user?
  - id: scimCreateGroup
    intent: Create a SCIM ring group
    question: How do I create a new ring group over SCIM?
  phrasing_ops: 17
  slug: ringover-scim-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: 'Send SMS messages to phone numbers. Phone numbers must be in E.164 format. **Permissions required:** `Conversations Write` required. **Monitoring impact:** - *OFF*: You can send SMS from your own numb'
  name: Ringover Sms API
  phrasing_intents:
  - id: postPushSms
    intent: Send an SMS from a team number
    question: How do I send an SMS from my own phone number?
  - id: postPushSmsV1
    intent: Send a one-way SMS as admin
    question: Can an admin send a one-way SMS that recipients can't reply to?
  - id: postSmsOptOut
    intent: Opt a number out of SMS
    question: How do I stop sending SMS to a number a customer asked to stop?
  - id: postSmsOptIn
    intent: Opt a number back in to SMS
    question: How do I let a customer receive SMS again after they opted out?
  phrasing_ops: 4
  slug: ringover-sms-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: Retrieve the list of available snooze statuses and manage user snooze settings. Snooze temporarily changes a user's availability status. **Permissions required:** - No specific permission to list snoo
  name: Ringover Snoozes API
  phrasing_intents:
  - id: getSnoozes
    intent: List snooze labels
    question: What snooze labels are available for my team?
  phrasing_ops: 1
  slug: ringover-snoozes-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: Retrieve survey answers associated with calls. Surveys are customer satisfaction questionnaires triggered after calls. **Permissions required:** `Calls Read` required. **Monitoring impact:** None — su
  name: Ringover Surveys API
  phrasing_intents:
  - id: getCallsCallidSurveys
    intent: Get survey answers for a call
    question: Did the caller fill in the satisfaction survey after this call?
  phrasing_ops: 1
  slug: ringover-surveys-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: Manage call tags. Tags are labels you can assign to calls for categorization and reporting. Each tag has an ID, name, color, description, and creation date. **Permissions required:** - **Read** (`IVRs
  name: Ringover Tags API
  phrasing_intents:
  - id: getTags
    intent: List call tags
    question: What call tags have we defined for categorizing calls?
  - id: postTags
    intent: Create a call tag
    question: How do I add a new tag like follow-up to our call tags?
  - id: getTagsTagid
    intent: Get a call tag by ID
    question: What color and description does a particular call tag have?
  phrasing_ops: 3
  slug: ringover-tags-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: Manage team tasks. Create, list, and manage tasks associated with your team. **Permissions:** No specific permission required. A valid API key is sufficient.
  name: Ringover Task API
  phrasing_intents:
  - id: postPublicTasksTeam
    intent: List team tasks
    question: Which tasks are assigned to my Ringover team?
  - id: postPublicTasksTeamCreate_batch
    intent: Create tasks from a list of numbers
    question: How do I create tasks for several phone numbers at once?
  phrasing_ops: 2
  slug: ringover-task-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: 'The team object is a model of your Ringover team. It contains a list of related objects: - `numbers` and related information such as their type, country and prefix according to the country, - `users` '
  name: Ringover Teams API
  phrasing_intents:
  - id: getTeams
    intent: Get full team information
    question: Which phone numbers, IVRs and users belong to my team?
  - id: getTeamPlansData
    intent: Get subscription plans and licence counts
    question: How many licences do I have and how many are used?
  phrasing_ops: 2
  slug: ringover-teams-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: Retrieve call transcriptions. Access is controlled by a team-level setting — your team must have the transcription feature enabled. **Permissions required:** Transcription access is based on a team-le
  name: Ringover Transcriptions API
  phrasing_intents:
  - id: getTranscriptions
    intent: List call transcriptions
    question: Can I list transcriptions for calls within a date range?
  - id: getTranscriptionsCallid
    intent: Get one call transcription
    question: Can I fetch the transcription for a single call by its ID?
  phrasing_ops: 2
  slug: ringover-transcriptions-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: 'Manage your Ringover team members. Retrieve user information, manage plannings, check availability (presences/snooze), and organize user blacklists. **Permissions required:** - **Read** (`Users R`): G'
  name: Ringover Users API
  phrasing_intents:
  - id: getUsers
    intent: List all team users
    question: Who are the users on my team?
  - id: postUsers
    intent: Create a user by email and number (deprecated)
    question: How do I add a new user to the team from their email and phone number?
  - id: getUsersUserid
    intent: Get a user's profile and numbers
    question: What phone numbers and status does a specific user have?
  - id: deleteUsersUserid
    intent: Delete or archive a user
    question: How do I permanently delete a user's account?
  - id: postUsersUseridProfilesProfileid
    intent: Assign a profile to a user
    question: How do I change a user's telephony profile?
  - id: getUsersUseridPlannings
    intent: Get a user's weekly availability planning
    question: When is a user available each day of the week?
  - id: putUsersUseridPlannings
    intent: Replace a user's full weekly planning
    question: How do I set a user's availability for the whole week at once?
  - id: putUsersUseridPlanningsDay
    intent: Replace a user's planning for one day
    question: Can I change a user's availability for just one day?
  phrasing_ops: 12
  slug: ringover-users-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: 'Ringover uses webhooks to notify you any time that an event associated with your team occurs (ex: a new voicemail, the reception of a new message, a missed call...). A webhook is a URL that we call wi'
  name: Ringover Webhook API
  phrasing_intents:
  - id: listWebhooks
    intent: List my webhook subscriptions
    question: Which URLs am I currently receiving Ringover events at?
  - id: createWebhook
    intent: Subscribe a URL to events
    question: How do I start receiving Ringover events at my own URL?
  - id: getWebhook
    intent: Get one webhook subscription
    question: What events is a particular webhook currently subscribed to?
  - id: deleteWebhook
    intent: Unsubscribe a webhook
    question: How do I stop Ringover from delivering events to a URL?
  - id: replaceWebhookEvents
    intent: Replace a webhook's events
    question: How do I replace the full list of events a webhook receives?
  - id: addWebhookEvents
    intent: Add events to a webhook
    question: How do I subscribe an existing webhook to a new event type?
  phrasing_ops: 6
  slug: ringover-webhook-api
- baseURL: https://public-api.ringover.com/v2
  baseurl_source: declared
  description: Manage WhatsApp Business messaging. Send template messages, manage templates, and handle WhatsApp conversations. **Permissions:** No specific permission required. A valid API key is sufficient.
  name: Ringover WhatsApp API
  phrasing_intents:
  - id: sendWhatsappTemplate
    intent: Send a WhatsApp template message
    question: How do I send a WhatsApp template message to a customer's number?
  - id: createWhatsappTemplate
    intent: Create a WhatsApp message template
    question: How do I create a WhatsApp template for marketing messages?
  - id: putWhatsappTemplate
    intent: Update a WhatsApp template
    question: How do I change the category of an existing WhatsApp template?
  - id: deleteWhatsappTemplate
    intent: Delete a WhatsApp template
    question: How do I delete a WhatsApp template I no longer use?
  - id: getWhatsappAccounts
    intent: List WhatsApp accounts
    question: Which WhatsApp accounts are linked to my Ringover user?
  - id: getWhatsappTemplates
    intent: List WhatsApp templates for an account
    question: What WhatsApp templates are available on a particular WhatsApp account?
  - id: getWhatsappConversations
    intent: List WhatsApp conversations
    question: How do I see the WhatsApp conversations my WhatsApp account is handling?
  - id: sendWhatsappMessage
    intent: Send a text message in an existing WhatsApp conversation
    question: How do I reply to a customer in an existing WhatsApp conversation?
  phrasing_ops: 9
  slug: ringover-whatsapp-api
artifact_total: 107
asyncapis:
- description: ''
  name: Ringover Webhooks
  slug: ringover-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ringover/capabilities/ringover-capability-edges.yml
  title: Ringover Business Capability Map
  type: CapabilityMap
  url: capabilities/ringover-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ringover/agentic-access/ringover-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ringover-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ringover/rate-limits/ringover-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ringover-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ringover/plans/ringover-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ringover-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ringover/rules/ringover-rules.yml
  title: ''
  type: Spectral
  url: rules/ringover-rules.yml
- group: design
  href: https://artifacts.apis.io/ringover/json-ld/ringover-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ringover-context.jsonld
- group: design
  href: https://artifacts.apis.io/ringover/vocabulary/ringover-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ringover-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ringover/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ringover/asyncapi/ringover-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ringover-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ringover/data-model/ringover-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ringover-data-model.yml
- group: design
  href: https://artifacts.apis.io/ringover/conventions/ringover-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ringover-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ringover/authentication/ringover-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ringover-authentication.yml
- group: design
  href: https://artifacts.apis.io/ringover/lifecycle/ringover-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ringover-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ringover/errors/ringover-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ringover-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ringover/conformance/ringover-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ringover-conformance.yml
- group: other
  href: https://artifacts.apis.io/ringover/overlays/ringover-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ringover-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ringover/llms/ringover-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ringover-llms.txt
- group: agent
  href: https://artifacts.apis.io/ringover/well-known/ringover-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ringover-well-known.yml
- group: other
  href: https://artifacts.apis.io/ringover/hosts/ringover-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ringover-hosts.yml
- group: other
  href: https://artifacts.apis.io/ringover/vendors/ringover-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ringover-vendors.yml
- group: build
  href: https://artifacts.apis.io/ringover/packages/ringover-packages.yml
  title: ''
  type: SDKs
  url: packages/ringover-packages.yml
- group: build
  href: https://artifacts.apis.io/ringover/packages/ringover-packages.yml
  title: ''
  type: Packages
  url: packages/ringover-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.ringover.com/webhooks
- group: auth
  title: ''
  type: Security
  url: https://www.ringover.com/security
- group: docs
  title: ''
  type: APIReference
  url: https://developer.ringover.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ringover
- group: auth
  href: https://artifacts.apis.io/ringover/security/ringover-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ringover-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ringover.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ringover.com/features
- group: operate
  title: ''
  type: Support
  url: https://www.ringover.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.ringover.com/news
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ringover.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.ringover.com/free-trial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ringover.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ringover.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://www.ringover.com/status
- group: commercial
  href: https://artifacts.apis.io/ringover/terms/ringover-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ringover-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ringover/privacy/ringover-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ringover-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ringover/eligibility/ringover-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ringover-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ringover/data-license/ringover-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ringover-data-license.yml
created: '2026-10-28'
description: Ringover provides a cloud‑based business phone system that unifies voice calling, messaging, and collaboration tools into a single platform. It offers features such as AI‑enhanced call handling, virtual numbers, call routing, analytics, and integrations with CRM and productivity applications, targeting enterprises and remote teams. The service is delivered via a web app and mobile apps, with a focus on scalability, security, and AI‑driven assistance for agents.
finops:
- has_sources: true
  method: derived
  name: Ringover Finops
  primary_unit: user
  service_category: ''
  slug: ringover-finops
  template: false
image: https://www.ringover.com/favicon.ico
json_schemas:
- name: add_user_group
  property_count: 0
  slug: ringover-add-user-group
- name: blacklist_list
  property_count: 6
  slug: ringover-blacklist-list
- name: blacklist
  property_count: 5
  slug: ringover-blacklist
- name: body_oneway_sms
  property_count: 4
  slug: ringover-body-oneway-sms
- name: body_push_sms
  property_count: 6
  slug: ringover-body-push-sms
- name: body_sms_opt_in
  property_count: 1
  slug: ringover-body-sms-opt-in
- name: body_sms_opt_out
  property_count: 1
  slug: ringover-body-sms-opt-out
- name: callEmpower
  property_count: 31
  slug: ringover-call-empower
- name: callback_list
  property_count: 2
  slug: ringover-callback-list
- name: calls_filter
  property_count: 22
  slug: ringover-calls-filter
- name: campaign_calllist_add_numbers
  property_count: 1
  slug: ringover-campaign-calllist-add-numbers
- name: campaign_calllist_full
  property_count: 28
  slug: ringover-campaign-calllist-full
- name: campaign_calllist_groups_list
  property_count: 27
  slug: ringover-campaign-calllist-groups-list
- name: campaign_calllist_list
  property_count: 7
  slug: ringover-campaign-calllist-list
- name: campaign_calllist_numbers_list
  property_count: 28
  slug: ringover-campaign-calllist-numbers-list
- name: conference_list
  property_count: 2
  slug: ringover-conference-list
- name: conference
  property_count: 3
  slug: ringover-conference
- name: contact_filter
  property_count: 5
  slug: ringover-contact-filter
- name: contact_full
  property_count: 17
  slug: ringover-contact-full
- name: contact_list
  property_count: 8
  slug: ringover-contact-list
- name: conversation_light
  property_count: 22
  slug: ringover-conversation-light
- name: conversation_message_list
  property_count: 14
  slug: ringover-conversation-message-list
- name: create_task_batch
  property_count: 9
  slug: ringover-create-task-batch
- name: empowerLogsCallsRequest
  property_count: 36
  slug: ringover-empower-logs-calls-request
- name: empowerLogsCallsResponse
  property_count: 6
  slug: ringover-empower-logs-calls-response
- name: event_dtmf
  property_count: 1
  slug: ringover-event-dtmf
- name: event_transfer
  property_count: 1
  slug: ringover-event-transfer
- name: getCallEmpowerResBody
  property_count: 30
  slug: ringover-get-call-empower-res-body
- name: group_full
  property_count: 6
  slug: ringover-group-full
- name: group_list
  property_count: 2
  slug: ringover-group-list
- name: ivr_list
  property_count: 2
  slug: ringover-ivr-list
- name: ivr
  property_count: 6
  slug: ringover-ivr
- name: JsonRpcRequest
  property_count: 4
  slug: ringover-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: ringover-json-rpc-response
- name: logs
  property_count: 7
  slug: ringover-logs
- name: new_contact_request
  property_count: 1
  slug: ringover-new-contact-request
- name: new_contact
  property_count: 5
  slug: ringover-new-contact
- name: number_light
  property_count: 2
  slug: ringover-number-light
- name: number_list
  property_count: 2
  slug: ringover-number-list
- name: number
  property_count: 10
  slug: ringover-number
- name: plans_data_response
  property_count: 0
  slug: ringover-plans-data-response
- name: profile_list
  property_count: 0
  slug: ringover-profile-list
- name: profile
  property_count: 2
  slug: ringover-profile
- name: request_callback
  property_count: 5
  slug: ringover-request-callback
- name: request_ivr_callback
  property_count: 5
  slug: ringover-request-ivr-callback
- name: request_new_blacklist
  property_count: 3
  slug: ringover-request-new-blacklist
- name: response_oneway_sms
  property_count: 1
  slug: ringover-response-oneway-sms
- name: response_push_sms
  property_count: 2
  slug: ringover-response-push-sms
- name: scenario_list
  property_count: 2
  slug: ringover-scenario-list
- name: scenario
  property_count: 6
  slug: ringover-scenario
- name: scim_group
  property_count: 6
  slug: ringover-scim-group
- name: scim_list_response
  property_count: 5
  slug: ringover-scim-list-response
- name: scim_patch_op
  property_count: 2
  slug: ringover-scim-patch-op
- name: scim_search_request
  property_count: 8
  slug: ringover-scim-search-request
- name: scim_service_provider_config
  property_count: 0
  slug: ringover-scim-service-provider-config
- name: scim_user
  property_count: 11
  slug: ringover-scim-user
- name: snooze_label
  property_count: 6
  slug: ringover-snooze-label
- name: surveys_list
  property_count: 2
  slug: ringover-surveys-list
- name: tag_list
  property_count: 2
  slug: ringover-tag-list
- name: tag
  property_count: 5
  slug: ringover-tag
- name: task
  property_count: 11
  slug: ringover-task
- name: team
  property_count: 14
  slug: ringover-team
- name: team_task_request
  property_count: 10
  slug: ringover-team-task-request
- name: transcription_list
  property_count: 0
  slug: ringover-transcription-list
- name: user_presences
  property_count: 10
  slug: ringover-user-presences
- name: users_presences
  property_count: 2
  slug: ringover-users-presences
jsonld:
- class_count: 120
  name: Ringover Context
  property_count: 370
  slug: ringover-context
layout: provider
modified: '2026-10-28'
name: Ringover
nav: Providers
network: true
overview: 'Ringover publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Blacklist API, Callbacks API, Calls API, and 25 more. Tagged areas include Communications, Cloud, VoIP, Collaboration, and Artificial Intelligence.


  The Ringover catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ringover''s developer surface includes authentication, API reference, documentation, support, engineering blog, pricing, signup flow, and 33 more developer resources.'
plans:
- name: Ringover Plans Pricing
  plan_count: 4
  slug: ringover-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: Ringover Rate Limits
  slug: ringover-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Ringover API Rules
  rule_count: 16
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 2
  slug: ringover-rules
score:
  band: strong
  composite: 62.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 60.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.47
  coverage:
    artifact_dirs: 47
    catalog_earned: 79.8
    catalog_earned_first_party: 12.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 48.1
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 62.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/ringover/ringover-2026-11-03T142315.png
security:
- kind: authentication
  name: Ringover Authentication
  slug: ringover-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ringover Domain Security
  slug: ringover-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: create-contact
  slug: ringover-create-contact
  url: https://artifacts.apis.io/ringover/skills/ringover-create-contact.md
- name: get-teams
  slug: ringover-get-teams
  url: https://artifacts.apis.io/ringover/skills/ringover-get-teams.md
- name: list-users
  slug: ringover-list-users
  url: https://artifacts.apis.io/ringover/skills/ringover-list-users.md
- name: make-call
  slug: ringover-make-call
  url: https://artifacts.apis.io/ringover/skills/ringover-make-call.md
slug: ringover
tags:
- Communications
- Cloud
- VoIP
- Collaboration
- Artificial Intelligence
website: https://ringover.com/
---
