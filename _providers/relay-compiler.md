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
api_count: 2
apis:
- description: The Relay Compiler is Meta's ahead-of-time GraphQL compiler that generates optimized runtime artifacts and type-safe code for Relay applications. It processes GraphQL fragments in JavaScript/TypeScrip
  name: Relay Compiler
  slug: relay-compiler
- description: The Relay Runtime provides the client-side execution environment for Relay applications. It includes the normalized in-memory store, network layer, and React hooks including usePreloadedQuery, useFrag
  name: Relay Runtime
  slug: relay-runtime
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/relay-compiler/plans/relay-compiler-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/relay-compiler-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/relay-compiler/rate-limits/relay-compiler-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/relay-compiler-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/relay-compiler/finops/relay-compiler-finops.yml
  title: ''
  type: FinOps
  url: finops/relay-compiler-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/facebook/relay/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/facebook/relay/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/facebook/relay/blob/main/.github/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/facebook/relay/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/relay-compiler/security/relay-compiler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relay-compiler-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://relay.dev
- group: docs
  title: ''
  type: Documentation
  url: https://relay.dev/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/facebook/relay
- group: build
  title: ''
  type: npm Package
  url: https://www.npmjs.com/package/relay-compiler
- group: company
  title: ''
  type: Blog
  url: https://relay.dev/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/facebook/relay/releases
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/relay-compiler/refs/heads/main/json-ld/relay-compiler-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/relay-compiler/refs/heads/main/vocabulary/relay-compiler-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/relay-compiler/terms/relay-compiler-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/relay-compiler-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/relay-compiler/data-license/relay-compiler-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/relay-compiler-data-license.yml
created: '2026-03-25'
description: Relay is Meta's open-source JavaScript framework and ahead-of-time GraphQL compiler for building data-driven React applications. The Relay Compiler scans JavaScript code for GraphQL fragments, aggregates and optimizes data requirements for entire apps, pre-computes queries at build time for efficient runtime performance, and generates TypeScript/Flow types for React components. It supports pagination, mutations, subscriptions, and deferred data streaming via GraphQL directives.
finops:
- has_sources: false
  method: generated
  name: Relay Compiler Finops
  primary_unit: request
  service_category: API
  slug: relay-compiler-finops
  template: true
graphqls:
- description: The Relay Compiler is Meta's ahead-of-time GraphQL compiler that generates optimized runtime artifacts and type-safe code for Relay applications. It processes GraphQL fragments in JavaScript/TypeScrip
  name: Relay Compiler GraphQL API
  slug: relay-compiler-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/relay-compiler.png
jsonld:
- class_count: 0
  name: Relay Compiler Context
  property_count: 20
  slug: relay-compiler-context
layout: provider
modified: '2026-05-02'
name: Relay Compiler
nav: Providers
network: true
overview: 'Relay Compiler is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Code Generation, GraphQL, React, Meta, and Open Source.


  The Relay Compiler catalog on APIs.io includes 1 JSON-LD context.


  Relay Compiler''s developer surface includes documentation, engineering blog, changelog, and 15 more developer resources.'
plans:
- name: Relay Compiler Plans Pricing
  plan_count: 3
  slug: relay-compiler-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Relay Compiler Rate Limits
  slug: relay-compiler-rate-limits
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: base
      contribution: 4.48
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 20.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.27
  coverage:
    artifact_dirs: 13
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 12.7
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 65.0
  previous_composite: 23.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/relay-compiler/relay-compiler-2026-06-20T192823.png
security:
- kind: domain-security
  name: Relay Compiler Domain Security
  slug: relay-compiler-domain-security
  summary_line: TLSv1.3
slug: relay-compiler
tags:
- Code Generation
- GraphQL
- React
- Meta
- Open Source
- TypeScript
- Build Tools
website: https://relay.dev
---
