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
  - '{''url'': ''https://masstransit.io/'', ''status'': 307, ''note'': ''declared website redirects to https://masstransit.massient.com/ — a different registrable domain (masstransit.io -> massient.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MassTransit provides a consistent abstraction on top of message transports like RabbitMQ, Azure Service Bus, and Amazon SQS, with support for sagas, state machines, routing slip activities, and a stan
  name: MassTransit Messaging Framework
  slug: masstransit-messaging
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/masstransit/plans/masstransit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/masstransit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/masstransit/rate-limits/masstransit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/masstransit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/masstransit/finops/masstransit-finops.yml
  title: ''
  type: FinOps
  url: finops/masstransit-finops.yml
- group: auth
  href: https://artifacts.apis.io/masstransit/security/masstransit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/masstransit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://masstransit.io/
- group: docs
  title: ''
  type: Documentation
  url: https://masstransit.io/documentation/concepts
- group: start
  title: ''
  type: GettingStarted
  url: https://masstransit.io/quick-starts
- group: build
  title: ''
  type: GitHub
  url: https://github.com/MassTransit/MassTransit
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/rNpQgYn
- group: other
  title: ''
  type: NuGet
  url: https://www.nuget.org/packages/MassTransit
created: '2026-03-26'
description: MassTransit is a free, open source distributed application framework for .NET that makes it easy to create applications and services that leverage message-based, loosely-coupled asynchronous communication for higher availability, reliability, and scalability.
finops:
- has_sources: false
  method: generated
  name: MassTransit Finops
  primary_unit: request
  service_category: API
  slug: masstransit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/masstransit.png
json_schemas:
- name: MassTransit Message Envelope
  property_count: 15
  slug: masstransit-message-envelope
- name: MassTransit Saga State
  property_count: 8
  slug: masstransit-saga-state
layout: provider
modified: '2026-04-28'
name: MassTransit
nav: Providers
network: true
overview: 'MassTransit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include .NET, Event-Driven, Message Bus, Messaging, and Open Source.


  The MassTransit catalog on APIs.io includes 1 Spectral governance ruleset.


  MassTransit''s developer surface includes documentation, getting-started guide, GitHub presence, and 7 more developer resources.'
plans:
- name: MassTransit Plans Pricing
  plan_count: 3
  slug: masstransit-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: MassTransit Rate Limits
  slug: masstransit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: MassTransit — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: masstransit-jsonschema-spectral-rules
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 19.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 14.3
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 17.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/masstransit/masstransit-2026-06-20T185019.png
security:
- kind: domain-security
  name: MassTransit Domain Security
  slug: masstransit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: masstransit
tags:
- .NET
- Event-Driven
- Message Bus
- Messaging
- Open Source
- Sagas
website: https://masstransit.io/
---
