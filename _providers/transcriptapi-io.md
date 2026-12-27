---
access_model:
  confidence: high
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
  - rate-limits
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
    auth_clarity: false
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
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: transcriptapi-io Agentic Access
  operation_count: 22
  slug: transcriptapi-io-agentic-access
  summary_line: 22 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.transcriptapi.io
  baseurl_source: declared
  description: The auth API from transcriptapi-io — 1 operation(s) for auth.
  name: transcriptapi-io Auth API
  phrasing_intents:
  - id: login_auth_login_post
    intent: Log in to Transcript API
    question: How do I authenticate to Transcript API with a JWT?
  phrasing_ops: 1
  slug: transcriptapi-io-auth-api
- baseURL: https://api.transcriptapi.io
  baseurl_source: declared
  description: The Channels API from transcriptapi-io — 2 operation(s) for channels.
  name: transcriptapi-io Channels API
  phrasing_intents:
  - id: channel_videos_channel_videos_get
    intent: List a channel's videos
    question: What videos has a YouTube channel uploaded?
  - id: channel_search_channel_search_get
    intent: Search a channel's videos
    question: Can I search a channel's videos by keyword?
  phrasing_ops: 2
  slug: transcriptapi-io-channels-api
- baseURL: https://api.transcriptapi.io
  baseurl_source: declared
  description: The Health API from transcriptapi-io — 1 operation(s) for health.
  name: transcriptapi-io Health API
  phrasing_intents:
  - id: health_health_get
    intent: Check the transcript service health
    question: Is the transcript API up and responding?
  phrasing_ops: 1
  slug: transcriptapi-io-health-api
- baseURL: https://api.transcriptapi.io
  baseurl_source: declared
  description: The Playlists API from transcriptapi-io — 1 operation(s) for playlists.
  name: transcriptapi-io Playlists API
  phrasing_intents:
  - id: get_playlist_playlist_get
    intent: Get a YouTube playlist
    question: How do I fetch the videos in a YouTube playlist?
  phrasing_ops: 1
  slug: transcriptapi-io-playlists-api
- baseURL: https://api.transcriptapi.io
  baseurl_source: declared
  description: The Public tools API from transcriptapi-io — 5 operation(s) for public tools.
  name: transcriptapi-io Public tools API
  phrasing_intents:
  - id: tool_transcript_tool_transcript_post
    intent: Get a transcript for a YouTube video
    question: How do I pull the transcript out of a YouTube video?
  - id: tool_channel_tool_channel_post
    intent: List a YouTube channel's videos
    question: How do I get the latest videos from a YouTube channel?
  - id: tool_playlist_tool_playlist_post
    intent: List a YouTube playlist's videos
    question: How do I get the videos in a YouTube playlist?
  - id: tool_translate_tool_translate_post
    intent: Translate a video transcript
    question: How do I translate a YouTube transcript into another language?
  - id: tool_summarize_tool_summarize_post
    intent: Summarize a video transcript
    question: How do I get a short summary of a YouTube video?
  phrasing_ops: 5
  slug: transcriptapi-io-public-tools-api
- baseURL: https://api.transcriptapi.io
  baseurl_source: declared
  description: The Search API from transcriptapi-io — 1 operation(s) for search.
  name: transcriptapi-io Search API
  phrasing_intents:
  - id: search_search_get
    intent: Search videos by keyword
    question: How do I find videos that mention a given keyword?
  phrasing_ops: 1
  slug: transcriptapi-io-search-api
- baseURL: https://api.transcriptapi.io
  baseurl_source: declared
  description: The Transcripts API from transcriptapi-io — 1 operation(s) for transcripts.
  name: transcriptapi-io Transcripts API
  phrasing_intents:
  - id: get_transcript_transcript_get
    intent: Get a video transcript
    question: Can I get the transcript for a YouTube video in a specific language?
  phrasing_ops: 1
  slug: transcriptapi-io-transcripts-api
