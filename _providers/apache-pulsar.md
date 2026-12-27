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
    event_surface_described: verified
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
  score: 17.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Apache Pulsar Agentic Access
  operation_count: 29
  slug: apache-pulsar-agentic-access
  summary_line: 29 operations · 13 acting
api_count: 1
apis:
- description: Pulsar messaging protocol for producing and consuming messages on topics, with support for multiple subscription types (Exclusive, Shared, Failover, Key_Shared), schema enforcement, and both persisten
  name: Apache Pulsar Messaging API
  slug: apache-pulsar-messaging-api
- baseURL: http://localhost:8080/admin/v2
  baseurl_source: declared
  description: The Brokers API from Apache Pulsar — 2 operation(s) for brokers.
  name: Apache Pulsar Brokers API
  phrasing_intents:
  - id: getActiveBrokers
    intent: List active brokers
    question: Which brokers are currently active in my Pulsar cluster?
  - id: healthCheck
    intent: Check broker health
    question: Is my Pulsar cluster healthy right now?
  phrasing_ops: 2
  slug: apache-pulsar-brokers-api
- baseURL: http://localhost:8080/admin/v2
  baseurl_source: declared
  description: The Clusters API from Apache Pulsar — 2 operation(s) for clusters.
  name: Apache Pulsar Clusters API
  phrasing_intents:
  - id: getClusters
    intent: List Pulsar clusters
    question: Which Pulsar clusters are configured in my deployment?
  - id: getCluster
    intent: Get a Pulsar cluster's configuration
    question: What service URL and broker URL does a given Pulsar cluster use?
  - id: updateCluster
    intent: Update a Pulsar cluster's configuration
    question: How do I change the service URL of an existing Pulsar cluster?
  - id: deleteCluster
    intent: Delete a Pulsar cluster
    question: How do I remove a cluster from my Pulsar deployment?
  phrasing_ops: 4
  slug: apache-pulsar-clusters-api
- baseURL: http://localhost:8080/admin/v2
  baseurl_source: declared
  description: The Functions API from Apache Pulsar — 3 operation(s) for functions.
  name: Apache Pulsar Functions API
  phrasing_intents:
  - id: listFunctions
    intent: List Pulsar Functions in a namespace
    question: Which Pulsar Functions are deployed in a tenant and namespace?
  - id: getFunctionInfo
    intent: Get a Pulsar Function's details
    question: What are the details of a deployed Pulsar Function?
  - id: deleteFunction
    intent: Delete a Pulsar Function
    question: How do I remove a Pulsar Function I no longer need?
  - id: getFunctionStatus
    intent: Get a Pulsar Function's status
    question: Is my Pulsar Function running and how many instances does it have?
  phrasing_ops: 4
  slug: apache-pulsar-functions-api
- baseURL: http://localhost:8080/admin/v2
  baseurl_source: declared
  description: The Namespaces API from Apache Pulsar — 3 operation(s) for namespaces.
  name: Apache Pulsar Namespaces API
  phrasing_intents:
  - id: getTenantNamespaces
    intent: List namespaces in a tenant
    question: Which namespaces exist under a tenant?
  - id: getNamespacePolicies
    intent: Get policies for a namespace
    question: What replication and retention policies apply to a namespace?
  - id: createNamespace
    intent: Create a namespace
    question: How do I create a new namespace for a tenant?
  - id: deleteNamespace
    intent: Delete a namespace
    question: How do I delete a namespace?
  - id: getRetention
    intent: Get a namespace's retention settings
    question: How long are messages retained in a namespace?
  - id: setRetention
    intent: Set a namespace's retention settings
    question: How do I change how long messages are retained in a namespace?
  phrasing_ops: 6
  slug: apache-pulsar-namespaces-api
- baseURL: http://localhost:8080/admin/v2
  baseurl_source: declared
  description: The Subscriptions API from Apache Pulsar — 2 operation(s) for subscriptions.
  name: Apache Pulsar Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List a topic's subscriptions
    question: Which subscriptions exist on a topic?
  - id: createSubscription
    intent: Create a subscription on a topic
    question: How do I create a new consumer group on a topic?
  - id: deleteSubscription
    intent: Delete a subscription from a topic
    question: How do I remove a consumer group from a topic?
  phrasing_ops: 3
  slug: apache-pulsar-subscriptions-api
- baseURL: http://localhost:8080/admin/v2
  baseurl_source: declared
  description: The Tenants API from Apache Pulsar — 2 operation(s) for tenants.
  name: Apache Pulsar Tenants API
  phrasing_intents:
  - id: getTenants
    intent: List all tenants
    question: Which tenants exist in my Pulsar cluster?
  - id: getTenantAdmin
    intent: Get a tenant's admin configuration
    question: What admin roles and allowed clusters does a tenant have?
  - id: createTenant
    intent: Create or update a tenant
    question: How do I create a new tenant with admin roles?
  - id: deleteTenant
    intent: Delete a tenant
    question: How do I delete a tenant?
  phrasing_ops: 4
  slug: apache-pulsar-tenants-api
