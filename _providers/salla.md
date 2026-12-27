---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: Salla Agentic Access
  operation_count: 69
  slug: salla-agentic-access
  summary_line: 69 operations · 30 acting
api_count: 3
apis:
- description: Server-to-server event delivery covering order, product, customer, shipping, shipment, store branch, category, brand, abandoned cart, coupon, invoice, special offer, and review lifecycle events. Paylo
  name: Salla Webhooks
  slug: salla-webhooks
- description: JavaScript SDK and Twig-based theme engine for the storefront. Provides helper methods and REST proxies that let merchant themes and embedded components communicate with the Salla backend, plus a libr
  name: Salla Twilight SDK
  slug: twilight-sdk-api
- baseURL: https://api.salla.dev/admin/v2
  baseurl_source: declared
  description: The Branches API from Salla — 2 operation(s) for branches.
  name: Salla Branches API
  phrasing_intents:
  - id: listBranches
    intent: List the store's branches
    question: Which physical branches does my Salla store have set up?
  - id: createBranch
    intent: Add a new store branch
    question: How do I add a new branch location to my Salla store?
  - id: getBranch
    intent: Get one store branch
    question: What details are stored for a specific branch of my shop?
  phrasing_ops: 3
  slug: salla-branches-api
- baseURL: https://api.salla.dev/admin/v2
  baseurl_source: declared
  description: The Brands API from Salla — 2 operation(s) for brands.
  name: Salla Brands API
  phrasing_intents:
  - id: listBrands
    intent: List product brands
    question: Which brands are set up in my Salla store?
  - id: createBrand
    intent: Create a product brand
    question: How do I add a new brand to my store?
  - id: getBrand
    intent: Get a brand's details
    question: What information is saved for a specific brand?
  - id: updateBrand
    intent: Update a brand
    question: How do I edit an existing brand's details?
  - id: deleteBrand
    intent: Delete a brand
    question: How do I remove a brand I no longer sell?
  phrasing_ops: 5
  slug: salla-brands-api
- baseURL: https://api.salla.dev/admin/v2
  baseurl_source: declared
  description: The Carts API from Salla — 1 operation(s) for carts.
  name: Salla Carts API
  phrasing_intents:
  - id: listAbandonedCarts
    intent: List abandoned carts
    question: Which shoppers left items in their cart without checking out?
  phrasing_ops: 1
  slug: salla-carts-api
- baseURL: https://api.salla.dev/admin/v2
  baseurl_source: declared
  description: The Categories API from Salla — 2 operation(s) for categories.
  name: Salla Categories API
  phrasing_intents:
  - id: listCategories
    intent: List product categories
    question: What product categories does my Salla store have?
  - id: createCategory
    intent: Create a product category
    question: How do I add a new category to organize my products?
  - id: getCategory
    intent: Get a category's details
    question: What details are stored for one category?
  - id: updateCategory
    intent: Update a product category
    question: How do I change an existing category?
  phrasing_ops: 4
  slug: salla-categories-api
- baseURL: https://api.salla.dev/admin/v2
  baseurl_source: declared
  description: The Coupons API from Salla — 1 operation(s) for coupons.
  name: Salla Coupons API
  phrasing_intents:
  - id: listCoupons
    intent: List discount coupons
    question: Which discount coupons are set up in my Salla store?
  - id: createCoupon
    intent: Create a discount coupon
    question: How do I create a new discount code for my customers?
  phrasing_ops: 2
  slug: salla-coupons-api
- baseURL: https://api.salla.dev/admin/v2
  baseurl_source: declared
  description: The Customers API from Salla — 2 operation(s) for customers.
  name: Salla Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List store customers
    question: Who are the customers registered in my Salla store?
  - id: createCustomer
    intent: Add a new customer
    question: How do I register a new customer in my store?
  - id: getCustomer
    intent: Get a customer's details
    question: What information do I have on a specific customer?
  - id: updateCustomer
    intent: Update a customer's details
    question: How do I change an existing customer's phone number or email?
  phrasing_ops: 4
  slug: salla-customers-api
