---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 0
  name: WooCommerce Agentic Access
  operation_count: 81
  slug: woocommerce-agentic-access
  summary_line: 81 operations · 39 acting
api_count: 2
apis:
- description: WooCommerce delivers real-time event notifications via HTTP POST webhooks for orders, products, customers, coupons, and subscriptions lifecycle changes. Webhooks are configured in the WooCommerce admi
  name: WooCommerce Webhook Events
  slug: webhook-events
- description: 'WooCommerce GraphQL support is provided by the WPGraphQL WooCommerce extension (WooGraphQL), an open-source WordPress plugin that exposes the full WooCommerce data model through a GraphQL endpoint at '
  name: WooCommerce GraphQL API
  slug: graphql-api
- baseURL: https://{store-domain}/wp-json/wc/v3
  baseurl_source: declared
  description: Manage the current shopper's cart session including items, coupons, and shipping
  name: WooCommerce Cart API
  phrasing_intents:
  - id: getCart
    intent: Get the current customer's cart
    question: What's in the shopper's cart right now?
  - id: addCartItem
    intent: Add a product to the cart
    question: How do I add a product to the cart from the storefront?
  - id: removeCartItem
    intent: Remove a cart item by its key
    question: How do I remove one item from the cart using its key?
  - id: updateCartItem
    intent: Update a cart item's quantity
    question: How do I change how many of an item are in the cart?
  - id: applyCartCoupon
    intent: Apply a coupon to the cart
    question: How do I apply a discount coupon to the cart?
  - id: removeCartCoupon
    intent: Remove a coupon from the cart
    question: How do I take a coupon off the cart?
  - id: updateCartCustomer
    intent: Update the cart's billing or shipping address
    question: How do I change the shipping address on the cart to recalculate rates?
  - id: selectCartShippingRate
    intent: Select a shipping rate for the cart
    question: How do I pick a specific shipping rate for the cart?
  phrasing_ops: 13
  slug: woocommerce-cart-api
- baseURL: https://{store-domain}/wp-json/wc/v3
  baseurl_source: declared
  description: Submit and manage the checkout process for the current shopper
  name: WooCommerce Checkout API
  phrasing_intents:
  - id: getCheckout
    intent: Get the current checkout state
    question: What does the customer's cart look like at checkout?
  - id: processCheckout
    intent: Place an order from the checkout form
    question: How do I submit a checkout form and create an order?
  - id: getCheckoutOrder
    intent: Get an order placed through checkout
    question: Can I fetch an order a customer placed through checkout?
  - id: updateCheckoutOrder
    intent: Update a pending checkout order
    question: Can I change the billing address on an order before payment is confirmed?
  phrasing_ops: 4
  slug: woocommerce-checkout-api
- baseURL: https://{store-domain}/wp-json/wc/v3
  baseurl_source: declared
  description: Create, retrieve, update, and delete discount coupons
  name: WooCommerce Coupons API
  phrasing_intents:
  - id: listCoupons
    intent: List coupons
    question: Which discount coupons are set up in my store?
  - id: createCoupon
    intent: Create a coupon
    question: How do I create a new discount coupon?
  - id: getCoupon
    intent: Get a coupon
    question: What are the details of a specific coupon?
  - id: updateCoupon
    intent: Update a coupon
    question: How do I change the amount or expiry of an existing coupon?
  - id: deleteCoupon
    intent: Delete a coupon
    question: How do I remove a coupon from my store?
  phrasing_ops: 5
  slug: woocommerce-coupons-api
- baseURL: https://{store-domain}/wp-json/wc/v3
  baseurl_source: declared
  description: Create, retrieve, update, and delete customer accounts
  name: WooCommerce Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List store customers
    question: Which customers have spent the most on my store?
  - id: createCustomer
    intent: Create a customer account
    question: How do I create a new customer account with a username and password?
  - id: getCustomer
    intent: Get a customer's details
    question: What billing and shipping addresses are on file for a customer?
  - id: updateCustomer
    intent: Update a customer's details
    question: Can I change a customer's email address?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I permanently delete a customer account?
  - id: getCustomerDownloads
    intent: List a customer's digital downloads
    question: Which digital products has a customer downloaded?
  phrasing_ops: 6
  slug: woocommerce-customers-api
- baseURL: https://{store-domain}/wp-json/wc/v3
  baseurl_source: declared
  description: Manage private and customer-facing notes on orders
  name: WooCommerce Order Notes API
  phrasing_intents:
  - id: listOrderNotes
    intent: List notes on an order
    question: What notes have been added to a customer's order?
  - id: createOrderNote
    intent: Add a note to an order
    question: How do I add a note to an order?
  - id: getOrderNote
    intent: Retrieve an order note
    question: What does a specific order note say?
  - id: deleteOrderNote
    intent: Delete an order note
    question: How do I delete a note from an order?
  phrasing_ops: 4
  slug: woocommerce-order-notes-api
- baseURL: https://{store-domain}/wp-json/wc/v3
  baseurl_source: declared
  description: Create and retrieve refunds associated with orders
  name: WooCommerce Order Refunds API
  phrasing_intents:
  - id: listOrderRefunds
    intent: List refunds on an order
    question: Which refunds have been issued against a WooCommerce order?
  - id: createOrderRefund
    intent: Refund part or all of an order
    question: How do I refund a customer for a returned item on an order?
  - id: getOrderRefund
    intent: Get one order refund
    question: What amount and reason were given for a specific refund on an order?
  - id: deleteOrderRefund
    intent: Delete an order refund
    question: How do I permanently remove a refund from an order?
  phrasing_ops: 4
  slug: woocommerce-order-refunds-api
- baseURL: https://{store-domain}/wp-json/wc/v3
  baseurl_source: declared
  description: Create, retrieve, update, and delete customer orders
  name: WooCommerce Orders API
  phrasing_intents:
  - id: listOrders
    intent: List store orders
    question: How do I see all the orders in my store?
  - id: createOrder
    intent: Create a new order
    question: How do I create a new order through the API?
  - id: getOrder
    intent: Retrieve an order by ID
    question: How do I get the full details of one order?
  - id: updateOrder
    intent: Update an order
    question: How do I change the status of an existing order?
  - id: deleteOrder
    intent: Delete an order
    question: How do I delete an order from the store?
  - id: getStoreOrder
    intent: Get one of my own orders
    question: How do I view an order I placed as a customer?
  phrasing_ops: 6
  slug: woocommerce-orders-api
- baseURL: https://{store-domain}/wp-json/wc/v3
  baseurl_source: declared
  description: Retrieve and configure available payment gateways
  name: WooCommerce Payment Gateways API
  phrasing_intents:
  - id: listPaymentGateways
    intent: List all payment gateways
    question: Which payment gateways are installed and enabled in my store?
  - id: getPaymentGateway
    intent: Get one payment gateway
    question: How do I check whether a specific payment gateway is enabled?
  - id: updatePaymentGateway
    intent: Enable or update a payment gateway
    question: How do I turn a payment gateway on or off?
  phrasing_ops: 3
  slug: woocommerce-payment-gateways-api
- baseURL: https://{store-domain}/wp-json/wc/v3
  baseurl_source: declared
  description: Retrieve global product attributes and their terms for filtering
  name: WooCommerce Product Attributes API
  phrasing_intents:
  - id: listStoreProductAttributes
    intent: List product attributes
    question: What product attributes are available for filtering products?
  - id: getStoreProductAttribute
    intent: Get a product attribute
    question: How do I look up one product attribute by ID?
  - id: listStoreProductAttributeTerms
    intent: List terms of a product attribute
    question: What options exist for a given product attribute?
  - id: listStoreProductBrands
    intent: List product brands
    question: Which brands are registered in my store?
  phrasing_ops: 4
  slug: woocommerce-product-attributes-api
