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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Castr Agentic Access
  operation_count: 31
  slug: castr-live-agentic-access
  summary_line: 31 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.castr.com/v2
  baseurl_source: declared
  description: Activity logs, activity events, and stream stats.
  name: Castr Analytics API
  slug: castr-live-analytics-api
- baseURL: https://api.castr.com/v2
  baseurl_source: declared
  description: Live streams and their multistream platform destinations.
  name: Castr Live Streams API
  slug: castr-live-live-streams-api
- baseURL: https://api.castr.com/v2
  baseurl_source: declared
  description: Ultra-low-latency (WebRTC) live streams.
  name: Castr Sub-Second Streams API
  slug: castr-live-sub-second-streams-api
- baseURL: https://api.castr.com/v2
  baseurl_source: declared
  description: Video hosting folders, uploads, and live-to-VOD recordings.
  name: Castr Video Hosting API
  slug: castr-live-video-hosting-api
- baseURL: https://api.castr.com/v2
  baseurl_source: declared
  description: Webhook endpoints for event delivery.
  name: Castr Webhooks API
  slug: castr-live-webhooks-api
artifact_total: 18
collections:
- collection_type: open
  name: Castr Analytics API
  slug: open-castr-live-analytics-api
- collection_type: open
  name: Castr Analytics Live Streams API
  slug: open-castr-live-live-streams-api
- collection_type: open
  name: Castr Analytics Sub-Second Streams API
  slug: open-castr-live-sub-second-streams-api
- collection_type: open
  name: Castr Analytics Video Hosting API
  slug: open-castr-live-video-hosting-api
- collection_type: open
  name: Castr Analytics Webhooks API
  slug: open-castr-live-webhooks-api
- collection_type: open
  name: Castr API
  slug: open-castr-live
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://castr.com/blog/feed.xml
- group: other
  href: https://artifacts.apis.io/castr-live/capabilities/castr-live-capability-edges.yml
  title: Castr Business Capability Map
  type: CapabilityMap
  url: capabilities/castr-live-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/castr-live/agentic-access/castr-live-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/castr-live-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/castr-live/security/castr-live-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/castr-live-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/castr-live/authentication/castr-live-authentication.yml
  title: ''
  type: Authentication
  url: authentication/castr-live-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://castr.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/castr-live
- group: docs
  title: ''
  type: Documentation
  url: https://developers.castr.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.castr.com/reference/get_v2-live-streams
- group: start
  title: ''
  type: SignUp
  url: https://castr.com/app/manage/api
- group: commercial
  title: ''
  type: Pricing
  url: https://castr.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/castr-live/plans/castr-live-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/castr-live-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/castr-live/rate-limits/castr-live-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/castr-live-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/castr-live/finops/castr-live-finops.yml
  title: ''
  type: FinOps
  url: finops/castr-live-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://castr.com/blog/
created: '2026-07-11'
description: Castr is a live video streaming and multistreaming platform with video hosting (VOD), that lets you ingest a single RTMP/SRT source and restream it to multiple destinations, record and clip live streams, host and deliver on-demand video, run ultra-low-latency sub-second (WebRTC) streams, and embed a player. Castr exposes a documented, self-serve REST API at https://api.castr.com/v2 for managing live streams and their platform destinations, sub-second streams, video hosting folders and uploads, live-to-VOD recordings, activity/analytics logs and events, and webhook endpoints. Requests are authenticated with an API token issued from the account settings and sent in an authorization header.
finops:
- has_sources: true
  method: generated
  name: Castr Finops
  primary_unit: ''
  service_category: Media and Video Streaming
  slug: castr-live-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/castr-live.png
layout: provider
modified: '2026-10-06'
name: Castr
nav: Providers
network: true
overview: 'Castr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Analytics API, Live Streams API, Sub-Second Streams API, and 2 more. Tagged areas include Live Streaming, Multistreaming, Video Hosting, VOD, and Video.


  The Castr catalog on APIs.io includes 1 Spectral governance ruleset.


  Castr''s developer surface includes authentication, documentation, API reference, signup flow, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Castr Plans Pricing
  plan_count: 6
  slug: castr-live-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 6
  name: Castr Rate Limits
  slug: castr-live-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Castr API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 1
  slug: castr-live-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.42
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 55.2
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 33.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/castr-live/castr-live-2026-07-25T204743.png
security:
- kind: authentication
  name: Castr Authentication
  slug: castr-live-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Castr Domain Security
  slug: castr-live-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: castr-live
tags:
- Live Streaming
- Multistreaming
- Video Hosting
- VOD
- Video
- Restreaming
- Sub-Second Streaming
- WebRTC
- Analytics
- Webhook
website: https://castr.com
---
