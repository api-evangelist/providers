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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Sonix Agentic Access
  operation_count: 22
  slug: sonix-agentic-access
  summary_line: 22 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.sonix.ai/v1
  baseurl_source: declared
  description: Generate summaries, chapters, sentiment, and entity analysis from transcripts.
  name: Sonix AI Analysis API
  phrasing_intents:
  - id: createSummarization
    intent: Run AI analysis on a transcript
    question: Can I get a summary, chapters and sentiment analysis of a transcript?
  - id: getSummarization
    intent: Get an AI analysis result
    question: Has my AI analysis job finished?
  phrasing_ops: 2
  slug: sonix-ai-analysis-api
- baseURL: https://api.sonix.ai/v1
  baseurl_source: declared
  description: Export transcripts as subtitles, captions, documents, and media burn-ins.
  name: Sonix Exports API
  phrasing_intents:
  - id: createMediaExport
    intent: Export media as MP3, WAV or MP4
    question: How do I get a plain audio or video file of my media without the transcript?
  - id: getMediaExport
    intent: Check a media export job
    question: Has my media export finished and where do I download it?
  - id: getTranscriptSrt
    intent: Export a transcript as SRT
    question: Can I download the transcript as an SRT subtitle file?
  - id: getTranscriptVtt
    intent: Export a transcript as WebVTT
    question: Is there a WebVTT caption file of my transcript?
  - id: getTranscriptJson
    intent: Export a transcript as JSON
    question: Can I get the transcript with word-level timings and confidence scores as JSON?
  - id: splitTranscript
    intent: Split a transcript into subtitles
    question: How do I split a long transcript into shorter subtitle lines?
  - id: createVideoBurnIn
    intent: Burn subtitles into a video
    question: Can I get a video with the transcript burned into the picture?
  - id: getVideoBurnIn
    intent: Check a video burn-in job
    question: Has my burned-in video finished and where do I download it?
  phrasing_ops: 8
  slug: sonix-exports-api
- baseURL: https://api.sonix.ai/v1
  baseurl_source: declared
  description: Organize media into folders.
  name: Sonix Folders API
  phrasing_intents:
  - id: listFolders
    intent: List transcription folders
    question: Which folders do I have to organize my media?
  - id: createFolder
    intent: Create a folder for media
    question: How do I create a folder to organize my audio and video files?
  - id: updateFolder
    intent: Rename a folder
    question: Can I rename an existing folder?
  phrasing_ops: 3
  slug: sonix-folders-api
- baseURL: https://api.sonix.ai/v1
  baseurl_source: declared
  description: Upload and manage audio and video media files for transcription.
  name: Sonix Media API
  phrasing_intents:
  - id: listMedia
    intent: List media files for transcription
    question: Which audio and video files have I uploaded for transcription?
  - id: createMedia
    intent: Upload audio or video for transcription
    question: How do I upload a local audio file so Sonix can transcribe it?
  - id: getMedia
    intent: Check a media file's transcription status
    question: Has my uploaded audio file finished being transcribed yet?
  - id: updateMedia
    intent: Rename or relabel a media file
    question: Can I rename an audio file I already uploaded?
  - id: deleteMedia
    intent: Permanently delete a media file and transcript
    question: How do I permanently remove an audio file and its transcript?
  phrasing_ops: 5
  slug: sonix-media-api
- baseURL: https://api.sonix.ai/v1
  baseurl_source: declared
  description: Retrieve and edit transcripts produced from media.
  name: Sonix Transcripts API
  phrasing_intents:
  - id: getTranscript
    intent: Get a media file's transcript
    question: How do I get the plain text transcript of a media file?
  - id: updateTranscript
    intent: Edit a media file's transcript
    question: Can I correct the transcript of a media file after it's processed?
  phrasing_ops: 2
  slug: sonix-transcripts-api
