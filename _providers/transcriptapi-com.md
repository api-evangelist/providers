---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    pagination_ratio: partial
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
  score: 53.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: transcriptapi-com Agentic Access
  operation_count: 27
  slug: transcriptapi-com-agentic-access
  summary_line: 27 operations · 8 acting
api_count: 1
apis:
- baseURL: https://transcriptapi.com
  baseurl_source: declared
  description: 'Size up a channel and pull everything it publishes: subscriber and video counts, uploads, Shorts, live streams, playlists, community posts, sections, and available tabs, from any @handle, URL, or chan'
  name: transcriptapi-com YouTube channel API
  phrasing_intents:
  - id: resolve_channel_api_v2_youtube_channel_resolve_get
    intent: Resolve a channel handle to its UC ID
    question: How do I turn a YouTube @handle into its UC... channel ID?
  - id: channel_info_api_v2_youtube_channel_info_get
    intent: Get a channel's profile and identity
    question: What is a channel's title, handle and subscriber count?
  - id: channel_playlists_api_v2_youtube_channel_playlists_get
    intent: List a channel's playlists
    question: Which playlists does a channel have?
  - id: channel_posts_api_v2_youtube_channel_posts_get
    intent: List a channel's community posts
    question: What community posts has a channel published?
  - id: channel_sections_api_v2_youtube_channel_sections_get
    intent: Get a channel's curated sections
    question: What videos and playlists does a channel feature on its home page?
  - id: channel_search_api_v2_youtube_channel_search_get
    intent: Search videos within a channel
    question: How do I search a channel's videos by keyword?
  - id: channel_videos_api_v2_youtube_channel_videos_get
    intent: List a channel's videos
    question: What videos has a channel uploaded?
  - id: channel_latest_api_v2_youtube_channel_latest_get
    intent: Get the latest 15 videos from a channel
    question: What are the 15 most recent videos from a channel?
  phrasing_ops: 8
  slug: transcriptapi-com-youtube-channel-api
- baseURL: https://transcriptapi.com
  baseurl_source: declared
  description: 'Walk every video in a playlist, paginated: a full course, season, or collection, ready to process.'
  name: transcriptapi-com YouTube playlist API
  phrasing_intents:
  - id: playlist_videos_api_v2_youtube_playlist_videos_get
    intent: List videos in a YouTube playlist
    question: How do I get the videos in a YouTube playlist?
  phrasing_ops: 1
  slug: transcriptapi-com-youtube-playlist-api
- baseURL: https://transcriptapi.com
  baseurl_source: declared
  description: 'Find the videos, channels, playlists, or movies worth processing: search a topic, then filter by popularity, upload date, or duration to build a work queue.'
  name: transcriptapi-com YouTube search API
  phrasing_intents:
  - id: search_api_v2_youtube_search_get
    intent: Search YouTube videos and channels
    question: How do I search YouTube videos by keyword and sort them by views?
  phrasing_ops: 1
  slug: transcriptapi-com-youtube-search-api
- baseURL: https://transcriptapi.com
  baseurl_source: declared
  description: Pull any video's transcript by URL or 11-character ID, with or without timestamps, as JSON or text. Check available languages first, then pull the exact track.
  name: transcriptapi-com YouTube transcript API
  phrasing_intents:
  - id: get_transcript_v2_api_v2_youtube_transcript_get
    intent: Get a YouTube video's transcript
    question: How do I get the transcript of a YouTube video with timestamps?
  - id: get_video_info_v2_api_v2_youtube_info_get
    intent: List a video's transcript languages
    question: Which languages are available for a video's transcript?
  phrasing_ops: 2
  slug: transcriptapi-com-youtube-transcript-api
- baseURL: https://transcriptapi.com
  baseurl_source: declared
  description: 'Get a video''s stats and context without transcribing: view and like counts, publish date, the full description with its links extracted, and related videos. Add include=details for duration, category,'
  name: transcriptapi-com YouTube video API
  phrasing_intents:
  - id: get_video_metadata_api_v2_youtube_video_metadata_get
    intent: Get a YouTube video's metadata
    question: How many views and likes does a video have?
  phrasing_ops: 1
  slug: transcriptapi-com-youtube-video-api
