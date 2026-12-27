---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: SAP Commerce Cloud Agentic Access
  operation_count: 81
  slug: sap-commerce-cloud-agentic-access
  summary_line: 81 operations · 31 acting
api_count: 5
apis:
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: User address management
  name: SAP Commerce Cloud Addresses API
  phrasing_intents:
  - id: getUserAddresses
    intent: List a user's addresses
    question: What addresses are saved to my account?
  - id: createUserAddress
    intent: Add an address to a user's book
    question: How do I add a new shipping address to my account?
  - id: getUserAddress
    intent: Get one address from a user's book
    question: How do I look up a single saved address?
  - id: updateUserAddress
    intent: Update an address in a user's book
    question: How do I change the phone number on an existing address?
  - id: deleteUserAddress
    intent: Remove an address from a user's book
    question: How do I delete an address from my saved addresses?
  phrasing_ops: 5
  slug: sap-commerce-cloud-addresses-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: Customer service agent operations
  name: SAP Commerce Cloud Agents API
  phrasing_intents:
  - id: getAgent
    intent: Get a customer service agent's details
    question: What are the details of a particular customer service agent?
  phrasing_ops: 1
  slug: sap-commerce-cloud-agents-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: Cache management operations
  name: SAP Commerce Cloud Cache API
  phrasing_intents:
  - id: getCacheRegions
    intent: List cache regions and hit rates
    question: Which cache regions are configured in SAP Commerce Cloud and what are their hit rates?
  - id: clearCacheRegion
    intent: Clear a cache region
    question: How do I flush all entries out of one cache region?
  phrasing_ops: 2
  slug: sap-commerce-cloud-cache-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: Shopping cart management
  name: SAP Commerce Cloud Cart API
  phrasing_intents:
  - id: getUserCarts
    intent: List a user's shopping carts
    question: Which shopping carts belong to a logged-in user?
  - id: createCart
    intent: Create a new shopping cart
    question: How do I create a new empty cart for a user?
  - id: getCart
    intent: Get a shopping cart's details
    question: What's in a specific shopping cart?
  - id: deleteCart
    intent: Delete a shopping cart
    question: How do I delete a shopping cart?
  - id: getCartEntries
    intent: List the items in a cart
    question: Which products are in a shopping cart?
  - id: addCartEntry
    intent: Add a product to a cart
    question: How do I add a product to a user's shopping cart?
  - id: updateCartEntry
    intent: Change the quantity of an item in a cart
    question: How do I change how many of a product are in a cart?
  - id: removeCartEntry
    intent: Remove an item from a cart
    question: How do I remove a product from a shopping cart?
  phrasing_ops: 8
  slug: sap-commerce-cloud-cart-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: Cart emulation and management on behalf of customers
  name: SAP Commerce Cloud Carts API
  phrasing_intents:
  - id: getCustomerCarts
    intent: List a customer's carts
    question: What carts does a customer have open?
  phrasing_ops: 1
  slug: sap-commerce-cloud-carts-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: Category content management
  name: SAP Commerce Cloud Categories API
  phrasing_intents:
  - id: getCategoryContent
    intent: Get a category's content
    question: What images and descriptions are in a category?
  phrasing_ops: 1
  slug: sap-commerce-cloud-categories-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: Checkout and payment operations
  name: SAP Commerce Cloud Checkout API
  phrasing_intents:
  - id: setCartDeliveryAddress
    intent: Set the delivery address on a cart
    question: How do I set a delivery address on a shopper's cart?
  - id: removeCartDeliveryAddress
    intent: Remove the delivery address from a cart
    question: How do I clear the delivery address on a cart?
  - id: getCartDeliveryMode
    intent: Get the delivery mode on a cart
    question: What delivery mode is set on a shopper's cart?
  - id: setCartDeliveryMode
    intent: Set the delivery mode on a cart
    question: How do I change the delivery mode on a cart?
  - id: removeCartDeliveryMode
    intent: Remove the delivery mode from a cart
    question: How do I clear the delivery mode on a cart?
  - id: getCartDeliveryModes
    intent: List delivery modes available for a cart
    question: Which delivery modes can a shopper choose for their cart?
  - id: createCartPaymentDetails
    intent: Add payment details to a cart
    question: How do I add a card to a shopper's cart for checkout?
  phrasing_ops: 7
  slug: sap-commerce-cloud-checkout-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: Product classification and attributes
  name: SAP Commerce Cloud Classifications API
  phrasing_intents:
  - id: getProductClassifications
    intent: Get a product's classification attributes
    question: Which classification categories and feature values apply to a product?
  phrasing_ops: 1
  slug: sap-commerce-cloud-classifications-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: System configuration management
  name: SAP Commerce Cloud Configuration API
  phrasing_intents:
  - id: listConfigurationProperties
    intent: List system configuration properties
    question: What system configuration properties are set in SAP Commerce Cloud?
  phrasing_ops: 1
  slug: sap-commerce-cloud-configuration-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: User consent management
  name: SAP Commerce Cloud Consents API
  phrasing_intents:
  - id: getConsentTemplates
    intent: List consent templates available to a user
    question: Which consent templates can a customer choose from?
  - id: giveConsent
    intent: Give consent to a consent template
    question: How do I record a customer's consent to a template?
  phrasing_ops: 2
  slug: sap-commerce-cloud-consents-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: System health and readiness checks
  name: SAP Commerce Cloud Health API
  phrasing_intents:
  - id: getHealthStatus
    intent: Check the overall health of the instance
    question: Is my SAP Commerce Cloud instance up and ready?
  - id: getLivenessStatus
    intent: Check whether the application is running
    question: Is the application process still running?
  - id: getReadinessStatus
    intent: Check whether the application is ready to accept traffic
    question: Is the application ready to accept traffic?
  phrasing_ops: 3
  slug: sap-commerce-cloud-health-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: Media and image management
  name: SAP Commerce Cloud Media API
  phrasing_intents:
  - id: getProductImages
    intent: Get a product's images
    question: What images are attached to a product?
  phrasing_ops: 1
  slug: sap-commerce-cloud-media-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: OData service metadata
  name: SAP Commerce Cloud Metadata API
  phrasing_intents:
  - id: getMetadata
    intent: Get the OData service metadata
    question: What entity types and associations does the Commerce Cloud OData service expose?
  phrasing_ops: 1
  slug: sap-commerce-cloud-metadata-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: System monitoring and metrics
  name: SAP Commerce Cloud Monitoring API
  phrasing_intents:
  - id: getSystemMetrics
    intent: Get system performance metrics
    question: How many requests has the commerce server handled and how many are in the connection pool?
  phrasing_ops: 1
  slug: sap-commerce-cloud-monitoring-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: Promotions and vouchers
  name: SAP Commerce Cloud Promotions API
  phrasing_intents:
  - id: getCartVouchers
    intent: List vouchers applied to a cart
    question: Which vouchers are already applied to my shopping cart?
  - id: applyCartVoucher
    intent: Apply a voucher code to a cart
    question: How do I enter a discount code on a shopping cart?
  - id: removeCartVoucher
    intent: Remove a voucher from a cart
    question: How do I take a discount code off a cart?
  phrasing_ops: 3
  slug: sap-commerce-cloud-promotions-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: Assisted service session management
  name: SAP Commerce Cloud Sessions API
  phrasing_intents:
  - id: createAssistedSession
    intent: Start an assisted service session
    question: How does an agent start helping a customer with their cart?
  - id: getAssistedSession
    intent: Get an assisted service session
    question: What cart and customer is an active session bound to?
  - id: endAssistedSession
    intent: End an assisted service session
    question: How do I end an agent's session with a customer?
  phrasing_ops: 3
  slug: sap-commerce-cloud-sessions-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: Stock and inventory integration
  name: SAP Commerce Cloud Stock API
  phrasing_intents:
  - id: listStockLevels
    intent: List inbound stock levels
    question: How much stock is available at each warehouse for inbound stock levels?
  - id: createStockLevel
    intent: Create or update an inbound stock level
    question: How do I push a stock level into SAP Commerce Cloud through the inbound integration?
  phrasing_ops: 2
  slug: sap-commerce-cloud-stock-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: Physical store locator
  name: SAP Commerce Cloud Stores API
  phrasing_intents:
  - id: searchStores
    intent: Find physical stores near a location
    question: Which physical stores are closest to a given latitude and longitude?
  - id: getStore
    intent: Get details of one physical store
    question: What are the details of a specific store?
  phrasing_ops: 2
  slug: sap-commerce-cloud-stores-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: User account management
  name: SAP Commerce Cloud Users API
  phrasing_intents:
  - id: getUser
    intent: Get a user's profile
    question: How do I look up a customer's profile by ID?
  - id: updateUser
    intent: Update a user's profile
    question: How do I change a customer's name or language settings?
  - id: deleteUser
    intent: Delete a user account
    question: How do I deactivate a customer's account?
  - id: registerUser
    intent: Register a new customer account
    question: How do I sign up a new customer?
  - id: getUserPaymentDetails
    intent: List a user's saved payment details
    question: Which payment methods are saved on a customer's account?
  phrasing_ops: 5
  slug: sap-commerce-cloud-users-api
