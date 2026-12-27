---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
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
- description: Foodspark provides a restaurant data API, food and grocery pricing API, restaurant menu API, and aggregated food-delivery data sourced from 100+ platforms. Endpoint and authentication details are prov
  name: Foodspark Food Data Service
  slug: foodspark-data
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/foodspark/security/foodspark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foodspark-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/foodspark
- group: company
  title: ''
  type: Website
  url: https://www.foodspark.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.foodspark.io/food-data-api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.foodspark.io/pricing/
- group: operate
  title: ''
  type: ContactSales
  url: https://www.foodspark.io/contact/
- group: agent
  title: ''
  type: LlmsText
  url: https://www.foodspark.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/foodspark/plans/foodspark-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/foodspark-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/foodspark/rate-limits/foodspark-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/foodspark-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/foodspark/finops/foodspark-finops.yml
  title: ''
  type: FinOps
  url: finops/foodspark-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.foodspark.io/blog/
created: '2025-03-01'
description: Foodspark is a data-as-a-service platform that delivers real-time grocery, restaurant, and food-delivery data extracted from 100+ platforms including DoorDash, Uber Eats, Grubhub, Instacart, McDonald's, Starbucks, and many others. Foodspark sells access to curated food and grocery datasets rather than a publicly documented self-serve API.
finops:
- has_sources: true
  method: generated
  name: Foodspark Finops
  primary_unit: ''
  service_category: Data-as-a-Service
  slug: foodspark-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/foodspark.png
layout: provider
modified: '2026-06-02'
name: Foodspark
nav: Providers
network: true
overview: 'Foodspark is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Food, Groceries, Menus, and Restaurant.


  Foodspark''s developer surface includes documentation, pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Foodspark Plans Pricing
  plan_count: 1
  slug: foodspark-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Foodspark Rate Limits
  slug: foodspark-rate-limits
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 10.0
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
screenshot: https://apis.io/screenshots/foodspark/foodspark-2026-06-20T181412.png
security:
- kind: domain-security
  name: Foodspark Domain Security
  slug: foodspark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: foodspark
tags:
- Data
- Food
- Groceries
- Menus
- Restaurant
- Food Delivery
- Web Scraping
website: https://www.foodspark.io/
---