- baseURL: https://{store-domain}/wp-json/wc/v3
  baseurl_source: declared
  description: Manage product categories used to organize the store catalog
  name: WooCommerce Product Categories API
  phrasing_intents:
  - id: listProductCategories
    intent: List product categories
    question: How do I list all product categories in WooCommerce?
  - id: createProductCategory
    intent: Create a product category
    question: How do I create a new product category for my products?
  - id: getProductCategory
    intent: Get a product category
    question: How do I view one product category by its ID?
  - id: updateProductCategory
    intent: Update a product category
    question: How do I rename an existing product category?
  - id: deleteProductCategory
    intent: Delete a product category
    question: How do I delete a product category?
  phrasing_ops: 5
  slug: woocommerce-product-categories-api
- baseURL: https://{store-domain}/wp-json/wc/v3
  baseurl_source: declared
  description: Retrieve customer reviews on products
  name: WooCommerce Product Reviews API
  phrasing_intents:
  - id: listStoreProductReviews
    intent: List published product reviews
    question: What reviews have customers left for a product?
  phrasing_ops: 1
  slug: woocommerce-product-reviews-api
- baseURL: https://{store-domain}/wp-json/wc/v3
  baseurl_source: declared
  description: Retrieve product tags for filtering
  name: WooCommerce Product Tags API
  phrasing_intents:
  - id: listStoreProductTags
    intent: List product tags in the store
    question: What product tags are used in the store catalog?
  phrasing_ops: 1
  slug: woocommerce-product-tags-api
- baseURL: https://{store-domain}/wp-json/wc/v3
  baseurl_source: declared
  description: Manage variations of variable products including price, stock, and attributes
  name: WooCommerce Product Variations API
  phrasing_intents:
  - id: listProductVariations
    intent: List the variations of a variable product
    question: What sizes and colours are available for a variable product?
  - id: createProductVariation
    intent: Add a variation to a variable product
    question: How do I add a new size or colour variation to a variable product?
  - id: getProductVariation
    intent: Get one variation of a variable product
    question: What price and stock does a specific variation have?
  - id: updateProductVariation
    intent: Update a variation of a variable product
    question: Can I change the sale price of an existing variation?
  - id: deleteProductVariation
    intent: Delete a variation from a variable product
    question: How do I remove a variation I no longer sell?
  phrasing_ops: 5
  slug: woocommerce-product-variations-api
- baseURL: https://{store-domain}/wp-json/wc/v3
  baseurl_source: declared
  description: Create, retrieve, update, and delete store products and their variations
  name: WooCommerce Products API
  phrasing_intents:
  - id: listProducts
    intent: List products in the store
    question: How do I list all products in my WooCommerce store?
  - id: createProduct
    intent: Create a product
    question: How do I add a new product to my store?
  - id: getProduct
    intent: Get a product
    question: How do I view the details of one product?
  - id: updateProduct
    intent: Update a product
    question: How do I change a product's price or stock?
  - id: deleteProduct
    intent: Delete a product
    question: How do I delete a product?
  - id: batchUpdateProducts
    intent: Create, update and delete products in one request
    question: Can I create and delete several products in a single request?
  - id: getProductCollectionData
    intent: Get price and attribute counts for a product collection
    question: What price range and attribute counts exist for my shop's products?
  phrasing_ops: 7
  slug: woocommerce-products-api
- baseURL: https://{store-domain}/wp-json/wc/v3
  baseurl_source: declared
  description: Retrieve aggregated sales, product, and customer report data
  name: WooCommerce Reports API
  phrasing_intents:
  - id: getSalesReport
    intent: Get sales totals for a period
    question: How much have I sold this month?
  phrasing_ops: 1
  slug: woocommerce-reports-api
- baseURL: https://{store-domain}/wp-json/wc/v3
  baseurl_source: declared
  description: Manage shipping zones, their locations, and shipping methods
  name: WooCommerce Shipping Zones API
  phrasing_intents:
  - id: listShippingZones
    intent: List shipping zones
    question: Which shipping zones are set up in my store?
  - id: listShippingZoneMethods
    intent: List shipping methods in a zone
    question: Which shipping methods are enabled in a particular zone?
  phrasing_ops: 2
  slug: woocommerce-shipping-zones-api
- baseURL: https://{store-domain}/wp-json/wc/v3
  baseurl_source: declared
  description: Retrieve system environment, active plugins, and store configuration status
  name: WooCommerce System Status API
  phrasing_intents:
  - id: getSystemStatus
    intent: Get the store's system status
    question: What version of WordPress, WooCommerce and PHP is my store running?
  phrasing_ops: 1
  slug: woocommerce-system-status-api
- baseURL: https://{store-domain}/wp-json/wc/v3
  baseurl_source: declared
  description: Manage tax rates and tax classes applied at checkout
  name: WooCommerce Tax Rates API
  phrasing_intents:
  - id: listTaxRates
    intent: List tax rates
    question: What tax rates are configured on my store?
  phrasing_ops: 1
  slug: woocommerce-tax-rates-api
- baseURL: https://{store-domain}/wp-json/wc/v3
  baseurl_source: declared
  description: Create and manage webhooks that deliver event notifications to URLs
  name: WooCommerce Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List store webhooks
    question: Which webhooks are set up on my store?
  - id: createWebhook
    intent: Create a webhook
    question: How do I send order creation events to my own server?
  - id: getWebhook
    intent: Get a webhook
    question: What topic and URL does a specific webhook use?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I change the delivery URL of an existing webhook?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I permanently remove a webhook?
  phrasing_ops: 5
  slug: woocommerce-webhooks-api
arazzos:
- description: Create a category, a variable product in it, a variation, and confirm the variation.
  name: WooCommerce Category, Variable Product, and Variation
  slug: woocommerce-category-variable-product-variation-workflow
- description: Create a product category, create a product assigned to it, then read the product back.
  name: WooCommerce Create Category and Product
  slug: woocommerce-create-category-and-product-workflow
- description: Create a customer account and place an order on their behalf, then read the order back.
  name: WooCommerce Create Customer and Order
  slug: woocommerce-create-customer-and-order-workflow
- description: Create a customer with a full billing address, then place an order reusing that address.
  name: WooCommerce Create Customer with Billing and Order
  slug: woocommerce-create-customer-with-billing-order-workflow
- description: Create a parent category, a child category under it, and a product in the child.
  name: WooCommerce Create Nested Category and Product
  slug: woocommerce-create-nested-category-product-workflow
- description: Place an order, mark it completed, then issue a refund against it.
  name: WooCommerce Create Order and Refund
  slug: woocommerce-create-order-and-refund-workflow
- description: Place an order and attach an internal or customer-facing note to it.
  name: WooCommerce Create Order with Note
  slug: woocommerce-create-order-with-note-workflow
- description: Create a product, then create a coupon restricted to that product.
  name: WooCommerce Create Product and Targeted Coupon
  slug: woocommerce-create-product-coupon-workflow
- description: Create a variable product and add a single purchasable variation to it.
  name: WooCommerce Create Variable Product with Variation
  slug: woocommerce-create-variable-product-with-variation-workflow
- description: Onboard a customer, place and complete their order, then refund it end to end.
  name: WooCommerce Customer Order Refund Lifecycle
  slug: woocommerce-customer-order-refund-lifecycle-workflow