- description: The SAP Commerce Cloud Portal API provides programmatic access to manage cloud environments, deployments, builds, and configurations within the SAP Commerce Cloud control plane.
  name: SAP Commerce Cloud Portal API
  slug: sap-commerce-cloud-portal-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: Catalog and category browsing
  name: SAP Commerce Cloud Catalogs API
  phrasing_intents:
  - id: getCatalogs
    intent: List product catalogs
    question: Which product catalogs are available on my site?
  - id: getCatalog
    intent: Get a product catalog
    question: What are the details of one product catalog?
  - id: getCatalogCategory
    intent: Get a category in a catalog version
    question: What are the details of a category inside a catalog version?
  - id: listClassificationSystems
    intent: List classification systems
    question: Which classification systems exist for categorizing products?
  - id: getCatalogVersion
    intent: Get a catalog version
    question: What does a catalog version contain, like its categories and content?
  phrasing_ops: 5
  slug: sap-commerce-cloud-catalogs-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: CronJob management and execution
  name: SAP Commerce Cloud Cron Jobs API
  phrasing_intents:
  - id: listCronJobs
    intent: List configured cron jobs
    question: Which cron jobs are configured in my SAP Commerce Cloud instance?
  - id: getCronJob
    intent: Get a cron job's details and history
    question: What schedule and status does a particular cron job have?
  - id: executeCronJob
    intent: Run a cron job now
    question: How do I trigger a cron job immediately instead of waiting for its schedule?
  phrasing_ops: 3
  slug: sap-commerce-cloud-cron-jobs-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: Customer lookup and 360 view
  name: SAP Commerce Cloud Customers API
  phrasing_intents:
  - id: searchCustomers
    intent: Find a customer by name, email or ID
    question: How do I find a customer service agent's account by email?
  - id: getCustomer360
    intent: Get a customer's 360-degree view
    question: What recent orders and active carts does a customer have?
  - id: listCustomers
    intent: List customers from the inbound integration layer
    question: How do I pull customer records through the inbound customer integration?
  - id: createCustomer
    intent: Create or update a customer through the inbound layer
    question: How do I create a customer record through the inbound customer integration?
  phrasing_ops: 4
  slug: sap-commerce-cloud-customers-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: Order management and history
  name: SAP Commerce Cloud Orders API
  phrasing_intents:
  - id: getUserOrders
    intent: List a user's order history
    question: What orders has a customer placed in my store?
  - id: placeOrder
    intent: Place an order from a cart
    question: How do I convert a shopper's cart into an order?
  - id: getOrder
    intent: Get a single order's details
    question: What are the details of one order?
  - id: listOrders
    intent: List orders through the inbound order integration
    question: How do I pull orders into the store from an external system?
  - id: createOrder
    intent: Create or update an order via the inbound integration
    question: How do I create or update an order through the inbound order integration?
  phrasing_ops: 5
  slug: sap-commerce-cloud-orders-api
