---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 160
  human_in_the_loop: 8
  name: Amazon Chime SDK Agentic Access
  operation_count: 258
  slug: amazon-chime-agentic-access
  summary_line: 258 operations · 160 acting · 8 human-in-the-loop
api_count: 47
apis:
- baseURL: https://chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Accounts API from Amazon Chime SDK — 2 operation(s) for chime accounts.
  name: Amazon Chime SDK Chime Accounts API
  phrasing_intents:
  - id: CreateAccount
    intent: Create a Team Amazon Chime account
    question: How do I create a new Amazon Chime account for my organization?
  - id: ListAccounts
    intent: List Amazon Chime accounts
    question: Which Amazon Chime accounts exist under my AWS account?
  - id: DeleteAccount
    intent: Delete an Amazon Chime account
    question: How do I delete an Amazon Chime account?
  - id: GetAccount
    intent: Get details of an Amazon Chime account
    question: What type is a given Amazon Chime account, and which licenses does it support?
  - id: UpdateAccount
    intent: Rename or change the default license of an account
    question: Can I rename an existing Amazon Chime account?
  phrasing_ops: 5
  slug: amazon-chime-accounts-api
- baseURL: https://identity-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Admins API from Amazon Chime SDK — 2 operation(s) for chime admins.
  name: Amazon Chime SDK Chime Admins API
  phrasing_intents:
  - id: CreateAppInstanceAdmin
    intent: Promote a user or bot to AppInstance admin
    question: How do I make a user an administrator of my AppInstance?
  - id: ListAppInstanceAdmins
    intent: List the admins of an AppInstance
    question: Who are the administrators of my Chime AppInstance?
  - id: DeleteAppInstanceAdmin
    intent: Demote an AppInstance admin back to user
    question: How do I remove admin privileges from a user on my AppInstance?
  - id: DescribeAppInstanceAdmin
    intent: Get an AppInstance admin's details
    question: What are the details of a specific AppInstance administrator?
  phrasing_ops: 4
  slug: amazon-chime-admins-api
- baseURL: https://identity-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime App Instance Bots API from Amazon Chime SDK — 2 operation(s) for chime app instance bots.
  name: Amazon Chime SDK Chime App Instance Bots API
  phrasing_intents:
  - id: CreateAppInstanceBot
    intent: Create a bot on an AppInstance
    question: How do I register a bot user on my AppInstance?
  - id: ListAppInstanceBots
    intent: List bots on an AppInstance
    question: Which bots are registered on my Chime AppInstance?
  - id: DeleteAppInstanceBot
    intent: Delete an AppInstance bot
    question: How do I remove a bot from my AppInstance?
  - id: DescribeAppInstanceBot
    intent: Get an AppInstance bot's details
    question: What name and metadata does a bot on my AppInstance have?
  - id: UpdateAppInstanceBot
    intent: Rename or retag an AppInstance bot
    question: Can I rename an existing bot on my AppInstance?
  phrasing_ops: 5
  slug: amazon-chime-app-instance-bots-api
- baseURL: https://identity-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime App Instance Users API from Amazon Chime SDK — 2 operation(s) for chime app instance users.
  name: Amazon Chime SDK Chime App Instance Users API
  phrasing_intents:
  - id: CreateAppInstanceUser
    intent: Create a user in an AppInstance
    question: How do I add a new user to my Chime AppInstance?
  - id: ListAppInstanceUsers
    intent: List users in an AppInstance
    question: Which users have been created under my Chime AppInstance?
  - id: DeleteAppInstanceUser
    intent: Delete an AppInstance user
    question: How do I remove a user from my AppInstance?
  - id: DescribeAppInstanceUser
    intent: Get an AppInstance user
    question: What are the details of a specific AppInstance user?
  - id: UpdateAppInstanceUser
    intent: Update an AppInstance user
    question: Can I rename an existing AppInstance user?
  phrasing_ops: 5
  slug: amazon-chime-app-instance-users-api
- baseURL: https://identity-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime App Instances API from Amazon Chime SDK — 2 operation(s) for chime app instances.
  name: Amazon Chime SDK Chime App Instances API
  phrasing_intents:
  - id: CreateAppInstance
    intent: Create a messaging app instance
    question: How do I create a new messaging app instance for my Chime account?
  - id: ListAppInstances
    intent: List messaging app instances
    question: Which Amazon Chime SDK messaging app instances exist in my account?
  - id: DeleteAppInstance
    intent: Delete an app instance
    question: How do I delete an app instance and its data?
  - id: DescribeAppInstance
    intent: Get an app instance's details
    question: What are the details of a specific app instance?
  - id: UpdateAppInstance
    intent: Update an app instance's metadata
    question: How do I rename an existing app instance?
  phrasing_ops: 5
  slug: amazon-chime-app-instances-api
- baseURL: https://meetings-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Attendees API from Amazon Chime SDK — 4 operation(s) for chime attendees.
  name: Amazon Chime SDK Chime Attendees API
  phrasing_intents:
  - id: BatchCreateAttendee
    intent: Add up to 100 attendees to a meeting
    question: How do I add many attendees to a Chime SDK meeting at once?
  - id: BatchUpdateAttendeeCapabilitiesExcept
    intent: Change attendee capabilities for all but some
    question: How do I turn off a capability for most attendees but keep it on for a few?
  - id: CreateAttendee
    intent: Add one attendee to a meeting
    question: How do I add a single attendee to a Chime SDK meeting?
  - id: ListAttendees
    intent: List attendees in a meeting
    question: Who is in a Chime SDK meeting?
  - id: DeleteAttendee
    intent: Remove an attendee from a meeting
    question: How do I remove someone from a Chime SDK meeting?
  - id: GetAttendee
    intent: Get an attendee's details
    question: What are the details of one attendee in a meeting?
  phrasing_ops: 6
  slug: amazon-chime-attendees-api
- baseURL: https://messaging-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Bans API from Amazon Chime SDK — 2 operation(s) for chime bans.
  name: Amazon Chime SDK Chime Bans API
  phrasing_intents:
  - id: CreateChannelBan
    intent: Ban a user from a channel
    question: How do I permanently kick a member out of a channel?
  - id: ListChannelBans
    intent: List users banned from a channel
    question: Who is banned from a Chime channel?
  - id: DeleteChannelBan
    intent: Unban a user from a channel
    question: How do I let a banned user rejoin a channel?
  - id: DescribeChannelBan
    intent: Get a channel ban
    question: When does a ban on a channel expire?
  phrasing_ops: 4
  slug: amazon-chime-bans-api
- baseURL: https://chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Bots API from Amazon Chime SDK — 2 operation(s) for chime bots.
  name: Amazon Chime SDK Chime Bots API
  phrasing_intents:
  - id: CreateBot
    intent: Create a bot
    question: How do I register a new bot for my account?
  - id: ListBots
    intent: List bots in an account
    question: Which bots are registered on my Amazon Chime Enterprise account?
  - id: GetBot
    intent: Get a bot's details
    question: What is the status and email of a specific bot?
  - id: UpdateBot
    intent: Start or stop a bot
    question: How do I stop a bot from running?
  phrasing_ops: 4
  slug: amazon-chime-bots-api
- baseURL: https://messaging-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Channel Flows API from Amazon Chime SDK — 2 operation(s) for chime channel flows.
  name: Amazon Chime SDK Chime Channel Flows API
  phrasing_intents:
  - id: AssociateChannelFlow
    intent: Associate a channel flow with a channel
    question: How do I route all messages in a channel through a Lambda processor?
  - id: CreateChannelFlow
    intent: Create a channel flow with processors
    question: How do I create a channel flow that strips profanity from messages?
  - id: ListChannelFlows
    intent: List channel flows in an AppInstance
    question: Which channel flows exist in my Chime AppInstance?
  - id: DeleteChannelFlow
    intent: Delete a channel flow
    question: How do I delete a channel flow I no longer use?
  - id: DescribeChannelFlow
    intent: Get a channel flow's details
    question: What processors are attached to a given channel flow?
  - id: UpdateChannelFlow
    intent: Update a channel flow's processors
    question: Can I change the Lambda processors on an existing channel flow?
  - id: DisassociateChannelFlow
    intent: Stop a channel flow from processing a channel
    question: How do I stop a channel flow from processing messages in one channel?
  phrasing_ops: 7
  slug: amazon-chime-channel-flows-api
