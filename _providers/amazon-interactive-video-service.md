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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 4
  name: Amazon Interactive Video Service Agentic Access
  operation_count: 97
  slug: amazon-interactive-video-service-agentic-access
  summary_line: 97 operations · 60 acting · 4 human-in-the-loop
api_count: 29
apis:
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The BatchGetChannel API from Amazon Interactive Video Service — 1 operation(s) for batchgetchannel.
  name: Amazon Interactive Video Service BatchGetChannel API
  phrasing_intents:
  - id: BatchGetChannel
    intent: Get several channels at once
    question: Can I fetch the details of multiple channels in one request?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-batchgetchannel-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The BatchGetStreamKey API from Amazon Interactive Video Service — 1 operation(s) for batchgetstreamkey.
  name: Amazon Interactive Video Service BatchGetStreamKey API
  phrasing_intents:
  - id: BatchGetStreamKey
    intent: Get stream keys for several streams at once
    question: Can I fetch the stream keys for several channels in one call?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-batchgetstreamkey-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The BatchStartViewerSessionRevocation API from Amazon Interactive Video Service — 1 operation(s) for batchstartviewersessionrevocation.
  name: Amazon Interactive Video Service BatchStartViewerSessionRevocation API
  phrasing_intents:
  - id: BatchStartViewerSessionRevocation
    intent: Revoke viewer sessions in bulk
    question: How do I revoke several viewer sessions across channels at once?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-batchstartviewersessionrevocation-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The CreateChannel API from Amazon Interactive Video Service — 1 operation(s) for createchannel.
  name: Amazon Interactive Video Service CreateChannel API
  phrasing_intents:
  - id: CreateChannel
    intent: Create a live video channel with a stream key
    question: How do I start streaming live video with a stream key?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-createchannel-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The CreateRecordingConfiguration API from Amazon Interactive Video Service — 1 operation(s) for createrecordingconfiguration.
  name: Amazon Interactive Video Service CreateRecordingConfiguration API
  phrasing_intents:
  - id: CreateRecordingConfiguration
    intent: Create a recording configuration
    question: How do I start recording a channel's stream to S3?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-createrecordingconfiguration-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The CreateStreamKey API from Amazon Interactive Video Service — 1 operation(s) for createstreamkey.
  name: Amazon Interactive Video Service CreateStreamKey API
  phrasing_intents:
  - id: CreateStreamKey
    intent: Create a stream key for a channel
    question: How do I get a stream key so a broadcaster can start streaming to a channel?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-createstreamkey-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The DeleteChannel API from Amazon Interactive Video Service — 1 operation(s) for deletechannel.
  name: Amazon Interactive Video Service DeleteChannel API
  phrasing_intents:
  - id: DeleteChannel
    intent: Delete an IVS channel and its stream keys
    question: How do I delete an IVS channel and its stream keys?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-deletechannel-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The DeletePlaybackKeyPair API from Amazon Interactive Video Service — 1 operation(s) for deleteplaybackkeypair.
  name: Amazon Interactive Video Service DeletePlaybackKeyPair API
  phrasing_intents:
  - id: DeletePlaybackKeyPair
    intent: Delete a playback key pair
    question: How do I revoke a playback key pair so viewers can no longer use its tokens?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-deleteplaybackkeypair-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The DeleteRecordingConfiguration API from Amazon Interactive Video Service — 1 operation(s) for deleterecordingconfiguration.
  name: Amazon Interactive Video Service DeleteRecordingConfiguration API
  phrasing_intents:
  - id: DeleteRecordingConfiguration
    intent: Delete a recording configuration
    question: How do I delete a recording configuration I no longer use?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-deleterecordingconfiguration-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The DeleteStreamKey API from Amazon Interactive Video Service — 1 operation(s) for deletestreamkey.
  name: Amazon Interactive Video Service DeleteStreamKey API
  phrasing_intents:
  - id: DeleteStreamKey
    intent: Delete a stream key
    question: How do I stop a stream key from being used to stream?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-deletestreamkey-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The GetChannel API from Amazon Interactive Video Service — 1 operation(s) for getchannel.
  name: Amazon Interactive Video Service GetChannel API
  phrasing_intents:
  - id: GetChannel
    intent: Get an interactive video channel's configuration
    question: How do I fetch the configuration of an IVS channel by its ARN?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-getchannel-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The GetPlaybackKeyPair API from Amazon Interactive Video Service — 1 operation(s) for getplaybackkeypair.
  name: Amazon Interactive Video Service GetPlaybackKeyPair API
  phrasing_intents:
  - id: GetPlaybackKeyPair
    intent: Get a playback key pair
    question: How do I get the private key for a playback key pair?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-getplaybackkeypair-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The GetRecordingConfiguration API from Amazon Interactive Video Service — 1 operation(s) for getrecordingconfiguration.
  name: Amazon Interactive Video Service GetRecordingConfiguration API
  phrasing_intents:
  - id: GetRecordingConfiguration
    intent: Get a channel recording configuration
    question: How do I get the recording configuration for an IVS channel?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-getrecordingconfiguration-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The GetStream API from Amazon Interactive Video Service — 1 operation(s) for getstream.
  name: Amazon Interactive Video Service GetStream API
  phrasing_intents:
  - id: GetStream
    intent: Get a channel's live stream
    question: Is a channel currently live, and what is its stream URL?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-getstream-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The GetStreamKey API from Amazon Interactive Video Service — 1 operation(s) for getstreamkey.
  name: Amazon Interactive Video Service GetStreamKey API
  phrasing_intents:
  - id: GetStreamKey
    intent: Get a stream key for a channel
    question: How do I get the stream key for an IVS channel?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-getstreamkey-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The GetStreamSession API from Amazon Interactive Video Service — 1 operation(s) for getstreamsession.
  name: Amazon Interactive Video Service GetStreamSession API
  phrasing_intents:
  - id: GetStreamSession
    intent: Get metadata for a live stream session
    question: How do I get the playback URL and metadata for a live stream?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-getstreamsession-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The ImportPlaybackKeyPair API from Amazon Interactive Video Service — 1 operation(s) for importplaybackkeypair.
  name: Amazon Interactive Video Service ImportPlaybackKeyPair API
  phrasing_intents:
  - id: ImportPlaybackKeyPair
    intent: Import a playback key pair
    question: How do I import a public key so viewers can access private channels?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-importplaybackkeypair-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The ListChannels API from Amazon Interactive Video Service — 1 operation(s) for listchannels.
  name: Amazon Interactive Video Service ListChannels API
  phrasing_intents:
  - id: ListChannels
    intent: List channels in my account
    question: Which channels do I have in my account?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-listchannels-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The ListPlaybackKeyPairs API from Amazon Interactive Video Service — 1 operation(s) for listplaybackkeypairs.
  name: Amazon Interactive Video Service ListPlaybackKeyPairs API
  phrasing_intents:
  - id: ListPlaybackKeyPairs
    intent: List playback key pairs
    question: Which playback key pairs have I set up for private channels?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-listplaybackkeypairs-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The ListRecordingConfigurations API from Amazon Interactive Video Service — 1 operation(s) for listrecordingconfigurations.
  name: Amazon Interactive Video Service ListRecordingConfigurations API
  phrasing_intents:
  - id: ListRecordingConfigurations
    intent: List recording configurations
    question: Which recording configurations are set up in my account?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-listrecordingconfigurations-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The ListStreamKeys API from Amazon Interactive Video Service — 1 operation(s) for liststreamkeys.
  name: Amazon Interactive Video Service ListStreamKeys API
  phrasing_intents:
  - id: ListStreamKeys
    intent: List stream keys for a channel
    question: Which stream keys are set up for my channel?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-liststreamkeys-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The ListStreams API from Amazon Interactive Video Service — 1 operation(s) for liststreams.
  name: Amazon Interactive Video Service ListStreams API
  phrasing_intents:
  - id: ListStreams
    intent: List live streams in my account
    question: Which live streams are running in my account?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-liststreams-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The ListStreamSessions API from Amazon Interactive Video Service — 1 operation(s) for liststreamsessions.
  name: Amazon Interactive Video Service ListStreamSessions API
  phrasing_intents:
  - id: ListStreamSessions
    intent: List a channel's stream sessions
    question: What stream sessions have run on a channel in my account?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-liststreamsessions-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The PutMetadata API from Amazon Interactive Video Service — 1 operation(s) for putmetadata.
  name: Amazon Interactive Video Service PutMetadata API
  phrasing_intents:
  - id: PutMetadata
    intent: Insert metadata into a live stream
    question: How do I send metadata into the active stream of an IVS channel?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-putmetadata-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The StartViewerSessionRevocation API from Amazon Interactive Video Service — 1 operation(s) for startviewersessionrevocation.
  name: Amazon Interactive Video Service StartViewerSessionRevocation API
  phrasing_intents:
  - id: StartViewerSessionRevocation
    intent: Revoke a viewer's session on a channel
    question: How do I revoke a viewer's session on a channel?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-startviewersessionrevocation-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The StopStream API from Amazon Interactive Video Service — 1 operation(s) for stopstream.
  name: Amazon Interactive Video Service StopStream API
  phrasing_intents:
  - id: StopStream
    intent: Stop an RTMPS stream
    question: How do I disconnect the incoming RTMPS stream for a channel?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-stopstream-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon Interactive Video Service — 2 operation(s) for tags.
  name: Amazon Interactive Video Service Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a resource
    question: Which tags are attached to an IVS channel or stream key?
  - id: TagResource
    intent: Add or update tags on a resource
    question: How do I tag an IVS channel with a department and owner?
  - id: UntagResource
    intent: Remove tags from a resource
    question: How do I remove a tag key from an IVS resource?
  phrasing_ops: 3
  slug: amazon-interactive-video-service-tags-api
