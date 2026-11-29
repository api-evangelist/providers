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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.9
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: postgresql://
  baseurl_source: declared
  description: BM25 full-text search inside Postgres via the pg_search extension, built on Tantivy. Consumed as SQL over the PostgreSQL wire protocol - BM25 indexes are created with CREATE INDEX ... USING bm25, quer
  name: ParadeDB pg_search (Full-Text Search)
  slug: pg_search
- baseURL: postgresql://
  baseurl_source: declared
  description: Columnar storage, fast aggregates, and OLAP-style analytics over Postgres data, powered by Apache DataFusion and Postgres parallel workers. Accessed entirely through standard SQL aggregate queries ove
  name: ParadeDB Analytics (pg_analytics)
  slug: analytics
- baseURL: postgresql://
  baseurl_source: declared
  description: The primary integration surface for ParadeDB - the PostgreSQL wire protocol itself. Any standard Postgres client, driver, or ORM (psql, libpq, Drizzle, Django, SQLAlchemy, Rails, EF Core) connects ove
  name: ParadeDB Postgres SQL Interface
  slug: postgres-sql-interface
artifact_total: 9
collections:
- collection_type: open
  name: ParadeDB SQL Interface (No REST API)
  slug: open-paradedb
common:
- group: auth
  href: https://artifacts.apis.io/paradedb/security/paradedb-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/paradedb-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/paradedb/security/paradedb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paradedb-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://paradedb.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paradedb
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paradedb
- group: company
  title: ''
  type: Website
  url: https://www.paradedb.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paradedb.com
- group: commercial
  href: https://artifacts.apis.io/paradedb/plans/paradedb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paradedb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/paradedb/rate-limits/paradedb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paradedb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/paradedb/finops/paradedb-finops.yml
  title: ''
  type: FinOps
  url: finops/paradedb-finops.yml
created: '2026-06-20'
description: ParadeDB is an open-source Postgres extension stack (pg_search for BM25 full-text search and pg_analytics for columnar OLAP) that turns PostgreSQL into a real-time search and analytics engine, positioned as an Elasticsearch alternative. Its interface is SQL over the PostgreSQL wire protocol - custom operators (@@@) and paradedb.* functions - not a REST API.
finops:
- has_sources: true
  method: generated
  name: ParadeDB Finops
  primary_unit: ''
  service_category: Databases
  slug: paradedb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paradedb.png
layout: provider
modified: '2026-06-20'
name: ParadeDB
nav: Providers
network: true
overview: 'ParadeDB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: pg_search (Full-Text Search), Analytics (pg_analytics), and Postgres SQL Interface. Tagged areas include Search, Full-Text Search, Analytics, PostgreSQL, and Database.


  ParadeDB''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
plans:
- name: ParadeDB Plans Pricing
  plan_count: 4
  slug: paradedb-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 3
  name: ParadeDB Rate Limits
  slug: paradedb-rate-limits
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.49
      facet: regulatory
      mean: 15.1
      score: 11.8
      weight: 0.15
    base: 23.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.99
  coverage:
    artifact_dirs: 13
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 33.2
    developer_ergonomics: 19.0
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 23.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/paradedb/paradedb-2026-06-20T191455.png
security:
- kind: domain-security
  name: ParadeDB Domain Security
  slug: paradedb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ParadeDB Vulnerability Disclosure
  slug: paradedb-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: paradedb
tags:
- Search
- Full-Text Search
- Analytics
- PostgreSQL
- Database
- Elasticsearch Alternative
website: https://www.paradedb.com
---
