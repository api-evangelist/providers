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
    agent_skills: verified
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
  score: 19.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: Apache SeaTunnel Agentic Access
  operation_count: 6
  slug: apache-seatunnel-agentic-access
  summary_line: 6 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://seatunnel.example.com/hazelcast/rest/maps
  baseurl_source: spec
  description: The Jobs API from Apache SeaTunnel — 4 operation(s) for jobs.
  name: Apache SeaTunnel Jobs API
  slug: apache-seatunnel-jobs-api
- baseURL: https://seatunnel.example.com/hazelcast/rest/maps
  baseurl_source: spec
  description: The Monitoring API from Apache SeaTunnel — 2 operation(s) for monitoring.
  name: Apache SeaTunnel Monitoring API
  slug: apache-seatunnel-monitoring-api
artifact_total: 58
collections:
- collection_type: open
  name: Apache SeaTunnel REST Jobs API
  slug: open-apache-seatunnel-jobs-api
- collection_type: open
  name: Apache SeaTunnel REST Jobs Monitoring API
  slug: open-apache-seatunnel-monitoring-api
common:
- group: commercial
  href: https://artifacts.apis.io/apache-seatunnel/plans/apache-seatunnel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-seatunnel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-seatunnel/rate-limits/apache-seatunnel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-seatunnel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-seatunnel/finops/apache-seatunnel-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-seatunnel-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: agent
  href: https://artifacts.apis.io/apache-seatunnel/agentic-access/apache-seatunnel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-seatunnel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-seatunnel/security/apache-seatunnel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-seatunnel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-seatunnel/security/apache-seatunnel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-seatunnel-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/seatunnel
- group: docs
  title: ''
  type: Documentation
  url: https://seatunnel.apache.org/
- group: design
  href: https://artifacts.apis.io/apache-seatunnel/rules/apache-seatunnel-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-seatunnel-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-seatunnel/vocabulary/apache-seatunnel-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-seatunnel-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/apache-seatunnel/json-ld/apache-seatunnel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apache-seatunnel-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://seatunnel.apache.org/blog/rss.xml
created: '2026-03-16'
description: Apache SeaTunnel is a high-performance, distributed data integration platform that supports real-time and batch data synchronization. It provides a connector API with support for over 100 data sources and sinks.
examples:
- key_count: 7
  name: Apache SeaTunnel Cluster Overview Example
  slug: apache-seatunnel-cluster-overview-example
- key_count: 8
  name: Apache SeaTunnel Job Detail Example
  slug: apache-seatunnel-job-detail-example
- key_count: 5
  name: Apache SeaTunnel Job Info Example
  slug: apache-seatunnel-job-info-example
- key_count: 2
  name: Apache SeaTunnel Job List Example
  slug: apache-seatunnel-job-list-example
- key_count: 4
  name: Apache SeaTunnel Job Metrics Example
  slug: apache-seatunnel-job-metrics-example
- key_count: 2
  name: Apache SeaTunnel Job Stop Request Example
  slug: apache-seatunnel-job-stop-request-example
- key_count: 3
  name: Apache SeaTunnel Job Stop Result Example
  slug: apache-seatunnel-job-stop-result-example
- key_count: 3
  name: Apache SeaTunnel Job Submit Request Example
  slug: apache-seatunnel-job-submit-request-example
- key_count: 2
  name: Apache SeaTunnel Job Submit Result Example
  slug: apache-seatunnel-job-submit-result-example
- key_count: 6
  name: Apache SeaTunnel System Info Example
  slug: apache-seatunnel-system-info-example
features:
- description: Over 200 built-in connectors for databases, warehouses, and file systems
  name: 200+ Connectors
- description: Unified API for both batch ETL and real-time streaming jobs
  name: Batch and Streaming
- description: Automatic schema detection and evolution support
  name: Schema Evolution
- description: Zeta execution engine with no external dependencies
  name: Distributed Execution
- description: Change Data Capture for real-time database synchronization
  name: CDC Support
- description: Built-in SQL and custom transform functions
  name: Transform Layer
finops:
- has_sources: false
  method: generated
  name: Apache SeaTunnel Finops
  primary_unit: request
  service_category: API
  slug: apache-seatunnel-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-seatunnel.png
integrations:
- description: Kafka source and sink connector for streaming pipelines
  name: Apache Kafka