- description: The Auth API from transcriptapi-com, for auth.
  name: transcriptapi-com Auth API
  phrasing_intents:
  - id: login_auth_login_post
    intent: Log in to Transcript API
    question: How do I authenticate against Transcript API with a JWT?
  phrasing_ops: 1
  slug: transcriptapi-com-auth-api
- description: The Channels API from transcriptapi-com, for channels.
  name: transcriptapi-com Channels API
  phrasing_intents:
  - id: channel_videos_channel_videos_get
    intent: List a channel's videos
    question: What videos has a YouTube channel uploaded?
  - id: channel_search_channel_search_get
    intent: Search a channel's videos
    question: Can I search a YouTube channel's videos by keyword?
  phrasing_ops: 2
  slug: transcriptapi-com-channels-api
- description: The Health API from transcriptapi-com, for health.
  name: transcriptapi-com Health API
  phrasing_intents:
  - id: health_health_get
    intent: Check the transcript service health
    question: Is the transcript extraction service up?
  phrasing_ops: 1
  slug: transcriptapi-com-health-api
- description: The Playlists API from transcriptapi-com, for playlists.
  name: transcriptapi-com Playlists API
  phrasing_intents:
  - id: get_playlist_playlist_get
    intent: Get a YouTube playlist
    question: What videos are in a YouTube playlist?
  phrasing_ops: 1
  slug: transcriptapi-com-playlists-api
- description: The Public tools API from transcriptapi-com, for public tools.
  name: transcriptapi-com Public tools API
  phrasing_intents:
  - id: tool_transcript_tool_transcript_post
    intent: Get a transcript for a video
    question: Can I get a transcript of a YouTube video by its URL?
  - id: tool_channel_tool_channel_post
    intent: List a channel's videos
    question: How do I get the latest videos from a YouTube channel?
  - id: tool_playlist_tool_playlist_post
    intent: List a playlist's videos
    question: Can I get the videos in a YouTube playlist?
  - id: tool_translate_tool_translate_post
    intent: Translate a video transcript
    question: Can I translate a video's transcript into another language?
  - id: tool_summarize_tool_summarize_post
    intent: Summarize a video transcript
    question: Can I get a short summary of a video's transcript?
  phrasing_ops: 5
  slug: transcriptapi-com-public-tools-api
- description: The Search API from transcriptapi-com, for search.
  name: transcriptapi-com Search API
  phrasing_intents:
  - id: search_search_get
    intent: Search videos by keyword
    question: How do I find videos about a given topic?
  phrasing_ops: 1
  slug: transcriptapi-com-search-api
- description: The Transcripts API from transcriptapi-com, for transcripts.
  name: transcriptapi-com Transcripts API
  phrasing_intents:
  - id: get_transcript_transcript_get
    intent: Get a video's transcript
    question: Can I pull the transcript of a YouTube video in a specific language?
  phrasing_ops: 1
  slug: transcriptapi-com-transcripts-api
- description: The Webhooks API from transcriptapi-com, for webhooks.
  name: transcriptapi-com Webhooks API
  phrasing_intents:
  - id: subscribe_channel_subscribe_post
    intent: Subscribe a channel to a webhook
    question: How do I get webhook notifications when a new video is posted to a channel?
  - id: unsubscribe_channel_subscribe_delete
    intent: Unsubscribe a channel from a webhook
    question: How do I stop webhook notifications for a channel?
  phrasing_ops: 2
  slug: transcriptapi-com-webhooks-api
artifact_total: 33
common:
- group: agent
  href: https://artifacts.apis.io/transcriptapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/transcriptapi-com/agentic-access/transcriptapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/transcriptapi-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/transcriptapi-com/rules/transcriptapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/transcriptapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/transcriptapi-com/json-ld/transcriptapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/transcriptapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/transcriptapi-com/vocabulary/transcriptapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/transcriptapi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/transcriptapi-com/data-model/transcriptapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/transcriptapi-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/transcriptapi-com/authentication/transcriptapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transcriptapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/transcriptapi-com/errors/transcriptapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/transcriptapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/transcriptapi-com/conformance/transcriptapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transcriptapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/transcriptapi-com/llms/transcriptapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transcriptapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/transcriptapi-com/well-known/transcriptapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transcriptapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/transcriptapi-com/hosts/transcriptapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transcriptapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/transcriptapi-com/vendors/transcriptapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/transcriptapi-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://transcriptapi.com/swagger
