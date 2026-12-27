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
    agent_skills: verified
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RedwoodJS exposes a schema-first GraphQL API via GraphQL Yoga at the /graphql endpoint. SDL files define queries and mutations while service functions act as resolvers; Redwood combines them automatic
  name: RedwoodJS GraphQL API
  slug: graphql-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/redwoodjs/security/redwoodjs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redwoodjs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redwoodjs.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.redwoodjs.com/docs/introduction
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/redwoodjs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/redwoodjs
- group: commercial
  title: ''
  type: Pricing
  url: https://redwoodjs.com/pricing
- group: commercial
  href: https://artifacts.apis.io/redwoodjs/plans/redwoodjs-plans.md
  title: ''
  type: Plans
  url: plans/redwoodjs-plans.md
- group: operate
  href: https://artifacts.apis.io/redwoodjs/rate-limits/redwoodjs-rate-limits.md
  title: ''
  type: RateLimits
  url: rate-limits/redwoodjs-rate-limits.md
- group: commercial
  href: https://artifacts.apis.io/redwoodjs/finops/redwoodjs-finops.md
  title: ''
  type: FinOps
  url: finops/redwoodjs-finops.md
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/redwoodjs/local-ci
created: 2026-06-14
description: Full-stack JavaScript framework with a built-in GraphQL API layer (Yoga + Envelop stack), schema-first development, and automatic SDL generation for Prisma-backed services.
graphqls:
- description: RedwoodJS exposes a schema-first GraphQL API powered by GraphQL Yoga and the Envelop plugin system. SDL files (*.sdl.ts) declare types, queries, and mutations while service functions serve as resolver
  name: RedwoodJS GraphQL API
  slug: redwoodjs-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/redwoodjs.png
layout: provider
modified: '2026-06-14'
name: RedwoodJS
nav: Providers
network: true
overview: 'RedwoodJS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, Full-Stack, JavaScript, Prisma, and React.


  RedwoodJS''s developer surface includes documentation, pricing, and 8 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 20.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.97
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 15.6
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 19.0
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
screenshot: https://apis.io/screenshots/redwoodjs/redwoodjs-2026-06-20T192742.png
security:
- kind: domain-security
  name: RedwoodJS Domain Security
  slug: redwoodjs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: redwoodjs
tags:
- GraphQL
- Full-Stack
- JavaScript
- Prisma
- React
- Framework
website: https://redwoodjs.com
---