- baseURL: https://api.salla.dev/admin/v2
  baseurl_source: declared
  description: The Financial API from Salla — 2 operation(s) for financial.
  name: Salla Financial API
  phrasing_intents:
  - id: listTaxes
    intent: List the store's taxes
    question: Which tax rates are configured in my Salla store?
  - id: createTax
    intent: Create a tax
    question: How do I add a new tax rate to my store?
  - id: listTransactions
    intent: List financial transactions
    question: What payment transactions has my store recorded?
  phrasing_ops: 3
  slug: salla-financial-api
- baseURL: https://api.salla.dev/admin/v2
  baseurl_source: declared
  description: The Localization API from Salla — 4 operation(s) for localization.
  name: Salla Localization API
  phrasing_intents:
  - id: listCurrencies
    intent: List supported currencies
    question: Which currencies can my Salla store use?
  - id: listLanguages
    intent: List supported languages
    question: Which languages are available for my store?
  - id: listCountries
    intent: List countries
    question: Which countries are available in the platform's country list?
  - id: getCountry
    intent: Get a country's details
    question: What details are available for a specific country?
  phrasing_ops: 4
  slug: salla-localization-api
- baseURL: https://accounts.salla.sa
  baseurl_source: contract
  description: The OAuth API from Salla — 3 operation(s) for oauth.
  name: Salla OAuth API
  phrasing_intents:
  - id: authorize
    intent: Ask a merchant to authorize an app
    question: How does my app request permission to access a merchant's store data?
  - id: token
    intent: Exchange a code or refresh a token
    question: How do I turn an authorization code into an access token?
  - id: getUserInfo
    intent: Get the authenticated merchant's info
    question: Which merchant and store does my current access token belong to?
  phrasing_ops: 3
  slug: salla-oauth-api
- baseURL: https://api.salla.dev/admin/v2
  baseurl_source: declared
  description: The Orders API from Salla — 6 operation(s) for orders.
  name: Salla Orders API
  phrasing_intents:
  - id: listOrders
    intent: List store orders
    question: Which orders did my Salla store receive this month?
  - id: getOrder
    intent: Get an order's details
    question: What is in a specific order, including its customer and shipments?
  - id: updateOrder
    intent: Update an order
    question: How do I edit the details of an existing order?
  - id: updateOrderStatus
    intent: Change an order's status
    question: How do I mark an order as shipped or completed?
  - id: listOrderHistories
    intent: List an order's status history
    question: What status changes has a specific order gone through?
  - id: listOrderInvoices
    intent: List an order's invoices
    question: Which invoices were issued for a particular order?
  - id: listOrderItems
    intent: List the items in an order
    question: What products did the customer buy in a given order?
  phrasing_ops: 7
  slug: salla-orders-api
- baseURL: https://api.salla.dev/admin/v2
  baseurl_source: declared
  description: The Products API from Salla — 5 operation(s) for products.
  name: Salla Products API
  phrasing_intents:
  - id: listProducts
    intent: List or search products
    question: Which products are in my Salla store catalog?
  - id: createProduct
    intent: Add a new product
    question: How do I add a new product to my store?
  - id: getProduct
    intent: Get a product's details
    question: What details are stored for a specific product?
  - id: updateProduct
    intent: Update a product
    question: How do I change the price of an existing product?
  - id: deleteProduct
    intent: Delete a product
    question: How do I remove a product from my store?
  - id: listProductSkus
    intent: List a product's SKUs
    question: What variants and SKUs does a product have?
  - id: createProductOption
    intent: Create a product option
    question: How do I add an option like size or color to products?
  - id: updateProductQuantities
    intent: Bulk update product stock
    question: How do I update stock levels for several products at once?
  phrasing_ops: 8
  slug: salla-products-api