- baseURL: https://messaging-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Channels API from Amazon Chime SDK — 6 operation(s) for chime channels.
  name: Amazon Chime SDK Chime Channels API
  phrasing_intents:
  - id: CreateChannel
    intent: Create a channel
    question: How do I create a new chat channel for my team?
  - id: ListChannels
    intent: List channels in an AppInstance
    question: Which public channels exist in my Chime AppInstance?
  - id: DeleteChannel
    intent: Delete a channel
    question: How do I permanently remove a channel?
  - id: DescribeChannel
    intent: Get a channel's details
    question: What are the details of a specific channel?
  - id: UpdateChannel
    intent: Update a channel's name or metadata
    question: Can I rename an existing channel?
  - id: ListChannelMembershipsForAppInstanceUser
    intent: List channels a user belongs to
    question: Which channels is a given user a member of?
  - id: ListChannelsAssociatedWithChannelFlow
    intent: List channels using a channel flow
    question: Which channels are associated with a channel flow?
  - id: ListChannelsModeratedByAppInstanceUser
    intent: List channels a user moderates
    question: Which channels is a user currently moderating?
  phrasing_ops: 9
  slug: amazon-chime-channels-api
- baseURL: https://voice-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Emergency Calling Configuration API from Amazon Chime SDK — 1 operation(s) for chime emergency calling configuration.
  name: Amazon Chime SDK Chime Emergency Calling Configuration API
  phrasing_intents:
  - id: DeleteVoiceConnectorEmergencyCallingConfiguration
    intent: Remove emergency calling settings from a Voice Connector
    question: Can I clear the emergency calling details from a Voice Connector?
  - id: GetVoiceConnectorEmergencyCallingConfiguration
    intent: Get a Voice Connector's emergency calling settings
    question: Which emergency calling settings are configured on my Voice Connector?
  - id: PutVoiceConnectorEmergencyCallingConfiguration
    intent: Update a Voice Connector's emergency calling settings
    question: How do I change the emergency calling settings on a Voice Connector?
  phrasing_ops: 3
  slug: amazon-chime-emergency-calling-configuration-api
- baseURL: https://identity-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Endpoints API from Amazon Chime SDK — 3 operation(s) for chime endpoints.
  name: Amazon Chime SDK Chime Endpoints API
  phrasing_intents:
  - id: GetMessagingSessionEndpoint
    intent: Get the messaging session endpoint
    question: What endpoint do I use for messaging in a Chime app instance?
  - id: DeregisterAppInstanceUserEndpoint
    intent: Deregister an app instance user endpoint
    question: How do I stop a user endpoint from receiving messages?
  - id: DescribeAppInstanceUserEndpoint
    intent: Describe an app instance user endpoint
    question: What are the details of one endpoint registered for an app instance user?
  - id: UpdateAppInstanceUserEndpoint
    intent: Update an app instance user endpoint
    question: How do I rename an endpoint registered for an app instance user?
  - id: ListAppInstanceUserEndpoints
    intent: List endpoints for an app instance user
    question: Which endpoints are registered for an app instance user?
  - id: RegisterAppInstanceUserEndpoint
    intent: Register an endpoint for an app instance user
    question: How do I register a mobile push notification endpoint for a user?
  phrasing_ops: 6
  slug: amazon-chime-endpoints-api
- baseURL: https://chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Events Configuration API from Amazon Chime SDK — 1 operation(s) for chime events configuration.
  name: Amazon Chime SDK Chime Events Configuration API
  phrasing_intents:
  - id: DeleteEventsConfiguration
    intent: Remove a bot's outgoing events configuration
    question: How do I stop a bot from receiving outgoing events?
  - id: GetEventsConfiguration
    intent: Get a bot's outgoing events configuration
    question: Where is my bot's HTTPS endpoint or Lambda function for outgoing events?
  - id: PutEventsConfiguration
    intent: Set up outgoing events for a bot
    question: Which endpoint receives the outgoing events my bot sends to Chime?
  phrasing_ops: 3
  slug: amazon-chime-events-configuration-api
- baseURL: https://voice-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime External Systems Configuration API from Amazon Chime SDK — 1 operation(s) for chime external systems configuration.
  name: Amazon Chime SDK Chime External Systems Configuration API
  phrasing_intents:
  - id: DeleteVoiceConnectorExternalSystemsConfiguration
    intent: Delete a Voice Connector's external systems config
    question: How do I remove the external systems configuration from a Voice Connector?
  - id: GetVoiceConnectorExternalSystemsConfiguration
    intent: Get a Voice Connector's external systems config
    question: Which contact center and session border controller types are configured on a Voice Connector?
  - id: PutVoiceConnectorExternalSystemsConfiguration
    intent: Set a Voice Connector's external systems config
    question: How do I configure a contact center system on a Voice Connector?
  phrasing_ops: 3
  slug: amazon-chime-external-systems-configuration-api
- baseURL: https://voice-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Logging Configuration API from Amazon Chime SDK — 2 operation(s) for chime logging configuration.
  name: Amazon Chime SDK Chime Logging Configuration API
  phrasing_intents:
  - id: GetSipMediaApplicationLoggingConfiguration
    intent: Get a SIP media application's logging config
    question: Is SIP media application logging enabled for my SIP media application?
  - id: PutSipMediaApplicationLoggingConfiguration
    intent: Update a SIP media application's logging config
    question: How do I turn on SIP message logging for a SIP media application?
  - id: GetVoiceConnectorLoggingConfiguration
    intent: Get a Voice Connector's logging config
    question: Is SIP message logging enabled on my Voice Connector?
  - id: PutVoiceConnectorLoggingConfiguration
    intent: Update a Voice Connector's logging config
    question: How do I enable SIP message logging on a Voice Connector?
  phrasing_ops: 4
  slug: amazon-chime-logging-configuration-api
- baseURL: https://media-pipelines-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Media Insights Pipeline Configurations API from Amazon Chime SDK — 2 operation(s) for chime media insights pipeline configurations.
  name: Amazon Chime SDK Chime Media Insights Pipeline Configurations API
  phrasing_intents:
  - id: CreateMediaInsightsPipelineConfiguration
    intent: Create a media insights pipeline configuration
    question: How do I set up a media insights pipeline with its own access role?
  - id: ListMediaInsightsPipelineConfigurations
    intent: List media insights pipeline configurations
    question: Which media insights pipeline configurations are available for my account?
  - id: DeleteMediaInsightsPipelineConfiguration
    intent: Delete a media insights pipeline configuration
    question: How do I remove a media insights pipeline configuration I no longer use?
  - id: GetMediaInsightsPipelineConfiguration
    intent: Get a media insights pipeline configuration
    question: What elements and role does a specific media insights pipeline configuration use?
  - id: UpdateMediaInsightsPipelineConfiguration
    intent: Update a media insights pipeline configuration
    question: How do I change the role a media insights pipeline uses?
  phrasing_ops: 5
  slug: amazon-chime-media-insights-pipeline-configurations-api
- baseURL: https://media-pipelines-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Media Pipeline Kinesis Video Stream Pools API from Amazon Chime SDK — 2 operation(s) for chime media pipeline kinesis video stream pools.
  name: Amazon Chime SDK Chime Media Pipeline Kinesis Video Stream Pools API
  phrasing_intents:
  - id: CreateMediaPipelineKinesisVideoStreamPool
    intent: Create a Kinesis video stream pool
    question: How do I create a Kinesis video stream pool for media pipelines?
  - id: ListMediaPipelineKinesisVideoStreamPools
    intent: List Kinesis video stream pools
    question: Which Kinesis video stream pools are available for media pipelines?
  - id: DeleteMediaPipelineKinesisVideoStreamPool
    intent: Delete a Kinesis video stream pool
    question: How do I delete a Kinesis video stream pool from a media pipeline?
  - id: GetMediaPipelineKinesisVideoStreamPool
    intent: Get a Kinesis video stream pool
    question: What stream configuration does a Kinesis video stream pool have?
  - id: UpdateMediaPipelineKinesisVideoStreamPool
    intent: Update a Kinesis video stream pool
    question: Can I change the stream configuration of an existing Kinesis video stream pool?
  phrasing_ops: 5
  slug: amazon-chime-media-pipeline-kinesis-video-stream-pools-api
