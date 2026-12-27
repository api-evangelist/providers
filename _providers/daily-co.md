---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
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
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 4
  name: Daily Agentic Access
  operation_count: 73
  slug: daily-co-agentic-access
  summary_line: 73 operations · 44 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: REST API and SDKs for deploying and managing voice AI agents built with the open-source Pipecat framework on Daily's infrastructure.
  name: Pipecat Cloud (Daily Bots) API
  slug: pipecat-cloud
- baseURL: https://api.daily.co/v1
  baseurl_source: declared
  description: The Domain API from Daily — 1 operation(s) for domain.
  name: Daily Domain API
  phrasing_intents:
  - id: GetDomainConfig
    intent: Get the domain's top-level configuration
    question: What top-level configuration is set on my Daily domain?
  - id: SetDomainConfig
    intent: Set the domain's top-level configuration
    question: How do I change the top-level settings of my domain?
  phrasing_ops: 2
  slug: daily-co-domain-api
- baseURL: https://api.daily.co/v1
  baseurl_source: declared
  description: The Meetings API from Daily — 3 operation(s) for meetings.
  name: Daily Meetings API
  phrasing_intents:
  - id: GetMeetingInfo
    intent: Get meeting analytics
    question: How many meetings happened in a room last month?
  - id: GetIndividualMeetingInfo
    intent: Get a meeting's info
    question: What are the details of one meeting session?
  - id: GetMeetingParticipants
    intent: List a meeting's participants
    question: Who joined a meeting and when?
  phrasing_ops: 3
  slug: daily-co-meetings-api
- baseURL: https://api.daily.co/v1
  baseurl_source: declared
  description: The Presence API from Daily — 1 operation(s) for presence.
  name: Daily Presence API
  phrasing_intents:
  - id: GetPresence
    intent: Get presence for the current user
    question: Is the current user online in Daily?
  phrasing_ops: 1
  slug: daily-co-presence-api
- baseURL: https://api.daily.co/v1
  baseurl_source: declared
  description: The Recordings API from Daily — 6 operation(s) for recordings.
  name: Daily Recordings API
  phrasing_intents:
  - id: ListRecordings
    intent: List recordings
    question: Which recordings have been saved in my room?
  - id: TestOciBucket
    intent: Test an OCI object storage bucket
    question: How do I confirm my OCI bucket actually works before saving recordings to it?
  - id: GetRecordingInfo
    intent: Get a recording's details
    question: What are the details of a specific recording?
  - id: DeleteRecording
    intent: Delete a recording
    question: How do I delete a recording I no longer need?
  - id: GetRecordingLink
    intent: Generate a download link for a recording
    question: How do I share a saved recording with someone?
  phrasing_ops: 5
  slug: daily-co-recordings-api
- baseURL: https://api.daily.co/v1
  baseurl_source: declared
  description: The Rooms API from Daily — 9 operation(s) for rooms.
  name: Daily Rooms API
  phrasing_intents:
  - id: ListRooms
    intent: List rooms
    question: Which rooms have I created?
  - id: CreateRoom
    intent: Create a room
    question: How do I create a new video room?
  - id: GetRoomConfig
    intent: Get a room's config
    question: What privacy and properties does a room have?
  - id: SetRoomConfig
    intent: Update a room's privacy and properties
    question: How do I change a room's privacy?
  - id: DeleteRoom
    intent: Delete a room
    question: How do I delete a room?
  - id: GetRoomPresence
    intent: Get a room's presence snapshot
    question: Who is in a room right now?
  - id: SendAppMessage
    intent: Send an app message to a room
    question: How do I send a message to everyone in a room?
  - id: GetSessionData
    intent: Get a room's session data
    question: What session data is stored on a room?
  phrasing_ops: 27
  slug: daily-co-rooms-api
