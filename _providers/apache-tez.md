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
api_count: 2
apis:
- description: The Tez DAG API provides a Java programming model for defining and submitting directed-acyclic-graph (DAG) computation jobs to Apache YARN. It allows building DAGs composed of Vertex (processing units
  name: Apache Tez DAG API
  slug: apache-tez-dag-api
- description: The Tez UI and YARN Application History Server expose REST endpoints for monitoring Tez application history, DAG details, vertex and task statistics. The Tez Timeline Server integration provides histo
  name: Apache Tez UI REST API
  slug: apache-tez-ui-rest-api
artifact_total: 19
common:
- group: commercial
  href: https://artifacts.apis.io/apache-tez/plans/apache-tez-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-tez-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-tez/rate-limits/apache-tez-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-tez-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-tez/finops/apache-tez-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-tez-finops.yml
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
  url: https://github.com/apache/tez/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-tez/security/apache-tez-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-tez-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-tez/security/apache-tez-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-tez-domain-security.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/tez
- group: docs
  title: ''
  type: Documentation
  url: https://tez.apache.org/
- group: start
  title: ''
  type: Portal
  url: https://tez.apache.org/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/apache/tez/releases
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
- group: commercial
  href: https://artifacts.apis.io/apache-tez/terms/apache-tez-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-tez-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-tez/data-license/apache-tez-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-tez-data-license.yml
created: '2026-03-16'
description: Apache Tez is an application framework that allows for complex directed-acyclic-graph (DAG) based processing of data built on Apache Hadoop YARN. It is designed as a successor to MapReduce for executing Hive and Pig queries, providing a flexible API for creating DAG execution pipelines, in-memory data passing between tasks, and session reuse for reduced startup latency. Apache Tez is an Apache Software Foundation top-level project.
features:
- description: Flexible DAG computation model replacing MapReduce for complex multi-stage pipelines.
  name: DAG-Based Execution
- description: Direct in-memory data transfer between connected vertices eliminating HDFS I/O.
  name: In-Memory Data Passing
- description: Tez sessions reuse container allocations across DAG submissions for reduced latency.
  name: Session Reuse
- description: Runtime DAG modification based on actual data statistics during execution.
  name: Dynamic Optimization
- description: Native YARN resource management with fine-grained resource requests per vertex.
  name: YARN Integration
finops:
- has_sources: false
  method: generated
  name: Apache Tez Finops
  primary_unit: request
  service_category: API
  slug: apache-tez-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-tez.png
integrations:
- description: Native YARN resource manager integration for cluster resource allocation.
  name: Apache Hadoop YARN
- description: Default execution engine for Hive queries in HDP and CDH distributions.
  name: Apache Hive
- description: Tez execution backend for Apache Pig script compilation and execution.
  name: Apache Pig
- description: Input/output storage for Tez job data via Hadoop Distributed File System.
  name: Apache HDFS
layout: provider
modified: '2026-04-19'
name: Apache Tez
nav: Providers
network: true
overview: 'Apache Tez is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Big Data, DAG, Execution Engine, Hadoop, and YARN.


  Apache Tez''s developer surface includes documentation, developer portal, release notes, and 12 more developer resources.'
plans:
- name: Apache Tez Plans Pricing
  plan_count: 3
  slug: apache-tez-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Apache Tez Rate Limits
  slug: apache-tez-rate-limits
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: base
      contribution: -0.47
      facet: open_source
      score: 15.0
      weight: 0.1
    base: 19.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 15.0
  previous_composite: 19.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apache-tez/apache-tez-2026-06-20T172151.png
security:
- kind: domain-security
  name: Apache Tez Domain Security
  slug: apache-tez-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Tez Vulnerability Disclosure
  slug: apache-tez-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-tez
tags:
- Big Data
- DAG
- Execution Engine
- Hadoop
- YARN
- Open Source
use_cases:
- description: Tez is the default execution engine for Apache Hive queries replacing MapReduce.
  name: Apache Hive Query Execution
- description: Execute Apache Pig Latin scripts as optimized Tez DAGs.
  name: Apache Pig Script Execution
- description: Multi-stage data transformation pipelines with in-memory data passing.
  name: Complex ETL Pipelines
website: https://www.apache.org/
---
