---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'RESTful API providing access to all Rentvine property management data including properties, units, leases, tenants, maintenance requests, work orders, financials, owner accounts, and portals. Enables '
  name: Rentvine REST API
  slug: rentvine-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/rentvine/security/rentvine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rentvine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rentvine.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rentvine.com/
- group: company
  title: ''
  type: Blog
  url: https://www.rentvine.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rentvine.com/pricing
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rentvine
- group: other
  title: ''
  type: X
  url: https://twitter.com/Rentvine_
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Launch-Engine/rentvine
- group: design
  href: https://artifacts.apis.io/rentvine/json-ld/rentvine.json
  title: ''
  type: JSONLD
  url: json-ld/rentvine.json
- group: commercial
  href: https://artifacts.apis.io/rentvine/plans/rentvine-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rentvine-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rentvine/rate-limits/rentvine-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rentvine-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rentvine/finops/rentvine-finops.yml
  title: ''
  type: FinOps
  url: finops/rentvine-finops.yml
created: 2026-06-13
description: Rentvine is a modern property management platform offering a fully open RESTful API for managing properties, leases, tenants, maintenance requests, financials, and owner portals. The API provides real-time data access and supports custom integrations, workflow automation, and third-party software connectivity. API access is included with all subscriptions at no additional cost, with no usage restrictions or rate limit quotas published.
finops:
- has_sources: false
  method: generated
  name: Rentvine Finops
  primary_unit: ''
  service_category: ''
  slug: rentvine-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rentvine.png
layout: provider
modified: '2026-06-13'
name: Rentvine
nav: Providers
network: true
overview: 'Rentvine is listed with 1 API on the [APIs.io](https://apis.io/) network: REST API. Tagged areas include Property Management, Real Estate, Leasing, Tenant Management, and Maintenance.


  Rentvine''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Rentvine Plans Pricing
  plan_count: 1
  slug: rentvine-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: Rentvine Rate Limits
  slug: rentvine-rate-limits
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 20.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 18.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rentvine/rentvine-2026-06-20T192858.png
security:
- kind: domain-security
  name: Rentvine Domain Security
  slug: rentvine-domain-security
  summary_line: TLSv1.2 · DMARC
slug: rentvine
tags:
- Property Management
- Real Estate
- Leasing
- Tenant Management
- Maintenance
- Trust Accounting
- Owner Portals
- REST API
website: https://www.rentvine.com/
---
