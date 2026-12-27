---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Bol Agentic Access
  operation_count: 69
  slug: bol-com-agentic-access
  summary_line: 69 operations · 23 acting
api_count: 1
apis:
- baseURL: https://api.bol.com/retailer/public/
  baseurl_source: declared
  description: Commissions resource
  name: Bol Commissions API
  phrasing_intents:
  - id: get-commissions
    intent: Get commissions and reductions for several EANs at once
    question: Can I get the commission and reductions for a batch of EANs in one call?
  - id: get-commission
    intent: Get the commission for one EAN
    question: What commission do I earn on a single product?
  - id: get-commission-rates
    intent: Get commission rates for several EANs (BETA)
    question: Is there a beta endpoint that returns commission rates for many products?
  phrasing_ops: 3
  slug: bol-com-commissions-api
- baseURL: https://api.bol.com/retailer/public/
  baseurl_source: declared
  description: Insights resource
  name: Bol Insights API
  phrasing_intents:
  - id: get-offer-insights
    intent: Get visits and buy box share for an offer
    question: How many visits did a particular offer get and what was its buy box percentage?
  - id: get-performance-indicators
    intent: Get weekly performance indicator scores
    question: What are my performance indicator scores for a given week?
  - id: get-product-ranks
    intent: Get a product's search or browse rank
    question: What is a product's rank on the platform for a given date?
  - id: get-sales-forecast
    intent: Forecast sales for an offer
    question: How many units do I expect to sell for an offer in the coming weeks?
  - id: get-search-terms
    intent: Get search volume for a term
    question: How often are customers searching for a given term?
  phrasing_ops: 5
  slug: bol-com-insights-api
- baseURL: https://api.bol.com/retailer/public/
  baseurl_source: declared
  description: Inventory resource
  name: Bol Inventory API
  phrasing_intents:
  - id: get-inventory
    intent: List fulfilment by bol.com stock
    question: How much stock do I have in fulfilment by bol.com?
  phrasing_ops: 1
  slug: bol-com-inventory-api
- baseURL: https://api.bol.com/retailer/public/
  baseurl_source: declared
  description: Invoice resource
  name: Bol Invoices API
  phrasing_intents:
  - id: get-invoices
    intent: List retailer invoices
    question: Which invoices have I issued to my customers over the last few weeks?
  - id: get-invoice
    intent: Get a retailer invoice
    question: How do I download a specific invoice?
  - id: get-invoice-specification
    intent: Get an invoice's transaction specification
    question: Can I see the transaction lines behind an invoice?
  phrasing_ops: 3
  slug: bol-com-invoices-api
- baseURL: https://api.bol.com/retailer/public/
  baseurl_source: declared
  description: Offer resource
  name: Bol Offers API
  phrasing_intents:
  - id: post-offer
    intent: Create a new offer
    question: How do I add a new product to the bol.com catalog?
  - id: post-offer-export
    intent: Request an offer export file
    question: Can I download all my offers as a file?
  - id: get-offer-export
    intent: Retrieve an offer export file
    question: Where do I download the offer export file I requested?
  - id: post-unpublished-offer-report
    intent: Request an unpublished offer report
    question: Which of my offers were unpublished and why?
  - id: get-unpublished-offer-report
    intent: Retrieve an unpublished offer report
    question: How do I read the unpublished offers report I requested?
  - id: get-offer
    intent: Retrieve an offer
    question: How do I look up one offer by its ID?
  - id: put-offer
    intent: Update a retailer offer
    question: How do I pause a retailer offer on the site?
  - id: delete-offer
    intent: Delete an offer
    question: How do I remove an offer from the catalog?
  phrasing_ops: 10
  slug: bol-com-offers-api
- baseURL: https://api.bol.com/retailer/public/
  baseurl_source: declared
  description: Order resource
  name: Bol Orders API
  phrasing_intents:
  - id: get-orders
    intent: List a retailer's orders
    question: What orders does a retailer have across all fulfilment methods?
  - id: cancel-order-item
    intent: Cancel an order item
    question: How do I cancel an order item a customer asked to cancel?
  - id: get-order
    intent: Get an order
    question: How many items have been shipped or cancelled on an order?
  phrasing_ops: 3
  slug: bol-com-orders-api
