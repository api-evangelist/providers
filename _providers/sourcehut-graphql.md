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
- description: The Sourcehut GraphQL API provides programmatic access to all sr.ht services including git hosting, Mercurial hosting, build pipelines, mailing lists, bug tracking, and account management. Each servic
  name: Sourcehut GraphQL API
  slug: graphql-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/sourcehut-graphql/security/sourcehut-graphql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sourcehut-graphql-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sourcehut.org/
- group: docs
  title: ''
  type: Documentation
  url: https://man.sr.ht/graphql.md
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sourcehut/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sourcehut
- group: commercial
  title: ''
  type: Pricing
  url: https://sourcehut.org/pricing/
- group: commercial
  href: https://artifacts.apis.io/sourcehut-graphql/plans/sourcehut-graphql-plans.md
  title: ''
  type: Plans
  url: plans/sourcehut-graphql-plans.md
- group: operate
  href: https://artifacts.apis.io/sourcehut-graphql/rate-limits/sourcehut-graphql-rate-limits.md
  title: ''
  type: RateLimits
  url: rate-limits/sourcehut-graphql-rate-limits.md
- group: commercial
  href: https://artifacts.apis.io/sourcehut-graphql/finops/sourcehut-graphql-finops.md
  title: ''
  type: FinOps
  url: finops/sourcehut-graphql-finops.md
- group: company
  title: ''
  type: Blog
  url: https://sourcehut.org/blog/index.xml
created: 2026-06-14
description: Sourcehut (sr.ht) is an open-source software forge offering version control, build automation, bug tracking, mailing lists, and more through a unified GraphQL API. Each service — git.sr.ht, builds.sr.ht, lists.sr.ht, todo.sr.ht, and others — exposes its own GraphQL endpoint at /query, enabling developers to query and manage their projects programmatically with a consistent interface.
graphqls:
- description: The Sourcehut (sr.ht) GraphQL API provides programmatic access to the git.sr.ht version control service. It exposes types for repositories, git objects (commits, trees, blobs, tags), references, acces
  name: Sourcehut GraphQL GraphQL API
  slug: sourcehut-graphql-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sourcehut-graphql.png
layout: provider
modified: '2026-09-16'
name: Sourcehut GraphQL
nav: Providers
network: true
overview: 'Sourcehut GraphQL is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, Developer Tools, Software Forge, Version Control, and Open Source.


  Sourcehut GraphQL''s developer surface includes documentation, pricing, engineering blog, and 7 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 21.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.2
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
    contract_quality: 40.2
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 19.2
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
screenshot: https://apis.io/screenshots/sourcehut-graphql/sourcehut-graphql-2026-06-20T194224.png
security:
- kind: domain-security
  name: Sourcehut GraphQL Domain Security
  slug: sourcehut-graphql-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sourcehut-graphql
tags:
- GraphQL
- Developer Tools
- Software Forge
- Version Control
- Open Source
- CI/CD
website: https://sourcehut.org/
---
