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
  score: 1.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Curator provides a high-level Java API with fluent builders for ZooKeeper operations, along with pre-built recipes for leader election, distributed locks (shared, reentrant, read-write, semaphore), ba
  name: Apache Curator
  slug: apache-curator
artifact_total: 40
common:
- group: commercial
  href: https://artifacts.apis.io/apache-curator/plans/apache-curator-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-curator-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-curator/rate-limits/apache-curator-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-curator-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-curator/finops/apache-curator-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-curator-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/curator/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apache/curator/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/curator/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-curator/security/apache-curator-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-curator-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-curator/security/apache-curator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-curator-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://curator.apache.org/
- group: docs
  title: ''
  type: Documentation
  url: https://curator.apache.org/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://curator.apache.org/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/curator
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/curator
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/apache-curator/refs/heads/main/vocabulary/apache-curator-vocabulary.yaml
created: '2026-03-16'
description: Apache Curator is a Java/JVM client library for Apache ZooKeeper, governed by the Apache Software Foundation, that provides a high-level API framework, fluent builders, and pre-built distributed coordination recipes including leader election, distributed locks, barriers, caches, counters, and service discovery. It significantly simplifies writing reliable distributed applications.
examples:
- key_count: 4
  name: Apache Curator Distributed Lock Example
  slug: apache-curator-distributed-lock-example
- key_count: 5
  name: Apache Curator Leader Latch State Example
  slug: apache-curator-leader-latch-state-example
- key_count: 3
  name: Apache Curator Node Data Example
  slug: apache-curator-node-data-example
- key_count: 9
  name: Apache Curator Service Instance Example
  slug: apache-curator-service-instance-example
features:
- description: Wraps the raw ZooKeeper client with connection management, retry policies, and error handling for reliable distributed coordination.
  name: High-Level ZooKeeper Client
- description: Provides a chainable, readable Java DSL for all ZooKeeper CRUD operations including watchers, transactions, and ACLs.
  name: Fluent Builder API
- description: 'Pre-built implementations of distributed patterns: leader election, locks, semaphores, barriers, counters, queues, and group membership.'
  name: Distributed Coordination Recipes
- description: curator-x-discovery provides a ZooKeeper-based service registry and discovery mechanism with instance registration and lookup.
  name: Service Discovery
- description: curator-async provides a CompletionStage-based async API with O/R modeling and schema migration for ZooKeeper data.
  name: Asynchronous DSL
- description: CuratorCache provides an efficient local replica of ZooKeeper subtrees with near-real-time change notifications.
  name: Node Caching
- description: curator-test includes TestingServer (embedded ZooKeeper) and TestingCluster for writing reliable unit and integration tests.
  name: Testing Support
- description: Configurable retry policies (ExponentialBackoff, BoundedExponentialBackoff, RetryNTimes, etc.) for handling transient failures.
  name: Retry Policies
finops:
- has_sources: false
  method: generated
  name: Apache Curator Finops
  primary_unit: request
  service_category: API
  slug: apache-curator-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-curator.png
integrations:
- description: Curator is built on top of ZooKeeper and requires a running ZooKeeper ensemble.
  name: Apache ZooKeeper
- description: Earlier versions of Kafka used ZooKeeper (managed via Curator) for broker coordination and metadata.
  name: Apache Kafka
- description: HBase uses ZooKeeper for master election and region server coordination, often managed via Curator.
  name: Apache HBase
- description: Storm uses Curator for its ZooKeeper-based cluster state management.
  name: Apache Storm
- description: Spring Cloud Zookeeper integrates with Apache Curator for service discovery and distributed configuration.
  name: Spring Framework
- description: All Curator modules are published to Maven Central under org.apache.curator group ID.
  name: Maven Central
json_schemas:
- name: DistributedLock
  property_count: 4
  slug: apache-curator-distributed-lock
- name: LeaderLatchState
  property_count: 5
  slug: apache-curator-leader-latch-state
- name: NodeData
  property_count: 3
  slug: apache-curator-node-data
- name: ServiceInstance
  property_count: 9
  slug: apache-curator-service-instance
json_structures:
- name: Apache Curator Distributed Lock Structure
  property_count: 4
  slug: apache-curator-distributed-lock-structure
- name: Apache Curator Leader Latch State Structure
  property_count: 5
  slug: apache-curator-leader-latch-state-structure
- name: Apache Curator Node Data Structure
  property_count: 3
  slug: apache-curator-node-data-structure
- name: Apache Curator Service Instance Structure
  property_count: 9
  slug: apache-curator-service-instance-structure
jsonld:
- class_count: 5
  name: Apache Curator Context
  property_count: 27
  slug: apache-curator-context
layout: provider
modified: '2026-04-19'
name: Apache Curator
nav: Providers
network: true
overview: 'Apache Curator is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Apache, Distributed Coordination, Distributed Systems, Java, and Maven.


  The Apache Curator catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Apache Curator''s developer surface includes developer portal, documentation, getting-started guide, Stack Overflow tag, and 12 more developer resources.'
plans:
- name: Apache Curator Plans Pricing
  plan_count: 3
  slug: apache-curator-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Apache Curator Rate Limits
  slug: apache-curator-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache Curator — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-curator-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: base
      contribution: 0.66
      facet: open_source
      score: 40.0
      weight: 0.1
    base: 33.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.81
  coverage:
    artifact_dirs: 12
    catalog_earned: 61.3
    catalog_earned_first_party: 0.0
    catalog_gap: 53.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 39.5
    developer_ergonomics: 53.5
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 40.0
  previous_composite: 34.8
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
screenshot: https://apis.io/screenshots/apache-curator/apache-curator-2026-06-20T172050.png
security:
- kind: domain-security
  name: Apache Curator Domain Security
  slug: apache-curator-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Curator Vulnerability Disclosure
  slug: apache-curator-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-curator
tags:
- Apache
- Distributed Coordination
- Distributed Systems
- Java
- Maven
- Open Source
- Service Discovery
- Zoo Keeper
use_cases:
- description: Elect a single leader across a cluster for coordinating distributed workloads, using LeaderLatch or LeaderSelector recipes.
  name: Distributed Leader Election
- description: Prevent concurrent access to shared resources across JVMs using InterProcessMutex and related lock recipes.
  name: Distributed Locking
- description: Register microservices with ZooKeeper and discover them by type using curator-x-discovery.
  name: Service Registry and Discovery
- description: Store and watch shared configuration data across a cluster with automatic change notifications via NodeCache.
  name: Distributed Configuration
- description: Track which nodes are alive in a distributed cluster using GroupMember and PersistentNode recipes.
  name: Cluster Membership Tracking
- description: Generate globally unique sequential IDs or maintain shared atomic counters across a cluster.
  name: Distributed Counters and IDs
website: https://curator.apache.org/
---