- group: auth
  href: https://artifacts.apis.io/transcriptapi-com/security/transcriptapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transcriptapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transcriptapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://transcriptapi.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://transcriptapi.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://transcriptapi.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://transcriptapi.com/docs/getting-started/python/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transcriptapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transcriptapi.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://transcriptapi.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://transcriptapi.com/signup
- group: commercial
  href: https://artifacts.apis.io/transcriptapi-com/terms/transcriptapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/transcriptapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/transcriptapi-com/privacy/transcriptapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/transcriptapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/transcriptapi-com/eligibility/transcriptapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/transcriptapi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/transcriptapi-com/ai-preferences/transcriptapi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/transcriptapi-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/transcriptapi-com/data-license/transcriptapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/transcriptapi-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://transcriptapi.com/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://transcriptapi.com/openapi.json
  - status: 401
    url: https://transcriptapi.com/mcp
  - status: 200
    url: https://transcriptapi.com/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: TranscriptAPI provides a YouTube Transcript API with search, channel and playlist capabilities. It offers REST endpoints to retrieve video transcripts, search across videos, browse channels, and extract playlists, supporting both standard API access and YouTube MCP integration. The service processes over 15 million transcripts monthly, serving a large developer community with reliable, low-latency responses.
image: https://transcriptapi.com/brand/youtube-transcript-api-og.png
json_schemas:
- name: APITranscriptResponseV2
  property_count: 6
  slug: transcriptapi-com-apitranscript-response-v2
- name: VideoInfoResponse
  property_count: 3
  slug: transcriptapi-com-app-api-v2-youtube-schemas-video-info-response
- name: VideoInfoResponse
  property_count: 13
  slug: transcriptapi-com-app-api-v2-youtube-schemas-youtube-video-info-response
- name: ChannelInfoResponse
  property_count: 13
  slug: transcriptapi-com-channel-info-response
- name: ChannelRequest
  property_count: 2
  slug: transcriptapi-com-channel-request
- name: PlaylistRequest
  property_count: 2
  slug: transcriptapi-com-playlist-request
- name: PlaylistVideosResponse
  property_count: 4
  slug: transcriptapi-com-playlist-videos-response
- name: SearchResponse
  property_count: 4
  slug: transcriptapi-com-search-response
- name: SubscribeRequest
  property_count: 2
  slug: transcriptapi-com-subscribe-request
- name: SummarizeRequest
  property_count: 2
  slug: transcriptapi-com-summarize-request
- name: TranscriptRequest
  property_count: 3
  slug: transcriptapi-com-transcript-request
- name: TranslateRequest
  property_count: 3
  slug: transcriptapi-com-translate-request
jsonld:
- class_count: 42
  name: Transcriptapi Com Context
  property_count: 106
  slug: transcriptapi-com-context
layout: provider
modified: '2026-10-31'
name: transcriptapi-com
nav: Providers
network: true
overview: 'transcriptapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including YouTube channel API, YouTube playlist API, YouTube search API, and 10 more. Tagged areas include Transcripts, YouTube API, Search, and Content Extraction.


  The transcriptapi-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  transcriptapi-com''s developer surface includes authentication, API reference, documentation, engineering blog, pricing, getting-started guide, signup flow, and 23 more developer resources.'
plans:
- name: transcriptapi-com Plans Pricing
  plan_count: 0
  slug: transcriptapi-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: transcriptapi-com Rate Limits
  slug: transcriptapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: transcriptapi-com API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: transcriptapi-com-rules
score:
  band: developing
  composite: 44.8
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
    base: 44.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.82
  coverage:
    artifact_dirs: 38
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 67.2
    developer_ergonomics: 43.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 41.7
      derived: 0
      marker_coverage: 0.0
      total: 13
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
screenshot: https://apis.io/screenshots/transcriptapi-com/transcriptapi-com-2026-11-03T145025.png
security:
- kind: authentication
  name: transcriptapi-com Authentication
  slug: transcriptapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: transcriptapi-com Domain Security
  slug: transcriptapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: get-transcript
  slug: transcriptapi-com-get-transcript
  url: https://artifacts.apis.io/transcriptapi-com/skills/transcriptapi-com-get-transcript.md
slug: transcriptapi-com
tags:
- Transcripts
- YouTube API
- Search
- Content Extraction
website: https://transcriptapi.com/
---
