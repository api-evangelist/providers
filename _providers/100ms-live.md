---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 8
  name: 100ms.live Agentic Access
  operation_count: 63
  slug: 100ms-live-agentic-access
  summary_line: 63 operations · 34 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.100ms.live/v2
  baseurl_source: declared
  description: In-session control of running rooms and connected peers.
  name: 100ms Active Rooms API
  phrasing_intents:
  - id: retrieveActiveRoom
    intent: Get an active room
    question: How do I see who is in a room that is live?
  - id: endActiveRoom
    intent: End a live room
    question: How do I end a room that is still live?
  - id: listPeers
    intent: List everyone in a room
    question: Who is currently in a live room?
  - id: retrievePeer
    intent: Get one participant in a room
    question: How do I look up a single participant in a room?
  - id: updatePeer
    intent: Change a participant's role or name
    question: How do I change a participant's role in a room?
  - id: removePeers
    intent: Kick participants out of a room
    question: How do I kick a participant out of a live room?
  - id: sendMessage
    intent: Send a message to a room
    question: How do I send a chat message to everyone in a room?
  phrasing_ops: 7
  slug: 100ms-live-active-rooms-api
- baseURL: https://api.100ms.live/v2
  baseurl_source: declared
  description: Query webhook events, track events, recording events, errors, and peer quality.
  name: 100ms Analytics API
  phrasing_intents:
  - id: listWebhookEvents
    intent: List webhook events
    question: What webhook events has a session fired?
  - id: replayWebhookEvents
    intent: Replay recorded webhook events
    question: Can I replay recorded analytics events to a webhook endpoint?
  - id: listTrackEvents
    intent: List track events
    question: Which audio and video tracks were sent in a session?
  - id: listRecordingEvents
    intent: List recording events
    question: What happened during a recording session?
  - id: listErrorEvents
    intent: List error events
    question: Which errors did a session encounter?
  - id: getPeerQualityStats
    intent: Get peer quality stats
    question: How did one peer's audio and video quality look in a session?
  phrasing_ops: 6
  slug: 100ms-live-analytics-api
- baseURL: https://api.100ms.live/v2
  baseurl_source: declared
  description: Push the room feed to YouTube / Twitch / Facebook via RTMP.
  name: 100ms External Streams API
  phrasing_intents:
  - id: listExternalStreams
    intent: List external streams
    question: Which rooms are currently streaming to RTMP destinations?
  - id: getExternalStream
    intent: Get an external stream
    question: What RTMP URLs is a particular external stream configured with?
  - id: startExternalStreamForRoom
    intent: Start streaming a room to RTMP
    question: How do I push a room's video to YouTube or Twitch?
  - id: stopExternalStreamForRoom
    intent: Stop a room's external stream
    question: How do I stop streaming a room to RTMP?
  - id: stopExternalStreamById
    intent: Stop an external stream by ID
    question: Can I stop a single external stream by its ID?
  phrasing_ops: 5
  slug: 100ms-live-external-streams-api
- baseURL: https://api.100ms.live/v2
  baseurl_source: declared
  description: HLS live streams driven from a 100ms room.
  name: 100ms Live Streams API
  phrasing_intents:
  - id: listLiveStreams
    intent: List live streams
    question: Which rooms are currently live-streaming?
  - id: getLiveStream
    intent: Get a live stream
    question: What's the status of a specific live stream?
  - id: startLiveStreamForRoom
    intent: Start a live stream for a room
    question: How do I start streaming a room's audio and video?
  - id: stopLiveStreamForRoom
    intent: Stop a room's live stream
    question: How do I stop the live stream for a room?
  - id: stopLiveStreamById
    intent: Stop a live stream by ID
    question: Can I stop a live stream using its stream ID?
  - id: pauseLiveStreamRecording
    intent: Pause a live stream's recording
    question: Can I pause recording on a live stream without stopping it?
  - id: resumeLiveStreamRecording
    intent: Resume a live stream's recording
    question: Can I resume recording on a paused live stream?
  - id: sendTimedMetadata
    intent: Send timed metadata to a live stream
    question: Can I send timed metadata to a live stream?
  phrasing_ops: 8
  slug: 100ms-live-live-streams-api
