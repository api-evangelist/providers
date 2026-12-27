---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 5
  name: Livepeer Agentic Access
  operation_count: 89
  slug: livepeer-agentic-access
  summary_line: 89 operations · 56 acting · 5 human-in-the-loop
api_count: 4
apis:
- description: Primary REST API for the Livepeer Studio gateway. Resource-oriented JSON endpoints for live streams, on-demand assets, multistream targets, transcoding jobs, sessions, playback, signing keys, webhooks
  name: Livepeer Studio REST API
  slug: studio
- description: Endpoints for creating and managing live streams, ingest RTMP/WHIP URLs, profiles for adaptive bitrate transcoding, recording, and stream keys.
  name: Livepeer Streams API
  slug: streams
- description: Endpoints for uploading, importing, transcoding, and serving on-demand video assets, including direct upload, URL import, and IPFS storage.
  name: Livepeer Assets API
  slug: assets
- description: Endpoints for registering and managing multistream destinations that forward an active live stream to additional RTMP/RTMPS endpoints such as YouTube, Twitch, or X.
  name: Livepeer Multistream Targets API
  slug: multistream
- description: Webhook management endpoints plus outbound event notifications for stream lifecycle events (stream.started, stream.idle, recording.ready, asset.ready, playback.access_control). Signed payloads deliver
  name: Livepeer Webhooks API
  slug: webhooks
- description: Endpoints for one-off transcoding jobs against source files in object storage, returning a job handle and transcoded renditions.
  name: Livepeer Transcode API
  slug: transcode
- description: Endpoints for retrieving completed live session recordings and metadata for past live streams.
  name: Livepeer Sessions API
  slug: sessions
- description: Playback info endpoint returning HLS/WebRTC playback URLs and metadata for a stream or asset, plus access-control gating.
  name: Livepeer Playback API
  slug: playback
- description: Endpoints for managing JWT signing keys used for playback access control and webhook signature verification.
  name: Livepeer Signing Keys API
  slug: signing-keys
- description: AI video and image generation endpoints (text-to-image, image-to-image, image-to-video, upscale, audio-to-text) routed through the Livepeer AI subnet of GPU orchestrators.
  name: Livepeer AI Generate API
  slug: ai-generate
- description: Official TypeScript/JavaScript SDK (@livepeer/ai or livepeer) for the Livepeer Studio REST API and AI endpoints.
  name: Livepeer JavaScript/TypeScript SDK
  slug: js-sdk
- description: Official Python SDK for the Livepeer Studio REST API.
  name: Livepeer Python SDK
  slug: python-sdk
- description: Official Go SDK for the Livepeer Studio REST API.
  name: Livepeer Go SDK
  slug: go-sdk
- description: Official Ruby SDK for the Livepeer Studio REST API.
  name: Livepeer Ruby SDK
  slug: ruby-sdk
- description: React video player component for HLS/WebRTC playback of Livepeer streams and assets, with customisable controls and access-control integration.
  name: Livepeer React Player Component
  slug: react-player
- description: React component for in-browser WebRTC broadcasting to a Livepeer live stream, with device selection and settings controls.
  name: Livepeer React Broadcast Component
  slug: react-broadcast
- baseURL: https://livepeer.studio/api
  baseurl_source: declared
  description: Operations related to asset/vod api
  name: Livepeer Asset API
  phrasing_intents:
  - id: getAssets
    intent: List uploaded assets
    question: Which videos have I uploaded to Livepeer?
  - id: requestUpload
    intent: Request a direct upload URL for a video
    question: How do I upload a video file directly to Livepeer?
  - id: uploadAsset
    intent: Import an asset from a URL
    question: Can I import a video by pointing to its URL instead of uploading it?
  - id: getAsset
    intent: Get an uploaded asset
    question: What are the details of one video asset I uploaded?
  - id: updateAsset
    intent: Update an asset's name or playback policy
    question: Can I rename an existing asset?
  - id: deleteAsset
    intent: Delete an asset
    question: How do I delete a video asset I no longer need?
  phrasing_ops: 6
  slug: livepeer-asset-api
- baseURL: https://livepeer.studio/api
  baseurl_source: declared
  description: Operations related to metrics api
  name: Livepeer Metrics API
  phrasing_intents:
  - id: getRealtimeViewershipNow
    intent: Get live viewership for a playback
    question: How many people are watching a stream right now?
  - id: getViewershipMetrics
    intent: Query viewership over a time range
    question: How many viewers did a video have between two dates?
  - id: getCreatorViewershipMetrics
    intent: Query a creator's viewership metrics
    question: What are my viewership numbers for a time range?
  - id: getPublicViewershipMetrics
    intent: Get public viewership for a video
    question: How many total views has a public video gotten?
  - id: getUsageMetrics
    intent: Query a creator's usage metrics
    question: How much bandwidth and storage has a creator used?
  phrasing_ops: 5
  slug: livepeer-metrics-api
