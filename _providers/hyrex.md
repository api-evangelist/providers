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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: gRPC GatewayService (package hyrex.performanceserver) that the official Hyrex Python and TypeScript SDKs use to talk to Hyrex Cloud when HYREX_API_KEY is set. It covers enqueue/dequeue of task runs, t
  name: Hyrex Cloud Gateway gRPC API
  slug: hyrex-cloud-gateway
artifact_total: 5
common:
- group: build
  href: https://artifacts.apis.io/hyrex/cli/hyrex-cli.yml
  title: ''
  type: CLI
  url: cli/hyrex-cli.yml
- group: design
  href: https://artifacts.apis.io/hyrex/conventions/hyrex-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hyrex-conventions.yml
- group: design
  href: https://artifacts.apis.io/hyrex/conventions/hyrex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hyrex-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hyrex/authentication/hyrex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hyrex-authentication.yml
- group: operate
  href: https://artifacts.apis.io/hyrex/lifecycle/hyrex-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/hyrex-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hyrex/lifecycle/hyrex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hyrex-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/hyrex/hosts/hyrex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hyrex-hosts.yml
- group: other
  href: https://artifacts.apis.io/hyrex/vendors/hyrex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hyrex-vendors.yml
- group: build
  href: https://artifacts.apis.io/hyrex/packages/hyrex-packages.yml
  title: ''
  type: SDKs
  url: packages/hyrex-packages.yml
- group: build
  href: https://artifacts.apis.io/hyrex/packages/hyrex-packages.yml
  title: ''
  type: Packages
  url: packages/hyrex-packages.yml
- group: auth
  href: https://artifacts.apis.io/hyrex/security/hyrex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyrex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hyrex.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hyrex-labs
created: '2026-12-16'
description: Hyrex (Hyrex Labs, Y Combinator S24, San Francisco) builds an open-source task orchestration framework that uses PostgreSQL, or its hosted Hyrex Cloud, as a durable task queue. Developers define tasks in Python or TypeScript, send them to be processed asynchronously by workers, and get tasks that are controllable, observable, large-scale and durable ("COLD"). The SDKs are published on GitHub and PyPI.
image: https://avatars.githubusercontent.com/u/182822159?v=4
layout: provider
modified: '2026-12-16'
name: Hyrex
nav: Providers
network: true
overview: 'Hyrex is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Task Orchestration, Task Queue, PostgreSQL, and Background Jobs.


  Hyrex''s developer surface includes CLI, authentication, and 11 more developer resources.'
plans:
- name: Hyrex Plans Pricing
  plan_count: 0
  slug: hyrex-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Hyrex Rate Limits
  slug: hyrex-rate-limits
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 20.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.66
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 14.7
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Hyrex Authentication
  slug: hyrex-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Hyrex Domain Security
  slug: hyrex-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hyrex
tags:
- Company
- Task Orchestration
- Task Queue
- PostgreSQL
- Background Jobs
- Workflows
- Open Source
- Developer Tools
- Python
- TypeScript
website: https://www.hyrex.io
---