- baseURL: https://api.bol.com/retailer/public/
  baseurl_source: declared
  description: Products resource
  name: Bol Products API
  phrasing_intents:
  - id: get-product-categories
    intent: List product categories and subcategories
    question: What product categories and subcategories can I list my products under?
  - id: get-product-list
    intent: Search products by category, keyword or filters
    question: How do I find products in a category that match a keyword?
  - id: get-product-list-filters
    intent: Get filter options for a category or keyword
    question: Which filters can I use to narrow down products in a category?
  - id: get-product-assets
    intent: List images and videos for a product
    question: Where do I get the images and videos for a product?
  - id: get-competing-offers
    intent: List offers from other retailers for a product
    question: Which other retailers are selling a product and at what prices?
  - id: get-product-placement
    intent: Find where a product is placed in the webshop
    question: Which categories and URLs is a product placed in?
  - id: get-price-star-boundaries
    intent: Get price star boundaries for a product
    question: What price star boundaries apply to a product?
  - id: get-product-ids
    intent: Get a product's bol.com ID and related EANs
    question: What is the bol.com product ID for an EAN?
  phrasing_ops: 9
  slug: bol-com-products-api
- baseURL: https://api.bol.com/retailer/public/
  baseurl_source: declared
  description: Promotions resource
  name: Bol Promotions API
  phrasing_intents:
  - id: get-promotions
    intent: List a retailer's promotions
    question: Which promotions are running for my retailer account?
  - id: get-promotion
    intent: Get a promotion's details
    question: What are the details of a specific promotion?
  - id: get-products
    intent: List products in a promotion
    question: Which products are included in a promotion?
  phrasing_ops: 3
  slug: bol-com-promotions-api
- baseURL: https://api.bol.com/retailer/public/
  baseurl_source: declared
  description: Replenishments resource
  name: Bol Replenishments API
  phrasing_intents:
  - id: get-replenishments
    intent: List replenishments
    question: Which replenishments have I created?
  - id: post-replenishment
    intent: Create a replenishment
    question: How do I send a replenishment to bol.com?
  - id: get-delivery-dates
    intent: Get replenishment delivery dates
    question: When can I deliver a replenishment?
  - id: post-pickup-time-slots
    intent: Get pickup time slots
    question: When can I pick up my replenishment?
  - id: post-request-product-destinations
    intent: Request product destinations
    question: Where are my products going to be delivered?
  - id: get-product-destinations
    intent: Get product destinations
    question: Where was a specific replenishment delivered?
  - id: post-product-labels
    intent: Get product labels
    question: Can I print labels for my replenishment products?
  - id: get-replenishment
    intent: Get a replenishment
    question: What state is a replenishment in?
  phrasing_ops: 11
  slug: bol-com-replenishments-api
- baseURL: https://api.bol.com/retailer/public/
  baseurl_source: declared
  description: Retailers resource
  name: Bol Retailers API
  phrasing_intents:
  - id: get-retailer-information
    intent: Get a retailer's account information
    question: How do I see the details of my own retailer account?
  phrasing_ops: 1
  slug: bol-com-retailers-api
- baseURL: https://api.bol.com/retailer/public/
  baseurl_source: declared
  description: Return resource
  name: Bol Returns API
  phrasing_intents:
  - id: get-returns
    intent: List multi-item returns
    question: Which multi-item returns have I already handled?
  - id: create-return
    intent: Open a multi-item return
    question: How do I open a return for an order item?
  - id: get-return
    intent: Get a multi-item return
    question: What is the status of a specific multi-item return?
  - id: handle-return
    intent: Handle a multi-item return
    question: How do I accept a returned item and set the handling result?
  phrasing_ops: 4
  slug: bol-com-returns-api
- baseURL: https://api.bol.com/retailer/public/
  baseurl_source: declared
  description: Shipment resource
  name: Bol Shipments API
  phrasing_intents:
  - id: get-shipments
    intent: List my shipments
    question: Which of my orders have been shipped?
  - id: create-shipment
    intent: Ship items from an order
    question: How do I ship several items from one customer order?
  - id: get-invoice-requests
    intent: List customer invoice requests
    question: Which customers have asked me to send an invoice for a shipment?
  - id: upload-invoice
    intent: Upload an invoice for a shipment
    question: How do I upload an invoice for a shipment?
  - id: get-shipment
    intent: Get one shipment
    question: What are the details of a specific shipment?
  phrasing_ops: 5
  slug: bol-com-shipments-api
- baseURL: https://api.bol.com/retailer/public/
  baseurl_source: declared
  description: Shipping labels resource
  name: Bol Shipping Labels API
  phrasing_intents:
  - id: post-shipping-label
    intent: Create a shipping label
    question: How do I print a shipping label for an order?
  - id: get-delivery-options
    intent: Get delivery options for order items
    question: Which delivery options are available for my order items?
  - id: get-shipping-label
    intent: Get a shipping label
    question: How do I download a shipping label I already created?
  phrasing_ops: 3
  slug: bol-com-shipping-labels-api
