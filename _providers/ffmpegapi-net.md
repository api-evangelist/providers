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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: ffmpegapi-net Agentic Access
  operation_count: 25
  slug: ffmpegapi-net-agentic-access
  summary_line: 25 operations · 22 acting
api_count: 1
apis:
- baseURL: https://ffmpegapi.net
  baseurl_source: declared
  description: The Add API from ffmpegapi-net — 2 operation(s) for add.
  name: ffmpegapi-net Add API
  phrasing_intents:
  - id: addWatermark
    intent: Overlay a watermark image on a video
    question: How do I put a logo watermark on a video without installing FFmpeg?
  - id: addSubtitles
    intent: Burn ASS subtitles into a video
    question: How do I burn ASS subtitles into a video?
  phrasing_ops: 2
  slug: ffmpegapi-net-add-api
- baseURL: https://ffmpegapi.net
  baseurl_source: declared
  description: The AI API from ffmpegapi-net — 1 operation(s) for ai.
  name: ffmpegapi-net AI API
  phrasing_intents:
  - id: addTiktokCaptions
    intent: Add TikTok-style captions to a video
    question: How do I get TikTok-style captions with word timestamps on a video?
  phrasing_ops: 1
  slug: ffmpegapi-net-ai-api
- baseURL: https://ffmpegapi.net
  baseurl_source: declared
  description: The Compress API from ffmpegapi-net — 1 operation(s) for compress.
  name: ffmpegapi-net Compress API
  phrasing_intents:
  - id: compressVideo
    intent: Compress a video to H.264 MP4
    question: How do I shrink a large video file to a smaller MP4?
  phrasing_ops: 1
  slug: ffmpegapi-net-compress-api
- baseURL: https://ffmpegapi.net
  baseurl_source: declared
  description: The Convert API from ffmpegapi-net — 2 operation(s) for convert.
  name: ffmpegapi-net Convert API
  phrasing_intents:
  - id: convertToVertical
    intent: Convert a horizontal video to vertical
    question: How do I turn a landscape video into a vertical one for mobile?
  - id: convertVideoToGif
    intent: Encode a video as an animated GIF
    question: How do I turn a video into an animated GIF?
  phrasing_ops: 2
  slug: ffmpegapi-net-convert-api
- baseURL: https://ffmpegapi.net
  baseurl_source: declared
  description: The Endless API from ffmpegapi-net — 1 operation(s) for endless.
  name: ffmpegapi-net Endless API
  phrasing_intents:
  - id: endlessLoop
    intent: Loop a video to a target duration
    question: How do I stretch a short video to a specific length by repeating it?
  phrasing_ops: 1
  slug: ffmpegapi-net-endless-api
- baseURL: https://ffmpegapi.net
  baseurl_source: declared
  description: The Extract API from ffmpegapi-net — 1 operation(s) for extract.
  name: ffmpegapi-net Extract API
  phrasing_intents:
  - id: extractAudioMp3
    intent: Extract a video's audio as MP3
    question: How do I pull the audio track out of a video and get an MP3 file?
  phrasing_ops: 1
  slug: ffmpegapi-net-extract-api
- baseURL: https://ffmpegapi.net
  baseurl_source: declared
  description: The Get API from ffmpegapi-net — 2 operation(s) for get.
  name: ffmpegapi-net Get API
  phrasing_intents:
  - id: getFirstFrameImage
    intent: Extract the first frame of a video as a JPEG
    question: How do I get a still image of the very first frame of a video?
  - id: getLastFrameImage
    intent: Extract the last frame of a video as JPEG
    question: How do I grab a still image of a video's final frame without installing FFmpeg?
  phrasing_ops: 2
  slug: ffmpegapi-net-get-api
- baseURL: https://ffmpegapi.net
  baseurl_source: declared
  description: The Image API from ffmpegapi-net — 1 operation(s) for image.
  name: ffmpegapi-net Image API
  phrasing_intents:
  - id: mergeImageAudio
    intent: Create an MP4 video from image and audio pairs
    question: How do I turn a series of images and matching audio clips into a video?
  phrasing_ops: 1
  slug: ffmpegapi-net-image-api
- baseURL: https://ffmpegapi.net
  baseurl_source: declared
  description: The Jobs API from ffmpegapi-net — 1 operation(s) for jobs.
  name: ffmpegapi-net Jobs API
  phrasing_intents:
  - id: getJobStatus
    intent: Check a queued media job's status
    question: Has my queued media job finished processing?
  phrasing_ops: 1
  slug: ffmpegapi-net-jobs-api
