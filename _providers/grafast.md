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
- description: Grafast's plan-based GraphQL execution engine, providing a drop-in replacement for graphql-js execute with plan resolvers, operation planning, and efficient batched execution to eliminate N+1 query pr
  name: Grafast GraphQL API
  slug: grafast-graphql
artifact_total: 3
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/graphile/crystal/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/graphile/crystal/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/graphile/.github/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/graphile/crystal/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/graphile/crystal/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/grafast/security/grafast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grafast-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grafast.org/
- group: docs
  title: ''
  type: Documentation
  url: https://grafast.org/grafast/
- group: start
  title: ''
  type: GettingStarted
  url: https://grafast.org/grafast/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://grafast.org/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/grafast
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/graphile/crystal
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/graphile
- group: commercial
  title: ''
  type: Pricing
  url: https://grafast.org/support/
- group: commercial
  href: https://artifacts.apis.io/grafast/plans/grafast-plans.md
  title: ''
  type: Plans
  url: plans/grafast-plans.md
- group: operate
  href: https://artifacts.apis.io/grafast/rate-limits/grafast-rate-limits.md
  title: ''
  type: RateLimits
  url: rate-limits/grafast-rate-limits.md
- group: commercial
  href: https://artifacts.apis.io/grafast/finops/grafast-finops.md
  title: ''
  type: FinOps
  url: finops/grafast-finops.md
- group: build
  title: ''
  type: npmPackage
  url: https://www.npmjs.com/package/grafast
created: '2026-06-14'
description: Next-generation PostgreSQL-backed GraphQL planning and execution engine from the Graphile project, replacing graphql-js execution with a plan-based approach to eliminate N+1 queries.
graphqls:
- description: Grafast is a next-generation planning and execution engine for GraphQL servers from the Graphile team, designed as a replacement for the graphql-js execution layer. Rather than resolving fields indivi
  name: Grafast GraphQL Execution Engine
  slug: grafast-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/grafast.png
layout: provider
modified: '2026-06-14'
name: Grafast
nav: Providers
network: true
overview: 'Grafast is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, PostgreSQL, Query Planning, Execution Engine, and Node.js.


  Grafast''s developer surface includes documentation, getting-started guide, engineering blog, pricing, and 14 more developer resources.'
random_paper: 24
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    - against: base
      contribution: 4.01
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 24.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 45.1
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 65.0
  previous_composite: 26.7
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
screenshot: https://apis.io/screenshots/grafast/grafast-2026-06-20T182315.png
security:
- kind: domain-security
  name: Grafast Domain Security
  slug: grafast-domain-security
  summary_line: TLSv1.3
slug: grafast
tags:
- GraphQL
- PostgreSQL
- Query Planning
- Execution Engine
- Node.js
- Open Source
- Performance
website: https://grafast.org/
---