- baseURL: https://livepeer.studio/api
  baseurl_source: declared
  description: Operations related to multistream api
  name: Livepeer Multistream API
  phrasing_intents:
  - id: getMultistreamTargets
    intent: List multistream targets
    question: Which RTMP or SRT destinations have I configured for multistream?
  - id: createMultistreamTarget
    intent: Add a multistream target
    question: How do I add an RTMP or SRT destination for multistream?
  - id: getMultistreamTarget
    intent: Get a multistream target
    question: What URL and status does one multistream target have?
  - id: updateMultistreamTarget
    intent: Update a multistream target
    question: Can I change the URL of an existing multistream target?
  - id: deleteMultistreamTarget
    intent: Delete a multistream target
    question: How do I remove a multistream destination I no longer use?
  phrasing_ops: 5
  slug: livepeer-multistream-api
- baseURL: https://livepeer.studio/api
  baseurl_source: declared
  description: Operations related to playback api
  name: Livepeer Playback API
  phrasing_intents:
  - id: getPlaybackInfo
    intent: Get playback info for an asset or livestream
    question: How do I get the playback URL for a video asset?
  phrasing_ops: 1
  slug: livepeer-playback-api
- baseURL: https://livepeer.studio/api
  baseurl_source: declared
  description: Operations related to rooms api
  name: Livepeer Room API
  phrasing_intents:
  - id: createRoom
    intent: Create a livestreaming room
    question: How do I create a room for a livestream?
  - id: getRoom
    intent: Get a room's details
    question: Is a room still active?
  - id: deleteRoom
    intent: Delete a room
    question: How do I delete a room?
  - id: startRoomEgress
    intent: Start RTMP streaming for a room
    question: How do I stream a room's video out to an RTMP server?
  - id: stopRoomEgress
    intent: Stop RTMP streaming for a room
    question: How do I stop streaming a room's video?
  - id: createRoomUser
    intent: Add a user to a room
    question: How do I invite someone to a room?
  - id: getRoomUser
    intent: Get a room user's details
    question: What are the details of a user in a room?
  - id: updateRoomUser
    intent: Update a room user
    question: How do I change a user's publish permissions in a room?
  phrasing_ops: 9
  slug: livepeer-room-api
- baseURL: https://livepeer.studio/api
  baseurl_source: declared
  description: Operations related to session api
  name: Livepeer Session API
  phrasing_intents:
  - id: getSessionClips
    intent: List clips of a session
    question: Can I get the recorded clips from a Livepeer session?
  - id: getSessions
    intent: List my Livepeer sessions
    question: Which Livepeer sessions have I created?
  - id: getSession
    intent: Get a session
    question: Can I look up one Livepeer session by its ID?
  - id: getRecordedSessions
    intent: List recorded sessions of a stream
    question: Which sessions of a stream were recorded?
  phrasing_ops: 4
  slug: livepeer-session-api
- baseURL: https://livepeer.studio/api
  baseurl_source: declared
  description: Operations related to livestream api
  name: Livepeer Stream API
  phrasing_intents:
  - id: createStream
    intent: Create a live stream
    question: How do I create a new live stream with a name?
  - id: getStreams
    intent: List my live streams
    question: Which live streams do I have running?
  - id: getStream
    intent: Get a live stream
    question: What are the settings of one of my live streams?
  - id: updateStream
    intent: Update a live stream
    question: Can I change the playback policy of an existing stream?
  - id: deleteStream
    intent: Delete a live stream
    question: How do I delete a live stream I no longer need?
  - id: terminateStream
    intent: Force-terminate a live stream session
    question: How do I force the current live stream session to end immediately?
  - id: startPullStream
    intent: Start ingesting a pull stream
    question: How do I start ingesting a stream that is pulled from an external source?
  - id: createClip
    intent: Clip a segment of a live stream
    question: How do I capture a clip from a live stream?
  phrasing_ops: 11
  slug: livepeer-stream-api
