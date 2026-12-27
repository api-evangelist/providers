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
    pagination_ratio: paginated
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
  score: 49.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: MediaCaption API Agentic Access
  operation_count: 14
  slug: mediacaption-api-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.mediacaption.io/v1
  baseurl_source: declared
  description: Authenticated account credit balance endpoints.
  name: MediaCaption API Balance API
  phrasing_intents:
  - id: getBalance
    intent: Check my credit balance
    question: How many credits do I have left on my account?
  phrasing_ops: 1
  slug: mediacaption-api-balance-api
- baseURL: https://api.mediacaption.io/v1
  baseurl_source: declared
  description: Async job status and item result endpoints.
  name: MediaCaption API Jobs API
  phrasing_intents:
  - id: createBulkTranscriptJob
    intent: Look up public YouTube transcripts in bulk
    question: How do I get public transcripts for a batch of YouTube videos at once?
  - id: getJob
    intent: Check a bulk transcript job
    question: Has my bulk transcript job finished?
  phrasing_ops: 2
  slug: mediacaption-api-jobs-api
- baseURL: https://api.mediacaption.io/v1
  baseurl_source: declared
  description: Retained transcript lookup endpoints.
  name: MediaCaption API Transcriptions API
  phrasing_intents:
  - id: createCloudTranscription
    intent: Transcribe a media file in cloud storage
    question: How do I get a transcript of a video already in my cloud storage?
  - id: getTranscription
    intent: Get a retained transcription
    question: Has my transcription finished, and where is the text?
  phrasing_ops: 2
  slug: mediacaption-api-transcriptions-api
- baseURL: https://api.mediacaption.io/v1
  baseurl_source: declared
  description: Synchronous and async public YouTube transcript endpoints.
  name: MediaCaption API Transcripts API
  phrasing_intents:
  - id: createTranscript
    intent: Fetch a public YouTube transcript
    question: How do I get the transcript of a public YouTube video?
  - id: createBulkTranscriptJob
    intent: Start a bulk YouTube transcript job
    question: Can I fetch transcripts for many public videos in one job?
  phrasing_ops: 2
  slug: mediacaption-api-transcripts-api
- baseURL: https://api.mediacaption.io/v1
  baseurl_source: declared
  description: Multipart media upload and AI transcription endpoints.
  name: MediaCaption API Uploads API
  phrasing_intents:
  - id: createUpload
    intent: Start a media upload and reserve credits
    question: How do I pre-reserve transcription credits before uploading a long audio file?
  - id: getUpload
    intent: Check a media upload's status
    question: Has my uploaded media finished transcription yet?
  - id: cancelUpload
    intent: Cancel a media upload before processing
    question: Can I cancel a media upload before it starts processing?
  - id: createUploadPartUrl
    intent: Get a signed URL to upload a media part
    question: How do I upload a large file in parts to a media upload?
  - id: completeUpload
    intent: Finish a multipart upload and start transcription
    question: How do I finish uploading all parts of a media file and start transcription?
  - id: resumeUpload
    intent: Resume a media upload after adding credits
    question: My media upload failed because I ran out of credits; can I add more and retry?
  phrasing_ops: 6
  slug: mediacaption-api-uploads-api
- baseURL: https://api.mediacaption.io/v1
  baseurl_source: declared
  description: Authenticated account endpoints.
  name: MediaCaption API User API
  phrasing_intents:
  - id: getUser
    intent: Get my account and subscription
    question: Which subscription plan am I on?
  phrasing_ops: 1
  slug: mediacaption-api-user-api
- baseURL: https://api.mediacaption.io/v1
  baseurl_source: declared
  description: Job-level webhook event contracts.
  name: MediaCaption API Webhooks API
  slug: mediacaption-api-webhooks-api
artifact_total: 37
asyncapis:
- description: ''
  name: Mediacaption Api Webhooks
  slug: mediacaption-api-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/mediacaption-api/agentic-access/mediacaption-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mediacaption-api-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mediacaption-api/finops/mediacaption-api-finops.yml
  title: ''
  type: FinOps
  url: finops/mediacaption-api-finops.yml
- group: design
  href: https://artifacts.apis.io/mediacaption-api/rules/mediacaption-api-rules.yml
  title: ''
  type: Spectral
  url: rules/mediacaption-api-rules.yml
- group: design
  href: https://artifacts.apis.io/mediacaption-api/json-ld/mediacaption-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mediacaption-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/mediacaption-api/vocabulary/mediacaption-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mediacaption-api-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/mediacaption-api/hosts/mediacaption-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mediacaption-api-hosts.yml
- group: other
  href: https://artifacts.apis.io/mediacaption-api/vendors/mediacaption-api-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mediacaption-api-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.mediacaption.io/
- group: other
  href: https://artifacts.apis.io/mediacaption-api/overlays/mediacaption-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mediacaption-api-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://mediacaption.io
- group: auth
  href: https://artifacts.apis.io/mediacaption-api/security/mediacaption-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mediacaption-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mediacaption-api/authentication/mediacaption-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mediacaption-api-authentication.yml
- group: agent
  href: https://artifacts.apis.io/mediacaption-api/well-known/mediacaption-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mediacaption-api-well-known.yml
- group: design
  href: https://artifacts.apis.io/mediacaption-api/asyncapi/mediacaption-api-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mediacaption-api-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/mediacaption-api/mcp/mediacaption-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mediacaption-api-mcp.yml
- group: design
  href: https://artifacts.apis.io/mediacaption-api/conformance/mediacaption-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mediacaption-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/mediacaption-api/errors/mediacaption-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mediacaption-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mediacaption-api/lifecycle/mediacaption-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mediacaption-api-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/mediacaption-api/changelog/mediacaption-api-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mediacaption-api-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.mediacaption.io/docs/changelog
