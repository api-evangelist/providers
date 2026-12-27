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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Spring Batch Agentic Access
  operation_count: 8
  slug: spring-batch-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- description: Spring Boot Actuator-based REST endpoints for monitoring Spring Batch applications. Provides health indicators, Micrometer metrics, and job execution visibility.
  name: Spring Batch Actuator API
  slug: spring-batch-actuator-api
- description: Infrastructure components providing ItemReader, ItemWriter, and ItemProcessor implementations for various data sources and destinations.
  name: Spring Batch Infrastructure API
  slug: spring-batch-infrastructure-api
- baseURL: https://github.com/spring-projects/spring-batch
  baseurl_source: declared
  description: Batch job execution management and monitoring
  name: Spring Batch Jobs API
  slug: spring-batch-batch-jobs-api
- baseURL: https://github.com/spring-projects/spring-batch
  baseurl_source: declared
  description: Application and component health checks
  name: Spring Batch Health API
  slug: spring-batch-health-api
- baseURL: https://github.com/spring-projects/spring-batch
  baseurl_source: declared
  description: Micrometer-based application metrics
  name: Spring Batch Metrics API
  slug: spring-batch-metrics-api
artifact_total: 24
collections:
- collection_type: open
  name: Spring Batch 5.1 Actuator Batch Jobs API
  slug: open-spring-batch-batch-jobs-api
- collection_type: open
  name: Spring Batch 5.1 Actuator Batch Jobs Health API
  slug: open-spring-batch-health-api
- collection_type: open
  name: Spring Batch 5.1 Actuator Batch Jobs Metrics API
  slug: open-spring-batch-metrics-api
- collection_type: open
  name: Spring Batch 5.1 Actuator API
  slug: open-spring-batch
common:
- group: commercial
  href: https://artifacts.apis.io/spring-batch/plans/spring-batch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spring-batch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spring-batch/rate-limits/spring-batch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spring-batch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spring-batch/finops/spring-batch-finops.yml
  title: ''
  type: FinOps
  url: finops/spring-batch-finops.yml
- group: other
  href: https://artifacts.apis.io/spring-batch/capabilities/spring-batch-capability-edges.yml
  title: Spring Batch Business Capability Map
  type: CapabilityMap
  url: capabilities/spring-batch-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://spring.io
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/spring-projects/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/spring-projects/spring-batch/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/spring-batch/agentic-access/spring-batch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spring-batch-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spring-batch/security/spring-batch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spring-batch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spring-batch/security/spring-batch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spring-batch-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://spring.io/blog/category/spring-batch
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/spring-batch
- group: other
  title: ''
  type: Chat
  url: https://gitter.im/spring-projects/spring-batch
- group: operate
  title: ''
  type: Issues
  url: https://github.com/spring-projects/spring-batch/issues
- group: operate
  title: ''
  type: RoadMap
  url: https://github.com/spring-projects/spring-batch/milestones
- group: commercial
  title: ''
  type: License
  url: https://github.com/spring-projects/spring-batch/blob/main/LICENSE
- group: docs
  title: ''
  type: Contributing Guidelines
  url: https://github.com/spring-projects/spring-batch/blob/main/CONTRIBUTING.md
- group: other
  title: ''
  type: Maven Central
  url: https://search.maven.org/search?q=g:org.springframework.batch
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/spring-projects/spring-batch/releases
- group: auth
  title: ''
  type: Security Policy
  url: https://github.com/spring-projects/spring-batch/security/policy
created: 2024-01-15 00:00:00+00:00
description: A lightweight, comprehensive batch framework designed to enable the development of robust batch applications vital for the daily operations of enterprise systems. Spring Batch provides reusable functions for processing large volumes of records including logging/tracing, transaction management, job processing statistics, job restart, skip, and resource management. It supports reading and writing from flat files, XML, JSON, databases (JDBC, JPA, Hibernate), message queues, and more.
examples:
- key_count: 2
  name: Spring Batch Get Health Example
  slug: spring-batch-get-health-example
- key_count: 2
  name: Spring Batch Get Metric Example
  slug: spring-batch-get-metric-example
- key_count: 2
  name: Spring Batch List Job Executions Example
  slug: spring-batch-list-job-executions-example
finops:
- has_sources: false
  method: generated
  name: Spring Batch Finops
  primary_unit: request
  service_category: API
  slug: spring-batch-finops
  template: true
image: https://spring.io/img/projects/spring-batch.svg
json_schemas:
- name: Spring Batch Job Execution
  property_count: 13
  slug: spring-batch-job-execution
- name: Spring Batch Job Parameters
  property_count: 0
  slug: spring-batch-job-parameters
json_structures:
- name: Spring Batch Job Execution Structure
  property_count: 0
  slug: spring-batch-job-execution-structure
jsonld:
- class_count: 6
  name: Spring Batch Context
  property_count: 25
  slug: spring-batch-context
layout: provider
modified: '2026-09-16'
name: Spring Batch
nav: Providers
network: true
overview: 'Spring Batch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Jobs API, Health API, Metrics API, and 2 more. Tagged areas include Batch Processing, Data Processing, Enterprise, ETL, and Java.


  The Spring Batch catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Spring Batch''s developer surface includes engineering blog, Stack Overflow tag, release notes, and 17 more developer resources.'
plans:
- name: Spring Batch Plans Pricing
  plan_count: 3
  slug: spring-batch-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Spring Batch Rate Limits
  slug: spring-batch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Spring Batch — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: spring-batch-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Spring Batch API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 4
  slug: spring-batch-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    - against: base
      contribution: 3.3
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 32.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.27
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 59.6
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 40.5
  open_source:
    applies: true
    score: 65.0
  previous_composite: 36.3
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/spring-batch/spring-batch-2026-06-20T194402.png
security:
- kind: domain-security
  name: Spring Batch Domain Security
  slug: spring-batch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Spring Batch Vulnerability Disclosure
  slug: spring-batch-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: spring-batch
tags:
- Batch Processing
- Data Processing
- Enterprise
- ETL
- Java
- Job Scheduling
- Spring Framework
website: https://spring.io
---
