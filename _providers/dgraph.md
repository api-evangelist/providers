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
- description: Native GraphQL API layer that auto-generates queries, mutations, and real-time subscriptions from a user-defined schema, backed by Dgraph's distributed graph engine.
  name: Dgraph GraphQL API
  slug: dgraph-graphql-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/dgraph/security/dgraph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dgraph-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://site.dgraph.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dgraph.io/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dgraph-labs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dgraph-io
- group: company
  title: ''
  type: Blog
  url: https://discuss.dgraph.io/c/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://site.dgraph.io/pricing
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/dgraph/refs/heads/main/plans/dgraph-plans.md
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/dgraph/refs/heads/main/rate-limits/dgraph-rate-limits.md
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/dgraph/refs/heads/main/finops/dgraph-finops.md
- group: start
  title: ''
  type: CloudConsole
  url: https://cloud.dgraph.io/
- group: other
  title: ''
  type: Discuss
  url: https://discuss.dgraph.io/
created: '2026-06-14'
description: Distributed graph database with a native GraphQL API, automatic type enforcement, real-time subscriptions, horizontal scaling, and built-in authorization directives.
graphqls:
- description: Dgraph provides a native GraphQL API layer that sits directly on top of its distributed graph backend. Unlike adapter-based GraphQL implementations, Dgraph generates a complete GraphQL API — including
  name: Dgraph GraphQL API
  slug: dgraph-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dgraph.png
layout: provider
modified: '2026-06-14'
name: Dgraph
nav: Providers
network: true
overview: 'Dgraph is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, Graph Database, Distributed Database, Real-Time, and Open Source.


  Dgraph''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 19.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.63
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 17.6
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
screenshot: https://apis.io/screenshots/dgraph/dgraph-2026-06-20T175958.png
security:
- kind: domain-security
  name: Dgraph Domain Security
  slug: dgraph-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dgraph
tags:
- GraphQL
- Graph Database
- Distributed Database
- Real-Time
- Open Source
- Knowledge Graph
website: https://site.dgraph.io/
---
