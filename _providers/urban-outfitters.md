---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Urban Outfitters Agentic Access
  operation_count: 10
  slug: urban-outfitters-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 7
apis:
- baseURL: https://api.rakutenadvertising.com
  baseurl_source: declared
  description: Banner ads and creative assets for affiliates
  name: Urban Outfitters Creatives API
  slug: urban-outfitters-creatives-api
- baseURL: https://marketplace.urbanoutfitters.com/api
  baseurl_source: contract
  description: Inventory level management
  name: Urban Outfitters Inventory API
  slug: urban-outfitters-inventory-api
- baseURL: https://api.rakutenadvertising.com
  baseurl_source: declared
  description: Affiliate tracking link generation and management
  name: Urban Outfitters Links API
  slug: urban-outfitters-links-api
- baseURL: https://marketplace.urbanoutfitters.com/api
  baseurl_source: contract
  description: Order retrieval and management
  name: Urban Outfitters Orders API
  slug: urban-outfitters-orders-api
- baseURL: https://api.rakutenadvertising.com
  baseurl_source: declared
  description: Product catalog data for affiliate promotion
  name: Urban Outfitters Products API
  slug: urban-outfitters-products-api
- baseURL: https://api.rakutenadvertising.com
  baseurl_source: declared
  description: Commission and performance reporting for affiliates
  name: Urban Outfitters Reports API
  slug: urban-outfitters-reports-api
- baseURL: https://marketplace.urbanoutfitters.com/api
  baseurl_source: contract
  description: Shipment and fulfillment tracking
  name: Urban Outfitters Shipments API
  slug: urban-outfitters-shipments-api
artifact_total: 96
collections:
- collection_type: open
  name: Urban Outfitters Affiliate API
  slug: open-urban-outfitters-affiliate-api
- collection_type: open
  name: Urban Outfitters Affiliate Creatives API
  slug: open-urban-outfitters-creatives-api
- collection_type: open
  name: Urban Outfitters Affiliate Creatives Inventory API
  slug: open-urban-outfitters-inventory-api
- collection_type: open
  name: Urban Outfitters Affiliate Creatives Links API
  slug: open-urban-outfitters-links-api
- collection_type: open
  name: Urban Outfitters Marketplace API
  slug: open-urban-outfitters-marketplace-api
- collection_type: open
  name: Urban Outfitters Affiliate Creatives Orders API
  slug: open-urban-outfitters-orders-api
- collection_type: open
  name: Urban Outfitters Affiliate Creatives Products API
  slug: open-urban-outfitters-products-api
- collection_type: open
  name: Urban Outfitters Affiliate Creatives Reports API
  slug: open-urban-outfitters-reports-api
- collection_type: open
  name: Urban Outfitters Affiliate Creatives Shipments API
  slug: open-urban-outfitters-shipments-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/urban-outfitters/overview
- group: commercial
  href: https://artifacts.apis.io/urban-outfitters/plans/urban-outfitters-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/urban-outfitters-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/urban-outfitters/rate-limits/urban-outfitters-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/urban-outfitters-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/urban-outfitters/finops/urban-outfitters-finops.yml
  title: ''
  type: FinOps
  url: finops/urban-outfitters-finops.yml
- group: agent
  href: https://artifacts.apis.io/urban-outfitters/agentic-access/urban-outfitters-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/urban-outfitters-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/urban-outfitters/security/urban-outfitters-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urban-outfitters-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/urban-outfitters/authentication/urban-outfitters-authentication.yml
  title: ''
  type: Authentication
  url: authentication/urban-outfitters-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/urban-outfitters
- group: company
  title: ''
  type: Website
  url: https://www.urban-outfitters.com
- group: company
  title: ''
  type: Website
  url: https://www.urbanoutfitters.com
- group: start
  title: Affiliate Portal
  type: Portal
  url: https://www.urbanoutfitters.com/help/affiliate
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/urbn
- group: design
  href: https://artifacts.apis.io/urban-outfitters/json-ld/urban-outfitters-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/urban-outfitters-context.jsonld
