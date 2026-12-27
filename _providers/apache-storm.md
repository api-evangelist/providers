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
- acting_count: 11
  human_in_the_loop: 2
  name: Apache Storm Agentic Access
  operation_count: 25
  slug: apache-storm-agentic-access
  summary_line: 25 operations · 11 acting · 2 human-in-the-loop
api_count: 8
apis:
- baseURL: http://localhost:8080
  baseurl_source: spec
  description: The Cluster API from Apache Storm — 2 operation(s) for cluster.
  name: Apache Storm Cluster API
  slug: apache-storm-cluster-api
- baseURL: http://localhost:8080
  baseurl_source: spec
  description: The Drpc API from Apache Storm — 2 operation(s) for drpc.
  name: Apache Storm Drpc API
  slug: apache-storm-drpc-api
- baseURL: http://localhost:8080
  baseurl_source: spec
  description: The History API from Apache Storm — 1 operation(s) for history.
  name: Apache Storm History API
  slug: apache-storm-history-api
- baseURL: http://localhost:8080
  baseurl_source: spec
  description: The Nimbus API from Apache Storm — 1 operation(s) for nimbus.
  name: Apache Storm Nimbus API
  slug: apache-storm-nimbus-api
- baseURL: http://localhost:8080
  baseurl_source: spec
  description: The Owner Resources API from Apache Storm — 1 operation(s) for owner resources.
  name: Apache Storm Owner Resources API
  slug: apache-storm-owner-resources-api
- baseURL: http://localhost:8080
  baseurl_source: spec
  description: The Supervisor API from Apache Storm — 2 operation(s) for supervisor.
  name: Apache Storm Supervisor API
  slug: apache-storm-supervisor-api
- baseURL: http://localhost:8080
  baseurl_source: spec
  description: The Storm Topology API provides Java and other language bindings for building real-time processing topologies composed of spouts (data sources) and bolts (processing units). It supports various stream
  name: Apache Storm Topology API
  slug: apache-storm-topology-api
- baseURL: http://localhost:8080
  baseurl_source: spec
  description: The Topology Workers API from Apache Storm — 1 operation(s) for topology workers.
  name: Apache Storm Topology Workers API
  slug: apache-storm-topology-workers-api
artifact_total: 39
collections:
- collection_type: open
  name: Apache Storm UI REST Cluster API
  slug: open-apache-storm-cluster-api
- collection_type: open
  name: Apache Storm UI REST Cluster Drpc API
  slug: open-apache-storm-drpc-api
- collection_type: open
  name: Apache Storm UI REST Cluster History API
  slug: open-apache-storm-history-api
- collection_type: open
  name: Apache Storm UI REST Cluster Nimbus API
  slug: open-apache-storm-nimbus-api
- collection_type: open
  name: Apache Storm UI REST Cluster Owner Resources API
  slug: open-apache-storm-owner-resources-api
- collection_type: open
  name: Apache Storm UI REST Cluster Supervisor API
  slug: open-apache-storm-supervisor-api
- collection_type: open
  name: Apache Storm UI REST Cluster Topology API
  slug: open-apache-storm-topology-api
- collection_type: open
  name: Apache Storm UI REST Cluster Topology Workers API
  slug: open-apache-storm-topology-workers-api
- collection_type: open
  name: Apache Storm UI REST API
  slug: open-apache-storm
common:
- group: commercial
  href: https://artifacts.apis.io/apache-storm/plans/apache-storm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-storm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-storm/rate-limits/apache-storm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-storm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-storm/finops/apache-storm-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-storm-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/storm/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/storm/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/storm/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/apache-storm/agentic-access/apache-storm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-storm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-storm/security/apache-storm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-storm-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-storm/security/apache-storm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-storm-domain-security.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/storm
- group: docs
  title: ''
  type: Documentation
  url: https://storm.apache.org/documentation/Home.html
