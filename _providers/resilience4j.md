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
    agent_skills: platform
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
  score: 1.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Resilience4j is a lightweight fault tolerance library for Java 17+ using functional programming patterns. It provides six core resilience patterns: Circuit Breaker (prevents cascading failures), Rate '
  name: Resilience4j
  slug: resilience4j
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/resilience4j/plans/resilience4j-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/resilience4j-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/resilience4j/rate-limits/resilience4j-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/resilience4j-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/resilience4j/finops/resilience4j-finops.yml
  title: ''
  type: FinOps
  url: finops/resilience4j-finops.yml
- group: auth
  href: https://artifacts.apis.io/resilience4j/security/resilience4j-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resilience4j-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resilience4j.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://resilience4j.readme.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://resilience4j.readme.io/docs/getting-started
- group: build
  title: ''
  type: GitHub
  url: https://github.com/resilience4j/resilience4j
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/resilience4j
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/resilience4j/resilience4j/releases
- group: operate
  title: ''
  type: Issues
  url: https://github.com/resilience4j/resilience4j/issues
- group: commercial
  title: ''
  type: License
  url: https://github.com/resilience4j/resilience4j/blob/master/LICENSE.txt
- group: other
  title: ''
  type: MavenCentral
  url: https://search.maven.org/search?q=io.github.resilience4j
- group: other
  title: ''
  type: SpringBoot
  url: https://resilience4j.readme.io/docs/getting-started-3
- group: other
  title: ''
  type: Micronaut
  url: https://resilience4j.readme.io/docs/getting-started-4
- group: start
  title: ''
  type: SpringDemo
  url: https://github.com/resilience4j/resilience4j-spring-boot-demo
created: '2026-03-26'
description: Resilience4j is a lightweight fault tolerance library designed for Java 17+ and functional programming, providing higher-order functions to enhance functional interfaces with Circuit Breaker, Rate Limiter, Retry, Bulkhead, TimeLimiter, and Cache patterns. Designed as a replacement for Netflix Hystrix, it integrates with Spring Boot 2 and 3, Micronaut, RxJava, Spring Reactor, Micrometer, Prometheus, and Dropwizard Metrics. Used in production by Deutsche Telekom (400M+ requests/day), PlayStation Network, AOL, and Auto Trader Group.
examples:
- key_count: 5
  name: Resilience4j Circuit Breaker Config Example
  slug: resilience4j-circuit-breaker-config-example
finops:
- has_sources: false
  method: generated
  name: Resilience4j Finops
  primary_unit: request
  service_category: API
  slug: resilience4j-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/resilience4j.png
json_schemas:
- name: Resilience4j Bulkhead Configuration
  property_count: 1
  slug: bulkhead-configuration
- name: Resilience4j Circuit Breaker Configuration
  property_count: 1
  slug: circuit-breaker-configuration
- name: Resilience4j Rate Limiter Configuration
  property_count: 1
  slug: rate-limiter-configuration
- name: Resilience4j Retry Configuration
  property_count: 1
  slug: retry-configuration
- name: Resilience4j Time Limiter Configuration
  property_count: 1
  slug: time-limiter-configuration
json_structures:
- name: Resilience4j Circuit Breaker Structure
  property_count: 0
  slug: resilience4j-circuit-breaker-structure
- name: Resilience4j Retry Structure
  property_count: 0
  slug: resilience4j-retry-structure
jsonld:
- class_count: 26
  name: Resilience4J Context
  property_count: 0
  slug: resilience4j-context
layout: provider
modified: '2026-05-02'
name: Resilience4j
nav: Providers
network: true
overview: 'Resilience4j is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bulkhead, Circuit Breaker, Fault Tolerance, Java, and Microservices.


  The Resilience4j catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Resilience4j''s developer surface includes documentation, getting-started guide, GitHub presence, release notes, and 12 more developer resources.'
plans:
- name: Resilience4j Plans Pricing
  plan_count: 3
  slug: resilience4j-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Resilience4j Rate Limits
  slug: resilience4j-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Resilience4j — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: resilience4j-jsonschema-spectral-rules
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 24.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.8
  coverage:
    artifact_dirs: 13
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 27.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 23.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/resilience4j/resilience4j-2026-06-20T192943.png
security:
- kind: domain-security
  name: Resilience4j Domain Security
  slug: resilience4j-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: resilience4j
tags:
- Bulkhead
- Circuit Breaker
- Fault Tolerance
- Java
- Microservices
- Rate Limiter
- Resilience
- Retry
- Spring Boot
- Functional Programming
website: https://resilience4j.readme.io/
---