- baseURL: https://{tenant}.{region}.commercecloud.sap/occ/v2
  baseurl_source: declared
  description: Product catalog browsing and search
  name: SAP Commerce Cloud Products API
  phrasing_intents:
  - id: searchProducts
    intent: Search products by keyword or category
    question: How do I find products matching a keyword across my catalog?
  - id: getProduct
    intent: Get a product's details by product code
    question: What are the description, images and prices of a product?
  - id: getProductReviews
    intent: List customer reviews for a product
    question: What do customers say about a product?
  - id: createProductReview
    intent: Submit a customer review for a product
    question: How do I let a customer leave a review on a product?
  - id: getProductStock
    intent: Check stock levels for a product
    question: Is a product in stock at a particular store?
  - id: listProducts
    intent: List products through the inbound integration layer
    question: How do I list products using the inbound product integration object?
  - id: createProduct
    intent: Create or update a product through the inbound layer
    question: How do I add a new product through the inbound integration object?
  - id: getProduct
    intent: Get a product by its integration key
    question: How do I fetch a product using its integration key?
  phrasing_ops: 13
  slug: sap-commerce-cloud-products-api
artifact_total: 198
collections:
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses API
  slug: open-sap-commerce-cloud-addresses-api
- collection_type: open
  name: SAP Commerce Cloud Admin API
  slug: open-sap-commerce-cloud-admin
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Agents API
  slug: open-sap-commerce-cloud-agents-api
- collection_type: open
  name: SAP Commerce Cloud Assisted Service Module API
  slug: open-sap-commerce-cloud-assisted-service
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Cache API
  slug: open-sap-commerce-cloud-cache-api
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Cart API
  slug: open-sap-commerce-cloud-cart-api
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Carts API
  slug: open-sap-commerce-cloud-carts-api
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Catalogs API
  slug: open-sap-commerce-cloud-catalogs-api
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Categories API
  slug: open-sap-commerce-cloud-categories-api
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Checkout API
  slug: open-sap-commerce-cloud-checkout-api
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Classifications API
  slug: open-sap-commerce-cloud-classifications-api