- baseURL: https://api.salla.dev/admin/v2
  baseurl_source: declared
  description: The Shipments API from Salla — 4 operation(s) for shipments.
  name: Salla Shipments API
  phrasing_intents:
  - id: listShipments
    intent: List shipments
    question: Which shipments has my Salla store created?
  - id: createShipment
    intent: Create a shipment for an order
    question: How do I create a shipment for an order with a courier?
  - id: getShipment
    intent: Get a shipment's details
    question: What is the status and tracking info of a specific shipment?
  - id: updateShipment
    intent: Update a shipment
    question: How do I edit an existing shipment?
  - id: cancelShipment
    intent: Cancel a shipment
    question: How do I cancel a shipment that should not go out?
  - id: createShipmentReturn
    intent: Create a return for a shipment
    question: How do I arrange a return for a delivered shipment?
  phrasing_ops: 6
  slug: salla-shipments-api
- baseURL: https://api.salla.dev/admin/v2
  baseurl_source: declared
  description: The Store API from Salla — 1 operation(s) for store.
  name: Salla Store API
  phrasing_intents:
  - id: getStoreInfo
    intent: Get store information
    question: What are the basic details of my Salla store?
  phrasing_ops: 1
  slug: salla-store-api
- baseURL: https://api.salla.dev/admin/v2
  baseurl_source: declared
  description: The Webhooks API from Salla — 3 operation(s) for webhooks.
  name: Salla Webhooks API
  phrasing_intents:
  - id: subscribeWebhook
    intent: Subscribe to a webhook event
    question: How do I get notified when a new order is created?
  - id: listWebhookSubscriptions
    intent: List webhook subscriptions
    question: Which webhooks is my app currently subscribed to?
  - id: unsubscribeWebhook
    intent: Unsubscribe a webhook
    question: How do I stop receiving a webhook?
  phrasing_ops: 3
  slug: salla-webhooks-api
- baseURL: https://api.salla.dev/admin/v2
  baseurl_source: declared
  description: The Zones API from Salla — 2 operation(s) for zones.
  name: Salla Zones API
  phrasing_intents:
  - id: listShippingZones
    intent: List shipping zones
    question: Which shipping zones are set up in my store?
  - id: createShippingZone
    intent: Create a shipping zone
    question: How do I add a new shipping zone for a region?
  - id: getShippingZone
    intent: Get a shipping zone
    question: What does one particular shipping zone include?
  - id: updateShippingZone
    intent: Update a shipping zone
    question: How do I change an existing shipping zone?
  phrasing_ops: 4
  slug: salla-zones-api
- baseURL: https://api.salla.dev/admin/v2
  baseurl_source: declared
  description: The Shipping API from Salla, for shipping.
  name: Salla Shipping API
  phrasing_intents:
  - id: listShipments
    intent: List shipments
    question: Which shipments exist in my Salla store?
  - id: createShipment
    intent: Create a shipment
    question: How do I create a new shipment?
  - id: getShipment
    intent: Get a shipment's details
    question: What details are recorded for a particular shipment?
  - id: listShippingZones
    intent: List shipping zones
    question: Which areas does my store ship to?
  - id: getShippingZone
    intent: Get a shipping zone
    question: What does a specific shipping zone cover?
  - id: listShippingCompanies
    intent: List shipping companies
    question: Which shipping companies or couriers are set up for my store?
  - id: createShippingCompany
    intent: Add a shipping company
    question: How do I add my own shipping company to the store?
  - id: getShippingCompany
    intent: Get a shipping company
    question: What settings are stored for one shipping company?
  phrasing_ops: 10
  slug: salla-shipping-api
arazzos:
- description: Find abandoned carts, look up the shopper, and issue a recovery coupon.
  name: Salla Abandoned Cart Recovery
  slug: salla-abandoned-cart-recovery-workflow
- description: Create a brand and category, then create a product assigned to both.
  name: Salla Catalog Taxonomy Setup
  slug: salla-catalog-taxonomy-setup-workflow
- description: Find a customer in a page of results and update them, otherwise create a new customer.
  name: Salla Upsert Customer
  slug: salla-customer-upsert-workflow
- description: Exchange an authorization code for an access token and confirm the merchant identity.
  name: Salla OAuth Token Exchange
  slug: salla-oauth-token-exchange-workflow
