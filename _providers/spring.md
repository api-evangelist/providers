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
    error_semantics: false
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
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Spring Framework Agentic Access
  operation_count: 26
  slug: spring-agentic-access
  summary_line: 26 operations · 5 acting
api_count: 3
apis:
- description: Spring Data REST automatically exports Spring Data repository interfaces as RESTful hypermedia-driven APIs using HAL (Hypertext Application Language). It enables CRUD operations on domain entities thr
  name: Spring Data REST API
  slug: spring-data-rest-api
- description: 'Spring Cloud Gateway provides an API Gateway built on Spring WebFlux and Reactor. It offers route configuration, request/response filtering, load balancing, circuit breaking, rate limiting, and retry '
  name: Spring Cloud Gateway API
  slug: spring-cloud-gateway-api
- description: Spring Authorization Server provides a full OAuth 2.1 and OpenID Connect 1.0 authorization server implementation built on Spring Security. It supports authorization code flow, client credentials, devi
  name: Spring Authorization Server API
  slug: spring-authorization-server-api
- description: Spring AI provides a Spring-friendly API and abstractions for building AI-powered applications. It offers a unified ChatClient API for interacting with AI models (OpenAI, Anthropic, Google Gemini, Oll
  name: Spring AI API
  slug: spring-ai-api
- baseURL: http://localhost:8080/actuator
  baseurl_source: spec
  description: Spring application context beans
  name: Spring Framework Beans API
  slug: spring-beans-api
- baseURL: http://localhost:8080/actuator
  baseurl_source: spec
  description: Environment properties and configuration
  name: Spring Framework Environment API
  slug: spring-environment-api
- baseURL: http://localhost:8080/actuator
  baseurl_source: spec
  description: Application health status and component health details
  name: Spring Framework Health API
  slug: spring-health-api
- baseURL: http://localhost:8080/actuator
  baseurl_source: spec
  description: Application information and build metadata
  name: Spring Framework Info API
  slug: spring-info-api
- baseURL: http://localhost:8080/actuator
  baseurl_source: spec
  description: Application logger configuration
  name: Spring Framework Loggers API
  slug: spring-loggers-api
- baseURL: http://localhost:8080/actuator
  baseurl_source: spec
  description: HTTP request handler mappings
  name: Spring Framework Mappings API
  slug: spring-mappings-api
- baseURL: https://start.spring.io
  baseurl_source: spec
  conformant_ops: 2
  description: Discover available project options and capabilities
  name: Spring Framework Metadata API
  slug: spring-metadata-api
- baseURL: http://localhost:8080/actuator
  baseurl_source: spec
  description: Application performance and operational metrics
  name: Spring Framework Metrics API
  slug: spring-metrics-api
- baseURL: https://start.spring.io
  baseurl_source: spec
  description: Generate new Spring Boot project archives
  name: Spring Framework Project Generation API
  slug: spring-project-generation-api
- baseURL: http://localhost:8080/actuator
  baseurl_source: spec
  description: Thread dump and virtual thread information
  name: Spring Framework Threads API
  slug: spring-threads-api
- baseURL: http://localhost:8080/actuator/gateway
  baseurl_source: spec
  description: The Filters API from Spring Framework — 2 operation(s) for filters.
  name: Spring Framework Filters API
  slug: spring-filters-api
- baseURL: http://localhost:8080/actuator/gateway
  baseurl_source: spec
  description: The Predicates API from Spring Framework — 1 operation(s) for predicates.
  name: Spring Framework Predicates API
  slug: spring-predicates-api
- baseURL: http://localhost:8080/actuator/gateway
  baseurl_source: spec
  description: The Routes API from Spring Framework — 3 operation(s) for routes.
  name: Spring Framework Routes API
  slug: spring-routes-api
- description: Production-ready features for monitoring and managing Spring Boot applications. Exposes health checks, metrics, environment info, configuration properties, thread dumps, heap dumps, and logger configu
  name: Spring Boot Actuator API
  slug: spring-boot-actuator
- description: Model-View-Controller web framework built on the Servlet API. Supports annotation-driven controllers, content negotiation, validation, data binding, file uploads, CORS, and exception handling in a fle
  name: Spring MVC Web Framework
  slug: spring-mvc
- description: Reactive-stack web framework for building non-blocking, event-driven web applications on top of Project Reactor. Supports annotated controllers and functional endpoints with reactive programming model
  name: Spring WebFlux Reactive API
  slug: spring-webflux
artifact_total: 57
collections:
- collection_type: open
  name: Spring Boot Actuator Beans API
  slug: open-spring-beans-api
- collection_type: open
  name: Spring Boot Actuator API
  slug: open-spring-boot-actuator
- collection_type: open
  name: Spring Boot Actuator Beans Environment API
  slug: open-spring-environment-api
- collection_type: open
  name: Spring Cloud Gateway Actuator Filters API
  slug: open-spring-filters-api
- collection_type: open
  name: Spring Cloud Gateway Actuator API
  slug: open-spring-gateway-actuator
- collection_type: open
  name: Spring Boot Actuator Beans Health API
  slug: open-spring-health-api
- collection_type: open
  name: Spring Boot Actuator Beans Info API
  slug: open-spring-info-api
- collection_type: open
  name: Spring Initializr API
  slug: open-spring-initializr-api
- collection_type: open
  name: Spring Boot Actuator Beans Loggers API
  slug: open-spring-loggers-api
- collection_type: open
  name: Spring Boot Actuator Beans Mappings API
  slug: open-spring-mappings-api
- collection_type: open
  name: Spring Boot Actuator Beans Metadata API
  slug: open-spring-metadata-api
- collection_type: open
  name: Spring Boot Actuator Beans Metrics API
  slug: open-spring-metrics-api
- collection_type: open
  name: Spring Cloud Gateway Actuator Filters Predicates API
  slug: open-spring-predicates-api
- collection_type: open
  name: Spring Boot Actuator Beans Project Generation API
  slug: open-spring-project-generation-api
- collection_type: open
  name: Spring Cloud Gateway Actuator Filters Routes API
  slug: open-spring-routes-api
- collection_type: open
  name: Spring Boot Actuator Beans Threads API
  slug: open-spring-threads-api
common:
- group: commercial
  href: https://artifacts.apis.io/spring/plans/spring-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spring-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spring/rate-limits/spring-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spring-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spring/finops/spring-finops.yml
  title: ''
  type: FinOps
  url: finops/spring-finops.yml
- group: other
  href: https://artifacts.apis.io/spring/capabilities/spring-capability-edges.yml
  title: Spring Framework Business Capability Map
  type: CapabilityMap
  url: capabilities/spring-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spring/agentic-access/spring-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spring-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spring/security/spring-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spring-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spring/security/spring-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spring-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spring/authentication/spring-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spring-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://spring.io
- group: build
  title: ''
  type: GitHub
  url: https://github.com/spring-projects
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spring.io
- group: company
  title: ''
  type: Blog
  url: https://spring.io/blog
- group: operate
  title: ''
  type: Community
  url: https://spring.io/community
- group: docs
  title: ''
  type: Guides
  url: https://spring.io/guides
- group: other
  title: ''
  type: Events
  url: https://spring.io/events
- group: other
  title: ''
  type: Maven Repository
  url: https://mvnrepository.com/artifact/org.springframework
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/spring-projects/spring-framework/releases
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spring-cloud
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/spring-cloud
- group: design
  href: https://artifacts.apis.io/spring/vocabulary/spring-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spring-vocabulary.yml
- group: company
  title: ''
  type: Website
  url: https://spring.io/projects/spring-framework
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spring.io/spring-framework/docs/current/reference/html/
created: '2026-05-02'
description: Spring is the leading open-source application framework for Java. The Spring ecosystem provides a comprehensive programming and configuration model for modern Java-based enterprise applications, covering web MVC, data access, security, messaging, cloud-native patterns, and AI integrations. Spring Boot enables rapid application development with embedded servers and auto-configuration. Spring is maintained by VMware and hosted under the Spring Projects GitHub organization.
examples:
- key_count: 4
  name: Spring Framework Actuator Health Example
  slug: spring-actuator-health-example
- key_count: 6
  name: Spring Framework Circuit Breaker Example
  slug: spring-circuit-breaker-example
- key_count: 6
  name: Spring Framework Eureka Registration Example
  slug: spring-eureka-registration-example
- key_count: 4
  name: Spring Framework Initializr Generate Example
  slug: spring-initializr-generate-example
finops:
- has_sources: true
  method: generated
  name: Spring Framework Finops
  primary_unit: ''
  service_category: Open-Source Framework
  slug: spring-finops
  template: false
json_schemas:
- name: Spring Boot Actuator Health Response
  property_count: 2
  slug: spring-actuator-health
- name: Spring Boot Application
  property_count: 12
  slug: spring-boot-application
- name: Spring Cloud Configuration Properties
  property_count: 2
  slug: spring-config-properties
- name: Spring Cloud Service Instance
  property_count: 8
  slug: spring-service-instance
json_structures:
- name: Spring Framework Boot Application Structure
  property_count: 0
  slug: spring-boot-application-structure
- name: Spring Framework Service Registry Structure
  property_count: 0
  slug: spring-service-registry-structure
jsonld:
- class_count: 23
  name: Spring Context
  property_count: 6
  slug: spring-context
layout: provider
modified: '2026-08-08'
name: Spring Framework
nav: Providers
network: true
overview: 'Spring Framework publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Beans API, Environment API, Health API, and 17 more. Tagged areas include Spring Framework, Artificial Intelligence, Cloud-Native, Enterprise, and Framework.


  The Spring Framework catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Spring Framework''s developer surface includes authentication, GitHub presence, documentation, engineering blog, release notes, Stack Overflow tag, and 16 more developer resources.'
plans:
- name: Spring Framework Plans Pricing
  plan_count: 2
  slug: spring-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: Spring Framework Rate Limits
  slug: spring-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Spring Framework — gateway rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: spring-gateway-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Spring Framework — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: spring-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Spring Framework API Rules
  rule_count: 11
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 8
  slug: spring-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 15.1
      score: 25.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.52
  coverage:
    artifact_dirs: 24
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 71.9
    developer_ergonomics: 46.5
    discoverability: 50.0
    operational_transparency: 33.3
  previous_composite: 41.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spring/spring-2026-06-20T194408.png
security:
- kind: authentication
  name: Spring Framework Authentication
  slug: spring-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Spring Framework Domain Security
  slug: spring-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Spring Framework Vulnerability Disclosure
  slug: spring-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: spring
tags:
- Spring Framework
- Artificial Intelligence
- Cloud-Native
- Enterprise
- Framework
- Java
- Microservices
- Open Source
- REST
- Spring Boot
website: https://spring.io
---
