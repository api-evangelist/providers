---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the Runscope (now BlazeMeter API Monitoring) platform. Manages buckets, API tests, environments, scheduled runs, and test results, plus account administration. Authenticated with OAuth2 b
  name: Runscope API Monitoring API
  slug: runscope-api-monitoring-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.blazemeter.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.blazemeter.com/product/api-monitoring
- group: docs
  title: ''
  type: Documentation
  url: https://help.blazemeter.com/apidocs/api-monitoring/index.htm
- group: docs
  title: ''
  type: APIReference
  url: https://help.blazemeter.com/apidocs/api-monitoring/index.htm
- group: operate
  title: ''
  type: Support
  url: https://help.blazemeter.com
- group: company
  title: ''
  type: Blog
  url: https://www.blazemeter.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.blazemeter.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.blazemeter.com
- group: auth
  href: https://artifacts.apis.io/runscope/authentication/runscope-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runscope-authentication.yml
- group: agent
  href: https://artifacts.apis.io/runscope/well-known/runscope-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runscope-well-known.yml
- group: auth
  href: https://artifacts.apis.io/runscope/security/runscope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runscope-domain-security.yml
- group: design
  href: https://artifacts.apis.io/runscope/lifecycle/runscope-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/runscope-lifecycle.yml
created: '2026-07-17'
description: Runscope is an API monitoring and testing platform that lets teams create, schedule, and run automated tests against their APIs to catch performance problems, uptime issues, and functional regressions before customers do. Originally an independent, a16z-backed startup, Runscope was acquired by CA Technologies in 2017 and is now delivered as the API Monitoring capability of BlazeMeter (a Perforce company). The product exposes a REST API for managing buckets, tests, environments, and test results, along with scheduled runs, integrations, and real-user Radar monitoring.
image: https://www.blazemeter.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Runscope
nav: Providers
network: true
overview: 'Runscope is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, API Monitoring, API Testing, Observability, and Synthetic Monitoring.


  Runscope''s developer surface includes documentation, API reference, support, engineering blog, pricing, authentication, and 6 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 19.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.08
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 18.1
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
screenshot: https://apis.io/screenshots/runscope/runscope-2026-09-02T154210.png
security:
- kind: authentication
  name: Runscope Authentication
  slug: runscope-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Runscope Domain Security
  slug: runscope-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: runscope
tags:
- Company
- API Monitoring
- API Testing
- Observability
- Synthetic Monitoring
- Developer Tools
- Quality Assurance
website: https://www.blazemeter.com/
---