- description: Read an order, create its shipment, and advance the order status.
  name: Salla Order Fulfillment
  slug: salla-order-fulfillment-workflow
- description: List orders by status, then pull the full detail, history, and invoices for one.
  name: Salla Monitor and Audit Orders
  slug: salla-order-monitor-workflow
- description: Create a product, read it back, and confirm its generated SKUs.
  name: Salla Create and Verify Product
  slug: salla-product-create-verify-workflow
- description: Find a product by keyword and update it if it exists, otherwise create it.
  name: Salla Upsert Product by SKU
  slug: salla-product-upsert-workflow
- description: Resolve a courier, create a shipment, read it back, and branch on whether to cancel.
  name: Salla Shipment Lifecycle
  slug: salla-shipment-lifecycle-workflow
- description: Register a shipping company, create a delivery zone for it, and read the zone back.
  name: Salla Shipping Zone Setup
  slug: salla-shipping-zone-setup-workflow
- description: Inspect existing webhook subscriptions, subscribe to an event, and confirm registration.
  name: Salla Webhook Subscription Setup
  slug: salla-webhook-subscription-workflow
artifact_total: 102
asyncapis:
- description: ''
  name: Salla Webhooks
  slug: salla-webhooks
collections:
- collection_type: postman
  name: Salla Apps API
  slug: postman-salla-apps-api
- collection_type: postman
  name: Salla Shipping and Fulfillment API
  slug: postman-salla-shipping-fulfillment-api
- collection_type: open
  name: Salla Apps API
  slug: open-salla-apps-api
- collection_type: open
  name: Salla Apps Branches API
  slug: open-salla-branches-api
- collection_type: open
  name: Salla Apps Branches Brands API
  slug: open-salla-brands-api
- collection_type: open
  name: Salla Apps Branches Carts API
  slug: open-salla-carts-api
- collection_type: open
  name: Salla Apps Branches Categories API
  slug: open-salla-categories-api
- collection_type: open
  name: Salla Apps Branches Coupons API
  slug: open-salla-coupons-api
- collection_type: open
  name: Salla Apps Branches Customers API
  slug: open-salla-customers-api
- collection_type: open
  name: Salla Apps Branches Financial API
  slug: open-salla-financial-api
- collection_type: open
  name: Salla Apps Branches Localization API
  slug: open-salla-localization-api
- collection_type: open
  name: Salla Merchant API
  slug: open-salla-merchant-api
- collection_type: open
  name: Salla Apps Branches OAuth API
  slug: open-salla-oauth-api
- collection_type: open
  name: Salla Apps Branches Orders API
  slug: open-salla-orders-api
- collection_type: open
  name: Salla Apps Branches Products API
  slug: open-salla-products-api
- collection_type: open
  name: Salla Apps Branches Shipments API
  slug: open-salla-shipments-api
- collection_type: open
  name: Salla Apps Branches Shipping API
  slug: open-salla-shipping-api
- collection_type: open
  name: Salla Shipping and Fulfillment API
  slug: open-salla-shipping-fulfillment-api
- collection_type: open
  name: Salla Apps Branches Store API
  slug: open-salla-store-api
- collection_type: open
  name: Salla Apps Branches Webhooks API
  slug: open-salla-webhooks-api
- collection_type: open
  name: Salla Webhooks
  slug: open-salla-webhooks-asyncapi
- collection_type: open
  name: Salla Apps Branches Zones API
  slug: open-salla-zones-api
common:
- group: design
  href: https://artifacts.apis.io/salla/rules/salla-rules.yml
  title: ''
  type: Spectral
  url: rules/salla-rules.yml
- group: design
  href: https://artifacts.apis.io/salla/rules/salla-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/salla-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/salla/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/salla/asyncapi/salla-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/salla-webhooks.yml
- group: design
  href: https://artifacts.apis.io/salla/data-model/salla-data-model.yml
  title: ''
  type: DataModel
  url: data-model/salla-data-model.yml