- baseURL: https://api.bol.com/retailer/public/
  baseurl_source: declared
  description: Push notification subscriptions resource
  name: Bol Subscriptions API
  phrasing_intents:
  - id: get-push-notification-subscriptions
    intent: List event notification subscriptions
    question: Which event notifications am I subscribed to?
  - id: post-push-notification-subscription
    intent: Subscribe to event notifications
    question: How do I get notified when orders are placed or shipped?
  - id: get-subscription-keys
    intent: Get public keys for notification signatures
    question: Where do I get the public keys to verify push notification signatures?
  - id: post-test-push-notification
    intent: Send a test notification to a subscription
    question: Can I send a test event to check my subscription is working?
  - id: get-push-notification-subscription
    intent: Get one event notification subscription
    question: What events and destination does a specific subscription have?
  - id: put-push-notification-subscription
    intent: Update an event notification subscription
    question: How do I change the events or destination of an existing subscription?
  - id: delete-push-notification-subscription
    intent: Remove an event notification subscription
    question: How do I stop receiving events by deleting a subscription?
  phrasing_ops: 7
  slug: bol-com-subscriptions-api
- baseURL: https://api.bol.com/retailer/public/
  baseurl_source: declared
  description: Transport resource
  name: Bol Transports API
  phrasing_intents:
  - id: add-transport-information-by-transport-id
    intent: Add track and trace to a transport
    question: How do I add a track and trace code to a shipment transport?
  phrasing_ops: 1
  slug: bol-com-transports-api
artifact_total: 68
common:
- group: other
  href: https://artifacts.apis.io/bol-com/capabilities/bol-com-capability-edges.yml
  title: Bol Business Capability Map
  type: CapabilityMap
  url: capabilities/bol-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/bol-com/well-known/bol-com-bol-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bol-com-bol-security.txt
- group: agent
  href: https://artifacts.apis.io/bol-com/agentic-access/bol-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bol-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bol-com/rules/bol-com-rules.yml
  title: ''
  type: Spectral
  url: rules/bol-com-rules.yml
- group: design
  href: https://artifacts.apis.io/bol-com/json-ld/bol-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bol-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/bol-com/vocabulary/bol-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bol-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bol-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bol-com/data-model/bol-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bol-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.bol.com/nl/nl/klantenservice/a/5715110588841984/bedrijfsgegevens
- group: design
  href: https://artifacts.apis.io/bol-com/errors/bol-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bol-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bol-com/conformance/bol-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bol-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bol-com/well-known/bol-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bol-com-security.txt
- group: agent
  href: https://artifacts.apis.io/bol-com/well-known/bol-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bol-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bol-com/hosts/bol-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bol-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/bol-com/security/bol-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bol-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bol-com/security/bol-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bol-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bol.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.bol.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.bol.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.bol.com/retailer/public/Retailer-API/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://api.bol.com/retailer/public/Retailer-API/retailer-getting-started.html
- group: operate
  title: ''
  type: Support
  url: https://developers.bol.com/en/contact/
- group: company
  title: ''
  type: News
  url: https://developers.bol.com/en/news/
created: '2026-10-28'
description: Bol is a leading Dutch e‑commerce platform that connects millions of consumers with a vast marketplace of products. Through its public developer portal, Bol offers Retailer and Advertising APIs that enable partners to automate product listings, order processing, inventory management, pricing, and advertising campaigns. The APIs provide comprehensive documentation, authentication mechanisms, rate‑limit details, and support resources, allowing seamless integration for retailers and advertisers looking to sell on Bol’s marketplace.
image: https://www.bol.com/favicon.ico
json_schemas:
- name: BulkCommissionRatesMultiStatusResponse
  property_count: 2
  slug: bol-com-bulk-commission-rates-multi-status-response
- name: BulkCommissionRequest
  property_count: 1
  slug: bol-com-bulk-commission-request
- name: BulkCommissionResponse
  property_count: 1
  slug: bol-com-bulk-commission-response
- name: CancellationRequest
  property_count: 1
  slug: bol-com-cancellation-request
- name: ChangeTransportRequest
  property_count: 2
  slug: bol-com-change-transport-request
- name: CommissionProducts
  property_count: 1
  slug: bol-com-commission-products
- name: Commission
  property_count: 8
  slug: bol-com-commission
- name: CreateOfferRequest
  property_count: 9
  slug: bol-com-create-offer-request