- baseURL: https://api.100ms.live/v2
  baseurl_source: declared
  description: Templates, roles, and recording configuration.
  name: 100ms Policy API
  phrasing_intents:
  - id: listTemplates
    intent: List room templates
    question: Which room templates are available for my app?
  - id: createTemplate
    intent: Create a room template
    question: How do I create a reusable room template with roles and settings?
  - id: retrieveTemplate
    intent: Get a room template
    question: What roles and settings does a specific room template have?
  - id: updateTemplate
    intent: Update a room template
    question: Can I change the roles or settings of an existing room template?
  - id: retrieveRole
    intent: Get a role in a room template
    question: What permissions does a specific role in a template have?
  - id: upsertRole
    intent: Create or update a role in a template
    question: How do I create a role in a room template?
  - id: deleteRole
    intent: Delete a role from a template
    question: Can I remove a role from a room template?
  - id: retrieveDestinations
    intent: Get a template's destinations
    question: Which destinations does a room template send to?
  phrasing_ops: 11
  slug: 100ms-live-policy-api
- baseURL: https://api.100ms.live/v2
  baseurl_source: declared
  description: Real-time polls and quizzes inside a room.
  name: 100ms Polls API
  phrasing_intents:
  - id: createOrUpdatePoll
    intent: Create or update a poll
    question: How do I create a poll with questions for a room?
  - id: getPoll
    intent: Get a poll
    question: What are the questions and state of a poll?
  - id: linkPollWithRoom
    intent: Link a poll to a room
    question: How do I show a poll to participants in a room?
  phrasing_ops: 3
  slug: 100ms-live-polls-api
- baseURL: https://api.100ms.live/v2
  baseurl_source: declared
  description: Output assets (mp4, mp3, transcript, chat) produced by recordings.
  name: 100ms Recording Assets API
  phrasing_intents:
  - id: listRecordingAssets
    intent: List recording assets
    question: Which recordings have been saved for a room?
  - id: getRecordingAsset
    intent: Get a recording asset
    question: What are the details of one recording asset?
  - id: getRecordingAssetPresignedUrl
    intent: Get a presigned URL for a recording
    question: How do I download a recording?
  phrasing_ops: 3
  slug: 100ms-live-recording-assets-api
- baseURL: https://api.100ms.live/v2
  baseurl_source: declared
  description: Composite and track-level recordings of sessions.
  name: 100ms Recordings API
  phrasing_intents:
  - id: listRecordings
    intent: List recordings
    question: Which recordings have been saved from my rooms?
  - id: getRecording
    intent: Get a recording
    question: How do I download a recorded session?
  - id: startRecordingForRoom
    intent: Start recording a room
    question: How do I start recording a room's session?
  - id: stopRecordingForRoom
    intent: Stop recording a room
    question: How do I stop recording a room mid-session?
  - id: stopRecordingById
    intent: Stop a recording by ID
    question: Can I stop a recording using its recording ID?
  - id: pauseRecording
    intent: Pause recording a room
    question: How do I pause a room's recording without stopping it?
  - id: resumeRecording
    intent: Resume recording a room
    question: How do I resume a paused room recording?
  phrasing_ops: 7
  slug: 100ms-live-recordings-api
- baseURL: https://api.100ms.live/v2
  baseurl_source: declared
  description: Short codes used by client apps to join a room.
  name: 100ms Room Codes API
  phrasing_intents:
  - id: createRoomCodes
    intent: Create codes for a room
    question: How do I generate a new code for a room?
  - id: getRoomCodes
    intent: Get the codes for a room
    question: What room codes are set up for a room?
  - id: updateRoomCode
    intent: Enable or disable a room code
    question: Can I turn a room code on or off?
  phrasing_ops: 3
  slug: 100ms-live-room-codes-api
