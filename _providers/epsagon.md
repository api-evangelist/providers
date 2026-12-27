---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
api_count: 0
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/epsagon/hosts/epsagon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epsagon-hosts.yml
- group: build
  href: https://artifacts.apis.io/epsagon/packages/epsagon-packages.yml
  title: ''
  type: SDKs
  url: packages/epsagon-packages.yml
- group: build
  href: https://artifacts.apis.io/epsagon/packages/epsagon-packages.yml
  title: ''
  type: Packages
  url: packages/epsagon-packages.yml
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/epsagon
coverage:
  checked: '2026-11-25'
  detail: 'Epsagon was sunset after its 2021 Cisco acquisition: epsagon.com, docs.epsagon.com and api.epsagon.com no longer resolve in DNS, leaving only the github.com/epsagon org and frozen SDKs last released 2021-2023.'
  evidence:
  - status: 0
    url: https://epsagon.com/
  - status: 0
    url: https://docs.epsagon.com/
  - status: 200
    url: https://github.com/epsagon
  reason: defunct
  state: none
created: '2026-07-17'
description: Epsagon was an observability and application performance monitoring (APM) company, founded in 2017, that provided automated distributed tracing for serverless and containerized applications — AWS Lambda, Node.js, Python, Go, .NET, Ruby, and Java — correlating traces, metrics, and logs to help teams identify and fix problems fast without manual instrumentation. Epsagon was acquired by Cisco in 2021 and folded into Cisco's observability portfolio, after which the product was sunset. The epsagon.com developer surface (docs, dashboard, and API subdomains) no longer resolves. Its surviving public footprint is the github.com/epsagon organization and the first-party instrumentation SDKs still hosted on npm, PyPI, RubyGems, Go modules, NuGet, and Maven Central. This profile captures that remaining, verifiable footprint.
image: https://avatars.githubusercontent.com/u/32390774?v=4
layout: provider
modified: '2026-11-25'
name: Epsagon
nav: Providers
network: true
overview: Epsagon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Observability, Monitoring, Application Performance Monitoring, and Distributed Tracing.
random_paper: 29
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/epsagon/epsagon-2026-07-25T213539.png
slug: epsagon
tags:
- Company
- Observability
- Monitoring
- Application Performance Monitoring
- Distributed Tracing
- Serverless
- Containers
- OpenTelemetry
---
