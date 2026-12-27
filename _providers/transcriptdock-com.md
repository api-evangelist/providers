---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: derived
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 3
  name: transcriptdock-com Agentic Access
  operation_count: 66
  slug: transcriptdock-com-agentic-access
  summary_line: 66 operations · 36 acting · 3 human-in-the-loop
api_count: 13
apis:
- baseURL: https://transcriptdock.com
  baseurl_source: declared
  description: The App API from transcriptdock-com — 1 operation(s) for app.
  name: transcriptdock-com App API
  phrasing_intents:
  - id: post_app_billing_portal
    intent: Open the customer billing portal
    question: How does a customer change their subscription or payment method?
  phrasing_ops: 1
  slug: transcriptdock-com-app-api
- baseURL: https://transcriptdock.com
  baseurl_source: declared
  description: The Batches API from transcriptdock-com — 2 operation(s) for batches.
  name: transcriptdock-com Batches API
  phrasing_intents:
  - id: post_v1_batches
    intent: Transcribe many videos in one batch
    question: How do I send a batch of videos for transcription at once?
  - id: get_v1_batches_id
    intent: Check a batch's transcription status
    question: Has my batch of videos finished transcribing?
  phrasing_ops: 2
  slug: transcriptdock-com-batches-api
- baseURL: https://transcriptdock.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Capabilities API from transcriptdock-com — 1 operation(s) for capabilities.
  name: transcriptdock-com Capabilities API
  phrasing_intents:
  - id: get_v1_capabilities
    intent: List what my API key can do
    question: What capabilities does my TranscriptDock API key have?
  phrasing_ops: 1
  slug: transcriptdock-com-capabilities-api
- baseURL: https://transcriptdock.com
  baseurl_source: declared
  description: The Jobs API from transcriptdock-com — 4 operation(s) for jobs.
  name: transcriptdock-com Jobs API
  phrasing_intents:
  - id: get_v1_jobs
    intent: List transcription jobs
    question: What transcription jobs have I run?
  - id: post_v1_jobs
    intent: Submit a transcription job
    question: How do I send a file to be transcribed?
  - id: get_v1_jobs_id
    intent: Check a transcription job's status
    question: Has my transcription finished?
  - id: post_v1_jobs_id_cancel
    intent: Cancel a queued transcription job
    question: Can I cancel a transcription job that is still waiting?
  - id: post_v1_jobs_id_retry
    intent: Retry a failed transcription job
    question: Can I retry a transcription job that failed?
  phrasing_ops: 5
  slug: transcriptdock-com-jobs-api
- baseURL: https://transcriptdock.com
  baseurl_source: declared
  description: The Language Discoveries API from transcriptdock-com — 2 operation(s) for language discoveries.
  name: transcriptdock-com Language Discoveries API
  phrasing_intents:
  - id: post_v1_language_discoveries
    intent: List languages in a YouTube video's captions
    question: Which languages are available in a YouTube video's captions?
  - id: get_v1_language_discoveries_id
    intent: Get a language discovery result
    question: What languages were discovered for a video?
  phrasing_ops: 2
  slug: transcriptdock-com-language-discoveries-api
- baseURL: https://transcriptdock.com
  baseurl_source: declared
  description: The Llms API from transcriptdock-com — 1 operation(s) for llms.
  name: transcriptdock-com Llms API
  phrasing_intents:
  - id: get_llms_txt
    intent: Read the short index of TranscriptDock
    question: What is TranscriptDock, and where are the main docs?
  phrasing_ops: 1
  slug: transcriptdock-com-llms-api
- baseURL: https://transcriptdock.com
  baseurl_source: declared
  description: The Llms Full API from transcriptdock-com — 1 operation(s) for llms full.
  name: transcriptdock-com Llms Full API
  phrasing_intents:
  - id: get_llms_full_txt
    intent: Get the full LLM reference as plain text
    question: Can I get the whole LLM reference and MCP pages as one plain text file?
  phrasing_ops: 1
  slug: transcriptdock-com-llms-full-api
- baseURL: https://transcriptdock.com
  baseurl_source: declared
  description: The Transcripts API from transcriptdock-com — 1 operation(s) for transcripts.
  name: transcriptdock-com Transcripts API
  phrasing_intents:
  - id: delete_v1_transcripts_id
    intent: Delete a transcript
    question: How do I delete a transcript?
  - id: get_v1_transcripts_id
    intent: Get a transcript as JSON
    question: How do I download a transcript as JSON?
  phrasing_ops: 2
  slug: transcriptdock-com-transcripts-api
