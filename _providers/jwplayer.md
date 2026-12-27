---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  - '{''url'': ''https://jwplayer.com'', ''status'': 301, ''note'': ''declared website redirects to https://jwx.com/ — a different registrable domain (jwplayer.com -> jwx.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Read-write REST API for programmatically managing your JWP media library, players, playlists, live streams, advertising configurations, DRM policies, transformations, and webhooks. Authenticated via B
  name: JW Player Management API v2
  slug: jw-player-management-api-v2
- description: High-availability CDN-backed API for content embedding, playback metadata retrieval, poster images, streaming manifests, and server-side ad insertion (SSAI) configuration. Optimized for global scale w
  name: JW Player Delivery API
  slug: jw-player-delivery-api
- description: Client-side JavaScript API for controlling the JW Player embedded in web pages. Exposes methods and events for playback control, configuration, playlist management, advertising, and analytics integrat
  name: JW Player JavaScript Player API
  slug: jw-player-javascript-player-api
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/jwplayer/security/jwplayer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jwplayer-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/jwplayer/security/jwplayer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jwplayer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jwplayer.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.jwplayer.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/jwplayer
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jwplayer
- group: company
  title: ''
  type: Blog
  url: https://jwx.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://jwx.com/video-management-delivery-pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.jwplayer.com
- group: other
  title: ''
  type: X
  url: https://twitter.com/jwdevelopers
- group: commercial
  href: https://artifacts.apis.io/jwplayer/plans/jwplayer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jwplayer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jwplayer/rate-limits/jwplayer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jwplayer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jwplayer/finops/jwplayer-finops.yml
  title: ''
  type: FinOps
  url: finops/jwplayer-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://jwx.com/blog/rss.xml
- group: design
  href: https://artifacts.apis.io/jwplayer/json-ld/jwplayer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jwplayer-context.jsonld
created: '2026-06-12'
description: JW Player is a video player and streaming platform offering REST APIs for media management, playlist creation, player configuration, analytics, and live stream orchestration. The Management API v2 provides programmatic control over your media library, players, advertising, DRM, webhooks, and live broadcasts. The Delivery API enables high-availability content embedding, playback metadata, streaming manifests, and SSAI configuration via CDN.
finops:
- has_sources: false
  method: generated
  name: JW Player Finops
  primary_unit: ''
  service_category: ''
  slug: jwplayer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jwplayer.png
jsonld:
- class_count: 67
  name: Jwplayer Context
  property_count: 14
  slug: jwplayer-context
layout: provider
modified: '2026-06-12'
name: JW Player
nav: Providers
network: true
overview: 'JW Player is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Streaming, Media Management, Live Streaming, and OTT.


  The JW Player catalog on APIs.io includes 1 JSON-LD context.


  JW Player''s developer surface includes documentation, GitHub presence, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: JW Player Plans Pricing
  plan_count: 3
  slug: jwplayer-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: JW Player Rate Limits
  slug: jwplayer-rate-limits
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 23.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.81
  coverage:
    artifact_dirs: 11
    catalog_earned: 56.0
    catalog_earned_first_party: 0.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 17.5
    developer_ergonomics: 23.3
    discoverability: 71.4
    operational_transparency: 23.8
  previous_composite: 23.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jwplayer/jwplayer-2026-06-20T183847.png
security:
- kind: domain-security
  name: JW Player Domain Security
  slug: jwplayer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: JW Player Trust Center
  slug: jwplayer-trust-center
  summary_line: PCI DSS, GDPR
slug: jwplayer
tags:
- Video
- Streaming
- Media Management
- Live Streaming
- OTT
- Playlists
- Analytics
- DRM
- Advertising
- Webhook
- Player
website: https://jwplayer.com
---
