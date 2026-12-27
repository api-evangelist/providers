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
api_count: 1
apis:
- description: Lagom is an open source framework for building reactive microservice systems in Java and Scala, built on top of Akka and Play Framework, designed for distributed architectures.
  name: Lagom
  slug: lagom
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/lagom/plans/lagom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lagom-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lagom/rate-limits/lagom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lagom-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lagom/finops/lagom-finops.yml
  title: ''
  type: FinOps
  url: finops/lagom-finops.yml
- group: auth
  href: https://artifacts.apis.io/lagom/security/lagom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lagom-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lightbend-inc-
- group: company
  title: ''
  type: Website
  url: https://www.lagomframework.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.lagomframework.com/documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.lagomframework.com/get-started.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lagom
- group: company
  title: ''
  type: Blog
  url: https://www.lagomframework.com/blog/
created: '2026-03-26'
description: Lagom is an open source framework for building reactive microservice systems in Java and Scala, built on top of Akka and Play Framework, designed for distributed architectures.
finops:
- has_sources: false
  method: generated
  name: Lagom Finops
  primary_unit: request
  service_category: API
  slug: lagom-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lagom.png
json_schemas:
- name: Lagom Application Configuration
  property_count: 1
  slug: lagom-config
- name: Lagom Service Descriptor
  property_count: 4
  slug: lagom-service-descriptor
layout: provider
modified: '2026-04-28'
name: Lagom
nav: Providers
network: true
overview: 'Lagom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Akka, Event Sourcing, Framework, Java, and Microservices.


  The Lagom catalog on APIs.io includes 1 Spectral governance ruleset.


  Lagom''s developer surface includes documentation, getting-started guide, engineering blog, and 7 more developer resources.'
plans:
- name: Lagom Plans Pricing
  plan_count: 3
  slug: lagom-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: Lagom Rate Limits
  slug: lagom-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Lagom — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: lagom-jsonschema-spectral-rules
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 12.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.3
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.3
    catalog_earned_first_party: 0.0
    catalog_gap: 69.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 14.3
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lagom/lagom-2026-06-20T184242.png
security:
- kind: domain-security
  name: Lagom Domain Security
  slug: lagom-domain-security
  summary_line: TLSv1.3
slug: lagom
tags:
- Akka
- Event Sourcing
- Framework
- Java
- Microservices
- Reactive
- Scala
website: https://www.lagomframework.com/
---