- baseURL: https://api.100ms.live/v2
  baseurl_source: declared
  description: Persistent containers for a live session.
  name: 100ms Rooms API
  phrasing_intents:
  - id: listRooms
    intent: List rooms
    question: Which rooms exist in my 100ms app?
  - id: createRoom
    intent: Create a room
    question: How do I create a room with a template?
  - id: retrieveRoom
    intent: Get a room
    question: What template and size is a room using?
  - id: updateRoom
    intent: Update a room
    question: How do I change a room's template?
  - id: setRoomEnabled
    intent: Enable or disable a room
    question: How do I close a room so no one can join?
  phrasing_ops: 5
  slug: 100ms-live-rooms-api
- baseURL: https://api.100ms.live/v2
  baseurl_source: declared
  description: Historical sessions inside a room.
  name: 100ms Sessions API
  phrasing_intents:
  - id: listSessions
    intent: List live sessions
    question: Which live sessions are running right now?
  - id: retrieveSession
    intent: Get a live session
    question: What are the details of one live session?
  phrasing_ops: 2
  slug: 100ms-live-sessions-api
- baseURL: https://api.100ms.live/v2
  baseurl_source: declared
  description: Per-room RTMP ingest stream keys.
  name: 100ms Stream Keys API
  phrasing_intents:
  - id: getRtmpStreamKey
    intent: Get a room's RTMP stream key
    question: What RTMP stream key does a room have?
  - id: createRtmpStreamKey
    intent: Create an RTMP stream key for a room
    question: How do I get an RTMP key so I can push a stream to a room?
  - id: disableRtmpStreamKey
    intent: Disable a room's RTMP stream key
    question: How do I revoke the RTMP stream key for a room?
  phrasing_ops: 3
  slug: 100ms-live-stream-keys-api
artifact_total: 67
collections:
- collection_type: postman
  name: 100ms Server-Side Active Rooms API
  slug: postman-100ms-live-active-rooms-api
- collection_type: postman
  name: 100ms Server-Side Active Rooms Analytics API
  slug: postman-100ms-live-analytics-api
- collection_type: postman
  name: 100ms Server-Side Active Rooms External Streams API
  slug: postman-100ms-live-external-streams-api
- collection_type: postman
  name: 100ms Server-Side Active Rooms Live Streams API
  slug: postman-100ms-live-live-streams-api
- collection_type: postman
  name: 100ms Server-Side Active Rooms Policy API
  slug: postman-100ms-live-policy-api
- collection_type: postman
  name: 100ms Server-Side Active Rooms Polls API
  slug: postman-100ms-live-polls-api
- collection_type: postman
  name: 100ms Server-Side Active Rooms Recording Assets API
  slug: postman-100ms-live-recording-assets-api
- collection_type: postman
  name: 100ms Server-Side Active Rooms Recordings API
  slug: postman-100ms-live-recordings-api
- collection_type: postman
  name: 100ms Server-Side Active Rooms Room Codes API
  slug: postman-100ms-live-room-codes-api
- collection_type: postman
  name: 100ms Server-Side Active Rooms API
  slug: postman-100ms-live-rooms-api
- collection_type: postman
  name: 100ms Server-Side Active Rooms Sessions API
  slug: postman-100ms-live-sessions-api
- collection_type: postman
  name: 100ms Server-Side Active Rooms Stream Keys API
  slug: postman-100ms-live-stream-keys-api
- collection_type: open
  name: 100ms Server-Side Active Rooms API
  slug: open-100ms-live-active-rooms-api
- collection_type: open
  name: 100ms Server-Side Active Rooms Analytics API
  slug: open-100ms-live-analytics-api
- collection_type: open
  name: 100ms Server-Side Active Rooms External Streams API
  slug: open-100ms-live-external-streams-api
