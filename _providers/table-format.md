---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Table Format Agentic Access
  operation_count: 18
  slug: table-format-agentic-access
  summary_line: 18 operations · 11 acting
api_count: 1
apis:
- description: Delta Lake is an open-source storage framework developed by Databricks that adds reliability, performance, and ACID compliance to data lakes. It uses a transaction log (delta log) to record all change
  name: Delta Lake
  slug: delta-lake
- description: Apache Hudi (Hadoop Upserts Deletes and Incrementals) is an open-source data lakehouse platform optimized for upserts, deletes, and incremental data processing. It supports Copy-on-Write (COW) and Mer
  name: Apache Hudi
  slug: apache-hudi
- baseURL: https://catalog-service/
  baseurl_source: declared
  description: Transaction commits and metadata updates
  name: Table Format Commits API
  slug: table-format-commits-api
- baseURL: https://catalog-service/
  baseurl_source: declared
  description: Catalog configuration and discovery
  name: Table Format Configuration API
  slug: table-format-configuration-api
- baseURL: https://catalog-service/
  baseurl_source: declared
  description: Namespace (database/schema) management
  name: Table Format Namespaces API
  slug: table-format-namespaces-api
- baseURL: https://catalog-service/
  baseurl_source: declared
  description: Table creation, listing, loading, and management
  name: Table Format Tables API
  slug: table-format-tables-api
- baseURL: https://catalog-service/
  baseurl_source: declared
  description: View lifecycle management
  name: Table Format Views API
  slug: table-format-views-api
- baseURL: https://catalog-service/
  baseurl_source: declared
  description: OAuth2 token management
  name: Table Format O Auth2 API
  slug: table-format-oauth2-api
artifact_total: 29
collections:
- collection_type: open
  name: Apache Iceberg REST Catalog API
  slug: open-apache-iceberg-rest-catalog
- collection_type: open
  name: Apache Iceberg REST Catalog Commits API
  slug: open-table-format-commits-api
- collection_type: open
  name: Apache Iceberg REST Catalog Commits Configuration API
  slug: open-table-format-configuration-api
- collection_type: open
  name: Apache Iceberg REST Catalog Commits Namespaces API
  slug: open-table-format-namespaces-api
- collection_type: open
  name: Apache Iceberg REST Catalog Commits OAuth2 API
  slug: open-table-format-oauth2-api
- collection_type: open
  name: Apache Iceberg REST Catalog Commits Tables API
  slug: open-table-format-tables-api
- collection_type: open
  name: Apache Iceberg REST Catalog Commits Views API
  slug: open-table-format-views-api
common:
- group: commercial
  href: https://artifacts.apis.io/table-format/plans/table-format-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/table-format-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/table-format/rate-limits/table-format-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/table-format-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/table-format/finops/table-format-finops.yml
  title: ''
  type: FinOps
  url: finops/table-format-finops.yml
- group: agent
  href: https://artifacts.apis.io/table-format/agentic-access/table-format-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/table-format-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/table-format/security/table-format-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/table-format-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/table-format/security/table-format-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/table-format-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/table-format/authentication/table-format-authentication.yml
  title: ''
  type: Authentication
  url: authentication/table-format-authentication.yml
- group: auth
  href: https://artifacts.apis.io/table-format/scopes/table-format-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/table-format-scopes.yml
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Apache_Iceberg
- group: other
  title: ''
  type: Apache Iceberg
  url: https://iceberg.apache.org/
- group: other
  title: ''
  type: Delta Lake
  url: https://delta.io/
- group: other
  title: ''
  type: Apache Hudi
  url: https://hudi.apache.org/
- group: other
  title: ''
  type: Unity Catalog
  url: https://www.unitycatalog.io/
- group: build
  title: ''
  type: Apache Iceberg GitHub
  url: https://github.com/apache/iceberg
- group: build
  title: ''
  type: Delta Lake GitHub
  url: https://github.com/delta-io/delta
- group: build
  title: ''
  type: Apache Hudi GitHub
  url: https://github.com/apache/hudi
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/table-format/refs/heads/main/vocabulary/table-format-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://iceberg.apache.org/feed_rss_updated.xml
created: '2025'
description: Open Table Format is a category of open standards for organizing and managing data in data lakehouses. The three dominant formats are Apache Iceberg (the emerging industry standard with snapshot-based metadata and broad engine support), Delta Lake (Databricks-originated, transaction-log-based), and Apache Hudi (upsert-optimized with Copy-on-Write and Merge-on-Read modes). These formats bring ACID transactions, schema evolution, time travel, and efficient query planning to data lake storage. Apache Iceberg defines a REST Catalog API (OpenAPI spec) that enables standardized catalog operations across implementations like Polaris, Nessie, AWS Glue, and Google BigLake.
examples:
- key_count: 2
  name: Apache Iceberg Create Table Example
  slug: apache-iceberg-create-table-example
- key_count: 2
  name: Apache Iceberg List Namespaces Example
  slug: apache-iceberg-list-namespaces-example
finops:
- has_sources: false
  method: generated
  name: Table Format Finops
  primary_unit: request
  service_category: API
  slug: table-format-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/table-format.png
json_schemas:
- name: Apache Iceberg Table Metadata
  property_count: 11
  slug: table-format-iceberg-table
json_structures:
- name: Table Format Iceberg Table Structure
  property_count: 0
  slug: table-format-iceberg-table-structure
jsonld:
- class_count: 26
  name: Table Format Context
  property_count: 0
  slug: table-format-context
layout: provider
modified: '2026-05-19'
name: Table Format
nav: Providers
network: true
overview: 'Table Format publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Commits API, Configuration API, Namespaces API, and 5 more. Tagged areas include Data Lakehouse, Open Table Format, Apache Iceberg, Delta Lake, and Apache Hudi.


  The Table Format catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Table Format''s developer surface includes authentication, engineering blog, and 16 more developer resources.'
plans:
- name: Table Format Plans Pricing
  plan_count: 3
  slug: table-format-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Table Format Rate Limits
  slug: table-format-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Table Format — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: table-format-jsonschema-spectral-rules
scopes:
- name: Table Format Scopes
  scope_count: 1
  slug: table-format-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.49
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 57.8
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 21.4
  previous_composite: 33.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/table-format/table-format-2026-06-20T194843.png
security:
- kind: authentication
  name: Table Format Authentication
  slug: table-format-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Table Format Domain Security
  slug: table-format-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Table Format Vulnerability Disclosure
  slug: table-format-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: table-format
tags:
- Data Lakehouse
- Open Table Format
- Apache Iceberg
- Delta Lake
- Apache Hudi
- Data Lake
- ACID Transactions
- Schema Evolution
- Time Travel
---