- baseURL: https://ivs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The UpdateChannel API from Amazon Interactive Video Service — 1 operation(s) for updatechannel.
  name: Amazon Interactive Video Service UpdateChannel API
  phrasing_intents:
  - id: UpdateChannel
    intent: Update a channel's configuration
    question: Can I change a channel's latency mode or type after it's created?
  phrasing_ops: 1
  slug: amazon-interactive-video-service-updatechannel-api
- baseURL: https://ivsrealtime.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Interactive Video Service Operations API from Amazon Interactive Video Service — 67 operation(s) for interactive video service operations.
  name: Amazon Interactive Video Service Interactive Video Service Operations API
  phrasing_intents:
  - id: CreateAdConfiguration
    intent: Create a server-side ad insertion configuration
    question: How do I set up server-side ad insertion for my channel?
  - id: CreateFailoverSlateConfiguration
    intent: Create a failover slate configuration
    question: How do I show a slate when live stream ingest drops?
  - id: CreatePlaybackRestrictionPolicy
    intent: Create a playback restriction policy
    question: How do I block playback of a channel from certain countries?
  - id: DeleteAdConfiguration
    intent: Delete an ad configuration
    question: How do I remove an ad configuration I no longer use?
  - id: DeleteFailoverSlateConfiguration
    intent: Delete a failover slate configuration
    question: How do I delete a failover slate config?
  - id: DeletePlaybackRestrictionPolicy
    intent: Delete a playback restriction policy
    question: How do I delete a playback restriction policy?
  - id: GetAdConfiguration
    intent: Get an ad configuration
    question: What playback configurations does a given ad config use?
  - id: GetFailoverSlateConfiguration
    intent: Get a failover slate configuration
    question: What activation and display settings does a failover slate config have?
  phrasing_ops: 67
  slug: amazon-interactive-video-service-operations-api
artifact_total: 483
collections:
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel API
  slug: postman-amazon-interactive-video-service-batchgetchannel-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel BatchGetStreamKey API
  slug: postman-amazon-interactive-video-service-batchgetstreamkey-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel BatchStartViewerSessionRevocation API
  slug: postman-amazon-interactive-video-service-batchstartviewersessionrevocation-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel CreateChannel API
  slug: postman-amazon-interactive-video-service-createchannel-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel CreateRecordingConfiguration API
  slug: postman-amazon-interactive-video-service-createrecordingconfiguration-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel CreateStreamKey API
  slug: postman-amazon-interactive-video-service-createstreamkey-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel DeleteChannel API
  slug: postman-amazon-interactive-video-service-deletechannel-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel DeletePlaybackKeyPair API
  slug: postman-amazon-interactive-video-service-deleteplaybackkeypair-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel DeleteRecordingConfiguration API
  slug: postman-amazon-interactive-video-service-deleterecordingconfiguration-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel DeleteStreamKey API
  slug: postman-amazon-interactive-video-service-deletestreamkey-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel GetChannel API
  slug: postman-amazon-interactive-video-service-getchannel-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel GetPlaybackKeyPair API
  slug: postman-amazon-interactive-video-service-getplaybackkeypair-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel GetRecordingConfiguration API
  slug: postman-amazon-interactive-video-service-getrecordingconfiguration-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel GetStream API
  slug: postman-amazon-interactive-video-service-getstream-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel GetStreamKey API
  slug: postman-amazon-interactive-video-service-getstreamkey-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel GetStreamSession API
  slug: postman-amazon-interactive-video-service-getstreamsession-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel ImportPlaybackKeyPair API
  slug: postman-amazon-interactive-video-service-importplaybackkeypair-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel ListChannels API
  slug: postman-amazon-interactive-video-service-listchannels-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel ListPlaybackKeyPairs API
  slug: postman-amazon-interactive-video-service-listplaybackkeypairs-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel ListRecordingConfigurations API
  slug: postman-amazon-interactive-video-service-listrecordingconfigurations-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel ListStreamKeys API
  slug: postman-amazon-interactive-video-service-liststreamkeys-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel ListStreams API
  slug: postman-amazon-interactive-video-service-liststreams-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel ListStreamSessions API
  slug: postman-amazon-interactive-video-service-liststreamsessions-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel PutMetadata API
  slug: postman-amazon-interactive-video-service-putmetadata-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel StartViewerSessionRevocation API
  slug: postman-amazon-interactive-video-service-startviewersessionrevocation-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel StopStream API
  slug: postman-amazon-interactive-video-service-stopstream-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel Tags API
  slug: postman-amazon-interactive-video-service-tags-api
- collection_type: postman
  name: Amazon Interactive Video Service BatchGetChannel UpdateChannel API
  slug: postman-amazon-interactive-video-service-updatechannel-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel API
  slug: open-amazon-interactive-video-service-batchgetchannel-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel BatchGetStreamKey API
  slug: open-amazon-interactive-video-service-batchgetstreamkey-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel BatchStartViewerSessionRevocation API
  slug: open-amazon-interactive-video-service-batchstartviewersessionrevocation-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel CreateChannel API
  slug: open-amazon-interactive-video-service-createchannel-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel CreateRecordingConfiguration API
  slug: open-amazon-interactive-video-service-createrecordingconfiguration-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel CreateStreamKey API
  slug: open-amazon-interactive-video-service-createstreamkey-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel DeleteChannel API
  slug: open-amazon-interactive-video-service-deletechannel-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel DeletePlaybackKeyPair API
  slug: open-amazon-interactive-video-service-deleteplaybackkeypair-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel DeleteRecordingConfiguration API
  slug: open-amazon-interactive-video-service-deleterecordingconfiguration-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel DeleteStreamKey API
  slug: open-amazon-interactive-video-service-deletestreamkey-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel GetChannel API
  slug: open-amazon-interactive-video-service-getchannel-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel GetPlaybackKeyPair API
  slug: open-amazon-interactive-video-service-getplaybackkeypair-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel GetRecordingConfiguration API
  slug: open-amazon-interactive-video-service-getrecordingconfiguration-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel GetStream API
  slug: open-amazon-interactive-video-service-getstream-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel GetStreamKey API
  slug: open-amazon-interactive-video-service-getstreamkey-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel GetStreamSession API
  slug: open-amazon-interactive-video-service-getstreamsession-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel ImportPlaybackKeyPair API
  slug: open-amazon-interactive-video-service-importplaybackkeypair-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel ListChannels API
  slug: open-amazon-interactive-video-service-listchannels-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel ListPlaybackKeyPairs API
  slug: open-amazon-interactive-video-service-listplaybackkeypairs-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel ListRecordingConfigurations API
  slug: open-amazon-interactive-video-service-listrecordingconfigurations-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel ListStreamKeys API
  slug: open-amazon-interactive-video-service-liststreamkeys-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel ListStreams API
  slug: open-amazon-interactive-video-service-liststreams-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel ListStreamSessions API
  slug: open-amazon-interactive-video-service-liststreamsessions-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel PutMetadata API
  slug: open-amazon-interactive-video-service-putmetadata-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel StartViewerSessionRevocation API
  slug: open-amazon-interactive-video-service-startviewersessionrevocation-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel StopStream API
  slug: open-amazon-interactive-video-service-stopstream-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel Tags API
  slug: open-amazon-interactive-video-service-tags-api
