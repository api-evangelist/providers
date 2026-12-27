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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 1
  name: FastPix Agentic Access
  operation_count: 42
  slug: fastpix-agentic-access
  summary_line: 42 operations · 21 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.fastpix.io/v1
  baseurl_source: declared
  description: Video views, metrics, dimensions, errors, and timeseries analytics.
  name: FastPix Data API
  slug: fastpix-data-api
- baseURL: https://api.fastpix.io/v1
  baseurl_source: declared
  description: Retrieve DRM configurations for protected playback.
  name: FastPix DRM API
  slug: fastpix-drm-api
- baseURL: https://api.fastpix.io/v1
  baseurl_source: declared
  description: AI-driven media enrichment - summaries, chapters, moderation, named entities, subtitles.
  name: FastPix In-Video AI API
  slug: fastpix-in-video-ai-api
- baseURL: https://api.fastpix.io/v1
  baseurl_source: declared
  description: Create and manage live streams and their playback.
  name: FastPix Live Streaming API
  slug: fastpix-live-streaming-api
- baseURL: https://api.fastpix.io/v1
  baseurl_source: declared
  description: Upload, import, manage, and encode video-on-demand media.
  name: FastPix On-Demand API
  slug: fastpix-on-demand-api
- baseURL: https://api.fastpix.io/v1
  baseurl_source: declared
  description: Manage playback IDs for media and live streams.
  name: FastPix Playback API
  slug: fastpix-playback-api
- baseURL: https://api.fastpix.io/v1
  baseurl_source: declared
  description: Manage keys used to sign JWTs for secure, tokenized playback.
  name: FastPix Signing Keys API
  slug: fastpix-signing-keys-api
- baseURL: https://api.fastpix.io/v1
  baseurl_source: declared
  description: Restream a live stream to third-party RTMP destinations.
  name: FastPix Simulcast API
  slug: fastpix-simulcast-api
artifact_total: 26
collections:
- collection_type: open
  name: FastPix Data API
  slug: open-fastpix-data-api
- collection_type: open
  name: FastPix Data DRM API
  slug: open-fastpix-drm-api
- collection_type: open
  name: FastPix Data In-Video AI API
  slug: open-fastpix-in-video-ai-api
- collection_type: open
  name: FastPix Data Live Streaming API
  slug: open-fastpix-live-streaming-api
- collection_type: open
  name: FastPix Data On-Demand API
  slug: open-fastpix-on-demand-api
- collection_type: open
  name: FastPix Data Playback API
  slug: open-fastpix-playback-api
- collection_type: open
  name: FastPix Data Signing Keys API
  slug: open-fastpix-signing-keys-api
- collection_type: open
  name: FastPix Data Simulcast API
  slug: open-fastpix-simulcast-api
- collection_type: open
  name: FastPix API
  slug: open-fastpix
common:
- group: other
  href: https://artifacts.apis.io/fastpix/capabilities/fastpix-capability-edges.yml
  title: FastPix Business Capability Map
  type: CapabilityMap
  url: capabilities/fastpix-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fastpix/agentic-access/fastpix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fastpix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fastpix/security/fastpix-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fastpix-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fastpix/security/fastpix-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fastpix-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fastpix/security/fastpix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastpix-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fastpix/authentication/fastpix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fastpix-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FastPix
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fastpix
- group: company
  title: ''
  type: Website
  url: https://www.fastpix.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fastpix.io
- group: commercial
  href: https://artifacts.apis.io/fastpix/plans/fastpix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fastpix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fastpix/rate-limits/fastpix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fastpix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fastpix/finops/fastpix-finops.yml
  title: ''
  type: FinOps
  url: finops/fastpix-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://fastpix.com/blog
created: '2026-07-01'
description: FastPix is a developer-first video platform offering APIs for video on-demand (upload, ingest, encoding, playback), live streaming, simulcasting, secure and DRM playback, in-video AI (transcription, summaries, chapters, moderation), and video views analytics. A Mux-style, pay-per-minute video infrastructure with a single REST API at api.fastpix.io/v1 using Basic auth.
finops:
- has_sources: true
  method: generated
  name: FastPix Finops
  primary_unit: ''
  service_category: Media and Streaming
  slug: fastpix-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fastpix.png
layout: provider
modified: '2026-07-01'
name: FastPix
nav: Providers
network: true
overview: 'FastPix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Data API, DRM API, In-Video AI API, and 5 more. Tagged areas include Video, Streaming, Live Streaming, Video-on-Demand, and Encoding.


  The FastPix catalog on APIs.io includes 1 Spectral governance ruleset.


  FastPix''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: FastPix Plans Pricing
  plan_count: 4
  slug: fastpix-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 4
  name: FastPix Rate Limits
  slug: fastpix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: FastPix API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 3
  slug: fastpix-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.48
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 52.2
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 33.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fastpix/fastpix-2026-07-25T214247.png
security:
- kind: authentication
  name: FastPix Authentication
  slug: fastpix-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FastPix Domain Security
  slug: fastpix-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: FastPix Vulnerability Disclosure
  slug: fastpix-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: FastPix Trust Center
  slug: fastpix-trust-center
  summary_line: ISO 27001, GDPR
slug: fastpix
tags:
- Video
- Streaming
- Live Streaming
- Video-on-Demand
- Encoding
- Playback
- Video Analytics
website: https://www.fastpix.io/
---
