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
- description: Fully-typed TypeScript client generated from any GraphQL schema, enabling type-safe query building with IDE auto-completion, batching support, subscriptions, and zero runtime dependencies across brows
  name: Genql GraphQL API
  slug: graphql-api
artifact_total: 6
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/remorses/genql/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/remorses/genql/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/remorses/genql/blob/master/CODE_OF_CONDUCT.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/remorses/genql/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/genql/security/genql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genql-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genql.dev
- group: docs
  title: ''
  type: Documentation
  url: https://genql.dev/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/remorses/genql
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.genql.dev
- group: commercial
  href: https://artifacts.apis.io/genql/plans/genql-plans.md
  title: ''
  type: Plans
  url: plans/genql-plans.md
- group: operate
  href: https://artifacts.apis.io/genql/rate-limits/genql-rate-limits.md
  title: ''
  type: RateLimits
  url: rate-limits/genql-rate-limits.md
- group: commercial
  href: https://artifacts.apis.io/genql/finops/genql-finops.md
  title: ''
  type: FinOps
  url: finops/genql-finops.md
- group: commercial
  href: https://artifacts.apis.io/genql/terms/genql-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/genql-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/genql/data-license/genql-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/genql-data-license.yml
created: '2026-03-25'
description: TypeScript code generator and GraphQL client that generates a fully-typed client from any GraphQL schema, supporting batched queries, retries, and works with any HTTP endpoint.
finops:
- has_sources: false
  method: generated
  name: Genql Finops
  primary_unit: request
  service_category: API
  slug: genql-finops
  template: true
graphqls:
- description: Genql is a TypeScript code generator and type-safe GraphQL client library. It does **not** expose a hosted GraphQL server or API endpoint of its own. Instead, it reads any GraphQL schema (from a local
  name: Genql GraphQL API
  slug: genql-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/genql.png
layout: provider
modified: '2026-06-14'
name: Genql
nav: Providers
network: true
overview: 'Genql is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, TypeScript, Code Generation, SDK, and Developer Tools.


  Genql''s developer surface includes documentation, changelog, and 12 more developer resources.'
plans:
- name: Genql Plans Pricing
  plan_count: 3
  slug: genql-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: Genql Rate Limits
  slug: genql-rate-limits
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    - against: base
      contribution: 1.53
      facet: open_source
      score: 40.0
      weight: 0.1
    base: 24.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 40.0
  previous_composite: 24.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genql/genql-2026-06-20T181736.png
security:
- kind: domain-security
  name: Genql Domain Security
  slug: genql-domain-security
  summary_line: TLSv1.3 · HSTS
slug: genql
tags:
- GraphQL
- TypeScript
- Code Generation
- SDK
- Developer Tools
website: https://genql.dev
---
