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
- acting_count: 6
  human_in_the_loop: 0
  name: Apache RocketMQ Agentic Access
  operation_count: 10
  slug: apache-rocketmq-agentic-access
  summary_line: 10 operations · 6 acting
api_count: 1
apis:
- baseURL: https://rocketmq.example.com/api/v1
  baseurl_source: spec
  description: The Brokers API from Apache RocketMQ — 1 operation(s) for brokers.
  name: Apache RocketMQ Brokers API
  slug: apache-rocketmq-brokers-api
- baseURL: https://rocketmq.example.com/api/v1
  baseurl_source: spec
  description: The Messages API from Apache RocketMQ — 3 operation(s) for messages.
  name: Apache RocketMQ Messages API
  slug: apache-rocketmq-messages-api
- baseURL: https://rocketmq.example.com/api/v1
  baseurl_source: spec
  description: The Topics API from Apache RocketMQ — 2 operation(s) for topics.
  name: Apache RocketMQ Topics API
  slug: apache-rocketmq-topics-api
- baseURL: https://rocketmq.example.com/api/v1
  baseurl_source: spec
  description: The Consumer Groups API from Apache RocketMQ — 1 operation(s) for consumer groups.
  name: Apache RocketMQ Consumer Groups API
  slug: apache-rocketmq-consumer-groups-api
artifact_total: 74
collections:
- collection_type: open
  name: Apache RocketMQ REST Brokers API
  slug: open-apache-rocketmq-brokers-api
- collection_type: open
  name: Apache RocketMQ REST Brokers ConsumerGroups API
  slug: open-apache-rocketmq-consumergroups-api
- collection_type: open
  name: Apache RocketMQ REST Brokers Messages API
  slug: open-apache-rocketmq-messages-api
- collection_type: open
  name: Apache RocketMQ REST Brokers Topics API
  slug: open-apache-rocketmq-topics-api
common:
- group: commercial
  href: https://artifacts.apis.io/apache-rocketmq/plans/apache-rocketmq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-rocketmq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-rocketmq/rate-limits/apache-rocketmq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-rocketmq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-rocketmq/finops/apache-rocketmq-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-rocketmq-finops.yml
- group: company
  title: ''
  type: Website
  url: https://apache.org
- group: agent
  href: https://artifacts.apis.io/apache-rocketmq/agentic-access/apache-rocketmq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-rocketmq-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-rocketmq/security/apache-rocketmq-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-rocketmq-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-rocketmq/security/apache-rocketmq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-rocketmq-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/rocketmq
- group: docs
  title: ''
  type: Documentation
  url: https://rocketmq.apache.org/
- group: design
  href: https://artifacts.apis.io/apache-rocketmq/rules/apache-rocketmq-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-rocketmq-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-rocketmq/vocabulary/apache-rocketmq-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-rocketmq-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/apache-rocketmq/json-ld/apache-rocketmq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apache-rocketmq-context.jsonld
created: '2026-03-16'
description: Apache RocketMQ is a distributed messaging and streaming platform with low latency, high performance, and reliability. It provides trillion-level message capacity with rich message types including normal, transactional, delayed, and ordered messages.
examples:
- key_count: 3
  name: Apache RocketMQ Ack Request Example
  slug: apache-rocketmq-ack-request-example
- key_count: 5
  name: Apache RocketMQ Broker Example
  slug: apache-rocketmq-broker-example
- key_count: 1
  name: Apache RocketMQ Broker List Example
  slug: apache-rocketmq-broker-list-example
- key_count: 4
  name: Apache RocketMQ Consumer Group Example
  slug: apache-rocketmq-consumer-group-example
- key_count: 2
  name: Apache RocketMQ Consumer Group List Example
  slug: apache-rocketmq-consumer-group-list-example
- key_count: 3
  name: Apache RocketMQ Consumer Group Request Example
  slug: apache-rocketmq-consumer-group-request-example
- key_count: 8
  name: Apache RocketMQ Message Example
  slug: apache-rocketmq-message-example
- key_count: 6
  name: Apache RocketMQ Message Request Example
  slug: apache-rocketmq-message-request-example
- key_count: 4
  name: Apache RocketMQ Receive Request Example
  slug: apache-rocketmq-receive-request-example
- key_count: 1
  name: Apache RocketMQ Receive Result Example
  slug: apache-rocketmq-receive-result-example
- key_count: 5
  name: Apache RocketMQ Send Result Example
  slug: apache-rocketmq-send-result-example
- key_count: 5
  name: Apache RocketMQ Topic Example
  slug: apache-rocketmq-topic-example
- key_count: 2
  name: Apache RocketMQ Topic List Example
  slug: apache-rocketmq-topic-list-example
- key_count: 4
  name: Apache RocketMQ Topic Request Example
  slug: apache-rocketmq-topic-request-example
features:
- description: Billion-level message throughput with low latency
  name: High Throughput
- description: Normal, ordered, delayed, transactional, and batch messages
  name: Multiple Message Types
- description: Server-side tag and SQL expression filtering
  name: Message Filtering
- description: Transactional messages for exactly-once delivery
  name: Exactly-Once Semantics
- description: Schedule messages with configurable delay levels
  name: Delayed Messages
- description: Automatic dead letter queue for failed messages
  name: Dead Letter Queue
- description: End-to-end message tracing for debugging and monitoring
  name: Message Tracing
