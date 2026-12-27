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
api_count: 7
apis:
- description: The core toolkit for building reactive, event-driven applications on the JVM. Provides the event loop, verticle deployment, event bus, HTTP server and client, TCP/UDP networking, and the fundamental a
  name: Vert.x Core
  slug: vert-x-core
- description: A set of building blocks for building web applications and RESTful HTTP microservices with Vert.x. Provides routing, request handling, session management, template engine support, and WebSocket handli
  name: Vert.x Web
  slug: vertx-web
- description: Vert.x OpenAPI provides OpenAPI 3.1 specification support for Vert.x, enabling contract-driven API development with automatic request/response validation, routing, and API specification serving for Ve
  name: Vert.x OpenAPI
  slug: vertx-openapi
- description: A Vert.x-native gRPC implementation providing a reactive, non-blocking gRPC client and server built on top of Vert.x HTTP/2. Supports protobuf service definitions with Vert.x Future and stream-based A
  name: Vert.x gRPC
  slug: vertx-grpc
- description: 'A high-performance reactive SQL client for Vert.x supporting PostgreSQL, MySQL, Microsoft SQL Server, IBM DB2, and Oracle databases. Provides a non-blocking, fully reactive API for executing queries, '
  name: Vert.x SQL Client
  slug: vertx-sql-client
- description: Authentication and authorization support for Vert.x applications. Provides JWT, OAuth2, JDBC, MongoDB, and WebAuthn/FIDO2 authentication providers with a unified async security API that integrates wit
  name: Vert.x Auth
  slug: vertx-auth
- description: 'A Vert.x component for implementing health check endpoints for Kubernetes liveness and readiness probes. Provides a composable health procedure mechanism that aggregates multiple health checks into a '
  name: Vert.x Health Check
  slug: vertx-health-check
artifact_total: 45
common:
- group: commercial
  href: https://artifacts.apis.io/vert-x/plans/vert-x-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vert-x-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vert-x/rate-limits/vert-x-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vert-x-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vert-x/finops/vert-x-finops.yml
  title: ''
  type: FinOps
  url: finops/vert-x-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/eclipse-vertx/vert.x/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/eclipse-vertx/vert.x/blob/master/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/vert-x/security/vert-x-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vert-x-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vert-x/security/vert-x-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vert-x-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vertx.io/
- group: docs
  title: ''
  type: Documentation
  url: https://vertx.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://vertx.io/get-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eclipse-vertx
- group: company
  title: ''
  type: Blog
  url: https://vertx.io/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eclipse.org/legal/privacy.php
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eclipse.org/legal/termsofuse.php
- group: commercial
  title: ''
  type: License
  url: https://www.eclipse.org/legal/epl-2.0/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/eclipse-vertx/vert.x/blob/master/CHANGELOG.adoc
- group: other
  title: ''
  type: MavenCentral
  url: https://central.sonatype.com/search?q=io.vertx
- group: operate
  title: ''
  type: Forums
  url: https://groups.google.com/forum/#!forum/vertx
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/vert.x
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/vert-x/refs/heads/main/vocabulary/vert-x-vocabulary.yaml
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/vert-x/refs/heads/main/rules/vert-x-spectral-rules.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/vert-x/refs/heads/main/json-ld/vert-x-context.jsonld
created: '2026-03-26'
description: Eclipse Vert.x is a toolkit for building reactive applications on the JVM, providing support for multiple languages including Java, JavaScript, Groovy, Ruby, and Kotlin with an event-driven, non-blocking architecture. Part of the Eclipse Foundation under the Eclipse Public License 2.0. Vert.x follows a polyglot, unopinionated model allowing developers to build microservices, web applications, IoT backends, and event-driven systems with high concurrency using a small memory footprint.
examples:
- key_count: 13
  name: Vertx Config Example
  slug: vertx-config-example
- key_count: 2
  name: Vertx Deployment Descriptor Example
  slug: vertx-deployment-descriptor-example
- key_count: 3
  name: Vertx Health Check Example
  slug: vertx-health-check-example
features:
- description: Non-blocking event loop model with verticles for concurrent request handling without traditional threading overhead.
  name: Event-Driven Architecture
- description: Write Vert.x applications in Java, JavaScript, Groovy, Kotlin, Scala, and Ruby on the same JVM platform.
  name: Polyglot Support
- description: Distributed message-passing backbone enabling communication between verticles across nodes in a cluster.
  name: Event Bus
- description: High-performance HTTP/1.1 and HTTP/2 server and client with WebSocket, SSE, and gRPC support.
  name: Reactive HTTP Client and Server