- collection_type: open
  name: SAP Commerce Cloud Commerce Web Services API
  slug: open-sap-commerce-cloud-commerce-web-services
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Configuration API
  slug: open-sap-commerce-cloud-configuration-api
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Consents API
  slug: open-sap-commerce-cloud-consents-api
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses CronJobs API
  slug: open-sap-commerce-cloud-cronjobs-api
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Customers API
  slug: open-sap-commerce-cloud-customers-api
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Health API
  slug: open-sap-commerce-cloud-health-api
- collection_type: open
  name: SAP Commerce Cloud Integration API
  slug: open-sap-commerce-cloud-integration
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Media API
  slug: open-sap-commerce-cloud-media-api
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Metadata API
  slug: open-sap-commerce-cloud-metadata-api
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Monitoring API
  slug: open-sap-commerce-cloud-monitoring-api
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Orders API
  slug: open-sap-commerce-cloud-orders-api
- collection_type: open
  name: SAP Commerce Cloud Product Content Management API
  slug: open-sap-commerce-cloud-product-content-management
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Products API
  slug: open-sap-commerce-cloud-products-api
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Promotions API
  slug: open-sap-commerce-cloud-promotions-api
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Sessions API
  slug: open-sap-commerce-cloud-sessions-api
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Stock API
  slug: open-sap-commerce-cloud-stock-api
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Stores API
  slug: open-sap-commerce-cloud-stores-api
- collection_type: open
  name: SAP Commerce Cloud Admin Addresses Users API
  slug: open-sap-commerce-cloud-users-api
common:
- group: design
  href: https://artifacts.apis.io/sap-commerce-cloud/lifecycle/sap-commerce-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sap-commerce-cloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sap-commerce-cloud/rules/sap-commerce-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-commerce-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-commerce-cloud/rules/sap-commerce-cloud-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-commerce-cloud-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-commerce-cloud/data-model/sap-commerce-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sap-commerce-cloud-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sap-commerce-cloud/security/sap-commerce-cloud-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sap-commerce-cloud-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sap-commerce-cloud/errors/sap-commerce-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sap-commerce-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sap-commerce-cloud/conformance/sap-commerce-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sap-commerce-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sap-commerce-cloud/llms/sap-commerce-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sap-commerce-cloud-llms.txt
- group: auth
  href: https://artifacts.apis.io/sap-commerce-cloud/well-known/sap-commerce-cloud-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-commerce-cloud-support-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-commerce-cloud/well-known/sap-commerce-cloud-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-commerce-cloud-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-commerce-cloud/well-known/sap-commerce-cloud-sap-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-commerce-cloud-sap-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-commerce-cloud/well-known/sap-commerce-cloud-partners-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-commerce-cloud-partners-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-commerce-cloud/well-known/sap-commerce-cloud-partner-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-commerce-cloud-partner-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-commerce-cloud/well-known/sap-commerce-cloud-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-commerce-cloud-help-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-commerce-cloud/well-known/sap-commerce-cloud-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-commerce-cloud-developers-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-commerce-cloud/well-known/sap-commerce-cloud-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-commerce-cloud-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/sap-commerce-cloud/well-known/sap-commerce-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sap-commerce-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/sap-commerce-cloud/hosts/sap-commerce-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sap-commerce-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/sap-commerce-cloud/vendors/sap-commerce-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sap-commerce-cloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/sap-commerce-cloud/packages/sap-commerce-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/sap-commerce-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/sap-commerce-cloud/packages/sap-commerce-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/sap-commerce-cloud-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sap.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sap-commerce-cloud/overview
- group: commercial
  href: https://artifacts.apis.io/sap-commerce-cloud/plans/sap-commerce-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sap-commerce-cloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sap-commerce-cloud/rate-limits/sap-commerce-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sap-commerce-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sap-commerce-cloud/finops/sap-commerce-cloud-finops.yml
  title: ''
  type: FinOps
  url: finops/sap-commerce-cloud-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.sap.com/products/crm/commerce-cloud.html
- group: other
  href: https://artifacts.apis.io/sap-commerce-cloud/capabilities/sap-commerce-cloud-capability-edges.yml
  title: SAP Commerce Cloud Business Capability Map
  type: CapabilityMap
  url: capabilities/sap-commerce-cloud-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sap-commerce-cloud/agentic-access/sap-commerce-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sap-commerce-cloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sap-commerce-cloud/security/sap-commerce-cloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sap-commerce-cloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sap-commerce-cloud/security/sap-commerce-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sap-commerce-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sap-commerce-cloud/authentication/sap-commerce-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sap-commerce-cloud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sap-commerce-cloud/scopes/sap-commerce-cloud-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sap-commerce-cloud-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SAP
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/sap-cx-commerce-cloud
- group: start
  title: ''
  type: Portal
  url: https://api.sap.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sap.com/docs/SAP_COMMERCE_CLOUD_PUBLIC_CLOUD/0996ba68e5794b8ab51db8d25d4c9f8c/
