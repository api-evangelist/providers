---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
  score: 13.3
  scored_at: '2026-12-26'
api_count: 18
apis:
- description: The shop authorization flow lets a Shopee seller grant a registered partner application access to their shop. The partner receives a per-shop access token (and refresh token) used for all subsequent v
  name: Shopee Shop Authorization API
  slug: auth
- description: 'Manage shop-level configuration: shop info, shop profile, shop notification, shop notice, warehouse details, and authorised category list.'
  name: Shopee Shop API
  slug: shop
- description: Create, update, retrieve, and delete products and SKUs; manage product attributes, variations, media, stock, and price; submit and check Shopee's category attribute tree.
  name: Shopee Product API
  slug: product
- description: Retrieve order list, order detail, order status updates, buyer information, and items. Supports order cancellation, split, and dispute information.
  name: Shopee Order API
  slug: order
- description: 'Manage shipping for Shopee orders: get shipping parameter, ship order, get shipping document, get tracking number, tracking info, update channel, channel list, and address.'
  name: Shopee Logistics API
  slug: logistics
- description: Retrieve return requests, return detail, dispute reasons, and offer to accept / dispute returns initiated by buyers, with proof-of-return upload and refund coordination.
  name: Shopee Returns API
  slug: returns
- description: 'Create and manage shop-level discount campaigns: add / update / delete discounts, manage discount items, and retrieve discount lists and details.'
  name: Shopee Discount API
  slug: discount
- description: Create, update, list, and end vouchers; manage voucher coverage (product / order level), display channels, and target audience for shop and platform-tier promotions.
  name: Shopee Voucher API
  slug: voucher
- description: Create and manage bundle deal promotions ("buy X for Y price") at the shop level, including bundle deal items and shop list operations.
  name: Shopee Bundle Deal API
  slug: bundle-deal
- description: Add-on Deal API supports "buy main item, get add-on at discount" promotions — including add-on deal CRUD and add-on item management.
  name: Shopee Add-on Deal API
  slug: add-on-deal
- description: Retrieve payout, escrow detail, payment method list, billing transaction info, and wallet transaction list for reconciliation of Shopee marketplace settlements.
  name: Shopee Payment API
  slug: payment
- description: Surface shop performance metrics — penalty points, listing violations, late shipment rate, cancellation rate, and other operational health indicators.
  name: Shopee Account Health API
  slug: account-health
- description: Public endpoints that do not require shop authorization — get shops by partner, refresh access token, get shop and merchants info, and warehouse / region utilities.
  name: Shopee Public API
  slug: public
- description: Subscribe to push notifications for order, item, return, logistics, payment, and shop events; manage push configurations and verify Shopee's HMAC signatures on every delivery.
  name: Shopee Push (Webhook) API
  slug: push
- description: Cross-Border Seller Center (CBSC) APIs let global sellers manage a single master product catalog and publish to one or many Shopee country shops, with per-region price and stock control.
  name: Shopee Global Product (CBSC) API
  slug: global-product
- description: Merchant-level operations for Shopee Mall and CB Merchant accounts that own multiple shops — including merchant info, shop list, and merchant warehouse management.
  name: Shopee Merchant API
  slug: merchant
- description: 'First-Mile APIs (for cross-border sellers) manage the consolidated outbound shipment from a seller''s home market into Shopee''s destination-country logistics network, including manifest generation and '
  name: Shopee First-Mile API
  slug: first-mile
- baseURL: https://partner.shopeemobile.com
  baseurl_source: declared
  description: Shopee API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-12); not the provider's own document.
  name: Shopee API
  slug: shopee-api
artifact_total: 23
common:
- group: design
  href: https://artifacts.apis.io/shopee/rules/shopee-rules.yml
  title: ''
  type: Spectral
  url: rules/shopee-rules.yml
- group: design
  href: https://artifacts.apis.io/shopee/vocabulary/shopee-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shopee-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shopee/conformance/shopee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shopee-conformance.yml
- group: other
  href: https://artifacts.apis.io/shopee/hosts/shopee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shopee-hosts.yml
- group: build
  href: https://artifacts.apis.io/shopee/packages/shopee-packages.yml
  title: ''
  type: SDKs
  url: packages/shopee-packages.yml
- group: build
  href: https://artifacts.apis.io/shopee/packages/shopee-packages.yml
  title: ''
  type: Packages
  url: packages/shopee-packages.yml
- group: commercial
  href: https://artifacts.apis.io/shopee/plans/shopee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shopee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shopee/rate-limits/shopee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shopee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shopee/finops/shopee-finops.yml
  title: ''
  type: FinOps
  url: finops/shopee-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://shopee.com/blog/
- group: company
  title: ''
  type: Website
  url: https://shopee.com
- group: auth
  href: https://artifacts.apis.io/shopee/security/shopee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shopee-domain-security.yml
- group: other
  title: ''
  type: Marketplace
  url: https://shopee.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.shopee.com/
- group: docs
  title: ''
  type: Documentation
  url: https://open.shopee.com/documents
- group: docs
  title: ''
  type: DeveloperGuide
  url: https://open.shopee.com/developer-guide
- group: other
  title: ''
  type: ShopeeMall
  url: https://shopee.sg/mall
- group: other
  title: ''
  type: SellerCenter
  url: https://seller.shopee.com/
- group: other
  title: ''
  type: ShopeePay
  url: https://shopeepay.com/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.sea.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shopee/
- group: agent
  title: ''
  type: LlmsText
  url: https://shopee.sg/llms.txt
coverage:
  checked: '2026-12-11'
  detail: Shopee Open Platform docs are served as HTML with heavy JavaScript rendering, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://open.shopee.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-23'
description: Shopee is Southeast Asia's largest e-commerce marketplace, operated by Sea Limited and active across Singapore, Indonesia, Malaysia, Thailand, the Philippines, Vietnam, Taiwan, and select markets in Latin America (Brazil, Mexico, Colombia, Chile) and Europe (Spain, Poland). Shopee Open Platform (open.shopee.com) exposes a partner / seller-facing REST API (v2) covering shop configuration, product / SKU management, order processing, logistics and shipping label generation, returns and refunds, discounts and vouchers, payments, push notifications, and global cross-border product management. Authentication uses a partner ID + partner key with per-shop access tokens issued via OAuth- style shop authorization.
finops:
- has_sources: false
  method: generated
  name: Shopee Finops
  primary_unit: ''
  service_category: API
  slug: shopee-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shopee.png
layout: provider
modified: '2026-10-06'
name: Shopee
nav: Providers
network: true
overview: 'Shopee is listed with 18 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Marketplace, Southeast Asia, Cross-Border, and Order.


  The Shopee catalog on APIs.io includes 1 Spectral governance ruleset.


  Shopee''s developer surface includes engineering blog, documentation, and 20 more developer resources.'
plans:
- name: Shopee Plans Pricing
  plan_count: 1
  slug: shopee-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: Shopee Rate Limits
  slug: shopee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Shopee API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: shopee-rules
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 16.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.74
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 9.3
    discoverability: 78.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 15.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shopee/shopee-2026-06-20T193833.png
security:
- kind: domain-security
  name: Shopee Domain Security
  slug: shopee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shopee
tags:
- E-Commerce
- Marketplace
- Southeast Asia
- Cross-Border
- Order
- Product
- Logistics
- Shopee
website: https://shopee.com
---
