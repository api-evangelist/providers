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
- description: Pipy exposes an Admin UI and administrative interface, accessible via the built-in repo-mode HTTP server (default port 6060). The administrative surface allows operators to manage Pipy repositories, c
  name: Pipy Admin API
  slug: admin-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/pipy/plans/pipy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pipy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pipy/rate-limits/pipy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pipy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pipy/finops/pipy-finops.yml
  title: ''
  type: FinOps
  url: finops/pipy-finops.yml
- group: auth
  href: https://artifacts.apis.io/pipy/security/pipy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pipy-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pipy
- group: company
  title: Pipy Website
  type: Website
  url: https://flomesh.io/pipy
- group: docs
  title: Pipy Documentation
  type: Documentation
  url: https://flomesh.io/pipy/docs
- group: start
  title: Pipy Quick Start
  type: GettingStarted
  url: https://flomesh.io/pipy/docs/getting-started/quick-start
- group: other
  title: Pipy Downloads
  type: Download
  url: https://flomesh.io/pipy/download
- group: company
  title: Flomesh Blog
  type: Blog
  url: https://blog.flomesh.io
- group: build
  title: Pipy GitHub Repository
  type: GitHubOrg
  url: https://github.com/flomesh-io/pipy
- group: company
  title: Pipy on Twitter
  type: Twitter
  url: https://twitter.com/pipyproxy
created: '2026-04-28'
description: Pipy is a high-performance, programmable network proxy designed for cloud, edge, and IoT environments. Written in C++ with an embedded JavaScript engine (PipyJS), it provides a small footprint, broad CPU architecture support, and a modular filter-based architecture for protocol conversion, traffic recording, message signing, and other networking tasks. Pipy is developed by Flomesh.
finops:
- has_sources: false
  method: generated
  name: Pipy Finops
  primary_unit: request
  service_category: API
  slug: pipy-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pipy.png
layout: provider
modified: '2026-04-28'
name: Pipy
nav: Providers
network: true
overview: 'Pipy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Proxy, Networking, Edge, Cloud, and IoT.


  Pipy''s developer surface includes documentation, getting-started guide, engineering blog, and 9 more developer resources.'
plans:
- name: Pipy Plans Pricing
  plan_count: 3
  slug: pipy-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Pipy Rate Limits
  slug: pipy-rate-limits
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 13.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.93
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 10.9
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
screenshot: https://apis.io/screenshots/pipy/pipy-2026-10-11T112600.png
security:
- kind: domain-security
  name: Pipy Domain Security
  slug: pipy-domain-security
  summary_line: TLSv1.3
slug: pipy
tags:
- Proxy
- Networking
- Edge
- Cloud
- IoT
website: https://flomesh.io/pipy
---