- baseURL: https://transcriptdock.com
  baseurl_source: declared
  description: The Uploads API from transcriptdock-com — 2 operation(s) for uploads.
  name: transcriptdock-com Uploads API
  phrasing_intents:
  - id: post_v1_uploads
    intent: Get a URL to upload a file
    question: How do I get a presigned URL to upload a file?
  - id: post_v1_uploads_id_complete
    intent: Mark an upload as finished
    question: How do I tell TranscriptDock the upload is done?
  phrasing_ops: 2
  slug: transcriptdock-com-uploads-api
- baseURL: https://transcriptdock.com
  baseurl_source: declared
  description: The Usage API from transcriptdock-com — 1 operation(s) for usage.
  name: transcriptdock-com Usage API
  phrasing_intents:
  - id: get_v1_usage
    intent: Check my credit balance and plan
    question: How many transcript credits do I have left on my plan?
  phrasing_ops: 1
  slug: transcriptdock-com-usage-api
- baseURL: https://transcriptdock.com
  baseurl_source: declared
  description: The Video Discoveries API from transcriptdock-com — 2 operation(s) for video discoveries.
  name: transcriptdock-com Video Discoveries API
  phrasing_intents:
  - id: post_v1_video_discoveries
    intent: Search or list videos from a channel or playlist
    question: How do I find videos from a YouTube channel or playlist?
  - id: get_v1_video_discoveries_id
    intent: Get a video discovery result
    question: What did a video discovery return for a given ID?
  phrasing_ops: 2
  slug: transcriptdock-com-video-discoveries-api
- baseURL: https://transcriptdock.com
  baseurl_source: declared
  description: The Webhook Endpoints API from transcriptdock-com — 2 operation(s) for webhook endpoints.
  name: transcriptdock-com Webhook Endpoints API
  phrasing_intents:
  - id: get_v1_webhook_endpoints
    intent: List webhook URLs
    question: Which webhook URLs am I currently registered?
  - id: post_v1_webhook_endpoints
    intent: Register a webhook URL
    question: How do I start receiving webhook events for my account?
  - id: delete_v1_webhook_endpoints_id
    intent: Disable a webhook URL
    question: How do I stop receiving webhook events at an endpoint?
  phrasing_ops: 3
  slug: transcriptdock-com-webhook-endpoints-api
- baseURL: https://transcriptdock.com
  baseurl_source: declared
  description: The Webhooks API from transcriptdock-com — 1 operation(s) for webhooks.
  name: transcriptdock-com Webhooks API
  phrasing_intents:
  - id: post_v1_webhooks
    intent: Create a webhook endpoint
    question: How do I get TranscriptDock to send transcript events to my own server?
  phrasing_ops: 1
  slug: transcriptdock-com-webhooks-api
artifact_total: 54
common:
- group: auth
  href: https://artifacts.apis.io/transcriptdock-com/well-known/transcriptdock-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/transcriptdock-com-www-security.txt
- group: agent
  href: https://artifacts.apis.io/transcriptdock-com/agentic-access/transcriptdock-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/transcriptdock-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/transcriptdock-com/rate-limits/transcriptdock-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/transcriptdock-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/transcriptdock-com/plans/transcriptdock-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transcriptdock-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/transcriptdock-com/rules/transcriptdock-com-rules.yml
  title: ''
  type: Spectral
  url: rules/transcriptdock-com-rules.yml
- group: design
  href: https://artifacts.apis.io/transcriptdock-com/json-ld/transcriptdock-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/transcriptdock-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/transcriptdock-com/vocabulary/transcriptdock-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/transcriptdock-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/transcriptdock-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/transcriptdock-com/data-model/transcriptdock-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/transcriptdock-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/transcriptdock-com/changelog/transcriptdock-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/transcriptdock-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/transcriptdock-com/conventions/transcriptdock-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/transcriptdock-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/transcriptdock-com/conventions/transcriptdock-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/transcriptdock-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.transcriptdock.com/docs/contact
