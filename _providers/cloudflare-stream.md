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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Cloudflare Stream Agentic Access
  operation_count: 33
  slug: cloudflare-stream-agentic-access
  summary_line: 33 operations · 21 acting
api_count: 1
apis:
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: Account storage usage and viewing analytics.
  name: Cloudflare Stream Analytics API
  phrasing_intents:
  - id: getStorageUsage
    intent: Get Stream storage usage and limit
    question: How many minutes of video are stored in my Stream account?
  phrasing_ops: 1
  slug: cloudflare-stream-analytics-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: Per-language captions and subtitles for a video.
  name: Cloudflare Stream Captions API
  phrasing_intents:
  - id: listCaptions
    intent: List caption languages on a video
    question: Which caption and subtitle languages are available on my video?
  - id: getCaption
    intent: Get a caption entry for one language
    question: What are the details of the captions already uploaded for one language?
  - id: uploadCaption
    intent: Upload a caption file for a language
    question: How do I add a subtitle file for a language to my video?
  - id: deleteCaption
    intent: Delete captions for a language
    question: Can I remove the captions for one language from my video?
  - id: generateCaption
    intent: Generate captions for a language with AI
    question: Can AI transcribe my video into captions automatically?
  - id: getCaptionVtt
    intent: Download captions as WebVTT
    question: Can I download the captions for a language in WebVTT format?
  phrasing_ops: 6
  slug: cloudflare-stream-captions-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: Live inputs receiving RTMPS or SRT broadcasts, plus simulcast outputs.
  name: Cloudflare Stream Live Inputs API
  phrasing_intents:
  - id: listLiveInputs
    intent: List live inputs on an account
    question: Which live inputs are broadcasting on my account?
  - id: createLiveInput
    intent: Create a live input for RTMPS or SRT
    question: How do I create a live input that can receive an RTMPS broadcast?
  - id: getLiveInput
    intent: Get a live input's credentials and status
    question: What RTMPS or SRT credentials does my live input have?
  - id: updateLiveInput
    intent: Update a live input's configuration
    question: Can I change the settings of a live input I already created?
  - id: deleteLiveInput
    intent: Delete a live input
    question: How do I stop and remove a live input?
  - id: listOutputs
    intent: List simulcast outputs on a live input
    question: Which destinations is my live input simulcasting to?
  - id: createOutput
    intent: Restream a live input to another RTMP destination
    question: How do I send my live stream to YouTube or Twitch?
  - id: updateOutput
    intent: Enable or disable a simulcast output
    question: Can I pause a simulcast output without deleting it?
  phrasing_ops: 9
  slug: cloudflare-stream-live-inputs-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: Signing keys and per-video signed playback tokens.
  name: Cloudflare Stream Signed URLs API
  phrasing_intents:
  - id: listSigningKeys
    intent: List Stream signing keys
    question: Which RSA signing keys are available for my Stream account?
  - id: createSigningKey
    intent: Create a Stream signing key
    question: How do I generate a new RSA key to sign Stream URLs?
  - id: deleteSigningKey
    intent: Revoke a Stream signing key
    question: How do I invalidate all Stream tokens made with a key?
  - id: createSignedToken
    intent: Mint a signed URL token for a video
    question: How do I generate a one-hour signed URL for a Stream video?
  phrasing_ops: 4
  slug: cloudflare-stream-signed-urls-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: On-demand video upload, storage, encoding, and management.
  name: Cloudflare Stream Videos API
  phrasing_intents:
  - id: listVideos
    intent: List videos in an account
    question: Which videos are stored in my Stream account?
  - id: uploadVideoTus
    intent: Start a resumable video upload
    question: How do I upload a large video that might be interrupted?
  - id: getVideoDetails
    intent: Get details of one video
    question: What are the details of a single video by its uid?
  - id: editVideo
    intent: Edit a video's metadata
    question: How do I rename a video or change its allowed origins?
  - id: deleteVideo
    intent: Delete a video
    question: How do I remove a video from storage and delivery?
  - id: createDirectUpload
    intent: Create a direct upload URL
    question: How can a client upload a video without my API token?
  - id: copyVideoFromUrl
    intent: Upload a video from a URL
    question: How do I ingest a video from a publicly accessible URL?
  - id: clipVideo
    intent: Clip part of an existing video
    question: Can I create a shorter video from a start and end time of a longer one?
  phrasing_ops: 10
  slug: cloudflare-stream-videos-api
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The single per-account webhook for video processing notifications.
  name: Cloudflare Stream Webhooks API
  phrasing_intents:
  - id: getWebhook
    intent: Get the Stream video webhook
    question: What URL is my account's Stream webhook currently set to?
  - id: createWebhook
    intent: Set the Stream video webhook
    question: How do I get Stream to notify my server when a video finishes processing?
  - id: deleteWebhook
    intent: Delete the Stream video webhook
    question: How do I stop Stream from sending video processing notifications?
  phrasing_ops: 3
  slug: cloudflare-stream-webhooks-api