- group: design
  href: https://artifacts.apis.io/urban-outfitters/rules/urban-outfitters-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/urban-outfitters-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/urban-outfitters/vocabulary/urban-outfitters-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/urban-outfitters-vocabulary.yaml
created: '2026-03-24'
description: Urban Outfitters is a multi-channel lifestyle retailer offering an eclectic mix of women's, men's, and kids apparel, footwear, accessories, beauty, and home goods. Part of URBN, Inc. (which also owns Anthropologie, Free People, Bhldn, and Nuuly), Urban Outfitters operates stores in the US, Europe, and Canada alongside a robust ecommerce platform. The brand provides affiliate marketing integration through the Rakuten Advertising network and a third-party seller marketplace program (UO MRKT) that accepts independent brands selling through EDI and third-party integration platforms. Urban Outfitters uses Stripe for payment processing, Stripe Connect for marketplace seller payouts, and Stripe Terminal for in-store payments.
examples:
- key_count: 2
  name: Affiliate Api Affiliate Link Create Example
  slug: affiliate-api-affiliate-link-create-example
- key_count: 3
  name: Affiliate Api Affiliate Link Example
  slug: affiliate-api-affiliate-link-example
- key_count: 8
  name: Affiliate Api Commission Report Example
  slug: affiliate-api-commission-report-example
- key_count: 7
  name: Affiliate Api Creative Example
  slug: affiliate-api-creative-example
- key_count: 1
  name: Affiliate Api Creative List Response Example
  slug: affiliate-api-creative-list-response-example
- key_count: 12
  name: Affiliate Api Product Example
  slug: affiliate-api-product-example
- key_count: 4
  name: Affiliate Api Product Search Response Example
  slug: affiliate-api-product-search-response-example
- key_count: 1
  name: Marketplace Api Inventory Update Example
  slug: marketplace-api-inventory-update-example
- key_count: 3
  name: Marketplace Api Inventory Update Response Example
  slug: marketplace-api-inventory-update-response-example
- key_count: 7
  name: Marketplace Api Order Example
  slug: marketplace-api-order-example
- key_count: 3
  name: Marketplace Api Order Item Example
  slug: marketplace-api-order-item-example
- key_count: 2
  name: Marketplace Api Order List Response Example
  slug: marketplace-api-order-list-response-example
- key_count: 6
  name: Marketplace Api Seller Product Create Example
  slug: marketplace-api-seller-product-create-example
- key_count: 10
  name: Marketplace Api Seller Product Example
  slug: marketplace-api-seller-product-example
- key_count: 4
  name: Marketplace Api Seller Product List Response Example
  slug: marketplace-api-seller-product-list-response-example
- key_count: 3
  name: Marketplace Api Shipment Create Example
  slug: marketplace-api-shipment-create-example
- key_count: 7
  name: Marketplace Api Shipment Example
  slug: marketplace-api-shipment-example
- key_count: 7
  name: Marketplace Api Shipping Address Example
  slug: marketplace-api-shipping-address-example
features:
- description: Product catalog data feeds for affiliate partners to display and link Urban Outfitters products.
  name: Affiliate Product Data Feeds
- description: Unique tracking links and banner ads through Rakuten Advertising for commission tracking.
  name: Affiliate Tracking Links
- description: EDI and API-based integration for third-party brands selling through the UO MRKT marketplace.
  name: Marketplace Seller Integration
- description: Real-time inventory synchronization between seller systems and Urban Outfitters marketplace.
  name: Inventory Sync
- description: Automated order routing and fulfillment management for marketplace sellers.
  name: Order Routing
- description: Stripe-powered payment processing for both online checkout and in-store POS via Stripe Terminal.
  name: Stripe Payments
- description: Automated marketplace seller payouts through Stripe Connect.
  name: Stripe Connect Payouts