- collection_type: open
  name: 100ms Server-Side Active Rooms Live Streams API
  slug: open-100ms-live-live-streams-api
- collection_type: open
  name: 100ms Server-Side Active Rooms Policy API
  slug: open-100ms-live-policy-api
- collection_type: open
  name: 100ms Server-Side Active Rooms Polls API
  slug: open-100ms-live-polls-api
- collection_type: open
  name: 100ms Server-Side Active Rooms Recording Assets API
  slug: open-100ms-live-recording-assets-api
- collection_type: open
  name: 100ms Server-Side Active Rooms Recordings API
  slug: open-100ms-live-recordings-api
- collection_type: open
  name: 100ms Server-Side Active Rooms Room Codes API
  slug: open-100ms-live-room-codes-api
- collection_type: open
  name: 100ms Server-Side Active Rooms API
  slug: open-100ms-live-rooms-api
- collection_type: open
  name: 100ms Server-Side API
  slug: open-100ms-live-server-side-api
- collection_type: open
  name: 100ms Server-Side Active Rooms Sessions API
  slug: open-100ms-live-sessions-api
- collection_type: open
  name: 100ms Server-Side Active Rooms Stream Keys API
  slug: open-100ms-live-stream-keys-api
common:
- group: agent
  href: https://artifacts.apis.io/100ms-live/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/100ms-live/rules/100ms-live-rules.yml
  title: ''
  type: Spectral
  url: rules/100ms-live-rules.yml
- group: design
  href: https://artifacts.apis.io/100ms-live/rules/100ms-live-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/100ms-live-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/100ms-live/data-model/100ms-live-data-model.yml
  title: ''
  type: DataModel
  url: data-model/100ms-live-data-model.yml
- group: operate
  href: https://artifacts.apis.io/100ms-live/changelog/100ms-live-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/100ms-live-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.100ms.live/security
- group: design
  href: https://artifacts.apis.io/100ms-live/errors/100ms-live-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/100ms-live-problem-types.yml
- group: design
  href: https://artifacts.apis.io/100ms-live/conformance/100ms-live-conformance.yml
  title: ''
  type: Conformance
  url: conformance/100ms-live-conformance.yml
- group: agent
  href: https://artifacts.apis.io/100ms-live/llms/100ms-live-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/100ms-live-llms.txt
- group: other
  href: https://artifacts.apis.io/100ms-live/hosts/100ms-live-hosts.yml
  title: ''
  type: Hosts
  url: hosts/100ms-live-hosts.yml
- group: build
  href: https://artifacts.apis.io/100ms-live/integrations/100ms-live-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/100ms-live-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/100ms-live/vendors/100ms-live-vendors.yml
  title: ''
  type: Vendors
  url: vendors/100ms-live-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.100ms.live/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.100ms.live/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.100ms.live/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.100ms.live/docs/ios/v2/release-notes/release-notes
- group: docs
  title: ''
  type: APIReference
  url: https://www.100ms.live/docs/api-reference/android/v2/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.100ms.live/docs/javascript/v2/quickstart/mental-model
- group: company
  title: ''
  type: Website
  url: https://www.100ms.live
- group: company
  title: ''
  type: Website
  url: https://www.100ms.live/
- group: other
  href: https://artifacts.apis.io/100ms-live/capabilities/100ms-live-capability-edges.yml
  title: 100ms Business Capability Map
  type: CapabilityMap
  url: capabilities/100ms-live-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/100ms/overview
- group: agent
  href: https://artifacts.apis.io/100ms-live/agentic-access/100ms-live-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/100ms-live-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/100ms-live/security/100ms-live-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/100ms-live-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/100ms-live/security/100ms-live-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/100ms-live-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/100ms-live/security/100ms-live-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/100ms-live-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/100ms-live/authentication/100ms-live-authentication.yml
  title: ''
  type: Authentication
  url: authentication/100ms-live-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.100ms.live/
- group: docs
  title: ''
  type: Documentation
  url: https://www.100ms.live/docs/
