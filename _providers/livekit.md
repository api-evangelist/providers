---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 26.2
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Server-side Twirp API for managing rooms, participants, tracks, mute/unmute, and metadata.
  name: LiveKit RoomService API
  slug: room-service-api
- description: Record rooms or stream them to RTMP / HLS endpoints; output to S3, GCS, Azure Blob.
  name: LiveKit Egress API
  slug: egress-api
- description: Pull RTMP, SRT, or WHIP streams into LiveKit rooms.
  name: LiveKit Ingress API
  slug: ingress-api
- description: SIP integration for inbound and outbound PSTN calls bridged into LiveKit rooms.
  name: LiveKit SIP (Telephony) API
  slug: sip-api
- baseURL: wss://your-project.livekit.cloud/rtc
  baseurl_source: declared
  description: Bi-directional WebSocket signaling protocol used by LiveKit clients to coordinate WebRTC sessions with the SFU. Clients send `SignalRequest` protobuf messages and receive `SignalResponse` protobuf mes
  name: LiveKit Signaling Protocol (WebSocket)
  slug: signaling-api
- description: Framework and runtime for voice / multimodal AI agents that join LiveKit rooms; integrates with LLM, STT, and TTS providers.
  name: LiveKit Agents API
  slug: agents-api
artifact_total: 15
asyncapis:
- description: AsyncAPI description of LiveKit's signaling WebSocket protocol. LiveKit clients connect to a LiveKit server (Cloud or self-hosted) over a WebSocket at the `/rtc` endpoint. Once connected, the client a
  name: LiveKit Signaling Protocol
  slug: livekit-asyncapi
common:
- group: company
  title: ''
  type: Website
  url: https://livekit.io
- group: auth
  href: https://artifacts.apis.io/livekit/security/livekit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/livekit-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/livekit/security/livekit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/livekit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/livekit/security/livekit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livekit-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/livekitco
- group: start
  title: ''
  type: Portal
  url: https://livekit.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.livekit.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://livekit.io/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/livekit
- group: commercial
  title: ''
  type: License
  url: https://github.com/livekit/livekit/blob/master/LICENSE
- group: commercial
  href: https://artifacts.apis.io/livekit/plans/livekit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/livekit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/livekit/rate-limits/livekit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/livekit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/livekit/finops/livekit-finops.yml
  title: ''
  type: FinOps
  url: finops/livekit-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.livekit.io/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://livekit.io/blog
- group: commercial
  href: https://artifacts.apis.io/livekit/terms/livekit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/livekit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/livekit/compliance/livekit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/livekit-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/livekit/data-license/livekit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/livekit-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/livekit/agent-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://livekit.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://livekit.io/.well-known/skills/index.json
created: '2026-05-08'
description: LiveKit is an open-source WebRTC platform with a managed Cloud offering. APIs cover Rooms, Participants, Tracks, Egress (recording, RTMP), Ingress (RTMP/SRT), SIP (telephony), and Agents (LLM voice agents). The server APIs use Twirp (HTTP+Protobuf); SDKs are available for major languages and frameworks. Authentication via JWT room tokens.
finops:
- has_sources: true
  method: generated
  name: LiveKit Finops
  primary_unit: ''
  service_category: Realtime Infrastructure
  slug: livekit-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/livekit.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.livekit.io over HTTP.
  name: LiveKit MCP Server
  slug: livekit
modified: '2026-09-16'
name: LiveKit
nav: Providers
network: true
overview: 'LiveKit is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Signaling Protocol (WebSocket), and 5 more. Tagged areas include Real-Time, WebRTC, Audio, Video, and Open Source.


  The LiveKit catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  LiveKit''s developer surface includes developer portal, documentation, pricing, GitHub presence, engineering blog, and 16 more developer resources.'
plans:
- name: LiveKit Plans Pricing
  plan_count: 4
  slug: livekit-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: LiveKit Rate Limits
  slug: livekit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: LiveKit — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 4
  slug: livekit-asyncapi-spectral-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 35.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.78
  coverage:
    artifact_dirs: 16
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 43.8
    developer_ergonomics: 27.2
    discoverability: 80.0
    operational_transparency: 21.4
  previous_composite: 35.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/livekit/livekit-2026-06-20T184644.png
security:
- kind: domain-security
  name: LiveKit Domain Security
  slug: livekit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: LiveKit Vulnerability Disclosure
  slug: livekit-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: LiveKit Trust Center
  slug: livekit-trust-center
  summary_line: SOC 2, ISO 27018, HIPAA, GDPR
slug: livekit
tags:
- Real-Time
- WebRTC
- Audio
- Video
- Open Source
- AI Agents
- Voice
- Cloud
website: https://livekit.io
---