finops:
- has_sources: false
  method: generated
  name: Urban Outfitters Finops
  primary_unit: request
  service_category: API
  slug: urban-outfitters-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/urban-outfitters.png
integrations:
- description: Affiliate network platform managing Urban Outfitters affiliate program tracking and payouts.
  name: Rakuten Advertising
- description: EDI integration platform for Urban Outfitters marketplace seller connectivity.
  name: ConnectPointz EDI
- description: Multi-channel inventory management platform with Urban Outfitters marketplace connector.
  name: SellerCloud
- description: European multi-channel selling platform with Urban Outfitters marketplace integration.
  name: e-tailize
- description: Payment processing and marketplace payout infrastructure powering all URBN brands.
  name: Stripe
- description: Alternative affiliate network offering higher commission rates for Urban Outfitters.
  name: Skimlinks
json_schemas:
- name: AffiliateLinkCreate
  property_count: 2
  slug: affiliate-api-affiliate-link-create
- name: AffiliateLink
  property_count: 3
  slug: affiliate-api-affiliate-link
- name: CommissionReport
  property_count: 8
  slug: affiliate-api-commission-report
- name: CreativeListResponse
  property_count: 1
  slug: affiliate-api-creative-list-response
- name: Creative
  property_count: 7
  slug: affiliate-api-creative
- name: Product
  property_count: 12
  slug: affiliate-api-product
- name: ProductSearchResponse
  property_count: 4
  slug: affiliate-api-product-search-response
- name: InventoryUpdateResponse
  property_count: 3
  slug: marketplace-api-inventory-update-response
- name: InventoryUpdate
  property_count: 1
  slug: marketplace-api-inventory-update
- name: OrderItem
  property_count: 3
  slug: marketplace-api-order-item
- name: OrderListResponse
  property_count: 2
  slug: marketplace-api-order-list-response
- name: Order
  property_count: 7
  slug: marketplace-api-order
- name: SellerProductCreate
  property_count: 6
  slug: marketplace-api-seller-product-create
- name: SellerProductListResponse
  property_count: 4
  slug: marketplace-api-seller-product-list-response
- name: SellerProduct
  property_count: 10
  slug: marketplace-api-seller-product
- name: ShipmentCreate
  property_count: 3
  slug: marketplace-api-shipment-create
- name: Shipment
  property_count: 7
  slug: marketplace-api-shipment
- name: ShippingAddress
  property_count: 7
  slug: marketplace-api-shipping-address
json_structures:
- name: Affiliate Api Affiliate Link Create Structure
  property_count: 2
  slug: affiliate-api-affiliate-link-create-structure
- name: Affiliate Api Affiliate Link Structure
  property_count: 3
  slug: affiliate-api-affiliate-link-structure
- name: Affiliate Api Commission Report Structure
  property_count: 8
  slug: affiliate-api-commission-report-structure
- name: Affiliate Api Creative List Response Structure
  property_count: 1
  slug: affiliate-api-creative-list-response-structure
- name: Affiliate Api Creative Structure
  property_count: 7
  slug: affiliate-api-creative-structure
- name: Affiliate Api Product Search Response Structure
  property_count: 4
  slug: affiliate-api-product-search-response-structure
- name: Affiliate Api Product Structure
  property_count: 12
  slug: affiliate-api-product-structure
- name: Marketplace Api Inventory Update Response Structure
  property_count: 3
  slug: marketplace-api-inventory-update-response-structure
- name: Marketplace Api Inventory Update Structure
  property_count: 1
  slug: marketplace-api-inventory-update-structure
- name: Marketplace Api Order Item Structure
  property_count: 3
  slug: marketplace-api-order-item-structure
- name: Marketplace Api Order List Response Structure
  property_count: 2
  slug: marketplace-api-order-list-response-structure
- name: Marketplace Api Order Structure
  property_count: 7
  slug: marketplace-api-order-structure
