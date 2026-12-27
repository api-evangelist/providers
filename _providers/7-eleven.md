---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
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
api_count: 0
artifact_total: 19
common:
- group: commercial
  href: https://artifacts.apis.io/7-eleven/plans/7-eleven-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/7-eleven-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/7-eleven/rate-limits/7-eleven-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/7-eleven-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/7-eleven/finops/7-eleven-finops.yml
  title: ''
  type: FinOps
  url: finops/7-eleven-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.7-eleven.com/blog
- group: auth
  href: https://artifacts.apis.io/7-eleven/security/7-eleven-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/7-eleven-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ok7-eleven
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/7-eleven
- group: company
  title: ''
  type: Website
  url: https://www.7-eleven.com/
- group: start
  title: ''
  type: Login
  url: https://www.7-eleven.com/account/sign-in
- group: start
  title: ''
  type: Signup
  url: https://www.7-eleven.com/account/sign-up
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: auth
  title: ''
  type: Compliance
  url: ''
created: '2026-05-05'
description: A global convenience store chain offering everyday essentials, snacks, and beverages. Known for its 24/7 operations and Slurpee brand drinks.
features:
- description: Digital loyalty program where customers earn points on qualifying purchases redeemable for free products and exclusive offers.
  name: 7Rewards Loyalty Program
- description: On-demand delivery service for convenience store items, food, and beverages from local 7-Eleven stores.
  name: 7NOW Delivery
- description: In-app mobile checkout enabling customers to scan and pay without using a register inside participating stores.
  name: Mobile Checkout
- description: Locate nearby 7-Eleven stores with hours, fuel pricing, and in-store services.
  name: Store Locator
- description: Real-time fuel prices for 7-Eleven and Speedway branded fuel stations.
  name: Fuel Pricing
- description: Accept Apple Pay, Google Pay, and 7-Eleven Wallet for in-store and online purchases.
  name: Mobile Payments
finops:
- has_sources: true
  method: generated
  name: 7-Eleven Finops
  primary_unit: ''
  service_category: Retail / Convenience
  slug: 7-eleven-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/7-eleven.png
integrations:
- description: Speedway convenience stores and fuel locations are part of 7-Eleven's North American retail footprint.
  name: Speedway
- description: Apple Pay tokenized payment acceptance for in-store and in-app purchases.
  name: Apple Pay
- description: Google Pay tokenized payment acceptance for in-store and in-app purchases.
  name: Google Pay
- description: Third-party delivery integration making 7-Eleven inventory available through the DoorDash marketplace.
  name: DoorDash
- description: Third-party delivery integration making 7-Eleven inventory available through Uber Eats.
  name: Uber Eats
layout: provider
modified: '2026-10-06'
name: 7-Eleven
nav: Providers
network: true
overview: '7-Eleven is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail and Convenience Stores.


  7-Eleven''s developer surface includes engineering blog, signup flow, authentication, and 7 more developer resources.'
plans:
- name: 7-Eleven Plans Pricing
  plan_count: 1
  slug: 7-eleven-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: 7-Eleven Rate Limits
  slug: 7-eleven-rate-limits
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 11.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.93
  coverage:
    artifact_dirs: 9
    catalog_earned: 21.0
    catalog_earned_first_party: 0.0
    catalog_gap: 94.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 30.4
    operational_transparency: 9.5
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/7-eleven/7-eleven-2026-06-20T162752.png
security:
- kind: domain-security
  name: 7-Eleven Domain Security
  slug: 7-eleven-domain-security
  summary_line: TLSv1.3 · DMARC
slug: 7-eleven
tags:
- Retail
- Convenience Stores
use_cases:
- description: Customer engagement and retention through points-based loyalty rewards and personalized offers.
  name: Loyalty Engagement
- description: Last-mile delivery of convenience goods, food, and beverages to consumers in metro areas.
  name: Convenience Delivery
- description: In-app ordering, payment, and pickup for convenience store products.
  name: Mobile Commerce
- description: Branded retail fuel sales through 7-Eleven and Speedway fuel locations.
  name: Fuel Retail
website: https://www.7-eleven.com/
---
