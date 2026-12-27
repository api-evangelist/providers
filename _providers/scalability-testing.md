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
  try_now: true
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
    markdown_negotiation: true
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
  score: 19.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Scalability Testing Agentic Access
  operation_count: 8
  slug: scalability-testing-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- description: The Grafana k6 Cloud REST API provides programmatic access to run, manage, and retrieve results for load tests executed on the k6 cloud platform. k6 is an open-source load testing tool using JavaScrip
  name: Grafana k6 Cloud API
  slug: k6-cloud-api
- description: The BlazeMeter REST API provides access to the BlazeMeter cloud load testing platform. BlazeMeter supports JMeter, Gatling, Locust, Selenium, and custom test plans. The API enables test execution, mon
  name: BlazeMeter API
  slug: blazemeter-api
- description: Apache JMeter is the most widely-used open-source load testing tool. It supports HTTP, HTTPS, FTP, JDBC, LDAP, SOAP, REST, and more protocols. JMeter provides a REST API in its distributed mode and in
  name: Apache JMeter
  slug: jmeter
- description: Locust is a scalable, distributed open-source load testing framework written in Python. Test scenarios are defined in pure Python code. Locust exposes a REST API and web UI for controlling test execut
  name: Locust Load Testing
  slug: locust
- description: Gatling is an open-source load testing framework built on Akka and Netty, providing high performance with a Scala/Java/Kotlin DSL for defining test scenarios. The Gatling Enterprise cloud platform pro
  name: Gatling Load Testing
  slug: gatling
- baseURL: https://api.k6.io/v3
  baseurl_source: declared
  description: The Projects API from Scalability Testing — 4 operation(s) for projects.
  name: Scalability Testing Projects API
  slug: scalability-testing-projects-api
artifact_total: 19
collections:
- collection_type: open
  name: Grafana Cloud k6 REST Projects API
  slug: open-scalability-testing-projects-api
- collection_type: open
  name: Grafana Cloud k6 REST API
  slug: open-scalability-testing
common:
- group: commercial
  href: https://artifacts.apis.io/scalability-testing/plans/scalability-testing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scalability-testing-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scalability-testing/rate-limits/scalability-testing-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scalability-testing-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scalability-testing/finops/scalability-testing-finops.yml
  title: ''
  type: FinOps
  url: finops/scalability-testing-finops.yml
- group: agent
  href: https://artifacts.apis.io/scalability-testing/agentic-access/scalability-testing-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scalability-testing-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/scalability-testing/security/scalability-testing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scalability-testing-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/scalability-testing/authentication/scalability-testing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scalability-testing-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://k6.io/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/grafana/k6
- group: build
  title: ''
  type: GitHub
  url: https://github.com/apache/jmeter
- group: build
  title: ''
  type: GitHub
  url: https://github.com/locustio/locust
- group: build
  title: ''
  type: GitHub
  url: https://github.com/gatling/gatling
- group: docs
  title: ''
  type: Documentation
  url: https://grafana.com/docs/grafana-cloud/testing/k6/
- group: design
  href: https://artifacts.apis.io/scalability-testing/vocabulary/scalability-testing-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scalability-testing-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scalability-testing/json-ld/scalability-testing-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scalability-testing-context.jsonld
created: '2024-01-15'
description: A collection of tools, frameworks, APIs, and datasets for performing scalability and load testing of web services, APIs, and distributed systems. Scalability testing evaluates how a system performs as load increases, identifying bottlenecks, capacity limits, and performance degradation points. Key tools include Apache JMeter, k6, Gatling, Locust, and cloud-based platforms like AWS Load Testing, Azure Load Testing, and BlazeMeter.
examples:
- key_count: 4
  name: Scalability Testing K6 Test Result Example
  slug: scalability-testing-k6-test-result-example
finops:
- has_sources: false
  method: generated
  name: Scalability Testing Finops
  primary_unit: request
  service_category: API
  slug: scalability-testing-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scalability-testing.png
json_schemas:
- name: LoadTestResult
  property_count: 10
  slug: scalability-testing-test-result
json_structures:
- name: Scalability Testing Test Result Structure
  property_count: 0
  slug: scalability-testing-test-result-structure
jsonld:
- class_count: 5
  name: Scalability Testing Context
  property_count: 22
  slug: scalability-testing-context
layout: provider
modified: '2026-05-02'
name: Scalability Testing
nav: Providers
network: true
overview: 'Scalability Testing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Projects API, and 5 more. Tagged areas include API Testing, Developer Tools, Load Testing, Performance Testing, and Scalability.


  The Scalability Testing catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scalability Testing''s developer surface includes authentication, GitHub presence, documentation, and 11 more developer resources.'
plans:
- name: Scalability Testing Plans Pricing
  plan_count: 3
  slug: scalability-testing-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Scalability Testing Rate Limits
  slug: scalability-testing-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Scalability Testing — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: scalability-testing-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.23
  coverage:
    artifact_dirs: 17
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 63.2
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 30.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scalability-testing/scalability-testing-2026-06-20T193451.png
security:
- kind: authentication
  name: Scalability Testing Authentication
  slug: scalability-testing-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Scalability Testing Domain Security
  slug: scalability-testing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scalability-testing
tags:
- API Testing
- Developer Tools
- Load Testing
- Performance Testing
- Scalability
- Stress Testing
website: https://k6.io/
---
