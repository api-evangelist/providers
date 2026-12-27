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
  score: 16.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: Apache Samza Agentic Access
  operation_count: 6
  slug: apache-samza-agentic-access
  summary_line: 6 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://samza.example.com/v1
  baseurl_source: spec
  description: The Checkpoints API from Apache Samza — 1 operation(s) for checkpoints.
  name: Apache Samza Checkpoints API
  slug: apache-samza-checkpoints-api
- baseURL: https://samza.example.com/v1
  baseurl_source: spec
  description: The Jobs API from Apache Samza — 4 operation(s) for jobs.
  name: Apache Samza Jobs API
  slug: apache-samza-jobs-api
- baseURL: https://samza.example.com/v1
  baseurl_source: spec
  description: The Tasks API from Apache Samza — 1 operation(s) for tasks.
  name: Apache Samza Tasks API
  slug: apache-samza-tasks-api
artifact_total: 53
collections:
- collection_type: open
  name: Apache Samza REST Checkpoints API
  slug: open-apache-samza-checkpoints-api
- collection_type: open
  name: Apache Samza REST Checkpoints Jobs API
  slug: open-apache-samza-jobs-api
- collection_type: open
  name: Apache Samza REST Checkpoints Tasks API
  slug: open-apache-samza-tasks-api
common:
- group: commercial
  href: https://artifacts.apis.io/apache-samza/plans/apache-samza-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-samza-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-samza/rate-limits/apache-samza-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-samza-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-samza/finops/apache-samza-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-samza-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: agent
  href: https://artifacts.apis.io/apache-samza/agentic-access/apache-samza-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-samza-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-samza/security/apache-samza-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-samza-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-samza/security/apache-samza-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-samza-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/samza
- group: docs
  title: ''
  type: Documentation
  url: https://samza.apache.org/
- group: design
  href: https://artifacts.apis.io/apache-samza/rules/apache-samza-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-samza-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-samza/vocabulary/apache-samza-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-samza-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/apache-samza/json-ld/apache-samza-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apache-samza-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://samza.apache.org/blog/
created: '2026-03-16'
description: Apache Samza is a distributed stream processing framework that provides a simple API for building stateful stream processing applications. It integrates with Apache Kafka for messaging and supports both stream and batch processing.
examples:
- key_count: 3
  name: Apache Samza Checkpoint Example
  slug: apache-samza-checkpoint-example
- key_count: 1
  name: Apache Samza Checkpoint List Example
  slug: apache-samza-checkpoint-list-example
- key_count: 5
  name: Apache Samza Job Example
  slug: apache-samza-job-example
- key_count: 1
  name: Apache Samza Job List Example
  slug: apache-samza-job-list-example
- key_count: 4
  name: Apache Samza Job Status Example
  slug: apache-samza-job-status-example
- key_count: 3
  name: Apache Samza Partition Example
  slug: apache-samza-partition-example
- key_count: 4
  name: Apache Samza Task Example
  slug: apache-samza-task-example
- key_count: 1
  name: Apache Samza Task List Example
  slug: apache-samza-task-list-example
features:
- description: Native Apache Kafka consumer/producer for stream processing
  name: Kafka Integration
- description: Runs on Apache YARN for resource management and fault tolerance
  name: YARN Execution
- description: Local state stores with RocksDB for low-latency stateful computations
  name: Stateful Processing
- description: Transactional state stores for exactly-once semantics
  name: Exactly-Once Processing
- description: Run on YARN, Kubernetes, or standalone
  name: Flexible Deployment
- description: Fluent API and SQL support for stream transformations
  name: High Level API
finops:
- has_sources: false
  method: generated
  name: Apache Samza Finops
  primary_unit: request
  service_category: API
  slug: apache-samza-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-samza.png
integrations:
- description: Primary messaging system for Samza input and output streams
  name: Apache Kafka
- description: Resource management and job scheduling on Hadoop
  name: Apache YARN
- description: HDFS integration for checkpoint storage
  name: Apache Hadoop
- description: Embedded state store for local stateful processing
  name: RocksDB
json_schemas:
- name: CheckpointList
  property_count: 1
  slug: apache-samza-checkpoint-list
- name: Checkpoint
  property_count: 3
  slug: apache-samza-checkpoint
- name: JobList
  property_count: 1
  slug: apache-samza-job-list
- name: Job
  property_count: 5
  slug: apache-samza-job
- name: JobStatus
  property_count: 4
  slug: apache-samza-job-status
- name: Partition
  property_count: 3
  slug: apache-samza-partition
- name: TaskList
  property_count: 1
  slug: apache-samza-task-list
- name: Task
  property_count: 4
  slug: apache-samza-task
json_structures:
- name: Apache Samza Checkpoint List Structure
  property_count: 1
  slug: apache-samza-checkpoint-list-structure
- name: Apache Samza Checkpoint Structure
  property_count: 3
  slug: apache-samza-checkpoint-structure
- name: Apache Samza Job List Structure
  property_count: 1
  slug: apache-samza-job-list-structure
- name: Apache Samza Job Status Structure
  property_count: 4
  slug: apache-samza-job-status-structure
- name: Apache Samza Job Structure
  property_count: 5
  slug: apache-samza-job-structure
- name: Apache Samza Partition Structure
  property_count: 3
  slug: apache-samza-partition-structure
- name: Apache Samza Task List Structure
  property_count: 1
  slug: apache-samza-task-list-structure
- name: Apache Samza Task Structure
  property_count: 4
  slug: apache-samza-task-structure
jsonld:
- class_count: 8
  name: Apache Samza Context
  property_count: 17
  slug: apache-samza-context
layout: provider
modified: '2026-05-19'
name: Apache Samza
nav: Providers
network: true
overview: 'Apache Samza publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Checkpoints API, Jobs API, and Tasks API. Tagged areas include Big Data, Hadoop, Kafka, Stream Processing, and Streaming.


  The Apache Samza catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache Samza''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Apache Samza Plans Pricing
  plan_count: 3
  slug: apache-samza-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: Apache Samza Rate Limits
  slug: apache-samza-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache Samza — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-samza-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Apache Samza API Rules
  rule_count: 13
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 7
  slug: apache-samza-spectral-rules
score:
  band: thin
  composite: 28.5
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
    base: 28.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.45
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
    contract_quality: 52.1
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 21.4
  previous_composite: 28.5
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
screenshot: https://apis.io/screenshots/apache-samza/apache-samza-2026-06-20T172138.png
security:
- kind: domain-security
  name: Apache Samza Domain Security
  slug: apache-samza-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Samza Vulnerability Disclosure
  slug: apache-samza-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-samza
tags:
- Big Data
- Hadoop
- Kafka
- Stream Processing
- Streaming
- Apache
- Open Source
use_cases:
- description: Real-time processing of Kafka event streams
  name: Event Stream Processing
- description: Windowed aggregations over streaming data
  name: Stateful Aggregations
- description: Join multiple Kafka streams for enrichment
  name: Stream Joins
- description: Process CDC events from databases in real time
  name: Change Data Capture
website: https://www.apache.org/
---