- baseURL: http://localhost:8080/admin/v2
  baseurl_source: declared
  description: The Topics API from Apache Pulsar — 4 operation(s) for topics.
  name: Apache Pulsar Topics API
  phrasing_intents:
  - id: listPersistentTopics
    intent: List persistent topics in a namespace
    question: Which persistent topics exist in a tenant's namespace?
  - id: createNonPartitionedTopic
    intent: Create a non-partitioned topic
    question: How do I create a single non-partitioned topic?
  - id: deleteTopic
    intent: Delete a topic
    question: How do I delete a persistent topic?
  - id: getTopicStats
    intent: Get stats for a topic
    question: How many messages are queued on a topic?
  - id: getPartitionedTopicMetadata
    intent: Get partitioned topic metadata
    question: How many partitions does a partitioned topic have?
  - id: createPartitionedTopic
    intent: Create a partitioned topic
    question: How do I create a topic with many partitions?
  phrasing_ops: 6
  slug: apache-pulsar-topics-api
artifact_total: 65
asyncapis:
- description: 'Apache Pulsar is a cloud-native, multi-tenant, high-performance messaging and streaming platform. This spec describes the messaging patterns for producing and consuming messages on Pulsar topics with '
  name: Apache Pulsar Messaging API
  slug: pulsar-messaging
collections:
- collection_type: open
  name: Apache Pulsar Admin REST Brokers API
  slug: open-apache-pulsar-brokers-api
- collection_type: open
  name: Apache Pulsar Admin REST Brokers Clusters API
  slug: open-apache-pulsar-clusters-api
- collection_type: open
  name: Apache Pulsar Admin REST Brokers Functions API
  slug: open-apache-pulsar-functions-api
- collection_type: open
  name: Apache Pulsar Admin REST Brokers Namespaces API
  slug: open-apache-pulsar-namespaces-api
- collection_type: open
  name: Apache Pulsar Admin REST Brokers Subscriptions API
  slug: open-apache-pulsar-subscriptions-api
- collection_type: open
  name: Apache Pulsar Admin REST Brokers Tenants API
  slug: open-apache-pulsar-tenants-api
- collection_type: open
  name: Apache Pulsar Admin REST Brokers Topics API
  slug: open-apache-pulsar-topics-api
- collection_type: open
  name: Apache Pulsar Admin REST API
  slug: open-pulsar-admin
common:
- group: commercial
  href: https://artifacts.apis.io/apache-pulsar/plans/apache-pulsar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-pulsar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-pulsar/rate-limits/apache-pulsar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-pulsar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-pulsar/finops/apache-pulsar-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-pulsar-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: agent
  href: https://artifacts.apis.io/apache-pulsar/agentic-access/apache-pulsar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-pulsar-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-pulsar/security/apache-pulsar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-pulsar-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-pulsar/security/apache-pulsar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-pulsar-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/pulsar
- group: docs
  title: ''
  type: Documentation
  url: https://pulsar.apache.org/
- group: design
  href: https://artifacts.apis.io/apache-pulsar/rules/apache-pulsar-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-pulsar-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-pulsar/vocabulary/apache-pulsar-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-pulsar-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/apache-pulsar/json-ld/apache-pulsar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apache-pulsar-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://pulsar.apache.org/blog/rss.xml
- group: build
  title: ''
  type: Integrations
  url: https://pulsar.apache.org/ecosystem/
created: '2026-03-16'
description: Apache Pulsar is a cloud-native, distributed messaging and streaming platform that provides server-to-server messaging with multi-tenancy, high performance, and geo-replication. It combines messaging and stream processing in a single platform.
examples:
- key_count: 5
  name: Apache Pulsar Cluster Data Example
  slug: apache-pulsar-cluster-data-example
- key_count: 12
  name: Apache Pulsar Function Config Example
  slug: apache-pulsar-function-config-example
- key_count: 9
  name: Apache Pulsar Policies Example
  slug: apache-pulsar-policies-example
- key_count: 12
  name: Apache Pulsar Pulsar Message Example
  slug: apache-pulsar-pulsar-message-example
- key_count: 2
  name: Apache Pulsar Retention Policies Example
  slug: apache-pulsar-retention-policies-example
- key_count: 2
  name: Apache Pulsar Tenant Info Example
  slug: apache-pulsar-tenant-info-example
- key_count: 9
  name: Apache Pulsar Topic Stats Example
  slug: apache-pulsar-topic-stats-example
features:
- description: Native multi-tenancy with tenant and namespace isolation
  name: Multi-Tenancy
