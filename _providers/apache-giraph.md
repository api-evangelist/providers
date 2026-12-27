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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Apache Giraph Agentic Access
  operation_count: 3
  slug: apache-giraph-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Java API based on the Bulk Synchronous Parallel (BSP) model for implementing graph algorithms, with Vertex, Edge, and Master compute APIs for distributed graph processing on Hadoop.
  name: Apache Giraph Java API
  slug: apache-giraph-java-api
- baseURL: http://localhost:8088
  baseurl_source: declared
  description: The Cluster API from Apache Giraph — 1 operation(s) for cluster.
  name: Apache Giraph Cluster API
  slug: apache-giraph-cluster-api
- baseURL: http://localhost:8088
  baseurl_source: declared
  description: The Job Management API from Apache Giraph — 2 operation(s) for job management.
  name: Apache Giraph Job Management API
  slug: apache-giraph-job-management-api
artifact_total: 46
collections:
- collection_type: open
  name: Apache Giraph Job Monitoring Cluster API
  slug: open-apache-giraph-cluster-api
- collection_type: open
  name: Apache Giraph Job Monitoring Cluster Job Management API
  slug: open-apache-giraph-job-management-api
- collection_type: open
  name: Apache Giraph Job Monitoring API
  slug: open-apache-giraph-job
common:
- group: commercial
  href: https://artifacts.apis.io/apache-giraph/plans/apache-giraph-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-giraph-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-giraph/rate-limits/apache-giraph-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-giraph-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-giraph/finops/apache-giraph-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-giraph-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/giraph/blob/trunk/LICENSE
- group: agent
  href: https://artifacts.apis.io/apache-giraph/agentic-access/apache-giraph-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-giraph-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-giraph/security/apache-giraph-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-giraph-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-giraph/security/apache-giraph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-giraph-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://giraph.apache.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://giraph.apache.org/quick_start.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/giraph
- group: design
  href: https://artifacts.apis.io/apache-giraph/rules/apache-giraph-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-giraph-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-giraph/vocabulary/apache-giraph-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-giraph-vocabulary.yaml
created: '2026-03-16'
description: Apache Giraph is an iterative graph processing system built for high scalability on Apache Hadoop. It is modeled after Google's Pregel and provides a simple yet flexible Java API for graph algorithms at massive scale using the Bulk Synchronous Parallel (BSP) model. Note - Apache Giraph has been retired as of 2024.
examples:
- key_count: 12
  name: Giraph Job Application Info Example
  slug: giraph-job-application-info-example
- key_count: 1
  name: Giraph Job Application Response Example
  slug: giraph-job-application-response-example
- key_count: 1
  name: Giraph Job Applications Response Example
  slug: giraph-job-applications-response-example
- key_count: 1
  name: Giraph Job Cluster Metrics Response Example
  slug: giraph-job-cluster-metrics-response-example
features:
- description: Google Pregel-inspired BSP computation model where vertices communicate through supersteps.
  name: Bulk Synchronous Parallel (BSP) Model
- description: Write graph algorithms by defining per-vertex compute functions that exchange messages with neighbors.
  name: Vertex-Centric Programming
- description: Global coordination API for aggregating results and controlling algorithm termination across supersteps.
  name: Master Compute API
- description: Sharded aggregators for collecting global statistics across all vertices during computation.
  name: Aggregators
- description: Flexible input formats for loading graphs from HDFS, Hive, Gora, and Rexster sources.
  name: Edge-Oriented Input
- description: Spill graph data to disk for processing graphs larger than available memory.
  name: Out-of-Core Computation
- description: Runs as a MapReduce job on Apache Hadoop YARN for resource management and fault tolerance.
  name: Hadoop Integration
- description: Checkpoint-based recovery for fault tolerance across superstep boundaries.
  name: Fault Tolerance
finops:
- has_sources: false
  method: generated
  name: Apache Giraph Finops
  primary_unit: request
  service_category: API
  slug: apache-giraph-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-giraph.png
integrations:
- description: Runs on Hadoop YARN as a MapReduce application for cluster resource management.
  name: Apache Hadoop
- description: Hive I/O module for loading graph data from Hive tables.
  name: Apache Hive
- description: Gora I/O module for loading graph data from various NoSQL data stores.
  name: Apache Gora
- description: Rexster graph server I/O module for loading data from TinkerPop graph databases.
  name: Rexster
- description: HBase integration for storing and loading vertex and edge data.
  name: Apache HBase
json_schemas:
- name: ClusterMetricsResponse
  property_count: 1
  slug: apache-giraph-cluster-metrics-response
- name: ApplicationInfo
  property_count: 12
  slug: giraph-job-application-info
- name: ApplicationResponse
  property_count: 1
  slug: giraph-job-application-response
- name: ApplicationsResponse
  property_count: 1
  slug: giraph-job-applications-response
- name: ClusterMetricsResponse
  property_count: 1
  slug: giraph-job-cluster-metrics-response
json_structures:
- name: Giraph Job Application Info Structure
  property_count: 12
  slug: giraph-job-application-info-structure
- name: Giraph Job Application Response Structure
  property_count: 1
  slug: giraph-job-application-response-structure
- name: Giraph Job Applications Response Structure
  property_count: 1
  slug: giraph-job-applications-response-structure
- name: Giraph Job Cluster Metrics Response Structure
  property_count: 1
  slug: giraph-job-cluster-metrics-response-structure
jsonld:
- class_count: 5
  name: Apache Giraph Job Context
  property_count: 14
  slug: apache-giraph-job-context
layout: provider
modified: '2026-05-19'
name: Apache Giraph
nav: Providers
network: true
overview: 'Apache Giraph publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Cluster API, Job Management API, and 1 more. Tagged areas include Apache, Big Data, BSP, Graph Processing, and Hadoop.


  The Apache Giraph catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache Giraph''s developer surface includes documentation, getting-started guide, and 13 more developer resources.'
plans:
- name: Apache Giraph Plans Pricing
  plan_count: 3
  slug: apache-giraph-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Apache Giraph Rate Limits
  slug: apache-giraph-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache Giraph — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-giraph-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Apache Giraph API Rules
  rule_count: 11
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 6
  slug: apache-giraph-spectral-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: base
      contribution: -1.82
      facet: open_source
      score: 15.0
      weight: 0.1
    base: 33.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.1
  coverage:
    artifact_dirs: 17
    catalog_earned: 63.4
    catalog_earned_first_party: 0.0
    catalog_gap: 51.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 58.1
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 15.0
  previous_composite: 32.1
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/apache-giraph/apache-giraph-2026-06-20T172100.png
security:
- kind: domain-security
  name: Apache Giraph Domain Security
  slug: apache-giraph-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Giraph Vulnerability Disclosure
  slug: apache-giraph-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-giraph
tags:
- Apache
- Big Data
- BSP
- Graph Processing
- Hadoop
- Open Source
- Retired
use_cases:
- description: Analyze social network connections, communities, and influence at billions-of-vertices scale (as used at Facebook).
  name: Social Graph Analysis
- description: Compute web page or entity rankings using iterative link analysis algorithms.
  name: PageRank Computation
- description: Find shortest paths between vertices for network routing and recommendation problems.
  name: Shortest Path Computation
- description: Identify clusters and connected components in large graphs for community detection.
  name: Connected Components
- description: Generate graph-structural features for machine learning models at scale.
  name: Graph Machine Learning Features
website: https://www.apache.org/
---
