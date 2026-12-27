---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: Open Database Connectivity (ODBC) is a standard C-language API for accessing database management systems. ODBC allows applications to connect to any ODBC-compliant database using a unified programming
  name: ODBC API
  slug: odbc-api
- description: Java Database Connectivity (JDBC) is the standard Java API for connecting Java applications to relational databases. JDBC provides a uniform interface for executing SQL queries, managing transactions,
  name: JDBC API
  slug: jdbc-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/sql/plans/sql-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sql-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sql/rate-limits/sql-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sql-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sql/finops/sql-finops.yml
  title: ''
  type: FinOps
  url: finops/sql-finops.yml
- group: docs
  href: https://artifacts.apis.io/sql/json-schema/sql-query-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sql-query-schema.json
- group: docs
  href: https://artifacts.apis.io/sql/json-schema/sql-result-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sql-result-schema.json
- group: design
  href: https://artifacts.apis.io/sql/json-ld/sql-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sql-context.jsonld
- group: design
  href: https://artifacts.apis.io/sql/vocabulary/sql-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sql-vocabulary.yml
- group: other
  title: ''
  type: ISO Standard
  url: https://www.iso.org/standard/76583.html
- group: other
  title: ''
  type: ANSI Standard
  url: https://www.ansi.org/
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/SQL
- group: learn
  title: ''
  type: W3Schools Tutorial
  url: https://www.w3schools.com/sql/
- group: docs
  title: ''
  type: MDN Web Docs
  url: https://developer.mozilla.org/en-US/docs/Learn/Server-side/SQL
created: '2026-05-02'
description: SQL (Structured Query Language) is the ANSI/ISO standard language for managing and querying relational databases. SQL defines the interface for creating, reading, updating, and deleting data in relational database management systems (RDBMS). Database connectivity standards including ODBC (Open Database Connectivity) and JDBC (Java Database Connectivity) expose SQL capabilities as programmatic APIs, enabling applications to connect to and interact with SQL-compliant databases. Major implementations include MySQL, PostgreSQL, Microsoft SQL Server, Oracle, SQLite, and many others.
examples:
- key_count: 4
  name: SQL Select Query Example
  slug: sql-select-query-example
finops:
- has_sources: false
  method: generated
  name: SQL Finops
  primary_unit: request
  service_category: API
  slug: sql-finops
  template: true
image: https://upload.wikimedia.org/wikipedia/commons/8/87/Sql_data_base_with_logo.png
json_schemas:
- name: SQL Query
  property_count: 6
  slug: sql-query
- name: SQL Query Result
  property_count: 8
  slug: sql-result
json_structures:
- name: SQL Query Structure
  property_count: 0
  slug: sql-query-structure
jsonld:
- class_count: 17
  name: Sql Context
  property_count: 6
  slug: sql-context
layout: provider
modified: '2026-05-02'
name: SQL
nav: Providers
network: true
overview: 'SQL is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include ANSI Standard, Data Management, Database, ISO Standard, and Query Language.


  The SQL catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: SQL Plans Pricing
  plan_count: 3
  slug: sql-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: SQL Rate Limits
  slug: sql-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SQL — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sql-jsonschema-spectral-rules
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    base: 14.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 12.7
    developer_ergonomics: 9.3
    discoverability: 42.9
    operational_transparency: 7.1
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sql/sql-2026-06-20T194425.png
slug: sql
tags:
- ANSI Standard
- Data Management
- Database
- ISO Standard
- Query Language
- Relational Database
- SQL
website: https://www.iso.org/standard/76583.html
---