- baseURL: https://ffmpegapi.net
  baseurl_source: declared
  description: The Neonvideo API from ffmpegapi-net — 1 operation(s) for neonvideo.
  name: ffmpegapi-net Neonvideo API
  phrasing_intents:
  - id: neonvideoMergeVideos
    intent: Concatenate videos with an optional outro
    question: How do I join several videos together into one?
  phrasing_ops: 1
  slug: ffmpegapi-net-neonvideo-api
- baseURL: https://ffmpegapi.net
  baseurl_source: declared
  description: The Picture API from ffmpegapi-net — 1 operation(s) for picture.
  name: ffmpegapi-net Picture API
  phrasing_intents:
  - id: pictureInPicture
    intent: Overlay one video on another
    question: How do I put a small video in the corner of a main video?
  phrasing_ops: 1
  slug: ffmpegapi-net-picture-api
- baseURL: https://ffmpegapi.net
  baseurl_source: declared
  description: The Split API from ffmpegapi-net — 4 operation(s) for split.
  name: ffmpegapi-net Split API
  phrasing_intents:
  - id: splitAudio
    intent: Split an audio file into equal parts
    question: How do I split an audio file into a fixed number of equal-length parts?
  - id: splitAudioSegments
    intent: Create fixed-duration audio segments
    question: How do I chop an audio file into 30-second chunks?
  - id: splitAudioTime
    intent: Extract an audio range by millisecond timestamps
    question: How do I extract the audio between two timestamps in milliseconds?
  - id: splitVideo
    intent: Split a video at a given time
    question: How do I split a video at a specific second?
  phrasing_ops: 4
  slug: ffmpegapi-net-split-api
- baseURL: https://ffmpegapi.net
  baseurl_source: declared
  description: The Text API from ffmpegapi-net — 1 operation(s) for text.
  name: ffmpegapi-net Text API
  phrasing_intents:
  - id: addTextOverlayCaptions
    intent: Render text lines as timed captions on a video
    question: How do I add captions to a video so each line appears for a set number of seconds?
  phrasing_ops: 1
  slug: ffmpegapi-net-text-api
- baseURL: https://ffmpegapi.net
  baseurl_source: declared
  description: The TikTok API from ffmpegapi-net — 1 operation(s) for tiktok.
  name: ffmpegapi-net Tik Tok API
  phrasing_intents:
  - id: convertToTiktokPortrait
    intent: Convert a video to 9:16 TikTok portrait
    question: How do I turn a landscape video into full-bleed 1080x1920 TikTok portrait?
  phrasing_ops: 1
  slug: ffmpegapi-net-tiktok-api
- baseURL: https://ffmpegapi.net
  baseurl_source: declared
  description: The Trim API from ffmpegapi-net — 2 operation(s) for trim.
  name: ffmpegapi-net Trim API
  phrasing_intents:
  - id: trimAudio
    intent: Trim an audio clip to a length
    question: How do I shorten a long audio file to a specific number of seconds?
  - id: trimVideo
    intent: Extract a video segment by start and end time
    question: How do I pull a clip out of a long video by start and end times?
  phrasing_ops: 2
  slug: ffmpegapi-net-trim-api
- baseURL: https://ffmpegapi.net
  baseurl_source: declared
  description: The Video API from ffmpegapi-net — 2 operation(s) for video.
  name: ffmpegapi-net Video API
  phrasing_intents:
  - id: mergeVideos
    intent: Concatenate videos into one MP4
    question: How do I join several videos into a single MP4?
  - id: videoLoop
    intent: Loop a video a set number of times
    question: How do I repeat a video over and over?
  phrasing_ops: 2
  slug: ffmpegapi-net-video-api
- baseURL: https://ffmpegapi.net
  baseurl_source: declared
  description: The YouTube API from ffmpegapi-net — 1 operation(s) for youtube.
  name: ffmpegapi-net YouTube API
  phrasing_intents:
  - id: youtubeToMp4
    intent: Get an MP4 download link for a YouTube video
    question: How do I turn a YouTube video into a downloadable MP4?
  phrasing_ops: 1
  slug: ffmpegapi-net-youtube-api
artifact_total: 34
common:
- group: agent
  href: https://artifacts.apis.io/ffmpegapi-net/agentic-access/ffmpegapi-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ffmpegapi-net-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ffmpegapi-net/plans/ffmpegapi-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ffmpegapi-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ffmpegapi-net/rules/ffmpegapi-net-rules.yml
  title: ''
  type: Spectral
  url: rules/ffmpegapi-net-rules.yml