- collection_type: open
  name: Amazon Interactive Video Service BatchGetChannel UpdateChannel API
  slug: open-amazon-interactive-video-service-updatechannel-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-interactive-video-service/rules/amazon-interactive-video-service-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-interactive-video-service-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-interactive-video-service/rules/amazon-interactive-video-service-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-interactive-video-service-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-interactive-video-service/rules/amazon-interactive-video-service-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-interactive-video-service-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-interactive-video-service/vocabulary/amazon-interactive-video-service-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-interactive-video-service-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-interactive-video-service/data-model/amazon-interactive-video-service-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-interactive-video-service-data-model.yml
- group: operate
  href: https://artifacts.apis.io/amazon-interactive-video-service/changelog/amazon-interactive-video-service-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-interactive-video-service-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-interactive-video-service/conventions/amazon-interactive-video-service-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-interactive-video-service-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-interactive-video-service/conventions/amazon-interactive-video-service-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-interactive-video-service-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-interactive-video-service/errors/amazon-interactive-video-service-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-interactive-video-service-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-interactive-video-service/conformance/amazon-interactive-video-service-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-interactive-video-service-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-interactive-video-service/llms/amazon-interactive-video-service-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-interactive-video-service-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-interactive-video-service/well-known/amazon-interactive-video-service-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-interactive-video-service-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-interactive-video-service/well-known/amazon-interactive-video-service-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-interactive-video-service-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-interactive-video-service/hosts/amazon-interactive-video-service-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-interactive-video-service-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-interactive-video-service/vendors/amazon-interactive-video-service-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-interactive-video-service-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-interactive-video-service/packages/amazon-interactive-video-service-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-interactive-video-service-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-interactive-video-service/packages/amazon-interactive-video-service-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-interactive-video-service-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-interactive-video-service/plans/amazon-interactive-video-service-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-interactive-video-service-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-interactive-video-service/rate-limits/amazon-interactive-video-service-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-interactive-video-service-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-interactive-video-service/finops/amazon-interactive-video-service-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-interactive-video-service-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-interactive-video-service/capabilities/amazon-interactive-video-service-capability-edges.yml
  title: Amazon Interactive Video Service Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-interactive-video-service-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-interactive-video-service/overview
- group: agent
  href: https://artifacts.apis.io/amazon-interactive-video-service/agentic-access/amazon-interactive-video-service-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-interactive-video-service-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-interactive-video-service/security/amazon-interactive-video-service-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-interactive-video-service-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-interactive-video-service/security/amazon-interactive-video-service-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-interactive-video-service-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-interactive-video-service/security/amazon-interactive-video-service-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-interactive-video-service-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-interactive-video-service/authentication/amazon-interactive-video-service-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-interactive-video-service-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/ivs/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/ivs/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/ivs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/media/tag/amazon-interactive-video-service/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/ivs/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-interactive-video-service/rules/amazon-interactive-video-service-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-interactive-video-service-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-interactive-video-service/vocabulary/amazon-interactive-video-service-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-interactive-video-service-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-interactive-video-service/json-ld/amazon-interactive-video-service-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-interactive-video-service-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace/
- group: commercial
  href: https://artifacts.apis.io/amazon-interactive-video-service/terms/amazon-interactive-video-service-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-interactive-video-service-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-interactive-video-service/privacy/amazon-interactive-video-service-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-interactive-video-service-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-interactive-video-service/compliance/amazon-interactive-video-service-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-interactive-video-service-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-interactive-video-service/eligibility/amazon-interactive-video-service-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-interactive-video-service-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-interactive-video-service/ai-preferences/amazon-interactive-video-service-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-interactive-video-service-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-interactive-video-service/data-license/amazon-interactive-video-service-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-interactive-video-service-data-license.yml
created: '2026-03-16'
description: Amazon Interactive Video Service (Amazon IVS) is a managed live streaming solution designed to provide interactive video experiences. It handles the operational complexity of live streaming so you can focus on building engaging applications.
examples:
- key_count: 4
  name: Ivs Audio Configuration Example
  slug: ivs-audio-configuration-example
- key_count: 3
  name: Ivs Batch Error Example
  slug: ivs-batch-error-example
- key_count: 0
  name: Ivs Batch Errors Example
  slug: ivs-batch-errors-example
- key_count: 1
  name: Ivs Batch Get Channel Request Example
  slug: ivs-batch-get-channel-request-example
- key_count: 2
  name: Ivs Batch Get Channel Response Example
  slug: ivs-batch-get-channel-response-example
- key_count: 1
  name: Ivs Batch Get Stream Key Request Example
  slug: ivs-batch-get-stream-key-request-example
- key_count: 2
  name: Ivs Batch Get Stream Key Response Example
  slug: ivs-batch-get-stream-key-response-example
- key_count: 4
  name: Ivs Batch Start Viewer Session Revocation Error Example
  slug: ivs-batch-start-viewer-session-revocation-error-example
- key_count: 0
  name: Ivs Batch Start Viewer Session Revocation Errors Example
  slug: ivs-batch-start-viewer-session-revocation-errors-example
- key_count: 1
  name: Ivs Batch Start Viewer Session Revocation Request Example
  slug: ivs-batch-start-viewer-session-revocation-request-example
- key_count: 1
  name: Ivs Batch Start Viewer Session Revocation Response Example
  slug: ivs-batch-start-viewer-session-revocation-response-example
- key_count: 3
  name: Ivs Batch Start Viewer Session Revocation Viewer Session Example
  slug: ivs-batch-start-viewer-session-revocation-viewer-session-example
- key_count: 0
  name: Ivs Batch Start Viewer Session Revocation Viewer Session List Example
  slug: ivs-batch-start-viewer-session-revocation-viewer-session-list-example
- key_count: 0
  name: Ivs Channel Arn List Example
  slug: ivs-channel-arn-list-example
- key_count: 11
  name: Ivs Channel Example
  slug: ivs-channel-example
- key_count: 0
  name: Ivs Channel List Example
  slug: ivs-channel-list-example
- key_count: 9
  name: Ivs Channel Summary Example
  slug: ivs-channel-summary-example
- key_count: 0
  name: Ivs Channels Example
  slug: ivs-channels-example
- key_count: 8
  name: Ivs Create Channel Request Example
  slug: ivs-create-channel-request-example
- key_count: 2
  name: Ivs Create Channel Response Example
  slug: ivs-create-channel-response-example
- key_count: 6
  name: Ivs Create Recording Configuration Request Example
  slug: ivs-create-recording-configuration-request-example
- key_count: 1
  name: Ivs Create Recording Configuration Response Example
  slug: ivs-create-recording-configuration-response-example
- key_count: 2
  name: Ivs Create Stream Key Request Example
  slug: ivs-create-stream-key-request-example
- key_count: 1
  name: Ivs Create Stream Key Response Example
  slug: ivs-create-stream-key-response-example
- key_count: 1
  name: Ivs Delete Channel Request Example
  slug: ivs-delete-channel-request-example
- key_count: 1
  name: Ivs Delete Playback Key Pair Request Example
  slug: ivs-delete-playback-key-pair-request-example
- key_count: 0
  name: Ivs Delete Playback Key Pair Response Example
  slug: ivs-delete-playback-key-pair-response-example
- key_count: 1
  name: Ivs Delete Recording Configuration Request Example
  slug: ivs-delete-recording-configuration-request-example
- key_count: 1
  name: Ivs Delete Stream Key Request Example
  slug: ivs-delete-stream-key-request-example
- key_count: 1
  name: Ivs Destination Configuration Example
  slug: ivs-destination-configuration-example
- key_count: 1
  name: Ivs Get Channel Request Example
  slug: ivs-get-channel-request-example
- key_count: 1
  name: Ivs Get Channel Response Example
  slug: ivs-get-channel-response-example
