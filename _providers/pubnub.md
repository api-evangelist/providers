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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: unknown
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-11-28'
api_count: 2
apis:
- baseURL: https://ps.pndsn.com
  baseurl_source: declared
  description: Single REST surface for publish, subscribe (long-poll), presence, history, signal, and App Context. Pub/Sub key authentication. SDKs available for 50+ languages and platforms.
  name: PubNub REST API
  slug: rest-api
- description: Edge serverless functions executed on PubNub's network in response to messages, presence events, or HTTP triggers.
  name: PubNub Functions
  slug: functions-api
artifact_total: 31
asyncapis:
- description: AsyncAPI description of PubNub's realtime subscribe surface — the event stream that delivers messages, signals, presence updates, file events, message-action events, and App Context (object) events to
  name: PubNub Realtime Streaming API
  slug: pubnub-asyncapi
common:
- group: company
  title: ''
  type: Website
  url: https://www.pubnub.com/
- group: auth
  href: https://artifacts.apis.io/pubnub/security/pubnub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pubnub-domain-security.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/pubnub/skills
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pubnub
- group: start
  title: ''
  type: Portal
  url: https://www.pubnub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pubnub.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pubnub.com/pricing/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/pubnub
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pubnub.com/
- group: commercial
  href: https://artifacts.apis.io/pubnub/plans/pubnub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pubnub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pubnub/rate-limits/pubnub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pubnub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pubnub/finops/pubnub-finops.yml
  title: ''
  type: FinOps
  url: finops/pubnub-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.pubnub.com/blog
created: '2026-05-08'
description: PubNub is a realtime communication platform supporting pub/sub, presence, chat, App Context (object metadata), Functions (server-less compute on the edge), Push Notifications, and IoT messaging across 1B+ devices. The PubNub REST API runs at ps.pndsn.com; SDKs handle the underlying long-poll / WebSocket protocol. Authentication uses a publish/subscribe key pair per keyset.
finops:
- has_sources: true
  method: generated
  name: PubNub Finops
  primary_unit: ''
  service_category: Realtime Infrastructure
  slug: pubnub-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pubnub.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pubnub.com over HTTP.
  name: PubNub MCP Server
  slug: pubnub
modified: '2026-05-29'
name: PubNub
nav: Providers
network: true
overview: 'PubNub is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Real-Time, WebSocket, Pub/Sub, IoT, and Messaging.


  The PubNub catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  PubNub''s developer surface includes developer portal, documentation, pricing, GitHub presence, engineering blog, and 8 more developer resources.'
plans:
- name: PubNub Plans Pricing
  plan_count: 6
  slug: pubnub-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: PubNub Rate Limits
  slug: pubnub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: PubNub — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: pubnub-asyncapi-spectral-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 31.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.87
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 40.6
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 29.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pubnub/pubnub-2026-06-20T192250.png
security:
- kind: domain-security
  name: PubNub Domain Security
  slug: pubnub-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 22
skills:
- name: pubnub-app-context
  slug: pubnub-app-context
- name: pubnub-app-developer
  slug: pubnub-app-developer
- name: pubnub-chat
  slug: pubnub-chat
- name: pubnub-choose-docs-path
  slug: pubnub-choose-docs-path
- name: pubnub-events-and-actions
  slug: pubnub-events-and-actions
- name: pubnub-functions
  slug: pubnub-functions
- name: pubnub-history
  slug: pubnub-history
- name: pubnub-illuminate
  slug: pubnub-illuminate
- name: pubnub-keyset-management
  slug: pubnub-keyset-management
- name: pubnub-live-auctions
  slug: pubnub-live-auctions
- name: pubnub-live-betting-casino
  slug: pubnub-live-betting-casino
- name: pubnub-live-sport-updates
  slug: pubnub-live-sport-updates
- name: pubnub-live-stock-quote-updates
  slug: pubnub-live-stock-quote-updates
- name: pubnub-live-voting
  slug: pubnub-live-voting
- name: pubnub-multiplayer-gaming
  slug: pubnub-multiplayer-gaming
- name: pubnub-observability
  slug: pubnub-observability
- name: pubnub-order-delivery-driver
  slug: pubnub-order-delivery-driver
- name: pubnub-presence
  slug: pubnub-presence
- name: pubnub-reliability
  slug: pubnub-reliability
- name: pubnub-scale
  slug: pubnub-scale
- name: pubnub-security
  slug: pubnub-security
- name: pubnub-telemedicine
  slug: pubnub-telemedicine
slug: pubnub
tags:
- Real-Time
- WebSocket
- Pub/Sub
- IoT
- Messaging
- Chat
- Presence
- Functions
website: https://www.pubnub.com/
---
