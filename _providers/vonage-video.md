---
access_model:
  confidence: medium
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
  - security
  trial: true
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
    consent_identity: false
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
    openapi_examples: false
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
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 4
  name: Vonage Video API Agentic Access
  operation_count: 33
  slug: vonage-video-agentic-access
  summary_line: 33 operations · 24 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://video.api.vonage.com/v2
  baseurl_source: declared
  description: Record sessions as composed or individual-stream archives.
  name: Vonage Video API Archives API
  slug: vonage-video-archives-api
- baseURL: https://video.api.vonage.com/v2
  baseurl_source: declared
  description: Live stream sessions to HLS and RTMP destinations.
  name: Vonage Video API Broadcasts API
  slug: vonage-video-broadcasts-api
- baseURL: https://video.api.vonage.com/v2
  baseurl_source: declared
  description: Start and stop real-time live captions.
  name: Vonage Video API Captions API
  slug: vonage-video-captions-api
- baseURL: https://video.api.vonage.com/v2
  baseurl_source: declared
  description: Force-disconnect and mute participants.
  name: Vonage Video API Moderation API
  slug: vonage-video-moderation-api
- baseURL: https://video.api.vonage.com/v2
  baseurl_source: declared
  description: Experience Composer render service.
  name: Vonage Video API Render API
  slug: vonage-video-render-api
- baseURL: https://video.api.vonage.com/v2
  baseurl_source: declared
  description: Create sessions and manage connections.
  name: Vonage Video API Sessions API
  slug: vonage-video-sessions-api
- baseURL: https://video.api.vonage.com/v2
  baseurl_source: declared
  description: Send server-side signals into a session.
  name: Vonage Video API Signaling API
  slug: vonage-video-signaling-api
- baseURL: https://video.api.vonage.com/v2
  baseurl_source: declared
  description: Dial SIP/PSTN endpoints into a session and play DTMF.
  name: Vonage Video API SIP API
  slug: vonage-video-sip-api
- baseURL: https://video.api.vonage.com/v2
  baseurl_source: declared
  description: Inspect streams and change stream layout classes.
  name: Vonage Video API Streams API
  slug: vonage-video-streams-api
artifact_total: 26
collections:
- collection_type: open
  name: Vonage Video Archives API
  slug: open-vonage-video-archives-api
- collection_type: open
  name: Vonage Video Archives Broadcasts API
  slug: open-vonage-video-broadcasts-api
- collection_type: open
  name: Vonage Video Archives Captions API
  slug: open-vonage-video-captions-api
- collection_type: open
  name: Vonage Video Archives Moderation API
  slug: open-vonage-video-moderation-api
- collection_type: open
  name: Vonage Video Archives Render API
  slug: open-vonage-video-render-api
- collection_type: open
  name: Vonage Video Archives Sessions API
  slug: open-vonage-video-sessions-api
- collection_type: open
  name: Vonage Video Archives Signaling API
  slug: open-vonage-video-signaling-api
- collection_type: open
  name: Vonage Video Archives SIP API
  slug: open-vonage-video-sip-api
- collection_type: open
  name: Vonage Video Archives Streams API
  slug: open-vonage-video-streams-api
- collection_type: open
  name: Vonage Video API
  slug: open-vonage-video
common:
- group: company
  title: ''
  type: Blog
  url: https://www.vonage.com/blog/
- group: agent
  href: https://artifacts.apis.io/vonage-video/agentic-access/vonage-video-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vonage-video-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vonage-video/security/vonage-video-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vonage-video-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vonage-video/authentication/vonage-video-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vonage-video-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Vonage
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vonage
- group: company
  title: ''
  type: Website
  url: https://www.vonage.com/communications-apis/video/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.vonage.com/en/video/overview
- group: commercial
  href: https://artifacts.apis.io/vonage-video/plans/vonage-video-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vonage-video-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vonage-video/rate-limits/vonage-video-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vonage-video-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vonage-video/finops/vonage-video-finops.yml
  title: ''
  type: FinOps
  url: finops/vonage-video-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vonage/video-api-ai-skills
created: '2026-06-20'
description: Vonage Video API (formerly OpenTok / TokBox) is a programmable live video platform for building real-time interactive video, voice, and messaging into apps. Its REST API on the Vonage Video Cloud creates sessions and drives advanced server-side features - recording (archives), live streaming broadcasts, signaling, SIP interconnect, and the Experience Composer render service - authenticated with JWT Bearer tokens.
finops:
- has_sources: true
  method: generated
  name: Vonage Video API Finops
  primary_unit: ''
  service_category: Communications and Media
  slug: vonage-video-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vonage-video.png
layout: provider
modified: '2026-10-06'
name: Vonage Video API
nav: Providers
network: true
overview: 'Vonage Video API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Archives API, Broadcasts API, Captions API, and 6 more. Tagged areas include Video, WebRTC, Live Streaming, Real-Time Communication, and CPaaS.


  The Vonage Video API catalog on APIs.io includes 1 Spectral governance ruleset.


  Vonage Video API''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Vonage Video API Plans Pricing
  plan_count: 3
  slug: vonage-video-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 7
  name: Vonage Video API Rate Limits
  slug: vonage-video-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Vonage Video API API Rules
  rule_count: 61
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 3
  slug: vonage-video-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 20.4
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.18
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.5
    developer_ergonomics: 37.7
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 29.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vonage-video/vonage-video-2026-06-20T201136.png
security:
- kind: authentication
  name: Vonage Video API Authentication
  slug: vonage-video-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vonage Video API Domain Security
  slug: vonage-video-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vonage-video
tags:
- Video
- WebRTC
- Live Streaming
- Real-Time Communication
- CPaaS
website: https://www.vonage.com/communications-apis/video/
---