- baseURL: https://api.daily.co/v1
  baseurl_source: declared
  description: The Webhooks API from Daily — 2 operation(s) for webhooks.
  name: Daily Webhooks API
  phrasing_intents:
  - id: GetWebhooks
    intent: List webhooks
    question: Which webhooks are configured for my account?
  - id: CreateWebhook
    intent: Create a webhook
    question: How do I get room events pushed to my server?
  - id: GetWebhookConfig
    intent: Get a webhook
    question: What URL and events does a specific webhook deliver to?
  - id: UpdateWebhookConfig
    intent: Update a webhook
    question: How do I change the URL of an existing webhook?
  - id: DeleteWebhook
    intent: Delete a webhook
    question: How do I stop events being sent to a webhook?
  phrasing_ops: 5
  slug: daily-co-webhooks-api
- baseURL: https://api.daily.co/v1
  baseurl_source: declared
  description: The Meeting Tokens API from Daily — 2 operation(s) for meeting tokens.
  name: Daily Meeting Tokens API
  phrasing_intents:
  - id: CreateMeetingToken
    intent: Create a meeting token
    question: How do I generate a token that lets someone join a meeting?
  - id: ValidateMeetingToken
    intent: Validate a meeting token
    question: Is a meeting token still valid and not expired?
  phrasing_ops: 2
  slug: daily-co-meeting-tokens-api
- baseURL: https://api.daily.co/v1
  baseurl_source: declared
  description: The Phone Numbers API from Daily — 4 operation(s) for phone numbers.
  name: Daily Phone Numbers API
  phrasing_intents:
  - id: ListAvailableNumbers
    intent: Search available phone numbers to buy
    question: Which phone numbers are still available to buy in a given area code?
  - id: PurchasedPhoneNumbers
    intent: List my domain's purchased phone numbers
    question: Which phone numbers has my domain already bought?
  - id: BuyPhoneNumber
    intent: Buy a phone number
    question: How do I buy a specific phone number for my domain?
  - id: ReleasePhoneNumber
    intent: Release a purchased phone number
    question: Can I release a phone number I no longer need?
  phrasing_ops: 4
  slug: daily-co-phone-numbers-api
- baseURL: https://api.daily.co/v1
  baseurl_source: declared
  description: The batch/rooms API from Daily — 1 operation(s) for batch/rooms.
  name: Daily Batch/rooms API
  phrasing_intents:
  - id: BatchRoomCreate
    intent: Create rooms in bulk
    question: How do I create many rooms at once?
  - id: BatchRoomDelete
    intent: Delete rooms in bulk
    question: How do I delete several rooms at once?
  phrasing_ops: 2
  slug: daily-co-batch-rooms-api
- baseURL: https://api.daily.co/v1
  baseurl_source: declared
  description: The domain-dialin-config API from Daily — 2 operation(s) for domain-dialin-config.
  name: Daily Domain Dialin Config API
  phrasing_intents:
  - id: ListDomainDialinConfigs
    intent: List dial-in configurations for the domain
    question: Which phone numbers are set up for pinless or pin dial-in on my domain?
  - id: CreateDomainDialConfigInfo
    intent: Create a pinless or pin dial-in config
    question: How do I let callers dial in to my rooms without a pin?
  - id: GetDomainDialinConfigInfo
    intent: Get a domain dial-in config
    question: What phone number and hold music does a specific dial-in config use?
  - id: UpdateDomainDialConfigInfo
    intent: Update a domain dial-in config
    question: How do I change the hold music on an existing dial-in config?
  - id: DeleteDomainDialinConfig
    intent: Delete a domain dial-in config
    question: How do I remove a dial-in config from my domain?
  phrasing_ops: 5
  slug: daily-co-domain-dialin-config-api
- baseURL: https://api.daily.co/v1
  baseurl_source: declared
  description: The logs API from Daily — 2 operation(s) for logs.
  name: Daily Logs API
  phrasing_intents:
  - id: ListLogs
    intent: List session logs
    question: How do I see the logs for a specific user session?
  - id: ListAPILogs
    intent: List API and webhook logs
    question: Where can I see the API calls made to my Daily account?
  phrasing_ops: 2
  slug: daily-co-logs-api
