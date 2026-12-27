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
- description: Fiber is an Express-inspired web framework for Go built on Fasthttp for building fast and scalable microservices and APIs.
  name: Fiber
  slug: fiber
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/fiber/plans/fiber-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fiber-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fiber/rate-limits/fiber-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fiber-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fiber/finops/fiber-finops.yml
  title: ''
  type: FinOps
  url: finops/fiber-finops.yml
- group: auth
  href: https://artifacts.apis.io/fiber/security/fiber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fiber-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gofiber.io/
created: '2026-03-26'
description: Fiber is an Express-inspired web framework for Go built on Fasthttp for building fast and scalable microservices and APIs.
finops:
- has_sources: false
  method: generated
  name: Fiber Finops
  primary_unit: request
  service_category: API
  slug: fiber-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fiber.png
json_schemas:
- name: Fiber App Configuration
  property_count: 28
  slug: fiber-configuration
layout: provider
modified: '2026-03-26'
name: Fiber
nav: Providers
network: true
overview: 'Fiber is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Microservices.


  The Fiber catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: Fiber Plans Pricing
  plan_count: 3
  slug: fiber-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Fiber Rate Limits
  slug: fiber-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Fiber — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: fiber-jsonschema-spectral-rules
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 10.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.07
  coverage:
    artifact_dirs: 8
    catalog_earned: 36.7
    catalog_earned_first_party: 0.0
    catalog_gap: 78.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 8.6
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 7.1
  previous_composite: 8.1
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
screenshot: https://apis.io/screenshots/fiber/fiber-2026-06-20T181148.png
security:
- kind: domain-security
  name: Fiber Domain Security
  slug: fiber-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fiber
tags:
- Microservices
website: https://gofiber.io/
---
