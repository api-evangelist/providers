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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 12
apis:
- description: 'Seller authorization flow: a Lazada seller grants a registered Lazada Open Platform app permission to call Lazada APIs on their shop''s behalf, issuing access and refresh tokens scoped per region.'
  name: Lazada Seller Authorization (OAuth) API
  slug: authorization
- description: Create, update, retrieve, and remove products and SKUs; manage variations, attributes, images, and stock; submit to Lazada Category Tree and Category Attribute APIs.
  name: Lazada Product API
  slug: product
- description: Retrieve Lazada's hierarchical category tree, category attributes, and category-specific attribute values used to structure product submissions.
  name: Lazada Category API
  slug: category
- description: Retrieve orders, order items, order details, and buyer information; pack orders into shipments; set status to ready-to-ship and packed; cancel and reject orders.
  name: Lazada Order API
  slug: order
- description: Generate shipping labels (AWB), retrieve shipment providers, manifest pickups, and fetch shipment tracking information across Lazada's regional logistics network (LEX) and 3PL partners.
  name: Lazada Logistics API
  slug: logistics
- description: Retrieve transaction details, fee breakdowns, payout history, and invoice records used by sellers and ERPs to reconcile Lazada marketplace settlements.
  name: Lazada Finance API
  slug: finance
- description: Retrieve shop information, seller performance, store categories, store taxonomy, and seller-account metadata.
  name: Lazada Shop / Seller API
  slug: shop
- description: Create, update, list, and remove seller-level promotions — vouchers (collectible, shop-wide, item-level), FlexiCombo bundles, and product-level discounts.
  name: Lazada Promotion API
  slug: promotion
- description: Upload images to Lazada's CDN-backed image library and retrieve the image URLs used when creating or updating products.
  name: Lazada Image API
  slug: image
- description: Retrieve return requests, return order details, and refund status; submit return acceptance or rejection actions and coordinate reverse-logistics pickup.
  name: Lazada Returns / Reverse API
  slug: returns
- description: Bidirectional buyer-seller messaging API for in-app conversations on Lazada — including sending and retrieving chat sessions, message lists, and templated responses.
  name: Lazada Chat (IM) API
  slug: chat-message
- description: Subscribe to push notifications for order, return, item, and IM events; verify message signatures and ack deliveries from Lazada's message channel.
  name: Lazada Push Notification API
  slug: push-message
artifact_total: 17
common:
- group: auth
  title: ''
  type: Security
  url: https://asrctenant.security.alibaba.com/#/tenant/13
- group: auth
  href: https://artifacts.apis.io/lazada/well-known/lazada-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lazada-security.txt
- group: agent
  href: https://artifacts.apis.io/lazada/well-known/lazada-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lazada-well-known.yml
- group: other
  href: https://artifacts.apis.io/lazada/hosts/lazada-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lazada-hosts.yml
- group: build
  href: https://artifacts.apis.io/lazada/integrations/lazada-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lazada-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/lazada/packages/lazada-packages.yml
  title: ''
  type: SDKs
  url: packages/lazada-packages.yml
- group: build
  href: https://artifacts.apis.io/lazada/packages/lazada-packages.yml
  title: ''
  type: Packages
  url: packages/lazada-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lazada
- group: commercial
  href: https://artifacts.apis.io/lazada/plans/lazada-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lazada-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lazada/rate-limits/lazada-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lazada-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lazada/finops/lazada-finops.yml
  title: ''
  type: FinOps
  url: finops/lazada-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.lazada.com/
- group: auth
  href: https://artifacts.apis.io/lazada/security/lazada-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lazada-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lazada/security/lazada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lazada-domain-security.yml
- group: other
  title: ''
  type: Marketplace
  url: https://www.lazada.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.lazada.com/
- group: docs
  title: ''
  type: Documentation
  url: https://open.lazada.com/apps/doc/doc?nodeId=10557
- group: other
  title: ''
  type: APIExplorer
  url: https://open.lazada.com/apps/doc/api
- group: other
  title: ''
  type: SellerCenter
  url: https://sellercenter.lazada.com/
- group: start
  title: ''
  type: BrandPortal
  url: https://brands.lazada.com/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.alibabagroup.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.lazada.com/en/about/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lazada/
coverage:
  checked: '2026-12-09'
  detail: The Lazada developer portal (open.lazada.com) serves only HTML documentation with no OpenAPI/AsyncAPI/GraphQL spec discovered.
  evidence:
  - status: 200
    url: https://open.lazada.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-23'
description: Lazada Group is a Southeast Asian e-commerce platform owned by Alibaba Group since 2016, operating localized marketplaces in Singapore, Malaysia, Indonesia, Thailand, the Philippines, and Vietnam. Lazada Open Platform enables sellers and developers to integrate with Lazada’s marketplace, offering APIs for product management, order processing, logistics, payments, and marketing. The platform supports multiple regional sites, providing localized experiences and tools for businesses to scale across Southeast Asia.openapi.lazada.com) provides a partner-facing REST API for sellers, brands, ERP / OMS vendors, and TP (TaoBao Partner) developers — covering Product / Category catalog, Order processing, Logistics and shipping label generation, Finance and payout reconciliation, Shop and Seller profile, Promotion management (vouchers, FlexiCombo, Sponsored Solutions), Image / asset upload, Returns and reverse logistics, and Bidirectional message webhooks. Authentication uses an App Key
  + App Secret plus a per-seller access token issued via OAuth-style seller authorization, with all requests signed using HMAC-SHA256 in Alibaba's TOP signature scheme.
finops:
- has_sources: false
  method: generated
  name: Lazada Finops
  primary_unit: ''
  service_category: API
  slug: lazada-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lazada.png
layout: provider
modified: '2026-05-23'
name: Lazada
nav: Providers
network: true
overview: 'Lazada is listed with 12 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Marketplace, Southeast Asia, Alibaba, and Order.


  Lazada''s developer surface includes documentation and 22 more developer resources.'
plans:
- name: Lazada Plans Pricing
  plan_count: 1
  slug: lazada-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Lazada Rate Limits
  slug: lazada-rate-limits
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 16.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.41
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 83.9
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 16.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lazada/lazada-2026-06-20T184341.png
security:
- kind: domain-security
  name: Lazada Domain Security
  slug: lazada-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lazada Vulnerability Disclosure
  slug: lazada-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lazada
tags:
- E-Commerce
- Marketplace
- Southeast Asia
- Alibaba
- Order
- Product
- Logistics
- Lazada
website: https://www.lazada.com/
---
