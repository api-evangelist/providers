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
  - sandbox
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
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 101
  human_in_the_loop: 13
  name: Vonage Agentic Access
  operation_count: 170
  slug: vonage-agentic-access
  summary_line: 170 operations · 101 acting · 13 human-in-the-loop
api_count: 22
apis:
- baseURL: https://api.nexmo.com/beta/chatapp-accounts
  baseurl_source: declared
  description: An external-account used as the `from` field in the Messages API and Dispatch API
  name: Vonage Account API
  phrasing_intents:
  - id: GetAllAccounts
    intent: List the accounts I own
    question: Which Vonage accounts do I own?
  - id: getOwnedNumbers
    intent: List the inbound numbers I own
    question: Which inbound phone numbers are registered to my Vonage account?
  phrasing_ops: 2
  slug: vonage-account-api
- baseURL: https://api.nexmo.com/ni
  baseurl_source: declared
  description: The Advanced API from Vonage — 2 operation(s) for advanced.
  name: Vonage Advanced API
  phrasing_intents:
  - id: getNumberInsightAsync
    intent: Look up a phone number's details asynchronously
    question: Can I get advanced number insight for a number without waiting for a timeout?
  - id: getNumberInsightAdvanced
    intent: Look up a phone number's details synchronously
    question: Can I get advanced number insight for a number in the same request?
  phrasing_ops: 2
  slug: vonage-advanced-api
- baseURL: https://api.nexmo.com
  baseurl_source: declared
  description: The application API from Vonage — 4 operation(s) for application.
  name: Vonage Application API
  phrasing_intents:
  - id: listApplication
    intent: List my messaging applications
    question: Which applications have I created for messaging?
  - id: createApplication
    intent: Create a messaging application
    question: How do I create an application for my messaging products?
  - id: getApplication
    intent: Get a messaging application
    question: What are the details of one application?
  - id: updateApplication
    intent: Update a messaging application
    question: Can I rename an existing application?
  - id: deleteApplication
    intent: Delete a messaging application
    question: Can I delete an application I no longer use?
  - id: LinkApplication
    intent: Link an application to an account
    question: How do I assign an application to a Facebook page?
  - id: UnliWithoutApplicationnkApplication
    intent: Unlink an application from an account
    question: How do I detach an application from a Facebook page?
  phrasing_ops: 7
  slug: vonage-application-api
- baseURL: https://api-eu.vonage.com/v1/meetings
  baseurl_source: declared
  description: The Applications API from Vonage — 1 operation(s) for applications.
  name: Vonage Applications API
  phrasing_intents:
  - id: updateApplication
    intent: Update an existing application
    question: How do I change the settings of an application I already created?
  phrasing_ops: 1
  slug: vonage-applications-api
- baseURL: https://video.api.vonage.com
  baseurl_source: declared
  description: APIs relating to working with archives
  name: Vonage Archives API
  phrasing_intents:
  - id: get-v2-project-application_id-archive
    intent: List archives in a video application
    question: Which archives have been recorded in my video application?
  - id: post-v2-project-application_id-archive
    intent: Start recording a video session
    question: How do I record a video session so I can watch it later?
  - id: get-archive-information
    intent: Get information about one archive
    question: What are the details of a specific archive?
  - id: delete-v2-project-application_id-archive-archive_id
    intent: Delete an archive
    question: How do I delete an archive I no longer need?
  - id: patch-v2-project-application_id-archive-archive_id-streams
    intent: Add or remove streams from a manual archive
    question: How do I change which streams are included in a composed archive?
  - id: stop-archive
    intent: Stop recording an archive
    question: How do I stop recording an archive before it reaches its automatic limit?
  - id: put-v2-project-application_id-archive-archive_id-layout
    intent: Change an archive's layout while recording
    question: Can I change the layout of an archive while it is still recording?
  phrasing_ops: 7
  slug: vonage-archives-api
- baseURL: https://video.api.vonage.com
  baseurl_source: declared
  description: APIs relating to audio connector
  name: Vonage Audio Connector API
  phrasing_intents:
  - id: start-audio-connector-connection
    intent: Connect a Video session to a WebSocket
    question: How do I send audio from a Video session to a WebSocket?
  phrasing_ops: 1
  slug: vonage-audio-connector-api
- baseURL: https://rest.nexmo.com
  baseurl_source: declared
  description: This section shows how you can query the current balance of your account, and if you have auto-reload enabled how to trigger a top-up to your account without waiting for the next balance check.
  name: Vonage Balance API
  phrasing_intents:
  - id: getAccountBalance
    intent: Check my account balance
    question: How much credit is left on my Vonage account?
  - id: topUpAccountBalance
    intent: Top up my account balance
    question: How do I add credit to my account when auto-reload is on?
  phrasing_ops: 2
  slug: vonage-balance-api
- baseURL: https://api.nexmo.com/ni
  baseurl_source: declared
  description: The Basic API from Vonage — 1 operation(s) for basic.
  name: Vonage Basic API
  phrasing_intents:
  - id: getNumberInsightBasic
    intent: Get basic insight about a phone number
    question: Can I get basic carrier and location info for a phone number?
  phrasing_ops: 1
  slug: vonage-basic-api
- baseURL: https://video.api.vonage.com
  baseurl_source: declared
  description: APIs relating to live streaming and broadcasting
  name: Vonage Broadcast API
  phrasing_intents:
  - id: get-broadcast-list
    intent: List live streaming broadcasts
    question: Which live streaming broadcasts are running on my Video session?
  - id: start-broadcast
    intent: Start broadcasting a session
    question: How do I broadcast a Video session to HLS or RTMP?
  - id: get-broadcast-details
    intent: Get a live broadcast's details
    question: What's the status of a live streaming broadcast?
  - id: stop-broadcast
    intent: Stop a live broadcast
    question: How do I stop a live streaming broadcast early?
  - id: change-broadcast-layout
    intent: Change a broadcast's layout
    question: Can I change the layout of a live broadcast while it's running?
  - id: select-streams-for-broadcast
    intent: Select streams in a manual-mode broadcast
    question: How do I pick which streams go into a broadcast started in manual mode?
  phrasing_ops: 6
  slug: vonage-broadcast-api
- baseURL: https://api.nexmo.com/v1/calls
  baseurl_source: declared
  description: Fetch, Create and Modify voice calls
  name: Vonage Calls API
  phrasing_intents:
  - id: getCalls
    intent: List my outbound calls
    question: Which of my outbound calls are still ringing?
  - id: createCall
    intent: Place an outbound call
    question: How do I make an outbound call to a number?
  - id: getCall
    intent: Get an outbound call
    question: What happened during a specific outbound call?
  - id: updateCall
    intent: Modify an in-progress call
    question: Can I change the settings of a call that is already in progress?
  phrasing_ops: 4
  slug: vonage-calls-api