artifact_total: 21
collections:
- collection_type: open
  name: Cloudflare Stream Analytics API
  slug: open-cloudflare-stream-analytics-api
- collection_type: open
  name: Cloudflare Stream Analytics Captions API
  slug: open-cloudflare-stream-captions-api
- collection_type: open
  name: Cloudflare Stream Analytics Live Inputs API
  slug: open-cloudflare-stream-live-inputs-api
- collection_type: open
  name: Cloudflare Stream Analytics Signed URLs API
  slug: open-cloudflare-stream-signed-urls-api
- collection_type: open
  name: Cloudflare Stream Analytics Videos API
  slug: open-cloudflare-stream-videos-api
- collection_type: open
  name: Cloudflare Stream Analytics Webhooks API
  slug: open-cloudflare-stream-webhooks-api
- collection_type: open
  name: Cloudflare Stream API
  slug: open-cloudflare-stream
common:
- group: other
  href: https://artifacts.apis.io/cloudflare-stream/capabilities/cloudflare-stream-capability-edges.yml
  title: Cloudflare Stream Business Capability Map
  type: CapabilityMap
  url: capabilities/cloudflare-stream-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cloudflare-stream/agentic-access/cloudflare-stream-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudflare-stream-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cloudflare-stream/security/cloudflare-stream-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cloudflare-stream-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cloudflare-stream/security/cloudflare-stream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudflare-stream-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cloudflare-stream/authentication/cloudflare-stream-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudflare-stream-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cloudflare
- group: company
  title: ''
  type: Website
  url: https://www.cloudflare.com/products/cloudflare-stream/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cloudflare.com/stream/
- group: commercial
  href: https://artifacts.apis.io/cloudflare-stream/plans/cloudflare-stream-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudflare-stream-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloudflare-stream/rate-limits/cloudflare-stream-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudflare-stream-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudflare-stream/finops/cloudflare-stream-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudflare-stream-finops.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudflare
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.cloudflare.com/stream/pricing/
- group: company
  title: ''
  type: Blog
  url: https://blog.cloudflare.com/rss/
created: '2026-07-11'
description: Cloudflare Stream is the video streaming, hosting, and live-video product from Cloudflare - a single REST API for uploading, storing, encoding, and delivering on-demand and live video across Cloudflare's global network. It handles direct and TUS resumable uploads, copy-from-URL ingest, live inputs over RTMPS and SRT (with simulcast outputs and WebRTC/WHIP/WHEP beta), a built-in adaptive-bitrate player and HLS/DASH manifests, AI-generated and uploaded captions, signed-URL access control, per-account webhooks, and viewing analytics. This entry documents the Cloudflare Stream product specifically, not the broader Cloudflare platform. The API is served under https://api.cloudflare.com/client/v4/accounts/{account_id}/stream and authenticates with a Bearer API token. Billed at $5 per 1,000 minutes of video stored and $1 per 1,000 minutes delivered.
finops:
- has_sources: true
  method: generated
  name: Cloudflare Stream Finops
  primary_unit: ''
  service_category: Media and Video Streaming
  slug: cloudflare-stream-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloudflare-stream.png
layout: provider
modified: '2026-07-11'
name: Cloudflare Stream
nav: Providers
network: true
overview: 'Cloudflare Stream publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analytics API, Captions API, Live Inputs API, and 3 more. Tagged areas include Video, Streaming, Live Streaming, Media, and Video Hosting.


  The Cloudflare Stream catalog on APIs.io includes 1 Spectral governance ruleset.


  Cloudflare Stream''s developer surface includes authentication, documentation, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Cloudflare Stream Plans Pricing
  plan_count: 3
  slug: cloudflare-stream-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: Cloudflare Stream Rate Limits
  slug: cloudflare-stream-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Cloudflare Stream API Rules
  rule_count: 65
  severity_counts:
    error: 60
    hint: 0
    info: 2
    warn: 3
  slug: cloudflare-stream-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 15.1
      score: 22.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 36.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.89
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 43.0
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 38.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/cloudflare-stream/cloudflare-stream-2026-07-25T205657.png
security:
- kind: authentication
  name: Cloudflare Stream Authentication
  slug: cloudflare-stream-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cloudflare Stream Domain Security
  slug: cloudflare-stream-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cloudflare Stream Vulnerability Disclosure
  slug: cloudflare-stream-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: cloudflare-stream
tags:
- Video
- Streaming
- Live Streaming
- Media
- Video Hosting
- Cloudflare
website: https://www.cloudflare.com/products/cloudflare-stream/
---
