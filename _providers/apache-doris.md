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
    agent_skills: partial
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
    openapi_examples: documented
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
  score: 3.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Apache Doris provides a MySQL-compatible protocol for SQL queries, a REST API for cluster management and monitoring, Stream Load HTTP API for real-time bulk data ingestion, Routine Load for continuous
  name: Apache Doris
  slug: apache-doris
artifact_total: 36
common:
- group: commercial
  href: https://artifacts.apis.io/apache-doris/plans/apache-doris-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-doris-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-doris/rate-limits/apache-doris-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-doris-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-doris/finops/apache-doris-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-doris-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/doris/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apache/doris/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/doris/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/doris/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/doris/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/doris/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-doris/security/apache-doris-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-doris-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-doris/security/apache-doris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-doris-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://doris.apache.org/
- group: docs
  title: ''
  type: Documentation
  url: https://doris.apache.org/docs/dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://doris.apache.org/docs/dev/install/
- group: company
  title: ''
  type: Blog
  url: https://doris.apache.org/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/doris
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/apache-doris
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/apache-doris/refs/heads/main/vocabulary/apache-doris-vocabulary.yaml
- group: agent
  title: ''
  type: LlmsText
  url: https://doris.apache.org/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apache/doris-skills
created: '2026-03-16'
description: Apache Doris is a high-performance, real-time analytical database based on MPP (Massively Parallel Processing) architecture, governed by the Apache Software Foundation. It provides MySQL-protocol-compatible SQL queries, sub-second query latency on large-scale data, columnar storage with vectorized execution, real-time upsert via Stream Load and Routine Load APIs, and federated querying over data lakes (Hive, Iceberg, Hudi). It supports both shared-nothing and storage/compute-separated deployment modes.
examples:
- key_count: 13
  name: Apache Doris Routine Load Job Example
  slug: apache-doris-routine-load-job-example
- key_count: 17
  name: Apache Doris Stream Load Response Example
  slug: apache-doris-stream-load-response-example
- key_count: 7
  name: Apache Doris Table Schema Example
  slug: apache-doris-table-schema-example
features:
- description: Massively parallel processing with columnar storage and vectorized execution engine for high-concurrency sub-second analytical queries.
  name: MPP Columnar Analytics
- description: HTTP-based bulk data ingestion API that loads CSV, JSON, and Parquet data in real time with transactional guarantees.
  name: Stream Load API
- description: Fully MySQL-wire-protocol compatible, enabling use of standard MySQL clients, drivers, and BI tools without modification.
  name: MySQL Protocol Compatibility
- description: Query external data in Hive, Iceberg, Hudi, and Delta Lake tables without data movement using Multi-Catalog.
  name: Federated Data Lakehouse Queries
- description: Primary key based upsert model supports real-time CDC data ingestion with micro-second latency row-level updates.
  name: Real-Time Upsert (Unique Key Model)
- description: Continuous data ingestion from Apache Kafka topics with automatic offset management and exactly-once semantics.
  name: Routine Load from Kafka
- description: Hot/warm/cold data tiering with object storage (S3, HDFS) for cost-optimized storage at scale.
  name: Tiered Storage
- description: Model Context Protocol (MCP) server enabling AI agents to query Doris databases through natural language.
  name: MCP Server
finops:
- has_sources: false
  method: generated
  name: Apache Doris Finops
  primary_unit: request
  service_category: API
  slug: apache-doris-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-doris.png
integrations:
- description: Official Flink Connector for reading from and writing to Doris in real-time Flink streaming pipelines.
  name: Apache Flink
- description: Official Spark Connector for batch ETL and analytics workflows using Apache Spark.
  name: Apache Spark
- description: Kafka Connector and Routine Load for continuous real-time data ingestion from Kafka topics.
  name: Apache Kafka
- description: Multi-Catalog feature enables federated queries over Iceberg, Hudi, and Hive Metastore data lakes.
  name: Apache Iceberg / Hudi / Hive
- description: Official Kubernetes Operator for automated Doris cluster lifecycle management.
  name: Kubernetes
- description: OpenTelemetry demo integration for observability and tracing in Doris deployments.
  name: OpenTelemetry
json_schemas:
- name: RoutineLoadJob
  property_count: 13
  slug: apache-doris-routine-load-job
- name: StreamLoadResponse
  property_count: 17
  slug: apache-doris-stream-load-response
- name: TableSchema
  property_count: 7
  slug: apache-doris-table-schema
json_structures:
- name: Apache Doris Routine Load Job Structure
  property_count: 13
  slug: apache-doris-routine-load-job-structure
- name: Apache Doris Stream Load Response Structure
  property_count: 17
  slug: apache-doris-stream-load-response-structure
- name: Apache Doris Table Schema Structure
  property_count: 7
  slug: apache-doris-table-schema-structure
jsonld:
- class_count: 4
  name: Apache Doris Context
  property_count: 38
  slug: apache-doris-context
layout: provider
modified: '2026-04-19'
name: Apache Doris
nav: Providers
network: true
overview: 'Apache Doris is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Apache, Database, Lakehouse, and MPP.


  The Apache Doris catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Apache Doris'' developer surface includes developer portal, documentation, getting-started guide, engineering blog, Stack Overflow tag, and 17 more developer resources.'
plans:
- name: Apache Doris Plans Pricing
  plan_count: 3
  slug: apache-doris-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Apache Doris Rate Limits
  slug: apache-doris-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache Doris — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-doris-jsonschema-spectral-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: base
      contribution: 6.68
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 33.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.69
  coverage:
    artifact_dirs: 18
    catalog_earned: 58.3
    catalog_earned_first_party: 0.0
    catalog_gap: 56.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 34.8
    developer_ergonomics: 55.1
    discoverability: 64.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 40.7
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apache-doris/apache-doris-2026-06-20T172056.png
security:
- kind: domain-security
  name: Apache Doris Domain Security
  slug: apache-doris-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Doris Vulnerability Disclosure
  slug: apache-doris-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-doris
tags:
- Analytics
- Apache
- Database
- Lakehouse
- MPP
- OLAP
- Open Source
- Real-Time
- SQL
use_cases:
- description: Power business intelligence dashboards with sub-second query latency on live data updated continuously.
  name: Real-Time Dashboards and Reporting
- description: Ingest and analyze high-volume log, metric, and event data in real time using inverted indexes and full-text search.
  name: Log and Event Analytics
- description: Consolidate customer behavioral and transactional data from multiple sources for real-time segmentation and analytics.
  name: Customer Data Platform
- description: Federate queries across data lake (Hive, Iceberg) and operational databases without ETL movement.
  name: Data Lakehouse Analytics
- description: Enable data analysts to run complex exploratory SQL queries on petabyte-scale datasets with fast response times.
  name: Ad-Hoc Analytics
website: https://www.apache.org/
---
