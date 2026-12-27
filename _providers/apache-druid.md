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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Apache Druid Agentic Access
  operation_count: 13
  slug: apache-druid-agentic-access
  summary_line: 13 operations · 11 acting
api_count: 1
apis:
- baseURL: http://localhost:8888
  baseurl_source: spec
  description: The Druid API from Apache Druid — 10 operation(s) for druid.
  name: Apache Druid API
  slug: apache-druid-druid-api
artifact_total: 43
collections:
- collection_type: open
  name: Apache REST Druid API
  slug: open-apache-druid-druid-api
- collection_type: open
  name: Apache Druid REST API
  slug: open-apache-druid
common:
- group: commercial
  href: https://artifacts.apis.io/apache-druid/plans/apache-druid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-druid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-druid/rate-limits/apache-druid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-druid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-druid/finops/apache-druid-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-druid-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/druid/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apache/druid/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/druid/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/druid/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/apache-druid/agentic-access/apache-druid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-druid-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-druid/security/apache-druid-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-druid-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-druid/security/apache-druid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-druid-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://druid.apache.org/
- group: docs
  title: ''
  type: Documentation
  url: https://druid.apache.org/docs/latest/
- group: start
  title: ''
  type: GettingStarted
  url: https://druid.apache.org/docs/latest/tutorials/
- group: company
  title: ''
  type: Blog
  url: https://druid.apache.org/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/druid
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/druid
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/apache-druid/refs/heads/main/vocabulary/apache-druid-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/apache-druid/terms/apache-druid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-druid-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-druid/data-license/apache-druid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-druid-data-license.yml
created: '2026-03-16'
description: Apache Druid is a high-performance, real-time analytics database governed by the Apache Software Foundation, designed for fast slice-and-dice OLAP queries on event-time data. It features a distributed, column-oriented storage engine with automatic rollup, supports both streaming (Kafka, Kinesis) and batch (S3, HDFS, local) data ingestion, and provides a SQL query interface plus a native JSON query API via REST. Druid is optimized for sub-second queries at petabyte scale with high concurrency.
examples:
- key_count: 9
  name: Apache Druid Ingestion Task Example
  slug: apache-druid-ingestion-task-example
- key_count: 7
  name: Apache Druid Sql Query Request Example
  slug: apache-druid-sql-query-request-example
- key_count: 5
  name: Apache Druid Sql Query Response Example
  slug: apache-druid-sql-query-response-example
- key_count: 8
  name: Apache Druid Supervisor Example
  slug: apache-druid-supervisor-example
features:
- description: Columnar storage with bitmap indexes, dictionary encoding, and pre-aggregation (rollup) enables sub-second queries on billions of events.
  name: Sub-Second OLAP Queries
- description: REST endpoint for submitting standard SQL queries with ANSI SQL support, time-based filtering, and streaming response options.
  name: Druid SQL API
- description: Druid-native query format (Timeseries, TopN, GroupBy, Scan, Search) for maximum control and performance.
  name: Native JSON Query API
- description: Real-time data ingestion from Apache Kafka and Amazon Kinesis with supervisor-managed offset tracking and exactly-once semantics.
  name: Streaming Ingestion
- description: Parallel batch indexing tasks from local files, S3, GCS, HDFS, and other external storage systems.
  name: Batch Ingestion
- description: Pre-aggregates metrics at ingestion time to reduce storage and query time, configurable per datasource.
  name: Automatic Rollup
- description: All data is partitioned by time interval (segments), enabling efficient time-range query pruning.
  name: Time-Based Partitioning
- description: Query isolation and resource management via query lanes, scheduler priorities, and row-level access control.
  name: Multi-Tenancy
finops:
- has_sources: false
  method: generated
  name: Apache Druid Finops
  primary_unit: request
  service_category: API
  slug: apache-druid-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-druid.png
integrations:
- description: KafkaSupervisor for real-time continuous ingestion from Kafka topics into Druid datasources.
  name: Apache Kafka
- description: KinesisSupervisor for real-time data ingestion from AWS Kinesis data streams.
  name: Amazon Kinesis
- description: Native Hadoop batch indexing task for bulk loading data from HDFS or MapReduce job outputs.
  name: Apache Hadoop / HDFS
- description: Batch and streaming ingestion from object storage (S3, GCS, Azure Blob) using index tasks.
  name: Amazon S3 / GCS
- description: Druid-Hive integration for querying Druid datasources from HiveQL and performing joins.
  name: Apache Hive
- description: Official Kubernetes operator for deploying and managing Druid clusters on Kubernetes.
  name: Kubernetes
- description: Imply provides a commercial managed Druid service with additional features and enterprise support.
  name: Imply (Commercial)
json_schemas:
- name: IngestionTask
  property_count: 9
  slug: apache-druid-ingestion-task
- name: SqlQueryRequest
  property_count: 7
  slug: apache-druid-sql-query-request
- name: SqlQueryResponse
  property_count: 5
  slug: apache-druid-sql-query-response
- name: Supervisor
  property_count: 8
  slug: apache-druid-supervisor
json_structures:
- name: Apache Druid Ingestion Task Structure
  property_count: 9
  slug: apache-druid-ingestion-task-structure
- name: Apache Druid Sql Query Request Structure
  property_count: 7
  slug: apache-druid-sql-query-request-structure
- name: Apache Druid Sql Query Response Structure
  property_count: 5
  slug: apache-druid-sql-query-response-structure
- name: Apache Druid Supervisor Structure
  property_count: 8
  slug: apache-druid-supervisor-structure
jsonld:
- class_count: 5
  name: Apache Druid Context
  property_count: 32
  slug: apache-druid-context
layout: provider
modified: '2026-09-16'
name: Apache Druid
nav: Providers
network: true
overview: 'Apache Druid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Apache, Database, Kafka, and OLAP.


  The Apache Druid catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Apache Druid''s developer surface includes developer portal, documentation, getting-started guide, engineering blog, Stack Overflow tag, and 17 more developer resources.'
plans:
- name: Apache Druid Plans Pricing
  plan_count: 3
  slug: apache-druid-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: Apache Druid Rate Limits
  slug: apache-druid-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache Druid — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-druid-jsonschema-spectral-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: base
      contribution: 2.65
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.2
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.3
    catalog_earned_first_party: 0.0
    catalog_gap: 53.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 60.4
    developer_ergonomics: 46.5
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 65.0
  previous_composite: 41.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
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
screenshot: https://apis.io/screenshots/apache-druid/apache-druid-2026-06-20T172055.png
security:
- kind: domain-security
  name: Apache Druid Domain Security
  slug: apache-druid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Druid Vulnerability Disclosure
  slug: apache-druid-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-druid
tags:
- Analytics
- Apache
- Database
- Kafka
- OLAP
- Open Source
- Real-Time
- SQL
- Time Series
use_cases:
- description: Analyze click streams, IoT events, application logs, and user behavior data with sub-second query latency.
  name: Real-Time Event Analytics
- description: Power interactive BI dashboards with high-concurrency low-latency queries backed by Druid's columnar engine.
  name: Business Intelligence Dashboards
- description: Ingest and analyze network flow data and security events in real time for threat detection and capacity planning.
  name: Network and Security Monitoring
- description: Process advertising impression, click, and conversion events at high volume with real-time aggregation.
  name: Ad Tech Analytics
- description: Monitor application performance metrics and operational data with drilldown and filtering capabilities.
  name: Operational Analytics
website: https://www.apache.org/
---
