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
api_count: 5
apis:
- description: Open-source relational database with advanced SQL compliance and extensibility. Client libraries available in many languages.
  name: PostgreSQL
  slug: postgresql
- description: The PostgreSQL frontend/backend protocol is the low-level message-based protocol used by all client drivers (libpq, JDBC, ODBC, psycopg, pgx, node-postgres, etc.) to communicate with the PostgreSQL se
  name: PostgreSQL Wire Protocol
  slug: wire-protocol
- description: libpq is the official C application programmer's interface to PostgreSQL and the underlying library used by most other PostgreSQL client interfaces. It provides connection management, query execution,
  name: libpq C Client Library
  slug: libpq
- description: The official Type 4 JDBC driver for PostgreSQL enables Java applications to connect to PostgreSQL using the standard JDBC API. It supports connection pooling, prepared statements, batched updates, LOB
  name: PostgreSQL JDBC Driver
  slug: jdbc
- description: The official ODBC driver for PostgreSQL providing Open Database Connectivity for Windows, Linux, and macOS applications including Microsoft Office, Tableau, Power BI, and other BI/ETL tools that consu
  name: PostgreSQL ODBC Driver (psqlODBC)
  slug: odbc
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/postgresql/plans/postgresql-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postgresql-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/postgresql/rate-limits/postgresql-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postgresql-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/postgresql/finops/postgresql-finops.yml
  title: ''
  type: FinOps
  url: finops/postgresql-finops.yml
- group: auth
  href: https://artifacts.apis.io/postgresql/security/postgresql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postgresql-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.postgresql.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.postgresql.org/docs/
- group: operate
  title: ''
  type: Community
  url: https://www.postgresql.org/community/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/postgres/postgres
- group: company
  title: ''
  type: Blog
  url: https://www.postgresql.org/news.rss
created: '2026-03-16'
description: PostgreSQL is a powerful, open-source object-relational database system with over 35 years of active development. It provides advanced SQL compliance, ACID transactions, and extensibility. PostgreSQL exposes a binary wire protocol via libpq and language bindings rather than a public HTTP REST API, so there is no canonical OpenAPI specification. HTTP access is typically layered on top via PostgREST, Hasura, or application code.
finops:
- has_sources: false
  method: generated
  name: PostgreSQL Finops
  primary_unit: request
  service_category: API
  slug: postgresql-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/postgresql.png
layout: provider
modified: '2026-04-28'
name: PostgreSQL
nav: Providers
network: true
overview: 'PostgreSQL is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Database, Open Source, Relational Database, and SQL.


  PostgreSQL''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: PostgreSQL Plans Pricing
  plan_count: 3
  slug: postgresql-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: PostgreSQL Rate Limits
  slug: postgresql-rate-limits
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 13.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.13
  coverage:
    artifact_dirs: 9
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 53.6
    operational_transparency: 11.9
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/postgresql/postgresql-2026-06-20T191957.png
security:
- kind: domain-security
  name: PostgreSQL Domain Security
  slug: postgresql-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: postgresql
tags:
- Database
- Open Source
- Relational Database
- SQL
website: https://www.postgresql.org/
---