- group: auth
  title: ''
  type: Authentication
  url: https://help.sap.com/docs/SAP_COMMERCE/d0224eca81e249cb821f2cdf45a82ace/627c92dbdb7648449c840c07dd9cac7b.html
- group: operate
  title: ''
  type: Support
  url: https://support.sap.com/
- group: operate
  title: ''
  type: Community
  url: https://community.sap.com/topics/commerce-cloud
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sap.com/about/legal/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sap.com/about/legal/privacy.html
- group: operate
  title: ''
  type: StatusPage
  url: https://www.sap.com/about/trust-center/cloud-service-status.html
- group: docs
  href: https://artifacts.apis.io/sap-commerce-cloud/openapi/_original/sap-commerce-cloud-commerce-web-services-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/sap-commerce-cloud-commerce-web-services-openapi.yml
- group: docs
  href: https://artifacts.apis.io/sap-commerce-cloud/openapi/_original/sap-commerce-cloud-assisted-service-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/sap-commerce-cloud-assisted-service-openapi.yml
- group: docs
  href: https://artifacts.apis.io/sap-commerce-cloud/openapi/_original/sap-commerce-cloud-integration-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/sap-commerce-cloud-integration-openapi.yml
- group: docs
  href: https://artifacts.apis.io/sap-commerce-cloud/openapi/_original/sap-commerce-cloud-admin-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/sap-commerce-cloud-admin-openapi.yml
- group: docs
  href: https://artifacts.apis.io/sap-commerce-cloud/openapi/_original/sap-commerce-cloud-product-content-management-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/sap-commerce-cloud-product-content-management-openapi.yml
- group: design
  href: https://artifacts.apis.io/sap-commerce-cloud/json-ld/sap-commerce-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sap-commerce-cloud-context.jsonld
- group: docs
  href: https://artifacts.apis.io/sap-commerce-cloud/json-schema/sap-commerce-cloud-product-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sap-commerce-cloud-product-schema.json
- group: docs
  href: https://artifacts.apis.io/sap-commerce-cloud/json-schema/sap-commerce-cloud-order-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sap-commerce-cloud-order-schema.json
- group: docs
  href: https://artifacts.apis.io/sap-commerce-cloud/json-schema/sap-commerce-cloud-cart-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sap-commerce-cloud-cart-schema.json
- group: docs
  href: https://artifacts.apis.io/sap-commerce-cloud/json-schema/sap-commerce-cloud-customer-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sap-commerce-cloud-customer-schema.json
- group: design
  href: https://artifacts.apis.io/sap-commerce-cloud/json-structure/sap-commerce-cloud-product-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/sap-commerce-cloud-product-structure.json
- group: design
  href: https://artifacts.apis.io/sap-commerce-cloud/json-structure/sap-commerce-cloud-order-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/sap-commerce-cloud-order-structure.json
- group: design
  href: https://artifacts.apis.io/sap-commerce-cloud/rules/sap-commerce-cloud-rules.yml
  title: ''
  type: SpectralRules
  url: rules/sap-commerce-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-commerce-cloud/vocabulary/sap-commerce-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sap-commerce-cloud-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/sap-commerce-cloud/terms/sap-commerce-cloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sap-commerce-cloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sap-commerce-cloud/privacy/sap-commerce-cloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sap-commerce-cloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sap-commerce-cloud/eligibility/sap-commerce-cloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sap-commerce-cloud-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sap-commerce-cloud/ai-preferences/sap-commerce-cloud-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sap-commerce-cloud-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sap-commerce-cloud/data-license/sap-commerce-cloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sap-commerce-cloud-data-license.yml
created: '2024-01-01'
description: SAP Commerce Cloud (formerly Hybris) provides enterprise e-commerce and omnichannel customer experience management capabilities including product content management, order management, personalization, and assisted service for B2B and B2C commerce scenarios.
examples:
- key_count: 8
  name: SAP Commerce Cloud Get Order Example
  slug: sap-commerce-cloud-get-order-example
- key_count: 3
  name: SAP Commerce Cloud Search Products Example
  slug: sap-commerce-cloud-search-products-example
finops:
- has_sources: true
  method: generated
  name: SAP Commerce Cloud Finops
  primary_unit: ''
  service_category: E-Commerce Platform
  slug: sap-commerce-cloud-finops
  template: false
json_schemas:
- name: AddressList
  property_count: 1
  slug: sap-commerce-cloud-address-list
- name: Address
  property_count: 14
  slug: sap-commerce-cloud-address
- name: AddressList
  property_count: 1
  slug: sap-commerce-cloud-addresslist
- name: Agent
  property_count: 4
  slug: sap-commerce-cloud-agent
- name: AssistedSessionRequest
  property_count: 3
  slug: sap-commerce-cloud-assisted-session-request
- name: AssistedSession
  property_count: 7
  slug: sap-commerce-cloud-assisted-session