- name: CreateReturnRequest
  property_count: 3
  slug: bol-com-create-return-request
- name: DeliveryOptionsRequest
  property_count: 1
  slug: bol-com-delivery-options-request
- name: DeliveryOptionsResponse
  property_count: 1
  slug: bol-com-delivery-options-response
- name: InventoryResponse
  property_count: 1
  slug: bol-com-inventory-response
- name: InvoiceRequestsResponse
  property_count: 1
  slug: bol-com-invoice-requests-response
- name: OfferInsights
  property_count: 1
  slug: bol-com-offer-insights
- name: Order
  property_count: 6
  slug: bol-com-order
- name: PerformanceIndicators
  property_count: 1
  slug: bol-com-performance-indicators
- name: PriceStarBoundaries
  property_count: 2
  slug: bol-com-price-star-boundaries
- name: ProcessStatus
  property_count: 8
  slug: bol-com-process-status
- name: ProductIdsResponse
  property_count: 2
  slug: bol-com-product-ids-response
- name: ProductListFiltersResponse
  property_count: 3
  slug: bol-com-product-list-filters-response
- name: ProductListRequest
  property_count: 7
  slug: bol-com-product-list-request
- name: ProductListResponse
  property_count: 2
  slug: bol-com-product-list-response
- name: ProductPlacementResponse
  property_count: 2
  slug: bol-com-product-placement-response
- name: ProductRanks
  property_count: 2
  slug: bol-com-product-ranks
- name: Products
  property_count: 1
  slug: bol-com-products
- name: Promotion
  property_count: 8
  slug: bol-com-promotion
- name: Promotions
  property_count: 1
  slug: bol-com-promotions
- name: ReducedOrders
  property_count: 1
  slug: bol-com-reduced-orders
- name: ReplenishmentResponse
  property_count: 12
  slug: bol-com-replenishment-response
- name: RetailerInformationResponse
  property_count: 10
  slug: bol-com-retailer-information-response
- name: RetailerOffer
  property_count: 12
  slug: bol-com-retailer-offer
- name: ReturnRequest
  property_count: 2
  slug: bol-com-return-request
- name: Return
  property_count: 4
  slug: bol-com-return
- name: ReturnsResponse
  property_count: 1
  slug: bol-com-returns-response
- name: SalesForecastResponse
  property_count: 5
  slug: bol-com-sales-forecast-response
- name: SearchTerms
  property_count: 1
  slug: bol-com-search-terms
- name: ShipmentRequest
  property_count: 4
  slug: bol-com-shipment-request
- name: Shipment
  property_count: 9
  slug: bol-com-shipment
- name: ShipmentsResponse
  property_count: 1
  slug: bol-com-shipments-response
- name: ShippingLabelRequest
  property_count: 2
  slug: bol-com-shipping-label-request
- name: SubscriptionRequest
  property_count: 5
  slug: bol-com-subscription-request
- name: SubscriptionResponse
  property_count: 6
  slug: bol-com-subscription-response
- name: UpdateOfferRequest
  property_count: 5
  slug: bol-com-update-offer-request
jsonld:
- class_count: 120
  name: Bol Com Context
  property_count: 223
  slug: bol-com-context
layout: provider
modified: '2026-10-28'
name: Bol
nav: Providers
network: true
overview: 'Bol publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Commissions API, Insights API, Inventory API, and 12 more. Tagged areas include E-Commerce, Retail, Marketplace, and Netherlands.


  The Bol catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bol''s developer surface includes documentation, API reference, getting-started guide, support, product news, and 18 more developer resources.'
plans:
- name: Bol Plans Pricing
  plan_count: 0
  slug: bol-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Bol Rate Limits
  slug: bol-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Bol API Rules
  rule_count: 16
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 4
  slug: bol-com-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.01
  coverage:
    artifact_dirs: 33
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 70.0
    developer_ergonomics: 48.1
    discoverability: 69.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 38.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Bol Authentication
  slug: bol-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Bol Domain Security
  slug: bol-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Bol Vulnerability Disclosure
  slug: bol-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: get-commissions
  slug: bol-com-get-commissions
  url: https://artifacts.apis.io/bol-com/skills/bol-com-get-commissions.md
- name: get-offer-insights
  slug: bol-com-get-offer-insights
  url: https://artifacts.apis.io/bol-com/skills/bol-com-get-offer-insights.md
slug: bol-com
tags:
- E-Commerce
- Retail
- Marketplace
- Netherlands
website: https://bol.com/
---