- description: Place a guest order, annotate it with a note, then refund it.
  name: WooCommerce Guest Order with Note and Refund
  slug: woocommerce-guest-order-note-refund-workflow
- description: Create a webhook subscribed to an order event and confirm it was registered.
  name: WooCommerce Register Order Webhook
  slug: woocommerce-register-order-webhook-workflow
- description: Find a product category by slug and create it only if it does not already exist.
  name: WooCommerce Upsert Product Category
  slug: woocommerce-upsert-category-workflow
- description: Find a coupon by its code and create it only if it does not already exist.
  name: WooCommerce Upsert Coupon by Code
  slug: woocommerce-upsert-coupon-by-code-workflow
- description: Find a customer by email and create the account only if it does not already exist.
  name: WooCommerce Upsert Customer by Email
  slug: woocommerce-upsert-customer-by-email-workflow
- description: Find a product by its SKU and create it only if no matching product exists.
  name: WooCommerce Upsert Product by SKU
  slug: woocommerce-upsert-product-by-sku-workflow
artifact_total: 327
asyncapis:
- description: The WooCommerce webhook system delivers real-time HTTP POST event notifications to a subscriber-configured endpoint URL whenever specific store events occur. Supported topics cover create, update, del
  name: WooCommerce Webhook Events
  slug: woocommerce-webhooks-asyncapi
collections:
- collection_type: postman
  name: WooCommerce REST API
  slug: postman-woocommerce-rest-api
- collection_type: postman
  name: WooCommerce Store API
  slug: postman-woocommerce-store-api
- collection_type: open
  name: WooCommerce REST Cart API
  slug: open-woocommerce-cart-api
- collection_type: open
  name: WooCommerce REST Cart Checkout API
  slug: open-woocommerce-checkout-api
- collection_type: open
  name: WooCommerce REST Cart Coupons API
  slug: open-woocommerce-coupons-api
- collection_type: open
  name: WooCommerce REST Cart Customers API
  slug: open-woocommerce-customers-api
- collection_type: open
  name: WooCommerce REST Cart Order Notes API
  slug: open-woocommerce-order-notes-api
- collection_type: open
  name: WooCommerce REST Cart Order Refunds API
  slug: open-woocommerce-order-refunds-api
- collection_type: open
  name: WooCommerce REST Cart Orders API
  slug: open-woocommerce-orders-api
- collection_type: open
  name: WooCommerce REST Cart Payment Gateways API
  slug: open-woocommerce-payment-gateways-api
- collection_type: open
  name: WooCommerce REST Cart Product Attributes API
  slug: open-woocommerce-product-attributes-api
- collection_type: open
  name: WooCommerce REST Cart Product Categories API
  slug: open-woocommerce-product-categories-api
- collection_type: open
  name: WooCommerce REST Cart Product Tags API
  slug: open-woocommerce-product-tags-api
- collection_type: open
  name: WooCommerce REST Cart Product Variations API
  slug: open-woocommerce-product-variations-api
- collection_type: open
  name: WooCommerce REST Cart Products API
  slug: open-woocommerce-products-api
- collection_type: open
  name: WooCommerce REST Cart Reports API
  slug: open-woocommerce-reports-api
- collection_type: open
  name: WooCommerce REST API
  slug: open-woocommerce-rest-api
- collection_type: open
  name: WooCommerce REST Cart Shipping Zones API
  slug: open-woocommerce-shipping-zones-api
- collection_type: open
  name: WooCommerce Store API
  slug: open-woocommerce-store-api
- collection_type: open
  name: WooCommerce REST Cart System Status API
  slug: open-woocommerce-system-status-api
- collection_type: open
  name: WooCommerce REST Cart Tax Rates API
  slug: open-woocommerce-tax-rates-api
- collection_type: open
  name: WooCommerce REST Cart Webhooks API
  slug: open-woocommerce-webhooks-api
common:
- group: auth
  href: https://artifacts.apis.io/woocommerce/well-known/woocommerce-wordpress-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/woocommerce-wordpress-security.txt
- group: design
  href: https://artifacts.apis.io/woocommerce/rules/woocommerce-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/woocommerce-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/rules/woocommerce-rules.yml
  title: ''
  type: Spectral
  url: rules/woocommerce-rules.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/rules/woocommerce-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/woocommerce-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/rules/woocommerce-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/woocommerce-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-webhook-schema.json-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-webhook-schema.json-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-store-api-store-product-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-store-api-store-product-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-store-api-store-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-store-api-store-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-store-api-product-collection-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-store-api-product-collection-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-store-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-store-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-store-api-checkout-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-store-api-checkout-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-store-api-cart-shipping-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-store-api-cart-shipping-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-store-api-cart-customer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-store-api-cart-customer-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-store-api-cart-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-store-api-cart-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-store-api-attribute-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-store-api-attribute-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-store-api-add-cart-item-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-store-api-add-cart-item-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-rest-api-webhook-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-rest-api-webhook-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-rest-api-tax-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-rest-api-tax-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-rest-api-system-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-rest-api-system-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-rest-api-shipping-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-rest-api-shipping-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-rest-api-sales-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-rest-api-sales-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-rest-api-product-variation-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-rest-api-product-variation-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-rest-api-product-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-rest-api-product-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-rest-api-product-category-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-rest-api-product-category-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-rest-api-payment-gateway-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-rest-api-payment-gateway-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-rest-api-payment-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-rest-api-payment-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-rest-api-order-refund-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-rest-api-order-refund-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-rest-api-order-note-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-rest-api-order-note-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-rest-api-order-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-rest-api-order-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-rest-api-meta-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-rest-api-meta-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-rest-api-line-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-rest-api-line-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-rest-api-customer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-rest-api-customer-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-rest-api-coupon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-rest-api-coupon-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-rest-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-rest-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-rest-api-batch-product-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-rest-api-batch-product-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-product-schema.json-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-product-schema.json-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-order-schema.json-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-order-schema.json-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/vocabulary/woocommerce-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/woocommerce-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/asyncapi/woocommerce-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/woocommerce-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/data-model/woocommerce-data-model.yml
  title: ''
  type: DataModel
  url: data-model/woocommerce-data-model.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/conventions/woocommerce-conventions.yml
  title: ''
  type: Conventions
  url: conventions/woocommerce-conventions.yml
- group: auth
  href: https://artifacts.apis.io/woocommerce/security/woocommerce-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/woocommerce-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.woocommerce.com/docs/features/mcp/
- group: design
  href: https://artifacts.apis.io/woocommerce/lifecycle/woocommerce-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/woocommerce-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/errors/woocommerce-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/woocommerce-problem-types.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/conformance/woocommerce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/woocommerce-conformance.yml
- group: agent
  href: https://artifacts.apis.io/woocommerce/llms/woocommerce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/woocommerce-llms.txt
- group: agent
  href: https://artifacts.apis.io/woocommerce/well-known/woocommerce-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/woocommerce-well-known.yml
- group: other
  href: https://artifacts.apis.io/woocommerce/hosts/woocommerce-hosts.yml
  title: ''
  type: Hosts
  url: hosts/woocommerce-hosts.yml
- group: build
  href: https://artifacts.apis.io/woocommerce/integrations/woocommerce-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/woocommerce-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/woocommerce/packages/woocommerce-packages.yml
  title: ''
  type: Packages
  url: packages/woocommerce-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://woocommerce.com/posts/terms-of-service-update/
- group: operate
  title: ''
  type: StatusPage
  url: https://developer.woocommerce.com/status/
- group: commercial
  title: ''
  type: Pricing
  url: https://woocommerce.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://woocommerce.com/newsroom/