- name: AssistedSession
  property_count: 7
  slug: sap-commerce-cloud-assistedsession
- name: AssistedSessionRequest
  property_count: 3
  slug: sap-commerce-cloud-assistedsessionrequest
- name: BaseOption
  property_count: 3
  slug: sap-commerce-cloud-baseoption
- name: Breadcrumb
  property_count: 5
  slug: sap-commerce-cloud-breadcrumb
- name: CacheRegionList
  property_count: 1
  slug: sap-commerce-cloud-cache-region-list
- name: CacheRegion
  property_count: 7
  slug: sap-commerce-cloud-cacheregion
- name: CacheRegionList
  property_count: 1
  slug: sap-commerce-cloud-cacheregionlist
- name: CartList
  property_count: 1
  slug: sap-commerce-cloud-cart-list
- name: CartModification
  property_count: 5
  slug: sap-commerce-cloud-cart-modification
- name: SAP Commerce Cloud Cart
  property_count: 21
  slug: sap-commerce-cloud-cart
- name: CartList
  property_count: 1
  slug: sap-commerce-cloud-cartlist
- name: CartModification
  property_count: 5
  slug: sap-commerce-cloud-cartmodification
- name: CartSummary
  property_count: 4
  slug: sap-commerce-cloud-cartsummary
- name: CatalogList
  property_count: 1
  slug: sap-commerce-cloud-catalog-list
- name: Catalog
  property_count: 3
  slug: sap-commerce-cloud-catalog
- name: CatalogVersion_2
  property_count: 4
  slug: sap-commerce-cloud-catalog-version-2
- name: CatalogList
  property_count: 1
  slug: sap-commerce-cloud-cataloglist
- name: CatalogVersion
  property_count: 3
  slug: sap-commerce-cloud-catalogversion
- name: CategoryContent
  property_count: 6
  slug: sap-commerce-cloud-category-content
- name: Category
  property_count: 5
  slug: sap-commerce-cloud-category
- name: CategoryContent
  property_count: 6
  slug: sap-commerce-cloud-categorycontent
- name: CategoryRef
  property_count: 3
  slug: sap-commerce-cloud-categoryref
- name: ClassificationList
  property_count: 1
  slug: sap-commerce-cloud-classification-list
- name: Classification
  property_count: 3
  slug: sap-commerce-cloud-classification
- name: ClassificationList
  property_count: 1
  slug: sap-commerce-cloud-classificationlist
- name: ConfigurationPropertyList
  property_count: 1
  slug: sap-commerce-cloud-configuration-property-list
- name: ConfigurationProperty
  property_count: 3
  slug: sap-commerce-cloud-configurationproperty
- name: ConfigurationPropertyList
  property_count: 1
  slug: sap-commerce-cloud-configurationpropertylist
- name: ConsentTemplateList
  property_count: 1
  slug: sap-commerce-cloud-consent-template-list
- name: ConsentTemplate
  property_count: 5
  slug: sap-commerce-cloud-consent-template
- name: ConsentTemplate
  property_count: 5
  slug: sap-commerce-cloud-consenttemplate
- name: ConsentTemplateList
  property_count: 1
  slug: sap-commerce-cloud-consenttemplatelist
- name: Consignment
  property_count: 6
  slug: sap-commerce-cloud-consignment
- name: ConsignmentEntry
  property_count: 3
  slug: sap-commerce-cloud-consignmententry
- name: Country
  property_count: 2
  slug: sap-commerce-cloud-country
- name: CronJobList
  property_count: 1
  slug: sap-commerce-cloud-cron-job-list
- name: CronJob
  property_count: 8
  slug: sap-commerce-cloud-cron-job
- name: CronJob
  property_count: 8
  slug: sap-commerce-cloud-cronjob
- name: CronJobList
  property_count: 1
  slug: sap-commerce-cloud-cronjoblist
- name: Currency
  property_count: 3
  slug: sap-commerce-cloud-currency
- name: SAP Commerce Cloud Customer
  property_count: 13
  slug: sap-commerce-cloud-customer
- name: CustomerSearchPage
  property_count: 2
  slug: sap-commerce-cloud-customer-search-page
- name: Customer360Data
  property_count: 5
  slug: sap-commerce-cloud-customer360-data
- name: Customer360Data
  property_count: 5
  slug: sap-commerce-cloud-customer360data
- name: CustomerSearchEntry
  property_count: 5
  slug: sap-commerce-cloud-customersearchentry
- name: CustomerSearchPage
  property_count: 2
  slug: sap-commerce-cloud-customersearchpage
- name: DeliveryModeList
  property_count: 1
  slug: sap-commerce-cloud-delivery-mode-list
- name: DeliveryMode
  property_count: 4
  slug: sap-commerce-cloud-delivery-mode
- name: DeliveryMode
  property_count: 4
  slug: sap-commerce-cloud-deliverymode
