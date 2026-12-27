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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
- acting_count: 13
  human_in_the_loop: 0
  name: ffmpeg-micro-com Agentic Access
  operation_count: 21
  slug: ffmpeg-micro-com-agentic-access
  summary_line: 21 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.ffmpeg-micro.com
  baseurl_source: declared
  description: The Blueprints API from ffmpeg-micro-com — 3 operation(s) for blueprints.
  name: ffmpeg-micro-com Blueprints API
  phrasing_intents:
  - id: postV1BlueprintsBySlugRuns
    intent: Start a recipe pipeline run
    question: How do I generate a viral short from a video URL?
  - id: getV1BlueprintsRunsById
    intent: Poll a recipe pipeline run
    question: Has my recipe run finished yet?
  - id: postV1BlueprintsRunsByIdContinue
    intent: Resume a captioned video run
    question: How do I finish a caption-video run after editing the transcript?
  phrasing_ops: 3
  slug: ffmpeg-micro-com-blueprints-api
- baseURL: https://api.ffmpeg-micro.com
  baseurl_source: declared
  description: The Ffprobe API from ffmpeg-micro-com — 1 operation(s) for ffprobe.
  name: ffmpeg-micro-com Ffprobe API
  phrasing_intents:
  - id: postV1Ffprobe
    intent: Read an uploaded file's media details
    question: How do I get the duration and codecs of a file I uploaded?
  phrasing_ops: 1
  slug: ffmpeg-micro-com-ffprobe-api
- baseURL: https://api.ffmpeg-micro.com
  baseurl_source: declared
  description: The Generate API from ffmpeg-micro-com — 6 operation(s) for generate.
  name: ffmpeg-micro-com Generate API
  phrasing_intents:
  - id: postV1GenerateScenes
    intent: Split a script into scenes
    question: How do I break a long narration script into scenes?
  - id: postV1GenerateTranslate
    intent: Translate scene narrations
    question: Can I translate a list of scene narrations into another language?
  - id: postV1GenerateImage
    intent: Generate an image from a prompt
    question: How do I generate an image from a text prompt?
  - id: postV1GenerateSpeech
    intent: Generate speech from text
    question: How do I turn a script into narration audio?
  - id: postV1GenerateAnimate
    intent: Animate an image into a video
    question: How do I turn a still image into a short animated video?
  - id: getV1GenerateAnimateById
    intent: Check an animation render
    question: Has my animated video finished rendering?
  phrasing_ops: 6
  slug: ffmpeg-micro-com-generate-api
- baseURL: https://api.ffmpeg-micro.com
  baseurl_source: declared
  description: The Transcodes API from ffmpeg-micro-com — 4 operation(s) for transcodes.
  name: ffmpeg-micro-com Transcodes API
  phrasing_intents:
  - id: postV1Transcodes
    intent: Transcode or compose videos
    question: How do I turn a long video into a shorter one at a lower quality?
  - id: getV1Transcodes
    intent: List my transcode jobs
    question: Which of my video transcodes are still pending?
  - id: getV1TranscodesById
    intent: Get a transcode job
    question: Has my transcode finished yet?
  - id: patchV1TranscodesByIdCancel
    intent: Cancel a transcode job
    question: Can I stop a video that's still processing?
  - id: getV1TranscodesByIdDownload
    intent: Download a completed transcode
    question: How do I download the output of a finished transcode?
  phrasing_ops: 5
  slug: ffmpeg-micro-com-transcodes-api
- baseURL: https://api.ffmpeg-micro.com
  baseurl_source: declared
  description: The Transcribe API from ffmpeg-micro-com — 3 operation(s) for transcribe.
  name: ffmpeg-micro-com Transcribe API
  phrasing_intents:
  - id: postV1Transcribe
    intent: Transcribe audio to SRT
    question: How do I turn a podcast audio file into a subtitle file?
  - id: getV1TranscribeById
    intent: Check a transcription job
    question: Has my audio transcription finished yet?
  - id: getV1TranscribeByIdDownload
    intent: Download a transcription SRT
    question: Where do I download the subtitles after transcription?
  phrasing_ops: 3
  slug: ffmpeg-micro-com-transcribe-api
- baseURL: https://api.ffmpeg-micro.com
  baseurl_source: declared
  description: The Transcribes API from ffmpeg-micro-com — 1 operation(s) for transcribes.
  name: ffmpeg-micro-com Transcribes API
  phrasing_intents:
  - id: getV1Transcribes
    intent: List my transcription jobs
    question: Which transcription jobs have I submitted?
  phrasing_ops: 1
  slug: ffmpeg-micro-com-transcribes-api
