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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SuperViz Agentic Access
  operation_count: 6
  slug: superviz-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.superviz.com
  baseurl_source: declared
  description: Realtime channels active for a room.
  name: SuperViz Channels API
  slug: superviz-channels-api
- baseURL: https://api.superviz.com
  baseurl_source: declared
  description: Contextual comments (annotations) created via the Collaboration SDK.
  name: SuperViz Comments API
  slug: superviz-comments-api
- baseURL: https://api.superviz.com
  baseurl_source: declared
  description: Video huddle / meeting statistics.
  name: SuperViz Meetings API
  slug: superviz-meetings-api
- baseURL: https://api.superviz.com
  baseurl_source: declared
  description: Participants currently connected to realtime channels.
  name: SuperViz Presence API
  slug: superviz-presence-api
- baseURL: https://api.superviz.com
  baseurl_source: declared
  description: Publishing events into realtime channels from a backend.
  name: SuperViz Realtime API
  slug: superviz-realtime-api
- baseURL: https://api.superviz.com
  baseurl_source: declared
  description: Collaboration rooms and their participants.
  name: SuperViz Rooms API
  slug: superviz-rooms-api
artifact_total: 21
asyncapis:
- description: 'AsyncAPI 2.6 description of SuperViz''s genuinely event/channel-based surfaces: 1. **Realtime channels** - SuperViz is a real-time synchronization platform. Clients using `@superviz/sdk` / `@superviz/r'
  name: SuperViz Realtime Channels & Webhooks
  slug: superviz-asyncapi
collections:
- collection_type: open
  name: SuperViz REST Channels API
  slug: open-superviz-channels-api
- collection_type: open
  name: SuperViz REST Channels Comments API
  slug: open-superviz-comments-api
- collection_type: open
  name: SuperViz REST Channels Meetings API
  slug: open-superviz-meetings-api
- collection_type: open
  name: SuperViz REST Channels Presence API
  slug: open-superviz-presence-api
- collection_type: open
  name: SuperViz REST Channels Realtime API
  slug: open-superviz-realtime-api
- collection_type: open
  name: SuperViz REST Channels Rooms API
  slug: open-superviz-rooms-api
- collection_type: open
  name: SuperViz REST API
  slug: open-superviz
common:
- group: commercial
  href: https://artifacts.apis.io/superviz/plans/superviz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superviz-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/superviz/rate-limits/superviz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/superviz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/superviz/finops/superviz-finops.yml
  title: ''
  type: FinOps
  url: finops/superviz-finops.yml
- group: company
  title: ''
  type: Website
  url: https://superviz.com
- group: agent
  href: https://artifacts.apis.io/superviz/agentic-access/superviz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/superviz-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/superviz/security/superviz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superviz-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/superviz/authentication/superviz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/superviz-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://superviz.com/blog
created: '2026-07-01'
description: SuperViz provides real-time collaboration and data-synchronization infrastructure for web applications - presence, realtime data channels, video huddle/meetings, contextual comments, and mouse pointers. The product is SDK-first (@superviz/sdk and @superviz/react-sdk initialized with a developer key), supported by a REST API at api.superviz.com for participants, presence, channels, rooms, comments, and meetings, an event-driven realtime channel API, and webhooks.
finops:
- has_sources: true
  method: generated
  name: SuperViz Finops
  primary_unit: ''
  service_category: Developer Tools and Collaboration
  slug: superviz-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/superviz.png
layout: provider
modified: '2026-09-16'
name: SuperViz
nav: Providers
network: true
overview: 'SuperViz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Channels API, Comments API, Meetings API, and 3 more. Tagged areas include Real-Time, Collaboration, Presence, Synchronization, and Video.


  The SuperViz catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  SuperViz''s developer surface includes authentication, engineering blog, and 6 more developer resources.'
plans:
- name: SuperViz Plans Pricing
  plan_count: 3
  slug: superviz-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 4
  name: SuperViz Rate Limits
  slug: superviz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: SuperViz — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: superviz-asyncapi-spectral-rules
score:
  band: thin
  composite: 29.3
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
    base: 31.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.25
  coverage:
    artifact_dirs: 15
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 11.4
    contract_quality: 60.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 29.3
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
screenshot: https://apis.io/screenshots/superviz/superviz-2026-08-17T082204.png
security:
- kind: authentication
  name: SuperViz Authentication
  slug: superviz-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: SuperViz Domain Security
  slug: superviz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: superviz
tags:
- Real-Time
- Collaboration
- Presence
- Synchronization
- Video
- WebRTC
- SDK
website: https://superviz.com
---