- name: DeliveryModeList
  property_count: 1
  slug: sap-commerce-cloud-deliverymodelist
- name: Facet
  property_count: 6
  slug: sap-commerce-cloud-facet
- name: FacetValue
  property_count: 4
  slug: sap-commerce-cloud-facetvalue
- name: Feature
  property_count: 5
  slug: sap-commerce-cloud-feature
- name: GeoPoint
  property_count: 2
  slug: sap-commerce-cloud-geopoint
- name: HealthStatus
  property_count: 2
  slug: sap-commerce-cloud-health-status
- name: HealthStatus
  property_count: 2
  slug: sap-commerce-cloud-healthstatus
- name: ImageList
  property_count: 1
  slug: sap-commerce-cloud-image-list
- name: Image
  property_count: 4
  slug: sap-commerce-cloud-image
- name: ImageList
  property_count: 1
  slug: sap-commerce-cloud-imagelist
- name: IntegrationCustomer
  property_count: 5
  slug: sap-commerce-cloud-integration-customer
- name: IntegrationOrder
  property_count: 8
  slug: sap-commerce-cloud-integration-order
- name: IntegrationProduct
  property_count: 9
  slug: sap-commerce-cloud-integration-product
- name: IntegrationStockLevel
  property_count: 7
  slug: sap-commerce-cloud-integration-stock-level
- name: IntegrationCustomer
  property_count: 5
  slug: sap-commerce-cloud-integrationcustomer
- name: IntegrationOrder
  property_count: 8
  slug: sap-commerce-cloud-integrationorder
- name: IntegrationProduct
  property_count: 9
  slug: sap-commerce-cloud-integrationproduct
- name: IntegrationStockLevel
  property_count: 7
  slug: sap-commerce-cloud-integrationstocklevel
- name: Language
  property_count: 2
  slug: sap-commerce-cloud-language
- name: ODataCustomerCollection
  property_count: 1
  slug: sap-commerce-cloud-odata-customer-collection
- name: ODataOrderCollection
  property_count: 1
  slug: sap-commerce-cloud-odata-order-collection
- name: ODataStockCollection
  property_count: 1
  slug: sap-commerce-cloud-odata-stock-collection
- name: ODataCustomerCollection
  property_count: 1
  slug: sap-commerce-cloud-odatacustomercollection
- name: ODataOrderCollection
  property_count: 1
  slug: sap-commerce-cloud-odataordercollection
- name: ODataProductCollection
  property_count: 1
  slug: sap-commerce-cloud-odataproductcollection
- name: ODataStockCollection
  property_count: 1
  slug: sap-commerce-cloud-odatastockcollection
- name: OpeningSchedule
  property_count: 1
  slug: sap-commerce-cloud-openingschedule
- name: OrderEntryList
  property_count: 1
  slug: sap-commerce-cloud-order-entry-list
- name: OrderEntry
  property_count: 6
  slug: sap-commerce-cloud-order-entry
- name: OrderHistoryList
  property_count: 3
  slug: sap-commerce-cloud-order-history-list
- name: SAP Commerce Cloud Order
  property_count: 21
  slug: sap-commerce-cloud-order
- name: OrderEntry
  property_count: 6
  slug: sap-commerce-cloud-orderentry
- name: OrderEntryList
  property_count: 1
  slug: sap-commerce-cloud-orderentrylist
- name: OrderHistoryList
  property_count: 3
  slug: sap-commerce-cloud-orderhistorylist
- name: OrderSummary
  property_count: 4
  slug: sap-commerce-cloud-ordersummary
- name: Pagination
  property_count: 4
  slug: sap-commerce-cloud-pagination
- name: PaymentDetailsList
  property_count: 1
  slug: sap-commerce-cloud-payment-details-list
- name: PaymentDetails
  property_count: 9
  slug: sap-commerce-cloud-payment-details
- name: PaymentDetails
  property_count: 9
  slug: sap-commerce-cloud-paymentdetails
- name: PaymentDetailsList
  property_count: 1
  slug: sap-commerce-cloud-paymentdetailslist
- name: PointOfService
  property_count: 8
  slug: sap-commerce-cloud-point-of-service
- name: PointOfService
  property_count: 8
  slug: sap-commerce-cloud-pointofservice
- name: Price
  property_count: 4
  slug: sap-commerce-cloud-price
- name: Principal
  property_count: 2
  slug: sap-commerce-cloud-principal
- name: ProductExpressUpdateList
  property_count: 1
  slug: sap-commerce-cloud-product-express-update-list
- name: SAP Commerce Cloud Product
  property_count: 16
  slug: sap-commerce-cloud-product
- name: ProductSearchPage
  property_count: 7
  slug: sap-commerce-cloud-product-search-page
- name: ProductContent
  property_count: 12
  slug: sap-commerce-cloud-productcontent