- baseURL: https://livepeer.studio/api
  baseurl_source: declared
  description: Operations related to tasks api
  name: Livepeer Task API
  phrasing_intents:
  - id: getTasks
    intent: List transcoding tasks
    question: What video transcoding tasks are running on my account?
  - id: getTask
    intent: Get one transcoding task
    question: How do I check the status of a single transcoding task?
  phrasing_ops: 2
  slug: livepeer-task-api
- baseURL: https://livepeer.studio/api
  baseurl_source: declared
  description: Operations related to transcode api
  name: Livepeer Transcode API
  phrasing_intents:
  - id: transcodeVideo
    intent: Transcode a video file
    question: How do I convert a video file into different resolutions and formats?
  phrasing_ops: 1
  slug: livepeer-transcode-api
- baseURL: https://livepeer.studio/api
  baseurl_source: declared
  description: Operations related to webhook api
  name: Livepeer Webhook API
  phrasing_intents:
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks are registered on my account?
  - id: createWebhook
    intent: Create a webhook
    question: How do I get Livepeer to call my server when a stream starts or stops?
  - id: getWebhook
    intent: Get a webhook
    question: What URL and events does a specific webhook listen for?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  - id: getWebhookLogs
    intent: List a webhook's delivery attempts
    question: Did my webhook handler receive the events I sent?
  - id: getWebhookLog
    intent: Get one webhook delivery attempt
    question: What did my server receive for a specific webhook attempt?
  - id: resendWebhook
    intent: Resend a webhook delivery
    question: Can I resend a webhook to my server for debugging?
  phrasing_ops: 8
  slug: livepeer-webhook-api
- baseURL: https://livepeer.studio/api
  baseurl_source: declared
  description: Ethereum operations and token transfers
  name: Livepeer Ethereum API
  phrasing_intents:
  - id: transferTokens
    intent: Transfer LPT tokens
    question: How do I send LPT tokens to another wallet address?
  - id: signMessage
    intent: Sign a message with the node key
    question: Can my node sign a message with its private key?
  phrasing_ops: 2
  slug: livepeer-ethereum-api
- baseURL: https://livepeer.studio/api
  baseurl_source: declared
  description: Gateway/broadcaster configuration
  name: Livepeer Gateway API
  phrasing_intents:
  - id: setBroadcastConfig
    intent: Set broadcast transcoding options
    question: How do I cap how much I pay per pixel for transcoding?
  - id: setMaxPriceForCapability
    intent: Set prices for AI pipelines and models
    question: How do I cap how much I pay per unit for an AI pipeline?
  phrasing_ops: 2
  slug: livepeer-gateway-api
- baseURL: https://dream-gateway.livepeer.cloud
  baseurl_source: contract
  description: The Hardware API from Livepeer — 2 operation(s) for hardware.
  name: Livepeer Hardware API
  phrasing_intents:
  - id: hardware_info
    intent: Get hardware info for the AI runner
    question: What kind of hardware is my AI runner running on?
  - id: hardware_stats
    intent: Get hardware stats for the AI runner
    question: How is my AI runner's hardware performing right now?
  phrasing_ops: 2
  slug: livepeer-hardware-api
- baseURL: https://dream-gateway.livepeer.cloud
  baseurl_source: contract
  description: The Health API from Livepeer — 1 operation(s) for health.
  name: Livepeer Health API
  phrasing_intents:
  - id: health
    intent: Check the AI runner health
    question: Is my AI runner up and responding?
  phrasing_ops: 1
  slug: livepeer-health-api
- baseURL: https://livepeer.studio/api
  baseurl_source: declared
  description: Orchestrator configuration and management
  name: Livepeer Orchestrator API
  phrasing_intents:
  - id: activateOrchestrator
    intent: Become an orchestrator
    question: How do I activate my node as an orchestrator?
  - id: claimReward
    intent: Claim orchestrator rewards
    question: How do I claim the rewards my orchestrator earned?
  phrasing_ops: 2
  slug: livepeer-orchestrator-api
- baseURL: https://livepeer.studio/api
  baseurl_source: declared
  description: Token bonding and delegation operations
  name: Livepeer Staking API
  phrasing_intents:
  - id: bondTokens
    intent: Delegate LPT to an orchestrator
    question: How do I delegate my LPT tokens to an orchestrator?
  - id: unbondTokens
    intent: Start unbonding LPT from an orchestrator
    question: How do I withdraw delegated LPT from an orchestrator?
  - id: rebondTokens
    intent: Rebond LPT from an unbonding lock
    question: Can I rebond LPT that is already in unbonding state?
  phrasing_ops: 3
  slug: livepeer-staking-api