- baseURL: https://meetings-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Meetings API from Amazon Chime SDK — 3 operation(s) for chime meetings.
  name: Amazon Chime SDK Chime Meetings API
  phrasing_intents:
  - id: CreateMeeting
    intent: Create a meeting with no attendees
    question: How do I create an empty Chime meeting in a specific media Region?
  - id: CreateMeetingWithAttendees
    intent: Create a meeting with attendees
    question: Can I create a meeting and add attendees to it at the same time?
  - id: DeleteMeeting
    intent: Delete a meeting
    question: How do I end a meeting and disconnect everyone?
  - id: GetMeeting
    intent: Get a meeting's details
    question: What are the details of a Chime SDK meeting?
  phrasing_ops: 4
  slug: amazon-chime-meetings-api
- baseURL: https://messaging-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Memberships API from Amazon Chime SDK — 6 operation(s) for chime memberships.
  name: Amazon Chime SDK Chime Memberships API
  phrasing_intents:
  - id: BatchCreateChannelMembership
    intent: Add several users to a channel at once
    question: How do I invite a batch of users to a channel in one call?
  - id: CreateChannelMembership
    intent: Add one member to a channel
    question: How do I invite a single person to a chat channel?
  - id: ListChannelMemberships
    intent: List the members of a channel
    question: Who belongs to a given Chime channel?
  - id: DeleteChannelMembership
    intent: Remove a user from a channel
    question: How do I kick a user out of a channel?
  - id: DescribeChannelMembership
    intent: Get a user's channel membership details
    question: What role does a user have in a channel?
  - id: BatchCreateRoomMembership
    intent: Add many users to a chat room at once
    question: How do I add up to 50 members to a chat room in one call?
  - id: CreateRoomMembership
    intent: Add one member to a chat room
    question: How do I add one user to a chat room in my Chime Enterprise account?
  - id: ListRoomMemberships
    intent: List members of a chat room
    question: Who is in a chat room?
  phrasing_ops: 10
  slug: amazon-chime-memberships-api
- baseURL: https://messaging-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Messages API from Amazon Chime SDK — 2 operation(s) for chime messages.
  name: Amazon Chime SDK Chime Messages API
  phrasing_intents:
  - id: DeleteChannelMessage
    intent: Delete a message in a channel
    question: How do I delete a message from a channel?
  - id: GetChannelMessage
    intent: Get a message in a channel
    question: How do I read the full content of one message in a Chime channel?
  - id: UpdateChannelMessage
    intent: Edit a message in a channel
    question: How do I edit the content of a message a user sent in a channel?
  - id: ListChannelMessages
    intent: List messages in a channel
    question: What messages have been sent in a channel?
  - id: SendChannelMessage
    intent: Send a message to a channel
    question: How do I send a message to a Chime channel?
  phrasing_ops: 5
  slug: amazon-chime-messages-api
- baseURL: https://messaging-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Moderators API from Amazon Chime SDK — 2 operation(s) for chime moderators.
  name: Amazon Chime SDK Chime Moderators API
  phrasing_intents:
  - id: CreateChannelModerator
    intent: Make a user a channel moderator
    question: How do I promote a user to moderator of a channel?
  - id: ListChannelModerators
    intent: List the moderators of a channel
    question: Who are the moderators of a Chime channel?
  - id: DeleteChannelModerator
    intent: Remove a user as a channel moderator
    question: How do I take away a user's moderator status?
  - id: DescribeChannelModerator
    intent: Get a channel moderator's details
    question: What are the details of one channel moderator?
  phrasing_ops: 4
  slug: amazon-chime-moderators-api
- baseURL: https://chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Operation API from Amazon Chime SDK — 20 operation(s) for chime operation.
  name: Amazon Chime SDK Chime Operation API
  phrasing_intents:
  - id: ChannelFlowCallback
    intent: Respond to a channel message processor callback
    question: How does a channel message processor callback tell Chime whether to update, deny or leave a message?
  - id: RedactChannelMessage
    intent: Redact a message in a messaging channel
    question: How do I redact a single message in a messaging channel?
  - id: StopSpeakerSearchTask
    intent: Stop a speaker search in a media pipeline
    question: Can I stop a speaker search that is running inside a media insights pipeline?
  - id: StopVoiceToneAnalysisTask
    intent: Stop a voice tone analysis in a media pipeline
    question: Can I stop a voice tone analysis that is running in a media insights pipeline?
  - id: AssociatePhoneNumbersWithVoiceConnector
    intent: Associate phone numbers with a voice connector
    question: How do I associate phone numbers with a voice connector?
  - id: AssociatePhoneNumbersWithVoiceConnectorGroup
    intent: Assign phone numbers to a Voice Connector group
    question: Which phone numbers can I attach to a Voice Connector group?
  - id: DisassociatePhoneNumbersFromVoiceConnector
    intent: Disassociate phone numbers from a voice connector
    question: How do I disassociate phone numbers from a voice connector?
  - id: DisassociatePhoneNumbersFromVoiceConnectorGroup
    intent: Detach phone numbers from a Voice Connector group
    question: How do I detach phone numbers from a Voice Connector group?
  phrasing_ops: 20
  slug: amazon-chime-operation-api
- baseURL: https://voice-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Operations API from Amazon Chime SDK — 23 operation(s) for chime operations.
  name: Amazon Chime SDK Chime Operations API
  phrasing_intents:
  - id: StartMeetingTranscription
    intent: Start live transcription for a meeting
    question: How do I start live transcription for a Chime SDK meeting?
  - id: StopMeetingTranscription
    intent: Stop live transcription for a meeting
    question: How do I stop live transcription for a meeting?
  - id: UpdateAttendeeCapabilities
    intent: Update an attendee's video and audio capabilities
    question: How do I change an attendee's video or audio capabilities in a meeting?
  - id: AssociateChannelFlow
    intent: Attach a channel flow to a channel
    question: How do I route all messages in a channel through a channel flow processor?
  - id: DisassociateChannelFlow
    intent: Detach a channel flow from a channel
    question: How do I stop a channel flow from processing messages in a channel?
  - id: GetChannelMembershipPreferences
    intent: Get a user's channel preferences
    question: What are my notification and chat preferences for a channel?
  - id: PutChannelMembershipPreferences
    intent: Set a user's channel preferences
    question: How do I change my notification settings for a channel?
  - id: ListSubChannels
    intent: List sub-channels of an elastic channel
    question: Which sub-channels belong to an elastic channel?
  phrasing_ops: 25
  slug: amazon-chime-operations-api
- baseURL: https://voice-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Origination API from Amazon Chime SDK — 1 operation(s) for chime origination.
  name: Amazon Chime SDK Chime Origination API
  phrasing_intents:
  - id: DeleteVoiceConnectorOrigination
    intent: Delete a Voice Connector's origination settings
    question: How do I remove the origination settings from a Voice Connector?
  - id: GetVoiceConnectorOrigination
    intent: Get a Voice Connector's origination settings
    question: Which phone numbers can reach my Voice Connector?
  - id: PutVoiceConnectorOrigination
    intent: Update a Voice Connector's origination settings
    question: How do I allow specific phone numbers to reach my Voice Connector?
  phrasing_ops: 3
  slug: amazon-chime-origination-api
- baseURL: https://voice-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Phone Number Orders API from Amazon Chime SDK — 2 operation(s) for chime phone number orders.
  name: Amazon Chime SDK Chime Phone Number Orders API
  phrasing_intents:
  - id: CreatePhoneNumberOrder
    intent: Order phone numbers
    question: How do I order phone numbers for my account?
  - id: ListPhoneNumberOrders
    intent: List phone number orders
    question: Which phone number orders have I placed on my account?
  - id: GetPhoneNumberOrder
    intent: Get a phone number order
    question: What is the status of a phone number order I placed?
  phrasing_ops: 3
  slug: amazon-chime-phone-number-orders-api
