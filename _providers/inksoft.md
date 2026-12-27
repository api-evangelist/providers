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
    auth_clarity: served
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
  score: 8.8
  scored_at: '2026-12-26'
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
- group: agent
  href: https://artifacts.apis.io/inksoft/well-known/inksoft-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inksoft-well-known.yml
- group: other
  href: https://artifacts.apis.io/inksoft/hosts/inksoft-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/inksoft-hosts.yml
- group: other
  href: https://artifacts.apis.io/inksoft/vendors/inksoft-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/inksoft-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inksoft.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inksoft.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.inksoft.com/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.inksoft.com/get-started/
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
  type: APIReference
  url: https://demo.inksoft.com/demo?Page=Api2
- group: commercial
  href: https://artifacts.apis.io/inksoft/plans/inksoft-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inksoft-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/inksoft/finops/inksoft-finops.yml
  title: ''
  type: FinOps
  url: finops/inksoft-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.inksoft.com/blog/
coverage:
  checked: '2026-12-19'
  detail: InkSoft API 2 is documented but requires a paid license and account, blocking public access.
  evidence:
  - status: 200
    url: https://help.inksoft.com/hc/en-us/articles/46724035939739-InkSoft-API-2
  reason: auth-required
  state: gated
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


  InkSoft''s developer surface includes pricing, getting-started guide, API reference, engineering blog, and 12 more developer resources.'
plans:
- name: InkSoft Plans Pricing
  plan_count: 3
  slug: inksoft-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: InkSoft Rate Limits
  slug: inksoft-rate-limits
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 17.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.61
  coverage:
    artifact_dirs: 14
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 62.5
    operational_transparency: 4.8
  previous_composite: 17.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