- group: start
  title: ''
  type: Signup
  url: https://dashboard.100ms.live/register
- group: other
  title: ''
  type: Dashboard
  url: https://dashboard.100ms.live/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.100ms.live/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/100mslive
- group: operate
  title: ''
  type: StatusPage
  url: https://status.100ms.live/
- group: company
  title: ''
  type: Blog
  url: https://www.100ms.live/blog
- group: build
  title: ''
  type: Postman
  url: https://www.100ms.live/docs/server-side/v2/how-to-guides/set-up-postman
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/100mslive
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/100mslive/
- group: build
  title: ''
  type: SDKs
  url: https://github.com/100mslive/web-sdks
- group: build
  title: ''
  type: SDKs
  url: https://github.com/100mslive/100ms-ios-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/100mslive/100ms-android
- group: build
  title: ''
  type: SDKs
  url: https://github.com/100mslive/100ms-react-native
- group: build
  title: ''
  type: SDKs
  url: https://github.com/100mslive/100ms-flutter
- group: build
  title: ''
  type: SDKs
  url: https://github.com/100mslive/server-sdks
- group: build
  title: ''
  type: Examples
  url: https://github.com/100mslive/100ms-examples
- group: commercial
  href: https://artifacts.apis.io/100ms-live/plans/100ms-live-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/100ms-live-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/100ms-live/rate-limits/100ms-live-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/100ms-live-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/100ms-live/finops/100ms-live-finops.yml
  title: ''
  type: FinOps
  url: finops/100ms-live-finops.yml
- group: docs
  href: https://artifacts.apis.io/100ms-live/json-schema/100ms-live-room-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/100ms-live-room-schema.json
- group: docs
  href: https://artifacts.apis.io/100ms-live/json-schema/100ms-live-recording-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/100ms-live-recording-schema.json
- group: docs
  href: https://artifacts.apis.io/100ms-live/json-schema/100ms-live-webhook-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/100ms-live-webhook-event-schema.json
- group: design
  href: https://artifacts.apis.io/100ms-live/json-ld/100ms-live-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/100ms-live-context.jsonld
- group: design
  href: https://artifacts.apis.io/100ms-live/vocabulary/100ms-live-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/100ms-live-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/100ms-live/rules/100ms-live-rules.yml
  title: ''
  type: SpectralRules
  url: rules/100ms-live-rules.yml
- group: other
  href: https://artifacts.apis.io/100ms-live/compliance/100ms-live-compliance.yml
  title: ''
  type: Attestations
  url: compliance/100ms-live-compliance.yml
coverage:
  checked: '2026-12-06'
  detail: Documentation pages are served as JavaScript-rendered HTML with no machine-readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.100ms.live/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25'
description: 100ms is a live video and audio infrastructure company headquartered in Bengaluru, India that provides developer SDKs and a REST control plane for embedding video conferencing, interactive live streaming (HLS), RTMP ingest/egress, recording, real-time chat/messaging, polls, whiteboard, and AI-powered transcription into applications. The company was acquired by Disney+ Hotstar (JioCinema/JioHotstar) in 2023 and continues to operate as an independent commercial SaaS — the same infrastructure powering some of the largest live cricket audiences in the world (IPL on JioCinema/Hotstar). The platform exposes a single Server-Side REST API at api.100ms.live/v2 plus client SDKs for Web (JavaScript/React), iOS (Swift), Android (Kotlin), React Native, Flutter, and a Node.js server SDK, with public OpenAPI specs generated from the docs and a Postman collection.
examples:
- key_count: 2
  name: 100ms.live Create Room Example
  slug: 100ms-live-create-room-example
- key_count: 2
  name: 100ms.live Start Live Stream Example
  slug: 100ms-live-start-live-stream-example
- key_count: 2
  name: 100ms.live Webhook Session Open Example
  slug: 100ms-live-webhook-session-open-example
