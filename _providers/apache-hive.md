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
    agentic_access: derived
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
    openapi_examples: verified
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
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Apache Hive Agentic Access
  operation_count: 7
  slug: apache-hive-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- description: JDBC interface to HiveServer2 for standard SQL client connectivity, supporting parameterized queries, result sets, and connection pooling from Java and ODBC-bridge applications.
  name: Apache Hive JDBC API
  slug: apache-hive-jdbc
- baseURL: http://localhost:50111/templeton/v1
  baseurl_source: declared
  description: Database metadata operations
  name: Apache Hive Databases API
  slug: apache-hive-databases-api
- baseURL: http://localhost:50111/templeton/v1
  baseurl_source: declared
  description: Hive job submission and monitoring
  name: Apache Hive Jobs API
  slug: apache-hive-jobs-api
- baseURL: http://localhost:50111/templeton/v1
  baseurl_source: declared
  description: Table metadata operations
  name: Apache Hive Tables API
  slug: apache-hive-tables-api
artifact_total: 55
collections:
- collection_type: open
  name: Apache Hive WebHCat REST Databases API
  slug: open-apache-hive-databases-api
- collection_type: open
  name: Apache Hive WebHCat REST Databases Jobs API
  slug: open-apache-hive-jobs-api
- collection_type: open
  name: Apache Hive WebHCat REST Databases Tables API
  slug: open-apache-hive-tables-api
- collection_type: open
  name: Apache Hive WebHCat REST API
  slug: open-apache-hive-webhcat
common:
- group: commercial
  href: https://artifacts.apis.io/apache-hive/plans/apache-hive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-hive-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-hive/rate-limits/apache-hive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-hive-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-hive/finops/apache-hive-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-hive-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/hive/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/hive/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/apache-hive/agentic-access/apache-hive-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-hive-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-hive/security/apache-hive-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-hive-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-hive/security/apache-hive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-hive-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apache-hive
- group: docs
  title: ''
  type: Documentation
  url: https://cwiki.apache.org/confluence/display/Hive/Home
- group: start
  title: ''
  type: GettingStarted
  url: https://cwiki.apache.org/confluence/display/Hive/GettingStarted
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/hive
- group: design
  href: https://artifacts.apis.io/apache-hive/rules/apache-hive-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-hive-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-hive/vocabulary/apache-hive-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-hive-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://cwiki.apache.org/confluence/display/connectors
- group: commercial
  href: https://artifacts.apis.io/apache-hive/data-license/apache-hive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-hive-data-license.yml
created: '2026-03-16'
description: Apache Hive is a data warehouse software that facilitates reading, writing, and managing large datasets residing in distributed storage using SQL. It provides a SQL-like interface called HiveQL for querying data stored in Hadoop, along with a WebHCat REST API for job submission and metastore access.
examples:
- key_count: 3
  name: Hive Webhcat Column Example
  slug: hive-webhcat-column-example
- key_count: 5
  name: Hive Webhcat Database Example
  slug: hive-webhcat-database-example
- key_count: 6
  name: Hive Webhcat Job Example
  slug: hive-webhcat-job-example
- key_count: 5
  name: Hive Webhcat Partition Example
  slug: hive-webhcat-partition-example
- key_count: 4
  name: Hive Webhcat Queryresult Example
  slug: hive-webhcat-queryresult-example
- key_count: 8
  name: Hive Webhcat Table Example
  slug: hive-webhcat-table-example
features:
- description: SQL-like query language for reading, writing, and aggregating data stored in distributed storage.
  name: HiveQL SQL Interface
- description: HTTP REST API (Templeton) for DDL operations, job submission, and metastore metadata access.
  name: WebHCat REST API
- description: Thrift-based server with JDBC and ODBC drivers for standard SQL client connectivity.
  name: HiveServer2 JDBC/ODBC
- description: Central repository for table schema, partition metadata, and storage location information.
  name: Hive Metastore
- description: Partition tables by column values for efficient query pruning and data organization.
  name: Partitioning
- description: Optimized columnar storage formats with predicate pushdown and compression support.
  name: ORC and Parquet Storage
- description: Full ACID transaction support for inserts, updates, and deletes on managed ORC tables.
  name: ACID Transactions