- group: commercial
  href: https://artifacts.apis.io/woocommerce/plans/woocommerce-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/woocommerce-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/woocommerce/rate-limits/woocommerce-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/woocommerce-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/woocommerce/finops/woocommerce-finops.yml
  title: ''
  type: FinOps
  url: finops/woocommerce-finops.yml
- group: other
  href: https://artifacts.apis.io/woocommerce/capabilities/woocommerce-capability-edges.yml
  title: WooCommerce Business Capability Map
  type: CapabilityMap
  url: capabilities/woocommerce-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/woocommerce/agentic-access/woocommerce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/woocommerce-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/woocommerce/security/woocommerce-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/woocommerce-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/woocommerce/security/woocommerce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/woocommerce-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/woocommerce/authentication/woocommerce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/woocommerce-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/woocommerce/overview
- group: design
  href: https://artifacts.apis.io/woocommerce/arazzo/woocommerce-category-variable-product-variation-workflow.yml
  title: WooCommerce Category, Variable Product, and Variation
  type: Arazzo
  url: arazzo/woocommerce-category-variable-product-variation-workflow.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/arazzo/woocommerce-create-category-and-product-workflow.yml
  title: WooCommerce Create Category and Product
  type: Arazzo
  url: arazzo/woocommerce-create-category-and-product-workflow.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/arazzo/woocommerce-create-customer-and-order-workflow.yml
  title: WooCommerce Create Customer and Order
  type: Arazzo
  url: arazzo/woocommerce-create-customer-and-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/arazzo/woocommerce-create-customer-with-billing-order-workflow.yml
  title: WooCommerce Create Customer with Billing and Order
  type: Arazzo
  url: arazzo/woocommerce-create-customer-with-billing-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/arazzo/woocommerce-create-nested-category-product-workflow.yml
  title: WooCommerce Create Nested Category and Product
  type: Arazzo
  url: arazzo/woocommerce-create-nested-category-product-workflow.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/arazzo/woocommerce-create-order-and-refund-workflow.yml
  title: WooCommerce Create Order and Refund
  type: Arazzo
  url: arazzo/woocommerce-create-order-and-refund-workflow.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/arazzo/woocommerce-create-order-with-note-workflow.yml
  title: WooCommerce Create Order with Note
  type: Arazzo
  url: arazzo/woocommerce-create-order-with-note-workflow.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/arazzo/woocommerce-create-product-coupon-workflow.yml
  title: WooCommerce Create Product and Targeted Coupon
  type: Arazzo
  url: arazzo/woocommerce-create-product-coupon-workflow.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/arazzo/woocommerce-create-variable-product-with-variation-workflow.yml
  title: WooCommerce Create Variable Product with Variation
  type: Arazzo
  url: arazzo/woocommerce-create-variable-product-with-variation-workflow.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/arazzo/woocommerce-customer-order-refund-lifecycle-workflow.yml
  title: WooCommerce Customer Order Refund Lifecycle
  type: Arazzo
  url: arazzo/woocommerce-customer-order-refund-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/arazzo/woocommerce-guest-order-note-refund-workflow.yml
  title: WooCommerce Guest Order with Note and Refund
  type: Arazzo
  url: arazzo/woocommerce-guest-order-note-refund-workflow.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/arazzo/woocommerce-register-order-webhook-workflow.yml
  title: WooCommerce Register Order Webhook
  type: Arazzo
  url: arazzo/woocommerce-register-order-webhook-workflow.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/arazzo/woocommerce-upsert-category-workflow.yml
  title: WooCommerce Upsert Product Category
  type: Arazzo
  url: arazzo/woocommerce-upsert-category-workflow.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/arazzo/woocommerce-upsert-coupon-by-code-workflow.yml
  title: WooCommerce Upsert Coupon by Code
  type: Arazzo
  url: arazzo/woocommerce-upsert-coupon-by-code-workflow.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/arazzo/woocommerce-upsert-customer-by-email-workflow.yml
  title: WooCommerce Upsert Customer by Email
  type: Arazzo
  url: arazzo/woocommerce-upsert-customer-by-email-workflow.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/arazzo/woocommerce-upsert-product-by-sku-workflow.yml
  title: WooCommerce Upsert Product by SKU
  type: Arazzo
  url: arazzo/woocommerce-upsert-product-by-sku-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/woocommerce
- group: company
  title: ''
  type: Website
  url: https://woocommerce.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.woocommerce.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.woocommerce.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.woocommerce.com/docs/getting-started/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/woocommerce/woocommerce
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/woocommerce
- group: company
  title: ''
  type: Blog
  url: https://developer.woocommerce.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://woocommerce.com/support/
- group: operate
  title: ''
  type: Forums
  url: https://wordpress.org/support/plugin/woocommerce/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://developer.woocommerce.com/changelog/
- group: design
  href: https://artifacts.apis.io/woocommerce/json-ld/woocommerce-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/woocommerce-context.jsonld
- group: design
  href: https://artifacts.apis.io/woocommerce/rules/woocommerce-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/woocommerce-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/woocommerce/vocabulary/woocommerce-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/woocommerce-vocabulary.yaml
- group: build
  title: WooCommerce REST API JavaScript Library
  type: Tools
  url: https://github.com/woocommerce/woocommerce-rest-api-js-lib
- group: build
  title: WooCommerce REST API PHP Library
  type: Tools
  url: https://github.com/woocommerce/wc-api-php
- group: build
  title: WooCommerce QIT MCP Server
  type: Tools
  url: https://github.com/woocommerce/qit-mcp
- group: build
  title: WooCommerce MCP Ability Plugin
  type: Tools
  url: https://github.com/woocommerce/wc-mcp-ability
- group: build
  title: WooCommerce REST API JS Library (npm)
  type: SDKs
  url: https://www.npmjs.com/package/@woocommerce/woocommerce-rest-api
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/woocommerce/wc-mcp-ability
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.woocommerce.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/woocommerce/terms/woocommerce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/woocommerce-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/woocommerce/deprecation/woocommerce-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/woocommerce-deprecation-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/woocommerce/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/woocommerce/wccom-feature-requests-triage-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/woocommerce/woocommerce-claude
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/woocommerce/agent-apps
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/woocommerce/woocommerce-google-analytics-integration
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/woocommerce/qit-cli
created: '2026-05-03'
description: WooCommerce is the world's most popular open-source eCommerce platform, built on WordPress. It provides a comprehensive REST API for managing products, orders, customers, coupons, reports, webhooks, and store settings, plus a public-facing Store API for headless frontends. WooCommerce also delivers real-time events via webhooks for order, product, customer, and subscription lifecycle changes.
examples:
- key_count: 39
  name: WooCommerce Order Example
  slug: woocommerce-order-example
- key_count: 61
  name: WooCommerce Product Example
  slug: woocommerce-product-example
- key_count: 11
  name: WooCommerce Rest Api Address Example
  slug: woocommerce-rest-api-address-example
- key_count: 3
  name: WooCommerce Rest Api Batch Product Request Example
  slug: woocommerce-rest-api-batch-product-request-example
- key_count: 3
  name: WooCommerce Rest Api Batch Product Response Example
  slug: woocommerce-rest-api-batch-product-response-example
- key_count: 17
  name: WooCommerce Rest Api Coupon Example
  slug: woocommerce-rest-api-coupon-example
- key_count: 13
  name: WooCommerce Rest Api Coupon Input Example
  slug: woocommerce-rest-api-coupon-input-example
- key_count: 10
  name: WooCommerce Rest Api Customer Download Example
  slug: woocommerce-rest-api-customer-download-example