- baseURL: https://voice-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Phone Numbers API from Amazon Chime SDK — 4 operation(s) for chime phone numbers.
  name: Amazon Chime SDK Chime Phone Numbers API
  phrasing_intents:
  - id: BatchDeletePhoneNumber
    intent: Queue phone numbers for deletion
    question: How do I remove several phone numbers from my account at once?
  - id: BatchUpdatePhoneNumber
    intent: Update many phone numbers in one request
    question: Can I change the product type or calling name of several numbers in a single request?
  - id: DeletePhoneNumber
    intent: Delete a phone number
    question: How do I permanently remove a phone number from my account?
  - id: GetPhoneNumber
    intent: Look up a phone number's details
    question: What capabilities and product type does a specific phone number have?
  - id: UpdatePhoneNumber
    intent: Change a phone number's name or calling name
    question: How do I change the outbound calling name on a phone number?
  - id: ListPhoneNumbers
    intent: List phone numbers
    question: Which phone numbers does my account have?
  phrasing_ops: 6
  slug: amazon-chime-phone-numbers-api
- baseURL: https://voice-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Programmable Numbers API from Amazon Chime SDK — 1 operation(s) for chime programmable numbers.
  name: Amazon Chime SDK Chime Programmable Numbers API
  phrasing_intents:
  - id: DeleteVoiceConnectorProxy
    intent: Remove a Voice Connector's proxy settings
    question: How do I stop proxy sessions on a Voice Connector?
  - id: GetVoiceConnectorProxy
    intent: Get a Voice Connector's proxy settings
    question: What proxy configuration is set on my Voice Connector?
  - id: PutVoiceConnectorProxy
    intent: Set a Voice Connector's proxy settings
    question: How do I set the default session expiry for proxy calls?
  phrasing_ops: 3
  slug: amazon-chime-programmable-numbers-api
- baseURL: https://voice-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Proxy Sessions API from Amazon Chime SDK — 2 operation(s) for chime proxy sessions.
  name: Amazon Chime SDK Chime Proxy Sessions API
  phrasing_intents:
  - id: CreateProxySession
    intent: Create a proxy session for a Voice Connector
    question: How do I give participants a proxy phone number for a call?
  - id: ListProxySessions
    intent: List proxy sessions on a Voice Connector
    question: Which proxy sessions are running on my Voice Connector?
  - id: DeleteProxySession
    intent: Delete a proxy session from a Voice Connector
    question: How do I end a proxy session early?
  - id: GetProxySession
    intent: Get a proxy session on a Voice Connector
    question: What are the details of one proxy session?
  - id: UpdateProxySession
    intent: Update a proxy session's capabilities or expiry
    question: Can I change the capabilities of an existing proxy session?
  phrasing_ops: 5
  slug: amazon-chime-proxy-sessions-api
- baseURL: https://identity-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Retention Settings API from Amazon Chime SDK — 2 operation(s) for chime retention settings.
  name: Amazon Chime SDK Chime Retention Settings API
  phrasing_intents:
  - id: GetAppInstanceRetentionSettings
    intent: Get an app instance's data retention settings
    question: How long does an app instance keep its chat data?
  - id: PutAppInstanceRetentionSettings
    intent: Set an app instance's data retention settings
    question: How do I make an app instance keep chat data for a set number of days?
  - id: GetRetentionSettings
    intent: Get an account's chat retention settings
    question: How long does my Amazon Chime Enterprise account keep chat data?
  - id: PutRetentionSettings
    intent: Set an account's chat retention settings
    question: How do I change how long my account keeps chat data?
  phrasing_ops: 4
  slug: amazon-chime-retention-settings-api
- baseURL: https://chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Rooms API from Amazon Chime SDK — 2 operation(s) for chime rooms.
  name: Amazon Chime SDK Chime Rooms API
  phrasing_intents:
  - id: CreateRoom
    intent: Create a chat room
    question: How do I create a new chat room for my account?
  - id: ListRooms
    intent: List chat rooms in an account
    question: Which chat rooms exist in my Amazon Chime account?
  - id: DeleteRoom
    intent: Delete a chat room
    question: How do I delete a chat room I no longer need?
  - id: GetRoom
    intent: Get a chat room's details
    question: What is the name of a specific chat room?
  - id: UpdateRoom
    intent: Rename a chat room
    question: How do I rename an existing chat room?
  phrasing_ops: 5
  slug: amazon-chime-rooms-api
- baseURL: https://messaging-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Scope API from Amazon Chime SDK — 3 operation(s) for chime scope.
  name: Amazon Chime SDK Chime Scope API
  phrasing_intents:
  - id: DescribeChannelMembershipForAppInstanceUser
    intent: Get a user's membership in a channel
    question: Which channels is a given user a member of?
  - id: DescribeChannelModeratedByAppInstanceUser
    intent: Get a channel a user moderates
    question: Which channels does a user moderate?
  - id: GetChannelMessageStatus
    intent: Check a channel message's processing status
    question: Has a channel message been processed yet?
  phrasing_ops: 3
  slug: amazon-chime-scope-api
- baseURL: https://media-pipelines-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Sdk Media Capture Pipelines API from Amazon Chime SDK — 2 operation(s) for chime sdk media capture pipelines.
  name: Amazon Chime SDK Chime Sdk Media Capture Pipelines API
  phrasing_intents:
  - id: CreateMediaCapturePipeline
    intent: Create a media capture pipeline
    question: How do I record a Chime SDK meeting into an S3 bucket?
  - id: ListMediaCapturePipelines
    intent: List media capture pipelines
    question: Which media capture pipelines have I set up for recording meetings?
  - id: DeleteMediaCapturePipeline
    intent: Delete a media capture pipeline
    question: How do I stop recording a meeting by deleting its capture pipeline?
  - id: GetMediaCapturePipeline
    intent: Get a media capture pipeline
    question: What source and sink does a particular media capture pipeline use?
  phrasing_ops: 4
  slug: amazon-chime-sdk-media-capture-pipelines-api
- baseURL: https://media-pipelines-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Sdk Media Pipelines API from Amazon Chime SDK — 2 operation(s) for chime sdk media pipelines.
  name: Amazon Chime SDK Chime Sdk Media Pipelines API
  phrasing_intents:
  - id: DeleteMediaPipeline
    intent: Delete a media pipeline
    question: How do I delete a media pipeline I no longer need?
  - id: GetMediaPipeline
    intent: Get a media pipeline
    question: How do I look up one media pipeline by its ID?
  - id: ListMediaPipelines
    intent: List media pipelines
    question: Which media pipelines exist in my account?
  phrasing_ops: 3
  slug: amazon-chime-sdk-media-pipelines-api
- baseURL: https://voice-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Settings API from Amazon Chime SDK — 4 operation(s) for chime settings.
  name: Amazon Chime SDK Chime Settings API
  phrasing_intents:
  - id: GetGlobalSettings
    intent: Get Voice Connector global settings
    question: What global settings are configured for Voice Connectors in my account?
  - id: UpdateGlobalSettings
    intent: Update Voice Connector global settings
    question: How do I change the global Voice Connector settings for all my Voice Connectors?
  - id: GetPhoneNumberSettings
    intent: Get account phone number settings
    question: What default outbound calling name is set for my account?
  - id: UpdatePhoneNumberSettings
    intent: Update account phone number settings
    question: How do I change the default outbound calling name for my account?
  - id: GetAccountSettings
    intent: Get an account's remote control and dialout settings
    question: What remote control and dialout settings are configured for a Chime account?
  - id: UpdateAccountSettings
    intent: Update an account's remote control and dialout settings
    question: How do I turn off remote control for shared screens on an account?
  - id: GetUserSettings
    intent: Get a user's phone number settings
    question: What phone number settings are configured for a specific user?
  - id: UpdateUserSettings
    intent: Update a user's phone number settings
    question: How do I change the phone number settings for one user?
  phrasing_ops: 8
  slug: amazon-chime-settings-api
