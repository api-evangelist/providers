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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Spring Cloud Config Agentic Access
  operation_count: 13
  slug: spring-cloud-config-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 1
apis:
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: Fetch application configuration
  name: Spring Cloud Config Configuration API
  slug: spring-cloud-config-configuration-api
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: Encrypt and decrypt configuration values
  name: Spring Cloud Config Encryption API
  slug: spring-cloud-config-encryption-api
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: Webhook and monitoring endpoints
  name: Spring Cloud Config Monitoring API
  slug: spring-cloud-config-monitoring-api
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: Fetch resource files from the config repository
  name: Spring Cloud Config Resources API
  slug: spring-cloud-config-resources-api
artifact_total: 24
collections:
- collection_type: open
  name: Spring Cloud Config Server Configuration API
  slug: open-spring-cloud-config-configuration-api
- collection_type: open
  name: Spring Cloud Config Server Configuration Encryption API
  slug: open-spring-cloud-config-encryption-api
- collection_type: open
  name: Spring Cloud Config Server Configuration Monitoring API
  slug: open-spring-cloud-config-monitoring-api
- collection_type: open
  name: Spring Cloud Config Server Configuration Resources API
  slug: open-spring-cloud-config-resources-api
- collection_type: open
  name: Spring Cloud Config Server API
  slug: open-spring-cloud-config-server-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/spring-cloud-config/overview
- group: commercial
  href: https://artifacts.apis.io/spring-cloud-config/plans/spring-cloud-config-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spring-cloud-config-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spring-cloud-config/rate-limits/spring-cloud-config-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spring-cloud-config-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spring-cloud-config/finops/spring-cloud-config-finops.yml
  title: ''
  type: FinOps
  url: finops/spring-cloud-config-finops.yml
- group: other
  href: https://artifacts.apis.io/spring-cloud-config/capabilities/spring-cloud-config-capability-edges.yml
  title: Spring Cloud Config Business Capability Map
  type: CapabilityMap
  url: capabilities/spring-cloud-config-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spring-cloud-config/agentic-access/spring-cloud-config-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spring-cloud-config-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spring-cloud-config/security/spring-cloud-config-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spring-cloud-config-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spring-cloud-config/security/spring-cloud-config-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spring-cloud-config-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spring-cloud-config/authentication/spring-cloud-config-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spring-cloud-config-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://spring.io/blog.atom
- group: company
  title: ''
  type: Website
  url: https://spring.io/projects/spring-cloud-config
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spring.io/spring-cloud-config/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://spring.io/guides/gs/centralized-configuration/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/spring-cloud/spring-cloud-config
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spring-cloud
- group: operate
  title: ''
  type: Issues
  url: https://github.com/spring-cloud/spring-cloud-config/issues
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/spring-cloud/spring-cloud-config/releases
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/spring-cloud-config
- group: other
  title: ''
  type: Maven Repository
  url: https://mvnrepository.com/artifact/org.springframework.cloud/spring-cloud-config-server
- group: design
  href: https://artifacts.apis.io/spring-cloud-config/vocabulary/spring-cloud-config-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spring-cloud-config-vocabulary.yml
created: '2026-03-26'
description: Spring Cloud Config provides server-side and client-side support for externalized configuration in a distributed system. It offers a central place to manage external properties for applications across all environments, backed by Git, SVN, or filesystem repositories with support for encryption, decryption, and runtime refresh.
examples:
- key_count: 7
  name: Spring Cloud Config Encrypt Value Example
  slug: spring-cloud-config-encrypt-value-example
- key_count: 6
  name: Spring Cloud Config Get Environment Example
  slug: spring-cloud-config-get-environment-example
finops:
- has_sources: false
  method: generated
  name: Spring Cloud Config Finops
  primary_unit: request
  service_category: API
  slug: spring-cloud-config-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spring-cloud-config.png
json_schemas:
- name: Spring Cloud Config Environment
  property_count: 6
  slug: spring-cloud-config-environment
- name: Spring Cloud Config Server Configuration
  property_count: 1
  slug: spring-cloud-config-server-configuration
json_structures:
- name: Spring Cloud Config Environment Structure
  property_count: 0
  slug: spring-cloud-config-environment-structure
jsonld:
- class_count: 5
  name: Spring Cloud Config Context
  property_count: 9
  slug: spring-cloud-config-context
layout: provider
modified: '2026-05-19'
name: Spring Cloud Config
nav: Providers
network: true
overview: 'Spring Cloud Config publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Configuration API, Encryption API, Monitoring API, and 1 more. Tagged areas include Configuration Management, Distributed Systems, Externalized Configuration, Version Control, and Java.


  The Spring Cloud Config catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Spring Cloud Config''s developer surface includes authentication, engineering blog, documentation, getting-started guide, GitHub presence, release notes, Stack Overflow tag, and 13 more developer resources.'
plans:
- name: Spring Cloud Config Plans Pricing
  plan_count: 3
  slug: spring-cloud-config-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Spring Cloud Config Rate Limits
  slug: spring-cloud-config-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Spring Cloud Config — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: spring-cloud-config-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Spring Cloud Config API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 6
  slug: spring-cloud-config-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.15
  coverage:
    artifact_dirs: 19
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 63.9
    developer_ergonomics: 36.0
    discoverability: 57.1
    operational_transparency: 35.7
  previous_composite: 39.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spring-cloud-config/spring-cloud-config-2026-06-20T194410.png
security:
- kind: authentication
  name: Spring Cloud Config Authentication
  slug: spring-cloud-config-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Spring Cloud Config Domain Security
  slug: spring-cloud-config-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Spring Cloud Config Vulnerability Disclosure
  slug: spring-cloud-config-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: spring-cloud-config
tags:
- Configuration Management
- Distributed Systems
- Externalized Configuration
- Version Control
- Java
- Microservices
- Spring
- Spring Cloud
website: https://spring.io/projects/spring-cloud-config
---
