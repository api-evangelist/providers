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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: kreatorflow-ai Agentic Access
  operation_count: 44
  slug: kreatorflow-ai-agentic-access
  summary_line: 44 operations · 28 acting
api_count: 1
apis:
- baseURL: https://kreatorflow.ai
  baseurl_source: declared
  description: The Audio API from kreatorflow-ai — 2 operation(s) for audio.
  name: kreatorflow-ai Audio API
  phrasing_intents:
  - id: postAudio
    intent: Generate speech or sound from text
    question: How do I turn a script into spoken audio with a chosen voice?
  - id: getVoices
    intent: List available text-to-speech voices
    question: Which voices can I use for text-to-speech generation?
  phrasing_ops: 2
  slug: kreatorflow-ai-audio-api
- baseURL: https://kreatorflow.ai
  baseurl_source: declared
  description: The Images API from kreatorflow-ai — 3 operation(s) for images.
  name: kreatorflow-ai Images API
  phrasing_intents:
  - id: postImages
    intent: Generate an image from a prompt
    question: How do I generate an image from a text prompt?
  - id: postCharacters
    intent: Register a reusable character or generate a character image
    question: How do I register a reusable character so I can reference it later?
  - id: getCharacters
    intent: List reusable characters
    question: Which reusable characters have I registered for image generation?
  - id: getCharactersByCharacterId
    intent: Get a reusable character
    question: What does a particular reusable character look like?
  - id: deleteCharactersByCharacterId
    intent: Delete a reusable character
    question: How do I remove a reusable character I no longer use?
  phrasing_ops: 5
  slug: kreatorflow-ai-images-api
- baseURL: https://kreatorflow.ai
  baseurl_source: declared
  description: The Jobs API from kreatorflow-ai — 2 operation(s) for jobs.
  name: kreatorflow-ai Jobs API
  phrasing_intents:
  - id: getJobsByJobId
    intent: Check a job's status
    question: Has my job finished yet?
  - id: getJobsByJobIdOutput
    intent: Download a completed job's output
    question: Where do I download the output of a finished job?
  - id: headJobsByJobIdOutputHead
    intent: Check a job's output size
    question: How big is the output of a completed job?
  phrasing_ops: 3
  slug: kreatorflow-ai-jobs-api
- baseURL: https://kreatorflow.ai
  baseurl_source: declared
  description: The Lip Sync API from kreatorflow-ai — 1 operation(s) for lip sync.
  name: kreatorflow-ai Lip Sync API
  phrasing_intents:
  - id: postLipSync
    intent: Make a photo lip-sync to a voice
    question: How do I turn a photo and voice into a talking video?
  phrasing_ops: 1
  slug: kreatorflow-ai-lip-sync-api
- baseURL: https://kreatorflow.ai
  baseurl_source: declared
  description: The MCP API from kreatorflow-ai — 1 operation(s) for mcp.
  name: kreatorflow-ai MCP API
  phrasing_intents:
  - id: postMcp
    intent: Send JSON-RPC messages to the MCP server
    question: How do I initialize an agent session over MCP?
  phrasing_ops: 1
  slug: kreatorflow-ai-mcp-api
- baseURL: https://kreatorflow.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Models API from kreatorflow-ai — 1 operation(s) for models.
  name: kreatorflow-ai Models API
  phrasing_intents:
  - id: getModels
    intent: Discover model aliases and limits
    question: What model aliases and limits does the API support?
  phrasing_ops: 1
  slug: kreatorflow-ai-models-api
