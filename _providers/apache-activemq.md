---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Apache ActiveMQ Agentic Access
  operation_count: 5
  slug: apache-activemq-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 4
apis:
- description: The Jolokia JMX-HTTP bridge API provides HTTP access to JMX metrics and management operations for the ActiveMQ broker, enabling monitoring of broker health, queue depths, consumer counts, and other op
  name: Apache ActiveMQ Jolokia Management API
  slug: apache-activemq-jolokia-api
- description: The ActiveMQ Classic broker provides high-performance asynchronous messaging through multiple protocol interfaces including OpenWire, AMQP, STOMP, and MQTT. It includes a web-based management console,
  name: Apache ActiveMQ Broker
  slug: apache-activemq-broker
- baseURL: http://localhost:8161/api/message
  baseurl_source: declared
  description: Jolokia JMX-HTTP bridge for broker monitoring and management.
  name: Apache ActiveMQ Management API
  slug: apache-activemq-management-api
- baseURL: http://localhost:8161/api/message
  baseurl_source: declared
  description: Operations for producing and consuming messages from queues and topics.
  name: Apache ActiveMQ Messages API
  slug: apache-activemq-messages-api
artifact_total: 45
collections:
- collection_type: open
  name: Apache ActiveMQ REST Management API
  slug: open-apache-activemq-management-api
- collection_type: open
  name: Apache ActiveMQ REST Management Messages API
  slug: open-apache-activemq-messages-api
common:
- group: commercial
  href: https://artifacts.apis.io/apache-activemq/plans/apache-activemq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-activemq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-activemq/rate-limits/apache-activemq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-activemq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-activemq/finops/apache-activemq-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-activemq-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/activemq/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apache/activemq/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/activemq/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/activemq/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/apache-activemq/agentic-access/apache-activemq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-activemq-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-activemq/security/apache-activemq-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-activemq-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-activemq/security/apache-activemq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-activemq-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apache-activemq/authentication/apache-activemq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apache-activemq-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/activemq
- group: docs
  title: ''
  type: Documentation
  url: https://activemq.apache.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://activemq.apache.org/components/classic/documentation/getting-started
- group: operate
  title: ''
  type: FAQ
  url: https://activemq.apache.org/faq
- group: operate
  title: ''
  type: Support
  url: https://activemq.apache.org/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
- group: operate
  title: ''
  type: ChangeLog
  url: https://activemq.apache.org/components/classic/download
- group: design
  href: https://artifacts.apis.io/apache-activemq/rules/apache-activemq-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-activemq-spectral-rules.yml
- group: docs
  href: https://artifacts.apis.io/apache-activemq/json-schema/rest-jolokia-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/rest-jolokia-response-schema.json
- group: docs
  href: https://artifacts.apis.io/apache-activemq/json-schema/rest-jolokia-error-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/rest-jolokia-error-schema.json
- group: design
  href: https://artifacts.apis.io/apache-activemq/json-ld/apache-activemq-rest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apache-activemq-rest-context.jsonld
- group: design
  href: https://artifacts.apis.io/apache-activemq/vocabulary/apache-activemq-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-activemq-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/apache-activemq/terms/apache-activemq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-activemq-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-activemq/data-license/apache-activemq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-activemq-data-license.yml
created: '2026-03-16'
description: Apache ActiveMQ is an open-source, high-performance message broker written in Java, developed by the Apache Software Foundation. It implements the Jakarta Messaging (JMS) API and supports multiple messaging protocols including AMQP, STOMP, MQTT, OpenWire, and HTTP/WebSocket, enabling reliable asynchronous messaging between distributed applications and microservices. ActiveMQ provides features such as network of brokers, message persistence (KahaDB, JDBC), high availability, message scheduling, and a web console with REST and Jolokia management APIs.
examples:
- key_count: 4
  name: Rest Jolokia Error Example
  slug: rest-jolokia-error-example
- key_count: 4
  name: Rest Jolokia Response Example
  slug: rest-jolokia-response-example
features:
- description: Supports AMQP, STOMP, MQTT, OpenWire, JMS, Jakarta Messaging, HTTP, and WebSocket protocols for broad client compatibility.
  name: Multi-Protocol Support
- description: Provides KahaDB and JDBC-based message persistence options to ensure message durability across broker restarts.
  name: Message Persistence
- description: Enables distributed messaging topologies by linking multiple brokers in a network for load balancing and failover.
  name: Network of Brokers
