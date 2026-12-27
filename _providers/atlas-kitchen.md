---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Atlas Agentic Access
  operation_count: 54
  slug: atlas-kitchen-agentic-access
  summary_line: 54 operations · 23 acting
api_count: 3
apis:
- baseURL: https://api.atlas.kitchen/accounts/v1
  baseurl_source: declared
  description: Delivery addresses the signed-in diner has saved.
  name: Atlas Addresses API
  slug: atlas-kitchen-addresses-api
- baseURL: https://api.atlas.kitchen/admin/v1
  baseurl_source: declared
  description: Brands the merchant operates. Each outlet trades under a brand.
  name: Atlas Brands API
  slug: atlas-kitchen-brands-api
- baseURL: https://api.atlas.kitchen/storefronts/v1
  baseurl_source: declared
  description: 'Manage the shopping cart — create, configure, add/remove items, apply promos, and review pricing. ### Cart lifecycle 1. `POST /cart` — create empty cart 2. `PATCH /cart` — set outlet, fulfilment type,'
  name: Atlas Cart API
  slug: atlas-kitchen-cart-api
- baseURL: https://api.atlas.kitchen/admin/v1
  baseurl_source: declared
  description: Create POS carts for dine-in orders with optional upfront payment.
  name: Atlas Carts API
  slug: atlas-kitchen-carts-api
- baseURL: https://api.atlas.kitchen/admin/v1
  baseurl_source: declared
  description: Create and inspect prepaid cash vouchers for external gift-card or voucher integrations.
  name: Atlas Cash Vouchers API
  slug: atlas-kitchen-cash-vouchers-api
- baseURL: https://api.atlas.kitchen/storefronts/v1
  baseurl_source: declared
  description: Retrieve merchant configuration, outlet details, service hours, delivery fees, and content (announcements, banners, popups). Start here — `GET /channel` gives you the outlets you can order from, inclu
  name: Atlas Channel API
  slug: atlas-kitchen-channel-api
- baseURL: https://api.atlas.kitchen/accounts/v1
  baseurl_source: declared
  description: The signed-in diner's points and wallet promotions.
  name: Atlas Loyalty API
  slug: atlas-kitchen-loyalty-api
- baseURL: https://api.atlas.kitchen/storefronts/v1
  baseurl_source: declared
  description: 'Browse menus for a specific outlet and serving date. Returns the full catalog: sections, items with prices, configurable items with modifier groups, stock levels, timeslots, and availability. ### How '
  name: Atlas Menu API
  slug: atlas-kitchen-menu-api
- baseURL: https://api.atlas.kitchen/admin/v1
  baseurl_source: declared
  description: Manage merchant menus with full hierarchy — sections, items, modifier groups, and modifiers. The `POST /menus` endpoint is an **upsert by identifier** — it creates a new menu or updates an existing on
  name: Atlas Menus API
  slug: atlas-kitchen-menus-api
- baseURL: https://api.atlas.kitchen/storefronts/v1
  baseurl_source: declared
  description: 'Convert a paid cart into a confirmed order. Call `POST /cart/order` after the diner completes payment. This endpoint: 1. Validates the cart (items, timeslot, minimum order) 2. Checks payment status **'
  name: Atlas Order API
  slug: atlas-kitchen-order-api
- baseURL: https://api.atlas.kitchen/admin/v1
  baseurl_source: declared
  description: Physical outlets for the merchant. Outlet IDs are used across the API — stocks, tables, timeslots, and order creation all take an `outlet_id`.
  name: Atlas Outlets API
  slug: atlas-kitchen-outlets-api
- baseURL: https://api.atlas.kitchen/storefronts/v1
  baseurl_source: declared
  description: 'Create a payment intent to generate a hosted payment page URL. ### Flow 1. Call `POST /payment_intents` → receive `atlas_pay_url` 2. Redirect the diner to `atlas_pay_url` 3. Diner enters payment detai'
  name: Atlas Payment API
  slug: atlas-kitchen-payment-api
- baseURL: https://api.atlas.kitchen/accounts/v1
  baseurl_source: declared
  description: The signed-in diner's details.
  name: Atlas Profile API
  slug: atlas-kitchen-profile-api
- baseURL: https://api.atlas.kitchen/accounts/v1
  baseurl_source: declared
  description: Request a one-time code and sign the diner in.
  name: Atlas Sign in API
  slug: atlas-kitchen-sign-in-api
- baseURL: https://api.atlas.kitchen/admin/v1
  baseurl_source: declared
  description: Item stock levels for an outlet on a given serving date.
  name: Atlas Stocks API
  slug: atlas-kitchen-stocks-api
- baseURL: https://api.atlas.kitchen/admin/v1
  baseurl_source: declared
  description: Table layouts for outlets.
  name: Atlas Tables API
  slug: atlas-kitchen-tables-api