- baseURL: https://kreatorflow.ai
  baseurl_source: declared
  description: The Uploads API from kreatorflow-ai — 4 operation(s) for uploads.
  name: kreatorflow-ai Uploads API
  phrasing_intents:
  - id: postUploads
    intent: Create an upload_id for an image, video or audio file
    question: How do I get an upload_id to upload an image, video or audio file?
  - id: putUploads
    intent: Upload small reference bytes through the legacy proxy
    question: How do I upload small reference bytes under 4.5MB through the legacy proxy?
  - id: postUploadsComplete
    intent: Finalize an upload after PUTting its bytes
    question: How do I activate an upload after I PUT its bytes to the direct URL?
  - id: deleteUploadsByUploadId
    intent: Delete an owned upload and free its bytes
    question: How do I delete an upload I own and free its storage bytes?
  - id: getStorage
    intent: Read developer-API storage usage
    question: How much developer-API storage have I used?
  phrasing_ops: 5
  slug: kreatorflow-ai-uploads-api
- baseURL: https://kreatorflow.ai
  baseurl_source: declared
  description: The Video API from kreatorflow-ai — 4 operation(s) for video.
  name: kreatorflow-ai Video API
  phrasing_intents:
  - id: postVideos
    intent: Generate a video from a prompt
    question: How do I generate a video from a text prompt?
  - id: postVideoEdits
    intent: Edit a video with transform, restyle or extend
    question: How do I transform an uploaded video with a prompt?
  - id: postVideosEdit
    intent: Edit a clip by instruction on Wan 3.0
    question: How do I change a single clip by telling it what to do?
  - id: postVideosExtend
    intent: Extend a clip on Wan 3.0
    question: How do I add new footage before or after a clip?
  phrasing_ops: 4
  slug: kreatorflow-ai-video-api
artifact_total: 29
asyncapis:
- description: ''
  name: Kreatorflow Ai Webhooks
  slug: kreatorflow-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/kreatorflow-ai/capabilities/kreatorflow-ai-capability-edges.yml
  title: kreatorflow-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/kreatorflow-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kreatorflow-ai/mcp/kreatorflow-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/kreatorflow-ai-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kreatorflow-ai/agentic-access/kreatorflow-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kreatorflow-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/kreatorflow-ai/rate-limits/kreatorflow-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kreatorflow-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/kreatorflow-ai/rules/kreatorflow-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/kreatorflow-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/kreatorflow-ai/json-ld/kreatorflow-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kreatorflow-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/kreatorflow-ai/vocabulary/kreatorflow-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kreatorflow-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kreatorflow-ai/asyncapi/kreatorflow-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kreatorflow-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kreatorflow-ai/data-model/kreatorflow-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kreatorflow-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/kreatorflow-ai/conventions/kreatorflow-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kreatorflow-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/kreatorflow-ai/conventions/kreatorflow-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kreatorflow-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://kreatorflow.ai/acceptable-use
- group: design
  href: https://artifacts.apis.io/kreatorflow-ai/errors/kreatorflow-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kreatorflow-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kreatorflow-ai/conformance/kreatorflow-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kreatorflow-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kreatorflow-ai/llms/kreatorflow-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kreatorflow-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/kreatorflow-ai/well-known/kreatorflow-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kreatorflow-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/kreatorflow-ai/well-known/kreatorflow-ai-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kreatorflow-ai-developers-security.txt
- group: agent
  href: https://artifacts.apis.io/kreatorflow-ai/well-known/kreatorflow-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kreatorflow-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/kreatorflow-ai/hosts/kreatorflow-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kreatorflow-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/kreatorflow-ai/vendors/kreatorflow-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kreatorflow-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://kreatorflow.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.kreatorflow.ai\
- group: auth
  href: https://artifacts.apis.io/kreatorflow-ai/authentication/kreatorflow-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kreatorflow-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kreatorflow-ai/security/kreatorflow-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kreatorflow-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kreatorflow-ai/security/kreatorflow-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kreatorflow-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kreatorflow.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://kreatorflow.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://kreatorflow.ai/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://kreatorflow.ai/developers
- group: operate
  title: ''
  type: Support
  url: https://kreatorflow.ai/support/developer-api
