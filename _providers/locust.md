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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Open source distributed load testing tool. Tests are written in Python by defining User classes and tasks; tests can be run from a web UI, the command line, or embedded as a library.
  name: Locust
  slug: locust
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/locust/plans/locust-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/locust-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/locust/rate-limits/locust-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/locust-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/locust/finops/locust-finops.yml
  title: ''
  type: FinOps
  url: finops/locust-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/locustio/locust/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/locustio/locust/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/locustio/locust/blob/master/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/locustio/locust/blob/master/.github/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/locust/security/locust-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/locust-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://locust.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.locust.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/locustio
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/locustio/locust
- group: commercial
  title: ''
  type: License
  url: https://github.com/locustio/locust/blob/master/LICENSE
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.locust.io/llms.txt
created: '2026-03-25'
description: Locust is an open source load testing tool written in Python that lets you define user behavior with code and swarm your system with millions of simultaneous users. Supports HTTP, WebSocket, MQTT, SocketIO, PostgreSQL, MongoDB, and other protocols via pluggable user classes, with a real-time web UI for orchestrating tests.
finops:
- has_sources: false
  method: generated
  name: Locust Finops
  primary_unit: request
  service_category: API
  slug: locust-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/locust.png
layout: provider
modified: '2026-04-28'
name: Locust
nav: Providers
network: true
overview: 'Locust is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Load Testing, Performance Testing, Open Source, Python, and Testing.


  Locust''s developer surface includes documentation and 13 more developer resources.'
plans:
- name: Locust Plans Pricing
  plan_count: 3
  slug: locust-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Locust Rate Limits
  slug: locust-rate-limits
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: base
      contribution: 6.71
      facet: open_source
      score: 85.0
      weight: 0.1
    base: 17.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.38
  coverage:
    artifact_dirs: 7
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 85.0
  previous_composite: 23.4
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/locust/locust-2026-06-20T184648.png
security:
- kind: domain-security
  name: Locust Domain Security
  slug: locust-domain-security
  summary_line: TLSv1.3 · HSTS
slug: locust
tags:
- Load Testing
- Performance Testing
- Open Source
- Python
- Testing
website: https://locust.io
---
