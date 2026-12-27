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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: ByteArk Agentic Access
  operation_count: 7
  slug: bytark-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- baseURL: https://stream.byteark.com/api/v1
  baseurl_source: declared
  description: Fleet live transcode channels.
  name: ByteArk Live API
  slug: bytark-live-api
- baseURL: https://stream.byteark.com/api/v1
  baseurl_source: declared
  description: Uploading source video files to a Stream video record.
  name: ByteArk Uploads API
  slug: bytark-uploads-api
- baseURL: https://stream.byteark.com/api/v1
  baseurl_source: declared
  description: Video-on-demand records and playback in ByteArk Stream.
  name: ByteArk Videos API
  slug: bytark-videos-api
artifact_total: 14
collections:
- collection_type: open
  name: ByteArk Live API
  slug: open-bytark-live-api
- collection_type: open
  name: ByteArk Live Uploads API
  slug: open-bytark-uploads-api
- collection_type: open
  name: ByteArk Live Videos API
  slug: open-bytark-videos-api
- collection_type: open
  name: ByteArk API
  slug: open-bytark
common:
- group: company
  title: ''
  type: Blog
  url: https://www.byteark.com/blogs
- group: other
  href: https://artifacts.apis.io/bytark/capabilities/bytark-capability-edges.yml
  title: ByteArk Business Capability Map
  type: CapabilityMap
  url: capabilities/bytark-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bytark/agentic-access/bytark-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bytark-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bytark/security/bytark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bytark-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bytark/authentication/bytark-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bytark-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/byteark
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/byteark
- group: company
  title: ''
  type: Website
  url: https://www.byteark.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.byteark.com/en/
- group: commercial
  href: https://artifacts.apis.io/bytark/plans/bytark-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bytark-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bytark/rate-limits/bytark-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bytark-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bytark/finops/bytark-finops.yml
  title: ''
  type: FinOps
  url: finops/bytark-finops.yml
created: '2026-07-01'
description: ByteArk is a Thailand-based video streaming and content delivery platform founded in 2012 and headquartered in Bangkok. It provides video-on-demand (ByteArk Stream), live streaming (Fleet / Teatro), an S3-compatible object storage service, a global CDN, and a pre-configured web/mobile video player with DRM content protection. Developers integrate through REST APIs authenticated with personal access tokens and S3-compatible credentials.
finops:
- has_sources: true
  method: generated
  name: ByteArk Finops
  primary_unit: ''
  service_category: Media and Content Delivery
  slug: bytark-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bytark.png
layout: provider
modified: '2026-10-06'
name: ByteArk
nav: Providers
network: true
overview: 'ByteArk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Live API, Uploads API, and Videos API. Tagged areas include Video, Streaming, Video-on-Demand, Live Streaming, and CDN.


  The ByteArk catalog on APIs.io includes 1 Spectral governance ruleset.


  ByteArk''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: ByteArk Plans Pricing
  plan_count: 4
  slug: bytark-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 4
  name: ByteArk Rate Limits
  slug: bytark-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: ByteArk API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: bytark-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.26
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bytark/bytark-2026-07-25T204141.png
security:
- kind: authentication
  name: ByteArk Authentication
  slug: bytark-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ByteArk Domain Security
  slug: bytark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bytark
tags:
- Video
- Streaming
- Video-on-Demand
- Live Streaming
- CDN
- Object Storage
- Transcoding
- DRM
- Media
website: https://www.byteark.com/
---