- group: company
  title: ''
  type: Blog
  url: https://kreatorflow.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://kreatorflow.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kreatorflow.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kreatorflow.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/kreatorflow-ai/terms/kreatorflow-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kreatorflow-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kreatorflow-ai/privacy/kreatorflow-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kreatorflow-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kreatorflow-ai/eligibility/kreatorflow-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kreatorflow-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kreatorflow-ai/ai-preferences/kreatorflow-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kreatorflow-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kreatorflow-ai/data-license/kreatorflow-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kreatorflow-ai-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://kreatorflow.ai/openapi.json
  - status: null
    url: https://developers.kreatorflow.ai/openapi.json
  - status: 401
    url: https://kreatorflow.ai/api/mcp
  - status: 401
    url: https://developers.kreatorflow.ai/api/mcp
  - status: 200
    url: https://kreatorflow.ai/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: KreatorFlow is an AI-powered platform that enables users to generate, edit, and enhance video, image, and voice content using BytePlus-powered models. It offers a suite of creative tools such as Seedance video generation, Seedream image creation, and TTS voice synthesis, all accessible via a unified REST API. Users can start for free with 25 credits, and the service provides flexible pricing, token‑based billing, and signed webhooks for integration. The platform also supports MCP connections to AI assistants like Claude and ChatGPT, positioning KreatorFlow as a comprehensive solution for AI‑driven media production.
image: https://kreatorflow.ai/brand/kreatorflow-share-v5.jpg
json_schemas:
- name: AudioRequest
  property_count: 14
  slug: kreatorflow-ai-audio-request
- name: CharacterRequest
  property_count: 16
  slug: kreatorflow-ai-character-request
- name: CreateJobResult
  property_count: 5
  slug: kreatorflow-ai-create-job-result
- name: ImageRequest
  property_count: 16
  slug: kreatorflow-ai-image-request
- name: Job
  property_count: 13
  slug: kreatorflow-ai-job
- name: LipSyncRequest
  property_count: 9
  slug: kreatorflow-ai-lip-sync-request
- name: ModelList
  property_count: 3
  slug: kreatorflow-ai-model-list
- name: UploadCompleteResponse
  property_count: 4
  slug: kreatorflow-ai-upload-complete-response
- name: UploadCreateRequest
  property_count: 4
  slug: kreatorflow-ai-upload-create-request
- name: UploadCreateResponse
  property_count: 9
  slug: kreatorflow-ai-upload-create-response
- name: VideoEditRequest
  property_count: 23
  slug: kreatorflow-ai-video-edit-request
- name: VideoRequest
  property_count: 41
  slug: kreatorflow-ai-video-request
- name: VideoToolRequest
  property_count: 11
  slug: kreatorflow-ai-video-tool-request
jsonld:
- class_count: 18
  name: Kreatorflow Ai Context
  property_count: 109
  slug: kreatorflow-ai-context
layout: provider
modified: '2026-10-30'
name: kreatorflow-ai
nav: Providers
network: true
overview: 'kreatorflow-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Audio API, Images API, Jobs API, and 5 more. Tagged areas include Artificial Intelligence, Video, Image, Voice, and Platform.


  The kreatorflow-ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  kreatorflow-ai''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 32 more developer resources.'
random_paper: 7
rate_limits:
- limit_count: 21
  name: kreatorflow-ai Rate Limits
  slug: kreatorflow-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: kreatorflow-ai API Rules
  rule_count: 18
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 3
  slug: kreatorflow-ai-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.63
  coverage:
    artifact_dirs: 36
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 74.6
    developer_ergonomics: 51.2
    discoverability: 85.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kreatorflow-ai/kreatorflow-ai-2026-11-03T134532.png
security:
- kind: authentication
  name: kreatorflow-ai Authentication
  slug: kreatorflow-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: kreatorflow-ai Domain Security
  slug: kreatorflow-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: kreatorflow-ai Vulnerability Disclosure
  slug: kreatorflow-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kreatorflow-ai
tags:
- Artificial Intelligence
- Video
- Image
- Voice
- Platform
website: https://kreatorflow.ai/
---
