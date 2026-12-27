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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 39.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Gladia Agentic Access
  operation_count: 22
  slug: gladia-agentic-access
  summary_line: 22 operations · 11 acting
api_count: 1
apis:
- description: WebSocket API for real-time live audio transcription with sub-second latency, supporting multi-language detection, live speaker diarization, and streaming audio intelligence. Individual sessions are c
  name: Gladia Live (Real-time) API
  slug: gladia-live-real-time-api
- baseURL: https://api.gladia.io/v2/
  baseurl_source: declared
  description: The AudioToText API from Gladia — 1 operation(s) for audiototext.
  name: Gladia AudioToText API
  phrasing_intents:
  - id: AudioToTextController_audioTranscription
    intent: Transcribe an audio file to text
    question: How do I turn an audio recording into text?
  phrasing_ops: 1
  slug: gladia-audiototext-api
- baseURL: https://api.gladia.io/v2/
  baseurl_source: declared
  description: The File Management API from Gladia — 1 operation(s) for file management.
  name: Gladia File Management API
  phrasing_intents:
  - id: FileController_upload_v2
    intent: Upload an audio file or URL for processing
    question: How do I upload an audio file for transcription?
  phrasing_ops: 1
  slug: gladia-file-management-api
- baseURL: https://api.gladia.io/v2/
  baseurl_source: declared
  description: The Job History API from Gladia — 1 operation(s) for job history.
  name: Gladia Job History API
  phrasing_intents:
  - id: HistoryController_getList_v1
    intent: List my transcription job history
    question: What jobs have I sent to Gladia recently?
  phrasing_ops: 1
  slug: gladia-job-history-api
- baseURL: https://api.gladia.io/v2/
  baseurl_source: declared
  description: The Live V2 API from Gladia — 3 operation(s) for live v2.
  name: Gladia Live V2 API
  phrasing_intents:
  - id: StreamingController_initStreamingSession_v2
    intent: Start a live transcription job
    question: How do I start a live transcription session?
  - id: StreamingController_getStreamingJobs_v2
    intent: List live transcription jobs
    question: Which live transcription jobs ran today?
  - id: StreamingController_getStreamingJob_v2
    intent: Get a live job's metadata
    question: What are the details of a live transcription job?
  - id: StreamingController_deleteStreamingJob_v2
    intent: Delete a live job
    question: How do I cancel and delete a live transcription job?
  - id: StreamingController_patchRequestParams_v2
    intent: Send post-session metadata for a live job
    question: Can I send post-session metadata for a live job after it ends?
  - id: StreamingController_getAudio_v2
    intent: Download the audio used for a live job
    question: Can I download the audio file behind a live transcription job?
  phrasing_ops: 6
  slug: gladia-live-v2-api
- baseURL: https://api.gladia.io/v2/
  baseurl_source: declared
  description: The Pre-recorded V2 API from Gladia — 3 operation(s) for pre-recorded v2.
  name: Gladia Pre-recorded V2 API
  phrasing_intents:
  - id: PreRecordedController_initPreRecordedJob_v2
    intent: Transcribe a pre-recorded audio file
    question: How do I transcribe a long audio file I already have?
  - id: PreRecordedController_getPreRecordedJobs_v2
    intent: List pre-recorded transcription jobs
    question: Which pre-recorded jobs have I submitted?
  - id: PreRecordedController_getPreRecordedJob_v2
    intent: Get a pre-recorded job's metadata
    question: What status is a pre-recorded job in?
  - id: PreRecordedController_deletePreRecordedJob_v2
    intent: Delete a pre-recorded job
    question: Can I delete a pre-recorded job I no longer need?
  - id: PreRecordedController_getAudio_v2
    intent: Download the audio used in a pre-recorded job
    question: Can I download the original audio file from a pre-recorded job?
  phrasing_ops: 5
  slug: gladia-pre-recorded-v2-api
- baseURL: https://api.gladia.io/v2/
  baseurl_source: declared
  description: The Transcription V1 API from Gladia — 2 operation(s) for transcription v1.
  name: Gladia Transcription V1 API
  phrasing_intents:
  - id: AudioToTextController_audioTranscription
    intent: Transcribe an audio file to text
    question: How do I turn an audio recording into text?
  - id: VideoToTextController_videoTranscription
    intent: Transcribe a video to text
    question: How do I get a transcript of a video?
  phrasing_ops: 2
  slug: gladia-transcription-v1-api
