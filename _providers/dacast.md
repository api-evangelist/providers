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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Dacast Agentic Access
  operation_count: 19
  slug: dacast-agentic-access
  summary_line: 19 operations · 11 acting
api_count: 1
apis:
- baseURL: https://developer.dacast.com/v2
  baseurl_source: declared
  description: Viewer analytics and reporting.
  name: Dacast Analytics API
  slug: dacast-analytics-api
- baseURL: https://developer.dacast.com/v2
  baseurl_source: declared
  description: Live streaming channels and simulcast.
  name: Dacast Live Channels API
  slug: dacast-live-channels-api
- baseURL: https://developer.dacast.com/v2
  baseurl_source: declared
  description: Ordered collections of VOD and live content.
  name: Dacast Playlists API
  slug: dacast-playlists-api
- baseURL: https://developer.dacast.com/v2
  baseurl_source: declared
  description: Video on demand upload and management.
  name: Dacast VOD API
  slug: dacast-vod-api
artifact_total: 15
collections:
- collection_type: open
  name: Dacast Analytics API
  slug: open-dacast-analytics-api
- collection_type: open
  name: Dacast Analytics Live Channels API
  slug: open-dacast-live-channels-api
- collection_type: open
  name: Dacast Analytics Playlists API
  slug: open-dacast-playlists-api
- collection_type: open
  name: Dacast Analytics VOD API
  slug: open-dacast-vod-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.dacast.com/category/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.dacast.com/feed/
- group: other
  href: https://artifacts.apis.io/dacast/capabilities/dacast-capability-edges.yml
  title: Dacast Business Capability Map
  type: CapabilityMap
  url: capabilities/dacast-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dacast/agentic-access/dacast-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dacast-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dacast/security/dacast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dacast-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dacast/authentication/dacast-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dacast-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dacast
- group: company
  title: ''
  type: Website
  url: https://www.dacast.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dacast.com
- group: commercial
  href: https://artifacts.apis.io/dacast/plans/dacast-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dacast-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dacast/rate-limits/dacast-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dacast-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dacast/finops/dacast-finops.yml
  title: ''
  type: FinOps
  url: finops/dacast-finops.yml
created: '2026-07-11'
description: Dacast is a unified live streaming and video hosting (OTT) platform that lets businesses broadcast live channels, host and monetize video on demand (VOD), organize content into playlists, and embed a white-label HTML5 player. Dacast exposes a RESTful JSON API (base https://developer.dacast.com/v2) for programmatically creating live channels, uploading and managing VOD, building playlists, and reading viewer analytics. API requests authenticate with an X-Api-Key header. API access is gated to Scale and Custom plans (trial accounts can request temporary access from sales), so the endpoints below are grounded in Dacast's public developer docs but several exact paths beyond the confirmed /v2/channel, /v2/vod, and /v2/playlist are honestly modeled.
finops:
- has_sources: true
  method: generated
  name: Dacast Finops
  primary_unit: ''
  service_category: Media and Streaming
  slug: dacast-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dacast.png
layout: provider
modified: '2026-10-06'
name: Dacast
nav: Providers
network: true
overview: 'Dacast publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Analytics API, Live Channels API, Playlists API, and 1 more. Tagged areas include Live Streaming, Video, VOD, OTT, and Video Hosting.


  The Dacast catalog on APIs.io includes 1 Spectral governance ruleset.


  Dacast''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Dacast Plans Pricing
  plan_count: 5
  slug: dacast-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: Dacast Rate Limits
  slug: dacast-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Dacast API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: dacast-rules
score:
  band: thin
  composite: 28.4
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
    base: 30.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.39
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
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
screenshot: https://apis.io/screenshots/dacast/dacast-2026-07-25T211123.png
security:
- kind: authentication
  name: Dacast Authentication
  slug: dacast-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Dacast Domain Security
  slug: dacast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dacast
tags:
- Live Streaming
- Video
- VOD
- OTT
- Video Hosting
- Media
- Analytics
website: https://www.dacast.com
---
