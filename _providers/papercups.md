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
    event_surface_described: verified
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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Papercups Agentic Access
  operation_count: 15
  slug: papercups-agentic-access
  summary_line: 15 operations · 8 acting
api_count: 1
apis:
- description: Outbound event subscriptions delivered as webhooks (message:created, conversation:created, conversation:updated, and a webhook:verify challenge handshake) notifying external systems of activity.
  name: Papercups Notifications & Webhooks API
  slug: notifications
- baseURL: wss://app.papercups.io/socket/websocket
  baseurl_source: declared
  description: Bidirectional realtime live chat over Phoenix WebSocket channels. Clients join conversation, conversation-lobby, and account-room channels and exchange shout (message), messages:seen, and presence eve
  name: Papercups Realtime Chat API (WebSocket / Phoenix Channels)
  slug: realtime-chat
- description: Register external HTTPS endpoints to receive Papercups events as POSTed JSON payloads of shape { event, payload }, with a verify-challenge handshake on registration.
  name: Papercups Webhooks
  slug: webhooks
- baseURL: https://app.papercups.io/api/v1
  baseurl_source: declared
  description: Threads of messages between customers and agents.
  name: Papercups Conversations API
  slug: papercups-conversations-api
- baseURL: https://app.papercups.io/api/v1
  baseurl_source: declared
  description: Customer records (users, leads, or contacts).
  name: Papercups Customers API
  slug: papercups-customers-api
- baseURL: https://app.papercups.io/api/v1
  baseurl_source: declared
  description: Individual messages within conversations.
  name: Papercups Messages API
  slug: papercups-messages-api
- baseURL: https://app.papercups.io/api/v1
  baseurl_source: declared
  description: Authenticated user and team members.
  name: Papercups Users API
  slug: papercups-users-api
artifact_total: 20
asyncapis:
- description: 'AsyncAPI 2.6 description of Papercups'' **realtime live chat** surface. Unlike many providers, Papercups exposes a genuine, bidirectional **WebSocket** transport: the chat widget and agent dashboard co'
  name: Papercups Realtime Chat (WebSocket / Phoenix Channels)
  slug: papercups-asyncapi
collections:
- collection_type: open
  name: Papercups Conversations API
  slug: open-papercups-conversations-api
- collection_type: open
  name: Papercups Conversations Customers API
  slug: open-papercups-customers-api
- collection_type: open
  name: Papercups Conversations Messages API
  slug: open-papercups-messages-api
- collection_type: open
  name: Papercups Conversations Users API
  slug: open-papercups-users-api
- collection_type: open
  name: Papercups API
  slug: open-papercups
common:
- group: other
  href: https://artifacts.apis.io/papercups/capabilities/papercups-capability-edges.yml
  title: Papercups Business Capability Map
  type: CapabilityMap
  url: capabilities/papercups-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/papercups/agentic-access/papercups-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/papercups-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/papercups/security/papercups-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/papercups-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/papercups/authentication/papercups-authentication.yml
  title: ''
  type: Authentication
  url: authentication/papercups-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/papercups-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/papercups
- group: company
  title: ''
  type: Website
  url: https://papercups.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.papercups.io
- group: commercial
  href: https://artifacts.apis.io/papercups/plans/papercups-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/papercups-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/papercups/rate-limits/papercups-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/papercups-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/papercups/finops/papercups-finops.yml
  title: ''
  type: FinOps
  url: finops/papercups-finops.yml
created: '2026-06-20'
description: Papercups is an open-source customer-messaging and live-chat platform built on Elixir/Phoenix, positioned as a self-hosted alternative to Intercom. It exposes a REST API for conversations, messages, and customers, a realtime chat surface over Phoenix WebSocket channels, and outbound webhooks. The project is in maintenance mode (community-maintained, no major new features).
finops:
- has_sources: true
  method: generated
  name: Papercups Finops
  primary_unit: ''
  service_category: Customer Engagement and Support
  slug: papercups-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/papercups.png
layout: provider
modified: '2026-06-20'
name: Papercups
nav: Providers
network: true
overview: 'Papercups publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Realtime Chat API (WebSocket / Phoenix Channels), Conversations API, Customers API, and 4 more. Tagged areas include Customer Messaging, Live Chat, Open Source, Support, and Intercom Alternative.


  The Papercups catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Papercups'' developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Papercups Plans Pricing
  plan_count: 2
  slug: papercups-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: Papercups Rate Limits
  slug: papercups-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Papercups — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: papercups-asyncapi-spectral-rules
score:
  band: thin
  composite: 27.3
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
    base: 29.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.29
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 11.4
    contract_quality: 52.5
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 27.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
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
screenshot: https://apis.io/screenshots/papercups/papercups-2026-06-20T191348.png
security:
- kind: authentication
  name: Papercups Authentication
  slug: papercups-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Papercups Domain Security
  slug: papercups-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: papercups
tags:
- Customer Messaging
- Live Chat
- Open Source
- Support
- Intercom Alternative
- Real-Time
website: https://papercups.io
---
