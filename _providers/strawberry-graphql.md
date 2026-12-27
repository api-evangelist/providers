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
  band: agent-aware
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Code-first GraphQL API built with Strawberry, using Python type hints and dataclasses to define schemas. Supports queries, mutations, subscriptions, federation, dataloaders, and schema/field extension
  name: Strawberry GraphQL API
  slug: graphql-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/strawberry-graphql/security/strawberry-graphql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strawberry-graphql-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://strawberry.rocks/
- group: docs
  title: ''
  type: Documentation
  url: https://strawberry.rocks/docs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/strawberry-graphql
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/strawberry-graphql
- group: commercial
  title: ''
  type: Pricing
  url: https://opencollective.com/strawberry-graphql
- group: commercial
  href: https://artifacts.apis.io/strawberry-graphql/plans/strawberry-graphql-plans.md
  title: ''
  type: Plans
  url: plans/strawberry-graphql-plans.md
- group: operate
  href: https://artifacts.apis.io/strawberry-graphql/rate-limits/strawberry-graphql-rate-limits.md
  title: ''
  type: RateLimits
  url: rate-limits/strawberry-graphql-rate-limits.md
- group: commercial
  href: https://artifacts.apis.io/strawberry-graphql/finops/strawberry-graphql-finops.md
  title: ''
  type: FinOps
  url: finops/strawberry-graphql-finops.md
created: 2026-06-14
description: Python GraphQL library using code-first schema creation with Python type hints and dataclasses, supporting ASGI/WSGI frameworks, subscriptions, federation, and schema directives. Delivers more than 6 million downloads per month.
graphqls:
- description: Strawberry is a code-first Python library for building GraphQL APIs using Python type hints and dataclasses. Rather than hosting a GraphQL endpoint, it is a framework developers embed in their own app
  name: Strawberry GraphQL GraphQL API
  slug: strawberry-graphql-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/strawberry-graphql.png
layout: provider
modified: '2026-09-16'
name: Strawberry GraphQL
nav: Providers
network: true
overview: 'Strawberry GraphQL is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, Python, Open Source, Code-First, and Federation.


  Strawberry GraphQL''s developer surface includes documentation, pricing, and 7 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 22.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.13
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 45.1
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 20.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/strawberry-graphql/strawberry-graphql-2026-06-20T194613.png
security:
- kind: domain-security
  name: Strawberry GraphQL Domain Security
  slug: strawberry-graphql-domain-security
  summary_line: TLSv1.3 · HSTS
slug: strawberry-graphql
tags:
- GraphQL
- Python
- Open Source
- Code-First
- Federation
website: https://strawberry.rocks/
---