- group: auth
  href: https://artifacts.apis.io/transcriptdock-com/authentication/transcriptdock-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transcriptdock-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/transcriptdock-com/conformance/transcriptdock-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transcriptdock-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/transcriptdock-com/llms/transcriptdock-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transcriptdock-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/transcriptdock-com/well-known/transcriptdock-com-transcriptdock-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/transcriptdock-com-transcriptdock-security.txt
- group: auth
  href: https://artifacts.apis.io/transcriptdock-com/well-known/transcriptdock-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/transcriptdock-com-security.txt
- group: agent
  href: https://artifacts.apis.io/transcriptdock-com/well-known/transcriptdock-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transcriptdock-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/transcriptdock-com/hosts/transcriptdock-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transcriptdock-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/transcriptdock-com/vendors/transcriptdock-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/transcriptdock-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/transcriptdock-com/packages/transcriptdock-com-packages.yml
  title: ''
  type: SDKs
  url: packages/transcriptdock-com-packages.yml
- group: build
  href: https://artifacts.apis.io/transcriptdock-com/packages/transcriptdock-com-packages.yml
  title: ''
  type: Packages
  url: packages/transcriptdock-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.transcriptdock.com/docs/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://www.transcriptdock.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.transcriptdock.com/docs/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.transcriptdock.com/dashboard/developer
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.transcriptdock.com/docs/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://www.transcriptdock.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.transcriptdock.com/docs/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TranscriptDock
- group: auth
  href: https://artifacts.apis.io/transcriptdock-com/security/transcriptdock-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/transcriptdock-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/transcriptdock-com/security/transcriptdock-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transcriptdock-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transcriptdock.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.transcriptdock.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.transcriptdock.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.transcriptdock.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.transcriptdock.com/login
- group: commercial
  href: https://artifacts.apis.io/transcriptdock-com/terms/transcriptdock-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/transcriptdock-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/transcriptdock-com/privacy/transcriptdock-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/transcriptdock-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/transcriptdock-com/eligibility/transcriptdock-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/transcriptdock-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/transcriptdock-com/ai-preferences/transcriptdock-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/transcriptdock-com-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/transcriptdock/instagram-transcript-api
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/transcriptdock/tiktok-transcript-api
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/transcriptdock/youtube-transcript-api
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/transcriptdock/transcriptdock-api
created: '2026-10-31'
description: Transcript Dock provides a public Video Transcript API for YouTube and TikTok, allowing developers to extract video captions with precise segment timing. The API returns captions in JSON, SRT, VTT, or plain text formats, and offers 50 free credits per month for testing. It aims to simplify integration of video transcripts into applications.
finops:
- has_sources: true
  method: derived
  name: transcriptdock-com Finops
  primary_unit: ''
  service_category: ''
  slug: transcriptdock-com-finops
  template: true
image: https://www.transcriptdock.com/og.jpg
json_schemas:
- name: GetLlmsFullTxtResponse
  property_count: 1
  slug: transcriptdock-com-get-llms-full-txt-response
- name: GetLlmsTxtResponse
  property_count: 1
  slug: transcriptdock-com-get-llms-txt-response
- name: GetV1BatchesIdResponse
  property_count: 3
  slug: transcriptdock-com-get-v1-batches-id-response
- name: GetV1CapabilitiesResponse
  property_count: 16
  slug: transcriptdock-com-get-v1-capabilities-response
- name: GetV1JobsIdResponse
  property_count: 9
  slug: transcriptdock-com-get-v1-jobs-id-response
- name: GetV1JobsResponse
  property_count: 9
  slug: transcriptdock-com-get-v1-jobs-response
- name: GetV1LanguageDiscoveriesIdResponse
  property_count: 4
  slug: transcriptdock-com-get-v1-language-discoveries-id-response
- name: GetV1TranscriptsIdResponse
  property_count: 12
  slug: transcriptdock-com-get-v1-transcripts-id-response
- name: GetV1UsageResponse
  property_count: 9
  slug: transcriptdock-com-get-v1-usage-response
- name: GetV1VideoDiscoveriesIdResponse
  property_count: 11
  slug: transcriptdock-com-get-v1-video-discoveries-id-response
- name: GetV1WebhookEndpointsResponse
  property_count: 1
  slug: transcriptdock-com-get-v1-webhook-endpoints-response
- name: PostAppBillingPortalResponse
  property_count: 1
  slug: transcriptdock-com-post-app-billing-portal-response
