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
- description: Minimal, type-safe GraphQL client API supporting HTTP and in-memory transports, custom scalars, file uploads, and a composable extension system for JavaScript and TypeScript applications.
  name: GraphQL Request GraphQL API
  slug: graphql-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://graffle.js.org/updates/
- group: auth
  href: https://artifacts.apis.io/graphql-request/security/graphql-request-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graphql-request-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://graffle.js.org
- group: docs
  title: ''
  type: Documentation
  url: https://graffle.js.org/guides/getting-started
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/graphql-portal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/graffle-js/graffle
- group: commercial
  title: ''
  type: Pricing
  url: https://github.com/sponsors/jasonkuhrt
- group: build
  title: ''
  type: NpmPackage
  url: https://www.npmjs.com/package/graphql-request
- group: commercial
  href: https://artifacts.apis.io/graphql-request/plans/graphql-request-plans.md
  title: ''
  type: Plans
  url: plans/graphql-request-plans.md
- group: operate
  href: https://artifacts.apis.io/graphql-request/rate-limits/graphql-request-rate-limits.md
  title: ''
  type: RateLimits
  url: rate-limits/graphql-request-rate-limits.md
- group: commercial
  href: https://artifacts.apis.io/graphql-request/finops/graphql-request-finops.md
  title: ''
  type: FinOps
  url: finops/graphql-request-finops.md
created: 2026-06-14
description: Minimal, isomorphic GraphQL client for JavaScript/TypeScript originally from the Prisma team, now evolved into Graffle — with support for file uploads, batch requests, custom headers, TypeScript type inference, and a powerful extension system. Runs in Node.js and browsers.
graphqls:
- description: GraphQL Request (now evolved into **Graffle**) is a minimal, isomorphic GraphQL client library for JavaScript and TypeScript. It does not expose a hosted GraphQL endpoint of its own — instead, it is a
  name: GraphQL Request GraphQL API
  slug: graphql-request-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/graphql-request.png
layout: provider
modified: '2026-10-06'
name: GraphQL Request
nav: Providers
network: true
overview: 'GraphQL Request is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, GraphQL Client, JavaScript, TypeScript, and Open Source.


  GraphQL Request''s developer surface includes engineering blog, documentation, pricing, and 8 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 21.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.86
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
    contract_quality: 45.1
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 19.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/graphql-request/graphql-request-2026-06-20T182337.png
security:
- kind: domain-security
  name: GraphQL Request Domain Security
  slug: graphql-request-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: graphql-request
tags:
- GraphQL
- GraphQL Client
- JavaScript
- TypeScript
- Open Source
- Isomorphic
website: https://graffle.js.org
---