- name: Marketplace Api Seller Product Create Structure
  property_count: 6
  slug: marketplace-api-seller-product-create-structure
- name: Marketplace Api Seller Product List Response Structure
  property_count: 4
  slug: marketplace-api-seller-product-list-response-structure
- name: Marketplace Api Seller Product Structure
  property_count: 10
  slug: marketplace-api-seller-product-structure
- name: Marketplace Api Shipment Create Structure
  property_count: 3
  slug: marketplace-api-shipment-create-structure
- name: Marketplace Api Shipment Structure
  property_count: 7
  slug: marketplace-api-shipment-structure
- name: Marketplace Api Shipping Address Structure
  property_count: 7
  slug: marketplace-api-shipping-address-structure
jsonld:
- class_count: 26
  name: Urban Outfitters Context
  property_count: 48
  slug: urban-outfitters-context
layout: provider
modified: '2026-05-19'
name: Urban Outfitters
nav: Providers
network: true
overview: 'Urban Outfitters is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Creatives API, Inventory API, Links API, and 4 more. Tagged areas include Retail, Fashion, Apparel, E-Commerce, and Affiliates.


  The Urban Outfitters catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Urban Outfitters'' developer surface includes authentication, developer portal, and 13 more developer resources.'
plans:
- name: Urban Outfitters Plans Pricing
  plan_count: 3
  slug: urban-outfitters-plans-pricing
press:
- date: ''
  title: EX-99.1
  url: https://www.sec.gov/Archives/edgar/data/912615/000119312526233928/urbn-ex99_1.htm
- date: ''
  title: '1 Post: Urban Outfitters is deploying agentic AI ...'
  url: https://www.instagram.com/p/DVG6jf7DZ9e/
- date: ''
  title: Urban Outfitters, Inc. Partners with Inspectorio to Navigate ...
  url: https://www.businesswire.com/news/home/20251209724432/en/Urban-Outfitters-Inc.-Partners-with-Inspectorio-to-Navigate-Complex-Global-Compliance-Landscape
- date: ''
  title: Urban Outfitters uses o9 Solutions' AI tech to boost efficiency
  url: https://www.just-style.com/news/urban-outfitters-uses-o9-solutions-ai-tech-to-boost-efficiency/
- date: ''
  title: URBN Reports Record Q2 Sales and Income
  url: https://investor.urbn.com/news-releases/news-release-details/urbn-reports-record-q2-sales-and-income
random_paper: 14
rate_limits:
- limit_count: 5
  name: Urban Outfitters Rate Limits
  slug: urban-outfitters-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Urban Outfitters — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: urban-outfitters-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Urban Outfitters API Rules
  rule_count: 37
  severity_counts:
    error: 10
    hint: 9
    info: 1
    warn: 17
  slug: urban-outfitters-spectral-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.01
  coverage:
    artifact_dirs: 22
    catalog_earned: 75.0
    catalog_earned_first_party: 0.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 31.7
    developer_ergonomics: 31.4
    discoverability: 71.4
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 9
      marker_coverage: 100.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/urban-outfitters/urban-outfitters-2026-06-20T200530.png
security:
- kind: authentication
  name: Urban Outfitters Authentication
  slug: urban-outfitters-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Urban Outfitters Domain Security
  slug: urban-outfitters-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: urban-outfitters
tags:
- Retail
- Fashion
- Apparel
- E-Commerce
- Affiliates
- Marketplace
- Fortune 1000
use_cases:
- description: Bloggers, influencers, and content creators earning commissions by promoting Urban Outfitters products.
  name: Content Creator Monetization
- description: Price comparison and product discovery platforms integrating Urban Outfitters product catalog.
  name: Comparison Shopping
- description: Independent fashion and lifestyle brands expanding distribution through Urban Outfitters marketplace.
  name: Independent Brand Sales
- description: Sellers using EDI or integration platforms to sync inventory and orders with Urban Outfitters.
  name: Inventory Management
website: https://www.urban-outfitters.com
---