- description: Batch processing of rows in CPU register-width vectors for improved query throughput.
  name: Vectorized Query Execution
finops:
- has_sources: false
  method: generated
  name: Apache Hive Finops
  primary_unit: request
  service_category: API
  slug: apache-hive-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-hive.png
integrations:
- description: Hive reads and writes data stored in HDFS as the primary storage layer.
  name: Apache Hadoop HDFS
- description: Spark uses the Hive Metastore for table discovery and supports Hive UDFs.
  name: Apache Spark
- description: Hive HBase storage handler enables HiveQL queries against HBase tables.
  name: Apache HBase
- description: Apache Tez DAG execution engine replaces MapReduce for faster Hive query processing.
  name: Apache Tez
- description: Presto and Trino use the Hive Metastore for table metadata in federated SQL queries.
  name: Presto / Trino
json_schemas:
- name: Database
  property_count: 5
  slug: apache-hive-database
- name: Job
  property_count: 6
  slug: apache-hive-job
- name: Column
  property_count: 3
  slug: hive-webhcat-column
- name: Database
  property_count: 5
  slug: hive-webhcat-database
- name: Job
  property_count: 6
  slug: hive-webhcat-job
- name: Partition
  property_count: 5
  slug: hive-webhcat-partition
- name: QueryResult
  property_count: 4
  slug: hive-webhcat-queryresult
- name: Table
  property_count: 8
  slug: hive-webhcat-table
json_structures:
- name: Hive Webhcat Column Structure
  property_count: 3
  slug: hive-webhcat-column-structure
- name: Hive Webhcat Database Structure
  property_count: 5
  slug: hive-webhcat-database-structure
- name: Hive Webhcat Job Structure
  property_count: 6
  slug: hive-webhcat-job-structure
- name: Hive Webhcat Partition Structure
  property_count: 5
  slug: hive-webhcat-partition-structure
- name: Hive Webhcat Queryresult Structure
  property_count: 4
  slug: hive-webhcat-queryresult-structure
- name: Hive Webhcat Table Structure
  property_count: 8
  slug: hive-webhcat-table-structure
jsonld:
- class_count: 21
  name: Apache Hive Webhcat Context
  property_count: 0
  slug: apache-hive-webhcat-context
layout: provider
modified: '2026-05-19'
name: Apache Hive
nav: Providers
network: true
overview: 'Apache Hive publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Databases API, Jobs API, Tables API, and 1 more. Tagged areas include Apache, Big Data, Data Warehouse, ETL, and Hadoop.


  The Apache Hive catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache Hive''s developer surface includes documentation, getting-started guide, and 17 more developer resources.'
plans:
- name: Apache Hive Plans Pricing
  plan_count: 3
  slug: apache-hive-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Apache Hive Rate Limits
  slug: apache-hive-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache Hive — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-hive-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Apache Hive API Rules
  rule_count: 13
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 9
  slug: apache-hive-spectral-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: base
      contribution: 1.71
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.71
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.4
    catalog_earned_first_party: 0.0
    catalog_gap: 54.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 27.3
    contract_quality: 55.6
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 50.0
  previous_composite: 34.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apache-hive/apache-hive-2026-06-20T172106.png
security:
- kind: domain-security
  name: Apache Hive Domain Security
  slug: apache-hive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Hive Vulnerability Disclosure
  slug: apache-hive-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-hive
tags:
- Apache
- Big Data
- Data Warehouse
- ETL
- Hadoop
- Open Source
- SQL
use_cases:
- description: Run SQL analytics on petabyte-scale datasets stored in HDFS or object storage.
  name: Data Warehouse Analytics
- description: Use HiveQL scripts to transform and load data between raw and curated data lake zones.
  name: ETL Pipeline Orchestration
- description: Query structured data interactively using Beeline or JDBC-connected BI tools.
  name: Ad-Hoc Data Exploration
- description: Parse and aggregate application logs stored as text or JSON in HDFS using Hive SerDes.
  name: Log Analysis
- description: Use the Hive Metastore as a shared schema registry for Spark, Flink, and Presto.
  name: Data Catalog Integration
website: https://www.apache.org/
---
