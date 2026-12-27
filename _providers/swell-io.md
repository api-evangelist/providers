---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 1
  name: Swell Agentic Access
  operation_count: 135
  slug: swell-io-agentic-access
  summary_line: 135 operations · 71 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: 'Experimental (alpha) GraphQL endpoint that exposes a curated subset of the storefront commerce model — products, attributes, categories, accounts, sessions, carts, orders, payments, payment settings, '
  name: Swell GraphQL API
  slug: swell-graphql-api
- description: Event-driven HTTP callbacks for cart, order, subscription, payment, account, and product lifecycle events. Configurable via the dashboard (Developer → Webhooks) or programmatically through the Backend
  name: Swell Webhooks
  slug: swell-webhooks-api
- description: Swell Apps extend the platform with custom data models (added fields or new entities), events (triggering functions, webhooks, and notifications), edge functions deployed to 200+ locations with no col
  name: Swell Apps Platform
  slug: swell-apps-platform
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Saved shipping/billing addresses on an account.
  name: Swell Account Addresses API
  phrasing_intents:
  - id: listAccountAddresses
    intent: List an account's addresses
    question: What shipping and billing addresses does a customer have on file?
  - id: createAccountAddress
    intent: Add an address to an account
    question: How do I add a new shipping address to a customer's account?
  phrasing_ops: 2
  slug: swell-io-account-addresses-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Authenticated customer account operations.
  name: Swell Account API
  phrasing_intents:
  - id: frontendGetAccount
    intent: Get the current customer's account
    question: What email and phone are on the account I'm signed in as?
  - id: frontendUpdateAccount
    intent: Update the current customer's account
    question: How do I change the email on my account?
  - id: frontendCreateAccount
    intent: Create a customer account
    question: How do I sign up a new customer account?
  - id: frontendListAccountAddresses
    intent: List the current customer's addresses
    question: What billing and shipping addresses are on file for my account?
  - id: frontendCreateAccountAddress
    intent: Add an address to the current account
    question: How do I add a new shipping address to my account?
  - id: frontendUpdateAccountAddress
    intent: Update an address on the current account
    question: How do I edit an address already saved on my account?
  - id: frontendDeleteAccountAddress
    intent: Delete an address from the current account
    question: How do I remove an address from my account?
  - id: frontendListAccountCards
    intent: List saved cards on the current account
    question: Which cards are saved on my account?
  phrasing_ops: 10
  slug: swell-io-account-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Saved payment cards on an account.
  name: Swell Account Cards API
  phrasing_intents:
  - id: listAccountCards
    intent: List a customer's saved cards
    question: Which cards has a customer saved on file?
  - id: createAccountCard
    intent: Save a card to a customer's account
    question: How do I save a card to a customer's account?
  phrasing_ops: 2
  slug: swell-io-account-cards-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Store credit balances and transactions per account.
  name: Swell Account Credits API
  phrasing_intents:
  - id: listAccountCredits
    intent: List a customer's account credits
    question: What account credits have been issued to a customer?
  - id: createAccountCredit
    intent: Issue or adjust a customer account credit
    question: How do I give a customer a credit on their account?
  phrasing_ops: 2
  slug: swell-io-account-credits-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Login, logout, and session recovery.
  name: Swell Account Session API
  phrasing_intents:
  - id: frontendAccountLogin
    intent: Log in to the storefront account
    question: How does a shopper log in to their account on the storefront?
  - id: frontendAccountLogout
    intent: Log out of the storefront account
    question: How does a shopper log out of their account?
  - id: frontendAccountRecover
    intent: Send a password recovery email
    question: How does a shopper get a link to reset their password?
  - id: frontendAccountResetPassword
    intent: Reset a password with a recovery key
    question: How do I set a new password after clicking a recovery link?
  phrasing_ops: 4
  slug: swell-io-account-session-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Customer accounts including billing/shipping, saved cards, and history.
  name: Swell Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List customer accounts
    question: How do I get a list of all my customers?
  - id: createAccount
    intent: Create a customer account
    question: How do I create a new customer account from my own system?
  - id: getAccount
    intent: Retrieve a customer account
    question: How do I look up one customer's account details?
  - id: updateAccount
    intent: Update a customer account
    question: How do I change a customer's email or phone number?
  - id: deleteAccount
    intent: Delete a customer account
    question: How do I permanently remove a customer account?
  phrasing_ops: 5
  slug: swell-io-accounts-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Product attributes used for filtering and faceted search.
  name: Swell Attributes API
  phrasing_intents:
  - id: listAttributes
    intent: List product attributes
    question: What attributes are available for products?
  - id: createAttribute
    intent: Create a product attribute
    question: How do I add a new attribute like size or colour?
  - id: frontendListAttributes
    intent: List attributes for the storefront
    question: Which attributes does the storefront use?
  phrasing_ops: 3
  slug: swell-io-attributes-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Session-scoped shopping cart for the current visitor.
  name: Swell Cart API
  phrasing_intents:
  - id: frontendGetCart
    intent: Get the current cart
    question: What's in the shopper's cart right now?
  - id: frontendUpdateCart
    intent: Update the current cart
    question: How do I change the items or totals in the shopper's cart?
  - id: frontendAddCartItem
    intent: Add a product to the cart
    question: How do I add a product to the cart from a product page?
  - id: frontendUpdateCartItem
    intent: Change a cart item's quantity
    question: How do I change how many of an item are in the cart?
  - id: frontendRemoveCartItem
    intent: Remove a cart item
    question: How do I remove an item from the cart?
  - id: frontendApplyCoupon
    intent: Apply a coupon to the cart
    question: How do I apply a discount coupon to the cart?
  - id: frontendApplyGiftcard
    intent: Apply a gift card to the cart
    question: How do I apply a gift card to the cart?
  - id: frontendRecoverCart
    intent: Recover a cart from a recovery token
    question: How do I restore a shopper's cart from a recovery link?
  phrasing_ops: 8
  slug: swell-io-cart-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Pending purchase requests that can be converted into orders.
  name: Swell Carts API
  phrasing_intents:
  - id: listCarts
    intent: List shopping carts
    question: Which carts are still in progress on my store?
  - id: createCart
    intent: Create a shopping cart
    question: How do I start a new cart for a customer?
  - id: getCart
    intent: Retrieve a shopping cart
    question: What items and totals are in a specific cart?
  - id: updateCart
    intent: Update a shopping cart
    question: How do I add an item to an existing cart?
  - id: deleteCart
    intent: Delete a shopping cart
    question: Can I delete a cart that a customer abandoned?
  phrasing_ops: 5
  slug: swell-io-carts-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Category tree and product taxonomy.
  name: Swell Categories API
  phrasing_intents:
  - id: listCategories
    intent: List product categories
    question: What product categories are set up in my store?
  - id: createCategory
    intent: Create a product category
    question: How do I add a new category for organizing products?
  - id: getCategory
    intent: Retrieve a product category
    question: How do I look up one category by its ID?
  - id: updateCategory
    intent: Update a product category
    question: Can I rename or edit an existing category?
  - id: deleteCategory
    intent: Delete a product category
    question: How do I remove a category I no longer use?
  - id: frontendListCategories
    intent: List categories for the storefront
    question: What categories does the storefront show to customers?
  - id: frontendGetCategory
    intent: Retrieve a storefront category by slug
    question: How do I fetch a category by its slug for the storefront?
  phrasing_ops: 7
  slug: swell-io-categories-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Cart conversion and order placement.
  name: Swell Checkout API
  phrasing_intents:
  - id: frontendSubmitOrder
    intent: Submit the cart as an order
    question: How do I turn a shopper's cart into an order?
  phrasing_ops: 1
  slug: swell-io-checkout-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Pages, custom data models, and stored records.
  name: Swell Content API
  phrasing_intents:
  - id: listPages
    intent: List content pages
    question: What pages exist on my site?
  - id: createPage
    intent: Create a content page
    question: How do I add a new page to my site?
  - id: getPage
    intent: Retrieve a content page
    question: How do I fetch one content page by ID?
  - id: updatePage
    intent: Update a content page
    question: How do I edit an existing page?
  - id: deletePage
    intent: Delete a content page
    question: How do I remove a page from my site?
  - id: frontendListMenus
    intent: List navigation menus
    question: Which navigation menus are set up on the site?
  - id: frontendListContent
    intent: List records of a custom content model
    question: How do I get all records of a custom content model?
  - id: frontendGetContent
    intent: Retrieve a custom content record
    question: How do I fetch one record of a custom content model?
  phrasing_ops: 8
  slug: swell-io-content-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Coupon definitions with codes, redemptions, and discount rules.
  name: Swell Coupons API
  phrasing_intents:
  - id: listCoupons
    intent: List coupons
    question: What coupons are available in my store?
  - id: createCoupon
    intent: Create a coupon
    question: How do I create a new discount code for my store?
  - id: getCoupon
    intent: Get a coupon
    question: How do I look up one coupon by ID?
  - id: updateCoupon
    intent: Update a coupon
    question: How do I change the details of an existing coupon?
  - id: deleteCoupon
    intent: Delete a coupon
    question: How do I remove a coupon from my store?
  - id: frontendGetCoupon
    intent: Validate a coupon code
    question: How do I check whether a customer's coupon code is valid?
  phrasing_ops: 6
  slug: swell-io-coupons-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Event records emitted by the platform.
  name: Swell Events API
  phrasing_intents:
  - id: listEvents
    intent: List store events
    question: What events have happened in my store recently?
  phrasing_ops: 1
  slug: swell-io-events-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Stored files (images, attachments) served via Swell CDN.
  name: Swell Files API
  phrasing_intents:
  - id: listFiles
    intent: List uploaded files
    question: Which files have I uploaded to my store?
  - id: uploadFile
    intent: Upload a file
    question: How do I upload an image or document to my store?
  phrasing_ops: 2
  slug: swell-io-files-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Gift cards, debit transactions, and gift card products.
  name: Swell Gift Cards API
  phrasing_intents:
  - id: listGiftcards
    intent: List gift cards
    question: Which gift cards have been issued in my store?
  - id: createGiftcard
    intent: Create a gift card
    question: How do I issue a new gift card?
  - id: getGiftcard
    intent: Retrieve a gift card
    question: How do I look up a gift card by ID?
  - id: updateGiftcard
    intent: Update a gift card
    question: Can I change the balance on an existing gift card?
  - id: frontendGetGiftcard
    intent: Check a gift card balance
    question: How much is left on a gift card?
  phrasing_ops: 5
  slug: swell-io-gift-cards-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Invoices generated for subscription billing cycles and B2B orders.
  name: Swell Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices
    question: Which invoices have been issued to my customers?
  - id: createInvoice
    intent: Create an invoice
    question: How do I issue an invoice to a customer?
  - id: getInvoice
    intent: Retrieve an invoice
    question: How do I look up one invoice by ID?
  - id: updateInvoice
    intent: Update an invoice
    question: Can I change an invoice after it's issued?
  phrasing_ops: 4
  slug: swell-io-invoices-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Customer orders, line items, financial totals, and lifecycle.
  name: Swell Orders API
  phrasing_intents:
  - id: listOrders
    intent: List orders
    question: What orders have been placed in my store?
  - id: createOrder
    intent: Create an order
    question: How do I create a new order for a customer?
  - id: getOrder
    intent: Retrieve an order
    question: What are the details of one order?
  - id: updateOrder
    intent: Update an order
    question: How do I change the status of an existing order?
  - id: deleteOrder
    intent: Delete an order
    question: How do I delete an order?
  - id: frontendListAccountOrders
    intent: List my account's orders
    question: Which orders belong to the signed-in customer?
  - id: frontendGetAccountOrder
    intent: Retrieve one of my orders
    question: What is the status of an order I placed?
  phrasing_ops: 7
  slug: swell-io-orders-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Payment transactions, refunds, and gateway settlement.
  name: Swell Payments API
  phrasing_intents:
  - id: listPayments
    intent: List payments
    question: Which payments have been processed on my store?
  - id: createPayment
    intent: Charge a customer
    question: How do I charge a customer's card?
  - id: getPayment
    intent: Retrieve a payment
    question: What is the status of a particular payment?
  - id: updatePayment
    intent: Update a payment
    question: Can I change the status of an existing payment?
  phrasing_ops: 4
  slug: swell-io-payments-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Product catalog including variants, options, bundles, gift cards, and subscription products.
  name: Swell Products API
  phrasing_intents:
  - id: listProducts
    intent: List products
    question: How do I list all products in my store?
  - id: createProduct
    intent: Create a product
    question: How do I add a new product to my store?
  - id: getProduct
    intent: Retrieve a product
    question: How do I look up one product by its ID?
  - id: updateProduct
    intent: Update a product
    question: How do I change a product's price or description?
  - id: deleteProduct
    intent: Delete a product
    question: How do I remove a product from my store?
  - id: frontendListProducts
    intent: List products for the storefront
    question: How do I list products on the storefront?
  - id: frontendGetProduct
    intent: Look up a product by slug
    question: How do I fetch a product's details from its slug?
  phrasing_ops: 7
  slug: swell-io-products-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Automatic promotion rules applied at cart and checkout.
  name: Swell Promotions API
  phrasing_intents:
  - id: listPromotions
    intent: List promotions
    question: What promotions are currently active on my store?
  - id: createPromotion
    intent: Create a promotion
    question: How do I add a new discount code for a sale?
  - id: getPromotion
    intent: Retrieve a promotion
    question: How do I look up one promotion by its ID?
  - id: updatePromotion
    intent: Update a promotion
    question: How do I change the discount amount on an existing promotion?
  - id: deletePromotion
    intent: Delete a promotion
    question: How do I remove a promotion I no longer need?
  phrasing_ops: 5
  slug: swell-io-promotions-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Shareable purchase links that prefill a cart.
  name: Swell Purchase Links API
  phrasing_intents:
  - id: listPurchaseLinks
    intent: List purchase links
    question: What purchase links have I created for my store?
  - id: createPurchaseLink
    intent: Create a purchase link
    question: How do I create a one-time purchase link for a product?
  phrasing_ops: 2
  slug: swell-io-purchase-links-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Refund records linked to a payment.
  name: Swell Refunds API
  phrasing_intents:
  - id: refundPayment
    intent: Refund a payment
    question: How do I refund a customer's payment?
  - id: listRefunds
    intent: List refunds
    question: What refunds have been issued?
  phrasing_ops: 2
  slug: swell-io-refunds-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Customer return merchandise authorizations.
  name: Swell Returns API
  phrasing_intents:
  - id: listReturns
    intent: List return requests
    question: Which return requests have been filed on my store?
  - id: createReturn
    intent: Open a return request
    question: How do I open a return request for a customer?
  - id: getReturn
    intent: Retrieve a return request
    question: What is the status of a specific return request?
  - id: updateReturn
    intent: Update a return request
    question: Can I change the status of a return request?
  phrasing_ops: 4
  slug: swell-io-returns-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Fulfillment shipments, tracking, and split fulfillment.
  name: Swell Shipments API
  phrasing_intents:
  - id: listShipments
    intent: List shipments
    question: What shipments have been created for my store?
  - id: createShipment
    intent: Create a shipment
    question: How do I record a new shipment for an order?
  - id: getShipment
    intent: Get a shipment
    question: How do I look up one shipment by ID?
  - id: updateShipment
    intent: Update a shipment
    question: Can I update the tracking number on an existing shipment?
  phrasing_ops: 4
  slug: swell-io-shipments-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Stock levels and stock adjustments across locations.
  name: Swell Stock API
  phrasing_intents:
  - id: listStock
    intent: List stock entries
    question: What stock levels do I have for each product?
  - id: adjustStock
    intent: Adjust stock levels
    question: How do I reduce stock when an order ships?
  phrasing_ops: 2
  slug: swell-io-stock-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Public store settings, currencies, payment settings, and menus.
  name: Swell Store API
  phrasing_intents:
  - id: frontendGetSettings
    intent: Get store settings
    question: What are the store's settings?
  - id: frontendGetPaymentSettings
    intent: Get payment settings
    question: What payment methods and gateways are configured?
  - id: frontendListCurrencies
    intent: List supported currencies
    question: Which currencies does the store accept?
  phrasing_ops: 3
  slug: swell-io-store-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Plan templates that define billing schedule and price for recurring products.
  name: Swell Subscription Plans API
  phrasing_intents:
  - id: listSubscriptionPlans
    intent: List subscription plans
    question: What subscription plans are available in my store?
  - id: createSubscriptionPlan
    intent: Create a subscription plan
    question: How do I set up a new subscription plan?
  phrasing_ops: 2
  slug: swell-io-subscription-plans-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Recurring billing subscriptions and plans.
  name: Swell Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List subscriptions
    question: Which subscriptions does a customer have?
  - id: createSubscription
    intent: Create a subscription
    question: How do I sign a customer up for a subscription?
  - id: getSubscription
    intent: Retrieve a subscription
    question: What plan and status does a subscription have?
  - id: updateSubscription
    intent: Update a subscription
    question: How do I change a subscription's plan?
  - id: cancelSubscription
    intent: Cancel a subscription
    question: How do I cancel a customer's subscription?
  - id: frontendListAccountSubscriptions
    intent: List my subscriptions
    question: What subscriptions am I signed up for?
  - id: frontendGetAccountSubscription
    intent: Get a logged-in customer's own subscription
    question: How can a signed-in shopper view one of their own subscriptions on the storefront?
  - id: frontendUpdateAccountSubscription
    intent: Update a customer's subscription
    question: Can I change a customer's subscription plan or billing cycle?
  phrasing_ops: 8
  slug: swell-io-subscriptions-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Variant-level inventory and pricing under a parent product.
  name: Swell Variants API
  phrasing_intents:
  - id: listVariants
    intent: List product variants
    question: Which variants exist for my products?
  - id: createVariant
    intent: Create a product variant
    question: How do I add a new variant to a product?
  - id: getVariant
    intent: Retrieve a product variant
    question: What are the details of one variant?
  - id: updateVariant
    intent: Update a product variant
    question: How do I change a variant's price or stock?
  - id: deleteVariant
    intent: Delete a product variant
    question: How do I remove a variant from a product?
  phrasing_ops: 5
  slug: swell-io-variants-api