- baseURL: https://api.gladia.io/v2/
  baseurl_source: declared
  description: The Transcription V2 API from Gladia — 3 operation(s) for transcription v2.
  name: Gladia Transcription V2 API
  phrasing_intents:
  - id: TranscriptionController_initPreRecordedJob_v2
    intent: Transcribe a pre-recorded audio file
    question: How do I transcribe a podcast episode I already recorded?
  - id: TranscriptionController_list_v2
    intent: List transcription jobs
    question: Which transcription jobs have I run?
  - id: TranscriptionController_getTranscript_v2
    intent: Get a transcription job's metadata
    question: What is the status of a transcription job I started?
  - id: TranscriptionController_deleteTranscript_v2
    intent: Delete a transcription job
    question: How do I delete a transcription job I no longer need?
  - id: TranscriptionController_getAudio_v2
    intent: Download the audio used for a transcription
    question: Can I download the original audio file behind a transcription?
  phrasing_ops: 5
  slug: gladia-transcription-v2-api
- baseURL: https://api.gladia.io/
  baseurl_source: declared
  conformant_ops: 0
  description: The Open Router API from Gladia — 1 operation(s) for open router.
  name: Gladia Open Router API
  phrasing_intents:
  - id: ModelsController_list_v1
    intent: List Gladia's OpenRouter transcription models
    question: Which Gladia transcription models can I use through OpenRouter?
  phrasing_ops: 1
  slug: gladia-open-router-api
- baseURL: https://api.gladia.io/
  baseurl_source: declared
  description: The Gladia Control API API from Gladia, for gladia control api.
  name: Gladia Gladia Control API
  slug: gladia-gladia-control-api-api
artifact_total: 46
collections:
- collection_type: postman
  name: Gladia Control AudioToText API
  slug: postman-gladia-audiototext-api
- collection_type: postman
  name: Gladia Control AudioToText File Management API
  slug: postman-gladia-file-management-api
- collection_type: postman
  name: Gladia Control AudioToText Job History API
  slug: postman-gladia-job-history-api
- collection_type: postman
  name: Gladia Control AudioToText Live V2 API
  slug: postman-gladia-live-v2-api
- collection_type: postman
  name: Gladia Control AudioToText OpenRouter API
  slug: postman-gladia-openrouter-api
- collection_type: postman
  name: Gladia Control AudioToText Pre-recorded V2 API
  slug: postman-gladia-pre-recorded-v2-api
- collection_type: postman
  name: Gladia Control AudioToText Transcription V1 API
  slug: postman-gladia-transcription-v1-api
- collection_type: postman
  name: Gladia Control AudioToText Transcription V2 API
  slug: postman-gladia-transcription-v2-api
- collection_type: open
  name: Gladia Control AudioToText API
  slug: open-gladia-audiototext-api
- collection_type: open
  name: Gladia Control AudioToText File Management API
  slug: open-gladia-file-management-api
- collection_type: open
  name: Gladia Control AudioToText Job History API
  slug: open-gladia-job-history-api
- collection_type: open
  name: Gladia Control AudioToText Live V2 API
  slug: open-gladia-live-v2-api
- collection_type: open
  name: Gladia Control AudioToText OpenRouter API
  slug: open-gladia-openrouter-api
- collection_type: open
  name: Gladia Control AudioToText Pre-recorded V2 API
  slug: open-gladia-pre-recorded-v2-api
- collection_type: open
  name: Gladia Control AudioToText Transcription V1 API
  slug: open-gladia-transcription-v1-api
- collection_type: open
  name: Gladia Control AudioToText Transcription V2 API
  slug: open-gladia-transcription-v2-api
common:
- group: other
  href: https://artifacts.apis.io/gladia/capabilities/gladia-capability-edges.yml
  title: Gladia Business Capability Map
  type: CapabilityMap
  url: capabilities/gladia-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/gladia/overview
- group: agent
  href: https://artifacts.apis.io/gladia/agentic-access/gladia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gladia-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gladia/security/gladia-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gladia-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gladia/security/gladia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gladia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gladia/security/gladia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gladia-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gladia/authentication/gladia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gladia-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.gladia.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gladia.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gladiaio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gladia-io
- group: other
  title: ''
  type: X
  url: https://x.com/gladia_io
- group: company
  title: ''
  type: Blog
  url: https://www.gladia.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.gladia.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gladia.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gladia.io/
- group: commercial
  href: https://artifacts.apis.io/gladia/plans/gladia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gladia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gladia/rate-limits/gladia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gladia-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gladia/finops/gladia-finops.yml
  title: ''
  type: FinOps
  url: finops/gladia-finops.yml
