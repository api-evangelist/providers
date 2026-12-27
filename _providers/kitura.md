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
- description: Kitura is an open source web framework for server-side Swift, originally built by IBM. The project enabled developers to build web applications and REST APIs in Swift with support for databases, WebSo
  name: Kitura
  slug: kitura
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/kitura/plans/kitura-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kitura-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kitura/rate-limits/kitura-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kitura-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kitura/finops/kitura-finops.yml
  title: ''
  type: FinOps
  url: finops/kitura-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.kitura.dev/news/
- group: company
  title: ''
  type: Website
  url: https://kitura.dev
- group: auth
  href: https://artifacts.apis.io/kitura/security/kitura-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kitura-domain-security.yml
created: '2024-11-07'
description: Kitura was an open source web framework for server-side Swift, originally developed by IBM, that allowed developers to use Swift for building web applications and REST APIs with support for databases, WebSockets, and OpenAPI. The project is now archived and no longer actively maintained, but remains a useful historical reference for server-side Swift API development.
finops:
- has_sources: false
  method: generated
  name: Kitura Finops
  primary_unit: request
  service_category: API
  slug: kitura-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kitura.png
layout: provider
modified: '2026-10-06'
name: Kitura
nav: Providers
network: true
overview: 'Kitura is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Archived, Deployment, Framework, Server-Side Swift, and Web.


  Kitura''s developer surface includes engineering blog and 5 more developer resources.'
plans:
- name: Kitura Plans Pricing
  plan_count: 3
  slug: kitura-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Kitura Rate Limits
  slug: kitura-rate-limits
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kitura/kitura-2026-06-20T184053.png
security:
- kind: domain-security
  name: Kitura Domain Security
  slug: kitura-domain-security
  summary_line: TLSv1.3
slug: kitura
tags:
- Archived
- Deployment
- Framework
- Server-Side Swift
- Web
website: https://kitura.dev
---