- key_count: 1
  name: Ivs Get Playback Key Pair Request Example
  slug: ivs-get-playback-key-pair-request-example
- key_count: 1
  name: Ivs Get Playback Key Pair Response Example
  slug: ivs-get-playback-key-pair-response-example
- key_count: 1
  name: Ivs Get Recording Configuration Request Example
  slug: ivs-get-recording-configuration-request-example
- key_count: 1
  name: Ivs Get Recording Configuration Response Example
  slug: ivs-get-recording-configuration-response-example
- key_count: 1
  name: Ivs Get Stream Key Request Example
  slug: ivs-get-stream-key-request-example
- key_count: 1
  name: Ivs Get Stream Key Response Example
  slug: ivs-get-stream-key-response-example
- key_count: 1
  name: Ivs Get Stream Request Example
  slug: ivs-get-stream-request-example
- key_count: 1
  name: Ivs Get Stream Response Example
  slug: ivs-get-stream-response-example
- key_count: 2
  name: Ivs Get Stream Session Request Example
  slug: ivs-get-stream-session-request-example
- key_count: 1
  name: Ivs Get Stream Session Response Example
  slug: ivs-get-stream-session-response-example
- key_count: 3
  name: Ivs Import Playback Key Pair Request Example
  slug: ivs-import-playback-key-pair-request-example
- key_count: 1
  name: Ivs Import Playback Key Pair Response Example
  slug: ivs-import-playback-key-pair-response-example
- key_count: 2
  name: Ivs Ingest Configuration Example
  slug: ivs-ingest-configuration-example
- key_count: 4
  name: Ivs List Channels Request Example
  slug: ivs-list-channels-request-example
- key_count: 2
  name: Ivs List Channels Response Example
  slug: ivs-list-channels-response-example
- key_count: 2
  name: Ivs List Playback Key Pairs Request Example
  slug: ivs-list-playback-key-pairs-request-example
- key_count: 2
  name: Ivs List Playback Key Pairs Response Example
  slug: ivs-list-playback-key-pairs-response-example
- key_count: 2
  name: Ivs List Recording Configurations Request Example
  slug: ivs-list-recording-configurations-request-example
- key_count: 2
  name: Ivs List Recording Configurations Response Example
  slug: ivs-list-recording-configurations-response-example
- key_count: 3
  name: Ivs List Stream Keys Request Example
  slug: ivs-list-stream-keys-request-example
- key_count: 2
  name: Ivs List Stream Keys Response Example
  slug: ivs-list-stream-keys-response-example
- key_count: 3
  name: Ivs List Stream Sessions Request Example
  slug: ivs-list-stream-sessions-request-example
- key_count: 2
  name: Ivs List Stream Sessions Response Example
  slug: ivs-list-stream-sessions-response-example
- key_count: 3
  name: Ivs List Streams Request Example
  slug: ivs-list-streams-request-example
- key_count: 2
  name: Ivs List Streams Response Example
  slug: ivs-list-streams-response-example
- key_count: 0
  name: Ivs List Tags For Resource Request Example
  slug: ivs-list-tags-for-resource-request-example
- key_count: 1
  name: Ivs List Tags For Resource Response Example
  slug: ivs-list-tags-for-resource-response-example
- key_count: 4
  name: Ivs Playback Key Pair Example
  slug: ivs-playback-key-pair-example
- key_count: 0
  name: Ivs Playback Key Pair List Example
  slug: ivs-playback-key-pair-list-example
- key_count: 3
  name: Ivs Playback Key Pair Summary Example
  slug: ivs-playback-key-pair-summary-example
- key_count: 2
  name: Ivs Put Metadata Request Example
  slug: ivs-put-metadata-request-example
- key_count: 8
  name: Ivs Recording Configuration Example
  slug: ivs-recording-configuration-example
- key_count: 0
  name: Ivs Recording Configuration List Example
  slug: ivs-recording-configuration-list-example
- key_count: 5
  name: Ivs Recording Configuration Summary Example
  slug: ivs-recording-configuration-summary-example
- key_count: 2
  name: Ivs Rendition Configuration Example
  slug: ivs-rendition-configuration-example
- key_count: 0
  name: Ivs Rendition Configuration Rendition List Example
  slug: ivs-rendition-configuration-rendition-list-example
- key_count: 1
  name: Ivs S3 Destination Configuration Example
  slug: ivs-s3-destination-configuration-example
- key_count: 3
  name: Ivs Start Viewer Session Revocation Request Example
  slug: ivs-start-viewer-session-revocation-request-example
- key_count: 0
  name: Ivs Start Viewer Session Revocation Response Example
  slug: ivs-start-viewer-session-revocation-response-example
- key_count: 1
  name: Ivs Stop Stream Request Example
  slug: ivs-stop-stream-request-example
- key_count: 0
  name: Ivs Stop Stream Response Example
  slug: ivs-stop-stream-response-example
- key_count: 3
  name: Ivs Stream Event Example
  slug: ivs-stream-event-example
- key_count: 0
  name: Ivs Stream Events Example
  slug: ivs-stream-events-example
- key_count: 7
  name: Ivs Stream Example
  slug: ivs-stream-example
- key_count: 1
  name: Ivs Stream Filters Example
  slug: ivs-stream-filters-example
- key_count: 0
  name: Ivs Stream Key Arn List Example
  slug: ivs-stream-key-arn-list-example
- key_count: 4
  name: Ivs Stream Key Example
  slug: ivs-stream-key-example
- key_count: 0
  name: Ivs Stream Key List Example
  slug: ivs-stream-key-list-example
- key_count: 3
  name: Ivs Stream Key Summary Example
  slug: ivs-stream-key-summary-example
- key_count: 0
  name: Ivs Stream Keys Example
  slug: ivs-stream-keys-example
- key_count: 0
  name: Ivs Stream List Example
  slug: ivs-stream-list-example
- key_count: 7
  name: Ivs Stream Session Example
  slug: ivs-stream-session-example
- key_count: 0
  name: Ivs Stream Session List Example
  slug: ivs-stream-session-list-example
- key_count: 4
  name: Ivs Stream Session Summary Example
  slug: ivs-stream-session-summary-example
- key_count: 6
  name: Ivs Stream Summary Example
  slug: ivs-stream-summary-example
- key_count: 0
  name: Ivs Tag Key List Example
  slug: ivs-tag-key-list-example
- key_count: 1
  name: Ivs Tag Resource Request Example
  slug: ivs-tag-resource-request-example
- key_count: 0
  name: Ivs Tag Resource Response Example
  slug: ivs-tag-resource-response-example
- key_count: 0
  name: Ivs Tags Example
  slug: ivs-tags-example
- key_count: 4
  name: Ivs Thumbnail Configuration Example
  slug: ivs-thumbnail-configuration-example
- key_count: 0
  name: Ivs Thumbnail Configuration Storage List Example
  slug: ivs-thumbnail-configuration-storage-list-example
- key_count: 0
  name: Ivs Untag Resource Request Example
  slug: ivs-untag-resource-request-example
- key_count: 0
  name: Ivs Untag Resource Response Example
  slug: ivs-untag-resource-response-example
- key_count: 8
  name: Ivs Update Channel Request Example
  slug: ivs-update-channel-request-example
- key_count: 1
  name: Ivs Update Channel Response Example
  slug: ivs-update-channel-response-example
- key_count: 8
  name: Ivs Video Configuration Example
  slug: ivs-video-configuration-example
features:
- description: Deliver live video with sub-second latency for real-time interactivity.
  name: Low Latency Streaming
- description: AWS handles all the infrastructure complexity of live streaming at scale.
  name: Managed Infrastructure
- description: Automatically record live streams to S3 and generate playback URLs.
  name: Recording and Playback
- description: Built-in chat messaging for interactive viewer experiences.
  name: Chat Integration
finops:
- has_sources: true
  method: derived
  name: Amazon Interactive Video Service Finops
  primary_unit: hour
  service_category: ''
  slug: amazon-interactive-video-service-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-interactive-video-service.png
integrations:
- description: Stores live stream recordings automatically for on-demand playback.
  name: Amazon S3
- description: Distributes live streams globally with low latency.
  name: Amazon CloudFront
- description: Triggers automation based on stream state changes and events.
  name: AWS Lambda