- baseURL: https://livepeer.studio/api
  baseurl_source: declared
  description: Node status and information
  name: Livepeer Status API
  phrasing_intents:
  - id: getStatus
    intent: Get the node's status and balances
    question: Is my Livepeer node up and what balances does it hold?
  - id: getProtocolParameters
    intent: View protocol state and parameters
    question: What are the current protocol parameters on the network?
  - id: getRegisteredOrchestrators
    intent: List registered orchestrators
    question: Which orchestrators are registered on the network?
  phrasing_ops: 3
  slug: livepeer-status-api
- baseURL: https://livepeer.studio/api
  baseurl_source: declared
  description: Operations related to access control/signing keys api
  name: Livepeer Access Control API
  phrasing_intents:
  - id: createSigningKey
    intent: Create a signing key
    question: How do I generate a new signing key for access control?
  - id: getSigningKeys
    intent: List signing keys
    question: Which signing keys have I created for access control?
  - id: deleteSigningKey
    intent: Delete a signing key
    question: How do I revoke a signing key?
  - id: getSigningKey
    intent: Get a signing key
    question: What public key does a specific signing key have?
  - id: updateSigningKey
    intent: Rename or disable a signing key
    question: Can I rename a signing key?
  phrasing_ops: 5
  slug: livepeer-access-control-api
- baseURL: https://dream-gateway.livepeer.cloud
  baseurl_source: declared
  description: The Generate API from Livepeer, for generate.
  name: Livepeer Generate API
  phrasing_intents:
  - id: genTextToImage
    intent: Generate images from text prompts
    question: How do I generate an image from a text prompt?
  - id: genImageToImage
    intent: Transform an image with a text prompt
    question: How do I apply a text prompt to an existing image?
  - id: genImageToVideo
    intent: Generate a video from an image
    question: How do I turn a still image into a video?
  - id: genUpscale
    intent: Upscale an image
    question: How do I increase the resolution of a blurry image?
  - id: genAudioToText
    intent: Transcribe audio to text
    question: How do I transcribe an audio file into text?
  - id: genSegmentAnything2
    intent: Segment objects in an image
    question: How do I segment specific objects out of a photo?
  - id: genLLM
    intent: Generate text with a language model
    question: How do I send a chat prompt to a language model?
  - id: genImageToText
    intent: Describe an image with text
    question: How do I get a caption for an image?
  phrasing_ops: 17
  slug: livepeer-generate-api
arazzos:
- description: Create a clip from a live playback ID, poll the clip task, fetch the asset.
  name: Livepeer Clip a Livestream
  slug: livepeer-clip-livestream-workflow
- description: Create a stream, enable recording via update, and confirm the change.
  name: Livepeer Enable Recording on a Stream
  slug: livepeer-enable-stream-recording-workflow
- description: Upload an asset from an external URL, then poll the processing task.
  name: Livepeer Import an Asset from a URL
  slug: livepeer-import-asset-from-url-workflow
- description: Read a stream session and resolve its recording playback info.
  name: Livepeer Inspect a Session Recording
  slug: livepeer-inspect-session-recording-workflow
- description: Create a live stream, confirm it exists, and resolve its playback info.
  name: Livepeer Provision a Live Stream
  slug: livepeer-provision-live-stream-workflow
- description: Create a stream and attach an inline multistream target to restream it.
  name: Livepeer Provision Multistream Restreaming
  slug: livepeer-provision-multistream-restream-workflow
- description: Create a stream then register a webhook scoped to its lifecycle events.
  name: Livepeer Register a Stream Webhook
  slug: livepeer-register-stream-webhook-workflow
- description: Create a signing key, create a JWT-gated stream, and resolve playback.
  name: Livepeer Secure a Stream with a Signing Key
  slug: livepeer-secure-stream-signing-key-workflow
- description: Create a reusable multistream target, then bind it to a new stream by ID.
  name: Livepeer Reuse a Standalone Multistream Target
  slug: livepeer-standalone-multistream-target-workflow
- description: Submit a transcode job to S3/web3.storage and poll the task until done.
  name: Livepeer Run a Transcode Job
  slug: livepeer-transcode-video-job-workflow
- description: Request a direct upload URL, then poll the asset and task until ready.
  name: Livepeer Upload and Process an Asset
  slug: livepeer-upload-and-process-asset-workflow
artifact_total: 170
collections:
- collection_type: postman
  name: Livepeer AI Runner
  slug: postman-livepeer-ai-worker
- collection_type: postman
  name: Livepeer CLI Local HTTP API
  slug: postman-livepeer-cli-http