- baseURL: https://api.transcriptapi.io
  baseurl_source: declared
  description: The Webhooks API from transcriptapi-io — 1 operation(s) for webhooks.
  name: transcriptapi-io Webhooks API
  phrasing_intents:
  - id: subscribe_channel_subscribe_post
    intent: Subscribe a webhook to a channel
    question: How do I get webhook notifications when a new video is posted to a channel?
  - id: unsubscribe_channel_subscribe_delete
    intent: Unsubscribe a webhook from a channel
    question: How do I stop webhook notifications for a channel?
  phrasing_ops: 2
  slug: transcriptapi-io-webhooks-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/transcriptapi-io/agentic-access/transcriptapi-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/transcriptapi-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/transcriptapi-io/plans/transcriptapi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transcriptapi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/transcriptapi-io/rules/transcriptapi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/transcriptapi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/transcriptapi-io/json-ld/transcriptapi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/transcriptapi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/transcriptapi-io/vocabulary/transcriptapi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/transcriptapi-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/transcriptapi-io/data-model/transcriptapi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/transcriptapi-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/transcriptapi-io/errors/transcriptapi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/transcriptapi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/transcriptapi-io/conformance/transcriptapi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transcriptapi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/transcriptapi-io/llms/transcriptapi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transcriptapi-io-llms.txt
- group: build
  href: https://artifacts.apis.io/transcriptapi-io/mcp/transcriptapi-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/transcriptapi-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/transcriptapi-io/mcp/transcriptapi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/transcriptapi-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/transcriptapi-io/hosts/transcriptapi-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transcriptapi-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/transcriptapi-io/vendors/transcriptapi-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/transcriptapi-io-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.transcriptapi.io</code
- group: docs
  title: ''
  type: APIReference
  url: https://transcriptapi.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/transcriptapi-io/security/transcriptapi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transcriptapi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transcriptapi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://transcriptapi.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://transcriptapi.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://transcriptapi.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://transcriptapi.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transcriptapi.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transcriptapi.io/privacy
- group: commercial
  href: https://artifacts.apis.io/transcriptapi-io/terms/transcriptapi-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/transcriptapi-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/transcriptapi-io/privacy/transcriptapi-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/transcriptapi-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/transcriptapi-io/eligibility/transcriptapi-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/transcriptapi-io-eligibility.yml
created: '2026-10-31'
description: TranscriptAPI.io provides a simple API to extract, search, and scrape YouTube video transcripts. It offers a unified endpoint to retrieve captions in JSON format, supports multiple languages, and includes features like keyword search and batch processing. The service is designed for developers, data analysts, and businesses needing video content insights without dealing with YouTube’s quota limits. With a free tier and transparent pricing, it enables rapid integration into applications, dashboards, and data pipelines.
json_schemas:
- name: Account
  property_count: 6
  slug: transcriptapi-io-account
- name: ChannelRequest
  property_count: 2
  slug: transcriptapi-io-channel-request
- name: PlaylistRequest
  property_count: 2
  slug: transcriptapi-io-playlist-request
- name: SubscribeRequest
  property_count: 2
  slug: transcriptapi-io-subscribe-request
- name: SummarizeRequest
  property_count: 2
  slug: transcriptapi-io-summarize-request
- name: TranscriptRequest
  property_count: 3
  slug: transcriptapi-io-transcript-request
- name: TranscriptionList
  property_count: 3
  slug: transcriptapi-io-transcription-list
- name: Transcription
  property_count: 16
  slug: transcriptapi-io-transcription
- name: TranslateRequest
  property_count: 3
  slug: transcriptapi-io-translate-request
jsonld:
- class_count: 8
  name: Transcriptapi Io Context
  property_count: 13
  slug: transcriptapi-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.transcriptapi.io requiring an API key.
  name: transcriptapi-io MCP Server
  slug: transcriptapi-io-mcp-yml
modified: '2026-10-31'
name: transcriptapi-io
nav: Providers
network: true
overview: 'transcriptapi-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auth API, Channels API, Health API, and 5 more. Tagged areas include Company, YouTube, Transcripts, and Data.


  The transcriptapi-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  transcriptapi-io''s developer surface includes API reference, documentation, pricing, engineering blog, signup flow, and 21 more developer resources.'
plans:
- name: transcriptapi-io Plans Pricing
  plan_count: 3
  slug: transcriptapi-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: transcriptapi-io Rate Limits
  slug: transcriptapi-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: transcriptapi-io API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 1
  slug: transcriptapi-io-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.38
  coverage:
    artifact_dirs: 34
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 53.2
    developer_ergonomics: 23.3
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/transcriptapi-io/transcriptapi-io-2026-11-03T145026.png
security:
- kind: authentication
  name: transcriptapi-io Authentication
  slug: transcriptapi-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: transcriptapi-io Domain Security
  slug: transcriptapi-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: get-transcript
  slug: transcriptapi-io-get-transcript
  url: https://artifacts.apis.io/transcriptapi-io/skills/transcriptapi-io-get-transcript.md
slug: transcriptapi-io
tags:
- Company
- YouTube
- Transcripts
- Data
website: https://transcriptapi.io/
---