- baseURL: https://api.daily.co/v1
  baseurl_source: declared
  description: The transcript API from Daily — 3 operation(s) for transcript.
  name: Daily Transcript API
  phrasing_intents:
  - id: ListTranscript
    intent: List transcripts
    question: Which transcripts have been generated for a room?
  - id: GetTranscriptInfo
    intent: Get a transcript
    question: How do I check the status of a transcript?
  - id: DeleteTranscript
    intent: Delete a transcript
    question: How do I delete a transcript?
  - id: GetTranscriptLink
    intent: Get a share link for a transcript
    question: How do I share a transcript with someone?
  phrasing_ops: 4
  slug: daily-co-transcript-api
- baseURL: https://api.daily.co/v1
  baseurl_source: declared
  description: The Dial In API from Daily — 6 operation(s) for dial in.
  name: Daily Dial In API
  phrasing_intents:
  - id: CreateSipTrunk
    intent: Create a SIP trunk for a domain
    question: How do I register a SIP trunk so carriers can dial in?
  - id: ListSipTrunks
    intent: List SIP trunks for a domain
    question: Which SIP trunks are registered on my domain?
  - id: GetSipTrunk
    intent: Get a SIP trunk
    question: What are the settings of one SIP trunk?
  - id: UpdateSipTrunk
    intent: Update a SIP trunk
    question: Can I change the room template on an existing SIP trunk?
  - id: DeleteSipTrunk
    intent: Delete a SIP trunk
    question: How do I remove a SIP trunk and its Kamailio credential?
  - id: CreateSipClient
    intent: Register a plain SIP client
    question: How do I register a SIP client that can dial in without a pin?
  - id: ListSipClients
    intent: List SIP clients registered on a domain
    question: Which SIP clients are registered on my domain?
  - id: GetSipClient
    intent: Get a SIP client
    question: What SIP URI does a registered SIP client have?
  phrasing_ops: 11
  slug: daily-co-dial-in-api
artifact_total: 63
asyncapis:
- description: ''
  name: Daily Co Webhooks
  slug: daily-co-webhooks
- description: ''
  name: Review
  slug: review
collections:
- collection_type: open
  name: Daily REST CallTransfer API
  slug: open-daily-co-calltransfer-api
- collection_type: open
  name: Daily REST CallTransfer DialIn API
  slug: open-daily-co-dialin-api
- collection_type: open
  name: Daily REST CallTransfer DialOut API
  slug: open-daily-co-dialout-api
- collection_type: open
  name: Daily REST CallTransfer Domain API
  slug: open-daily-co-domain-api
- collection_type: open
  name: Daily REST CallTransfer LiveStreaming API
  slug: open-daily-co-livestreaming-api
- collection_type: open
  name: Daily REST CallTransfer Meetings API
  slug: open-daily-co-meetings-api
- collection_type: open
  name: Daily REST CallTransfer MeetingTokens API
  slug: open-daily-co-meetingtokens-api
- collection_type: open
  name: Daily REST CallTransfer PhoneNumbers API
  slug: open-daily-co-phonenumbers-api
- collection_type: open
  name: Daily REST CallTransfer Presence API
  slug: open-daily-co-presence-api
- collection_type: open
  name: Daily REST CallTransfer Recordings API
  slug: open-daily-co-recordings-api
- collection_type: open
  name: Daily REST CallTransfer Rooms API
  slug: open-daily-co-rooms-api
- collection_type: open
  name: Daily REST CallTransfer Transcription API
  slug: open-daily-co-transcription-api
- collection_type: open
  name: Daily REST CallTransfer Webhooks API
  slug: open-daily-co-webhooks-api
- collection_type: open
  name: Daily REST API
  slug: open-daily-co
common:
- group: design
  href: https://artifacts.apis.io/daily-co/rules/daily-co-rules.yml
  title: ''
  type: Spectral
  url: rules/daily-co-rules.yml