- group: operate
  href: https://artifacts.apis.io/salla/changelog/salla-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/salla-changelog.yml
- group: design
  href: https://artifacts.apis.io/salla/conventions/salla-conventions.yml
  title: ''
  type: Conventions
  url: conventions/salla-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://salla.com/en/privacy-policy/
- group: design
  href: https://artifacts.apis.io/salla/errors/salla-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/salla-problem-types.yml
- group: design
  href: https://artifacts.apis.io/salla/conformance/salla-conformance.yml
  title: ''
  type: Conformance
  url: conformance/salla-conformance.yml
- group: other
  href: https://artifacts.apis.io/salla/overlays/salla-branches-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/salla-branches-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/salla/llms/salla-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salla-llms.txt
- group: agent
  href: https://artifacts.apis.io/salla/mcp/salla-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/salla-mcp.yml
- group: agent
  href: https://artifacts.apis.io/salla/well-known/salla-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/salla-well-known.yml
- group: other
  href: https://artifacts.apis.io/salla/hosts/salla-hosts.yml
  title: ''
  type: Hosts
  url: hosts/salla-hosts.yml
- group: build
  href: https://artifacts.apis.io/salla/integrations/salla-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/salla-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/salla/vendors/salla-vendors.yml
  title: ''
  type: Vendors
  url: vendors/salla-vendors.yml
- group: build
  href: https://artifacts.apis.io/salla/packages/salla-packages.yml
  title: ''
  type: Packages
  url: packages/salla-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.salla.dev/
- group: auth
  href: https://artifacts.apis.io/salla/security/salla-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/salla-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://salla.dev
- group: other
  href: https://artifacts.apis.io/salla/capabilities/salla-capability-edges.yml
  title: Salla Business Capability Map
  type: CapabilityMap
  url: capabilities/salla-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/salla/agentic-access/salla-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salla-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/salla/security/salla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salla-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/salla/authentication/salla-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salla-authentication.yml
- group: auth
  href: https://artifacts.apis.io/salla/scopes/salla-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/salla-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/salla/overview
- group: design
  href: https://artifacts.apis.io/salla/arazzo/salla-abandoned-cart-recovery-workflow.yml
  title: Salla Abandoned Cart Recovery
  type: Arazzo
  url: arazzo/salla-abandoned-cart-recovery-workflow.yml
- group: design
  href: https://artifacts.apis.io/salla/arazzo/salla-catalog-taxonomy-setup-workflow.yml
  title: Salla Catalog Taxonomy Setup
  type: Arazzo
  url: arazzo/salla-catalog-taxonomy-setup-workflow.yml
- group: design
  href: https://artifacts.apis.io/salla/arazzo/salla-customer-upsert-workflow.yml
  title: Salla Upsert Customer
  type: Arazzo
  url: arazzo/salla-customer-upsert-workflow.yml
- group: design
  href: https://artifacts.apis.io/salla/arazzo/salla-oauth-token-exchange-workflow.yml
  title: Salla OAuth Token Exchange
  type: Arazzo
  url: arazzo/salla-oauth-token-exchange-workflow.yml
- group: design
  href: https://artifacts.apis.io/salla/arazzo/salla-order-fulfillment-workflow.yml
  title: Salla Order Fulfillment
  type: Arazzo
  url: arazzo/salla-order-fulfillment-workflow.yml
- group: design
  href: https://artifacts.apis.io/salla/arazzo/salla-order-monitor-workflow.yml
  title: Salla Monitor and Audit Orders
  type: Arazzo
  url: arazzo/salla-order-monitor-workflow.yml
- group: design
  href: https://artifacts.apis.io/salla/arazzo/salla-product-create-verify-workflow.yml
  title: Salla Create and Verify Product
  type: Arazzo
  url: arazzo/salla-product-create-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/salla/arazzo/salla-product-upsert-workflow.yml
  title: Salla Upsert Product by SKU
  type: Arazzo
  url: arazzo/salla-product-upsert-workflow.yml