- baseURL: https://api.swell.store
  baseurl_source: declared
  description: Webhook subscriptions for receiving event callbacks.
  name: Swell Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook subscriptions
    question: Which webhooks are subscribed on my store?
  - id: createWebhook
    intent: Subscribe a URL to store events
    question: How do I send store events to a URL on my server?
  - id: getWebhook
    intent: Retrieve a webhook subscription
    question: What URL and events does a specific webhook use?
  - id: updateWebhook
    intent: Change a webhook's URL or events
    question: How do I point an existing webhook at a new URL?
  - id: deleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop a webhook from firing?
  phrasing_ops: 5
  slug: swell-io-webhooks-api
arazzos:
- description: Create a backend cart with items and apply a coupon code to it.
  name: Swell Create Cart and Apply Coupon
  slug: swell-io-apply-coupon-to-cart-workflow
- description: Create a cart, populate its items, then convert it into an order.
  name: Swell Build Cart and Convert to Order
  slug: swell-io-build-cart-convert-order-workflow
- description: Locate an account's active subscription and cancel it, branching when none exists.
  name: Swell Find and Cancel Active Subscription
  slug: swell-io-cancel-subscription-workflow
- description: Record a payment against an order, then issue a refund against that payment.
  name: Swell Capture and Refund Payment
  slug: swell-io-capture-refund-payment-workflow
