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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Sylius REST API is built on API Platform and provides endpoints for all core eCommerce operations including product catalog management, order processing, customer management, payment handling, shi
  name: Sylius REST API
  slug: sylius-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/sylius/security/sylius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sylius-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sylius.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sylius.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Sylius
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sylius/
- group: company
  title: ''
  type: Blog
  url: https://sylius.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://sylius.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/Sylius
- group: commercial
  href: https://artifacts.apis.io/sylius/plans/sylius-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sylius-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sylius/rate-limits/sylius-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sylius-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sylius/finops/sylius-finops.yml
  title: ''
  type: FinOps
  url: finops/sylius-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sylius/sylius-ai-dev-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sylius/sylius-mate-extension
created: 2026-06-13
description: Sylius is an open-source headless eCommerce platform built on PHP, Symfony, and API Platform. It provides a comprehensive REST API for managing products, product variants, orders, carts, customers, payments, shipments, promotions, and customizable shop configuration. The API uses JWT authentication and generates OpenAPI documentation automatically, making it well-suited for headless commerce architectures and custom storefront implementations.
finops:
- has_sources: false
  method: generated
  name: Sylius Finops
  primary_unit: ''
  service_category: ''
  slug: sylius-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sylius.png
jsonld:
- class_count: 0
  name: Sylius Context
  property_count: 8
  slug: sylius-context
layout: provider
modified: '2026-06-13'
name: Sylius
nav: Providers
network: true
overview: 'Sylius is listed with 1 API on the [APIs.io](https://apis.io/) network: REST API. Tagged areas include E-Commerce, Open Source, Headless Commerce, REST API, and Symfony.


  The Sylius catalog on APIs.io includes 1 JSON-LD context.


  Sylius'' developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Sylius Plans Pricing
  plan_count: 4
  slug: sylius-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Sylius Rate Limits
  slug: sylius-rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 19.5
      score: 6.3
      weight: 0.15
    base: 22.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.94
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.0
    catalog_earned_first_party: 0.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 36.5
    developer_ergonomics: 17.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 20.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sylius/sylius-2026-06-20T194814.png
security:
- kind: domain-security
  name: Sylius Domain Security
  slug: sylius-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sylius
tags:
- E-Commerce
- Open Source
- Headless Commerce
- REST API
- Symfony
- PHP
- Product
- Order
- Payments
- Shipments
- Customers
website: https://sylius.com/
---