- key_count: 15
  name: WooCommerce Rest Api Customer Example
  slug: woocommerce-rest-api-customer-example
- key_count: 8
  name: WooCommerce Rest Api Customer Input Example
  slug: woocommerce-rest-api-customer-input-example
- key_count: 13
  name: WooCommerce Rest Api Line Item Example
  slug: woocommerce-rest-api-line-item-example
- key_count: 3
  name: WooCommerce Rest Api Meta Data Example
  slug: woocommerce-rest-api-meta-data-example
- key_count: 25
  name: WooCommerce Rest Api Order Example
  slug: woocommerce-rest-api-order-example
- key_count: 9
  name: WooCommerce Rest Api Order Input Example
  slug: woocommerce-rest-api-order-input-example
- key_count: 5
  name: WooCommerce Rest Api Order Note Example
  slug: woocommerce-rest-api-order-note-example
- key_count: 3
  name: WooCommerce Rest Api Order Note Input Example
  slug: woocommerce-rest-api-order-note-input-example
- key_count: 7
  name: WooCommerce Rest Api Order Refund Example
  slug: woocommerce-rest-api-order-refund-example
- key_count: 5
  name: WooCommerce Rest Api Order Refund Input Example
  slug: woocommerce-rest-api-order-refund-input-example
- key_count: 9
  name: WooCommerce Rest Api Payment Gateway Example
  slug: woocommerce-rest-api-payment-gateway-example
- key_count: 2
  name: WooCommerce Rest Api Payment Gateway Input Example
  slug: woocommerce-rest-api-payment-gateway-input-example
- key_count: 6
  name: WooCommerce Rest Api Product Attribute Example
  slug: woocommerce-rest-api-product-attribute-example
- key_count: 9
  name: WooCommerce Rest Api Product Category Example
  slug: woocommerce-rest-api-product-category-example
- key_count: 5
  name: WooCommerce Rest Api Product Category Input Example
  slug: woocommerce-rest-api-product-category-input-example
- key_count: 30
  name: WooCommerce Rest Api Product Example
  slug: woocommerce-rest-api-product-example
- key_count: 4
  name: WooCommerce Rest Api Product Image Example
  slug: woocommerce-rest-api-product-image-example
- key_count: 20
  name: WooCommerce Rest Api Product Input Example
  slug: woocommerce-rest-api-product-input-example
- key_count: 13
  name: WooCommerce Rest Api Product Variation Example
  slug: woocommerce-rest-api-product-variation-example
- key_count: 9
  name: WooCommerce Rest Api Product Variation Input Example
  slug: woocommerce-rest-api-product-variation-input-example
- key_count: 11
  name: WooCommerce Rest Api Sales Report Example
  slug: woocommerce-rest-api-sales-report-example
- key_count: 8
  name: WooCommerce Rest Api Shipping Method Example
  slug: woocommerce-rest-api-shipping-method-example
- key_count: 3
  name: WooCommerce Rest Api Shipping Zone Example
  slug: woocommerce-rest-api-shipping-zone-example
- key_count: 3
  name: WooCommerce Rest Api System Status Example
  slug: woocommerce-rest-api-system-status-example
- key_count: 11
  name: WooCommerce Rest Api Tax Rate Example
  slug: woocommerce-rest-api-tax-rate-example
- key_count: 9
  name: WooCommerce Rest Api Webhook Example
  slug: woocommerce-rest-api-webhook-example
- key_count: 5
  name: WooCommerce Rest Api Webhook Input Example
  slug: woocommerce-rest-api-webhook-input-example
- key_count: 5
  name: WooCommerce Store Api Add Cart Item Input Example
  slug: woocommerce-store-api-add-cart-item-input-example
- key_count: 5
  name: WooCommerce Store Api Attribute Term Example
  slug: woocommerce-store-api-attribute-term-example
- key_count: 2
  name: WooCommerce Store Api Cart Customer Input Example
  slug: woocommerce-store-api-cart-customer-input-example
- key_count: 14
  name: WooCommerce Store Api Cart Example
  slug: woocommerce-store-api-cart-example
- key_count: 11
  name: WooCommerce Store Api Cart Item Example
  slug: woocommerce-store-api-cart-item-example
- key_count: 5
  name: WooCommerce Store Api Cart Shipping Rate Example
  slug: woocommerce-store-api-cart-shipping-rate-example
- key_count: 11
  name: WooCommerce Store Api Cart Totals Example
  slug: woocommerce-store-api-cart-totals-example
- key_count: 4
  name: WooCommerce Store Api Checkout Example
  slug: woocommerce-store-api-checkout-example
- key_count: 6
  name: WooCommerce Store Api Checkout Input Example
  slug: woocommerce-store-api-checkout-input-example
- key_count: 9
  name: WooCommerce Store Api Checkout Order Example
  slug: woocommerce-store-api-checkout-order-example
- key_count: 3
  name: WooCommerce Store Api Product Collection Data Example
  slug: woocommerce-store-api-product-collection-data-example
- key_count: 11
  name: WooCommerce Store Api Store Address Example
  slug: woocommerce-store-api-store-address-example
- key_count: 5
  name: WooCommerce Store Api Store Brand Example
  slug: woocommerce-store-api-store-brand-example
- key_count: 8
  name: WooCommerce Store Api Store Order Example
  slug: woocommerce-store-api-store-order-example
- key_count: 6
  name: WooCommerce Store Api Store Product Attribute Example
  slug: woocommerce-store-api-store-product-attribute-example
- key_count: 8
  name: WooCommerce Store Api Store Product Category Example
  slug: woocommerce-store-api-store-product-category-example
- key_count: 23
  name: WooCommerce Store Api Store Product Example
  slug: woocommerce-store-api-store-product-example
- key_count: 7
  name: WooCommerce Store Api Store Product Image Example
  slug: woocommerce-store-api-store-product-image-example
- key_count: 10
  name: WooCommerce Store Api Store Product Price Example
  slug: woocommerce-store-api-store-product-price-example
- key_count: 6
  name: WooCommerce Store Api Store Product Tag Example
  slug: woocommerce-store-api-store-product-tag-example
- key_count: 7
  name: WooCommerce Store Api Store Review Example
  slug: woocommerce-store-api-store-review-example
- key_count: 13
  name: WooCommerce Webhook Example
  slug: woocommerce-webhook-example
features:
- Free open-source WordPress plugin
- 0% revenue share, no platform fees
- 'Hosting: $25-$350/month from chosen provider'
- 'Payment processing: ~2.50%-2.90% + $0.30 (gateway-dependent)'
- 'Extensions: $29-$299/year each'
- REST API at /wp-json/wc/v3/
- OAuth 1.0a + WooCommerce Consumer Keys
- Webhooks for order, customer, product events
- Bulk operations up to 100 items/request
- WordPress ecosystem of themes and plugins
- WooCommerce Stripe, WooPayments, PayPal, Square gateways
- WooCommerce Subscriptions for recurring billing
- WooCommerce Shipping for label printing
- WooCommerce Marketplace for extensions
- Multilingual via WPML/Polylang
- Run multiple gateways simultaneously
finops:
- has_sources: true
  method: derived
  name: WooCommerce Finops
  primary_unit: ''
  service_category: ''
  slug: woocommerce-finops
  template: true
graphqls:
- description: WooCommerce provides GraphQL support via the **WPGraphQL WooCommerce** extension (also known as **WooGraphQL**). This is an open-source WordPress plugin that exposes WooCommerce store data through a G
  name: WooCommerce GraphQL
  slug: woocommerce-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/woocommerce.png