- description: Create a category and then create a product assigned to that category.
  name: Swell Create Category and Product
  slug: swell-io-categorize-product-workflow
- description: Create a product in the catalog and immediately retrieve it to confirm it was stored.
  name: Swell Create and Verify Product
  slug: swell-io-create-product-workflow
- description: Create a recurring subscription for an account and product, then read it back.
  name: Swell Create and Verify Subscription
  slug: swell-io-create-subscription-workflow
- description: Look up a customer by email and reuse it or create it, then place an order.
  name: Swell Find-or-Create Customer and Order
  slug: swell-io-find-or-create-customer-order-workflow
- description: Create a customer account and immediately place an order for that account.
  name: Swell Onboard Customer and Place Order
  slug: swell-io-onboard-customer-order-workflow
- description: Validate a coupon code, then apply it to the session cart only when it is valid.
  name: Swell Storefront Validate and Apply Coupon
  slug: swell-io-storefront-apply-coupon-workflow
- description: Look up a product, add it to the session cart, then submit the cart as an order.
  name: Swell Storefront Add Item and Submit Order
  slug: swell-io-storefront-checkout-workflow
- description: Create a storefront customer account and immediately authenticate the session.
  name: Swell Storefront Register and Log In
  slug: swell-io-storefront-register-login-workflow