- group: design
  href: https://artifacts.apis.io/ffmpegapi-net/json-ld/ffmpegapi-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ffmpegapi-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/ffmpegapi-net/vocabulary/ffmpegapi-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ffmpegapi-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ffmpegapi-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ffmpegapi-net/data-model/ffmpegapi-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ffmpegapi-net-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ffmpegapi-net/authentication/ffmpegapi-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ffmpegapi-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/ffmpegapi-net/errors/ffmpegapi-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ffmpegapi-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ffmpegapi-net/conformance/ffmpegapi-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ffmpegapi-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ffmpegapi-net/llms/ffmpegapi-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ffmpegapi-net-llms.txt
- group: build
  href: https://artifacts.apis.io/ffmpegapi-net/mcp/ffmpegapi-net-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ffmpegapi-net-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ffmpegapi-net/mcp/ffmpegapi-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ffmpegapi-net-mcp.yml
- group: other
  href: https://artifacts.apis.io/ffmpegapi-net/hosts/ffmpegapi-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ffmpegapi-net-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://ffmpegapi.net/auth/login
- group: auth
  href: https://artifacts.apis.io/ffmpegapi-net/security/ffmpegapi-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ffmpegapi-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ffmpegapi.net/
- group: docs
  title: ''
  type: Documentation
  url: https://ffmpegapi.net/docs
- group: docs
  title: ''
  type: APIReference
  url: https://ffmpegapi.net/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://ffmpegapi.net/docs
- group: operate
  title: ''
  type: Support
  url: https://ffmpegapi.net/contact
- group: company
  title: ''
  type: Blog
  url: https://ffmpegapi.net/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ffmpegapi.net/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ffmpegapi.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ffmpegapi.net/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hifarrer/ffmpegapi-agent-docs
- group: commercial
  href: https://artifacts.apis.io/ffmpegapi-net/terms/ffmpegapi-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ffmpegapi-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ffmpegapi-net/privacy/ffmpegapi-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ffmpegapi-net-privacy-policy.yml
created: '2026-10-30'
description: FFMPEG API provides a professional video processing and automation service built on FFmpeg. Developers can merge videos, add subtitles, convert formats, split audio, and automate editing tasks via a fast, reliable, and scalable API with flexible pricing plans. The platform offers REST endpoints, detailed documentation, and SDKs to integrate video workflows into applications efficiently.
finops:
- has_sources: true
  method: derived
  name: ffmpegapi-net Finops
  primary_unit: subscription
  service_category: ''
  slug: ffmpegapi-net-finops
  template: false
image: https://ffmpegapi.net/static/og-image.jpg
json_schemas:
- name: AsyncJobResponse
  property_count: 6
  slug: ffmpegapi-net-async-job-response
- name: CompressVideoResponse
  property_count: 8
  slug: ffmpegapi-net-compress-video-response
- name: EndlessLoopResponse
  property_count: 9
  slug: ffmpegapi-net-endless-loop-response
- name: FileOutputResponse
  property_count: 4
  slug: ffmpegapi-net-file-output-response
- name: JobStatusResponse
  property_count: 14
  slug: ffmpegapi-net-job-status-response
- name: SplitAudioSegmentsResponse
  property_count: 5
  slug: ffmpegapi-net-split-audio-segments-response
- name: SplitVideoResponse
  property_count: 3
  slug: ffmpegapi-net-split-video-response
jsonld:
- class_count: 13
  name: Ffmpegapi Net Context
  property_count: 39
  slug: ffmpegapi-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ffmpegapi.net requiring an API key.
  name: ffmpegapi-net MCP Server
  slug: ffmpegapi-net-mcp-yml
modified: '2026-10-30'
name: ffmpegapi-net
nav: Providers
network: true
overview: 'ffmpegapi-net publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Add API, AI API, Compress API, and 14 more. Tagged areas include Company, Video, Processing, Automation, and FFmpeg.


  The ffmpegapi-net catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ffmpegapi-net''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: ffmpegapi-net Plans Pricing
  plan_count: 4
  slug: ffmpegapi-net-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: ffmpegapi-net Rate Limits
  slug: ffmpegapi-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: ffmpegapi-net API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: ffmpegapi-net-rules
score:
  band: strong
  composite: 55.4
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
    base: 55.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.38
  coverage:
    artifact_dirs: 39
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 52.8
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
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
screenshot: https://apis.io/screenshots/ffmpegapi-net/ffmpegapi-net-2026-11-03T131948.png
security:
- kind: authentication
  name: ffmpegapi-net Authentication
  slug: ffmpegapi-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ffmpegapi-net Domain Security
  slug: ffmpegapi-net-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: merge-image-audio
  slug: ffmpegapi-net-merge-image-audio
  url: https://artifacts.apis.io/ffmpegapi-net/skills/ffmpegapi-net-merge-image-audio.md
slug: ffmpegapi-net
tags:
- Company
- Video
- Processing
- Automation
- FFmpeg
website: https://ffmpegapi.net/
---
