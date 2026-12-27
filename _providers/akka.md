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
    agent_skills: partial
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
    openapi_examples: partial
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
  score: 21.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Akka Agentic Access
  operation_count: 7
  slug: akka-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- description: Akka HTTP is a full HTTP stack (client and server-side) built on Akka actors and streams. It provides a routing DSL for building REST and WebSocket services, with built-in JSON marshalling, TLS suppor
  name: Akka HTTP
  slug: akka-http
- description: Akka Streams is a library to process and transfer a sequence of elements using bounded buffer space, implementing the Reactive Streams specification for asynchronous stream processing with non-blockin
  name: Akka Streams
  slug: akka-streams
- description: Akka gRPC provides support for building streaming gRPC servers and clients on top of Akka Streams, with code generation from protobuf definitions for both Java and Scala.
  name: Akka gRPC
  slug: akka-grpc
- baseURL: http://localhost:8558
  baseurl_source: spec
  description: Cluster bootstrap discovery endpoints.
  name: Akka Bootstrap API
  slug: akka-bootstrap-api
- baseURL: http://localhost:8558
  baseurl_source: spec
  description: Cluster membership management endpoints.
  name: Akka Cluster API
  slug: akka-cluster-api
- baseURL: http://localhost:8558
  baseurl_source: spec
  description: Health check endpoints for liveness and readiness probes.
  name: Akka Health API
  slug: akka-health-api
artifact_total: 39
collections:
- collection_type: open
  name: Akka Management Bootstrap API
  slug: open-akka-bootstrap-api
- collection_type: open
  name: Akka Management Bootstrap Cluster API
  slug: open-akka-cluster-api
- collection_type: open
  name: Akka Management Bootstrap Health API
  slug: open-akka-health-api
- collection_type: open
  name: Akka Management API
  slug: open-akka-management
common:
- group: commercial
  href: https://artifacts.apis.io/akka/plans/akka-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/akka-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/akka/rate-limits/akka-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/akka-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/akka/finops/akka-finops.yml
  title: ''
  type: FinOps
  url: finops/akka-finops.yml
- group: agent
  href: https://artifacts.apis.io/akka/agentic-access/akka-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/akka-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/akka/security/akka-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/akka-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/akka/security/akka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akka-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/akka-io
- group: company
  title: ''
  type: Website
  url: https://akka.io/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.akka.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.akka.io/libraries/akka/current/typed/guide/introduction.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/akka
- group: company
  title: ''
  type: Blog
  url: https://akka.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://akka.io/pricing/
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/akka/refs/heads/main/json-schema/akka-config.json
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/akka/refs/heads/main/rules/akka-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/akka/refs/heads/main/vocabulary/akka-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://akka.io/partners
- group: agent
  title: ''
  type: LlmsText
  url: https://akka.io/llms.txt
- group: other
  href: https://artifacts.apis.io/akka/compliance/akka-compliance.yml
  title: ''
  type: Attestations
  url: compliance/akka-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/akka/ai-marketplace
created: '2026-03-26'
description: Akka is a toolkit and runtime for building highly concurrent, distributed, and resilient message-driven applications on the JVM using the actor model for Java and Scala. Maintained by Lightbend, Akka provides a comprehensive set of libraries including actors, HTTP, streams, cluster, persistence, and gRPC for building reactive, microservice-based architectures.
examples:
- key_count: 1
  name: Akka Config Example
  slug: akka-config-example
- key_count: 4
  name: Akka Management Clustermember Example
  slug: akka-management-clustermember-example
- key_count: 5
  name: Akka Management Clustermembers Example
  slug: akka-management-clustermembers-example
features:
- description: Lightweight concurrent entities (actors) that communicate via asynchronous message passing, enabling high-throughput distributed computation.
  name: Actor Model
- description: Distributes actors across a cluster and automatically rebalances them when nodes join or leave the cluster.
  name: Cluster Sharding
- description: Durable actor state through event sourcing with pluggable journal backends (Cassandra, PostgreSQL, DynamoDB, etc.).
  name: Persistence and Event Sourcing
- description: Conflict-free replicated data types (CRDTs) for sharing data across cluster nodes without coordination overhead.
  name: Distributed Data
- description: Full HTTP/1.1 and HTTP/2 server and client stack with routing DSL, JSON support, and WebSocket upgrades.
  name: HTTP and WebSocket
- description: Backpressure-aware stream processing compliant with the Reactive Streams specification, integrating with RxJava, Project Reactor, and others.
  name: Reactive Streams
finops:
- has_sources: true
  method: generated
  name: Akka Finops
  primary_unit: ''
  service_category: Application Platform
  slug: akka-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/akka.png
integrations:
- description: Alpakka Kafka connector for consuming and producing Kafka messages
  name: Apache Kafka
- description: Alpakka Cassandra connector and Akka Persistence journal
  name: Cassandra
- description: Alpakka connectors for S3, SQS, SNS, DynamoDB, and other AWS services
  name: AWS
- description: Akka gRPC for code generation from protobuf and streaming gRPC services
  name: gRPC
- description: Integration with Spring Boot for mixed Akka and Spring applications
  name: Spring Boot
json_schemas:
- name: Akka Configuration
  property_count: 1
  slug: akka-config
json_structures:
- name: Akka Config Structure
  property_count: 1
  slug: akka-config-structure
jsonld:
- class_count: 2
  name: Akka Context
  property_count: 7
  slug: akka-context
layout: provider
modified: '2026-05-19'
name: Akka
nav: Providers
network: true
overview: 'Akka publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Bootstrap API, Cluster API, Health API, and 3 more. Tagged areas include Actor Model, Distributed Systems, Framework, Java, and Microservices.


  The Akka catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Akka''s developer surface includes documentation, getting-started guide, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Akka Plans Pricing
  plan_count: 6
  slug: akka-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: Akka Rate Limits
  slug: akka-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Akka — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: akka-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Akka API Rules
  rule_count: 16
  severity_counts:
    error: 7
    hint: 0
    info: 2
    warn: 7
  slug: akka-spectral-rules
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.24
  coverage:
    artifact_dirs: 21
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 47.5
    developer_ergonomics: 29.5
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 31.2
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
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/akka/akka-2026-06-20T171452.png
security:
- kind: domain-security
  name: Akka Domain Security
  slug: akka-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Akka Trust Center
  slug: akka-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27018, PCI DSS, HIPAA, GDPR
slug: akka
tags:
- Actor Model
- Distributed Systems
- Framework
- Java
- Microservices
- Reactive
- Scala
use_cases:
- description: Teams build resilient, location-transparent microservices using Akka actors and HTTP with built-in backpressure and supervision.
  name: Microservices
- description: Organizations process high-throughput event streams using Akka Streams with exactly-once processing guarantees.
  name: Real-Time Data Processing
- description: Applications maintain distributed mutable state using cluster sharding and distributed data without external coordination systems.
  name: Distributed State Management
- description: Systems implement event sourcing and CQRS patterns using Akka Persistence with pluggable journal backends.
  name: Event Sourcing
website: https://akka.io/
---