- description: Read the session cart, then update the quantity of one of its line items.
  name: Swell Storefront Adjust Cart Item Quantity
  slug: swell-io-storefront-update-cart-item-workflow
artifact_total: 157
collections:
- collection_type: postman
  name: Swell Backend API
  slug: postman-swell-backend-api
- collection_type: postman
  name: Swell Frontend API
  slug: postman-swell-frontend-api
- collection_type: open
  name: Swell Backend API
  slug: open-swell-backend-api
- collection_type: open
  name: Swell Frontend API
  slug: open-swell-frontend-api
- collection_type: open
  name: Swell Backend Account Addresses API
  slug: open-swell-io-account-addresses-api
- collection_type: open
  name: Swell Backend Addresses Account API
  slug: open-swell-io-account-api
- collection_type: open
  name: Swell Backend Account Addresses Account Cards API
  slug: open-swell-io-account-cards-api
- collection_type: open
  name: Swell Backend Account Addresses Account Credits API
  slug: open-swell-io-account-credits-api
- collection_type: open
  name: Swell Backend Account Addresses Account Session API
  slug: open-swell-io-account-session-api
- collection_type: open
  name: Swell Backend Account Addresses Accounts API
  slug: open-swell-io-accounts-api
- collection_type: open
  name: Swell Backend Account Addresses Attributes API
  slug: open-swell-io-attributes-api
