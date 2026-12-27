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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Foxy Hypermedia API (hAPI) is a RESTful hypermedia API implementing HATEOAS design, giving developers complete control over Foxy store accounts. Supports managing stores, customers, transactions, '
  name: Foxy hAPI
  slug: foxycart-hapi
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/foxycart/security/foxycart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foxycart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.foxy.io/
- group: docs
  title: ''
  type: Documentation
  url: https://wiki.foxycart.com/v/2.0/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Foxy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/foxycart.com
- group: company
  title: ''
  type: Blog
  url: https://www.foxy.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.foxy.io/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.foxy.io/
- group: other
  title: ''
  type: X
  url: https://x.com/foxycart
- group: commercial
  href: https://artifacts.apis.io/foxycart/plans/foxycart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/foxycart-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/foxycart/rate-limits/foxycart-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/foxycart-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/foxycart/finops/foxycart-finops.yml
  title: ''
  type: FinOps
  url: finops/foxycart-finops.yml
created: '2026-06-13'
description: Foxy.io (formerly FoxyCart) is a developer-focused shopping cart and e-commerce platform providing a hosted hypermedia REST API (hAPI) for managing products, customers, subscriptions, transactions, and order workflows. The platform supports physical products, digital goods, subscriptions, donations, and services, and integrates with 100+ payment gateways including Stripe, PayPal, and Square. The API uses HATEOAS design with OAuth 2.0 authentication and has processed over $3 billion in transactions globally.
finops:
- has_sources: false
  method: generated
  name: Foxy.io Finops
  primary_unit: ''
  service_category: ''
  slug: foxycart-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/foxycart.png
layout: provider
modified: '2026-06-13'
name: Foxy.io
nav: Providers
network: true
overview: 'Foxy.io is listed with 1 API on the [APIs.io](https://apis.io/) network: Foxy hAPI. Tagged areas include E-Commerce, Shopping Cart, Subscription, Payments, and Transaction.


  Foxy.io''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Foxy.io Plans Pricing
  plan_count: 4
  slug: foxycart-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Foxy.io Rate Limits
  slug: foxycart-rate-limits
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    base: 27.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.57
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 33.7
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 25.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foxycart/foxycart-2026-06-20T181505.png
security:
- kind: domain-security
  name: Foxy.io Domain Security
  slug: foxycart-domain-security
  summary_line: TLSv1.3 · DMARC
slug: foxycart
tags:
- E-Commerce
- Shopping Cart
- Subscription
- Payments
- Transaction
- Customers
- Digital Products
website: https://www.foxy.io/
---
