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
    agent_skills: partial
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
    pagination_ratio: false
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
  score: 22.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Apache Pinot Agentic Access
  operation_count: 12
  slug: apache-pinot-agentic-access
  summary_line: 12 operations · 4 acting
api_count: 5
apis:
- baseURL_template: https://{host}
  baseurl_source: spec_template
  description: The Cluster API from Apache Pinot — 2 operation(s) for cluster.
  name: Apache Pinot Cluster API
  slug: apache-pinot-cluster-api
- baseURL_template: https://{host}
  baseurl_source: spec_template
  description: The Queries API from Apache Pinot — 1 operation(s) for queries.
  name: Apache Pinot Queries API
  slug: apache-pinot-queries-api
- baseURL_template: https://{host}
  baseurl_source: spec_template
  description: The Schemas API from Apache Pinot — 2 operation(s) for schemas.
  name: Apache Pinot Schemas API
  slug: apache-pinot-schemas-api
- baseURL_template: https://{host}
  baseurl_source: spec_template
  description: The Segments API from Apache Pinot — 1 operation(s) for segments.
  name: Apache Pinot Segments API
  slug: apache-pinot-segments-api
- baseURL_template: https://{host}
  baseurl_source: spec_template
  description: The Tables API from Apache Pinot — 2 operation(s) for tables.
  name: Apache Pinot Tables API
  slug: apache-pinot-tables-api
artifact_total: 71
collections:
- collection_type: open
  name: Apache Pinot REST Cluster API
  slug: open-apache-pinot-cluster-api
- collection_type: open
  name: Apache Pinot REST Cluster Queries API
  slug: open-apache-pinot-queries-api
- collection_type: open
  name: Apache Pinot REST Cluster Schemas API
  slug: open-apache-pinot-schemas-api
- collection_type: open
  name: Apache Pinot REST Cluster Segments API
  slug: open-apache-pinot-segments-api
- collection_type: open
  name: Apache Pinot REST Cluster Tables API
  slug: open-apache-pinot-tables-api
common:
- group: commercial
  href: https://artifacts.apis.io/apache-pinot/plans/apache-pinot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-pinot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-pinot/rate-limits/apache-pinot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-pinot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-pinot/finops/apache-pinot-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-pinot-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: agent
  href: https://artifacts.apis.io/apache-pinot/agentic-access/apache-pinot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-pinot-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-pinot/security/apache-pinot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-pinot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-pinot/security/apache-pinot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-pinot-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/pinot
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pinot.apache.org/
- group: design
  href: https://artifacts.apis.io/apache-pinot/rules/apache-pinot-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-pinot-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-pinot/vocabulary/apache-pinot-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-pinot-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/apache-pinot/json-ld/apache-pinot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apache-pinot-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.pinot.apache.org/llms.txt
created: '2026-03-16'
description: Apache Pinot is a real-time distributed OLAP datastore designed to deliver scalable real-time analytics with low latency. It ingests data from batch and streaming sources and provides fast analytical queries for user-facing applications.
examples:
- key_count: 5
  name: Apache Pinot Cluster Info Example
  slug: apache-pinot-cluster-info-example
- key_count: 2
  name: Apache Pinot Data Schema Example
  slug: apache-pinot-data-schema-example
- key_count: 3
  name: Apache Pinot Field Spec Example
  slug: apache-pinot-field-spec-example
- key_count: 1
  name: Apache Pinot Instance List Example
  slug: apache-pinot-instance-list-example
- key_count: 2
  name: Apache Pinot Result Table Example
  slug: apache-pinot-result-table-example
- key_count: 4
  name: Apache Pinot Schema Example
  slug: apache-pinot-schema-example
- key_count: 2
  name: Apache Pinot Segment List Example
  slug: apache-pinot-segment-list-example
- key_count: 2
  name: Apache Pinot Sql Query Request Example
  slug: apache-pinot-sql-query-request-example
- key_count: 6
  name: Apache Pinot Sql Query Response Example
  slug: apache-pinot-sql-query-response-example
- key_count: 2
  name: Apache Pinot Success Response Example
  slug: apache-pinot-success-response-example
- key_count: 4
  name: Apache Pinot Table Config Example
  slug: apache-pinot-table-config-example
- key_count: 1
  name: Apache Pinot Table List Example
  slug: apache-pinot-table-list-example
features:
- description: Sub-second analytical queries over real-time and historical data
  name: Real-Time OLAP
- description: Standard SQL query interface with Pinot-specific extensions
  name: SQL Support
- description: Real-time data ingestion from Kafka, Kinesis, and Pulsar
  name: Streaming Ingestion
- description: Offline data ingestion from HDFS, S3, GCS, and local files
  name: Batch Ingestion
- description: Column-oriented storage with bitmap indexing for fast queries
  name: Columnar Storage
- description: Tenant isolation for broker and server resources
  name: Multi-Tenancy
- description: Pre-aggregated star-tree index for metric rollup queries
  name: Star-Tree Index