- description: Run SeaTunnel jobs on Flink execution engine
  name: Apache Flink
- description: Run SeaTunnel jobs on Spark execution engine
  name: Apache Spark
- description: High-performance ClickHouse sink connector
  name: ClickHouse
- description: Apache Doris connector for analytical workloads
  name: Doris
json_schemas:
- name: ClusterOverview
  property_count: 7
  slug: apache-seatunnel-cluster-overview
- name: JobDetail
  property_count: 8
  slug: apache-seatunnel-job-detail
- name: JobInfo
  property_count: 5
  slug: apache-seatunnel-job-info
- name: JobList
  property_count: 2
  slug: apache-seatunnel-job-list
- name: JobMetrics
  property_count: 4
  slug: apache-seatunnel-job-metrics
- name: JobStopRequest
  property_count: 2
  slug: apache-seatunnel-job-stop-request
- name: JobStopResult
  property_count: 3
  slug: apache-seatunnel-job-stop-result
- name: JobSubmitRequest
  property_count: 3
  slug: apache-seatunnel-job-submit-request
- name: JobSubmitResult
  property_count: 2
  slug: apache-seatunnel-job-submit-result
- name: SystemInfo
  property_count: 6
  slug: apache-seatunnel-system-info
json_structures:
- name: Apache SeaTunnel Cluster Overview Structure
  property_count: 7
  slug: apache-seatunnel-cluster-overview-structure
- name: Apache SeaTunnel Job Detail Structure
  property_count: 8
  slug: apache-seatunnel-job-detail-structure
- name: Apache SeaTunnel Job Info Structure
  property_count: 5
  slug: apache-seatunnel-job-info-structure
- name: Apache SeaTunnel Job List Structure
  property_count: 2
  slug: apache-seatunnel-job-list-structure
- name: Apache SeaTunnel Job Metrics Structure
  property_count: 4
  slug: apache-seatunnel-job-metrics-structure
- name: Apache SeaTunnel Job Stop Request Structure
  property_count: 2
  slug: apache-seatunnel-job-stop-request-structure
- name: Apache SeaTunnel Job Stop Result Structure
  property_count: 3
  slug: apache-seatunnel-job-stop-result-structure
- name: Apache SeaTunnel Job Submit Request Structure
  property_count: 3
  slug: apache-seatunnel-job-submit-request-structure
- name: Apache SeaTunnel Job Submit Result Structure
  property_count: 2
  slug: apache-seatunnel-job-submit-result-structure
- name: Apache SeaTunnel System Info Structure
  property_count: 6
  slug: apache-seatunnel-system-info-structure
jsonld:
- class_count: 10
  name: Apache Seatunnel Context
  property_count: 32
  slug: apache-seatunnel-context
layout: provider
modified: '2026-05-19'
name: Apache SeaTunnel
nav: Providers
network: true
overview: 'Apache SeaTunnel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Jobs API and Monitoring API. Tagged areas include Data Integration, ETL, ELT, Batch, and Streaming.


  The Apache SeaTunnel catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache SeaTunnel''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Apache SeaTunnel Plans Pricing
  plan_count: 3
  slug: apache-seatunnel-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: Apache SeaTunnel Rate Limits
  slug: apache-seatunnel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache SeaTunnel — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-seatunnel-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Apache SeaTunnel API Rules
  rule_count: 12
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 6
  slug: apache-seatunnel-spectral-rules
score:
  band: thin
  composite: 28.7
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
    base: 28.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.7
  coverage:
    artifact_dirs: 19
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 53.1
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 21.4
  previous_composite: 28.7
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
screenshot: https://apis.io/screenshots/apache-seatunnel/apache-seatunnel-2026-06-20T172141.png
security:
- kind: domain-security
  name: Apache SeaTunnel Domain Security
  slug: apache-seatunnel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache SeaTunnel Vulnerability Disclosure
  slug: apache-seatunnel-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-seatunnel
tags:
- Data Integration
- ETL
- ELT
- Batch
- Streaming
- Apache
- Open Source
use_cases:
- description: Migrate data between databases with schema mapping
  name: Database Migration
- description: Load and sync data into data warehouses
  name: Data Warehouse Loading
- description: CDC-based real-time sync between source and target systems
  name: Real-Time Synchronization
- description: Ingest data from multiple sources into a data lake
  name: Data Lake Ingestion
website: https://www.apache.org/
---