json_schemas:
- name: BatchGetChannelRequest
  property_count: 1
  slug: amazon-interactive-video-service-batch-get-channel-request
- name: BatchGetChannelResponse
  property_count: 9
  slug: amazon-interactive-video-service-batch-get-channel-response
- name: BatchGetStreamKeyRequest
  property_count: 1
  slug: amazon-interactive-video-service-batch-get-stream-key-request
- name: BatchGetStreamKeyResponse
  property_count: 9
  slug: amazon-interactive-video-service-batch-get-stream-key-response
- name: BatchStartViewerSessionRevocationRequest
  property_count: 1
  slug: amazon-interactive-video-service-batch-start-viewer-session-revocation-request
- name: BatchStartViewerSessionRevocationResponse
  property_count: 8
  slug: amazon-interactive-video-service-batch-start-viewer-session-revocation-response
- name: CreateChannelRequest
  property_count: 13
  slug: amazon-interactive-video-service-create-channel-request
- name: CreateChannelResponse
  property_count: 2
  slug: amazon-interactive-video-service-create-channel-response
- name: CreateIngestConfigurationRequest
  property_count: 8
  slug: amazon-interactive-video-service-create-ingest-configuration-request
- name: CreateRecordingConfigurationRequest
  property_count: 6
  slug: amazon-interactive-video-service-create-recording-configuration-request
- name: CreateRecordingConfigurationResponse
  property_count: 1
  slug: amazon-interactive-video-service-create-recording-configuration-response
- name: CreateStreamKeyRequest
  property_count: 2
  slug: amazon-interactive-video-service-create-stream-key-request
- name: CreateStreamKeyResponse
  property_count: 1
  slug: amazon-interactive-video-service-create-stream-key-response
- name: DeleteChannelRequest
  property_count: 1
  slug: amazon-interactive-video-service-delete-channel-request
- name: DeletePlaybackKeyPairRequest
  property_count: 1
  slug: amazon-interactive-video-service-delete-playback-key-pair-request
- name: DeletePlaybackKeyPairResponse
  property_count: 0
  slug: amazon-interactive-video-service-delete-playback-key-pair-response
- name: DeleteRecordingConfigurationRequest
  property_count: 1
  slug: amazon-interactive-video-service-delete-recording-configuration-request
- name: DeleteStreamKeyRequest
  property_count: 1
  slug: amazon-interactive-video-service-delete-stream-key-request
- name: GetChannelRequest
  property_count: 1
  slug: amazon-interactive-video-service-get-channel-request
- name: GetChannelResponse
  property_count: 1
  slug: amazon-interactive-video-service-get-channel-response
- name: GetPlaybackKeyPairRequest
  property_count: 1
  slug: amazon-interactive-video-service-get-playback-key-pair-request
- name: GetPlaybackKeyPairResponse
  property_count: 1
  slug: amazon-interactive-video-service-get-playback-key-pair-response
- name: GetRecordingConfigurationRequest
  property_count: 1
  slug: amazon-interactive-video-service-get-recording-configuration-request
- name: GetRecordingConfigurationResponse
  property_count: 1
  slug: amazon-interactive-video-service-get-recording-configuration-response
- name: GetRoomResponse
  property_count: 10
  slug: amazon-interactive-video-service-get-room-response
- name: GetStreamKeyRequest
  property_count: 1
  slug: amazon-interactive-video-service-get-stream-key-request
- name: GetStreamKeyResponse
  property_count: 1
  slug: amazon-interactive-video-service-get-stream-key-response
- name: GetStreamRequest
  property_count: 1
  slug: amazon-interactive-video-service-get-stream-request
- name: GetStreamResponse
  property_count: 1
  slug: amazon-interactive-video-service-get-stream-response
- name: GetStreamSessionRequest
  property_count: 2
  slug: amazon-interactive-video-service-get-stream-session-request
- name: GetStreamSessionResponse
  property_count: 1
  slug: amazon-interactive-video-service-get-stream-session-response
- name: ImportPlaybackKeyPairRequest
  property_count: 3
  slug: amazon-interactive-video-service-import-playback-key-pair-request
- name: ImportPlaybackKeyPairResponse
  property_count: 1
  slug: amazon-interactive-video-service-import-playback-key-pair-response
- name: ListChannelsRequest
  property_count: 7
  slug: amazon-interactive-video-service-list-channels-request
- name: ListChannelsResponse
  property_count: 2
  slug: amazon-interactive-video-service-list-channels-response
- name: ListParticipantsRequest
  property_count: 8
  slug: amazon-interactive-video-service-list-participants-request
- name: ListPlaybackKeyPairsRequest
  property_count: 2
  slug: amazon-interactive-video-service-list-playback-key-pairs-request
- name: ListPlaybackKeyPairsResponse
  property_count: 2
  slug: amazon-interactive-video-service-list-playback-key-pairs-response
- name: ListRecordingConfigurationsRequest
  property_count: 2
  slug: amazon-interactive-video-service-list-recording-configurations-request
- name: ListRecordingConfigurationsResponse
  property_count: 2
  slug: amazon-interactive-video-service-list-recording-configurations-response
- name: ListStreamKeysRequest
  property_count: 3
  slug: amazon-interactive-video-service-list-stream-keys-request
- name: ListStreamKeysResponse
  property_count: 2
  slug: amazon-interactive-video-service-list-stream-keys-response
- name: ListStreamSessionsRequest
  property_count: 3
  slug: amazon-interactive-video-service-list-stream-sessions-request
- name: ListStreamSessionsResponse
  property_count: 2
  slug: amazon-interactive-video-service-list-stream-sessions-response
- name: ListStreamsRequest
  property_count: 3
  slug: amazon-interactive-video-service-list-streams-request
- name: ListStreamsResponse
  property_count: 2
  slug: amazon-interactive-video-service-list-streams-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-interactive-video-service-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-interactive-video-service-list-tags-for-resource-response
- name: PutMetadataRequest
  property_count: 2
  slug: amazon-interactive-video-service-put-metadata-request
- name: StartViewerSessionRevocationRequest
  property_count: 3
  slug: amazon-interactive-video-service-start-viewer-session-revocation-request
- name: StartViewerSessionRevocationResponse
  property_count: 0
  slug: amazon-interactive-video-service-start-viewer-session-revocation-response
- name: StopStreamRequest
  property_count: 1
  slug: amazon-interactive-video-service-stop-stream-request
- name: StopStreamResponse
  property_count: 0
  slug: amazon-interactive-video-service-stop-stream-response
- name: TagResourceRequest
  property_count: 2
  slug: amazon-interactive-video-service-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-interactive-video-service-tag-resource-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-interactive-video-service-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-interactive-video-service-untag-resource-response
- name: UpdateChannelRequest
  property_count: 13
  slug: amazon-interactive-video-service-update-channel-request
- name: UpdateChannelResponse
  property_count: 1
  slug: amazon-interactive-video-service-update-channel-response
- name: UpdateRoomResponse
  property_count: 10
  slug: amazon-interactive-video-service-update-room-response
- name: AudioConfiguration
  property_count: 4
  slug: ivs-audio-configuration
- name: BatchError
  property_count: 3
  slug: ivs-batch-error
- name: BatchErrors
  property_count: 0
  slug: ivs-batch-errors
- name: BatchGetChannelRequest
  property_count: 1
  slug: ivs-batch-get-channel-request
- name: BatchGetChannelResponse
  property_count: 2
  slug: ivs-batch-get-channel-response
- name: BatchGetStreamKeyRequest
  property_count: 1
  slug: ivs-batch-get-stream-key-request
- name: BatchGetStreamKeyResponse
  property_count: 2
  slug: ivs-batch-get-stream-key-response
- name: BatchStartViewerSessionRevocationError
  property_count: 4
  slug: ivs-batch-start-viewer-session-revocation-error
- name: BatchStartViewerSessionRevocationErrors
  property_count: 0
  slug: ivs-batch-start-viewer-session-revocation-errors
- name: BatchStartViewerSessionRevocationRequest
  property_count: 1
  slug: ivs-batch-start-viewer-session-revocation-request
- name: BatchStartViewerSessionRevocationResponse
  property_count: 1
  slug: ivs-batch-start-viewer-session-revocation-response
