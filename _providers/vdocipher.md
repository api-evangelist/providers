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
    pagination_ratio: false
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
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: VdoCipher Agentic Access
  operation_count: 12
  slug: vdocipher-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- baseURL: https://dev.vdocipher.com/api
  baseurl_source: declared
  description: Create, list, and search folders.
  name: VdoCipher Folders API
  slug: vdocipher-folders-api
- baseURL: https://dev.vdocipher.com/api
  baseurl_source: declared
  description: Video metadata, files, posters, and captions.
  name: VdoCipher Meta API
  slug: vdocipher-meta-api
- baseURL: https://dev.vdocipher.com/api
  baseurl_source: declared
  description: Generate OTP and playbackInfo for authorized playback.
  name: VdoCipher Playback API
  slug: vdocipher-playback-api
- baseURL: https://dev.vdocipher.com/api
  baseurl_source: declared
  description: List and search video tags.
  name: VdoCipher Tags API
  slug: vdocipher-tags-api
- baseURL: https://dev.vdocipher.com/api
  baseurl_source: declared
  description: Obtain upload credentials and check transcoding status.
  name: VdoCipher Upload API
  slug: vdocipher-upload-api
- baseURL: https://dev.vdocipher.com/api
  baseurl_source: declared
  description: List, search, retrieve, edit, and delete videos.
  name: VdoCipher Videos API
  slug: vdocipher-videos-api
artifact_total: 20
collections:
- collection_type: open
  name: VdoCipher Server Folders API
  slug: open-vdocipher-folders-api
- collection_type: open
  name: VdoCipher Server Folders Meta API
  slug: open-vdocipher-meta-api
- collection_type: open
  name: VdoCipher Server Folders Playback API
  slug: open-vdocipher-playback-api
- collection_type: open
  name: VdoCipher Server Folders Tags API
  slug: open-vdocipher-tags-api
- collection_type: open
  name: VdoCipher Server Folders Upload API
  slug: open-vdocipher-upload-api
- collection_type: open
  name: VdoCipher Server Folders Videos API
  slug: open-vdocipher-videos-api
- collection_type: open
  name: VdoCipher Server API
  slug: open-vdocipher
common:
- group: agent
  href: https://artifacts.apis.io/vdocipher/agentic-access/vdocipher-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vdocipher-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vdocipher/security/vdocipher-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vdocipher-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vdocipher/authentication/vdocipher-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vdocipher-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VdoCipher
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vdocipher
- group: company
  title: ''
  type: Website
  url: https://www.vdocipher.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.vdocipher.com/docs/server/
- group: commercial
  href: https://artifacts.apis.io/vdocipher/plans/vdocipher-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vdocipher-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vdocipher/rate-limits/vdocipher-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vdocipher-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vdocipher/finops/vdocipher-finops.yml
  title: ''
  type: FinOps
  url: finops/vdocipher-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.vdocipher.com/blog/feed/
created: '2026-07-01'
description: VdoCipher is a secure video hosting platform that delivers Hollywood-grade DRM (Google Widevine and Apple FairPlay) encrypted streaming for e-learning and OTT businesses. Its server-side REST API handles video upload, media management, folders, dynamic viewer watermarking, and OTP/playbackInfo generation for authorized playback, all secured with an Apisecret authorization header.
finops:
- has_sources: true
  method: generated
  name: VdoCipher Finops
  primary_unit: ''
  service_category: Media and Content Delivery
  slug: vdocipher-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vdocipher.png
layout: provider
modified: '2026-07-01'
name: VdoCipher
nav: Providers
network: true
overview: 'VdoCipher publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Folders API, Meta API, Playback API, and 3 more. Tagged areas include Video, Secure Video Hosting, DRM, Streaming, and E-Learning.


  The VdoCipher catalog on APIs.io includes 1 Spectral governance ruleset.


  VdoCipher''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: VdoCipher Plans Pricing
  plan_count: 4
  slug: vdocipher-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 4
  name: VdoCipher Rate Limits
  slug: vdocipher-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: VdoCipher API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: vdocipher-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.81
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.7
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 28.8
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
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vdocipher/vdocipher-2026-09-02T165532.png
security:
- kind: authentication
  name: VdoCipher Authentication
  slug: vdocipher-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: VdoCipher Domain Security
  slug: vdocipher-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vdocipher
tags:
- Video
- Secure Video Hosting
- DRM
- Streaming
- E-Learning
- OTT
- Watermarking
website: https://www.vdocipher.com/
---
