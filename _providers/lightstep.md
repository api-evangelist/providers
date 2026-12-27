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
  - '{''url'': ''https://lightstep.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.servicenow.com/products/observability.html — a different registrable domain (lightstep.com -> servicenow.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Lightstep API provides programmatic access to observability data including traces, spans, streams, dashboards, alerting conditions, and service health. It enables teams to manage their observabili
  name: Lightstep API
  slug: lightstep-api
artifact_total: 21
common:
- group: commercial
  href: https://artifacts.apis.io/lightstep/plans/lightstep-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lightstep-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lightstep/rate-limits/lightstep-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lightstep-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lightstep/finops/lightstep-finops.yml
  title: ''
  type: FinOps
  url: finops/lightstep-finops.yml
- group: auth
  href: https://artifacts.apis.io/lightstep/security/lightstep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightstep-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lightstep.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lightstep.com
- group: company
  title: ''
  type: Blog
  url: https://lightstep.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://lightstep.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.lightstep.com
- group: start
  title: ''
  type: Signup
  url: https://app.lightstep.com/signup
- group: operate
  title: ''
  type: Support
  url: https://lightstep.com/support
- group: build
  title: ''
  type: GitHub
  url: https://github.com/lightstep
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lightstep
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lightstep.com
- group: start
  title: ''
  type: OpenTelemetry
  url: https://docs.lightstep.com/docs/opentelemetry
created: '2026-03-26'
description: Lightstep, now ServiceNow Cloud Observability, is a distributed tracing and observability platform that helps teams monitor, debug, and optimize microservice performance. It provides deep visibility into distributed systems using OpenTelemetry-based tracing, metrics, and service health monitoring.
features:
- Now ServiceNow Cloud Observability after acquisition
- Community free for evaluation
- 'Enterprise: custom pricing through ServiceNow'
- Distributed tracing with intelligent sampling
- Service maps (Enterprise)
- Anomaly detection with notebooks
- OpenTelemetry-native
- Public API at api.lightstep.com
- Default 600 req/min/org
- Span ingest scales with plan
- Streams (saved span queries)
- Notebooks for collaborative root-cause analysis
- ServiceNow ITSM integration (Enterprise)
- API tokens per project
- Webhooks for streams and conditions
- AWS, GCP, Azure cloud support
finops:
- has_sources: true
  method: generated
  name: Lightstep Finops
  primary_unit: ''
  service_category: Observability
  slug: lightstep-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lightstep.png
layout: provider
modified: '2026-05-04'
name: Lightstep
nav: Providers
network: true
overview: 'Lightstep is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include APM, Distributed Tracing, Microservices, Monitoring, and Observability.


  Lightstep''s developer surface includes documentation, engineering blog, pricing, signup flow, support, GitHub presence, and 9 more developer resources.'
plans:
- name: Lightstep Plans Pricing
  plan_count: 2
  slug: lightstep-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: Lightstep Rate Limits
  slug: lightstep-rate-limits
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 27.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.68
  coverage:
    artifact_dirs: 9
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 23.8
  previous_composite: 26.7
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lightstep/lightstep-2026-06-20T184527.png
security:
- kind: domain-security
  name: Lightstep Domain Security
  slug: lightstep-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: lightstep
tags:
- APM
- Distributed Tracing
- Microservices
- Monitoring
- Observability
- OpenTelemetry
website: https://lightstep.com
---