- name: BatchStartViewerSessionRevocationViewerSessionList
  property_count: 0
  slug: ivs-batch-start-viewer-session-revocation-viewer-session-list
- name: BatchStartViewerSessionRevocationViewerSession
  property_count: 3
  slug: ivs-batch-start-viewer-session-revocation-viewer-session
- name: ChannelArnList
  property_count: 0
  slug: ivs-channel-arn-list
- name: ChannelLatencyMode
  property_count: 0
  slug: ivs-channel-latency-mode
- name: ChannelList
  property_count: 0
  slug: ivs-channel-list
- name: Channel
  property_count: 11
  slug: ivs-channel
- name: ChannelSummary
  property_count: 9
  slug: ivs-channel-summary
- name: ChannelType
  property_count: 0
  slug: ivs-channel-type
- name: Channels
  property_count: 0
  slug: ivs-channels
- name: CreateChannelRequest
  property_count: 8
  slug: ivs-create-channel-request
- name: CreateChannelResponse
  property_count: 2
  slug: ivs-create-channel-response
- name: CreateRecordingConfigurationRequest
  property_count: 6
  slug: ivs-create-recording-configuration-request
- name: CreateRecordingConfigurationResponse
  property_count: 1
  slug: ivs-create-recording-configuration-response
- name: CreateStreamKeyRequest
  property_count: 2
  slug: ivs-create-stream-key-request
- name: CreateStreamKeyResponse
  property_count: 1
  slug: ivs-create-stream-key-response
- name: DeleteChannelRequest
  property_count: 1
  slug: ivs-delete-channel-request
- name: DeletePlaybackKeyPairRequest
  property_count: 1
  slug: ivs-delete-playback-key-pair-request
- name: DeletePlaybackKeyPairResponse
  property_count: 0
  slug: ivs-delete-playback-key-pair-response
- name: DeleteRecordingConfigurationRequest
  property_count: 1
  slug: ivs-delete-recording-configuration-request
- name: DeleteStreamKeyRequest
  property_count: 1
  slug: ivs-delete-stream-key-request
- name: DestinationConfiguration
  property_count: 1
  slug: ivs-destination-configuration
- name: GetChannelRequest
  property_count: 1
  slug: ivs-get-channel-request
- name: GetChannelResponse
  property_count: 1
  slug: ivs-get-channel-response
- name: GetPlaybackKeyPairRequest
  property_count: 1
  slug: ivs-get-playback-key-pair-request
- name: GetPlaybackKeyPairResponse
  property_count: 1
  slug: ivs-get-playback-key-pair-response
- name: GetRecordingConfigurationRequest
  property_count: 1
  slug: ivs-get-recording-configuration-request
- name: GetRecordingConfigurationResponse
  property_count: 1
  slug: ivs-get-recording-configuration-response
- name: GetStreamKeyRequest
  property_count: 1
  slug: ivs-get-stream-key-request
- name: GetStreamKeyResponse
  property_count: 1
  slug: ivs-get-stream-key-response
- name: GetStreamRequest
  property_count: 1
  slug: ivs-get-stream-request
- name: GetStreamResponse
  property_count: 1
  slug: ivs-get-stream-response
- name: GetStreamSessionRequest
  property_count: 2
  slug: ivs-get-stream-session-request
- name: GetStreamSessionResponse
  property_count: 1
  slug: ivs-get-stream-session-response
- name: ImportPlaybackKeyPairRequest
  property_count: 3
  slug: ivs-import-playback-key-pair-request
- name: ImportPlaybackKeyPairResponse
  property_count: 1
  slug: ivs-import-playback-key-pair-response
- name: IngestConfiguration
  property_count: 2
  slug: ivs-ingest-configuration
- name: ListChannelsRequest
  property_count: 4
  slug: ivs-list-channels-request
- name: ListChannelsResponse
  property_count: 2
  slug: ivs-list-channels-response
- name: ListPlaybackKeyPairsRequest
  property_count: 2
  slug: ivs-list-playback-key-pairs-request
- name: ListPlaybackKeyPairsResponse
  property_count: 2
  slug: ivs-list-playback-key-pairs-response
- name: ListRecordingConfigurationsRequest
  property_count: 2
  slug: ivs-list-recording-configurations-request
- name: ListRecordingConfigurationsResponse
  property_count: 2
  slug: ivs-list-recording-configurations-response
- name: ListStreamKeysRequest
  property_count: 3
  slug: ivs-list-stream-keys-request
- name: ListStreamKeysResponse
  property_count: 2
  slug: ivs-list-stream-keys-response
- name: ListStreamSessionsRequest
  property_count: 3
  slug: ivs-list-stream-sessions-request
- name: ListStreamSessionsResponse
  property_count: 2
  slug: ivs-list-stream-sessions-response
- name: ListStreamsRequest
  property_count: 3
  slug: ivs-list-streams-request
- name: ListStreamsResponse
  property_count: 2
  slug: ivs-list-streams-response
- name: ListTagsForResourceRequest
  property_count: 0
  slug: ivs-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: ivs-list-tags-for-resource-response
- name: PlaybackKeyPairList
  property_count: 0
  slug: ivs-playback-key-pair-list
- name: PlaybackKeyPair
  property_count: 4
  slug: ivs-playback-key-pair
- name: PlaybackKeyPairSummary
  property_count: 3
  slug: ivs-playback-key-pair-summary
- name: PutMetadataRequest
  property_count: 2
  slug: ivs-put-metadata-request
- name: RecordingConfigurationList
  property_count: 0
  slug: ivs-recording-configuration-list
- name: RecordingConfiguration
  property_count: 8
  slug: ivs-recording-configuration
- name: RecordingConfigurationState
  property_count: 0
  slug: ivs-recording-configuration-state
- name: RecordingConfigurationSummary
  property_count: 5
  slug: ivs-recording-configuration-summary
- name: RecordingMode
  property_count: 0
  slug: ivs-recording-mode
- name: RenditionConfigurationRenditionList
  property_count: 0
  slug: ivs-rendition-configuration-rendition-list
- name: RenditionConfigurationRendition
  property_count: 0
  slug: ivs-rendition-configuration-rendition
- name: RenditionConfigurationRenditionSelection
  property_count: 0
  slug: ivs-rendition-configuration-rendition-selection
- name: RenditionConfiguration
  property_count: 2
  slug: ivs-rendition-configuration
- name: S3DestinationConfiguration
  property_count: 1
  slug: ivs-s3-destination-configuration
- name: StartViewerSessionRevocationRequest
  property_count: 3
  slug: ivs-start-viewer-session-revocation-request
- name: StartViewerSessionRevocationResponse
  property_count: 0
  slug: ivs-start-viewer-session-revocation-response
- name: StopStreamRequest
  property_count: 1
  slug: ivs-stop-stream-request
- name: StopStreamResponse
  property_count: 0
  slug: ivs-stop-stream-response
- name: StreamEvent
  property_count: 3
  slug: ivs-stream-event
- name: StreamEvents
  property_count: 0
  slug: ivs-stream-events
- name: StreamFilters
  property_count: 1
  slug: ivs-stream-filters
- name: StreamHealth
  property_count: 0
  slug: ivs-stream-health
- name: StreamKeyArnList
  property_count: 0
  slug: ivs-stream-key-arn-list
- name: StreamKeyList
  property_count: 0
  slug: ivs-stream-key-list
- name: StreamKey
  property_count: 4
  slug: ivs-stream-key
- name: StreamKeySummary
  property_count: 3
  slug: ivs-stream-key-summary
- name: StreamKeys
  property_count: 0
  slug: ivs-stream-keys
- name: StreamList
  property_count: 0
  slug: ivs-stream-list
- name: Stream
  property_count: 7
  slug: ivs-stream
- name: StreamSessionList
  property_count: 0
  slug: ivs-stream-session-list
- name: StreamSession
  property_count: 7
  slug: ivs-stream-session
- name: StreamSessionSummary
  property_count: 4
  slug: ivs-stream-session-summary
- name: StreamState
  property_count: 0
  slug: ivs-stream-state
- name: StreamSummary
  property_count: 6
  slug: ivs-stream-summary
- name: TagKeyList
  property_count: 0
  slug: ivs-tag-key-list
- name: TagResourceRequest
  property_count: 1
  slug: ivs-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: ivs-tag-resource-response