integrations:
- description: WooCommerce runs as a WordPress plugin and uses the WordPress REST API infrastructure.
  name: WordPress
- description: Official PayPal payment gateway integration for WooCommerce.
  name: PayPal
- description: Official Stripe payment gateway integration.
  name: Stripe
- description: Order fulfillment and shipping integration.
  name: ShipStation
- description: Email marketing integration for customer segmentation and abandoned cart.
  name: Mailchimp
- description: Official Reddit for WooCommerce integration for ad conversion tracking.
  name: Reddit Ads
- description: Official Pinterest for WooCommerce integration for product sync.
  name: Pinterest
json_schemas:
- name: AttributeTerm
  property_count: 5
  slug: woocommerce-attribute-term
- name: OrderNoteInput
  property_count: 3
  slug: woocommerce-order-note-input
- name: OrderNote
  property_count: 5
  slug: woocommerce-order-note
- name: OrderRefundInput
  property_count: 5
  slug: woocommerce-order-refund-input
- name: OrderRefund
  property_count: 7
  slug: woocommerce-order-refund
- name: WooCommerce Order
  property_count: 39
  slug: woocommerce-order
- name: PaymentGatewayInput
  property_count: 2
  slug: woocommerce-payment-gateway-input
- name: PaymentGateway
  property_count: 9
  slug: woocommerce-payment-gateway
- name: ProductCategoryInput
  property_count: 5
  slug: woocommerce-product-category-input
- name: ProductCategory
  property_count: 9
  slug: woocommerce-product-category
- name: WooCommerce Product
  property_count: 61
  slug: woocommerce-product
- name: ProductVariationInput
  property_count: 9
  slug: woocommerce-product-variation-input
- name: ProductVariation
  property_count: 13
  slug: woocommerce-product-variation
- name: Address
  property_count: 11
  slug: woocommerce-rest-api-address
- name: BatchProductRequest
  property_count: 3
  slug: woocommerce-rest-api-batch-product-request
- name: BatchProductResponse
  property_count: 3
  slug: woocommerce-rest-api-batch-product-response
- name: CouponInput
  property_count: 13
  slug: woocommerce-rest-api-coupon-input
- name: Coupon
  property_count: 17
  slug: woocommerce-rest-api-coupon
- name: CustomerDownload
  property_count: 10
  slug: woocommerce-rest-api-customer-download
- name: CustomerInput
  property_count: 8
  slug: woocommerce-rest-api-customer-input
- name: Customer
  property_count: 15
  slug: woocommerce-rest-api-customer
- name: LineItem
  property_count: 13
  slug: woocommerce-rest-api-line-item
- name: MetaData
  property_count: 3
  slug: woocommerce-rest-api-meta-data
- name: OrderInput
  property_count: 9
  slug: woocommerce-rest-api-order-input
- name: OrderNoteInput
  property_count: 3
  slug: woocommerce-rest-api-order-note-input
- name: OrderNote
  property_count: 5
  slug: woocommerce-rest-api-order-note
- name: OrderRefundInput
  property_count: 5
  slug: woocommerce-rest-api-order-refund-input
- name: OrderRefund
  property_count: 7
  slug: woocommerce-rest-api-order-refund
- name: Order
  property_count: 25
  slug: woocommerce-rest-api-order
- name: PaymentGatewayInput
  property_count: 2
  slug: woocommerce-rest-api-payment-gateway-input
- name: PaymentGateway
  property_count: 9
  slug: woocommerce-rest-api-payment-gateway
- name: ProductAttribute
  property_count: 6
  slug: woocommerce-rest-api-product-attribute
- name: ProductCategoryInput
  property_count: 5
  slug: woocommerce-rest-api-product-category-input
- name: ProductCategory
  property_count: 9
  slug: woocommerce-rest-api-product-category
- name: ProductImage
  property_count: 4
  slug: woocommerce-rest-api-product-image
- name: ProductInput
  property_count: 20
  slug: woocommerce-rest-api-product-input
- name: Product
  property_count: 30
  slug: woocommerce-rest-api-product
- name: ProductVariationInput
  property_count: 9
  slug: woocommerce-rest-api-product-variation-input
- name: ProductVariation
  property_count: 13
  slug: woocommerce-rest-api-product-variation
- name: SalesReport
  property_count: 11
  slug: woocommerce-rest-api-sales-report
- name: ShippingMethod
  property_count: 8
  slug: woocommerce-rest-api-shipping-method
- name: ShippingZone
  property_count: 3
  slug: woocommerce-rest-api-shipping-zone
- name: SystemStatus
  property_count: 3
  slug: woocommerce-rest-api-system-status
- name: TaxRate
  property_count: 11
  slug: woocommerce-rest-api-tax-rate
- name: WebhookInput
  property_count: 5
  slug: woocommerce-rest-api-webhook-input
- name: Webhook
  property_count: 9
  slug: woocommerce-rest-api-webhook
- name: SalesReport
  property_count: 11
  slug: woocommerce-sales-report
- name: ShippingMethod
  property_count: 8
  slug: woocommerce-shipping-method
- name: ShippingZone
  property_count: 3
  slug: woocommerce-shipping-zone
- name: AddCartItemInput
  property_count: 5
  slug: woocommerce-store-api-add-cart-item-input
- name: AttributeTerm
  property_count: 5
  slug: woocommerce-store-api-attribute-term
- name: CartCustomerInput
  property_count: 2
  slug: woocommerce-store-api-cart-customer-input
- name: CartItem
  property_count: 11
  slug: woocommerce-store-api-cart-item
- name: Cart
  property_count: 14
  slug: woocommerce-store-api-cart
- name: CartShippingRate
  property_count: 5
  slug: woocommerce-store-api-cart-shipping-rate
- name: CartTotals
  property_count: 11
  slug: woocommerce-store-api-cart-totals
- name: CheckoutInput
  property_count: 6
  slug: woocommerce-store-api-checkout-input
- name: CheckoutOrder
  property_count: 9
  slug: woocommerce-store-api-checkout-order
- name: Checkout
  property_count: 4
  slug: woocommerce-store-api-checkout
- name: ProductCollectionData
  property_count: 3
  slug: woocommerce-store-api-product-collection-data
- name: StoreAddress
  property_count: 11
  slug: woocommerce-store-api-store-address
- name: StoreBrand
  property_count: 5
  slug: woocommerce-store-api-store-brand
- name: StoreOrder
  property_count: 8
  slug: woocommerce-store-api-store-order
- name: StoreProductAttribute
  property_count: 6
  slug: woocommerce-store-api-store-product-attribute
- name: StoreProductCategory
  property_count: 8
  slug: woocommerce-store-api-store-product-category
- name: StoreProductImage
  property_count: 7
  slug: woocommerce-store-api-store-product-image
- name: StoreProductPrice
  property_count: 10
  slug: woocommerce-store-api-store-product-price
- name: StoreProduct
  property_count: 23
  slug: woocommerce-store-api-store-product
- name: StoreProductTag
  property_count: 6
  slug: woocommerce-store-api-store-product-tag
- name: StoreReview
  property_count: 7
  slug: woocommerce-store-api-store-review
- name: StoreBrand
  property_count: 5
  slug: woocommerce-store-brand
- name: StoreProductAttribute
  property_count: 6
  slug: woocommerce-store-product-attribute
- name: StoreProductTag
  property_count: 6
  slug: woocommerce-store-product-tag
- name: StoreReview
  property_count: 7
  slug: woocommerce-store-review
- name: SystemStatus
  property_count: 3
  slug: woocommerce-system-status