- collection_type: open
  name: Swell Backend Account Addresses Cart API
  slug: open-swell-io-cart-api
- collection_type: open
  name: Swell Backend Account Addresses Carts API
  slug: open-swell-io-carts-api
- collection_type: open
  name: Swell Backend Account Addresses Categories API
  slug: open-swell-io-categories-api
- collection_type: open
  name: Swell Backend Account Addresses Checkout API
  slug: open-swell-io-checkout-api
- collection_type: open
  name: Swell Backend Account Addresses Content API
  slug: open-swell-io-content-api
- collection_type: open
  name: Swell Backend Account Addresses Coupons API
  slug: open-swell-io-coupons-api
- collection_type: open
  name: Swell Backend Account Addresses Events API
  slug: open-swell-io-events-api
- collection_type: open
  name: Swell Backend Account Addresses Files API
  slug: open-swell-io-files-api
- collection_type: open
  name: Swell Backend Account Addresses Gift Cards API
  slug: open-swell-io-gift-cards-api
- collection_type: open
  name: Swell Backend Account Addresses Invoices API
  slug: open-swell-io-invoices-api
- collection_type: open
  name: Swell Backend Account Addresses Orders API
  slug: open-swell-io-orders-api
- collection_type: open
  name: Swell Backend Account Addresses Payments API
  slug: open-swell-io-payments-api
- collection_type: open
  name: Swell Backend Account Addresses Products API
  slug: open-swell-io-products-api
- collection_type: open
  name: Swell Backend Account Addresses Promotions API
  slug: open-swell-io-promotions-api
- collection_type: open
  name: Swell Backend Account Addresses Purchase Links API
  slug: open-swell-io-purchase-links-api
- collection_type: open
  name: Swell Backend Account Addresses Refunds API
  slug: open-swell-io-refunds-api
- collection_type: open
  name: Swell Backend Account Addresses Returns API
  slug: open-swell-io-returns-api
- collection_type: open
  name: Swell Backend Account Addresses Shipments API
  slug: open-swell-io-shipments-api
- collection_type: open
  name: Swell Backend Account Addresses Stock API
  slug: open-swell-io-stock-api
- collection_type: open
  name: Swell Backend Account Addresses Store API
  slug: open-swell-io-store-api
- collection_type: open
  name: Swell Backend Account Addresses Subscription Plans API
  slug: open-swell-io-subscription-plans-api
- collection_type: open
  name: Swell Backend Account Addresses Subscriptions API
  slug: open-swell-io-subscriptions-api
- collection_type: open
  name: Swell Backend Account Addresses Variants API
  slug: open-swell-io-variants-api
- collection_type: open
  name: Swell Backend Account Addresses Webhooks API
  slug: open-swell-io-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/swell-io/capabilities/swell-io-capability-edges.yml
  title: Swell Business Capability Map
  type: CapabilityMap
  url: capabilities/swell-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/swell-io/agentic-access/swell-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/swell-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/swell-io/security/swell-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swell-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/swell-io/authentication/swell-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swell-io-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/swell/overview
- group: design
  href: https://artifacts.apis.io/swell-io/arazzo/swell-io-apply-coupon-to-cart-workflow.yml
  title: Swell Create Cart and Apply Coupon
  type: Arazzo
  url: arazzo/swell-io-apply-coupon-to-cart-workflow.yml
- group: design
  href: https://artifacts.apis.io/swell-io/arazzo/swell-io-build-cart-convert-order-workflow.yml
  title: Swell Build Cart and Convert to Order
  type: Arazzo
  url: arazzo/swell-io-build-cart-convert-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/swell-io/arazzo/swell-io-cancel-subscription-workflow.yml
  title: Swell Find and Cancel Active Subscription
  type: Arazzo
  url: arazzo/swell-io-cancel-subscription-workflow.yml