- collection_type: postman
  name: Livepeer AI Runner
  slug: postman-livepeer-gateway
- collection_type: postman
  name: Livepeer API Reference
  slug: postman-livepeer-studio
- collection_type: open
  name: Livepeer API Reference accessControl API
  slug: open-livepeer-accesscontrol-api
- collection_type: open
  name: Livepeer AI Runner
  slug: open-livepeer-ai-worker
- collection_type: open
  name: Livepeer API Reference accessControl asset API
  slug: open-livepeer-asset-api
- collection_type: open
  name: Livepeer CLI Local HTTP API
  slug: open-livepeer-cli-http
- collection_type: open
  name: Livepeer AI Runner accessControl Ethereum API
  slug: open-livepeer-ethereum-api
- collection_type: open
  name: Livepeer AI Runner accessControl Gateway API
  slug: open-livepeer-gateway-api
- collection_type: open
  name: Livepeer AI Runner
  slug: open-livepeer-gateway
- collection_type: open
  name: Livepeer API Reference accessControl generate API
  slug: open-livepeer-generate-api
- collection_type: open
  name: Livepeer AI Runner accessControl Hardware API
  slug: open-livepeer-hardware-api
- collection_type: open
  name: Livepeer AI Runner accessControl Health API
  slug: open-livepeer-health-api
- collection_type: open
  name: Livepeer API Reference accessControl metrics API
  slug: open-livepeer-metrics-api
- collection_type: open
  name: Livepeer API Reference accessControl multistream API
  slug: open-livepeer-multistream-api
- collection_type: open
  name: Livepeer AI Runner accessControl Orchestrator API
  slug: open-livepeer-orchestrator-api
- collection_type: open
  name: Livepeer API Reference accessControl playback API
  slug: open-livepeer-playback-api
- collection_type: open
  name: Livepeer API Reference accessControl room API
  slug: open-livepeer-room-api
- collection_type: open
  name: Livepeer API Reference accessControl session API
  slug: open-livepeer-session-api
- collection_type: open
  name: Livepeer AI Runner accessControl Staking API
  slug: open-livepeer-staking-api
- collection_type: open
  name: Livepeer AI Runner accessControl Status API
  slug: open-livepeer-status-api
- collection_type: open
  name: Livepeer API Reference accessControl stream API
  slug: open-livepeer-stream-api
- collection_type: open
  name: Livepeer API Reference
  slug: open-livepeer-studio
- collection_type: open
  name: Livepeer API Reference accessControl task API
  slug: open-livepeer-task-api
- collection_type: open
  name: Livepeer API Reference accessControl transcode API
  slug: open-livepeer-transcode-api
- collection_type: open
  name: Livepeer API Reference accessControl webhook API
  slug: open-livepeer-webhook-api
- collection_type: open
  name: Livepeer API Reference
  slug: open-livepeer
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://livepeer.org/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://livepeer.org/privacy-policy
- group: docs
  title: ''
  type: APIReference
  url: https://docs.livepeer.org/network/reference/faq
- group: design
  href: https://artifacts.apis.io/livepeer/rules/livepeer-studio-rules.yml
  title: ''
  type: Spectral
  url: rules/livepeer-studio-rules.yml
- group: design
  href: https://artifacts.apis.io/livepeer/rules/livepeer-rules.yml
  title: ''
  type: Spectral
  url: rules/livepeer-rules.yml
- group: design
  href: https://artifacts.apis.io/livepeer/rules/livepeer-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/livepeer-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/livepeer/rules/livepeer-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/livepeer-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/livepeer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/livepeer/data-model/livepeer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/livepeer-data-model.yml
- group: design
  href: https://artifacts.apis.io/livepeer/errors/livepeer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/livepeer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/livepeer/conformance/livepeer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/livepeer-conformance.yml
- group: agent
  href: https://artifacts.apis.io/livepeer/llms/livepeer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livepeer-llms.txt
- group: other
  href: https://artifacts.apis.io/livepeer/a2a/livepeer-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/livepeer-a2a.yml
- group: agent
  href: https://artifacts.apis.io/livepeer/well-known/livepeer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/livepeer-well-known.yml
- group: other
  href: https://artifacts.apis.io/livepeer/hosts/livepeer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/livepeer-hosts.yml
- group: other
  href: https://artifacts.apis.io/livepeer/vendors/livepeer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/livepeer-vendors.yml
- group: build
  href: https://artifacts.apis.io/livepeer/packages/livepeer-packages.yml
  title: ''
  type: SDKs
  url: packages/livepeer-packages.yml
