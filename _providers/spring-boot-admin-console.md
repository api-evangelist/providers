---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Open access
  onboarding: open
  pricing: enterprise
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
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: Spring Boot Admin Console Agentic Access
  operation_count: 15
  slug: spring-boot-admin-console-agentic-access
  summary_line: 15 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Manage registered Spring Boot applications. Applications are logical groupings of instances sharing the same name and management URL base.
  name: Applications API
  slug: applications-api
- description: Manage individual application instances. Each instance represents a running Spring Boot application registered with the Admin server. Supports health monitoring, Actuator endpoint proxying, and deregi
  name: Instances API
  slug: instances-api
- description: Lifecycle event stream for application instances using Server-Sent Events (SSE). Events include status changes, registration, deregistration, and info updates.
  name: Events API
  slug: events-api
- description: Configure and trigger notification channels for application lifecycle events. Supports email, Slack, PagerDuty, OpsGenie, Microsoft Teams, Telegram, and custom webhook notifications.
  name: Notifications API
  slug: notifications-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Application registration and management
  name: Spring Boot Admin Console Applications API
  slug: spring-boot-admin-console-applications-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Instance lifecycle event stream
  name: Spring Boot Admin Console Events API
  slug: spring-boot-admin-console-events-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Application instance monitoring and management
  name: Spring Boot Admin Console Instances API
  slug: spring-boot-admin-console-instances-api
artifact_total: 24
collections:
- collection_type: open
  name: Spring Boot Admin Server Applications API
  slug: open-spring-boot-admin-console-applications-api
- collection_type: open
  name: Spring Boot Admin Server Applications Events API
  slug: open-spring-boot-admin-console-events-api
- collection_type: open
  name: Spring Boot Admin Server Applications Instances API
  slug: open-spring-boot-admin-console-instances-api
- collection_type: open
  name: Spring Boot Admin Server API
  slug: open-spring-boot-admin-console
common:
- group: commercial
  href: https://artifacts.apis.io/spring-boot-admin-console/plans/spring-boot-admin-console-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spring-boot-admin-console-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spring-boot-admin-console/rate-limits/spring-boot-admin-console-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spring-boot-admin-console-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spring-boot-admin-console/finops/spring-boot-admin-console-finops.yml
  title: ''
  type: FinOps
  url: finops/spring-boot-admin-console-finops.yml
- group: other
  href: https://artifacts.apis.io/spring-boot-admin-console/capabilities/spring-boot-admin-console-capability-edges.yml
  title: Spring Boot Admin Console Business Capability Map
  type: CapabilityMap
  url: capabilities/spring-boot-admin-console-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/codecentric/spring-boot-admin/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/codecentric/spring-boot-admin/blob/master/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/spring-boot-admin-console/agentic-access/spring-boot-admin-console-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spring-boot-admin-console-agentic-access.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.codecentric.de/feed/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/codecentric/spring-boot-admin
- group: operate
  title: ''
  type: Issue Tracker
  url: https://github.com/codecentric/spring-boot-admin/issues
- group: start
  title: ''
  type: Getting Started Guide
  url: https://codecentric.github.io/spring-boot-admin/current/#getting-started
- group: docs
  title: ''
  type: Reference Documentation
  url: https://codecentric.github.io/spring-boot-admin/current/
- group: other
  title: ''
  type: Maven Central
  url: https://mvnrepository.com/artifact/de.codecentric/spring-boot-admin
- group: commercial
  title: ''
  type: License
  url: https://github.com/codecentric/spring-boot-admin/blob/master/LICENSE
- group: operate
  title: ''
  type: Community
  url: https://gitter.im/codecentric/spring-boot-admin
created: '2024-01-01'
description: Spring Boot Admin is a community project by codecentric AG that provides a web-based administration UI for managing and monitoring Spring Boot applications. It visualizes Spring Boot Actuator endpoints in a graphical interface and provides application registration, health monitoring, log level management, metric graphs, instance lifecycle event tracking, and notification integrations (email, Slack, PagerDuty, OpsGenie, Hipchat, Teams, Telegram).
examples:
- key_count: 2
  name: Spring Boot Admin Console Get Instance Health Example
  slug: spring-boot-admin-console-get-instance-health-example
- key_count: 2
  name: Spring Boot Admin Console List Applications Example
  slug: spring-boot-admin-console-list-applications-example
- key_count: 2
  name: Spring Boot Admin Console Register Application Example
  slug: spring-boot-admin-console-register-application-example
finops:
- has_sources: true
  method: generated
  name: Spring Boot Admin Console Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: spring-boot-admin-console-finops
  template: false
image: https://raw.githubusercontent.com/codecentric/spring-boot-admin/master/spring-boot-admin-docs/src/site/resources/images/spring-boot-admin-logo.png
json_schemas:
- name: Spring Boot Admin Instance Event
  property_count: 6
  slug: spring-boot-admin-console-event
- name: Spring Boot Admin Instance
  property_count: 10
  slug: spring-boot-admin-console-instance
json_structures:
- name: Spring Boot Admin Console Structure
  property_count: 0
  slug: spring-boot-admin-console-structure
jsonld:
- class_count: 6
  name: Spring Boot Admin Console Context
  property_count: 22
  slug: spring-boot-admin-console-context
layout: provider
modified: '2026-05-19'
name: Spring Boot Admin Console
nav: Providers
network: true
overview: 'Spring Boot Admin Console publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Applications API, Events API, Instances API, and 4 more. Tagged areas include Actuators, Administration, Java, Microservices, and Monitoring.


  The Spring Boot Admin Console catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Spring Boot Admin Console''s developer surface includes engineering blog and 14 more developer resources.'
plans:
- name: Spring Boot Admin Console Plans Pricing
  plan_count: 1
  slug: spring-boot-admin-console-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: Spring Boot Admin Console Rate Limits
  slug: spring-boot-admin-console-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Spring Boot Admin Console — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: spring-boot-admin-console-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Spring Boot Admin Console API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 4
  slug: spring-boot-admin-console-rules
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.81
  coverage:
    artifact_dirs: 16
    catalog_earned: 51.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 57.7
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 23.8
  previous_composite: 25.8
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
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spring-boot-admin-console/spring-boot-admin-console-2026-10-11T130247.png
slug: spring-boot-admin-console
tags:
- Actuators
- Administration
- Java
- Microservices
- Monitoring
- Spring Boot
---