finops:
- has_sources: false
  method: generated
  name: Apache RocketMQ Finops
  primary_unit: request
  service_category: API
  slug: apache-rocketmq-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-rocketmq.png
integrations:
- description: RocketMQ Spring Boot starter for easy integration
  name: Spring Boot
- description: Flink connector for stream processing from RocketMQ
  name: Apache Flink
- description: Spark Streaming connector for RocketMQ
  name: Apache Spark
- description: RocketMQ Operator for Kubernetes-native deployment
  name: Kubernetes
json_schemas:
- name: AckRequest
  property_count: 3
  slug: apache-rocketmq-ack-request
- name: BrokerList
  property_count: 1
  slug: apache-rocketmq-broker-list
- name: Broker
  property_count: 5
  slug: apache-rocketmq-broker
- name: ConsumerGroupList
  property_count: 2
  slug: apache-rocketmq-consumer-group-list
- name: ConsumerGroupRequest
  property_count: 3
  slug: apache-rocketmq-consumer-group-request
- name: ConsumerGroup
  property_count: 4
  slug: apache-rocketmq-consumer-group
- name: MessageRequest
  property_count: 6
  slug: apache-rocketmq-message-request
- name: Message
  property_count: 8
  slug: apache-rocketmq-message
- name: ReceiveRequest
  property_count: 4
  slug: apache-rocketmq-receive-request
- name: ReceiveResult
  property_count: 1
  slug: apache-rocketmq-receive-result
- name: SendResult
  property_count: 5
  slug: apache-rocketmq-send-result
- name: TopicList
  property_count: 2
  slug: apache-rocketmq-topic-list
- name: TopicRequest
  property_count: 4
  slug: apache-rocketmq-topic-request
- name: Topic
  property_count: 5
  slug: apache-rocketmq-topic
json_structures:
- name: Apache RocketMQ Ack Request Structure
  property_count: 3
  slug: apache-rocketmq-ack-request-structure
- name: Apache RocketMQ Broker List Structure
  property_count: 1
  slug: apache-rocketmq-broker-list-structure
- name: Apache RocketMQ Broker Structure
  property_count: 5
  slug: apache-rocketmq-broker-structure
- name: Apache RocketMQ Consumer Group List Structure
  property_count: 2
  slug: apache-rocketmq-consumer-group-list-structure
- name: Apache RocketMQ Consumer Group Request Structure
  property_count: 3
  slug: apache-rocketmq-consumer-group-request-structure
- name: Apache RocketMQ Consumer Group Structure
  property_count: 4
  slug: apache-rocketmq-consumer-group-structure
- name: Apache RocketMQ Message Request Structure
  property_count: 6
  slug: apache-rocketmq-message-request-structure
- name: Apache RocketMQ Message Structure
  property_count: 8
  slug: apache-rocketmq-message-structure
- name: Apache RocketMQ Receive Request Structure
  property_count: 4
  slug: apache-rocketmq-receive-request-structure
- name: Apache RocketMQ Receive Result Structure
  property_count: 1
  slug: apache-rocketmq-receive-result-structure
- name: Apache RocketMQ Send Result Structure
  property_count: 5
  slug: apache-rocketmq-send-result-structure
- name: Apache RocketMQ Topic List Structure
  property_count: 2
  slug: apache-rocketmq-topic-list-structure
- name: Apache RocketMQ Topic Request Structure
  property_count: 4
  slug: apache-rocketmq-topic-request-structure
- name: Apache RocketMQ Topic Structure
  property_count: 5
  slug: apache-rocketmq-topic-structure
jsonld:
- class_count: 14
  name: Apache Rocketmq Context
  property_count: 34
  slug: apache-rocketmq-context
layout: provider
modified: '2026-09-16'
name: Apache RocketMQ
nav: Providers
network: true
overview: 'Apache RocketMQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Brokers API, Messages API, Topics API, and 1 more. Tagged areas include Cloud-Native, Messaging, Message Queue, Pub/Sub, and Streaming.


  The Apache RocketMQ catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache RocketMQ''s developer surface includes documentation and 11 more developer resources.'
plans:
- name: Apache RocketMQ Plans Pricing
  plan_count: 3
  slug: apache-rocketmq-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Apache RocketMQ Rate Limits
  slug: apache-rocketmq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache RocketMQ — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-rocketmq-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Apache RocketMQ API Rules
  rule_count: 12
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 6
  slug: apache-rocketmq-spectral-rules
score:
  band: thin
  composite: 28.1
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
    base: 28.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.12
  coverage:
    artifact_dirs: 18
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 52.6
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 21.4
  previous_composite: 28.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
screenshot: https://apis.io/screenshots/apache-rocketmq/apache-rocketmq-2026-06-20T172138.png
security:
- kind: domain-security
  name: Apache RocketMQ Domain Security
  slug: apache-rocketmq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache RocketMQ Vulnerability Disclosure
  slug: apache-rocketmq-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-rocketmq
tags:
- Cloud-Native
- Messaging
- Message Queue
- Pub/Sub
- Streaming
- Apache
- Open Source
use_cases:
- description: Ensure ordered processing of e-commerce order events
  name: Order Processing
- description: Decouple microservices with reliable asynchronous messaging
  name: Event-Driven Microservices
- description: Aggregate application logs from distributed services
  name: Log Aggregation
- description: Reliable transactional messaging for financial systems
  name: Financial Transactions
website: https://apache.org
---
