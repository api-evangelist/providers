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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Furniture API Agentic Access
  operation_count: 5
  slug: furniture-api-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://furniture-api.fly.dev
  baseurl_source: spec
  description: Product catalog, inventory, and merchandising operations
  name: Furniture API Products API
  slug: furniture-api-products-api
artifact_total: 8
collections:
- collection_type: open
  name: Furniture Products API
  slug: open-furniture-api-products-api
- collection_type: open
  name: Furniture API
  slug: open-furniture-api
common:
- group: commercial
  href: https://artifacts.apis.io/furniture-api/plans/furniture-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/furniture-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/furniture-api/rate-limits/furniture-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/furniture-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/furniture-api/finops/furniture-api-finops.yml
  title: ''
  type: FinOps
  url: finops/furniture-api-finops.yml
- group: agent
  href: https://artifacts.apis.io/furniture-api/agentic-access/furniture-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/furniture-api-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://furniture-api.fly.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://furniture-api.fly.dev/
created: '2025-02-24'
description: Furniture API is a service that provides developers with access to a wide range of furniture data and resources through a simple and easy-to-use interface. This API allows users to retrieve information on various types of furniture, including furniture models, prices, availability, and more. Developers can use this data to enhance their applications, websites, and online platforms by incorporating detailed furniture listings, product images, and other relevant information.
finops:
- has_sources: false
  method: generated
  name: Furniture API Finops
  primary_unit: request
  service_category: API
  slug: furniture-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/furniture-api.png
layout: provider
modified: '2026-05-19'
name: Furniture API
nav: Providers
network: true
overview: 'Furniture API publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Products API. Tagged areas include Furniture, Product, and E-Commerce.


  The Furniture API catalog on APIs.io includes 1 Spectral governance ruleset.


  Furniture API''s developer surface includes documentation and 5 more developer resources.'
plans:
- name: Furniture API Plans Pricing
  plan_count: 3
  slug: furniture-api-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: Furniture API Rate Limits
  slug: furniture-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Furniture API API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: furniture-api-rules
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 21.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.3
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 46.7
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 18.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/furniture-api/furniture-api-2026-06-20T181622.png
slug: furniture-api
tags:
- Furniture
- Product
- E-Commerce
website: https://furniture-api.fly.dev/
---