- baseURL: https://voice-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Sip Media Applications API from Amazon Chime SDK — 2 operation(s) for chime sip media applications.
  name: Amazon Chime SDK Chime Sip Media Applications API
  phrasing_intents:
  - id: CreateSipMediaApplication
    intent: Create a SIP media application
    question: How do I create a SIP media application that routes SIP calls to Lambda functions?
  - id: ListSipMediaApplications
    intent: List SIP media applications
    question: Which SIP media applications are set up for my SIP media application rules?
  - id: DeleteSipMediaApplication
    intent: Delete a SIP media application
    question: How do I delete a SIP media application I no longer use?
  - id: GetSipMediaApplication
    intent: Get a SIP media application
    question: What endpoints and region does a SIP media application use?
  - id: UpdateSipMediaApplication
    intent: Update a SIP media application
    question: Can I change the endpoints a SIP media application routes to?
  phrasing_ops: 5
  slug: amazon-chime-sip-media-applications-api
- baseURL: https://voice-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Sip Rules API from Amazon Chime SDK — 2 operation(s) for chime sip rules.
  name: Amazon Chime SDK Chime Sip Rules API
  phrasing_intents:
  - id: CreateSipRule
    intent: Create a SIP rule
    question: How do I route calls to a SIP media application based on the request URI hostname?
  - id: ListSipRules
    intent: List SIP rules
    question: Which SIP rules are configured on my account?
  - id: DeleteSipRule
    intent: Delete a SIP rule
    question: How do I remove a SIP rule I no longer need?
  - id: GetSipRule
    intent: Get a SIP rule
    question: What triggers and targets does a particular SIP rule have?
  - id: UpdateSipRule
    intent: Update a SIP rule
    question: Can I change the target media applications of an existing SIP rule?
  phrasing_ops: 5
  slug: amazon-chime-sip-rules-api
- baseURL: https://media-pipelines-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Speaker Search Tasks API from Amazon Chime SDK — 4 operation(s) for chime speaker search tasks.
  name: Amazon Chime SDK Chime Speaker Search Tasks API
  phrasing_intents:
  - id: GetSpeakerSearchTask
    intent: Get a speaker search task on a media insights pipeline
    question: What are the details of a speaker search task on a media insights pipeline?
  - id: StartSpeakerSearchTask
    intent: Start speaker search on a media insights pipeline
    question: How do I start speaker search on a media insights pipeline?
  - id: GetSpeakerSearchTask
    intent: Get a speaker search task on a voice connector
    question: What are the details of a speaker search task on a voice connector?
  - id: StartSpeakerSearchTask
    intent: Start speaker search on a voice connector
    question: How do I start speaker search on a voice connector?
  phrasing_ops: 4
  slug: amazon-chime-speaker-search-tasks-api
- baseURL: https://voice-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Streaming Configuration API from Amazon Chime SDK — 1 operation(s) for chime streaming configuration.
  name: Amazon Chime SDK Chime Streaming Configuration API
  phrasing_intents:
  - id: DeleteVoiceConnectorStreamingConfiguration
    intent: Delete a Voice Connector's media streaming config
    question: How do I stop streaming media for a Voice Connector?
  - id: GetVoiceConnectorStreamingConfiguration
    intent: Get a Voice Connector's media streaming config
    question: Is media streaming enabled for a Voice Connector's Kinesis stream?
  - id: PutVoiceConnectorStreamingConfiguration
    intent: Update a Voice Connector's media streaming config
    question: How do I turn on media streaming for a Voice Connector?
  phrasing_ops: 3
  slug: amazon-chime-streaming-configuration-api
- baseURL: https://messaging-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Streaming Configurations API from Amazon Chime SDK — 1 operation(s) for chime streaming configurations.
  name: Amazon Chime SDK Chime Streaming Configurations API
  phrasing_intents:
  - id: DeleteMessagingStreamingConfigurations
    intent: Delete an app instance's messaging streaming config
    question: How do I stop streaming from an app instance?
  - id: GetMessagingStreamingConfigurations
    intent: Get an app instance's messaging streaming config
    question: Is messaging data being streamed from my app instance?
  - id: PutMessagingStreamingConfigurations
    intent: Set an app instance's messaging streaming config
    question: How do I turn on streaming for an app instance?
  - id: DeleteVoiceConnectorStreamingConfiguration
    intent: Delete a Voice Connector's streaming config
    question: How do I disable streaming on a Voice Connector?
  - id: GetVoiceConnectorStreamingConfiguration
    intent: Get a Voice Connector's streaming config
    question: Is media streaming enabled on my Voice Connector?
  - id: PutVoiceConnectorStreamingConfiguration
    intent: Set a Voice Connector's streaming config
    question: How do I enable media streaming on a Voice Connector?
  phrasing_ops: 6
  slug: amazon-chime-streaming-configurations-api
- baseURL: https://meetings-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Tags API from Amazon Chime SDK — 3 operation(s) for chime tags.
  name: Amazon Chime SDK Chime Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a Chime resource
    question: What tags are attached to a Chime meeting or user ARN?
  - id: TagResource
    intent: Tag a Chime resource
    question: How do I add tags to a Chime meeting or user?
  - id: UntagResource
    intent: Remove tags from a Chime resource
    question: How do I remove tags from a Chime meeting or user?
  phrasing_ops: 3
  slug: amazon-chime-tags-api
- baseURL: https://voice-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Termination API from Amazon Chime SDK — 5 operation(s) for chime termination.
  name: Amazon Chime SDK Chime Termination API
  phrasing_intents:
  - id: DeleteVoiceConnectorTermination
    intent: Delete a Voice Connector's termination settings
    question: How do I remove the call termination settings from a Voice Connector?
  - id: GetVoiceConnectorTermination
    intent: Get a Voice Connector's termination settings
    question: What call termination settings are configured on my Voice Connector?
  - id: PutVoiceConnectorTermination
    intent: Update a Voice Connector's termination settings
    question: How do I change the call termination settings on a Voice Connector?
  - id: DeleteVoiceConnectorTerminationCredentials
    intent: Delete SIP termination credentials
    question: How do I remove SIP credentials used for call termination?
  - id: GetVoiceConnectorTerminationHealth
    intent: Check a Voice Connector's SIP termination health
    question: When was the last SIP OPTIONS ping received from my SIP infrastructure?
  - id: ListVoiceConnectorTerminationCredentials
    intent: List SIP termination credentials
    question: Which SIP usernames are configured for call termination on a connector?
  - id: PutVoiceConnectorTerminationCredentials
    intent: Update SIP termination credentials
    question: How do I rotate the SIP credentials used for call termination?
  phrasing_ops: 7
  slug: amazon-chime-termination-api
- baseURL: https://chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Users API from Amazon Chime SDK — 6 operation(s) for chime users.
  name: Amazon Chime SDK Chime Users API
  phrasing_intents:
  - id: BatchSuspendUser
    intent: Suspend up to 50 users at once
    question: How do I suspend several users from my Amazon Chime account in one call?
  - id: BatchUnsuspendUser
    intent: Unsuspend previously suspended users
    question: How do I bring back users I suspended from an EnterpriseLWA account?
  - id: BatchUpdateUser
    intent: Update license types for up to 20 users
    question: How do I change the license type for many users at once?
  - id: ListUsers
    intent: List users in an account
    question: Who are the users in my Amazon Chime account?
  - id: CreateUser
    intent: Create a user in an account
    question: How do I add a new user to my Amazon Chime account?
  - id: GetUser
    intent: Get a user's details
    question: What license type and personal meeting PIN does a user have?
  - id: UpdateUser
    intent: Change a user's license type
    question: How do I change a user's license type?
  - id: InviteUsers
    intent: Invite users to a Team account
    question: How do I invite new users to my Amazon Chime Team account?
  phrasing_ops: 8
  slug: amazon-chime-users-api
