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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Gelato Agentic Access
  operation_count: 18
  slug: gelato-agentic-access
  summary_line: 18 operations · 5 acting
api_count: 1
apis:
- baseURL: https://order.gelatoapis.com
  baseurl_source: declared
  description: The Ecommerce API from Gelato — 4 operation(s) for ecommerce.
  name: Gelato Ecommerce API
  phrasing_intents:
  - id: listStoreProducts
    intent: List a store's products
    question: What products are in my connected store?
  - id: getStoreProduct
    intent: Get one product from a store
    question: How do I look up a single product in my store?
  - id: createProductFromTemplate
    intent: Create a product from a template
    question: How do I create a new product in my store from a template?
  - id: getTemplate
    intent: Get a product template
    question: What does a product template contain?
  phrasing_ops: 4
  slug: gelato-ecommerce-api
- baseURL: https://order.gelatoapis.com
  baseurl_source: declared
  description: The Orders API from Gelato — 5 operation(s) for orders.
  name: Gelato Orders API
  phrasing_intents:
  - id: createOrder
    intent: Place a print-on-demand order
    question: How do I place a new order with Gelato for fulfillment?
  - id: searchOrders
    intent: Search orders by status, date or country
    question: Which of my orders have not been fulfilled yet?
  - id: quoteOrder
    intent: Get a quote for products to a recipient
    question: How much will it cost to ship these products to a recipient?
  - id: getOrder
    intent: Get an order's full details
    question: What are the full details of a specific order?
  - id: patchDraftOrder
    intent: Convert a draft order into a regular order
    question: How do I convert a draft order into a regular order?
  - id: cancelOrder
    intent: Cancel an order before production
    question: Can I cancel an order that hasn't gone into production yet?
  phrasing_ops: 6
  slug: gelato-orders-api
- baseURL: https://order.gelatoapis.com
  baseurl_source: declared
  description: The Prices API from Gelato — 1 operation(s) for prices.
  name: Gelato Prices API
  phrasing_intents:
  - id: getProductPrices
    intent: Get a product's prices
    question: What does a product cost in a given country and currency?
  phrasing_ops: 1
  slug: gelato-prices-api
- baseURL: https://order.gelatoapis.com
  baseurl_source: declared
  description: The Product Catalog API from Gelato — 5 operation(s) for product catalog.
  name: Gelato Product Catalog API
  phrasing_intents:
  - id: listCatalogs
    intent: List product catalogs
    question: Which product catalogs are available to list products from?
  - id: getCatalog
    intent: Get a product catalog's attributes
    question: What product attributes and their possible values does a catalog use?
  - id: searchProducts
    intent: Search products in a catalog
    question: How do I find products in a catalog that match certain attribute values?
  - id: getProduct
    intent: Get a product's details
    question: What are the details of a specific product?
  - id: getCoverDimensions
    intent: Get cover dimensions of a multi-page product
    question: How big is the cover of a photo book with a given number of pages?
  phrasing_ops: 5
  slug: gelato-product-catalog-api
- baseURL: https://order.gelatoapis.com
  baseurl_source: declared
  description: The Shipment API from Gelato — 1 operation(s) for shipment.
  name: Gelato Shipment API
  phrasing_intents:
  - id: listShipmentMethods
    intent: List available shipment methods
    question: Which shipping methods does Gelato offer?
  phrasing_ops: 1
  slug: gelato-shipment-api
- baseURL: https://order.gelatoapis.com
  baseurl_source: declared
  description: The Stock API from Gelato — 1 operation(s) for stock.
  name: Gelato Stock API
  phrasing_intents:
  - id: getStockRegionAvailability
    intent: Check stock availability across regions
    question: Which production regions have stock for my products?
  phrasing_ops: 1
  slug: gelato-stock-api
artifact_total: 33
collections:
- collection_type: open
  name: Gelato Ecommerce API
  slug: open-gelato-ecommerce-api
- collection_type: open
  name: Gelato Ecommerce Orders API
  slug: open-gelato-orders-api
- collection_type: open
  name: Gelato Ecommerce Prices API
  slug: open-gelato-prices-api
- collection_type: open
  name: Gelato Ecommerce Product Catalog API
  slug: open-gelato-product-catalog-api
- collection_type: open
  name: Gelato Ecommerce Shipment API
  slug: open-gelato-shipment-api
- collection_type: open
  name: Gelato Ecommerce Stock API
  slug: open-gelato-stock-api
- collection_type: open
  name: Gelato API
  slug: open-gelato
common:
- group: agent
  href: https://artifacts.apis.io/gelato/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gelato/rules/gelato-rules.yml
  title: ''
  type: Spectral
  url: rules/gelato-rules.yml
- group: design
  href: https://artifacts.apis.io/gelato/json-ld/gelato-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gelato-context.jsonld
- group: design
  href: https://artifacts.apis.io/gelato/vocabulary/gelato-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gelato-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gelato/data-model/gelato-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gelato-data-model.yml
