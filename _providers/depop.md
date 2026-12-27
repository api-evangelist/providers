---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: depop Agentic Access
  operation_count: 49
  slug: depop-agentic-access
  summary_line: 49 operations · 31 acting
api_count: 2
apis:
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: Service health and status endpoints
  name: depop API status API
  phrasing_intents:
  - id: getStatus
    intent: Check whether the Depop API is up
    question: Is the Depop API up and responding right now?
  phrasing_ops: 1
  slug: depop-api-status-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: OAuth 2.0 authentication endpoints for partner integration
  name: depop Authentication API
  phrasing_intents:
  - id: exchangeToken
    intent: Exchange an authorization code or refresh token for tokens
    question: How do I turn an authorization code into access and refresh tokens?
  phrasing_ops: 1
  slug: depop-authentication-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: The Docs API from depop — 1 operation(s) for docs.
  name: depop Docs API
  phrasing_intents:
  - id: getOpenAPISpec
    intent: Get the latest OpenAPI spec
    question: Where is the latest OpenAPI specification for the Depop API?
  phrasing_ops: 1
  slug: depop-docs-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: Shop and product insights
  name: depop Insights API
  phrasing_intents:
  - id: getShopInsightsLive
    intent: Get live shop insights
    question: How many offers are waiting on my shop right now?
  - id: getProductInsightsLiveBySku
    intent: Get live insights for a product by SKU
    question: How many likes and bag adds has a particular product gotten?
  - id: getProductInsightsLiveBySlug
    intent: Get live insights for a product by slug
    question: How many likes and bag adds is this product getting?
  - id: getProductInsightsLiveByProductId
    intent: Get live insights for a product by its product ID
    question: How do I see the likes and bag adds for a product using its internal product ID?
  phrasing_ops: 4
  slug: depop-insights-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: Order management and fulfillment operations
  name: depop Orders API
  phrasing_intents:
  - id: getAllOrders
    intent: List my received orders
    question: Which orders have I received on Depop?
  - id: getOrderByPurchaseId
    intent: Get an order by purchase ID
    question: What are the details of a specific order?
  - id: markOrderAsShipped
    intent: Mark an order as shipped
    question: How do I mark an order as shipped and send tracking info?
  - id: refundOrder
    intent: Refund an order
    question: How do I refund a buyer's order?
  phrasing_ops: 4
  slug: depop-orders-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: ML-powered price recommendations and pricing guidance
  name: depop Pricing Inspiration API
  phrasing_intents:
  - id: getPricingInspiration
    intent: Get a price prediction for a listing
    question: What should I price a vintage handbag in the US?
  phrasing_ops: 1
  slug: depop-pricing-inspiration-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: General product operations
  name: depop Products API
  phrasing_intents:
  - id: createProduct
    intent: List a new product for sale
    question: How do I list a new item for sale?
  - id: getAllProducts
    intent: List my products
    question: How do I see all the products I've listed?
  phrasing_ops: 2
  slug: depop-products-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: Product operations using internal product ID identifiers
  name: depop Products - By Product ID API
  phrasing_intents:
  - id: getProductById
    intent: Get a product's details by ID
    question: How do I look up a product's details using its internal product ID?
  - id: updateProductById
    intent: Update an existing product
    question: How do I change the price and quantity of an existing product?
  - id: patchProductById
    intent: Change a product's price or quantity
    question: Can I lower the price of a product that's already for sale?
  - id: deleteProductById
    intent: Delete a product by ID
    question: How do I remove a product from my shop using its product ID?
  - id: markProductAsSoldById
    intent: Mark a product as sold
    question: How do I mark a product as sold after selling it elsewhere?
  - id: triggerPurchaseById
    intent: Test a product purchase (staging only)
    question: Can I trigger a test purchase of a product to check the flow?
  - id: triggerLikeById
    intent: Test a product like (staging only)
    question: Can I trigger a test like on a product to check the flow?
  - id: submitOfferByProductId
    intent: Send an offer to a buyer
    question: How do I send an offer to a buyer who liked my product?
  phrasing_ops: 8
  slug: depop-products-by-product-id-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: Product operations using SKU (Stock Keeping Unit) identifiers
  name: depop Products - By SKU API
  phrasing_intents:
  - id: createOrUpdateProduct
    intent: Create or update a listing by SKU
    question: How do I list a new item on Depop using its SKU?
  - id: patchProduct
    intent: Patch an existing listing by SKU
    question: Can I change the price of an item that's already on sale?
  - id: getProductBySku
    intent: Get a product by its SKU
    question: How do I look up a product's details from its SKU?
  - id: deleteProduct
    intent: Delete a product by SKU
    question: How do I remove a product from my shop using its SKU?
  - id: markProductAsSold
    intent: Mark a product as sold
    question: How do I mark an item as sold on my shop?
  - id: triggerPurchaseBySku
    intent: Test a purchase by SKU
    question: Can I test the purchase flow by triggering a sale of an item?
  - id: triggerLikeBySku
    intent: Test a like by SKU
    question: Can I test a like on an item for testing?
  - id: submitOfferBySku
    intent: Submit an offer on a product by SKU
    question: How do I send an offer to a buyer who liked my item?
  phrasing_ops: 8
  slug: depop-products-by-sku-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: Product operations using URL-friendly slug identifiers
  name: depop Products - By Slug API
  phrasing_intents:
  - id: getProductBySlug
    intent: Get a product's details from its slug
    question: How do I look up a product's details when I only have its slug?
  - id: updateProductBySlug
    intent: Update a product's details by slug
    question: How do I change the price and quantity of a product I already listed?
  - id: patchProductBySlug
    intent: Patch an on-sale product's fields by slug
    question: How do I lower the price of an item that's already on sale?
  - id: deleteProductBySlug
    intent: Delete a product by slug
    question: How do I remove a product from my shop using its slug?
  - id: markProductAsSoldBySlug
    intent: Mark a product as sold by slug
    question: How do I mark an item as sold on my shop after selling it elsewhere?
  - id: submitOfferBySlug
    intent: Submit an offer on a product for a buyer
    question: How do I make an offer on a product for a specific buyer?
  phrasing_ops: 6
  slug: depop-products-by-slug-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: Deprecated product endpoints - use By SKU or By Product ID alternatives instead
  name: depop Products - Legacy (Deprecated) API
  phrasing_intents:
  - id: createProductLegacy
    intent: Create or update a listing (legacy)
    question: How do I list a new item for sale on Depop with the legacy product endpoint?
  - id: patchProductLegacy
    intent: Change an existing listing (legacy)
    question: How do I lower the price of an item I already have listed?
  - id: getProductBySkuLegacy
    intent: Get a product by SKU (legacy)
    question: How do I look up a product's details using its SKU with the legacy API?
  - id: deleteProductLegacy
    intent: Delete a product (legacy)
    question: How do I remove a product from my shop with the legacy endpoint?
  - id: markProductAsSoldLegacy
    intent: Mark a listing as sold (legacy)
    question: How do I mark an item as sold on my shop with the legacy endpoint?
  - id: triggerPurchase
    intent: Test a sale of a product (legacy)
    question: How do I trigger a test purchase of a product for testing the flow?
  phrasing_ops: 6
  slug: depop-products-legacy-deprecated-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: Shop and seller information endpoints
  name: depop Shop Management API
  phrasing_intents:
  - id: getSellerDetails
    intent: Get my shop's seller details
    question: What seller ID and country code does my shop have?
  - id: getSellerAddresses
    intent: List my shop's addresses
    question: Which addresses are set up on my shop?
  - id: getShippingProviders
    intent: List shipping providers for an address
    question: Which shipping providers are available for a given address?
  phrasing_ops: 3
  slug: depop-shop-management-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: Webhook configuration management for receiving Depop event notifications
  name: depop Webhook Configuration API
  phrasing_intents:
  - id: getWebhooks
    intent: List my webhook configurations
    question: Which webhook URLs am I currently receiving events on?
  - id: createNewWebhookConfig
    intent: Create a webhook configuration
    question: How do I start receiving order events at my own URL?
  - id: updateWebhookConfig
    intent: Update a webhook configuration
    question: Can I change the URL a webhook sends to?
  - id: deleteWebhookConfig
    intent: Delete a webhook configuration
    question: How do I stop receiving webhooks for a URL I no longer use?
  phrasing_ops: 4
  slug: depop-webhook-configuration-api