- baseURL: https://voice-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Voice Connector Groups API from Amazon Chime SDK — 2 operation(s) for chime voice connector groups.
  name: Amazon Chime SDK Chime Voice Connector Groups API
  phrasing_intents:
  - id: CreateVoiceConnectorGroup
    intent: Create a Voice Connector group
    question: How do I group several Voice Connectors together for call routing?
  - id: ListVoiceConnectorGroups
    intent: List Voice Connector groups
    question: Which Voice Connector groups exist in my AWS account?
  - id: DeleteVoiceConnectorGroup
    intent: Delete a Voice Connector group
    question: How do I delete a Voice Connector group?
  - id: GetVoiceConnectorGroup
    intent: Get a Voice Connector group
    question: What Voice Connectors are in a particular group?
  - id: UpdateVoiceConnectorGroup
    intent: Update a Voice Connector group
    question: How do I change which Voice Connectors a group routes calls to?
  phrasing_ops: 5
  slug: amazon-chime-voice-connector-groups-api
- baseURL: https://voice-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Voice Connectors API from Amazon Chime SDK — 2 operation(s) for chime voice connectors.
  name: Amazon Chime SDK Chime Voice Connectors API
  phrasing_intents:
  - id: CreateVoiceConnector
    intent: Create a Voice Connector
    question: How do I set up a Voice Connector for outbound calls?
  - id: ListVoiceConnectors
    intent: List Amazon Chime Voice Connectors
    question: Which Amazon Chime SDK Voice Connectors exist in my account?
  - id: DeleteVoiceConnector
    intent: Delete a Voice Connector
    question: How do I delete a Voice Connector?
  - id: GetVoiceConnector
    intent: Get a Voice Connector's details
    question: What outbound host and encryption settings does a Voice Connector have?
  - id: UpdateVoiceConnector
    intent: Update a Voice Connector
    question: Can I rename an existing Voice Connector?
  phrasing_ops: 5
  slug: amazon-chime-voice-connectors-api
- baseURL: https://voice-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Voice Profile Domains API from Amazon Chime SDK — 2 operation(s) for chime voice profile domains.
  name: Amazon Chime SDK Chime Voice Profile Domains API
  phrasing_intents:
  - id: CreateVoiceProfileDomain
    intent: Create a voice profile domain
    question: How do I create a domain to hold voice profiles and their voice prints?
  - id: ListVoiceProfileDomains
    intent: List voice profile domains
    question: Which voice profile domains exist in my AWS account?
  - id: DeleteVoiceProfileDomain
    intent: Delete a voice profile domain
    question: What happens to the voice profiles when I delete a voice profile domain?
  - id: GetVoiceProfileDomain
    intent: Get a voice profile domain
    question: What are the settings of one voice profile domain?
  - id: UpdateVoiceProfileDomain
    intent: Update a voice profile domain
    question: Can I rename or redescribe an existing voice profile domain?
  phrasing_ops: 5
  slug: amazon-chime-voice-profile-domains-api
- baseURL: https://voice-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Voice Profiles API from Amazon Chime SDK — 2 operation(s) for chime voice profiles.
  name: Amazon Chime SDK Chime Voice Profiles API
  phrasing_intents:
  - id: CreateVoiceProfile
    intent: Create a speaker's voice profile
    question: How do I enroll a speaker's voice print in a domain?
  - id: ListVoiceProfiles
    intent: List voice profiles in a domain
    question: Which speakers have enrolled voice profiles in my domain?
  - id: DeleteVoiceProfile
    intent: Delete a voice profile
    question: Can I delete a speaker's voice profile and voice print?
  - id: GetVoiceProfile
    intent: Get a voice profile
    question: What is stored in a specific voice profile?
  - id: UpdateVoiceProfile
    intent: Refresh a voice profile's voice print
    question: Can I refresh a speaker's voice print after a new call?
  phrasing_ops: 5
  slug: amazon-chime-voice-profiles-api
- baseURL: https://media-pipelines-chime.{region}.amazonaws.com
  baseurl_source: declared
  description: The Chime Voice Tone Analysis Tasks API from Amazon Chime SDK — 4 operation(s) for chime voice tone analysis tasks.
  name: Amazon Chime SDK Chime Voice Tone Analysis Tasks API
  phrasing_intents:
  - id: GetVoiceToneAnalysisTask
    intent: Get a media insights voice tone task
    question: How do I see the results of a voice tone analysis task on a media insights pipeline?
  - id: StartVoiceToneAnalysisTask
    intent: Start a media insights voice tone task
    question: How do I analyze voice tone in a media insights pipeline?
  - id: GetVoiceToneAnalysisTask
    intent: Get a voice connector voice tone task
    question: How do I check a voice tone analysis task on a Voice Connector?
  - id: StartVoiceToneAnalysisTask
    intent: Start a voice connector voice tone task
    question: How do I analyze voice tone on a Voice Connector?
  phrasing_ops: 4
  slug: amazon-chime-voice-tone-analysis-tasks-api
artifact_total: 176
common:
- group: other
  href: https://artifacts.apis.io/amazon-chime/capabilities/amazon-chime-capability-edges.yml
  title: Amazon Chime SDK Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-chime-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-chime/agentic-access/amazon-chime-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-chime-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/amazon-chime/rate-limits/amazon-chime-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-chime-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-chime/plans/amazon-chime-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-chime-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/amazon-chime/rules/amazon-chime-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-chime-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-chime/json-ld/amazon-chime-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-chime-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-chime/vocabulary/amazon-chime-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-chime-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-chime/data-model/amazon-chime-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-chime-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-chime/errors/amazon-chime-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-chime-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-chime/conformance/amazon-chime-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-chime-conformance.yml
- group: auth
  href: https://artifacts.apis.io/amazon-chime/authentication/amazon-chime-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-chime-authentication.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: agent
  href: https://artifacts.apis.io/amazon-chime/llms/amazon-chime-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-chime-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-chime/well-known/amazon-chime-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-chime-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-chime/well-known/amazon-chime-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-chime-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-chime/hosts/amazon-chime-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-chime-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-chime/vendors/amazon-chime-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-chime-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-chime/packages/amazon-chime-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-chime-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-chime/packages/amazon-chime-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-chime-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.amazon.com/terms-and-agreements
- group: operate
  title: ''
  type: Support
  url: https://console.aws.amazon.com/support/home/?nc1=f_dr
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/cli/latest/reference/chime/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: docs
  title: ''
  type: Documentation
  url: https://developer.amazon.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: auth
  href: https://artifacts.apis.io/amazon-chime/security/amazon-chime-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-chime-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-chime/security/amazon-chime-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-chime-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-chime/security/amazon-chime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-chime-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/chime/
- group: other
  href: https://artifacts.apis.io/amazon-chime/privacy/amazon-chime-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-chime-privacy-policy.yml
created: '2026-10-26'
description: Amazon Chime SDK enables developers to add real-time audio, video, and screen sharing capabilities to their web and mobile applications. It provides a set of flexible APIs and client SDKs that let you build custom communication experiences, such as meetings, webinars, and collaborative workspaces, without managing the underlying infrastructure. The service integrates with AWS security, monitoring, and scaling features, allowing seamless integration into existing cloud architectures.
json_schemas:
- name: BatchCreateAttendeeRequest
  property_count: 2
  slug: amazon-chime-batch-create-attendee-request
- name: BatchCreateAttendeeResponse
  property_count: 2
  slug: amazon-chime-batch-create-attendee-response
- name: BatchCreateChannelMembershipRequest
  property_count: 5
  slug: amazon-chime-batch-create-channel-membership-request
- name: BatchUpdateAttendeeCapabilitiesExceptRequest
  property_count: 3
  slug: amazon-chime-batch-update-attendee-capabilities-except-request
- name: CreateAccountRequest
  property_count: 1
  slug: amazon-chime-create-account-request
- name: CreateAppInstanceAdminRequest
  property_count: 2
  slug: amazon-chime-create-app-instance-admin-request
- name: CreateAppInstanceAdminResponse
  property_count: 2
  slug: amazon-chime-create-app-instance-admin-response
- name: CreateAppInstanceBotRequest
  property_count: 6
  slug: amazon-chime-create-app-instance-bot-request