- group: build
  href: https://artifacts.apis.io/livepeer/packages/livepeer-packages.yml
  title: ''
  type: Packages
  url: packages/livepeer-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.livepeer.org/v2/solutions/livepeer-studio/get-started/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.livepeer.org\
- group: other
  href: https://artifacts.apis.io/livepeer/capabilities/livepeer-capability-edges.yml
  title: Livepeer Business Capability Map
  type: CapabilityMap
  url: capabilities/livepeer-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/livepeer/livepeer-js/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/livepeer/livepeer-js/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/livepeer/livepeer-js/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/livepeer/agentic-access/livepeer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/livepeer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/livepeer/security/livepeer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livepeer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/livepeer/authentication/livepeer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/livepeer-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/livepeer
- group: company
  title: ''
  type: Website
  url: https://livepeer.org/
- group: other
  title: ''
  type: Studio
  url: https://livepeer.studio/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.livepeer.org/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/livepeer
- group: operate
  title: ''
  type: Status
  url: https://status.livepeer.studio/
- group: commercial
  href: https://artifacts.apis.io/livepeer/plans/livepeer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/livepeer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/livepeer/rate-limits/livepeer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/livepeer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/livepeer/finops/livepeer-finops.yml
  title: ''
  type: FinOps
  url: finops/livepeer-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.livepeer.org/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://livepeer.org/blog
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/livepeer/overview
- group: design
  href: https://artifacts.apis.io/livepeer/arazzo/livepeer-clip-livestream-workflow.yml
  title: Livepeer Clip a Livestream
  type: Arazzo
  url: arazzo/livepeer-clip-livestream-workflow.yml
- group: start
  title: ''
  type: StudioPortal
  url: https://livepeer.studio
- group: commercial
  title: ''
  type: Pricing
  url: https://livepeer.studio/pricing
- group: other
  title: ''
  type: Explorer
  url: https://explorer.livepeer.org
- group: operate
  title: ''
  type: Forums
  url: https://forum.livepeer.org
- group: operate
  title: ''
  type: RoadMap
  url: https://roadmap.livepeer.org/roadmap
- group: operate
  title: ''
  type: StatusPage
  url: https://status.livepeer.studio
- group: start
  title: ''
  type: Signup
  url: https://livepeer.studio/register
- group: start
  title: ''
  type: Login
  url: https://livepeer.studio/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/livepeer
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/livepeer/go-livepeer
- group: build
  title: ''
  type: TypeScriptSDK
  url: https://github.com/livepeer/livepeer-js
- group: build
  title: ''
  type: PythonSDK
  url: https://github.com/livepeer/livepeer-python
- group: build
  title: ''
  type: GoSDK
  url: https://github.com/livepeer/livepeer-go
- group: other
  title: Livepeer React UI Kit
  type: UIKit
  url: https://github.com/livepeer/ui-kit
- group: docs
  title: ''
  type: ReferenceImplementation
  url: https://github.com/livepeer/go-livepeer
- group: other
  title: ''
  type: AIWorker
  url: https://github.com/livepeer/ai-worker
- group: other
  title: ''
  type: SmartContracts
  url: https://github.com/livepeer/protocol
- group: other
  title: ''
  type: NetworkExplorer
  url: https://explorer.livepeer.org
- group: auth
  title: ''
  type: TokenContractEthereum
  url: https://etherscan.io/token/0x58b6a8a3302369daec383334672404ee733ab239
- group: auth
  title: ''
  type: TokenContractArbitrum
  url: https://arbiscan.io/token/0x289ba1701c2f088cf0faf8b3705246331cb8a839
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/livepeer
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Livepeer
- group: design
  href: https://artifacts.apis.io/livepeer/rules/livepeer-studio-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/livepeer-studio-rules.yml
- group: design
  href: https://artifacts.apis.io/livepeer/vocabulary/livepeer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/livepeer-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/livepeer/json-ld/livepeer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/livepeer-context.jsonld
- group: design
  href: https://artifacts.apis.io/livepeer/json-structure/livepeer-platform-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/livepeer-platform-structure.json
