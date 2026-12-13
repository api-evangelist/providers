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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-12'
api_count: 4
apis:
- description: Retrieve a web store's product catalog for building custom catalog and product-detail pages. Documented API 2 methods include GetProductCategoryList (all categories and subcategories in a store with c
  name: InkSoft Stores & Products API
  slug: inksoft-stores-products-api
- description: Browse and search the design and clip-art libraries that back the InkSoft Design Studio. Documented API 2 methods include GetStoreDesignCategoryList, GetStoreDesignList (designs in a category or match
  name: InkSoft Designs & Art API
  slug: inksoft-designs-art-api
- description: Drive an external cart and checkout flow against an InkSoft store. Documented API 2 methods include GetCart (cart contents with designs, product images, styles, sizes, and pricing), SaveCartItemNotes,
  name: InkSoft Cart & Orders API
  slug: inksoft-cart-orders-api
- description: Provision and link InkSoft user accounts for single sign-on. The documented CreateUser method creates an InkSoft account alongside your own user record and returns an InkSoft UserID, which you then pa
  name: InkSoft Users & SSO API
  slug: inksoft-users-sso-api
artifact_total: 8
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.inksoft.com/feed/
- group: auth
  href: https://artifacts.apis.io/inksoft/security/inksoft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inksoft-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/InkSoft
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/inksoft
- group: company
  title: ''
  type: Website
  url: https://www.inksoft.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.inksoft.com/hc/en-us/categories/8146540560795-InkSoft-API
- group: docs
  title: ''
  type: APIReference
  url: https://demo.inksoft.com/demo?Page=Api2
- group: commercial
  href: https://artifacts.apis.io/inksoft/plans/inksoft-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inksoft-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/inksoft/rate-limits/inksoft-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inksoft-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/inksoft/finops/inksoft-finops.yml
  title: ''
  type: FinOps
  url: finops/inksoft-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.inksoft.com/blog/
created: '2026-07-11'
description: InkSoft is a custom apparel e-commerce, online store, and design platform for screen printers, embroiderers, and print shops - part of the Inktavo family alongside Printful and GraphicsFlow. It provides hosted online stores, a browser-based Design Studio, product catalogs, art/clip-art libraries, and order management. InkSoft exposes a documented but license-gated developer surface, the InkSoft API 2, a per-store RPC-style HTTP API returning XML or JSON with CORS support. It lets partners and store owners build custom storefronts, product catalog pages, design galleries, cart and checkout flows, and single sign-on against a specific web store. API access requires an InkSoft Unlimited license and an additional monthly fee, so the reference is public but production use is account-gated.
finops:
- has_sources: true
  method: generated
  name: InkSoft Finops
  primary_unit: ''
  service_category: ''
  slug: inksoft-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/inksoft.png
layout: provider
modified: '2026-10-06'
name: InkSoft
nav: Providers
network: true
overview: 'InkSoft is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Custom Apparel, E-Commerce, Online Store, Print Shop, and Design Studio.


  InkSoft''s developer surface includes documentation, API reference, engineering blog, and 8 more developer resources.'
plans:
- name: InkSoft Plans Pricing
  plan_count: 3
  slug: inksoft-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: InkSoft Rate Limits
  slug: inksoft-rate-limits
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 10.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.75
  coverage:
    artifact_dirs: 9
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 4.8
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inksoft/inksoft-2026-07-25T222447.png
security:
- kind: domain-security
  name: InkSoft Domain Security
  slug: inksoft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inksoft
tags:
- Custom Apparel
- E-Commerce
- Online Store
- Print Shop
- Design Studio
- Screen Printing
- Product Catalog
website: https://www.inksoft.com
---
