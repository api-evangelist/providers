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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 5
  name: VideoSDK Agentic Access
  operation_count: 36
  slug: videosdk-agentic-access
  summary_line: 36 operations · 16 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.videosdk.live
  baseurl_source: declared
  description: HLS live streaming and playback management.
  name: VideoSDK HLS Streaming API
  slug: videosdk-hls-streaming-api
- baseURL: https://api.videosdk.live
  baseurl_source: declared
  description: Per-participant recording management.
  name: VideoSDK Participant Recordings API
  slug: videosdk-participant-recordings-api
- baseURL: https://api.videosdk.live
  baseurl_source: declared
  description: Start, stop, and manage meeting recordings.
  name: VideoSDK Recordings API
  slug: videosdk-recordings-api
- baseURL: https://api.videosdk.live
  baseurl_source: declared
  description: Manage meeting rooms.
  name: VideoSDK Rooms API
  slug: videosdk-rooms-api
- baseURL: https://api.videosdk.live
  baseurl_source: declared
  description: RTMP live streaming to external platforms.
  name: VideoSDK RTMP Streaming API
  slug: videosdk-rtmp-streaming-api
- baseURL: https://api.videosdk.live
  baseurl_source: declared
  description: Manage and query meeting sessions and participants.
  name: VideoSDK Sessions API
  slug: videosdk-sessions-api
- baseURL: https://api.videosdk.live
  baseurl_source: declared
  description: Per-track and composite recording management.
  name: VideoSDK Track Recordings API
  slug: videosdk-track-recordings-api
artifact_total: 34
collections:
- collection_type: open
  name: VideoSDK Real-Time Communication HLS Streaming API
  slug: open-videosdk-hls-streaming-api
- collection_type: open
  name: VideoSDK Real-Time Communication HLS Streaming Participant Recordings API
  slug: open-videosdk-participant-recordings-api
- collection_type: open
  name: VideoSDK Real-Time Communication HLS Streaming Recordings API
  slug: open-videosdk-recordings-api
- collection_type: open
  name: VideoSDK Real-Time Communication HLS Streaming Rooms API
  slug: open-videosdk-rooms-api
- collection_type: open
  name: VideoSDK Real-Time Communication HLS Streaming RTMP Streaming API
  slug: open-videosdk-rtmp-streaming-api
- collection_type: open
  name: VideoSDK Real-Time Communication HLS Streaming Sessions API
  slug: open-videosdk-sessions-api
- collection_type: open
  name: VideoSDK Real-Time Communication HLS Streaming Track Recordings API
  slug: open-videosdk-track-recordings-api
common:
- group: other
  href: https://artifacts.apis.io/videosdk/capabilities/videosdk-capability-edges.yml
  title: VideoSDK Business Capability Map
  type: CapabilityMap
  url: capabilities/videosdk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/videosdk/agentic-access/videosdk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/videosdk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/videosdk/security/videosdk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/videosdk-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/videosdk/security/videosdk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/videosdk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/videosdk/security/videosdk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/videosdk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/videosdk/authentication/videosdk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/videosdk-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.videosdk.live
- group: docs
  title: ''
  type: Documentation
  url: https://docs.videosdk.live
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/videosdk-live
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/video-sdk
- group: other
  title: ''
  type: X
  url: https://x.com/video_sdk
- group: company
  title: ''
  type: Blog
  url: https://www.videosdk.live/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.videosdk.live/pricing
- group: commercial
  href: https://artifacts.apis.io/videosdk/plans/videosdk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/videosdk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/videosdk/rate-limits/videosdk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/videosdk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/videosdk/finops/videosdk-finops.yml
  title: ''
  type: FinOps
  url: finops/videosdk-finops.yml
- group: other
  href: https://artifacts.apis.io/videosdk/compliance/videosdk-compliance.yml
  title: ''
  type: Attestations
  url: compliance/videosdk-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/videosdk-live/skills
created: '2026-06-13'
description: Real-time voice, video, and AI agent platform for developers. VideoSDK provides REST and WebSocket APIs for building video conferencing, live streaming, interactive broadcast applications, and real-time AI agent integrations with SDKs for JavaScript, React, Flutter, React Native, Android, and iOS.
examples:
- key_count: 4
  name: Create Room
  slug: create-room
- key_count: 4
  name: Fetch Sessions
  slug: fetch-sessions
- key_count: 4
  name: Start Hls Stream
  slug: start-hls-stream
- key_count: 4
  name: Start Recording
  slug: start-recording
- key_count: 4
  name: Start Rtmp Livestream
  slug: start-rtmp-livestream
finops:
- has_sources: false
  method: generated
  name: VideoSDK Finops
  primary_unit: ''
  service_category: ''
  slug: videosdk-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/videosdk.png
json_schemas:
- name: HlsStream
  property_count: 8
  slug: hls-stream
- name: Participant
  property_count: 3
  slug: participant
- name: Recording
  property_count: 8
  slug: recording
- name: Room
  property_count: 8
  slug: room
- name: Session
  property_count: 7
  slug: session
jsonld:
- class_count: 7
  name: Videosdk Context
  property_count: 50
  slug: videosdk-context
layout: provider
modified: '2026-06-13'
name: VideoSDK
nav: Providers
network: true
overview: 'VideoSDK publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including HLS Streaming API, Participant Recordings API, Recordings API, and 4 more. Tagged areas include Video, Audio, WebRTC, Real-Time Communication, and Live Streaming.


  The VideoSDK catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VideoSDK''s developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: VideoSDK Plans Pricing
  plan_count: 3
  slug: videosdk-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: VideoSDK Rate Limits
  slug: videosdk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: VideoSDK — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: videosdk-jsonschema-spectral-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.48
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 62.8
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 38.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/videosdk/videosdk-2026-06-20T201124.png
security:
- kind: authentication
  name: VideoSDK Authentication
  slug: videosdk-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: VideoSDK Domain Security
  slug: videosdk-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: VideoSDK Vulnerability Disclosure
  slug: videosdk-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: VideoSDK Trust Center
  slug: videosdk-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: videosdk
tags:
- Video
- Audio
- WebRTC
- Real-Time Communication
- Live Streaming
- HLS
- RTMP
- AI Agents
- Video Conferencing
- WebSocket
website: https://www.videosdk.live
---
