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
- description: Schema-first Go library for building type-safe GraphQL servers with automatic code generation, resolver scaffolding, DataLoader integration, subscriptions, and middleware support.
  name: gqlgen GraphQL API
  slug: graphql-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/gqlgen/security/gqlgen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gqlgen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gqlgen.com/
- group: docs
  title: ''
  type: Documentation
  url: https://gqlgen.com/getting-started/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/posts/alsgladkikh_graphql-in-go-gqlgen-tutorial-activity-7086977174150221824-Ksa8
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/99designs/gqlgen
- group: commercial
  title: ''
  type: Pricing
  url: https://pkg.go.dev/github.com/99designs/gqlgen
- group: commercial
  href: https://artifacts.apis.io/gqlgen/plans/gqlgen-plans.md
  title: ''
  type: Plans
  url: plans/gqlgen-plans.md
- group: operate
  href: https://artifacts.apis.io/gqlgen/rate-limits/gqlgen-rate-limits.md
  title: ''
  type: RateLimits
  url: rate-limits/gqlgen-rate-limits.md
- group: commercial
  href: https://artifacts.apis.io/gqlgen/finops/gqlgen-finops.md
  title: ''
  type: FinOps
  url: finops/gqlgen-finops.md
created: 2026-06-14
description: Go library for building GraphQL servers with a schema-first approach, automatic code generation for resolvers and models, DataLoader support, and OpenTelemetry tracing.
graphqls:
- description: 'gqlgen is a schema-first Go library for building type-safe GraphQL servers. It takes a GraphQL SDL schema as input and generates Go server-side boilerplate — resolver interfaces, model structs, and a '
  name: gqlgen GraphQL API
  slug: gqlgen-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gqlgen.png
layout: provider
modified: '2026-06-14'
name: gqlgen
nav: Providers
network: true
overview: 'gqlgen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, Go, Code Generation, Schema-First, and Open Source.


  gqlgen''s developer surface includes documentation, pricing, and 7 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 18.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.49
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 16.5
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
screenshot: https://apis.io/screenshots/gqlgen/gqlgen-2026-06-20T182306.png
security:
- kind: domain-security
  name: gqlgen Domain Security
  slug: gqlgen-domain-security
  summary_line: TLSv1.3
slug: gqlgen
tags:
- GraphQL
- Go
- Code Generation
- Schema-First
- Open Source
website: https://gqlgen.com/
---