- name: Tags
  property_count: 0
  slug: ivs-tags
- name: ThumbnailConfigurationResolution
  property_count: 0
  slug: ivs-thumbnail-configuration-resolution
- name: ThumbnailConfiguration
  property_count: 4
  slug: ivs-thumbnail-configuration
- name: ThumbnailConfigurationStorageList
  property_count: 0
  slug: ivs-thumbnail-configuration-storage-list
- name: ThumbnailConfigurationStorage
  property_count: 0
  slug: ivs-thumbnail-configuration-storage
- name: TranscodePreset
  property_count: 0
  slug: ivs-transcode-preset
- name: UntagResourceRequest
  property_count: 0
  slug: ivs-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: ivs-untag-resource-response
- name: UpdateChannelRequest
  property_count: 8
  slug: ivs-update-channel-request
- name: UpdateChannelResponse
  property_count: 1
  slug: ivs-update-channel-response
- name: VideoConfiguration
  property_count: 8
  slug: ivs-video-configuration
json_structures:
- name: Ivs Audio Configuration Structure
  property_count: 4
  slug: ivs-audio-configuration-structure
- name: Ivs Batch Error Structure
  property_count: 3
  slug: ivs-batch-error-structure
- name: Ivs Batch Errors Structure
  property_count: 0
  slug: ivs-batch-errors-structure
- name: Ivs Batch Get Channel Request Structure
  property_count: 1
  slug: ivs-batch-get-channel-request-structure
- name: Ivs Batch Get Channel Response Structure
  property_count: 2
  slug: ivs-batch-get-channel-response-structure
- name: Ivs Batch Get Stream Key Request Structure
  property_count: 1
  slug: ivs-batch-get-stream-key-request-structure
- name: Ivs Batch Get Stream Key Response Structure
  property_count: 2
  slug: ivs-batch-get-stream-key-response-structure
- name: Ivs Batch Start Viewer Session Revocation Error Structure
  property_count: 4
  slug: ivs-batch-start-viewer-session-revocation-error-structure
- name: Ivs Batch Start Viewer Session Revocation Errors Structure
  property_count: 0
  slug: ivs-batch-start-viewer-session-revocation-errors-structure
- name: Ivs Batch Start Viewer Session Revocation Request Structure
  property_count: 1
  slug: ivs-batch-start-viewer-session-revocation-request-structure
- name: Ivs Batch Start Viewer Session Revocation Response Structure
  property_count: 1
  slug: ivs-batch-start-viewer-session-revocation-response-structure
- name: Ivs Batch Start Viewer Session Revocation Viewer Session List Structure
  property_count: 0
  slug: ivs-batch-start-viewer-session-revocation-viewer-session-list-structure
- name: Ivs Batch Start Viewer Session Revocation Viewer Session Structure
  property_count: 3
  slug: ivs-batch-start-viewer-session-revocation-viewer-session-structure
- name: Ivs Channel Arn List Structure
  property_count: 0
  slug: ivs-channel-arn-list-structure
- name: Ivs Channel Latency Mode Structure
  property_count: 0
  slug: ivs-channel-latency-mode-structure
- name: Ivs Channel List Structure
  property_count: 0
  slug: ivs-channel-list-structure
- name: Ivs Channel Structure
  property_count: 11
  slug: ivs-channel-structure
- name: Ivs Channel Summary Structure
  property_count: 9
  slug: ivs-channel-summary-structure
- name: Ivs Channel Type Structure
  property_count: 0
  slug: ivs-channel-type-structure
- name: Ivs Channels Structure
  property_count: 0
  slug: ivs-channels-structure
- name: Ivs Create Channel Request Structure
  property_count: 8
  slug: ivs-create-channel-request-structure
- name: Ivs Create Channel Response Structure
  property_count: 2
  slug: ivs-create-channel-response-structure
- name: Ivs Create Recording Configuration Request Structure
  property_count: 6
  slug: ivs-create-recording-configuration-request-structure
- name: Ivs Create Recording Configuration Response Structure
  property_count: 1
  slug: ivs-create-recording-configuration-response-structure
- name: Ivs Create Stream Key Request Structure
  property_count: 2
  slug: ivs-create-stream-key-request-structure
- name: Ivs Create Stream Key Response Structure
  property_count: 1
  slug: ivs-create-stream-key-response-structure
- name: Ivs Delete Channel Request Structure
  property_count: 1
  slug: ivs-delete-channel-request-structure
- name: Ivs Delete Playback Key Pair Request Structure
  property_count: 1
  slug: ivs-delete-playback-key-pair-request-structure
- name: Ivs Delete Playback Key Pair Response Structure
  property_count: 0
  slug: ivs-delete-playback-key-pair-response-structure
- name: Ivs Delete Recording Configuration Request Structure
  property_count: 1
  slug: ivs-delete-recording-configuration-request-structure
- name: Ivs Delete Stream Key Request Structure
  property_count: 1
  slug: ivs-delete-stream-key-request-structure
- name: Ivs Destination Configuration Structure
  property_count: 1
  slug: ivs-destination-configuration-structure
- name: Ivs Get Channel Request Structure
  property_count: 1
  slug: ivs-get-channel-request-structure
- name: Ivs Get Channel Response Structure
  property_count: 1
  slug: ivs-get-channel-response-structure
- name: Ivs Get Playback Key Pair Request Structure
  property_count: 1
  slug: ivs-get-playback-key-pair-request-structure
- name: Ivs Get Playback Key Pair Response Structure
  property_count: 1
  slug: ivs-get-playback-key-pair-response-structure
- name: Ivs Get Recording Configuration Request Structure
  property_count: 1
  slug: ivs-get-recording-configuration-request-structure
- name: Ivs Get Recording Configuration Response Structure
  property_count: 1
  slug: ivs-get-recording-configuration-response-structure
- name: Ivs Get Stream Key Request Structure
  property_count: 1
  slug: ivs-get-stream-key-request-structure
- name: Ivs Get Stream Key Response Structure
  property_count: 1
  slug: ivs-get-stream-key-response-structure
- name: Ivs Get Stream Request Structure
  property_count: 1
  slug: ivs-get-stream-request-structure
- name: Ivs Get Stream Response Structure
  property_count: 1
  slug: ivs-get-stream-response-structure
- name: Ivs Get Stream Session Request Structure
  property_count: 2
  slug: ivs-get-stream-session-request-structure
- name: Ivs Get Stream Session Response Structure
  property_count: 1
  slug: ivs-get-stream-session-response-structure
- name: Ivs Import Playback Key Pair Request Structure
  property_count: 3
  slug: ivs-import-playback-key-pair-request-structure
- name: Ivs Import Playback Key Pair Response Structure
  property_count: 1
  slug: ivs-import-playback-key-pair-response-structure
- name: Ivs Ingest Configuration Structure
  property_count: 2
  slug: ivs-ingest-configuration-structure
- name: Ivs List Channels Request Structure
  property_count: 4
  slug: ivs-list-channels-request-structure
- name: Ivs List Channels Response Structure
  property_count: 2
  slug: ivs-list-channels-response-structure
- name: Ivs List Playback Key Pairs Request Structure
  property_count: 2
  slug: ivs-list-playback-key-pairs-request-structure
- name: Ivs List Playback Key Pairs Response Structure
  property_count: 2
  slug: ivs-list-playback-key-pairs-response-structure
- name: Ivs List Recording Configurations Request Structure
  property_count: 2
  slug: ivs-list-recording-configurations-request-structure
- name: Ivs List Recording Configurations Response Structure
  property_count: 2
  slug: ivs-list-recording-configurations-response-structure
- name: Ivs List Stream Keys Request Structure
  property_count: 3
  slug: ivs-list-stream-keys-request-structure
- name: Ivs List Stream Keys Response Structure
  property_count: 2
  slug: ivs-list-stream-keys-response-structure
- name: Ivs List Stream Sessions Request Structure
  property_count: 3
  slug: ivs-list-stream-sessions-request-structure
- name: Ivs List Stream Sessions Response Structure
  property_count: 2
  slug: ivs-list-stream-sessions-response-structure
- name: Ivs List Streams Request Structure
  property_count: 3
  slug: ivs-list-streams-request-structure