finops:
- has_sources: false
  method: generated
  name: Apache Pinot Finops
  primary_unit: request
  service_category: API
  slug: apache-pinot-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-pinot.png
integrations:
- description: Real-time stream ingestion from Kafka topics
  name: Apache Kafka
- description: Flink connector for streaming data into Pinot
  name: Apache Flink
- description: Visual analytics and dashboards via SQL
  name: Apache Superset
- description: Federated query access to Pinot via Presto connector
  name: Presto/Trino
- description: Grafana data source plugin for Pinot metrics
  name: Grafana
json_schemas:
- name: ClusterInfo
  property_count: 5
  slug: apache-pinot-cluster-info
- name: DataSchema
  property_count: 2
  slug: apache-pinot-data-schema
- name: FieldSpec
  property_count: 3
  slug: apache-pinot-field-spec
- name: InstanceList
  property_count: 1
  slug: apache-pinot-instance-list
- name: ResultTable
  property_count: 2
  slug: apache-pinot-result-table
- name: Schema
  property_count: 4
  slug: apache-pinot-schema
- name: SegmentList
  property_count: 2
  slug: apache-pinot-segment-list
- name: SqlQueryRequest
  property_count: 2
  slug: apache-pinot-sql-query-request
- name: SqlQueryResponse
  property_count: 6
  slug: apache-pinot-sql-query-response
- name: SuccessResponse
  property_count: 2
  slug: apache-pinot-success-response
- name: TableConfig
  property_count: 4
  slug: apache-pinot-table-config
- name: TableList
  property_count: 1
  slug: apache-pinot-table-list
json_structures:
- name: Apache Pinot Cluster Info Structure
  property_count: 5
  slug: apache-pinot-cluster-info-structure
- name: Apache Pinot Data Schema Structure
  property_count: 2
  slug: apache-pinot-data-schema-structure
- name: Apache Pinot Field Spec Structure
  property_count: 3
  slug: apache-pinot-field-spec-structure
- name: Apache Pinot Instance List Structure
  property_count: 1
  slug: apache-pinot-instance-list-structure
- name: Apache Pinot Result Table Structure
  property_count: 2
  slug: apache-pinot-result-table-structure
- name: Apache Pinot Schema Structure
  property_count: 4
  slug: apache-pinot-schema-structure
- name: Apache Pinot Segment List Structure
  property_count: 2
  slug: apache-pinot-segment-list-structure
- name: Apache Pinot Sql Query Request Structure
  property_count: 2
  slug: apache-pinot-sql-query-request-structure
- name: Apache Pinot Sql Query Response Structure
  property_count: 6
  slug: apache-pinot-sql-query-response-structure
- name: Apache Pinot Success Response Structure
  property_count: 2
  slug: apache-pinot-success-response-structure
- name: Apache Pinot Table Config Structure
  property_count: 4
  slug: apache-pinot-table-config-structure
- name: Apache Pinot Table List Structure
  property_count: 1
  slug: apache-pinot-table-list-structure
jsonld:
- class_count: 12
  name: Apache Pinot Context
  property_count: 34
  slug: apache-pinot-context
layout: provider
modified: '2026-05-19'
name: Apache Pinot
nav: Providers
network: true
overview: 'Apache Pinot is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Cluster API, Queries API, Schemas API, and 2 more. Tagged areas include Analytics, Database, Low Latency, OLAP, and Real-Time.


  The Apache Pinot catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache Pinot''s developer surface includes documentation and 12 more developer resources.'
plans:
- name: Apache Pinot Plans Pricing
  plan_count: 3
  slug: apache-pinot-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: Apache Pinot Rate Limits
  slug: apache-pinot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache Pinot — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-pinot-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Apache Pinot API Rules
  rule_count: 11
  severity_counts:
    error: 5
    hint: 0
    info: 2
    warn: 4
  slug: apache-pinot-spectral-rules
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 21.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.94
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 22.9
    developer_ergonomics: 9.3
    discoverability: 69.6
    operational_transparency: 21.4
  previous_composite: 21.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 6
      marker_coverage: 100.0
      total: 6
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
screenshot: https://apis.io/screenshots/apache-pinot/apache-pinot-2026-06-20T172200.png
security:
- kind: domain-security
  name: Apache Pinot Domain Security
  slug: apache-pinot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Pinot Vulnerability Disclosure
  slug: apache-pinot-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-pinot
tags:
- Analytics
- Database
- Low Latency
- OLAP
- Real-Time
- Apache
- Open Source
use_cases:
- description: Power user-facing dashboards like LinkedIn Who Viewed Profile
  name: User-Facing Analytics
- description: Business intelligence dashboards over streaming data
  name: Real-Time Dashboards
- description: Real-time anomaly detection over metric time series
  name: Anomaly Detection
- description: Real-time experiment analysis and statistical significance
  name: A/B Testing
website: https://www.apache.org/
---