- group: docs
  href: https://artifacts.apis.io/gladia/json-schema/gladia-init-transcription-request.json
  title: ''
  type: JSONSchema
  url: json-schema/gladia-init-transcription-request.json
- group: docs
  href: https://artifacts.apis.io/gladia/json-schema/gladia-audio-upload-response.json
  title: ''
  type: JSONSchema
  url: json-schema/gladia-audio-upload-response.json
- group: docs
  href: https://artifacts.apis.io/gladia/json-schema/gladia-init-pre-recorded-transcription-response.json
  title: ''
  type: JSONSchema
  url: json-schema/gladia-init-pre-recorded-transcription-response.json
- group: docs
  href: https://artifacts.apis.io/gladia/json-schema/gladia-diarization-config.json
  title: ''
  type: JSONSchema
  url: json-schema/gladia-diarization-config.json
- group: docs
  href: https://artifacts.apis.io/gladia/json-schema/gladia-live-event-payload.json
  title: ''
  type: JSONSchema
  url: json-schema/gladia-live-event-payload.json
- group: design
  href: https://artifacts.apis.io/gladia/vocabulary/gladia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gladia-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gladia/json-ld/gladia-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/gladia-context.jsonld
- group: other
  href: https://artifacts.apis.io/gladia/compliance/gladia-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gladia-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gladiaio/skills
created: 2026-06-12
description: Gladia is an AI audio infrastructure platform that offers speech-to-text transcription via both REST and WebSocket APIs, supporting asynchronous pre-recorded audio processing and real-time live transcription. The platform provides speaker diarization, automatic language detection across 100+ languages, word-level timestamps, and audio intelligence features powered by large language models. Authentication uses an API key passed via the x-gladia-key HTTP header against the base URL https://api.gladia.io/v2/. Gladia offers a free tier with 10 hours per month, metered paid plans starting at $0.61/hour for async and $0.75/hour for real-time, and custom enterprise pricing with zero data retention and SLA guarantees.
examples:
- key_count: 11
  name: Gladia Initiate Transcription
  slug: gladia-initiate-transcription
- key_count: 7
  name: Gladia Live Session Config
  slug: gladia-live-session-config
- key_count: 3
  name: Gladia Transcription Job Response
  slug: gladia-transcription-job-response
- key_count: 1
  name: Gladia Upload Audio Url
  slug: gladia-upload-audio-url
finops:
- has_sources: true
  method: derived
  name: Gladia Finops
  primary_unit: hour
  service_category: ''
  slug: gladia-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gladia.png
json_schemas:
- name: AudioUploadResponse
  property_count: 2
  slug: gladia-audio-upload-response
- name: DiarizationConfigDTO
  property_count: 3
  slug: gladia-diarization-config
- name: InitPreRecordedTranscriptionResponse
  property_count: 2
  slug: gladia-init-pre-recorded-transcription-response
- name: InitTranscriptionRequest
  property_count: 26
  slug: gladia-init-transcription-request
- name: LiveEventPayload
  property_count: 1
  slug: gladia-live-event-payload
jsonld:
- class_count: 0
  name: Gladia Context
  property_count: 30
  slug: gladia-context
layout: provider
modified: '2026-06-12'
name: Gladia
nav: Providers
network: true
overview: 'Gladia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Live (Real-time) API, AudioToText API, File Management API, and 7 more. Tagged areas include Speech-to-Text, Transcription, Audio Intelligence, Real-Time, and Speaker Diarization.


  The Gladia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gladia''s developer surface includes authentication, documentation, engineering blog, changelog, pricing, and 23 more developer resources.'
plans:
- name: Gladia Plans Pricing
  plan_count: 8
  slug: gladia-plans-pricing
- name: Gladia Price Estimates
  plan_count: 0
  slug: gladia-price-estimates
random_paper: 10
rate_limits:
- limit_count: 8
  name: Gladia Rate Limits
  slug: gladia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Gladia — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: gladia-jsonschema-spectral-rules
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.54
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.8
    catalog_earned_first_party: 12.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 23.5
    contract_quality: 65.3
    developer_ergonomics: 30.7
    discoverability: 73.2
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 88.9
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gladia/gladia-2026-06-20T181856.png
security:
- kind: authentication
  name: Gladia Authentication
  slug: gladia-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Gladia Domain Security
  slug: gladia-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Gladia Vulnerability Disclosure
  slug: gladia-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Gladia Trust Center
  slug: gladia-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: gladia
tags:
- Speech-to-Text
- Transcription
- Audio Intelligence
- Real-Time
- Speaker Diarization
- Translation
- WebSocket
- REST
website: https://www.gladia.io/
---
