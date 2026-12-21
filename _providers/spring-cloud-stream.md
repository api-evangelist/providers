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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.8
  scored_at: '2026-12-20'
api_count: 3
apis:
- description: Core programmatic API for building message-driven microservice applications. Provides functional programming model with java.util.function.Function, Consumer and Supplier bindings, binding lifecycle m
  name: Spring Cloud Stream Core API
  slug: spring-cloud-stream-core
- description: Apache Kafka binder for Spring Cloud Stream providing Kafka producer and consumer binding configuration, Kafka Streams support, partitioning, transaction management, error handling, and dead-letter qu
  name: Spring Cloud Stream Kafka Binder
  slug: spring-cloud-stream-kafka-binder
- description: RabbitMQ binder for Spring Cloud Stream providing AMQP-based messaging with support for exchanges, queues, routing keys, dead-letter exchanges, consumer groups, and AMQP transaction management.
  name: Spring Cloud Stream RabbitMQ Binder
  slug: spring-cloud-stream-rabbitmq-binder
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/spring-cloud-stream/plans/spring-cloud-stream-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spring-cloud-stream-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spring-cloud-stream/rate-limits/spring-cloud-stream-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spring-cloud-stream-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spring-cloud-stream/finops/spring-cloud-stream-finops.yml
  title: ''
  type: FinOps
  url: finops/spring-cloud-stream-finops.yml
- group: auth
  href: https://artifacts.apis.io/spring-cloud-stream/security/spring-cloud-stream-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spring-cloud-stream-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spring-cloud-stream/security/spring-cloud-stream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spring-cloud-stream-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spring.io/projects/spring-cloud-stream
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spring.io/spring-cloud-stream/docs/current/reference/html/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/spring-cloud/spring-cloud-stream
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spring-cloud
- group: company
  title: ''
  type: Blog
  url: https://spring.io/blog/category/cloud
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/spring-cloud-stream
- group: operate
  title: ''
  type: Support
  url: https://spring.io/support
- group: design
  href: https://artifacts.apis.io/spring-cloud-stream/vocabulary/spring-cloud-stream-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spring-cloud-stream-vocabulary.yml
created: '2024-01-01'
description: Spring Cloud Stream is a framework for building event-driven microservices connected with shared messaging systems. It provides a flexible programming model built on established Spring idioms and best practices, including support for persistent pub/sub semantics, consumer groups, and stateful partitions with Apache Kafka and RabbitMQ binders.
examples:
- key_count: 5
  name: Spring Cloud Stream Kafka Binding Example
  slug: spring-cloud-stream-kafka-binding-example
- key_count: 4
  name: Spring Cloud Stream Rabbitmq Binding Example
  slug: spring-cloud-stream-rabbitmq-binding-example
finops:
- has_sources: false
  method: generated
  name: Spring Cloud Stream Finops
  primary_unit: request
  service_category: API
  slug: spring-cloud-stream-finops
  template: true
image: https://spring.io/img/projects/spring-cloud.svg
json_schemas:
- name: Spring Cloud Stream Binding Configuration
  property_count: 1
  slug: spring-cloud-stream-binding
json_structures:
- name: Spring Cloud Stream Binding Structure
  property_count: 0
  slug: spring-cloud-stream-binding-structure
jsonld:
- class_count: 7
  name: Spring Cloud Stream Context
  property_count: 9
  slug: spring-cloud-stream-context
layout: provider
modified: '2026-05-02'
name: Spring Cloud Stream
nav: Providers
network: true
overview: 'Spring Cloud Stream is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Apache Kafka, AsyncAPI, Event-Driven, Java, and Messaging.


  The Spring Cloud Stream catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Spring Cloud Stream''s developer surface includes documentation, GitHub presence, engineering blog, Stack Overflow tag, support, and 8 more developer resources.'
plans:
- name: Spring Cloud Stream Plans Pricing
  plan_count: 3
  slug: spring-cloud-stream-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Spring Cloud Stream Rate Limits
  slug: spring-cloud-stream-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Spring Cloud Stream — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: spring-cloud-stream-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 29.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.42
  coverage:
    artifact_dirs: 13
    catalog_earned: 67.2
    catalog_earned_first_party: 0.0
    catalog_gap: 47.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 29.0
    developer_ergonomics: 32.6
    discoverability: 71.4
    operational_transparency: 35.7
  previous_composite: 29.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spring-cloud-stream/spring-cloud-stream-2026-06-20T194411.png
security:
- kind: domain-security
  name: Spring Cloud Stream Domain Security
  slug: spring-cloud-stream-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Spring Cloud Stream Vulnerability Disclosure
  slug: spring-cloud-stream-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: spring-cloud-stream
tags:
- Apache Kafka
- AsyncAPI
- Event-Driven
- Java
- Messaging
- Microservices
- RabbitMQ
- Spring Framework
- Stream Processing
website: https://spring.io/projects/spring-cloud-stream
---