- name: PostV1BatchesRequest
  property_count: 3
  slug: transcriptdock-com-post-v1-batches-request
- name: PostV1BatchesResponse
  property_count: 3
  slug: transcriptdock-com-post-v1-batches-response
- name: PostV1JobsIdCancelResponse
  property_count: 9
  slug: transcriptdock-com-post-v1-jobs-id-cancel-response
- name: PostV1JobsIdRetryResponse
  property_count: 9
  slug: transcriptdock-com-post-v1-jobs-id-retry-response
- name: PostV1LanguageDiscoveriesRequest
  property_count: 1
  slug: transcriptdock-com-post-v1-language-discoveries-request
- name: PostV1LanguageDiscoveriesResponse
  property_count: 4
  slug: transcriptdock-com-post-v1-language-discoveries-response
- name: PostV1UploadsIdCompleteResponse
  property_count: 2
  slug: transcriptdock-com-post-v1-uploads-id-complete-response
- name: PostV1UploadsRequest
  property_count: 3
  slug: transcriptdock-com-post-v1-uploads-request
- name: PostV1UploadsResponse
  property_count: 4
  slug: transcriptdock-com-post-v1-uploads-response
- name: PostV1VideoDiscoveriesRequest
  property_count: 8
  slug: transcriptdock-com-post-v1-video-discoveries-request
- name: PostV1VideoDiscoveriesResponse
  property_count: 11
  slug: transcriptdock-com-post-v1-video-discoveries-response
- name: PostV1WebhookEndpointsRequest
  property_count: 2
  slug: transcriptdock-com-post-v1-webhook-endpoints-request
- name: PostV1WebhookEndpointsResponse
  property_count: 4
  slug: transcriptdock-com-post-v1-webhook-endpoints-response
jsonld:
- class_count: 27
  name: Transcriptdock Com Context
  property_count: 70
  slug: transcriptdock-com-context
layout: provider
modified: '2026-10-31'
name: transcriptdock-com
nav: Providers
network: true
overview: 'transcriptdock-com is listed with 13 APIs on the [APIs.io](https://apis.io/) network, including App API, Batches API, Capabilities API, and 10 more. Tagged areas include Company, Video, Transcript, YouTube, and TikTok.


  The transcriptdock-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  transcriptdock-com''s developer surface includes changelog, authentication, API reference, getting-started guide, documentation, pricing, signup flow, and 39 more developer resources.'
plans:
- name: transcriptdock-com Plans Pricing
  plan_count: 4
  slug: transcriptdock-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
  name: transcriptdock-com Rate Limits
  slug: transcriptdock-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: transcriptdock-com API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: transcriptdock-com-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.3
  coverage:
    artifact_dirs: 36
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 29.2
    developer_ergonomics: 62.1
    discoverability: 89.3
    operational_transparency: 71.4
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 93.8
      derived: 14
      marker_coverage: 87.5
      total: 16
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/transcriptdock-com/transcriptdock-com-2026-11-03T145031.png
security:
- kind: authentication
  name: transcriptdock-com Authentication
  slug: transcriptdock-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: transcriptdock-com Domain Security
  slug: transcriptdock-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: transcriptdock-com Vulnerability Disclosure
  slug: transcriptdock-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 7
skills:
- name: create-batch
  slug: create-batch
  url: https://artifacts.apis.io/transcriptdock-com/skills/create-batch.md
- name: create-job
  slug: create-job
  url: https://artifacts.apis.io/transcriptdock-com/skills/create-job.md
- name: export-transcript
  slug: export-transcript
  url: https://artifacts.apis.io/transcriptdock-com/skills/export-transcript.md
- name: get-batch
  slug: get-batch
  url: https://artifacts.apis.io/transcriptdock-com/skills/get-batch.md
- name: get-job
  slug: get-job
  url: https://artifacts.apis.io/transcriptdock-com/skills/get-job.md
- name: get-transcript
  slug: get-transcript
  url: https://artifacts.apis.io/transcriptdock-com/skills/get-transcript.md
- name: get-capabilities
  slug: transcriptdock-com-getCapabilities
  url: https://artifacts.apis.io/transcriptdock-com/skills/transcriptdock-com-getCapabilities.md
slug: transcriptdock-com
tags:
- Company
- Video
- Transcript
- YouTube
- TikTok
website: https://transcriptdock.com/
---
