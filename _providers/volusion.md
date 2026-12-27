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
    markdown_negotiation: true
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
  score: 3.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Volusion API allows merchants on Business and Prime plans to connect third-party applications with their Volusion store, enabling import and export of products, orders, customers, categories, ship
  name: Volusion API
  slug: volusion-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/volusion/security/volusion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volusion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.volusion.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.volusion.com/s/thevolusionapi
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/volusion
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/volusion
- group: company
  title: ''
  type: Blog
  url: https://www.volusion.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.volusion.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.volusion.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/volusion/
- group: commercial
  href: https://artifacts.apis.io/volusion/plans/volusion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/volusion-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/volusion/rate-limits/volusion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/volusion-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/volusion/finops/volusion-finops.yml
  title: ''
  type: FinOps
  url: finops/volusion-finops.yml
created: '2026-06-13'
description: Volusion is an all-in-one e-commerce platform that provides merchants with a REST API for managing online store products, categories, customers, orders, shipping, and inventory across Volusion-hosted stores. API access is available on Business and Prime plans.
finops:
- has_sources: false
  method: generated
  name: Volusion Finops
  primary_unit: ''
  service_category: ''
  slug: volusion-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/volusion.png
layout: provider
modified: '2026-06-13'
name: Volusion
nav: Providers
network: true
overview: 'Volusion is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Online Store, Product, Order, and Customers.


  Volusion''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Volusion Plans Pricing
  plan_count: 4
  slug: volusion-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Volusion Rate Limits
  slug: volusion-rate-limits
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.62
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 15.6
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
screenshot: https://apis.io/screenshots/volusion/volusion-2026-06-20T201133.png
security:
- kind: domain-security
  name: Volusion Domain Security
  slug: volusion-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: volusion
tags:
- E-Commerce
- Online Store
- Product
- Order
- Customers
- Inventory
- Shopping Cart
website: https://www.volusion.com
---