coverage:
  checked: '2026-12-09'
  detail: Mintlify docs site renders HTML without exposing an OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.livepeer.org/
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-23'
description: Livepeer is a decentralized video infrastructure network. Independent orchestrators run GPU hardware to provide live and on-demand video transcoding services, paid for in ETH/LPT on the Livepeer protocol. Livepeer Studio is the managed gateway and developer platform sitting on top of the network, exposing a REST API at livepeer.studio/api for live streams, on- demand assets, multistream targets, transcoding jobs, sessions, playback, signing keys, AI generation (text-to-image, image-to-image, image-to-video, upscale, audio-to-text), and webhooks. Official SDKs are published for JavaScript/TypeScript, Python, Go, and Ruby, with React Player and React Broadcast components for client-side playback and ingest.
examples:
- key_count: 2
  name: Livepeer Ai Text To Image Example
  slug: livepeer-ai-text-to-image-example
- key_count: 2
  name: Livepeer Create Stream Example
  slug: livepeer-create-stream-example
- key_count: 2
  name: Livepeer Create Webhook Example
  slug: livepeer-create-webhook-example
- key_count: 2
  name: Livepeer Image To Video Example
  slug: livepeer-image-to-video-example
features:
- Decentralized GPU network for transcoding + AI inference
- LPT token live on Ethereum mainnet and Arbitrum One
- Probabilistic micropayment (PM) tickets for sub-cent settlement
- Livepeer Studio managed REST API with Bearer auth
- Live streaming via RTMP, SRT, and WHIP ingest
- Adaptive bitrate HLS + WebRTC playback
- Recording, clipping, and on-demand asset hosting
- Multistream simulcast to YouTube, Twitch, Facebook, etc.
- WebRTC rooms with optional RTMP egress
- Token-gated playback via signing keys, JWT, and webhook policies
- Webhooks for stream/asset/recording/task lifecycle
- AI pipelines (text-to-image, image-to-video, live video-to-video, LLM, etc.)
- Two AI gateways (community + Studio beta) interchangeable per request
- Official TypeScript, Python (Studio + AI + Gateway), and Go SDKs
- React UI Kit (Player, Broadcast) for client embedding
- go-livepeer reference node for operators
- NAAP plugin platform for the AI Compute Network
- Open governance via Livepeer Improvement Proposals (LIPs)
finops:
- has_sources: false
  method: generated
  name: Livepeer Finops
  primary_unit: ''
  service_category: API
  slug: livepeer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/livepeer.png
integrations:
- YouTube, Twitch, Facebook Live (multistream targets)
- IPFS / Filecoin (asset storage)
- Ethereum Mainnet (LPT, governance)
- Arbitrum One (PM tickets, AI fee settlement)
- The Graph (subgraph for Livepeer protocol)
- OBS, Streamlabs, Larix, Restream (ingest tooling)
- OpenAI-compatible LLM clients (via /llm endpoint)
- Daydream, Embody, Frameworks, Stream.place, Storyboard (ecosystem apps)
json_schemas:
- name: Livepeer AI — Image-to-Video
  property_count: 10
  slug: livepeer-ai-image-to-video
- name: Livepeer AI — Text-to-Image
  property_count: 11
  slug: livepeer-ai-text-to-image
- name: asset-patch-payload
  property_count: 4
  slug: livepeer-asset-patch-payload
- name: Livepeer Asset
  property_count: 18
  slug: livepeer-asset
- name: Body_genImageToImage
  property_count: 12
  slug: livepeer-body-gen-image-to-image-2
- name: Body_genImageToImage
  property_count: 12
  slug: livepeer-body-gen-image-to-image
- name: Body_genImageToVideo
  property_count: 10
  slug: livepeer-body-gen-image-to-video-2
- name: Body_genSegmentAnything2
  property_count: 9
  slug: livepeer-body-gen-segment-anything2-2
- name: clip-payload
  property_count: 5
  slug: livepeer-clip-payload
- name: get-room-user-response
  property_count: 5
  slug: livepeer-get-room-user-response
- name: HardwareInformation
  property_count: 3
  slug: livepeer-hardware-information
- name: HardwareStats
  property_count: 3
  slug: livepeer-hardware-stats
- name: HealthCheck
  property_count: 1
  slug: livepeer-health-check
- name: multistream-target-patch-payload
  property_count: 6
  slug: livepeer-multistream-target-patch-payload
- name: multistream-target
  property_count: 6
  slug: livepeer-multistream-target
- name: new-asset-from-url-payload
  property_count: 10
  slug: livepeer-new-asset-from-url-payload
- name: new-asset-payload
  property_count: 9
  slug: livepeer-new-asset-payload
- name: new-stream-payload
  property_count: 9
  slug: livepeer-new-stream-payload
- name: NodeStatus
  property_count: 2
  slug: livepeer-node-status
