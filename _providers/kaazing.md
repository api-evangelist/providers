---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Kaazing Gateway version 5, covering WebSocket, JMS, AMQP, and related protocols.
  name: Kaazing Gateway API
  slug: kaazing-gateway-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/kaazing/hosts/kaazing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaazing-hosts.yml
- group: auth
  href: https://artifacts.apis.io/kaazing/security/kaazing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaazing-domain-security.yml
created: '2026-11-29'
description: Kaazing provides high‑performance, real‑time streaming and messaging solutions that enable developers to build interactive web applications. Their platform includes the Kaazing Gateway for secure, low‑latency data transport and a suite of client SDKs supporting WebSocket, MQTT, and other protocols. Kaazing serves enterprises needing scalable, bidirectional communication for use cases such as live dashboards, collaborative tools, and IoT data streams. The company emphasizes security, performance, and ease of integration across cloud and on‑premises environments.
layout: provider
modified: '2026-11-29'
name: Kaazing
nav: Providers
network: true
overview: Kaazing is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real-Time, Streaming, Messaging, and WebSocket.
random_paper: 21
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kaazing Domain Security
  slug: kaazing-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kaazing
tags:
- Company
- Real-Time
- Streaming
- Messaging
- WebSocket
website: https://kaazing.com
---
