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
  score: 16.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Spring Cloud Gateway Agentic Access
  operation_count: 9
  slug: spring-cloud-gateway-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- description: Core routing and filtering capabilities including predicate factories (Path, Host, Method, Header, Query, Cookie, Weight, RemoteAddr), gateway filter factories (AddRequestHeader, RewritePath, RequestR
  name: Spring Cloud Gateway Core
  slug: spring-cloud-gateway-core
- baseURL: http://localhost:8080/actuator/gateway
  baseurl_source: declared
  description: Manage global and route filter factories
  name: Spring Cloud Gateway Filters API
  slug: spring-cloud-gateway-filters-api
- baseURL: http://localhost:8080/actuator/gateway
  baseurl_source: declared
  description: Query available route predicate factories
  name: Spring Cloud Gateway Predicates API
  slug: spring-cloud-gateway-predicates-api
- baseURL: http://localhost:8080/actuator/gateway
  baseurl_source: declared
  description: Manage gateway route definitions at runtime
  name: Spring Cloud Gateway Routes API
  slug: spring-cloud-gateway-routes-api
artifact_total: 21
collections:
- collection_type: open
  name: Spring Cloud Gateway Actuator API
  slug: open-spring-cloud-gateway-actuator
- collection_type: open
  name: Spring Cloud Gateway Actuator Filters API
  slug: open-spring-cloud-gateway-filters-api
- collection_type: open
  name: Spring Cloud Gateway Actuator Filters Predicates API
  slug: open-spring-cloud-gateway-predicates-api
- collection_type: open
  name: Spring Cloud Gateway Actuator Filters Routes API
  slug: open-spring-cloud-gateway-routes-api
common:
- group: commercial
  href: https://artifacts.apis.io/spring-cloud-gateway/plans/spring-cloud-gateway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spring-cloud-gateway-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spring-cloud-gateway/rate-limits/spring-cloud-gateway-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spring-cloud-gateway-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spring-cloud-gateway/finops/spring-cloud-gateway-finops.yml
  title: ''
  type: FinOps
  url: finops/spring-cloud-gateway-finops.yml
- group: operate
  title: ''
  type: Support
  url: https://spring.io/support
- group: auth
  title: ''
  type: Security
  url: https://spring.io/security
- group: start
  title: ''
  type: GettingStarted
  url: https://spring.io/quickstart
- group: agent
  href: https://artifacts.apis.io/spring-cloud-gateway/agentic-access/spring-cloud-gateway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spring-cloud-gateway-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spring-cloud-gateway/security/spring-cloud-gateway-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spring-cloud-gateway-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spring-cloud-gateway/security/spring-cloud-gateway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spring-cloud-gateway-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://spring.io/blog.atom
- group: company
  title: ''
  type: Website
  url: https://spring.io/projects/spring-cloud-gateway
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spring.io/spring-cloud-gateway/docs/current/reference/html/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/spring-cloud/spring-cloud-gateway
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spring-cloud
- group: operate
  title: ''
  type: Issues
  url: https://github.com/spring-cloud/spring-cloud-gateway/issues
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/spring-cloud/spring-cloud-gateway/releases
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/spring-cloud-gateway
- group: other
  title: ''
  type: Maven Repository
  url: https://mvnrepository.com/artifact/org.springframework.cloud/spring-cloud-gateway-server
- group: design
  href: https://artifacts.apis.io/spring-cloud-gateway/vocabulary/spring-cloud-gateway-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spring-cloud-gateway-vocabulary.yml
created: '2026-03-16'
description: Spring Cloud Gateway provides an intelligent, programmable router built on Spring WebFlux that serves as the entry point to microservice architectures. It offers routing, predicate evaluation, filter chaining, load balancing, circuit breaking, rate limiting, and runtime route management through an Actuator API.
examples:
- key_count: 6
  name: Spring Cloud Gateway Create Route Example
  slug: spring-cloud-gateway-create-route-example
- key_count: 6
  name: Spring Cloud Gateway List Routes Example
  slug: spring-cloud-gateway-list-routes-example
finops:
- has_sources: false
  method: generated
  name: Spring Cloud Gateway Finops
  primary_unit: request
  service_category: API
  slug: spring-cloud-gateway-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spring-cloud-gateway.png
json_schemas:
- name: Spring Cloud Gateway Route Definition
  property_count: 6
  slug: spring-cloud-gateway-route
json_structures:
- name: Spring Cloud Gateway Route Structure
  property_count: 0
  slug: spring-cloud-gateway-route-structure
jsonld:
- class_count: 6
  name: Spring Cloud Gateway Context
  property_count: 9
  slug: spring-cloud-gateway-context
layout: provider
modified: '2026-05-19'
name: Spring Cloud Gateway
nav: Providers
network: true
overview: 'Spring Cloud Gateway publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Filters API, Predicates API, Routes API, and 1 more. Tagged areas include API Gateway, Circuit Breaker, Load Balancing, Microservices, and Rate Limiting.


  The Spring Cloud Gateway catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Spring Cloud Gateway''s developer surface includes support, getting-started guide, engineering blog, documentation, GitHub presence, release notes, Stack Overflow tag, and 12 more developer resources.'
plans:
- name: Spring Cloud Gateway Plans Pricing
  plan_count: 3
  slug: spring-cloud-gateway-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Spring Cloud Gateway Rate Limits
  slug: spring-cloud-gateway-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Spring Cloud Gateway — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: spring-cloud-gateway-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Spring Cloud Gateway API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 5
  slug: spring-cloud-gateway-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.51
  coverage:
    artifact_dirs: 17
    catalog_earned: 60.4
    catalog_earned_first_party: 0.0
    catalog_gap: 54.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 55.2
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 35.7
  previous_composite: 34.5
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
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spring-cloud-gateway/spring-cloud-gateway-2026-06-20T194410.png
security:
- kind: domain-security
  name: Spring Cloud Gateway Domain Security
  slug: spring-cloud-gateway-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Spring Cloud Gateway Vulnerability Disclosure
  slug: spring-cloud-gateway-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: spring-cloud-gateway
tags:
- API Gateway
- Circuit Breaker
- Load Balancing
- Microservices
- Rate Limiting
- Routing
- Spring
- Spring WebFlux
website: https://spring.io/projects/spring-cloud-gateway
---
