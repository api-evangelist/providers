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
    operation_distinctiveness: na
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
  score: 15.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Apache Mesos Agentic Access
  operation_count: 1
  slug: apache-mesos-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 2
apis:
- description: The Mesos Scheduler HTTP API at /api/v1/scheduler enables framework schedulers to subscribe to resource offers, launch tasks, kill tasks, reconcile status, and manage framework lifecycle over a persis
  name: Apache Mesos Scheduler HTTP API
  slug: mesos-scheduler-http-api
- baseURL: http://localhost:5050
  baseurl_source: spec
  description: The Apache Mesos Operator HTTP API API from Apache Mesos — 1 operation(s) for apache mesos operator http api.
  name: Apache Mesos Apache Mesos Operator HTTP API
  slug: apache-mesos-apache-mesos-operator-http-api-api
artifact_total: 29
collections:
- collection_type: open
  name: Apache Mesos Operator HTTP Apache Mesos Operator HTTP API API
  slug: open-apache-mesos-apache-mesos-operator-http-api-api
- collection_type: open
  name: Apache Mesos Operator HTTP API
  slug: open-apache-mesos
common:
- group: commercial
  href: https://artifacts.apis.io/apache-mesos/plans/apache-mesos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-mesos-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-mesos/rate-limits/apache-mesos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-mesos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-mesos/finops/apache-mesos-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-mesos-finops.yml
- group: other
  href: https://artifacts.apis.io/apache-mesos/capabilities/apache-mesos-capability-edges.yml
  title: Apache Mesos Business Capability Map
  type: CapabilityMap
  url: capabilities/apache-mesos-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/mesos/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/mesos/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/apache-mesos/agentic-access/apache-mesos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-mesos-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-mesos/security/apache-mesos-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-mesos-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-mesos/security/apache-mesos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-mesos-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://mesos.apache.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/mesos
- group: docs
  title: ''
  type: Documentation
  url: https://mesos.apache.org/documentation/latest/
- group: company
  title: ''
  type: Blog
  url: https://mesos.apache.org/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: commercial
  href: https://artifacts.apis.io/apache-mesos/terms/apache-mesos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-mesos-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-mesos/data-license/apache-mesos-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-mesos-data-license.yml
created: '2026-03-16'
description: Apache Mesos is a retired cluster manager (now in the Apache Attic) that provided efficient resource isolation and sharing across distributed applications or frameworks. It abstracted CPU, memory, storage, and other compute resources from machines, enabling fault-tolerant and elastic distributed systems. Mesos exposed comprehensive HTTP APIs for schedulers, operators, executors, and agents.
features:
- description: Abstracts CPU, memory, storage, and other compute resources from physical machines across the entire cluster.
  name: Resource Abstraction
- description: Framework schedulers receive resource offers from Mesos and decide how to use them, enabling coexistence of diverse workloads.
  name: Two-Level Scheduling
- description: Proven to scale to tens of thousands of nodes with fault-tolerant replicated master using ZooKeeper.
  name: Linear Scalability
- description: Native Docker and AppC container image support for running containerized workloads.
  name: Container Support
- description: Comprehensive HTTP API supporting JSON and Protobuf encoding for schedulers, operators, executors, and agents.
  name: HTTP API
- description: Fault-tolerant master failover via ZooKeeper with automatic leader election and state recovery.
  name: High Availability
- description: Static and dynamic resource reservations for frameworks and roles with quota management.
  name: Resource Reservations
- description: Built-in maintenance window scheduling for graceful draining and reactivation of agent nodes.
  name: Maintenance Scheduling
finops:
- has_sources: false
  method: generated
  name: Apache Mesos Finops
  primary_unit: request
  service_category: API
  slug: apache-mesos-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-mesos.png
integrations:
- description: Run Hadoop MapReduce jobs on Mesos-managed cluster resources.
  name: Apache Hadoop
- description: Apache Spark supports Mesos as a cluster manager for distributed job execution.
  name: Apache Spark
- description: Kafka brokers can be scheduled and managed on Mesos clusters.
  name: Apache Kafka
- description: ZooKeeper provides leader election and state storage for Mesos master high availability.
  name: Apache ZooKeeper
- description: Native Docker container image and runtime support for containerized workload execution.
  name: Docker
- description: Elasticsearch can be deployed and managed as a framework on Mesos clusters.
  name: Elasticsearch
layout: provider
modified: '2026-09-16'
name: Apache Mesos
nav: Providers
network: true
overview: 'Apache Mesos is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Apache Mesos Operator HTTP API, and 1 more. Tagged areas include Cluster Management, Distributed Systems, Resource Management, Scheduling, and Retired.


  The Apache Mesos catalog on APIs.io includes 1 Spectral governance ruleset.


  Apache Mesos'' developer surface includes developer portal, documentation, engineering blog, and 16 more developer resources.'
plans:
- name: Apache Mesos Plans Pricing
  plan_count: 3
  slug: apache-mesos-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Apache Mesos Rate Limits
  slug: apache-mesos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Apache Mesos API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: apache-mesos-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: base
      contribution: 0.93
      facet: open_source
      score: 40.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.59
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 48.7
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 40.0
  previous_composite: 31.6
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
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apache-mesos/apache-mesos-2026-06-20T172121.png
security:
- kind: domain-security
  name: Apache Mesos Domain Security
  slug: apache-mesos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Mesos Vulnerability Disclosure
  slug: apache-mesos-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-mesos
tags:
- Cluster Management
- Distributed Systems
- Resource Management
- Scheduling
- Retired
use_cases:
- description: Run multiple distributed frameworks including Hadoop, Spark, and Kafka on shared cluster resources.
  name: Distributed Systems Orchestration
- description: Schedule and manage containerized workloads across a datacenter with resource isolation.
  name: Container Orchestration
- description: Run Apache Spark, Hadoop MapReduce, and other big data frameworks on Mesos-managed resources.
  name: Big Data Processing
- description: Host microservices workloads with Marathon framework providing long-running service scheduling on Mesos.
  name: Microservices Platform
website: https://www.apache.org/
---