- description: Automatic request and response validation against OpenAPI 3.1 specifications using vertx-openapi.
  name: OpenAPI Contract Validation
- description: Non-blocking, fully reactive SQL clients for PostgreSQL, MySQL, MSSQL, DB2, and Oracle.
  name: Reactive SQL Clients
- description: Pluggable security providers for JWT, OAuth2, JDBC, MongoDB, LDAP, and WebAuthn/FIDO2.
  name: Authentication and Authorization
- description: Composable health check procedures for Kubernetes liveness and readiness probe endpoints.
  name: Health Checks
- description: Built-in cluster support via Hazelcast, Infinispan, Zookeeper, or Apache Ignite for distributed deployments.
  name: Clustering
- description: Java 21 virtual thread support enabling synchronous-style code in Vert.x worker verticles.
  name: Virtual Threads
finops:
- has_sources: false
  method: generated
  name: Vert.x Finops
  primary_unit: request
  service_category: API
  slug: vert-x-finops
  template: true
image: https://vertx.io/images/logo-wide.png
integrations:
- description: Vert.x is the reactive engine underlying Quarkus, providing the event loop and HTTP server for Quarkus applications.
  name: Quarkus
- description: Deploy Vert.x verticles on Kubernetes with health check endpoints, clustering, and horizontal pod autoscaling.
  name: Kubernetes
- description: Vert.x Kafka Client provides reactive, non-blocking Kafka producer and consumer integration.
  name: Apache Kafka
- description: Vert.x Redis Client enables async Redis operations for caching, pub/sub, and session storage.
  name: Redis
- description: Hazelcast cluster manager for distributed Vert.x deployments with shared data and event bus clustering.
  name: Hazelcast
- description: Vert.x Micrometer Metrics provides application metrics integration with Prometheus and Grafana.
  name: Micrometer
json_schemas:
- name: Vert.x Application Configuration
  property_count: 13
  slug: vertx-config
- name: Vert.x Verticle Deployment Descriptor
  property_count: 2
  slug: vertx-deployment-descriptor
- name: Vert.x Health Check Response
  property_count: 3
  slug: vertx-health-check
json_structures:
- name: Vertx Config Structure
  property_count: 13
  slug: vertx-config-structure
- name: Vertx Deployment Descriptor Structure
  property_count: 2
  slug: vertx-deployment-descriptor-structure
- name: Vertx Health Check Structure
  property_count: 3
  slug: vertx-health-check-structure
jsonld:
- class_count: 7
  name: Vert X Context
  property_count: 44
  slug: vert-x-context
layout: provider
modified: '2026-05-03'
name: Vert.x
nav: Providers
network: true
overview: 'Vert.x is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Event-Driven, Framework, Java, JVM, and Microservices.


  The Vert.x catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Vert.x''s developer surface includes documentation, getting-started guide, engineering blog, changelog, Stack Overflow tag, and 17 more developer resources.'
plans:
- name: Vert.x Plans Pricing
  plan_count: 3
  slug: vert-x-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Vert.x Rate Limits
  slug: vert-x-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vert.x — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: vert-x-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Vert.x API Rules
  rule_count: 26
  severity_counts:
    error: 7
    hint: 4
    info: 0
    warn: 15
  slug: vert-x-spectral-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 30.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.87
  coverage:
    artifact_dirs: 15
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 27.3
    contract_quality: 31.7
    developer_ergonomics: 27.9
    discoverability: 62.5
    operational_transparency: 21.4
  previous_composite: 31.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vert-x/vert-x-2026-06-20T200945.png
security:
- kind: domain-security
  name: Vert.x Domain Security
  slug: vert-x-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Vert.x Vulnerability Disclosure
  slug: vert-x-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vert-x
tags:
- Event-Driven
- Framework
- Java
- JVM
- Microservices
- Polyglot
- Reactive
- Eclipse Foundation
- Open Source
use_cases:
- description: Build lightweight, high-concurrency microservices with Vert.x Web routing, service proxy patterns, and event bus communication.
  name: Microservices Backend
- description: Implement reactive API gateways using vertx-http-proxy with routing, authentication, and rate limiting.
  name: API Gateway
- description: Build WebSocket and SSE-based real-time applications for live dashboards, chat, and notification systems.
  name: Real-Time Applications
- description: Handle high-volume MQTT and TCP data streams from IoT devices using Vert.x non-blocking networking.
  name: IoT Data Ingestion
- description: Develop OpenAPI 3.1 contract-first REST APIs with automatic validation using vertx-openapi and vertx-web.
  name: Contract-First REST APIs
website: https://vertx.io/
---