- group: design
  href: https://artifacts.apis.io/salla/arazzo/salla-shipment-lifecycle-workflow.yml
  title: Salla Shipment Lifecycle
  type: Arazzo
  url: arazzo/salla-shipment-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/salla/arazzo/salla-shipping-zone-setup-workflow.yml
  title: Salla Shipping Zone Setup
  type: Arazzo
  url: arazzo/salla-shipping-zone-setup-workflow.yml
- group: design
  href: https://artifacts.apis.io/salla/arazzo/salla-webhook-subscription-workflow.yml
  title: Salla Webhook Subscription Setup
  type: Arazzo
  url: arazzo/salla-webhook-subscription-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://salla.com
- group: docs
  title: Salla Developers
  type: Documentation
  url: https://salla.dev
- group: docs
  title: Salla Partners Documentation
  type: Documentation
  url: https://docs.salla.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.salla.dev/421117m0
- group: start
  title: Salla Partners Portal
  type: Signup
  url: https://salla.partners/login
- group: start
  title: Salla Partners
  type: Console
  url: https://salla.partners
- group: commercial
  title: ''
  type: Pricing
  url: https://salla.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://salla.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://salla.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://salla.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.salla.sa/
- group: operate
  title: ''
  type: Support
  url: mailto:support@salla.dev
- group: operate
  title: Merchant API Changelog
  type: ChangeLog
  url: https://docs.salla.dev/421127m0
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SallaApp
- group: docs
  title: Salla Postman Workspace
  type: Documentation
  url: https://www.postman.com/salla-app/salla-e-commerce-platform/overview
- group: docs
  title: Merchant APIs v2.6.7 Postman Collection
  type: Documentation
  url: https://www.postman.com/salla-app/salla-e-commerce-platform/collection/a2rh372/merchant-apis-v2-6-7
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@sallaapp
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/sallaApp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/salla-app
- group: build
  title: Salla CLI
  type: CLI
  url: https://github.com/SallaApp/Salla-CLI
- group: build
  title: Laravel Starter Kit
  type: SDKs
  url: https://github.com/SallaApp/laravel-starter-kit
- group: build
  title: Express.js Starter Kit
  type: SDKs
  url: https://github.com/SallaApp/express-starter-kit
- group: build
  title: OAuth2 Merchant Client (PHP)
  type: SDKs
  url: https://github.com/SallaApp/oauth2-merchant
- group: build
  title: Passport OAuth Strategy (Node.js)
  type: SDKs
  url: https://github.com/SallaApp/passport-strategy
- group: build
  title: Webhook Actions (Node.js)
  type: SDKs
  url: https://github.com/SallaApp/webhook-actions-js
- group: build
  title: ZATCA (Fatoora) E-Invoicing QR Code (PHP)
  type: SDKs
  url: https://github.com/SallaApp/ZATCA
- group: build
  title: Twilight Theme Raed
  type: Tools
  url: https://github.com/SallaApp/theme-raed
- group: build
  title: Twilight VSCode Extension
  type: Tools
  url: https://github.com/SallaApp/twilight-vscode-extension
- group: build
  title: Embedded SDK Playground
  type: Tools
  url: https://github.com/SallaApp/embedded-sdk-playground
- group: build
  title: Store Events Tracker Starter Kit
  type: Tools
  url: https://github.com/SallaApp/store-events-tracker-starter-kit
- group: operate
  title: Salla Developers Telegram
  type: Forums
  url: https://t.me/sallaDevelopers
- group: design
  href: https://artifacts.apis.io/salla/rules/salla-rules.yml
  title: ''
  type: SpectralRules
  url: rules/salla-rules.yml
- group: design
  href: https://artifacts.apis.io/salla/vocabulary/salla-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/salla-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/salla/plans/salla-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salla-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/salla/rate-limits/salla-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/salla-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/salla/finops/salla-finops.yml
  title: ''
  type: FinOps
  url: finops/salla-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sallaapp/salla-partners-agent-kit