- description: Durable message storage with Apache BookKeeper
  name: Persistent Messaging
- description: Built-in geo-replication across data centers and clouds
  name: Geo-Replication
- description: Lightweight serverless compute natively integrated with messaging
  name: Pulsar Functions
- description: Offload old data to object storage (S3, GCS) for cost efficiency
  name: Tiered Storage
- description: Built-in schema registry for producers and consumers
  name: Schema Registry
- description: Exclusive, Shared, Failover, and Key_Shared subscription modes
  name: Multiple Subscription Types
finops:
- has_sources: false
  method: generated
  name: Apache Pulsar Finops
  primary_unit: request
  service_category: API
  slug: apache-pulsar-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-pulsar.png
integrations:
- description: Pulsar connector for Flink stream processing
  name: Apache Flink
- description: Spark Streaming integration via Pulsar connector
  name: Apache Spark
- description: Kafka-compatible protocol support for migration
  name: Apache Kafka
- description: Native Kubernetes deployment via Helm charts
  name: Kubernetes
- description: Built-in metrics exposed to Prometheus and Grafana
  name: Grafana
json_schemas:
- name: ClusterData
  property_count: 5
  slug: apache-pulsar-cluster-data
- name: FunctionConfig
  property_count: 12
  slug: apache-pulsar-function-config
- name: Policies
  property_count: 9
  slug: apache-pulsar-policies
- name: PulsarMessage
  property_count: 12
  slug: apache-pulsar-pulsar-message
- name: RetentionPolicies
  property_count: 2
  slug: apache-pulsar-retention-policies
- name: TenantInfo
  property_count: 2
  slug: apache-pulsar-tenant-info
- name: TopicStats
  property_count: 9
  slug: apache-pulsar-topic-stats
- name: Apache Pulsar Message
  property_count: 12
  slug: pulsar-message
json_structures:
- name: Apache Pulsar Cluster Data Structure
  property_count: 5
  slug: apache-pulsar-cluster-data-structure
- name: Apache Pulsar Function Config Structure
  property_count: 12
  slug: apache-pulsar-function-config-structure
- name: Apache Pulsar Policies Structure
  property_count: 9
  slug: apache-pulsar-policies-structure
- name: Apache Pulsar Pulsar Message Structure
  property_count: 12
  slug: apache-pulsar-pulsar-message-structure
- name: Apache Pulsar Retention Policies Structure
  property_count: 2
  slug: apache-pulsar-retention-policies-structure
- name: Apache Pulsar Tenant Info Structure
  property_count: 2
  slug: apache-pulsar-tenant-info-structure
- name: Apache Pulsar Topic Stats Structure
  property_count: 9
  slug: apache-pulsar-topic-stats-structure
jsonld:
- class_count: 7
  name: Apache Pulsar Context
  property_count: 51
  slug: apache-pulsar-context
layout: provider
modified: '2026-05-19'
name: Apache Pulsar
nav: Providers
network: true
overview: 'Apache Pulsar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Messaging API, Brokers API, Clusters API, and 5 more. Tagged areas include Cloud-Native, Messaging, Multi-Tenant, Pub/Sub, and Streaming.


  The Apache Pulsar catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Apache Pulsar''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Apache Pulsar Plans Pricing
  plan_count: 3
  slug: apache-pulsar-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Apache Pulsar Rate Limits
  slug: apache-pulsar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 30
  extends:
  - spectral:asyncapi
  name: Apache Pulsar — asyncapi rules
  rule_count: 3
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 3
  slug: apache-pulsar-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache Pulsar — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-pulsar-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Apache Pulsar API Rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: apache-pulsar-spectral-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 29.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.52
  coverage:
    artifact_dirs: 21
    catalog_earned: 63.4
    catalog_earned_first_party: 0.0
    catalog_gap: 51.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 55.5
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 21.4
  previous_composite: 31.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
    score: 22.2
screenshot: https://apis.io/screenshots/apache-pulsar/apache-pulsar-2026-06-20T172138.png
security:
- kind: domain-security
  name: Apache Pulsar Domain Security
  slug: apache-pulsar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Pulsar Vulnerability Disclosure
  slug: apache-pulsar-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-pulsar
tags:
- Cloud-Native
- Messaging
- Multi-Tenant
- Pub/Sub
- Streaming
- Apache
- Open Source
- Real-Time
use_cases:
- description: Stream events between microservices with guaranteed delivery
  name: Real-Time Event Streaming
- description: Use Shared subscription as a traditional message queue
  name: Message Queue
- description: Store and replay event streams for event-driven architectures
  name: Event Sourcing
- description: Ingest high-volume IoT telemetry into Pulsar topics
  name: IoT Data Ingestion
website: https://www.apache.org/
---