- name: CreateAppInstanceRequest
  property_count: 4
  slug: amazon-chime-create-app-instance-request
- name: CreateAppInstanceUserRequest
  property_count: 7
  slug: amazon-chime-create-app-instance-user-request
- name: CreateAttendeeRequest
  property_count: 3
  slug: amazon-chime-create-attendee-request
- name: CreateBotRequest
  property_count: 3
  slug: amazon-chime-create-bot-request
- name: CreateBotResponse
  property_count: 1
  slug: amazon-chime-create-bot-response
- name: CreateChannelBanRequest
  property_count: 3
  slug: amazon-chime-create-channel-ban-request
- name: CreateChannelBanResponse
  property_count: 2
  slug: amazon-chime-create-channel-ban-response
- name: CreateChannelFlowRequest
  property_count: 5
  slug: amazon-chime-create-channel-flow-request
- name: CreateChannelMembershipRequest
  property_count: 5
  slug: amazon-chime-create-channel-membership-request
- name: CreateChannelRequest
  property_count: 13
  slug: amazon-chime-create-channel-request
- name: CreateMediaInsightsPipelineConfigurationRequest
  property_count: 6
  slug: amazon-chime-create-media-insights-pipeline-configuration-request
- name: CreateMediaPipelineKinesisVideoStreamPoolRequest
  property_count: 4
  slug: amazon-chime-create-media-pipeline-kinesis-video-stream-pool-request
- name: CreateMeetingRequest
  property_count: 10
  slug: amazon-chime-create-meeting-request
- name: CreateMeetingResponse
  property_count: 1
  slug: amazon-chime-create-meeting-response
- name: CreateMeetingWithAttendeesRequest
  property_count: 11
  slug: amazon-chime-create-meeting-with-attendees-request
- name: CreateMeetingWithAttendeesResponse
  property_count: 3
  slug: amazon-chime-create-meeting-with-attendees-response
- name: DeleteAccountRequest
  property_count: 1
  slug: amazon-chime-delete-account-request
- name: DeleteAppInstanceAdminRequest
  property_count: 2
  slug: amazon-chime-delete-app-instance-admin-request
- name: DeleteAppInstanceBotRequest
  property_count: 1
  slug: amazon-chime-delete-app-instance-bot-request
- name: DeleteAppInstanceRequest
  property_count: 1
  slug: amazon-chime-delete-app-instance-request
- name: DeleteAppInstanceUserRequest
  property_count: 1
  slug: amazon-chime-delete-app-instance-user-request
- name: DeleteChannelBanRequest
  property_count: 3
  slug: amazon-chime-delete-channel-ban-request
- name: DeleteChannelFlowRequest
  property_count: 1
  slug: amazon-chime-delete-channel-flow-request
- name: DeleteChannelMembershipRequest
  property_count: 4
  slug: amazon-chime-delete-channel-membership-request
- name: DeleteChannelMessageRequest
  property_count: 4
  slug: amazon-chime-delete-channel-message-request
- name: DeleteChannelModeratorRequest
  property_count: 3
  slug: amazon-chime-delete-channel-moderator-request
- name: DeleteEventsConfigurationRequest
  property_count: 2
  slug: amazon-chime-delete-events-configuration-request
- name: DeleteMediaInsightsPipelineConfigurationRequest
  property_count: 1
  slug: amazon-chime-delete-media-insights-pipeline-configuration-request
- name: DeleteMediaPipelineKinesisVideoStreamPoolRequest
  property_count: 1
  slug: amazon-chime-delete-media-pipeline-kinesis-video-stream-pool-request
- name: DeleteMeetingRequest
  property_count: 1
  slug: amazon-chime-delete-meeting-request
- name: DeleteVoiceConnectorEmergencyCallingConfigurationRequest
  property_count: 1
  slug: amazon-chime-delete-voice-connector-emergency-calling-configuration-request
- name: DeleteVoiceConnectorExternalSystemsConfigurationRequest
  property_count: 1
  slug: amazon-chime-delete-voice-connector-external-systems-configuration-request
- name: DeregisterAppInstanceUserEndpointRequest
  property_count: 2
  slug: amazon-chime-deregister-app-instance-user-endpoint-request
- name: DescribeAppInstanceAdminRequest
  property_count: 2
  slug: amazon-chime-describe-app-instance-admin-request
- name: DescribeAppInstanceBotRequest
  property_count: 1
  slug: amazon-chime-describe-app-instance-bot-request
- name: DescribeAppInstanceRequest
  property_count: 1
  slug: amazon-chime-describe-app-instance-request
- name: DescribeAppInstanceUserEndpointRequest
  property_count: 2
  slug: amazon-chime-describe-app-instance-user-endpoint-request
- name: DescribeAppInstanceUserRequest
  property_count: 1
  slug: amazon-chime-describe-app-instance-user-request
- name: DescribeChannelBanRequest
  property_count: 3
  slug: amazon-chime-describe-channel-ban-request
- name: DescribeChannelFlowRequest
  property_count: 1
  slug: amazon-chime-describe-channel-flow-request
- name: DescribeChannelMembershipRequest
  property_count: 4
  slug: amazon-chime-describe-channel-membership-request
- name: GetAccountRequest
  property_count: 1
  slug: amazon-chime-get-account-request
- name: GetBotRequest
  property_count: 2
  slug: amazon-chime-get-bot-request
- name: GetChannelMessageRequest
  property_count: 4
  slug: amazon-chime-get-channel-message-request
- name: GetEventsConfigurationRequest
  property_count: 2
  slug: amazon-chime-get-events-configuration-request
- name: GetEventsConfigurationResponse
  property_count: 1
  slug: amazon-chime-get-events-configuration-response
- name: GetMediaInsightsPipelineConfigurationRequest
  property_count: 1
  slug: amazon-chime-get-media-insights-pipeline-configuration-request
- name: GetMediaPipelineKinesisVideoStreamPoolRequest
  property_count: 1
  slug: amazon-chime-get-media-pipeline-kinesis-video-stream-pool-request
- name: GetMeetingRequest
  property_count: 1
  slug: amazon-chime-get-meeting-request
- name: GetSipMediaApplicationLoggingConfigurationRequest
  property_count: 1
  slug: amazon-chime-get-sip-media-application-logging-configuration-request
- name: GetSipMediaApplicationLoggingConfigurationResponse
  property_count: 1
  slug: amazon-chime-get-sip-media-application-logging-configuration-response
- name: GetVoiceConnectorEmergencyCallingConfigurationRequest
  property_count: 1
  slug: amazon-chime-get-voice-connector-emergency-calling-configuration-request
- name: GetVoiceConnectorEmergencyCallingConfigurationResponse
  property_count: 1
  slug: amazon-chime-get-voice-connector-emergency-calling-configuration-response
- name: GetVoiceConnectorExternalSystemsConfigurationRequest
  property_count: 1
  slug: amazon-chime-get-voice-connector-external-systems-configuration-request
- name: GetVoiceConnectorExternalSystemsConfigurationResponse
  property_count: 1
  slug: amazon-chime-get-voice-connector-external-systems-configuration-response
- name: GetVoiceConnectorLoggingConfigurationRequest
  property_count: 1
  slug: amazon-chime-get-voice-connector-logging-configuration-request
- name: ListAccountsRequest
  property_count: 4
  slug: amazon-chime-list-accounts-request
- name: ListAccountsResponse
  property_count: 2
  slug: amazon-chime-list-accounts-response
- name: ListAppInstanceAdminsRequest
  property_count: 3
  slug: amazon-chime-list-app-instance-admins-request
- name: ListAppInstanceAdminsResponse
  property_count: 3
  slug: amazon-chime-list-app-instance-admins-response
- name: ListAppInstanceBotsRequest
  property_count: 3
  slug: amazon-chime-list-app-instance-bots-request
- name: ListAppInstanceBotsResponse
  property_count: 3
  slug: amazon-chime-list-app-instance-bots-response
- name: ListAppInstanceUserEndpointsRequest
  property_count: 3
  slug: amazon-chime-list-app-instance-user-endpoints-request
