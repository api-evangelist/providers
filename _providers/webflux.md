---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    event_surface_described: verified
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
  score: 14.3
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: Reactive web framework providing annotated controllers, functional endpoints, dispatcher handler, and the full reactive request/response processing pipeline. Supports non-blocking I/O with Reactor Mon
  name: Spring WebFlux Core
  slug: spring-webflux-core
- description: Reactive, non-blocking HTTP client for consuming REST services and other APIs. Supports builder-based configuration, request/response filters, error handling, streaming, and bridging to blocking opera
  name: Spring WebFlux WebClient
  slug: spring-webflux-webclient
- description: 'Functional programming model for routing and request handling in WebFlux. RouterFunction and HandlerFunction provide a lightweight, lambda-based alternative to annotated controllers for defining HTTP '
  name: Spring WebFlux Router Functions
  slug: spring-webflux-router-functions
- description: Reactive WebSocket support for full-duplex, bidirectional communication in WebFlux applications. Provides WebSocketHandler, WebSocketSession, and integration with STOMP messaging protocol.
  name: Spring WebFlux WebSocket
  slug: spring-webflux-websocket
- description: Integration with RSocket binary protocol for reactive, message-driven communication between microservices. Supports request-response, request-stream, fire-and-forget, and channel interaction models.
  name: Spring WebFlux RSocket
  slug: spring-webflux-rsocket
- description: Project Reactor is the foundational reactive library powering Spring WebFlux. Provides Mono (0-1 element) and Flux (0-N element) publisher types implementing the Reactive Streams specification with co
  name: Reactor Core
  slug: reactor-core
- description: Declarative HTTP service interface client allowing annotation-based HTTP client definitions with @HttpExchange. Simplifies HTTP client creation with generated proxies backed by WebClient.
  name: Spring WebFlux HTTP Service Client
  slug: spring-webflux-http-service-client
- description: Testing support for WebFlux applications including WebTestClient for integration testing of server endpoints, controller tests, and end-to-end testing with a full Spring application context.
  name: Spring WebFlux Testing
  slug: spring-webflux-testing
artifact_total: 21
asyncapis:
- description: AsyncAPI specification describing WebSocket communication patterns for Spring WebFlux applications. Spring WebFlux provides reactive WebSocket support via WebSocketHandler and WebSocketSession, enabli
  name: Spring WebFlux WebSocket API
  slug: webflux-websocket-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/webflux/plans/webflux-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webflux-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/webflux/rate-limits/webflux-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/webflux-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/webflux/finops/webflux-finops.yml
  title: ''
  type: FinOps
  url: finops/webflux-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/spring-projects/spring-framework/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/spring-projects/spring-framework/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/spring-projects/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/spring-projects/spring-framework/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/spring-projects/spring-framework/blob/main/LICENSE
- group: company
  title: ''
  type: Blog
  url: https://spring.io/blog/category/engineering
- group: operate
  title: ''
  type: Support
  url: https://spring.io/support
- group: operate
  title: ''
  type: Community
  url: https://spring.io/community
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/spring-webflux
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spring-projects
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/springcentral
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/SpringSourceDev
- group: other
  title: ''
  type: Maven Repository
  url: https://mvnrepository.com/artifact/org.springframework/spring-webflux
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/spring-projects/spring-framework/releases
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/spring-projects/spring-framework/wiki/Spring-Framework-Versions
- group: design
  href: https://artifacts.apis.io/webflux/json-ld/webflux-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webflux-context.jsonld
- group: design
  href: https://artifacts.apis.io/webflux/vocabulary/webflux-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/webflux-vocabulary.yml
created: '2024-01-01'
description: Spring WebFlux is a fully non-blocking, reactive-stack web framework built into Spring Framework 5.0+. It enables building highly scalable, asynchronous web applications using the Reactive Streams API with Project Reactor. WebFlux supports annotated controllers, functional routing endpoints, WebSocket communication, RSocket protocol, and a powerful reactive HTTP client (WebClient) for consuming APIs.
examples:
- key_count: 5
  name: Spring WebFlux Webclient Get Example
  slug: webflux-webclient-get-example
- key_count: 5
  name: Spring WebFlux Webclient Post Example
  slug: webflux-webclient-post-example
finops:
- has_sources: false
  method: generated
  name: Spring WebFlux Finops
  primary_unit: request
  service_category: API
  slug: webflux-finops
  template: true
image: https://spring.io/img/projects/spring-framework.svg
json_schemas:
- name: Spring WebFlux Router Function Configuration
  property_count: 3
  slug: webflux-router-function
- name: Spring WebFlux WebClient Request
  property_count: 10
  slug: webflux-webclient-request
- name: Spring WebFlux WebClient Response
  property_count: 6
  slug: webflux-webclient-response
json_structures:
- name: Spring WebFlux Webclient Request Structure
  property_count: 0
  slug: webflux-webclient-request-structure
jsonld:
- class_count: 0
  name: Webflux Context
  property_count: 24
  slug: webflux-context
layout: provider
modified: '2026-05-03'
name: Spring WebFlux
nav: Providers
network: true
overview: 'Spring WebFlux is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including WebSocket, and 7 more. Tagged areas include Java, Microservices, Non-Blocking IO, Reactive Programming, and REST API.


  The Spring WebFlux catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Spring WebFlux''s developer surface includes engineering blog, support, Stack Overflow tag, YouTube channel, release notes, changelog, and 14 more developer resources.'
plans:
- name: Spring WebFlux Plans Pricing
  plan_count: 3
  slug: webflux-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Spring WebFlux Rate Limits
  slug: webflux-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Spring WebFlux — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: webflux-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Spring WebFlux — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: webflux-jsonschema-spectral-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    - against: base
      contribution: 6.52
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 34.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.71
  coverage:
    artifact_dirs: 13
    catalog_earned: 62.0
    catalog_earned_first_party: 0.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 62.5
    developer_ergonomics: 23.3
    discoverability: 53.6
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 40.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/webflux/webflux-2026-06-20T201330.png
slug: webflux
tags:
- Java
- Microservices
- Non-Blocking IO
- Reactive Programming
- REST API
- Spring Boot
- Spring Framework
- WebFlux
- Real-Time
---