arazzos:
- description: Create/update a Depop listing by SKU, verify it, then mark it as sold.
  name: List a product and mark it sold
  slug: depop-list-and-sell.arazzo
- description: Read an order, mark a parcel shipped with tracking, optionally refund.
  name: Order fulfillment
  slug: depop-order-fulfillment.arazzo
artifact_total: 64
asyncapis:
- description: Event surface for the Depop Selling API, generated from the webhooks section of the OpenAPI 3.1 document. Depop delivers order and product engagement events to a partner-registered HTTPS endpoint. Eve
  name: Depop Selling API — Webhooks
  slug: depop-webhooks-asyncapi
collections:
- collection_type: open
  name: Seller API status API
  slug: open-depop-api-status-api
- collection_type: open
  name: Seller API status Authentication API
  slug: open-depop-authentication-api
- collection_type: open
  name: Seller API status Docs API
  slug: open-depop-docs-api
- collection_type: open
  name: Seller API status Insights API
  slug: open-depop-insights-api
- collection_type: open
  name: Seller API status Orders API
  slug: open-depop-orders-api
- collection_type: open
  name: Seller API status Pricing Inspiration API
  slug: open-depop-pricing-inspiration-api
- collection_type: open
  name: Seller API status Products API
  slug: open-depop-products-api