- group: design
  href: https://artifacts.apis.io/daily-co/json-ld/daily-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/daily-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/daily-co/vocabulary/daily-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/daily-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/daily-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/daily-co/asyncapi/daily-co-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/daily-co-webhooks.yml
- group: design
  href: https://artifacts.apis.io/daily-co/data-model/daily-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/daily-co-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.daily.co/products/security-at-daily/
- group: design
  href: https://artifacts.apis.io/daily-co/errors/daily-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/daily-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/daily-co/conformance/daily-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/daily-co-conformance.yml
- group: other
  href: https://artifacts.apis.io/daily-co/overlays/daily-co-batch-rooms-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/daily-co-batch-rooms-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/daily-co/llms/daily-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/daily-co-llms.txt
- group: other
  href: https://artifacts.apis.io/daily-co/a2a/daily-co-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/daily-co-a2a.yml
- group: agent
  href: https://artifacts.apis.io/daily-co/well-known/daily-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/daily-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/daily-co/hosts/daily-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/daily-co-hosts.yml
- group: build
  href: https://artifacts.apis.io/daily-co/integrations/daily-co-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/daily-co-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/daily-co/vendors/daily-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/daily-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.daily.co/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.daily.co/company/contact/support/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.daily.co/u/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.daily.co/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.daily.co/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.daily.co/docs/daily-js/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.daily.co/llms.txt
- group: other
  href: https://artifacts.apis.io/daily-co/capabilities/daily-co-capability-edges.yml
  title: Daily Business Capability Map
  type: CapabilityMap
  url: capabilities/daily-co-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/pipecat-ai/pipecat/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/pipecat-ai/pipecat/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/pipecat-ai/pipecat/blob/main/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/pipecat-ai/pipecat/blob/main/CONTRIBUTING.md
- group: commercial
  title: BSD-2-Clause
  type: License
  url: https://github.com/pipecat-ai/pipecat/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/daily-co/agentic-access/daily-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/daily-co-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/daily-co/security/daily-co-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/daily-co-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/daily-co/security/daily-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daily-co-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/daily-co/authentication/daily-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/daily-co-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dailyco
- group: company
  title: ''
  type: Website
  url: https://www.daily.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.daily.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.daily.co/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.daily.co/blog/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/daily-co
- group: operate
  title: ''
  type: StatusPage
  url: https://status.daily.co/
- group: commercial
  href: https://artifacts.apis.io/daily-co/plans/daily-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/daily-co-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/daily-co/rate-limits/daily-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/daily-co-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/daily-co/finops/daily-co-finops.yml
  title: ''
  type: FinOps
  url: finops/daily-co-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.daily.co/partners/
- group: other
  href: https://artifacts.apis.io/daily-co/compliance/daily-co-compliance.yml
  title: ''
  type: Attestations
  url: compliance/daily-co-compliance.yml
created: '2026-05-08'
description: Daily offers a comprehensive WebRTC platform that enables developers to embed real‑time video, audio, and AI‑powered voice interactions into their applications. Through a suite of REST APIs and client SDKs for Web, iOS, Android, React Native, and Flutter, Daily supports creating and managing rooms, recordings, transcripts, live streaming, dial‑out/in, and Daily Bots powered by Pipecat Cloud. The service emphasizes scalability, security, and easy integration for developers building communication‑rich experiences.
finops:
- has_sources: true
  method: derived
  name: Daily Finops
  primary_unit: ''
  service_category: ''
  slug: daily-co-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/daily-co.png
json_schemas:
- name: DailyLiveStreamingOptions
  property_count: 14
  slug: daily-co-daily-live-streaming-options
- name: DailyStreamingOptions
  property_count: 11
  slug: daily-co-daily-streaming-options
- name: dialout-properties
  property_count: 10
  slug: daily-co-dialout-properties