- baseURL: https://rest.nexmo.com
  baseurl_source: declared
  description: Manage the settings on your account
  name: Vonage Configuration API
  phrasing_intents:
  - id: changeAccountSettings
    intent: Set default webhook URLs for the account
    question: How do I set the default URL for inbound SMS messages across my account?
  phrasing_ops: 1
  slug: vonage-configuration-api
- baseURL: https://api.nexmo.com/v1
  baseurl_source: declared
  description: The conversation API from Vonage — 2 operation(s) for conversation.
  name: Vonage Conversation API
  phrasing_intents:
  - id: listConversations
    intent: List my conversations
    question: Which conversations do I have access to?
  - id: createConversation
    intent: Create a conversation
    question: How do I create a new conversation with a name?
  - id: retrieveConversation
    intent: Get a conversation
    question: What are the details of one conversation?
  - id: replaceConversation
    intent: Update a conversation
    question: How do I rename an existing conversation?
  - id: deleteConversation
    intent: Delete a conversation
    question: How do I delete a conversation?
  phrasing_ops: 5
  slug: vonage-conversation-api
- baseURL: https://api-eu.vonage.com/v1/meetings
  baseurl_source: declared
  conformant_ops: 1
  description: The Dial In Numbers API from Vonage — 1 operation(s) for dial in numbers.
  name: Vonage Dial In Numbers API
  phrasing_intents:
  - id: getDialInNumbers
    intent: List dial-in phone numbers for meetings
    question: Which phone numbers can participants dial into a meeting?
  phrasing_ops: 1
  slug: vonage-dial-in-numbers-api
- baseURL: https://api.nexmo.com/v0.1/dispatch
  baseurl_source: declared
  description: The Dispatch API API from Vonage — 1 operation(s) for dispatch api.
  name: Vonage Dispatch API
  phrasing_intents:
  - id: createWorkflow
    intent: Create a message dispatch workflow
    question: How do I set up a failover workflow for messages?
  phrasing_ops: 1
  slug: vonage-dispatch-api-api
- baseURL: https://api.nexmo.com/v1/calls
  baseurl_source: declared
  description: Send and subscribe to DTMF tones in an active call
  name: Vonage DTMF API
  phrasing_intents:
  - id: startDTMF
    intent: Play DTMF tones into a call
    question: How do I send DTMF digits into a call leg?
  - id: Subscribe-DTMF
    intent: Listen for DTMF entered during a call
    question: How do I get the digits a caller presses during a call?
  - id: Unsubscribe-DTMF
    intent: Stop receiving DTMF events
    question: How do I stop getting DTMF events from a call?
  phrasing_ops: 3
  slug: vonage-dtmf-api
- baseURL: https://api.nexmo.com/v1
  baseurl_source: declared
  description: The event API from Vonage — 2 operation(s) for event.
  name: Vonage Event API
  phrasing_intents:
  - id: createEvent
    intent: Record an event in a conversation
    question: How do I log a custom action inside a conversation?
  - id: getEvents
    intent: List events in a conversation
    question: What happened in a conversation so far?
  - id: getEvent
    intent: Get one event in a conversation
    question: What exactly happened in a conversation at a given event?
  - id: deleteEvent
    intent: Delete an event from a conversation
    question: Can I delete a message event I added to a conversation?
  phrasing_ops: 4
  slug: vonage-event-api
- baseURL: https://api.nexmo.com/beta/audit
  baseurl_source: declared
  description: The Events API from Vonage — 2 operation(s) for events.
  name: Vonage Events API
  phrasing_intents:
  - id: getEvents
    intent: List audit events
    question: Who changed my account settings and when?
  - id: getEventsOptions
    intent: List audit event types
    question: What audit event types are available?
  - id: getEvent
    intent: Get an audit event
    question: What exactly happened in a specific audit event?
  phrasing_ops: 3
  slug: vonage-events-api
- baseURL: https://video.api.vonage.com
  baseurl_source: declared
  description: APIs relating to Experience Composer
  name: Vonage Experience Composer API
  phrasing_intents:
  - id: start-experience-composer-session
    intent: Start an experience composer for a session
    question: How do I start an experience composer for an OpenTok session?
  - id: get-experience-composers-in-application
    intent: List experience composers in an application
    question: Which experience composers are running in my OpenTok application?
  - id: get-experience-composer-session
    intent: Get an experience composer
    question: What are the details of a specific experience composer?
  - id: stop-experience-composer
    intent: Stop an experience composer
    question: How do I stop an experience composer that is no longer needed?
  phrasing_ops: 4
  slug: vonage-experience-composer-api