- collection_type: open
  name: Seller API status Products - By Product ID API
  slug: open-depop-products-by-product-id-api
- collection_type: open
  name: Seller API status Products - By SKU API
  slug: open-depop-products-by-sku-api
- collection_type: open
  name: Seller API status Products - By Slug API
  slug: open-depop-products-by-slug-api
- collection_type: open
  name: Seller API status Products - Legacy (Deprecated) API
  slug: open-depop-products-legacy-deprecated-api
- collection_type: open
  name: Seller API status Shop Management API
  slug: open-depop-shop-management-api
common:
- group: design
  href: https://artifacts.apis.io/depop/rules/depop-rules.yml
  title: ''
  type: Spectral
  url: rules/depop-rules.yml
- group: design
  href: https://artifacts.apis.io/depop/json-ld/depop-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/depop-context.jsonld
- group: design
  href: https://artifacts.apis.io/depop/vocabulary/depop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/depop-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/depop/conventions/depop-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/depop-conventions.yml
- group: other
  href: https://artifacts.apis.io/depop/hosts/depop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/depop-hosts.yml
- group: other
  href: https://artifacts.apis.io/depop/vendors/depop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/depop-vendors.yml
- group: other
  href: https://artifacts.apis.io/depop/capabilities/depop-capability-edges.yml
  title: depop Business Capability Map
  type: CapabilityMap
  url: capabilities/depop-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/depop/overlays/depop-selling-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/depop-selling-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partnerapi.depop.com/api-docs/
- group: docs
  title: ''
  type: Documentation
  url: https://partnerapi.depop.com/api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://partnerapi.depop.com/api-docs/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://partnerapi.depop.com/api-docs/getting-started/your-first-listing/
- group: operate
  title: ''
  type: StatusPage
  url: https://depopstatus.com/
- group: operate
  title: ''
  type: Support
  url: https://depophelp.zendesk.com/
- group: company
  title: ''
  type: Blog
  url: https://engineering.depop.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/depop
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.depop.com/privacy/
- group: company
  title: ''
  type: Website
  url: https://www.depop.com/
- group: auth
  href: https://artifacts.apis.io/depop/authentication/depop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/depop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/depop/scopes/depop-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/depop-scopes.yml
- group: design
  href: https://artifacts.apis.io/depop/errors/depop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/depop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/depop/conventions/depop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/depop-conventions.yml
- group: design
  href: https://artifacts.apis.io/depop/lifecycle/depop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/depop-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/depop/lifecycle/depop-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/depop-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/depop/changelog/depop-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/depop-changelog.yml
- group: design
  href: https://artifacts.apis.io/depop/conformance/depop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/depop-conformance.yml
- group: design
  href: https://artifacts.apis.io/depop/data-model/depop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/depop-data-model.yml
- group: design
  href: https://artifacts.apis.io/depop/asyncapi/depop-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/depop-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/depop/mcp/depop-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/depop-mcp.yml
- group: agent
  href: https://artifacts.apis.io/depop/well-known/depop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/depop-well-known.yml
- group: agent
  href: https://artifacts.apis.io/depop/agentic-access/depop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/depop-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/depop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/depop/arazzo/depop-list-and-sell.arazzo.yml
  title: List a product and mark it sold
  type: Arazzo
  url: arazzo/depop-list-and-sell.arazzo.yml
- group: design
  href: https://artifacts.apis.io/depop/arazzo/depop-order-fulfillment.arazzo.yml
  title: Order fulfillment
  type: Arazzo
  url: arazzo/depop-order-fulfillment.arazzo.yml
- group: auth
  href: https://artifacts.apis.io/depop/security/depop-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/depop-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.depop.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/depop/security/depop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/depop-domain-security.yml
