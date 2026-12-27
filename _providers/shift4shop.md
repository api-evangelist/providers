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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'RESTful web service for managing all aspects of a Shift4Shop online store including products, categories, orders, customers, coupons, and store configuration. Supports GET, POST, PUT, and DELETE HTTP '
  name: Shift4Shop REST API
  slug: shift4shop-rest-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/shift4shop/security/shift4shop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shift4shop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shift4shop.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apirest.3dcart.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/3dcart
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shift4shop
- group: company
  title: ''
  type: Blog
  url: https://blog.shift4shop.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shift4shop.com/plans.html
- group: operate
  title: ''
  type: StatusPage
  url: https://shift4payments.statuspage.io/
- group: other
  title: ''
  type: X
  url: https://twitter.com/Shift4Shop
- group: commercial
  href: https://artifacts.apis.io/shift4shop/plans/shift4shop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shift4shop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shift4shop/rate-limits/shift4shop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shift4shop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shift4shop/finops/shift4shop-finops.yml
  title: ''
  type: FinOps
  url: finops/shift4shop-finops.yml
created: 2026-06-13
description: Shift4Shop (formerly 3dcart) is an e-commerce platform providing a REST API for managing products, categories, orders, customers, coupons, and store configuration data. The API enables developers to build integrations, automate fulfillment, synchronize inventory, and manage the full lifecycle of an online store programmatically.
finops:
- has_sources: false
  method: generated
  name: Shift4Shop Finops
  primary_unit: ''
  service_category: ''
  slug: shift4shop-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shift4shop.png
layout: provider
modified: '2026-06-13'
name: Shift4Shop
nav: Providers
network: true
overview: 'Shift4Shop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Shopping Cart, Product, Order, and Customers.


  Shift4Shop''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Shift4Shop Plans Pricing
  plan_count: 5
  slug: shift4shop-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Shift4Shop Rate Limits
  slug: shift4shop-rate-limits
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 17.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shift4shop/shift4shop-2026-06-20T193805.png
security:
- kind: domain-security
  name: Shift4Shop Domain Security
  slug: shift4shop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shift4shop
tags:
- E-Commerce
- Shopping Cart
- Product
- Order
- Customers
- Categories
- Coupons
- Inventory
website: https://www.shift4shop.com/
---