- group: auth
  href: https://artifacts.apis.io/gelato/security/gelato-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/gelato-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/gelato/errors/gelato-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gelato-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gelato/conformance/gelato-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gelato-conformance.yml
- group: other
  href: https://artifacts.apis.io/gelato/overlays/gelato-ecommerce-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gelato-ecommerce-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gelato/llms/gelato-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gelato-llms.txt
- group: other
  href: https://artifacts.apis.io/gelato/hosts/gelato-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gelato-hosts.yml
- group: build
  href: https://artifacts.apis.io/gelato/integrations/gelato-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gelato-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gelato/vendors/gelato-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gelato-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.gelato.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gelato.com/legal/terms-feedback
- group: operate
  title: ''
  type: Support
  url: https://support.gelato.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gelato.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gelato.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gelato.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.gelato.com/news
- group: start
  title: ''
  type: Login
  url: https://www.gelato.com/api/login
- group: other
  title: ''
  type: Leadership
  url: https://www.gelato.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.gelato.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.gelato.com/news
- group: other
  href: https://artifacts.apis.io/gelato/capabilities/gelato-capability-edges.yml
  title: Gelato Business Capability Map
  type: CapabilityMap
  url: capabilities/gelato-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gelato/agentic-access/gelato-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gelato-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gelato/security/gelato-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gelato-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gelato/security/gelato-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gelato-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gelato/authentication/gelato-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gelato-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.gelato.com
- group: docs
  title: ''
  type: Documentation
  url: https://dashboard.gelato.com/docs/
- group: commercial
  href: https://artifacts.apis.io/gelato/plans/gelato-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gelato-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gelato/rate-limits/gelato-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gelato-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gelato/finops/gelato-finops.yml
  title: ''
  type: FinOps
  url: finops/gelato-finops.yml
coverage:
  checked: '2026-12-09'
  detail: OpenAPI specs are behind authentication (401 responses) on all subdomains.
  evidence:
  - status: 401
    url: https://order.gelatoapis.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-06-25'
description: Gelato operates a global, distributed print-on-demand production network that lets ecommerce sellers produce and ship products locally in 30+ countries. The Gelato API exposes REST endpoints across dedicated subdomains for orders, the product catalog, pricing and stock, shipment methods, ecommerce store products and templates, plus webhooks - all authenticated with an X-API-KEY header.
finops:
- has_sources: true
  method: generated
  name: Gelato Finops
  primary_unit: ''
  service_category: Print on Demand and Fulfillment
  slug: gelato-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gelato.png
json_schemas:
- name: Catalog
  property_count: 3
  slug: gelato-catalog
- name: CreateOrderRequest
  property_count: 7
  slug: gelato-create-order-request
- name: Order
  property_count: 11
  slug: gelato-order
- name: Price
  property_count: 6
  slug: gelato-price
- name: Product
  property_count: 8
  slug: gelato-product
- name: QuoteOrderRequest
  property_count: 5
  slug: gelato-quote-order-request
- name: SearchOrdersRequest
  property_count: 10
  slug: gelato-search-orders-request
- name: ShipmentMethod
  property_count: 7
  slug: gelato-shipment-method
- name: StoreProduct
  property_count: 10
  slug: gelato-store-product
jsonld:
- class_count: 12
  name: Gelato Context
  property_count: 66
  slug: gelato-context
layout: provider
modified: '2026-10-06'
name: Gelato
nav: Providers
network: true
overview: 'Gelato publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Ecommerce API, Orders API, Prices API, and 3 more. Tagged areas include Print on Demand, E-Commerce, Fulfillment, Distributed Production, and Order.


  The Gelato catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gelato''s developer surface includes support, pricing, changelog, engineering blog, authentication, documentation, and 28 more developer resources.'
plans:
- name: Gelato Plans Pricing
  plan_count: 4
  slug: gelato-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 4
  name: Gelato Rate Limits
  slug: gelato-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Gelato API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 1
  slug: gelato-rules
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.44
  coverage:
    artifact_dirs: 32
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 67.1
    developer_ergonomics: 36.6
    discoverability: 76.8
    operational_transparency: 45.2
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gelato/gelato-2026-07-25T215522.png
security:
- kind: authentication
  name: Gelato Authentication
  slug: gelato-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Gelato Domain Security
  slug: gelato-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Gelato Vulnerability Disclosure
  slug: gelato-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: gelato-create-and-retrieve-order
  slug: gelato-create-and-retrieve-order
  url: https://artifacts.apis.io/gelato/skills/gelato-create-and-retrieve-order.md
- name: gelato-get-product-details
  slug: gelato-get-product-details
  url: https://artifacts.apis.io/gelato/skills/gelato-get-product-details.md
slug: gelato
tags:
- Print on Demand
- E-Commerce
- Fulfillment
- Distributed Production
- Order
website: https://www.gelato.com
---