- group: design
  href: https://artifacts.apis.io/mediacaption-api/conventions/mediacaption-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mediacaption-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/mediacaption-api/data-model/mediacaption-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mediacaption-api-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/mediacaption-api/plans/mediacaption-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mediacaption-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mediacaption-api/rate-limits/mediacaption-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mediacaption-api-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/mediacaption-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mediacaption.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.mediacaption.io/report
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mediacaption.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mediacaption.io/privacy
- group: commercial
  href: https://artifacts.apis.io/mediacaption-api/terms/mediacaption-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mediacaption-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mediacaption-api/privacy/mediacaption-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mediacaption-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mediacaption-api/eligibility/mediacaption-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mediacaption-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mediacaption-api/ai-preferences/mediacaption-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mediacaption-api-ai-preferences.yml
created: '2026-07-18'
description: A credit-billed REST API for retrieving public YouTube transcripts, with single and bulk transcript jobs, job-level webhooks, and AI transcription/translation capabilities. Backed by a public OpenAPI 3.1 contract with bearer/X-API-Key authentication.
finops:
- has_sources: true
  method: derived
  name: MediaCaption API Finops
  primary_unit: credit pack
  service_category: ''
  slug: mediacaption-api-finops
  template: false
image: https://www.mediacaption.io/android-chrome-512x512.png
json_schemas:
- name: BalanceResponse
  property_count: 1
  slug: mediacaption-api-balance-response
- name: BulkTranscriptAcceptedResponse
  property_count: 5
  slug: mediacaption-api-bulk-transcript-accepted-response
- name: BulkTranscriptRequest
  property_count: 2
  slug: mediacaption-api-bulk-transcript-request
- name: CloudTranscriptionAcceptedResponse
  property_count: 7
  slug: mediacaption-api-cloud-transcription-accepted-response
- name: CloudTranscriptionRequest
  property_count: 2
  slug: mediacaption-api-cloud-transcription-request
- name: Job
  property_count: 15
  slug: mediacaption-api-job
- name: TranscriptRequest
  property_count: 3
  slug: mediacaption-api-transcript-request
- name: TranscriptResponse
  property_count: 8
  slug: mediacaption-api-transcript-response
- name: Transcription
  property_count: 11
  slug: mediacaption-api-transcription
- name: UploadCompleteRequest
  property_count: 1
  slug: mediacaption-api-upload-complete-request
- name: UploadCreatedResponse
  property_count: 8
  slug: mediacaption-api-upload-created-response
- name: UploadOperationResponse
  property_count: 4
  slug: mediacaption-api-upload-operation-response
- name: UploadPartUrlResponse
  property_count: 3
  slug: mediacaption-api-upload-part-url-response
- name: UploadRequest
  property_count: 4
  slug: mediacaption-api-upload-request
- name: UploadStatusResponse
  property_count: 14
  slug: mediacaption-api-upload-status-response
- name: UserResponse
  property_count: 1
  slug: mediacaption-api-user-response
jsonld:
- class_count: 32
  name: Mediacaption Api Context
  property_count: 67
  slug: mediacaption-api-context
layout: provider
mcp_servers:
- description: Media Caption ships no MCP server — no hosted endpoint, no stdio package, no MCP mention anywhere in the docs, and a web search finds only unaffiliated third-party YouTube-caption servers. This is a c
  name: MediaCaption API MCP Server
  slug: mediacaption-api-mcp-yml
modified: '2026-09-03'
name: MediaCaption API
nav: Providers
network: true
overview: 'MediaCaption API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Balance API, Jobs API, Transcriptions API, and 4 more. Tagged areas include YouTube, Transcription, Captions, Subtitles, and Video.


  The MediaCaption API catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MediaCaption API''s developer surface includes documentation, authentication, changelog, pricing, support, and 28 more developer resources.'
plans:
- name: MediaCaption API Plans Pricing
  plan_count: 5
  slug: mediacaption-api-plans-pricing
- name: MediaCaption API Price Estimates
  plan_count: 0
  slug: mediacaption-api-price-estimates
random_paper: 21
rate_limits:
- limit_count: 4
  name: MediaCaption API Rate Limits
  slug: mediacaption-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: MediaCaption API API Rules
  rule_count: 68
  severity_counts:
    error: 65
    hint: 0
    info: 2
    warn: 1
  slug: mediacaption-api-rules
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.81
  coverage:
    artifact_dirs: 39
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 82.2
    developer_ergonomics: 45.9
    discoverability: 60.7
    operational_transparency: 50.0
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 85.7
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mediacaption-api/mediacaption-api-2026-08-07T172332.png
security:
- kind: authentication
  name: MediaCaption API Authentication
  slug: mediacaption-api-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: MediaCaption API Domain Security
  slug: mediacaption-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: bulk-transcripts
  slug: mediacaption-api-bulk-transcripts
  url: https://artifacts.apis.io/mediacaption-api/skills/mediacaption-api-bulk-transcripts.md
- name: fetch-youtube-transcript
  slug: mediacaption-api-fetch-youtube-transcript
  url: https://artifacts.apis.io/mediacaption-api/skills/mediacaption-api-fetch-youtube-transcript.md
- name: upload-and-transcribe
  slug: mediacaption-api-upload-and-transcribe
  url: https://artifacts.apis.io/mediacaption-api/skills/mediacaption-api-upload-and-transcribe.md
slug: mediacaption-api
tags:
- YouTube
- Transcription
- Captions
- Subtitles
- Video
- REST
- OpenAPI
- Webhook
- Speech-to-Text
- Media
- Developer Tools
website: https://mediacaption.io
---
