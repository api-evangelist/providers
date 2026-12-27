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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Executes EdgeQL queries over HTTP against a Gel/EdgeDB instance. Supports GET and POST requests with query, variables, globals, and config fields. Authentication uses HTTP Basic (password), Bearer tok
  name: EdgeDB EdgeQL HTTP API
  slug: edgeql-http-api
- description: 'Provides a GraphQL endpoint for querying an EdgeDB/Gel instance, supporting queries, mutations, and introspection. Enabled via the graphql extension in the schema. Authentication uses the same secret '
  name: EdgeDB GraphQL API
  slug: graphql-api
- description: Managed cloud database service for provisioning and operating EdgeDB/Gel instances. Accessible via the Gel CLI, web dashboard at cloud.geldata.com, and platform integrations. Supports secret key creat
  name: EdgeDB Cloud Management
  slug: cloud-management
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/edgedb/security/edgedb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edgedb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.geldata.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.geldata.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/geldata
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/geldata
- group: company
  title: ''
  type: Blog
  url: https://www.geldata.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.geldata.com/pricing
- group: other
  title: ''
  type: X
  url: https://twitter.com/geldata
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.geldata.com/updates
- group: commercial
  href: https://artifacts.apis.io/edgedb/plans/edgedb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/edgedb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/edgedb/rate-limits/edgedb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/edgedb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/edgedb/finops/edgedb-finops.yml
  title: ''
  type: FinOps
  url: finops/edgedb-finops.yml
created: '2026-06-12'
description: EdgeDB (rebranded as Gel in 2025) is an open-source object-relational database built on top of PostgreSQL that combines a modern graph-relational data model with a powerful query language called EdgeQL. It provides an HTTP-based EdgeQL query API and a GraphQL API, allowing developers to query their database over standard HTTP using bearer token authentication. EdgeDB Cloud offers a fully managed hosting service with free and paid tiers, integrating with platforms such as Vercel, Netlify, Fly.io, and Railway. Client libraries are available for TypeScript, Python, Go, Dart, Rust, .NET, and Java.
finops:
- has_sources: true
  method: generated
  name: EdgeDB Finops
  primary_unit: ''
  service_category: Database
  slug: edgedb-finops
  template: false
graphqls:
- description: EdgeDB (rebranded as Gel in 2025) exposes a GraphQL API that automatically reflects your database schema as a full CRUD API. Every object type, computed property, link, and alias defined in your EdgeD
  name: EdgeDB GraphQL API
  slug: edgedb-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/edgedb.png
jsonld:
- class_count: 0
  name: Edgedb Context
  property_count: 10
  slug: edgedb-context
layout: provider
modified: '2026-06-12'
name: EdgeDB
nav: Providers
network: true
overview: 'EdgeDB is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Database, PostgreSQL, Graph Database, Object-Relational, and EdgeQL.


  The EdgeDB catalog on APIs.io includes 1 JSON-LD context.


  EdgeDB''s developer surface includes documentation, engineering blog, pricing, changelog, and 8 more developer resources.'
plans:
- name: EdgeDB Plans Pricing
  plan_count: 3
  slug: edgedb-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: EdgeDB Rate Limits
  slug: edgedb-rate-limits
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 28.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.13
  coverage:
    artifact_dirs: 9
    catalog_earned: 53.0
    catalog_earned_first_party: 0.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 50.0
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 23.8
  previous_composite: 27.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edgedb/edgedb-2026-06-20T180552.png
security:
- kind: domain-security
  name: EdgeDB Domain Security
  slug: edgedb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: edgedb
tags:
- Database
- PostgreSQL
- Graph Database
- Object-Relational
- EdgeQL
- GraphQL
- HTTP API
- Cloud Database
website: https://www.geldata.com
---