created: '2026-05-24'
description: Salla is a Saudi Arabia-based e-commerce platform — often called the Shopify of the Middle East — that lets merchants launch, operate, and grow Arabic-first online stores without code. Founded in 2016 in Makkah by Nawaf Hariri and Salman Butt, Salla now powers more than 80,000 active stores. The platform exposes a Merchant REST API (https://api.salla.dev/admin/v2), an OAuth 2.0 Partners authorization service, signed webhooks for the full storefront lifecycle, a Shipping and Fulfillment app contract, the Twilight theme engine and JavaScript SDK, the Salla CLI, and official starter kits for PHP/Laravel and Node.js/Express. Backed by Sanabil (PIF), STV, Investcorp, Vision Ventures, and Raed Ventures, Salla raised a $130M pre-IPO round in 2024.
examples:
- key_count: 3
  name: Salla Create Order Example
  slug: salla-create-order-example
- key_count: 4
  name: Salla List Products Example
  slug: salla-list-products-example
features:
- description: Storefront builder with Arabic-first UX, RTL support, and localized payment, shipping, and tax integrations built for the GCC market.
  name: Arabic-First No-Code Store Builder
- description: REST API at https://api.salla.dev/admin/v2 covering products, orders, customers, branches, brands, categories, currencies, languages, coupons, taxes, abandoned carts, shipping, and store settings.
  name: Salla Merchant API
- description: OAuth 2.0 authorization with 14-day access tokens and 1-month refresh window; scoped per app via the Partners Portal.
  name: OAuth 2.0 Partners Authorization
- description: HMAC SHA-256 signed webhooks (X-Salla-Signature / X-Salla-Security-Strategy headers) for order, product, customer, shipping, shipment, store, category, brand, abandoned-cart, coupon, invoice, special offer, and review events — with per-subscription conditional rules.
  name: Webhooks with Conditional Rules
- description: JavaScript SDK plus Twig-based theme engine with pre-built web components (cart, checkout, login, search, product display) for storefront customization.
  name: Twilight Theme Engine and SDK
- description: Command-line tool for scaffolding, developing, and publishing Salla apps and themes to the Partners Portal.
  name: Salla CLI
- description: A Shipping and Fulfillment API contract that lets logistics providers plug directly into the Salla shipment flow.
  name: Shipping App Contract
- description: First-class support for Saudi Arabia's ZATCA (Fatoora) e-invoicing QR code requirement via the official open-source PHP package.
  name: ZATCA E-Invoicing
- description: Embedded SDK lets partner apps render inside the merchant dashboard; the Salla App Store distributes third-party apps to 80,000+ stores.
  name: Embedded SDK and Apps Marketplace
- description: Native integrations with STC Pay, mada, Apple Pay, Tabby, Tamara, HyperPay, Mada Pay, Aramex, SMSA, DHL, J&T, and other regional payment and logistics providers.
  name: Saudi Payments and Logistics
finops:
- has_sources: true
  method: generated
  name: Salla Finops
  primary_unit: store
  service_category: Commerce Platform
  slug: salla-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/salla.png
integrations:
- description: Native STC Bank digital wallet payment option across all Salla-powered stores.
  name: STC Bank
- description: Buy-now-pay-later integrations widely used in the GCC market.
  name: Tabby and Tamara
- description: Apple Pay and the Saudi mada national payment network.
  name: Apple Pay and mada
- description: Regional payment gateways supporting cards, wallets, and bank transfers.
  name: HyperPay and Moyasar
- description: Pre-built shipping integrations for Saudi Arabia and GCC delivery.
  name: Aramex, SMSA, J&T, DHL
- description: Saudi Arabian Zakat, Tax and Customs Authority e-invoicing.
  name: ZATCA
- description: Customer notifications and conversational commerce.
  name: WhatsApp Business
- description: Email and customer marketing automation.
  name: Mailchimp and Klaviyo
- description: Storefront pixels and conversion tracking for GCC-focused ad platforms.
  name: Snapchat and TikTok Pixels
json_schemas:
- name: Salla Customer
  property_count: 14
  slug: salla-customer
- name: Salla Order
  property_count: 16
  slug: salla-order
- name: Salla Product
  property_count: 21
  slug: salla-product
jsonld:
- class_count: 0
  name: Salla Context
  property_count: 5
  slug: salla-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.salla.dev over HTTP.
  name: Salla MCP Server
  slug: salla
modified: '2026-09-16'
name: Salla
nav: Providers
network: true
overview: 'Salla publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Webhooks, Branches API, Brands API, and 15 more. Tagged areas include Arabic, E-Commerce, GCC, Headless Commerce, and Merchants.


  The Salla catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Salla''s developer surface includes changelog, documentation, authentication, developer portal, getting-started guide, signup flow, developer console, and 68 more developer resources.'
plans:
- name: Salla Plans Pricing
  plan_count: 5
  slug: salla-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: Salla Rate Limits
  slug: salla-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Salla — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: salla-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Salla API Rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 3
  slug: salla-rules
scopes:
- name: Salla Scopes
  scope_count: 11
  slug: salla-scopes
  summary_line: 11 scopes · authorizationCode
score:
  band: strong
  composite: 64.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.87
      facet: regulatory
      mean: 19.5
      score: 38.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.23
  coverage:
    artifact_dirs: 43
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 65.6
    developer_ergonomics: 84.3
    discoverability: 71.7
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 38.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/salla/salla-2026-06-20T193358.png
security:
- kind: authentication
  name: Salla Authentication
  slug: salla-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Salla Domain Security
  slug: salla-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Salla Vulnerability Disclosure
  slug: salla-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: salla-customers-management
  slug: salla-customers-management
  url: https://artifacts.apis.io/salla/skills/salla-customers-management.md
- name: salla-manage-webhook-subscriptions
  slug: salla-manage-webhook-subscriptions
  url: https://artifacts.apis.io/salla/skills/salla-manage-webhook-subscriptions.md
- name: salla-order-management
  slug: salla-order-management
  url: https://artifacts.apis.io/salla/skills/salla-order-management.md
slug: salla
solutions:
- description: Merchants of any size launching an online store with Arabic-first UX, regional payments, and built-in logistics.
  name: Sellers
- description: Developers and agencies building apps, themes, and integrations distributed through the Salla Partners Portal and App Store.
  name: Partners
- description: Logistics providers offering their service to 80,000+ merchants by implementing the Salla Shipping App contract.
  name: Shipping Companies
- description: Larger brands needing custom themes, dedicated infrastructure, and bespoke commercial terms.
  name: Enterprise
tags:
- Arabic
- E-Commerce
- GCC
- Headless Commerce
- Merchants
- MENA
- Online Store
- Retail
- Saudi Arabia
- Small Business
- Storefront
use_cases:
- description: Build custom apps published in the Salla App Store that extend merchant capabilities — inventory sync, order routing, marketing automation, ERP integration.
  name: Custom Merchant Apps
- description: Sync orders, products, customers, and invoices to SAP, Oracle NetSuite, Odoo, Zoho Books, QuickBooks, or custom accounting systems.
  name: ERP and Accounting Integrations
- description: Build custom Twilight themes or headless storefronts that render Salla catalog and checkout through a fully custom front end.
  name: Custom Storefronts and Themes
- description: Logistics companies expose their pickup, label printing, tracking, and return surface as a Salla Shipping App to serve every merchant on the platform.
  name: Shipping Provider Onboarding
- description: Subscribe to customer, order, and abandoned-cart webhooks to drive CRM, email, SMS, and WhatsApp campaigns through Mailchimp, Klaviyo, or in-house automation.
  name: Marketing and CRM Automation
- description: Use the Merchant API plus Naftiko capabilities to power AI agents that browse catalog, place orders, track shipments, and respond to merchant questions.
  name: AI Shopping Assistants
- description: Generate the Saudi ZATCA Phase-1 / Phase-2 e-invoicing QR code on every receipt to remain compliant with Saudi Arabian tax authority requirements.
  name: ZATCA Compliance
website: https://salla.dev
---