- name: ListAppInstanceUserEndpointsResponse
  property_count: 2
  slug: amazon-chime-list-app-instance-user-endpoints-response
- name: ListAppInstanceUsersRequest
  property_count: 3
  slug: amazon-chime-list-app-instance-users-request
- name: ListAppInstanceUsersResponse
  property_count: 3
  slug: amazon-chime-list-app-instance-users-response
- name: ListAppInstancesRequest
  property_count: 2
  slug: amazon-chime-list-app-instances-request
- name: ListAppInstancesResponse
  property_count: 2
  slug: amazon-chime-list-app-instances-response
- name: ListAttendeesRequest
  property_count: 3
  slug: amazon-chime-list-attendees-request
- name: ListAttendeesResponse
  property_count: 2
  slug: amazon-chime-list-attendees-response
- name: ListBotsRequest
  property_count: 3
  slug: amazon-chime-list-bots-request
- name: ListBotsResponse
  property_count: 2
  slug: amazon-chime-list-bots-response
- name: ListChannelBansRequest
  property_count: 4
  slug: amazon-chime-list-channel-bans-request
- name: ListChannelBansResponse
  property_count: 3
  slug: amazon-chime-list-channel-bans-response
- name: ListChannelFlowsRequest
  property_count: 3
  slug: amazon-chime-list-channel-flows-request
- name: ListChannelFlowsResponse
  property_count: 2
  slug: amazon-chime-list-channel-flows-response
- name: ListChannelMembershipsForAppInstanceUserRequest
  property_count: 4
  slug: amazon-chime-list-channel-memberships-for-app-instance-user-request
- name: ListChannelMembershipsRequest
  property_count: 6
  slug: amazon-chime-list-channel-memberships-request
- name: ListChannelMembershipsResponse
  property_count: 3
  slug: amazon-chime-list-channel-memberships-response
- name: ListChannelMessagesRequest
  property_count: 8
  slug: amazon-chime-list-channel-messages-request
- name: ListChannelMessagesResponse
  property_count: 4
  slug: amazon-chime-list-channel-messages-response
- name: ListChannelModeratorsRequest
  property_count: 4
  slug: amazon-chime-list-channel-moderators-request
- name: ListChannelModeratorsResponse
  property_count: 3
  slug: amazon-chime-list-channel-moderators-response
- name: ListChannelsModeratedByAppInstanceUserRequest
  property_count: 4
  slug: amazon-chime-list-channels-moderated-by-app-instance-user-request
- name: ListChannelsRequest
  property_count: 5
  slug: amazon-chime-list-channels-request
- name: ListMediaInsightsPipelineConfigurationsRequest
  property_count: 2
  slug: amazon-chime-list-media-insights-pipeline-configurations-request
- name: ListMediaInsightsPipelineConfigurationsResponse
  property_count: 2
  slug: amazon-chime-list-media-insights-pipeline-configurations-response
- name: ListMediaPipelineKinesisVideoStreamPoolsRequest
  property_count: 2
  slug: amazon-chime-list-media-pipeline-kinesis-video-stream-pools-request
- name: ListMediaPipelineKinesisVideoStreamPoolsResponse
  property_count: 2
  slug: amazon-chime-list-media-pipeline-kinesis-video-stream-pools-response
- name: PutEventsConfigurationRequest
  property_count: 4
  slug: amazon-chime-put-events-configuration-request
- name: PutEventsConfigurationResponse
  property_count: 1
  slug: amazon-chime-put-events-configuration-response
- name: PutSipMediaApplicationLoggingConfigurationRequest
  property_count: 2
  slug: amazon-chime-put-sip-media-application-logging-configuration-request
- name: PutSipMediaApplicationLoggingConfigurationResponse
  property_count: 1
  slug: amazon-chime-put-sip-media-application-logging-configuration-response
- name: PutVoiceConnectorEmergencyCallingConfigurationRequest
  property_count: 2
  slug: amazon-chime-put-voice-connector-emergency-calling-configuration-request
- name: PutVoiceConnectorEmergencyCallingConfigurationResponse
  property_count: 1
  slug: amazon-chime-put-voice-connector-emergency-calling-configuration-response
- name: PutVoiceConnectorExternalSystemsConfigurationRequest
  property_count: 3
  slug: amazon-chime-put-voice-connector-external-systems-configuration-request
- name: PutVoiceConnectorExternalSystemsConfigurationResponse
  property_count: 1
  slug: amazon-chime-put-voice-connector-external-systems-configuration-response
- name: PutVoiceConnectorLoggingConfigurationRequest
  property_count: 2
  slug: amazon-chime-put-voice-connector-logging-configuration-request
- name: RegisterAppInstanceUserEndpointRequest
  property_count: 7
  slug: amazon-chime-register-app-instance-user-endpoint-request
- name: SearchChannelsRequest
  property_count: 4
  slug: amazon-chime-search-channels-request
- name: SendChannelMessageRequest
  property_count: 12
  slug: amazon-chime-send-channel-message-request
- name: UpdateAccountRequest
  property_count: 3
  slug: amazon-chime-update-account-request
- name: UpdateAppInstanceBotRequest
  property_count: 4
  slug: amazon-chime-update-app-instance-bot-request
- name: UpdateAppInstanceRequest
  property_count: 3
  slug: amazon-chime-update-app-instance-request
- name: UpdateAppInstanceUserEndpointRequest
  property_count: 4
  slug: amazon-chime-update-app-instance-user-endpoint-request
- name: UpdateAppInstanceUserRequest
  property_count: 3
  slug: amazon-chime-update-app-instance-user-request
- name: UpdateBotRequest
  property_count: 3
  slug: amazon-chime-update-bot-request
- name: UpdateChannelFlowRequest
  property_count: 3
  slug: amazon-chime-update-channel-flow-request
- name: UpdateChannelMessageRequest
  property_count: 7
  slug: amazon-chime-update-channel-message-request
- name: UpdateChannelRequest
  property_count: 5
  slug: amazon-chime-update-channel-request
- name: UpdateMediaInsightsPipelineConfigurationRequest
  property_count: 4
  slug: amazon-chime-update-media-insights-pipeline-configuration-request
- name: UpdateMediaPipelineKinesisVideoStreamPoolRequest
  property_count: 2
  slug: amazon-chime-update-media-pipeline-kinesis-video-stream-pool-request
jsonld:
- class_count: 120
  name: Amazon Chime Context
  property_count: 74
  slug: amazon-chime-context
layout: provider
modified: '2026-10-26'
name: Amazon Chime SDK
nav: Providers
network: true
overview: 'Amazon Chime SDK is listed with 47 APIs on the [APIs.io](https://apis.io/) network, including Chime Accounts API, Chime Admins API, Chime App Instance Bots API, and 44 more. Tagged areas include Communications, Video, Messaging, SDK, and Real-Time.


  The Amazon Chime SDK catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Amazon Chime SDK''s developer surface includes authentication, support, signup flow, sandbox, API reference, getting-started guide, documentation, and 28 more developer resources.'
plans:
- name: Amazon Chime SDK Plans Pricing
  plan_count: 1
  slug: amazon-chime-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 7
  name: Amazon Chime SDK Rate Limits
  slug: amazon-chime-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Amazon Chime SDK API Rules
  rule_count: 60
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 3
  slug: amazon-chime-rules
score:
  band: strong
  composite: 64.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.71
  coverage:
    artifact_dirs: 28
    catalog_earned: 83.8
    catalog_earned_first_party: 20.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 85.0
    developer_ergonomics: 58.1
    discoverability: 87.5
    operational_transparency: 42.9
  previous_composite: 64.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 47
    mcp: unknown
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
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-chime/amazon-chime-2026-11-03T120758.png
security:
- kind: authentication
  name: Amazon Chime SDK Authentication
  slug: amazon-chime-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Chime SDK Domain Security
  slug: amazon-chime-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Chime SDK Vulnerability Disclosure
  slug: amazon-chime-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Chime SDK Trust Center
  slug: amazon-chime-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-chime
tags:
- Communications
- Video
- Messaging
- SDK
- Real-Time
website: https://aws.amazon.com/chime/
---