- group: design
  href: https://artifacts.apis.io/swell-io/arazzo/swell-io-capture-refund-payment-workflow.yml
  title: Swell Capture and Refund Payment
  type: Arazzo
  url: arazzo/swell-io-capture-refund-payment-workflow.yml
- group: design
  href: https://artifacts.apis.io/swell-io/arazzo/swell-io-categorize-product-workflow.yml
  title: Swell Create Category and Product
  type: Arazzo
  url: arazzo/swell-io-categorize-product-workflow.yml
- group: design
  href: https://artifacts.apis.io/swell-io/arazzo/swell-io-create-product-workflow.yml
  title: Swell Create and Verify Product
  type: Arazzo
  url: arazzo/swell-io-create-product-workflow.yml
- group: design
  href: https://artifacts.apis.io/swell-io/arazzo/swell-io-create-subscription-workflow.yml
  title: Swell Create and Verify Subscription
  type: Arazzo
  url: arazzo/swell-io-create-subscription-workflow.yml
- group: design
  href: https://artifacts.apis.io/swell-io/arazzo/swell-io-find-or-create-customer-order-workflow.yml
  title: Swell Find-or-Create Customer and Order
  type: Arazzo
  url: arazzo/swell-io-find-or-create-customer-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/swell-io/arazzo/swell-io-onboard-customer-order-workflow.yml
  title: Swell Onboard Customer and Place Order
  type: Arazzo
  url: arazzo/swell-io-onboard-customer-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/swell-io/arazzo/swell-io-storefront-apply-coupon-workflow.yml
  title: Swell Storefront Validate and Apply Coupon
  type: Arazzo
  url: arazzo/swell-io-storefront-apply-coupon-workflow.yml
- group: design
  href: https://artifacts.apis.io/swell-io/arazzo/swell-io-storefront-checkout-workflow.yml
  title: Swell Storefront Add Item and Submit Order
  type: Arazzo
  url: arazzo/swell-io-storefront-checkout-workflow.yml
- group: design
  href: https://artifacts.apis.io/swell-io/arazzo/swell-io-storefront-register-login-workflow.yml
  title: Swell Storefront Register and Log In
  type: Arazzo
  url: arazzo/swell-io-storefront-register-login-workflow.yml
- group: design
  href: https://artifacts.apis.io/swell-io/arazzo/swell-io-storefront-update-cart-item-workflow.yml
  title: Swell Storefront Adjust Cart Item Quantity
  type: Arazzo
  url: arazzo/swell-io-storefront-update-cart-item-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://www.swell.is/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.swell.is/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.swell.is
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.swell.is/guides/quickstart-guide
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.swell.is/guides/core-concepts/platform-overview
- group: other
  title: Features Overview
  type: Features
  url: https://www.swell.is/features
- group: commercial
  title: ''
  type: Pricing
  url: https://www.swell.is/pricing
- group: start
  title: ''
  type: Signup
  url: https://swell.store/signup
- group: start
  title: ''
  type: Login
  url: https://swell.store/admin/login
- group: start
  title: ''
  type: Console
  url: https://swell.store/admin
- group: operate
  title: ''
  type: StatusPage
  url: https://status.swell.store/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.swell.is/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.swell.is/blog
- group: operate
  title: ''
  type: Support
  url: https://www.swell.is/help
- group: operate
  title: ''
  type: Contact
  url: https://www.swell.is/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.swell.is/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.swell.is/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/swellstores
- group: operate
  title: Swell Community Discussions
  type: Forums
  url: https://github.com/orgs/swellstores/discussions
- group: other
  title: ''
  type: X
  url: https://x.com/swellcommerce
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/swellcommerce/
- group: build
  title: Swell Node.js SDK
  type: SDKs
  url: https://github.com/swellstores/swell-node
- group: build
  title: Swell PHP SDK
  type: SDKs
  url: https://github.com/swellstores/swell-php
- group: build
  title: Swell.js Universal Storefront SDK
  type: SDKs
  url: https://github.com/swellstores/swell-js
- group: build
  title: Swellpy (community Python SDK)
  type: SDKs
  url: https://github.com/swellstores/swellpy
- group: build
  title: Swell Apps SDK
  type: SDKs
  url: https://github.com/swellstores/apps-sdk
- group: build
  title: Swell Apps TypeScript Bindings
  type: SDKs
  url: https://github.com/swellstores/app-types
- group: other
  title: Horizon — Headless Next.js Storefront Starter
  type: Resources
  url: https://github.com/swellstores/horizon
- group: other
  title: Origin — Headless Nuxt 2 Storefront Starter
  type: Resources
  url: https://github.com/swellstores/origin-theme
- group: other
  title: verswell-commerce — Next.js Commerce Fork
  type: Resources
  url: https://github.com/swellstores/verswell-commerce
- group: other
  title: Swell Next.js Commerce
  type: Resources
  url: https://github.com/swellstores/nextjs-commerce
- group: other
  title: Swell Next.js Builder.io Starter
  type: Resources
  url: https://github.com/swellstores/nextjs-builder
- group: other
  title: Swell Storefront React AI Template
  type: Resources
  url: https://github.com/swellstores/storefront-react-ai-template