- baseURL: https://api.nexmo.com/beta/chatapp-accounts
  baseurl_source: declared
  description: Managing your [Facebook Messenger](https://developer.nexmo.com/messages/concepts/facebook) account
  name: Vonage Facebook Messenger API
  phrasing_intents:
  - id: CreateMessengerAccount
    intent: Link a Facebook Page as a Messenger account
    question: How do I connect my Facebook Page to Vonage for Messenger?
  - id: GetMessengerAccount
    intent: Get a Messenger account
    question: What access token is linked to a Messenger account?
  - id: UpdateMessengerAccount
    intent: Change a Messenger account's settings
    question: Can I rotate the access token on a Messenger account?
  - id: DeleteMessengerAccount
    intent: Unlink a Facebook Page from Messenger
    question: How do I stop sending Messenger messages to a Facebook Page?
  phrasing_ops: 4
  slug: vonage-facebook-messenger-api
- baseURL: https://api.nexmo.com/verify
  baseurl_source: declared
  description: Fraud Management
  name: Vonage Fraud Management API
  phrasing_intents:
  - id: networkUnblock
    intent: Request to unblock a blocked network
    question: How do I get a network unblocked after fraud detection?
  phrasing_ops: 1
  slug: vonage-fraud-management-api
- baseURL: https://api.nexmo.com/v3/media
  baseurl_source: declared
  description: The Id API from Vonage — 2 operation(s) for id.
  name: Vonage ID API
  phrasing_intents:
  - id: retrieve-a-media-item
    intent: Get a media item's metadata
    question: How do I see the metadata of a media item I uploaded?
  - id: update-a-media-item
    intent: Update a media item's metadata
    question: Can I change the title or description of a media file after uploading it?
  - id: retrieve-a-media-file
    intent: Download a media item's content
    question: How do I download the actual file behind a media item?
  - id: delete-a-media-item
    intent: Delete a media item
    question: How do I remove a media file I uploaded?
  phrasing_ops: 4
  slug: vonage-id-api
- baseURL: https://rest.nexmo.com
  baseurl_source: declared
  description: Provides real-time intelligence about a phone number.
  name: Vonage Identity Insights API
  phrasing_intents:
  - id: getInsights
    intent: Get phone number insights
    question: Can I check whether a phone number has been SIM-swapped?
  phrasing_ops: 1
  slug: vonage-identity-insights-api
- baseURL: https://video.api.vonage.com
  baseurl_source: declared
  description: APIs relating to live captioning
  name: Vonage Live Captions API
  phrasing_intents:
  - id: start-live-captions
    intent: Start live captions for a video session
    question: How do I get real-time captions for a live video session?
  - id: stop-live-captions
    intent: Stop live captions for a session
    question: How do I turn off live captions for a session?
  phrasing_ops: 2
  slug: vonage-live-captions-api
- baseURL: https://api-eu.vonage.com/network-location/v0.1
  baseurl_source: declared
  description: Retrieve the location of a device
  name: Vonage Location retrieval API
  phrasing_intents:
  - id: retrieveLocation
    intent: Find a phone number's location
    question: Can I find the location of a mobile phone number?
  phrasing_ops: 1
  slug: vonage-location-retrieval-api
- baseURL: https://api.nexmo.com/v3/media
  baseurl_source: declared
  description: The Media API API from Vonage — 1 operation(s) for media api.
  name: Vonage Media API
  phrasing_intents:
  - id: list-and-search-media-items
    intent: List and search media items
    question: Can I search my media items by date range?
  phrasing_ops: 1
  slug: vonage-media-api-api
- baseURL: https://api.nexmo.com
  baseurl_source: declared
  description: The Media API from Vonage — 1 operation(s) for media.
  name: Vonage Media API
  phrasing_intents:
  - id: download-report
    intent: Download a media report archive
    question: How do I download the rendered media report as a zip file?
  phrasing_ops: 1
  slug: vonage-media-api
- baseURL: https://api.nexmo.com/v1
  baseurl_source: declared
  description: The member API from Vonage — 3 operation(s) for member.
  name: Vonage Member API
  phrasing_intents:
  - id: getMembers
    intent: List members of a conversation
    question: Who are the members of a conversation?
  - id: createMember
    intent: Invite or join a member to a conversation
    question: How do I invite a user to a conversation?
  - id: getMe
    intent: Get my own member record in a conversation
    question: Which member record belongs to the user on my JWT?
  - id: getMember
    intent: Get one member of a conversation
    question: What state is a specific member in?
  - id: updateMember
    intent: Update a conversation member
    question: How do I make a member leave a Vonage conversation?
  phrasing_ops: 5
  slug: vonage-member-api
- baseURL: https://rest.nexmo.com
  baseurl_source: declared
  description: Send message Operation
  name: Vonage Messages API
  phrasing_intents:
  - id: SendMessage
    intent: Send a message to a channel
    question: How do I send a text message to a user through a messaging channel?
  - id: UpdateMessage
    intent: Update a message's status
    question: Can I revoke an outbound message I sent?
  phrasing_ops: 2
  slug: vonage-messages-api
- baseURL: https://video.api.vonage.com
  baseurl_source: declared
  description: APIs relating to moderating participants
  name: Vonage Moderation API
  phrasing_intents:
  - id: delete-v2-projects-application_id-session-session_id-connection-connection_id
    intent: Force a client to disconnect from a session
    question: How do I kick a participant out of a video session by their connection?
  - id: post-v2-project-application_id-session-session_id-stream-stream_id-mute
    intent: Mute a single stream
    question: Can I silence just one participant's audio stream in a session?
  - id: mute-multiple-participants
    intent: Mute all streams in a session
    question: How do I silence everyone's audio in a video session at once?
  phrasing_ops: 3
  slug: vonage-moderation-api
- baseURL: https://rest.nexmo.com
  baseurl_source: declared
  description: The Number API from Vonage — 4 operation(s) for number.
  name: Vonage Number API
  phrasing_intents:
  - id: getAvailableNumbers
    intent: Search available inbound numbers
    question: Which inbound phone numbers are available in a country?
  - id: buyANumber
    intent: Buy an inbound number
    question: How do I buy an inbound phone number?
  - id: cancelANumber
    intent: Cancel an inbound number subscription
    question: How do I stop paying for an inbound number?
  - id: updateANumber
    intent: Change how an inbound number behaves
    question: How do I point an inbound number at a voice application?
  phrasing_ops: 4
  slug: vonage-number-api
- baseURL: https://api.nexmo.com/v1/calls
  baseurl_source: declared
  description: Start or stop playing Text to Speech in to an active call
  name: Vonage Play TTS API
  phrasing_intents:
  - id: startTalk
    intent: Play text to speech into a call
    question: How do I make a caller hear text read aloud over the phone?
  - id: stopTalk
    intent: Stop text-to-speech playback in a call
    question: How do I stop text-to-speech that is playing in a call?
  phrasing_ops: 2
  slug: vonage-play-tts-api
- baseURL: https://rest.nexmo.com
  baseurl_source: declared
  description: The Pricing API from Vonage — 3 operation(s) for pricing.
  name: Vonage Pricing API
  phrasing_intents:
  - id: retrievePricingCountry
    intent: Get outbound pricing for one country
    question: How much does it cost to send an SMS to Canada?
  - id: retrievePricingAllCountries
    intent: Get outbound pricing for all countries
    question: What is the full list of countries and their SMS prices?
  - id: retrievePrefixPricing
    intent: Get outbound pricing for a dialing prefix
    question: How much does it cost to send an SMS to numbers starting with a given prefix?
  phrasing_ops: 3
  slug: vonage-pricing-api
- baseURL: https://api.nexmo.com/v1
  baseurl_source: declared
  description: The record API from Vonage — 1 operation(s) for record.
  name: Vonage Record API
  phrasing_intents:
  - id: recordConversation
    intent: Start or stop a conversation recording
    question: How do I start recording a conversation?
  phrasing_ops: 1
  slug: vonage-record-api
- baseURL: https://api-eu.vonage.com/v1/meetings
  baseurl_source: declared
  description: The Recordings API from Vonage — 1 operation(s) for recordings.
  name: Vonage Recordings API
  phrasing_intents:
  - id: getRecording
    intent: Get a recording
    question: Can I fetch the file details of a recording I saved?
  - id: deleteRecording
    intent: Delete a recording
    question: Can I delete a recording that hasn't finished uploading?
  phrasing_ops: 2
  slug: vonage-recordings-api
- baseURL: https://api.nexmo.com
  baseurl_source: declared
  description: The Reports API from Vonage — 3 operation(s) for reports.
  name: Vonage Reports API
  phrasing_intents:
  - id: createSyncReportPublic
    intent: Load report records synchronously
    question: Can I pull SMS or call records for a date range in one call?
  - id: createAsyncReportPublic
    intent: Request an asynchronous report
    question: How do I request a report that runs in the background?
  - id: getAsyncReportPublic
    intent: Check an asynchronous report's status
    question: Has my asynchronous report finished processing yet?
  - id: abortAsyncReportPublic
    intent: Cancel an asynchronous report
    question: Can I stop a report that is still processing?
  phrasing_ops: 4
  slug: vonage-reports-api
- baseURL: https://api-eu.vonage.com/v1/meetings
  baseurl_source: declared
  description: The Rooms API from Vonage — 2 operation(s) for rooms.
  name: Vonage Rooms API
  phrasing_intents:
  - id: getRooms
    intent: List all meeting rooms
    question: Which meeting rooms does my account have?
  - id: createRoom
    intent: Create a meeting room
    question: How do I create a new meeting room?
  - id: getRoom
    intent: Get a meeting room's details
    question: What are the details of a specific room?
  - id: updateRoom
    intent: Update an existing room
    question: Can I rename a room after it was created?
  phrasing_ops: 4
  slug: vonage-rooms-api
- baseURL: https://rest.nexmo.com
  baseurl_source: declared
  description: Many of the Vonage APIs are accessed using an API key and secret. It is recommended that you change or "rotate" your secrets from time to time for security purposes. This section provides the API inte
  name: Vonage Secret Management API
  phrasing_intents:
  - id: retrieveAPISecrets
    intent: List an API key's secrets
    question: Which API secrets are stored for my account?
  - id: createAPISecret
    intent: Create an API secret
    question: How do I add a new secret to an API key?
  - id: retrieveAPISecret
    intent: Get one API secret
    question: Can I look up a single API secret by its ID?
  - id: revokeAPISecret
    intent: Revoke an API secret
    question: How do I revoke a leaked API secret?
  phrasing_ops: 4
  slug: vonage-secret-management-api
- baseURL: https://api-eu.vonage.com/v1/meetings
  baseurl_source: declared
  description: The Sessions API from Vonage — 6 operation(s) for sessions.
  name: Vonage Sessions API
  phrasing_intents:
  - id: getSessionRecordings
    intent: List recordings of a session
    question: Which recordings exist for a Video session?
  - id: session-create
    intent: Create a Video session
    question: How do I start a new Video session?
  - id: get-v2-project-application_id-session-session_id-stream-stream_id
    intent: Get layout classes for a stream
    question: Which layout class is one stream in a session using?
  - id: get-stream-layouts
    intent: List layout classes of all session streams
    question: What layout classes are used by every stream in a session?
  - id: put-v2-project-application_id-session-session_id-stream
    intent: Change layout classes of session streams
    question: How do I make a stream show up in a different layout class?
  - id: get-connections-list
    intent: List connections in a session
    question: Which connections are in a Video session?
  - id: migrate-session
    intent: Migrate a session to a new server
    question: Can I move a session to a new server without dropping connections?
  phrasing_ops: 7
  slug: vonage-sessions-api
- baseURL: https://video.api.vonage.com
  baseurl_source: declared
  description: APIs relating to sending and recieving Signals
  name: Vonage Signaling API
  phrasing_intents:
  - id: send-signal
    intent: Send a signal to everyone in a session
    question: How do I broadcast a signal to all participants in a Video session?
  - id: post-v2-projects-application_id-session-session_id-connection-connect_id-signal
    intent: Send a signal to one participant
    question: How do I send a signal to just one participant in a session?
  phrasing_ops: 2
  slug: vonage-signaling-api
- baseURL: https://video.api.vonage.com
  baseurl_source: declared
  description: APIs relating to working with SIP calls in a video session
  name: Vonage SIP API
  phrasing_intents:
  - id: initiate-sip-call
    intent: Dial an outbound SIP call into a session
    question: How do I connect my SIP platform to a Vonage Video session?
  - id: play-dtmf-into-session
    intent: Send DTMF tones to all SIP participants
    question: How do I send DTMF digits to everyone on a SIP call?
  - id: play-dtmf-into-connection
    intent: Send DTMF tones into a call participant
    question: How do I send digits like 123# into one participant of a Video call?
  phrasing_ops: 3
  slug: vonage-sip-api
- baseURL: https://rest.nexmo.com
  baseurl_source: declared
  description: The Sms API from Vonage — 1 operation(s) for sms.
  name: Vonage Sms API
  phrasing_intents:
  - id: send-an-sms
    intent: Send an SMS message
    question: How do I send an SMS from my Vonage number?
  phrasing_ops: 1
  slug: vonage-sms-api
- baseURL: https://api.nexmo.com/ni
  baseurl_source: declared
  description: The Standard API from Vonage — 1 operation(s) for standard.
  name: Vonage Standard API
  phrasing_intents:
  - id: getNumberInsightStandard
    intent: Look up standard number insight
    question: Where can I get standard number insight for a phone number?
  phrasing_ops: 1
  slug: vonage-standard-api
- baseURL: https://api.nexmo.com/v1
  baseurl_source: declared
  description: The stream API from Vonage — 1 operation(s) for stream.
  name: Vonage Stream API
  phrasing_intents:
  - id: startStream
    intent: Play an audio file into a conversation
    question: How do I play a music file into a conversation?
  - id: stopStream
    intent: Stop playing an audio file into a conversation
    question: How do I stop an audio file playing in a conversation?
  phrasing_ops: 2
  slug: vonage-stream-api
- baseURL: https://api.nexmo.com/v1/calls
  baseurl_source: declared
  description: Start or stop streaming audio in to an active call
  name: Vonage Stream Audio API
  phrasing_intents:
  - id: startStream
    intent: Play an audio file into a call
    question: How do I play a recorded message into a call?
  - id: stopStream
    intent: Stop playing audio into a call
    question: How do I stop an audio file playing in a call?
  phrasing_ops: 2
  slug: vonage-stream-audio-api
- baseURL: https://api.nexmo.com/accounts
  baseurl_source: declared
  description: This section shows how you can create, retrieve and modify subaccounts of a primary account.
  name: Vonage Subaccount Management API
  phrasing_intents:
  - id: retrieveSubaccountsList
    intent: List subaccounts of a primary account
    question: Which subaccounts does my primary account own?
  - id: createSubAccount
    intent: Create a subaccount
    question: How do I create a subaccount under my primary account?
  - id: retrieveSubaccount
    intent: Get a subaccount
    question: What are the details of one subaccount?
  - id: modifySubaccount
    intent: Modify a subaccount
    question: How do I suspend a subaccount?
  phrasing_ops: 4
  slug: vonage-subaccount-management-api
- baseURL: https://api.nexmo.com/v1
  baseurl_source: declared
  description: The talk API from Vonage — 1 operation(s) for talk.
  name: Vonage Talk API
  phrasing_intents:
  - id: talk
    intent: Play text-to-speech into a conversation
    question: How do I have a bot read text into a Talk conversation?
  - id: stopTalk
    intent: Stop text-to-speech in a conversation
    question: How do I stop text-to-speech playback in a Talk conversation?
  phrasing_ops: 2
  slug: vonage-talk-api
- baseURL: https://api.nexmo.com/v2/verify
  baseurl_source: declared
  description: Create and modify custom template fragments in Verify
  name: Vonage Template Fragments API
  phrasing_intents:
  - id: listTemplateFragments
    intent: List the text fragments of a template
    question: What text fragments make up a Verify template?
  - id: addTemplateFragmentToTemplate
    intent: Add a text fragment to a template
    question: How do I add a language fragment to a Verify template?
  - id: getTemplateFragment
    intent: Get one fragment of a template
    question: What text does a specific template fragment contain?
  - id: updateTemplateFragment
    intent: Update a template fragment's text
    question: Can I change the text of an existing template fragment?
  - id: deleteTemplateFragment
    intent: Delete a template fragment
    question: Can I remove one fragment from a Verify template?
  phrasing_ops: 5
  slug: vonage-template-fragments-api
- baseURL: https://api.nexmo.com/v2/verify
  baseurl_source: declared
  description: Create and modify custom templates in Verify
  name: Vonage Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List verification templates
    question: Which verification templates do I have?
  - id: createTemplate
    intent: Create a verification template
    question: How do I create a template for verification codes?
  - id: getTemplate
    intent: Get a verification template
    question: What does one of my templates contain?
  - id: deleteTemplate
    intent: Delete a verification template
    question: Can I delete a template that still has fragments?
  - id: updateTemplate
    intent: Update a verification template
    question: Can I make a template the default?
  phrasing_ops: 5
  slug: vonage-templates-api
- baseURL: https://api-eu.vonage.com/v1/meetings
  baseurl_source: declared
  description: The Themes API from Vonage — 5 operation(s) for themes.
  name: Vonage Themes API
  phrasing_intents:
  - id: getThemes
    intent: List the application's themes
    question: Which meeting room themes are available for my application?
  - id: createTheme
    intent: Create a meeting room theme
    question: How do I create a custom theme for my meeting rooms?
  - id: getThemeById
    intent: Get a meeting theme by its ID
    question: Can I look up a single meeting theme by its theme ID?
  - id: deleteTheme
    intent: Delete a meeting theme
    question: What happens if I delete a theme that rooms still use?
  - id: updateTheme
    intent: Update an existing meeting theme
    question: Can I edit the settings of a theme I already created?
  - id: finalizeLogosForTheme
    intent: Make uploaded theme logos permanent
    question: How do I make a logo I just uploaded permanent for a theme?
  - id: getUploadUrlsForTheme
    intent: Get upload URLs for theme logos
    question: Where do I upload a theme's favicon, light and colored logos?
  - id: getRoomsByThemeId
    intent: List rooms that use a theme
    question: Which meeting rooms are using a particular theme?
  phrasing_ops: 8
  slug: vonage-themes-api
- baseURL: https://api.nexmo.com/v1/redact
  baseurl_source: declared
  description: The Transaction API from Vonage — 1 operation(s) for transaction.
  name: Vonage Transaction API
  phrasing_intents:
  - id: redact-message
    intent: Redact a specific transaction
    question: How do I redact a single transaction from my logs?
  phrasing_ops: 1
  slug: vonage-transaction-api
- baseURL: https://api.nexmo.com/accounts
  baseurl_source: declared
  description: This section shows how you execute credit, balance and number transfers, as well as viewing past transactions.
  name: Vonage Transfers API
  phrasing_intents:
  - id: retrieveCreditTransfers
    intent: List credit transfers between subaccounts
    question: Which credit transfers happened between my subaccounts last month?
  - id: transferCredit
    intent: Move credit between accounts
    question: How do I move credit from my primary account to a subaccount?
  - id: retrieveBalanceTransfers
    intent: List balance transfers between accounts
    question: Which balance transfers moved money between my accounts?
  - id: transferBalance
    intent: Move balance between accounts
    question: How do I transfer balance from my primary account to a subaccount?
  - id: transferNumber
    intent: Transfer a phone number between accounts
    question: How do I move a phone number from one account to another?
  phrasing_ops: 5
  slug: vonage-transfers-api
- baseURL: https://api.nexmo.com
  baseurl_source: declared
  description: The user API from Vonage — 3 operation(s) for user.
  name: Vonage User API
  phrasing_intents:
  - id: getUsers
    intent: List users in the Conversation API
    question: Which users exist in my Conversation API account?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to my Conversation API account?
  - id: getUser
    intent: Retrieve a user
    question: What details are stored for a single user?
  - id: updateUser
    intent: Update a user
    question: How do I change a user's display name or image?
  - id: deleteUser
    intent: Delete a user
    question: Can I delete a user from my Conversation API account?
  - id: getuserConversations
    intent: List a user's conversations
    question: Which conversations has a given user participated in?
  phrasing_ops: 6
  slug: vonage-user-api
- baseURL: https://api.nexmo.com/v2/verify
  baseurl_source: declared
  description: Provides 2FA authentication for end-users.
  name: Vonage Verify API
  phrasing_intents:
  - id: newRequest
    intent: Send a verification code to a user
    question: How do I send a one-time code to a user to verify their identity?
  - id: checkCode
    intent: Check a user's verification code
    question: How do I validate the PIN a user typed against their verification request?
  - id: cancelRequest
    intent: Cancel a verification request
    question: Can I cancel a verification request that hasn't finished yet?
  - id: nextWorkflow
    intent: Move a verification to the next workflow
    question: How do I move a verification request to the next step in its workflow?
  - id: silentAuthCheck
    intent: Complete a silent authentication check
    question: How do I complete a silent authentication request from the redirect URL?
  phrasing_ops: 5
  slug: vonage-verify-api
- baseURL: https://api.nexmo.com/verify
  baseurl_source: declared
  description: Verify Check
  name: Vonage Verify Check API
  phrasing_intents:
  - id: verifyCheck
    intent: Check a user's verification code
    question: How do I confirm a user's PIN against the one I sent them?
  phrasing_ops: 1
  slug: vonage-verify-check-api
- baseURL: https://api.nexmo.com/verify
  baseurl_source: declared
  description: Verify Control
  name: Vonage Verify Control API
  phrasing_intents:
  - id: verifyControl
    intent: Cancel or trigger verification requests
    question: How do I cancel a Verify request I no longer need?
  phrasing_ops: 1
  slug: vonage-verify-control-api
- baseURL: https://api.nexmo.com/verify
  baseurl_source: declared
  description: Verify Requests
  name: Vonage Verify Requests API
  phrasing_intents:
  - id: verifyRequest
    intent: Send a verification PIN to a phone number
    question: How do I send a one-time PIN to a user's phone to verify their number?
  - id: verifyRequestWithPSD2
    intent: Send a PSD2 payment authorization PIN
    question: How do I send a one-time PIN so a user can authorize a payment under PSD2?
  phrasing_ops: 2
  slug: vonage-verify-requests-api
- baseURL: https://api.nexmo.com/verify
  baseurl_source: declared
  description: Verify Search
  name: Vonage Verify Search API
  phrasing_intents:
  - id: verifySearch
    intent: Check the status of verification requests
    question: Has a user's SMS verification been approved?
  phrasing_ops: 1
  slug: vonage-verify-search-api
- baseURL: https://api.nexmo.com/beta/chatapp-accounts
  baseurl_source: declared
  description: Managing your [Viber Service Message](https://developer.nexmo.com/messages/concepts/viber) account
  name: Vonage Viber Service Message API
  phrasing_intents:
  - id: GetVSMAccount
    intent: Get a Viber Service Message account
    question: How do I look up my Viber Service Message account?
  phrasing_ops: 1
  slug: vonage-viber-service-message-api
- baseURL: https://api.nexmo.com/beta/chatapp-accounts
  baseurl_source: declared
  description: The Whats App API from Vonage — 1 operation(s) for whats app.
  name: Vonage Whats App API
  phrasing_intents:
  - id: GetWAAccount
    intent: Get a WhatsApp account
    question: How do I look up a WhatsApp number's account details?
  phrasing_ops: 1
  slug: vonage-whats-app-api
artifact_total: 181
asyncapis:
- description: 'AsyncAPI 2.6 description of Vonage''s publicly-documented WebSocket surface. The only Vonage product whose realtime protocol is publicly specified frame-by-frame is the Voice API WebSocket endpoint: th'
  name: Vonage Voice WebSocket API
  slug: vonage-asyncapi
- description: ''
  name: Vonage Webhooks
  slug: vonage-webhooks
collections:
- collection_type: postman
  name: Vonage Communications Applications API
  slug: postman-vonage-applications-api
- collection_type: postman
  name: Vonage Communications Applications Messages API
  slug: postman-vonage-messages-api
- collection_type: postman
  name: Vonage Communications Applications Numbers API
  slug: postman-vonage-numbers-api
- collection_type: postman
  name: Vonage Communications Applications SMS API
  slug: postman-vonage-sms-api
- collection_type: postman
  name: Vonage Communications Applications Verify API
  slug: postman-vonage-verify-api
- collection_type: postman
  name: Vonage Communications Applications Voice API
  slug: postman-vonage-voice-api
- collection_type: open
  name: Vonage Communications Applications API
  slug: open-vonage-applications-api
- collection_type: open
  name: Vonage Communications Applications Messages API
  slug: open-vonage-messages-api
- collection_type: open
  name: Vonage Communications Applications Numbers API
  slug: open-vonage-numbers-api
- collection_type: open
  name: Vonage Communications Applications SMS API
  slug: open-vonage-sms-api
- collection_type: open
  name: Vonage Communications Applications Verify API
  slug: open-vonage-verify-api
- collection_type: open
  name: Vonage Communications Applications Voice API
  slug: open-vonage-voice-api
- collection_type: open
  name: Vonage Communications API
  slug: open-vonage
common:
- group: auth
  href: https://artifacts.apis.io/vonage/well-known/vonage-vonageapi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vonage-vonageapi-security.txt
- group: build
  href: https://artifacts.apis.io/vonage/integrations/vonage-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/vonage-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/vonage/well-known/vonage-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vonage-well-known.yml
- group: build
  href: https://artifacts.apis.io/vonage/cli/vonage-cli.yml
  title: ''
  type: CLI
  url: cli/vonage-cli.yml
- group: design
  href: https://artifacts.apis.io/vonage/conventions/vonage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vonage-conventions.yml
- group: start
  href: https://artifacts.apis.io/vonage/sandbox/vonage-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vonage-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/vonage/lifecycle/vonage-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/vonage-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://vonageapi.statuspage.io
- group: design
  href: https://artifacts.apis.io/vonage/lifecycle/vonage-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vonage-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vonage/errors/vonage-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/vonage-error-codes.yml
- group: design
  href: https://artifacts.apis.io/vonage/errors/vonage-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vonage-problem-types.yml
- group: build
  href: https://artifacts.apis.io/vonage/mcp/vonage-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/vonage-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/vonage/mcp/vonage-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vonage-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/vonage/finops/vonage-finops.yml
  title: ''
  type: FinOps
  url: finops/vonage-finops.yml
- group: operate
  href: https://artifacts.apis.io/vonage/rate-limits/vonage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vonage-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vonage/plans/vonage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vonage-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vonage/rules/vonage-rules.yml
  title: ''
  type: Spectral
  url: rules/vonage-rules.yml
- group: design
  href: https://artifacts.apis.io/vonage/rules/vonage-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/vonage-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/vonage/rules/vonage-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/vonage-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/vonage/json-ld/vonage-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vonage-context.jsonld
- group: design
  href: https://artifacts.apis.io/vonage/vocabulary/vonage-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vonage-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vonage/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vonage/asyncapi/vonage-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vonage-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/vonage/asyncapi/vonage-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/vonage-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/vonage/data-model/vonage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vonage-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vonage/changelog/vonage-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vonage-changelog.yml
- group: design
  href: https://artifacts.apis.io/vonage/conformance/vonage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vonage-conformance.yml
- group: other
  href: https://artifacts.apis.io/vonage/overlays/vonage-sms-overlay.yml
  title: ''
  type: Overlay
  url: overlays/vonage-sms-overlay.yml
- group: agent
  href: https://artifacts.apis.io/vonage/llms/vonage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vonage-llms.txt
- group: other
  href: https://artifacts.apis.io/vonage/hosts/vonage-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vonage-hosts.yml
- group: other
  href: https://artifacts.apis.io/vonage/vendors/vonage-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vonage-vendors.yml
- group: build
  href: https://artifacts.apis.io/vonage/packages/vonage-packages.yml
  title: ''
  type: Packages
  url: packages/vonage-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.vonage.com/security/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.vonage.com/resources/customers/roadmap/
- group: company
  title: ''
  type: Newsroom
  url: https://www.vonage.com/about-us/newsroom/
- group: start
  title: ''
  type: Login
  url: https://www.vonage.com/log-in/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.vonage.com/en/getting-started/overview
- group: company
  title: ''
  type: Website
  url: https://www.vonage.com/
- group: other
  href: https://artifacts.apis.io/vonage/capabilities/vonage-capability-edges.yml
  title: Vonage Business Capability Map
  type: CapabilityMap
  url: capabilities/vonage-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/vonage/overview
- group: agent
  href: https://artifacts.apis.io/vonage/agentic-access/vonage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vonage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vonage/security/vonage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vonage-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vonage/authentication/vonage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vonage-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vonage
- group: start
  title: Vonage API Developer Portal
  type: Portal
  url: https://developer.vonage.com/
- group: docs
  title: Vonage API Documentation
  type: Documentation
  url: https://developer.vonage.com/en/documentation
- group: operate
  title: Vonage API Support
  type: Support
  url: https://api.support.vonage.com/hc/en-us
- group: build
  title: Vonage GitHub Organization
  type: GitHubOrganization
  url: https://github.com/Vonage
- group: start
  title: Developer Center
  type: Portal
  url: https://www.vonage.com/developer-center/
- group: company
  title: Vonage Developer Blog
  type: Blog
  url: https://developer.vonage.com/en/blog
- group: operate
  title: Vonage Community Slack
  type: Community
  url: https://vonage-community.slack.com/
- group: build
  title: Vonage Node.js SDK
  type: SDKs
  url: https://github.com/Vonage/vonage-node-sdk
- group: build
  title: Vonage Python SDK
  type: SDKs
  url: https://github.com/Vonage/vonage-python-sdk
- group: build
  title: Vonage Java SDK
  type: SDKs
  url: https://github.com/Vonage/vonage-java-sdk
- group: build
  title: Vonage PHP SDK
  type: SDKs
  url: https://github.com/Vonage/vonage-php-sdk-core
- group: build
  title: Vonage Ruby SDK
  type: SDKs
  url: https://github.com/Vonage/vonage-ruby-sdk
- group: build
  title: Vonage .NET SDK
  type: SDKs
  url: https://github.com/Vonage/vonage-dotnet-sdk
- group: build
  title: Vonage Go SDK
  type: SDKs
  url: https://github.com/Vonage/vonage-go-sdk
- group: build
  title: Vonage Kotlin SDK
  type: SDKs
  url: https://github.com/Vonage/vonage-kotlin-sdk
- group: build
  title: Vonage CLI
  type: CLI
  url: https://github.com/Vonage/vonage-cli
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.vonage.com/legal/communications-apis/terms-of-use/
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.vonage.com/communications-apis/pricing
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.vonage.com/llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vonage.com/legal/privacy-policy
- group: docs
  title: ''
  type: APIReference
  url: https://developer.vonage.com/en/api
- group: start
  title: ''
  type: SignUp
  url: https://ui.idp.vonage.com/sign-up/dashboard
created: '2025-02-08'
description: Vonage (part of Ericsson) provides cloud communications APIs for voice, SMS, messaging, video, and verification. The Vonage API platform enables businesses to embed communication capabilities into applications including voice calls, SMS, multi-channel messaging (WhatsApp, Messenger, Viber, RCS), video conferencing, and two-factor authentication. SDKs are available for Node.js, Python, Java, PHP, Ruby, .NET, Go, and Kotlin.
examples:
- key_count: 4
  name: Vonage Createcall Example
  slug: vonage-createCall-example
- key_count: 4
  name: Vonage Requestverification Example
  slug: vonage-requestVerification-example
- key_count: 4
  name: Vonage Sendmessage Example
  slug: vonage-sendMessage-example
- key_count: 4
  name: Vonage Sendsms Example
  slug: vonage-sendSms-example
finops:
- has_sources: true
  method: derived
  name: Vonage Finops
  primary_unit: ''
  service_category: ''
  slug: vonage-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vonage.png
json_schemas:
- name: AccountResponse
  property_count: 6
  slug: vonage-account-response
- name: Add-Stream-To-Archive
  property_count: 3
  slug: vonage-add-stream-to-archive
- name: AggregatedInsightRequest
  property_count: 3
  slug: vonage-aggregated-insight-request
- name: AnyAsyncRequestParams
  property_count: 0
  slug: vonage-any-async-request-params
- name: ApplicationResponseCollection
  property_count: 5
  slug: vonage-application-response-collection
- name: ApplicationResponse
  property_count: 4
  slug: vonage-application-response
- name: Application
  property_count: 3
  slug: vonage-application
- name: AuditEvent
  property_count: 13
  slug: vonage-audit-event
- name: AuditResp
  property_count: 3
  slug: vonage-audit-resp
- name: available-numbers
  property_count: 2
  slug: vonage-available-numbers
- name: channel
  property_count: 0
  slug: vonage-channel
- name: checkErrorResponse
  property_count: 3
  slug: vonage-check-error-response
- name: Circle
  property_count: 2
  slug: vonage-circle
- name: CodeSubmitSuccess
  property_count: 2
  slug: vonage-code-submit-success
- name: controlErrorResponse
  property_count: 2
  slug: vonage-control-error-response
- name: conversation
  property_count: 9
  slug: vonage-conversation
- name: conversation_user
  property_count: 9
  slug: vonage-conversation-user
- name: CreateCallRequestAnswerUrl
  property_count: 11
  slug: vonage-create-call-request-answer-url
- name: createWorkflow
  property_count: 2
  slug: vonage-create-workflow
- name: DialInNumber
  property_count: 3
  slug: vonage-dial-in-number
- name: DTMFRequest
  property_count: 1
  slug: vonage-dtmfrequest
- name: DTMFResponse
  property_count: 2
  slug: vonage-dtmfresponse
- name: Error
  property_count: 2
  slug: vonage-error
- name: ErrorXml
  property_count: 1
  slug: vonage-error-xml
- name: GetCallResponse
  property_count: 13
  slug: vonage-get-call-response
- name: GetCallsResponse
  property_count: 5
  slug: vonage-get-calls-response
- name: HAL
  property_count: 4
  slug: vonage-hal
- name: inbound-numbers
  property_count: 2
  slug: vonage-inbound-numbers
- name: Layout
  property_count: 3
  slug: vonage-layout
- name: ListFragmentsResponse
  property_count: 6
  slug: vonage-list-fragments-response
- name: ListTemplatesResponse
  property_count: 6
  slug: vonage-list-templates-response
- name: Max-Bitrate
  property_count: 0
  slug: vonage-max-bitrate
- name: media
  property_count: 2
  slug: vonage-media
- name: member
  property_count: 11
  slug: vonage-member
- name: MessengerAccountResponse
  property_count: 6
  slug: vonage-messenger-account-response
- name: networkUnblockResponseOk
  property_count: 2
  slug: vonage-network-unblock-response-ok
- name: networkUnblock
  property_count: 2
  slug: vonage-network-unblock
- name: NewMessage
  property_count: 20
  slug: vonage-new-message
- name: NewSubaccountRequest
  property_count: 3
  slug: vonage-new-subaccount-request
- name: niResponseJsonAdvancedRoamingUnknown
  property_count: 21
  slug: vonage-ni-response-json-advanced-roaming-unknown
- name: niResponseJsonAdvancedSync
  property_count: 22
  slug: vonage-ni-response-json-advanced-sync
- name: niResponseJsonStandard
  property_count: 20
  slug: vonage-ni-response-json-standard
- name: niResponseXmlAdvanced
  property_count: 19
  slug: vonage-ni-response-xml-advanced
- name: niResponseXmlBasic
  property_count: 4
  slug: vonage-ni-response-xml-basic
- name: niResponseXmlStandard
  property_count: 10
  slug: vonage-ni-response-xml-standard
- name: number-details
  property_count: 3
  slug: vonage-number-details
- name: number-details-update
  property_count: 10
  slug: vonage-number-details-update
- name: Polygon
  property_count: 2
  slug: vonage-polygon
- name: PricingCountriesResponse
  property_count: 2
  slug: vonage-pricing-countries-response
- name: PricingCountryResponse
  property_count: 7
  slug: vonage-pricing-country-response
- name: psd2Request
  property_count: 9
  slug: vonage-psd2-request
- name: Recording
  property_count: 6
  slug: vonage-recording
- name: RedactTransaction
  property_count: 3
  slug: vonage-redact-transaction
- name: Remove-Stream-From-Archive
  property_count: 1
  slug: vonage-remove-stream-from-archive
- name: requestErrorResponse
  property_count: 4
  slug: vonage-request-error-response
- name: response
  property_count: 2
  slug: vonage-response
- name: RetrievalLocationRequest
  property_count: 2
  slug: vonage-retrieval-location-request
- name: Room
  property_count: 17
  slug: vonage-room
- name: searchResponse
  property_count: 14
  slug: vonage-search-response
- name: SilentAuthConfirmationSuccess
  property_count: 2
  slug: vonage-silent-auth-confirmation-success
- name: SMS
  property_count: 2
  slug: vonage-sms
- name: SMSXml
  property_count: 1
  slug: vonage-smsxml
- name: StartStreamRequest
  property_count: 3
  slug: vonage-start-stream-request
- name: StartTalkRequest
  property_count: 7
  slug: vonage-start-talk-request
- name: StopTalkResponse
  property_count: 2
  slug: vonage-stop-talk-response
- name: SubaccountResponse
  property_count: 8
  slug: vonage-subaccount-response
- name: TemplateFragment
  property_count: 7
  slug: vonage-template-fragment
- name: Template
  property_count: 4
  slug: vonage-template
- name: Theme
  property_count: 14
  slug: vonage-theme
- name: TransferBalanceOrCreditRequest
  property_count: 4
  slug: vonage-transfer-balance-or-credit-request
- name: TransferBalanceResponse
  property_count: 6
  slug: vonage-transfer-balance-response
- name: TransferCreditResponse
  property_count: 6
  slug: vonage-transfer-credit-response
- name: TransferNumberResponse
  property_count: 4
  slug: vonage-transfer-number-response
- name: UpdateApplicationDetails
  property_count: 1
  slug: vonage-update-application-details
- name: Transfer with Answer URL
  property_count: 2
  slug: vonage-update-call-request-transfer-answer-url
- name: Transfer with NCCO
  property_count: 2
  slug: vonage-update-call-request-transfer-ncco
- name: UpdateRoomRequest
  property_count: 1
  slug: vonage-update-room-request
- name: UploadUrlForTheme
  property_count: 2
  slug: vonage-upload-url-for-theme
- name: user_channels
  property_count: 9
  slug: vonage-user-channels
- name: user
  property_count: 7
  slug: vonage-user
- name: verifyRequest
  property_count: 10
  slug: vonage-verify-request
- name: VideoResponse
  property_count: 2
  slug: vonage-video-response
- name: VoiceRegion
  property_count: 0
  slug: vonage-voice-region
- name: VSMAccountResponse
  property_count: 5
  slug: vonage-vsmaccount-response
- name: WAAccountResponse
  property_count: 5
  slug: vonage-waaccount-response
json_structures:
- name: Vonage Message Structure
  property_count: 0
  slug: vonage-message-structure
- name: Vonage Structure
  property_count: 0
  slug: vonage-structure
jsonld:
- class_count: 120
  name: Vonage Context
  property_count: 133
  slug: vonage-context
layout: provider
mcp_servers:
- description: Remote MCP server at documentation-mcp.vonage.dev; 21 tools listed.
  name: Vonage MCP Servers
  slug: vonage-documentation-mcp-server
modified: '2026-10-08'
name: Vonage
nav: Providers
network: true
overview: 'Vonage publishes 22 API contracts, indexed on the [APIs.io](https://apis.io/) network as 59 APIs, including Account API, Advanced API, Application API, and 56 more. Tagged areas include Communications, Messaging, Telecommunications, Video Conferencing, and Voice.


  The Vonage catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Vonage''s developer surface includes CLI, sandbox, changelog, getting-started guide, authentication, developer portal, documentation, and 59 more developer resources.'
plans:
- name: Vonage Plans Pricing
  plan_count: 0
  slug: vonage-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 12
  name: Vonage Rate Limits
  slug: vonage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Vonage — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 3
  slug: vonage-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vonage — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: vonage-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Vonage API Rules
  rule_count: 64
  severity_counts:
    error: 41
    hint: 0
    info: 6
    warn: 17
  slug: vonage-rules
score:
  band: exemplar
  composite: 70.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.2
      facet: regulatory
      mean: 20.4
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 67.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.99
  coverage:
    artifact_dirs: 46
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 74.6
    developer_ergonomics: 91.3
    discoverability: 91.7
    operational_transparency: 90.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 70.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 59
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/vonage/vonage-2026-06-20T165933.png
security:
- kind: authentication
  name: Vonage Authentication
  slug: vonage-authentication
  summary_line: http basic/http bearer (JWT RS256)/request signature/digest (SIP) · 5 schemes
- kind: domain-security
  name: Vonage Domain Security
  slug: vonage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vonage Vulnerability Disclosure
  slug: vonage-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 4
skills:
- name: vonage-provision-number
  slug: vonage-provision-number
  url: https://artifacts.apis.io/vonage/skills/vonage-provision-number.md
- name: vonage-send-message-with-failover
  slug: vonage-send-message-with-failover
  url: https://artifacts.apis.io/vonage/skills/vonage-send-message-with-failover.md
- name: vonage-verify-user
  slug: vonage-verify-user
  url: https://artifacts.apis.io/vonage/skills/vonage-verify-user.md
- name: vonage-voice-outbound-call-with-audio
  slug: vonage-voice-outbound-call-with-audio
  url: https://artifacts.apis.io/vonage/skills/vonage-voice-outbound-call-with-audio.md
slug: vonage
tags:
- Communications
- Messaging
- Telecommunications
- Video Conferencing
- Voice
- SMS
- Verification
- Real-Time
website: https://www.vonage.com/
---
