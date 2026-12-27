---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
api_count: 2
apis:
- description: REST API providing property-level data including AVM valuations, rental value, land value, LTV, sales history, tax history, flood data, school info, and geographic features for US residential properti
  name: HouseCanary Analytics API
  slug: housecanary-analytics-api
- description: REST API for clients and partners to programmatically create valuation and inspection orders, receive status updates via webhook, export results, and download reports. Includes a sandbox environment f
  name: HouseCanary Order Manager API
  slug: housecanary-order-manager-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/housecanary/security/housecanary-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/housecanary-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.housecanary.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.housecanary.com/resources/developer-tools
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/housecanary
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/housecanary-inc
- group: other
  title: ''
  type: X
  url: https://twitter.com/housecanary
- group: company
  title: ''
  type: Blog
  url: https://www.housecanary.com/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.housecanary.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.housecanary.com/
- group: commercial
  href: https://artifacts.apis.io/housecanary/plans/housecanary-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/housecanary-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/housecanary/rate-limits/housecanary-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/housecanary-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/housecanary/finops/housecanary-finops.yml
  title: ''
  type: FinOps
  url: finops/housecanary-finops.yml
created: 2026-06-12
description: HouseCanary is a property analytics platform providing REST APIs for automated valuation model (AVM) data, property details, rental estimates, market forecasts, and flood/risk data across more than 100 million US residential properties. The Analytics API supports property-level endpoints including value, rental value, land value, sales history, tax history, and LTV calculations accessed via HTTP Basic Authentication. The Order Manager API allows clients to programmatically order HouseCanary valuation and inspection products and receive results via webhook. HouseCanary also offers a Python SDK and a Postman collection for integration testing.
finops:
- has_sources: false
  method: generated
  name: HouseCanary Finops
  primary_unit: ''
  service_category: ''
  slug: housecanary-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/housecanary.png
jsonld:
- class_count: 19
  name: Housecanary Context
  property_count: 0
  slug: housecanary-context
layout: provider
modified: '2026-06-12'
name: HouseCanary
nav: Providers
network: true
overview: 'HouseCanary is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Analytics API, and 1 more. Tagged areas include Real Estate, Property Analytics, AVM, Valuation, and Rental Estimates.


  The HouseCanary catalog on APIs.io includes 1 JSON-LD context.


  HouseCanary''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: HouseCanary Plans Pricing
  plan_count: 4
  slug: housecanary-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: HouseCanary Rate Limits
  slug: housecanary-rate-limits
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 26.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.12
  coverage:
    artifact_dirs: 10
    catalog_earned: 51.0
    catalog_earned_first_party: 0.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 41.3
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 25.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/housecanary/housecanary-2026-06-20T182847.png
security:
- kind: domain-security
  name: HouseCanary Domain Security
  slug: housecanary-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: housecanary
tags:
- Real Estate
- Property Analytics
- AVM
- Valuation
- Rental Estimates
- Market Forecasts
- Mortgage
- Property Data
website: https://www.housecanary.com
---