- name: Ivs List Streams Response Structure
  property_count: 2
  slug: ivs-list-streams-response-structure
- name: Ivs List Tags For Resource Request Structure
  property_count: 0
  slug: ivs-list-tags-for-resource-request-structure
- name: Ivs List Tags For Resource Response Structure
  property_count: 1
  slug: ivs-list-tags-for-resource-response-structure
- name: Ivs Playback Key Pair List Structure
  property_count: 0
  slug: ivs-playback-key-pair-list-structure
- name: Ivs Playback Key Pair Structure
  property_count: 4
  slug: ivs-playback-key-pair-structure
- name: Ivs Playback Key Pair Summary Structure
  property_count: 3
  slug: ivs-playback-key-pair-summary-structure
- name: Ivs Put Metadata Request Structure
  property_count: 2
  slug: ivs-put-metadata-request-structure
- name: Ivs Recording Configuration List Structure
  property_count: 0
  slug: ivs-recording-configuration-list-structure
- name: Ivs Recording Configuration State Structure
  property_count: 0
  slug: ivs-recording-configuration-state-structure
- name: Ivs Recording Configuration Structure
  property_count: 8
  slug: ivs-recording-configuration-structure
- name: Ivs Recording Configuration Summary Structure
  property_count: 5
  slug: ivs-recording-configuration-summary-structure
- name: Ivs Recording Mode Structure
  property_count: 0
  slug: ivs-recording-mode-structure
- name: Ivs Rendition Configuration Rendition List Structure
  property_count: 0
  slug: ivs-rendition-configuration-rendition-list-structure
- name: Ivs Rendition Configuration Rendition Selection Structure
  property_count: 0
  slug: ivs-rendition-configuration-rendition-selection-structure
- name: Ivs Rendition Configuration Rendition Structure
  property_count: 0
  slug: ivs-rendition-configuration-rendition-structure
- name: Ivs Rendition Configuration Structure
  property_count: 2
  slug: ivs-rendition-configuration-structure
- name: Ivs S3 Destination Configuration Structure
  property_count: 1
  slug: ivs-s3-destination-configuration-structure
- name: Ivs Start Viewer Session Revocation Request Structure
  property_count: 3
  slug: ivs-start-viewer-session-revocation-request-structure
- name: Ivs Start Viewer Session Revocation Response Structure
  property_count: 0
  slug: ivs-start-viewer-session-revocation-response-structure
- name: Ivs Stop Stream Request Structure
  property_count: 1
  slug: ivs-stop-stream-request-structure
- name: Ivs Stop Stream Response Structure
  property_count: 0
  slug: ivs-stop-stream-response-structure
- name: Ivs Stream Event Structure
  property_count: 3
  slug: ivs-stream-event-structure
- name: Ivs Stream Events Structure
  property_count: 0
  slug: ivs-stream-events-structure
- name: Ivs Stream Filters Structure
  property_count: 1
  slug: ivs-stream-filters-structure
- name: Ivs Stream Health Structure
  property_count: 0
  slug: ivs-stream-health-structure
- name: Ivs Stream Key Arn List Structure
  property_count: 0
  slug: ivs-stream-key-arn-list-structure
- name: Ivs Stream Key List Structure
  property_count: 0
  slug: ivs-stream-key-list-structure
- name: Ivs Stream Key Structure
  property_count: 4
  slug: ivs-stream-key-structure
- name: Ivs Stream Key Summary Structure
  property_count: 3
  slug: ivs-stream-key-summary-structure
- name: Ivs Stream Keys Structure
  property_count: 0
  slug: ivs-stream-keys-structure
- name: Ivs Stream List Structure
  property_count: 0
  slug: ivs-stream-list-structure
- name: Ivs Stream Session List Structure
  property_count: 0
  slug: ivs-stream-session-list-structure
- name: Ivs Stream Session Structure
  property_count: 7
  slug: ivs-stream-session-structure
- name: Ivs Stream Session Summary Structure
  property_count: 4
  slug: ivs-stream-session-summary-structure
- name: Ivs Stream State Structure
  property_count: 0
  slug: ivs-stream-state-structure
- name: Ivs Stream Structure
  property_count: 7
  slug: ivs-stream-structure
- name: Ivs Stream Summary Structure
  property_count: 6
  slug: ivs-stream-summary-structure
- name: Ivs Tag Key List Structure
  property_count: 0
  slug: ivs-tag-key-list-structure
- name: Ivs Tag Resource Request Structure
  property_count: 1
  slug: ivs-tag-resource-request-structure
- name: Ivs Tag Resource Response Structure
  property_count: 0
  slug: ivs-tag-resource-response-structure
- name: Ivs Tags Structure
  property_count: 0
  slug: ivs-tags-structure
- name: Ivs Thumbnail Configuration Resolution Structure
  property_count: 0
  slug: ivs-thumbnail-configuration-resolution-structure
- name: Ivs Thumbnail Configuration Storage List Structure
  property_count: 0
  slug: ivs-thumbnail-configuration-storage-list-structure
- name: Ivs Thumbnail Configuration Storage Structure
  property_count: 0
  slug: ivs-thumbnail-configuration-storage-structure
- name: Ivs Thumbnail Configuration Structure
  property_count: 4
  slug: ivs-thumbnail-configuration-structure
- name: Ivs Transcode Preset Structure
  property_count: 0
  slug: ivs-transcode-preset-structure
- name: Ivs Untag Resource Request Structure
  property_count: 0
  slug: ivs-untag-resource-request-structure
- name: Ivs Untag Resource Response Structure
  property_count: 0
  slug: ivs-untag-resource-response-structure
- name: Ivs Update Channel Request Structure
  property_count: 8
  slug: ivs-update-channel-request-structure
- name: Ivs Update Channel Response Structure
  property_count: 1
  slug: ivs-update-channel-response-structure
- name: Ivs Video Configuration Structure
  property_count: 8
  slug: ivs-video-configuration-structure
jsonld:
- class_count: 82
  name: Amazon Interactive Video Service Context
  property_count: 72
  slug: amazon-interactive-video-service-context
layout: provider
modified: '2026-05-19'
name: Amazon Interactive Video Service
nav: Providers
network: true
overview: 'Amazon Interactive Video Service is listed with 29 APIs on the [APIs.io](https://apis.io/) network, including BatchGetChannel API, BatchGetStreamKey API, BatchStartViewerSessionRevocation API, and 26 more. Tagged areas include Amazon Web Services, Live Streaming, Media, Video, and Real-Time.


  The Amazon Interactive Video Service catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Interactive Video Service''s developer surface includes changelog, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 47 more developer resources.'
plans:
- name: Amazon Interactive Video Service Plans Pricing
  plan_count: 11
  slug: amazon-interactive-video-service-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Amazon Interactive Video Service Rate Limits
  slug: amazon-interactive-video-service-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Interactive Video Service — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-interactive-video-service-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Amazon Interactive Video Service API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 3
  slug: amazon-interactive-video-service-rules
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Amazon Interactive Video Service API Rules
  rule_count: 20
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 10
  slug: amazon-interactive-video-service-spectral-rules
score:
  band: exemplar
  composite: 74.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.15
      facet: regulatory
      mean: 15.1
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 72.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.95
  coverage:
    artifact_dirs: 46
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 81.1
    developer_ergonomics: 64.0
    discoverability: 91.1
    operational_transparency: 50.0
  previous_composite: 74.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 29
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-interactive-video-service/amazon-interactive-video-service-2026-06-20T171714.png
security:
- kind: authentication
  name: Amazon Interactive Video Service Authentication
  slug: amazon-interactive-video-service-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Interactive Video Service Domain Security
  slug: amazon-interactive-video-service-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Interactive Video Service Vulnerability Disclosure
  slug: amazon-interactive-video-service-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Interactive Video Service Trust Center
  slug: amazon-interactive-video-service-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-interactive-video-service
tags:
- Amazon Web Services
- Live Streaming
- Media
- Video
- Real-Time
use_cases:
- description: Build gaming livestreams with viewer interaction and real-time overlays.
  name: Interactive Gaming Streams
- description: Host virtual conferences, concerts, and events with large audiences.
  name: Virtual Events
- description: Enable live shopping experiences with interactive product displays.
  name: Social Commerce
website: https://aws.amazon.com/ivs/
---