- name: TaxRate
  property_count: 11
  slug: woocommerce-tax-rate
- name: WebhookInput
  property_count: 5
  slug: woocommerce-webhook-input
- name: WooCommerce Webhook
  property_count: 13
  slug: woocommerce-webhook
json_structures:
- name: WooCommerce Order Structure
  property_count: 39
  slug: woocommerce-order-structure
- name: WooCommerce Product Structure
  property_count: 61
  slug: woocommerce-product-structure
- name: WooCommerce Rest Api Address Structure
  property_count: 11
  slug: woocommerce-rest-api-address-structure
- name: WooCommerce Rest Api Batch Product Request Structure
  property_count: 3
  slug: woocommerce-rest-api-batch-product-request-structure
- name: WooCommerce Rest Api Batch Product Response Structure
  property_count: 3
  slug: woocommerce-rest-api-batch-product-response-structure
- name: WooCommerce Rest Api Coupon Input Structure
  property_count: 13
  slug: woocommerce-rest-api-coupon-input-structure
- name: WooCommerce Rest Api Coupon Structure
  property_count: 17
  slug: woocommerce-rest-api-coupon-structure
- name: WooCommerce Rest Api Customer Download Structure
  property_count: 10
  slug: woocommerce-rest-api-customer-download-structure
- name: WooCommerce Rest Api Customer Input Structure
  property_count: 8
  slug: woocommerce-rest-api-customer-input-structure
- name: WooCommerce Rest Api Customer Structure
  property_count: 15
  slug: woocommerce-rest-api-customer-structure
- name: WooCommerce Rest Api Line Item Structure
  property_count: 13
  slug: woocommerce-rest-api-line-item-structure
- name: WooCommerce Rest Api Meta Data Structure
  property_count: 3
  slug: woocommerce-rest-api-meta-data-structure
- name: WooCommerce Rest Api Order Input Structure
  property_count: 9
  slug: woocommerce-rest-api-order-input-structure
- name: WooCommerce Rest Api Order Note Input Structure
  property_count: 3
  slug: woocommerce-rest-api-order-note-input-structure
- name: WooCommerce Rest Api Order Note Structure
  property_count: 5
  slug: woocommerce-rest-api-order-note-structure
- name: WooCommerce Rest Api Order Refund Input Structure
  property_count: 5
  slug: woocommerce-rest-api-order-refund-input-structure
- name: WooCommerce Rest Api Order Refund Structure
  property_count: 7
  slug: woocommerce-rest-api-order-refund-structure
- name: WooCommerce Rest Api Order Structure
  property_count: 25
  slug: woocommerce-rest-api-order-structure
- name: WooCommerce Rest Api Payment Gateway Input Structure
  property_count: 2
  slug: woocommerce-rest-api-payment-gateway-input-structure
- name: WooCommerce Rest Api Payment Gateway Structure
  property_count: 9
  slug: woocommerce-rest-api-payment-gateway-structure
- name: WooCommerce Rest Api Product Attribute Structure
  property_count: 6
  slug: woocommerce-rest-api-product-attribute-structure
- name: WooCommerce Rest Api Product Category Input Structure
  property_count: 5
  slug: woocommerce-rest-api-product-category-input-structure
- name: WooCommerce Rest Api Product Category Structure
  property_count: 9
  slug: woocommerce-rest-api-product-category-structure
- name: WooCommerce Rest Api Product Image Structure
  property_count: 4
  slug: woocommerce-rest-api-product-image-structure
- name: WooCommerce Rest Api Product Input Structure
  property_count: 20
  slug: woocommerce-rest-api-product-input-structure
- name: WooCommerce Rest Api Product Structure
  property_count: 30
  slug: woocommerce-rest-api-product-structure
- name: WooCommerce Rest Api Product Variation Input Structure
  property_count: 9
  slug: woocommerce-rest-api-product-variation-input-structure
- name: WooCommerce Rest Api Product Variation Structure
  property_count: 13
  slug: woocommerce-rest-api-product-variation-structure
- name: WooCommerce Rest Api Sales Report Structure
  property_count: 11
  slug: woocommerce-rest-api-sales-report-structure
- name: WooCommerce Rest Api Shipping Method Structure
  property_count: 8
  slug: woocommerce-rest-api-shipping-method-structure
- name: WooCommerce Rest Api Shipping Zone Structure
  property_count: 3
  slug: woocommerce-rest-api-shipping-zone-structure
- name: WooCommerce Rest Api System Status Structure
  property_count: 3
  slug: woocommerce-rest-api-system-status-structure
- name: WooCommerce Rest Api Tax Rate Structure
  property_count: 11
  slug: woocommerce-rest-api-tax-rate-structure
- name: WooCommerce Rest Api Webhook Input Structure
  property_count: 5
  slug: woocommerce-rest-api-webhook-input-structure
- name: WooCommerce Rest Api Webhook Structure
  property_count: 9
  slug: woocommerce-rest-api-webhook-structure
- name: WooCommerce Store Api Add Cart Item Input Structure
  property_count: 5
  slug: woocommerce-store-api-add-cart-item-input-structure
- name: WooCommerce Store Api Attribute Term Structure
  property_count: 5
  slug: woocommerce-store-api-attribute-term-structure
- name: WooCommerce Store Api Cart Customer Input Structure
  property_count: 2
  slug: woocommerce-store-api-cart-customer-input-structure
- name: WooCommerce Store Api Cart Item Structure
  property_count: 11
  slug: woocommerce-store-api-cart-item-structure
- name: WooCommerce Store Api Cart Shipping Rate Structure
  property_count: 5
  slug: woocommerce-store-api-cart-shipping-rate-structure
- name: WooCommerce Store Api Cart Structure
  property_count: 14
  slug: woocommerce-store-api-cart-structure
- name: WooCommerce Store Api Cart Totals Structure
  property_count: 11
  slug: woocommerce-store-api-cart-totals-structure
- name: WooCommerce Store Api Checkout Input Structure
  property_count: 6
  slug: woocommerce-store-api-checkout-input-structure
- name: WooCommerce Store Api Checkout Order Structure
  property_count: 9
  slug: woocommerce-store-api-checkout-order-structure
- name: WooCommerce Store Api Checkout Structure
  property_count: 4
  slug: woocommerce-store-api-checkout-structure
- name: WooCommerce Store Api Product Collection Data Structure
  property_count: 3
  slug: woocommerce-store-api-product-collection-data-structure
- name: WooCommerce Store Api Store Address Structure
  property_count: 11
  slug: woocommerce-store-api-store-address-structure
- name: WooCommerce Store Api Store Brand Structure
  property_count: 5
  slug: woocommerce-store-api-store-brand-structure
- name: WooCommerce Store Api Store Order Structure
  property_count: 8
  slug: woocommerce-store-api-store-order-structure
- name: WooCommerce Store Api Store Product Attribute Structure
  property_count: 6
  slug: woocommerce-store-api-store-product-attribute-structure
- name: WooCommerce Store Api Store Product Category Structure
  property_count: 8
  slug: woocommerce-store-api-store-product-category-structure
- name: WooCommerce Store Api Store Product Image Structure
  property_count: 7
  slug: woocommerce-store-api-store-product-image-structure
- name: WooCommerce Store Api Store Product Price Structure
  property_count: 10
  slug: woocommerce-store-api-store-product-price-structure
- name: WooCommerce Store Api Store Product Structure
  property_count: 23
  slug: woocommerce-store-api-store-product-structure
- name: WooCommerce Store Api Store Product Tag Structure
  property_count: 6
  slug: woocommerce-store-api-store-product-tag-structure