- baseURL: https://api.sonix.ai/v1
  baseurl_source: declared
  description: Translate a completed transcript into another language.
  name: Sonix Translations API
  phrasing_intents:
  - id: createTranslation
    intent: Translate a transcript into another language
    question: How do I translate a completed transcript into Spanish?
  - id: getTranslation
    intent: Check a translation's status
    question: Has the translation of my media into French finished?
  phrasing_ops: 2
  slug: sonix-translations-api
artifact_total: 21
collections:
- collection_type: open
  name: Sonix AI Analysis API
  slug: open-sonix-ai-analysis-api
- collection_type: open
  name: Sonix AI Analysis Exports API
  slug: open-sonix-exports-api
- collection_type: open
  name: Sonix AI Analysis Folders API
  slug: open-sonix-folders-api
- collection_type: open
  name: Sonix AI Analysis Media API
  slug: open-sonix-media-api
- collection_type: open
  name: Sonix AI Analysis Transcripts API
  slug: open-sonix-transcripts-api
- collection_type: open
  name: Sonix AI Analysis Translations API
  slug: open-sonix-translations-api
- collection_type: open
  name: Sonix API
  slug: open-sonix
common:
- group: auth
  href: https://artifacts.apis.io/sonix/security/sonix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonix-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://sonix.ai/pricing
- group: other
  href: https://artifacts.apis.io/sonix/capabilities/sonix-capability-edges.yml
  title: Sonix Business Capability Map
  type: CapabilityMap
  url: capabilities/sonix-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sonix/agentic-access/sonix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sonix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sonix/authentication/sonix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sonix-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sonix-ai
- group: company
  title: ''
  type: Website
  url: https://sonix.ai
- group: docs
  title: ''
  type: Documentation
  url: https://sonix.ai/docs/api
- group: commercial
  href: https://artifacts.apis.io/sonix/plans/sonix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sonix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sonix/rate-limits/sonix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sonix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sonix/finops/sonix-finops.yml
  title: ''
  type: FinOps
  url: finops/sonix-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://sonix.ai/resources
created: '2026-07-11'
description: Sonix is an AI-powered platform for automated audio and video transcription, subtitles, and translation. It transcribes in 54+ languages with speaker labels and word-level timestamps, translates transcripts into 55+ languages, generates subtitles and captions (SRT, VTT, TXT, JSON, DOCX, PDF), and runs AI analysis (summaries, chapters, sentiment, entities). The Sonix REST API - available to subscribers - lets developers upload media, poll transcription status, retrieve and edit transcripts, export subtitles, and translate, all authorized with a Bearer API key against https://api.sonix.ai/v1.
finops:
- has_sources: true
  method: generated
  name: Sonix Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: sonix-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sonix.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.sonix.ai over HTTP.
  name: Sonix MCP Server
  slug: sonix
modified: '2026-07-11'
name: Sonix
nav: Providers
network: true
overview: 'Sonix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including AI Analysis API, Exports API, Folders API, and 3 more. Tagged areas include Audio Transcription, Transcription, Speech-to-Text, Subtitles, and Captions.


  The Sonix catalog on APIs.io includes 1 Spectral governance ruleset.


  Sonix''s developer surface includes pricing, authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Sonix Plans Pricing
  plan_count: 8
  slug: sonix-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 6
  name: Sonix Rate Limits
  slug: sonix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Sonix API Rules
  rule_count: 64
  severity_counts:
    error: 58
    hint: 0
    info: 4
    warn: 2
  slug: sonix-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.84
  coverage:
    artifact_dirs: 20
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 58.4
    developer_ergonomics: 31.4
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sonix/sonix-2026-09-02T160215.png
security:
- kind: authentication
  name: Sonix Authentication
  slug: sonix-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sonix Domain Security
  slug: sonix-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sonix
tags:
- Audio Transcription
- Transcription
- Speech-to-Text
- Subtitles
- Captions
- Translation
- Artificial Intelligence
- Media
website: https://sonix.ai
---