- baseURL: https://api.atlas.kitchen/admin/v1
  baseurl_source: declared
  description: Pickup and delivery timeslots for an outlet on a given serving date.
  name: Atlas Timeslots API
  slug: atlas-kitchen-timeslots-api
- baseURL: https://api.atlas.kitchen/admin/v1
  baseurl_source: declared
  description: Sync user records from external systems. Creates or updates users with support for guest users, external ID linking, and account creation.
  name: Atlas Users API
  slug: atlas-kitchen-users-api
- baseURL: https://api.atlas.kitchen/accounts/v1
  baseurl_source: declared
  description: The signed-in diner's past orders with this merchant.
  name: Atlas Orders API
  slug: atlas-kitchen-orders-api
artifact_total: 46
common:
- group: agent
  href: https://artifacts.apis.io/atlas-kitchen/agentic-access/atlas-kitchen-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/atlas-kitchen-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/atlas-kitchen/rate-limits/atlas-kitchen-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/atlas-kitchen-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/atlas-kitchen/plans/atlas-kitchen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atlas-kitchen-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/atlas-kitchen/rules/atlas-kitchen-rules.yml
  title: ''
  type: Spectral
  url: rules/atlas-kitchen-rules.yml
- group: design
  href: https://artifacts.apis.io/atlas-kitchen/json-ld/atlas-kitchen-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/atlas-kitchen-context.jsonld
- group: design
  href: https://artifacts.apis.io/atlas-kitchen/vocabulary/atlas-kitchen-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/atlas-kitchen-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/atlas-kitchen/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/atlas-kitchen/data-model/atlas-kitchen-data-model.yml
  title: ''
  type: DataModel
  url: data-model/atlas-kitchen-data-model.yml
- group: design
  href: https://artifacts.apis.io/atlas-kitchen/conventions/atlas-kitchen-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/atlas-kitchen-conventions.yml
- group: design
  href: https://artifacts.apis.io/atlas-kitchen/conventions/atlas-kitchen-conventions.yml
  title: ''
  type: Conventions
  url: conventions/atlas-kitchen-conventions.yml
- group: design
  href: https://artifacts.apis.io/atlas-kitchen/lifecycle/atlas-kitchen-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/atlas-kitchen-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/atlas-kitchen/errors/atlas-kitchen-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/atlas-kitchen-problem-types.yml
- group: design
  href: https://artifacts.apis.io/atlas-kitchen/conformance/atlas-kitchen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atlas-kitchen-conformance.yml
- group: other
  href: https://artifacts.apis.io/atlas-kitchen/overlays/atlas-kitchen-accounts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/atlas-kitchen-accounts-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/atlas-kitchen/llms/atlas-kitchen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atlas-kitchen-llms.txt
- group: other
  href: https://artifacts.apis.io/atlas-kitchen/a2a/atlas-kitchen-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/atlas-kitchen-a2a.yml
- group: agent
  href: https://artifacts.apis.io/atlas-kitchen/well-known/atlas-kitchen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atlas-kitchen-well-known.yml
- group: other
  href: https://artifacts.apis.io/atlas-kitchen/hosts/atlas-kitchen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atlas-kitchen-hosts.yml
- group: build
  href: https://artifacts.apis.io/atlas-kitchen/integrations/atlas-kitchen-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/atlas-kitchen-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/atlas-kitchen/vendors/atlas-kitchen-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atlas-kitchen-vendors.yml
- group: build
  href: https://artifacts.apis.io/atlas-kitchen/packages/atlas-kitchen-packages.yml
  title: ''
  type: SDKs
  url: packages/atlas-kitchen-packages.yml
- group: build
  href: https://artifacts.apis.io/atlas-kitchen/packages/atlas-kitchen-packages.yml
  title: ''
  type: Packages
  url: packages/atlas-kitchen-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.atlas.kitchen/get-started/onboarding
- group: auth
  href: https://artifacts.apis.io/atlas-kitchen/authentication/atlas-kitchen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atlas-kitchen-authentication.yml
- group: auth
  href: https://artifacts.apis.io/atlas-kitchen/security/atlas-kitchen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlas-kitchen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atlas.kitchen
- group: docs
  title: ''
  type: Documentation
  url: https://help.atlas.kitchen/connect/overview
- group: operate
  title: ''
  type: Support
  url: https://help.atlas.kitchen/
- group: design
  title: ''
  type: Webhooks
  url: https://help.atlas.kitchen/connect/webhooks/setup
- group: agent
  title: ''
  type: LLMsTxt
  url: https://help.atlas.kitchen/llms.txt
- group: start
  title: ''
  type: Login
  url: https://portal.atlas.kitchen/
- group: company
  title: ''
  type: Blog
  url: https://atlaskitchen.notion.site/atlas-blog