- group: start
  title: ''
  type: Portal
  url: https://storm.apache.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://storm.apache.org/releases/current/Setting-up-development-environment.html
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/apache/storm/releases
- group: operate
  title: ''
  type: Support
  url: https://storm.apache.org/contribute/People.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
- group: company
  title: ''
  type: Blog
  url: https://storm.apache.org/index.html
- group: commercial
  href: https://artifacts.apis.io/apache-storm/terms/apache-storm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-storm-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-storm/data-license/apache-storm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-storm-data-license.yml
created: '2026-03-16'
description: Apache Storm is a free and open-source distributed real-time computation system that makes it easy to reliably process unbounded streams of data at scale. It provides a simple programming model (topologies with spouts and bolts), guaranteed message processing, horizontal scalability, and fault tolerance. Storm integrates with queuing and database technologies including Apache Kafka and Apache Cassandra and is governed by the Apache Software Foundation.
features:
- description: At-least-once processing guarantees through ack/fail tracking mechanism.
  name: Guaranteed Message Processing
- description: Horizontally scalable stream processing topologies with configurable parallelism.
  name: Scalable Topologies
- description: High-level micro-batch processing abstraction with stateful streaming and exactly-once semantics.
  name: Trident API
- description: Distributed Remote Procedure Calls for synchronous distributed computation.
  name: DRPC
- description: Tumbling and sliding window processing over bounded time or count windows.
  name: Windowing Operations
- description: Topology components written in Java, Python, Ruby, and other languages via Multilang protocol.
  name: Multi-Language Support
finops:
- has_sources: false
  method: generated
  name: Apache Storm Finops
  primary_unit: request
  service_category: API
  slug: apache-storm-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-storm.png
integrations:
- description: Kafka Spout for consuming messages from Kafka topics as Storm data sources.
  name: Apache Kafka
- description: CassandraBolt for writing processed stream data to Cassandra.
  name: Apache Cassandra
- description: HiveBolt for streaming inserts into Apache Hive tables.
  name: Apache Hive
- description: Redis integration for stateful lookups and caching in Storm bolts.
  name: Redis
- description: ElasticsearchBolt for indexing stream data into Elasticsearch.
  name: Elasticsearch
layout: provider
modified: '2026-05-19'
name: Apache Storm
nav: Providers
network: true
overview: 'Apache Storm is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Cluster API, Drpc API, History API, and 5 more. Tagged areas include Distributed Computing, Event Processing, Real-Time, Stream Processing, and Open Source.


  The Apache Storm catalog on APIs.io includes 1 Spectral governance ruleset.


  Apache Storm''s developer surface includes documentation, developer portal, getting-started guide, release notes, support, engineering blog, and 15 more developer resources.'
plans:
- name: Apache Storm Plans Pricing
  plan_count: 3
  slug: apache-storm-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Apache Storm Rate Limits
  slug: apache-storm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Apache Storm API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: apache-storm-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: base
      contribution: 3.89
      facet: open_source
      score: 75.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.93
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
    developer_ergonomics: 44.2
    discoverability: 62.5
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 75.0
  previous_composite: 39.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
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
screenshot: https://apis.io/screenshots/apache-storm/apache-storm-2026-06-20T172147.png
security:
- kind: domain-security
  name: Apache Storm Domain Security
  slug: apache-storm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Storm Vulnerability Disclosure
  slug: apache-storm-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-storm
tags:
- Distributed Computing
- Event Processing
- Real-Time
- Stream Processing
- Open Source
use_cases:
- description: Continuous computation over live event streams for operational dashboards.
  name: Real-Time Analytics
- description: Real-time data transformation and enrichment pipelines.
  name: ETL Processing
- description: Online scoring of ML models against streaming feature data.
  name: Machine Learning Scoring
- description: Low-latency fraud detection rules applied to transaction streams.
  name: Fraud Detection
website: https://www.apache.org/
---