- group: other
  title: Official Claude Code Plugins for Swell
  type: Resources
  url: https://github.com/swellstores/swell-claude-plugins
- group: other
  title: Swell AI Coding-Agent Skills
  type: Resources
  url: https://github.com/swellstores/skills
- group: other
  title: EasyBlocks — Visual Builder Framework
  type: Resources
  url: https://github.com/swellstores/easyblocks
- group: other
  title: Proxima — Liquid Storefront App
  type: Resources
  url: https://github.com/swellstores/proxima-app
- group: other
  title: Swell Contentful CMS App
  type: Resources
  url: https://github.com/swellstores/contentful-app
- group: other
  title: Honest Reviews Example App
  type: Resources
  url: https://github.com/swellstores/honest-reviews-app
- group: other
  title: Swell Community Discussion Hub
  type: Resources
  url: https://github.com/swellstores/community
- group: design
  href: https://artifacts.apis.io/swell-io/rules/swell-rules.yml
  title: ''
  type: SpectralRules
  url: rules/swell-rules.yml
- group: design
  href: https://artifacts.apis.io/swell-io/vocabulary/swell-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/swell-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/swell-io/json-ld/swell-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/swell-io-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/swell-io/plans/swell-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swell-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/swell-io/rate-limits/swell-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swell-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/swell-io/finops/swell-io-finops.yml
  title: ''
  type: FinOps
  url: finops/swell-io-finops.yml
- group: commercial
  href: https://artifacts.apis.io/swell-io/terms/swell-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/swell-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/swell-io/privacy/swell-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/swell-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/swell-io/eligibility/swell-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/swell-io-eligibility.yml
created: '2026-05-25'
description: Swell is a customizable, API-first headless commerce platform powering modern B2C, B2B, subscription, and marketplace experiences. It exposes a server-side Backend API for managing the full commerce data model (products, variants, carts, orders, payments, refunds, shipments, returns, subscriptions, accounts, invoices, coupons, promotions, gift cards, content, files, events, webhooks) plus a public-key client-side Frontend API for storefronts and an experimental GraphQL endpoint. The platform ships official Node and PHP libraries, a universal JavaScript SDK (Swell.js), headless storefront starters for Next.js (Horizon, verswell-commerce, nextjs-commerce) and Nuxt (Origin), a Swell Apps platform with CLI and Apps SDK for extending the data and logic layers via custom data models, events, notifications, webhooks, and edge functions running in 200+ locations, plus AI coding-agent skills and Claude Code plugins.
examples:
- key_count: 2
  name: Swell Account Create Example
  slug: swell-account-create-example
- key_count: 2
  name: Swell Cart Add Item Example
  slug: swell-cart-add-item-example
- key_count: 2
  name: Swell Order Create Example
  slug: swell-order-create-example
- key_count: 2
  name: Swell Product Create Example
  slug: swell-product-create-example
- key_count: 2
  name: Swell Subscription Create Example
  slug: swell-subscription-create-example
- key_count: 5
  name: Swell Webhook Event Example
  slug: swell-webhook-event-example
features:
- description: Every commerce primitive — products, carts, orders, subscriptions — is exposed as a REST resource with full CRUD and rich querying.
  name: Customizable, API-first core
- description: Build any storefront — Next.js, Nuxt, Astro, mobile, native — against the public-key Frontend API and Swell.js SDK.
  name: Headless storefront
- description: First-class recurring billing with plans, trials, intervals, billing limits, and dunning baked into products and orders.
  name: Native subscriptions
- description: Account groups, volume pricing, invoicing, and price lists for B2B and wholesale alongside D2C flows.
  name: B2B and wholesale
- description: Multi-vendor selling with split fulfillment, vendor accounts, and per-vendor reporting.
  name: Marketplaces
- description: Built-in internationalization for global stores including priced currencies on higher plans.
  name: 230 currencies, 170 languages
- description: Extend the data model, events, notifications, and admin UI via the Swell Apps platform; functions run in 200+ locations with no cold start.
  name: Apps platform with edge functions
- description: Official Node and PHP libraries use a custom protocol on port 8443 for improved performance and caching versus plain HTTPS.
  name: Custom wire protocol
- description: Powerful `where` filters with comparison, logical, and array operators, plus `expand`, `include`, `sort`, `search`, and field projection.
  name: MongoDB-style querying
- description: Reliable event delivery with documented retry schedule, auto-disable, and a published source-IP allowlist for inbound verification.
  name: Webhooks with retries and IP allowlist
- description: Official Claude Code plugins and AI coding-agent skills for Swell-aware development workflows.
  name: AI coding-agent skills
finops:
- has_sources: true
  method: derived
  name: Swell Finops
  primary_unit: subscription
  service_category: ''
  slug: swell-io-finops
  template: false
graphqls:
- description: 'Experimental (alpha) GraphQL endpoint that exposes a curated subset of the storefront commerce model — products, attributes, categories, accounts, sessions, carts, orders, payments, payment settings, '
  name: Swell GraphQL API
  slug: swell-io-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swell-io.png
integrations:
- description: Default card processing and tokenization for most Swell stores.
  name: Stripe
- description: PayPal Express, billing agreements, and subscription processing.
  name: PayPal
- description: Multi-currency card processing.
  name: Braintree
- description: Card processing gateway.
  name: Authorize.net
