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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-11-28'
api_count: 4
apis:
- description: GraphQL queries for the dispensaries/retailers connected to your Dutchie Plus account - retailer metadata, address, hours, accepted order types (pickup/delivery), and pricing types (recreational/medic
  name: Dutchie Plus Retailers API
  slug: dutchie-plus-retailers-api
- description: The core headless-storefront query. `menu(filter, pagination)` returns a retailer's live product catalog - each Product carries brand, category, strainType, description, image, CBD/THC potency, and pr
  name: Dutchie Plus Menu API
  slug: dutchie-plus-menu-api
- description: GraphQL queries for a retailer's active specials, deals, and promotions - the discount programs surfaced on the menu that produce the special variant prices (specialPriceRec / specialPriceMed) returne
  name: Dutchie Plus Specials API
  slug: dutchie-plus-specials-api
- description: The stateful cart and order lifecycle via GraphQL mutations - `createCheckout`, `addItem`, `updateQuantity`, `removeItem`, and `updateCheckout` (order type / pricing type), plus the `checkout(id)` que
  name: Dutchie Plus Checkout API
  slug: dutchie-plus-checkout-api
artifact_total: 11
collections:
- collection_type: open
  name: Dutchie Plus GraphQL API
  slug: open-dutchie
common:
- group: company
  title: ''
  type: Blog
  url: https://dutchie.com/business/blog
- group: auth
  href: https://artifacts.apis.io/dutchie/security/dutchie-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dutchie-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dutchie/security/dutchie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dutchie-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GetDutchie
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dutchie
- group: company
  title: ''
  type: Website
  url: https://dutchie.com
- group: docs
  title: ''
  type: Documentation
  url: https://plus.dutchie.com/plus/docs
- group: commercial
  href: https://artifacts.apis.io/dutchie/plans/dutchie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dutchie-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dutchie/rate-limits/dutchie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dutchie-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dutchie/finops/dutchie-finops.yml
  title: ''
  type: FinOps
  url: finops/dutchie-finops.yml
created: '2026-07-03'
description: Dutchie is a cannabis retail technology platform providing point of sale, ecommerce, and payments for dispensaries. Its headless commerce product, Dutchie Plus, exposes a GraphQL API (endpoint https://plus.dutchie.com/plus/2021-07/graphql) that lets developers build fully custom, branded dispensary storefronts against Dutchie's ecommerce backend - querying retailer menus, products, variants, potency, and specials, and driving a stateful cart/checkout that respects cannabis compliance, inventory, taxes, and per-state rules. Requests are GraphQL POST operations authenticated with a per-retailer Bearer API key. Note - Dutchie has announced a 2026 sunset/deprecation of the Plus headless commerce API.
finops:
- has_sources: true
  method: generated
  name: Dutchie Finops
  primary_unit: ''
  service_category: Commerce and Retail
  slug: dutchie-finops
  template: false
graphqls:
- description: Dutchie Plus is Dutchie's headless cannabis-commerce API. It lets developers build
  name: Dutchie Plus GraphQL API
  slug: dutchie-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dutchie.png
layout: provider
modified: '2026-10-06'
name: Dutchie
nav: Providers
network: true
overview: 'Dutchie is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cannabis, Dispensary, Retail, E-Commerce, and Point-of-Sale.


  Dutchie''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
plans:
- name: Dutchie Plans Pricing
  plan_count: 2
  slug: dutchie-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: Dutchie Rate Limits
  slug: dutchie-rate-limits
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 19.5
      score: 10.7
      weight: 0.15
    base: 21.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 2.4
    discoverability: 71.4
    operational_transparency: 19.0
  previous_composite: 19.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dutchie Domain Security
  slug: dutchie-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Dutchie Vulnerability Disclosure
  slug: dutchie-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dutchie
tags:
- Cannabis
- Dispensary
- Retail
- E-Commerce
- Point-of-Sale
- Headless Commerce
- GraphQL
- Menus
- Checkout
website: https://dutchie.com
---