- name: WooCommerce Store Api Store Review Structure
  property_count: 7
  slug: woocommerce-store-api-store-review-structure
- name: WooCommerce Webhook Structure
  property_count: 13
  slug: woocommerce-webhook-structure
jsonld:
- class_count: 0
  name: Woocommerce Context
  property_count: 8
  slug: woocommerce-context
- class_count: 4
  name: Woocommerce Order Schema.Json Context
  property_count: 36
  slug: woocommerce-order-schema.json-context
- class_count: 5
  name: Woocommerce Product Schema.Json Context
  property_count: 57
  slug: woocommerce-product-schema.json-context
- class_count: 2
  name: Woocommerce Rest Api Batch Product Context
  property_count: 3
  slug: woocommerce-rest-api-batch-product-context
- class_count: 11
  name: Woocommerce Rest Api Context
  property_count: 81
  slug: woocommerce-rest-api-context
- class_count: 2
  name: Woocommerce Rest Api Coupon Context
  property_count: 12
  slug: woocommerce-rest-api-coupon-context
- class_count: 4
  name: Woocommerce Rest Api Customer Context
  property_count: 25
  slug: woocommerce-rest-api-customer-context
- class_count: 2
  name: Woocommerce Rest Api Line Context
  property_count: 12
  slug: woocommerce-rest-api-line-context
- class_count: 1
  name: Woocommerce Rest Api Meta Context
  property_count: 3
  slug: woocommerce-rest-api-meta-context
- class_count: 5
  name: Woocommerce Rest Api Order Context
  property_count: 25
  slug: woocommerce-rest-api-order-context
- class_count: 1
  name: Woocommerce Rest Api Order Note Context
  property_count: 3
  slug: woocommerce-rest-api-order-note-context
- class_count: 1
  name: Woocommerce Rest Api Order Refund Context
  property_count: 5
  slug: woocommerce-rest-api-order-refund-context
- class_count: 2
  name: Woocommerce Rest Api Payment Context
  property_count: 8
  slug: woocommerce-rest-api-payment-context
- class_count: 1
  name: Woocommerce Rest Api Payment Gateway Context
  property_count: 2
  slug: woocommerce-rest-api-payment-gateway-context
- class_count: 3
  name: Woocommerce Rest Api Product Category Context
  property_count: 3
  slug: woocommerce-rest-api-product-category-context
- class_count: 7
  name: Woocommerce Rest Api Product Context
  property_count: 33
  slug: woocommerce-rest-api-product-context
- class_count: 2
  name: Woocommerce Rest Api Product Variation Context
  property_count: 12
  slug: woocommerce-rest-api-product-variation-context
- class_count: 1
  name: Woocommerce Rest Api Sales Context
  property_count: 11
  slug: woocommerce-rest-api-sales-context
- class_count: 3
  name: Woocommerce Rest Api Shipping Context
  property_count: 8
  slug: woocommerce-rest-api-shipping-context
- class_count: 3
  name: Woocommerce Rest Api System Context
  property_count: 14
  slug: woocommerce-rest-api-system-context
- class_count: 2
  name: Woocommerce Rest Api Tax Context
  property_count: 10
  slug: woocommerce-rest-api-tax-context
- class_count: 2
  name: Woocommerce Rest Api Webhook Context
  property_count: 4
  slug: woocommerce-rest-api-webhook-context
- class_count: 1
  name: Woocommerce Store Api Add Cart Item Context
  property_count: 5
  slug: woocommerce-store-api-add-cart-item-context
- class_count: 3
  name: Woocommerce Store Api Attribute Context
  property_count: 3
  slug: woocommerce-store-api-attribute-context
- class_count: 3
  name: Woocommerce Store Api Cart Context
  property_count: 33
  slug: woocommerce-store-api-cart-context
- class_count: 2
  name: Woocommerce Store Api Cart Customer Context
  property_count: 12
  slug: woocommerce-store-api-cart-customer-context
- class_count: 2
  name: Woocommerce Store Api Cart Shipping Context
  property_count: 10
  slug: woocommerce-store-api-cart-shipping-context
- class_count: 3
  name: Woocommerce Store Api Checkout Context
  property_count: 24
  slug: woocommerce-store-api-checkout-context
- class_count: 3
  name: Woocommerce Store Api Context
  property_count: 37
  slug: woocommerce-store-api-context
- class_count: 1
  name: Woocommerce Store Api Product Collection Context
  property_count: 5
  slug: woocommerce-store-api-product-collection-context
- class_count: 10
  name: Woocommerce Store Api Store Context
  property_count: 61
  slug: woocommerce-store-api-store-context
- class_count: 7
  name: Woocommerce Store Api Store Product Context
  property_count: 26
  slug: woocommerce-store-api-store-product-context
- class_count: 4
  name: Woocommerce Webhook Schema.Json Context
  property_count: 10
  slug: woocommerce-webhook-schema.json-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: WooCommerce
nav: Providers
network: true
overview: 'WooCommerce publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Webhook Events, Cart API, Checkout API, and 18 more. Tagged areas include WooCommerce, E-Commerce, Open Source, Order, and Product.


  The WooCommerce catalog on APIs.io includes 1 event-driven AsyncAPI specification, 33 JSON-LD contexts, and 4 Spectral governance rulesets.


  WooCommerce''s developer surface includes pricing, authentication, documentation, getting-started guide, GitHub presence, engineering blog, support, and 102 more developer resources.'
plans:
- name: WooCommerce Plans Pricing
  plan_count: 2
  slug: woocommerce-plans-pricing
- name: WooCommerce Price Estimates
  plan_count: 0
  slug: woocommerce-price-estimates
random_paper: 24
rate_limits:
- limit_count: 2
  name: WooCommerce Rate Limits
  slug: woocommerce-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: WooCommerce — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: woocommerce-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: WooCommerce — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: woocommerce-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: WooCommerce API Rules
  rule_count: 67
  severity_counts:
    error: 57
    hint: 0
    info: 4
    warn: 6
  slug: woocommerce-rules
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: WooCommerce API Rules
  rule_count: 45
  severity_counts:
    error: 12
    hint: 0
    info: 5
    warn: 28
  slug: woocommerce-spectral-rules
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.94
  coverage:
    artifact_dirs: 44
    catalog_earned: 77.0
    catalog_earned_first_party: 16.0
    catalog_gap: 38.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 45.8
    developer_ergonomics: 70.2
    discoverability: 71.7
    operational_transparency: 81.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 55.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 21
      marker_coverage: 100.0
      total: 21
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/woocommerce/woocommerce-2026-06-20T201543.png
security:
- kind: authentication
  name: WooCommerce Authentication
  slug: woocommerce-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: WooCommerce Domain Security
  slug: woocommerce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: WooCommerce Vulnerability Disclosure
  slug: woocommerce-vulnerability-disclosure
  summary_line: Hackerone
slug: woocommerce
tags:
- WooCommerce
- E-Commerce
- Open Source
- Order
- Product
- WordPress
use_cases:
- description: Build custom React or Vue frontends using the Store API for products, cart, and checkout.
  name: Headless Storefront
- description: Sync orders and inventory with ERP systems via the REST API and webhooks.
  name: ERP Integration
- description: Automate order fulfillment workflows using webhook notifications and REST API updates.
  name: Order Fulfillment
- description: Sync product catalog from a PIM system to WooCommerce via the REST API.
  name: Product Catalog Sync
- description: Pull sales reports and customer data via the Reports API for BI tools.
  name: Analytics and Reporting
website: https://woocommerce.com
---