- group: commercial
  title: ''
  type: Pricing
  url: https://atlaskitchen.notion.site/Atlas-bundled-plans-d72d84dc7036478797fd09055041a94f
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atlaskitchen.notion.site/Atlas-Online-Terms-of-Use-dedd931f781f4d609ce784461f245690
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atlaskitchen.notion.site/Atlas-Online-Privacy-Policy-c256dd2a5fa64f1eb903d03b04f6ea3d
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/eatwithatlas
created: '2026-12-09'
description: 'Atlas (atlas.kitchen) is a Singapore-based, Y Combinator-backed all-in-one restaurant operating system covering point of sale, online storefronts and ordering, self-ordering kiosks, kitchen operations, third-party delivery logistics, food platform integrations, customer loyalty and AI-powered tools such as Ask Atlas. Through Atlas Connect it publishes open APIs: a Storefront API for building custom ordering experiences (menus, carts, payments, orders), an Accounts API for diner sign-in, profiles, addresses and loyalty points, and a paid Admin API for syncing menus, creating orders, managing users and querying inventory, plus webhooks for event notifications.'
image: https://cdn.prod.website-files.com/662630642b31a27be39b6066/66434cbc64eb2d26336caee1_Altas%20Open%20Graph.png
json_schemas:
- name: AddressInput
  property_count: 6
  slug: atlas-kitchen-address-input
- name: Address
  property_count: 8
  slug: atlas-kitchen-address
- name: AvailabilitiesResponse
  property_count: 7
  slug: atlas-kitchen-availabilities-response
- name: Banner
  property_count: 14
  slug: atlas-kitchen-banner
- name: Cart
  property_count: 29
  slug: atlas-kitchen-cart
- name: CartUpdateRequest
  property_count: 20
  slug: atlas-kitchen-cart-update-request
- name: CashVoucherCreateRequest
  property_count: 1
  slug: atlas-kitchen-cash-voucher-create-request
- name: CashVoucher
  property_count: 12
  slug: atlas-kitchen-cash-voucher
- name: OrderCreateRequest
  property_count: 21
  slug: atlas-kitchen-order-create-request
- name: Order
  property_count: 44
  slug: atlas-kitchen-order
- name: OrderUpdateRequest
  property_count: 9
  slug: atlas-kitchen-order-update-request
- name: OtpRecipient
  property_count: 4
  slug: atlas-kitchen-otp-recipient
- name: Outlet
  property_count: 14
  slug: atlas-kitchen-outlet
- name: PaymentBreakdown
  property_count: 23
  slug: atlas-kitchen-payment-breakdown
- name: PointTransaction
  property_count: 10
  slug: atlas-kitchen-point-transaction
- name: Profile
  property_count: 8
  slug: atlas-kitchen-profile
- name: WalletPromotion
  property_count: 15
  slug: atlas-kitchen-wallet-promotion
jsonld:
- class_count: 61
  name: Atlas Kitchen Context
  property_count: 256
  slug: atlas-kitchen-context
layout: provider
modified: '2026-12-09'
name: Atlas
nav: Providers
network: true
overview: 'Atlas publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Addresses API, Brands API, Cart API, and 16 more. Tagged areas include Company, Restaurant, Point-of-Sale, Online Ordering, and Food and Beverage.


  The Atlas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Atlas'' developer surface includes getting-started guide, authentication, documentation, support, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: Atlas Plans Pricing
  plan_count: 6
  slug: atlas-kitchen-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 4
  name: Atlas Rate Limits
  slug: atlas-kitchen-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Atlas API Rules
  rule_count: 55
  severity_counts:
    error: 44
    hint: 0
    info: 5
    warn: 6
  slug: atlas-kitchen-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 53.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.77
  coverage:
    artifact_dirs: 28
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 65.1
    developer_ergonomics: 48.3
    discoverability: 80.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Atlas Authentication
  slug: atlas-kitchen-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Atlas Domain Security
  slug: atlas-kitchen-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: atlas-kitchen-admin-menu-orders
  slug: atlas-kitchen-admin-menu-orders
  url: https://artifacts.apis.io/atlas-kitchen/skills/atlas-kitchen-admin-menu-orders.md
- name: atlas-kitchen-diner-loyalty
  slug: atlas-kitchen-diner-loyalty
  url: https://artifacts.apis.io/atlas-kitchen/skills/atlas-kitchen-diner-loyalty.md
- name: atlas-kitchen-storefront-checkout
  slug: atlas-kitchen-storefront-checkout
  url: https://artifacts.apis.io/atlas-kitchen/skills/atlas-kitchen-storefront-checkout.md
slug: atlas-kitchen
tags:
- Company
- Restaurant
- Point-of-Sale
- Online Ordering
- Food and Beverage
- Loyalty
- Webhook
- Singapore
website: https://atlas.kitchen
---
