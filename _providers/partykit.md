---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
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
  score: 16.1
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Library API for defining server-side logic for a "party" - a backend object backed by a Cloudflare Durable Object. Provides lifecycle hooks for connections, messages, requests, alarms, and state persi
  name: PartyKit Party.Server (Server API)
  slug: party-server
- description: Browser and runtime client library for connecting to a PartyKit server over WebSockets. Wraps the standard WebSocket API with reconnection, buffering, and resilience. Runs in Web, ServiceWorker, Node.
  name: PartyKit PartySocket (Client API)
  slug: partysocket
- description: Yjs provider for PartyKit that turns a party into a Yjs collaboration backend, enabling shared text, rich text, and structured CRDT documents across many clients.
  name: Y-PartyKit (Yjs Integration)
  slug: y-partykit
- description: Public HTTP and WebSocket interface for a deployed PartyKit project at project.user.partykit.dev. Each party is reachable at /parties/{party}/{room} and accepts WebSocket upgrades or HTTP requests.
  name: PartyKit Deployed Party (HTTP / WebSocket)
  slug: deployed-party-http
artifact_total: 10
asyncapis:
- description: AsyncAPI description of the PartyKit realtime protocol. PartyKit is a realtime backend framework (acquired by Cloudflare) that wraps Cloudflare Durable Objects with an opinionated developer experience
  name: PartyKit Realtime Protocol
  slug: partykit-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/partykit/plans/partykit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/partykit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/partykit/rate-limits/partykit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/partykit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/partykit/finops/partykit-finops.yml
  title: ''
  type: FinOps
  url: finops/partykit-finops.yml
- group: auth
  href: https://artifacts.apis.io/partykit/security/partykit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/partykit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.partykit.io
- group: start
  title: ''
  type: Portal
  url: https://docs.partykit.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.partykit.io
- group: company
  title: ''
  type: Blog
  url: https://blog.partykit.io
- group: build
  title: ''
  type: GitHub
  url: https://github.com/cloudflare/partykit
- group: build
  title: ''
  type: CLI
  url: https://docs.partykit.io/reference/partykit-cli/
- group: build
  title: ''
  type: Examples
  url: https://docs.partykit.io/examples/
- group: learn
  title: ''
  type: Tutorials
  url: https://docs.partykit.io/guides/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cloudflare.com/website-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloudflare.com/privacypolicy/
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/g5uqHQJc3z
created: '2026-05-23'
description: PartyKit is a real-time backend framework, now part of Cloudflare, that wraps Cloudflare Durable Objects with an opinionated developer experience for building multiplayer applications. It exposes a Party.Server library API for backend logic, a PartySocket client API for WebSockets, a Y-PartyKit Yjs integration, an HTTP/WebSocket interface at *.partykit.dev URLs, a CLI for local dev and deployment, and integrations with React, Next.js, and Remix.
finops:
- has_sources: false
  method: generated
  name: PartyKit Finops
  primary_unit: ''
  service_category: API
  slug: partykit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/partykit.png
layout: provider
modified: '2026-05-29'
name: PartyKit
nav: Providers
network: true
overview: 'PartyKit is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Deployed Party (HTTP / WebSocket), and 3 more. Tagged areas include Real-Time, Multiplayer, WebSocket, Cloudflare, and Durable Objects.


  The PartyKit catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  PartyKit''s developer surface includes developer portal, documentation, engineering blog, GitHub presence, CLI, code examples, and 9 more developer resources.'
plans:
- name: PartyKit Plans Pricing
  plan_count: 1
  slug: partykit-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: PartyKit Rate Limits
  slug: partykit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 31
  extends:
  - spectral:asyncapi
  name: PartyKit — asyncapi rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 4
  slug: partykit-asyncapi-spectral-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 35.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.01
  coverage:
    artifact_dirs: 10
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 11.4
    contract_quality: 45.7
    developer_ergonomics: 51.2
    discoverability: 71.4
    operational_transparency: 9.5
  previous_composite: 35.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/partykit/partykit-2026-06-20T191429.png
security:
- kind: domain-security
  name: PartyKit Domain Security
  slug: partykit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: partykit
tags:
- Real-Time
- Multiplayer
- WebSocket
- Cloudflare
- Durable Objects
- Edge
- CRDT
- Yjs
- Serverless
website: https://www.partykit.io
---