created: '2026-07-17'
description: 'Depop is a peer-to-peer fashion marketplace where people buy, sell and discover secondhand and unique clothing. Its Selling API is an enterprise partner API that lets approved partners automate the seller experience on Depop: create and manage listings (by SKU, product id or slug), manage orders, mark parcels shipped, issue refunds, submit and automate offers, read seller and shipping details, and pull shop and product insights. The API is OpenAPI 3.1, secured with per-shop API keys and OAuth 2.0 (Authorization Code + PKCE) with granular scopes, documents rate limits, and emits webhooks for new orders, refunds and product likes. Access is by invitation via developers@depop.com. Depop is backed by Balderton Capital, Creandum, EQT Ventures and HV Capital and is owned by Etsy.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/depop.png
json_schemas:
- name: GetWebhooksResponse
  property_count: 0
  slug: depop-get-webhooks-response
- name: MarkAsShippedRequest
  property_count: 2
  slug: depop-mark-as-shipped-request
- name: OAuthTokenResponse
  property_count: 4
  slug: depop-oauth-token-response
- name: Order
  property_count: 14
  slug: depop-order
- name: OrdersPage
  property_count: 2
  slug: depop-orders-page
- name: PatchProductRequest
  property_count: 5
  slug: depop-patch-product-request
- name: PricingInspirationRequest
  property_count: 12
  slug: depop-pricing-inspiration-request
- name: PricingInspirationResponse
  property_count: 2
  slug: depop-pricing-inspiration-response
- name: ProductCreateOrUpdateResponse
  property_count: 3
  slug: depop-product-create-or-update-response
- name: ProductCreateRequest
  property_count: 25
  slug: depop-product-create-request
- name: ProductInsightsResponse
  property_count: 4
  slug: depop-product-insights-response
- name: ProductPutRequest
  property_count: 23
  slug: depop-product-put-request
- name: Product
  property_count: 31
  slug: depop-product
- name: ProductUpdateRequest
  property_count: 24
  slug: depop-product-update-request
- name: RefundOrderRequest
  property_count: 3
  slug: depop-refund-order-request
- name: SellerAddress
  property_count: 9
  slug: depop-seller-address
- name: SellerDetails
  property_count: 3
  slug: depop-seller-details
- name: ShippingProviderInfo
  property_count: 2
  slug: depop-shipping-provider-info
- name: ShopInsightsResponse
  property_count: 5
  slug: depop-shop-insights-response
- name: Status
  property_count: 1
  slug: depop-status
- name: SubmitOfferRequest
  property_count: 4
  slug: depop-submit-offer-request
- name: WebhookCreationRequest
  property_count: 3
  slug: depop-webhook-creation-request
- name: WebhookCreationResponse
  property_count: 2
  slug: depop-webhook-creation-response
- name: WebhookUpdateRequest
  property_count: 3
  slug: depop-webhook-update-request
- name: WebhookUpdateResponse
  property_count: 4
  slug: depop-webhook-update-response
jsonld:
- class_count: 60
  name: Depop Context
  property_count: 146
  slug: depop-context
layout: provider
modified: '2026-07-18'
name: depop
nav: Providers
network: true
overview: 'depop publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including API status API, Authentication API, Docs API, and 10 more. Tagged areas include Company, Fashion, Marketplace, E-Commerce, and Resale.


  The depop catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  depop''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, changelog, and 30 more developer resources.'
random_paper: 16
rate_limits:
- limit_count: 2
  name: depop Rate Limits
  slug: depop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: depop API Rules
  rule_count: 59
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 12
  slug: depop-rules
scopes:
- name: depop Scopes
  scope_count: 7
  slug: depop-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 15.1
      score: 36.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 53.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.75
  coverage:
    artifact_dirs: 42
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 84.3
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 74.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/depop/depop-2026-07-25T211730.png
security:
- kind: authentication
  name: depop Authentication
  slug: depop-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: depop Domain Security
  slug: depop-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: depop Vulnerability Disclosure
  slug: depop-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: connect-a-depop-seller-via-oauth
  slug: depop-connect-seller-oauth
  url: https://artifacts.apis.io/depop/skills/depop-connect-seller-oauth.md
- name: fulfill-and-refund-a-depop-order
  slug: depop-fulfill-order
  url: https://artifacts.apis.io/depop/skills/depop-fulfill-order.md
- name: list-a-product-on-depop
  slug: depop-list-product
  url: https://artifacts.apis.io/depop/skills/depop-list-product.md
slug: depop
tags:
- Company
- Fashion
- Marketplace
- E-Commerce
- Resale
- Retail
- Inventory
- Order
- Sustainability
website: https://www.depop.com/
---