- name: domain_dialin_config_create_req
  property_count: 8
  slug: daily-co-domain-dialin-config-create-req
- name: domain_dialin_config_info_res
  property_count: 3
  slug: daily-co-domain-dialin-config-info-res
- name: domain_dialin_config_update_req
  property_count: 7
  slug: daily-co-domain-dialin-config-update-req
- name: domain
  property_count: 1
  slug: daily-co-domain
- name: meeting_participants-get-res
  property_count: 1
  slug: daily-co-meeting-participants-get-res
- name: meetings_meeting-get-res
  property_count: 6
  slug: daily-co-meetings-meeting-get-res
- name: post_webhook
  property_count: 5
  slug: daily-co-post-webhook
- name: properties
  property_count: 24
  slug: daily-co-properties
- name: DailyStreamingOptions
  property_count: 12
  slug: daily-co-recording-streaming-options
- name: recordings_bucket
  property_count: 7
  slug: daily-co-recordings-bucket
- name: room-properties
  property_count: 49
  slug: daily-co-room-properties
- name: rooms-room_name-get-res
  property_count: 7
  slug: daily-co-rooms-room-name-get-res
- name: signed_recording_link
  property_count: 0
  slug: daily-co-signed-recording-link
- name: signed_transcript_link
  property_count: 0
  slug: daily-co-signed-transcript-link
- name: transcription_bucket
  property_count: 6
  slug: daily-co-transcription-bucket
- name: update_webhook
  property_count: 5
  slug: daily-co-update-webhook
- name: webhook
  property_count: 12
  slug: daily-co-webhook
jsonld:
- class_count: 27
  name: Daily Co Context
  property_count: 128
  slug: daily-co-context
layout: provider
modified: '2026-05-08'
name: Daily
nav: Providers
network: true
overview: 'Daily publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Domain API, Meetings API, Presence API, and 11 more. Tagged areas include Daily, Real-Time, WebRTC, Video, and Audio.


  The Daily catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Daily''s developer surface includes support, signup flow, getting-started guide, API reference, authentication, documentation, pricing, and 38 more developer resources.'
plans:
- name: Daily Plans Pricing
  plan_count: 2
  slug: daily-co-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 3
  name: Daily Rate Limits
  slug: daily-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Daily API Rules
  rule_count: 64
  severity_counts:
    error: 46
    hint: 0
    info: 6
    warn: 12
  slug: daily-co-rules
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 17.9
      score: 30.0
      weight: 0.15
    - against: base
      contribution: 2.44
      facet: open_source
      score: 86.9
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.05
  coverage:
    artifact_dirs: 41
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 70.2
    contract_governance: 35.6
    contract_quality: 82.2
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 57.1
  open_source:
    applies: true
    score: 86.9
  previous_composite: 66.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/daily-co/daily-co-2026-06-20T175440.png
security:
- kind: authentication
  name: Daily Authentication
  slug: daily-co-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Daily Domain Security
  slug: daily-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Daily Trust Center
  slug: daily-co-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 4
skills:
- name: daily-co-buy-phone-number
  slug: daily-co-buy-phone-number
  url: https://artifacts.apis.io/daily-co/skills/daily-co-buy-phone-number.md
- name: daily-co-create-room-and-start-recording
  slug: daily-co-create-room-and-start-recording
  url: https://artifacts.apis.io/daily-co/skills/daily-co-create-room-and-start-recording.md
- name: daily-co-manage-webhooks
  slug: daily-co-manage-webhooks
  url: https://artifacts.apis.io/daily-co/skills/daily-co-manage-webhooks.md
- name: daily-co-meeting-token-workflow
  slug: daily-co-meeting-token-workflow
  url: https://artifacts.apis.io/daily-co/skills/daily-co-meeting-token-workflow.md
slug: daily-co
tags:
- Daily
- Real-Time
- WebRTC
- Video
- Audio
- SDK
- Voice AI
- Recording
- Transcription
- Voice
website: https://www.daily.co/
---
