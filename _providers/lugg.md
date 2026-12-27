---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Lugg''s partner/developer REST API for embedding on-demand moving and delivery: OAuth2 authentication, quotes, bookings, multi-stop booking flows, schedules, and webhook endpoints, with a documented sa'
  name: Lugg API
  slug: lugg-api
artifact_total: 4
asyncapis:
- description: ''
  name: Lugg Webhooks Asyncapi
  slug: lugg-webhooks-asyncapi
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lugg.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lugg.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lugg.com
- group: company
  title: ''
  type: Website
  url: https://lugg.com
- group: company
  title: ''
  type: Blog
  url: https://lugg.com/blog
- group: auth
  href: https://artifacts.apis.io/lugg/authentication/lugg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lugg-authentication.yml
- group: design
  href: https://artifacts.apis.io/lugg/conventions/lugg-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lugg-conventions.yml
- group: design
  href: https://artifacts.apis.io/lugg/asyncapi/lugg-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/lugg-webhooks-asyncapi.yml
- group: start
  href: https://artifacts.apis.io/lugg/sandbox/lugg-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lugg-sandbox.yml
- group: design
  href: https://artifacts.apis.io/lugg/errors/lugg-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lugg-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/lugg/security/lugg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lugg-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lugg/llms/lugg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lugg-llms.txt
created: '2026-07-17'
description: 'Lugg is an on-demand moving and delivery service that connects customers with background-checked movers and trucks for same-day and scheduled jobs across 20+ U.S. metropolitan areas. Beyond consumer moves, Lugg handles furniture and appliance delivery, junk removal and donation pickups, and labor-only help, with real-time tracking and in-app payment. Lugg also publishes a partner / developer REST API (documented at docs.lugg.com, served from api.lugg.com) that lets retailers, marketplaces, and platforms embed Lugg delivery: it exposes OAuth2 authentication, quotes, bookings and multi-stop booking flows, schedules, and webhook endpoints, with a documented sandbox environment, pagination, rate limiting, and error semantics. Lugg is a Y Combinator-backed company.'
image: https://lugg.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Lugg
nav: Providers
network: true
overview: 'Lugg is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Delivery, Moving, and Last Mile Delivery.


  The Lugg catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Lugg''s developer surface includes documentation, API reference, engineering blog, authentication, sandbox, and 7 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 27.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.2
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 26.2
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lugg/lugg-2026-07-25T225649.png
security:
- kind: authentication
  name: Lugg Authentication
  slug: lugg-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Lugg Domain Security
  slug: lugg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lugg
tags:
- Company
- Logistics
- Delivery
- Moving
- Last Mile Delivery
- Transportation
- On-Demand
- Webhook
website: https://lugg.com
---