- description: Fast, account-based checkout via Amazon.
  name: Amazon Pay
- description: Mobile wallet payments.
  name: Apple Pay
- description: Digital wallet payments.
  name: Google Pay
- description: Buy-now-pay-later installments.
  name: Klarna
- description: Buy-now-pay-later financing.
  name: Affirm
- description: Prepaid voucher payments.
  name: Paysafecard
- description: Payment service provider integration.
  name: QuickPay
- description: Omnichannel gift card and loyalty programs.
  name: 99Minds.io
- description: Email, SMS, mobile push, and web marketing automation.
  name: Klaviyo
- description: Email marketing and automation.
  name: Mailchimp
- description: Email and SMS marketing platform.
  name: Omnisend
- description: Subscription retention and dunning.
  name: Churn Buster
- description: Offline marketing campaign attribution.
  name: Oppizi
- description: Hosted product search and discovery.
  name: Algolia
- description: Sales-tax calculation and filing.
  name: Avalara
- description: Headless CMS via the official Swell Contentful app.
  name: Contentful
- description: Visual page-building CMS.
  name: Builder.io
- description: Frontend deployment and edge hosting for Swell storefronts.
  name: Vercel
- description: Official Claude Code plugins and AI coding-agent skills for Swell development workflows.
  name: Anthropic Claude
json_schemas:
- name: Swell Account
  property_count: 21
  slug: swell-account
- name: Swell Cart
  property_count: 15
  slug: swell-cart
- name: Swell Order
  property_count: 25
  slug: swell-order
- name: Swell Payment
  property_count: 13
  slug: swell-payment
- name: Swell Product
  property_count: 33
  slug: swell-product
- name: Swell Subscription
  property_count: 16
  slug: swell-subscription
- name: Swell Webhook Subscription
  property_count: 7
  slug: swell-webhook
json_structures:
- name: Swell Account Structure
  property_count: 13
  slug: swell-account-structure
- name: Swell Order Structure
  property_count: 19
  slug: swell-order-structure
- name: Swell Product Structure
  property_count: 26
  slug: swell-product-structure
- name: Swell Subscription Structure
  property_count: 13
  slug: swell-subscription-structure
jsonld:
- class_count: 57
  name: Swell Io Context
  property_count: 0
  slug: swell-io-context
layout: provider
modified: '2026-05-25'
name: Swell
nav: Providers
network: true
overview: 'Swell publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Account Addresses API, Account API, Account Cards API, and 31 more. Tagged areas include Commerce, Headless Commerce, API-First, Consumer, and B2B.


  The Swell catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Swell''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, developer console, changelog, and 60 more developer resources.'
plans:
- name: Swell Plans Pricing
  plan_count: 5
  slug: swell-io-plans-pricing
- name: Swell Price Estimates
  plan_count: 0
  slug: swell-io-price-estimates
random_paper: 12
rate_limits:
- limit_count: 1
  name: Swell Rate Limits
  slug: swell-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Swell — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: swell-io-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Swell — swell rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 3
  slug: swell-rules
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.75
  coverage:
    artifact_dirs: 33
    catalog_earned: 75.0
    catalog_earned_first_party: 12.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 27.3
    contract_quality: 67.8
    developer_ergonomics: 80.2
    discoverability: 57.1
    operational_transparency: 38.1
  previous_composite: 61.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 31
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/swell-io/swell-io-2026-06-20T194803.png
security:
- kind: authentication
  name: Swell Authentication
  slug: swell-io-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Swell Domain Security
  slug: swell-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swell-io
solutions:
- description: Headless storefronts for direct-to-consumer brands.
  name: D2C Commerce
- description: Wholesale catalogs, account groups, invoicing, and net-terms billing.
  name: B2B Commerce
- description: Native recurring billing with flexible plans, trials, and limits.
  name: Subscriptions
- description: Multi-vendor selling with split fulfillment and per-vendor reporting.
  name: Marketplaces
- description: Serve web, native, in-store, and agent surfaces from a single commerce backend.
  name: Omnichannel
- description: Custom-priced plans for merchants exceeding $10M annual sales with negotiated SLAs.
  name: Enterprise
tags:
- Commerce
- Headless Commerce
- API-First
- Consumer
- B2B
- Subscription
- Marketplace
- Wholesale
- Storefront
- Checkout
- Payments
- Cart
- Order
- Catalog
- Internationalization
use_cases:
- description: Power D2C storefronts with full control over product, cart, checkout, and payment UX.
  name: Direct-to-consumer brands
- description: Box-of-the-month, SaaS-style, replenishment, and membership models with native subscription billing.
  name: Subscription commerce
- description: Account-group pricing, invoicing, net terms, and bulk ordering for wholesale channels.
  name: B2B and wholesale
- description: Operate marketplaces with vendor onboarding, split fulfillment, and per-vendor payouts.
  name: Multi-vendor marketplaces
- description: Serve web, native mobile, in-store, and AI-agent surfaces from a single commerce backend.
  name: Headless omnichannel
- description: Back conversational commerce agents and AI shopping assistants with a clean, query-rich API.
  name: AI-driven commerce
- description: Combine Swell with best-of-breed CMS, search, payments, ERP, and analytics for enterprise stacks.
  name: Composable enterprise commerce
website: https://www.swell.is/
---