- description: Supports shared storage and master-slave configurations for high availability deployments.
  name: High Availability
- description: Built-in message scheduling capabilities allow delayed or recurring message delivery.
  name: Message Scheduling
- description: HTTP-based REST API for producing and consuming messages from queues and topics without native JMS clients.
  name: REST Messaging API
- description: JMX-over-HTTP bridge via Jolokia for broker monitoring and management.
  name: Jolokia Management API
- description: HTML5 web-based management console accessible at /admin for queue and topic management, subscriber monitoring, and message browsing.
  name: Web Console
- description: Official Docker image apache/activemq-classic available on Docker Hub for containerized deployments.
  name: Docker Support
- description: ActiveMQ can be embedded directly into Java applications for in-process messaging.
  name: Embeddable Broker
finops:
- has_sources: false
  method: generated
  name: Apache ActiveMQ Finops
  primary_unit: request
  service_category: API
  slug: apache-activemq-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-activemq.png
integrations:
- description: Deep integration with Spring and Spring Boot via spring-boot-starter-activemq.
  name: Spring Framework
- description: Native Apache Camel ActiveMQ component for enterprise integration patterns.
  name: Apache Camel
- description: Official Docker Hub image apache/activemq-classic for containerized deployments.
  name: Docker
- description: Deployable on Kubernetes using the official Docker image and StatefulSets.
  name: Kubernetes
- description: HTML5 management console integration via hawtio for advanced broker management.
  name: Hawtio
- description: Operational monitoring integration with RHQ for enterprise monitoring.
  name: RHQ
- description: OSGi integration with Apache Karaf for modular enterprise deployments.
  name: Apache Karaf
json_schemas:
- name: JolokiaError
  property_count: 4
  slug: rest-jolokia-error
- name: JolokiaResponse
  property_count: 4
  slug: rest-jolokia-response
json_structures:
- name: Rest Jolokia Error Structure
  property_count: 4
  slug: rest-jolokia-error-structure
- name: Rest Jolokia Response Structure
  property_count: 4
  slug: rest-jolokia-response-structure
jsonld:
- class_count: 2
  name: Apache Activemq Rest Context
  property_count: 6
  slug: apache-activemq-rest-context
layout: provider
modified: '2026-05-19'
name: Apache ActiveMQ
nav: Providers
network: true
overview: 'Apache ActiveMQ is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Management API, Messages API, and 2 more. Tagged areas include AMQP, Apache, Java, JMS, and Message Broker.


  The Apache ActiveMQ catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache ActiveMQ''s developer surface includes authentication, documentation, getting-started guide, FAQ, support, changelog, and 22 more developer resources.'
plans:
- name: Apache ActiveMQ Plans Pricing
  plan_count: 3
  slug: apache-activemq-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Apache ActiveMQ Rate Limits
  slug: apache-activemq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache ActiveMQ — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: apache-activemq-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Apache ActiveMQ API Rules
  rule_count: 26
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 16
  slug: apache-activemq-spectral-rules
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    - against: base
      contribution: 4.41
      facet: open_source
      score: 75.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.72
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 27.3
    contract_quality: 20.0
    developer_ergonomics: 37.2
    discoverability: 62.5
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 75.0
  previous_composite: 36.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 100.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apache-activemq/apache-activemq-2026-06-20T172037.png
security:
- kind: authentication
  name: Apache ActiveMQ Authentication
  slug: apache-activemq-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Apache ActiveMQ Domain Security
  slug: apache-activemq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache ActiveMQ Vulnerability Disclosure
  slug: apache-activemq-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-activemq
tags:
- AMQP
- Apache
- Java
- JMS
- Message Broker
- Messaging
- MQTT
- Open Source
- STOMP
use_cases:
- description: Decouple microservices using asynchronous message queues and topics for event-driven architectures.
  name: Microservices Messaging
- description: Connect disparate enterprise systems and applications using standard messaging protocols.
  name: Enterprise Integration
- description: Use MQTT protocol support for IoT device communication and telemetry data pipelines.
  name: IoT Messaging
- description: Distribute work items across consumer pools using competing consumers on queues.
  name: Workload Distribution
- description: Publish events to topics and fan out to multiple subscriber applications.
  name: Event Streaming
- description: Bridge legacy JMS-based applications with modern services using OpenWire and JMS API support.
  name: Legacy JMS Integration
website: https://www.apache.org/
---
