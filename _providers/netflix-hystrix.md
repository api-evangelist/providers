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
- description: Netflix Hystrix is a latency and fault tolerance library designed to isolate points of access to remote systems, services, and third-party libraries, stop cascading failure, and enable resilience in c
  name: Netflix Hystrix
  slug: netflix-hystrix
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/netflix-hystrix/plans/netflix-hystrix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/netflix-hystrix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/netflix-hystrix/rate-limits/netflix-hystrix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/netflix-hystrix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/netflix-hystrix/finops/netflix-hystrix-finops.yml
  title: ''
  type: FinOps
  url: finops/netflix-hystrix-finops.yml
- group: company
  title: ''
  type: Website
  url: https://github.com/Netflix/Hystrix
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Netflix/Hystrix/wiki
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/Netflix/Hystrix/wiki/Getting-Started
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Netflix
- group: other
  title: ''
  type: Javadoc
  url: http://netflix.github.com/Hystrix/javadoc
- group: operate
  title: ''
  type: Issues
  url: https://github.com/Netflix/Hystrix/issues
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/Netflix/Hystrix/releases
created: '2026-03-26'
description: Netflix Hystrix is a latency and fault tolerance library designed to isolate points of access to remote systems, services, and third-party libraries, stop cascading failure, and enable resilience in complex distributed systems where failure is inevitable. Now in maintenance mode, with Resilience4j recommended as a replacement.
finops:
- has_sources: false
  method: generated
  name: Netflix Hystrix Finops
  primary_unit: request
  service_category: API
  slug: netflix-hystrix-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/netflix-hystrix.png
json_schemas:
- name: Netflix Hystrix Command Configuration
  property_count: 1
  slug: hystrix-command-configuration
layout: provider
modified: '2026-03-26'
name: Netflix Hystrix
nav: Providers
network: true
overview: 'Netflix Hystrix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Circuit Breaker, Fault Tolerance, Java, Latency, and Maintenance Mode.


  The Netflix Hystrix catalog on APIs.io includes 1 Spectral governance ruleset.


  Netflix Hystrix''s developer surface includes documentation, getting-started guide, release notes, and 7 more developer resources.'
plans:
- name: Netflix Hystrix Plans Pricing
  plan_count: 3
  slug: netflix-hystrix-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Netflix Hystrix Rate Limits
  slug: netflix-hystrix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Netflix Hystrix — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: netflix-hystrix-jsonschema-spectral-rules
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 18.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.36
  coverage:
    artifact_dirs: 7
    catalog_earned: 46.7
    catalog_earned_first_party: 0.0
    catalog_gap: 68.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 8.6
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 16.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/netflix-hystrix/netflix-hystrix-2026-06-20T190155.png
slug: netflix-hystrix
tags:
- Circuit Breaker
- Fault Tolerance
- Java
- Latency
- Maintenance Mode
- Microservices
- Netflix
- Resilience
---
