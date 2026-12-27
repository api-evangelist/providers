---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/food-market-hub/security/food-market-hub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/food-market-hub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.foodmarkethub.com/
- group: company
  title: ''
  type: Blog
  url: https://www.foodmarkethub.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.foodmarkethub.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://web.foodmarkethub.com/login
- group: start
  title: ''
  type: Login
  url: https://web.foodmarkethub.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.foodmarkethub.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.foodmarkethub.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.foodmarkethub.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/food-market-hub/terms/food-market-hub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/food-market-hub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/food-market-hub/privacy/food-market-hub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/food-market-hub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/food-market-hub/eligibility/food-market-hub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/food-market-hub-eligibility.yml
created: '2026-07-17'
description: Food Market Hub is a cloud-based procurement, inventory, and supply-chain management platform for food-and-beverage businesses, founded in Malaysia and headquartered in Petaling Jaya, Selangor. It automates back-end operations for restaurants, cafes, and central kitchens — connecting F&B outlets with their suppliers and central kitchens to handle purchase-order creation, smart ordering, inventory tracking, food-cost and wastage control, supplier management, and real-time reporting. The platform serves brands such as KFC, Pizza Hut, Salad Atelier, and Kenny Hills alongside thousands of independent restaurants across Southeast Asia (Malaysia, Indonesia, and China), and is delivered through web and iOS/Android mobile apps. Food Market Hub is a 500 Global portfolio company. As of this profile the company exposes no public developer API, developer portal, or API documentation; integrations (including POS sales-data connections) are handled directly by the company.
image: https://cdn.prod.website-files.com/63280e66165b79e6af275cae/633156197c78b521f118a5be_fmh_logo_square_256.png
layout: provider
modified: '2026-07-19'
name: Food Market Hub
nav: Providers
network: true
overview: 'Food Market Hub is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Restaurant, Supply Chain, and Procurement.


  Food Market Hub''s developer surface includes engineering blog, pricing, signup flow, support, and 8 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.31
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 15.3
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
screenshot: https://apis.io/screenshots/food-market-hub/food-market-hub-2026-07-25T214914.png
security:
- kind: domain-security
  name: Food Market Hub Domain Security
  slug: food-market-hub-domain-security
  summary_line: TLSv1.3 · DMARC
slug: food-market-hub
tags:
- Company
- Food and Beverage
- Restaurant
- Supply Chain
- Procurement
- Inventory
- Hospitality
- Software-as-a-Service
- Southeast Asia
website: https://www.foodmarkethub.com/
---
