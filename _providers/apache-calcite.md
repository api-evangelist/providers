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
api_count: 3
apis:
- description: The Apache Calcite Java API provides SQL parsing, validation, query planning, and optimization capabilities for embedding in JVM applications. It exposes a relational algebra framework and pluggable o
  name: Apache Calcite Java API
  slug: apache-calcite-java-api
- description: 'The Apache Calcite JDBC adapter provides a standard JDBC interface over heterogeneous data sources. Applications use it to issue SQL queries across multiple data formats and storage systems through a '
  name: Apache Calcite JDBC API
  slug: apache-calcite-jdbc-api
- description: Apache Avatica is a framework for building database drivers derived from Apache Calcite. It provides a JSON/Protobuf-over-HTTP remote protocol for JDBC clients to connect to Calcite-based query engine
  name: Apache Calcite Avatica API
  slug: apache-calcite-avatica-api
artifact_total: 30
common:
- group: commercial
  href: https://artifacts.apis.io/apache-calcite/plans/apache-calcite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-calcite-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-calcite/rate-limits/apache-calcite-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-calcite-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-calcite/finops/apache-calcite-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-calcite-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/calcite/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/calcite/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-calcite/security/apache-calcite-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-calcite-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-calcite/security/apache-calcite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-calcite-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/calcite
- group: docs
  title: ''
  type: Documentation
  url: https://calcite.apache.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://calcite.apache.org/docs/tutorial.html
- group: operate
  title: ''
  type: Support
  url: https://calcite.apache.org/community/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/apache/calcite/releases
- group: build
  title: Java SDK (Maven)
  type: SDKs
  url: https://search.maven.org/artifact/org.apache.calcite/calcite-core
- group: design
  href: https://artifacts.apis.io/apache-calcite/vocabulary/apache-calcite-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-calcite-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/apache-calcite/terms/apache-calcite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-calcite-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-calcite/data-license/apache-calcite-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-calcite-data-license.yml
created: '2026-03-16'
description: Apache Calcite is a dynamic data management framework developed by the Apache Software Foundation that provides SQL parsing, query planning and optimization, and data federation capabilities. It serves as the SQL engine and query optimizer for many big data systems including Apache Hive, Druid, Flink, Kafka Streams, and others. Calcite provides a Java API for embedding SQL capabilities into applications, a JDBC adapter for connecting heterogeneous data sources, and an extensible relational algebra framework for building custom query optimizers.
features:
- description: Parse and validate SQL queries using an extensible SQL grammar with support for SQL:2003 and beyond.
  name: SQL Parsing and Validation
- description: Cost-based and rule-based query optimization using a volcano-style optimizer with pluggable optimization rules.
  name: Query Optimization
- description: Extensible relational algebra framework for representing and transforming query plans as expression trees.
  name: Relational Algebra
- description: Federate queries across heterogeneous data sources including CSV, JSON, JDBC databases, and Elasticsearch.
  name: Data Federation
- description: Pluggable adapter API for connecting new data sources to the Calcite SQL engine.
  name: Adapter Framework
- description: Automatic materialized view recognition and query rewriting for query acceleration.
  name: Materialized Views
- description: SQL extensions for querying streaming data sources with window functions and temporal predicates.
  name: Streaming SQL
- description: Summary table recommendation and query rewriting using lattice structures for OLAP workloads.
  name: Lattices and Tiles
- description: Standard JDBC driver for issuing SQL queries against Calcite-connected data sources.
  name: JDBC Driver
- description: JSON/Protobuf-over-HTTP remote JDBC protocol for connecting clients to Calcite-based query servers.
  name: Avatica Remote Protocol
finops:
- has_sources: false
  method: generated
  name: Apache Calcite Finops
  primary_unit: request
  service_category: API
  slug: apache-calcite-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-calcite.png
integrations:
- description: Flink uses Calcite for SQL parsing and query optimization in Flink SQL and Table API.
  name: Apache Flink
- description: Hive uses Calcite for cost-based query optimization in HiveQL query planning.
  name: Apache Hive
- description: Druid uses Calcite for SQL query parsing and planning against its time-series data store.
  name: Apache Druid
- description: ksqlDB and Kafka Streams use Calcite for SQL stream processing query planning.
  name: Apache Kafka
- description: Beam SQL uses Calcite for query planning on PCollection-based streaming and batch pipelines.
  name: Apache Beam
- description: Calcite provides a SQL adapter for querying Elasticsearch indices using standard SQL.
  name: Elasticsearch
- description: Kylin uses Calcite as its SQL engine for OLAP cube query planning and execution.
  name: Apache Kylin
layout: provider
modified: '2026-04-19'
name: Apache Calcite
nav: Providers
network: true
overview: 'Apache Calcite is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Apache, Data Federation, Framework, Open Source, and Query Optimization.


  Apache Calcite''s developer surface includes documentation, getting-started guide, support, changelog, and 16 more developer resources.'
plans:
- name: Apache Calcite Plans Pricing
  plan_count: 3
  slug: apache-calcite-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Apache Calcite Rate Limits
  slug: apache-calcite-rate-limits
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    - against: base
      contribution: 2.53
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 24.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 62.5
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 50.0
  previous_composite: 28.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apache-calcite/apache-calcite-2026-06-20T172045.png
security:
- kind: domain-security
  name: Apache Calcite Domain Security
  slug: apache-calcite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Calcite Vulnerability Disclosure
  slug: apache-calcite-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-calcite
tags:
- Apache
- Data Federation
- Framework
- Open Source
- Query Optimization
- SQL
use_cases:
- description: Add SQL querying capability to Java applications using the Calcite Java API without a full database.
  name: Embedding SQL in Applications
- description: Use Calcite as the SQL parsing and optimization layer in custom query engine implementations.
  name: Building Query Engines
- description: Federate queries across multiple heterogeneous data sources using Calcite adapters.
  name: Data Virtualization
- description: Accelerate analytical queries using materialized view rewriting and lattice-based summary tables.
  name: OLAP Query Optimization
- description: Parse SQL in one dialect and transpile it to another using Calcite's SQL generation framework.
  name: SQL Dialect Translation
website: https://www.apache.org/
---