- name: ProductExpressUpdateList
  property_count: 1
  slug: sap-commerce-cloud-productexpressupdatelist
- name: ProductReference
  property_count: 3
  slug: sap-commerce-cloud-productreference
- name: ProductReferenceList
  property_count: 1
  slug: sap-commerce-cloud-productreferencelist
- name: ProductSearchPage
  property_count: 7
  slug: sap-commerce-cloud-productsearchpage
- name: Promotion
  property_count: 4
  slug: sap-commerce-cloud-promotion
- name: Region
  property_count: 2
  slug: sap-commerce-cloud-region
- name: Review
  property_count: 7
  slug: sap-commerce-cloud-review
- name: ReviewList
  property_count: 1
  slug: sap-commerce-cloud-reviewlist
- name: Sort
  property_count: 3
  slug: sap-commerce-cloud-sort
- name: Stock
  property_count: 2
  slug: sap-commerce-cloud-stock
- name: StoreFinderSearchPage
  property_count: 3
  slug: sap-commerce-cloud-store-finder-search-page
- name: StoreFinderStockSearchPage
  property_count: 2
  slug: sap-commerce-cloud-store-finder-stock-search-page
- name: StoreFinderSearchPage
  property_count: 3
  slug: sap-commerce-cloud-storefindersearchpage
- name: StoreFinderStockSearchPage
  property_count: 2
  slug: sap-commerce-cloud-storefinderstocksearchpage
- name: SuggestionList
  property_count: 1
  slug: sap-commerce-cloud-suggestionlist
- name: SystemMetrics
  property_count: 3
  slug: sap-commerce-cloud-system-metrics
- name: SystemMetrics
  property_count: 3
  slug: sap-commerce-cloud-systemmetrics
- name: TicketSummary
  property_count: 4
  slug: sap-commerce-cloud-ticketsummary
- name: UserRegistration
  property_count: 5
  slug: sap-commerce-cloud-user-registration
- name: User
  property_count: 9
  slug: sap-commerce-cloud-user
- name: UserRegistration
  property_count: 5
  slug: sap-commerce-cloud-userregistration
- name: VariantOption
  property_count: 6
  slug: sap-commerce-cloud-variantoption
- name: VoucherList
  property_count: 1
  slug: sap-commerce-cloud-voucher-list
- name: Voucher
  property_count: 7
  slug: sap-commerce-cloud-voucher
- name: VoucherList
  property_count: 1
  slug: sap-commerce-cloud-voucherlist
json_structures:
- name: SAP Commerce Cloud Order Structure
  property_count: 0
  slug: sap-commerce-cloud-order-structure
- name: SAP Commerce Cloud Product Structure
  property_count: 0
  slug: sap-commerce-cloud-product-structure
- name: SAP Commerce Cloud Structure
  property_count: 0
  slug: sap-commerce-cloud-structure
jsonld:
- class_count: 0
  name: Sap Commerce Cloud Context
  property_count: 14
  slug: sap-commerce-cloud-context
layout: provider
modified: '2026-09-16'
name: SAP Commerce Cloud
nav: Providers
network: true
overview: 'SAP Commerce Cloud publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Addresses API, Agents API, Cache API, and 22 more. Tagged areas include B2B, Consumer, Commerce, Customer Experience, and E-Commerce.


  The SAP Commerce Cloud catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SAP Commerce Cloud''s developer surface includes documentation, authentication, developer portal, getting-started guide, support, and 57 more developer resources.'
plans:
- name: SAP Commerce Cloud Plans Pricing
  plan_count: 1
  slug: sap-commerce-cloud-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: SAP Commerce Cloud Rate Limits
  slug: sap-commerce-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: SAP Commerce Cloud — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: sap-commerce-cloud-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: SAP Commerce Cloud API Rules
  rule_count: 10
  severity_counts:
    error: 0
    hint: 0
    info: 4
    warn: 6
  slug: sap-commerce-cloud-rules
scopes:
- name: SAP Commerce Cloud Scopes
  scope_count: 3
  slug: sap-commerce-cloud-scopes
  summary_line: 3 scopes · clientCredentials/password
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 47.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.28
  coverage:
    artifact_dirs: 42
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 29.1
    discoverability: 85.7
    operational_transparency: 38.1
  previous_composite: 52.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/sap-commerce-cloud/sap-commerce-cloud-2026-06-20T193424.png
security:
- kind: authentication
  name: SAP Commerce Cloud Authentication
  slug: sap-commerce-cloud-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: SAP Commerce Cloud Domain Security
  slug: sap-commerce-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SAP Commerce Cloud Vulnerability Disclosure
  slug: sap-commerce-cloud-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sap-commerce-cloud
tags:
- B2B
- Consumer
- Commerce
- Customer Experience
- E-Commerce
- Omnichannel
- Retail
website: https://www.sap.com/products/crm/commerce-cloud.html
---