- baseURL: https://api.ffmpeg-micro.com
  baseurl_source: declared
  description: The Upload API from ffmpeg-micro-com — 2 operation(s) for upload.
  name: ffmpeg-micro-com Upload API
  phrasing_intents:
  - id: postV1UploadPresignedUrl
    intent: Get a presigned URL to upload a file
    question: How do I upload a video file so I can transcode it later?
  - id: postV1UploadConfirm
    intent: Confirm a file was uploaded
    question: How do I tell the service my file upload finished?
  phrasing_ops: 2
  slug: ffmpeg-micro-com-upload-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/ffmpeg-micro-com/capabilities/ffmpeg-micro-com-capability-edges.yml
  title: ffmpeg-micro-com Business Capability Map
  type: CapabilityMap
  url: capabilities/ffmpeg-micro-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ffmpeg-micro-com/agentic-access/ffmpeg-micro-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ffmpeg-micro-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ffmpeg-micro-com/plans/ffmpeg-micro-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ffmpeg-micro-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ffmpeg-micro-com/rules/ffmpeg-micro-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ffmpeg-micro-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ffmpeg-micro-com/json-ld/ffmpeg-micro-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ffmpeg-micro-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ffmpeg-micro-com/vocabulary/ffmpeg-micro-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ffmpeg-micro-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ffmpeg-micro-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ffmpeg-micro-com/data-model/ffmpeg-micro-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ffmpeg-micro-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ffmpeg-micro-com/authentication/ffmpeg-micro-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ffmpeg-micro-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ffmpeg-micro-com/errors/ffmpeg-micro-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ffmpeg-micro-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ffmpeg-micro-com/conformance/ffmpeg-micro-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ffmpeg-micro-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ffmpeg-micro-com/llms/ffmpeg-micro-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ffmpeg-micro-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ffmpeg-micro-com/well-known/ffmpeg-micro-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ffmpeg-micro-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ffmpeg-micro-com/hosts/ffmpeg-micro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ffmpeg-micro-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ffmpeg-micro-com/vendors/ffmpeg-micro-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ffmpeg-micro-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/ffmpeg-micro-com/packages/ffmpeg-micro-com-packages.yml
  title: ''
  type: SDKs
  url: packages/ffmpeg-micro-com-packages.yml
- group: build
  href: https://artifacts.apis.io/ffmpeg-micro-com/packages/ffmpeg-micro-com-packages.yml
  title: ''
  type: Packages
  url: packages/ffmpeg-micro-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ffmpeg-micro.com/legal/terms
- group: start
  title: ''
  type: Sandbox
  url: https://www.ffmpeg-micro.com/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ffmpeg-micro.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/ffmpeg-micro-com/security/ffmpeg-micro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ffmpeg-micro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ffmpeg-micro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ffmpeg-micro.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ffmpeg-micro.com/auth/signup
- group: operate
  title: ''
  type: Support
  url: https://www.ffmpeg-micro.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.ffmpeg-micro.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ffmpeg-micro
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ffmpeg-micro.com/pricing
- group: commercial
  href: https://artifacts.apis.io/ffmpeg-micro-com/terms/ffmpeg-micro-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ffmpeg-micro-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ffmpeg-micro-com/privacy/ffmpeg-micro-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ffmpeg-micro-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ffmpeg-micro-com/eligibility/ffmpeg-micro-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ffmpeg-micro-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ffmpeg-micro-com/data-license/ffmpeg-micro-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ffmpeg-micro-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ffmpeg-micro/ffmpeg-micro-mcp
created: '2026-10-30'
description: FFmpeg Micro provides a hosted REST API that brings the power of FFmpeg video processing to developers at scale. Users can upload media, transcode to various formats, add captions, and generate short-form video content without managing any servers or installing FFmpeg themselves. The service integrates with popular automation platforms such as n8n, Make, and Zapier, and offers a simple HTTP interface with pay‑per‑use pricing. It targets content creators, marketers, and developers who need to automate video creation, editing, and repurposing workflows.
finops:
- has_sources: true
  method: derived
  name: ffmpeg-micro-com Finops
  primary_unit: ''
  service_category: ''
  slug: ffmpeg-micro-com-finops
  template: true
image: https://www.ffmpeg-micro.com/og-image.jpg
json_schemas:
- name: CreateTranscodeRequest
  property_count: 5
  slug: ffmpeg-micro-com-create-transcode-request
- name: CreateTranscribeRequest
  property_count: 3
  slug: ffmpeg-micro-com-create-transcribe-request
- name: GenerateImageRequest
  property_count: 5
  slug: ffmpeg-micro-com-generate-image-request
- name: MediaMetadata
  property_count: 10
  slug: ffmpeg-micro-com-media-metadata
- name: Transcode
  property_count: 22
  slug: ffmpeg-micro-com-transcode
- name: Transcribe
  property_count: 19
  slug: ffmpeg-micro-com-transcribe
jsonld:
- class_count: 26
  name: Ffmpeg Micro Com Context
  property_count: 75
  slug: ffmpeg-micro-com-context
layout: provider
modified: '2026-10-30'
name: ffmpeg-micro-com
nav: Providers
network: true
overview: 'ffmpeg-micro-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Blueprints API, Ffprobe API, Generate API, and 4 more. Tagged areas include Video, Automation, FFmpeg, Cloud, and Media Processing.


  The ffmpeg-micro-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ffmpeg-micro-com''s developer surface includes authentication, sandbox, documentation, getting-started guide, support, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: ffmpeg-micro-com Plans Pricing
  plan_count: 3
  slug: ffmpeg-micro-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: ffmpeg-micro-com Rate Limits
  slug: ffmpeg-micro-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: ffmpeg-micro-com API Rules
  rule_count: 12
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 0
  slug: ffmpeg-micro-com-rules
score:
  band: developing
  composite: 51.9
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
    base: 52.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.89
  coverage:
    artifact_dirs: 44
    catalog_earned: 74.0
    catalog_earned_first_party: 12.0
    catalog_gap: 41.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 19.7
    contract_quality: 68.1
    developer_ergonomics: 59.8
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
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
screenshot: https://apis.io/screenshots/ffmpeg-micro-com/ffmpeg-micro-com-2026-11-03T131945.png
security:
- kind: authentication
  name: ffmpeg-micro-com Authentication
  slug: ffmpeg-micro-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ffmpeg-micro-com Domain Security
  slug: ffmpeg-micro-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ffmpeg-micro-com
tags:
- Video
- Automation
- FFmpeg
- Cloud
- Media Processing
website: https://ffmpeg-micro.com/
---