- name: Orchestrator
  property_count: 4
  slug: livepeer-orchestrator
- name: playback-info
  property_count: 2
  slug: livepeer-playback-info
- name: ProtocolParameters
  property_count: 4
  slug: livepeer-protocol-parameters
- name: realtime-viewership-metric
  property_count: 6
  slug: livepeer-realtime-viewership-metric
- name: room-egress-payload
  property_count: 1
  slug: livepeer-room-egress-payload
- name: room
  property_count: 5
  slug: livepeer-room
- name: room-user-payload
  property_count: 4
  slug: livepeer-room-user-payload
- name: room-user-response
  property_count: 3
  slug: livepeer-room-user-response
- name: room-user-update-payload
  property_count: 3
  slug: livepeer-room-user-update-payload
- name: session
  property_count: 25
  slug: livepeer-session
- name: signing-key
  property_count: 8
  slug: livepeer-signing-key
- name: stream-patch-payload
  property_count: 9
  slug: livepeer-stream-patch-payload
- name: Livepeer Stream
  property_count: 32
  slug: livepeer-stream
- name: target-add-payload
  property_count: 4
  slug: livepeer-target-add-payload
- name: Livepeer Task
  property_count: 12
  slug: livepeer-task
- name: TextToImageParams
  property_count: 11
  slug: livepeer-text-to-image-params-2
- name: TextToImageParams
  property_count: 11
  slug: livepeer-text-to-image-params
- name: TransactionResponse
  property_count: 2
  slug: livepeer-transaction-response
- name: transcode-payload
  property_count: 7
  slug: livepeer-transcode-payload
- name: usage-metric
  property_count: 5
  slug: livepeer-usage-metric
- name: viewership-metric
  property_count: 22
  slug: livepeer-viewership-metric
- name: webhook-log
  property_count: 8
  slug: livepeer-webhook-log
- name: Livepeer Webhook
  property_count: 10
  slug: livepeer-webhook
json_structures:
- name: Livepeer Platform Structure
  property_count: 0
  slug: livepeer-platform-structure
- name: Livepeer Stream Structure
  property_count: 0
  slug: livepeer-stream-structure
jsonld:
- class_count: 72
  name: Livepeer Context
  property_count: 0
  slug: livepeer-context
layout: provider
modified: '2026-08-08'
name: Livepeer
nav: Providers
network: true
overview: 'Livepeer publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Asset API, Metrics API, Multistream API, and 32 more. Tagged areas include Video, Streaming, Transcoding, Decentralized, and Web3.


  The Livepeer catalog on APIs.io includes 1 JSON-LD context and 4 Spectral governance rulesets.


  Livepeer''s developer surface includes API reference, getting-started guide, authentication, documentation, GitHub presence, status page, engineering blog, and 59 more developer resources.'
plans:
- name: Livepeer Plans Pricing
  plan_count: 1
  slug: livepeer-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: Livepeer Rate Limits
  slug: livepeer-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Livepeer — ai rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 4
  slug: livepeer-ai-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Livepeer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: livepeer-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Livepeer API Rules
  rule_count: 55
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 9
  slug: livepeer-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Livepeer — studio rules
  rule_count: 11
  severity_counts:
    error: 2
    hint: 0
    info: 3
    warn: 6
  slug: livepeer-studio-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.52
      facet: regulatory
      mean: 17.9
      score: 14.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.26
  coverage:
    artifact_dirs: 40
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 69.5
    developer_ergonomics: 58.7
    discoverability: 78.6
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 57.9
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/livepeer/livepeer-2026-06-20T184614.png
security:
- kind: authentication
  name: Livepeer Authentication
  slug: livepeer-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Livepeer Domain Security
  slug: livepeer-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: livepeer-staking
  slug: livepeer-staking
  url: https://artifacts.apis.io/livepeer/skills/livepeer-staking.md
slug: livepeer
tags:
- Video
- Streaming
- Transcoding
- Decentralized
- Web3
- Live Streaming
- AI Video
use_cases:
- User-generated live streaming platforms (creator economy)
- On-demand video platforms with low transcoding cost
- Web3 / NFT video drops with on-chain provenance
- Multistream restreaming to incumbent social platforms
- Real-time video AI transformation (Daydream / live video-to-video)
- AI avatars and embodied agents (Embody)
- Open streaming infrastructure (Stream.place, Frameworks)
- Generative video for marketing, advertising, and entertainment
- Realtime sports / security / manufacturing video intelligence
- LLM inference on decentralized GPU capacity
website: https://livepeer.org/
---
