---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/mod-pizza/rate-limits/mod-pizza-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mod-pizza-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/mod-pizza/llms/mod-pizza-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mod-pizza-llms.txt
- group: commercial
  href: https://artifacts.apis.io/mod-pizza/plans/mod-pizza-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mod-pizza-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/mod-pizza/security/mod-pizza-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mod-pizza-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://modpizza.com/
- group: company
  title: ''
  type: Blog
  url: https://modpizza.com/blog/
- group: company
  title: ''
  type: News
  url: https://modpizza.com/news/
- group: operate
  title: ''
  type: Support
  url: https://modpizza.com/contact-us/
- group: operate
  title: ''
  type: FAQ
  url: https://modpizza.com/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://modpizza.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://modpizza.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MOD-PIZZA
- group: other
  title: ''
  type: Locations
  url: https://locations.modpizza.com/
- group: other
  title: ''
  type: OnlineOrdering
  url: https://orders.modpizza.com/
- group: other
  title: ''
  type: Menu
  url: https://modpizza.com/menu/
- group: other
  title: ''
  type: Loyalty
  url: https://modpizza.com/rewards/
- group: other
  title: ''
  type: Franchising
  url: https://modpizza.com/franchising/
- group: company
  title: ''
  type: Careers
  url: https://modpizza.com/careers/
- group: commercial
  href: https://artifacts.apis.io/mod-pizza/terms/mod-pizza-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mod-pizza-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mod-pizza/privacy/mod-pizza-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mod-pizza-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mod-pizza/eligibility/mod-pizza-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mod-pizza-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mod-pizza/ai-preferences/mod-pizza-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mod-pizza-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mod-pizza/data-license/mod-pizza-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mod-pizza-data-license.yml
coverage:
  checked: '2026-08-25'
  detail: 'MOD Pizza is a fast-casual restaurant chain that consumes restaurant-technology SaaS rather than publishing software: online ordering at orders.modpizza.com is a Koala-powered Next.js storefront calling api.koala.io, the MOD Rewards app ships under Punchh''s com.punchh.mod bundle, and locations.modpizza.com is served from Yext''s pages CDN -- so every machine-readable contract in the guest journey belongs to a vendor, not to MOD Pizza, which serves no OpenAPI, GraphQL, MCP or .well-known document on any host it controls and has 0 public repositories in its own github.com/MOD-PIZZA organization.'
  evidence:
  - status: 404
    url: https://modpizza.com/openapi.json
  - status: 404
    url: https://modpizza.com/llms.txt
  - status: 404
    url: https://modpizza.com/.well-known/api-catalog
  - status: 307
    url: https://orders.modpizza.com/.well-known/agent-card.json
  - status: 404
    url: https://locations.modpizza.com/openapi.json
  - status: 200
    url: https://api.github.com/orgs/MOD-PIZZA
  reason: not-a-software-company
  state: none
created: '2026-08-25'
description: 'MOD Pizza is a Seattle-based fast-casual restaurant chain built around individually sized, made-to-order artisan-style pizzas and salads sold at one fixed price regardless of how many of its 40-plus toppings, finishing sauces and dressings a guest chooses. The company operates and franchises hundreds of locations across the United States and runs a digital guest surface consisting of a WordPress marketing site, a Yext-powered store locator, a Koala-powered online ordering storefront at orders.modpizza.com, and a Punchh-powered MOD Rewards loyalty app on iOS and Android. MOD Pizza is a consumer of restaurant-technology APIs rather than a publisher of them: as of this profiling pass it operates no developer program, publishes no OpenAPI, AsyncAPI, GraphQL or MCP contract, and exposes no partner or franchisee API documentation on any host it controls. Delivery is fulfilled through third-party marketplaces such as DoorDash rather than a first-party delivery API.'
image: https://modpizza.com/wp-content/uploads/2021/12/260518_olo_image_square_01-23-1024x1024.jpg
layout: provider
modified: '2026-08-25'
name: MOD Pizza
nav: Providers
network: true
overview: 'MOD Pizza is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Food and Beverage, Fast Casual, and Pizza.


  MOD Pizza''s developer surface includes engineering blog, product news, support, FAQ, and 19 more developer resources.'
plans:
- name: MOD Pizza Plans Pricing
  plan_count: 0
  slug: mod-pizza-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: MOD Pizza Rate Limits
  slug: mod-pizza-rate-limits
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.95
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mod-pizza/mod-pizza-2026-09-02T150623.png
security:
- kind: domain-security
  name: MOD Pizza Domain Security
  slug: mod-pizza-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mod-pizza
tags:
- Company
- Restaurant
- Food and Beverage
- Fast Casual
- Pizza
- Retail
- Consumer
- Loyalty
- Online Ordering
- Franchising
website: https://modpizza.com/
---