finops:
- has_sources: true
  method: derived
  name: 100ms.live Finops
  primary_unit: minute
  service_category: ''
  slug: 100ms-live-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/100ms-live.png
json_schemas:
- name: Poll
  property_count: 7
  slug: 100ms-live-poll
- name: 100ms Recording
  property_count: 11
  slug: 100ms-live-recording
- name: RecordingStart
  property_count: 3
  slug: 100ms-live-recording-start
- name: Role
  property_count: 6
  slug: 100ms-live-role
- name: RoomCreate
  property_count: 9
  slug: 100ms-live-room-create
- name: 100ms Room
  property_count: 16
  slug: 100ms-live-room
- name: RoomUpdate
  property_count: 6
  slug: 100ms-live-room-update
- name: TemplateCreate
  property_count: 4
  slug: 100ms-live-template-create
- name: 100ms Webhook Event
  property_count: 5
  slug: 100ms-live-webhook-event
json_structures:
- name: 100ms.live Room Structure
  property_count: 0
  slug: 100ms-live-room-structure
jsonld:
- class_count: 45
  name: 100Ms Live Context
  property_count: 7
  slug: 100ms-live-context
layout: provider
modified: '2026-05-25'
name: 100ms.live
nav: Providers
network: true
overview: '100ms.live publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including 100ms Active Rooms API, 100ms Analytics API, 100ms External Streams API, and 9 more. Tagged areas include Live Streaming, Video Conferencing, WebRTC, HLS, and RTMP.


  The 100ms.live catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  100ms.live''s developer surface includes changelog, API reference, getting-started guide, authentication, developer portal, documentation, signup flow, and 48 more developer resources.'
plans:
- name: 100ms.live Plans Pricing
  plan_count: 18
  slug: 100ms-live-plans-pricing
- name: 100ms.live Price Estimates
  plan_count: 0
  slug: 100ms-live-price-estimates
random_paper: 6
rate_limits:
- limit_count: 5
  name: 100ms.live Rate Limits
  slug: 100ms-live-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: 100ms.live — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: 100ms-live-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: 100ms.live API Rules
  rule_count: 7
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 3
  slug: 100ms-live-rules
score:
  band: exemplar
  composite: 72.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 68.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.62
  coverage:
    artifact_dirs: 41
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 45.5
    contract_quality: 67.9
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 72.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/100ms-live/100ms-live-2026-06-20T162232.png
security:
- kind: authentication
  name: 100ms.live Authentication
  slug: 100ms-live-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: 100ms.live Domain Security
  slug: 100ms-live-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 100ms.live Vulnerability Disclosure
  slug: 100ms-live-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: 100ms.live Trust Center
  slug: 100ms-live-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 5
skills:
- name: 100ms-live-create-and-retrieve-room
  slug: 100ms-live-create-and-retrieve-room
  url: https://artifacts.apis.io/100ms-live/skills/100ms-live-create-and-retrieve-room.md
- name: 100ms-live-end-active-room
  slug: 100ms-live-end-active-room
  url: https://artifacts.apis.io/100ms-live/skills/100ms-live-end-active-room.md
- name: 100ms-live-record-room
  slug: 100ms-live-record-room
  url: https://artifacts.apis.io/100ms-live/skills/100ms-live-record-room.md
- name: 100ms-live-start-stop-external-stream
  slug: 100ms-live-start-stop-external-stream
  url: https://artifacts.apis.io/100ms-live/skills/100ms-live-start-stop-external-stream.md
- name: 100ms-live-start-stop-live-stream-for-room
  slug: 100ms-live-start-stop-live-stream-for-room
  url: https://artifacts.apis.io/100ms-live/skills/100ms-live-start-stop-live-stream-for-room.md
slug: 100ms-live
tags:
- Live Streaming
- Video Conferencing
- WebRTC
- HLS
- RTMP
- Recording
- Real-Time Messaging
- Live Infrastructure
- India
website: https://www.100ms.live
---
