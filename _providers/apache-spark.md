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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Apache Spark Agentic Access
  operation_count: 26
  slug: apache-spark-agentic-access
  summary_line: 26 operations
api_count: 6
apis:
- description: Spark module for structured data processing with DataFrame and Dataset APIs. Provides a SQL interface and supports various data sources including Parquet, ORC, JSON, CSV, JDBC, Hive, and Delta Lake. T
  name: Apache Spark SQL API
  slug: apache-spark-sql-api
- description: Scalable, high-throughput, fault-tolerant stream processing of live data streams. Supports Structured Streaming (the newer DStream-based API) with exactly-once semantics, continuous processing mode, a
  name: Apache Spark Streaming API
  slug: apache-spark-streaming-api
- description: Spark's scalable machine learning library consisting of common learning algorithms and utilities, including classification, regression, clustering, collaborative filtering, dimensionality reduction, a
  name: Apache Spark MLlib API
  slug: apache-spark-mllib-api
- description: Spark API for graphs and graph-parallel computation with a collection of graph algorithms and builders, including PageRank, Connected Components, Triangle Counting, and shortest paths.
  name: Apache Spark GraphX API
  slug: apache-spark-graphx-api
- baseURL: http://localhost:4040/api/v1
  baseurl_source: spec
  description: The Applications API from Apache Spark — 25 operation(s) for applications.
  name: Apache Spark Applications API
  slug: apache-spark-applications-api
- baseURL: http://localhost:4040/api/v1
  baseurl_source: spec
  description: The Version API from Apache Spark — 1 operation(s) for version.
  name: Apache Spark Version API
  slug: apache-spark-version-api
artifact_total: 35
collections:
- collection_type: open
  name: Apache Spark Monitoring REST Applications API
  slug: open-apache-spark-applications-api
- collection_type: open
  name: Apache Spark Monitoring REST Applications Version API
  slug: open-apache-spark-version-api
- collection_type: open
  name: Apache Spark Monitoring REST API
  slug: open-apache-spark
common:
- group: commercial
  href: https://artifacts.apis.io/apache-spark/plans/apache-spark-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-spark-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-spark/rate-limits/apache-spark-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-spark-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-spark/finops/apache-spark-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-spark-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/spark/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/spark/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/spark/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/spark/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/apache-spark/agentic-access/apache-spark-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-spark-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-spark/security/apache-spark-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-spark-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-spark/security/apache-spark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-spark-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apachespark
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/spark
- group: start
  title: ''
  type: Portal
  url: https://spark.apache.org/
- group: docs
  title: ''
  type: Documentation
  url: https://spark.apache.org/docs/latest/
- group: start
  title: ''
  type: GettingStarted
  url: https://spark.apache.org/docs/latest/quick-start.html
- group: company
  title: ''
  type: Blog
  url: https://spark.apache.org/news/
- group: operate
  title: ''
  type: Support
  url: https://spark.apache.org/community.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/apache-spark
- group: build
  title: PySpark (Python)
  type: SDKs
  url: https://pypi.org/project/pyspark/
- group: build
  title: Maven (Scala/Java)
  type: SDKs
  url: https://search.maven.org/search?q=g:org.apache.spark
- group: commercial
  href: https://artifacts.apis.io/apache-spark/terms/apache-spark-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-spark-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-spark/data-license/apache-spark-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-spark-data-license.yml
created: '2024-01-01'
description: Apache Spark is a unified analytics engine for large-scale data processing. It provides high-level APIs in Java, Scala, Python, and R, and an optimized engine that supports general execution graphs. Spark offers a comprehensive suite of APIs for batch processing, SQL queries, streaming analytics, machine learning, and graph computation, governed by the Apache Software Foundation.
features:
- description: Single engine for batch, streaming, SQL, ML, and graph processing workloads.
  name: Unified Analytics Engine
- description: Optimized execution plans with Catalyst optimizer and DAG scheduling.
  name: Lazy Evaluation and DAG Execution
- description: Up to 100x faster than Hadoop MapReduce for iterative algorithms via in-memory caching.
  name: In-Memory Processing
- description: Unified streaming and batch processing with exactly-once semantics and Kafka integration.
  name: Structured Streaming
- description: High-level APIs in Scala, Java, Python (PySpark), and R (SparkR).
  name: Multi-Language Support
- description: ACID transactions, schema evolution, and time travel for data lakes.
  name: Delta Lake Integration
- description: Native Kubernetes scheduling for cloud-native deployment of Spark workloads.
  name: Kubernetes Native
finops:
- has_sources: false
  method: generated
  name: Apache Spark Finops
  primary_unit: request
  service_category: API
  slug: apache-spark-finops
  template: true
image: https://spark.apache.org/images/spark-logo-trademark.png
integrations:
- description: HDFS storage, YARN cluster manager, and Hadoop ecosystem integration.
  name: Apache Hadoop
- description: Structured Streaming source and sink for real-time event processing.
  name: Apache Kafka
- description: Open-source storage layer with ACID transactions for data lakes.
  name: Delta Lake
- description: Open table format for huge analytic datasets on cloud storage.
  name: Apache Iceberg
- description: Hive metastore integration for table catalog and metadata management.
  name: Apache Hive
- description: Native Kubernetes scheduling for cloud-native Spark deployments.
  name: Kubernetes
- description: Workflow orchestration for scheduling and managing Spark jobs.
  name: Apache Airflow
layout: provider
modified: '2026-05-19'
name: Apache Spark
nav: Providers
network: true
overview: 'Apache Spark is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Applications API, Version API, and 4 more. Tagged areas include Analytics, Big Data, Distributed Computing, Machine Learning, and Open Source.


  The Apache Spark catalog on APIs.io includes 1 Spectral governance ruleset.


  Apache Spark''s developer surface includes developer portal, documentation, getting-started guide, engineering blog, support, Stack Overflow tag, and 19 more developer resources.'
plans:
- name: Apache Spark Plans Pricing
  plan_count: 3
  slug: apache-spark-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Apache Spark Rate Limits
  slug: apache-spark-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Apache Spark API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: apache-spark-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 15.1
      score: 17.9
      weight: 0.15
    - against: base
      contribution: 3.89
      facet: open_source
      score: 75.0
      weight: 0.1
    base: 36.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.43
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 42.0
    developer_ergonomics: 53.5
    discoverability: 62.5
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 75.0
  previous_composite: 40.4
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
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/apache-spark/apache-spark-2026-06-20T172146.png
security:
- kind: domain-security
  name: Apache Spark Domain Security
  slug: apache-spark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Spark Vulnerability Disclosure
  slug: apache-spark-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-spark
tags:
- Analytics
- Big Data
- Distributed Computing
- Machine Learning
- Open Source
- Streaming
use_cases:
- description: Extract, transform, and load petabytes of data across distributed clusters.
  name: Large-Scale ETL
- description: Streaming analytics on live event data with sub-second latency.
  name: Real-Time Analytics
- description: Distributed ML training and feature engineering at scale with MLlib.
  name: Machine Learning Pipelines
- description: Query and transform data stored in cloud object stores and HDFS.
  name: Data Lake Processing
- description: Interactive SQL queries on structured and semi-structured data at scale.
  name: Interactive SQL Analytics
website: https://www.apache.org/
---
